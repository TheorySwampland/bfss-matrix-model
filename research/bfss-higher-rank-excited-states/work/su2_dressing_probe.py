"""Exact determinant-density sampling for a dressed SU(2) channel trial.

The finite-matrix form is exact; Monte Carlo integration is not certified.
Run with uv run --with numpy==2.5.4 --with scipy==1.18.1 python <script>.
"""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import argparse
import json
import time

import numpy as np
import scipy
from scipy.linalg import solve_triangular

from moment_map_probe import color_basis
from yukawa_dressing_probe import gamma_matrix


def positive_sqrt(matrix):
    value, vector = np.linalg.eigh(matrix)
    return (vector * np.sqrt(value)) @ vector.conj().T


def sample_polynomial(rng, alpha):
    """Sample |det(Z Z^t)^2|^2 exp(-alpha |Y|^2) exactly by rejection."""
    attempts = 0
    while True:
        attempts += 1
        gaussian = (rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))) / np.sqrt(2)
        root = positive_sqrt(gaussian @ gaussian.conj().T)
        frame = np.linalg.solve(root, gaussian)
        accept = abs(np.linalg.det(frame @ frame.T))**4
        if rng.random() < min(1, accept):
            break
    wishart_gaussian = (rng.normal(size=(2, 7)) + 1j * rng.normal(size=(2, 7))) / np.sqrt(2 * alpha)
    covariance = wishart_gaussian @ wishart_gaussian.conj().T
    z = positive_sqrt(covariance) @ frame
    y = np.empty((9, 3))
    y[0:4:2] = z.real
    y[1:4:2] = z.imag
    y[4:] = rng.normal(size=(5, 3)) / np.sqrt(2 * alpha)
    return y, attempts


class SU2Seed:
    def __init__(self):
        basis = color_basis(2)
        self.structure = np.array([
            [[(-1j * np.trace((a @ b - b @ a) @ c)).real for c in basis]
             for b in basis] for a in basis])
        gamma = gamma_matrix()
        plane = [gamma[2 * j] @ gamma[2 * j + 1] for j in range(3)]
        complex_structure = (sum(plane) + plane[0] @ plane[1] @ plane[2]) / 2
        value, vector = np.linalg.eigh(1j * complex_structure)
        self.u = np.kron(np.eye(3), vector[:, value < 0])
        self.h_basis = np.array([1j * np.kron(self.structure[a], gamma[i])
                                 for i in range(9) for a in range(3)])

    def point(self, y, grid, alpha):
        h, eigenvector = np.linalg.eigh(np.einsum('a,aij->ij', y.ravel(), self.h_basis))
        right = eigenvector.conj().T @ self.u.conj()
        rotated = eigenvector.conj().T @ self.h_basis @ eigenvector
        commutator = np.einsum('abc,ia,jb->ijc', self.structure, y, y)
        potential = float(np.sum(commutator**2) / 4)
        radius2 = np.sum(y**2)
        shape = potential / radius2
        gradient_v = np.einsum('ijc,abc,jb->ia', commutator, self.structure, y)
        gradient_f = gradient_v / radius2 - 2 * potential * y / radius2**2
        z = y[0:4:2] + 1j * y[1:4:2]
        complex_gradient = 4 * np.linalg.solve(z @ z.T, z)
        polynomial_gradient = np.zeros((9, 3), complex)
        polynomial_gradient[0:4:2] = complex_gradient
        polynomial_gradient[1:4:2] = 1j * complex_gradient
        result = []
        for s in grid:
            product = np.exp(s * h[:, None]) * right
            lower = np.linalg.cholesky(product.conj().T @ product)
            inverse_upper = solve_triangular(lower.conj().T, np.eye(24), lower=False)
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
            trace = np.trace(parallel, axis1=1, axis2=2)
            alpha_vector = trace.conj() / 2
            metric = (0.5 * (np.sum(abs(derivative)**2) - np.sum(abs(parallel)**2))
                      + 0.25 * np.sum(abs(trace)**2))
            berry = np.dot(polynomial_gradient.imag.ravel(), alpha_vector.imag)
            cross = np.dot(gradient_f.ravel(), alpha_vector.real)
            result.append([float(s), log_norm, yukawa, float(metric), potential,
                           float(-(1 - alpha) * radius2), float(shape),
                           float(np.sum(gradient_f**2)), float(cross), float(berry)])
        return result


def estimate(point, eta, index=None):
    if index is not None:
        point = point[index]
    s = point[0, 0]
    logarithm = point[:, 1] + point[:, 5] - 2 * eta * point[:, 6]
    weight = np.exp(logarithm - logarithm.max())
    weight /= weight.sum()
    b = np.dot(weight, point[:, 2])
    potential = np.dot(weight, point[:, 4])
    kinetic = 10.75 + s * b / 2 + np.dot(weight, point[:, 3] / 2 + point[:, 9]
                + eta * point[:, 6] + eta**2 * point[:, 7] / 2 - eta * point[:, 8])
    width = (8 * potential / (np.sqrt(b * b + 32 * kinetic * potential) - b))**(2 / 3)
    energy = width * kinetic + potential / width**2 + b / np.sqrt(width)
    return np.array([kinetic, potential, b, width, energy, 1 / np.sum(weight**2),
                     np.dot(weight, point[:, 9])])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=4096)
    parser.add_argument('--seed', type=int, default=6908)
    parser.add_argument('--grid', type=float, nargs='+', default=[0, .1, .2, .3, .4])
    parser.add_argument('--shape-grid', type=float, nargs='+', default=[0])
    parser.add_argument('--proposal-alpha', type=float, default=.75)
    parser.add_argument('--bootstrap', type=int, default=400)
    args = parser.parse_args()
    model = SU2Seed()
    rng = np.random.default_rng(args.seed)
    y = rng.normal(size=(9, 3)) / np.sqrt(2)
    small = model.point(y, [0, 1e-4], 1)
    expected = 8 * np.sum(y[:6]**2)
    measured = small[1][1] / (2e-8)
    assert np.isclose(measured, expected, rtol=1e-5)
    assert abs(small[0][1]) < 1e-11 and abs(small[0][2]) < 1e-10
    assert small[0][3] == 0 and small[0][9] == 0
    print(json.dumps({'kind': 'metadata', 'numpy': np.__version__, 'scipy': scipy.__version__,
                      'seed': args.seed, 'samples': args.samples, 'grid': args.grid,
                      'shape_grid': args.shape_grid, 'proposal_alpha': args.proposal_alpha,
                      'second_moment_exact': expected, 'second_moment_determinant': measured,
                      'sample_field': ['s', 'log_norm', 'yukawa', 'metric', 'potential',
                                       'log_base_weight', 'shape', 'gradient_shape_squared',
                                       'gradient_shape_alpha_real', 'polynomial_berry']}), flush=True)
    records = []
    moments = []
    attempts = 0
    start = time.monotonic()
    for sample in range(args.samples):
        y, count = sample_polynomial(rng, args.proposal_alpha)
        attempts += count
        point = model.point(y, args.grid, args.proposal_alpha)
        records.append(point)
        moments.append([np.sum(y**2), np.sum(y[:4]**2), point[0][4]])
        print(json.dumps({'kind': 'sample', 'sample': sample, 'point': point}), flush=True)
    moments = np.array(moments)
    print(json.dumps({'kind': 'sampler_diagnostic', 'acceptance': args.samples / attempts,
                      'mean': moments.mean(axis=0).tolist(),
                      'standard_error': (moments.std(axis=0, ddof=1) / np.sqrt(args.samples)).tolist(),
                      'exact': [21.5 / args.proposal_alpha, 14 / args.proposal_alpha,
                                134 / args.proposal_alpha**2]}), flush=True)
    bootstrap = np.random.default_rng(args.seed + 1).integers(
        0, args.samples, size=(args.bootstrap, args.samples))
    records = np.array(records)
    for position, s in enumerate(args.grid):
        for eta in args.shape_grid:
            point = records[:, position]
            value = estimate(point, eta)
            replica = np.array([estimate(point, eta, index) for index in bootstrap])
            print(json.dumps({'kind': 'summary', 's': s, 'eta': eta,
                              'field': ['kinetic', 'potential', 'yukawa', 'omega', 'energy',
                                        'ess', 'polynomial_berry'], 'value': value.tolist(),
                              'bootstrap_sd': replica.std(axis=0, ddof=1).tolist(),
                              'energy_percentile_95': np.percentile(replica[:, 4], [2.5, 97.5]).tolist(),
                              'elapsed_seconds': time.monotonic() - start}), flush=True)


if __name__ == '__main__':
    main()
