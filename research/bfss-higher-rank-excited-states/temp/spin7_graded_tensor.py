"""Exact B3 characters for graded tensor powers of (1 + 7 | 8).

All weights are stored in doubled orthogonal coordinates.  Decomposition uses
the Weyl denominator, and an independent signed-orbit reconstruction checks
the entire resulting numerator.  No numerical arithmetic or external package
is used.  Run with ``uv run python <this file>``.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product


RHO = (5, 3, 1)
ZERO = (0, 0, 0)


def clean(character):
    return Counter({weight: multiplicity for weight, multiplicity in character.items()
                    if multiplicity})


def add(left, right):
    result = left.copy()
    result.update(right)
    return clean(result)


def tensor(left, right):
    result = Counter()
    for a, ma in left.items():
        for b, mb in right.items():
            result[tuple(x + y for x, y in zip(a, b))] += ma * mb
    return clean(result)


def graded_tensor(left, right):
    e1, o1 = left
    e2, o2 = right
    return add(tensor(e1, e2), tensor(o1, o2)), add(tensor(e1, o2), tensor(o1, e2))


POSITIVE_ROOTS = []
for i in range(3):
    root = [0, 0, 0]
    root[i] = 2
    POSITIVE_ROOTS.append(tuple(root))
    for j in range(i + 1, 3):
        for sign in (-1, 1):
            root = [0, 0, 0]
            root[i], root[j] = 2, sign * 2
            POSITIVE_ROOTS.append(tuple(root))


def denominator_product(character):
    result = character.copy()
    for root in POSITIVE_ROOTS:
        updated = result.copy()
        for weight, multiplicity in result.items():
            updated[tuple(w - r for w, r in zip(weight, root))] -= multiplicity
        result = clean(updated)
    return result


def alternating_numerator(highest_weight):
    shifted = tuple(w + r for w, r in zip(highest_weight, RHO))
    result = Counter()
    for permutation in permutations(range(3)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(3) for j in range(i + 1, 3))
        for signs in product((-1, 1), repeat=3):
            determinant = (-1) ** inversions * signs[0] * signs[1] * signs[2]
            weight = tuple(signs[i] * shifted[permutation[i]] - RHO[i]
                           for i in range(3))
            result[weight] += determinant
    return clean(result)


def dimension(highest_weight):
    shifted = tuple(w + r for w, r in zip(highest_weight, RHO))
    result = Fraction(1)
    for root in POSITIVE_ROOTS:
        result *= Fraction(sum(x * y for x, y in zip(shifted, root)),
                           sum(x * y for x, y in zip(RHO, root)))
    assert result.denominator == 1
    return int(result)


def decompose(character):
    numerator = denominator_product(character)
    highest_weights = {weight: multiplicity for weight, multiplicity in numerator.items()
                       if weight[0] >= weight[1] >= weight[2] >= 0}
    assert all(multiplicity > 0 for multiplicity in highest_weights.values())
    reconstructed = Counter()
    for weight, multiplicity in highest_weights.items():
        for exponent, coefficient in alternating_numerator(weight).items():
            reconstructed[exponent] += multiplicity * coefficient
    assert clean(reconstructed) == numerator
    assert sum(multiplicity * dimension(weight)
               for weight, multiplicity in highest_weights.items()) == sum(character.values())
    return highest_weights


def orthogonal_weight(weight):
    return '(' + ', '.join(str(Fraction(w, 2)) for w in weight) + ')'


vector = Counter({ZERO: 1})
for i in range(3):
    for sign in (-1, 1):
        weight = [0, 0, 0]
        weight[i] = sign * 2
        vector[tuple(weight)] += 1

even = add(Counter({ZERO: 1}), vector)
odd = Counter(product((-1, 1), repeat=3))
module = even, odd
power = module

for degree in range(1, 4):
    if degree > 1:
        power = graded_tensor(power, module)
    for parity, character in zip(('even', 'odd'), power):
        print(f'A^{degree} {parity}: dimension {sum(character.values())}')
        for highest_weight, multiplicity in sorted(decompose(character).items()):
            print(f'  {orthogonal_weight(highest_weight):20s}'
                  f'  dimension {dimension(highest_weight):3d}'
                  f'  multiplicity {multiplicity:2d}')
print('All six complete Weyl-numerator reconstruction certificates passed.')
