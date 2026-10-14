"""Exact noncommutative color-trace check of the first static Schur jet.

Run with: uv run --with sympy python threshold-static-virial.py

Four independent symbolic SU(2) vectors represent the longitudinal child
coordinate and three transverse coordinates. The derivation for arbitrary
eight transverse coordinates is in positive-threshold-static-virial.md.
"""

import sympy as sp


def matrix_unit(row: int, column: int) -> sp.Matrix:
    result = sp.zeros(3)
    result[row, column] = 1
    return result


e = matrix_unit
child = [
    (e(0, 1) + e(1, 0)) / sp.sqrt(2),
    (-sp.I * e(0, 1) + sp.I * e(1, 0)) / sp.sqrt(2),
    (e(0, 0) - e(1, 1)) / sp.sqrt(2),
]
central = sp.diag(1, 1, -2) / sp.sqrt(6)
fast = [
    (e(0, 2) + e(2, 0)) / sp.sqrt(2),
    (-sp.I * e(0, 2) + sp.I * e(2, 0)) / sp.sqrt(2),
    (e(1, 2) + e(2, 1)) / sp.sqrt(2),
    (-sp.I * e(1, 2) + sp.I * e(2, 1)) / sp.sqrt(2),
]


def adjoint(q: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(
        [
            [sp.simplify(sp.trace(a * (q * b - b * q) / sp.I)) for b in fast]
            for a in fast
        ]
    )


def trace(q: sp.Matrix) -> sp.Expr:
    return sp.expand(sp.trace(q))


def commutator(a: sp.Matrix, b: sp.Matrix) -> sp.Matrix:
    return a * b - b * a


color = [adjoint(q) for q in child]
j = adjoint(central) / sp.sqrt(sp.Rational(3, 2))
symbols = [sp.symbols(f"b{axis}_1:4", real=True) for axis in range(4)]
k = [
    sum((symbols[axis][a] * color[a] for a in range(3)), sp.zeros(4))
    for axis in range(4)
]
k_parallel, *k_transverse = k
h = -j * k_parallel
a_perp = -sum((q * q for q in k_transverse), sp.zeros(4))
a = h * h + a_perp
f = [[commutator(x, y) for y in k_transverse] for x in k_transverse]
m = [
    [
        (a if row == column else sp.zeros(4))
        + k_transverse[row] * k_transverse[column]
        - 2 * f[row][column]
        for column in range(3)
    ]
    for row in range(3)
]
u1_diagonal = [
    2 * q * commutator(h, q)
    for q in k_transverse
]
u2_diagonal = [
    -sum(
        (
            k_transverse[row] * k_transverse[column] * m[column][row]
            for column in range(3)
        ),
        sp.zeros(4),
    )
    + 4 * k_transverse[row] * h * k_transverse[row] * h
    - 3 * k_transverse[row] * h * h * k_transverse[row]
    for row in range(3)
]
p = sum(trace(q * h * q * h) for q in k_transverse)
q = sum(trace(q * q * h * h) for q in k_transverse)
f_perp = sum(
    trace(f[row][column] ** 2)
    for row in range(3)
    for column in range(row + 1, 3)
)
f_parallel = sum(trace(commutator(k_parallel, q) ** 2) for q in k_transverse)
trace_u2 = sum(trace(value) for value in u2_diagonal)
trace_h_u1 = sum(trace(h * value) for value in u1_diagonal)
checks = {
    "U2 cyclic trace": sp.expand(trace_u2 - 4 * (p - q) + 2 * f_perp),
    "H U1 cyclic trace": sp.expand(trace_h_u1 - 2 * (p - q)),
    "Longitudinal commutator trace": sp.expand(p - q + f_parallel / 2),
}
actual = -f_parallel / 2 + (trace_u2 - trace_h_u1) / 4
expected = -f_perp / 2 - 3 * f_parallel / 4
checks["Static quartic coefficient"] = sp.expand(actual - expected)
for name, residual in checks.items():
    assert residual == 0, (name, residual)
    print(f"{name}: residual = {residual}")
print("Static coefficient: 2 V_perpendicular + 3 V_parallel")
print("Child kinetic coefficient: -p_parallel^2 - p_perpendicular^2/2")
print("Both are multiplied by d^(-3).")
