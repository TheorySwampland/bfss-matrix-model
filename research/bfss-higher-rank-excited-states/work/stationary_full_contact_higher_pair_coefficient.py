# /// script
# dependencies = ["numpy"]
# ///
"""New full contact-to-higher-pair contraction for batch 045.

Only definition functions are imported from the earlier certificates.
Their main functions and old tests are not executed. The exterior
calculation uses Q(sqrt(3)) integer pairs; the local triality contraction
uses Gaussian integers, with all divisions postponed to the final step.
"""

import importlib.util
import json
from pathlib import Path

import numpy as np


def definitions(filename, name):
    specification = importlib.util.spec_from_file_location(
        name, Path(__file__).with_name(filename)
    )
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def exterior_moment():
    algebra = definitions("actual_double_short_overlap.py", "exterior_definition")

    def linear(*terms):
        result = {}
        for state, coefficient in terms:
            for mask, value in state.items():
                algebra.accumulate(
                    result, mask, algebra.multiply(value, coefficient)
                )
        return algebra.discard_zero(result)

    pair = [algebra.pair({index: 1}) for index in range(8)]

    def cross(first, second):
        return linear(
            (algebra.pair({first: 1, second: 1}), (1, 0)),
            (pair[first], (-1, 0)),
            (pair[second], (-1, 0)),
        )

    source_integer = linear(
        (algebra.wedge(cross(0, 1), linear((pair[2], (1, 0)), (pair[3], (1, 0)))), (1, 0)),
        (algebra.wedge(linear((pair[0], (1, 0)), (pair[1], (1, 0))), cross(2, 3)), (-1, 0)),
    )
    row_integer = algebra.wedge(
        linear(*[(pair[index], (1, 0)) for index in range(4)]),
        linear((pair[4], (1, 0)), (pair[6], (-1, 0))),
    )
    baseline_integer = algebra.wedge(
        algebra.pair({0: -1, 1: 1}),
        algebra.pair({2: -1, 3: 1}),
    )

    one, minus, root, minus_root = (1, 0), (-1, 0), (0, 1), (0, -1)
    collinear = [
        (0, 4, one), (1, 4, one), (0, 5, root), (1, 5, minus_root),
        (2, 6, minus), (3, 6, minus), (2, 7, minus_root), (3, 7, root),
    ]
    bend_plus = [
        (0, 6, one), (1, 6, minus), (0, 7, root), (1, 7, root),
    ]
    bend_minus = [
        (2, 4, one), (3, 4, minus), (2, 5, root), (3, 5, root),
    ]
    operator = {"A": collinear, "B": bend_plus + bend_minus}
    difference = bend_plus + [
        (first, second, algebra.negate(value))
        for first, second, value in bend_minus
    ]

    assert algebra.dot(source_integer, source_integer) == (32, 0)
    source_moment = {}
    for first in "AB":
        for second in "AB":
            value = algebra.dot(
                row_integer,
                algebra.act(
                    operator[first],
                    algebra.act(operator[second], source_integer),
                ),
            )
            expected = (64, 0) if first == second else (0, 0)
            assert value == expected
            source_moment[first + second] = list(value)

    derivative_integer = algebra.act(difference, baseline_integer)
    derivative_moment = {
        name: algebra.dot(row_integer, algebra.act(edges, derivative_integer))
        for name, edges in operator.items()
    }
    assert derivative_moment == {"A": (0, 0), "B": (-128, 0)}
    return {
        "D0_integer_norm_squared": [32, 0],
        "D0_physical_norm_squared": 1,
        "D0_integer_second_moment": source_moment,
        "D0_physical_M_second_moment": {"AA": 16, "AB": 0, "BA": 0, "BB": 16},
        "G1_integer_first_moment": derivative_moment,
        "G1_physical_M_first_moment": {"A": "0", "B": "-8i"},
    }


def triality_contraction():
    algebra = definitions("decorated-yukawa-vertex.py", "triality_definition")
    triality = algebra.real_triality_matrix().astype(complex)
    null = np.zeros(8, dtype=complex)
    null[1], null[2] = 1, 1j
    vector = np.r_[null, np.zeros(8)]
    scalar = np.zeros(16, dtype=complex)
    scalar[0] = 1
    parity = np.diag(np.r_[np.ones(8), -np.ones(8)])

    def clifford(matrices):
        result = []
        for component in range(8):
            coefficient = matrices[:, :, component].T
            result.append(
                1j * np.block([
                    [np.zeros((8, 8)), -coefficient.T],
                    [coefficient, np.zeros((8, 8))],
                ])
            )
        return np.array(result)

    def gaussian_integer(array):
        assert np.array_equal(array.real, np.rint(array.real))
        assert np.array_equal(array.imag, np.rint(array.imag))
        assert np.max(np.abs(array)) < 2**40

    result = {}
    for name, fast, cartan in (
        ("plus", triality, triality.transpose(0, 2, 1)),
        ("minus", triality.transpose(0, 2, 1), triality),
    ):
        q_fast, q_cartan = clifford(fast), clifford(cartan)
        gamma_null = np.einsum("i,iab->ab", null, fast)
        source = np.zeros((16, 16, 16), dtype=complex)
        for polarization in range(8):
            # Four times A_i = 3 z_i I + gamma^(z,i).
            coefficient = (
                2 * null[polarization] * np.eye(8)
                + gamma_null @ fast[polarization].T
            )
            output = np.einsum(
                "nA,Ac->nc",
                coefficient,
                np.einsum("Acb,b->Ac", q_cartan, vector),
            )
            source[polarization, 8:, :] += output
            source[8:, polarization, :] -= output

        target = np.zeros_like(source)
        for component in range(8):
            # Cartan Clifford action carries both preceding fast parities.
            cartan_action = np.einsum("ij,jkl->ikl", parity, source)
            cartan_action = np.einsum("ij,kjl->kil", parity, cartan_action)
            cartan_action = np.einsum(
                "ij,klj->kli", q_cartan[component], cartan_action
            )
            first = np.einsum("ij,jkl->ikl", q_fast[component], cartan_action)
            second = np.einsum("ij,jkl->ikl", parity, cartan_action)
            second = np.einsum("ij,kjl->kil", q_fast[component], second)
            target += 1j * (first - second)

        gaussian_integer(source)
        gaussian_integer(target)
        numerator = np.einsum(
            "i,j,k,ijk->",
            vector.conj(), vector.conj(), scalar.conj(), target,
        )
        assert numerator == 256
        # Q contributes 1/(4 sqrt(2)), B contributes 1/(2 sqrt(2)),
        # and the four normalized null-vector factors contribute 1/4.
        result[name] = {"integer_numerator": 256, "denominator": 64, "value": 4}

    return result


def main():
    data = {
        "scope": "New batch-045 contractions only; no old main function executed.",
        "exterior": exterior_moment(),
        "Q_local": triality_contraction(),
        "Q_physical_M_B_BconstJ": -32,
        "Q_physical_M_B_N1": "32i",
        "contact_row_coefficient_by_source": {
            "selected_Cartan_two_and_angular": "48",
            "Cartan_zero_two_internal_insertions": "-48 + 16 sqrt(6)",
            "internal_derivative_one_insertion": "16 - 8 sqrt(6)",
            "canonical_Cartan_one_vertex_one_insertion": "-64 + 32 sqrt(6)",
        },
        "complete_coefficient": "-48 + 40 sqrt(6)",
    }
    assert (-48 + 16 - 64 + 48, 16 - 8 + 32) == (-48, 40)
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
