"""Exact SU(3) color coefficient for the transverse Yukawa variance.

The Clifford and Gaussian contractions are performed analytically in the
companion note. This script computes only the new finite color identities.
"""

import sympy as sp


def matrix_unit(row, column):
    result = sp.zeros(3)
    result[row, column] = 1
    return result


def commutator(left, right):
    return left * right - right * left


def symmetric_pair(row, column):
    return (matrix_unit(row, column) + matrix_unit(column, row)) / sp.sqrt(2)


def antisymmetric_pair(row, column):
    return -sp.I * (matrix_unit(row, column) - matrix_unit(column, row)) / sp.sqrt(2)


neutral = [
    symmetric_pair(0, 1),
    antisymmetric_pair(0, 1),
    sp.diag(1, -1, 0) / sp.sqrt(2),
    sp.diag(1, 1, -2) / sp.sqrt(6),
]
charged = [
    symmetric_pair(0, 2),
    antisymmetric_pair(0, 2),
    symmetric_pair(1, 2),
    antisymmetric_pair(1, 2),
]
separation = sp.diag(1, 1, -2) / sp.sqrt(3)


def restricted_matrix(operation):
    return sp.simplify(
        sp.Matrix(
            [
                [sp.trace(left * operation(right)) for right in neutral]
                for left in neutral
            ]
        )
    )


color_square = restricted_matrix(
    lambda value: sum(
        (commutator(generator, commutator(generator, value)) for generator in charged),
        sp.zeros(3),
    )
)
polarized_color = restricted_matrix(
    lambda value: sum(
        (
            commutator(
                generator,
                commutator(separation / sp.sqrt(3), commutator(generator, value)),
            )
            for generator in charged
        ),
        sp.zeros(3),
    )
)

assert color_square == sp.diag(2, 2, 2, 6)
assert polarized_color == sp.zeros(4)
trace_sum = 8 * 16 * sp.trace(color_square)
variance_numerator = trace_sum / 8
dressing_squared_numerator = variance_numerator / 4
schur_numerator = -variance_numerator / 2

print("Neutral color order: S12, A12, D, E (all trace norm one)")
print("Sum of transverse-color adjoint squares on the neutral color space:")
print(color_square)
print("Polarized color contraction N sum(ad(t) ad(E/sqrt(3)) ad(t)) N:")
print(polarized_color)
print(f"Eight transverse spatial directions, sixteen spin components: trace = {trace_sum}")
print(f"Vacuum Yukawa variance = {variance_numerator}/m")
print(f"First massive dressing norm squared = {dressing_squared_numerator}/m^3")
print(f"Isolated second-order Yukawa Schur term = {schur_numerator}/m^2")
