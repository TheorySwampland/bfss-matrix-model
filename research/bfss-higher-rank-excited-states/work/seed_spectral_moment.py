"""Extract new seed spectral moments from the retained exact physical image."""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path


HERE = Path(__file__).resolve().parent


def form(matrix: list[list[F]], left: list[F], right: list[F]) -> F:
    return sum(
        (left[i] * value * right[j]
         for i, row in enumerate(matrix) for j, value in enumerate(row)),
        F(0),
    )


def inverse(matrix: list[list[F]]) -> list[list[F]]:
    count = len(matrix)
    rows = [
        row[:] + [F(i == j) for j in range(count)]
        for i, row in enumerate(matrix)
    ]
    for column in range(count):
        pivot = next(i for i in range(column, count) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        if pivot != column or divisor <= 0:
            raise ArithmeticError("The spectral moment matrix is not positive definite.")
        rows[column] = [value / divisor for value in rows[column]]
        for i in range(count):
            if i != column:
                multiplier = rows[i][column]
                rows[i] = [
                    x - multiplier * y for x, y in zip(rows[i], rows[column])
                ]
    return [row[count:] for row in rows]


def main() -> None:
    source = json.loads((HERE / "yukawa-leakage-trial-4-3.json").read_text())
    matrices = {
        name: [[F(value) for value in row] for row in matrix]
        for name, matrix in source["exact_matrix"].items()
    }
    width = F(source["rational_candidate"]["width"])
    root_width = F(source["rational_candidate"]["width_square_root"])
    count = len(matrices["G"])

    def combine(terms: list[tuple[str, F]]) -> list[list[F]]:
        return [
            [
                sum((scale * matrices[name][i][j] for name, scale in terms), F(0))
                for j in range(count)
            ]
            for i in range(count)
        ]

    h1 = combine([("T", width), ("V", width**-2), ("B", root_width**-1)])
    h2 = combine([
        ("TT", width**2), ("VV", width**-4),
        ("BB", width**-1), ("TV", width**-1),
        ("TB", root_width), ("VB", root_width**-5),
    ])
    gram = matrices["G"]
    image = [h1[i][0] / gram[i][i] for i in range(count)]
    image_leak = h2[0][0] - form(gram, image, image)
    if image_leak:
        raise ArithmeticError("The retained image of the seed is incomplete.")
    moments = [
        F(1), h1[0][0], h2[0][0],
        form(h1, image, image), form(h2, image, image),
    ]
    center = F(source["rational_candidate"]["center"])
    h0 = [[moments[i + j] for j in range(3)] for i in range(3)]
    h_shift = [[moments[i + j + 1] for j in range(2)] for i in range(2)]
    powers = [F(1), center, center**2]
    k0 = form(inverse(h0), powers, powers)
    k1 = form(inverse(h_shift), powers[:2], powers[:2])
    standard_upper = 1 / k0
    shifted_upper = 1 / (center * k1)
    symmetric_upper = 2 / (k0 + center * k1)
    result = {
        "scope": "New exact seed moments and point-atom upper bounds; no atom is proved.",
        "source_matrix": "yukawa-leakage-trial-4-3.json",
        "width": str(width),
        "seed_image_coefficient": [str(value) for value in image],
        "seed_image_leakage_square": str(image_leak),
        "spectral_moment_zero_through_four": [str(value) for value in moments],
        "approximate_spectral_moment": [float(value) for value in moments],
        "evaluation_energy": str(center),
        "approximate_evaluation_energy": float(center),
        "ordinary_christoffel_kernel": str(k0),
        "shifted_christoffel_kernel": str(k1),
        "point_atom_upper_bound": str(standard_upper),
        "positive_shift_point_atom_upper_bound": str(shifted_upper),
        "symmetric_square_root_point_atom_upper_bound": str(symmetric_upper),
        "approximate_point_atom_upper_bound": float(standard_upper),
        "approximate_positive_shift_point_atom_upper_bound": float(shifted_upper),
        "approximate_symmetric_square_root_point_atom_upper_bound": float(symmetric_upper),
    }
    target = HERE / "seed-spectral-moment.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key.startswith("approximate") or key == "seed_image_leakage_square"
    }, indent=2))


if __name__ == "__main__":
    main()
