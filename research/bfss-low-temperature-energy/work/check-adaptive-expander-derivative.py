# /// script
# dependencies = ["numpy"]
# ///
"""Check the exact finite block formula in adaptive-expander-derivative-obstruction.md."""

import numpy as np


def haar_unitary(size, rng):
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    unitary, triangular = np.linalg.qr(raw)
    phase = np.diag(triangular)
    return unitary * (phase / np.abs(phase))


def positive_power(matrix, power):
    value, vector = np.linalg.eigh(matrix)
    assert value[0] > 0
    return (vector * value**power) @ vector.conj().T


def exact_mean(amplitude, square_sum):
    radius = amplitude
    d = square_sum
    s = np.sqrt(d + 2)
    f = (5 * radius**2 + 4) / 2
    high = np.array(
        [
            [f, -1.5 * radius**2 * np.sqrt(d) / s],
            [-1.5 * radius**2 * np.sqrt(d) / s, (d * f + 6) / s**2],
        ]
    )
    fourth = positive_power(high, 0.25)
    low = 3**0.25
    vector = -(
        fourth / low + low * np.linalg.inv(fourth) - 2 * np.eye(2)
    )[:, 1] / (2 * np.sqrt(d) * s)
    t = np.sqrt(radius**2 + d)
    g = radius**2 + d + 1
    x = ((4 * radius**2 + 3 * d + 2) / g) ** 0.25
    y = (radius**2 + 2) ** 0.25
    entry = t * (radius**2 - 1) / (np.sqrt(2) * g**1.5)
    skew = entry * (x - y) / (2 * x * y * (x + y) * (x**2 + y**2))
    remainder = 2 * t * skew / g
    return (2 * np.sqrt(2) * vector[0] / s + remainder) / 8


def check_case(n, q, amplitude, epsilon, seed):
    rng = np.random.default_rng(seed)
    corner = np.zeros((9, n, n), complex)
    appended = np.tile([1.0, -1.0], (n - 4) // 2)
    corner[0] = np.diag(np.r_[amplitude, 0.0, -2 * amplitude, amplitude, appended])
    corner[1, 0, 1] = corner[1, 1, 0] = 1
    corner[2, 1, 2] = corner[2, 2, 1] = 1
    spectator = np.zeros((9, q, q), complex)
    for pair in range(2):
        unitary = haar_unitary(q, rng)
        spectator[3 + 2 * pair] = epsilon * (unitary + unitary.conj().T) / 2
        spectator[4 + 2 * pair] = epsilon * (unitary - unitary.conj().T) / (2j)
    square_sum = 2 * epsilon**2
    np.testing.assert_allclose(
        sum(matrix @ matrix for matrix in spectator),
        square_sum * np.eye(q),
        atol=2e-13,
    )
    orbit = np.stack(
        [
            np.kron(corner[index], np.eye(q))
            - np.kron(np.eye(n), spectator[index].T)
            for index in range(9)
        ]
    ).reshape(9 * n * q, n * q)
    gram = orbit.conj().T @ orbit
    corner_square = sum(matrix @ matrix for matrix in corner)
    np.testing.assert_allclose(
        gram, np.kron(corner_square + square_sum * np.eye(n), np.eye(q)), atol=2e-11
    )
    normalized_orbit = orbit[: 8 * n * q] @ positive_power(gram, -0.5)
    frame = np.vstack(
        (
            np.eye(8 * n * q) - normalized_orbit @ normalized_orbit.conj().T,
            -1j * normalized_orbit.conj().T,
        )
    )
    np.testing.assert_allclose(frame.conj().T @ frame, np.eye(8 * n * q), atol=2e-11)
    np.testing.assert_allclose(orbit.conj().T @ frame, 0, atol=2e-11)
    ambient = np.kron(np.eye(9), np.kron(np.eye(n) + corner_square, np.eye(q)))
    compressed = frame.conj().T @ ambient @ frame
    direction = np.diag(np.r_[1.0, -1.0, np.zeros(n - 2)]) / np.sqrt(2)
    orbit_derivative = np.zeros((9, n * q, n * q), complex)
    orbit_derivative[8] = np.kron(direction, np.eye(q))
    orbit_derivative = orbit_derivative.reshape(9 * n * q, n * q)
    frame_derivative = -orbit @ np.linalg.solve(
        gram, orbit_derivative.conj().T @ frame
    )
    derivative = (
        frame_derivative.conj().T @ ambient @ frame
        + frame.conj().T @ ambient @ frame_derivative
    )
    eigenvalue, eigenvector = np.linalg.eigh(compressed)
    fourth = eigenvalue**0.25
    divided_difference = 1 / (
        (fourth[:, None] + fourth[None, :])
        * (fourth[:, None] ** 2 + fourth[None, :] ** 2)
    )
    logarithmic = (
        eigenvector
        @ (
            divided_difference
            * (eigenvector.conj().T @ derivative @ eigenvector)
            / fourth[None, :]
        )
        @ eigenvector.conj().T
    )
    hermitian_skew = (logarithmic - logarithmic.conj().T) / (2j)
    mean = np.einsum(
        "iaqibq->ab", hermitian_skew.reshape(8, n, q, 8, n, q)
    ) / (8 * q)
    measured = (mean[0, 0] - mean[2, 2]).real
    expected = exact_mean(amplitude, square_sum)
    np.testing.assert_allclose(measured, expected, rtol=2e-9, atol=2e-11)

    commutator_laplacian = np.zeros((q * q, q * q), complex)
    for matrix in spectator:
        action = np.kron(matrix, np.eye(q)) - np.kron(np.eye(q), matrix.T)
        commutator_laplacian += action @ action
    gap = np.linalg.eigvalsh(commutator_laplacian)[1]
    assert gap > 1e-8 * epsilon**2
    return abs(measured - expected), gap


def main():
    max_error = 0.0
    min_scaled_gap = np.inf
    count = 0
    for q in (2, 3):
        for epsilon in (0.3, 1.0):
            for amplitude in (2.0, 7.0, 31.0):
                error, gap = check_case(6, q, amplitude, epsilon, 8417 + q)
                max_error = max(max_error, error)
                min_scaled_gap = min(min_scaled_gap, gap / epsilon**2)
                count += 1
    print(
        f"{count} noncommuting spectator cases passed; "
        f"maximum exact-formula error {max_error:.3e}; "
        f"minimum sampled adjoint gap / epsilon^2 {min_scaled_gap:.6f}."
    )


if __name__ == "__main__":
    main()
