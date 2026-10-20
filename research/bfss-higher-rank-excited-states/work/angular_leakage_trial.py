"""Physical SU(3) residual matrices after adding the quartic leakage channel.

All matrix entries before orthonormalization are exact rational Gaussian
moments. The optimization is exploratory, and a nearby rational trial is
recorded separately. There is no squared truncated-Hamiltonian surrogate.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, minimize


Polynomial = dict[tuple[int, int, int], F]
V_MOMENT = [F(1), F(216), F(52326), F(14137740), F(8478047655, 2)]
SPACE_DIMENSION = 72
RADIAL_SHAPE = 36


def rising(value: int, length: int) -> int:
    return math.prod(range(value, value + length))


def moment(radial: int, potential: int, yukawa: int) -> F:
    if yukawa % 2:
        return F(0)
    if yukawa == 0:
        return V_MOMENT[potential] * rising(RADIAL_SHAPE + 2 * potential, radial)
    if yukawa == 2:
        return 8 * moment(radial + 1, potential, 0)
    if yukawa == 4 and potential == 0:
        return F(254880) * rising(RADIAL_SHAPE + 2, radial)
    raise ValueError((radial, potential, yukawa))


def inner(left: Polynomial, right: Polynomial) -> F:
    return sum(
        (a * b * moment(*(j + k for j, k in zip(left_key, right_key)))
         for left_key, a in left.items() for right_key, b in right.items()),
        F(0),
    )


def add_term(polynomial: Polynomial, key: tuple[int, int, int], value: F) -> None:
    polynomial[key] = polynomial.get(key, F(0)) + value
    if not polynomial[key]:
        del polynomial[key]


def scale_shift(polynomial: Polynomial, shift: tuple[int, int, int], scalar: F = F(1)) -> Polynomial:
    return {tuple(a + b for a, b in zip(key, shift)): scalar * value
            for key, value in polynomial.items()}


def kinetic(polynomial: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for (radial, potential, yukawa), coefficient in polynomial.items():
        if potential > 1 or yukawa > 1 or potential * yukawa:
            raise ValueError("The initial trial channel is outside this exact kinetic formula.")
        degree = 2 * radial + 4 * potential + yukawa
        add_term(result, (radial, potential, yukawa), coefficient * (36 + degree))
        add_term(result, (radial + 1, potential, yukawa), -coefficient / 2)
        if radial:
            # Delta((r^2)^a V^b B^k), with b*k=0 and b,k<=1.
            laplacian = 2 * radial * (72 + 2 * radial - 2 + 8 * potential + 2 * yukawa)
            add_term(result, (radial - 1, potential, yukawa), -coefficient * laplacian / 2)
        if potential:
            # Delta V = 48 r^2 in the specified SU(3) normalization.
            add_term(result, (radial + 1, 0, 0), -24 * coefficient)
    return result


def laguerre(channel: int, level: int) -> Polynomial:
    degree = (0, 1, 4)[channel]
    base = (
        {(0, 0, 0): F(1)},
        {(0, 0, 1): F(1)},
        {(0, 1, 0): F(1), (2, 0, 0): -F(6, 37)},
    )[channel]
    result: Polynomial = {}
    for power in range(level + 1):
        coefficient = F((-1)**power * math.comb(level + 35 + degree, level - power),
                        math.factorial(power))
        for (radial, potential, yukawa), value in base.items():
            add_term(result, (radial + power, potential, yukawa), coefficient * value)
    return result


def exact_matrices(levels: int, channels: int) -> tuple[dict[str, list[list[F]]], list[Polynomial]]:
    basis = [laguerre(channel, level) for channel in range(channels) for level in range(levels)]
    images = {
        "T": [kinetic(vector) for vector in basis],
        "V": [scale_shift(vector, (0, 1, 0)) for vector in basis],
        "B": [scale_shift(vector, (0, 0, 1)) for vector in basis],
    }
    matrices: dict[str, list[list[F]]] = {}
    matrices["G"] = [[inner(left, right) for right in basis] for left in basis]
    matrices["R"] = [[inner(left, scale_shift(right, (1, 0, 0))) for right in basis] for left in basis]
    for name, image in images.items():
        matrices[name] = [[inner(left, right) for right in image] for left in basis]
        matrices[name + name] = [[inner(left, right) for right in image] for left in image]
    for left_name, right_name in (("T", "V"), ("T", "B"), ("V", "B")):
        left_image, right_image = images[left_name], images[right_name]
        matrices[left_name + right_name] = [
            [inner(left_image[i], right_image[j]) + inner(right_image[i], left_image[j])
             for j in range(len(basis))] for i in range(len(basis))
        ]
    # These identities follow from the chosen angular/Fischer and Laguerre basis.
    for i, row in enumerate(matrices["G"]):
        if row[i] <= 0 or any(value != 0 for j, value in enumerate(row) if j != i):
            raise ArithmeticError("New exact trial Gram matrix is not the specified positive diagonal.")
    return matrices, basis


def normalize(matrices: dict[str, list[list[F]]]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    norm = np.sqrt([float(row[i]) for i, row in enumerate(matrices["G"])])
    return {name: np.array(matrix, dtype=float) / norm[:, None] / norm[None, :]
            for name, matrix in matrices.items()}, norm


def physical_matrices(matrices: dict[str, np.ndarray], width: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    h = width * matrices["T"] + width**-2 * matrices["V"] + width**-.5 * matrices["B"]
    j = (
        width**2 * matrices["TT"] + width**-4 * matrices["VV"]
        + width**-1 * (matrices["BB"] + matrices["TV"])
        + width**.5 * matrices["TB"] + width**-2.5 * matrices["VB"]
    )
    y = matrices["G"] + width**-1 * matrices["R"]
    return h, j, y


def search(matrices: dict[str, np.ndarray]) -> tuple[dict[str, object], np.ndarray]:
    def penalty(parameters: np.ndarray, with_vector: bool = False):
        width, center, delta = np.exp(parameters[0]), parameters[1], np.exp(parameters[2])
        h, j, y = physical_matrices(matrices, width)
        matrix = j - 2 * center * h + center**2 * matrices["G"] + delta * y
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        value = 2 / (3 * np.sqrt(3)) * max(0, eigenvalues[0])**1.5 / delta
        return (value, eigenvectors[:, 0]) if with_vector else value

    result = differential_evolution(
        penalty, [(np.log(.8), np.log(9)), (20, 180), (np.log(.02), np.log(5000))],
        seed=6601, popsize=12, maxiter=220, tol=2e-10, polish=True,
    )
    # The final vector supplies its own optimized energy center and exact
    # residual formula; numerical e and delta are only search coordinates.
    _, vector = penalty(result.x, with_vector=True)
    width = float(np.exp(result.x[0]))
    h, j, y = physical_matrices(matrices, width)
    center = float(vector @ h @ vector)
    variance = float(vector @ j @ vector - center**2)
    moment_value = float(vector @ y @ vector)
    if vector[0] < 0:
        vector = -vector
    return {
        "width": width,
        "center": center,
        "variance": variance,
        "second_position_moment": moment_value,
        "residual_moment_product": float(np.sqrt(max(0, variance)) * moment_value),
        "penalty_delta": float(np.exp(result.x[2])),
        "orthonormal_coefficient": vector.tolist(),
        "search_bounds_width_center_delta": [[.8, 9], [20, 180], [.02, 5000]],
        "optimizer_success": bool(result.success),
    }, vector


def rational_candidate(matrices: dict[str, list[list[F]]], norm: np.ndarray,
                       optimum: dict[str, object], vector: np.ndarray) -> dict[str, object]:
    # A square rational width keeps every scaled operator coefficient rational.
    width_root = F(float(optimum["width"])**.5).limit_denominator(50)
    width = width_root**2
    raw = vector / norm
    raw /= max(abs(raw))
    coefficient = [F(float(value)).limit_denominator(100000) for value in raw]
    quadratic = lambda name: sum(
        (left * matrices[name][i][j] * right
         for i, left in enumerate(coefficient) for j, right in enumerate(coefficient)), F(0)
    )
    g = quadratic("G")
    h = width * quadratic("T") + width**-2 * quadratic("V") + width_root**-1 * quadratic("B")
    j = (
        width**2 * quadratic("TT") + width**-4 * quadratic("VV")
        + width**-1 * (quadratic("BB") + quadratic("TV"))
        + width_root * quadratic("TB") + width_root**-5 * quadratic("VB")
    )
    y = g + width**-1 * quadratic("R")
    center, variance, moment_value = h / g, j / g - (h / g)**2, y / g
    return {
        "width": str(width),
        "width_square_root": str(width_root),
        "basis_coefficient": [str(value) for value in coefficient],
        "norm_square": str(g),
        "center": str(center),
        "variance": str(variance),
        "second_position_moment": str(moment_value),
        "residual_moment_product_square": str(variance * moment_value**2),
        "approximate_center": float(center),
        "approximate_residual_moment_product": float(variance * moment_value**2)**.5,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--levels", type=int, default=3)
    parser.add_argument("--channels", type=int, default=3, choices=(2, 3))
    args = parser.parse_args()
    exact, basis = exact_matrices(args.levels, args.channels)
    matrices, norm = normalize(exact)
    optimum, vector = search(matrices)
    candidate = rational_candidate(exact, norm, optimum, vector)
    record = {
        "scope": "Exact physical matrix and rational trial data; exploratory search, no parent certificate.",
        "channel": ["s", "B s", "(V - 6 r^4/37) s"][:args.channels],
        "laguerre_level_count_per_channel": args.levels,
        "basis_order": "channel-major, then levels 0 through count-1",
        "quartic_moment_at_width_one": [str(value) for value in V_MOMENT],
        "new_quartic_wick_sum": {
            "third": {"pairings": 10395, "signed_sum": "7238522880", "denominator": "512"},
            "fourth": {"pairings": 2027025, "signed_sum": "17363041597440", "denominator": "4096"},
        },
        "exact_matrix": {name: [[str(value) for value in row] for row in matrix]
                         for name, matrix in exact.items()},
        "numerical_optimum": optimum,
        "rational_candidate": candidate,
    }
    destination = Path(__file__).with_name(f"angular-leakage-trial-{args.channels}-{args.levels}.json")
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({
        "artifact": str(destination),
        "basis_dimension": len(basis),
        "numerical_optimum": optimum,
        "rational_candidate_width": candidate["width"],
        "rational_candidate_center": candidate["approximate_center"],
        "rational_candidate_product": candidate["approximate_residual_moment_product"],
    }, indent=2))


if __name__ == "__main__":
    main()
