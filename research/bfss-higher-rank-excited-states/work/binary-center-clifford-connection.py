"""Finite scalar-binary neutral connection contraction, batch 093.

This checks the new order-m^-4 coefficient, including the second gauge-square
graph. It does not execute any previous coefficient script or allocate Fock space.
Run with: uv run --with numpy python <script>
"""

import itertools

import numpy as np


def real_gamma():
    identity = np.eye(2)
    flip = np.array([[0, 1], [1, 0]])
    sign = np.diag([1, -1])
    skew = np.array([[0, 1], [-1, 0]])
    local = (identity, flip, sign, skew)
    candidate = [
        np.kron(np.kron(local[a], local[b]), local[c])
        for a, b, c in itertools.product(range(4), repeat=3)
        if (a == 3) + (b == 3) + (c == 3) in (1, 3)
    ]

    def clique(chosen, available):
        if len(chosen) == 7:
            return chosen
        for position, index in enumerate(available):
            result = clique(
                chosen + [index],
                [
                    other
                    for other in available[position + 1 :]
                    if np.all(
                        candidate[index] @ candidate[other]
                        + candidate[other] @ candidate[index] == 0
                    )
                ],
            )
            if result is not None:
                return result
        return None

    chosen = clique([], list(range(len(candidate))))
    gamma = [np.kron(skew, candidate[index]) for index in chosen]
    gamma += [np.kron(flip, np.eye(8)), np.kron(sign, np.eye(8))]
    for left, right in itertools.product(range(9), repeat=2):
        assert np.array_equal(
            gamma[left] @ gamma[right] + gamma[right] @ gamma[left],
            2 * (left == right) * np.eye(16),
        )
    return gamma


def unit(row, column):
    result = np.zeros((3, 3), dtype=complex)
    result[row, column] = 1
    return result


def symmetric(row, column):
    return (unit(row, column) + unit(column, row)) / np.sqrt(2)


def antisymmetric(row, column):
    return -1j * (unit(row, column) - unit(column, row)) / np.sqrt(2)


def restricted_ad(generator, target, source):
    return np.array(
        [
            [np.trace(left @ (generator @ right - right @ generator)) for right in source]
            for left in target
        ]
    )


def close(left, right):
    error = float(np.max(np.abs(left - right)))
    assert error < 3e-12, error
    return error


neutral = [
    symmetric(0, 1),
    antisymmetric(0, 1),
    np.diag([1, -1, 0]) / np.sqrt(2),
    np.diag([1, 1, -2]) / np.sqrt(6),
]
fast = [symmetric(0, 2), antisymmetric(0, 2), symmetric(1, 2), antisymmetric(1, 2)]
q = np.sqrt(3 / 2)
j_color = restricted_ad(neutral[-1], fast, fast) / q
a_color = [restricted_ad(generator, fast, neutral) for generator in fast]
s_color = np.diag([2, 2, 2, 6])  # Accepted variance weight, checked in new products below.
gamma = real_gamma()
covariance = (np.eye(64) + np.kron(gamma[8], j_color)) / 2
gauge = [np.kron(np.eye(16), matrix) for matrix in a_color]
vertex = [[np.kron(gamma[spatial], matrix) for matrix in a_color] for spatial in range(8)]
color_return = sum(
    j_color[a, b] * a_color[a].T @ j_color @ a_color[b]
    for a, b in itertools.product(range(4), repeat=2)
)
close(color_return, s_color)

maximum_error = 0.0
for tangent in range(8):
    spin = gamma[tangent] @ gamma[8] / 2
    fast_spin = np.kron(spin, np.eye(4))
    weighted_spin = np.kron(spin, s_color)
    neutral_covariance = sum(
        -matrix.T @ covariance @ matrix for row in vertex for matrix in row
    ) / 8
    first_fast = sum(
        -matrix.T @ covariance @ fast_spin @ covariance @ matrix
        for row in vertex
        for matrix in row
    ) / 8
    first_neutral = -neutral_covariance @ fast_spin
    second_yukawa = sum(
        matrix.T @ fast_spin @ matrix for row in vertex for matrix in row
    ) / 8
    second_gauge = -sum(matrix.T @ fast_spin @ matrix for matrix in gauge) / 4
    berry_angular = first_fast + first_neutral + second_yukawa + second_gauge
    metric_return = sum(
        -j_color[a, b]
        * (
            gauge[a].T @ covariance @ vertex[tangent][b]
            + vertex[tangent][b].T @ covariance @ gauge[a]
        )
        for a, b in itertools.product(range(4), repeat=2)
    )
    for actual, expected in (
        (first_fast, np.zeros((64, 64))),
        (first_neutral, -weighted_spin / 2),
        (second_yukawa, -3 * weighted_spin / 4),
        (second_gauge, weighted_spin / 4),
        (berry_angular, -weighted_spin),
        (metric_return, 2 * weighted_spin),
        (-1j * q * berry_angular - 1j * q * metric_return / 2, np.zeros((64, 64))),
    ):
        maximum_error = max(maximum_error, close(actual, expected))

print("Scalar binary B=0; all eight transverse center directions checked.")
print("S = diag(2, 2, 2, 6); T_i = Gamma_i Gamma_e / 2.")
print("New color return sum_ab J_ab A_a^T J A_b = S.")
print("Angular connection coefficient in eta^T (T_i tensor S) eta / m^3:")
print("  first graph, fast spin:       0")
print("  first graph, neutral spin:   -1/2")
print("  second Yukawa graph:         -3/4")
print("  second gauge-square graph:   +1/4")
print("  normalized static band:      -1")
print("Center Berry Hamiltonian coefficient: +i sqrt(3/2) T_i tensor S / m^4.")
print("Metric/Yukawa Hamiltonian coefficient: -i sqrt(3/2) T_i tensor S / m^4.")
print("Complete scalar neutral-Clifford center-linear coefficient: 0.")
print(f"Maximum matrix-entry residual: {maximum_error:.3e}")
