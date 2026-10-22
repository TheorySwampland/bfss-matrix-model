"""Exact fermion-singlet effective variance from Weyl Fourier coefficients.

Run from the repository root with:
    uv run research/bfss-low-temperature-energy-2/work/exact-fermion-variance.py [rank ...]

This computes finite ranks exactly. It does not test or assume a large-rank bound.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial
import json


def coefficient_polynomial(rank: int) -> dict[tuple[int, ...], int]:
    """Coefficients of product_{i<j} (z_i-z_j)(z_i+z_j)^8."""
    edge = [
        (comb(8, k) if k <= 8 else 0) - (comb(8, k - 1) if k else 0)
        for k in range(10)
    ]
    polynomial = {(0,) * rank: 1}
    for i in range(rank):
        for j in range(i + 1, rank):
            updated: defaultdict[tuple[int, ...], int] = defaultdict(int)
            for exponent, coefficient in polynomial.items():
                for k, edge_coefficient in enumerate(edge):
                    new_exponent = list(exponent)
                    new_exponent[i] += 9 - k
                    new_exponent[j] += k
                    updated[tuple(new_exponent)] += coefficient * edge_coefficient
            polynomial = {
                exponent: coefficient
                for exponent, coefficient in updated.items()
                if coefficient
            }
    return polynomial


def calculate(rank: int) -> dict[str, int | str | float]:
    polynomial = coefficient_polynomial(rank)
    norm = first4 = second4 = 0
    rho4 = rank * (rank * rank - 1) // 3
    shift2 = 9 * (rank - 1)
    for exponent, coefficient in polynomial.items():
        weight = coefficient * coefficient
        casimir4 = sum((2 * e - shift2) ** 2 for e in exponent) - rho4
        norm += weight
        first4 += weight * casimir4
        second4 += weight * casimir4 * casimir4
    mean = Fraction(first4, 4 * norm)
    variance = Fraction(second4, 16 * norm) - mean * mean
    d = rank * rank - 1
    # Independent single-flavor Casimir/Gauss identity, not used in construction.
    assert mean == Fraction(16 * rank * d, 15)
    assert norm % factorial(rank) == 0
    haar_norm = norm // factorial(rank)
    variance_a = Fraction(54, rank * rank) * variance
    return {
        "rank": rank,
        "nonzero_fourier_coefficient_count": len(polynomial),
        "haar_integral_chi_rho_16": haar_norm,
        "fermion_singlet_multiplicity": (1 << (8 * (rank - 1))) * haar_norm,
        "mean_c_plus": str(mean),
        "variance_c_plus": str(variance),
        "variance_c_plus_over_N2_d": str(variance / (rank * rank * d)),
        "mean_A": str(Fraction(-51 * d, 5)),
        "variance_A": str(variance_a),
        "variance_A_over_d": str(variance_a / d),
        "variance_A_over_d_decimal": float(variance_a / d),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, nargs="*", default=[2, 3, 4])
    args = parser.parse_args()
    if any(rank < 2 for rank in args.rank):
        parser.error("every rank must be at least 2")
    print(json.dumps([calculate(rank) for rank in args.rank], indent=2))


if __name__ == "__main__":
    main()
