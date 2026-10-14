"""Exact color contraction for the SU(3) binary Schur energy coefficient.

Run with: uv run --with sympy python threshold-yukawa-metric.py

The Hermitian color basis has trace norm one. This script checks only the
four-dimensional color contractions; the spin and oscillator contraction
is derived in positive-threshold-schur-coefficient.md.
"""

import sympy as sp


def matrix_unit(row: int, column: int) -> sp.Matrix:
    result = sp.zeros(3)
    result[row, column] = 1
    return result


e = matrix_unit
slow = [
    (e(0, 1) + e(1, 0)) / sp.sqrt(2),
    (-sp.I * e(0, 1) + sp.I * e(1, 0)) / sp.sqrt(2),
    (e(0, 0) - e(1, 1)) / sp.sqrt(2),
    sp.diag(1, 1, -2) / sp.sqrt(6),
]
fast = [
    (e(0, 2) + e(2, 0)) / sp.sqrt(2),
    (-sp.I * e(0, 2) + sp.I * e(2, 0)) / sp.sqrt(2),
    (e(1, 2) + e(2, 1)) / sp.sqrt(2),
    (-sp.I * e(1, 2) + sp.I * e(2, 1)) / sp.sqrt(2),
]
adjoint = [
    sp.Matrix(
        [
            [sp.simplify(sp.trace(a * (q * b - b * q) / sp.I)) for b in fast]
            for a in fast
        ]
    )
    for q in slow
]
frequency = sp.sqrt(sp.Rational(3, 2))
complex_structure = adjoint[-1] / frequency
gram = sp.Matrix([[-sp.trace(a * b) for b in adjoint] for a in adjoint])
imaginary_contraction = sp.Matrix(
    [
        [sp.simplify(sp.trace(a * b * complex_structure)) for b in adjoint]
        for a in adjoint
    ]
)

print("Color Gram:", gram)
print("Color Gram trace:", sp.trace(gram))
print("Complex structure squared:", complex_structure**2)
print("Imaginary covariance contraction:", imaginary_contraction)
print("Schur metric coefficient times frequency cubed:", 4 * sp.trace(gram))
