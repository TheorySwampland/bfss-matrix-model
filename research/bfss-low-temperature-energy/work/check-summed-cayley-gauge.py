# /// script
# dependencies = ["numpy"]
# ///
"""Experimental exact-matrix coefficient sums; alpha is bounded separately."""

import argparse
import numpy as np


def positive_power(matrix, power):
    value, vector = np.linalg.eigh(matrix)
    assert value[0] > 0
    return (vector * value**power) @ vector.conj().T


def haar_unitary(size, rng):
    raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    unitary, triangular = np.linalg.qr(raw)
    phase = np.diag(triangular)
    return unitary * phase / np.abs(phase)


def color_basis(n, include_trace=False):
    for left in range(n):
        for right in range(left + 1, n):
            real = np.zeros((n, n), complex)
            real[left, right] = real[right, left] = 1 / np.sqrt(2)
            yield real
            imaginary = np.zeros((n, n), complex)
            imaginary[left, right] = 1j / np.sqrt(2)
            imaginary[right, left] = -1j / np.sqrt(2)
            yield imaginary
    for count in range(1, n):
        diagonal = np.zeros(n)
        diagonal[:count] = 1
        diagonal[count] = -count
        yield np.diag(diagonal / np.sqrt(count * (count + 1)))
    if include_trace:
        yield np.eye(n) / np.sqrt(n)


def flavor_mean(matrix, n, q):
    return np.einsum("iaqibq->ab", matrix.reshape(8, n, q, 8, n, q)) / (8 * q)


def flavor_cp(matrix, n, q):
    r = 8 * q
    tensor = matrix.reshape(8, n, q, 8, n, q).transpose(1, 0, 2, 4, 3, 5)
    tensor = tensor.reshape(n, r, n, r)
    mean = flavor_mean(matrix, n, q)
    full = np.einsum("ifag,kfbg->ikab", tensor, tensor.conj(), optimize=True)
    mean_part = r * np.einsum("ia,kb->ikab", mean, mean.conj())
    return (full - mean_part).reshape(n * n, n * n)


def flavor_trace_kraus(matrix, n, q):
    r = 8 * q
    tensor = matrix.reshape(8, n, q, 8, n, q).transpose(1, 0, 2, 4, 3, 5)
    tensor = tensor.reshape(n, r, n, r)
    color_trace = np.einsum("afag->fg", tensor)
    full = np.einsum("fg,igkf->ik", color_trace, tensor)
    mean = flavor_mean(matrix, n, q)
    return full - r * np.trace(mean) * mean


def verify_flavor_contraction():
    n, q, r = 3, 1, 8
    rng = np.random.default_rng(901)
    raw = rng.normal(size=(n * r, n * r)) + 1j * rng.normal(size=(n * r, n * r))
    hermitian = (raw + raw.conj().T) / 2
    tensor = hermitian.reshape(8, n, q, 8, n, q).transpose(1, 0, 2, 4, 3, 5)
    tensor = tensor.reshape(n, r, n, r)
    kraus = [
        np.einsum("gf,ifkg->ik", flavor, tensor) for flavor in color_basis(r)
    ]
    exact_trace = sum(np.trace(matrix) * matrix for matrix in kraus)
    exact_cp = sum(
        np.einsum("ia,kb->ikab", matrix, matrix.conj()) for matrix in kraus
    ).reshape(n * n, n * n)
    np.testing.assert_allclose(
        flavor_trace_kraus(hermitian, n, q), exact_trace, atol=1e-10
    )
    np.testing.assert_allclose(flavor_cp(hermitian, n, q), exact_cp, atol=1e-10)


def build_geometry(n, q, radius, epsilon):
    assert n >= 6 and n % 2 == 0
    rng = np.random.default_rng(17831 + q)
    corner = np.zeros((9, n, n), complex)
    corner[0] = np.diag(
        np.r_[radius, 0.0, -2 * radius, radius, np.tile([1.0, -1.0], (n - 4) // 2)]
    )
    corner[1, 0, 1] = corner[1, 1, 0] = 1
    corner[2, 1, 2] = corner[2, 2, 1] = 1
    spectator = np.zeros((9, q, q), complex)
    for pair in range(2):
        unitary = haar_unitary(q, rng)
        spectator[3 + pair * 2] = epsilon * (unitary + unitary.conj().T) / 2
        spectator[4 + pair * 2] = epsilon * (unitary - unitary.conj().T) / (2j)
    orbit = np.vstack(
        [
            np.kron(corner[index], np.eye(q))
            - np.kron(np.eye(n), spectator[index].T)
            for index in range(9)
        ]
    )
    gram = orbit.conj().T @ orbit
    orbit_unitary = orbit[: 8 * n * q] @ positive_power(gram, -0.5)
    frame = np.vstack(
        (
            np.eye(8 * n * q) - orbit_unitary @ orbit_unitary.conj().T,
            -1j * orbit_unitary.conj().T,
        )
    )
    np.testing.assert_allclose(frame.conj().T @ frame, np.eye(8 * n * q), atol=1e-10)
    np.testing.assert_allclose(orbit.conj().T @ frame, 0, atol=1e-10)
    p = np.eye(n) + sum(matrix @ matrix for matrix in corner)
    ambient = np.kron(np.eye(9), np.kron(p, np.eye(q)))
    compressed = frame.conj().T @ ambient @ frame
    value, vector = np.linalg.eigh(compressed)
    fourth = value**0.25
    anchor = 3**0.25
    phase = 1j * (fourth - 1j * anchor) / (fourth + 1j * anchor)
    factor = phase * fourth
    root_difference = 1 / (
        (fourth[:, None] + fourth[None, :])
        * (fourth[:, None] ** 2 + fourth[None, :] ** 2)
    )
    factor_difference = 1j * (
        1
        + 2 * anchor**2
        / (
            (fourth[:, None] + 1j * anchor)
            * (fourth[None, :] + 1j * anchor)
        )
    )
    multiplier = root_difference * factor_difference / factor[None, :]
    spectral_frame = (frame @ vector).reshape(9, n * q, 8 * n * q)
    extrinsic = vector.conj().T @ frame.conj().T @ ambient @ orbit
    extrinsic = np.linalg.solve(gram, extrinsic.conj().T).conj().T
    return corner, vector, spectral_frame, extrinsic, multiplier


def logarithmic(geometry, spatial, direction, q, part="full"):
    corner, vector, frame, extrinsic, multiplier = geometry
    matrix = np.kron(direction, np.eye(q))
    derivative = np.zeros_like(multiplier)
    if part in ("full", "extrinsic"):
        product = extrinsic @ matrix @ frame[spatial]
        derivative -= product + product.conj().T
    if part in ("full", "intrinsic") and np.any(corner[spatial]):
        intrinsic = np.kron(
            corner[spatial] @ direction + direction @ corner[spatial], np.eye(q)
        )
        for row in frame:
            derivative += row.conj().T @ intrinsic @ row
    return vector @ (multiplier * derivative) @ vector.conj().T


def matrix_summary(matrix, n, q):
    symmetric = (matrix + matrix.conj().T) / 2
    hermitian_skew = (matrix - matrix.conj().T) / (2j)
    mean = flavor_mean(hermitian_skew, n, q)
    return {
        "norm": np.linalg.norm(matrix, 2),
        "mean_norm": np.linalg.norm(mean, "fro"),
        "mean_1bulk": mean[0, 4],
        "mean_2bulk": mean[1, 4],
        "vacuum": np.linalg.norm(symmetric, "fro") ** 2,
    }


def summed_summary(geometry, species, n, q, full_hermitian=False):
    dimension = 8 * n * q
    row = np.zeros((dimension, dimension), complex)
    column = row.copy()
    symmetric_square = row.copy()
    skew_square = row.copy()
    cp_symmetric = np.zeros((n * n, n * n), complex)
    cp_skew = cp_symmetric.copy()
    trace_kraus_skew = np.zeros((n, n), complex)
    mean_square_skew = trace_kraus_skew.copy()
    means = []
    vacuum = 0.0
    count = 0
    for spatial in species:
        for direction in color_basis(n, full_hermitian):
            matrix = logarithmic(geometry, spatial, direction, q)
            row += matrix @ matrix.conj().T
            column += matrix.conj().T @ matrix
            symmetric = (matrix + matrix.conj().T) / 2
            skew = (matrix - matrix.conj().T) / (2j)
            symmetric_square += symmetric @ symmetric
            skew_square += skew @ skew
            cp_symmetric += flavor_cp(symmetric, n, q)
            cp_skew += flavor_cp(skew, n, q)
            mean = flavor_mean(skew, n, q)
            means.append(mean.ravel())
            mean_square_skew += mean @ mean
            trace_kraus_skew += flavor_trace_kraus(skew, n, q)
            vacuum += np.linalg.norm(symmetric, "fro") ** 2
            count += 1
    means = np.asarray(means)
    mean_gram = (means.conj() @ means.T).real
    np.testing.assert_allclose(cp_symmetric, cp_symmetric.conj().T, atol=1e-8)
    np.testing.assert_allclose(cp_skew, cp_skew.conj().T, atol=1e-8)
    r = 8 * q
    b_skew = (cp_skew @ np.eye(n).ravel()).reshape(n, n)
    t_symmetric = flavor_mean(symmetric_square, n, q)
    t_skew = flavor_mean(skew_square, n, q)
    np.testing.assert_allclose(
        b_skew, r * (t_skew - mean_square_skew), atol=1e-8
    )
    np.testing.assert_allclose(
        trace_kraus_skew, trace_kraus_skew.conj().T, atol=1e-8
    )
    passive_onebody = (r * b_skew - trace_kraus_skew) / (r * r - 1)
    return {
        "direction_count": count,
        "row": np.linalg.eigvalsh(row)[-1],
        "column": np.linalg.eigvalsh(column)[-1],
        "mean_gram": np.linalg.eigvalsh(mean_gram)[-1],
        "vacuum": vacuum,
        "cp_symmetric": np.max(np.abs(np.linalg.eigvalsh(cp_symmetric))),
        "cp_skew": np.max(np.abs(np.linalg.eigvalsh(cp_skew))),
        "onebody_symmetric": np.linalg.norm(t_symmetric, "fro"),
        "onebody_skew": np.linalg.norm(t_skew, "fro"),
        "passive_onebody": np.linalg.norm(passive_onebody, "fro"),
        "combined_onebody": np.linalg.norm(t_symmetric + passive_onebody, "fro"),
        "trace_kraus_skew": np.linalg.norm(trace_kraus_skew, "fro"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=6)
    parser.add_argument("--q", type=int, default=1)
    parser.add_argument("--epsilon", type=float, default=0.0)
    parser.add_argument("--amplitude", type=float, nargs="+", default=[2, 7, 31])
    parser.add_argument("--sum-species", type=int, nargs="*", default=[])
    parser.add_argument("--sum-all", action="store_true")
    parser.add_argument("--full-hermitian", action="store_true")
    args = parser.parse_args()
    verify_flavor_contraction()
    direction = np.zeros((args.n, args.n), complex)
    direction[1, 4] = direction[4, 1] = 1 / np.sqrt(2)
    for radius in args.amplitude:
        geometry = build_geometry(args.n, args.q, radius, args.epsilon)
        print(
            f"n={args.n} q={args.q} R={radius:g} epsilon={args.epsilon:g}"
        )
        for spatial in (1, 8):
            for part in ("full", "intrinsic", "extrinsic"):
                result = matrix_summary(
                    logarithmic(geometry, spatial, direction, args.q, part),
                    args.n,
                    args.q,
                )
                detail = " ".join(f"{key}={value:.8g}" for key, value in result.items())
                print(f"  H_{spatial + 1} {part}: {detail}")
        species = list(range(1, 10)) if args.sum_all else args.sum_species
        if species:
            result = summed_summary(
                geometry,
                [spatial - 1 for spatial in species],
                args.n,
                args.q,
                args.full_hermitian,
            )
            detail = " ".join(f"{key}={value:.8g}" for key, value in result.items())
            print(f"  summed {species}: {detail}")
    print(
        "These are covariant logarithmic coefficients before the separately "
        "bounded Kato connection alpha; no Fock or integrated energy is computed."
    )


if __name__ == "__main__":
    main()
