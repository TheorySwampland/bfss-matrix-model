"""Exact finite-color leading one-loop tensor for the two-Pauli child.

Run with:
    uv run --with sympy python survivor-one-loop-radial-symbol.py

This computes the full relative-velocity polynomial. It does not execute the
previous Floquet series, a trajectory, or a quantum propagation experiment.
"""

import json

import sympy as sp


v, d, a, b, s = sp.symbols("v d a b s", real=True)
c1, c2, c3 = sp.symbols("c1 c2 c3")
color = (c1, c2, c3)
metric = sp.diag(-1, 1, 1, 1)
field = sp.zeros(4)
field[0, 1] = a * c3
field[0, 2] = b * c1
field[0, 3] = s
field[1, 2] = -2 * v * d * c2
field -= field.T

# Commuting color symbols implement the symmetrization before taking the
# actual Pauli trace. Identity factors commute with all Pauli factors.
mixed = metric * field
contraction = sum(
    metric[i, i] * metric[j, j] * field[i, j] ** 2
    for i in range(4)
    for j in range(4)
)
lorentz_polynomial = sp.expand(
    sp.trace(mixed**4) - sp.Rational(1, 4) * contraction**2
)


def pauli_symmetric_trace(exponent):
    """Symmetrized trace of a Pauli monomial of total degree at most four."""
    degree = sum(exponent)
    if degree == 0:
        return sp.Integer(2)
    if any(power % 2 for power in exponent):
        return sp.Integer(0)
    if degree == 2 or (degree == 4 and 4 in exponent):
        return sp.Integer(2)
    if degree == 4 and sorted(exponent) == [0, 2, 2]:
        return sp.Rational(2, 3)
    raise AssertionError(exponent)


tensor = sp.expand(
    sum(
        coefficient * pauli_symmetric_trace(exponent)
        for exponent, coefficient in sp.Poly(lorentz_polynomial, color).terms()
    )
)
child_energy = a**2 + b**2 + 4 * v**2 * d**2
intrinsic = (
    2 * (a**4 + b**4)
    + sp.Rational(4, 3) * a**2 * b**2
    - sp.Rational(16, 3) * v**2 * d**2 * (a**2 + b**2)
    + 32 * v**4 * d**4
)
expected = intrinsic + 4 * child_energy * s**2 + 2 * s**4
assert sp.expand(tensor - expected) == 0

# Positivity of the intrinsic finite-color coefficient is an exact square
# identity; no equations of motion or time average enter it.
square_form = (
    sp.Rational(4, 3) * (a**2 + b**2 - 2 * v**2 * d**2) ** 2
    + sp.Rational(2, 3) * (a**2 - b**2) ** 2
    + sp.Rational(80, 3) * v**4 * d**4
)
assert sp.expand(intrinsic - square_form) == 0
lower_remainder = (
    sp.Rational(6, 7) * (a**2 + b**2 - sp.Rational(16, 3) * v**2 * d**2) ** 2
    + sp.Rational(2, 3) * (a**2 - b**2) ** 2
)
upper_remainder = (
    sp.Rational(8, 3) * a**2 * b**2
    + sp.Rational(64, 3) * v**2 * d**2 * (a**2 + b**2)
)
assert sp.expand(intrinsic - sp.Rational(10, 21) * child_energy**2 - lower_remainder) == 0
assert sp.expand(2 * child_energy**2 - intrinsic - upper_remainder) == 0

# A spinless free rank-two block and a rank-one probe have two copies of
# the standard relative-velocity interaction.
assert tensor.subs({v: 0, d: 0, a: 0, b: 0}) == 2 * s**4

result = {
    "status": "exact symmetrized finite-color Lorentz contraction",
    "field_convention": "F01=a*sigma3, F02=b*sigma1, F03=s*I2, F12=-2*v*d*sigma2",
    "minkowski_signature": "-+++",
    "tensor": str(tensor),
    "intrinsic_tensor": str(intrinsic),
    "intrinsic_square_form": str(square_form),
    "lower_energy_remainder": str(lower_remainder),
    "upper_energy_remainder": str(upper_remainder),
    "sharp_energy_bounds": "(10/21)*H_child**2 <= I_child <= 2*H_child**2",
    "child_energy": str(child_energy),
    "velocity_decomposition": "I_child + 4*H_child*s**2 + 2*s**4",
    "potential_convention": "-15*I/(16*m**7), at first loop",
    "all_assertions_passed": True,
    "scope": "prescribed bosonic background; no all-order quantum remainder or propagation bound",
}
print(json.dumps(result, indent=2, sort_keys=True))
