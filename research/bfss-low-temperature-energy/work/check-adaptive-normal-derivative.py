"""Exact finite certificate for adaptive-normal-derivative-obstruction.md.

Run from the repository root:
    uv run --with sympy==1.14.0 research/bfss-low-temperature-energy/work/check-adaptive-normal-derivative.py

The Gaussian metric formula is derived analytically in the source and review.
This script verifies the actual matrices, complete compression derivative, and
resulting metric asymptotic using exact symbolic arithmetic.
"""

import sympy as sp


R = sp.symbols("R", positive=True)
SQRT_TWO = sp.sqrt(2)


def assert_zero(expression):
    """Check a scalar or matrix identity without numerical substitution."""
    simplified = sp.simplify(expression)
    if isinstance(simplified, sp.MatrixBase):
        assert simplified == sp.zeros(*simplified.shape), simplified
    else:
        assert simplified == 0, simplified


def basis(spatial, color):
    """Unit vector with the source's one-based spatial and color indices."""
    vector = sp.zeros(36, 1)
    vector[4 * (spatial - 1) + color - 1] = 1
    return vector


A1 = sp.diag(R, 0, -2 * R, R)
A2 = sp.zeros(4)
A2[0, 1] = A2[1, 0] = 1
A3 = sp.zeros(4)
A3[1, 2] = A3[2, 1] = 1
corner = [A1, A2, A3] + [sp.zeros(4) for _ in range(6)]
for matrix in corner:
    assert_zero(matrix - matrix.H)
    assert_zero(sp.trace(matrix))

H = sp.diag(1, -1, 0, 0) / SQRT_TWO
assert_zero(sp.trace(H))
assert_zero(sp.trace(H.H * H) - 1)

L = sp.Matrix.vstack(*corner)
dL = sp.Matrix.vstack(
    *[H if spatial == 3 else sp.zeros(4) for spatial in range(9)]
)
G = sp.simplify(L.H * L)
assert_zero(G - sp.diag(R**2 + 1, 2, 4 * R**2 + 1, R**2))
assert_zero(dL.H * L + L.H * dL)
assert_zero(dL.H * dL - H**2)
assert_zero(sp.trace(G) - (6 * R**2 + 4))

C = sp.eye(4) + G
ambient_C = sp.diag(*[C for _ in range(9)])
normal_projection = sp.eye(36) - L * G.inv() * L.H
assert_zero(normal_projection**2 - normal_projection)
assert_zero(normal_projection.H - normal_projection)
assert_zero(normal_projection * L)

v = (basis(2, 1) - basis(3, 3)) / SQRT_TWO
w = basis(4, 2)
u = (basis(1, 1) - R * basis(2, 2)) / sp.sqrt(R**2 + 1)
a0 = basis(4, 1)
vectors = [v, w, u, a0]
eigenvalues = [
    (5 * R**2 + 4) / 2,
    sp.Integer(3),
    (4 * R**2 + 2) / (R**2 + 1),
    R**2 + 2,
]
small_frame = sp.Matrix.hstack(*vectors)
assert_zero(small_frame.H * small_frame - sp.eye(4))
for vector, eigenvalue in zip(vectors, eigenvalues):
    assert_zero(L.H * vector)
    assert_zero(normal_projection * ambient_C * vector - eigenvalue * vector)


def parallel_derivative(vector):
    return sp.simplify(-L * G.inv() * dL.H * vector)


assert_zero(parallel_derivative(v))
assert_zero(parallel_derivative(w) - L[:, 1] / (2 * SQRT_TWO))

# The ambient quadratic matrix has zero first derivative at this point.
# Both extrinsic terms of the normal covariant compression derivative remain.
normal_derivative = sp.simplify(
    -normal_projection * ambient_C * L * G.inv() * dL.H * normal_projection
    - normal_projection * dL * G.inv() * L.H * ambient_C * normal_projection
)
small_derivative = sp.simplify(small_frame.H * normal_derivative * small_frame)
main_entry = -3 * R**2 / 4
other_entry = -R * (R**2 - 1) / (SQRT_TWO * (R**2 + 1) ** sp.Rational(3, 2))
expected_derivative = sp.Matrix(
    [
        [0, main_entry, 0, 0],
        [main_entry, 0, 0, 0],
        [0, 0, 0, other_entry],
        [0, 0, other_entry, 0],
    ]
)
assert_zero(small_derivative - expected_derivative)
assert_zero(
    normal_derivative - small_frame * small_derivative * small_frame.H
)


def pair_metric(entry, first_eigenvalue, second_eigenvalue):
    """Contribution of both Hermitian off-diagonal entries to the metric."""
    denominator = (
        2
        * sp.sqrt(first_eigenvalue * second_eigenvalue)
        * (sp.sqrt(first_eigenvalue) + sp.sqrt(second_eigenvalue)) ** 2
    )
    return sp.simplify(entry**2 / denominator)


main_metric = pair_metric(main_entry, eigenvalues[0], eigenvalues[1])
other_metric = pair_metric(other_entry, eigenvalues[2], eigenvalues[3])
claimed_lower_bound = 9 * R**4 / (
    32 * sp.sqrt(3 * eigenvalues[0]) * (sp.sqrt(eigenvalues[0]) + sp.sqrt(3)) ** 2
)
assert_zero(main_metric - claimed_lower_bound)
leading_coefficient = sp.simplify(sp.limit(main_metric / R, R, sp.oo))
other_leading_coefficient = sp.simplify(sp.limit(other_metric * R**3, R, sp.oo))
assert_zero(leading_coefficient - 3 * sp.sqrt(30) / 400)
assert_zero(other_leading_coefficient - sp.Rational(1, 8))
assert_zero(sp.limit(other_metric / R, R, sp.oo))

print("G =", G)
print("Compression eigenvalues on [v, w, u, a0] =", eigenvalues)
print("Complete derivative on [v, w, u, a0] =", small_derivative)
print("Full Gaussian derivative norm squared / R limit =", leading_coefficient)
print("Additional pair contribution times R^3 limit =", other_leading_coefficient)
print("Corner radial trace =", sp.trace(G))
print("PASS: all exact finite-matrix and asymptotic assertions")
