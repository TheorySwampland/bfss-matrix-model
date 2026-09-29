# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2"]
# ///
"""Check actual normal projections for finite noncollinear block orbits.

This verifies finite matrix identities and constants from normal-cloud-geometry.md;
it does not establish the all-rank theorem or the Gaussian cutoff estimate.
Run with: uv run research/bfss-low-temperature-energy/work/check-normal-cloud-geometry.py
"""

from __future__ import annotations

import numpy as np


def case(ranks: tuple[int, ...], centers: np.ndarray, w: float) -> dict:
    p = centers.shape[1]
    n = sum(ranks)
    color_block = np.repeat(np.arange(len(ranks)), ranks)
    frequency = []
    is_cross = []
    normal = []
    generators = []
    tangent = []
    gaps = []
    root_block = []
    eye = np.eye(p)

    def append_color(h, spatial, omega, cross):
        for x in spatial:
            normal.append(x[:, None, None] * h[None, :, :])
            frequency.append(omega)
            is_cross.append(cross)

    for j in range(1, n):
        h = np.zeros((n, n), dtype=complex)
        h[np.arange(j), np.arange(j)] = 1
        h[j, j] = -j
        h /= np.sqrt(j * (j + 1))
        append_color(h, eye, w, False)

    c = np.stack([np.diag(centers[color_block, i]) for i in range(p)])
    for a in range(n):
        for b in range(a + 1, n):
            h1 = np.zeros((n, n), dtype=complex)
            h1[a, b] = h1[b, a] = 1 / np.sqrt(2)
            h2 = np.zeros_like(h1)
            h2[a, b], h2[b, a] = -1j / np.sqrt(2), 1j / np.sqrt(2)
            i, j = color_block[a], color_block[b]
            cross = i != j
            if cross:
                delta = centers[i] - centers[j]
                r = np.linalg.norm(delta)
                assert r >= w
                spatial = np.linalg.svd(delta[None, :], full_matrices=True)[2][1:]
            else:
                r, spatial = w, eye
            for h in (h1, h2):
                append_color(h, spatial, r, cross)
                if cross:
                    t = 1j * h
                    generators.append(t)
                    tangent.append((t @ c - c @ t) / r)
                    gaps.append(r)
                    root_block.append((i, j))

    normal = np.array(normal)
    tangent = np.array(tangent)
    frequency = np.array(frequency)
    is_cross = np.array(is_cross)
    gaps = np.array(gaps)
    normal_flat = normal.reshape(len(normal), -1)
    tangent_flat = tangent.reshape(len(tangent), -1)
    np.testing.assert_allclose(
        normal_flat.conj() @ normal_flat.T, np.eye(len(normal)), atol=2e-13
    )
    np.testing.assert_allclose(
        tangent_flat.conj() @ tangent_flat.T, np.eye(len(tangent)), atol=2e-13
    )
    np.testing.assert_allclose(normal_flat.conj() @ tangent_flat.T, 0, atol=2e-13)

    rank = np.array(ranks)
    f = rank / n
    r = np.linalg.norm(centers[:, None, :] - centers[None, :, :], axis=2)
    np.fill_diagonal(r, np.inf)
    row_one, row_two = (1 / r) @ f, (1 / r**2) @ f
    a_weight, b_weight = row_one.max(), row_two.max()
    ratio = (frequency[:, None] - frequency[None, :]) ** 2
    ratio /= frequency[:, None] * frequency[None, :]
    traces = 0.0
    ii = []
    max_internal_error = 0.0
    for t, gap, (i, j) in zip(generators, gaps, root_block):
        comm = t @ normal - normal @ t
        connection = (normal_flat.conj() @ comm.reshape(len(normal), -1).T).real
        np.testing.assert_allclose(connection + connection.T, 0, atol=2e-13)
        internal_sum = np.sum(connection[np.ix_(is_cross, ~is_cross)] ** 2)
        target = (p - 1) * (ranks[i] + ranks[j])
        max_internal_error = max(max_internal_error, abs(internal_sum - target))
        np.testing.assert_allclose(internal_sum, target, atol=2e-12)
        traces += np.sum(ratio * connection**2) / gap**2
        acceleration = (t @ tangent - tangent @ t) / gap
        ii.append(
            (normal_flat.conj() @ acceleration.reshape(len(tangent), -1).T).T.real
        )

    ii = np.array(ii)
    np.testing.assert_allclose(ii, ii.transpose(1, 0, 2), atol=2e-12)
    ii_square = np.sum(ii**2)
    mean = np.einsum("aan->n", ii)
    mean_square = np.sum(mean**2)
    target_mean = np.zeros_like(c)
    for i, ni in enumerate(ranks):
        h = 2 * np.sum(
            rank[:, None] * (centers - centers[i]) / r[i, :, None] ** 2, axis=0
        )
        for color in np.flatnonzero(color_block == i):
            target_mean[:, color, color] = h
    np.testing.assert_allclose(
        mean @ normal_flat, target_mean.reshape(-1), atol=2e-12
    )
    assert ii_square <= 4 * n**3 * b_weight * (1 + 1e-12)
    assert mean_square <= 4 * n**3 * a_weight**2 * (1 + 1e-12)

    trace_bound = (
        2 * (p - 1) * n**3 * a_weight**2
        + 4 * (p - 1) * max(f) * n**3 * a_weight / w
    )
    assert traces <= trace_bound * (1 + 1e-12)
    return {
        "rank": ranks,
        "normal_dimension": len(normal),
        "angular_trace": round(float(traces), 10),
        "angular_bound": round(float(trace_bound), 10),
        "II_squared": round(float(ii_square), 10),
        "mean_squared": round(float(mean_square), 10),
        "max_internal_projection_error": float(max_internal_error),
    }


def main():
    rng = np.random.default_rng(20260929)
    tested = 0
    for ranks in ((1, 1, 1), (2, 1, 1), (1, 2, 2), (1, 1, 1, 1)):
        for _ in range(2):
            centers = rng.normal(size=(len(ranks), 9))
            centers -= np.average(centers, axis=0, weights=ranks)
            print(case(ranks, centers, 0.6))
            tested += 1
    print(f"Passed {tested} actual normal-space curvature/angular checks.")


if __name__ == "__main__":
    main()
