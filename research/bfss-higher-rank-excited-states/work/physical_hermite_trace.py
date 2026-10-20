"""Exact SU(3) gauge-singlet Hermite counts and full first trace moments.

Run with uv run physical_hermite_trace.py --degree 12 --output <path>.
Only integer Laurent-polynomial arithmetic is used for the group integration.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

Weight = tuple[int, int]
Laurent = dict[Weight, int]
ROOT = ((1, 0), (0, 1), (1, 1))
ALL_ROOT = ROOT + tuple((-x, -y) for x, y in ROOT)
ZERO = (0, 0)


def add(left: Laurent, right: Laurent, scale: int = 1) -> Laurent:
    result = defaultdict(int, left)
    for weight, value in right.items():
        result[weight] += scale * value
    return {weight: value for weight, value in result.items() if value}


def multiply(left: Laurent, right: Laurent) -> Laurent:
    result: defaultdict[Weight, int] = defaultdict(int)
    for (a, b), av in left.items():
        for (c, d), bv in right.items():
            result[a + c, b + d] += av * bv
    return {weight: value for weight, value in result.items() if value}


def shifted(poly: Laurent, weight: Weight, scale: int = 1) -> Laurent:
    a, b = weight
    return {(c + a, d + b): scale * value for (c, d), value in poly.items()}


def root_factor(root: Weight, power: int, sign: int = 1) -> Laurent:
    return {
        (j * root[0], j * root[1]): comb(power, j) * sign**j
        for j in range(power + 1)
    }


def fermion_character(removed: tuple[Weight, ...] = ()) -> Laurent:
    """det(1+Ad)^8, with selected factors (1+z^root) removed."""
    result = {ZERO: 2**16}
    for root in ALL_ROOT:
        result = multiply(result, root_factor(root, 8 - removed.count(root)))
    return result


def weyl_denominator() -> Laurent:
    result = {ZERO: 1}
    for root in ALL_ROOT:
        result = multiply(result, root_factor(root, 1, -1))
    return result


def integrate(poly: Laurent, denominator: Laurent) -> int:
    constant = sum(
        value * poly.get((-a, -b), 0)
        for (a, b), value in denominator.items()
    )
    quotient, remainder = divmod(constant, 6)
    if remainder:
        raise ArithmeticError("Weyl integral is not integral")
    return quotient


def pair_integral(left: Laurent, right: Laurent) -> int:
    """Constant term of a product whose Weyl factor is already included."""
    constant = sum(
        value * right.get((-a, -b), 0) for (a, b), value in left.items()
    )
    quotient, remainder = divmod(constant, 6)
    if remainder:
        raise ArithmeticError("Weyl integral is not integral")
    return quotient


def boson_character(degree: int) -> list[Laurent]:
    """Coefficient of det(1-t Ad)^(-9), by the Newton recurrence."""
    result = [{ZERO: 1}]
    for k in range(1, degree + 1):
        numerator: Laurent = {}
        for j in range(1, k + 1):
            numerator = add(numerator, result[k - j], 18)
            for a, b in ALL_ROOT:
                numerator = add(
                    numerator, shifted(result[k - j], (j * a, j * b)), 9
                )
        if any(value % k for value in numerator.values()):
            raise ArithmeticError("Symmetric-power coefficient is not integral")
        result.append({weight: value // k for weight, value in numerator.items()})
    return result


def series_product(
    left: list[Laurent], right: list[Laurent], degree: int
) -> list[Laurent]:
    result = []
    for k in range(degree + 1):
        term: Laurent = {}
        for j in range(k + 1):
            term = add(term, multiply(left[j], right[k - j]))
        result.append(term)
    return result


def covariance_series(root: Weight, degree: int) -> list[Laurent]:
    """2 omega times the twisted position covariance in a root plane."""
    result = [{ZERO: 1}]
    for j in range(1, degree + 1):
        result.append(
            {(j * root[0], j * root[1]): 1, (-j * root[0], -j * root[1]): 1}
        )
    return result


def potential_series(degree: int) -> list[Laurent]:
    """(2 omega)^2 f_abc f_a'b'c C_aa' C_bb'."""
    cartan = [{ZERO: 1}] + [{ZERO: 2} for _ in range(degree)]
    root_covariance = [covariance_series(root, degree) for root in ROOT]
    result: list[Laurent] = [{} for _ in range(degree + 1)]
    terms = []
    for covariance in root_covariance:
        terms.append((8, cartan, covariance))
        terms.append((4, covariance, covariance))
    for i in range(3):
        for j in range(i + 1, 3):
            terms.append((4, root_covariance[i], root_covariance[j]))
    for scale, left, right in terms:
        product = series_product(left, right, degree)
        for k in range(degree + 1):
            result[k] = add(result[k], product[k], scale)
    return result


def fermion_yukawa_character() -> Laurent:
    """F times the dimensionless color contraction K in the companion note.

    The normalized root covariance is g(z)=z/(1+z). Every denominator
    cancels one of the eight explicit fermion-character factors.
    """
    result = {weight: 6 * value for weight, value in fermion_character().items()}

    def product(left: Weight, right: Weight) -> Laurent:
        return shifted(
            fermion_character((left, right)),
            (left[0] + right[0], left[1] + right[1]),
        )

    for root in ROOT:
        negative = (-root[0], -root[1])
        result = add(result, product(root, negative), 4)
    first, second, third = ROOT
    triple = (first, second, (-third[0], -third[1]))
    for i in range(3):
        for j in range(i + 1, 3):
            result = add(result, product(triple[i], triple[j]), 2)
            result = add(
                result,
                product(
                    (-triple[i][0], -triple[i][1]),
                    (-triple[j][0], -triple[j][1]),
                ),
                2,
            )
    return result


def fraction_record(value: Fraction) -> dict[str, int | float]:
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "decimal": float(value),
    }


def calculate(degree: int) -> dict:
    denominator = weyl_denominator()
    if integrate({ZERO: 1}, denominator) != 1:
        raise ArithmeticError("Haar normalization failed")
    fermion = fermion_character()
    weighted_fermion = multiply(fermion, denominator)
    boson = boson_character(degree)
    potential = potential_series(degree)
    boson_potential = series_product(boson, potential, degree)
    shell = []
    cumulative_dimension = 0
    cumulative_kinetic = Fraction(0)
    cumulative_potential = Fraction(0)
    for k in range(degree + 1):
        count = pair_integral(weighted_fermion, boson[k])
        potential_contraction = pair_integral(weighted_fermion, boson_potential[k])
        if count <= 0 or count % 2:
            raise ArithmeticError("Physical count or parity check failed")
        if sum(boson[k].values()) != comb(71 + k, k):
            raise ArithmeticError("Ambient boson-character dimension failed")
        kinetic = Fraction(k + 36, 2) * count
        quartic = Fraction(9, 2) * potential_contraction
        cumulative_dimension += count
        cumulative_kinetic += kinetic
        cumulative_potential += quartic
        shell.append(
            {
                "degree": k,
                "dimension": count,
                "even_dimension": count // 2,
                "odd_dimension": count // 2,
                "cumulative_dimension": cumulative_dimension,
                "first_moment_omega_coefficient": fraction_record(kinetic),
                "first_moment_inverse_omega_squared_coefficient": fraction_record(quartic),
                "cumulative_first_moment_omega_coefficient": fraction_record(
                    cumulative_kinetic
                ),
                "cumulative_first_moment_inverse_omega_squared_coefficient": fraction_record(
                    cumulative_potential
                ),
                "mean_kinetic_omega_coefficient": fraction_record(kinetic / count),
                "mean_quartic_inverse_omega_squared_coefficient": fraction_record(
                    quartic / count
                ),
            }
        )
    singlet_dimension = shell[0]["dimension"]
    yukawa_integral = integrate(fermion_yukawa_character(), denominator)
    yukawa_coefficient = Fraction(36 * yukawa_integral, singlet_dimension)
    return {
        "method": "Exact A2 root-lattice Weyl constant term; full Clifford fiber",
        "rank": 3,
        "boson_dimension": 72,
        "fermion_dimension": 2**64,
        "maximum_degree": degree,
        "fermion_character_laurent_term_count": len(fermion),
        "haar_normalization": 1,
        "shell": shell,
        "zero_shell": {
            "dimension": singlet_dimension,
            "first_moment_per_vector": "18*omega + 216/omega^2",
            "yukawa_square_inverse_omega_coefficient": fraction_record(
                yukawa_coefficient
            ),
            "second_moment_per_vector": {
                "omega_squared_coefficient": 333,
                "inverse_omega_coefficient": fraction_record(
                    7344 + yukawa_coefficient
                ),
                "inverse_omega_fourth_coefficient": 52326,
            },
        },
        "scope": (
            "Exact physical trace data, not a capture bound, finite compression "
            "spectrum, or point-spectrum certificate."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    if not 0 <= arguments.degree <= 32:
        parser.error("--degree must be between 0 and 32")
    result = calculate(arguments.degree)
    arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"exact shell count through degree {arguments.degree}")
    for row in result["shell"]:
        print(
            f"k={row['degree']:2d}  dimension={row['dimension']}  "
            f"cutoff_dimension={row['cumulative_dimension']}"
        )
    print(
        "zero-shell average Yukawa-square coefficient:",
        result["zero_shell"]["yukawa_square_inverse_omega_coefficient"],
    )


if __name__ == "__main__":
    main()
