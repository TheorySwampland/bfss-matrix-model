"""Targeted local probe of 2 E_0 + c_34 at the (2,1,1) frame.

This is a local Hessian and quartic-direction diagnostic, not a global scan.
Run with uv run --with numpy --with scipy <this file>.
"""

import json

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize


def inner(a, b):
    return np.vdot(a, b).real


def bracket(a, b):
    return a @ b - b @ a


basis = []
for a in range(4):
    for b in range(a + 1, 4):
        x = np.zeros((4, 4), dtype=complex)
        x[a, b] = x[b, a] = 1 / np.sqrt(2)
        basis.append(x)
        y = np.zeros((4, 4), dtype=complex)
        y[a, b], y[b, a] = -1j / np.sqrt(2), 1j / np.sqrt(2)
        basis.append(y)
for k in range(1, 4):
    d = np.zeros(4)
    d[:k], d[k] = 1, -k
    basis.append(np.diag(d / np.sqrt(k * (k + 1))))
basis = np.array(basis)
frame = np.array([
    np.diag([1, 1, -1, -1]) / 2,
    np.diag([0, 0, 1, -1]) / np.sqrt(2),
    basis[0],
    basis[1],
])
coeff = np.einsum("iab,jba->ij", frame, basis).real.T
complement = null_space(coeff.T).T @ basis.reshape(15, 16)
complement = complement.reshape(11, 4, 4)
tangent = []
for i in range(4):
    for c in complement:
        direction = np.zeros_like(frame)
        direction[i] = c
        tangent.append(direction)
for i in range(4):
    for j in range(i + 1, 4):
        direction = np.zeros_like(frame)
        direction[i], direction[j] = frame[j] / np.sqrt(2), -frame[i] / np.sqrt(2)
        tangent.append(direction)
tangent = np.array(tangent)
pair = [(i, j, 1 if (i, j) == (2, 3) else 2)
        for i in range(4) for j in range(i + 1, 4)]


def objective(b):
    return sum(w * inner(bracket(b[i], b[j]), bracket(b[i], b[j]))
               for i, j, w in pair)


def second(d, e):
    value = 0
    for i, j, w in pair:
        c = bracket(frame[i], frame[j])
        dc = bracket(d[i], frame[j]) + bracket(frame[i], d[j])
        ec = bracket(e[i], frame[j]) + bracket(frame[i], e[j])
        dec = bracket(d[i], e[j]) + bracket(e[i], d[j])
        value += 2 * w * (inner(dc, ec) + inner(c, dec))
    value -= 4 * (inner(d[2], e[2]) + inner(d[3], e[3]))
    return value


hessian = np.array([[second(d, e) for e in tangent] for d in tangent])
eig, vec = np.linalg.eigh(hessian)
rounded, multiplicity = np.unique(np.round(eig, 8), return_counts=True)
kernel = np.einsum("ak,aibc->kibc", vec[:, abs(eig) < 1e-7], tangent)

# Polar retraction has an exact fourth-order expansion. For a Hessian-null
# tangent d, B(t)=(I+t*d) (Gram)^(-1/2), with row-frame convention.
def quartic(d):
    gram = np.einsum("iab,jba->ij", d, d).real
    series = [frame, d, -.5 * np.einsum("ij,jab->iab", gram, frame),
              -.5 * np.einsum("ij,jab->iab", gram, d),
              .375 * np.einsum("ij,jab->iab", gram @ gram, frame)]
    value = 0
    for i, j, w in pair:
        c = [sum((bracket(series[k][i], series[n-k][j])
                  for k in range(n+1)), np.zeros((4, 4), dtype=complex))
             for n in range(5)]
        value += w * sum(inner(c[k], c[4-k]) for k in range(5))
    return value


def quartic_coeff(x):
    norm = np.linalg.norm(x)
    if norm == 0:
        return 0
    return quartic(np.einsum("k,kibc->ibc", x / norm, kernel))


rng = np.random.default_rng(1401)
sample = []
for _ in range(3):
    result = minimize(quartic_coeff, rng.normal(size=len(kernel)),
                      method="BFGS", options={"maxiter": 150, "gtol": 1e-8})
    sample.append(float(result.fun))

print(json.dumps({
    "objective_at_frame": objective(frame),
    "hessian_spectrum": dict(zip(map(str, rounded.tolist()), multiplicity.tolist())),
    "kernel_dimension": len(kernel),
    "quartic_local_minima": sample,
    "scope": "Numerical local diagnostic only; no global lower-bound certificate.",
}, indent=2))
