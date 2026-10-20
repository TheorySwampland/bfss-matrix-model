"""Compute the Spin(9)-invariant degree-eight element in the active Cl(16).

This finite algebra has sixteen charge generators. It is not the microscopic
SU(3) Clifford space, and the calculation contains no BFSS spectral moments.
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path


Polynomial = dict[int, int]
Matrix = list[list[int]]


def conjugate(vector: list[int]) -> list[int]:
    return vector[:1] + [-value for value in vector[1:]]


def cayley_dickson(left: list[int], right: list[int]) -> list[int]:
    if len(left) == 1:
        return [left[0] * right[0]]
    half = len(left) // 2
    a, b = left[:half], left[half:]
    c, d = right[:half], right[half:]
    ac = cayley_dickson(a, c)
    db = cayley_dickson(conjugate(d), b)
    da = cayley_dickson(d, a)
    bc = cayley_dickson(b, conjugate(c))
    return [x - y for x, y in zip(ac, db)] + [x + y for x, y in zip(da, bc)]


def matmul(left: Matrix, right: Matrix) -> Matrix:
    size = len(left)
    answer = [[0] * size for _ in range(size)]
    for i in range(size):
        for j, value in enumerate(left[i]):
            if value:
                for k, other in enumerate(right[j]):
                    answer[i][k] += value * other
    return answer


def gamma_matrix() -> list[Matrix]:
    basis = [[int(i == j) for i in range(8)] for j in range(8)]
    result: list[Matrix] = []
    for index in range(1, 8):
        columns = [cayley_dickson(basis[index], vector) for vector in basis]
        left = [[columns[j][i] for j in range(8)] for i in range(8)]
        matrix = [[0] * 16 for _ in range(16)]
        for i in range(8):
            for j in range(8):
                matrix[i][j + 8] = left[i][j]
                matrix[i + 8][j] = -left[i][j]
        result.append(matrix)
    result.append([
        [int((i < 8 and j == i + 8) or (i >= 8 and j == i - 8))
         for j in range(16)] for i in range(16)
    ])
    result.append([
        [int(i == j) * (1 if i < 8 else -1) for j in range(16)]
        for i in range(16)
    ])
    for i, left in enumerate(result):
        assert all(left[a][b] == left[b][a] for a in range(16) for b in range(16))
        for j, right in enumerate(result):
            product = matmul(left, right)
            reverse = matmul(right, left)
            assert all(
                product[a][b] + reverse[a][b] == 2 * int(i == j and a == b)
                for a in range(16) for b in range(16)
            )
    return result


@lru_cache(maxsize=262144)
def blade_product(left: int, right: int) -> tuple[int, int]:
    inversion = 0
    current = left
    while current:
        bit = current & -current
        inversion ^= (right & (bit - 1)).bit_count() & 1
        current ^= bit
    return left ^ right, -1 if inversion else 1


def add_product(target: dict[int, int], left: Polynomial, right: Polynomial) -> None:
    for a, x in left.items():
        for b, y in right.items():
            mask, sign = blade_product(a, b)
            target[mask] += sign * x * y


def clean(polynomial: dict[int, int]) -> Polynomial:
    return {mask: value for mask, value in polynomial.items() if value}


def pair_pfaffian(mask: int, skew: Matrix) -> int:
    if not mask:
        return 1
    index = [i for i in range(16) if mask & (1 << i)]
    first = index[0]
    for position, partner in enumerate(index[1:], 1):
        value = skew[first][partner]
        if value:
            return (
                (1 if position % 2 else -1) * value
                * pair_pfaffian(mask ^ (1 << first) ^ (1 << partner), skew)
            )
    return 0


def main() -> None:
    gamma = gamma_matrix()
    spin: list[list[Polynomial]] = [[{} for _ in range(9)] for _ in range(9)]
    complex_structure = matmul(gamma[0], gamma[1])
    for i in range(9):
        for j in range(i + 1, 9):
            product = matmul(gamma[i], gamma[j])
            spin[i][j] = {
                (1 << a) | (1 << b): product[a][b]
                for a in range(16) for b in range(a + 1, 16) if product[a][b]
            }
            spin[j][i] = {mask: -value for mask, value in spin[i][j].items()}

    quadratic: dict[int, int] = defaultdict(int)
    for i in range(9):
        for j in range(i + 1, 9):
            add_product(quadratic, spin[i][j], spin[i][j])
    assert clean(quadratic) == {0: -288}  # L_ij = -i U_ij / 4.

    square: list[list[Polynomial]] = [[{} for _ in range(9)] for _ in range(9)]
    for i in range(9):
        for k in range(9):
            terms: dict[int, int] = defaultdict(int)
            for j in range(9):
                add_product(terms, spin[i][j], spin[j][k])
            square[i][k] = clean(terms)
    quartic: dict[int, int] = defaultdict(int)
    for i in range(9):
        for k in range(9):
            add_product(quartic, square[i][k], square[k][i])
    quartic = clean(quartic)
    assert {mask.bit_count() for mask in quartic} == {0, 8}
    scalar = F(quartic[0], 256)
    degree_eight = {mask: value for mask, value in quartic.items() if mask}
    vacuum_shift = sum(
        value * pair_pfaffian(mask, complex_structure)
        for mask, value in degree_eight.items()
    )
    beta = F(vacuum_shift, 256 * 21)
    assert beta
    coefficients = {mask: F(value, 256) / beta for mask, value in degree_eight.items()}
    denominator = math.lcm(*(value.denominator for value in coefficients.values()))
    numerator = {mask: int(value * denominator) for mask, value in coefficients.items()}
    minimal: dict[int, int] = defaultdict(int)
    add_product(minimal, numerator, numerator)
    for mask, value in numerator.items():
        minimal[mask] -= 10 * denominator * value
    minimal = clean(minimal)
    expected = F(231, 2) * denominator**2
    assert expected.denominator == 1
    assert set(minimal) == {0, (1 << 16) - 1}
    assert minimal[0] == expected
    chirality_sign = minimal[(1 << 16) - 1] // int(expected)
    assert chirality_sign in (-1, 1)
    chirality_product: dict[int, int] = defaultdict(int)
    add_product(chirality_product, {(1 << 16) - 1: chirality_sign}, numerator)
    assert clean(chirality_product) == numerator
    result = {
        "scope": "Exact finite active Cl(16) algebra; no physical BFSS spectral moment evaluated.",
        "generator_convention": "{c_a,c_b}=2 delta_ab; masks in increasing generator order",
        "spin_generator_convention": "L_ij=-i/8 sum_ab c_a Gamma_ij[a,b] c_b",
        "quadratic_spin9_casimir": 18,
        "quartic_definition": "sum_ijkl L_ij L_jk L_kl L_li",
        "quartic_scalar": str(scalar),
        "quartic_omega_coefficient": str(beta),
        "omega_denominator": denominator,
        "omega_term_count": len(numerator),
        "omega_coefficient_histogram": {
            str(value): list(numerator.values()).count(value) for value in sorted(set(numerator.values()))
        },
        "chirality_volume_sign": chirality_sign,
        "minimal_identity": "Omega^2=10 Omega+(231/2)(I+Gamma_star)",
        "eigenvalue_multiplicity": {"21": 44, "-11": 84, "0": 128},
        "omega_integer_blade_coefficient": {
            str(mask): value for mask, value in sorted(numerator.items())
        },
        "gamma_matrix": gamma,
    }
    path = Path(__file__).with_name("active-clifford-invariant.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key not in ("omega_integer_blade_coefficient", "gamma_matrix")
    }, indent=2))


if __name__ == "__main__":
    main()
