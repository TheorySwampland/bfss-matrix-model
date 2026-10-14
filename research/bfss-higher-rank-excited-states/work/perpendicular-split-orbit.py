"""Batch041: exact split-orbit identities and full one-particle fermion transport.

Run: uv run --with sympy --with numpy --with scipy python <this-file>
The matrix spectrum below is numerical; the scalar transport multiplier and
the bosonic polynomial identities are derived exactly in the companion note.
"""

import json

import numpy as np
import sympy as sp
from scipy.special import gamma


def comm(a, b):
    return a * b - b * a


def matrix_unit(i, j):
    a = sp.zeros(3)
    a[i, j] = 1
    return a


pairs = [(1, 2), (2, 0), (0, 1)]
C = [matrix_unit(i, j) + matrix_unit(j, i) for i, j in pairs]
T = [-sp.I * (matrix_unit(i, j) - matrix_unit(j, i)) for i, j in pairs]
x, y, u, v = sp.symbols("x y u v", real=True)
X = [x * a for a in T] + [y * a for a in C]
forces = [sum((comm(b, comm(b, a)) for b in X), sp.zeros(3)) for a in X]
expected = [(2 * x**3 + 6 * x * y**2) * a for a in T]
expected += [(2 * y**3 + 6 * x**2 * y) * a for a in C]
assert all(sp.simplify(a - b) == sp.zeros(3) for a, b in zip(forces, expected))
potential = sp.expand(-sum(sp.trace(comm(X[i], X[j])**2)
                          for i in range(6) for j in range(i)) / 2)
split_potential = sp.expand(potential.subs({x: (u + v) / 2, y: (u - v) / 2}))
assert split_potential == sp.Rational(3, 2) * (u**4 + v**4)

# A trace-orthonormal Hermitian color basis; all ad_R matrices are real skew.
color_basis = [a / sp.sqrt(2) for a in T + C]
color_basis += [sp.diag(1, -1, 0) / sp.sqrt(2), sp.diag(1, 1, -2) / sp.sqrt(6)]


def adjoint_real(a):
    exact = sp.Matrix([[sp.simplify(sp.trace(e * comm(a, f)) / sp.I)
                        for f in color_basis] for e in color_basis])
    assert exact + exact.T == sp.zeros(8)
    return np.array(exact.evalf(), dtype=np.complex128)


# A complex Hermitian realization of the complexification of the real Spin(9)
# module. Eigenvalues of the one-particle generators are representation invariant.
identity = np.eye(2, dtype=complex)
pauli_x = np.array([[0, 1], [1, 0]], dtype=complex)
pauli_y = np.array([[0, -1j], [1j, 0]], dtype=complex)
pauli_z = np.diag([1, -1]).astype(complex)


def tensor(factors):
    result = np.ones((1, 1), dtype=complex)
    for factor in factors:
        result = np.kron(result, factor)
    return result


gammas = []
for j in range(4):
    for sigma in (pauli_x, pauli_y):
        gammas.append(tensor([pauli_z] * j + [sigma] + [identity] * (3 - j)))
gammas.append(tensor([pauli_z] * 4))
for i in range(9):
    for j in range(9):
        target = 2 * np.eye(16) if i == j else np.zeros((16, 16))
        assert np.max(np.abs(gammas[i] @ gammas[j] + gammas[j] @ gammas[i] - target)) < 1e-12

A = sum(np.kron(adjoint_real(T[i]), gammas[i]) for i in range(3))
B = sum(np.kron(adjoint_real(C[i] / sp.sqrt(2)), gammas[i + 3]) for i in range(3))
assert np.max(np.abs(A + A.conj().T)) < 1e-12
assert np.max(np.abs(B + B.conj().T)) < 1e-12

eigenvalue, eigenvector = np.linalg.eigh(-1j * A)
rounded = np.rint(eigenvalue).astype(int)
assert np.max(np.abs(eigenvalue - rounded)) < 1e-11
period = float(np.sqrt(np.pi) * gamma(0.25) / gamma(0.75))
mu = float(4 * (gamma(0.75) / gamma(0.25))**2)


def transport_multiplier(omega):
    coefficients = {
        0: 0,
        1: np.pi / (np.sqrt(2) * period),
        2: 2 / 3,
        3: 3 * np.pi / (2 * np.sqrt(2) * period),
        4: 4 * mu / 5,
        5: 0,
        6: -2 / 7,
    }
    return -1j * np.sign(omega) * coefficients[abs(omega)]


transformed_B = eigenvector.conj().T @ B @ eigenvector
frequency = rounded[:, None] - rounded[None, :]
frequency_norm = {str(j): float(np.linalg.norm(transformed_B[frequency == j]))
                  for j in range(-6, 7)}
assert max(frequency_norm[str(j)] for j in (-6, -4, -1, 1, 4, 6)) < 1e-10
multiplier = np.vectorize(transport_multiplier, otypes=[complex])(frequency)
effective_B = eigenvector @ (multiplier * transformed_B) @ eigenvector.conj().T
assert np.max(np.abs(effective_B + effective_B.conj().T)) < 1e-11
effective_eigenvalues = np.linalg.eigvalsh(-1j * effective_B)
cluster = []
for value in effective_eigenvalues:
    if not cluster or abs(value - cluster[-1][0]) > 1e-8:
        cluster.append([float(value), 1])
    else:
        cluster[-1][1] += 1

print(json.dumps({
    "exact_force_identity": True,
    "potential_xy": str(potential),
    "potential_uv": str(split_potential),
    "period": period,
    "mu": mu,
    "breathing_one_particle_spectrum": {str(j): int(np.sum(rounded == j)) for j in sorted(set(rounded))},
    "tripod_frequency_block_frobenius_norm": frequency_norm,
    "transported_tripod_one_particle_spectrum": cluster,
    "transported_tripod_frobenius_norm_squared": float(np.linalg.norm(effective_B)**2),
    "numerical_spectrum_scope": "floating point, not interval certified; 128 one-particle dimensions retained",
}, indent=2))
