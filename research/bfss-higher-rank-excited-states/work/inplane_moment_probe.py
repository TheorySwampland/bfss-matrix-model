"""Exactly Gauss-constrained in-plane motion on real symmetric SU(3) colors.

X has four nonzero spatial rows. The odd momentum is D^{-1} K B, with K in
the kernel of the color commutator map; the even momentum supplies four
paired angular components. The complete angular spectrum is computed and
compared with F of its three smaller values. No moment pseudoinverse is used.
"""

import argparse
import json

import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import minimize

from anisotropic_shape_probe import radius_minimum
from moment_map_probe import STRUCTURE


PAIR = [(i, j) for i in range(4) for j in range(i + 1, 4)]
BASE = np.eye(8)[[6, 0, 2, 4]]
BRACKET = np.einsum('abc,ia,jb->ijc', STRUCTURE, BASE, BASE)
_, BRACKET_SINGULAR, RIGHT = np.linalg.svd(
    np.array([BRACKET[i, j] for i, j in PAIR]).T, full_matrices=False)
KERNEL = []
for vector in RIGHT[-3:]:
    matrix = np.zeros((4, 4))
    for value, (i, j) in zip(vector, PAIR):
        matrix[i, j], matrix[j, i] = value, -value
    KERNEL.append(matrix)
KERNEL = np.array(KERNEL)


class InplaneProblem:
    def __init__(self):
        self.best = None
        self.evaluations = 0

    def evaluate(self, variable, detail=False):
        self.evaluations += 1
        q = np.r_[np.exp(variable[:3]), 1.0]
        paired = np.r_[1.0, np.exp(variable[3:6])]
        generator = np.zeros((4, 4))
        for value, (i, j) in zip(variable[9:], PAIR):
            generator[i, j], generator[j, i] = value, -value
        rotation = expm(generator)
        frame = rotation @ BASE
        k_base = np.einsum('k,kij->ij', variable[6:9], KERNEL)
        k = rotation @ k_base @ rotation.T
        x = np.zeros((9, 8))
        p = np.zeros_like(x)
        x[::2][:4] = np.sqrt(q)[:, None] * frame
        p[::2][:4] = (k @ frame) / np.sqrt(q)[:, None]
        p[1::2] = paired[:, None] * frame / np.sqrt(q)[:, None]
        angular = x @ p.T - p @ x.T
        charge = np.linalg.svd(angular, compute_uv=False)[::2][:4]
        gauss = np.einsum('abc,ia,ib->c', STRUCTURE, x, p)
        comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, x, x)
        kinetic = np.sum(p**2) / 2
        potential = np.sum(comm**2) / 4
        scale = (kinetic / (2 * potential))**(1 / 6)
        energy = kinetic / scale**2 + potential * scale**4
        threshold, threshold_q, residual = radius_minimum(charge[1:])
        ratio = energy / threshold
        record = {
            'ratio': float(ratio), 'energy': float(energy), 'threshold': threshold,
            'charge': charge.tolist(), 'charge_over_second': (charge / charge[1]).tolist(),
            'gauss_residual': float(np.linalg.norm(gauss)),
            'q': (scale**2 * q).tolist(), 'paired_component': paired.tolist(),
            'kernel_coefficient': variable[6:9].tolist(),
            'rotation_generator': variable[9:].tolist(),
            'x': (scale * x).tolist(), 'p': (p / scale).tolist(),
            'threshold_q': threshold_q.tolist(), 'threshold_gradient_residual': residual,
            'evaluation': self.evaluations,
        }
        if self.best is None or ratio < self.best['ratio']:
            self.best = record
        return record if detail else ratio


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--maxiter', type=int, default=800)
    args = parser.parse_args()
    print(json.dumps({'kind': 'metadata', 'numpy': np.__version__,
                      'scipy': scipy.__version__, **vars(args),
                      'bracket_singular': BRACKET_SINGULAR.tolist(),
                      'bounds': {'log_radius_ratio': [-3, 3],
                                 'log_paired_component': [-3, 3],
                                 'kernel_coefficient': [-3, 3],
                                 'rotation_generator': [-float(np.pi), float(np.pi)]}}), flush=True)
    for name, paired, coefficients, rotation in [
        ('moderate_inplane_real_shape', [1, 1, .5, .2], [.3, .1, -.2], np.zeros(6)),
        ('large_inplane_rotated_shape', [1, .6, .3, .1], [.6, 0, .4], [.2, -.3, .1, .25, -.1, .15]),
    ]:
        initial = np.r_[np.zeros(3), np.log(paired[1:]), coefficients, rotation]
        problem = InplaneProblem()
        initial_detail = problem.evaluate(initial, detail=True)
        fit = minimize(problem.evaluate, initial, method='L-BFGS-B',
                       bounds=[(-3, 3)] * 9 + [(-np.pi, np.pi)] * 6,
                       options={'maxiter': args.maxiter, 'ftol': 1e-11,
                                'gtol': 1e-6, 'maxls': 40, 'maxfun': 30000})
        record = problem.evaluate(fit.x, detail=True)
        record.update({'kind': 'run', 'name': name, 'success': bool(fit.success),
                       'message': str(fit.message), 'iterations': int(fit.nit),
                       'initial': initial_detail, 'best': problem.best,
                       'optimizer_gradient_norm': float(np.linalg.norm(fit.jac))})
        print(json.dumps(record), flush=True)


if __name__ == '__main__':
    main()
