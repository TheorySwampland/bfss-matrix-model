"""Exact radial half-density commutator and finite-flow coefficients.

Run with: uv run --with sympy python radial-threshold-coordinate.py

Here c = 3/(2 omega**3) = 1/omega, omega = sqrt(3/2).
L is the nonnegative spherical eigenvalue ell*(ell+7).
"""

import sympy as sp


r, c, t, angular = sp.symbols("r c t L", positive=True)
f = sp.Function("f")(r)


def kinetic_full(value):
    return -(sp.diff(value, r, 2) + 8 * sp.diff(value, r) / r
             - angular * value / r**2) / 2


def generator_full(value):
    return c * (sp.diff(value, r) / r**2 + 3 * value / r**3)


def kinetic_flat(value):
    return -sp.diff(value, r, 2) / 2 + (angular + 12) * value / (2 * r**2)


def generator_flat(value):
    return c * (sp.diff(value, r) / r**2 - value / r**3)


full_commutator = sp.expand(
    kinetic_full(generator_full(f)) - generator_full(kinetic_full(f))
)
flat_commutator = sp.expand(
    kinetic_flat(generator_flat(f)) - generator_flat(kinetic_flat(f))
)
full_expected = c * (2 * sp.diff(f, r, 2) / r**3
                     + 10 * sp.diff(f, r) / r**4
                     + (angular + 18) * f / r**5)
flat_expected = c * (2 * sp.diff(f, r, 2) / r**3
                     - 6 * sp.diff(f, r) / r**4
                     + (angular + 18) * f / r**5)
assert sp.simplify(full_commutator - full_expected) == 0
assert sp.simplify(flat_commutator - flat_expected) == 0
print("Full radial commutator:", full_expected)
print("Flat radial commutator:", flat_expected)

rho = (r**3 + 3 * c * t) ** sp.Rational(1, 3)
alpha = rho**4 / r**4
jacobian = sp.diff(rho, r)
half_density_scalar = (
    sp.diff(jacobian, r, 2) / (4 * jacobian**3)
    - sp.Rational(5, 8) * sp.diff(jacobian, r) ** 2 / jacobian**4
)
exact_residuals = [
    sp.simplify(jacobian**-2 - alpha),
    sp.simplify(sp.diff(jacobian, r) / jacobian**3
                + sp.diff(alpha, r) / 2),
    sp.simplify(half_density_scalar + 6 * c * t * rho / r**6),
]
assert exact_residuals == [0, 0, 0]
print("All-time half-density conjugation residuals (second, first, scalar):",
      exact_residuals)
print("Exact half-density scalar:", sp.simplify(half_density_scalar))
flat_coefficients = [
    -alpha / 2,
    -sp.diff(alpha, r) / 2,
    (angular + 12) / (2 * rho**2) - 6 * c * t * rho / r**6,
]
expected_linear = [-2 * c / r**3, 6 * c / r**4,
                   -c * (angular + 18) / r**5]
for coefficient, expected in zip(flat_coefficients, expected_linear):
    assert sp.simplify(sp.diff(coefficient, t).subs(t, 0) - expected) == 0
print("Finite flat kinetic coefficient:", flat_coefficients[0])
print("Finite flat first-derivative coefficient:",
      sp.simplify(flat_coefficients[1]))
print("Finite flat potential:", flat_coefficients[2])
print("Linear-in-flow coefficient [K,T]:", expected_linear)

omega = sp.sqrt(sp.Rational(3, 2))
print("c =", sp.simplify(3 / (2 * omega**3)))
assert sp.simplify(3 / (2 * omega**3) - 1 / omega) == 0
print("All displayed identities simplify exactly to zero residual.")
