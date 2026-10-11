"""Classical four-plane SU(3) rotator probe, not a BFSS eigenvalue solver.

Run with: uv run --with numpy --with scipy python <path-to-this-file>
The normalized color basis satisfies Tr(t_a t_b) = delta_ab.
Angular charges are fixed; energy is T + V_4 in the problem's g=1 units.
Rows retain unsuccessful searches because channel escape need not converge.
"""

import json

import numpy as np
from scipy.optimize import minimize


def basis(n):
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


b = basis(3)
pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
charge = np.ones(4)


def energy(x):
    v = x.reshape(4, 8)
    a = np.einsum('ia,amn->imn', v, b)
    value = np.sum(charge**2 * 0.5 / np.einsum('ia,ia->i', v, v))
    for i, j in pairs:
        comm = a[i] @ a[j] - a[j] @ a[i]
        value += 0.5 * np.vdot(comm, comm).real
    return value


def constraint(x):
    v = x.reshape(4, 8)
    return np.array([np.dot(v[i], v[j]) for i, j in pairs])


def gradient(x):
    v = x.reshape(4, 8)
    a = np.einsum('ia,amn->imn', v, b)
    norm = np.einsum('ia,ia->i', v, v)
    grad = -charge[:, None]**2 * v / norm[:, None]**2
    for i, j in pairs:
        comm = a[i] @ a[j] - a[j] @ a[i]
        gi = comm @ a[j] - a[j] @ comm
        gj = a[i] @ comm - comm @ a[i]
        grad[i] += np.einsum('amn,nm->a', b, gi).real
        grad[j] += np.einsum('amn,nm->a', b, gj).real
    return grad.ravel()


def constraint_gradient(x):
    v = x.reshape(4, 8)
    grad = np.zeros((6, 4, 8))
    for k, (i, j) in enumerate(pairs):
        grad[k, i] = v[j]
        grad[k, j] = v[i]
    return grad.reshape(6, 32)


def threshold(charge):
    def f(y):
        r = np.exp(y)
        return np.sum(charge**2 / (2 * r**2)) + sum(r[i]**2*r[j]**2 for i in range(3) for j in range(i+1, 3))
    result = minimize(f, np.zeros(3), method='BFGS', options={'gtol': 1e-10})
    return result.fun, np.exp(result.x)


rng = np.random.default_rng(69)
for charge_list in [[1,1,1,1], [1,1,1,.1], [1,1,1,.3], [1,1,1,.7], [3,1,1,1], [3,2,1,1], [10,1,1,1], [3,3,1,1], [3,3,3,1]]:
    charge = np.array(charge_list)
    eth, internal_r = threshold(charge[1:])
    for k in range(6):
        if k == 0:
            v0 = np.eye(8)[[7, 0, 1, 6]]
            v0 *= np.array([5, *internal_r])[:, None]
        else:
            q, _ = np.linalg.qr(rng.normal(size=(8, 4)))
            v0 = q.T
        result = minimize(energy, v0.ravel(), method='SLSQP', jac=gradient,
                          constraints={'type': 'eq', 'fun': constraint, 'jac': constraint_gradient},
                          options={'maxiter': 1500, 'ftol': 1e-10})
        v = result.x.reshape(4, 8)
        print(json.dumps({'charge': charge_list, 'sample': k, 'energy': result.fun,
                          'threshold': eth, 'ratio': result.fun / eth,
                          'success': bool(result.success),
                          'message': result.message,
                          'orthogonality_error': float(np.max(np.abs(constraint(result.x)))),
                          'radius': np.linalg.norm(v, axis=1).tolist()}), flush=True)
