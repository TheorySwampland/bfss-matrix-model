"""Approximate the centered angular equilibrium and its variance functional.

This computes minimizers of the discrete logarithmic energy. The resulting
cycle integrals are equilibrium approximations, not finite-rank trace variances.

Run with:
    uv run --with numpy --with scipy fermion-equilibrium-numerics.py 64 128 256
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.special import roots_hermite


def equilibrium(number: int) -> dict[str, float | int]:
    """Find the unique centered discrete minimizer by damped Newton iteration."""
    angle = roots_hermite(number)[0] / np.sqrt(2 * number)
    lower = np.tril_indices(number, -1)

    def energy(value: np.ndarray) -> float:
        if np.min(np.diff(value)) <= 0 or value[-1] - value[0] >= np.pi:
            return float("inf")
        half_difference = (value[:, None] - value[None, :])[lower] / 2
        return float(
            np.sum(
                -2 * np.log(np.abs(np.sin(half_difference)))
                - 16 * np.log(np.cos(half_difference))
            )
        )

    for iteration in range(40):
        half_difference = (angle[:, None] - angle[None, :]) / 2
        np.fill_diagonal(half_difference, 1.0)
        first = -1 / np.tan(half_difference) + 8 * np.tan(half_difference)
        np.fill_diagonal(first, 0)
        gradient = first.sum(axis=1)
        second = (
            0.5 / np.sin(half_difference) ** 2
            + 4 / np.cos(half_difference) ** 2
        )
        np.fill_diagonal(second, 0)
        hessian = (
            np.diag(second.sum(axis=1))
            - second
            + np.ones((number, number)) / number
        )
        step = solve(hessian, -gradient, assume_a="pos")
        max_step = float(np.max(np.abs(step)))
        if max_step < 1e-12:
            break
        old_energy = energy(angle)
        directional_derivative = float(np.dot(gradient, step))
        factor = 1.0
        for _ in range(50):
            candidate = angle + factor * step
            if energy(candidate) <= (
                old_energy + 1e-4 * factor * directional_derivative
            ):
                angle = candidate - candidate.mean()
                break
            factor /= 2
        else:
            raise RuntimeError("The Newton line search did not converge.")
    else:
        raise RuntimeError("The Newton iteration did not converge.")

    secant = 1 / np.cos((angle[:, None] - angle[None, :]) / 2)
    secant_squared = secant @ secant
    cycle_integral = float(np.sum(secant_squared**2) / number**4)
    return {
        "number_of_equilibrium_points": number,
        "newton_iterations": iteration,
        "max_newton_step": max_step,
        "gradient_infinity_norm": float(np.max(np.abs(gradient))),
        "outer_angle": float(angle[-1]),
        "second_moment": float(np.mean(angle**2)),
        "cycle_integral": cycle_integral,
        "variance_coefficient_estimate": 504 / 5 * cycle_integral,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("number", nargs="+", type=int)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    if any(number < 2 for number in arguments.number):
        parser.error("Each point count must be at least two.")
    result = {
        "method": "Centered discrete energy minimization by damped Newton iteration",
        "scope": (
            "Equilibrium approximations, not exact finite-rank trace variances; "
            "the discretization error is not certified."
        ),
        "records": [equilibrium(number) for number in arguments.number],
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if arguments.output is not None:
        arguments.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
