"""Exact bare-quartic algebra for the type-2 BFSS Floquet lift.

This is a new symbolic calculation. It does not run any earlier solver,
Fourier evaluation, or trajectory.
"""

import json

import sympy as sp


q, v, W, mu, A, S = sp.symbols("q v W mu A S", nonzero=True)
x, y, Ps, Pc = sp.symbols("x y Ps Pc")
g = -v - q * W
K = q**3 - v * W
B = q * y + g * Pc / A
p = A * v * y + K * Pc
energy = (p**2 + mu * Pc**2) / 2 + A**2 * q**2 * B**2
bare = (
    x**4 / 16
    + sp.Rational(7, 12) * x**2 * B**2
    + B**4 / 4
    + energy**2 / (24 * A**4)
    - energy * q**2 * B**2 / (6 * A**2)
)


def reduce_velocity(expr):
    """Use q'^2=1-q^4 without dividing by q."""
    return sp.rem(
        sp.Poly(sp.expand(expr), v),
        sp.Poly(v**2 - (1 - q**4), v),
    ).as_expr().expand()


poly = sp.Poly(sp.expand(bare), x, y, Ps, Pc)
assert poly.coeff_monomial(x**2 * Ps**2) == 0
assert poly.coeff_monomial(y**2 * Ps**2) == 0
assert poly.coeff_monomial(x * y * Ps * Pc) == 0
assert sp.simplify(
    poly.coeff_monomial(x**2 * Pc**2) - sp.Rational(7, 12) * g**2 / A**2
) == 0

numerator = reduce_velocity(48 * A**2 * poly.coeff_monomial(y**2 * Pc**2))
expected_numerator = (
    W**2 * (3 + 54 * q**4 - 21 * q**8)
    + W * v * (126 * q**3 - 42 * q**7)
    + 21 * q**10 - 93 * q**6 + 70 * q**2
    + mu * (1 - 3 * q**4)
)
assert sp.expand(numerator - expected_numerator) == 0

moment = {
    0: sp.Integer(1),
    2: mu,
    4: sp.Rational(1, 3),
    6: 3 * mu / 5,
    8: sp.Rational(5, 21),
    10: 7 * mu / 15,
}
W2moment = {
    0: S,
    4: S / 3 + mu / 15 - mu**3 / 3,
}
W2moment[8] = 5 * W2moment[4] / 7 + mu / 315 - mu**3 / 35


def averaged_monomial(coefficient, q_power, v_power, W_power):
    if W_power == 0 and v_power == 0:
        return coefficient * moment[q_power]
    if W_power == 1 and v_power == 1:
        return -coefficient * (
            moment[q_power + 3] - mu * moment[q_power + 1]
        ) / (q_power + 1)
    if W_power == 2 and v_power == 0:
        return coefficient * W2moment[q_power]
    raise AssertionError((q_power, v_power, W_power))


average_numerator = sp.Integer(0)
for powers, coefficient in sp.Poly(numerator, q, v, W).terms():
    average_numerator += averaged_monomial(coefficient, *powers)
average_y2Pc2 = sp.factor(average_numerator / 48)
expected_average = S / 3 + 29 * mu / 72 - 31 * mu**3 / 120
assert sp.simplify(average_y2Pc2 - expected_average) == 0

frame_kernel = sp.simplify(-(moment[2] - moment[6]) / (24 * mu))
assert frame_kernel == -sp.Rational(1, 60)

print(json.dumps({
    "scope": "New exact ordinary-quartic algebra; S means mean(W^2).",
    "averaged_Q2P2_coefficients_times_A2": {
        "x2_Ps2": "0",
        "x2_Pc2": str(sp.Rational(7, 12) * (sp.Rational(1, 3) + mu**2 + mu * S)),
        "xy_PsPc": "0",
        "y2_Ps2": "0",
        "y2_Pc2": str(expected_average),
    },
    "frame_cubic_y_kernel_times_A2": str(frame_kernel),
    "checks": "All exact symbolic identities passed.",
}, indent=2))
