# /// script
# dependencies = ["numpy>=2"]
# ///
"""Independent finite-matrix diagnostic for summed-cayley-local-gauge.md.

Run with: uv run research/bfss-low-temperature-energy/work/check-summed-cayley-local-gauge.py

The analytic proof covers all ranks and amplitudes. These finite checks validate
the exact frame, spectral support, derivative convention, and stated scaling.
The abstract equivariant tubular extension is checked analytically in the review.
"""

import numpy as np
from numpy.linalg import eigh, norm


def check_case(n: int, radius: float) -> tuple[float, float]:
    """Use one spectator copy; every matrix repeats identically for general q."""
    corner = np.zeros((9, n, n), dtype=complex)
    corner[0] = np.diag(
        [radius, 0, -2 * radius, radius] + [1, -1] * ((n - 4) // 2)
    )
    corner[1, 0, 1] = corner[1, 1, 0] = 1
    corner[2, 1, 2] = corner[2, 2, 1] = 1
    radial = np.zeros_like(corner)
    radial[0] = np.diag([1, 0, -2, 1] + [0] * (n - 4))

    gram = sum(matrix @ matrix for matrix in corner)
    dgram = sum(
        tangent @ matrix + matrix @ tangent
        for matrix, tangent in zip(corner, radial)
    )
    diagonal = np.diag(gram).real
    ddiagonal = np.diag(dgram).real
    orbit = np.vstack(corner[:8]) / np.sqrt(diagonal)[None, :]
    dorbit = (
        np.vstack(radial[:8]) / np.sqrt(diagonal)[None, :]
        - 0.5 * np.vstack(corner[:8]) * (ddiagonal / diagonal**1.5)[None, :]
    )
    frame = np.vstack(
        [np.eye(8 * n) - orbit @ orbit.conj().T, -1j * orbit.conj().T]
    )
    dframe = np.vstack(
        [
            -dorbit @ orbit.conj().T - orbit @ dorbit.conj().T,
            -1j * dorbit.conj().T,
        ]
    )
    precision = np.kron(np.eye(9), np.eye(n) + gram)
    dprecision = np.kron(np.eye(9), dgram)
    frequency = frame.conj().T @ precision @ frame
    dfrequency = (
        dframe.conj().T @ precision @ frame
        + frame.conj().T @ dprecision @ frame
        + frame.conj().T @ precision @ dframe
    )
    eigenvalue, eigenvector = eigh(frequency)
    root = eigenvalue**0.25
    anchor = 3**0.25
    value = 1j * root * (root - 1j * anchor) / (root + 1j * anchor)
    cayley = (eigenvector * value) @ eigenvector.conj().T
    inverse = (eigenvector / value) @ eigenvector.conj().T

    # Exact Frechet derivative of the scalar functional calculus, with its
    # continuous diagonal value on repeated eigenspaces.
    divided = np.empty((8 * n, 8 * n), dtype=complex)
    for i in range(8 * n):
        for j in range(8 * n):
            if abs(eigenvalue[i] - eigenvalue[j]) < 1e-7 * max(
                1, eigenvalue[i], eigenvalue[j]
            ):
                b = ((eigenvalue[i] + eigenvalue[j]) / 2) ** 0.25
                c = 1j * b * (b - 1j * anchor) / (b + 1j * anchor)
                divided[i, j] = (
                    c * (1 / b + 2j * anchor / (b * b + anchor * anchor))
                    / (4 * b**3)
                )
            else:
                divided[i, j] = (value[i] - value[j]) / (
                    eigenvalue[i] - eigenvalue[j]
                )
    dcayley = (
        eigenvector
        @ (divided * (eigenvector.conj().T @ dfrequency @ eigenvector))
        @ eigenvector.conj().T
    )
    connection = frame.conj().T @ dframe
    coefficient = dcayley @ inverse - cayley @ connection @ inverse
    skew = (coefficient - coefficient.conj().T) / 2

    def flavor_mean(matrix: np.ndarray) -> np.ndarray:
        return sum(
            matrix[i * n : (i + 1) * n, i * n : (i + 1) * n]
            for i in range(8)
        ) / 8

    assert norm(frame.conj().T @ frame - np.eye(8 * n)) < 1e-8
    assert norm(flavor_mean(connection)) < 1e-10
    assert norm(connection.imag) < 1e-10
    radial_scaled = norm(flavor_mean(skew)) * radius**1.5
    assert radial_scaled < 3

    expected = np.array(
        [
            2,
            3,
            radius**2 + 2,
            4 * radius**2 + 2,
            radius**2 + 1,
            (5 * radius**2 + 4) / 2,
            4 - 2 / (radius**2 + 1),
            4 - 2 / (4 * radius**2 + 1),
        ]
    )
    residual = abs(eigenvalue[:, None] - expected[None, :]).min(axis=1)
    assert (residual / np.maximum(1, eigenvalue)).max() < 1e-9
    high = eigenvalue > 4.5  # All low eigenvalues are <=4, high ones >=5.
    physical_high = np.zeros(9 * n)
    physical_high.reshape(9, n)[:, [0, 2, 3]] = 1
    low_image = frame @ eigenvector[:, ~high]
    high_image = frame @ eigenvector[:, high]
    assert norm((1 - physical_high)[:, None] * high_image) < 1e-8
    assert norm(physical_high[:, None] * low_image, 2) <= 1 / radius + 1e-8

    generator = np.random.default_rng(37)
    orbit_ratio = 0.0
    for _ in range(5):
        matrix = generator.normal(size=(n, n)) + 1j * generator.normal(size=(n, n))
        lie = matrix - matrix.conj().T
        # Remove the exact stabilizer projection.
        scalar = sum(lie[i, i] for i in range(3)) / 3
        for i in range(3):
            lie[i, i] -= scalar
        lie[3, 3] = 0
        for parity in (0, 1):
            index = [i for i in range(4, n) if i % 2 == parity]
            lie[np.ix_(index, index)] = 0
        tangent_norm = np.sqrt(
            sum(norm(lie @ matrix - matrix @ lie) ** 2 for matrix in corner)
        )
        assert norm(lie) <= tangent_norm + 1e-8
        input_lie = np.kron(np.eye(8), lie)
        ambient_lie = np.kron(np.eye(9), lie)
        orbit_coefficient = (
            input_lie
            - cayley @ (frame.conj().T @ ambient_lie @ frame) @ inverse
        )
        orbit_ratio = max(orbit_ratio, norm(orbit_coefficient) / tangent_norm)
    assert orbit_ratio < 4
    return radial_scaled, orbit_ratio


if __name__ == "__main__":
    for rank in (6, 10):
        for radius in (2, 5, 20, 100):
            radial_scaled, orbit_ratio = check_case(rank, radius)
            print(
                f"n={rank:2d} R={radius:3d} "
                f"R^(3/2)||mean K_radial||={radial_scaled:.8f} "
                f"max ||M_orbit||/||delta a||={orbit_ratio:.8f}"
            )
    print("PASS: 8 radial/spectral cases and 40 orbit generators.")
