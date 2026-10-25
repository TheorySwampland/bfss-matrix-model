"""Exact new scalar quartic self-return, batch 098; no fast Fock build.

Run: uv run --with sympy python <script>
The accepted first quartic mean is an input. This evaluates its connected second
moment and the two/four excitation split, not the old first-order coefficient.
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
image = [bracket(fast[0], value) for value in fast]
color_metric = sp.Matrix([[sp.simplify(sp.trace(left * right)) for right in image] for left in image])
assert color_metric == sp.diag(0, 2, sp.Rational(1, 2), sp.Rational(1, 2))
trace = sp.trace(color_metric)
square_trace = sp.trace(color_metric**2)

# U(2) transitivity on the real four-dimensional fast unit sphere makes the
# eigenvalues of this matrix scale by |A|^2 for arbitrary A.
variance = sp.Rational(1, 2)
dimension, spatial = 4, 8
radius_fourth = dimension * (dimension + 2) * variance**2
pair_second = variance**2 * (trace**2 + 2 * square_trace) * radius_fourth
pair_mean = sp.Integer(3)  # Accepted first Gaussian pair contraction.
pair_variance = pair_second - pair_mean**2
shared_pair_covariance = (variance * trace)**2 * (2 * dimension * variance**2)
pair_count = sp.binomial(spatial, 2)
sharing_count = 3 * sp.binomial(spatial, 3)
quartic_variance = (pair_count * pair_variance + 2 * sharing_count * shared_pair_covariance) / 4

# Delta U = 3 (spatial-1) |z|^2; sigma^2/2 = 1/4 in the Wick decomposition.
second_chaos_coefficient = variance * trace * (spatial - 1) / 2
second_chaos_norm = second_chaos_coefficient**2 * (2 * dimension * spatial * variance**2)
fourth_chaos_norm = quartic_variance - second_chaos_norm
return_coefficient = -second_chaos_norm / 2 - fourth_chaos_norm / 4
assert (pair_second, shared_pair_covariance, quartic_variance) == (27, sp.Rational(9, 2), 504)
assert (second_chaos_norm, fourth_chaos_norm, return_coefficient) == (441, 63, -sp.Rational(945, 4))

# A separate scalar consequence of the already evaluated canonical force frame.
child = [symmetric(0, 1), antisymmetric(0, 1), sp.diag(1, -1, 0) / sp.sqrt(2)]
adjoint = sp.Matrix([[sp.simplify(sp.trace(left * (child[2] * right - right * child[2])))
                      for right in child] for left in child])
force_square_scalar = sp.simplify(16 * sp.trace(adjoint**2) / 8)
force_frame_scalar = sp.simplify((3 * sp.Rational(1, 4) + 24 * sp.Rational(5, 16)) * force_square_scalar)
assert (force_square_scalar, force_frame_scalar) == (8, 66)

output = {
    "batch": 98,
    "color_metric": [[str(value) for value in color_metric.row(i)] for i in range(4)],
    "same_pair_second_moment": str(pair_second),
    "shared_pair_covariance": str(shared_pair_covariance),
    "connected_quartic_norm_squared": str(quartic_variance),
    "two_boson_norm_squared": str(second_chaos_norm),
    "four_boson_norm_squared": str(fourth_chaos_norm),
    "pure_quartic_self_return": str(return_coefficient),
    "single_force_square_scalar": str(force_square_scalar),
    "canonical_force_frame_scalar_contribution": str(force_frame_scalar),
    "scope": "Separate actual contributions only; omitted static and differential cross terms remain explicit. This is not the full c0.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
