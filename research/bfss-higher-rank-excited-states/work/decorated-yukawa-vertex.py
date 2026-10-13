"""Exact small-matrix certificate for the decorated three-root vertex.

Run with uv run --no-project --with numpy python work/decorated-yukawa-vertex.py.
All certificate arithmetic is integer arithmetic. No full Fock matrix is built.
"""

import itertools

import numpy as np


def real_triality_matrix():
    """Return g_i with gamma_i = [[0,g_i],[g_i.T,0]]."""
    identity = np.eye(2, dtype=np.int64)
    x = np.array([[0, 1], [1, 0]], dtype=np.int64)
    z = np.diag([1, -1]).astype(np.int64)
    skew = np.array([[0, 1], [-1, 0]], dtype=np.int64)
    factor = (identity, x, z, skew)
    word = (
        (0, 0, 3),
        (0, 3, 1),
        (1, 3, 2),
        (2, 3, 2),
        (3, 0, 2),
        (3, 1, 1),
        (3, 2, 1),
    )
    result = [np.eye(8, dtype=np.int64)]
    result.extend(
        np.kron(np.kron(factor[i], factor[j]), factor[k])
        for i, j, k in word
    )
    return np.array(result)


def numerator(a, b, g):
    """Return 2ab times the rational parts H,N,D,E of the four blocks."""
    s = a + b
    identity = np.eye(8, dtype=np.int64)
    eta = identity[0]
    j_matrix = np.array([g[0] @ value.T for value in g])
    h = np.zeros((8, 8, 8), dtype=np.int64)
    for i, j, k in itertools.product(range(8), repeat=3):
        h[i, j, k] = (
            -2 * a * b * (i == j) * eta[k]
            + 2 * b * s * eta[i] * (j == k)
            + 2 * a * s * eta[j] * (i == k)
        )
    n = 2 * a * eta[:, None, None] * identity - s * j_matrix
    d = 2 * b * eta[:, None, None] * identity + a * j_matrix
    e = 2 * a * eta[:, None, None] * identity + b * j_matrix
    return h, n, d, e


def check_clifford(g):
    identity = np.eye(8, dtype=np.int64)
    for i, j in itertools.product(range(8), repeat=2):
        expected = 2 * (i == j) * identity
        assert np.array_equal(g[i] @ g[j].T + g[j] @ g[i].T, expected)
    for a, b in itertools.product(range(8), repeat=2):
        first = g[:, :, a].T
        second = g[:, :, b].T
        expected = 2 * (a == b) * identity
        assert np.array_equal(first @ second.T + second @ first.T, expected)


def check_ward(a, b, g, h, n, d, e):
    """Check all eight Cartan-spinor components, in all four parity blocks."""
    s = a + b
    residual = (
        -a * np.einsum("wmn,ima->inwa", n, g)
        + np.einsum("ijw,jna->inwa", h, g)
        - s * np.einsum("inc,wca->inwa", d, g),
        np.einsum("ijw,ima->jmwa", h, g)
        + b * np.einsum("wmn,jna->jmwa", n, g)
        - s * np.einsum("jmc,wca->jmwa", e, g),
        a * np.einsum("ima,jmc->ijca", g, e)
        + b * np.einsum("jna,inc->ijca", g, d)
        - np.einsum("ijw,wca->ijca", h, g),
        np.einsum("ima,inc->mnca", g, d)
        - np.einsum("jna,jmc->mnca", g, e)
        + np.einsum("wmn,wca->mnca", n, g),
    )
    assert all(not np.any(value) for value in residual)


def check_gram(a, b, h, n, d, e):
    s = a + b
    identity = np.eye(8, dtype=np.int64)
    even = np.einsum("ijw,ijv->wv", h, h) + a * b * np.einsum(
        "wmn,vmn->wv", n, n
    )
    odd = b * np.einsum("inc,ind->cd", d, d) + a * np.einsum(
        "jmc,jmd->cd", e, e
    )
    assert np.array_equal(even, 4 * s**4 * identity)
    assert np.array_equal(odd, 4 * s**3 * identity)


def main():
    base = real_triality_matrix()
    for g in (base, base.transpose(0, 2, 1)):
        check_clifford(g)
        for b in range(1, 6):
            data = numerator(1, b, g)
            check_ward(1, b, g, *data)
            check_gram(1, b, *data)
    print("Both chiralities: Clifford, all eight Ward components, scalar Gram passed.")
    print("Integer polynomial certificate: five ratios cover maximal degree four.")


if __name__ == "__main__":
    main()
