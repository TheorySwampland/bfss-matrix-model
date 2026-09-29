# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Check the finite-matrix identities in cluster-amplitude-review.md.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/check-cluster-amplitude.py

The checks use actual Hermitian matrices and real orthonormal color bases.
They include three and four blocks, noncommuting frequency and curvature
matrices, relative scalar centers, and finite differences of moving spectral
projectors. They verify finite-dimensional algebra and coefficients, not the
unresolved complementary-channel trace estimate or any large-rank limit.
"""

from itertools import combinations
import json
import math

import numpy as np


def commutator(left, right):
    return left @ right - right @ left


def norm_squared(matrix):
    return float(np.vdot(matrix, matrix).real)


def hermitian_basis(size, *, traceless=True):
    basis = []
    for row, column in combinations(range(size), 2):
        symmetric = np.zeros((size, size), dtype=complex)
        symmetric[row, column] = symmetric[column, row] = 1 / math.sqrt(2)
        antisymmetric = np.zeros_like(symmetric)
        antisymmetric[row, column] = 1j / math.sqrt(2)
        antisymmetric[column, row] = -1j / math.sqrt(2)
        basis.extend((symmetric, antisymmetric))
    for index in range(1, size):
        diagonal = np.zeros(size)
        diagonal[:index] = 1
        diagonal[index] = -index
        basis.append(np.diag(diagonal / math.sqrt(index * (index + 1))))
    if not traceless:
        basis.append(np.eye(size) / math.sqrt(size))
    return np.asarray(basis)


def block_structure(rank):
    offset = np.concatenate(([0], np.cumsum(rank)))
    region = [slice(left, right) for left, right in zip(offset[:-1], offset[1:])]
    label = np.repeat(np.arange(len(rank)), rank)
    return region, label, label[:, None] == label[None, :]


def random_hermitian(rng, size):
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    return (raw + raw.conj().T) / 2


def cross_basis(rank, eigenvalue):
    size = sum(rank)
    _, label, _ = block_structure(rank)
    basis, gap = [], []
    for row, column in combinations(range(size), 2):
        if label[row] == label[column]:
            continue
        symmetric = np.zeros((size, size), dtype=complex)
        symmetric[row, column] = symmetric[column, row] = 1 / math.sqrt(2)
        antisymmetric = np.zeros_like(symmetric)
        antisymmetric[row, column] = 1j / math.sqrt(2)
        antisymmetric[column, row] = -1j / math.sqrt(2)
        basis.extend((symmetric, antisymmetric))
        gap.extend([abs(eigenvalue[row] - eigenvalue[column])] * 2)
    basis = np.asarray(basis)
    flat = basis.reshape(len(basis), -1)
    np.testing.assert_allclose(flat.conj() @ flat.T, np.eye(len(basis)), atol=1e-13)
    return basis, np.asarray(gap)


def curvature_case(rank, seed):
    rng = np.random.default_rng(seed)
    size = sum(rank)
    region, label, mask = block_structure(rank)
    internal = np.zeros((8, size, size), dtype=complex)
    for transverse in range(8):
        for count, block in zip(rank, region):
            matrix = random_hermitian(rng, count)
            matrix -= np.trace(matrix) / count * np.eye(count)
            matrix /= max(1.0, float(np.linalg.norm(matrix, 2)))
            internal[transverse, block, block] = matrix
    center = rng.normal(scale=9, size=(8, len(rank)))
    center -= (center @ np.asarray(rank) / size)[:, None]
    diagonal = np.asarray([np.diag(np.repeat(values, rank)) for values in center])
    block_matrix = internal + diagonal
    eigenvalue = 8 * (label**2 + 2 * label) + 0.13 * np.arange(size)
    eigenvalue = eigenvalue - np.mean(eigenvalue)
    basis, gap = cross_basis(rank, eigenvalue)
    color_dimension = len(basis)
    curvature = np.zeros((8 * color_dimension, 8 * color_dimension))
    adjacency = np.zeros((8, 8))
    internal_energy = np.zeros(len(rank))
    commutator_list = []
    for first, second in combinations(range(8), 2):
        color = commutator(block_matrix[first], block_matrix[second])
        np.testing.assert_allclose(
            color, commutator(internal[first], internal[second]), atol=3e-13
        )
        commutator_list.append((first, second, color))
        for index, block in enumerate(region):
            internal_energy[index] += size / 2 * norm_squared(color[block, block])
        adjacency[first, second] = adjacency[second, first] = np.linalg.norm(color, 2)
        action = np.asarray([commutator(color, vector) for vector in basis])
        adjoint_matrix = np.einsum("aij,bij->ab", basis.conj(), action).real
        first_slice = slice(first * color_dimension, (first + 1) * color_dimension)
        second_slice = slice(second * color_dimension, (second + 1) * color_dimension)
        curvature[first_slice, second_slice] = adjoint_matrix
        curvature[second_slice, first_slice] = -adjoint_matrix

    np.testing.assert_allclose(curvature, curvature.T, atol=2e-13)
    curvature_eigenvalue, curvature_eigenvector = np.linalg.eigh(curvature)
    assert curvature_eigenvalue[0] < -1e-6
    spectral_norm = float(max(abs(curvature_eigenvalue)))
    negative_norm = float(max(0, -curvature_eigenvalue[0]))
    perron = float(np.linalg.eigvalsh(adjacency)[-1])
    amplitude = max(float(np.linalg.norm(matrix, 2)) for matrix in internal)
    assert spectral_norm <= 2 * perron + 1e-11
    assert perron <= 14 * amplitude**2 + 1e-11
    total_internal = float(sum(internal_energy))
    assert total_internal <= 56 * size**2 * amplitude**4 + 1e-10
    trace_square = float(np.trace(curvature @ curvature))
    trace_formula = float(8 * np.dot(1 - np.asarray(rank) / size, internal_energy))
    np.testing.assert_allclose(trace_square, trace_formula, rtol=3e-12, atol=1e-11)
    assert trace_square <= 8 * total_internal + 1e-10

    maximum_expansion_error = 0.0
    for coordinates in (
        rng.normal(size=(8, color_dimension)),
        0.03 * curvature_eigenvector[:, 0].reshape(8, color_dimension),
    ):
        cross = np.einsum("ia,ajk->ijk", coordinates, basis)
        s = float(np.sum(coordinates**2))
        vector = coordinates.reshape(-1)
        curvature_form = float(vector @ curvature @ vector)
        cross_term = 0.0
        full_energy = 0.0
        square_remainder = 0.0
        for first, second, color in commutator_list:
            linear = (commutator(block_matrix[first], cross[second])
                      + commutator(cross[first], block_matrix[second]))
            quadratic = commutator(cross[first], cross[second])
            cross_term += float(np.vdot(color, quadratic).real)
            full = commutator(block_matrix[first] + cross[first],
                              block_matrix[second] + cross[second])
            np.testing.assert_allclose(full, color + linear + quadratic, atol=1e-12)
            full_energy += size / 2 * norm_squared(full)
            square_remainder += size / 2 * norm_squared(linear + quadratic)
        np.testing.assert_allclose(curvature_form, 2 * cross_term, rtol=1e-11, atol=1e-10)
        expected = total_internal + size / 2 * curvature_form + square_remainder
        np.testing.assert_allclose(full_energy, expected, rtol=3e-13, atol=1e-10)
        assert full_energy >= total_internal - size * perron * s - 1e-9
        maximum_expansion_error = max(maximum_expansion_error, abs(full_energy - expected))

    sigma = 0.37
    minimum_gap = float(min(gap))
    floor = minimum_gap**2 - negative_norm / sigma
    amplitude_floor = minimum_gap**2 - 28 * amplitude**2 / sigma
    assert min(floor, amplitude_floor) > 0
    oscillator_report = []
    for mass in (0.0, 0.7):
        frequency = np.tile(np.sqrt(gap**2 + mass**2), 8)
        unperturbed_square = np.diag(frequency**2)
        # This test is not restricted to simultaneously diagonalizable matrices.
        noncommutativity = np.linalg.norm(commutator(unperturbed_square, curvature))
        assert noncommutativity > 1e-3
        weighted_trace = float(np.sum(np.diag(curvature) / frequency))
        np.testing.assert_allclose(weighted_trace, 0, atol=1e-13)
        perturbed = np.linalg.eigvalsh(unperturbed_square + curvature / sigma)
        assert min(perturbed) > 0
        shift = sigma / 2 * float(sum(np.sqrt(perturbed)) - sum(frequency))
        cancelled_ground = sigma / 2 * float(sum(frequency - np.tile(gap, 8)))
        constant_floor_bound = trace_square / (16 * sigma * floor**1.5)
        sharp_bound = trace_square / (4 * sigma * minimum_gap
                                     * (minimum_gap + math.sqrt(floor))**2)
        amplitude_bound = (112 * size**2 * amplitude**4
                           / (sigma * minimum_gap
                              * (minimum_gap + math.sqrt(amplitude_floor))**2))
        assert shift <= 1e-9
        assert shift >= -sharp_bound - 1e-9
        assert sharp_bound <= constant_floor_bound + 1e-12
        assert sharp_bound <= amplitude_bound + 1e-12
        assert shift + cancelled_ground >= -sharp_bound - 1e-9
        oscillator_report.append({"mass": mass, "ground_shift": shift,
                                  "sharp_lower_bound": -sharp_bound,
                                  "constant_floor_lower_bound": -constant_floor_bound})
    return {"rank": rank, "real_curvature_dimension": len(curvature),
            "quartic_expansion_error": maximum_expansion_error,
            "color_trace_relative_error": abs(trace_square - trace_formula) / trace_formula,
            "oscillator": oscillator_report}


def internal_amplitude(longitudinal, transverse, rank):
    _, frame = np.linalg.eigh(longitudinal)
    region, _, _ = block_structure(rank)
    maximum = 0.0
    for count, block in zip(rank, region):
        subspace = frame[:, block]
        for matrix in transverse:
            compressed = subspace.conj().T @ matrix @ subspace
            compressed -= np.trace(compressed) / count * np.eye(count)
            maximum = max(maximum, float(max(abs(np.linalg.eigvalsh(compressed)))))
    return maximum


def amplitude_gradient_case():
    rng = np.random.default_rng(9173)
    rank = [1, 2, 3]
    size = sum(rank)
    region, label, mask = block_structure(rank)
    eigenvalue = 12 * label + 0.17 * np.arange(size)
    eigenvalue -= np.mean(eigenvalue)
    longitudinal = np.diag(eigenvalue).astype(complex)
    transverse = np.zeros((8, size, size), dtype=complex)
    for index in range(8):
        transverse[index] = 0.3 * random_hermitian(rng, size)
        center = rng.normal(scale=50, size=len(rank))
        center -= np.dot(center, rank) / size
        transverse[index] += np.diag(np.repeat(center, rank))
        transverse[index] -= np.trace(transverse[index]) / size * np.eye(size)
    active_index, active_block = 0, 2
    transverse[active_index, region[active_block], region[active_block]] += np.diag([-2., -3., 5.])
    active = transverse[active_index, region[active_block], region[active_block]].copy()
    active -= np.trace(active) / rank[active_block] * np.eye(rank[active_block])
    active_eigenvalue, active_eigenvector = np.linalg.eigh(active)
    active_position = int(np.argmax(abs(active_eigenvalue)))
    sign = float(np.sign(active_eigenvalue[active_position]))
    vector = active_eigenvector[:, active_position]
    base_amplitude = internal_amplitude(longitudinal, transverse, rank)
    np.testing.assert_allclose(base_amplitude, abs(active_eigenvalue[active_position]), atol=1e-12)
    cross = np.where(~mask[None, :, :], transverse, 0)
    s = float(sum(norm_squared(matrix) for matrix in cross))
    minimum_gap = min(abs(eigenvalue[i] - eigenvalue[j])
                      for i in range(size) for j in range(size) if label[i] != label[j])
    basis = hermitian_basis(size)
    step = 2e-5
    numeric, analytic = [], []
    for direction in basis:
        derivative = (internal_amplitude(longitudinal + step * direction, transverse, rank)
                      - internal_amplitude(longitudinal - step * direction, transverse, rank)) / (2 * step)
        generator = np.zeros((size, size), dtype=complex)
        for row in range(size):
            for column in range(size):
                if label[row] != label[column]:
                    generator[row, column] = direction[row, column] / (eigenvalue[column] - eigenvalue[row])
        transported = commutator(cross[active_index], generator)
        restricted = transported[region[active_block], region[active_block]].copy()
        restricted -= np.trace(restricted) / rank[active_block] * np.eye(rank[active_block])
        numeric.append(derivative)
        analytic.append(sign * float(np.vdot(vector, restricted @ vector).real))
    for transverse_index in range(8):
        for direction in basis:
            plus, minus = transverse.copy(), transverse.copy()
            plus[transverse_index] += step * direction
            minus[transverse_index] -= step * direction
            numeric.append((internal_amplitude(longitudinal, plus, rank)
                            - internal_amplitude(longitudinal, minus, rank)) / (2 * step))
            restricted = direction[region[active_block], region[active_block]].copy()
            restricted -= np.trace(restricted) / rank[active_block] * np.eye(rank[active_block])
            analytic.append(sign * float(np.vdot(vector, restricted @ vector).real)
                            if transverse_index == active_index else 0.0)
    np.testing.assert_allclose(numeric, analytic, rtol=2e-5, atol=2e-7)
    gradient_squared = float(np.dot(numeric, numeric))
    bound = 1 + 4 * s / minimum_gap**2
    assert gradient_squared <= bound + 1e-7
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    unitary, _ = np.linalg.qr(raw)
    conjugated = internal_amplitude(unitary @ longitudinal @ unitary.conj().T,
                                    np.asarray([unitary @ x @ unitary.conj().T for x in transverse]), rank)
    np.testing.assert_allclose(conjugated, base_amplitude, rtol=1e-12, atol=1e-12)
    return {"rank": rank, "finite_difference_direction_count": len(numeric),
            "maximum_gradient_error": float(max(abs(np.asarray(numeric) - analytic))),
            "gradient_squared": gradient_squared, "gradient_upper_bound": bound,
            "relative_center_scale": 50}


if __name__ == "__main__":
    report = {"curvature": [curvature_case(rank, seed) for rank, seed in (
        ([1, 2, 3], 214), ([2, 2, 2], 917), ([1, 1, 2, 2], 1432))],
        "internal_amplitude": amplitude_gradient_case()}
    print(json.dumps(report, indent=2))
