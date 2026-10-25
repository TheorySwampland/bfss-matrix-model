"""New B^2 p_B^2 jet of the actual true-normal quadratic fiber, batch 096.

Run: uv run --with numpy python <script>
Matrix Taylor arithmetic is finite, through B-degree two and one momentum
directional derivative. No old top-level coefficient calculation is executed.
"""

import ast
from fractions import Fraction
from pathlib import Path

import numpy as np


helper_path = Path(__file__).with_name("binary-center-clifford-connection.py")
helper_tree = ast.parse(helper_path.read_text())
exec(compile(ast.Module(body=[
    node for node in helper_tree.body
    if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))
], type_ignores=[]), str(helper_path), "exec"))


def add(*items):
    result = {}
    for item in items:
        for degree, value in item.items():
            result[degree] = result.get(degree, 0) + value
    return result


def scale(item, number):
    return {degree: number * value for degree, value in item.items()}


def product(left, right):
    result = {}
    for (a, b), value in left.items():
        for (c, d), other in right.items():
            if a + c <= 2 and b + d <= 1:
                degree = a + c, b + d
                result[degree] = result.get(degree, 0) + value @ other
    return result


def transpose(item, conjugate=False):
    return {degree: value.conj().T if conjugate else value.T for degree, value in item.items()}


def power_at_identity(item, exponent):
    size = item[0, 0].shape[0]
    identity = {(0, 0): np.eye(size)}
    error = add(item, scale(identity, -1))
    term, result, coefficient = identity, identity.copy(), 1.0
    for order in range(1, 4):
        term = product(term, error)
        coefficient *= (exponent - order + 1) / order
        result = add(result, scale(term, coefficient))
    return result


def one_variable(item):
    return {degree: value for degree, value in item.items() if degree[1] == 0}


def directional(item):
    return {(degree[0], 0): value for degree, value in item.items() if degree[1] == 1}


def lyapunov_inverse(frequency, source):
    size = source[0, 0].shape[0]
    result = {}
    for order in range(3):
        value = source.get((order, 0), np.zeros((size, size), dtype=complex)).copy()
        for k in range(1, order + 1):
            omega = frequency.get((k, 0), np.zeros((size, size)))
            previous = result[order - k, 0]
            value -= omega @ previous + previous @ omega
        result[order, 0] = value / 2
    return result


neutral = [symmetric(0, 1), antisymmetric(0, 1),
           np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)]
fast = [symmetric(0, 2), antisymmetric(0, 2), symmetric(1, 2), antisymmetric(1, 2)]
j_color = restricted_ad(neutral[-1], fast, fast) / np.sqrt(1.5)
color = np.array([-1j * restricted_ad(q, fast, fast) for q in neutral[:3]]).real
gamma = real_gamma()
normal_inclusion = np.eye(36)[:, :32]
k_zero = np.zeros((9, 4, 4))
k_zero[8] = (-1j * j_color).real
complex_zero = np.kron(gamma[8], np.eye(2))


def coefficient(child, momentum):
    k_child = np.einsum("ia,abc->ibc", child, color)
    k_momentum = np.einsum("ia,abc->ibc", momentum, color)
    orbit = {(0, 0): k_zero.reshape(36, 4),
             (1, 0): k_child.reshape(36, 4),
             (0, 1): k_momentum.reshape(36, 4)}
    gram = product(transpose(orbit), orbit)
    gram_inverse = power_at_identity(gram, -1)
    projection = add({(0, 0): np.eye(36)}, scale(product(product(orbit, gram_inverse), transpose(orbit)), -1))
    inclusion = {(0, 0): normal_inclusion}
    normal_gram = product(product(transpose(inclusion), projection), inclusion)
    frame = product(product(projection, inclusion), power_at_identity(normal_gram, -0.5))

    spatial = [{degree: matrix.reshape(9, 4, 4)[i] for degree, matrix in orbit.items()} for i in range(9)]
    hessian = {degree: np.kron(np.eye(9), value) for degree, value in gram.items()}
    for i in range(9):
        for j in range(9):
            commutator = add(product(spatial[i], spatial[j]), scale(product(spatial[j], spatial[i]), -1))
            for degree, matrix in commutator.items():
                if degree not in hessian:
                    hessian[degree] = np.zeros((36, 36))
                hessian[degree][4*i:4*i+4, 4*j:4*j+4] -= 2 * matrix
    normal_hessian = product(product(transpose(frame), hessian), frame)
    frequency = power_at_identity(normal_hessian, 0.5)
    frame_zero = one_variable(frame)
    frequency_zero = one_variable(frequency)
    connection = product(transpose(frame_zero), directional(frame))
    frequency_derivative = add(directional(frequency), product(connection, frequency_zero), scale(product(frequency_zero, connection), -1))
    inverse_half_frequency = power_at_identity(frequency_zero, -0.5)
    boson_source = product(product(inverse_half_frequency, frequency_derivative), inverse_half_frequency)
    boson_return = -np.trace(product(boson_source, lyapunov_inverse(frequency_zero, boson_source))[2, 0]).real / 8

    normal_momentum = {
        degree: sum(k_momentum[i] @ value[4*i:4*i+4] for i in range(9))
        for degree, value in frame_zero.items()
    }
    direct_matrix = product(product(product(one_variable(gram_inverse), normal_momentum),
                                    power_at_identity(frequency_zero, -1)), transpose(normal_momentum))
    direct = 3 * np.trace(direct_matrix[2, 0]).real / 4

    d_child = sum(np.kron(gamma[i], sum(child[i, a] * neutral[a][:2, :2] for a in range(3))) for i in range(9))
    d_momentum = sum(np.kron(gamma[i], sum(momentum[i, a] * neutral[a][:2, :2] for a in range(3))) for i in range(9))
    dirac = {(0, 0): complex_zero, (1, 0): d_child}
    absolute = power_at_identity(product(dirac, dirac), 0.5)
    polarization = product(dirac, power_at_identity(product(dirac, dirac), -0.5))
    plus = scale(add({(0, 0): np.eye(32)}, polarization), 0.5)
    minus = scale(add({(0, 0): np.eye(32)}, scale(polarization, -1)), 0.5)
    fermion_source = product(product(plus, {(0, 0): d_momentum}), minus)
    fermion_inverse = fermion_source
    for _ in range(3):
        fermion_inverse = lyapunov_inverse(absolute, fermion_inverse)
    fermion_return = -np.trace(product(transpose(fermion_source, conjugate=True), fermion_inverse)[2, 0]).real
    return np.array([direct, boson_return, fermion_return])


def invariant(child, momentum):
    h, u, v, w = child[8], momentum[8], child[:8], momentum[:8]
    h2, u2, hu = h @ h, u @ u, h @ u
    vv, ww, vw = v @ v.T, w @ w.T, v @ w.T
    return np.array([
        h2*u2, hu**2, h2*np.trace(ww), np.sum((w@h)**2),
        u2*np.trace(vv), np.sum((v@u)**2), (v@h)@(w@u),
        hu*np.trace(vw), (w@h)@(v@u), np.trace(vv)*np.trace(ww),
        np.sum(vw*vw), np.sum(vv*ww), np.trace(vw)**2, np.trace(vw@vw),
    ])


names = ["h2 u2", "(h.u)^2", "h2 sum w2", "sum (h.w)^2",
         "u2 sum v2", "sum (u.v)^2", "sum (h.v)(u.w)",
         "(h.u) sum(v.w)", "sum(h.w)(u.v)", "sum v2 sum w2",
         "sum_ij(v_i.w_j)^2", "sum_ij(v_i.v_j)(w_i.w_j)",
         "(sum_i v_i.w_i)^2", "sum_ij(v_i.w_j)(v_j.w_i)"]
rng = np.random.default_rng(20261025)
rows, values, fixtures = [], [], []
while len(rows) < 14:
    child, momentum = np.zeros((9, 3)), np.zeros((9, 3))
    child[[0, 1, 2, 8]] = rng.integers(-1, 2, (4, 3))
    momentum[[0, 1, 2, 8]] = rng.integers(-1, 2, (4, 3))
    row = invariant(child, momentum)
    if np.linalg.matrix_rank(np.array(rows + [row])) > len(rows):
        rows.append(row)
        values.append(coefficient(child, momentum))
        fixtures.append((child, momentum))
fitted = np.linalg.solve(np.array(rows), np.array(values))
rational = [[Fraction(float(value)).limit_denominator(256) for value in row] for row in fitted]
rational_array = np.array([[float(value) for value in row] for row in rational])
residual = float(np.max(np.abs(np.array(rows) @ rational_array - np.array(values))))
assert residual < 1e-9, residual
for _ in range(3):
    child = rng.integers(-1, 2, (9, 3)).astype(float)
    momentum = rng.integers(-1, 2, (9, 3)).astype(float)
    residual = max(residual, float(np.max(np.abs(invariant(child, momentum) @ rational_array - coefficient(child, momentum)))))
assert residual < 1e-8, residual
print("New scalar child second jet, coefficient of m^-5 B^2 p_B^2.")
print("h=B_e, u=p_e, v_i=B_i, w_i=p_i for i perpendicular to e.")
print("Columns: direct; bosonic virtual; fermionic virtual; total.")
for name, row in zip(names, rational):
    print(f"{name}: " + "; ".join(str(value) for value in [*row, sum(row)]))
print(f"Determining invariant matrix rank: {np.linalg.matrix_rank(rows)}")
print(f"Author floating-point jet and polarization residual: {residual:.3e}")
print("Fractions are inferred from the finite matrix jet; exact arithmetic certification is not claimed.")
