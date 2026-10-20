"""Exact residual extension by the harmonic (B^2 - 8 r^2) s channel."""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path

import angular_leakage_trial as previous


Polynomial = previous.Polynomial
B4_INSERTION = [F(254880), F(61245720), F(16416529200)]
B6_MOMENT = F(382647888)


def moment(radial: int, potential: int, yukawa: int) -> F:
    if yukawa % 2:
        return F(0)
    if yukawa in (0, 2):
        return previous.moment(radial, potential, yukawa)
    if yukawa == 4 and potential <= 2:
        return B4_INSERTION[potential] * previous.rising(38 + 2 * potential, radial)
    if yukawa == 6 and potential == 0:
        return B6_MOMENT * previous.rising(39, radial)
    raise ValueError((radial, potential, yukawa))


def inner(left: Polynomial, right: Polynomial) -> F:
    return sum(
        (a * b * moment(*(j + k for j, k in zip(left_key, right_key)))
         for left_key, a in left.items() for right_key, b in right.items()), F(0),
    )


def kinetic(polynomial: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for (radial, potential, yukawa), coefficient in polynomial.items():
        if potential > 1 or yukawa > 2 or potential * yukawa:
            raise ValueError("Initial channel outside the exact kinetic formula.")
        degree = 2 * radial + 4 * potential + yukawa
        previous.add_term(result, (radial, potential, yukawa), coefficient * (36 + degree))
        previous.add_term(result, (radial + 1, potential, yukawa), -coefficient / 2)
        if radial:
            laplacian = 2 * radial * (72 + 2 * radial - 2 + 8 * potential + 2 * yukawa)
            previous.add_term(result, (radial - 1, potential, yukawa), -coefficient * laplacian / 2)
        if potential:
            previous.add_term(result, (radial + 1, 0, 0), -24 * coefficient)
        if yukawa == 2:
            # Delta(B^2 s)=1152 s for the actual extremal SU(3) seed.
            previous.add_term(result, (radial, 0, 0), -576 * coefficient)
    return result


def laguerre(channel: int, level: int) -> Polynomial:
    if channel < 3:
        return previous.laguerre(channel, level)
    result: Polynomial = {}
    for power in range(level + 1):
        coefficient = F((-1)**power * math.comb(level + 37, level - power), math.factorial(power))
        previous.add_term(result, (power, 0, 2), coefficient)
        previous.add_term(result, (power + 1, 0, 0), -8 * coefficient)
    return result


def exact_matrices(levels: int) -> dict[str, list[list[F]]]:
    basis = [laguerre(channel, level) for channel in range(4) for level in range(levels)]
    images = {
        "T": [kinetic(vector) for vector in basis],
        "V": [previous.scale_shift(vector, (0, 1, 0)) for vector in basis],
        "B": [previous.scale_shift(vector, (0, 0, 1)) for vector in basis],
    }
    matrices: dict[str, list[list[F]]] = {}
    matrices["G"] = [[inner(left, right) for right in basis] for left in basis]
    matrices["R"] = [[inner(left, previous.scale_shift(right, (1, 0, 0))) for right in basis]
                     for left in basis]
    for name, image in images.items():
        matrices[name] = [[inner(left, right) for right in image] for left in basis]
        matrices[name + name] = [[inner(left, right) for right in image] for left in image]
    for left_name, right_name in (("T", "V"), ("T", "B"), ("V", "B")):
        left_image, right_image = images[left_name], images[right_name]
        matrices[left_name + right_name] = [
            [inner(left_image[i], right_image[j]) + inner(right_image[i], left_image[j])
             for j in range(len(basis))] for i in range(len(basis))
        ]
    for i, row in enumerate(matrices["G"]):
        if row[i] <= 0 or any(value != 0 for j, value in enumerate(row) if j != i):
            raise ArithmeticError("The new four-channel Gram is not the specified positive diagonal.")
    return matrices


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--levels", type=int, default=3)
    args = parser.parse_args()
    exact = exact_matrices(args.levels)
    matrices, norm = previous.normalize(exact)
    optimum, vector = previous.search(matrices)
    candidate = previous.rational_candidate(exact, norm, optimum, vector)
    record = {
        "scope": "Exact full-image physical residual data; no independently certified background constant.",
        "channel": ["s", "B s", "(V - 6 r^4/37) s", "(B^2 - 8 r^2) s"],
        "laguerre_level_count_per_channel": args.levels,
        "basis_order": "channel-major, then level 0 through count-1",
        "new_moment_at_width_one": {
            "B6": str(B6_MOMENT),
            "V_B4": str(B4_INSERTION[1]),
            "V2_B4": str(B4_INSERTION[2]),
            "mixed_second_fourth_cumulant": "-1441152",
            "sixth_cumulant": "-86832",
        },
        "exact_matrix": {name: [[str(value) for value in row] for row in matrix]
                         for name, matrix in exact.items()},
        "numerical_optimum": optimum,
        "rational_candidate": candidate,
    }
    destination = Path(__file__).with_name(f"yukawa-leakage-trial-4-{args.levels}.json")
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({
        "artifact": str(destination),
        "dimension": 4 * args.levels,
        "numerical_optimum": optimum,
        "rational_candidate_width": candidate["width"],
        "rational_candidate_center": candidate["approximate_center"],
        "rational_candidate_product": candidate["approximate_residual_moment_product"],
    }, indent=2))


if __name__ == "__main__":
    main()
