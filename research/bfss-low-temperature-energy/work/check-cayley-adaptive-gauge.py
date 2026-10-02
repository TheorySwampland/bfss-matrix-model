# /// script
# dependencies = ["numpy"]
# ///
"""Check the full matrix Cayley coefficient, not a Fock or tube derivative."""

import numpy as np


def haar_unitary(size, rng):
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    unitary, triangular = np.linalg.qr(raw)
    phase = np.diag(triangular)
    return unitary * (phase / np.abs(phase))


def positive_power(matrix, exponent):
    value, vector = np.linalg.eigh(matrix)
    assert value[0] > 0
    return (vector * value**exponent) @ vector.conj().T


def flavor_mean(matrix, n, q):
    return np.einsum("iaqibq->ab", matrix.reshape(8, n, q, 8, n, q)) / (8 * q)


def exact_remainder(amplitude, square_sum, target, corner_scale):
    radius = amplitude
    d = square_sum
    sigma = corner_scale
    t = np.sqrt(radius**2 + d)
    gram = radius**2 + d + sigma**2
    low = 1 + 2 * sigma**2
    high = radius**2 + sigma**2 + 1
    x = ((sigma**2 * high + t**2 * low) / gram) ** 0.25
    y = high**0.25
    entry = sigma * t * (radius**2 - sigma**2) / (
        np.sqrt(2) * gram**1.5
    )
    old_skew = entry * (x - y) / (
        2 * x * y * (x + y) * (x**2 + y**2)
    )
    old_remainder = 2 * sigma * t * old_skew / gram
    eta_x = (x**2 - target**2) / (x**2 + target**2)
    eta_y = (y**2 - target**2) / (y**2 + target**2)
    return old_remainder * eta_x * eta_y


def exact_main_mean(n, amplitude, square_sum, target, corner_scale):
    radius = amplitude
    d = square_sum
    sigma = corner_scale
    low = 1 + 2 * sigma**2
    low_fourth = low**0.25
    f = (5 * radius**2 + 2 * sigma**2 + 2) / 2
    eta_low = (low_fourth**2 - target**2) / (
        low_fourth**2 + target**2
    )
    result = np.zeros((n, n), complex)
    if not d:
        x = f**0.25
        derivative_entry = 3 * radius**2 / (4 * sigma)
        old_skew = derivative_entry * (x - low_fourth) / (
            2
            * x
            * low_fourth
            * (x + low_fourth)
            * (x**2 + low_fourth**2)
        )
        eta_x = (x**2 - target**2) / (x**2 + target**2)
        skew = old_skew * eta_x * eta_low
        result[0, 0] = skew / 8
        result[2, 2] = -skew / 8
        return result
    s = np.sqrt(d + 2 * sigma**2)
    high = np.array(
        [
            [f, -1.5 * radius**2 * np.sqrt(d) / s],
            [
                -1.5 * radius**2 * np.sqrt(d) / s,
                (d * f + 2 * sigma**2 * low) / s**2,
            ],
        ]
    )
    fourth = positive_power(high, 0.25)
    square = fourth @ fourth
    eta_high = np.linalg.solve(
        square + target**2 * np.eye(2),
        square - target**2 * np.eye(2),
    )
    kernel = (
        fourth / low_fourth
        + low_fourth * np.linalg.inv(fourth)
        - 2 * np.eye(2)
    )
    skew = -sigma * eta_low * (kernel @ eta_high)[:, 1] / (
        2 * np.sqrt(d) * s
    )
    a_weight = np.sqrt(2) * sigma / s
    b_weight = np.sqrt(d) / s
    result[0, 0] = a_weight * (skew[0] + b_weight * skew[1]) / 8
    result[1, 1] = -2 * a_weight * b_weight * skew[1] / 8
    result[2, 2] = a_weight * (-skew[0] + b_weight * skew[1]) / 8
    return result


def check_case(n, q, amplitude, epsilon, corner_scale, seed):
    rng = np.random.default_rng(seed)
    corner = np.zeros((9, n, n), complex)
    appended = np.tile([1.0, -1.0], (n - 4) // 2)
    corner[0] = np.diag(
        np.r_[amplitude, 0.0, -2 * amplitude, amplitude, appended]
    )
    corner[1, 0, 1] = corner[1, 1, 0] = corner_scale
    corner[2, 1, 2] = corner[2, 2, 1] = corner_scale
    spectator = np.zeros((9, q, q), complex)
    for pair in range(2):
        unitary = haar_unitary(q, rng)
        spectator[3 + 2 * pair] = epsilon * (
            unitary + unitary.conj().T
        ) / 2
        spectator[4 + 2 * pair] = epsilon * (
            unitary - unitary.conj().T
        ) / (2j)
    d = 2 * epsilon**2
    np.testing.assert_allclose(
        sum(matrix @ matrix for matrix in spectator), d * np.eye(q), atol=2e-13
    )

    orbit_parts = []
    total_rank = n + q
    for index in range(9):
        raw = np.kron(corner[index], np.eye(q)) - np.kron(
            np.eye(n), spectator[index].T
        )
        scalar = np.trace(spectator[index]) / q
        physical_corner = corner[index] - q * scalar * np.eye(n) / total_rank
        physical_spectator = (
            spectator[index] - q * scalar * np.eye(q) / total_rank
        )
        np.testing.assert_allclose(
            np.trace(physical_corner) + np.trace(physical_spectator), 0, atol=2e-13
        )
        np.testing.assert_allclose(
            np.kron(physical_corner, np.eye(q))
            - np.kron(np.eye(n), physical_spectator.T),
            raw,
            atol=2e-13,
        )
        orbit_parts.append(raw)
    orbit = np.stack(orbit_parts).reshape(9 * n * q, n * q)
    gram = orbit.conj().T @ orbit
    corner_square = sum(matrix @ matrix for matrix in corner)
    np.testing.assert_allclose(
        gram, np.kron(corner_square + d * np.eye(n), np.eye(q)), atol=2e-11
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
    covariant_frame_derivative = -orbit @ np.linalg.solve(
        gram, orbit_derivative.conj().T @ frame
    )
    derivative = (
        covariant_frame_derivative.conj().T @ ambient @ frame
        + frame.conj().T @ ambient @ covariant_frame_derivative
    )

    eigenvalue, eigenvector = np.linalg.eigh(compressed)
    assert eigenvalue[0] > 0
    fourth = eigenvalue**0.25
    divided_fourth = 1 / (
        (fourth[:, None] + fourth[None, :])
        * (fourth[:, None] ** 2 + fourth[None, :] ** 2)
    )
    spectral_derivative = eigenvector.conj().T @ derivative @ eigenvector
    positive_logarithmic = (
        eigenvector
        @ (divided_fourth * spectral_derivative / fourth[None, :])
        @ eigenvector.conj().T
    )

    target = 3**0.25
    phase = 1j * (fourth - 1j * target) / (fourth + 1j * target)
    factor_value = phase * fourth
    divided_factor = 1j * (
        1
        + 2 * target**2
        / (
            (fourth[:, None] + 1j * target)
            * (fourth[None, :] + 1j * target)
        )
    )
    cayley_logarithmic = (
        eigenvector
        @ (
            divided_factor
            * divided_fourth
            * spectral_derivative
            / factor_value[None, :]
        )
        @ eigenvector.conj().T
    )
    unitary = (eigenvector * phase) @ eigenvector.conj().T
    factor = (eigenvector * factor_value) @ eigenvector.conj().T
    positive_factor = (eigenvector * fourth) @ eigenvector.conj().T
    np.testing.assert_allclose(
        unitary.conj().T @ unitary, np.eye(8 * n * q), atol=2e-11
    )
    np.testing.assert_allclose(
        factor.conj().T @ factor, positive_factor @ positive_factor, atol=2e-10
    )
    old_symmetric = (positive_logarithmic + positive_logarithmic.conj().T) / 2
    new_symmetric = (cayley_logarithmic + cayley_logarithmic.conj().T) / 2
    np.testing.assert_allclose(
        new_symmetric, unitary @ old_symmetric @ unitary.conj().T, atol=2e-10
    )
    old_vacuum = np.linalg.norm(old_symmetric, "fro") ** 2
    new_vacuum = np.linalg.norm(new_symmetric, "fro") ** 2
    np.testing.assert_allclose(old_vacuum, new_vacuum, rtol=2e-11, atol=2e-10)

    hermitian_skew = (
        cayley_logarithmic - cayley_logarithmic.conj().T
    ) / (2j)
    measured = flavor_mean(hermitian_skew, n, q)
    expected_main = exact_main_mean(n, amplitude, d, target, corner_scale)
    expected = expected_main.copy()
    remainder = exact_remainder(amplitude, d, target, corner_scale)
    expected[0, 0] += remainder / 8
    expected[1, 1] -= remainder / 8
    np.testing.assert_allclose(measured, expected, rtol=2e-8, atol=2e-10)

    def coordinate(spatial, color):
        embedding = np.zeros((8 * n * q, q), complex)
        start = (spatial * n + color) * q
        embedding[start : start + q] = np.eye(q)
        return embedding

    a = (coordinate(1, 0) + coordinate(2, 2)) / np.sqrt(2)
    v = (coordinate(1, 0) - coordinate(2, 2)) / np.sqrt(2)
    if d:
        beta = np.zeros((8 * n * q, q), complex)
        for spatial in range(3, 7):
            beta += coordinate(spatial, 1) @ (-spectator[spatial].T)
        b = beta / np.sqrt(d)
        s = np.sqrt(d + 2 * corner_scale**2)
        u = (np.sqrt(2) * corner_scale * a + np.sqrt(d) * b) / s
        w = (np.sqrt(d) * a - np.sqrt(2) * corner_scale * b) / s
        main_frame = np.hstack((v, w, u))
    else:
        main_frame = np.hstack((v, a))
    np.testing.assert_allclose(
        main_frame.conj().T @ main_frame,
        np.eye(main_frame.shape[1]),
        atol=2e-12,
    )
    main_part = (
        main_frame
        @ (main_frame.conj().T @ hermitian_skew @ main_frame)
        @ main_frame.conj().T
    )
    main_mean = flavor_mean(main_part, n, q)
    np.testing.assert_allclose(main_mean, expected_main, rtol=2e-8, atol=2e-10)
    if corner_scale == 1:
        np.testing.assert_allclose(main_mean, 0, atol=2e-10)
    else:
        assert abs((expected_main[0, 0] - expected_main[2, 2]).real) > 1e-8

    scaled_gap = None
    if d:
        laplacian = np.zeros((q * q, q * q), complex)
        for matrix in spectator:
            action = np.kron(matrix, np.eye(q)) - np.kron(np.eye(q), matrix.T)
            laplacian += action @ action
        scaled_gap = np.linalg.eigvalsh(laplacian)[1] / epsilon**2
        assert scaled_gap > 1e-8
    return (
        np.max(np.abs(measured - expected)),
        np.max(np.abs(main_mean - expected_main)),
        abs(old_vacuum - new_vacuum),
        scaled_gap,
    )


def main():
    cases = [(1, 0.0)]
    cases += [(q, epsilon) for q in (2, 3) for epsilon in (0.3, 1.0)]
    maximum = np.zeros(3)
    minimum_gap = np.inf
    count = 0
    for corner_scale in (1.0, 2.0):
        for q, epsilon in cases:
            for amplitude in (2.0, 7.0, 31.0):
                result = check_case(
                    6, q, amplitude, epsilon, corner_scale, 12091 + q
                )
                maximum = np.maximum(maximum, result[:3])
                if result[3] is not None:
                    minimum_gap = min(minimum_gap, result[3])
                count += 1
    print(
        f"{count} full-matrix Cayley cases passed; "
        f"maximum full-mean error {maximum[0]:.3e}; "
        f"maximum main-mean error {maximum[1]:.3e}; "
        f"maximum vacuum-trace difference {maximum[2]:.3e}; "
        f"minimum sampled adjoint gap / epsilon^2 {minimum_gap:.6f}."
    )
    print(
        "The scale-1 main mean vanishes; scale-2 cases retain the "
        "predicted nonzero mean for the same fixed Cayley anchor."
    )
    print(
        "Checks concern the covariant coordinate coefficient J; "
        "the Kato connection alpha and Fock estimate are bounded analytically."
    )


if __name__ == "__main__":
    main()
