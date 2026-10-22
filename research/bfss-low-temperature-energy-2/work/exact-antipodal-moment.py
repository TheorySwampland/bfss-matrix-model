"""Exact pair inverse moments for the actual angular singlet measure.

Run from the repository root with:
    uv run research/bfss-low-temperature-energy-2/work/exact-antipodal-moment.py [rank ...]

This computes finite ranks only; positivity at those ranks is not an all-rank proof.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import comb


def coefficient_polynomial(rank: int, defect: int) -> dict[tuple[int, ...], int]:
    """Coefficients of P_N/(z_1+z_2)^defect, for defect zero, one or two."""
    polynomial = {(0,) * rank: 1}
    for i in range(rank):
        for j in range(i + 1, rank):
            power = 8 - defect if (i, j) == (0, 1) else 8
            edge = [
                (comb(power, k) if k <= power else 0)
                - (comb(power, k - 1) if k else 0)
                for k in range(power + 2)
            ]
            updated: defaultdict[tuple[int, ...], int] = defaultdict(int)
            for exponent, coefficient in polynomial.items():
                for k, edge_coefficient in enumerate(edge):
                    shifted = list(exponent)
                    shifted[i] += power + 1 - k
                    shifted[j] += k
                    updated[tuple(shifted)] += coefficient * edge_coefficient
            polynomial = {e: c for e, c in updated.items() if c}
    return polynomial


def calculate(rank: int) -> dict[str, int | str | float]:
    polynomial = [coefficient_polynomial(rank, defect) for defect in range(3)]
    norm = [sum(c * c for c in p.values()) for p in polynomial]
    secant2 = Fraction(4 * norm[1], norm[0])
    secant4 = Fraction(16 * norm[2], norm[0])
    autocorrelation = 0
    for exponent, coefficient in polynomial[2].items():
        shifted = list(exponent)
        shifted[0] += 1
        shifted[1] -= 1
        autocorrelation += coefficient * polynomial[2].get(tuple(shifted), 0)
    defect_cosine = Fraction(autocorrelation, norm[2])
    # Independent polynomial-norm and Fourier-shift evaluations of cos(2x).
    assert defect_cosine == 2 * secant2 / secant4 - 1
    return {
        "rank": rank,
        "polynomial_norm_squared": norm[0],
        "single_defect_norm_squared": norm[1],
        "double_defect_norm_squared": norm[2],
        "pair_secant2": str(secant2),
        "pair_secant4": str(secant4),
        "pair_secant4_decimal": float(secant4),
        "double_defect_cosine": str(defect_cosine),
        "double_defect_cosine_decimal": float(defect_cosine),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, nargs="*", default=[2, 3, 4])
    args = parser.parse_args()
    if any(rank < 2 for rank in args.rank):
        parser.error("every rank must be at least two")
    print(json.dumps([calculate(rank) for rank in args.rank], indent=2))


if __name__ == "__main__":
    main()
