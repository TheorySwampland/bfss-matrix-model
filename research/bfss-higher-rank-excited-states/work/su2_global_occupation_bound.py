"""Exact rational certificate for the global SU(2) bound at mu_2 >= 9.

Run from the repository root:
    uv run python research/bfss-higher-rank-excited-states/work/su2_global_occupation_bound.py

Only the Python standard library is needed. All proof assertions use Fraction;
floating-point output is descriptive and is never used to prove an inequality.
"""

from fractions import Fraction as F
import json
import math


def multiply(left, right):
    """Multiply coefficient lists in ascending degree order."""
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right):
            result[i + j] += value * other
    return result


def evaluate(coefficients, value):
    result = F(0)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def certificate():
    eta0, eta1 = F(3, 10), F(2, 3)
    sqrt_eta1_lower = F(81649, 100000)
    sqrt_eta0_upper = F(54773, 100000)
    sqrt_product_upper = F(44722, 100000)
    assert sqrt_eta1_lower**2 < eta1
    assert sqrt_eta0_upper**2 > eta0
    assert sqrt_product_upper**2 > eta0 * eta1
    tangent_lower = (sqrt_eta1_lower - sqrt_eta0_upper) / (1 + sqrt_product_upper)
    x = F(1857, 10000)
    assert tangent_lower > x > 0
    angle_lower = x - x**3 / 3
    ims_rational_upper = F(22, 7)**2 / (8 * angle_lower**2)
    ims_budget = F(147, 4)
    assert ims_rational_upper < ims_budget

    spherical_reserve = F(2401, 4)
    kappa, delta, a, epsilon = F(81, 200), F(19, 200), F(9, 10), F(11, 20)
    assert kappa + delta == F(1, 2)
    assert a**2 == 2 * kappa
    assert epsilon == 1 - a / 2
    assert delta * spherical_reserve > ims_budget
    geometry_cost = 7 + 2 / (1 - eta1)**2 - 1 / (1 - eta1)
    assert geometry_cost == 22
    cone_inverse_square = (delta * spherical_reserve - ims_budget) / (1 + eta1)
    cone_inverse_square += kappa * (F(49, 4) - geometry_cost)
    assert cone_inverse_square == F(16431, 2000)
    radical_squared = 16 * (epsilon**2 + 4 * eta1)
    assert radical_squared == F(3563, 75)
    linear_rational_part = 15 * a - 8 + 4 * epsilon
    assert linear_rational_part == F(77, 10)
    linear_lower = F(4, 5)
    assert (linear_rational_part - linear_lower)**2 > radical_squared
    cone_energy_cube_lower = F(27, 2) * linear_lower**2 * cone_inverse_square
    assert cone_energy_cube_lower == F(443637, 6250) > 4**3

    outer_inverse_square = spherical_reserve / 2 - ims_budget
    assert outer_inverse_square == F(2107, 8)
    quartic_lower = eta0 / (1 + eta0)**2
    assert quartic_lower == F(30, 169)
    sqrt2_upper = F(707107, 500000)
    sqrt_two_thirds_upper = F(816497, 1000000)
    assert sqrt2_upper**2 > 2
    assert sqrt_two_thirds_upper**2 > F(2, 3)
    linear_outer_upper = F(312, 25)
    assert 8 * sqrt2_upper + 8 * sqrt_two_thirds_upper * quartic_lower < linear_outer_upper
    assert 16 * sqrt_two_thirds_upper < 14
    assert 8 * sqrt_two_thirds_upper < 8
    small_radius_lower = outer_inverse_square / 4 - 28
    assert small_radius_lower == F(1211, 32) > 4

    c, b, rstar = quartic_lower, linear_outer_upper, F(10, 3)
    g = [outer_inverse_square, F(0), F(-4), -b, F(0), F(0), c]
    derivative = [i * coefficient for i, coefficient in enumerate(g)][1:]
    gstar, derivative_star = evaluate(g, rstar), evaluate(derivative, rstar)
    q = [5 * c * rstar**4 - 2 * b * rstar - 4,
         4 * c * rstar**3 - b, 3 * c * rstar**2, 2 * c * rstar, c]
    assert all(coefficient > 0 for coefficient in q)
    reconstructed = multiply([rstar**2, -2 * rstar, F(1)], q)
    reconstructed[0] += gstar - derivative_star * rstar
    reconstructed[1] += derivative_star
    assert reconstructed == g
    assert q[1] == F(525448, 38025)
    assert q[0] == F(510532, 22815)
    assert gstar == F(69929, 328536)
    assert derivative_star == F(-19888, 4563)
    polynomial_margin = gstar - derivative_star**2 / (4 * q[0])
    assert polynomial_margin == F(2342347, 3812003208) > 0

    beta_gap = math.atan(math.sqrt(float(eta1))) - math.atan(math.sqrt(float(eta0)))
    ims_value = math.pi**2 / (8 * beta_gap**2)
    cone_gamma = float(linear_rational_part) - math.sqrt(float(radical_squared))
    cone_c = float(F(60531, 2000)) - 3 * ims_value / 5
    optimum_a = (8 + math.sqrt(64 + 1800 * 2401 / 2384)) / 60
    ceiling = 3 * ((15 * optimum_a - 8)**2 * (2401 - 2384 * optimum_a**2) / 16)**(1 / 3)
    return {
        "exact_certificate": "PASS",
        "uniform_energy_lower_bound": 4,
        "minimum_internal_second_weight": 9,
        "ims_rational_upper": str(ims_rational_upper),
        "ims_budget": str(ims_budget),
        "cone_energy_cube_lower": str(cone_energy_cube_lower),
        "small_radius_lower": str(small_radius_lower),
        "outer_polynomial_margin": str(polynomial_margin),
        "descriptive_decimal": {
            "ims_constant": ims_value,
            "ims_rational_upper": float(ims_rational_upper),
            "cone_energy_before_rational_relaxation": 3 * (cone_gamma**2 * cone_c / 2)**(1 / 3),
            "outer_polynomial_margin": float(polynomial_margin),
            "zero_width_scalar_method_ceiling": ceiling,
        },
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
