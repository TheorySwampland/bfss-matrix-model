# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Finite CAR, spin-lift, and singlet checks for smooth-multiplicity.md.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/check-fermion-dressing.py

The lift calculation uses one spin copy and three color modes. Singlet tests
use SU(2) with two species and SU(3) with one species, constructing the singlet
projector from the full gauge Casimir. These finite checks support the displayed
normalizations; the representation argument in the note supplies the proof
for arbitrary rank and eight species.
"""

import json

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import csr_matrix


def annihilator(mode_count):
    dimension = 2**mode_count
    result = []
    for mode in range(mode_count):
        column = np.array([
            state for state in range(dimension) if state >> mode & 1
        ])
        row = column ^ (1 << mode)
        coefficient = np.array([
            (-1) ** int(state & ((1 << mode) - 1)).bit_count()
            for state in column
        ])
        result.append(csr_matrix(
            (coefficient, (row, column)),
            shape=(dimension, dimension),
            dtype=complex,
        ))
    return result


def hermitian_basis(rank):
    result = []
    for row in range(rank):
        for column in range(row + 1, rank):
            symmetric = np.zeros((rank, rank), dtype=complex)
            symmetric[row, column] = symmetric[column, row] = 1 / np.sqrt(2)
            result.append(symmetric)
            antisymmetric = np.zeros((rank, rank), dtype=complex)
            antisymmetric[row, column] = -1j / np.sqrt(2)
            antisymmetric[column, row] = 1j / np.sqrt(2)
            result.append(antisymmetric)
    for index in range(1, rank):
        diagonal = np.zeros((rank, rank), dtype=complex)
        diagonal[np.arange(index), np.arange(index)] = 1
        diagonal[index, index] = -index
        result.append(diagonal / np.sqrt(index * (index + 1)))
    return result


def max_sparse_entry(matrix):
    return float(np.max(np.abs(matrix.data))) if matrix.nnz else 0.0


def check_lift():
    mode_count = 3
    destroy = [operator.toarray() for operator in annihilator(mode_count)]
    create = [operator.conj().T for operator in destroy]
    first = [(left + right) / np.sqrt(2) for left, right in zip(destroy, create)]
    second = [
        (left - right) / (1j * np.sqrt(2))
        for left, right in zip(destroy, create)
    ]
    majorana = first + second
    vacuum = np.eye(2**mode_count)[:, 0]
    zero = np.zeros((2**mode_count, 2**mode_count), dtype=complex)
    gamma_second = np.array([[0.0, -1.0], [-1.0, 0.0]])
    color = np.array([[0.0, 0.7, -0.4], [-0.7, 0.0, 1.2], [0.4, -1.2, 0.0]])
    direction = np.array([[0.0, -0.3, 0.8], [0.3, 0.0, 0.5], [-0.8, -0.5, 0.0]])
    cutoff = 0.37

    def lift(color_matrix):
        value, vector = eigh(1j * color_matrix)
        angle = (vector * np.arctan(value / cutoff)) @ vector.conj().T
        coefficient = -1j * np.kron(gamma_second, angle) / 4
        generator = sum((
            coefficient[row, column] * majorana[row] @ majorana[column]
            for row in range(2 * mode_count)
            for column in range(2 * mode_count)
        ), zero.copy())
        return expm(generator), expm(-1j * np.kron(gamma_second, angle) / 2)

    unitary, orthogonal = lift(color)
    np.testing.assert_allclose(unitary.conj().T @ unitary, np.eye(8), atol=1e-12)
    np.testing.assert_allclose(orthogonal.imag, 0, atol=1e-12)
    np.testing.assert_allclose(orthogonal.T @ orthogonal, np.eye(6), atol=1e-12)
    for row in range(2 * mode_count):
        transformed = sum((
            orthogonal[row, column] * majorana[column]
            for column in range(2 * mode_count)
        ), zero.copy())
        np.testing.assert_allclose(
            unitary.conj().T @ majorana[row] @ unitary,
            transformed,
            atol=1e-12,
        )

    value, vector = eigh(1j * color)
    transformed_color = -1j * (
        vector * np.arcsinh(value / cutoff)
    ) @ vector.conj().T
    yukawa = sum((
        0.5j * transformed_color[row, column]
        * (first[row] @ first[column] - second[row] @ second[column])
        for row in range(mode_count) for column in range(mode_count)
    ), zero.copy())
    reference = expm(-yukawa / 2) @ vacuum
    reference /= np.linalg.norm(reference)
    np.testing.assert_allclose(unitary @ vacuum, reference, atol=1e-12)

    angle = np.arctan(value / cutoff)
    derivative = vector.conj().T @ (1j * direction) @ vector
    current_spectral = np.zeros((mode_count, mode_count), dtype=complex)
    pair_spectral = np.zeros_like(current_spectral)
    for row in range(mode_count):
        for column in range(mode_count):
            if row == column:
                pair_spectral[row, column] = (
                    cutoff / (2 * (value[row] ** 2 + cutoff**2))
                    * derivative[row, column]
                )
            else:
                difference = (angle[row] - angle[column]) / 2
                divided = derivative[row, column] / (value[row] - value[column])
                current_spectral[row, column] = (1 - np.cos(difference)) * divided
                pair_spectral[row, column] = np.sin(difference) * divided
    current = vector @ current_spectral @ vector.conj().T
    pair = vector @ pair_spectral @ vector.conj().T
    np.testing.assert_allclose(current.imag, 0, atol=1e-12)
    np.testing.assert_allclose(current.T, -current, atol=1e-12)
    np.testing.assert_allclose(pair.real, 0, atol=1e-12)
    np.testing.assert_allclose(pair.T, -pair, atol=1e-12)
    generator = sum((
        current[row, column] * create[row] @ destroy[column]
        + 0.5 * pair[row, column]
        * (destroy[row] @ destroy[column] - create[row] @ create[column])
        for row in range(mode_count) for column in range(mode_count)
    ), zero.copy())
    step = 1e-6
    lift_derivative = (
        lift(color + step * direction)[0] - lift(color - step * direction)[0]
    ) / (2 * step)
    connection_error = float(np.max(np.abs(
        unitary.conj().T @ lift_derivative - generator
    )))
    assert connection_error < 1e-8
    metric = float(np.linalg.norm(lift_derivative @ vacuum) ** 2)
    metric_formula = float(np.linalg.norm(pair) ** 2 / 2)
    np.testing.assert_allclose(metric, metric_formula, rtol=1e-8, atol=1e-9)
    assert np.linalg.norm(current) <= np.linalg.norm(pair) + 1e-12
    return {
        "connection_max_error": connection_error,
        "one_species_vacuum_metric": metric,
        "half_pair_hs_squared": metric_formula,
        "current_hs_squared": float(np.linalg.norm(current) ** 2),
    }


def check_singlet(rank, species_count, occupation_cutoff):
    basis = hermitian_basis(rank)
    color_dimension = len(basis)
    mode_count = species_count * color_dimension
    dimension = 2**mode_count
    structure = np.array([
        [[-1j * np.trace((left @ right - right @ left) @ last)
          for last in basis] for right in basis] for left in basis
    ]).real
    np.testing.assert_allclose(
        np.einsum("abc,dbc->ad", structure, structure),
        2 * rank * np.eye(color_dimension),
        atol=1e-12,
    )
    destroy = annihilator(mode_count)
    create = [operator.getH() for operator in destroy]
    zero = csr_matrix((dimension, dimension), dtype=complex)
    current_by_species = []
    casimir_error = 0.0
    for species in range(species_count):
        offset = species * color_dimension
        occupation = sum((
            create[offset + color] @ destroy[offset + color]
            for color in range(color_dimension)
        ), zero.copy())
        current = []
        pair_creation = []
        for color in range(color_dimension):
            generator = zero.copy()
            pair = zero.copy()
            for row, column in zip(*np.where(np.abs(structure[color]) > 1e-12)):
                coefficient = structure[color, row, column]
                generator += (
                    -1j * coefficient * create[offset + row] @ destroy[offset + column]
                )
                pair += 0.5 * coefficient * create[offset + row] @ create[offset + column]
            current.append(generator)
            pair_creation.append(pair)
        residual = (
            sum((operator @ operator for operator in current), zero.copy())
            - 2 * rank * occupation
            + 2 * sum((operator @ operator.getH() for operator in pair_creation), zero.copy())
        )
        casimir_error = max(casimir_error, max_sparse_entry(residual))
        current_by_species.append(current)
    assert casimir_error < 1e-10

    gauge_current = [sum((
        current_by_species[species][color] for species in range(species_count)
    ), zero.copy()) for color in range(color_dimension)]
    gauge_casimir = sum((
        operator @ operator for operator in gauge_current
    ), zero.copy()).toarray()
    total_occupation = np.array([state.bit_count() for state in range(dimension)])
    selected = np.flatnonzero(total_occupation <= occupation_cutoff)
    value, vector = eigh(gauge_casimir[np.ix_(selected, selected)])
    singlet_count = int(np.count_nonzero(value < 1e-8))
    singlet = np.zeros((dimension, singlet_count), dtype=complex)
    singlet[selected] = vector[:, value < 1e-8]
    assert singlet_count > 0
    for operator in gauge_current:
        assert np.linalg.norm(operator @ singlet) < 1e-10
    mean_occupation = float(np.sum(
        np.abs(singlet) ** 2 * total_occupation[:, None]
    ) / singlet_count)

    random = np.random.default_rng(75)
    coefficient = random.normal(size=(color_dimension, color_dimension))
    coefficient -= coefficient.T
    coefficient /= np.linalg.norm(coefficient)
    pair = sum((
        0.5 * coefficient[row, column]
        * destroy[species * color_dimension + row]
        @ destroy[species * color_dimension + column]
        for species in range(species_count)
        for row in range(color_dimension) for column in range(color_dimension)
    ), zero.copy())
    pair_variance = float(np.linalg.norm((pair + pair.getH()) @ singlet) ** 2 / singlet_count)
    current = sum((
        1j * coefficient[row, column]
        * create[species * color_dimension + row]
        @ destroy[species * color_dimension + column]
        for species in range(species_count)
        for row in range(color_dimension) for column in range(color_dimension)
    ), zero.copy())
    current_variance = float(np.linalg.norm(current @ singlet) ** 2 / singlet_count)
    vacuum_pair_variance = species_count / 2
    assert pair_variance <= vacuum_pair_variance + 1e-10
    if rank == 2:
        current_bound = 0.0
    else:
        assert occupation_cutoff <= color_dimension - 3
        current_bound = species_count * mean_occupation / (color_dimension - 3)
    assert current_variance <= current_bound + 1e-10
    return {
        "N": rank,
        "species": species_count,
        "occupation_cutoff": occupation_cutoff,
        "singlet_dimension": singlet_count,
        "mean_occupation": mean_occupation,
        "car_jacobi_max_residual": casimir_error,
        "pair_variance": pair_variance,
        "vacuum_pair_variance": vacuum_pair_variance,
        "current_variance": current_variance,
        "current_bound": current_bound,
    }


def main():
    print(json.dumps({
        "lift": check_lift(),
        "singlet": [check_singlet(2, 2, 2), check_singlet(3, 1, 5)],
        "check": "passed",
    }, indent=2))


if __name__ == "__main__":
    main()
