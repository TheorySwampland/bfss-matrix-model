"""SU(3) binary fermion normalization and one-loop radial integrals.

Run with: uv run --with sympy python one-loop-fermion-normalization.py

The Clifford calculation uses the actual 64 slow real fermions, with
theta_A**2 = 1/2. It requires only word signs, not a 2**32 matrix model.
All printed coefficients have their displayed powers of d removed.
"""

import sympy as sp


k, d = sp.symbols("k d", real=True, positive=True)
integrals = {
    "int (k^2+d^2)^-2": sp.integrate(
        1 / (k**2 + d**2) ** 2, (k, -sp.oo, sp.oo)
    ) / (2 * sp.pi),
    "int d^2 (k^2+d^2)^-3": sp.integrate(
        d**2 / (k**2 + d**2) ** 3, (k, -sp.oo, sp.oo)
    ) / (2 * sp.pi),
    "int k^2 (k^2+d^2)^-3": sp.integrate(
        k**2 / (k**2 + d**2) ** 3, (k, -sp.oo, sp.oo)
    ) / (2 * sp.pi),
}
for name, value in integrals.items():
    print(name, "=", sp.simplify(value))

weights = [sp.Integer(a) for a in (1, 1, 1, 3) for _ in range(16)]
metric = sum(weights) / 2
print("Real slow fermion count:", len(weights))
print("Leading graph metric times d^3:", metric)

# D* theta_b D = -sum_a a_a theta_a theta_b theta_a / d^3.
# The triple word equals +theta_b/2 for a=b and -theta_b/2 otherwise.
compressed = [
    sp.simplify(
        -sum(a * (sp.Rational(1, 2) if index == b else -sp.Rational(1, 2))
             for index, a in enumerate(weights))
        - metric
    )
    for b in range(64)
]
print("Normalized single-fermion coefficient times d^3 by color:",
      [compressed[16 * q] for q in range(4)])
assert metric == 48
assert compressed == [-a for a in weights]

transverse = -8 * integrals["int (k^2+d^2)^-2"]
parallel_fermion = 8 * (
    integrals["int d^2 (k^2+d^2)^-3"]
    - integrals["int k^2 (k^2+d^2)^-3"]
)
parallel_boson = -16 * integrals["int d^2 (k^2+d^2)^-3"]
print("Transverse B insertion coefficient times d^3:",
      sp.simplify(d**3 * transverse))
print("Parallel B insertion coefficient, fermion and boson pieces:",
      sp.simplify(d**3 * parallel_fermion),
      sp.simplify(d**3 * parallel_boson))
assert sp.simplify(transverse - parallel_fermion - parallel_boson) == 0

print("Canonical fermion kinetic coefficients Z = 1 + (2,2,2,6)/d^3")
print("Endpoint graph normalization N = (J+D)(1 - 24/d^3) through d^-3")
