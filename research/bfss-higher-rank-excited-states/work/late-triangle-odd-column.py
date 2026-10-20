"""Batch060: full Cartan-contracted static odd late-crossing column.

All coefficients are constructed in QQ(i, sqrt(2), sqrt(3)).  Only the
highest normal degree is retained.  A monomial is a pair of sorted
tuples: bosonic modes and Grassmann (normal-ordered) modes.

All diagonal Cartan fermions and the resonant H1 diagonal correction
are included.  The selected degree-five output is Cartan-scalar.
"""

import functools
import importlib.util
import itertools
from collections import defaultdict
from pathlib import Path

import numpy as np
import sympy as sp

FIELD = sp.QQ.algebraic_field(sp.I, sp.sqrt(2), sp.sqrt(3))
ZERO, ONE = FIELD.zero, FIELD.one
I = FIELD.from_sympy(sp.I)
SQRT2 = FIELD.from_sympy(sp.sqrt(2))
SQRT3 = FIELD.from_sympy(sp.sqrt(3))


def rational(p, q=1):
    return FIELD.convert(sp.Rational(p, q))


def output(value):
    if isinstance(value, np.ndarray):
        return [output(v) for v in value]
    return sp.expand(FIELD.to_sympy(value))

spec = importlib.util.spec_from_file_location(
    "triality_helper",
    Path(__file__).with_name("decorated-yukawa-vertex.py"),
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
g = module.real_triality_matrix()

POL = 8
EDGES = [(a, b) for a in range(3) for b in range(3) if a != b]
EDGE = {edge: j for j, edge in enumerate(EDGES)}
MODES = len(EDGES) * POL
CARTAN_START = 2 * MODES
CARTAN_SIZE = 32
EMPTY = ((), ())


def mode(a, b, p, creation=True):
    return EDGE[a, b] * POL + p + (0 if creation else MODES)


def wedge(left, right):
    if set(left).intersection(right):
        return None, 0
    sign = -1 if sum(a > b for a in left for b in right) % 2 else 1
    return tuple(sorted(left + right)), sign


def add(out, poly, scale=1):
    for key, val in poly.items():
        out[key] += scale * val


def clean(poly):
    return {key: val for key, val in poly.items() if val}


def mul(left, right):
    out = defaultdict(lambda: ZERO)
    for (lb, lf), lv in left.items():
        for (rb, rf), rv in right.items():
            ff, sign = wedge(lf, rf)
            if sign:
                out[(tuple(sorted(lb + rb)), ff)] += sign * lv * rv
    return clean(out)


def smul(left, right, scale=1):
    return {key: val * scale for key, val in mul(left, right).items()}


def linear_b(entries):
    return {((m,), ()): value for m, value in entries if value}


def linear_f(entries):
    return {((), (m,)): value for m, value in entries if value}


def bmat():
    return [[{} for _ in range(3)] for _ in range(3)]


def matmul(left, right):
    out = bmat()
    for a, b in itertools.product(range(3), repeat=2):
        val = defaultdict(lambda: ZERO)
        for k in range(3):
            add(val, mul(left[a][k], right[k][b]))
        out[a][b] = clean(val)
    return out


def matcomm(left, right):
    ab, ba = matmul(left, right), matmul(right, left)
    for a, b in itertools.product(range(3), repeat=2):
        val = defaultdict(lambda: ZERO, ab[a][b])
        add(val, ba[a][b], -1)
        ab[a][b] = clean(val)
    return ab


def trace_product(left, right):
    val = defaultdict(lambda: ZERO)
    for a, b in itertools.product(range(3), repeat=2):
        add(val, mul(left[a][b], right[b][a]))
    return clean(val)


# Polarization 0 is the in-plane bend u.  Polarizations 1 and 2 define
# z=(e_1+i e_2)/sqrt(2).  The remaining polarizations are retained in loops.
Gamma = np.diag([1] * 8 + [-1] * 8)
gammas = [np.block([[np.zeros((8, 8), dtype=int), gg.astype(int)],
                   [gg.T.astype(int), np.zeros((8, 8), dtype=int)]]) for gg in g]
ce = [rational(-1, 2), ZERO, rational(1, 2)]
cu = [ZERO, SQRT2, ZERO]
radius = {}
t = [bmat() for _ in range(POL)]
p = [bmat() for _ in range(POL)]
p0 = bmat()
theta = [[None] * 3 for _ in range(3)]
cartan_color = [
    [-ONE / SQRT2, ZERO, ONE / SQRT2],
    [ONE / (SQRT2 * SQRT3), -2 * ONE / (SQRT2 * SQRT3), ONE / (SQRT2 * SQRT3)],
]
for a in range(3):
    theta[a][a] = [
        linear_f([(CARTAN_START + 16 * k + mu, cartan_color[k][a])
                  for k in range(2)])
        for mu in range(16)
    ]
for a, b in EDGES:
    d, v = ce[a] - ce[b], cu[a] - cu[b]
    r = rational(1) if {a, b} == {0, 2} else rational(3, 2)
    radius[a, b] = r
    for j in range(POL):
        kappa = (ONE if {a, b} == {0, 2} else rational(3)) if j == 0 else ONE
        sqrt_2r = SQRT2 if {a, b} == {0, 2} else SQRT3
        t[j][a][b] = linear_b(
            [(mode(a, b, j), kappa / sqrt_2r),
             (mode(b, a, j, False), kappa / sqrt_2r)]
        )
        p[j][a][b] = linear_b(
            [(mode(a, b, j), I * r / sqrt_2r / kappa),
             (mode(b, a, j, False), -I * r / sqrt_2r / kappa)]
        )
    p0[a][b] = {key: -v / d * val for key, val in p[0][a][b].items()}
    cosine = ONE if {a, b} == {0, 2} else SQRT2 * SQRT3 / 3
    sine = ZERO if {a, b} == {0, 2} else SQRT3 / 3 * (1 if {a, b} == {0, 1} else -1)
    rotation = np.empty((16, 16), dtype=object)
    generator = gammas[0] @ Gamma
    for mu, nu in itertools.product(range(16), repeat=2):
        rotation[mu, nu] = cosine * (mu == nu) + sine * int(generator[mu, nu])
    # At contact ascending creators belong to S_-.
    creator_rows = range(8, 16) if a < b else range(8)
    annihilator_rows = range(8) if a < b else range(8, 16)
    theta[a][b] = []
    for mu in range(16):
        theta[a][b].append(
            linear_f(
                [(mode(a, b, j), rotation[mu, row]) for j, row in enumerate(creator_rows)]
                + [(mode(b, a, j, False), rotation[mu, row]) for j, row in enumerate(annihilator_rows)]
            )
        )

orbital = bmat()
spin = bmat()
gauss = bmat()
for a, b in EDGES:
    d = ce[a] - ce[b]
    val = defaultdict(lambda: ZERO)
    for j in range(POL):
        for k in range(3):
            add(val, mul(t[j][a][k], p[j][k][b]), -ONE / d)
            add(val, mul(p[j][a][k], t[j][k][b]), ONE / d)
    orbital[a][b] = clean(val)
    val = defaultdict(lambda: ZERO)
    for k in range(3):
        for mu in range(16):
            add(val, mul(theta[a][k][mu], theta[k][b][mu]), I / d)
    spin[a][b] = clean(val)
    val = defaultdict(lambda: ZERO, orbital[a][b])
    add(val, spin[a][b])
    gauss[a][b] = clean(val)

V3, V4, Yukawa = (defaultdict(lambda: ZERO) for _ in range(3))
# [c_e,t_j] commutes with t_e=0, so only the bend center contributes V3.
for j in range(1, POL):
    linear_comm = bmat()
    for a, b in EDGES:
        linear_comm[a][b] = {
            key: (cu[a] - cu[b]) * val for key, val in t[j][a][b].items()
        }
    nonlinear_comm = matcomm(t[0], t[j])
    add(V3, trace_product(linear_comm, nonlinear_comm), -1)
for j in range(POL):
    for k in range(j + 1, POL):
        comm = matcomm(t[j], t[k])
        add(V4, trace_product(comm, comm), rational(-1, 2))
for a, b in EDGES:
    for c in range(3):
        for j in range(POL):
            bilinear = defaultdict(lambda: ZERO)
            rows, cols = np.nonzero(gammas[j])
            for mu, nu in zip(rows, cols):
                add(bilinear, mul(theta[b][c][mu], theta[c][a][nu]), int(gammas[j][mu, nu]))
            add(Yukawa, mul(t[j][a][b], clean(bilinear)))

K3 = trace_product(p0, gauss)
K4 = {key: val / 2 for key, val in trace_product(gauss, gauss).items()}
H1, H2 = defaultdict(lambda: ZERO), defaultdict(lambda: ZERO)
for poly in (V3, Yukawa, K3):
    add(H1, poly)
for poly in (V4, K4):
    add(H2, poly)
H1, H2 = clean(H1), clean(H2)
assert all(len(b) + len(f) == 3 and len(f) % 2 == 0 for b, f in H1)
assert all(len(b) + len(f) == 4 and len(f) % 2 == 0 for b, f in H2)


def energy(key):
    value = ZERO
    for m in key[0] + key[1]:
        if m >= CARTAN_START:
            continue
        sign = 1 if m < MODES else -1
        edge = EDGES[(m % MODES) // POL]
        value += sign * radius[edge]
    return value


D = {key: value for key, value in H1.items() if not energy(key)}
O = {key: value for key, value in H1.items() if energy(key)}
S1 = {key: -value / energy(key) for key, value in O.items()}
assert D and O
assert all(sum(m >= CARTAN_START for m in key[1]) == 1 for key in D)


@functools.lru_cache(None)
def splits(key, left_degree):
    b, f = key
    out = set()
    for nb in range(max(0, left_degree - len(f)), min(len(b), left_degree) + 1):
        nf = left_degree - nb
        for bp in itertools.combinations(range(len(b)), nb):
            bset = set(bp)
            lb, rb = tuple(b[i] for i in bp), tuple(b[i] for i in range(len(b)) if i not in bset)
            for fp in itertools.combinations(range(len(f)), nf):
                fset = set(fp)
                lf, rf = tuple(f[i] for i in fp), tuple(f[i] for i in range(len(f)) if i not in fset)
                out.add(((lb, lf), (rb, rf)))
    return tuple(out)


def with_b(key, m):
    return tuple(sorted(key[0] + (m,))), key[1]


def with_f(key, m):
    if m in key[1]:
        return None
    return key[0], tuple(sorted(key[1] + (m,)))


def f_contraction_sign(left, right, annihilator, creator):
    """Normal product contraction of a left annihilator and right creator."""
    lf, rf = left[1], right[1]
    i, j = lf.index(annihilator), rf.index(creator)
    residual_l, residual_r = lf[:i] + lf[i + 1:], rf[:j] + rf[j + 1:]
    ff, sign = wedge(residual_l, residual_r)
    if not sign:
        return 0
    if (len(lf) - i - 1 + j) % 2:
        sign *= -1
    return sign


def bracket_coefficient(left_get, right, target, left_degree):
    value = ZERO
    for lext, rext in splits(target, left_degree - 1):
        ff, wedge_sign = wedge(lext[1], rext[1])
        # Boson contraction.  Lookup the cubic side first.
        if wedge_sign:
            for c in range(MODES):
                a = c + MODES
                for lm, rm, sign in ((a, c, 1), (c, a, -1)):
                    rk = with_b(rext, rm)
                    rv = right.get(rk)
                    if rv is None:
                        continue
                    lk = with_b(lext, lm)
                    lv = left_get(lk)
                    if lv:
                        value += sign * wedge_sign * lk[0].count(lm) * rk[0].count(rm) * lv * rv
        # Fermion contraction.
        for c in range(MODES):
            a = c + MODES
            for lm, rm, reverse in ((a, c, False), (c, a, True)):
                rk = with_f(rext, rm)
                if rk is None:
                    continue
                rv = right.get(rk)
                if rv is None:
                    continue
                lk = with_f(lext, lm)
                if lk is None:
                    continue
                lv = left_get(lk)
                if not lv:
                    continue
                sign = (-f_contraction_sign(rk, lk, a, c) if reverse
                        else f_contraction_sign(lk, rk, a, c))
                value += sign * lv * rv
        # Real Cartan generators have {eta,eta}=1; each ordered
        # Clifford product therefore contributes contraction 1/2.
        for c in range(CARTAN_START, CARTAN_START + CARTAN_SIZE):
            rk = with_f(rext, c)
            if rk is None:
                continue
            rv = right.get(rk)
            if rv is None:
                continue
            lk = with_f(lext, c)
            if lk is None:
                continue
            lv = left_get(lk)
            if not lv:
                continue
            sign = (f_contraction_sign(lk, rk, c, c)
                    - f_contraction_sign(rk, lk, c, c))
            value += sign * lv * rv / 2
    return value


@functools.lru_cache(None)
def inner_d(key):
    return bracket_coefficient(D.get, S1, key, 3)


@functools.lru_cache(None)
def inner_o(key):
    return bracket_coefficient(O.get, S1, key, 3)


def quintic(key):
    direct = bracket_coefficient(H2.get, S1, key, 4)
    resonant = bracket_coefficient(inner_d, S1, key, 4) / 2
    triple = bracket_coefficient(inner_o, S1, key, 4) / 3
    return direct, resonant, triple


def odd_coefficient(which, output_spin, input_spin):
    """F13† B13,u† B31,z† annihilates F12 B23,z or B12,z F23.

    The original long31 z boson remains a spectator.
    """
    values = np.array([ZERO, ZERO, ZERO], dtype=object)
    for long_pol, long_weight in ((1, ONE / SQRT2), (2, -I / SQRT2)):
        for short_pol, short_weight in ((1, ONE / SQRT2), (2, I / SQRT2)):
            short_boson_edge = (1, 2) if which == 0 else (0, 1)
            short_fermion_edge = (0, 1) if which == 0 else (1, 2)
            b = [mode(0, 2, 0), mode(2, 0, long_pol),
                 mode(*short_boson_edge, short_pol, False)]
            f = [mode(0, 2, output_spin), mode(*short_fermion_edge, input_spin, False)]
            key = (tuple(sorted(b)), tuple(sorted(f)))
            values += np.array([long_weight * short_weight * v for v in quintic(key)],
                               dtype=object)
    return values


if __name__ == "__main__":
    print("monomials", {"V3": len(V3), "Y": len(Yukawa), "K3": len(K3),
                        "H1": len(H1), "D": len(D), "O": len(O),
                        "H2": len(H2)}, flush=True)
    # Independent Majorana check: [eta0 eta1,eta1 eta2]=eta0 eta2.
    c0, c1, c2 = CARTAN_START, CARTAN_START + 1, CARTAN_START + 2
    fleft, fright = {((), (c0, c1)): ONE}, {((), (c1, c2)): ONE}
    assert bracket_coefficient(fleft.get, fright, ((), (c0, c2)), 2) == ONE
    matrices = []
    clifford_plane = (gammas[1] @ gammas[2])[8:, 8:]
    for which in range(2):
        matrix = np.empty((8, 8), dtype=object)
        for lam, mu in itertools.product(range(8), repeat=2):
            pieces = odd_coefficient(which, lam, mu)
            identity = int(lam == mu)
            plane = int(clifford_plane[lam, mu])
            expected = [
                rational(-7, 6) * identity,
                -(ONE * identity + I * plane) / 36,
                rational(4, 9) * identity + rational(5, 18) * I * plane,
            ]
            assert list(pieces) == expected, (which, lam, mu, output(pieces))
            matrix[lam, mu] = sum(pieces)
            assert matrix[lam, mu] == rational(-3, 4) * identity + I * plane / 4
        matrices.append(matrix)
    difference = matrices[0] - matrices[1]
    J1, J2 = (gammas[0] @ gammas[1])[8:, 8:], (gammas[0] @ gammas[2])[8:, 8:]
    J = np.empty((8, 8), dtype=object)
    for mu, nu in itertools.product(range(8), repeat=2):
        J[mu, nu] = (int(J1[mu, nu]) + I * int(J2[mu, nu])) / SQRT2
    assert all(not value for value in difference.flat)
    assert all(not value for value in (difference @ J).flat)
    print("Both short-fermion placements, all 64 entries:", flush=True)
    print("[H2,S1] = -7 I_8 / 6", flush=True)
    print("[[D,S1],S1]/2 = -(I_8 + i K)/36", flush=True)
    print("[[O,S1],S1]/3 = 4 I_8/9 + 5 i K/18", flush=True)
    print("M12 = M23 = -3 I_8/4 + i K/4", flush=True)
    print("K = (gamma_f1 gamma_f2)|S_minus", flush=True)
    print("M12-M23 = 0; actual RC and RE columns vanish.", flush=True)
    print("CACHE", inner_d.cache_info(), inner_o.cache_info(), flush=True)
