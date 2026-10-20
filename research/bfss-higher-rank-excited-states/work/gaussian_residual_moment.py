"""Exact Wick constants and a new residual search for the physical SU(3) seed.

The numerical search uses the full H-image norm. It does not square the
Hamiltonian compressed to the two-dimensional trial space.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, minimize_scalar


def blade_product(left: int, right: int) -> tuple[int, int]:
    parity = sum((right & ((1 << j) - 1)).bit_count() for j in range(9) if left >> j & 1)
    return left ^ right, -1 if parity % 2 else 1


def multiply(left: dict[int, complex], right: dict[int, complex]) -> dict[int, complex]:
    result: dict[int, complex] = {}
    for a, x in left.items():
        for b, y in right.items():
            mask, sign = blade_product(a, b)
            result[mask] = result.get(mask, 0) + sign * x * y
    return {mask: value for mask, value in result.items() if value != 0}


def trace_word(spatial: tuple[int, ...], slots: tuple[int, ...]) -> Fraction:
    # C = (2 + i(gamma12 + gamma34 + gamma56 + gamma123456))/4.
    # Every word has even Clifford degree, so its trace is 16 times its scalar.
    c_numerator = {0: 2, 3: 1j, 12: 1j, 48: 1j, 63: 1j}
    product = {0: 1}
    for position, spatial_index in enumerate(spatial):
        if position in slots:
            product = multiply(product, c_numerator)
        product = multiply(product, {1 << spatial_index: 1})
    scalar = 16 * product.get(0, 0)
    assert scalar.imag == 0
    assert scalar.real == round(scalar.real)
    return Fraction(round(scalar.real), 4 ** len(slots))


def integrated_fourth_cumulant() -> tuple[Fraction, dict[str, list[str]]]:
    # The three color sums, divided by N^2 d, are 4, 2, 4.
    # The Gaussian pairings are (I,I,J,J), (I,J,I,J), (I,J,J,I).
    terms = [
        (1, (0,)),
        (-4, (0, 1)),
        (-3, (0, 2)),
        (12, (0, 1, 2)),
        (-6, (0, 1, 2, 3)),
    ]
    raw: dict[str, list[str]] = {}
    total = Fraction(0)
    for coefficient, slots in terms:
        spin_sums = [Fraction(0), Fraction(0), Fraction(0)]
        for i in range(9):
            for j in range(9):
                for pairing, word in enumerate(((i, i, j, j), (i, j, i, j), (i, j, j, i))):
                    spin_sums[pairing] += trace_word(word, slots)
        raw[str(slots)] = [str(value) for value in spin_sums]
        total += coefficient * sum(c * s for c, s in zip((4, 2, 4), spin_sums))
    return total / 2, raw


def matrices(width: float, fourth_constant: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    # Orthonormal basis (f_width, B f_width / sqrt(<B^2>)).
    d_space = 72
    b2 = 288 / width
    v0 = 216 / width**2
    v1 = 228 / width**2
    v_square = 52326 / width**4
    h = np.array([
        [18 * width + v0, np.sqrt(b2)],
        [np.sqrt(b2), 18.5 * width + v1],
    ])
    h_square = np.array([
        [d_space * (d_space + 2) * width**2 / 16
         + (d_space - 4) * width * v0 / 2 + v_square + b2,
         np.sqrt(b2) * (d_space * width / 2 + 2 * v1)],
        [np.sqrt(b2) * (d_space * width / 2 + 2 * v1),
         (d_space + 2) * (d_space + 4) * width**2 / 16
         + (d_space - 2) * width * v1 / 2
         + (1 + 8 / d_space) * v_square
         + fourth_constant / width**2 / b2],
    ])
    moment = np.diag([1 + 36 / width, 1 + 37 / width])
    return h, h_square, moment


def trial_record(width: float, angle: float, phase_cosine: float, fourth: float) -> dict[str, float]:
    h, h2, y = matrices(width, fourth)
    # Real symmetric matrices make only the cosine of the relative phase enter.
    a, b = np.cos(angle), np.sin(angle)
    expectations = lambda matrix: (
        a * a * matrix[0, 0] + b * b * matrix[1, 1]
        + 2 * a * b * phase_cosine * matrix[0, 1]
    )
    energy = expectations(h)
    h_square = expectations(h2)
    variance = h_square - energy**2
    moment = expectations(y)
    return {
        "width": float(width),
        "angle": float(angle),
        "relative_phase_cosine": float(phase_cosine),
        "center": float(energy),
        "variance": float(variance),
        "residual": float(np.sqrt(max(0, variance))),
        "second_position_moment": float(moment),
        "residual_moment_product": float(np.sqrt(max(0, variance)) * moment),
        "gram_leakage_minimum": float(np.linalg.eigvalsh(h2 - h @ h)[0]),
    }


def main() -> None:
    cumulant, spin_sums = integrated_fourth_cumulant()
    # E_x kappa4(B) = cumulant * N^2 d * sigma^4,
    # sigma^2=1/(2 omega). The 3 kappa2^2 term is explicit.
    rank, d_color = 3, 8
    fourth_sigma = (
        48 * rank**2 * (6 * d_color) * (6 * d_color + 2)
        + cumulant * rank**2 * d_color
    )
    fourth = fourth_sigma / 4
    assert fourth.denominator == 1
    # For fixed width and mixing magnitudes, variance is concave in the
    # relative phase cosine. Its minimum lies at one of the two real phases.
    objective = lambda z: trial_record(
        float(np.exp(z[0])), float(z[1]), 1.0, float(fourth)
    )["residual_moment_product"]
    result = differential_evolution(
        objective,
        bounds=[(-4, 5), (-np.pi / 2, np.pi / 2)],
        seed=6501,
        tol=1e-11,
        polish=True,
        maxiter=300,
    )
    one_state = minimize_scalar(
        lambda logarithm: trial_record(np.exp(logarithm), 0.0, 1.0, float(fourth))[
            "residual_moment_product"
        ],
        bounds=(-4, 5),
        method="bounded",
        options={"xatol": 1e-13},
    )
    width_exact, coefficient = Fraction(7, 2), -Fraction(1, 19)
    b2_exact = 288 / width_exact
    v0_exact, v1_exact = 216 / width_exact**2, 228 / width_exact**2
    v2_exact = 52326 / width_exact**4
    h0_exact = 18 * width_exact + v0_exact
    h1_exact = Fraction(37, 2) * width_exact + v1_exact
    j0_exact = 333 * width_exact**2 + 34 * width_exact * v0_exact + v2_exact + b2_exact
    j1_exact = (
        Fraction(703, 2) * width_exact**2 + 35 * width_exact * v1_exact
        + Fraction(10, 9) * v2_exact + 885 / width_exact
    )
    norm_exact = 1 + coefficient**2 * b2_exact
    center_exact = (
        h0_exact + 2 * coefficient * b2_exact
        + coefficient**2 * b2_exact * h1_exact
    ) / norm_exact
    variance_exact = (
        j0_exact
        + 2 * coefficient * b2_exact * (36 * width_exact + 2 * v1_exact)
        + coefficient**2 * b2_exact * j1_exact
    ) / norm_exact - center_exact**2
    moment_exact = (
        1 + 36 / width_exact
        + coefficient**2 * b2_exact * (1 + 37 / width_exact)
    ) / norm_exact
    record = {
        "scope": "New full-image residual data, not a spectral certificate.",
        "cumulant_coefficient_N2d_sigma4": str(cumulant),
        "spin_trace_pairing_sum": spin_sums,
        "su3_B4_coefficient_omega_minus2": str(fourth),
        "su3_V4_square_coefficient_omega_minus4": 52326,
        "sphere_potential_mean": "6/37",
        "sphere_potential_square_mean": "51/1924",
        "sphere_potential_variance": str(Fraction(51, 1924) - Fraction(6, 37)**2),
        "sphere_yukawa_second_channel_leakage_square": str(
            fourth / (36 * 37 * 8) - 8
        ),
        "exact_trial": {
            "width": str(width_exact),
            "coefficient_of_B": str(coefficient),
            "norm_square": str(norm_exact),
            "center": str(center_exact),
            "variance": str(variance_exact),
            "second_position_moment": str(moment_exact),
            "residual_moment_product_square": str(variance_exact * moment_exact**2),
        },
        "one_state_numerical_optimum": trial_record(np.exp(one_state.x), 0, 1, float(fourth)),
        "two_state_numerical_optimum": trial_record(
            np.exp(result.x[0]), result.x[1], 1, float(fourth)
        ),
        "explicit_trial_width3_ratio_minus_one_tenth": trial_record(
            3.0, np.arctan(-np.sqrt(96.0) / 10), 1, float(fourth)
        ),
    }
    destination = Path(__file__).with_name("gaussian-residual-moment.json")
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
