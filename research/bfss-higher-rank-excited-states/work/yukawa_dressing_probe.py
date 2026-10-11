"""Exploratory Monte Carlo of exp(-t B(X)) times the extremal Gaussian seed.

Finite-matrix formulas are exact; quadrature is statistical, not certified.
Run: uv run --with numpy==2.5.4 --with scipy==1.18.1 python <script>
"""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import argparse
import itertools
import json
import time

import numpy as np
import scipy
from scipy.linalg import solve_triangular

from moment_map_probe import STRUCTURE


def gamma_matrix():
    identity = np.eye(2)
    flip = np.array([[0, 1], [1, 0]])
    sign = np.diag([1, -1])
    skew = np.array([[0, 1], [-1, 0]])
    local = (identity, flip, sign, skew)
    candidate = []
    for index in itertools.product(range(4), repeat=3):
        if index.count(3) % 2:
            candidate.append(np.kron(np.kron(local[index[0]], local[index[1]]), local[index[2]]))

    def clique(chosen, available):
        if len(chosen) == 7:
            return chosen
        for position, index in enumerate(available):
            result = clique(chosen + [index], [j for j in available[position + 1:]
                            if np.all(candidate[index] @ candidate[j]
                                      + candidate[j] @ candidate[index] == 0)])
            if result is not None:
                return result
        return None

    chosen = clique([], list(range(len(candidate))))
    gamma = [np.kron(skew, candidate[j]) for j in chosen]
    gamma += [np.kron(flip, np.eye(8)), np.kron(sign, np.eye(8))]
    gamma = np.array(gamma)
    for i in range(9):
        for j in range(9):
            assert np.array_equal(gamma[i] @ gamma[j] + gamma[j] @ gamma[i],
                                  2 * (i == j) * np.eye(16))
    return gamma


class DressedSeed:
    def __init__(self):
        gamma = gamma_matrix()
        a = [gamma[2 * j] @ gamma[2 * j + 1] for j in range(3)]
        complex_structure = (sum(a) + a[0] @ a[1] @ a[2]) / 2
        value, vector = np.linalg.eigh(1j * complex_structure)
        # J U = i U; its conjugate spans the covariance's occupied space.
        self.u = np.kron(np.eye(8), vector[:, value < 0])
        assert np.linalg.norm(self.u.T @ self.u) < 1e-12
        self.h_basis = np.array([1j * np.kron(STRUCTURE[a], gamma[i])
                                 for i in range(9) for a in range(8)])

    def point(self, y, grid):
        hamiltonian = np.einsum('a,aij->ij', y.ravel(), self.h_basis)
        h, eigenvector = np.linalg.eigh(hamiltonian)
        right = eigenvector.conj().T @ self.u.conj()
        rotated = eigenvector.conj().T @ self.h_basis @ eigenvector
        commutator = np.einsum('abc,ia,jb->ijc', STRUCTURE, y, y)
        potential = float(np.sum(commutator**2) / 4)
        radius2 = np.sum(y**2)
        shape = potential / radius2
        gradient_v = np.einsum('ijc,abc,jb->ia', commutator, STRUCTURE, y)
        gradient_f = gradient_v / radius2 - 2 * potential * y / radius2**2
        gradient_f2 = float(np.sum(gradient_f**2))
        result = []
        for s in grid:
            exponential = np.exp(s * h)
            product = exponential[:, None] * right
            lower = np.linalg.cholesky(product.conj().T @ product)
            inverse_upper = solve_triangular(lower.conj().T, np.eye(64), lower=False)
            frame = product @ inverse_upper
            log_norm = float(np.log(np.diag(lower).real).sum())
            yukawa = float(-0.5 * np.sum(h[:, None] * abs(frame)**2))
            argument = s * (h[:, None] - h[None, :]) / 2
            sinhc = np.ones_like(argument)
            mask = abs(argument) > 1e-7
            sinhc[mask] = np.sinh(argument[mask]) / argument[mask]
            sinhc[~mask] += argument[~mask]**2 / 6
            divided = s * np.exp(s * (h[:, None] + h[None, :]) / 2) * sinhc
            derivative = ((divided * rotated) @ right) @ inverse_upper
            parallel = frame.conj().T @ derivative
            metric = (0.5 * (np.sum(abs(derivative)**2) - np.sum(abs(parallel)**2))
                      + 0.25 * np.sum(abs(np.trace(parallel, axis1=1, axis2=2))**2))
            alpha_real = np.trace(parallel, axis1=1, axis2=2).real / 2
            cross = float(np.dot(gradient_f.ravel(), alpha_real))
            result.append([float(s), log_norm, yukawa, float(metric), potential,
                           0.0, shape, gradient_f2, cross])
        return result


def estimate(point, bootstrap=None, eta=0, control_variate=False):
    if bootstrap is not None:
        point = point[bootstrap]
    s = point[0, 0]
    logarithm = point[:, 1] + point[:, 5] - 2 * eta * point[:, 6]
    weight = np.exp(logarithm - logarithm.max())
    weight /= weight.sum()
    b = np.dot(weight, point[:, 2])
    metric = np.dot(weight, point[:, 3])
    kinetic = 18 + s * b / 2 + metric / 2
    kinetic += np.dot(weight, eta * point[:, 6]
                      + eta**2 * point[:, 7] / 2 - eta * point[:, 8])
    # Known base expectation is 216; subtract the zero-mean control variate.
    base_weight = np.exp(point[:, 5] - point[:, 5].max())
    base_weight /= base_weight.sum()
    raw_potential = np.dot(weight, point[:, 4])
    corrected_potential = 216 + raw_potential - np.dot(base_weight, point[:, 4])
    potential = corrected_potential if control_variate else raw_potential
    scale = (8 * potential / (np.sqrt(b * b + 32 * kinetic * potential) - b))**(2 / 3)
    energy = scale * kinetic + potential / scale**2 + b / np.sqrt(scale)
    raw_scale = (8 * raw_potential / (np.sqrt(b * b + 32 * kinetic * raw_potential) - b))**(2 / 3)
    raw_energy = raw_scale * kinetic + raw_potential / raw_scale**2 + b / np.sqrt(raw_scale)
    return np.array([kinetic, potential, b, scale, energy, 1 / np.sum(weight**2),
                     raw_potential, raw_energy, 1 / np.sum(base_weight**2)])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=256)
    parser.add_argument('--seed', type=int, default=6904)
    parser.add_argument('--grid', type=float, nargs='+', default=[0, .025, .05, .1, .15, .2, .3])
    parser.add_argument('--bootstrap', type=int, default=400)
    parser.add_argument('--proposal-variance', type=float, default=0.5)
    parser.add_argument('--shape-grid', type=float, nargs='+', default=[0])
    parser.add_argument('--control-variate', action='store_true')
    args = parser.parse_args()
    model = DressedSeed()
    rng = np.random.default_rng(args.seed)
    diagnostic_y = rng.normal(size=(9, 8)) / np.sqrt(2)
    small = model.point(diagnostic_y, [0, 1e-4])
    expected_second = 12 * np.sum(diagnostic_y[:6]**2)
    measured_second = small[1][1] / (2e-8)
    assert np.isclose(measured_second, expected_second, rtol=1e-5)
    assert abs(small[0][1]) < 1e-11 and abs(small[0][2]) < 1e-10
    assert small[0][3] == 0
    print(json.dumps({'kind': 'diagnostic', 'numpy': np.__version__, 'scipy': scipy.__version__,
                      'seed': args.seed, 'samples': args.samples, 'grid': args.grid,
                      'proposal_variance': args.proposal_variance,
                      'shape_grid': args.shape_grid, 'control_variate': args.control_variate,
                      'sample_field': ['s', 'log_norm', 'yukawa', 'metric', 'potential',
                                       'log_base_weight', 'shape', 'gradient_shape_squared',
                                       'gradient_shape_alpha_real'],
                      'second_moment_exact': expected_second,
                      'second_moment_determinant': measured_second}), flush=True)
    start = time.monotonic()
    records = []
    for sample in range(args.samples):
        y = rng.normal(size=(9, 8)) * np.sqrt(args.proposal_variance)
        point = model.point(y, args.grid)
        log_base = -(1 - 1 / (2 * args.proposal_variance)) * np.sum(y**2)
        for row in point:
            row[5] = float(log_base)
        records.append(point)
        print(json.dumps({'kind': 'sample', 'sample': sample, 'point': point}), flush=True)
    records = np.array(records)
    bootstrap = np.random.default_rng(args.seed + 1).integers(
        0, args.samples, size=(args.bootstrap, args.samples))
    for index, s in enumerate(args.grid):
        point = records[:, index]
        for eta in args.shape_grid:
            value = estimate(point, eta=eta, control_variate=args.control_variate)
            replica = np.array([estimate(point, row, eta, args.control_variate) for row in bootstrap])
            print(json.dumps({'kind': 'summary', 's': s, 'eta': eta,
                          'field': ['kinetic', 'potential', 'yukawa', 'omega', 'energy', 'ess',
                                    'raw_potential', 'raw_energy', 'base_ess'],
                          'value': value.tolist(), 'bootstrap_sd': replica.std(axis=0, ddof=1).tolist(),
                          'energy_percentile_95': np.percentile(replica[:, 4], [2.5, 97.5]).tolist(),
                          'elapsed_seconds': time.monotonic() - start}), flush=True)


if __name__ == '__main__':
    main()
