"""Exact finite-support central interpolation certificate.

Run with `uv run --no-project python work/superspin-projector-certificate.py`
from the research-unit root. The input spectrum is computed independently
by Sage in superspin-8880-spectrum.json. No numerical approximation is used.

Variables are x=C2 and z=4*C4, with weights 1 and 2. Modular nonzero minors
prove nonzero rational minors; all interpolation coefficients are defined
over Q by the displayed invertible evaluation matrices. Modulo 101 is
sufficient to certify nonzero values of those rational interpolants because
the relevant interpolation determinants are units modulo 101.
"""

import json
from fractions import Fraction
from math import prod
from pathlib import Path


PRIME = 101


def reduce_mod(matrix):
    """Return reduced matrix, pivot columns, and square determinant."""
    a = [[int(value) % PRIME for value in row] for row in matrix]
    rows, columns = len(a), len(a[0])
    pivot_columns = []
    determinant = 1
    row = 0
    for column in range(columns):
        pivot = next((i for i in range(row, rows) if a[i][column]), None)
        if pivot is None:
            continue
        if pivot != row:
            a[row], a[pivot] = a[pivot], a[row]
            determinant = -determinant
        value = a[row][column]
        determinant *= value
        inverse = pow(value, -1, PRIME)
        a[row] = [entry * inverse % PRIME for entry in a[row]]
        for i in range(rows):
            if i != row and a[i][column]:
                factor = a[i][column]
                a[i] = [
                    (u - factor * v) % PRIME for u, v in zip(a[i], a[row])
                ]
        pivot_columns.append(column)
        row += 1
        if row == rows:
            break
    if rows != columns:
        determinant = None
    elif row != rows:
        determinant = 0
    else:
        determinant %= PRIME
    return a, pivot_columns, determinant


def monomial(weight):
    return [
        (i, j)
        for j in range(weight // 2 + 1)
        for i in range(weight - 2 * j + 1)
    ]


def evaluate(node, exponent):
    x, z = node[1:]
    i, j = exponent
    return pow(x, i, PRIME) * pow(z, j, PRIME) % PRIME


def matrix(node, exponent):
    return [[evaluate(point, power) for power in exponent] for point in node]


def solve_mod(a, b):
    reduced, pivot, _ = reduce_mod([row + [value] for row, value in zip(a, b)])
    assert pivot == list(range(len(a)))
    return [row[-1] for row in reduced]


def main():
    source = Path(__file__).with_name("superspin-8880-spectrum.json")
    spectrum = json.loads(source.read_text())
    node = [
        (
            tuple(Fraction(value) for value in item["kappa"]),
            int(item["C2"]),
            int(4 * Fraction(item["C4"])),
        )
        for item in spectrum
    ]
    assert len(node) == 31
    c2_value = sorted({point[1] for point in node})
    assert len(c2_value) == 30
    assert len({point[2] for point in node}) == 31
    collision = [point for point in node if point[1] == 318]
    assert [point[2] for point in collision] == [150540, 166380]

    # Explicit low-order annihilators for the four types with kappa_3 < 7.
    for kappa, x, z in node:
        p4 = prod(x - root for root in (265, 278, 288, 309))
        p3 = (
            -3469 * x**3
            + 2994958 * x**2
            + 26 * x * z
            - 871047823 * x
            + 26 * z
            + 84273902370
        )
        assert (p4 == 0) == (kappa[2] < 7)
        assert (p3 == 0) == (kappa[2] < 7)
    low7 = [point for point in node if point[0][2] < 7]
    rank2 = len(reduce_mod(matrix(low7, monomial(2)))[1])
    assert rank2 == 4

    # f8 = x^8 - M7 A^-1 b over Q, A=M7 evaluated on the 20 excluded types.
    low8 = [point for point in node if point[0][2] < 8]
    high8 = [point for point in node if point[0][2] >= 8]
    m7 = monomial(7)
    a = matrix(low8, m7)
    determinant = reduce_mod(a)[2]
    assert determinant == 5
    coefficient = solve_mod(a, [pow(point[1], 8, PRIME) for point in low8])
    residual = [
        (
            pow(point[1], 8, PRIME)
            - sum(c * evaluate(point, power) for c, power in zip(coefficient, m7))
        )
        % PRIME
        for point in high8
    ]
    assert residual == [16, 31, 52, 50, 63, 18, 87, 11, 81, 57, 37]

    # Minimal bivariate projector weight for either group: 9 fails, 10 works.
    a9 = matrix(node, monomial(9))
    assert len(reduce_mod(a9)[1]) == 30
    full10 = monomial(10)
    a10 = matrix(node, full10)
    pivot10 = reduce_mod(a10)[1]
    assert pivot10 == list(range(31))
    m10 = full10[:31]
    b10 = matrix(node, m10)
    projector = {}
    for cutoff in (7, 8):
        indicator = [int(point[0][2] >= cutoff) for point in node]
        augmented = [row + [value] for row, value in zip(a9, indicator)]
        assert len(reduce_mod(augmented)[1]) == 31
        projector[str(cutoff)] = solve_mod(b10, indicator)

    # Unique C2-only interpolation for kappa_3 >= 7 has degree exactly 29.
    excluded_c2 = {point[1] for point in low7}
    leading = sum(
        int(c not in excluded_c2)
        * pow(prod(c - d for d in c2_value if d != c) % PRIME, -1, PRIME)
        for c in c2_value
    ) % PRIME
    assert leading == 100

    result = {
        "prime": PRIME,
        "type_count": len(node),
        "C2_distinct_count": len(c2_value),
        "C2_collision": [
            {"kappa": list(map(str, point[0])), "C4": str(Fraction(point[2], 4))}
            for point in collision
        ],
        "filter7_minimal_weight": 3,
        "filter8_minimal_weight": 8,
        "filter8_excluded_count": len(low8),
        "filter8_monomial": m7,
        "filter8_determinant_mod_prime": determinant,
        "filter8_coefficient_mod_prime": coefficient,
        "filter8_retained_residual_mod_prime": residual,
        "group_projector_minimal_weight": 10,
        "group_projector_monomial": m10,
        "group_projector_determinant_mod_prime": reduce_mod(b10)[2],
        "group_projector_coefficient_mod_prime": projector,
        "C2_group7_projector_minimal_degree": 29,
        "C2_group7_projector_leading_mod_prime": leading,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
