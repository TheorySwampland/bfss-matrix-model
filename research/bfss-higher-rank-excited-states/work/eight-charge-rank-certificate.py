"""Exact spinor rank certificate for the eight-potential-charge term.

Run with: uv run --no-project python work/eight-charge-rank-certificate.py

The three independent embedded SU(2) bracket directions are normalized to
unit length. Restoring their common nonzero length rescales columns and
cannot change the rank. Only integer arithmetic is used.
"""

import itertools
import json


weights = list(itertools.product((0, 1), repeat=4))
positive = [w for w in weights if sum(w[:3]) <= 1]
negative = [w for w in weights if sum(w[:3]) >= 2]
negative_index = {w: i for i, w in enumerate(negative)}


def odd_gamma(plane, weight):
    """Gamma_(2 plane + 1) in the Jordan-Wigner spinor weight basis."""
    phase = (-1) ** sum(weight[:plane])
    result = list(weight)
    result[plane] = 1 - result[plane]
    return tuple(result), phase


def gamma_pair(first, second, weight):
    # The rightmost gamma acts first.
    intermediate, phase_second = odd_gamma(second, weight)
    result, phase_first = odd_gamma(first, intermediate)
    return result, phase_first * phase_second


# [X1, X3], [X1, X5], [X3, X5] are independent color directions.
pairs = [(0, 1), (0, 2), (1, 2)]
creation = [[0] * 8 for _ in range(24)]
for column, weight in enumerate(positive):
    for color, (first, second) in enumerate(pairs):
        target, phase = gamma_pair(first, second, weight)
        if target in negative_index:
            creation[8 * color + negative_index[target]][column] = phase

gram = [
    [
        sum(row[first] * row[second] for row in creation)
        for second in range(8)
    ]
    for first in range(8)
]
diagonal = [gram[i][i] for i in range(8)]
assert all(gram[i][j] == 0 for i in range(8) for j in range(8) if i != j)
assert sorted(diagonal) == [1] * 6 + [3] * 2
determinant = 1
for value in diagonal:
    determinant *= value
assert determinant == 9

print(
    json.dumps(
        {
            "positive_spinor_signs": [
                [1 - 2 * bit for bit in weight] for weight in positive
            ],
            "creation_matrix_shape": [24, 8],
            "gram_diagonal": diagonal,
            "gram_determinant": determinant,
            "rank": 8,
        },
        indent=2,
    )
)
