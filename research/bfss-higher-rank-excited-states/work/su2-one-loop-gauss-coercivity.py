"""Exact algebra for the full bosonic SU(2) one-loop energy bound.

Run with: uv run --with sympy python su2-one-loop-gauss-coercivity.py
Only the new Lorentz, spherical-moment and Gauss square identities are checked.
"""

import json

import sympy as sp


e = sp.symbols("e1:10", real=True)
b = sp.symbols("b1:4", real=True)
metric = sp.diag(-1, *([1] * 9))
field = sp.zeros(10)
for i in range(9):
    field[0, i + 1] = e[i]
field[2, 3], field[3, 1], field[1, 2] = b
field -= field.T
mixed = metric * field
mixed_squared = mixed * mixed
contraction = sum(
    metric[i, i] * metric[j, j] * field[i, j] ** 2
    for i in range(10)
    for j in range(10)
)
lorentz = sp.expand(
    sp.trace(mixed_squared * mixed_squared) - contraction**2 / 4
)
electric_squared = sum(value**2 for value in e)
magnetic_squared = sum(value**2 for value in b)
wedge_squared = (
    sum(e[i] * b[i] for i in range(3)) ** 2
    + magnetic_squared * sum(value**2 for value in e[3:])
)
assert sp.expand(
    lorentz - (magnetic_squared - electric_squared) ** 2 - 4 * wedge_squared
) == 0

n = sp.symbols("n1:4")


def sphere_fourth(polynomial):
    """Normalized S^2 average of a homogeneous quartic polynomial."""
    answer = 0
    for exponent, coefficient in sp.Poly(sp.expand(polynomial), n).terms():
        assert sum(exponent) == 4
        if any(power % 2 for power in exponent):
            continue
        moment = sp.Rational(1, 5) if 4 in exponent else sp.Rational(1, 15)
        answer += coefficient * moment
    return sp.expand(answer)


def symmetric_matrix(prefix):
    values = sp.symbols(f"{prefix}11 {prefix}22 {prefix}33 {prefix}12 {prefix}13 {prefix}23")
    a, b_, c, d_, e_, f = values
    return sp.Matrix([[a, d_, e_], [d_, b_, f], [e_, f, c]])


left, right = symmetric_matrix("l"), symmetric_matrix("r")
column = sp.Matrix(n)
quadratic_left = (column.T * left * column)[0]
quadratic_right = (column.T * right * column)[0]
assert sp.expand(
    15 * sphere_fourth(quadratic_left * quadratic_right)
    - sp.trace(left) * sp.trace(right) - 2 * sp.trace(left * right)
) == 0

d = sp.symbols("d1:4", real=True)
D = sp.diag(*d)
A = sp.Matrix(3, 3, sp.symbols("a0:9", real=True))
T = symmetric_matrix("t")  # The actual matrix is C.T*C, hence positive.
J = 4 * D**2
K = A.T * A + T
Q = (D * A + A.T * D) / 2
j, k = sp.trace(J), sp.trace(K)
energy = j + k
gauss_defect = sum(
    (d[b_] * A[a, b_] - d[a] * A[b_, a]) ** 2
    for a in range(3) for b_ in range(a + 1, 3)
)
pair_square = sum(
    (d[a] * A[a, b_] - d[b_] * A[b_, a]) ** 2
    for a in range(3) for b_ in range(a + 1, 3)
)
assert sp.expand(
    sp.trace(Q**2) - sp.trace(D**2 * A.T * A)
    - pair_square / 2 + gauss_defect
) == 0

tensor = (
    sp.Rational(2, 3) * ((j - k) ** 2 + 2 * sp.trace((J - K) ** 2))
    + sp.Rational(32, 3) * (sp.trace(Q) ** 2 + 2 * sp.trace(Q**2))
    + sp.Rational(8, 3) * (sp.trace(T) * j + 2 * sp.trace(T * J))
)
traceless = J + K - energy * sp.eye(3) / 3
remainder = (
    sp.Rational(2, 3) * (j - k) ** 2
    + sp.Rational(4, 3) * sp.trace(traceless**2)
    + sp.Rational(32, 3) * sp.trace(Q) ** 2
    + sp.Rational(32, 3) * pair_square
    + sp.Rational(8, 3) * j * sp.trace(T)
)
assert sp.expand(
    tensor - sp.Rational(4, 9) * energy**2 - remainder
    + sp.Rational(64, 3) * gauss_defect
) == 0

# d_a=x_b*x_c turns the defect into weighted physical Gauss equations.
x = sp.symbols("x1:4", real=True)
ds = [x[1] * x[2], x[0] * x[2], x[0] * x[1]]
for a in range(3):
    for b_ in range(a + 1, 3):
        c = 3 - a - b_
        assert sp.expand(
            ds[b_] * A[a, b_] - ds[a] * A[b_, a]
            - x[c] * (x[a] * A[a, b_] - x[b_] * A[b_, a])
        ) == 0

# Exact positive-energy null example if the Gauss constraint is omitted.
null_A = sp.zeros(3)
null_A[0, 2] = 2
null_substitution = {d[0]: 0, d[1]: 0, d[2]: 1}
null_substitution.update(zip(A, null_A))
null_substitution.update({symbol: 0 for symbol in T.free_symbols})
assert tensor.subs(null_substitution) == 0
assert energy.subs(null_substitution) == 8

print(json.dumps({
    "status": "exact symbolic identities passed",
    "lorentz_dimension": 10,
    "child_spatial_dimension": 9,
    "child_matrix_size": 2,
    "energy_bound_with_bosonic_gauss": "4*H_child**2/9 <= I_child <= 2*H_child**2",
    "lower_constant_claimed_sharp": False,
    "lower_remainder_terms": 5,
    "unconstrained_null_example": {"energy": 8, "tensor": 0},
    "checks": ["Lorentz identity", "sphere fourth moment", "Gauss pair identity",
               "complete coercive square identity", "physical Gauss incidence",
               "unconstrained null example"],
    "scope": "bosonic classical background coefficient; no quantum operator inequality",
}, indent=2, sort_keys=True))
