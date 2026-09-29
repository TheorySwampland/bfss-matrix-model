# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Check the finite-block covariance and integer entropy-bound algebra.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/check-block-entropy.py

The quartic check contracts actual normalized Hermitian matrix commutators,
including pairs of generators on distinct block interfaces. It compares those
contractions with the formulas in multi-block-entropy.md. These finite checks
verify coefficients and triangle terms; they do not replace the analytic proof.
"""

from fractions import Fraction
from itertools import combinations
import json
import math

import numpy as np


def traceless_hermitian_basis(size):
    basis = []
    for row, column in combinations(range(size), 2):
        symmetric = np.zeros((size, size), dtype=complex)
        symmetric[row, column] = symmetric[column, row] = 1 / math.sqrt(2)
        antisymmetric = np.zeros_like(symmetric)
        antisymmetric[row, column] = -1j / math.sqrt(2)
        antisymmetric[column, row] = 1j / math.sqrt(2)
        basis.extend((symmetric, antisymmetric))
    for index in range(1, size):
        diagonal = np.zeros(size)
        diagonal[:index] = 1
        diagonal[index] = -index
        basis.append(np.diag(diagonal / math.sqrt(index * (index + 1))))
    return basis


def block_basis(rank, frequency, gap):
    size = sum(rank)
    offset = np.concatenate(([0], np.cumsum(rank)))
    mode = []
    for block, count in enumerate(rank):
        region = slice(offset[block], offset[block + 1])
        for local in traceless_hermitian_basis(count):
            matrix = np.zeros((size, size), dtype=complex)
            matrix[region, region] = local
            mode.append((matrix, 1 / (2 * size * frequency[block]), "internal", block))

    # Gram--Schmidt uses the actual Hilbert--Schmidt metric. Each initial
    # candidate has global trace zero and is scalar on every block.
    center = []
    for block in range(len(rank) - 1):
        diagonal = np.zeros(size)
        diagonal[offset[block]:offset[block + 1]] = 1 / rank[block]
        diagonal[offset[-2]:offset[-1]] = -1 / rank[-1]
        matrix = np.diag(diagonal).astype(complex)
        for previous in center:
            matrix -= np.vdot(previous, matrix) * previous
        matrix /= np.linalg.norm(matrix)
        center.append(matrix)
        mode.append((matrix, 1 / (2 * size), "center", None))

    for left, right in combinations(range(len(rank)), 2):
        for row in range(offset[left], offset[left + 1]):
            for column in range(offset[right], offset[right + 1]):
                symmetric = np.zeros((size, size), dtype=complex)
                symmetric[row, column] = symmetric[column, row] = 1 / math.sqrt(2)
                antisymmetric = np.zeros_like(symmetric)
                antisymmetric[row, column] = -1j / math.sqrt(2)
                antisymmetric[column, row] = 1j / math.sqrt(2)
                variance = 1 / (2 * size * gap[left, right])
                for matrix in (symmetric, antisymmetric):
                    mode.append((matrix, variance, "cross", (left, right)))

    assert len(mode) == size**2 - 1
    matrix = np.array([item[0] for item in mode])
    flat = matrix.reshape(len(mode), -1)
    np.testing.assert_allclose(flat.conj() @ flat.T, np.eye(len(mode)), atol=1e-12)
    np.testing.assert_allclose(matrix, matrix.conj().transpose(0, 2, 1), atol=1e-12)
    np.testing.assert_allclose(np.trace(matrix, axis1=1, axis2=2), 0, atol=1e-12)

    center_shift = np.array([[item[offset[i], offset[i]].real for i in range(len(rank))]
                             for item in center])
    covariance = center_shift.T @ center_shift / (2 * size)
    expected_covariance = (np.diag(1 / np.array(rank)) - np.ones((len(rank), len(rank)))
                           / size) / (2 * size)
    np.testing.assert_allclose(covariance, expected_covariance, atol=1e-12)
    np.testing.assert_allclose(np.array(rank) @ covariance, 0, atol=1e-12)
    return mode, covariance, expected_covariance


def check_quartic(rank, frequency, center, separation):
    rank = np.array(rank, dtype=int)
    frequency = np.array(frequency, dtype=float)
    size = int(sum(rank))
    gap = separation * np.abs(np.subtract.outer(center, center))
    mode, covariance, expected_covariance = block_basis(rank, frequency, gap)
    direct = dict.fromkeys(("internal", "internal_mixed", "center_mixed",
                           "cross_pair", "cross_triangle", "zero"), 0.0)
    casimir = np.zeros(len(mode))
    crossed_trace = 0.0
    cross_second_moment = np.zeros((size, size), dtype=complex)
    for matrix, variance, kind, _ in mode:
        if kind == "cross":
            cross_second_moment += variance * matrix @ matrix
    for first, (left, left_variance, left_kind, left_label) in enumerate(mode):
        for right, right_variance, right_kind, right_label in mode:
            commutator = left @ right - right @ left
            norm_squared = float(np.vdot(commutator, commutator).real)
            casimir[first] += norm_squared
            contribution = left_variance * right_variance * norm_squared
            if left_kind == right_kind == "cross":
                distinct_block_count = len(set(left_label + right_label))
                category = {2: "cross_pair", 3: "cross_triangle", 4: "zero"}[distinct_block_count]
                crossed_trace += left_variance * right_variance * float(
                    np.trace(left @ right @ left @ right).real)
            elif "cross" in (left_kind, right_kind):
                category = "center_mixed" if "center" in (left_kind, right_kind) else "internal_mixed"
            elif left_kind == right_kind == "internal" and left_label == right_label:
                category = "internal"
            else:
                category = "zero"
            direct[category] += contribution
    np.testing.assert_allclose(casimir, 2 * size, atol=1e-11)

    variance = 1 / (2 * size * frequency)
    center_variance = 1 / (2 * size)
    cross_variance = np.zeros_like(gap)
    edge = list(combinations(range(len(rank)), 2))
    for left, right in edge:
        cross_variance[left, right] = cross_variance[right, left] = 1 / (2 * size * gap[left, right])
    formula = {
        "internal": float(sum(2 * rank * (rank**2 - 1) * variance**2)),
        "internal_mixed": float(4 * sum(cross_variance[i, j] * (
            variance[i] * rank[j] * (rank[i]**2 - 1)
            + variance[j] * rank[i] * (rank[j]**2 - 1)) for i, j in edge)),
        "center_mixed": float(4 * center_variance * sum(
            cross_variance[i, j] * (rank[i] + rank[j]) for i, j in edge)),
        "cross_pair": float(2 * sum(rank[i] * rank[j] * (rank[i] + rank[j])
            * cross_variance[i, j]**2 for i, j in edge)),
        "cross_triangle": float(4 * sum(rank[i] * rank[j] * rank[k] * (
            cross_variance[i, j] * cross_variance[i, k]
            + cross_variance[i, j] * cross_variance[j, k]
            + cross_variance[i, k] * cross_variance[j, k])
            for i, j, k in combinations(range(len(rank)), 3))),
        "zero": 0.0,
    }
    for category in direct:
        np.testing.assert_allclose(direct[category], formula[category], rtol=1e-12, atol=1e-12)
    assert direct["cross_triangle"] > 0

    row_variance = cross_variance @ rank
    expected_second_moment = np.diag(np.repeat(row_variance, rank))
    np.testing.assert_allclose(cross_second_moment, expected_second_moment, atol=1e-12)
    np.testing.assert_allclose(crossed_trace, 0, atol=1e-12)
    pure_square_formula = float(2 * sum(rank * row_variance**2))
    np.testing.assert_allclose(direct["cross_pair"] + direct["cross_triangle"],
                               pure_square_formula, rtol=1e-12, atol=1e-12)

    # N/4 times 8*7 ordered pairs gives the coefficient 14N.
    excess_direct = 14 * size * (sum(direct.values()) - direct["internal"])
    excess_formula = float(14 / size * sum((
        rank[j] * (rank[i]**2 - 1) / frequency[i]
        + rank[i] * (rank[j]**2 - 1) / frequency[j] + rank[i] + rank[j]
        ) / gap[i, j] for i, j in edge)
        + 7 / size * sum(rank[i] * sum(rank[j] / gap[i, j]
            for j in range(len(rank)) if j != i)**2 for i in range(len(rank))))
    np.testing.assert_allclose(excess_direct, excess_formula, rtol=1e-12, atol=1e-12)
    minimum_gap = min(gap[i, j] for i, j in edge)
    fraction = rank / size
    bound = float(14 * size**2 / minimum_gap * sum(fraction**2 * (1 - fraction) / frequency)
                  + 14 * (len(rank) - 1) / minimum_gap
                  + 7 * size**2 / minimum_gap**2 * sum(fraction * (1 - fraction)**2))
    assert 0 < excess_direct <= bound
    return {"rank": rank.tolist(), "frequency": frequency.tolist(),
            "gap": [float(gap[i, j]) for i, j in edge],
            "pair_contraction": direct, "pair_formula": formula,
            "center_covariance_max_error": float(np.max(np.abs(covariance - expected_covariance))),
            "crossed_trace": crossed_trace, "eight_direction_excess": excess_direct,
            "eight_direction_formula": excess_formula, "uniform_bound": bound,
            "check": "passed"}


def check_integer_bound():
    # Exact rational boundary cases: u=27/(4q^4) makes the real-valued
    # threshold K=q^3. Adding one is essential for the strict count bound.
    for root in (1, 2, 4, 10, 50):
        threshold = root**3
        energy = Fraction(27, 4 * root**4)
        block_count = threshold + 1
        assert energy**3 > Fraction(27, 4)**3 / block_count**4
        assert Fraction(7, 4 * block_count) == Fraction(7, 4 * (1 + threshold))
    for beta in (Fraction(1, 10), Fraction(1), Fraction(5), Fraction(10), Fraction(100)):
        real_count = (36 * beta / 7)**3
        block_count = max(1, math.ceil(real_count))
        assert (27 * beta / 4)**3 <= Fraction(21, 16)**3 * block_count
        assert Fraction(7, 16 * block_count) >= Fraction(7, 16) / (1 + real_count)
        pressure = 7 / (4 * block_count) - float(27 * beta / 4) / block_count**(4 / 3)
        advertised = float(Fraction(7, 16) / (1 + real_count))
        assert pressure >= advertised * (1 - 1e-12)
    assert Fraction(7, 16) * Fraction(7, 36)**3 == Fraction(2401, 746496)
    return {"strict_count_boundary_case": 5, "pressure_case": 5,
            "pressure_asymptotic_coefficient": "2401/746496", "check": "passed"}


def main():
    result = {
        "matrix_check": [
            check_quartic([2, 2, 2], [0.8, 1.3, 2.1], [0.0, 1.7, 4.3], 2.0),
            check_quartic([1, 2, 3], [0.7, 1.6, 2.4], [0.0, 1.1, 2.9], 3.0),
        ],
        "integer_bound": check_integer_bound(),
        "check": "passed",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
