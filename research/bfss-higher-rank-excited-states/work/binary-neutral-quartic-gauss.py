"""Exact Clifford contractions for the four neutral-quartic Gauss relations."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json


def add(*terms):
    out = defaultdict(Fraction)
    for term in terms:
        for mask, coefficient in term.items():
            out[mask] += coefficient
    return {mask: value for mask, value in out.items() if value}


def multiply(left, right):
    out = defaultdict(Fraction)
    for a, x in left.items():
        for b, y in right.items():
            swaps = 0
            remaining = a
            while remaining:
                low = remaining & -remaining
                swaps += (b & (low - 1)).bit_count()
                remaining -= low
            contraction = Fraction((-1) ** swaps, 2 ** (a & b).bit_count())
            out[a ^ b] += contraction * x * y
    return {mask: value for mask, value in out.items() if value}


def negative(term):
    return {mask: -coefficient for mask, coefficient in term.items()}


def eta(color, chirality, component):
    index = 16 * color + 8 * chirality + component
    return {1 << index: Fraction(1)}


def dot(left, right):
    return add(*(multiply(a, b) for a, b in zip(left, right)))


def grade(term, degree):
    return {mask: coefficient for mask, coefficient in term.items() if mask.bit_count() == degree}


x, y = [], []
cyclic = [(2, 3), (3, 1), (1, 2)]
for chirality in range(2):
    x.append([
        add(*(multiply(eta(0, chirality, k), eta(a, chirality, k)) for k in range(8)))
        for a in (1, 2, 3)
    ])
    y.append([
        add(*(multiply(eta(b, chirality, k), eta(c, chirality, k)) for k in range(8)))
        for b, c in cyclic
    ])

total = [add(a, b) for a, b in zip(y[0], y[1])]
products = {
    "total_y_dot_y_s": dot(total, y[0]),
    "total_y_dot_y_c": dot(total, y[1]),
    "total_y_dot_x_s": dot(total, x[0]),
    "total_y_dot_x_c": dot(total, x[1]),
}
expected_scalar = [-6, -6, 0, 0]
records = {}
for (name, expression), scalar in zip(products.items(), expected_scalar):
    assert expression.get(0, 0) == scalar
    assert all(mask.bit_count() in (0, 4) for mask in expression)
    tail = add(expression, negative(grade(expression, 4)), {0: Fraction(-scalar)})
    assert not tail
    records[name] = {
        "scalar_part": scalar,
        "grade_four_terms": len(grade(expression, 4)),
        "other_grade_terms": 0,
        "identity_residual_terms": len(tail),
    }
    target = y[0] if name.endswith("y_s") else y[1] if name.endswith("y_c") else x[0] if name.endswith("x_s") else x[1]
    assert not add(dot(total, target), negative(dot(target, total)))

sum_square = dot(total, total)
assert sum_square.get(0) == -12
assert not add(sum_square, negative(add(products["total_y_dot_y_s"], products["total_y_dot_y_c"])))
result = {
    "normalization": "{eta_i, eta_j}=delta_ij",
    "neutral_dimension": 64,
    "spin_components_per_chirality": 8,
    "record": records,
    "total_y_square_scalar": -12,
    "contracted_ordering_residual": 0,
    "scope": "four exact graded Gauss identities; no effective coefficient evaluated",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
