"""New true-normal homogeneous quartic coefficient, batch 091.

This computes the longitudinal/transverse specialization of the actual
normal Hessian. It does not rerun the fixed-affine batch-043 calculation.
"""

import sympy as sp


def root_coefficient(expression, inverse_mass, degree):
    series = sp.series(sp.sqrt(expression), inverse_mass, 0, degree + 1)
    return sp.simplify(series.removeO().coeff(inverse_mass, degree))


m, a, b, t = sp.symbols("m a b t", positive=True, real=True)
identity = sp.eye(2)
sigma_x = sp.Matrix([[0, 1], [1, 0]])
sigma_z = sp.diag(1, -1)
longitudinal = m * identity + a * sigma_z
transverse = b * sigma_x
gram = longitudinal**2 + transverse**2
curvature = longitudinal * transverse - transverse * longitudinal
ambient = sp.BlockMatrix(
    [[gram, 2 * curvature], [-2 * curvature, gram]]
).as_explicit()
normal = sp.BlockMatrix([[-longitudinal.inv() * transverse], [identity]])
normal = normal.as_explicit()
normal_gram = sp.simplify(normal.conjugate().T * normal)
normal_hessian = sp.simplify(normal.conjugate().T * ambient * normal)
active_squared = sp.simplify(normal_gram.inv() * normal_hessian)

assert active_squared[0, 1] == active_squared[1, 0] == 0
active = sp.simplify(sum(
    root_coefficient(value.subs(m, 1 / t), t, 3)
    for value in active_squared.diagonal()
))
inactive = sp.simplify(7 * sum(
    root_coefficient(value.subs(m, 1 / t), t, 3)
    for value in gram.diagonal()
))
boson = sp.simplify(active + inactive)
# The two-generator spin representation occurs eight times. Its absolute
# Dirac trace is 4 sqrt(m^2+b^2), for m large at fixed a,b.
fermion = -16 * root_coefficient(1 / t**2 + b**2, t, 3)
total = sp.simplify(boson + fermion)
curvature_norm_squared = sp.simplify(
    sp.trace(curvature.conjugate().T * curvature)
)

assert sp.simplify(active + 3 * a**2 * b**2 + b**4 / 4) == 0
assert sp.simplify(inactive - 7 * a**2 * b**2 + 7 * b**4 / 4) == 0
assert sp.simplify(total - curvature_norm_squared / 2) == 0
print("active normal boson coefficient:", active)
print("seven inactive spatial pairs:", inactive)
print("total normal boson coefficient:", boson)
print("fast fermion coefficient:", fermion)
print("combined coefficient:", total)
print("one half longitudinal curvature norm:", curvature_norm_squared / 2)
print("exact residual:", sp.simplify(total - curvature_norm_squared / 2))
