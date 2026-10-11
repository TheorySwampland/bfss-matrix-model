"""Exact finite character certificate for constant SU(2) fermion seeds.

Run with: uv run research/bfss-higher-rank-excited-states/work/fermion-seed-character.py
All tuples use doubled orthogonal Spin(9) weights; all arithmetic is integral.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def exterior_character(weights, degree):
    return Counter(
        tuple(map(sum, zip(*selected)))
        for selected in combinations(weights, degree)
    )


zero = (0, 0, 0, 0)
spinor = list(product((-1, 1), repeat=4))
vector = [zero] + [
    tuple(2 * sign if coordinate == axis else 0 for coordinate in range(4))
    for axis in range(4)
    for sign in (-1, 1)
]

# F = Sym^2_0(V) + exterior^3(V) + V tensor S - S.
single_color = Counter()
for index, left in enumerate(vector):
    for right in vector[index:]:
        single_color[add(left, right)] += 1
single_color[zero] -= 1
single_color.update(exterior_character(vector, 3))
for left in vector:
    for right in spinor:
        single_color[add(left, right)] += 1
for weight in spinor:
    single_color[weight] -= 1

# The gauge-singlet character is F * (exterior^8(S) - exterior^7(S)).
gauge_singlet = Counter()
for degree, sign in ((8, 1), (7, -1)):
    exterior = exterior_character(spinor, degree)
    for left, left_multiplicity in single_color.items():
        for right, right_multiplicity in exterior.items():
            gauge_singlet[add(left, right)] += (
                sign * left_multiplicity * right_multiplicity
            )

# Signed permutations are the Weyl group of B_4.
rho = (7, 5, 3, 1)
weyl_rho = []
for permutation in permutations(range(4)):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(4)
        for j in range(i + 1, 4)
    )
    for signs in product((-1, 1), repeat=4):
        weight = tuple(signs[i] * rho[permutation[i]] for i in range(4))
        determinant = (-1) ** inversions
        for sign in signs:
            determinant *= sign
        weyl_rho.append((weight, determinant))


def certificate(highest_weight):
    shifted = add(tuple(2 * x for x in highest_weight), rho)
    positive = sum(
        gauge_singlet[subtract(shifted, weight)]
        for weight, sign in weyl_rho
        if sign == 1
    )
    negative = sum(
        gauge_singlet[subtract(shifted, weight)]
        for weight, sign in weyl_rho
        if sign == -1
    )
    return positive, negative, positive - negative


if __name__ == "__main__":
    print(f"Single-color dimension: {sum(single_color.values())}")
    print(f"Gauge-singlet dimension: {sum(gauge_singlet.values())}")
    seed_weights = (
        (0, 0, 0, 0),
        (1, 1, 1, 1),
        (2, 1, 1, 1),
        (3, 1, 0, 0),
        (Fraction(3, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
    )
    for highest_weight in seed_weights:
        positive, negative, multiplicity = certificate(highest_weight)
        label = "(" + ", ".join(str(x) for x in highest_weight) + ")"
        print(f"{label}: {positive} - {negative} = {multiplicity}")
