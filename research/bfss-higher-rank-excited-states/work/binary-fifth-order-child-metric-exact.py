"""Exact sparse certification of the fourteen child-metric coefficients, batch 097.

Run: uv run --with numpy --with sympy python <script>
The child inputs are unnormalized Pauli matrices, so all matrix arithmetic is
over Q(i). Dividing the degree-B^2 p^2 sample by four restores orthonormal color
coordinates. No preceding top-level coefficient calculation is executed.
"""

import ast
import json
import time
from pathlib import Path

import numpy as np
import sympy as sp


started = time.monotonic()
helper_path = Path(__file__).with_name("binary-center-clifford-connection.py")
helper_tree = ast.parse(helper_path.read_text())
exec(compile(ast.Module(body=[
    node for node in helper_tree.body
    if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))
], type_ignores=[]), str(helper_path), "exec"))


def sparse(matrix):
    return sp.MutableSparseMatrix(matrix)


def clean(jet):
    return {degree: sparse(value) for degree, value in jet.items() if value.nnz()}


def add(*jets):
    result = {}
    for jet in jets:
        for degree, value in jet.items():
            result[degree] = result[degree] + value if degree in result else value.copy()
    return clean(result)


def scale(jet, number):
    return clean({degree: number * value for degree, value in jet.items()})


def product(left, right):
    result = {}
    for (a, b), value in left.items():
        for (c, d), other in right.items():
            if a + c <= 2 and b + d <= 1:
                degree = a + c, b + d
                term = value * other
                result[degree] = result[degree] + term if degree in result else term
    return clean(result)


def transpose(jet, conjugate=False):
    return {degree: sparse(value.H if conjugate else value.T) for degree, value in jet.items()}


def at(jet, degree, rows, columns=None):
    return jet.get(degree, sp.MutableSparseMatrix.zeros(rows, rows if columns is None else columns))


def power_at_identity(jet, exponent):
    size = jet[0, 0].rows
    identity = {(0, 0): sp.MutableSparseMatrix.eye(size)}
    error = add(jet, scale(identity, -1))
    assert (0, 0) not in error
    term, result = identity, identity
    for order in range(1, 4):
        term = product(term, error)
        result = add(result, scale(term, sp.binomial(exponent, order)))
    return result


def one_variable(jet):
    return {degree: value for degree, value in jet.items() if degree[1] == 0}


def directional(jet):
    return {(degree[0], 0): value for degree, value in jet.items() if degree[1] == 1}


def lyapunov_inverse(frequency, source, size):
    result = {}
    for order in range(3):
        value = at(source, (order, 0), size).copy()
        for k in range(1, order + 1):
            omega = at(frequency, (k, 0), size)
            previous = at(result, (order - k, 0), size)
            value -= omega * previous + previous * omega
        if value.nnz():
            result[order, 0] = value / 2
    return result


def unit(row, column):
    return sp.MutableSparseMatrix(3, 3, {(row, column): 1})


def symmetric_exact(row, column):
    return (unit(row, column) + unit(column, row)) / sp.sqrt(2)


def antisymmetric_exact(row, column):
    return -sp.I * (unit(row, column) - unit(column, row)) / sp.sqrt(2)


def ad_exact(generator, target, source):
    return sparse([[sp.simplify(sp.trace(left * (generator * right - right * generator)))
                    for right in source] for left in target])


pauli = [unit(0, 1) + unit(1, 0), -sp.I * (unit(0, 1) - unit(1, 0)), sparse(sp.diag(1, -1, 0))]
fast = [symmetric_exact(0, 2), antisymmetric_exact(0, 2), symmetric_exact(1, 2), antisymmetric_exact(1, 2)]
j_color = ad_exact(sp.diag(1, 1, -2) / 3, fast, fast)
color = [sparse(-sp.I * ad_exact(q, fast, fast)) for q in pauli]
assert all(value.is_Integer for matrix in color for value in matrix.values())
gamma = [sparse(np.asarray(matrix, dtype=int).tolist()) for matrix in real_gamma()]
normal_inclusion = sp.MutableSparseMatrix(36, 32, {(i, i): 1 for i in range(32)})
k_zero = [sp.MutableSparseMatrix.zeros(4) for _ in range(9)]
k_zero[8] = sparse(-sp.I * j_color)
complex_zero = sparse(sp.kronecker_product(gamma[8], sp.eye(2)))


def stacked(matrices):
    return sparse(sp.Matrix.vstack(*matrices))


def linear_colors(tuple_value):
    return [sum((tuple_value[i, a] * color[a] for a in range(3)), sp.MutableSparseMatrix.zeros(4)) for i in range(9)]


def coefficient(child, momentum):
    k_child, k_momentum = linear_colors(child), linear_colors(momentum)
    orbit = clean({(0, 0): stacked(k_zero), (1, 0): stacked(k_child), (0, 1): stacked(k_momentum)})
    gram = product(transpose(orbit), orbit)
    gram_inverse = power_at_identity(gram, -1)
    projection = add({(0, 0): sp.MutableSparseMatrix.eye(36)}, scale(product(product(orbit, gram_inverse), transpose(orbit)), -1))
    inclusion = {(0, 0): normal_inclusion}
    normal_gram = product(product(transpose(inclusion), projection), inclusion)
    frame = product(product(projection, inclusion), power_at_identity(normal_gram, -sp.Rational(1, 2)))

    spatial = [clean({degree: sparse(matrix[4*i:4*i+4, :]) for degree, matrix in orbit.items()}) for i in range(9)]
    hessian = {degree: sparse(sp.kronecker_product(sp.eye(9), value)) for degree, value in gram.items()}
    for i in range(9):
        for j in range(9):
            commutator = add(product(spatial[i], spatial[j]), scale(product(spatial[j], spatial[i]), -1))
            for degree, matrix in commutator.items():
                if degree not in hessian:
                    hessian[degree] = sp.MutableSparseMatrix.zeros(36)
                for (row, column), value in matrix.todok().items():
                    hessian[degree][4*i+row, 4*j+column] -= 2 * value
    normal_hessian = product(product(transpose(frame), clean(hessian)), frame)
    frequency = power_at_identity(normal_hessian, sp.Rational(1, 2))
    frame_zero, frequency_zero = one_variable(frame), one_variable(frequency)
    connection = product(transpose(frame_zero), directional(frame))
    frequency_derivative = add(directional(frequency), product(connection, frequency_zero), scale(product(frequency_zero, connection), -1))
    inverse_half = power_at_identity(frequency_zero, -sp.Rational(1, 2))
    boson_source = product(product(inverse_half, frequency_derivative), inverse_half)
    boson_return = -sp.trace(at(product(boson_source, lyapunov_inverse(frequency_zero, boson_source, 32)), (2, 0), 32)) / 8

    normal_momentum = clean({degree: sum((k_momentum[i] * value[4*i:4*i+4, :] for i in range(9)), sp.MutableSparseMatrix.zeros(4, 32))
                             for degree, value in frame_zero.items()})
    direct_matrix = product(product(product(one_variable(gram_inverse), normal_momentum), power_at_identity(frequency_zero, -1)), transpose(normal_momentum))
    direct = sp.Rational(3, 4) * sp.trace(at(direct_matrix, (2, 0), 4))

    def dirac_variation(tuple_value):
        return sum((sparse(sp.kronecker_product(gamma[i], sum((tuple_value[i, a] * pauli[a][:2, :2] for a in range(3)), sp.zeros(2))))
                    for i in range(9)), sp.MutableSparseMatrix.zeros(32))

    dirac = clean({(0, 0): complex_zero, (1, 0): dirac_variation(child)})
    square = product(dirac, dirac)
    absolute = power_at_identity(square, sp.Rational(1, 2))
    polarization = product(dirac, power_at_identity(square, -sp.Rational(1, 2)))
    plus = scale(add({(0, 0): sp.MutableSparseMatrix.eye(32)}, polarization), sp.Rational(1, 2))
    minus = scale(add({(0, 0): sp.MutableSparseMatrix.eye(32)}, scale(polarization, -1)), sp.Rational(1, 2))
    fermion_source = product(product(plus, {(0, 0): dirac_variation(momentum)}), minus)
    fermion_inverse = fermion_source
    for _ in range(3):
        fermion_inverse = lyapunov_inverse(absolute, fermion_inverse, 32)
    fermion_return = -sp.trace(at(product(transpose(fermion_source, conjugate=True), fermion_inverse), (2, 0), 32))
    result = [sp.simplify(value / 4) for value in (direct, boson_return, fermion_return)]
    assert all(value.is_Rational for value in result), result
    return result


def configuration(child_entries, momentum_entries):
    child, momentum = sp.zeros(9, 3), sp.zeros(9, 3)
    for spatial, color_index in child_entries:
        child[spatial, color_index] = 1
    for spatial, color_index in momentum_entries:
        momentum[spatial, color_index] = 1
    return child, momentum


def invariants(child, momentum):
    h, u, v, w = child[8, :], momentum[8, :], child[:8, :], momentum[:8, :]
    h2, u2, hu = (h*h.T)[0], (u*u.T)[0], (h*u.T)[0]
    vv, ww, vw = v*v.T, w*w.T, v*w.T
    return [h2*u2, hu**2, h2*sp.trace(ww), sum(value**2 for value in w*h.T),
            u2*sp.trace(vv), sum(value**2 for value in v*u.T), ((v*h.T).T*(w*u.T))[0],
            hu*sp.trace(vw), ((w*h.T).T*(v*u.T))[0], sp.trace(vv)*sp.trace(ww),
            sum(value**2 for value in vw), sum(vv[i,j]*ww[i,j] for i in range(8) for j in range(8)),
            sp.trace(vw)**2, sp.trace(vw*vw)]


fixtures = [
    ([(8,0)], [(8,1)]),
    ([(8,0)], [(8,0)]),
    ([(8,0)], [(0,1)]),
    ([(8,0)], [(0,0)]),
    ([(0,0)], [(8,1)]),
    ([(0,0)], [(8,0)]),
    ([(8,0),(0,0)], [(8,1),(0,1)]),
    ([(8,0),(0,1)], [(8,0),(0,1)]),
    ([(8,0),(0,1)], [(8,1),(0,0)]),
    ([(0,0)], [(1,1)]),
    ([(0,0)], [(1,0)]),
    ([(0,0)], [(0,1)]),
    ([(0,0)], [(0,0)]),
    ([(0,0),(1,1)], [(0,0),(1,1)]),
]
configuration_values = [configuration(*fixture) for fixture in fixtures]
determining = sp.Matrix([invariants(*value) for value in configuration_values])
determinant = determining.det()
assert determinant != 0
print(f"Exact determining determinant: {determinant}", flush=True)
samples = []
for number, values in enumerate(configuration_values, 1):
    sample = coefficient(*values)
    samples.append(sample)
    print(f"Sample {number:02d}: direct={sample[0]}, boson={sample[1]}, fermion={sample[2]}, total={sum(sample)}", flush=True)
components = determining.inv() * sp.Matrix(samples)
total = components * sp.ones(3, 1)
assert determining * components == sp.Matrix(samples)
expected = sp.Matrix([-sp.Rational(1,2), -sp.Rational(5,2), sp.Rational(3,2), 0,
                      sp.Rational(7,4), -sp.Rational(1,4), -sp.Rational(1,2), sp.Rational(13,2), 0,
                      -sp.Rational(3,8), 0, -sp.Rational(3,4), -sp.Rational(3,4), sp.Rational(3,4)])
assert total == expected
output = {
    "batch": 97,
    "arithmetic": "Exact rational sparse matrix jets over Q(i); no finite differences or floating coefficient values",
    "normalization": "Pauli samples divided by four to obtain orthonormal B^2 p_B^2 coefficients",
    "determining_determinant": str(determinant),
    "determining_matrix": [[int(value) for value in determining.row(i)] for i in range(14)],
    "configuration": [{"B": b, "p": p} for b, p in fixtures],
    "sample_component": [[str(value) for value in row] for row in samples],
    "coefficient_component": [[str(value) for value in components.row(i)] for i in range(14)],
    "coefficient_total": [str(value) for value in total],
    "exact_residual": "zero",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print("Exact total coefficients: " + ", ".join(str(value) for value in total), flush=True)
print("All fourteen coefficients equal the preceding rational table exactly.", flush=True)
print(f"Elapsed author calculation: {time.monotonic()-started:.3f} seconds", flush=True)
