"""Focused full-moment continuation allowing in-plane color motion.

The angular spectrum is (a,1,t,t*v), with a>=1 and 0<t,v<=1. Unlike the
paired-frame probe, a is varied: monotonicity of the full SU(3) constrained
minimum in its largest angular value has not been established.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize

from anisotropic_shape_probe import radius_minimum
from moment_map_probe import FixedMoment, SPATIAL_PAIR, STRUCTURE


ANGULAR_INDEX = [SPATIAL_PAIR.index((2 * i, 2 * i + 1)) for i in range(4)]


class FullProblem:
    def __init__(self):
        self.best = None
        self.last = None
        self.evaluations = 0

    def evaluate(self, flat, detail=False):
        self.evaluations += 1
        x = flat[:72].reshape(9, 8)
        a, t, v = flat[72:]
        charge = np.array([a, 1, t, t * v])
        problem = FixedMoment(charge)
        matrix = problem.matrix(x)
        left, singular, right = np.linalg.svd(matrix, full_matrices=False)
        active = singular > 1e-11 * singular[0]
        component = left.T @ problem.target
        inverse = np.zeros_like(singular)
        inverse[active] = 1 / singular[active]
        eta = left @ (component * inverse**2)
        p = (right.T @ (component * inverse)).reshape(9, 8)
        residual = matrix @ p.ravel() - problem.target
        if np.linalg.norm(residual) > 1e-6:
            raise ValueError('Angular/Gauss target outside numerical moment-map range')
        kinetic = np.sum(p**2) / 2
        comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, x, x)
        potential = np.sum(comm**2) / 4
        scale = (kinetic / (2 * potential))**(1 / 6)
        energy = kinetic / scale**2 + potential * scale**4
        omega = np.zeros((9, 9))
        for k, (i, j) in enumerate(SPATIAL_PAIR):
            omega[i, j], omega[j, i] = eta[k], -eta[k]
        kinetic_gradient = -omega @ p - np.einsum(
            'c,abc,ib->ia', eta[36:], STRUCTURE, p)
        potential_gradient = np.einsum('ijc,abc,jb->ia', comm, STRUCTURE, x)
        gradient = kinetic_gradient / scale**2 + potential_gradient * scale**4
        charge_derivative = eta[ANGULAR_INDEX] / scale**2
        threshold, q, threshold_residual = radius_minimum(charge[1:])
        threshold_derivative = charge[1:] / q
        extra = np.array([charge_derivative[0],
                          charge_derivative[2] + v * charge_derivative[3],
                          t * charge_derivative[3]])
        denominator_extra = np.array([0,
                                      threshold_derivative[1] + v * threshold_derivative[2],
                                      t * threshold_derivative[2]])
        ratio = energy / threshold
        ratio_gradient = np.r_[gradient.ravel() / threshold,
                               extra / threshold - energy * denominator_extra / threshold**2]
        record = {
            'energy': float(energy), 'threshold': threshold, 'ratio': float(ratio),
            'charge': charge.tolist(), 'kinetic': float(kinetic / scale**2),
            'potential': float(potential * scale**4),
            'moment_residual': float(np.linalg.norm(residual)),
            'gauss_residual': float(np.linalg.norm(residual[36:])),
            'moment_rank': int(np.sum(active)),
            'moment_singular_ratio': float(singular[-1] / singular[0]),
            'x_singular_value': np.linalg.svd(scale * x, compute_uv=False).tolist(),
            'x': (scale * x).tolist(), 'p': (p / scale).tolist(),
            'gradient_norm': float(np.linalg.norm(ratio_gradient)),
            'threshold_gradient_residual': threshold_residual,
            'evaluation': self.evaluations,
        }
        self.last = record
        if self.best is None or ratio < self.best['ratio']:
            self.best = record
        return record if detail else (ratio, ratio_gradient)


def spatial_graph(frame, charge, strength):
    """A graph compatible to first order with a color commutator-kernel form."""
    comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, frame, frame)
    pair = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    bracket = np.array([comm[i, j] for i, j in pair]).T
    _, singular, right = np.linalg.svd(bracket, full_matrices=False)
    # Two lowest singular directions are selected, also for the approximate
    # finite-well frame whose exact zero singular values have numerical error.
    kernel = right[-2:]
    form = kernel[1, 0] * kernel[0] - kernel[0, 0] * kernel[1]
    form /= np.linalg.norm(form)
    sym = np.zeros((4, 4))
    for coefficient, (i, j) in zip(form, pair):
        denominator = charge[i] / charge[j] - charge[j] / charge[i]
        if abs(denominator) > 1e-10:
            sym[i, j] = sym[j, i] = strength * coefficient / denominator
    graph = sym @ np.diag(1 / charge)
    spatial = np.zeros((9, 4))
    spatial[::2][:4] = np.eye(4)
    spatial[1::2] = graph
    spatial, _ = np.linalg.qr(spatial)
    return spatial @ frame, singular.tolist()


def starts(seed):
    rng = np.random.default_rng(seed)
    rows = [json.loads(line) for line in Path(__file__).with_name(
        'anisotropic-shape-result.jsonl').read_text().splitlines()]
    well = next(row for row in rows if row.get('name') == 'finite_well_continuation')
    well_frame = np.array(well['frame']) / np.array(well['radius'])[:, None]
    real_frame = np.eye(8)[[6, 0, 2, 4]]
    for name, frame, charge, strength in [
        ('finite_well_commutator_kernel', well_frame, [1, 1, .7, .3], .3),
        ('real_symmetric_commutator_kernel', real_frame, [1, 1, .5, .2], .35),
        ('strongly_anisotropic_real_shape', real_frame, [1.3, 1, .2, .04], .2),
    ]:
        charge = np.array(charge)
        x, singular = spatial_graph(frame, charge, strength)
        x += .025 * rng.normal(size=x.shape)
        x /= np.linalg.norm(x)
        yield name, np.r_[x.ravel(), charge[0], charge[2], charge[3] / charge[2]], singular


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--maxiter', type=int, default=1800)
    parser.add_argument('--seed', type=int, default=6904)
    args = parser.parse_args()
    print(json.dumps({'kind': 'metadata', 'numpy': np.__version__,
                      'scipy': scipy.__version__, **vars(args),
                      'angular_parameter_bounds': [[1, 4], [.025, 1], [.025, 1]],
                      'moment_relative_svd_cutoff': 1e-11,
                      'moment_residual_rejection': 1e-6}), flush=True)
    for name, initial, bracket_singular in starts(args.seed):
        problem = FullProblem()
        initial_detail = problem.evaluate(initial, detail=True)
        try:
            fit = minimize(problem.evaluate, initial, jac=True, method='L-BFGS-B',
                           bounds=[(None, None)] * 72 + [(1, 4), (.025, 1), (.025, 1)],
                           options={'maxiter': args.maxiter, 'ftol': 2e-12,
                                    'gtol': 2e-8, 'maxls': 40})
            result = problem.evaluate(fit.x, detail=True)
            result.update({'kind': 'run', 'name': name, 'success': bool(fit.success),
                           'message': str(fit.message), 'iterations': int(fit.nit),
                           'initial': initial_detail, 'best': problem.best,
                           'initial_bracket_singular': bracket_singular})
        except (ValueError, np.linalg.LinAlgError) as error:
            result = {'kind': 'failure', 'name': name, 'error': str(error),
                      'initial': initial_detail, 'best': problem.best,
                      'last': problem.last, 'initial_bracket_singular': bracket_singular}
        print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
