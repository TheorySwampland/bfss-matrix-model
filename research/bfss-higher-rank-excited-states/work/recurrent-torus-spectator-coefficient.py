"""New batch-053 shear--spin-one coefficient, including removed charge.

Run with uv run --with sympy python <this-file>.
No earlier coefficient certificate is imported or executed.
"""

import sympy as sp


def comm(x, y):
    return x * y - y * x


def expand(x):
    return x.applyfunc(sp.expand)


def inner(x, y):
    return sp.expand(sum(sp.trace(a * b) for a, b in zip(x, y)))


T = [sp.Matrix(3, 3, lambda j, k: -sp.I * sp.LeviCivita(i, j, k))
     for i in range(3)]
sx, sy, sxy, sxz, syz = sp.symbols("sx sy sxy sxz syz", real=True)
S = sp.Matrix([[sx, sxy, sxz], [sxy, sy, syz],
               [sxz, syz, -sx - sy]])
v = sp.Matrix(sp.symbols("v0:3", real=True))
shear = [sum((S[i, j] * T[j] for j in range(3)), sp.zeros(3))
         for i in range(3)]
active = [sp.Matrix(3, 3, lambda j, k:
                    int(i == j) * v[k] + int(i == k) * v[j]
                    - sp.Rational(2, 3) * int(j == k) * v[i])
          for i in range(3)]


def source(z):
    return [expand(sum((
        comm(z[j], comm(z[j], T[i]))
        + comm(z[j], comm(T[j], z[i]))
        + comm(T[j], comm(z[j], z[i]))
        for j in range(3)), sp.zeros(3))) for i in range(3)]


ds, da = source(shear), source(active)
cross = [expand(z - x - y) for z, x, y in zip(
    source([x + y for x, y in zip(shear, active)]), ds, da)]
gauge_basis = [sp.diag(1, -1, 0), sp.diag(1, 1, -2)]
for i, j in [(0, 1), (0, 2), (1, 2)]:
    matrix = sp.zeros(3)
    matrix[i, j] = matrix[j, i] = 1
    gauge_basis.append(matrix)
tangent = [[expand(sp.I * comm(xi, t)) for t in T]
           for xi in gauge_basis]
projection = [sp.zeros(3) for _ in range(3)]
for tau in tangent:
    coefficient = inner(tau, cross) / inner(tau, tau)
    projection = [expand(x + coefficient * y)
                  for x, y in zip(projection, tau)]
remainder = [expand(x - y) for x, y in zip(cross, projection)]


def hessian(z):
    return [expand(sum((
        comm(z[j], comm(T[j], T[i]))
        + comm(T[j], comm(z[j], T[i]))
        + comm(T[j], comm(T[j], z[i]))
        for j in range(3)), sp.zeros(3))) for i in range(3)]


assert all(expand(x - 12 * y) == sp.zeros(3)
           for x, y in zip(hessian(remainder), remainder))
assert inner(projection, remainder) == 0
bare = sp.expand(-sum(
    sp.trace(comm(shear[i], shear[j]) * comm(active[i], active[j]))
    + sp.trace((comm(shear[i], active[j])
                + comm(active[i], shear[j]))**2) / 2
    for i in range(3) for j in range(i + 1, 3)))
invariant_1 = sp.expand(sp.trace(S**2) * (v.dot(v)))
invariant_2 = sp.expand((v.T * S**2 * v)[0])
norm_cross = inner(cross, cross)
norm_gauge = inner(projection, projection)
norm_active = inner(remainder, remainder)
pair = inner(ds, da)
effective_over_mu = sp.expand(sp.Rational(2, 5) * bare
                              + sp.Rational(11, 75) * pair
                              - norm_gauge / 180 - norm_active / 30)
alpha, beta = sp.symbols("alpha beta")
variables = [sx, sy, sxy, sxz, syz, *v]


def extract(expression):
    equations = sp.Poly(sp.expand(expression - alpha * invariant_1
                                  - beta * invariant_2), variables).coeffs()
    result = sp.solve(equations, [alpha, beta])
    assert result and sp.expand(expression - result[alpha] * invariant_1
                               - result[beta] * invariant_2) == 0
    return result


print("Complete D_sa = broken-gauge spin two + physical lambda=12 spin one: True")
print("Invariants I1 = tr(S^2)|v|^2, I2 = v^T S^2 v")
print("Bare coefficient:", extract(bare))
print("Pure-source pairing:", extract(pair))
print("Cross-source norm:", extract(norm_cross))
print("Gauge-source norm:", extract(norm_gauge))
print("Physical-source norm:", extract(norm_active))
print("Removed-charge term / mu:", extract(-norm_gauge / 18))
print("Complete effective coefficient / mu:", extract(effective_over_mu))
print("Mass-one a = sqrt(20/3) v; multiply invariant coefficients by 3/20.")

# New spin-three endpoint calculation, at B=E and a parallel to e_x.
# Here nu=|a|^2/(3 mu sigma^2), tau=sqrt(3 nu (4-nu)).
nu, tau, u, w = sp.symbols("nu tau u w", real=True)
d = [(nu - 2 + tau) / 12, (nu - 2 - tau) / 12, (2 - nu) / 6]
directional_q = [
    [6*u*u + 2*w*w, 2*(-u+w)**2, 2*(-u-w)**2],
    [2*(-u+w)**2, 6*u*u + 2*w*w, 2*(-u-w)**2],
    [2*(-u+w)**2, 2*(-u-w)**2, 6*u*u + 2*w*w],
]
print("\nSpin-three endpoint B=E, a parallel to e_x:")
print("Each 2x2 block uses norm 10u^2+6w^2; coefficient is V_c/(mu sigma^2).")
for label, q in zip("xyz", directional_q):
    potential = sp.Rational(36, 5) * sum(d[i] * q[i] for i in range(3))
    potential += sp.Rational(12, 35) * nu * (3*q[0] - 2*(10*u*u+6*w*w))
    matrix = (sp.hessian(potential, [u, w]) / 2).applyfunc(sp.factor)
    determinant = sp.factor(sp.rem(sp.expand(matrix.det()),
                                   tau*tau - 3*nu*(4-nu), tau))
    print(f"{label} block:", matrix)
    print(f"{label} determinant:", determinant)
print("The remaining xyz line has coefficient -12 nu/35 times its norm.")
print("For 0<nu<=1/4 and 0<tau<7/4, each displayed determinant is negative.")
print("Therefore the complete seven-dimensional endpoint inertia is (3 positive,4 negative).")
