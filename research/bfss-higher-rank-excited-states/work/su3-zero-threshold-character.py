"""Exact B4 tensor certificate for the ordinary SU(3) zero-channel fiber.

All weights use doubled orthogonal coordinates. No floating point is used.
The finite factor is (44 + 84 + 128)^2; arbitrary target weights are handled
by the shifted Weyl alternating sum, without constructing their characters.
"""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def multiply(left, right):
    result = Counter()
    for a, ma in left.items():
        for b, mb in right.items():
            result[add(a, b)] += ma * mb
    return result


ZERO = (0, 0, 0, 0)
VECTOR = [ZERO]
for index in range(4):
    for sign in (-2, 2):
        weight = [0] * 4
        weight[index] = sign
        VECTOR.append(tuple(weight))

SYMMETRIC = Counter(add(a, b) for a, b in combinations_with_replacement(VECTOR, 2))
SYMMETRIC[ZERO] -= 1
EXTERIOR = Counter(add(add(a, b), c) for a, b, c in combinations(VECTOR, 3))
SPINOR = Counter({tuple(signs): 1 for signs in product((-1, 1), repeat=4)})
VECTOR_SPINOR = multiply(Counter(VECTOR), SPINOR)
VECTOR_SPINOR.subtract(SPINOR)
FERMION = SYMMETRIC + EXTERIOR + VECTOR_SPINOR
FIBER = multiply(FERMION, FERMION)
RHO = (7, 5, 3, 1)


def tensor_fiber(target):
    """Return the exact irreducible multiplicities of V_target tensor F^2."""
    result = Counter()
    for weight, multiplicity in FIBER.items():
        shifted = add(add(target, RHO), weight)
        absolute = tuple(abs(x) for x in shifted)
        if 0 in absolute or len(set(absolute)) != 4:
            continue
        inversions = sum(absolute[i] < absolute[j] for i in range(4) for j in range(i + 1, 4))
        negative = sum(x < 0 for x in shifted)
        sign = (-1) ** (inversions + negative)
        dominant = tuple(sorted(absolute, reverse=True))
        highest = tuple(x - y for x, y in zip(dominant, RHO))
        result[highest] += sign * multiplicity
    if any(multiplicity < 0 for multiplicity in result.values()):
        raise ArithmeticError("The Weyl sum produced a negative multiplicity")
    return +result


def signs(target):
    """Allowed canonical C signs in F^2 tensor scalar two-vector functions."""
    answer = set()
    for weight, multiplicity in tensor_fiber(target).items():
        if weight[2:] == (0, 0) and multiplicity:
            degree = (weight[0] + weight[1]) // 2
            answer.add((-1) ** (degree + target[0]))
    return answer


if __name__ == "__main__":
    assert sum(FERMION.values()) == 256
    assert sum(FIBER.values()) == 65536
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("weight", nargs=4, type=Fraction, help="n b m r, allowing fractions")
    arguments = parser.parse_args()
    doubled = tuple(2 * value for value in arguments.weight)
    if any(value.denominator != 1 for value in doubled):
        parser.error("Every coordinate must be integral or half-integral")
    target = tuple(int(value) for value in doubled)
    if target != tuple(sorted(target, reverse=True)) or target[-1] < 0:
        parser.error("The weight must be dominant")
    if len({value % 2 for value in target}) != 1:
        parser.error("All coordinates must belong to the same weight lattice")
    print("Canonical conjugation signs:", sorted(signs(target)))
