"""New batch-045 pure active-spin-one periodic-cell coefficient.

Run with: uv run --with sympy python <this-file>
This computes the previously unevaluated pure-a coefficient; it does not rerun
the established mixed a^2 b^2 certificate.
"""

import sympy as s
from itertools import permutations


def comm(x, y):
    return x * y - y * x


def expand_matrix(x):
    return x.applyfunc(s.expand)


def inner(x, y):
    return s.expand(sum(s.trace(xi * yi) for xi, yi in zip(x, y)))


def is_zero(x):
    return all(s.expand(entry) == 0 for matrix in x for entry in matrix)


T = [s.Matrix(3, 3, lambda j, k: -s.I * s.LeviCivita(i, j, k))
     for i in range(3)]
v = s.symbols("v0:3", real=True)
v2 = sum(vi**2 for vi in v)
A = [s.Matrix(3, 3, lambda j, k:
              int(i == j) * v[k] + int(i == k) * v[j]
              - s.Rational(2, 3) * int(j == k) * v[i])
     for i in range(3)]


def quadratic_source(z):
    return [expand_matrix(sum((
        comm(z[j], comm(z[j], T[i]))
        + comm(z[j], comm(T[j], z[i]))
        + comm(T[j], comm(z[j], z[i]))
        for j in range(3)), s.zeros(3))) for i in range(3)]


def hessian(z):
    return [expand_matrix(sum((
        comm(z[j], comm(T[j], T[i]))
        + comm(T[j], comm(z[j], T[i]))
        + comm(T[j], comm(T[j], z[i]))
        for j in range(3)), s.zeros(3))) for i in range(3)]


D = quadratic_source(A)
M = s.Matrix(3, 3, lambda i, j: s.expand(s.trace(D[i] * T[j]) / 2))
expected_M = 15 * v2 * s.eye(3) - 5 * s.Matrix(v) * s.Matrix(v).T
assert expand_matrix(M - expected_M) == s.zeros(3)
Dr = [s.Rational(40, 3) * v2 * ti for ti in T]
Ds = [expand_matrix(di - dri) for di, dri in zip(D, Dr)]
assert is_zero([hi - 6 * ri for hi, ri in zip(hessian(Dr), Dr)])
assert is_zero(hessian(Ds))
assert inner(Dr, Ds) == 0

norm_a = inner(A, A)
norm_r = inner(Dr, Dr)
norm_s = inner(Ds, Ds)
bare = s.expand(-sum(s.trace(comm(A[i], A[j])**2) / 2
                    for i in range(3) for j in range(i + 1, 3)))
assert s.expand(norm_a - s.Rational(20, 3) * v2) == 0
assert s.expand(norm_r - s.Rational(3200, 3) * v2**2) == 0
assert s.expand(norm_s - s.Rational(100, 3) * v2**2) == 0
assert s.expand(bare - 9 * v2**2) == 0

q = s.symbols("q", real=True)
mu = s.symbols("mu", positive=True)


def jacobi(f, lam):
    return s.expand(-(1 - q**4) * s.diff(f, q, 2)
                    + 2 * q**3 * s.diff(f, q) - lam * q**2 * f)


def moment(power):
    if power % 2:
        return s.S.Zero
    if power == 0:
        return s.S.One
    if power == 2:
        return mu
    return s.Rational(power - 3, power - 1) * moment(power - 4)


def average(f):
    return s.expand(sum(coefficient * moment(power[0])
                        for power, coefficient in s.Poly(f, q).terms()))


forcing = q**3 - q**7
f0 = q / 6 - q**5 / 30
f6 = -(q + q**5) / 24
assert jacobi(f0, 0) == forcing
assert jacobi(f6, 6) == forcing
m0 = average(forcing * f0)
m6 = average(forcing * f6)
mbare = average(q**4 * (1 - q**4)**2)
assert (m0, m6, mbare) == (s.Rational(10, 693),
                          -s.Rational(4, 693), s.Rational(4, 77))

# The removed charge vanishes by time parity.  The source and response have
# time parity + at the turning point, while X0' and every xi X0' have parity -.
# The bare charge vanishes pointwise since (A, xi A)=0 for skew xi.
charge = s.S.Zero
effective = s.expand(mbare * bare + (m0 * norm_s + m6 * norm_r) / 2 + charge)
assert s.expand(effective + s.Rational(64, 27) * v2**2) == 0
assert s.expand(effective + s.Rational(4, 75) * norm_a**2) == 0

print("Quadratic source coefficient matrix:", M)
print("Profile norm:", s.factor(norm_a))
print("Bare potential:", s.factor(bare))
print("Source shear norm squared:", s.factor(norm_s))
print("Source radial norm squared:", s.factor(norm_r))
print("Green averages:", m0, m6)
print("Bare time average:", mbare)
print("Removed-charge contribution:", charge)
print("Complete pure-a quartic:", s.factor(effective))
print("Mass-one coefficient:", -s.Rational(4, 75))

# New extension: the complete mixed c^2 a^2 coefficient.  This uses all seven
# spin-three and all three spin-one parameters, not a tetrahedral test alone.
z = s.symbols("c0:7", real=True)
c0, c1, c2, c3, c4, c5, c6 = z
tensor = {
    (0, 0, 0): c0, (0, 0, 1): c1, (0, 0, 2): c2,
    (0, 1, 1): c3, (0, 1, 2): c4, (1, 1, 1): c5,
    (1, 1, 2): c6, (0, 2, 2): -c0 - c3,
    (1, 2, 2): -c1 - c5, (2, 2, 2): -c2 - c6,
}
tensor = {permuted: value for key, value in tensor.items()
          for permuted in permutations(key)}
C = [s.Matrix(3, 3, lambda j, k: tensor[i, j, k]) for i in range(3)]
DC = quadratic_source(C)
Dsum = quadratic_source([ci + ai for ci, ai in zip(C, A)])
DCA = [expand_matrix(total - dc - da)
       for total, dc, da in zip(Dsum, DC, D)]
assert is_zero(DCA)
nc = inner(C, C)
Qc = s.Matrix(3, 3, lambda i, j: s.expand(s.trace(C[i] * C[j])))
directional = s.expand((s.Matrix(v).T * Qc * s.Matrix(v))[0])
bare_ca = s.expand(-sum(
    s.trace(comm(C[i], C[j]) * comm(A[i], A[j]))
    + s.trace((comm(C[i], A[j]) + comm(A[i], C[j]))**2) / 2
    for i in range(3) for j in range(i + 1, 3)))
assert s.expand(bare_ca + nc * v2 + directional) == 0

Dcr = [nc * ti / 3 for ti in T]
Dcs = [expand_matrix(dc - dcr) for dc, dcr in zip(DC, Dcr)]
assert s.expand(inner(Dcs, Ds) - 50 * (directional - nc * v2 / 3)) == 0
assert s.expand(inner(Dcr, Dr) - s.Rational(80, 3) * nc * v2) == 0
mixed_s = average(q**3 * f0)
mixed_r = average(q**3 * f6)
mixed_bare = average(q**4 * (1 - q**4))
assert (mixed_s, mixed_r, mixed_bare) == (
    s.Rational(1, 21), -s.Rational(1, 42), s.Rational(2, 21))
mixed = s.expand(mixed_bare * bare_ca
                 + mixed_s * inner(Dcs, Ds) + mixed_r * inner(Dcr, Dr))
assert s.expand(mixed - s.Rational(16, 21)
                * (3 * directional - 2 * nc * v2)) == 0

metric_c = s.hessian(nc, z) / 2
metric_slice = s.hessian(Qc[2, 2], z) / 2
slice_spectrum = (metric_c.inv() * metric_slice).eigenvals()
assert slice_spectrum == {s.S.Zero: 2, s.Rational(1, 3): 2,
                          s.Rational(8, 15): 2, s.Rational(3, 5): 1}
print("Mixed source Dca identically zero:", is_zero(DCA))
print("Mixed bare coefficient: -||c||^2 |v|^2 - v^T Qc v")
print("Mixed Green averages:", mixed_s, mixed_r)
print("Complete mixed coefficient: (16/21)(3 v^T Qc v - 2 ||c||^2 |v|^2)")
print("Mass-one mixed coefficient: (4/35)(3 a^T Qc a - 2 ||c||^2 ||a||^2)")
print("Directional Q eigenvalue / norm:", slice_spectrum)
print("Mass-one mixed upper bound: -(4/175)||c||^2 ||a||^2")

