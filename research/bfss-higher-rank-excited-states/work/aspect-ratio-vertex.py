"""Exact ratio-derivative certificate for the normalized splitting vertex.

Run with uv run --no-project --with numpy python work/aspect-ratio-vertex.py.
No pre-existing certificate is modified, and no full Fock matrix is allocated.
"""

import importlib.util
from pathlib import Path

import numpy as np


def triality_matrix():
    path = Path(__file__).with_name("decorated-yukawa-vertex.py")
    spec = importlib.util.spec_from_file_location("decorated_vertex", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.real_triality_matrix()


def generator_twice(g):
    """Return 2G = sum_A q1_A q2_A as a real integer matrix."""
    parity = np.diag([1] * 8 + [-1] * 8).astype(np.int64)
    result = np.zeros((256, 256), dtype=np.int64)
    for a in range(8):
        triality = g[:, :, a].T
        real_q = np.zeros((16, 16), dtype=np.int64)
        real_q[8:, :8] = triality
        real_q[:8, 8:] = -triality.T
        result -= np.kron(real_q @ parity, real_q)
    assert np.array_equal(result.T, -result)
    return result


def vertex_numerator(x, y, z, g):
    """Return 2z^4 F and 2z^4 d_theta F, with cos(theta)=x/z."""
    assert x * x + y * y == z * z
    identity = np.eye(8, dtype=np.int64)
    vertex = np.zeros((16, 16, 8, 16), dtype=np.int64)
    derivative = np.zeros_like(vertex)
    for eta in range(8):
        direction = identity[eta]
        j_matrix = np.array([g[eta] @ value.T for value in g])
        for i in range(8):
            for j in range(8):
                vertex[i, j, eta, :8] = (
                    -2 * x**2 * y**2 * (i == j) * direction
                    + 2 * y**2 * z**2 * direction[i] * identity[j]
                    + 2 * x**2 * z**2 * direction[j] * identity[i]
                )
                derivative[i, j, eta, :8] = (
                    -4 * x * y * (x**2 - y**2) * (i == j) * direction
                    + 4 * x * y * z**2 * direction[i] * identity[j]
                    - 4 * x * y * z**2 * direction[j] * identity[i]
                )
        for w in range(8):
            vertex[8:, 8:, eta, w] = (
                2 * x**3 * y * direction[w] * identity
                - x * y * z**2 * j_matrix[w]
            )
            derivative[8:, 8:, eta, w] = (
                2 * (x**4 - 3 * x**2 * y**2) * direction[w] * identity
                - (x**2 - y**2) * z**2 * j_matrix[w]
            )
        for i in range(8):
            vertex[i, 8:, eta, 8:] = (
                2 * y**3 * z * direction[i] * identity
                + x**2 * y * z * j_matrix[i]
            )
            derivative[i, 8:, eta, 8:] = (
                6 * x * y**2 * z * direction[i] * identity
                + x * (x**2 - 2 * y**2) * z * j_matrix[i]
            )
            vertex[8:, i, eta, 8:] = (
                2 * x**3 * z * direction[i] * identity
                + x * y**2 * z * j_matrix[i]
            )
            derivative[8:, i, eta, 8:] = (
                -6 * x**2 * y * z * direction[i] * identity
                + y * (2 * x**2 - y**2) * z * j_matrix[i]
            )
    return vertex.reshape(256, 128), derivative.reshape(256, 128)


def main():
    base = triality_matrix()
    for g in (base, base.transpose(0, 2, 1)):
        twice_g = generator_twice(g)
        initial_twice, _ = vertex_numerator(1, 0, 1, g)
        assert not np.any(initial_twice.T @ twice_g @ initial_twice)
        for q in range(1, 10):
            x, y, z = q * q - 1, 2 * q, q * q + 1
            vertex, derivative = vertex_numerator(x, y, z, g)
            assert not np.any(2 * derivative + twice_g @ vertex)
        initial = initial_twice // 2
        assert np.array_equal(initial.T @ initial, np.eye(128, dtype=np.int64))
        normal_twice = -twice_g @ initial
        normal_gram_four = normal_twice.T @ normal_twice
        identity = np.eye(8, dtype=np.int64)
        for eta in range(8):
            for nu in range(8):
                block = np.zeros((16, 16), dtype=np.int64)
                block[:8, :8] = 2 * (eta == nu) * identity + 2 * (
                    np.outer(identity[eta], identity[nu])
                    - np.outer(identity[nu], identity[eta])
                )
                block[8:, 8:] = (eta == nu) * identity + g[eta] @ g[nu].T
                row = slice(16 * eta, 16 * (eta + 1))
                column = slice(16 * nu, 16 * (nu + 1))
                assert np.array_equal(normal_gram_four[row, column], 4 * block)
    print("Both chiralities: exact d_theta F = -G F passed for all bend columns.")
    print("Nine rational half-angle values certify the degree-eight identity.")
    print("Active connection is zero; the full normal cross Gram matches Spin(8).")


if __name__ == "__main__":
    main()
