"""SU(4) paired four-plane classical search; not a quantum eigenvalue solver.

Run: uv run --with numpy --with scipy python <path-to-this-file>
The trace-orthogonal color ansatz satisfies the full classical Gauss law.
No local minimum is a certificate of the global constrained infimum.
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


COLOR = basis(4)
PAIR = [(i, j) for i in range(4) for j in range(i + 1, 4)]


def energy_gradient(x, charge):
    v = x.reshape(4, 15)
    a = np.einsum("ia,amn->imn", v, COLOR)
    norm = np.einsum("ia,ia->i", v, v)
    value = np.sum(charge**2 / (2 * norm))
    grad = -charge[:, None]**2 * v / norm[:, None]**2
    for i, j in PAIR:
        comm = a[i] @ a[j] - a[j] @ a[i]
        value += 0.5 * np.vdot(comm, comm).real
        gi = comm @ a[j] - a[j] @ comm
        gj = a[i] @ comm - comm @ a[i]
        grad[i] += np.einsum("amn,nm->a", COLOR, gi).real
        grad[j] += np.einsum("amn,nm->a", COLOR, gj).real
    return value, grad.ravel()


def constraint(x):
    v = x.reshape(4, 15)
    return np.array([np.dot(v[i], v[j]) for i, j in PAIR])


def constraint_gradient(x):
    v = x.reshape(4, 15)
    grad = np.zeros((6, 4, 15))
    for k, (i, j) in enumerate(PAIR):
        grad[k, i] = v[j]
        grad[k, j] = v[i]
    return grad.reshape(6, 60)


def encode(a):
    return np.einsum("amn,inm->ia", COLOR, a).real


def channel_seed(charge):
    # First two axes commute with the upper-left SU(2) and each other.
    h1 = np.diag([0, 0, 1, -1]) / np.sqrt(2)
    h2 = np.diag([1, 1, -1, -1]) / 2
    u, v = charge[2:]
    q3 = (u**4 / (2 * v**2))**(1 / 3)
    q4 = (v**4 / (2 * u**2))**(1 / 3)
    return encode(np.array([4 * h1, 4 * h2,
                            np.sqrt(q3) * COLOR[0],
                            np.sqrt(q4) * COLOR[1]]))


def main():
    rng = np.random.default_rng(690412)
    for charge_list in ([1, 1, 1, 1], [2, 2, 1, 1], [2, 1, 1, .5]):
        charge = np.array(charge_list, dtype=float)
        threshold = 3 * (charge[2] * charge[3] / 2)**(2 / 3)
        for sample in range(5):
            if sample == 0:
                initial = channel_seed(charge)
            else:
                q, _ = np.linalg.qr(rng.normal(size=(15, 4)))
                initial = q.T * charge[:, None]**(1 / 3)
            result = minimize(
                energy_gradient, initial.ravel(), args=(charge,), jac=True,
                method="SLSQP",
                constraints={"type": "eq", "fun": constraint,
                             "jac": constraint_gradient},
                options={"maxiter": 2000, "ftol": 1e-10},
            )
            final = result.x.reshape(4, 15)
            # Evaluate the actual full angular matrix, not only its Cartan entries.
            xcoord = np.zeros((9, 15))
            pcoord = np.zeros((9, 15))
            xcoord[0:8:2] = final
            pcoord[1:8:2] = charge[:, None] * final / np.sum(final**2, axis=1)[:, None]
            angular = xcoord @ pcoord.T - pcoord @ xcoord.T
            angular_value = np.linalg.svd(angular, compute_uv=False)[0:8:2]
            print(json.dumps({
                "charge": charge_list, "sample": sample,
                "start": "channel" if sample == 0 else "random",
                "energy": float(result.fun), "classical_threshold": float(threshold),
                "ratio": float(result.fun / threshold),
                "success": bool(result.success), "message": result.message,
                "iteration": result.nit,
                "orthogonality_error": float(np.max(np.abs(constraint(result.x)))),
                "angular_error": float(np.max(np.abs(angular_value - charge))),
                "radius": np.linalg.norm(final, axis=1).tolist(),
            }), flush=True)


if __name__ == "__main__":
    main()
