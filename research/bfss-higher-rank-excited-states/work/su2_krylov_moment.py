"""Exact finite-matrix certificate for the SU(2) seed's fourth Yukawa moment.

Run: uv run --with sympy python <script>
All arithmetic is rational or Gaussian rational; no sampling is used.
"""

import itertools
import json

import sympy as sp


def gamma_matrix():
    local = [sp.eye(2), sp.Matrix([[0, 1], [1, 0]]),
             sp.diag(1, -1), sp.Matrix([[0, 1], [-1, 0]])]
    word = [(0, 0, 3), (0, 3, 1), (1, 3, 2), (2, 3, 2),
            (3, 0, 2), (3, 1, 1), (3, 2, 1)]
    gamma = [sp.kronecker_product(local[3], *(local[k] for k in w))
             for w in word]
    gamma += [sp.kronecker_product(local[1], sp.eye(8)),
              sp.kronecker_product(local[2], sp.eye(8))]
    for i, j in itertools.product(range(9), repeat=2):
        assert gamma[i] * gamma[j] + gamma[j] * gamma[i] == 2 * (i == j) * sp.eye(16)
    return gamma


def setup():
    gamma = gamma_matrix()
    plane = [gamma[2 * p] * gamma[2 * p + 1] for p in range(3)]
    structure = (sum(plane, sp.zeros(16)) + plane[0] * plane[1] * plane[2]) / 2
    assert structure * structure == -sp.eye(16)
    covariance = sp.kronecker_product(sp.eye(3), (sp.eye(16) + sp.I * structure) / 2)
    epsilon = [sp.Matrix(3, 3, lambda b, c: sp.LeviCivita(a, b, c)) for a in range(3)]
    # Physical h=iM is sqrt(2) times this basis.
    basis = [[sp.I * sp.kronecker_product(epsilon[a], gamma[i])
              for a in range(3)] for i in range(9)]
    return covariance, basis


def fourth_moment(covariance, basis, coordinate):
    h = sum((value * basis[i][a] for (i, a), value in coordinate.items()), sp.zeros(48))
    h2, v = h * h, covariance * h
    h3, h4 = h2 * h, h2 * h2
    second_cumulant = sp.simplify(sp.trace(covariance * h2 - v * v) / 2)
    fourth_cumulant = sp.simplify(sp.trace(
        covariance * h4 - 4 * v * covariance * h3
        - 3 * covariance * h2 * covariance * h2
        + 12 * v * v * covariance * h2 - 6 * v * v * v * v) / 2)
    # B=sqrt(2) B_0, and the mean vanishes.
    return 2 * second_cumulant, 4 * fourth_cumulant, 4 * (fourth_cumulant + 3 * second_cumulant**2)


def invariant(coordinate):
    x = sp.Matrix(9, 3, lambda i, a: coordinate.get((i, a), 0))
    active, passive = x[:6, :], x[6:, :]
    p, r = active.T * active, passive.T * passive
    q = sum((x[2 * j, :].T * x[2 * j + 1, :]
             - x[2 * j + 1, :].T * x[2 * j, :] for j in range(3)), sp.zeros(3))
    t, s = sp.trace(p), sp.trace(r)
    return [t**2, sp.trace(p * p), sp.trace(q * q), t * s, sp.trace(p * r)]


def main():
    covariance, basis = setup()
    coordinate = [dict.fromkeys(point, 1) for point in [
        [(0, 0)], [(0, 0), (2, 1)], [(0, 0), (1, 1)],
        [(0, 0), (6, 1)], [(0, 0), (6, 0)]]]
    row = [invariant(x) for x in coordinate]
    moment = [fourth_moment(covariance, basis, x) for x in coordinate]
    coefficient = sp.Matrix(row).inv() * sp.Matrix([m[2] for m in moment])
    assert coefficient == sp.Matrix([184, -24, 24, 16, 48])
    print(json.dumps({
        'invariant_order': ['T^2', 'tr(P^2)', 'tr(Q^2)', 'T*S', 'tr(P*R)'],
        'coefficient': [str(k) for k in coefficient],
        'point': [{'coordinate': [[i + 1, a + 1, value] for (i, a), value in x.items()],
                   'invariant': [str(k) for k in v], 'mu2_kappa4_mu4': [str(k) for k in m]}
                  for x, v, m in zip(coordinate, row, moment)],
        'laplacian_mu4': '14144*T+1152*S',
        'derivative_square': '4768*T+576*S',
        'arithmetic': 'exact SymPy rational and Gaussian rational',
    }, indent=2))


if __name__ == '__main__':
    main()
