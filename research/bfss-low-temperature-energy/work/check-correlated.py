# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Check one spin copy of the single-matrix fermion Gaussian.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/check-correlated.py

The full BFSS spin representation consists of eight identical copies.
This finite computation checks the factors and signs used in the accompanying
single-matrix-algebra.md; it is not a substitute for that note's proof.
"""

import json

import numpy as np
from scipy.linalg import eigh, expm


def majorana_operator(mode_count):
    dimension = 2**mode_count
    annihilator = []
    for mode in range(mode_count):
        operator = np.zeros((dimension, dimension), dtype=complex)
        for occupation in range(dimension):
            if occupation >> mode & 1:
                lower_occupation = occupation & ((1 << mode) - 1)
                sign = (-1) ** lower_occupation.bit_count()
                operator[occupation ^ (1 << mode), occupation] = sign
        annihilator.append(operator)
    first = [
        (operator + operator.conj().T) / np.sqrt(2)
        for operator in annihilator
    ]
    second = [
        (operator - operator.conj().T) / (1j * np.sqrt(2))
        for operator in annihilator
    ]
    return first, second


def main():
    mode_count = 3
    first, second = majorana_operator(mode_count)
    majorana = first + second
    color = np.array(
        [[0.0, 0.7, -0.4], [-0.7, 0.0, 1.2], [0.4, -1.2, 0.0]]
    )
    direction = np.array(
        [[0.0, -0.3, 0.8], [0.3, 0.0, 0.5], [-0.8, -0.5, 0.0]]
    )
    tau = 0.9
    vacuum = np.eye(2**mode_count)[:, 0]

    def state(color_matrix):
        yukawa = np.zeros((2**mode_count, 2**mode_count), dtype=complex)
        for row in range(mode_count):
            for column in range(mode_count):
                yukawa += (
                    0.5j
                    * color_matrix[row, column]
                    * (
                        first[row] @ first[column]
                        - second[row] @ second[column]
                    )
                )
        vector = expm(-tau * yukawa / 2) @ vacuum
        norm_squared = float(np.vdot(vector, vector).real)
        return vector / np.sqrt(norm_squared), norm_squared, yukawa

    vector, norm_direct, yukawa = state(color)
    eigenvalue, eigenvector = eigh(1j * color)
    sech = 1 / np.cosh(tau * eigenvalue)
    tanh = np.tanh(tau * eigenvalue)
    sech_matrix = (eigenvector * sech) @ eigenvector.conj().T
    tanh_matrix = (eigenvector * tanh) @ eigenvector.conj().T
    complex_structure = np.array([[0.0, -1.0], [1.0, 0.0]])
    gamma = np.diag([1.0, -1.0])
    covariance_formula = (
        np.kron(1j * complex_structure, sech_matrix)
        - np.kron(gamma, tanh_matrix)
    )
    covariance_direct = np.array(
        [
            [
                -np.vdot(vector, (left @ right - right @ left) @ vector)
                for right in majorana
            ]
            for left in majorana
        ]
    )

    step = 1e-5
    derivative = (
        state(color + step * direction)[0]
        - state(color - step * direction)[0]
    ) / (2 * step)
    metric_direct = float(np.vdot(derivative, derivative).real)
    berry_direct = complex(np.vdot(vector, derivative))
    spectral_direction = eigenvector.conj().T @ (1j * direction) @ eigenvector
    metric_formula = 0.0
    hessian_formula = 0.0
    for row in range(mode_count):
        for column in range(mode_count):
            gap = eigenvalue[row] - eigenvalue[column]
            if abs(gap) < 1e-10:
                sech_difference = -tau * sech[row] * tanh[row]
                tanh_difference = tau * sech[row] ** 2
            else:
                sech_difference = (sech[row] - sech[column]) / gap
                tanh_difference = (tanh[row] - tanh[column]) / gap
            weight = abs(spectral_direction[row, column]) ** 2
            # One spin copy has one eighth of the full metric and Hessian.
            metric_formula += (
                (sech_difference**2 + tanh_difference**2) * weight / 8
            )
            hessian_formula += tau * tanh_difference * weight / 2

    norm_formula = float(np.sqrt(np.prod(np.cosh(tau * eigenvalue))))
    yukawa_direct = float(np.vdot(vector, yukawa @ vector).real)
    yukawa_formula = float(-0.5 * np.sum(eigenvalue * tanh))
    np.testing.assert_allclose(norm_direct, norm_formula, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(
        covariance_direct, covariance_formula, rtol=1e-12, atol=1e-12
    )
    np.testing.assert_allclose(
        metric_direct, metric_formula, rtol=1e-8, atol=1e-10
    )
    np.testing.assert_allclose(berry_direct, 0.0, rtol=0, atol=1e-9)
    np.testing.assert_allclose(
        yukawa_direct, yukawa_formula, rtol=1e-12, atol=1e-12
    )
    assert metric_formula <= hessian_formula / 4 + 1e-14
    result = {
        "norm_direct": norm_direct,
        "norm_formula": norm_formula,
        "covariance_max_error": float(
            np.max(np.abs(covariance_direct - covariance_formula))
        ),
        "metric_direct": metric_direct,
        "metric_formula": float(metric_formula),
        "quarter_hessian": float(hessian_formula / 4),
        "berry_magnitude": abs(berry_direct),
        "metric_bounded": bool(metric_formula <= hessian_formula / 4 + 1e-14),
        "yukawa_direct": yukawa_direct,
        "yukawa_formula": yukawa_formula,
        "check": "passed",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
