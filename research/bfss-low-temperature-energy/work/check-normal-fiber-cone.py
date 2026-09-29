"""Exact finite-matrix certificate for normal-fiber-cone-obstruction.md.

Run with: uv run --with sympy work/check-normal-fiber-cone.py
"""

import sympy as sp


def commutator(a, b):
    return a * b - b * a


def inner(a, b):
    return sp.simplify(sp.trace(a.conjugate().T * b))


def gram(vectors):
    return sp.Matrix([[inner(a, b) for b in vectors] for a in vectors])


sqrt = sp.sqrt
d = [sp.diag(-1, 1, 0), sp.diag(-1, -1, 2) / sqrt(3)]
y = [
    sp.Matrix([[0, 0, -2], [0, 0, -2], [-2, -2, 0]]),
    sp.Matrix([[0, 4, 2], [4, 0, -2], [2, -2, 0]]) / sqrt(3),
]
x = [d[i] + y[i] for i in range(2)]
assert commutator(*x) == sp.zeros(3)
assert sp.simplify(x[1] - (x[0] ** 2 - 6 * sp.eye(3)) / sqrt(3)) == sp.zeros(3)
assert x[0].eigenvals() == {-3: 1, 0: 1, 3: 1}
assert sum(inner(a, a) for a in d) == 4
assert sum(inner(a, a) for a in x) == 36
assert sp.Matrix([[inner(d[i], x[j]) / 6 for j in range(2)] for i in range(2)]) == sp.eye(2) / 3

roots = [(0, 1), (0, 2), (1, 2)]
normals = [(0, -1), (sqrt(3) / 2, -sp.Rational(1, 2)), (sqrt(3) / 2, sp.Rational(1, 2))]
real_basis, imag_basis = [], []
for (a, b), p in zip(roots, normals):
    gap = [d[i][a, a] - d[i][b, b] for i in range(2)]
    assert sp.simplify(sum(gap[i] * y[i][a, b] for i in range(2))) == 0
    assert sp.simplify(sum(gap[i] * p[i] for i in range(2))) == 0
    assert sum(g**2 for g in gap) == 4
    e = sp.zeros(3)
    e[a, b] = 1
    real_basis.append((e + e.T) / sqrt(2))
    imag_basis.append(sp.I * (e - e.T) / sqrt(2))

planar_real = [commutator(x[0], p[1] * b) - commutator(x[1], p[0] * b) for p, b in zip(normals, real_basis)]
planar_imag = [commutator(x[0], p[1] * b) - commutator(x[1], p[0] * b) for p, b in zip(normals, imag_basis)]
g_real, g_imag = gram(planar_real), gram(planar_imag)
assert g_real == 16 * sp.eye(3) - 4 * sp.ones(3)
v = sp.Matrix([1, -1, 1])
assert g_imag == 12 * v * v.T
assert all(inner(a, b) == 0 for a in planar_real for b in planar_imag)

color_basis = real_basis + imag_basis
g_transverse = sp.Matrix([
    [sum(inner(commutator(a, b), commutator(a, c)) for a in x) for c in color_basis]
    for b in color_basis
])
assert g_transverse.eigenvals() == {4: 2, 36: 4}
counts = {}
for matrix, copies in [(g_real, 1), (g_imag, 1), (g_transverse, 7)]:
    for eigenvalue, multiplicity in matrix.eigenvals().items():
        frequency = sqrt(eigenvalue)
        counts[frequency] = counts.get(frequency, 0) + copies * multiplicity
assert counts == {0: 2, 2: 15, 4: 2, 6: 29}
assert sum(counts.values()) == 48
zero_point = sum(frequency * count for frequency, count in counts.items()) / 2
assert zero_point == 106
print("PASS: exact normality, commuting configuration, Cartan overlap, all 48 Hessian frequencies, and zero-point coefficient 106.")
