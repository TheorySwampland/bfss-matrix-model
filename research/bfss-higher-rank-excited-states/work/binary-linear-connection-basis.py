"""Exact new B p neutral-bilinear tensor class and Weyl/Gauss constants."""

import json
from pathlib import Path

import numpy as np
import sympy as sp

from binary_fermion_frame_basis import cc, column, cross_block, cross_matrix, gamma_matrix


def basis(b, p, gamma):
    h, u = b[8], p[8]
    v, w = b[:8], p[:8]
    identity = np.eye(16, dtype=np.int64)
    color_identity = np.eye(3, dtype=np.int64)
    ge = gamma[8]
    le = np.cross(h, u)
    lp = sum(np.cross(v[i], w[i]) for i in range(8))
    output = []
    label = []

    def add(name, matrix):
        label.append(name)
        output.append(matrix)

    for name, spin in [('I', identity), ('e', ge)]:
        add(f'child_E_Le_{name}', cc(np.kron(cross_matrix(le), spin)))
        add(f'child_E_Lp_{name}', cc(np.kron(cross_matrix(lp), spin)))
    for name, left, right in [('hw', [h] * 8, w), ('vu', v, [u] * 8)]:
        add(f'child_E_{name}_a', cc(sum(
            np.kron(cross_matrix(np.cross(left[i], right[i])), gamma[i])
            for i in range(8))))

    def symmetric_color(x, y, kind):
        if kind == 'trace':
            return int(x @ y) * color_identity
        return np.outer(x, y) + np.outer(y, x)

    for kind in ['trace', 'symmetric']:
        for name, left, right in [('hw', [h] * 8, w), ('vu', v, [u] * 8)]:
            add(f'child_{kind}_{name}_ea', cc(sum(
                np.kron(symmetric_color(left[i], right[i], kind), ge @ gamma[i])
                for i in range(8))))
        for name, leading in [('ab', identity), ('eab', ge)]:
            add(f'child_{kind}_vw_{name}', cc(sum(
                np.kron(symmetric_color(v[i], w[j], kind)
                        - symmetric_color(v[j], w[i], kind),
                        leading @ gamma[i] @ gamma[j])
                for i in range(8) for j in range(i + 1, 8))))

    for name, spin in [('I', identity), ('e', ge)]:
        add(f'cross_Le_{name}', cross_block(column(le, spin)))
        add(f'cross_Lp_{name}', cross_block(column(lp, spin)))
    for spin_name, leading in [('a', identity), ('ea', ge)]:
        for name, left, right in [('hw', [h] * 8, w), ('vu', v, [u] * 8)]:
            add(f'cross_{name}_{spin_name}', cross_block(sum(
                column(np.cross(left[i], right[i]), leading @ gamma[i])
                for i in range(8))))
    for name, leading in [('ab', identity), ('eab', ge)]:
        add(f'cross_vw_{name}', cross_block(sum(
            column(np.cross(v[i], w[j]) - np.cross(v[j], w[i]),
                   leading @ gamma[i] @ gamma[j])
            for i in range(8) for j in range(i + 1, 8))))

    for name, left, right in [('hw', [h] * 8, w), ('vu', v, [u] * 8)]:
        matrix = np.zeros((64, 64), dtype=np.int64)
        matrix[48:, 48:] = sum(int(left[i] @ right[i]) * ge @ gamma[i]
                                  for i in range(8))
        add(f'center_{name}_ea', matrix)
    for name, leading in [('ab', identity), ('eab', ge)]:
        matrix = np.zeros((64, 64), dtype=np.int64)
        matrix[48:, 48:] = sum(
            int(v[i] @ w[j] - v[j] @ w[i]) * leading @ gamma[i] @ gamma[j]
            for i in range(8) for j in range(i + 1, 8))
        add(f'center_vw_{name}', matrix)
    return label, np.array(output)


def rank(matrices):
    flat = matrices.reshape((len(matrices), -1))
    return sp.Matrix((flat @ flat.T).tolist()).rank()


def main():
    gamma = gamma_matrix()
    # This imports reusable matrices only; the old coefficient run is guarded.
    b = np.array([[((3*i + 5*j + i*j) % 11) - 5 for j in range(3)]
                  for i in range(9)], dtype=np.int64)
    p = np.array([[((7*i + 2*j + 3*i*j) % 13) - 6 for j in range(3)]
                  for i in range(9)], dtype=np.int64)
    labels, tensor = basis(b, p, gamma)
    _, swapped = basis(p, b, gamma)
    assert len(labels) == 28
    assert np.array_equal(tensor.transpose(0, 2, 1), -tensor)
    ranks = {'full': rank(tensor), 'symmetric': rank(tensor + swapped),
             'antisymmetric': rank(tensor - swapped)}
    assert ranks == {'full': 28, 'symmetric': 8, 'antisymmetric': 20}
    block_ranks = [rank(tensor[:14]), rank(tensor[14:24]), rank(tensor[24:])]
    assert block_ranks == [14, 10, 4]

    # The full force scalar follows from -tr(A^2)/8 for f(A)^2.
    ecolor = np.array([1, 0, 0], dtype=np.int64)
    a = np.kron(cross_matrix(ecolor), gamma[8])
    one_force_scalar = -sp.Rational(1, 4) * int(np.trace(a @ a))
    force_parallel = 3 * one_force_scalar
    force_perpendicular = 24 * one_force_scalar
    stress_scalar = (-force_parallel + force_perpendicular) / 16
    assert (force_parallel, force_perpendicular, stress_scalar) == (24, 192, sp.Rational(21, 2))

    # Weyl multiplication of an angular momentum square:
    # symbol(L_a L_a) = l_a^2 + tr(E_a^2)/4.
    e_a = cross_matrix(ecolor)
    one_rotation_shift = -sp.Rational(1, 4) * int(np.trace(e_a @ e_a))
    le_shift = 3 * one_rotation_shift
    lp_shift = 24 * one_rotation_shift
    metric_shift = sp.Rational(1, 2) * le_shift - sp.Rational(3, 4) * lp_shift
    gauss_shift = -sp.Rational(5, 8) * 12
    scalar_target = stress_scalar - metric_shift - gauss_shift
    assert (le_shift, lp_shift, metric_shift, scalar_target) == (
        sp.Rational(3, 2), 12, -sp.Rational(33, 4), sp.Rational(105, 4))

    result = {
        'status': 'PASS', 'tensor_rank': ranks, 'block_rank': block_ranks,
        'basis_label': labels,
        'force_scalar_parallel': str(force_parallel),
        'force_scalar_perpendicular': str(force_perpendicular),
        'matched_stress_scalar': str(stress_scalar),
        'weyl_Le_shift': str(le_shift), 'weyl_Lperp_shift': str(lp_shift),
        'metric_weyl_shift': str(metric_shift),
        'gauss_quartic_scalar': str(gauss_shift),
        'conditional_cartesian_scalar_target': str(scalar_target),
        'scope': 'Exact tensor and ordering algebra; no actual connection or scalar coefficient is computed.'
    }
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'basis_label'}, indent=2))


if __name__ == '__main__':
    main()
