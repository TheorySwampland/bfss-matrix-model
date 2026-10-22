"""Exact polynomial certificate for every SO(9) two-row weight (p,q,0,0).

Run with: uv run --with sympy python research/bfss-finite-mass-point-spectrum/work/two-row-curvature-majorization.py
No finite highest-weight sampling is used.
"""

import sympy as sp

q, d, e = sp.symbols("q d e", nonnegative=True)
p = q + d
half = sp.Rational(1, 2)
rho = tuple(sp.Rational(x, 2) for x in (7, 5, 3, 1))


def dimension(weight):
    shifted = tuple(x + y for x, y in zip(weight, rho))
    value = sp.prod(x / y for x, y in zip(shifted, rho))
    for i in range(4):
        for j in range(i + 1, 4):
            value *= (shifted[i] ** 2 - shifted[j] ** 2) / (
                rho[i] ** 2 - rho[j] ** 2
            )
    return sp.factor(value)


dim_r = dimension((p, q, 0, 0))
spin_a = dimension((p - half, q - half, half, half))
spin_b = dimension((p - half, q + half, half, half))
spin_c = dimension((p + half, q - half, half, half))
spin_d = dimension((p + half, q + half, half, half))
vec_p = dimension((p - 1, q, 0, 0))
vec_q = dimension((p, q - 1, 0, 0))
vec_two = dimension((p, q, 1, 0))
vec_negative = dimension((p, q + 1, 0, 0))
vec_last = dimension((p + 1, q, 0, 0))

assert sp.expand(spin_a + spin_b + spin_c + spin_d - 16 * dim_r) == 0
assert sp.expand(vec_p + vec_q + vec_two + vec_negative + vec_last - 9 * dim_r) == 0

spin_mean = (
    spin_a * (2 * q + d + 12)
    + spin_b * (d + 7)
    + spin_c * (5 - d)
    - spin_d * (2 * q + d)
)
vector_mean = (
    vec_p * (q + d + 7)
    + vec_q * (q + 6)
    + 2 * vec_two
    + vec_negative * (1 - q)
    - vec_last * (q + d)
)
assert sp.expand(spin_mean) == 0
assert sp.expand(vector_mean) == 0

# For q >= 1, F(t) is the source minus target positive-part sum.
# Its minima need only be checked at the four spin levels and at zero.
# The extreme levels give zero or an immediate nonnegative value.
# The remaining spin levels are b=d+7 and c=5-d.

at_b_outer = spin_a * (2 * q + 5) - 2 * vec_p * q
at_b_inner = at_b_outer - 2 * vec_q * (q - d - 1)

# This lower bound retains spin_c*(5-d) even when it is negative.
# The actual positive-part expression is therefore at least this polynomial.
at_zero_lower = (
    spin_a * (2 * q + d + 12)
    + spin_b * (d + 7)
    + spin_c * (5 - d)
    - 2 * (vec_p * (q + d + 7) + vec_q * (q + 6) + 2 * vec_two)
)

at_c_base = (
    spin_a * (2 * q + 2 * d + 7)
    + spin_b * (2 * d + 2)
    - 2 * (vec_p * (q + 2 * d + 2) + vec_q * (q + d + 1))
)
at_c_middle = at_c_base - 2 * vec_two * (d - 3)
at_c_far = (
    at_c_middle
    + 2 * dim_r * (d - 5)
    - 2 * vec_negative * (d - q - 4)
)

# q=0 is the one-row boundary. At t=0 it has an additional positive
# vector level 1; the other two nontrivial thresholds are absent spin branches.
one_row_zero = sp.factor((at_zero_lower - 2 * vec_negative).subs(q, 0))

certificates = {
    "b, q-d-1 <= 0": (at_b_outer, (d, q)),
    "b, q-d-1 >= 0": (at_b_inner, (d, q)),
    "zero, lower bound": (at_zero_lower, (d, q)),
    "c, d <= 3": (at_c_base, (d, q)),
    "c, 3 <= d <= q+4, lower bound": (at_c_middle, (d, q)),
    "c, d >= q+4": (at_c_far.subs(d, q + 4 + e), (e, q)),
    "one-row, zero, p >= 1": (one_row_zero.subs(d, e + 1), (e,)),
}

for label, (expression, variables) in certificates.items():
    polynomial = sp.Poly(sp.expand(expression), *variables)
    assert all(coefficient >= 0 for coefficient in polynomial.coeffs()), label
    print(label)
    print("  exact factorization:", sp.factor(expression))
    print("  nonnegative rational coefficients:", len(polynomial.coeffs()))

print("Every two-row highest weight satisfies the curvature majorization.")
