"""Exact positive-kinetic BFSS axial/cubic invariant factor.

This calculation uses the original 3 by 3 Hermitian matrices. It does not
recompute any averaged quartic coefficient or previous normal certificate.
Run with: uv run --with sympy python bfss-axial-cubic-factor.py
"""

import json

import sympy as sp


def commutator(left, right):
    return left * right - right * left


def simplify_matrix(matrix):
    return matrix.applyfunc(sp.simplify)


def zero_matrix(matrix):
    return simplify_matrix(matrix) == sp.zeros(*matrix.shape)


def matrix_record(matrix):
    return [[str(sp.simplify(value)) for value in row] for row in matrix.tolist()]


imaginary = sp.I
t = [
    sp.Matrix(3, 3, lambda j, k: -imaginary * sp.LeviCivita(i, j, k))
    for i in range(3)
]
c_profile = [
    sp.diag(sp.Rational(1, 2), -sp.Rational(1, 2), 0),
    sp.Matrix([[0, -sp.Rational(1, 2), 0],
               [-sp.Rational(1, 2), 0, 0],
               [0, 0, 0]]),
    sp.zeros(3),
]
d_profile = [
    sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
    sp.Matrix([[0, 0, -1], [0, 0, 0], [-1, 0, 0]]),
    sp.zeros(3),
]

a, d, b, c = sp.symbols("a d b c", real=True)
va, vd, vb, vc = sp.symbols("v_a v_d v_b v_c", real=True)
amplitude = [a, d, b, c]
velocity = [va, vd, vb, vc]
profile = [
    [t[0], t[1], sp.zeros(3)],
    d_profile,
    c_profile,
    [sp.zeros(3), sp.zeros(3), t[2]],
]
x = [
    sum((amplitude[k] * profile[k][i] for k in range(4)), sp.zeros(3))
    for i in range(3)
]
v = [
    sum((velocity[k] * profile[k][i] for k in range(4)), sp.zeros(3))
    for i in range(3)
]

mass = sp.Matrix(4, 4, lambda k, ell: sum(
    sp.trace(profile[k][i] * profile[ell][i]) for i in range(3)
))
assert mass == sp.diag(4, 4, 1, 2)
potential = sp.expand(-sum(
    sp.trace(commutator(x[i], x[j]) ** 2)
    for i in range(3) for j in range(i + 1, 3)
) / 2)
radius_squared = a**2 + d**2
expected_potential = (
    (radius_squared - b**2 / 2)**2
    + 2 * c**2 * (radius_squared + b**2)
)
assert sp.expand(potential - expected_potential) == 0
acceleration = [
    -a * (radius_squared + c**2 - b**2 / 2),
    -d * (radius_squared + c**2 - b**2 / 2),
    b * (2 * radius_squared - b**2 - 4 * c**2),
    -2 * c * (radius_squared + b**2),
]
for k in range(4):
    assert sp.expand(mass[k, k] * acceleration[k]
                     + sp.diff(potential, amplitude[k])) == 0
force = [
    -sum((commutator(x[j], commutator(x[j], x[i]))
          for j in range(3)), sp.zeros(3))
    for i in range(3)
]
force_residual = [
    force[i] - sum((acceleration[k] * profile[k][i]
                    for k in range(4)), sp.zeros(3))
    for i in range(3)
]
assert all(zero_matrix(residual) for residual in force_residual)

gauss = simplify_matrix(imaginary * sum(
    (commutator(x[i], v[i]) for i in range(3)), sp.zeros(3)
))
expected_gauss = 2 * (a * vd - d * va) * sp.diag(1, 1, -2)
assert zero_matrix(gauss - expected_gauss)
spatial_charge = {
    f"{i + 1}{j + 1}": sp.simplify(
        sp.trace(x[i] * v[j] - x[j] * v[i])
    )
    for i in range(3) for j in range(i + 1, 3)
}
assert all(charge == 0 for charge in spatial_charge.values())
assert zero_matrix(gauss.subs({d: 0, vd: 0}))

s0 = sp.diag(1, 1, -2) / sp.sqrt(12)
for i in range(3):
    assert zero_matrix(imaginary * commutator(s0, t[i])
                       - sp.sqrt(3) * d_profile[i] / 2)
    assert zero_matrix(imaginary * commutator(s0, d_profile[i])
                       + sp.sqrt(3) * (t[i] if i < 2 else sp.zeros(3)) / 2)
    assert zero_matrix(commutator(s0, c_profile[i]))

rotation_3 = sp.Matrix([
    [-sp.Rational(1, 2), -sp.sqrt(3) / 2, 0],
    [sp.sqrt(3) / 2, -sp.Rational(1, 2), 0],
    [0, 0, 1],
])
rotation_2 = sp.diag(1, -1, -1)


def diagonal_action(rotation, field):
    return [
        simplify_matrix(sum(
            (rotation[i, j] * rotation * field[j] * rotation.T
             for j in range(3)), sp.zeros(3)
        ))
        for i in range(3)
    ]


for rotation in [rotation_3, rotation_2]:
    for field in profile:
        transformed = diagonal_action(rotation, field)
        assert all(zero_matrix(left - right)
                   for left, right in zip(transformed, field))

color_basis = t + [
    sp.diag(1, -1, 0),
    sp.diag(1, 1, -2),
    sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
    sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
    sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
]
columns = []
for spatial_index in range(3):
    for color in color_basis:
        field = [sp.zeros(3) for _ in range(3)]
        field[spatial_index] = color
        column = []
        for rotation in [rotation_3, rotation_2]:
            transformed = diagonal_action(rotation, field)
            for left, right in zip(transformed, field):
                column.extend(list(simplify_matrix(left - right)))
        columns.append(sp.Matrix(column))
fixed_constraint = sp.Matrix.hstack(*columns)
fixed_constraint_rank = fixed_constraint.rank()
assert fixed_constraint_rank == 20
assert 24 - fixed_constraint_rank == len(profile)

r, shear = sp.symbols("r s", real=True)
radial_potential = sp.expand(potential.subs({
    a: r + shear / sp.sqrt(12),
    c: r - 2 * shear / sp.sqrt(12),
    d: 0,
}))
expected_radial_potential = (
    3 * r**4 + r * shear**3 / (2 * sp.sqrt(3)) + shear**4 / 16
    + r**2 * b**2 - 5 * r * shear * b**2 / sp.sqrt(3)
    + 7 * shear**2 * b**2 / 12 + b**4 / 4
)
assert sp.expand(radial_potential - expected_radial_potential) == 0
radial_jacobian = sp.Matrix([
    [1, 1 / sp.sqrt(12), 0],
    [0, 0, 0],
    [0, 0, 1],
    [1, -2 / sp.sqrt(12), 0],
])
radial_mass = simplify_matrix(radial_jacobian.T * mass * radial_jacobian)
assert radial_mass == sp.diag(6, 1, 1)

for sign in [1, -1]:
    valley = [matrix.subs({d: 0, c: 0, b: sign * sp.sqrt(2) * a})
              for matrix in x]
    assert all(zero_matrix(commutator(valley[i], valley[j]))
               for i in range(3) for j in range(i + 1, 3))

result = {
    "sympy_version": sp.__version__,
    "normalization": "V=-1/2 sum_(i<j) Tr([Xi,Xj]^2); Tr(Ti*Tj)=2 delta_ij",
    "amplitude_order": [str(item) for item in amplitude],
    "T": [matrix_record(item) for item in t],
    "C": [matrix_record(item) for item in c_profile],
    "D": [matrix_record(item) for item in d_profile],
    "mass": matrix_record(mass),
    "potential": str(expected_potential),
    "acceleration": [str(item) for item in acceleration],
    "full_force_residual_zero": True,
    "gauss": matrix_record(gauss),
    "spatial_charge": {key: str(value) for key, value in spatial_charge.items()},
    "fixed_group": "diagonal D3 generated by Rz(2*pi/3), Rx(pi), plus inactive SO6",
    "active_constraint_rank": fixed_constraint_rank,
    "fixed_configuration_dimension": 24 - fixed_constraint_rank,
    "radial_coordinate_order": ["r", "s", "b"],
    "radial_mass": matrix_record(radial_mass),
    "radial_potential": str(expected_radial_potential),
    "commuting_line": "d=c=0, b=+/-sqrt(2)*a",
    "all_assertions_passed": True,
}
print(json.dumps(result, indent=2, sort_keys=True))
