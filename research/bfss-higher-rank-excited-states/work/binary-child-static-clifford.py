"""Exact new quadratic-child static Clifford coefficient, batch 094.

Uses Taylor jets of the actual normal oscillator, Dirac polarization, full
neutral-Yukawa Sylvester equation, and physical gauge-square expectation.
No earlier coefficient script is imported or executed.
"""

import sympy as s


def sparse(matrix):
    return s.SparseMatrix(matrix)


def kron(left, right):
    return sparse(s.kronecker_product(left, right))


def zero(rows, columns=None):
    return s.MutableSparseMatrix(rows, rows if columns is None else columns, {})


def unit(row, column):
    matrix = zero(3)
    matrix[row, column] = 1
    return matrix


def sym(row, column):
    return (unit(row, column) + unit(column, row)) / s.sqrt(2)


def asym(row, column):
    return -s.I * (unit(row, column) - unit(column, row)) / s.sqrt(2)


def ad(generator, target, source):
    return sparse([
        [s.simplify(s.trace(a * (generator * b - b * generator))) for b in source]
        for a in target
    ])


local = [s.eye(2), s.Matrix([[0, 1], [1, 0]]), s.diag(1, -1), s.Matrix([[0, 1], [-1, 0]])]
triples = [(0, 0, 3), (0, 3, 1), (1, 3, 2), (2, 3, 2), (3, 0, 2), (3, 1, 1), (3, 2, 1)]
gamma = [kron(local[3], kron(kron(local[a], local[b]), local[c])) for a, b, c in triples]
gamma += [kron(local[1], s.eye(8)), kron(local[2], s.eye(8))]
neutral = [sym(0, 1), asym(0, 1), s.diag(1, -1, 0) / s.sqrt(2), s.diag(1, 1, -2) / s.sqrt(6)]
fast = [sym(0, 2), asym(0, 2), sym(1, 2), asym(1, 2)]
acol = [ad(t, fast, neutral) for t in fast]
gauge = [kron(s.eye(16), a) for a in acol]
vertices = [[kron(g, a) for a in acol] for g in gamma]
center = neutral[3] / s.sqrt(s.Rational(3, 2))
k0 = [zero(4) for _ in range(8)] + [-s.I * ad(center, fast, fast)]
l0 = sparse(s.Matrix.vstack(*k0))
u0 = sparse(s.Matrix.vstack(s.eye(32), s.zeros(4, 32)))
d0 = sum((kron(g, s.I * k) for g, k in zip(gamma, k0)), zero(64))
c0 = (s.eye(64) + d0) / 2


def mode_action(matrix, columns):
    result = [zero(64) for _ in range(32)]
    for (row, col), value in matrix.todok().items():
        result[row] += value * columns[col]
    return result


def normal_vertex(normal):
    result = [zero(64) for _ in range(32)]
    for (row, col), value in normal.todok().items():
        result[col] += value * vertices[row // 4][row % 4]
    return result


def child_coefficient(pattern):
    child = [zero(3) for _ in range(9)]
    for spatial, color in pattern:
        child[spatial] += s.sqrt(2) * neutral[color]
    k1 = [-s.I * ad(b, fast, fast) for b in child]
    l1 = sparse(s.Matrix.vstack(*k1))
    s1 = l0.T * l1 + l1.T * l0
    s2 = l1.T * l1
    p1 = -(l1 * l0.T + l0 * l1.T - l0 * s1 * l0.T)
    p2 = -(l1 * l1.T - l1 * s1 * l0.T - l0 * s1 * l1.T + l0 * (s1**2 - s2) * l0.T)
    t1 = sparse(p1 * u0)
    t2 = sparse(p2 * u0 - u0 * (u0.T * p2 * u0) / 2)
    m1 = kron(s.eye(8), s1)
    m2 = sparse(s.BlockMatrix([
        [(s2 if i == j else zero(4)) - 2 * (k1[i] * k1[j] - k1[j] * k1[i]) for j in range(8)]
        for i in range(8)
    ]).as_explicit())
    omega1 = sparse(m1 / 2)
    omega2 = sparse(m2 / 2 - m1**2 / 8)
    r1 = sparse(-m1 / 4)
    r2 = sparse(-m2 / 4 + 5 * m1**2 / 32)
    d1 = sum((kron(g, s.I * k) for g, k in zip(gamma, k1)), zero(64))
    n1 = sum((kron(g, ad(b, neutral, neutral)) for g, b in zip(gamma, child)), zero(64))
    f1 = d0 * d1 + d1 * d0
    f2 = d1**2
    abs1 = f1 / 2
    abs2 = f2 / 2 - f1**2 / 8
    c1 = (d1 - d0 * f1 / 2) / 2
    c2 = (d0 * (-f2 / 2 + 3 * f1**2 / 8) - d1 * f1 / 2) / 2
    v0, v1, v2 = [normal_vertex(t) for t in (u0, t1, t2)]
    r1v0, r1v1, r2v0 = mode_action(r1, v0), mode_action(r1, v1), mode_action(r2, v0)
    w0 = [v / s.sqrt(2) for v in v0]
    w1 = [(a + b) / s.sqrt(2) for a, b in zip(v1, r1v0)]
    w2 = [(a + b + c) / s.sqrt(2) for a, b, c in zip(v2, r1v1, r2v0)]

    def e1(columns):
        orbital = mode_action(omega1, columns)
        return [o + abs1 * v - v * n1 for o, v in zip(orbital, columns)]

    def e2(columns):
        orbital = mode_action(omega2, columns)
        return [o + abs2 * v for o, v in zip(orbital, columns)]

    first0 = e1(w0)
    first1 = e1(w1)
    first_twice = e1(first0)
    second0 = e2(w0)
    z0 = [v / 2 for v in w0]
    z1 = [v / 2 - e / 4 for v, e in zip(w1, first0)]
    z2 = [v / 2 - a / 4 + b / 8 - c / 4 for v, a, b, c in zip(w2, first1, first_twice, second0)]
    product = zero(64)
    for a, b, c, x, y, z in zip(w0, w1, w2, z0, z1, z2):
        product += a.H * c0 * z + a.H * c1 * y + a.H * c2 * x
        product += b.H * c0 * y + b.H * c1 * x + c.H * c0 * x
    yukawa = -(product + product.H) / 2
    gauge_term = zero(64)
    inv2 = s1**2 - s2
    for a in range(4):
        for b in range(4):
            coefficient = inv2[a, b] * c0 - s1[a, b] * c1 + (c2 if a == b else zero(64))
            gauge_term += gauge[a].H * coefficient * gauge[b] / 2
    yukawa = sparse((yukawa - yukawa.T) / 2).applyfunc(s.simplify)
    gauge_term = sparse((gauge_term - gauge_term.T) / 2).applyfunc(s.simplify)
    residual = sparse(yukawa + gauge_term).applyfunc(s.simplify)
    assert residual == zero(64), residual
    return len(yukawa.todok()), len(gauge_term.todok()), len(residual.todok())


cases = {
    "parallel-transverse, same color": [(8, 0), (0, 0)],
    "parallel-transverse, orthogonal color": [(8, 0), (0, 1)],
    "two transverse, orthogonal color": [(0, 0), (1, 1)],
}
for label, pattern in cases.items():
    sizes = child_coefficient(pattern)
    print(label + ": Yukawa/gauge/residual nonzero entries = " + str(sizes), flush=True)
print("Exact quadratic-child Clifford coefficient: Yukawa plus gauge square = 0 in all three invariant representatives.", flush=True)
