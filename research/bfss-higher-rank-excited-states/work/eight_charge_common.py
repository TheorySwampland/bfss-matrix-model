"""Deterministic Gaussian-conjugated BFSS charge coefficients.

The source convention is {theta_r, theta_s}=delta_rs.  Fermion coordinates
use the complex Jordan--Wigner frame, with color-major creation modes whose
first three bits contain at least two ones.  A returned annihilator array is
a complex-linear covector: no conjugation belongs in its contraction.

Run the bounded coefficient check from the unit root with
uv run --no-project --with numpy --with scipy python work/eight_charge_common.py
"""

import os

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import itertools
import json
from functools import cached_property

import numpy as np

from moment_map_probe import STRUCTURE


BITS = tuple(itertools.product((0, 1), repeat=4))
POSITIVE = np.array([i for i, bits in enumerate(BITS) if sum(bits[:3]) <= 1])
NEGATIVE = np.array([i for i, bits in enumerate(BITS) if sum(bits[:3]) >= 2])
TOP = np.array([BITS.index((0, 0, 0, t)) for t in (0, 1)])
MIDDLE = np.array([i for i in POSITIVE if i not in TOP])
POSITIVE_ORDER = np.r_[MIDDLE, TOP]
SPATIAL_PAIR = tuple((i, j) for i in range(9) for j in range(i + 1, 9))


def _kron(factors):
    value = np.ones((1, 1), dtype=complex)
    for factor in factors:
        value = np.kron(value, factor)
    return value


def gamma_matrix():
    identity = np.eye(2)
    sign = np.diag([1, -1])
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    result = []
    for p in range(4):
        for flip in (x, y):
            result.append(_kron([sign] * p + [flip] + [identity] * (3 - p)))
    result.append(_kron([sign] * 4))
    return np.array(result)


GAMMA = gamma_matrix()
C = GAMMA[1] @ GAMMA[3] @ GAMMA[5] @ GAMMA[7]
GAMMA_PAIR = np.array([GAMMA[i] @ GAMMA[j] for i, j in SPATIAL_PAIR])
PARAMETER = np.eye(16, dtype=complex)[:, POSITIVE_ORDER].T
# <s, theta(e_a) theta(e_b) s> in the full complex coefficient frame.
VACUUM_COVARIANCE = np.zeros((16, 16), dtype=complex)
VACUUM_COVARIANCE[np.ix_(POSITIVE, NEGATIVE)] = C[np.ix_(POSITIVE, NEGATIVE)]


def adjoint_parameter(parameter):
    return C @ np.asarray(parameter).conj()


def split_coefficient(coefficient):
    """Split (...,8,16) coefficient tensors into (...,64) creator/covector."""
    value = np.asarray(coefficient)
    creator = value[..., NEGATIVE]
    annihilator = np.einsum(
        "...p,pn->...n", value[..., POSITIVE], C[np.ix_(POSITIVE, NEGATIVE)]
    )
    return creator.reshape(value.shape[:-2] + (64,)), annihilator.reshape(value.shape[:-2] + (64,))


class ChargeData:
    """A single q=A^-1 D_v A at a fixed dimensionless coupling g.

    symbol(X), symbol_jacobian(X), symbol_hessian() each return (creator,
    annihilator). Coordinate indices are flattened in spatial-major order.
    derivative_creation/annihilation have shape (72,64), independent of X.
    """

    def __init__(self, parameter, coupling):
        parameter = np.asarray(parameter, dtype=complex)
        if parameter.shape == ():
            parameter = np.eye(16, dtype=complex)[:, int(parameter)]
        if parameter.shape != (16,):
            raise ValueError("The charge parameter must have sixteen complex entries.")
        self.parameter = parameter
        self.coupling = float(coupling)
        self.kinetic_spinor = np.einsum("iab,b->ia", GAMMA, parameter)
        self.potential_spinor = np.einsum("iab,b->ia", GAMMA_PAIR, parameter)
        self.antisymmetric_spinor = np.zeros((9, 9, 16), dtype=complex)
        for vector, (i, j) in zip(self.potential_spinor, SPATIAL_PAIR):
            self.antisymmetric_spinor[i, j] = vector
            self.antisymmetric_spinor[j, i] = -vector
        raw = -1j * np.einsum("ab,is->ibas", np.eye(8), self.kinetic_spinor)
        self.derivative_creation, self.derivative_annihilation = split_coefficient(raw.reshape(72, 8, 16))

    def raw_symbol(self, x):
        x = np.asarray(x)
        if x.shape != (9, 8):
            raise ValueError("X must have shape (9,8).")
        first = np.array([i for i, _ in SPATIAL_PAIR])
        second = np.array([j for _, j in SPATIAL_PAIR])
        bracket = np.einsum("abc,pa,pb->pc", STRUCTURE, x[first], x[second], optimize=True)
        return (1j * np.einsum("ia,is->as", x, self.kinetic_spinor)
                - self.coupling * np.einsum("pa,ps->as", bracket, self.potential_spinor))

    def symbol(self, x):
        return split_coefficient(self.raw_symbol(x))

    def raw_symbol_jacobian(self, x):
        x = np.asarray(x)
        free = 1j * np.einsum("ba,ls->lbas", np.eye(8), self.kinetic_spinor)
        interaction = -self.coupling * np.einsum(
            "bca,jc,ljs->lbas", STRUCTURE, x, self.antisymmetric_spinor, optimize=True
        )
        return (free + interaction).reshape(72, 8, 16)

    def symbol_jacobian(self, x):
        return split_coefficient(self.raw_symbol_jacobian(x))

    @cached_property
    def _hessian(self):
        raw = -self.coupling * np.einsum(
            "bca,lms->lbmcas", STRUCTURE, self.antisymmetric_spinor
        ).reshape(72, 72, 8, 16)
        return split_coefficient(raw)

    def symbol_hessian(self):
        return self._hessian


def positive_charges(coupling):
    return [ChargeData(parameter, coupling) for parameter in PARAMETER]


def haar_frame(rng, degree):
    if degree == 0:
        return np.empty((64, 0), complex)
    normal = (rng.normal(size=(64, degree)) + 1j * rng.normal(size=(64, degree))) / np.sqrt(2)
    frame, triangular = np.linalg.qr(normal, mode="reduced")
    diagonal = np.diag(triangular)
    return frame * (diagonal / np.abs(diagonal))


def check():
    identity = np.eye(16)
    clifford = max(np.linalg.norm(GAMMA[i] @ GAMMA[j] + GAMMA[j] @ GAMMA[i]
                                 - 2 * int(i == j) * identity)
                   for i in range(9) for j in range(9))
    metric = max(np.linalg.norm(C.T - C), np.linalg.norm(C @ C - identity),
                 max(np.linalg.norm(g.T @ C - C @ g) for g in GAMMA))
    rng = np.random.default_rng(690801)
    x = rng.normal(size=(9, 8))
    direction = rng.normal(size=(9, 8))
    direction /= np.linalg.norm(direction)
    coupling = 0.2
    charges = positive_charges(coupling)
    error = {"clifford": float(clifford), "bilinear_metric": float(metric),
             "directional_symbol_jacobian": 0.0, "directional_symbol_hessian": 0.0,
             "creator_bar_derivative": 0.0, "annihilator_second_bar_derivative": 0.0}
    for charge in charges:
        jacobian = charge.raw_symbol_jacobian(x)
        step = 1e-5
        finite = (charge.raw_symbol(x + step * direction) - charge.raw_symbol(x - step * direction)) / (2 * step)
        analytic = np.einsum("m,mas->as", direction.ravel(), jacobian)
        error["directional_symbol_jacobian"] = max(error["directional_symbol_jacobian"], float(np.max(np.abs(finite - analytic))))
        ju, jv = charge.symbol_jacobian(x)
        hu, hv = charge.symbol_hessian()
        ju_forward, jv_forward = charge.symbol_jacobian(x + direction)
        error["directional_symbol_hessian"] = max(error["directional_symbol_hessian"],
            float(np.max(np.abs(ju_forward - ju - np.einsum("n,mnr->mr", direction.ravel(), hu)))),
            float(np.max(np.abs(jv_forward - jv - np.einsum("n,mnr->mr", direction.ravel(), hv)))))
        ju = ju.reshape(9, 8, 64)
        error["creator_bar_derivative"] = max(error["creator_bar_derivative"],
            float(np.max(np.abs(ju[:6:2] + 1j * ju[1:6:2]))))
        hv = hv.reshape(9, 8, 9, 8, 64)
        double_bar = (hv[:6:2, :, :6:2] + 1j * hv[1:6:2, :, :6:2]
                      + 1j * hv[:6:2, :, 1:6:2] - hv[1:6:2, :, 1:6:2])
        error["annihilator_second_bar_derivative"] = max(error["annihilator_second_bar_derivative"], float(np.max(np.abs(double_bar))))
    top0, top1 = charges[-2:]
    u0, v0 = top0.symbol(x)
    u1, _ = top1.symbol(x)
    ju1, _ = top1.symbol_jacobian(x)
    scalar = v0 @ u1 + np.sum(top0.derivative_annihilation * ju1)
    z = x[:6:2] + 1j * x[1:6:2]
    w = np.einsum("abc,a,b,c", STRUCTURE, z[0], z[1], z[2])
    error["top_pair_scalar"] = float(abs(scalar + 3j * coupling * w))
    assert max(error.values()) < 1e-8, error
    return {"kind": "deterministic_charge_coefficient_check", "maximum_error": error,
            "coordinate_shape": [9, 8], "fermion_mode_count": 64,
            "positive_parameter_bits": [BITS[i] for i in POSITIVE_ORDER],
            "coupling": coupling}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
