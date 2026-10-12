"""Exact coefficient propagation in the common coupling g.

This module leaves the fixed-coupling forest engine unchanged.  The same
derivative forests and Wick components carry coefficient tensors rather
than sampled coupling values: S=S0+g*S1, B=B0+g*B1, T=g*T1.  Tensor
contractions and exterior multiplication use coefficient convolution.

Run a bounded comparison with the fixed-coupling evaluator:
uv run --no-project --with numpy --with scipy --with opt_einsum \
    python work/eight_charge_forest_polynomial.py --count 6 --degree 0
"""

from __future__ import annotations

import os

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import argparse
import itertools
import json
import math
from pathlib import Path
import time

import numpy as np

from eight_charge_common import (
    ChargeData, PARAMETER, SPATIAL_PAIR, adjoint_parameter, haar_frame,
    split_coefficient,
)
from eight_charge_forest import (
    ForestChargeEvaluator, ForestBudgetExceeded, _AmplitudeContext,
    _antisymmetry_table, _inversion_sign, _wedge,
)
from eight_charge_forest_basis import iter_wick_matchings
from eight_charge_forest_polynomial_tensor import PolyTensor, contract_polynomial
from moment_map_probe import STRUCTURE


def _constant(value, offset=0):
    return PolyTensor(np.asarray(value, dtype=complex)[None, ...], offset=offset)


def _polynomial_wedge(left, left_degree, right, right_degree, dimension):
    """Convolve coefficient arrays while retaining the exterior signs."""
    a, b = left.coefficients, right.coefficients
    offset = left.offset + right.offset
    count = a.shape[0] + b.shape[0] - 1
    result = np.zeros((count, math.comb(dimension, left_degree + right_degree)), complex)
    if left_degree == 0:
        for i, value in enumerate(a[:, 0]):
            result[i:i + len(b)] += value * b
    elif right_degree == 0:
        for j, value in enumerate(b[:, 0]):
            result[j:j + len(a)] += value * a
    else:
        for i, av in enumerate(a):
            for j, bv in enumerate(b):
                result[i + j] += _wedge(av, left_degree, bv, right_degree, dimension)
    return PolyTensor(result, offset=offset)


class ForestPolynomialEvaluator(ForestChargeEvaluator):
    """Return coefficients a[p] with amplitude(g)=sum_p a[p]*g**p.

    Constructor ChargeData couplings are replaced by one: the returned
    polynomial uses a new common variable g.  Positive trial constructors
    include the normalization 1/16 exactly as the fixed-coupling engine.
    """

    def __init__(self, charges, normalization=1.0):
        super().__init__([ChargeData(charge.parameter, 1.0) for charge in charges],
                         normalization=normalization, factorized_triple=True)

    @classmethod
    def positive(cls, *, adjoint=None):
        charges = [ChargeData(v, 1.0) for v in PARAMETER]
        if adjoint is not None:
            charges.insert(0, ChargeData(adjoint_parameter(PARAMETER[adjoint]), 1.0))
        return cls(charges, normalization=1 / 16)

    def coefficients(self, x, frame, *, max_seconds=None, max_diagrams=None,
                     return_statistics=False):
        context = _PolynomialContext(self, np.asarray(x), np.asarray(frame),
                                     max_seconds, max_diagrams)
        coefficient = context.evaluate() * self.normalization
        statistics = context.statistics()
        return (coefficient, statistics) if return_statistics else coefficient


class _PolynomialContext(_AmplitudeContext):
    def __init__(self, evaluator, x, frame, max_seconds, max_diagrams):
        super().__init__(evaluator, x, frame, max_seconds, max_diagrams)
        first = np.array([i for i, _ in SPATIAL_PAIR])
        second = np.array([j for _, j in SPATIAL_PAIR])
        bracket = np.einsum("abc,pa,pb->pc", STRUCTURE, x[first], x[second], optimize=True)
        self.single_polynomial = []
        for charge in evaluator.charges:
            free = split_coefficient(1j * np.einsum("ia,is->as", x, charge.kinetic_spinor))
            interaction = split_coefficient(-np.einsum("pa,ps->as", bracket, charge.potential_spinor))
            self.single_polynomial.append((free, interaction))
        self.coefficient_absolute_diagram_sum = None
        self.coefficient_cancellation_ratio = None

    def statistics(self):
        # The parent implementation expects cached arrays; polynomial
        # tensors expose the same numerical payload through coefficients.
        block = self.block_cache
        self.block_cache = {key: value.coefficients for key, value in block.items()}
        result = super().statistics()
        self.block_cache = block
        result.update({
            "coupling_polynomial": True,
            "coefficient_absolute_diagram_sum_before_normalization": self.coefficient_absolute_diagram_sum,
            "coefficient_cancellation_ratio": self.coefficient_cancellation_ratio,
        })
        return result

    def _block(self, block, pairs):
        paired = {i for pair in pairs for i in pair}
        ann = sum(1 << i for i, _ in pairs)
        external = tuple(i not in paired for i in block)
        key = (block, ann & sum(1 << i for i in block), external)
        if key in self.block_cache:
            return self.block_cache[key]
        if len(block) == 1:
            i = block[0]
            mode = int(bool(ann & (1 << i)))
            tensor = np.array([self.single_polynomial[i][power][mode] for power in range(2)])
            if external[0]:
                tensor = tensor @ self.frame
        elif len(block) == 2:
            free, interaction = self.evaluator._spin_block(block, ann)
            tensor = np.array([
                np.einsum("AC,ab->AaCb", np.eye(8), free).reshape(64, 64),
                1j * np.einsum("JAC,Jab->AaCb", self.color_linear, interaction).reshape(64, 64),
            ])
            for axis in reversed(range(2)):
                if external[axis]:
                    tensor = np.tensordot(tensor, self.frame, axes=(axis + 1, 0))
                    tensor = np.moveaxis(tensor, -1, axis + 1)
        else:
            raise ValueError("Cubic blocks must retain their separate color and spin factors.")
        result = PolyTensor(tensor)
        self.block_cache[key] = result
        return result

    def _component(self, blocks, pairs):
        key = (blocks, pairs)
        if key in self.component_cache:
            self.component_hits += 1
            return self.component_cache[key]
        self.component_evaluations += 1
        paired = {i for pair in pairs for i in pair}
        remaining = tuple(sorted(i for block in blocks for i in block if i not in paired))
        degree = len(remaining)
        if any(len(block) == 3 and any(i in block and j in block for i, j in pairs)
               for block in blocks):
            result = degree, _constant(np.zeros(math.comb(self.degree, degree), complex)), remaining
            self.component_cache[key] = result
            return result
        if any(len(block) == 3 for block in blocks):
            arrays, labels, output = self._factorized_component(blocks, pairs, remaining)
        else:
            edge = {i: p for p, pair in enumerate(pairs) for i in pair}
            external = {i: len(pairs) + p for p, i in enumerate(remaining)}
            arrays = [self._block(block, pairs) for block in blocks]
            labels = [[edge.get(i, external.get(i)) for i in block] for block in blocks]
            output = [external[i] for i in remaining]
        start = time.perf_counter()
        tensor = contract_polynomial(arrays, labels, output)
        self.contraction_seconds += time.perf_counter() - start
        if degree <= 1:
            form = tensor.coefficients.reshape(len(tensor.coefficients), -1)
        else:
            index, sign = _antisymmetry_table(self.degree, degree)
            form = tensor.coefficients.reshape(len(tensor.coefficients), -1)[:, index] @ sign
        result = degree, PolyTensor(form, offset=tensor.offset), remaining
        self.component_cache[key] = result
        return result

    def _factorized_component(self, blocks, pairs, remaining):
        mode_label = {i: (2 * p, 2 * p + 1) for p, pair in enumerate(pairs) for i in pair}
        outside = {i: (2 * len(pairs) + 3 * p,
                       2 * len(pairs) + 3 * p + 1,
                       2 * len(pairs) + 3 * p + 2)
                   for p, i in enumerate(remaining)}
        ann = sum(1 << i for i, _ in pairs)
        arrays, labels = [], []
        for block in blocks:
            if len(block) == 3:
                color, spin = [], []
                for i in block:
                    if i in mode_label:
                        a, b = mode_label[i]
                    else:
                        a, b, external = outside[i]
                        arrays.append(_constant(self.frame.reshape(8, 8, self.degree)))
                        labels.append([a, b, external])
                    color.append(a)
                    spin.append(b)
                arrays.extend([_constant(STRUCTURE),
                               _constant(self.evaluator._spin_block(block, ann), offset=1)])
                labels.extend([color, spin])
            else:
                shape, index = [], []
                for i in block:
                    if i in mode_label:
                        shape.extend((8, 8))
                        index.extend(mode_label[i])
                    else:
                        shape.append(self.degree)
                        index.append(outside[i][2])
                value = self._block(block, pairs)
                arrays.append(PolyTensor(value.coefficients.reshape((len(value.coefficients),) + tuple(shape)),
                                         offset=value.offset))
                labels.append(index)
        return arrays, labels, [outside[i][2] for i in remaining]

    def evaluate(self):
        real = [[] for _ in range(self.evaluator.count + 1)]
        imaginary = [[] for _ in range(self.evaluator.count + 1)]
        for matching in iter_wick_matchings(self.evaluator.count, self.degree):
            ann = sum(1 << i for i, _ in matching.pairs)
            pair_set = set(matching.pairs)
            for blocks in self.evaluator._partitions(ann):
                pruned = False
                for block in blocks:
                    if len(block) == 3 and any(pair in pair_set for pair in itertools.combinations(block, 2)):
                        pruned = True
                        break
                    if len(block) == 2 and block in pair_set:
                        free, _ = self.evaluator._spin_block(block, ann)
                        if np.trace(free) == 0:
                            pruned = True
                            break
                if pruned:
                    self.pruned_diagram_count += 1
                    continue
                self.diagram_count += 1
                if self.diagram_count % 64 == 0:
                    expired = self.max_seconds is not None and time.perf_counter() - self.started > self.max_seconds
                    oversized = self.max_diagrams is not None and self.diagram_count > self.max_diagrams
                    if expired or oversized:
                        raise ForestBudgetExceeded(self.statistics())
                value = _constant(np.ones(1, complex))
                degree = 0
                remaining_order = []
                for component_blocks, component_pairs in self._components(blocks, matching.pairs):
                    next_degree, form, remaining = self._component(component_blocks, component_pairs)
                    if not np.any(form.coefficients):
                        value = _constant(np.zeros(1, complex))
                        self.zero_diagram_count += 1
                        break
                    value = _polynomial_wedge(value, degree, form, next_degree, self.degree)
                    degree += next_degree
                    remaining_order.extend(remaining)
                phase = matching.sign * _inversion_sign(remaining_order)
                for power, scalar in enumerate(phase * value.coefficients[:, 0], start=value.offset):
                    if scalar:
                        real[power].append(float(scalar.real))
                        imaginary[power].append(float(scalar.imag))
        coefficient = np.array([complex(math.fsum(r), math.fsum(i)) for r, i in zip(real, imaginary)])
        absolute = [math.fsum(math.hypot(r, i) for r, i in zip(a, b))
                    for a, b in zip(real, imaginary)]
        self.coefficient_absolute_diagram_sum = absolute
        self.coefficient_cancellation_ratio = [a / abs(c) if c else (0.0 if a == 0 else None)
                                               for a, c in zip(absolute, coefficient)]
        self.completed = True
        return coefficient


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=6)
    parser.add_argument("--degree", type=int, nargs="+", default=[0])
    parser.add_argument("--seed", type=int, default=690821)
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--adjoint", type=int)
    parser.add_argument("--coupling", type=float, nargs="+", default=[0.1, 0.2, 0.35])
    parser.add_argument("--output")
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    x = rng.normal(size=(9, 8))
    parameters = list(PARAMETER[:args.count])
    if args.adjoint is not None:
        parameters.insert(0, adjoint_parameter(PARAMETER[args.adjoint]))
    normalization = 1 / 16 if len(parameters) >= 8 else 1
    evaluator = ForestPolynomialEvaluator([ChargeData(v, 1.0) for v in parameters], normalization)
    records = []
    for degree in args.degree:
        frame = haar_frame(rng, degree)
        try:
            coefficient, statistics = evaluator.coefficients(x, frame, max_seconds=args.seconds,
                                                              return_statistics=True)
        except ForestBudgetExceeded as error:
            record = {"kind": "coupling_polynomial_budget", "seed": args.seed, **error.statistics}
        else:
            check = []
            for coupling in args.coupling:
                fixed = ForestChargeEvaluator([ChargeData(v, coupling) for v in parameters], normalization)
                start = time.perf_counter()
                expected = fixed.amplitude(x, frame, max_seconds=args.seconds)
                elapsed = time.perf_counter() - start
                actual = np.polynomial.polynomial.polyval(coupling, coefficient)
                check.append({"coupling": coupling, "fixed_seconds": elapsed,
                              "polynomial_amplitude": [actual.real, actual.imag],
                              "fixed_amplitude": [expected.real, expected.imag],
                              "absolute_difference": abs(actual - expected),
                              "relative_difference": abs(actual - expected) / max(1, abs(expected))})
            record = {"kind": "deterministic_coupling_polynomial", "seed": args.seed,
                      "coefficient": [[v.real, v.imag] for v in coefficient],
                      "fixed_coupling_comparison": check, **statistics}
        print(json.dumps(record), flush=True)
        records.append(record)
    if args.output:
        Path(args.output).write_text(json.dumps(records, indent=2) + "\n")


if __name__ == "__main__":
    main()
