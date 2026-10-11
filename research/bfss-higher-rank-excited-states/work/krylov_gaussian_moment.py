"""Exact Gaussian moments for an SU(2) two-row determinant Krylov seed.

Run with ``uv run python <this-file>``.  No numerical quadrature is used.
The first two rows of Z (3 x 3) carry |det(Z_2 Z_2^t)^n|^2; the third
row is an ordinary complex Gaussian with E[z conjugate(z)] = 1.
The last three real rows are integrated by real Wishart identities.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import factorial
import json


VARIABLE_COUNT = 18
ZERO = (0,) * VARIABLE_COUNT


def constant(value):
    return {ZERO: Fraction(value)} if value else {}


def variable(index):
    exponent = list(ZERO)
    exponent[index] = 1
    return {tuple(exponent): Fraction(1)}


def add(*polynomials):
    answer = defaultdict(Fraction)
    for polynomial in polynomials:
        for exponent, value in polynomial.items():
            answer[exponent] += value
    return {exponent: value for exponent, value in answer.items() if value}


def scale(polynomial, value):
    return {exponent: coefficient * value for exponent, coefficient in polynomial.items()}


def multiply(*polynomials):
    answer = constant(1)
    for polynomial in polynomials:
        result = defaultdict(Fraction)
        for left, left_value in answer.items():
            for right, right_value in polynomial.items():
                exponent = tuple(a + b for a, b in zip(left, right))
                result[exponent] += left_value * right_value
        answer = {exponent: value for exponent, value in result.items() if value}
    return answer


def power(polynomial, exponent):
    answer = constant(1)
    for _ in range(exponent):
        answer = multiply(answer, polynomial)
    return answer


def conjugate(polynomial):
    return {exponent[9:] + exponent[:9]: value for exponent, value in polynomial.items()}


Z = [[variable(3 * row + color) for color in range(3)] for row in range(3)]
ZBAR = [[variable(9 + 3 * row + color) for color in range(3)] for row in range(3)]


def dot(left, right):
    return add(*(multiply(a, b) for a, b in zip(left, right)))


GRAM_DETERMINANT = add(
    multiply(dot(Z[0], Z[0]), dot(Z[1], Z[1])),
    scale(power(dot(Z[0], Z[1]), 2), -1),
)
SEED = power(GRAM_DETERMINANT, 2)
SEED_COEFFICIENT = {exponent[:9]: value for exponent, value in SEED.items()}


def factorial_product(exponent):
    answer = 1
    for entry in exponent:
        answer *= factorial(entry)
    return answer


SEED_NORM = sum(
    value * value * factorial_product(exponent)
    for exponent, value in SEED_COEFFICIENT.items()
)


@lru_cache(maxsize=None)
def monomial_moment(exponent):
    """Bargmann sum: integral |P|^2 z^u conjugate(z)^v / ||P||^2."""
    holomorphic, antiholomorphic = exponent[:9], exponent[9:]
    answer = Fraction(0)
    for seed_exponent, left_coefficient in SEED_COEFFICIENT.items():
        total = tuple(a + u for a, u in zip(seed_exponent, holomorphic))
        right_exponent = tuple(a - v for a, v in zip(total, antiholomorphic))
        right_coefficient = SEED_COEFFICIENT.get(right_exponent)
        if right_coefficient:
            answer += left_coefficient * right_coefficient * factorial_product(total)
    return answer / SEED_NORM


def expectation(polynomial):
    return sum(value * monomial_moment(exponent) for exponent, value in polynomial.items())


def compute(determinant_power=2):
    global SEED, SEED_COEFFICIENT, SEED_NORM
    if not isinstance(determinant_power, int) or determinant_power < 0:
        raise ValueError("The determinant power must be a nonnegative integer.")
    SEED = power(GRAM_DETERMINANT, determinant_power)
    SEED_COEFFICIENT = {exponent[:9]: value for exponent, value in SEED.items()}
    SEED_NORM = sum(
        value * value * factorial_product(exponent)
        for exponent, value in SEED_COEFFICIENT.items()
    )
    monomial_moment.cache_clear()
    t = add(*(dot(row, barrow) for row, barrow in zip(Z, ZBAR)))
    a = add(*(
        multiply(dot(Z[i], ZBAR[j]), dot(Z[j], ZBAR[i]))
        for i in range(3) for j in range(3)
    ))
    b = add(*(
        multiply(dot(Z[i], Z[j]), dot(ZBAR[i], ZBAR[j]))
        for i in range(3) for j in range(3)
    ))
    q = scale(add(a, b), Fraction(1, 2))
    wa = scale(add(power(t, 2), scale(q, -1)), Fraction(1, 2))
    expected_v = add(wa, scale(t, 3), constant(Fraction(9, 2)))

    # u = tr(Y), c = tr(SY), S = Re(Z^dagger Z), Y = sum_{I=7}^9 y_I y_I^t.
    # Y is real Wishart with three rows, three colors, covariance I/2.
    expected_tu = scale(t, Fraction(9, 2))
    expected_c = scale(t, Fraction(3, 2))
    expected_v_tu = add(
        scale(multiply(t, wa), Fraction(9, 2)),
        scale(power(t, 2), Fraction(33, 2)),
        scale(t, Fraction(117, 4)),
    )
    expected_v_c = add(
        scale(multiply(t, wa), Fraction(3, 2)),
        scale(power(t, 2), 6),
        scale(q, Fraction(-3, 2)),
        scale(t, Fraction(39, 4)),
    )
    b4_active = add(scale(power(t, 2), 184), scale(a, -24))
    expected_b4 = add(b4_active, scale(expected_tu, 16), scale(expected_c, 48))
    expected_v_b4 = add(
        multiply(b4_active, expected_v),
        scale(expected_v_tu, 16),
        scale(expected_v_c, 48),
    )

    quantities = {
        "one": constant(1), "t": t, "t2": power(t, 2),
        "a": a, "b": b, "q": q, "Wa_6_rows": wa, "V": expected_v,
        "B2": scale(t, 8), "V_B2": scale(multiply(t, expected_v), 8),
        "t_u": expected_tu, "c": expected_c,
        "V_t2": multiply(expected_v, power(t, 2)),
        "V_a": multiply(expected_v, a),
        "V_b": multiply(expected_v, b),
        "V_t_u": expected_v_tu, "V_c": expected_v_c,
        "B4": expected_b4, "V_B4": expected_v_b4,
    }
    values = {name: str(expectation(polynomial)) for name, polynomial in quantities.items()}
    assert values["one"] == "1"
    if determinant_power == 2:
        assert values["V"] == "134"
        assert values["B2"] == "136"
        assert values["V_B2"] == "19888"
    return {
        "normalization": "E[z conjugate(z)]=1; E[y^2]=1/2; P=det(Z_2 Z_2^t)^n",
        "determinant_power": determinant_power,
        "seed_monomial_count": len(SEED_COEFFICIENT),
        "seed_norm": str(SEED_NORM),
        "B4_formula": "184 t^2 - 24 a + 16 t u + 48 c",
        "moment": values,
        "moment_cache_size": monomial_moment.cache_info().currsize,
    }


if __name__ == "__main__":
    import sys

    determinant_power = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    print(json.dumps(compute(determinant_power), indent=2))
