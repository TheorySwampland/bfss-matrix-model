# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Finite Clifford, color, and Wick checks for smooth-frequency-trial.md.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/check-smooth-frequency.py

The Clifford calculation uses one spin copy and restores the factor of eight
explicitly. The color and Wick checks use complete traceless matrix bases.
"""

import json

import numpy as np
from scipy.linalg import eigh, expm


def majorana_operator(mode_count):
    annihilator = []
    for mode in range(mode_count):
        operator = np.zeros((2**mode_count, 2**mode_count), dtype=complex)
        for occupation in range(2**mode_count):
            if occupation >> mode & 1:
                lower_occupation = occupation & ((1 << mode) - 1)
                operator[occupation ^ (1 << mode), occupation] = (
                    -1
                ) ** lower_occupation.bit_count()
        annihilator.append(operator)
    creation = [operator.conj().T for operator in annihilator]
    first = [
        (operator + operator.conj().T) / np.sqrt(2)
        for operator in annihilator
    ]
    second = [
        (operator - operator.conj().T) / (1j * np.sqrt(2))
        for operator in annihilator
    ]
    return creation, first, second


def check_clifford():
    mode_count = 3
    creation, first, second = majorana_operator(mode_count)
    majorana = first + second
    vacuum = np.eye(2**mode_count)[:, 0]
    color = np.array(
        [[0.0, 0.7, -0.4], [-0.7, 0.0, 1.2], [0.4, -1.2, 0.0]]
    )
    direction = np.array(
        [[0.0, -0.3, 0.8], [0.3, 0.0, 0.5], [-0.8, -0.5, 0.0]]
    )
    cutoff = 0.37

    def spectral(color_matrix):
        value, vector = eigh(1j * color_matrix)
        frequency = np.sqrt(value**2 + cutoff**2)
        omega = (vector * frequency) @ vector.conj().T
        return value, vector, frequency, omega

    def quadratic(color_matrix):
        return sum(
            (
                0.5j
                * color_matrix[row, column]
                * (
                    first[row] @ first[column]
                    - second[row] @ second[column]
                )
                for row in range(mode_count)
                for column in range(mode_count)
            ),
            np.zeros((2**mode_count, 2**mode_count), dtype=complex),
        )

    def state(color_matrix):
        value, vector, frequency, omega = spectral(color_matrix)
        transformed_color = (
            -1j * (vector * np.arcsinh(value / cutoff)) @ vector.conj().T
        )
        result = expm(-quadratic(transformed_color) / 2) @ vacuum
        # This is the one-copy counterpart of the eight-copy normalization.
        norm_squared_formula = np.sqrt(np.prod(frequency / cutoff))
        np.testing.assert_allclose(
            np.vdot(result, result).real,
            norm_squared_formula,
            rtol=1e-12,
            atol=1e-12,
        )
        result /= np.sqrt(norm_squared_formula)
        # Independently compare the globally smooth BCS representation.
        pairing = -1j * color_matrix @ np.linalg.inv(
            cutoff * np.eye(mode_count) + omega
        )
        generator = sum(
            0.5
            * pairing[row, column]
            * (creation[row] @ creation[column])
            for row in range(mode_count)
            for column in range(mode_count)
        )
        bcs = expm(generator) @ vacuum
        bcs /= np.linalg.norm(bcs)
        np.testing.assert_allclose(result, bcs, rtol=1e-12, atol=1e-12)
        return result

    vector = state(color)
    value, eigenvector, frequency, omega = spectral(color)
    inverse = np.linalg.inv(omega)
    complex_structure = np.array([[0, -1], [1, 0]])
    gamma = np.diag([1, -1])
    covariance = (
        np.kron(1j * complex_structure, cutoff * inverse)
        - np.kron(gamma, (1j * color) @ inverse)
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
        state(color + step * direction)
        - state(color - step * direction)
    ) / (2 * step)
    omega_derivative = (
        spectral(color + step * direction)[3]
        - spectral(color - step * direction)[3]
    ) / (2 * step)
    fermion_metric = float(8 * np.vdot(derivative, derivative).real)
    boson_metric = float(
        np.trace(inverse @ omega_derivative @ inverse @ omega_derivative).real
    )
    combined_formula = float(
        np.trace(inverse @ (1j * direction) @ inverse @ (1j * direction)).real
    )
    yukawa_direct = float(
        8 * np.vdot(vector, quadratic(color) @ vector).real
    )
    yukawa_formula = float(-4 * np.sum(value**2 / frequency))
    np.testing.assert_allclose(
        covariance, covariance_direct, rtol=1e-12, atol=1e-12
    )
    np.testing.assert_allclose(
        boson_metric + fermion_metric,
        combined_formula,
        rtol=1e-8,
        atol=1e-9,
    )
    np.testing.assert_allclose(
        yukawa_direct, yukawa_formula, rtol=1e-12, atol=1e-12
    )
    np.testing.assert_allclose(np.vdot(vector, derivative), 0, atol=1e-9)
    return {
        "covariance_error": float(np.max(np.abs(covariance - covariance_direct))),
        "fermion_metric": fermion_metric,
        "boson_metric": boson_metric,
        "combined_metric": boson_metric + fermion_metric,
        "combined_formula": combined_formula,
        "yukawa_direct": yukawa_direct,
        "yukawa_formula": yukawa_formula,
    }


def traceless_basis(rank):
    basis = []
    for row in range(rank):
        for column in range(row + 1, rank):
            matrix = np.zeros((rank, rank), dtype=complex)
            matrix[row, column] = matrix[column, row] = 1 / np.sqrt(2)
            basis.append(matrix)
            matrix = np.zeros((rank, rank), dtype=complex)
            matrix[row, column] = -1j / np.sqrt(2)
            matrix[column, row] = 1j / np.sqrt(2)
            basis.append(matrix)
    for count in range(1, rank):
        matrix = np.zeros((rank, rank), dtype=complex)
        for index in range(count):
            matrix[index, index] = 1 / np.sqrt(count * (count + 1))
        matrix[count, count] = -count / np.sqrt(count * (count + 1))
        basis.append(matrix)
    return np.array(basis)


def adjoint_matrix(matrix, basis):
    return np.array(
        [
            [
                np.trace(left.conj().T @ (right @ matrix - matrix @ right))
                for right in basis
            ]
            for left in basis
        ]
    )


def check_color(rank):
    basis = traceless_basis(rank)
    eigenvalue = np.linspace(-1.3, 1.3, rank) + np.sin(np.arange(rank)) / 7
    eigenvalue -= np.mean(eigenvalue)
    cutoff = 0.7
    value, vector = eigh(adjoint_matrix(np.diag(eigenvalue), basis))
    frequency = np.sqrt(value**2 + cutoff**2)
    inverse = (vector / frequency) @ vector.conj().T
    first = cutoff / frequency
    second = value / frequency
    boson_metric = 0.0
    fermion_metric = 0.0
    trace_metric = 0.0
    for direction in basis:
        transformed = vector.conj().T @ adjoint_matrix(direction, basis) @ vector
        trace_metric += np.sum(
            abs(transformed) ** 2 / (frequency[:, None] * frequency[None, :])
        )
        for row in range(rank**2 - 1):
            for column in range(rank**2 - 1):
                gap = value[row] - value[column]
                if abs(gap) < 1e-8:
                    dw = value[row] / frequency[row]
                    df = -cutoff * value[row] / frequency[row] ** 3
                    dh = cutoff**2 / frequency[row] ** 3
                else:
                    dw = (frequency[row] - frequency[column]) / gap
                    df = (first[row] - first[column]) / gap
                    dh = (second[row] - second[column]) / gap
                weight = abs(transformed[row, column]) ** 2
                boson_metric += (
                    dw**2 * weight / (frequency[row] * frequency[column])
                )
                fermion_metric += (df**2 + dh**2) * weight
    root_inverse = 1 / np.sqrt(
        (eigenvalue[:, None] - eigenvalue[None, :]) ** 2 + cutoff**2
    )
    row_sum = root_inverse.sum(axis=1)
    row_quantity = float(np.sum(row_sum**2) - rank / cutoff**2)
    np.testing.assert_allclose(
        boson_metric + fermion_metric,
        2 * row_quantity,
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        trace_metric, 2 * row_quantity, rtol=1e-12, atol=1e-12
    )
    # Whiten the exact traceless covariance, then contract independent real
    # Gaussian coordinates directly in the fundamental matrix representation.
    covariance = inverse / (2 * rank)
    covariance_value, covariance_vector = eigh(covariance.real)
    covariance_root = (
        covariance_vector * np.sqrt(covariance_value)
    ) @ covariance_vector.T
    whitened_basis = np.einsum("ab,aij->bij", covariance_root, basis)
    square_product = 0.0
    alternating_product = 0.0
    commutator_square = 0.0
    for left in whitened_basis:
        for right in whitened_basis:
            square_product += np.trace(left @ left @ right @ right).real
            alternating_product += np.trace(left @ right @ left @ right).real
            commutator = left @ right - right @ left
            commutator_square += np.trace(
                commutator.conj().T @ commutator
            ).real
    scale = 1 / (2 * rank)
    square_formula = scale**2 * np.sum((row_sum - 1 / (cutoff * rank)) ** 2)
    alternating_formula = scale**2 * (
        rank / cutoff**2
        - 2 * np.sum(row_sum) / (cutoff * rank)
        + 1 / (cutoff**2 * rank)
    )
    commutator_formula = 2 * scale**2 * row_quantity
    np.testing.assert_allclose(
        [square_product, alternating_product, commutator_square],
        [square_formula, alternating_formula, commutator_formula],
        rtol=1e-12,
        atol=1e-12,
    )
    return {
        "N": rank,
        "combined_metric": float(boson_metric + fermion_metric),
        "trace_metric": float(trace_metric),
        "twice_row_quantity": 2 * row_quantity,
        "commutator_wick": float(commutator_square),
        "commutator_formula": commutator_formula,
        "transverse_quartic": float(56 * rank * commutator_square / 4),
        "quartic_formula": 7 * row_quantity / rank,
    }


def main():
    result = {
        "clifford": check_clifford(),
        "color": [check_color(rank) for rank in (2, 3, 4)],
        "check": "passed",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
