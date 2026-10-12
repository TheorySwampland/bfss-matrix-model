"""Coherent Gaussian word jets after four, five, and six BFSS charges.

This evaluates deterministic amplitudes at a generic SU(3) configuration.
It does not estimate a norm by sampling amplitude squares. The four-charge
state is the exact five-word expansion of the four-Gaussian closure formula.
Its full 72-coordinate first and second jets permit two further differential
charges to be applied without dropping derivative terms. All g powers remain.

Run from the research-unit root with
uv run --no-project --with numpy --with scipy python work/eight_charge_gaussian_jet.py
"""

import os

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

from dataclasses import dataclass
from itertools import combinations
import json
import time

import numpy as np

from eight_charge_common import BITS, NEGATIVE, STRUCTURE, haar_frame, positive_charges


@dataclass
class Jet:
    value: np.ndarray
    gradient: np.ndarray | None = None
    hessian: np.ndarray | None = None

    def __add__(self, other):
        other = as_jet(other)
        if self.gradient is None:
            gradient = other.gradient
        elif other.gradient is None:
            gradient = self.gradient
        else:
            gradient = self.gradient + other.gradient
        if self.hessian is None:
            hessian = other.hessian
        elif other.hessian is None:
            hessian = self.hessian
        else:
            hessian = self.hessian + other.hessian
        return Jet(self.value + other.value, gradient, hessian)

    def __neg__(self):
        return Jet(-self.value, None if self.gradient is None else -self.gradient,
                   None if self.hessian is None else -self.hessian)

    def __sub__(self, other):
        return self + -as_jet(other)


def as_jet(value):
    return value if isinstance(value, Jet) else Jet(np.asarray(value, dtype=complex))


def contraction(expression, *arguments, order=1):
    """An einsum and its exact first or second product-rule derivative."""
    arguments = [as_jet(argument) for argument in arguments]
    inputs, output = expression.split("->")
    inputs = inputs.split(",")
    values = [argument.value for argument in arguments]
    value = np.einsum(expression, *values, optimize=True)
    gradient = None
    hessian = None
    for index, argument in enumerate(arguments):
        if argument.gradient is None:
            continue
        derivative_inputs = inputs.copy()
        derivative_inputs[index] = "Z" + derivative_inputs[index]
        derivative_values = values.copy()
        derivative_values[index] = argument.gradient
        term = np.einsum(
            ",".join(derivative_inputs) + "->Z" + output,
            *derivative_values,
            optimize=True,
        )
        gradient = term if gradient is None else gradient + term
    if order >= 2:
        for index, argument in enumerate(arguments):
            if argument.hessian is None:
                continue
            derivative_inputs = inputs.copy()
            derivative_inputs[index] = "ZY" + derivative_inputs[index]
            derivative_values = values.copy()
            derivative_values[index] = argument.hessian
            term = np.einsum(
                ",".join(derivative_inputs) + "->ZY" + output,
                *derivative_values,
                optimize=True,
            )
            hessian = term if hessian is None else hessian + term
        for first, second in combinations(range(len(arguments)), 2):
            if arguments[first].gradient is None or arguments[second].gradient is None:
                continue
            derivative_inputs = inputs.copy()
            derivative_inputs[first] = "Z" + derivative_inputs[first]
            derivative_inputs[second] = "Y" + derivative_inputs[second]
            derivative_values = values.copy()
            derivative_values[first] = arguments[first].gradient
            derivative_values[second] = arguments[second].gradient
            term = np.einsum(
                ",".join(derivative_inputs) + "->ZY" + output,
                *derivative_values,
                optimize=True,
            )
            term = term + term.swapaxes(0, 1)
            hessian = term if hessian is None else hessian + term
    return Jet(value, gradient, hessian)


@dataclass
class LinearJet:
    creation: Jet
    annihilation: Jet

    @property
    def value(self):
        return np.concatenate((self.creation.value, self.annihilation.value))

    @property
    def gradient(self):
        first = self.creation.gradient
        second = self.annihilation.gradient
        if first is None:
            first = np.zeros((72, 64), complex)
        if second is None:
            second = np.zeros((72, 64), complex)
        return np.concatenate((first, second), axis=-1)

    @property
    def hessian(self):
        first = self.creation.hessian
        second = self.annihilation.hessian
        if first is None:
            first = np.zeros((72, 72, 64), complex)
        if second is None:
            second = np.zeros((72, 72, 64), complex)
        return np.concatenate((first, second), axis=-1)


@dataclass
class Word:
    coefficient: Jet
    factors: tuple[LinearJet, ...]


def creator(vector):
    return LinearJet(as_jet(vector), as_jet(np.zeros(64, complex)))


def symbol_jet(charge, x, order=1):
    creation, annihilation = charge.symbol(x)
    dc, da = charge.symbol_jacobian(x)
    hc, ha = charge.symbol_hessian() if order >= 2 else (None, None)
    return LinearJet(Jet(creation, dc, hc), Jet(annihilation, da, ha))


def superpotential_jet(x, coupling, order=1):
    z = x[:6:2] + 1j * x[1:6:2]
    value = np.einsum("abc,a,b,c", STRUCTURE, z[0], z[1], z[2])
    gradient_z = np.array([
        np.einsum("abc,b,c->a", STRUCTURE, z[1], z[2]),
        np.einsum("abc,a,c->b", STRUCTURE, z[0], z[2]),
        np.einsum("abc,a,b->c", STRUCTURE, z[0], z[1]),
    ])
    hessian_z = np.zeros((3, 8, 3, 8), complex)
    hessian_z[0, :, 1, :] = np.einsum("abc,c->ab", STRUCTURE, z[2])
    hessian_z[0, :, 2, :] = np.einsum("abc,b->ac", STRUCTURE, z[1])
    hessian_z[1, :, 2, :] = np.einsum("abc,a->bc", STRUCTURE, z[0])
    hessian_z[1, :, 0, :] = hessian_z[0, :, 1, :].T
    hessian_z[2, :, 0, :] = hessian_z[0, :, 2, :].T
    hessian_z[2, :, 1, :] = hessian_z[1, :, 2, :].T
    gradient = np.zeros((9, 8), complex)
    gradient[:6:2] = gradient_z
    gradient[1:6:2] = 1j * gradient_z
    hessian = np.zeros((9, 8, 9, 8), complex)
    for i in range(6):
        for j in range(6):
            hessian[i, :, j, :] = (1j ** (i % 2 + j % 2)) * hessian_z[i // 2, :, j // 2, :]
    factor = -3j * coupling
    third = None
    if order >= 2:
        third = np.zeros((9, 8, 9, 8, 9, 8), complex)
        for i in range(6):
            for j in range(6):
                for k in range(6):
                    planes = (i // 2, j // 2, k // 2)
                    if len(set(planes)) != 3:
                        continue
                    permutation = tuple(planes.index(axis) for axis in range(3))
                    color_tensor = STRUCTURE.transpose(permutation)
                    third[i, :, j, :, k, :] = (1j ** (i % 2 + j % 2 + k % 2)) * color_tensor
        third = factor * third.reshape(72, 72, 72)
    return Jet(factor * value, factor * gradient.ravel(),
               factor * hessian.reshape(72, 72) if order >= 2 else None), Jet(
        factor * gradient.ravel(), factor * hessian.reshape(72, 72), third
    )


def pfaffian(matrix):
    """Small complex skew-matrix Pfaffian with complete row pivoting."""
    matrix = np.asarray(matrix, complex).copy()
    n = len(matrix)
    if n % 2:
        return 0j
    answer = 1 + 0j
    for k in range(0, n - 1, 2):
        pivot = k + 1 + int(np.argmax(np.abs(matrix[k, k + 1:])))
        value = matrix[k, pivot]
        if value == 0:
            return 0j
        if pivot != k + 1:
            matrix[[k + 1, pivot]] = matrix[[pivot, k + 1]]
            matrix[:, [k + 1, pivot]] = matrix[:, [pivot, k + 1]]
            answer = -answer
        value = matrix[k, k + 1]
        answer *= value
        if k + 2 < n:
            a = matrix[k, k + 2:]
            b = matrix[k + 1, k + 2:]
            matrix[k + 2:, k + 2:] += (np.outer(b, a) - np.outer(a, b)) / value
    return answer


def vacuum_word(factors):
    if len(factors) % 2:
        return 0j
    if not factors:
        return 1 + 0j
    factors = np.asarray(factors)
    upper = np.triu(factors[:, 64:] @ factors[:, :64].T, 1)
    return pfaffian(upper - upper.T)


def pfaffian_batch(matrix):
    """Pivoted Pfaffians of a broadcast batch of small skew matrices."""
    matrix = np.asarray(matrix)
    shape = matrix.shape[:-2]
    n = matrix.shape[-1]
    if n % 2:
        return np.zeros(shape, complex)
    if n == 0:
        return np.ones(shape, complex)
    work = matrix.reshape(-1, n, n).copy()
    batch = np.arange(len(work))
    answer = np.ones(len(work), complex)
    for k in range(0, n - 1, 2):
        pivot = k + 1 + np.argmax(np.abs(work[:, k, k + 1:]), axis=1)
        selected_row = work[batch, pivot].copy()
        work[batch, pivot] = work[:, k + 1]
        work[:, k + 1] = selected_row
        selected_column = work[batch, :, pivot].copy()
        work[batch, :, pivot] = work[:, :, k + 1]
        work[:, :, k + 1] = selected_column
        answer *= np.where(pivot == k + 1, 1, -1)
        value = work[:, k, k + 1]
        answer *= value
        if k + 2 < n:
            a = work[:, k, k + 2:]
            b = work[:, k + 1, k + 2:]
            safe = np.where(value == 0, 1, value)
            work[:, k + 2:, k + 2:] += (
                b[:, :, None] * a[:, None, :] - a[:, :, None] * b[:, None, :]
            ) / safe[:, None, None]
    return answer.reshape(shape)


def vacuum_word_batch(factors):
    """Gaussian contraction with arbitrary leading broadcast indices."""
    if not factors:
        return np.asarray(1 + 0j)
    shape = np.broadcast_shapes(*(factor.shape[:-1] for factor in factors))
    if len(factors) % 2:
        return np.zeros(shape, complex)
    matrix = np.zeros(shape + (len(factors), len(factors)), complex)
    for first in range(len(factors)):
        for second in range(first + 1, len(factors)):
            value = np.sum(factors[first][..., 64:] * factors[second][..., :64], axis=-1)
            matrix[..., first, second] = value
            matrix[..., second, first] = -value
    return pfaffian_batch(matrix)


def bra_word(frame):
    frame = np.asarray(frame)
    if frame.shape[0] != 64:
        raise ValueError("A Slater frame must have shape (64, degree).")
    return [np.r_[np.zeros(64, complex), frame[:, j].conj()]
            for j in reversed(range(frame.shape[1]))]


class FourChargeJet:
    """Exact state q_second q_first q_top0 q_top1 A, divided by A.

    Indices first, second, and next_charge address the six middle parameters
    in eight_charge_common.MIDDLE. No eight-charge normalization 1/16 is
    included. The default first pair is bits 0010, 0011.
    """

    def __init__(self, x, coupling, first=0, second=1, charges=None, order=1):
        self.x = np.asarray(x, dtype=complex)
        self.coupling = coupling
        self.order = order
        contract = lambda expression, *arguments: contraction(expression, *arguments, order=order)
        self.charges = positive_charges(coupling) if charges is None else charges
        q1, q2 = self.charges[first], self.charges[second]
        t0, t1 = self.charges[-2:]
        w1, w2 = symbol_jet(q1, self.x, order), symbol_jet(q2, self.x, order)
        c1, a1 = q1.symbol_jacobian(self.x)
        hc1, ha1 = q1.symbol_hessian()
        j1c, j1a = Jet(c1, hc1), Jet(a1, ha1)
        d2c, d2a = q2.derivative_creation, q2.derivative_annihilation

        u_value, _ = t0.symbol(self.x)
        v_value, _ = t1.symbol(self.x)
        du_value, _ = t0.symbol_jacobian(self.x)
        dv_value, _ = t1.symbol_jacobian(self.x)
        hu, _ = t0.symbol_hessian()
        hv, _ = t1.symbol_hessian()
        u = Jet(u_value, du_value, hu if order >= 2 else None)
        v = Jet(v_value, dv_value, hv if order >= 2 else None)
        du, dv = Jet(du_value, hu), Jet(dv_value, hv)
        scalar, dscalar = superpotential_jet(self.x, coupling, order)

        beta = (contract("mr,r->m", d2a, w1.creation)
                + contract("mr,r->m", d2c, w1.annihilation))
        j_u = contract("mr,r->m", j1a, u)
        j_v = contract("mr,r->m", j1a, v)
        d_u = contract("mr,r->m", d2a, u)
        d_v = contract("mr,r->m", d2a, v)
        alpha = contract("m,m->", j_u, d_v) - contract("m,m->", j_v, d_u)
        r = (contract("mr,m->r", d2c, j_u)
             - contract("mr,m->r", j1c, d_u)
             + contract("m,mr->r", beta, du))
        s = (contract("mr,m->r", d2c, j_v)
             - contract("mr,m->r", j1c, d_v)
             + contract("m,mr->r", beta, dv))
        correction_scalar = alpha + contract("m,m->", beta, dscalar)

        one = as_jet(1)
        self.words = (
            Word(scalar, (w2, w1)),
            Word(one, (w2, w1, creator(u), creator(v))),
            Word(correction_scalar, ()),
            Word(one, (creator(r), creator(v))),
            Word(one, (creator(u), creator(s))),
        )
        self.closure_error = {
            "omega_vacuum": float(abs(np.sum(d2a * c1))),
            "omega_creation_pair": float(np.linalg.norm(d2c.T @ c1 - c1.T @ d2c)),
        }

    def amplitude(self, frame, gradient=False):
        """Overlap with the ordered Slater frame, optionally its full first jet."""
        bra = bra_word(frame)
        answer = 0j
        derivative = np.zeros(72, complex)
        for word in self.words:
            factors = [factor.value for factor in word.factors]
            value = vacuum_word(bra + factors)
            answer += word.coefficient.value * value
            if not gradient:
                continue
            if word.coefficient.gradient is not None:
                derivative += word.coefficient.gradient * value
            for index, factor in enumerate(word.factors):
                replacements = factor.gradient
                for mu in range(72):
                    replaced = factors.copy()
                    replaced[index] = replacements[mu]
                    derivative[mu] += word.coefficient.value * vacuum_word(bra + replaced)
        return (answer, derivative) if gradient else answer

    def amplitude_after_charge(self, frame, next_charge=2):
        """Exact fifth-charge amplitude including every coordinate derivative."""
        bra = bra_word(frame)
        charge = self.charges[next_charge]
        c, a = charge.symbol(self.x)
        symbol = np.r_[c, a]
        derivative = np.concatenate((charge.derivative_creation,
                                     charge.derivative_annihilation), axis=1)
        answer = 0j
        for word in self.words:
            factors = [factor.value for factor in word.factors]
            answer += word.coefficient.value * vacuum_word(bra + [symbol] + factors)
            if word.coefficient.gradient is not None:
                for mu in range(72):
                    answer += word.coefficient.gradient[mu] * vacuum_word(bra + [derivative[mu]] + factors)
            for index, factor in enumerate(word.factors):
                replacements = factor.gradient
                for mu in range(72):
                    replaced = factors.copy()
                    replaced[index] = replacements[mu]
                    answer += word.coefficient.value * vacuum_word(bra + [derivative[mu]] + replaced)
        return answer

    def amplitude_after_two_charges(self, frame, first=2, second=3, detail=False):
        """Exact six-charge amplitude from the second coordinate jet.

        The two added charges act in chronological order first, second.
        Every second derivative is contracted in a 72 by 72 batch. This is
        a deterministic coherent amplitude, not a norm estimator.
        """
        if self.order < 2:
            raise ValueError("Construct FourChargeJet(..., order=2) for six charges.")
        bra = bra_word(frame)
        qa, qb = self.charges[first], self.charges[second]
        wa = np.concatenate(qa.symbol(self.x))
        wb = np.concatenate(qb.symbol(self.x))
        dwa = np.concatenate(qa.symbol_jacobian(self.x), axis=1)
        da = np.concatenate((qa.derivative_creation, qa.derivative_annihilation), axis=1)
        db = np.concatenate((qb.derivative_creation, qb.derivative_annihilation), axis=1)
        double_prefix = bra + [db[:, None, :], da[None, :, :]]
        result = {"multiplication": 0j, "symbol_derivative": 0j,
                  "first_state_derivative": 0j, "second_state_derivative": 0j}
        for word in self.words:
            coefficient = word.coefficient.value
            factors = [factor.value for factor in word.factors]
            gradients = [factor.gradient for factor in word.factors]
            result["multiplication"] += coefficient * vacuum_word(bra + [wb, wa] + factors)
            result["symbol_derivative"] += coefficient * np.sum(
                vacuum_word_batch(bra + [db, dwa] + factors))

            for prefix in (bra + [db, wa], bra + [wb, da]):
                if word.coefficient.gradient is not None:
                    result["first_state_derivative"] += np.sum(
                        word.coefficient.gradient * vacuum_word_batch(prefix + factors))
                for index, gradient in enumerate(gradients):
                    replaced = factors.copy()
                    replaced[index] = gradient
                    result["first_state_derivative"] += coefficient * np.sum(
                        vacuum_word_batch(prefix + replaced))

            if word.coefficient.hessian is not None:
                result["second_state_derivative"] += np.sum(
                    word.coefficient.hessian * vacuum_word_batch(double_prefix + factors))
            for index, factor in enumerate(word.factors):
                if word.coefficient.gradient is not None:
                    replaced = factors.copy()
                    replaced[index] = gradients[index][None, :, :]
                    result["second_state_derivative"] += np.sum(
                        word.coefficient.gradient[:, None]
                        * vacuum_word_batch(double_prefix + replaced))
                    replaced[index] = gradients[index][:, None, :]
                    result["second_state_derivative"] += np.sum(
                        word.coefficient.gradient[None, :]
                        * vacuum_word_batch(double_prefix + replaced))
                if factor.creation.hessian is not None or factor.annihilation.hessian is not None:
                    replaced = factors.copy()
                    replaced[index] = factor.hessian
                    result["second_state_derivative"] += coefficient * np.sum(
                        vacuum_word_batch(double_prefix + replaced))
            for left, right in combinations(range(len(factors)), 2):
                for transpose in (False, True):
                    replaced = factors.copy()
                    replaced[left] = gradients[left][None, :, :] if transpose else gradients[left][:, None, :]
                    replaced[right] = gradients[right][:, None, :] if transpose else gradients[right][None, :, :]
                    result["second_state_derivative"] += coefficient * np.sum(
                        vacuum_word_batch(double_prefix + replaced))
        if detail:
            return {**result, "total": sum(result.values())}
        return sum(result.values())

    def stored_jet_bytes(self):
        arrays = {}
        for word in self.words:
            jets = [word.coefficient]
            for factor in word.factors:
                jets.extend((factor.creation, factor.annihilation))
            for jet in jets:
                for array in (jet.value, jet.gradient, jet.hessian):
                    if isinstance(array, np.ndarray):
                        arrays[id(array)] = array
        return sum(array.nbytes for array in arrays.values())


def basis_frame(modes):
    return np.eye(64, dtype=complex)[:, list(modes)]


def check_witness():
    x = np.zeros((9, 8))
    x[0, 0] = x[2, 1] = x[4, 6] = 1
    state = FourChargeJet(x, 1 / np.sqrt(2))
    negative_bits = [BITS[i] for i in NEGATIVE]
    modes = [48 + negative_bits.index(bits)
             for bits in ((1, 1, 0, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 1, 1, 1))]
    scalar = state.amplitude(basis_frame([]))
    fourth = state.amplitude(basis_frame(modes))
    pair_square = 0j
    for first in combinations(range(4), 2):
        second = tuple(i for i in range(4) if i not in first)
        sign = (-1) ** sum(i > j for i in first for j in second)
        pair_square += sign * state.amplitude(basis_frame([modes[i] for i in first])) * state.amplitude(basis_frame([modes[i] for i in second]))
    defect = 2 * scalar * fourth - pair_square
    assert abs(scalar + 12) < 1e-10, scalar
    assert abs(defect - 18) < 1e-10, defect
    return {"four_charge_scalar": [scalar.real, scalar.imag],
            "gaussian_defect": [defect.real, defect.imag],
            "maximum_closure_error": max(state.closure_error.values())}


def main():
    witness = check_witness()
    rng = np.random.default_rng(690808)
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    coupling = 0.2
    start = time.perf_counter()
    state = FourChargeJet(x, coupling)
    construction_seconds = time.perf_counter() - start
    direction = rng.normal(size=(9, 8))
    direction /= np.linalg.norm(direction)
    even_frame = haar_frame(rng, 2)
    value, gradient = state.amplitude(even_frame, gradient=True)
    step = 1e-5
    forward = FourChargeJet(x + step * direction, coupling, charges=state.charges)
    backward = FourChargeJet(x - step * direction, coupling, charges=state.charges)
    finite = (forward.amplitude(even_frame) - backward.amplitude(even_frame)) / (2 * step)
    exact = gradient @ direction.ravel()
    gradient_error = abs(finite - exact) / max(1, abs(exact))
    assert gradient_error < 1e-7, (finite, exact, gradient_error)
    amplitudes = []
    for degree in (1, 3, 5):
        frame = haar_frame(rng, degree)
        start = time.perf_counter()
        amplitude = state.amplitude_after_charge(frame)
        amplitudes.append({"exterior_degree": degree,
                           "amplitude": [float(amplitude.real), float(amplitude.imag)],
                           "seconds": time.perf_counter() - start})
    start = time.perf_counter()
    second_state = FourChargeJet(x, coupling, charges=state.charges, order=2)
    second_construction_seconds = time.perf_counter() - start
    hessian_errors = []
    for exact_word, forward_word, backward_word in zip(second_state.words, forward.words, backward.words):
        jet_triples = [(exact_word.coefficient, forward_word.coefficient, backward_word.coefficient)]
        for exact_factor, forward_factor, backward_factor in zip(exact_word.factors, forward_word.factors, backward_word.factors):
            for component in ("creation", "annihilation"):
                jet_triples.append(tuple(getattr(factor, component) for factor in (exact_factor, forward_factor, backward_factor)))
        for exact_jet, forward_jet, backward_jet in jet_triples:
            if exact_jet.hessian is None:
                continue
            finite_hessian = (forward_jet.gradient - backward_jet.gradient) / (2 * step)
            contracted_hessian = np.einsum("m,m...->...", direction.ravel(), exact_jet.hessian)
            hessian_errors.append(float(np.max(np.abs(finite_hessian - contracted_hessian))
                                        / max(1, np.max(np.abs(contracted_hessian)))))
    assert max(hessian_errors) < 1e-7, max(hessian_errors)
    six_amplitudes = []
    for degree in (0, 2, 4, 6):
        frame = haar_frame(rng, degree)
        start = time.perf_counter()
        amplitude = second_state.amplitude_after_two_charges(frame)
        six_amplitudes.append({"exterior_degree": degree,
                               "amplitude": [float(amplitude.real), float(amplitude.imag)],
                               "seconds": time.perf_counter() - start})
        if degree == 0:
            reversed_amplitude = second_state.amplitude_after_two_charges(frame, first=3, second=2)
            anticommutator_error = abs(amplitude + reversed_amplitude) / max(1, abs(amplitude))
            assert anticommutator_error < 1e-10, (amplitude, reversed_amplitude)
    print(json.dumps({
        "kind": "deterministic_coherent_gaussian_jet",
        "seed": 690808,
        "coupling": coupling,
        "gaussian_conjugation": "A=exp(-|X|^2/2); reported polynomial amplitudes divide by A",
        "four_charge_order_rightmost_first": ["top1", "top0", "0010", "0011"],
        "fifth_parameter_bits": "0100",
        "word_count": len(state.words),
        "stored_word_jet_bytes": state.stored_jet_bytes(),
        "construction_seconds": construction_seconds,
        "closure_error": state.closure_error,
        "directional_gradient_relative_error": float(gradient_error),
        "second_jet_stored_bytes": second_state.stored_jet_bytes(),
        "second_jet_construction_seconds": second_construction_seconds,
        "directional_hessian_relative_error": max(hessian_errors),
        "six_charge_anticommutator_relative_error": float(anticommutator_error),
        "witness": witness,
        "five_charge_amplitude": amplitudes,
        "six_charge_amplitude": six_amplitudes,
        "scope": "Exact finite-g five/six-charge amplitude functionals in every allowed exterior grade; selected deterministic Slater frames evaluated. No full norm or energy estimate.",
    }, indent=2))


if __name__ == "__main__":
    main()
