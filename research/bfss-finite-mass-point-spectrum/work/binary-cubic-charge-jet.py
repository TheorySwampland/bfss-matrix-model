#!/usr/bin/env python3
"""Exact certificate for the scalar-axis quadratic selected-charge compression.

Run with ``uv run --with numpy python work/binary-cubic-charge-jet.py`` from
this research unit.  ``--quick`` checks the four representative table entries.

The inputs are the exact E-coordinate formula in 04-fast-analysis.tex and
equations (6), (8), (12), (14) of binary-effective-charge.md.  This certificate
computes their second Taylor coefficients; it does not estimate a remainder
or certify the full Schur reduction.

All matrices use signed integer numerators and powers-of-two denominators.
Every integer addition, multiplication, Kronecker product and matrix product
has an overflow bound checked BEFORE NumPy performs the operation.  Scalar
traces and Berry integration use Python integers and fractions.Fraction.
There is no floating-point arithmetic and no numerical tolerance.

At c = d e_9, the coefficient being checked is

    d^(-3) [2 V_perp + (5/2) V_e],

with V_ij = theta_s(-Gamma_i Gamma_j v) [U_i,U_j] and Hermitian bracket
[A,B] = (AB-BA)/i.  We take d=1.  The sixteen spinors are
(e_a +/- e_(a+8))/sqrt(2).  For exact arithmetic we use the unnormalized
integer spinors; dividing G=L^T L and K=L J_0 L^T by two restores the same
vacuum.  Both actual and expected charge coefficients retain the same
harmless sqrt(2) factor.

The color probe uses U_i=sigma_x, U_j=sigma_z, q=sigma_y; these are also
unnormalized.  Tr(q [U_i,U_j])=-4.  Its universal-color interpretation uses
the single-trace structure of the formulas: every quadratic coefficient is
a trace of q U_i U_j.  Vanishing on commuting backgrounds removes symmetric
color words, so this Pauli probe determines the remaining commutator tensor.
The center-color commutator trace is zero.  That color reduction is an
analytic argument, not an assertion that testing rank two alone tests all
possible matrix functions.

The phase ordering is (p,z), with [p,z]=-i and
J_0=[[0,-I],[I,0]].  The computed ground covariance is
(I - i J_col tensor Gamma_9)/2.  A final exact Wick contraction checks the
negative sign of P R_partial E^(-2) Y_z P; its Schur subtraction is positive.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

import numpy as np


INT_MAX = (1 << 63) - 1
STAT = {"stored_numerator": 0, "denominator_power": 0,
        "product_bound": 0, "addition_bound": 0, "matrix_product_count": 0}


def maximum_abs(array: np.ndarray) -> int:
    return int(np.max(np.abs(array))) if array.size else 0


def check_bound(bound: int, kind: str) -> None:
    if bound > INT_MAX:
        raise OverflowError(f"Uncertified int64 {kind}: {bound} > {INT_MAX}")
    STAT[kind] = max(STAT[kind], bound)


@dataclass(frozen=True)
class Dyadic:
    """The exact matrix n / 2**e; operations fail before integer overflow."""

    n: np.ndarray
    e: int = 0

    def __post_init__(self) -> None:
        if self.n.dtype != np.dtype("int64") or self.e < 0:
            raise TypeError("Expected an int64 numerator and nonnegative exponent")
        n, e = self.n, self.e
        bound = maximum_abs(n)
        if bound == 0:
            e = 0
        elif e:
            combined = int(np.bitwise_or.reduce(np.abs(n).reshape(-1)))
            common_power = (combined & -combined).bit_length() - 1
            removed = min(common_power, e)
            if removed:
                n = n // (1 << removed)
                e -= removed
                bound = maximum_abs(n)
        object.__setattr__(self, "n", n)
        object.__setattr__(self, "e", e)
        STAT["stored_numerator"] = max(STAT["stored_numerator"], bound)
        STAT["denominator_power"] = max(STAT["denominator_power"], e)

    @property
    def zero(self) -> bool:
        return not np.any(self.n)

    @property
    def T(self) -> Dyadic:
        return Dyadic(self.n.T, self.e)

    def __neg__(self) -> Dyadic:
        return Dyadic(-self.n, self.e)

    def __add__(self, other: Dyadic) -> Dyadic:
        e = max(self.e, other.e)
        left_scale, right_scale = 1 << (e - self.e), 1 << (e - other.e)
        left_bound = maximum_abs(self.n) * left_scale
        right_bound = maximum_abs(other.n) * right_scale
        check_bound(left_bound + right_bound, "addition_bound")
        return Dyadic(self.n * left_scale + other.n * right_scale, e)

    def __sub__(self, other: Dyadic) -> Dyadic:
        return self + (-other)

    def __matmul__(self, other: Dyadic) -> Dyadic:
        if self.n.shape[1] != other.n.shape[0]:
            raise ValueError("Matrix shape mismatch")
        bound = self.n.shape[1] * maximum_abs(self.n) * maximum_abs(other.n)
        check_bound(bound, "product_bound")
        STAT["matrix_product_count"] += 1
        return Dyadic(self.n @ other.n, self.e + other.e)

    def scale(self, numerator: int, denominator_power: int = 0) -> Dyadic:
        check_bound(abs(numerator) * maximum_abs(self.n), "product_bound")
        return Dyadic(self.n * numerator, self.e + denominator_power)

    def kron(self, other: Dyadic) -> Dyadic:
        check_bound(maximum_abs(self.n) * maximum_abs(other.n), "product_bound")
        return Dyadic(np.kron(self.n, other.n), self.e + other.e)

    def block(self, row: slice, column: slice) -> Dyadic:
        return Dyadic(self.n[row, column], self.e)

    def trace(self) -> Fraction:
        total = sum(int(self.n[i, i]) for i in range(self.n.shape[0]))
        return Fraction(total, 1 << self.e)

    def vector(self) -> tuple[Fraction, ...]:
        return tuple(Fraction(int(x), 1 << self.e) for x in self.n.reshape(-1))


def integer(array: object) -> Dyadic:
    return Dyadic(np.asarray(array, dtype=np.int64))


def zeros(rows: int, columns: int | None = None) -> Dyadic:
    return integer(np.zeros((rows, rows if columns is None else columns), dtype=np.int64))


def identity(size: int) -> Dyadic:
    return integer(np.eye(size, dtype=np.int64))


def assert_equal(actual: Dyadic, expected: Dyadic, label: str) -> None:
    if not (actual - expected).zero:
        raise AssertionError(label)


Key = tuple[int, int]
BASE, U1, U2 = (0, -1), (1, -1), (2, -1)
Polynomial = dict[Key, Dyadic]


def combined_key(left: Key, right: Key) -> Key | None:
    """Retain U**0, U, U**2, h_i, and U*h_i, for all nine h_i at once."""
    if left[1] >= 0 and right[1] >= 0:
        return None
    degree, direction = left[0] + right[0], max(left[1], right[1])
    if degree + int(direction >= 0) > 2:
        return None
    return degree, direction


def add_coefficient(target: Polynomial, key: Key, value: Dyadic) -> None:
    if value.zero:
        return
    total = target[key] + value if key in target else value
    if total.zero:
        target.pop(key, None)
    else:
        target[key] = total


def product(left: Polynomial, right: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for lk, lv in left.items():
        for rk, rv in right.items():
            key = combined_key(lk, rk)
            if key is not None:
                add_coefficient(result, key, lv @ rv)
    return result


def transpose(poly: Polynomial) -> Polynomial:
    return {key: value.T for key, value in poly.items()}


def scaled(poly: Polynomial, numerator: int, denominator_power: int = 0) -> Polynomial:
    return {key: value.scale(numerator, denominator_power) for key, value in poly.items()}


def power_at_identity(poly: Polynomial, inverse: bool = False) -> Polynomial:
    """Exact second Taylor jet of sqrt(poly), or its inverse square root."""
    size = poly[BASE].n.shape[0]
    assert_equal(poly[BASE], identity(size), "Matrix-function base is not identity")
    perturbation = {key: value for key, value in poly.items() if key != BASE}
    result = {BASE: identity(size)}
    for key, value in perturbation.items():
        add_coefficient(result, key, value.scale(-1 if inverse else 1, 1))
    for key, value in product(perturbation, perturbation).items():
        add_coefficient(result, key, value.scale(3 if inverse else -1, 3))
    return result


def commutator(left: Dyadic, right: Dyadic) -> Dyadic:
    return left @ right - right @ left


I2 = identity(2)
X = integer([[0, 1], [1, 0]])
Z = integer([[1, 0], [0, -1]])
Y = integer([[0, 1], [-1, 0]])
PAULI = {"I": I2, "X": X, "Z": Z, "Y": Y}


def build_gamma() -> list[Dyadic]:
    generators = []
    for word in ("IIY", "IYX", "XYZ", "ZYZ", "YIZ", "YXX", "YZX"):
        matrix = integer([[1]])
        for letter in word:
            matrix = matrix.kron(PAULI[letter])
        generators.append(matrix)
    zero = np.zeros((8, 8), dtype=np.int64)
    eye = np.eye(8, dtype=np.int64)
    gamma = [integer(np.block([[zero, a.n], [-a.n, zero]])) for a in generators]
    gamma += [integer(np.block([[zero, eye], [eye, zero]])),
              integer(np.block([[eye, zero], [zero, -eye]]))]
    for i, gi in enumerate(gamma):
        assert_equal(gi, gi.T, "Gamma matrix is not symmetric")
        for j, gj in enumerate(gamma):
            assert_equal(gi @ gj + gj @ gi,
                         identity(16).scale(2) if i == j else zeros(16),
                         "Clifford relation failed")
    return gamma


GAMMA = build_gamma()
COLOR, PHASE, FAST = 4, 32, 64
zero2 = np.zeros((2, 2), dtype=np.int64)
J = integer(np.block([[zero2, I2.n], [-I2.n, zero2]]))
KX = integer(np.block([[zero2, X.n], [-X.n, zero2]]))
KZ = integer(np.block([[zero2, Z.n], [-Z.n, zero2]]))
KY = integer(np.block([[-Y.n, zero2], [zero2, -Y.n]]))
ZERO_FAST = zeros(FAST)
phase_zero = np.zeros((PHASE, PHASE), dtype=np.int64)
phase_eye = np.eye(PHASE, dtype=np.int64)
J_PHASE = integer(np.block([[phase_zero, -phase_eye], [phase_eye, phase_zero]]))
I_SPIN, I_COLOR = identity(16), identity(COLOR)
Q_PROBE = KY

# q=sigma_y=i*(-Y), and [X,Z]=(XZ-ZX)/i, so the two i's cancel.
COLOR_BRACKET = ((-Y) @ commutator(X, Z)).trace()
assert COLOR_BRACKET == -4


def embed_block(value: Dyadic, column: int) -> Dyadic:
    result = np.zeros((FAST, FAST), dtype=np.int64)
    result[:, column:column + COLOR] = value.n
    return Dyadic(result, value.e)


def coefficient(poly: Polynomial, key: Key) -> Dyadic:
    return poly.get(key, ZERO_FAST)


def vacuum_jet(a: list[Dyadic], b: dict[tuple[int, int], Dyadic],
               pair: tuple[int, int]) -> tuple[Polynomial, Polynomial, Polynomial]:
    """Return J_f, Sigma, and K_e^-1, with every child h_i=q-probe included."""
    ku = [zeros(COLOR) for _ in range(9)]
    ku[pair[0]], ku[pair[1]] = KX, KZ
    ki: list[Polynomial] = []
    for i in range(9):
        item = {(0, i): Q_PROBE}
        if not ku[i].zero:
            item[U1] = ku[i]
        if i == 8:
            item[BASE] = J
        ki.append(item)
    ji = -J
    inverse: Polynomial = {BASE: ji}
    add_coefficient(inverse, U1, -(ji @ ku[8] @ ji))
    add_coefficient(inverse, (0, 8), -(ji @ Q_PROBE @ ji))
    add_coefficient(inverse, U2, ji @ ku[8] @ ji @ ku[8] @ ji)
    add_coefficient(inverse, (1, 8),
                    ji @ ku[8] @ ji @ Q_PROBE @ ji
                    + ji @ Q_PROBE @ ji @ ku[8] @ ji)
    linear: Polynomial = {}
    for r in range(8):
        add_coefficient(linear, BASE, embed_block(I_COLOR.kron(a[r]), r * COLOR))
        for key, value in product(ki[r], inverse).items():
            add_coefficient(linear, key, embed_block(-(value.T.kron(a[8])), r * COLOR))
        for i in range(9):
            if i != r:
                for key, value in ki[i].items():
                    add_coefficient(linear, key,
                                    embed_block(value.kron(b[i, r]), PHASE + r * COLOR))
    # The integer spinor has squared norm two.  Its vacuum is unchanged by
    # dividing E by sqrt(2), hence both quadratic matrices are divided by two.
    g = scaled(product(transpose(linear), linear), 1, 1)
    k = scaled(product(product(linear, {BASE: J_PHASE}), transpose(linear)), 1, 1)
    jf = product(k, power_at_identity(scaled(product(k, k), -1), inverse=True))
    groot = power_at_identity(g)
    ginvroot = power_at_identity(g, inverse=True)
    symplectic = product(product(groot, {BASE: J_PHASE}), groot)
    absolute = power_at_identity(scaled(product(symplectic, symplectic), -1))
    sigma = scaled(product(product(ginvroot, absolute), ginvroot), 1, 1)
    assert_equal(jf[BASE], -(J.kron(GAMMA[8])), "Incorrect ground-covariance sign")
    return jf, sigma, inverse


def zero_vector() -> list[Fraction]:
    return [Fraction(0) for _ in range(16)]


def add_vector(target: list[Fraction], vector: Dyadic, factor: Fraction) -> None:
    for i, value in enumerate(vector.vector()):
        target[i] += factor * value


def color_trace(matrix: Dyadic) -> Dyadic:
    result = zeros(16)
    for color in range(COLOR):
        region = slice(16 * color, 16 * (color + 1))
        result = result + matrix.block(region, region)
    return result


def compression(a: list[Dyadic], b: dict[tuple[int, int], Dyadic],
                pair: tuple[int, int]) -> tuple[tuple[Fraction, ...], ...]:
    jf, sigma, inverse = vacuum_jet(a, b, pair)
    v2, orbit, berry = zero_vector(), zero_vector(), zero_vector()
    s20 = coefficient(sigma, U2)
    for r, s in combinations(range(8), 2):
        block = s20.block(slice(PHASE + r * COLOR, PHASE + (r + 1) * COLOR),
                          slice(PHASE + s * COLOR, PHASE + (s + 1) * COLOR))
        add_vector(v2, b[r, s], (Q_PROBE @ block).trace())
    for jk, ik in ((U2, BASE), (U1, U1), (BASE, U2)):
        if ik in inverse:
            contracted = coefficient(jf, jk) @ ((Q_PROBE @ inverse[ik]).kron(I_SPIN))
            vector = a[8].T @ color_trace(contracted)
            add_vector(orbit, vector, Fraction(1, 2))
    zz, zp = (slice(PHASE, FAST), slice(PHASE, FAST)), (slice(PHASE, FAST), slice(0, PHASE))
    j0, j1, j2 = jf[BASE], coefficient(jf, U1), coefficient(jf, U2)
    s1 = coefficient(sigma, U1)
    for h in range(9):
        jh, juh = coefficient(jf, (0, h)), coefficient(jf, (1, h))
        ff = (j0 @ (commutator(j2, jh).scale(2) + commutator(j1, juh))).trace() / 16
        sh, suh = coefficient(sigma, (0, h)), coefficient(sigma, (1, h))
        fb = (s1.block(*zz) @ suh.block(*zp)
              - (sh.block(*zz) @ s20.block(*zp)).scale(2)).trace()
        # This is a child direction, so radial homotopy integrates t**2 to 1/3.
        add_vector(berry, a[h], (ff + fb) / 3)
    return tuple(v2), tuple(orbit), tuple(berry)


def spin_coefficient(spinor: Dyadic) -> tuple[list[Dyadic], dict[tuple[int, int], Dyadic]]:
    a = [gamma @ spinor for gamma in GAMMA]
    b = {(i, j): -(GAMMA[i] @ GAMMA[j] @ spinor)
         for i in range(9) for j in range(9) if i != j}
    return a, b


def expected_vector(b: dict[tuple[int, int], Dyadic], pair: tuple[int, int],
                    multiplier: Fraction) -> tuple[Fraction, ...]:
    return tuple(multiplier * COLOR_BRACKET * x for x in b[pair].vector())


def sign_check(a: list[Dyadic]) -> None:
    jphysical = J.kron(GAMMA[8])
    jvacuum = -jphysical
    fermion_energy = -(jphysical @ jvacuum).trace() / 4
    assert fermion_energy == -16  # 8M=16 bosonic ground energy for M=2.
    assert fermion_energy + 16 == 0
    delta = (-J) @ Q_PROBE
    omega = (delta @ delta).trace() / 2
    for r in range(8):
        left = delta.kron(a[8])
        right = (J @ delta).kron(GAMMA[r])
        contraction = left.T @ jvacuum @ right
        vector = zeros(1, 16)
        for color in range(COLOR):
            vector = vector + contraction.block(slice(color, color + 1),
                                                 slice(color * 16, (color + 1) * 16))
        # i from Y times i J_f/2 from the covariance; Gaussian and E^-2
        # contribute 1/2 each.  Thus the real contraction is -J_f/8.
        actual = vector.scale(-1, 3).vector()
        expected = tuple(-omega * x / 4 for x in a[r].vector())
        if actual != expected:
            raise AssertionError("Mixed Wick coefficient is not -omega*T_perp/4")


def table_factor(pair: tuple[int, int]) -> tuple[Fraction, Fraction, Fraction]:
    i, j = pair
    if j < 7:
        return Fraction(1), Fraction(1), Fraction(0)
    if j == 7:
        return Fraction(0), Fraction(1, 2), Fraction(3, 2)
    if i < 7:
        return Fraction(3, 2), Fraction(1), Fraction(0)
    return Fraction(0), Fraction(1, 2), Fraction(2)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="check only the four table representatives")
    args = parser.parse_args()
    pairs = [(0, 1), (0, 7), (0, 8), (7, 8)] if args.quick else list(combinations(range(9), 2))
    spinors = [(1, 0)] if args.quick else [(sign, index) for sign in (-1, 1) for index in range(8)]
    cases, table_cases = 0, 0
    for sign, index in spinors:
        raw = np.zeros((16, 1), dtype=np.int64)
        raw[index, 0], raw[index + 8, 0] = 1, sign
        v = integer(raw)
        assert (v.T @ v).trace() == 2
        assert (v.T @ GAMMA[8] @ v).trace() == 0
        a, b = spin_coefficient(v)
        sign_check(a)
        for pair in pairs:
            parts = compression(a, b, pair)
            actual = tuple(sum(values, Fraction(0)) for values in zip(*parts))
            multiplier = Fraction(5, 2) if pair[1] == 8 else Fraction(2)
            if actual != expected_vector(b, pair, multiplier):
                raise AssertionError(f"Compression coefficient failed: spinor {(sign,index)}, pair {pair}")
            if sign == 1 and index == 0:
                for part, factor in zip(parts, table_factor(pair)):
                    if part != expected_vector(b, pair, factor):
                        raise AssertionError(f"V2/orbit/Berry table failed for pair {pair}")
                table_cases += 1
            cases += 1
    expected_count = 4 if args.quick else 576
    assert cases == expected_count
    print(f"PASS: {cases} exact spinor/pair coefficients; {table_cases} exact component-table entries.")
    print("Coefficient: d^-3 (2 V_perp + 5/2 V_e); covariance: J_f=-J_col tensor Gamma_e.")
    print("Mixed Wick coefficient: -omega*T_perp/(4d^3); its symmetric Schur subtraction has positive sign.")
    print("Arithmetic: integer dyadic matrices and Fraction scalar traces; all int64 operation bounds checked.")
    print("Certificate bound:", ", ".join(f"{key}={value}" for key, value in STAT.items()))


if __name__ == "__main__":
    main()
