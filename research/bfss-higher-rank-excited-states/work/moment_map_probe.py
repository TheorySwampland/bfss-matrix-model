"""Classical SU(3) constrained-energy search on all nine spatial matrices.

This is not a quantum eigenvalue calculation. It minimizes kinetic energy
exactly at fixed X, angular momentum, and zero Gauss moment, then searches X.
Run with uv run --with numpy --with scipy python <script> [--starts 8].
"""

import argparse
import json

import numpy as np
import scipy
from scipy.optimize import minimize


def color_basis(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex)
            a[i, j] = a[j, i] = 1 / np.sqrt(2)
            out.append(a)
            a = np.zeros((n, n), complex)
            a[i, j], a[j, i] = -1j / np.sqrt(2), 1j / np.sqrt(2)
            out.append(a)
    for k in range(1, n):
        a = np.zeros((n, n), complex)
        a[np.arange(k), np.arange(k)] = 1 / np.sqrt(k * (k + 1))
        a[k, k] = -k / np.sqrt(k * (k + 1))
        out.append(a)
    return np.array(out)


BASIS = color_basis(3)
STRUCTURE = np.array([
    [[(-1j * np.trace((a @ b - b @ a) @ c)).real for c in BASIS]
     for b in BASIS] for a in BASIS
])
SPATIAL_PAIR = [(i, j) for i in range(9) for j in range(i + 1, 9)]


class FixedMoment:
    def __init__(self, charge):
        self.charge = np.array(charge, dtype=float)
        self.target = np.zeros(44)
        for a, value in enumerate(self.charge):
            self.target[SPATIAL_PAIR.index((2 * a, 2 * a + 1))] = value

    def matrix(self, x):
        rows = np.zeros((44, 9, 8))
        for k, (i, j) in enumerate(SPATIAL_PAIR):
            rows[k, j] = x[i]
            rows[k, i] = -x[j]
        rows[36:] = np.einsum('abc,ia->cib', STRUCTURE, x)
        return rows.reshape(44, 72)

    def evaluate(self, flat, detail=False):
        x = flat.reshape(9, 8)
        matrix = self.matrix(x)
        u, s, vt = np.linalg.svd(matrix, full_matrices=False)
        active = s > 1e-11 * s[0]
        component = u.T @ self.target
        inverse = np.zeros_like(s)
        inverse[active] = 1 / s[active]
        multiplier = u @ (component * inverse**2)
        p = (vt.T @ (component * inverse)).reshape(9, 8)
        residual = matrix @ p.ravel() - self.target
        if np.linalg.norm(residual) > 1e-6:
            raise ValueError('Angular/Gauss target outside numerical moment-map range')
        kinetic = 0.5 * np.sum(p**2)
        comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, x, x)
        potential = 0.25 * np.sum(comm**2)
        scale = (kinetic / (2 * potential)) ** (1 / 6)
        energy = kinetic / scale**2 + potential * scale**4

        omega = np.zeros((9, 9))
        for k, (i, j) in enumerate(SPATIAL_PAIR):
            omega[i, j] = multiplier[k]
            omega[j, i] = -multiplier[k]
        kinetic_gradient = -omega @ p - np.einsum(
            'c,abc,ib->ia', multiplier[36:], STRUCTURE, p
        )
        potential_gradient = np.einsum('ijc,abc,jb->ia', comm, STRUCTURE, x)
        gradient = kinetic_gradient / scale**2 + potential_gradient * scale**4
        if not detail:
            return energy, gradient.ravel()
        return {
            'energy': float(energy),
            'kinetic': float(kinetic / scale**2),
            'potential': float(potential * scale**4),
            'moment_residual': float(np.linalg.norm(residual)),
            'gauss_residual': float(np.linalg.norm(residual[36:])),
            'moment_rank': int(np.sum(active)),
            'moment_singular_ratio': float(s[-1] / s[0]),
            'gradient_norm': float(np.linalg.norm(gradient)),
            'x_singular_value': np.linalg.svd(scale * x, compute_uv=False).tolist(),
            'x': (scale * x).tolist(),
            'p': (p / scale).tolist(),
        }


def diagnostic(problem, rng):
    x = rng.normal(size=72)
    direction = rng.normal(size=72)
    direction /= np.linalg.norm(direction)
    energy, grad = problem.evaluate(x)
    step = 1e-5
    difference = (problem.evaluate(x + step * direction)[0]
                  - problem.evaluate(x - step * direction)[0]) / (2 * step)
    analytic = np.dot(grad, direction)
    if not np.isclose(difference, analytic, rtol=3e-5, atol=3e-7):
        raise AssertionError((difference, analytic))
    # Explicit SU(2)+U(1) four-plane frame: the fourth color direction commutes.
    frame = np.zeros((9, 8))
    frame[0, 7] = 3
    frame[2, 0] = frame[4, 1] = frame[6, 6] = 1
    expected_kinetic = 0.5 * (problem.charge[0]**2 / 9
                            + np.sum(problem.charge[1:]**2))
    expected_potential = 3.0
    expected_scale = (expected_kinetic / (2 * expected_potential))**(1 / 6)
    expected = (expected_kinetic / expected_scale**2
                + expected_potential * expected_scale**4)
    actual = problem.evaluate(frame.ravel(), detail=True)
    if not np.isclose(actual['energy'], expected, rtol=1e-10, atol=1e-10):
        raise AssertionError((actual['energy'], expected))
    return {'kind': 'diagnostic', 'directional_gradient': float(analytic),
            'finite_difference': float(difference), 'known_frame_energy': expected,
            'known_frame_moment_residual': actual['moment_residual']}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--starts', type=int, default=8)
    parser.add_argument('--seed', type=int, default=6902)
    parser.add_argument('--maxiter', type=int, default=1200)
    parser.add_argument('--charge', type=float, nargs=4, default=[1, 1, 1, 1])
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    problem = FixedMoment(args.charge)
    print(json.dumps({'kind': 'metadata', 'numpy': np.__version__,
                      'scipy': scipy.__version__, **vars(args)}), flush=True)
    print(json.dumps(diagnostic(problem, rng)), flush=True)
    for sample in range(args.starts):
        x = rng.normal(size=(9, 8))
        x /= np.linalg.norm(x)
        try:
            result = minimize(problem.evaluate, x.ravel(), jac=True, method='L-BFGS-B',
                              options={'maxiter': args.maxiter, 'ftol': 2e-12,
                                       'gtol': 2e-8, 'maxls': 40})
            record = problem.evaluate(result.x, detail=True)
            record.update({'kind': 'run', 'sample': sample,
                           'success': bool(result.success), 'message': str(result.message),
                           'iteration': int(result.nit), 'evaluation': int(result.nfev)})
        except (ValueError, np.linalg.LinAlgError) as error:
            record = {'kind': 'failure', 'sample': sample, 'error': str(error)}
        print(json.dumps(record), flush=True)


if __name__ == '__main__':
    main()
