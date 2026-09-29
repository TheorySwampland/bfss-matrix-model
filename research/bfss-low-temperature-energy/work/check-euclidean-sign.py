# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///

"""Exact N=5 certificate for the continuum BFSS Euclidean phase.

Run with: uv run check-euclidean-sign.py
"""

from fractions import Fraction
from math import factorial

import numpy as np


def symmetric_edge(a, b):
    matrix = np.zeros((5, 5), dtype=np.int64)
    matrix[a - 1, b - 1] = matrix[b - 1, a - 1] = 1
    return matrix


def diagonal(a):
    matrix = np.zeros((5, 5), dtype=np.int64)
    matrix[a - 1, a - 1] = 1
    matrix[4, 4] = -1
    return matrix


def adjoint(matrix):
    identity = np.eye(5, dtype=np.int64)
    return np.kron(matrix, identity) - np.kron(identity, matrix.T)


def alternating_product_table(matrices):
    size = matrices[0].shape[0]
    result = [None] * (1 << len(matrices))
    result[0] = np.eye(size, dtype=np.int64)
    for mask in range(1, len(result)):
        value = np.zeros((size, size), dtype=np.int64)
        position = 0
        for j, matrix in enumerate(matrices):
            if mask & (1 << j):
                value += (-1) ** position * matrix @ result[mask ^ (1 << j)]
                position += 1
        result[mask] = value
    return result


def main():
    a = symmetric_edge(4, 5)
    xs = [
        diagonal(4), symmetric_edge(2, 4), symmetric_edge(1, 3),
        diagonal(2), symmetric_edge(3, 4), symmetric_edge(1, 2),
        symmetric_edge(1, 4), diagonal(1), symmetric_edge(1, 5),
    ]
    for matrix in [a, *xs]:
        assert np.array_equal(matrix, matrix.T)
        assert np.trace(matrix) == 0
    # k! 2^k bounds every alternating adjoint product, k <= 9.
    # Including all matrix-product accumulations remains well below int64.
    assert 25**2 * 2 * factorial(9) * 2**9 < 2**63
    adjoint_table = alternating_product_table([adjoint(x) for x in xs])
    direct = int(np.trace(adjoint(a) @ adjoint_table[-1]))
    assert direct == -2000

    # Independent smaller-matrix certificate from expanding left/right actions.
    fundamental = alternating_product_table(xs)
    assert np.array_equal(fundamental[-1], 20 * a)
    whole = int(np.trace(a @ fundamental[-1]))
    assert whole == 40
    split_sum = 0
    nonzero = []
    full_mask = (1 << 9) - 1
    for mask in range(1 << 9):
        if mask.bit_count() != 4:
            continue
        chosen = [j for j in range(9) if mask & (1 << j)]
        complement = [j for j in range(9) if not mask & (1 << j)]
        inversions = sum(i > j for i in chosen for j in complement)
        sign = (-1) ** inversions
        first = int(np.trace(a @ fundamental[mask]))
        second = int(np.trace(fundamental[full_mask ^ mask]))
        split_sum += sign * first * second
        if first * second:
            nonzero.append(("".join(str(j + 1) for j in chosen), sign, first, second))
    assert split_sum == 200
    assert sorted(nonzero) == sorted([
        ("1359", 1, -4, -10), ("3459", -1, 2, -10),
        ("1479", -1, -2, 10), ("3589", -1, -4, 10),
        ("1789", -1, 6, -10), ("4789", 1, 2, 10),
    ])
    reduced = 2 * 5 * whole - 12 * split_sum
    assert reduced == direct

    coefficient = Fraction(31 * direct, 181440)
    assert coefficient == Fraction(-775, 2268)
    epsilon = Fraction(1, 10**12)
    remainder = 28 * (20 * epsilon) ** 12 / (1 - (20 * epsilon) ** 2)
    leading = abs(coefficient) * epsilon**10
    assert remainder < leading / 10**6
    print(f"Adjoint certificate: {direct}")
    print(f"Fundamental certificate: 10 * {whole} - 12 * {split_sum} = {reduced}")
    print(f"Imaginary coefficient: {coefficient}; remainder / leading < {float(remainder / leading):.3g}")


if __name__ == "__main__":
    main()
