"""Exact Wick moments of a nine-GUE adjoint Clifford operator.

Run with ``uv run <path>``.  All coefficient arithmetic is integral.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def pairings(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for j, second in enumerate(rest):
        for tail in pairings(tuple(rest[:j] + rest[j + 1 :])):
            yield ((first, second),) + tail


def crossing_edges(pairs):
    return tuple(
        (i, j)
        for i, (a, b) in enumerate(pairs)
        for j, (c, d) in enumerate(pairs)
        if i < j and (a < c < b < d or c < a < d < b)
    )


def spin_weight(pairs, directions):
    """Sum the normalized Clifford trace over independent pair labels."""
    edges = crossing_edges(pairs)
    total = 0
    for labels in product(range(directions), repeat=len(pairs)):
        total += (-1) ** sum(labels[i] != labels[j] for i, j in edges)
    return total


def cycles(permutation):
    seen = set()
    answer = 0
    for i in range(len(permutation)):
        if i in seen:
            continue
        answer += 1
        j = i
        while j not in seen:
            seen.add(j)
            j = permutation[j]
    return answer


def trace_permutation(size, right_mask):
    left = [j for j in range(size) if not (right_mask >> j) & 1]
    right = [j for j in reversed(range(size)) if (right_mask >> j) & 1]
    sigma = list(range(size))
    empty = 0
    for word in (left, right):
        if not word:
            empty += 1
            continue
        for a, b in zip(word, word[1:] + word[:1]):
            sigma[a] = b
    return sigma, empty


def moment_polynomial(order, directions=9):
    """Return exponents and coefficients of E Tr(B**2p)/(16*v**p)."""
    size = 2 * order
    traces = [trace_permutation(size, mask) for mask in range(1 << size)]
    result = defaultdict(int)
    for pairs in pairings(tuple(range(size))):
        weight = spin_weight(pairs, directions)
        pi = list(range(size))
        for a, b in pairs:
            pi[a], pi[b] = b, a
        for mask, (sigma, empty) in enumerate(traces):
            exponent = cycles([sigma[pi[j]] for j in range(size)]) + empty - order
            result[exponent] += (-1) ** mask.bit_count() * weight
    return {power: coefficient for power, coefficient in sorted(result.items()) if coefficient}


def normalized_value(poly, rank):
    raw = sum(Fraction(coefficient) * Fraction(rank) ** power for power, coefficient in poly.items())
    return raw / (rank * rank - 1)


def multiply_polynomials(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def minorant_certificate():
    denominator = 2604341376
    numerator = (0, 1176334640, -47542065, 1059144, -8720)
    lhs = [0] * 9
    lhs[1] = denominator
    for power, coefficient in enumerate(numerator):
        lhs[2 * power] -= coefficient
    rhs = [0, 1]
    for factor in ([16, -8, 1], [169, -52, 4], [963144, 342889, 45780, 2180]):
        rhs = multiply_polynomials(rhs, factor)
    assert lhs == rhs
    moments_infinity = (1, 18, 522, 18198, 707148)
    constant = sum(Fraction(a * b, denominator) for a, b in zip(numerator, moments_infinity))
    correction = -Fraction(numerator[4] * 17064, denominator)
    assert constant == Fraction(175278473, 48228544)
    assert correction == Fraction(43055, 753571)
    uniform = constant - correction / 4
    assert uniform == Fraction(174589593, 48228544)
    assert uniform - Fraction(2777, 768) == Fraction(2408449, 578742528)
    scalar_margin = Fraction(16, 3) * uniform - Fraction(2777, 144)
    assert scalar_margin == Fraction(2408449, 108514224)
    return constant, correction, uniform, scalar_margin


def main():
    expected = {
        1: {0: -18, 2: 18},
        2: {0: -522, 2: 522},
        3: {0: -18198, 2: 18198},
        4: {-2: -17064, 0: -690084, 2: 707148},
    }
    for order in range(1, 5):
        poly = moment_polynomial(order)
        assert poly == expected[order], (order, poly)
        assert sum(poly.values()) == 0, (order, "rank-one adjoint must vanish", poly)
        assert normalized_value(poly, 2) > 0
        # Independent rank-two, one-direction formula: the two nonzero
        # adjoint eigenvalues are +/- sqrt(2) times a three-Gaussian radius.
        one_direction = normalized_value(moment_polynomial(order, 1), 2)
        assert one_direction == Fraction(2, 3) * prod(range(1, 2 * order + 2, 2))
        print(f"p={order}: {poly}")
        print("normalized at N=2,3,4,10:", [str(normalized_value(poly, n)) for n in (2, 3, 4, 10)])
    print("minorant constant, rank correction, uniform bound, scalar margin:",
          [str(value) for value in minorant_certificate()])


if __name__ == "__main__":
    main()
