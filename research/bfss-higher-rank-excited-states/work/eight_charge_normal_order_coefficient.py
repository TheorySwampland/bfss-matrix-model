"""Sparse Gaussian-conjugated SU(3) charge coefficients in a JW frame.

For A = exp(-omega * |X|**2 / 2), ``build_charge(v, g, omega)`` gives

    A**(-1) D_v A = sum_r (u[r] cdag[r] + v[r] c[r])
                 + sum_(r,mu) (d[r,mu] cdag[r] + e[r,mu] c[r]) d_mu.

The charge convention is D_v = -i theta(gamma^I v) d_IA
 - g sum_(I<J) f_ABC X_I^A X_J^B theta^C(gamma^I gamma^J v).
There is no extra sqrt(2) or eight-charge normalization in this module.
The annihilation coefficient includes the invariant bilinear C map; it is
complex-linear, with no implicit conjugation of the supplied spinor.

Coordinates are real and flattened as mu = 8 * I + A. Fermion modes are
r = 8 * A + a, where a labels the lexicographic four-bit spinors having
at least two occupied bits among the first three. A scalar polynomial is
``{sorted_coordinate_index_tuple: complex_coefficient}``; ``()`` denotes
the constant. The coefficients use floating-point SU(3) structure constants,
while spinor phases, polynomial degrees, and monomial sparsity are explicit.

Run the bounded algebraic inspection from the research-unit root:
    uv run --no-project --with numpy python work/eight_charge_normal_order_coefficient.py
"""

from collections import defaultdict
from dataclasses import dataclass, field
from itertools import product
import json

import numpy as np


BITS = tuple(product((0, 1), repeat=4))
BIT_INDEX = {bits: index for index, bits in enumerate(BITS)}
NEGATIVE_BITS = tuple(bits for bits in BITS if sum(bits[:3]) >= 2)
NEGATIVE_INDEX = {bits: index for index, bits in enumerate(NEGATIVE_BITS)}
POSITIVE_BITS = tuple(bits for bits in BITS if sum(bits[:3]) <= 1)
TOP_BITS = ((0, 0, 0, 0), (0, 0, 0, 1))
SPATIAL_PAIR = tuple((i, j) for i in range(9) for j in range(i + 1, 9))


def gamma(spatial, bits):
    """Return (output bits, phase) for gamma[spatial] acting on one spinor."""
    if not 0 <= spatial < 9:
        raise ValueError("The spatial gamma index must lie in range(9).")
    bits = tuple(bits)
    if bits not in BIT_INDEX:
        raise ValueError("A basis spinor must contain four zero/one bits.")
    if spatial == 8:
        return bits, complex((-1) ** sum(bits))
    position = spatial // 2
    phase = complex((-1) ** sum(bits[:position]))
    target = list(bits)
    target[position] = 1 - target[position]
    if spatial % 2:
        phase *= 1j if bits[position] == 0 else -1j
    return tuple(target), phase


def charge_conjugation(bits):
    """Return the signed permutation C = gamma[1] gamma[3] gamma[5] gamma[7]."""
    phase = 1.0 + 0.0j
    for spatial in (7, 5, 3, 1):
        bits, factor = gamma(spatial, bits)
        phase *= factor
    return bits, phase


GAMMA_TARGET = np.empty((9, 16), dtype=np.int64)
GAMMA_PHASE = np.empty((9, 16), dtype=complex)
C_TARGET = np.empty(16, dtype=np.int64)
C_PHASE = np.empty(16, dtype=complex)
for _column, _bits in enumerate(BITS):
    for _spatial in range(9):
        _target, _phase = gamma(_spatial, _bits)
        GAMMA_TARGET[_spatial, _column] = BIT_INDEX[_target]
        GAMMA_PHASE[_spatial, _column] = _phase
    _target, _phase = charge_conjugation(_bits)
    C_TARGET[_column] = BIT_INDEX[_target]
    C_PHASE[_column] = _phase


def color_basis(n=3):
    """Trace-orthonormal Hermitian basis, matching moment_map_probe.py."""
    result = []
    for first in range(n):
        for second in range(first + 1, n):
            value = np.zeros((n, n), dtype=complex)
            value[first, second] = value[second, first] = 1 / np.sqrt(2)
            result.append(value)
            value = np.zeros((n, n), dtype=complex)
            value[first, second] = -1j / np.sqrt(2)
            value[second, first] = 1j / np.sqrt(2)
            result.append(value)
    for count in range(1, n):
        value = np.zeros((n, n), dtype=complex)
        value[np.arange(count), np.arange(count)] = 1 / np.sqrt(count * (count + 1))
        value[count, count] = -count / np.sqrt(count * (count + 1))
        result.append(value)
    return np.array(result)


BASIS = color_basis()
STRUCTURE = np.array([
    [[(-1j * np.trace((a @ b - b @ a) @ c)).real for c in BASIS]
     for b in BASIS] for a in BASIS
])
# Only remove roundoff in structural zeros, before any user coefficients enter.
STRUCTURE[np.abs(STRUCTURE) < 1e-14] = 0
STRUCTURE_TERM = tuple(
    (int(a), int(b), int(c), float(STRUCTURE[a, b, c]))
    for a, b, c in np.argwhere(STRUCTURE != 0)
)


def spinor_vector(charge):
    """Convert a basis index, four-bit tuple, or complex 16-vector to a vector."""
    if isinstance(charge, (int, np.integer)):
        if not 0 <= charge < 16:
            raise ValueError("A spinor basis index must lie in range(16).")
        result = np.zeros(16, dtype=complex)
        result[int(charge)] = 1
        return result
    value = np.asarray(charge)
    if value.shape == (4,):
        bits = tuple(value.tolist())
        if bits not in BIT_INDEX:
            raise ValueError("A basis spinor must contain four zero/one bits.")
        return spinor_vector(BIT_INDEX[bits])
    if value.shape != (16,):
        raise ValueError("A charge is a basis index, four-bit tuple, or 16-vector.")
    result = np.asarray(value, dtype=complex).copy()
    if not np.all(np.isfinite(result)):
        raise ValueError("Spinor coefficients must be finite.")
    return result


def real_spinor(index=0):
    """One normalized Majorana-real charge: (e_index + C e_index)/sqrt(2)."""
    result = spinor_vector(index)
    result[C_TARGET[index]] += C_PHASE[index]
    return result / np.sqrt(2)


def _polarized_mode(color, spinor):
    bits = BITS[spinor]
    if bits in NEGATIVE_INDEX:
        return True, 8 * color + NEGATIVE_INDEX[bits], 1.0 + 0.0j
    target = BITS[C_TARGET[spinor]]
    return False, 8 * color + NEGATIVE_INDEX[target], C_PHASE[spinor]


def _add_term(polynomial, monomial, coefficient):
    if coefficient != 0:
        polynomial[monomial] = polynomial.get(monomial, 0.0j) + coefficient
        if polynomial[monomial] == 0:
            del polynomial[monomial]


def evaluate_polynomial(polynomial, x):
    """Evaluate a sparse scalar polynomial at 72 real or complex coordinates."""
    coordinate = np.asarray(x).reshape(-1)
    if coordinate.size != 72:
        raise ValueError("X must contain 72 coordinates, ordinarily shaped (9, 8).")
    result = 0.0j
    for monomial, coefficient in polynomial.items():
        term = coefficient
        for index in monomial:
            term *= coordinate[index]
        result += term
    return result


poly_value = evaluate_polynomial


def differentiate_polynomial(polynomial, coordinate):
    """Differentiate a sparse scalar polynomial, preserving repeated-index factors."""
    result = {}
    for monomial, coefficient in polynomial.items():
        count = monomial.count(coordinate)
        if count:
            position = monomial.index(coordinate)
            _add_term(result, monomial[:position] + monomial[position + 1:],
                      count * coefficient)
    return result


@dataclass
class ChargeCoefficient:
    """Sparse normal-ordered coefficients and the exact JW frame permutation."""

    u: dict
    v: dict
    d: dict
    e: dict
    spinor: np.ndarray
    g: complex
    omega: complex
    gamma_target: np.ndarray = field(default_factory=lambda: GAMMA_TARGET, repr=False)
    gamma_phase: np.ndarray = field(default_factory=lambda: GAMMA_PHASE, repr=False)
    c_target: np.ndarray = field(default_factory=lambda: C_TARGET, repr=False)
    c_phase: np.ndarray = field(default_factory=lambda: C_PHASE, repr=False)

    def evaluate(self, x):
        """Return the numeric multiplication vectors (u, v), each of length 64."""
        result = []
        for coefficient in (self.u, self.v):
            value = np.zeros(64, dtype=complex)
            for mode, polynomial in coefficient.items():
                value[mode] = evaluate_polynomial(polynomial, x)
            result.append(value)
        return tuple(result)

    def derivative_matrix(self):
        """Return constant derivative coefficients (d, e), each shaped (64, 72)."""
        result = []
        for coefficient in (self.d, self.e):
            value = np.zeros((64, 72), dtype=complex)
            for (mode, coordinate), entry in coefficient.items():
                value[mode, coordinate] = entry
            result.append(value)
        return tuple(result)


def build_charge(charge, g=1.0, omega=1.0):
    """Build all multiplication and first-derivative coefficients of one charge.

    ``g`` and ``omega`` are numeric parameters. The normalized-coordinate
    eight-charge problem uses omega=1 and g=physical_omega**(-3/2).
    Arbitrary complex spinors are accepted, including a ninth real charge.
    """
    spinor = spinor_vector(charge)
    g, omega = complex(g), complex(omega)
    if not np.isfinite(g) or not np.isfinite(omega):
        raise ValueError("g and omega must be finite numbers.")
    u, v = defaultdict(dict), defaultdict(dict)
    d, e = {}, {}
    for source in np.flatnonzero(spinor):
        value = spinor[source]
        for spatial in range(9):
            target = GAMMA_TARGET[spatial, source]
            phase = GAMMA_PHASE[spatial, source] * value
            for color in range(8):
                creator, mode, factor = _polarized_mode(color, target)
                coordinate = 8 * spatial + color
                multiplication = u if creator else v
                derivative = d if creator else e
                _add_term(multiplication[mode], (coordinate,), 1j * omega * phase * factor)
                _add_term(derivative, (mode, coordinate), -1j * phase * factor)
        for first, second in SPATIAL_PAIR:
            intermediate = GAMMA_TARGET[second, source]
            target = GAMMA_TARGET[first, intermediate]
            phase = (GAMMA_PHASE[second, source]
                     * GAMMA_PHASE[first, intermediate] * value)
            for a, b, c, structure in STRUCTURE_TERM:
                creator, mode, factor = _polarized_mode(c, target)
                multiplication = u if creator else v
                monomial = (8 * first + a, 8 * second + b)
                _add_term(multiplication[mode], monomial, -g * structure * phase * factor)
    return ChargeCoefficient(
        {mode: polynomial for mode, polynomial in u.items() if polynomial},
        {mode: polynomial for mode, polynomial in v.items() if polynomial},
        d, e, spinor, g, omega,
    )


def _multiply_polynomial(first, second):
    result = {}
    for left, a in first.items():
        for right, b in second.items():
            _add_term(result, tuple(sorted(left + right)), a * b)
    return result


def self_check():
    """Check one dense-symbol evaluation and the complete top-pair scalar identity."""
    matrix = np.zeros((9, 16, 16), dtype=complex)
    for spatial in range(9):
        matrix[spatial, GAMMA_TARGET[spatial], np.arange(16)] = GAMMA_PHASE[spatial]
    identity = np.eye(16)
    for first in range(9):
        for second in range(9):
            assert np.array_equal(
                matrix[first] @ matrix[second] + matrix[second] @ matrix[first],
                2 * identity if first == second else np.zeros((16, 16)),
            )
    rng = np.random.default_rng(690612)
    x = rng.normal(size=(9, 8))
    spinor = rng.normal(size=16) + 1j * rng.normal(size=16)
    g, omega = 0.37, 1.23
    coefficient = build_charge(spinor, g=g, omega=omega)
    raw = 1j * omega * np.einsum("ia,irs,s->ar", x, matrix, spinor)
    for first, second in SPATIAL_PAIR:
        bracket = np.einsum("abc,a,b->c", STRUCTURE, x[first], x[second])
        raw -= g * bracket[:, None] * (matrix[first] @ matrix[second] @ spinor)[None, :]
    expected = [np.zeros(64, dtype=complex), np.zeros(64, dtype=complex)]
    for color in range(8):
        for source in range(16):
            creator, mode, factor = _polarized_mode(color, source)
            expected[0 if creator else 1][mode] += factor * raw[color, source]
    residual = max(np.max(np.abs(actual - correct))
                   for actual, correct in zip(coefficient.evaluate(x), expected))
    assert residual < 1e-12, residual

    top0, top1 = [build_charge(bits, g=g) for bits in TOP_BITS]
    assert top0.d == top1.d == {}
    scalar = {}
    for mode, right in top1.u.items():
        for monomial, value in _multiply_polynomial(top0.v.get(mode, {}), right).items():
            _add_term(scalar, monomial, value)
        for (derivative_mode, coordinate), value in top0.e.items():
            if derivative_mode == mode:
                for monomial, derivative in differentiate_polynomial(right, coordinate).items():
                    _add_term(scalar, monomial, value * derivative)
    expected_scalar = {}
    for a, b, c, structure in STRUCTURE_TERM:
        for first, second, third in product((0, 1), repeat=3):
            monomial = (8 * first + a, 8 * (2 + second) + b, 8 * (4 + third) + c)
            _add_term(expected_scalar, monomial,
                      -3j * g * structure * (1j ** (first + second + third)))
    scalar_residual = max((abs(scalar.get(key, 0) - expected_scalar.get(key, 0))
                           for key in scalar.keys() | expected_scalar.keys()), default=0)
    assert scalar_residual < 1e-12, scalar_residual
    majorana = real_spinor()
    transformed = np.zeros(16, dtype=complex)
    transformed[C_TARGET] = C_PHASE * majorana.conj()
    assert np.array_equal(majorana, transformed)
    return {
        "kind": "normal_order_coefficient_inspection",
        "coordinate_count": 72,
        "fermion_mode_count": 64,
        "nonzero_structure_constant_count": len(STRUCTURE_TERM),
        "dense_symbol_max_residual": float(residual),
        "top_pair_scalar_max_residual": float(scalar_residual),
        "top_pair_scalar_identity": "-3 i g f_ABC Z_1^A Z_2^B Z_3^C",
        "basis_charge_term_count": [{
            "bits": list(bits),
            "u": sum(map(len, entry.u.values())),
            "v": sum(map(len, entry.v.values())),
            "d": len(entry.d),
            "e": len(entry.e),
        } for bits in POSITIVE_BITS for entry in [build_charge(bits)]],
    }


if __name__ == "__main__":
    print(json.dumps(self_check()))
