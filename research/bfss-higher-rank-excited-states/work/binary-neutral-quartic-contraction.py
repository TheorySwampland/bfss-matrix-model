"""Exact small-excitation frozen neutral quartic contraction, batch 096.

Run: uv run --with numpy --with sympy python <script>
No previous coefficient script is imported or executed. Gaussian-integer pair
amplitudes are represented by exactly integral complex numbers; all intermediate
values are checked below the exact binary64 integer bound. Final arithmetic and
the sixteen-dimensional invariant solve use SymPy rationals.
"""

from collections import defaultdict
from functools import lru_cache
import itertools
import json

import numpy as np
import sympy as s


def unit(row, column):
    out = s.zeros(3)
    out[row, column] = 1
    return out


def sym(row, column):
    return (unit(row, column) + unit(column, row)) / s.sqrt(2)


def asym(row, column):
    return -s.I * (unit(row, column) - unit(column, row)) / s.sqrt(2)


def ad(generator, target, source):
    return s.Matrix([
        [s.simplify(s.trace(a * (generator * b - b * generator))) for b in source]
        for a in target
    ])


neutral = [sym(0, 1), asym(0, 1), s.diag(1, -1, 0) / s.sqrt(2), s.diag(1, 1, -2) / s.sqrt(6)]
fast = [sym(0, 2), asym(0, 2), sym(1, 2), asym(1, 2)]
a_color = [ad(t, fast, neutral) for t in fast]
j_color = ad(neutral[3], fast, fast) / s.sqrt(s.Rational(3, 2))
j_sign = int(s.simplify(j_color[0, 1] / s.I))
assert j_sign in (-1, 1)
assert j_color == s.diag(s.Matrix([[0, j_sign*s.I], [-j_sign*s.I, 0]]),
                         s.Matrix([[0, j_sign*s.I], [-j_sign*s.I, 0]]))

# Factoring sqrt(3) from every external center-color Majorana leaves all
# vertex entries equal to i/sqrt(2) times an integer.
color_integer = []
for matrix in a_color:
    out = np.zeros((4, 4), dtype=int)
    for row, col in itertools.product(range(4), repeat=2):
        value = s.simplify(matrix[row, col] * s.sqrt(2) / s.I / (s.sqrt(3) if col == 3 else 1))
        assert value.is_Integer
        out[row, col] = int(value)
    color_integer.append(out)

local = [
    np.eye(2, dtype=int),
    np.array([[0, 1], [1, 0]], dtype=int),
    np.diag([1, -1]),
    np.array([[0, 1], [-1, 0]], dtype=int),
]
triples = [(0, 0, 3), (0, 3, 1), (1, 3, 2), (2, 3, 2), (3, 0, 2), (3, 1, 1), (3, 2, 1)]
gamma = [np.kron(local[3], np.kron(np.kron(local[a], local[b]), local[c])) for a, b, c in triples]
gamma += [np.kron(local[1], np.eye(8, dtype=int)), np.kron(local[2], np.eye(8, dtype=int))]


def exact_gaussian(value):
    value = complex(value)
    assert value.real == round(value.real) and value.imag == round(value.imag)
    assert max(abs(value.real), abs(value.imag)) < 2**45
    return value


def clean(mapping):
    return {key: exact_gaussian(value) for key, value in mapping.items() if value}


def column(spin, color, fast_color, spin_sign=1):
    """Twice the annihilation and creation coefficients of chi^T K eta."""
    rows = np.flatnonzero(color_integer[fast_color][:, color])
    assert len(rows) == 1
    row = int(rows[0])
    n = spin_sign * int(color_integer[fast_color][row, color])
    chirality = 1 if spin < 8 else -1
    mode = 2 * spin + row // 2
    if row % 2 == 0:
        return mode, 1j*n, 1j*n
    return mode, chirality*j_sign*n, -chirality*j_sign*n


@lru_cache(None)
def gauge_column(a, external):
    spin, color = divmod(external, 4)
    return column(spin, color, a)


@lru_cache(None)
def yukawa_column(mu, external):
    spatial, a = divmod(mu, 4)
    spin, color = divmod(external, 4)
    rows = np.flatnonzero(gamma[spatial][:, spin])
    assert len(rows) == 1
    target = int(rows[0])
    return column(target, color, a, int(gamma[spatial][target, spin]))


def word(left, right):
    """Four times chi(K_left) chi(K_right)|0>, with exterior fast ordering."""
    il, al, cl = left
    ir, ar, cr = right
    out = {}
    if il == ir:
        out[()] = al * cr
    elif il < ir:
        out[(il, ir)] = cl * cr
    else:
        out[(ir, il)] = -cl * cr
    return out


def difference(left_p, right_q, left_q, right_p):
    out = defaultdict(complex)
    for f, value in word(left_p, right_q).items():
        out[f] += value
    for f, value in word(left_q, right_p).items():
        out[f] -= value
    return clean(out)


@lru_cache(None)
def pair_source(p, q):
    """Z coefficient times 16 and g_a W coefficient times 4 sqrt(2)."""
    assert p < q
    z = defaultdict(complex)
    y = defaultdict(complex)
    for a in range(4):
        terms = difference(gauge_column(a, p), gauge_column(a, q),
                           gauge_column(a, q), gauge_column(a, p))
        for fermion, value in terms.items():
            z[((), fermion)] -= 2 * value
    for mu in range(32):
        terms = difference(yukawa_column(mu, p), yukawa_column(mu, q),
                           yukawa_column(mu, q), yukawa_column(mu, p))
        for fermion, value in terms.items():
            z[((), fermion)] += value
        for nu in range(32):
            terms = difference(yukawa_column(mu, p), yukawa_column(nu, q),
                               yukawa_column(mu, q), yukawa_column(nu, p))
            boson = tuple(sorted((mu, nu)))
            for fermion, value in terms.items():
                z[(boson, fermion)] += value
        for a in range(4):
            terms = difference(gauge_column(a, p), yukawa_column(mu, q),
                               gauge_column(a, q), yukawa_column(mu, p))
            for fermion, value in terms.items():
                y[(a, mu, fermion)] -= value
    z.pop(((), ()), None)
    z, y = clean(z), clean(y)
    # These explicit bounds keep every integer product and sum exactly within
    # binary64: fewer than 2^16 terms, components below 2^12, weights at most 4.
    for source in (z, y):
        assert len(source) < 2**16
        assert all(max(abs(value.real), abs(value.imag)) < 2**12 for value in source.values())
    assert all((len(b), len(f)) in ((2, 0), (0, 2), (2, 2)) for b, f in z)
    return z, y


def source_dot(left, right, weighted):
    result = 0j
    for key, value in left.items():
        if key not in right:
            continue
        weight = 1
        if weighted:
            boson, fermion = key
            weight = 1 if (len(boson), len(fermion)) == (2, 2) else 2
            if boson and boson[0] == boson[1]:
                weight *= 2
        result += value.conjugate() * right[key] * weight
    return exact_gaussian(result)


def coefficient(indices):
    p, q, r, t = indices
    zsum = 0j
    ysum = 0j
    for left, right, sign in [
        ((p, q), (r, t), 1),
        ((p, r), (q, t), -1),
        ((p, t), (q, r), 1),
    ]:
        zl, yl = pair_source(*left)
        zr, yr = pair_source(*right)
        zsum += sign * source_dot(zl, zr, True)
        ysum += sign * source_dot(yl, yr, False)
    zsum, ysum = exact_gaussian(zsum), exact_gaussian(ysum)
    j = sum(index % 4 == 3 for index in indices)
    factor = s.sqrt(3)**j
    return (
        s.Rational(int(zsum.real), 512) * factor,
        -s.Rational(int(ysum.real), 128) * factor,
    )


def exterior_sign(indices):
    if len(set(indices)) != len(indices):
        return 0, ()
    inversions = sum(indices[i] > indices[j] for i in range(len(indices)) for j in range(i+1, len(indices)))
    return (-1)**inversions, tuple(sorted(indices))


def pair_form(entries):
    out = defaultdict(int)
    for p, q, value in entries:
        sign, key = exterior_sign((p, q))
        if sign:
            out[key] += sign * int(value)
    return {key: value for key, value in out.items() if value}


def add(*terms):
    out = defaultdict(int)
    for multiplier, form in terms:
        for key, value in form.items():
            out[key] += multiplier * value
    return {key: value for key, value in out.items() if value}


def wedge(left, right):
    out = defaultdict(int)
    for pq, x in left.items():
        for rt, y in right.items():
            sign, key = exterior_sign(pq + rt)
            if sign:
                out[key] += sign * x * y
    return {key: value for key, value in out.items() if value}


def qform(chirality, a, b):
    return pair_form((4*spin+a, 4*spin+b, 1) for spin in range(8*chirality, 8*(chirality+1)))


xs = [[qform(ch, 3, a) for a in range(3)] for ch in range(2)]
ys = [[qform(ch, (a+1)%3, (a+2)%3) for a in range(3)] for ch in range(2)]


def vector_pair(left, right):
    return add(*[(1, wedge(a, b)) for a, b in zip(left, right)])


basis = [
    vector_pair(ys[0], ys[0]), vector_pair(xs[0], ys[0]), vector_pair(xs[0], xs[0]),
    vector_pair(ys[1], ys[1]), vector_pair(xs[1], ys[1]), vector_pair(xs[1], xs[1]),
    vector_pair(ys[0], ys[1]), vector_pair(xs[0], ys[1]),
    vector_pair(ys[0], xs[1]), vector_pair(xs[0], xs[1]),
]
labels = ["ys.ys", "xs.ys", "xs.xs", "yc.yc", "xc.yc", "xc.xc",
          "ys.yc", "xs.yc", "ys.xc", "xs.xc"]
adjoint = [defaultdict(int) for _ in range(6)]
for i, j in itertools.combinations(range(8), 2):
    generator = gamma[i] @ gamma[j]
    ms = []
    for ch in range(2):
        forms = {}
        for a, b in itertools.product(range(4), repeat=2):
            forms[a, b] = pair_form(
                (4*alpha+a, 4*beta+b, generator[alpha, beta])
                for alpha in range(ch*8, (ch+1)*8)
                for beta in range(ch*8, (ch+1)*8)
                if generator[alpha, beta]
            )
        ms.append(forms)
    us = [m[3, 3] for m in ms]
    vs = [add(*[(1, m[a, a]) for a in range(3)]) for m in ms]
    summands = [
        wedge(us[0], us[1]), wedge(us[0], vs[1]), wedge(vs[0], us[1]), wedge(vs[0], vs[1]),
        add(*[(1, wedge(ms[0][3, a], ms[1][3, a])) for a in range(3)]),
        add(*[(3, wedge(ms[0][a, b], ms[1][a, b])) for a, b in itertools.product(range(3), repeat=2)],
            (-1, wedge(vs[0], vs[1]))),
    ]
    for target, source in zip(adjoint, summands):
        for key, value in source.items():
            target[key] += value
basis += [{key: value for key, value in entry.items() if value} for entry in adjoint]
labels += ["us:uc", "us:vc", "vs:uc", "vs:vc", "sum zs:zc", "3 sum ts:tc"]

def main():
    # The supplied representation-theoretic count is 16.
    # Determine 16 independent
    # monomial functionals by exact modular elimination, then certify rational rank.
    prime = 1000003
    pivots = {}
    selected = []
    monomials = sorted(set().union(*(set(item) for item in basis)))
    for monomial in monomials:
        row = [item.get(monomial, 0) % prime for item in basis]
        for pivot in sorted(pivots):
            multiplier = row[pivot]
            if multiplier:
                row = [(a - multiplier*b) % prime for a, b in zip(row, pivots[pivot])]
        nonzero = next((i for i, value in enumerate(row) if value), None)
        if nonzero is not None:
            inverse = pow(row[nonzero], -1, prime)
            pivots[nonzero] = [(value * inverse) % prime for value in row]
            selected.append(monomial)
        if len(selected) == 16:
            break
    matrix = s.Matrix([[item.get(monomial, 0) for item in basis] for monomial in selected])
    assert matrix.rank() == 16
    values = [coefficient(monomial) for monomial in selected]
    negative_norm = s.Matrix([value[0] for value in values])
    gauge_norm = s.Matrix([value[1] for value in values])
    result_negative = [s.simplify(x) for x in matrix.inv() * negative_norm]
    result_gauge = [s.simplify(x) for x in matrix.inv() * gauge_norm]
    result_total = [s.simplify(x+y) for x, y in zip(result_negative, result_gauge)]
    assert matrix*s.Matrix(result_total) == negative_norm+gauge_norm

    output = {
        "batch": 96,
        "date": "2026-10-25",
        "scope": "frozen W/G fast core; full physical differential and Gauss completion separate",
        "color_J_xy_over_i": j_sign,
        "external_center_factor": "sqrt(3) per center-color Majorana",
        "basis_generator": "T_ij = Gamma_i Gamma_j restricted to the indicated chirality",
        "last_basis_normalization": "3 times sum_ab ts_ab:tc_ab",
        "selected_monomial_rank": 16,
        "selected_monomial_determinant": str(matrix.det()),
        "selected_monomial": [list(item) for item in selected],
        "selected_negative_Z_norm": [str(x) for x in negative_norm],
        "selected_positive_gauge_norm": [str(x) for x in gauge_norm],
        "basis_coefficient": [
            {"basis": label, "negative_Z_norm": str(x), "positive_gauge_norm": str(y), "total": str(z)}
            for label, x, y, z in zip(labels, result_negative, result_gauge, result_total)
        ],
        "cached_neutral_pair_count": pair_source.cache_info().currsize,
        "full_Fock_matrix_constructed": False,
    }
    print(json.dumps(output, indent=2))



if __name__ == "__main__":
    main()
