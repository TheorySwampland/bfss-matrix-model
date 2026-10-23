"""New finite-color velocity incidence and an exact sign-changing example.

Run: uv run --with sympy python su2-one-loop-velocity-quadrupole.py
No previous Floquet, Green, trajectory, or static coercivity calculation runs.
"""

import json

import sympy as sp


e = sp.Matrix(sp.symbols("e1:10", real=True))
v = sp.Matrix(sp.symbols("v1:10", real=True))
b = sp.Matrix(sp.symbols("b1:4", real=True))
eps = sp.symbols("eps")
electric = v + eps * e
b2 = (b.T * b)[0]
e2 = (e.T * e)[0]
v2 = (v.T * v)[0]
parallel_dot = sum(b[i] * electric[i] for i in range(3))
outside_squared = sum(electric[i] ** 2 for i in range(3, 9))

# Use the already derived simple-magnetic Lorentz identity, and compute
# its NEW two-color/two-identity coefficient with all nine velocities.
lorentz = (eps**2 * b2 - (electric.T * electric)[0]) ** 2 + 4 * (
    eps**2 * parallel_dot**2 + eps**2 * b2 * outside_squared
)
mixed = sp.expand(lorentz).coeff(eps, 2)
interior_contraction = (
    b2 * sum(v[i] ** 2 for i in range(3))
    - sum(b[i] * v[i] for i in range(3)) ** 2
)
expected_mixed = (
    2 * v2 * (e2 + b2) + 4 * (e.T * v)[0] ** 2
    - 4 * interior_contraction
)
assert sp.expand(mixed - expected_mixed) == 0
assert sp.expand(lorentz).coeff(eps, 0) == sp.expand(v2**2)

# Verify the complete nine-dimensional magnetic-stress identity.
X = sp.Matrix(9, 3, sp.symbols("x0:27", real=True))
G = X.T * X
stress = sp.zeros(9)
for a, c in [(1, 2), (2, 0), (0, 1)]:
    two_form = -2 * (X[:, a] * X[:, c].T - X[:, c] * X[:, a].T)
    stress += two_form * two_form.T
stress_expected = 4 * X * (sp.trace(G) * sp.eye(3) - G) * X.T
assert all(sp.expand(entry) == 0 for entry in stress - stress_expected)
acceleration = -4 * X * (sp.trace(G) * sp.eye(3) - G)
assert all(sp.expand(entry) == 0 for entry in acceleration * X.T + stress)

# Direct Minkowski contraction, not a substituted positivity bound, for
# B1=a*sigma1, B2=a*sigma2, B3=c*sigma3, zero child velocity, v along 3.
a, c, speed = sp.symbols("a c speed", real=True)
n = sp.symbols("n1:4")
field = sp.zeros(4)
field[0, 3] = speed
field[1, 2] = -2 * a**2 * n[2]
field[2, 3] = -2 * a * c * n[0]
field[3, 1] = -2 * a * c * n[1]
field -= field.T
metric = sp.diag(-1, 1, 1, 1)
matrix = metric * field
contract = sum(
    metric[i, i] * metric[j, j] * field[i, j] ** 2
    for i in range(4) for j in range(4)
)
polynomial = sp.expand(sp.trace(matrix**4) - contract**2 / 4)


def symmetrized_pauli_trace(exponent):
    degree = sum(exponent)
    if degree == 0:
        return sp.Integer(2)
    if any(power % 2 for power in exponent):
        return sp.Integer(0)
    if degree == 2 or 4 in exponent:
        return sp.Integer(2)
    assert degree == 4 and sorted(exponent) == [0, 2, 2]
    return sp.Rational(2, 3)


tensor = sp.expand(sum(
    coefficient * symmetrized_pauli_trace(exponent)
    for exponent, coefficient in sp.Poly(polynomial, n).terms()
))
t = 4 * a**2 * c**2
u = 4 * a**4
family = 2 * (speed**2 - (2 * t - u)) ** 2 + sp.Rational(8, 3) * t * (4 * u - t)
assert sp.expand(tensor - family) == 0
energy = 2 * t + u
example = {a: sp.Rational(1, 4), c: 2, speed: sp.sqrt(127) / 8}
assert energy.subs(example) == sp.Rational(129, 64)
assert tensor.subs(example) == -sp.Rational(5, 2)
assert tensor.subs(speed, 0).subs(example) == sp.Rational(11009, 2048)

print(json.dumps({
    "scope": "Bosonic first-loop coefficient; instantaneous and frozen-parameter time average distinguished",
    "sympy_version": sp.__version__,
    "new_checks": ["Nine-direction mixed velocity coefficient",
                   "Nine-direction magnetic stress identity",
                   "Exact child acceleration incidence",
                   "Direct finite-color sign-changing family contraction"],
    "full_coefficient": "I_c+4*H_c*|v|^2+8*v.T*(P*P.T-L_B)*v+2*|v|^4",
    "quadrupole_identity": "Q=X*X.T; Qddot=2*(P*P.T-L_B)",
    "family_coefficient": str(sp.factor(tensor)),
    "family_completed_square": "2*(speed^2-(2*t-u))^2+(8/3)*t*(4*u-t)",
    "example": {"a": "1/4", "c": "2", "speed_squared": "127/64",
                "child_energy": "129/64", "static_coefficient": "11009/2048",
                "full_coefficient": "-5/2", "potential_times_m7": "75/32",
                "gauss": "P=0, so X.T*P=P.T*X exactly"},
    "low_velocity_bound": "|v|^2<=H_c/12 implies I(v)>=H_c^2/9",
    "averaging_condition": "constant v and (Qdot(T)-Qdot(0))/T -> 0; denominator frozen",
    "all_assertions_passed": True,
}, indent=2, sort_keys=True))
