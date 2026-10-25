"""New exact quartic/Yukawa and quartic/Born-Huang scalar words, batch 099.

Run: uv run --with sympy python <script>
The first quartic mean, Yukawa variance, Gram coefficient and quartic second
chaos are accepted inputs. No previous top-level calculation is imported.
"""

import json
from pathlib import Path

import sympy as sp


def unit(row, column):
    result = sp.zeros(3)
    result[row, column] = 1
    return result


def symmetric(row, column):
    return (unit(row, column) + unit(column, row)) / sp.sqrt(2)


def antisymmetric(row, column):
    return -sp.I * (unit(row, column) - unit(column, row)) / sp.sqrt(2)


def bracket(left, right):
    return -sp.I * (left * right - right * left)


fast = [symmetric(0, 2), antisymmetric(0, 2), symmetric(1, 2), antisymmetric(1, 2)]
center_color = sp.diag(1, 1, -2) / sp.sqrt(6)
child_color = sp.diag(1, -1, 0) / sp.sqrt(2)
mass_derivative = sp.sqrt(sp.Rational(3, 2))


def real_adjoint(color):
    return sp.Matrix([
        [sp.simplify(sp.trace(left * bracket(color, right))) for right in fast]
        for left in fast
    ])


complex_structure = real_adjoint(center_color) / mass_derivative
child_frequency = sp.simplify(complex_structure * real_adjoint(child_color))
assert child_frequency == sp.diag(-1, -1, 1, 1) / sp.sqrt(2)

x = sp.symbols("x0:4")
y = sp.symbols("y0:4")
variables = x + y
left = sum((coefficient * color for coefficient, color in zip(x, fast)), sp.zeros(3))
right = sum((coefficient * color for coefficient, color in zip(y, fast)), sp.zeros(3))
pair_quartic = sp.expand(sp.trace(bracket(left, right) ** 2))


def gaussian_mean(polynomial):
    total = 0
    for powers, coefficient in sp.Poly(sp.expand(polynomial), variables).terms():
        if any(power % 2 for power in powers):
            continue
        moment = sp.prod(
            sp.factorial2(power - 1) / 2 ** (power // 2) if power else 1
            for power in powers
        )
        total += coefficient * moment
    return sp.simplify(total)


# Accepted inputs, used without repeating their coefficient calculations.
quartic_mean = sp.Integer(42)
pair_mean = sp.Integer(3)
yukawa_variance = sp.Integer(192)
gram = sp.Integer(48)
quartic_second_chaos = sp.Rational(21, 4)
accepted_quartic_self_return = -sp.Rational(945, 4)

# Homogeneous quadratic Gaussian integration gives Cov(|z|^2, W^2) = <W^2>.
quartic_yukawa_connected = quartic_second_chaos * yukawa_variance
two_outer_words = quartic_yukawa_connected / 2
central_word = (quartic_mean * yukawa_variance + quartic_yukawa_connected) / 4
fold = -gram * quartic_mean
mixed_sum = sp.simplify(two_outer_words + central_word + fold)
assert (quartic_yukawa_connected, two_outer_words, central_word, fold, mixed_sum) == (
    1008, 504, 2268, -2016, 756
)

born_huang = {}
for name, matrix in (
    ("child_longitudinal", child_frequency),
    ("center_longitudinal", mass_derivative * sp.eye(4)),
):
    # The local centered frequency quadratic for one spatial pair.
    quadratic = (
        (sp.Matrix(x).T * matrix * sp.Matrix(x))[0]
        + (sp.Matrix(y).T * matrix * sp.Matrix(y))[0]
        - sp.trace(matrix)
    )
    quadratic_square_mean = gaussian_mean(quadratic ** 2)
    new_eighth_moment = gaussian_mean(quadratic ** 2 * pair_quartic)
    pair_covariance = sp.simplify(new_eighth_moment - pair_mean * quadratic_square_mean)
    full_covariance = 14 * pair_covariance
    second_chaos_pairing = quartic_second_chaos * 8 * sp.trace(matrix ** 2)
    fourth_chaos_pairing = sp.simplify(full_covariance - second_chaos_pairing)
    coefficient = sp.simplify(-second_chaos_pairing / 4 - sp.Rational(3, 16) * fourth_chaos_pairing)
    born_huang[name] = {
        "pair_quadratic_square_mean": quadratic_square_mean,
        "new_pair_eighth_moment": new_eighth_moment,
        "pair_covariance": pair_covariance,
        "full_covariance": full_covariance,
        "second_chaos_pairing": second_chaos_pairing,
        "fourth_chaos_pairing": fourth_chaos_pairing,
        "coefficient": coefficient,
    }

assert born_huang["child_longitudinal"]["new_pair_eighth_moment"] == 13
assert born_huang["center_longitudinal"]["new_pair_eighth_moment"] == 45
assert born_huang["child_longitudinal"]["coefficient"] == -sp.Rational(189, 8)
assert born_huang["center_longitudinal"]["coefficient"] == -sp.Rational(693, 8)
born_huang_sum = (
    3 * born_huang["child_longitudinal"]["coefficient"]
    + born_huang["center_longitudinal"]["coefficient"]
)
assert born_huang_sum == -sp.Rational(315, 2)

output = {
    "batch": 99,
    "accepted_inputs": {
        "quartic_mean": str(quartic_mean),
        "yukawa_variance": str(yukawa_variance),
        "first_graph_gram": str(gram),
        "quartic_second_chaos_coefficient": str(quartic_second_chaos),
        "quartic_self_return": str(accepted_quartic_self_return),
    },
    "quartic_yukawa_connected_pairing": str(quartic_yukawa_connected),
    "two_outer_mixed_words": str(two_outer_words),
    "central_mixed_word": str(central_word),
    "quartic_fold_increment": str(fold),
    "normalized_frozen_linear_quartic_increment": str(mixed_sum),
    "quartic_gauge_cross": "0",
    "born_huang": {
        name: {key: str(value) for key, value in result.items()}
        for name, result in born_huang.items()
    },
    "transverse_born_huang_cross": "0",
    "born_huang_sum": str(born_huang_sum),
    "specified_linear_quartic_subtotal": str(mixed_sum + born_huang_sum),
    "specified_subtotal_with_accepted_self_return": str(mixed_sum + born_huang_sum + accepted_quartic_self_return),
    "scope": "Specified frozen and ordinary Born-Huang contributions only; full c0 and other physical geometric/differential sources remain open.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
