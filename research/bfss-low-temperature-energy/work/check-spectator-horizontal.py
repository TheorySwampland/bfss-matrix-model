# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Check the fixed-spectator Jacobian using actual finite normal projections.

Run with: uv run research/bfss-low-temperature-energy/work/check-spectator-horizontal.py
The checks validate finite identities and conventions, not the all-rank theorem.
"""

from __future__ import annotations

import numpy as np
from scipy.linalg import expm


def hermitian_basis(size: int) -> np.ndarray:
    """Real orthonormal basis of traceless Hermitian matrices."""
    result = []
    for j in range(size):
        for k in range(j + 1, size):
            value = np.zeros((size, size), dtype=complex)
            value[j, k] = value[k, j] = 1 / np.sqrt(2)
            result.append(value)
            value = np.zeros_like(value)
            value[j, k], value[k, j] = -1j / np.sqrt(2), 1j / np.sqrt(2)
            result.append(value)
    for k in range(1, size):
        value = np.zeros((size, size), dtype=complex)
        value[np.arange(k), np.arange(k)] = 1 / np.sqrt(k * (k + 1))
        value[k, k] = -k / np.sqrt(k * (k + 1))
        result.append(value)
    return np.asarray(result, dtype=complex).reshape((-1, size, size))


def gram(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    width = int(np.prod(left.shape[1:]))
    return (left.reshape((len(left), width)).conj()
            @ right.reshape((len(right), width)).T).real


def commutator(generator: np.ndarray, value: np.ndarray) -> np.ndarray:
    return generator @ value - value @ generator


def combination(coefficients: np.ndarray, frame: np.ndarray) -> np.ndarray:
    return np.tensordot(coefficients, frame, axes=(0, 0))


def check_case(n: int, q: int, seed: int) -> dict[str, float | int]:
    rng = np.random.default_rng(seed)
    size = n + q
    corner_color, spectator_color = hermitian_basis(n), hermitian_basis(q)
    full_color = hermitian_basis(size)

    corner = np.zeros((9 * len(corner_color), 9, size, size), dtype=complex)
    for species in range(9):
        for index, value in enumerate(corner_color):
            corner[species * len(corner_color) + index, species, :n, :n] = value

    generator = []
    for i in range(n):
        for j in range(q):
            for phase in (1 + 0j, 1j):
                value = np.zeros((size, size), dtype=complex)
                value[i, n + j] = phase / np.sqrt(2)
                value[n + j, i] = -phase.conjugate() / np.sqrt(2)
                generator.append(value)
    for value in spectator_color:
        embedded = np.zeros((size, size), dtype=complex)
        embedded[n:, n:] = 1j * value
        generator.append(embedded)
    generator = np.asarray(generator)
    assert np.allclose(gram(generator, generator), np.eye(len(generator)))

    def geometry(base: np.ndarray, normal: np.ndarray | None = None) -> dict:
        orbit = np.asarray([commutator(value, base) for value in generator])
        inertia = gram(orbit, orbit)
        eigenvalue, eigenvector = np.linalg.eigh(inertia)
        assert eigenvalue.min() > 1e-9
        inverse_sqrt = (eigenvector * eigenvalue ** -0.5) @ eigenvector.T
        orbit_frame = np.tensordot(inverse_sqrt.T, orbit, axes=(1, 0))
        tangent = np.concatenate((corner, orbit_frame))
        assert np.allclose(gram(tangent, tangent), np.eye(len(tangent)), atol=1e-11)
        data = dict(inertia=inertia, orbit=orbit, tangent=tangent,
                    inverse_sqrt=inverse_sqrt, gap=eigenvalue.min())
        if normal is None:
            return data

        normal_orbit = np.asarray([commutator(value, normal) for value in generator])
        projected = np.tensordot(gram(corner, normal_orbit).T, corner, axes=(1, 0))
        cross = gram(orbit, normal_orbit)
        schur = inertia + (cross + cross.T) / 2 - gram(projected, projected)
        tangent_generator = np.concatenate((
            np.zeros((len(corner), size, size), dtype=complex),
            np.tensordot(inverse_sqrt.T, generator, axes=(1, 0)),
        ))
        tangent_corner = np.concatenate((corner, np.zeros_like(orbit_frame)))
        # Direct polarization of <Y, [K, xi + H]> from the second fundamental form.
        first = -gram(
            np.asarray([commutator(value, normal) for value in tangent_generator]),
            tangent + tangent_corner,
        )
        shape = (first + first.T) / 2
        data.update(normal_orbit=normal_orbit, projected=projected, schur=schur,
                    shape=shape, tangent_generator=tangent_generator,
                    tangent_corner=tangent_corner)
        return data

    base = np.zeros((9, size, size), dtype=complex)
    base[:, :n, :n] = np.einsum("ia,ajk->ijk", rng.normal(size=(9, len(corner_color))), corner_color)
    base[:, n:, n:] = np.einsum("ia,ajk->ijk", rng.normal(size=(9, len(spectator_color))), spectator_color)
    base[0, :n, :n] += 1.3 * q / size * np.eye(n)
    base[0, n:, n:] -= 1.3 * n / size * np.eye(q)

    data = geometry(base)
    tangent = data["tangent"]
    normal = np.einsum("ia,ajk->ijk", rng.normal(size=(9, len(full_color))), full_color)
    normal -= combination(gram(tangent, normal[None])[:, 0], tangent)
    amplitude = max(np.linalg.norm(value, 2) for value in normal)
    normal *= np.sqrt(data["gap"]) / (100 * amplitude)
    data = geometry(base, normal)
    inertia, orbit, normal_orbit = data["inertia"], data["orbit"], data["normal_orbit"]
    schur, shape, tangent = data["schur"], data["shape"], data["tangent"]
    assert np.linalg.norm(shape, 2) < 0.5
    assert np.linalg.eigvalsh(data["inverse_sqrt"] @ schur @ data["inverse_sqrt"]).min() >= 0.5
    direct_log = np.linalg.slogdet(np.eye(len(shape)) - shape)[1]
    schur_log = np.linalg.slogdet(schur)[1] - np.linalg.slogdet(inertia)[1]

    direction = rng.normal(size=len(tangent))
    direction /= np.linalg.norm(direction)
    xi = combination(direction, tangent)
    internal = combination(direction, data["tangent_corner"])
    rotation = combination(direction, data["tangent_generator"])
    shape_xi = combination(shape @ direction, tangent)
    body_derivative = -shape_xi - commutator(rotation, normal)
    assert np.linalg.norm(body_derivative) <= 5 / 8 + 1e-12

    orbit_internal = np.asarray([commutator(value, internal) for value in generator])
    orbit_derivative = np.asarray([commutator(value, body_derivative) for value in generator])
    projected_derivative = np.tensordot(gram(corner, orbit_derivative).T, corner, axes=(1, 0))
    inertia_derivative = gram(orbit_internal, orbit) + gram(orbit, orbit_internal)
    schur_derivative = inertia_derivative + (
        gram(orbit_internal, normal_orbit) + gram(normal_orbit, orbit_internal)
        + gram(orbit, orbit_derivative) + gram(orbit_derivative, orbit)
    ) / 2 - gram(projected_derivative, data["projected"]) - gram(data["projected"], projected_derivative)
    predicted_derivative = (
        np.trace(np.linalg.solve(schur, schur_derivative))
        - np.trace(np.linalg.solve(inertia, inertia_derivative))
    )

    def horizontal_path(parameter: float) -> tuple[float, np.ndarray]:
        body_base = base + parameter * internal
        inverse_rotation = expm(-parameter * rotation)
        moved_normal = inverse_rotation @ normal @ inverse_rotation.conj().T
        nearby_tangent = geometry(body_base)["tangent"]
        # Ambient orthogonal projection has zero normal derivative at zero.
        moved_normal -= combination(gram(nearby_tangent, moved_normal[None])[:, 0], nearby_tangent)
        nearby_shape = geometry(body_base, moved_normal)["shape"]
        return np.linalg.slogdet(np.eye(len(nearby_shape)) - nearby_shape)[1], moved_normal

    step = 1e-5
    positive_log, positive_normal = horizontal_path(step)
    negative_log, negative_normal = horizontal_path(-step)
    finite_derivative = (positive_log - negative_log) / (2 * step)
    determinant_error = abs(direct_log - schur_log)
    derivative_error = abs(finite_derivative - predicted_derivative)
    transport_error = np.linalg.norm((positive_normal - negative_normal) / (2 * step) - body_derivative)
    assert determinant_error < 1e-10
    assert derivative_error < 2e-7
    assert transport_error < 2e-7
    pointwise_bound = 375 / 8 * np.sqrt(size * np.trace(np.linalg.inv(inertia)))
    assert abs(predicted_derivative) <= pointwise_bound
    return dict(n=n, q=q, determinant_error=float(determinant_error),
                derivative_error=float(derivative_error), transport_error=float(transport_error),
                shape_norm=float(np.linalg.norm(shape, 2)))


if __name__ == "__main__":
    for index, ranks in enumerate(((1, 1), (1, 2), (2, 1), (2, 2), (3, 1))):
        print(check_case(*ranks, seed=431 + index))
