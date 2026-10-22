#!/usr/bin/env python3
"""Exact fixed coefficient in [C, Q_SO(8)^2] for the SU(3) BFSS fermion.

Run with: uv run research/bfss-low-temperature-energy-2/work/effective-color-structure.py

Conventions: {psi_p, psi_q} = delta_pq, eta = sqrt(2) psi, and
f_abc f_dbc = 6 delta_ad. The color basis is t_a = lambda_a / sqrt(2)
in standard Gell-Mann order. All arithmetic lies in Q(sqrt(3)); a pair
(a, b) denotes a + b sqrt(3).

The script constructs the entire Clifford degree-four part of 4 C,
where C = sum_{I,a} B_Ia^2. It then evaluates only the prescribed
degree-six monomial. No Fock-space matrix or coefficient search is used.
The omitted scalar parts commute, and these quadratic-operator squares
have no degree-two part, so the extracted commutator coefficient is exact.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations


GAMMA_WORDS = (
    "ZIII", "XIII", "YYII", "YZYI", "YXYZ", "YZZY", "YXIY", "YZXY", "YXYX"
)
FLAVOR_COUNT = 16
COLOR_COUNT = 8


def gamma_entries(word):
    """Return nonzero entries of a real symmetric Cl(9) gamma matrix.

    I, X, Z are the usual real Pauli matrices; Y = [[0, -1], [1, 0]].
    The four tensor factors use the most significant bit first.
    """
    entries = []
    for column in range(FLAVOR_COUNT):
        row = column
        sign = (-1) ** (word.count("Y") // 2)
        for position, letter in enumerate(word):
            bit = 3 - position
            occupied = (column >> bit) & 1
            if letter in "XY":
                row ^= 1 << bit
            if letter in "ZY" and occupied:
                sign *= -1
        entries.append((row, column, sign))
    return entries


def permutation_sign(permutation):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation))
        for j in range(i + 1, len(permutation))
    )
    return (-1) ** inversions


def color_structure():
    """Store F = sqrt(2) f = 2 f_standard without irrational denominators."""
    structure = {}
    seed = (
        ((1, 2, 3), (2, 0)),
        ((1, 4, 7), (1, 0)),
        ((1, 5, 6), (-1, 0)),
        ((2, 4, 6), (1, 0)),
        ((2, 5, 7), (1, 0)),
        ((3, 4, 5), (1, 0)),
        ((3, 6, 7), (-1, 0)),
        ((4, 5, 8), (0, 1)),
        ((6, 7, 8), (0, 1)),
    )
    for triple, value in seed:
        for permutation in permutations(range(3)):
            sign = permutation_sign(permutation)
            key = tuple(triple[i] - 1 for i in permutation)
            structure[key] = (sign * value[0], sign * value[1])
    return structure


def multiply_quadratic_field(left, right):
    a, b = left
    c, d = right
    return a * c + 3 * b * d, a * d + b * c


def clifford_sign(left, right):
    """Sign of eta_left eta_right in ascending order, with eta_p^2 = 1."""
    parity = 0
    while left:
        lowest = left & -left
        parity ^= (right & (lowest - 1)).bit_count() & 1
        left -= lowest
    return 1 if parity == 0 else -1


def quartic_interaction(structure):
    """Construct all coefficients of the degree-four part of 4 C."""
    coefficients = defaultdict(lambda: [0, 0])
    for word in GAMMA_WORDS:
        for a in range(COLOR_COUNT):
            bilinear = []
            for b, c in combinations(range(COLOR_COUNT), 2):
                if (a, b, c) not in structure:
                    continue
                value = structure[a, b, c]
                for alpha, beta, sign in gamma_entries(word):
                    p = COLOR_COUNT * alpha + b
                    q = COLOR_COUNT * beta + c
                    sign *= 1 if p < q else -1
                    mask = (1 << p) | (1 << q)
                    bilinear.append((mask, (sign * value[0], sign * value[1])))
            for (left, x), (right, y) in combinations(bilinear, 2):
                if left & right:
                    continue
                sign = -clifford_sign(left, right)
                product = multiply_quadratic_field(x, y)
                destination = coefficients[left ^ right]
                destination[0] += sign * product[0]
                destination[1] += sign * product[1]
    return {mask: tuple(value) for mask, value in coefficients.items() if any(value)}


def color_casimir_rectangle():
    """Each returned monomial has coefficient -1 in 2 Q_SO(8)^2."""
    for alpha, beta in combinations(range(FLAVOR_COUNT), 2):
        for b, c in combinations(range(COLOR_COUNT), 2):
            yield sum(
                1 << index
                for index in (
                    COLOR_COUNT * alpha + b,
                    COLOR_COUNT * alpha + c,
                    COLOR_COUNT * beta + b,
                    COLOR_COUNT * beta + c,
                )
            )


def decode(mask):
    return [
        (index // COLOR_COUNT + 1, index % COLOR_COUNT + 1)
        for index in range(FLAVOR_COUNT * COLOR_COUNT)
        if (mask >> index) & 1
    ]


def fixed_coefficient(quartic, target):
    """Coefficient in [4 C, 2 Q_SO(8)^2], including every possible term."""
    answer = [0, 0]
    contribution = []
    for rectangle in color_casimir_rectangle():
        # One contracted eta leaves three of this rectangle's indices.
        if (rectangle & target).bit_count() != 3:
            continue
        interaction = rectangle ^ target
        if interaction not in quartic:
            continue
        # The two degree-four monomials anticommute when sharing one eta.
        factor = -2 * clifford_sign(interaction, rectangle)
        x, y = quartic[interaction]
        value = (factor * x, factor * y)
        answer[0] += value[0]
        answer[1] += value[1]
        contribution.append((interaction, rectangle, value))
    return tuple(answer), contribution


def main():
    quartic = quartic_interaction(color_structure())
    target_index = ((1, 2), (1, 8), (2, 1), (2, 2), (9, 1), (9, 8))
    target = sum(
        1 << (COLOR_COUNT * (flavor - 1) + color - 1)
        for flavor, color in target_index
    )
    value, contribution = fixed_coefficient(quartic, target)
    assert value == (-24, 0), value
    assert len(contribution) == 2, contribution
    assert sorted(term[2] for term in contribution) == [(-16, 0), (-8, 0)]

    eta_coefficient = Fraction(value[0], 8)
    # Six eta factors equal 8 times the corresponding psi monomial.
    psi_coefficient = 8 * eta_coefficient
    assert eta_coefficient == -3
    assert psi_coefficient == -24

    print(f"Exact degree-four support of 4 C: {len(quartic)} monomials")
    print(f"Fixed target (flavor, color), 1-based: {list(target_index)}")
    print("Two nonzero contributions to [C, Q_SO(8)^2]:")
    for interaction, rectangle, term in contribution:
        print(
            f"  C {decode(interaction)}; Q^2 {decode(rectangle)}: "
            f"eta coefficient {Fraction(term[0], 8)}, psi coefficient {term[0]}"
        )
    print(f"Total eta coefficient: {eta_coefficient}")
    print(f"Total psi coefficient: {psi_coefficient}")
    print("PASS: the prescribed commutator coefficient is nonzero.")


if __name__ == "__main__":
    main()
