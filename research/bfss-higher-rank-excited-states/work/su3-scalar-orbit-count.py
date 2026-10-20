"""Exact scalar SU(3) x SO(9) angular counts for batch 066.

Eight spatial vectors have a freely generated Gram algebra. Its gauge
representation is Sym^2(adj_8); a Gram degree j has Cartesian degree 2j.
Extract the trivial SU(3) multiplicity by the A2 Weyl denominator.
No BFSS eigenvalue calculation or earlier certificate is invoked.
"""

from collections import Counter
from math import comb
from pathlib import Path
import argparse
import json
import time


def calculate(max_degree):
    roots = [(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)]
    adjoint = roots + [(0, 0), (0, 0)]
    weights = [
        (a[0] + b[0], a[1] + b[1])
        for i, a in enumerate(adjoint)
        for b in adjoint[i:]
    ]
    assert len(weights) == 36

    # Multiplication by each (1 - t*x^a*y^b)^(-1), truncated in t.
    # Ascending degree includes every occupation number of this variable.
    coefficient = [{} for _ in range(max_degree + 1)]
    coefficient[0][(0, 0)] = 1
    for weight in weights:
        for degree in range(1, max_degree + 1):
            current = coefficient[degree]
            for (a, b), value in coefficient[degree - 1].items():
                key = (a + weight[0], b + weight[1])
                current[key] = current.get(key, 0) + value

    # (1-x)(1-y)(1-xy) = 1-x-y+x^2*y+x*y^2-x^2*y^2.
    denominator = [
        ((0, 0), 1), ((1, 0), -1), ((0, 1), -1),
        ((2, 1), 1), ((1, 2), 1), ((2, 2), -1),
    ]
    rows = []
    previous = 0
    for degree, char in enumerate(coefficient):
        total = sum(char.values())
        assert total == comb(degree + 35, 35)
        invariant = sum(sign * char.get((-a, -b), 0)
                        for (a, b), sign in denominator)
        # Division by the invariant radius squared: H_harm=(1-t^2)H_poly.
        harmonic = invariant - previous
        assert invariant >= 0 and harmonic >= 0
        rows.append({
            "gram_degree": degree,
            "cartesian_degree": 2 * degree,
            "polynomial_invariant_dimension": invariant,
            "harmonic_invariant_dimension": harmonic,
            "weight_state_count": len(char),
            "symmetric_power_dimension": total,
        })
        previous = invariant

    return {
        "scope": "scalar joint invariants; not physical fermionic multiplicities",
        "group": "SU(3) x SO(9)",
        "gram_representation": "Sym^2(adj_8) = 1 + 8 + 27",
        "gram_weights": [
            {"weight": list(weight), "multiplicity": multiplicity}
            for weight, multiplicity in sorted(Counter(weights).items())
        ],
        "cartesian_odd_degree_dimension": 0,
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=24)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.degree < 0:
        parser.error("--degree must be nonnegative")
    started = time.monotonic()
    result = calculate(args.degree)
    result["elapsed_seconds"] = round(time.monotonic() - started, 6)
    content = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        print(content, end="")
    else:
        args.output.write_text(content)
        print(json.dumps({
            "degree": args.degree,
            "output": str(args.output),
            "elapsed_seconds": result["elapsed_seconds"],
            "first_polynomial_dimensions": [
                row["polynomial_invariant_dimension"]
                for row in result["rows"][:9]
            ],
            "last_row": result["rows"][-1],
        }, indent=2))


if __name__ == "__main__":
    main()
