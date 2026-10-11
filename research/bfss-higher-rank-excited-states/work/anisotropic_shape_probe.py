"""Focused SU(3) color-shape/anisotropy search against the exact classical F.

The angular spectrum is (1, 1, t, u), 0 < u <= t <= 1. Four trace-orthogonal
color matrices supply paired coordinate/momentum planes and exact Gauss law.
The objective is E/F(1,t,u); all starts and final coordinates are retained.
This is neither a global minimization nor a quantum eigenvalue computation.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize

from moment_map_probe import BASIS, STRUCTURE


PAIR = [(i, j) for i in range(4) for j in range(i + 1, 4)]


def radius_minimum(charge, coupling=None):
    """Convex log-radius minimization, retaining the actual optimizer residual."""
    charge = np.asarray(charge, float)
    n = len(charge)
    if coupling is None:
        coupling = np.ones((n, n)) - np.eye(n)

    def objective(logq):
        q = np.exp(logq)
        kinetic = charge**2 / (2 * q)
        interaction = q * (coupling @ q)
        value = np.sum(kinetic) + np.sum(interaction) / 2
        gradient = -kinetic + interaction
        return value, gradient

    fit = minimize(objective, np.zeros(n), jac=True, method='L-BFGS-B',
                   bounds=[(-18, np.log(400))] * n,
                   options={'ftol': 1e-14, 'gtol': 2e-11, 'maxiter': 300})
    q = np.exp(fit.x)
    return float(fit.fun), q, float(np.linalg.norm(objective(fit.x)[1]))


class ShapeProblem:
    def __init__(self):
        self.last_weights = None
        self.last_threshold = None

    def threshold(self, weights):
        key = tuple(weights)
        if key != self.last_weights:
            value, q, residual = radius_minimum(weights)
            self.last_threshold = (value, weights / q, q, residual)
            self.last_weights = key
        return self.last_threshold

    def energy(self, flat, detail=False):
        frame = flat[:32].reshape(4, 8)
        charge = np.array([1.0, 1.0, *flat[32:]])
        norm = np.sum(frame**2, axis=1)
        if np.min(norm) < 1e-14:
            raise ValueError('A color direction has numerically zero norm')
        comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, frame, frame)
        kinetic = np.sum(charge**2 / (2 * norm))
        potential = np.sum(comm**2) / 4
        value = kinetic + potential
        gradient = -charge[:, None]**2 * frame / norm[:, None]**2
        gradient += np.einsum('ijc,abc,jb->ia', comm, STRUCTURE, frame)
        derivative = np.r_[gradient.ravel(), charge[2:] / norm[2:]]
        threshold, threshold_gradient, q, residual = self.threshold(charge[1:])
        ratio_gradient = derivative / threshold
        ratio_gradient[32:] -= value * threshold_gradient[1:] / threshold**2
        if not detail:
            return value / threshold, ratio_gradient
        mat = np.einsum('ia,amn->imn', frame, BASIS)
        return {
            'energy': float(value), 'threshold': threshold,
            'ratio': float(value / threshold), 'kinetic': float(kinetic),
            'potential': float(potential), 'charge': charge.tolist(),
            'radius': np.sqrt(norm).tolist(), 'frame': frame.tolist(),
            'commutator_norm_squared': np.sum(comm**2, axis=2).tolist(),
            'orthogonality_error': float(np.max(np.abs(constraint(flat)))),
            'threshold_q': q.tolist(), 'threshold_gradient_residual': residual,
            'largest_matrix_eigenvalue': float(np.max(np.abs(np.linalg.eigvalsh(mat)))),
            'ratio_gradient_norm': float(np.linalg.norm(ratio_gradient)),
        }


def constraint(flat):
    frame = flat[:32].reshape(4, 8)
    return np.array([frame[i] @ frame[j] for i, j in PAIR])


def constraint_gradient(flat):
    frame = flat[:32].reshape(4, 8)
    gradient = np.zeros((6, 34))
    for k, (i, j) in enumerate(PAIR):
        gradient[k, 8 * i:8 * (i + 1)] = frame[j]
        gradient[k, 8 * j:8 * (j + 1)] = frame[i]
    return gradient


def order(flat):
    return flat[32] - flat[33]


def order_gradient(flat):
    result = np.zeros(34)
    result[32], result[33] = 1, -1
    return result


def prepare_frame(frame, charge):
    comm = np.einsum('abc,ia,jb->ijc', STRUCTURE, frame, frame)
    coupling = np.sum(comm**2, axis=2) / 2
    _, q, _ = radius_minimum(charge, coupling)
    return np.r_[(np.sqrt(q)[:, None] * frame).ravel(), charge[2:]]


def starts():
    basis = np.eye(8)
    # Nonlinear branch of the finite-overlap channel Hessian instability.
    # Unequal root mixing angles leave the previously exhausted family.
    charge = np.array([1, 1, .65, .25])
    _, internal_q, _ = radius_minimum(charge[1:])
    theta, phi = .3, .3 * internal_q[0] / internal_q[1]
    frame = np.array([basis[7],
                      np.cos(theta) * basis[0] + np.sin(theta) * basis[4],
                      np.cos(phi) * basis[1] + np.sin(phi) * basis[5],
                      basis[6]])
    yield 'unequal_root_angle_instability', frame, charge
    # Two commuting directions plus two DIFFERENT roots. This is outside the
    # exhausted equal-mixture real/imaginary root-pair family.
    yield 'two_cartan_distinct_real_root', basis[[6, 7, 0, 4]], [1, 1, .15, .04]
    # A triangular real-root cycle, supplemented by one Cartan direction.
    yield 'real_root_cycle', basis[[0, 2, 4, 7]], [1, 1, .5, .2]
    # Two complex root planes sharing a color index.
    yield 'two_complex_root_plane', basis[[0, 1, 2, 3]], [1, 1, .6, .25]
    # Continue the known finite equal-four color span into anisotropy; this is
    # a shape continuation, not an additional equal-four random start.
    records = [json.loads(line) for line in Path(__file__).with_name(
        'moment-map-result.jsonl').read_text().splitlines()]
    record = min((row for row in records if row.get('kind') == 'run'),
                 key=lambda row: row['energy'])
    _, _, vt = np.linalg.svd(np.array(record['x']), full_matrices=False)
    yield 'finite_well_continuation', vt[:4], [1, 1, .85, .55]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--maxiter', type=int, default=1800)
    args = parser.parse_args()
    print(json.dumps({'kind': 'metadata', 'numpy': np.__version__,
                      'scipy': scipy.__version__, **vars(args),
                      'coefficient_bound': 20, 't_bounds': [.02, 1],
                      'u_bounds': [.005, 1],
                      'objective': 'E(1,1,t,u)/F(1,t,u)'}), flush=True)
    for name, frame, charge in starts():
        problem = ShapeProblem()
        initial = prepare_frame(frame, np.array(charge))
        initial_detail = problem.energy(initial, detail=True)
        try:
            fit = minimize(problem.energy, initial, jac=True, method='SLSQP',
                           constraints=[
                               {'type': 'eq', 'fun': constraint,
                                'jac': constraint_gradient},
                               {'type': 'ineq', 'fun': order,
                                'jac': order_gradient}],
                           bounds=[(-20, 20)] * 32 + [(.02, 1), (.005, 1)],
                           options={'maxiter': args.maxiter, 'ftol': 2e-11})
            detail = problem.energy(fit.x, detail=True)
            detail.update({'kind': 'run', 'name': name, 'initial': initial_detail,
                           'success': bool(fit.success), 'message': str(fit.message),
                           'iterations': int(fit.nit), 'evaluations': int(fit.nfev),
                           'coefficient_cap_active': bool(np.max(np.abs(fit.x[:32])) > 19.999)})
        except (ValueError, np.linalg.LinAlgError) as error:
            detail = {'kind': 'failure', 'name': name, 'initial': initial_detail,
                      'error': str(error)}
        print(json.dumps(detail), flush=True)


if __name__ == '__main__':
    main()
