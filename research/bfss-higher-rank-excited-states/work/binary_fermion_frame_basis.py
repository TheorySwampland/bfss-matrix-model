"""Exact finite tensor algebra for the batch 094 neutral fermion-frame basis."""

import json
from pathlib import Path

import numpy as np
import sympy as sp


def gamma_matrix():
    table = np.zeros((8, 8, 8), dtype=np.int64)
    for i in range(8):
        table[0, i, i] = table[i, 0, i] = 1
    for i in range(1, 8):
        table[i, i, 0] = -1
    for a, b, c in [(1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6),
                    (2, 5, 7), (3, 4, 7), (3, 6, 5)]:
        for i, j, k in [(a, b, c), (b, c, a), (c, a, b)]:
            table[i, j, k] = 1
            table[j, i, k] = -1
    skew = np.array([[0, 1], [-1, 0]], dtype=np.int64)
    flip = np.array([[0, 1], [1, 0]], dtype=np.int64)
    sign = np.diag([1, -1])
    gamma = [np.kron(skew, table[i].T) for i in range(1, 8)]
    gamma += [np.kron(flip, np.eye(8, dtype=np.int64)),
              np.kron(sign, np.eye(8, dtype=np.int64))]
    for i in range(9):
        assert np.array_equal(gamma[i], gamma[i].T)
        for j in range(9):
            assert np.array_equal(gamma[i] @ gamma[j] + gamma[j] @ gamma[i],
                                  2 * int(i == j) * np.eye(16, dtype=np.int64))
    return gamma


def cross_matrix(v):
    a, b, c = map(int, v)
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]], dtype=np.int64)


def cc(matrix):
    result = np.zeros((64, 64), dtype=np.int64)
    result[:48, :48] = matrix
    return result


def cross_block(matrix):
    result = np.zeros((64, 64), dtype=np.int64)
    result[:48, 48:] = matrix
    result[48:, :48] = -matrix.T
    return result


def column(v, matrix):
    return np.vstack([int(a) * matrix for a in v])


def tensor_basis(b, gamma):
    h, transverse = b[8], b[:8]
    ge, identity = gamma[8], np.eye(16, dtype=np.int64)
    d = cc(sum(np.kron(cross_matrix(b[i]), gamma[i]) for i in range(9)))
    frame = [
        cc(np.kron(cross_matrix(h), identity)),
        cc(np.kron(cross_matrix(h), ge)),
        cc(sum(np.kron(cross_matrix(transverse[i]), gamma[i]) for i in range(8))),
        cross_block(column(h, identity)),
        cross_block(column(h, ge)),
        cross_block(sum(column(transverse[i], gamma[i]) for i in range(8))),
        cross_block(sum(column(transverse[i], ge @ gamma[i]) for i in range(8))),
    ]
    trace_spin = sum(int(h @ transverse[i]) * ge @ gamma[i] for i in range(8))
    potential = [
        cc(np.kron(np.eye(3, dtype=np.int64), trace_spin)),
        cc(sum(np.kron(np.outer(h, transverse[i]) + np.outer(transverse[i], h),
                           ge @ gamma[i]) for i in range(8))),
        cc(sum(np.kron(cross_matrix(np.cross(h, transverse[i])), gamma[i])
               for i in range(8))),
        cross_block(sum(column(np.cross(h, transverse[i]), gamma[i]) for i in range(8))),
        cross_block(sum(column(np.cross(h, transverse[i]), ge @ gamma[i]) for i in range(8))),
        cross_block(sum(column(np.cross(transverse[i], transverse[j]), gamma[i] @ gamma[j])
                        for i in range(8) for j in range(i + 1, 8))),
        cross_block(sum(column(np.cross(transverse[i], transverse[j]), ge @ gamma[i] @ gamma[j])
                        for i in range(8) for j in range(i + 1, 8))),
        np.zeros((64, 64), dtype=np.int64),
    ]
    potential[7][48:, 48:] = trace_spin
    return d, frame, potential


def gram_rank(matrices):
    gram = sp.Matrix([[int(np.sum(a * b)) for b in matrices] for a in matrices])
    return gram.rank()


def main():
    gamma = gamma_matrix()
    commutator_map = sp.Matrix([
        [0, -2, 2, 0, 0, 0, 0],
        [0, 1, -1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, -1],
        [0, 0, 0, 0, -1, -1, 0],
        [0, 0, 0, 0, 0, -2, 0],
        [0, 0, 0, 0, 0, 0, 2],
        [0, 0, 0, 0, 0, 0, 0],
    ])
    samples = [np.array([[((3*i+5*j+i*j) % 11)-5 for j in range(3)]
                         for i in range(9)], dtype=np.int64),
               np.array([[((7*i+2*j+3*i*j) % 13)-6 for j in range(3)]
                         for i in range(9)], dtype=np.int64)]
    ranks = []
    for b in samples:
        d, frame, potential = tensor_basis(b, gamma)
        assert all(np.array_equal(a.T, -a) for a in frame + potential)
        for j, a in enumerate(frame):
            expected = sum(int(commutator_map[i, j]) * potential[i] for i in range(8))
            assert np.array_equal(a @ d - d @ a, expected)
        ranks.append({'frame': gram_rank(frame), 'potential': gram_rank(potential)})
    assert all(r == {'frame': 7, 'potential': 8} for r in ranks)
    assert commutator_map.rank() == 6
    assert sp.Matrix([[1, 2, 0, 0, 0, 0, 0, 0],
                      [0, 0, 0, 0, 0, 0, 0, 1]]) * commutator_map == sp.zeros(2, 7)
    result = {'status': 'PASS', 'sympy_version': sp.__version__,
              'sample_rank': ranks, 'commutator_rank': 6,
              'commutator_map': [list(map(int, commutator_map.row(i))) for i in range(8)],
              'scope': 'Exact integer tensor checks, not a computation of the physical coefficients.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'commutator_map'}, indent=2))


if __name__ == '__main__':
    main()
