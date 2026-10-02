"""Exact finite audit of the joint harmonic generator identities.

Run with: uv run --with sympy <path>

The test uses n = r = 2 and bidegree (1, 1). It verifies the number
and pair formulas on the complete harmonic kernel and verifies that
their unrestricted versions fail. It does not test a physical recovery map.
An additional rectangular-color example saturates the CP norm improvement.
"""

import sympy as sp


def main():
    imaginary = sp.I
    root_two = sp.sqrt(2)
    basis = [
        sp.eye(2) / root_two,
        sp.Matrix([[0, 1], [1, 0]]) / root_two,
        sp.Matrix([[0, -imaginary], [imaginary, 0]]) / root_two,
        sp.diag(1, -1) / root_two,
    ]
    coefficient = [
        sp.Matrix(
            [[2, 1 + 2 * imaginary], [1 - 2 * imaginary, -1]]
        ),
        sp.Matrix([[0, 2 - imaginary], [2 + imaginary, 3]]),
    ]
    tensor = sp.kronecker_product
    identity_two = sp.eye(2)
    identity_four = sp.eye(4)

    def passive(matrix):
        return tensor(matrix, identity_four) - tensor(
            identity_four, matrix.T
        )

    def psi(matrix):
        return sum(
            (item * matrix * item for item in coefficient), sp.zeros(2)
        )

    color_a = [
        tensor(tensor(item, identity_two), identity_four)
        for item in basis
    ]
    color_b = [
        tensor(identity_four, tensor(item.T, identity_two))
        for item in basis
    ]
    covariance = sp.Matrix(
        4, 4, lambda u, v: sp.trace(basis[u] * psi(basis[v]))
    )
    square_sum = psi(identity_two)
    linear_contraction = sum(
        (sp.trace(item) * item for item in coefficient), sp.zeros(2)
    )
    linear_matrix = 2 * square_sum - linear_contraction

    # The exact adjoint-flavor Haar covariance is the average over an
    # orthonormal traceless Hermitian basis divided by r**2 - 1.
    direct = sum(
        (
            passive(tensor(item, flavor)) ** 2
            for item in coefficient
            for flavor in basis[1:]
        ),
        sp.zeros(16),
    ) / 3
    formula = sum(
        (
            covariance[u, v]
            * (color_a[u] * color_a[v] + color_b[u] * color_b[v])
            for u in range(4)
            for v in range(4)
        ),
        sp.zeros(16),
    )
    formula -= sum(
        (passive(tensor(item, identity_two)) ** 2 for item in coefficient),
        sp.zeros(16),
    ) / 2
    formula += tensor(
        tensor(linear_matrix, identity_two), identity_four
    ) + tensor(identity_four, tensor(linear_matrix.T, identity_two))
    formula /= 3

    # Q maps a (1, 1) vector to its four color-pair flavor contractions.
    contraction = sp.zeros(4, 16)
    for color_i in range(2):
        for color_j in range(2):
            for flavor in range(2):
                contraction[
                    2 * color_i + color_j,
                    (2 * color_i + flavor) * 4 + 2 * color_j + flavor,
                ] = 1
    harmonic = sp.eye(16) - contraction.T * contraction / 2
    assert harmonic.rank() == 12
    assert harmonic**2 == harmonic
    difference = (direct - formula).applyfunc(sp.simplify)
    assert (harmonic * difference * harmonic).applyfunc(sp.simplify) == (
        sp.zeros(16)
    )
    assert difference != sp.zeros(16)

    def pair_annihilator(matrix):
        return sp.Matrix(
            1, 16, lambda _, column: matrix[column % 4, column // 4]
        )

    pair_direct = sum(
        (
            pair_annihilator(tensor(item, flavor)).H
            * pair_annihilator(tensor(item, flavor))
            for item in coefficient
            for flavor in basis[1:]
        ),
        sp.zeros(16),
    ) / 3
    pair_formula = sum(
        (
            covariance[u, v] * color_a[u] * color_b[v]
            for u in range(4)
            for v in range(4)
        ),
        sp.zeros(16),
    ) / 3
    pair_difference = (pair_direct - pair_formula).applyfunc(sp.simplify)
    assert (
        harmonic * pair_difference * harmonic
    ).applyfunc(sp.simplify) == sp.zeros(16)
    assert pair_difference != sp.zeros(16)

    contracted_covariance = sum(
        (
            covariance[u, v] * basis[u] * basis[v]
            for u in range(4)
            for v in range(4)
        ),
        sp.zeros(2),
    )
    assert (
        contracted_covariance - linear_contraction
    ).applyfunc(sp.simplify) == sp.zeros(2)

    # A one-dimensional P block and two-dimensional Q block give
    # b_P = 2, b_Q = 1, lambda = sqrt(2), while ||Psi(I)|| = 2.
    color_off_diagonal = [
        sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
    ]
    superoperator = sum(
        (tensor(item, item) for item in color_off_diagonal), sp.zeros(9)
    )
    assert (superoperator**2).eigenvals() == {0: 3, 1: 4, 2: 2}
    off_diagonal_square = sum(
        (item**2 for item in color_off_diagonal), sp.zeros(3)
    )
    assert off_diagonal_square == sp.diag(2, 1, 1)
    assert sp.trace(off_diagonal_square**2) == 6
    assert all(sp.trace(item) == 0 for item in color_off_diagonal)
    print(
        "PASS: exact joint-number and pair-annihilation formulas on the "
        "complete 12-dimensional harmonic kernel; unrestricted equalities "
        "fail; linear contraction is exact; off-diagonal CP improvement "
        "is saturated."
    )


if __name__ == "__main__":
    main()
