"""Deterministic Slater amplitudes from position-space derivative forests.

Every q_i is theta(S_i(X) + D_i d_X), with constant D_i and quadratic S_i.
The exact product on the Gaussian vacuum is therefore a sum over set
partitions into singletons, pairs, and triples.  A block's largest label is
its multiplication root.  The block tensors are S, D dS, and D D ddS.

Vacuum Wick pairs join these blocks into small connected components.  Each
component is contracted before its external Slater indices are
antisymmetrized; the resulting forms live in Lambda C^k, k <= 9.  No noisy
inner estimator and no full Lambda^8 C^64 vector is used.

The default contraction keeps each triple block's separate SU(3) color and
spin factors, avoiding dense 64^3 arrays.  A dense reference backend remains
available.  The separate *_forest_color.py utility is a further possible
optimization for contractions that remain expensive.

Run a bounded calculation from the unit root with
uv run --no-project --with numpy --with scipy --with opt_einsum \
    python work/eight_charge_forest.py --count 4 --degree 0 2 4
"""

from __future__ import annotations

import os

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import argparse
from dataclasses import dataclass
from functools import lru_cache
import itertools
import json
import math
from pathlib import Path
import time

import numpy as np
import opt_einsum as oe

from eight_charge_common import (
    C, NEGATIVE, POSITIVE, PARAMETER, ChargeData, adjoint_parameter, haar_frame,
)
from eight_charge_forest_basis import iter_wick_matchings
from moment_map_probe import STRUCTURE


def _spin_split(value, annihilator):
    if annihilator:
        return value[..., POSITIVE] @ C[np.ix_(POSITIVE, NEGATIVE)]
    return value[..., NEGATIVE]


def _inversion_sign(values):
    return -1 if sum(a > b for i, a in enumerate(values) for b in values[i + 1:]) % 2 else 1


@lru_cache(maxsize=None)
def _form_masks(dimension, degree):
    return tuple(sum(1 << i for i in subset)
                 for subset in itertools.combinations(range(dimension), degree))


@lru_cache(maxsize=None)
def _antisymmetry_table(dimension, degree):
    """Flat tensor indices and signs, one row for each exterior coefficient."""
    if degree == 0:
        return np.array([[0]]), np.array([1])
    subsets = tuple(itertools.combinations(range(dimension), degree))
    permutation = tuple(itertools.permutations(range(degree)))
    signs = np.array([_inversion_sign(p) for p in permutation], dtype=np.int8)
    flat = np.array([
        [sum(subset[p[j]] * dimension ** (degree - 1 - j) for j in range(degree))
         for p in permutation]
        for subset in subsets
    ], dtype=np.int64)
    return flat, signs


@lru_cache(maxsize=None)
def _wedge_table(dimension, left_degree, right_degree):
    left = _form_masks(dimension, left_degree)
    right = _form_masks(dimension, right_degree)
    output = {mask: position for position, mask in enumerate(
        _form_masks(dimension, left_degree + right_degree))}
    il, ir, io, sign = [], [], [], []
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if a & b:
                continue
            crossings = sum((b & ((1 << bit) - 1)).bit_count()
                            for bit in range(dimension) if a & (1 << bit))
            il.append(i)
            ir.append(j)
            io.append(output[a | b])
            sign.append(-1 if crossings % 2 else 1)
    return tuple(np.array(a, dtype=np.int64) for a in (il, ir, io, sign))


def _wedge(left, left_degree, right, right_degree, dimension):
    if left_degree == 0:
        return left[0] * right
    if right_degree == 0:
        return right[0] * left
    il, ir, io, sign = _wedge_table(dimension, left_degree, right_degree)
    result = np.zeros(math.comb(dimension, left_degree + right_degree), complex)
    np.add.at(result, io, sign * left[il] * right[ir])
    return result


@lru_cache(maxsize=16384)
def _contraction_expression(subscript, shapes):
    return oe.contract_expression(subscript, *shapes, optimize="greedy")


def _contract(arrays, labels, output):
    if len(arrays) == 1:
        if tuple(labels[0]) == tuple(output):
            return arrays[0]
        return np.einsum(arrays[0], labels[0], output)
    symbols = {label: oe.get_symbol(i)
               for i, label in enumerate(dict.fromkeys(sum((list(a) for a in labels), []) + list(output)))}
    subscript = ",".join("".join(symbols[i] for i in a) for a in labels)
    subscript += "->" + "".join(symbols[i] for i in output)
    shapes = tuple(tuple(array.shape) for array in arrays)
    return _contraction_expression(subscript, shapes)(*arrays, backend="numpy")


@dataclass
class ForestBudgetExceeded(RuntimeError):
    statistics: dict

    def __str__(self):
        return "Deterministic amplitude budget reached; no partial amplitude is reported."


class ForestChargeEvaluator:
    """An ordered charge word; outputs divide out exp(-|X|^2/2).

    Pass ChargeData objects, or use .positive(coupling).  The normalization
    defaults to one: the eight-charge trial and its ninth-charge adjoint
    numerator require normalization=1/16.
    """

    def __init__(self, charges, normalization=1.0, *, factorized_triple=True):
        self.charges = tuple(charges)
        self.count = len(self.charges)
        if self.count > 9:
            raise ValueError("The bounded engine supports at most nine charges.")
        coupling = {charge.coupling for charge in self.charges}
        if len(coupling) > 1:
            raise ValueError("All charges must have the same coupling.")
        self.coupling = next(iter(coupling), 0.0)
        self.normalization = complex(normalization)
        self.factorized_triple = bool(factorized_triple)
        self.kinetic = {
            (i, a): _spin_split(charge.kinetic_spinor, a)
            for i, charge in enumerate(self.charges) for a in (False, True)
        }
        self.gamma_pair = {
            (i, a): _spin_split(charge.antisymmetric_spinor, a)
            for i, charge in enumerate(self.charges) for a in (False, True)
        }
        self.spin_cache = {}
        self.partition_cache = {}

    @classmethod
    def positive(cls, coupling, *, adjoint=None, factorized_triple=True):
        charges = [ChargeData(v, coupling) for v in PARAMETER]
        if adjoint is not None:
            charges.insert(0, ChargeData(adjoint_parameter(PARAMETER[adjoint]), coupling))
        return cls(charges, normalization=1 / 16, factorized_triple=factorized_triple)

    def _spin_block(self, block, ann):
        ann &= sum(1 << i for i in block)
        key = (block, ann)
        if key in self.spin_cache:
            return self.spin_cache[key]
        flags = tuple(bool(ann & (1 << i)) for i in block)
        if len(block) == 1:
            result = True
        elif len(block) == 2:
            i, j = block
            left = self.kinetic[i, flags[0]]
            right = self.kinetic[j, flags[1]]
            free = np.einsum("Ia,Ib->ab", left, right)
            interaction = np.einsum("Ia,IJb->Jab", left, self.gamma_pair[j, flags[1]])
            result = (free, interaction) if np.any(free) or np.any(interaction) else None
        else:
            i, j, root = block
            tensor = np.einsum("Ia,Jb,IJc->abc", self.kinetic[i, flags[0]],
                               self.kinetic[j, flags[1]], self.gamma_pair[root, flags[2]])
            result = tensor if np.any(tensor) else None
        self.spin_cache[key] = result
        return result

    def _partitions(self, ann):
        if ann in self.partition_cache:
            return self.partition_cache[ann]

        @lru_cache(maxsize=None)
        def visit(active):
            if not active:
                return ((),)
            first, tail = active[0], active[1:]
            result = []
            for size in (1, 2, 3):
                for rest in itertools.combinations(tail, size - 1):
                    block = (first,) + rest
                    if self._spin_block(block, ann) is None:
                        continue
                    remaining = tuple(i for i in tail if i not in rest)
                    result.extend((block,) + other for other in visit(remaining))
            return tuple(result)

        result = visit(tuple(range(self.count)))
        self.partition_cache[ann] = result
        return result

    def amplitude(self, x, frame, *, max_seconds=None, max_diagrams=None, return_statistics=False):
        """Evaluate the full complex scalar amplitude, or raise a budget exception."""
        context = _AmplitudeContext(self, np.asarray(x), np.asarray(frame),
                                    max_seconds, max_diagrams)
        value = context.evaluate() * self.normalization
        statistics = context.statistics()
        return (value, statistics) if return_statistics else value


class _AmplitudeContext:
    def __init__(self, evaluator, x, frame, max_seconds, max_diagrams):
        if x.shape != (9, 8) or frame.ndim != 2 or frame.shape[0] != 64:
            raise ValueError("X has shape(9,8); the Slater frame has shape(64,k).")
        self.evaluator = evaluator
        self.x = x
        self.frame = frame.conj()
        self.degree = frame.shape[1]
        self.max_seconds = max_seconds
        self.max_diagrams = max_diagrams
        self.started = time.perf_counter()
        self.single = [charge.symbol(x) for charge in evaluator.charges]
        self.color_linear = np.einsum("ABC,JB->JAC", STRUCTURE, x)
        self.block_cache = {}
        self.component_cache = {}
        self.diagram_count = 0
        self.zero_diagram_count = 0
        self.pruned_diagram_count = 0
        self.component_evaluations = 0
        self.component_hits = 0
        self.contraction_seconds = 0.0
        self.completed = False
        self.absolute_diagram_sum = None
        self.cancellation_ratio = None

    def statistics(self):
        return {
            "completed": self.completed,
            "factorized_triple": self.evaluator.factorized_triple,
            "charge_count": self.evaluator.count,
            "degree": self.degree,
            "diagrams_visited": self.diagram_count,
            "zero_diagrams": self.zero_diagram_count,
            "structurally_pruned_diagrams": self.pruned_diagram_count,
            "component_evaluations": self.component_evaluations,
            "component_cache_hits": self.component_hits,
            "block_cache_count": len(self.block_cache),
            "block_cache_bytes": sum(a.nbytes for a in self.block_cache.values()),
            "component_cache_count": len(self.component_cache),
            "contraction_seconds": self.contraction_seconds,
            "elapsed_seconds": time.perf_counter() - self.started,
            "absolute_diagram_sum_before_normalization": self.absolute_diagram_sum,
            "cancellation_ratio": self.cancellation_ratio,
        }

    def _block(self, block, pairs):
        paired = {i for pair in pairs for i in pair}
        ann = sum(1 << i for i, _ in pairs)
        external = tuple(i not in paired for i in block)
        key = (block, ann & sum(1 << i for i in block), external)
        if key in self.block_cache:
            return self.block_cache[key]
        if len(block) == 1:
            i = block[0]
            tensor = self.single[i][int(bool(ann & (1 << i)))]
            if external[0]:
                tensor = self.frame.T @ tensor
        elif len(block) == 2:
            free, interaction = self.evaluator._spin_block(block, ann)
            tensor = np.einsum("AC,ab->AaCb", np.eye(8), free)
            tensor += 1j * self.evaluator.coupling * np.einsum(
                "JAC,Jab->AaCb", self.color_linear, interaction)
            tensor = tensor.reshape(64, 64)
            for axis in reversed(range(2)):
                if external[axis]:
                    tensor = np.tensordot(tensor, self.frame, axes=(axis, 0))
                    tensor = np.moveaxis(tensor, -1, axis)
        else:
            spin = self.evaluator._spin_block(block, ann)
            arrays = [STRUCTURE, spin]
            labels = [[0, 2, 4], [1, 3, 5]]
            output = []
            shape = []
            for axis in range(3):
                if external[axis]:
                    arrays.append(self.frame.reshape(8, 8, self.degree))
                    labels.append([2 * axis, 2 * axis + 1, 6 + axis])
                    output.append(6 + axis)
                    shape.append(self.degree)
                else:
                    output.extend([2 * axis, 2 * axis + 1])
                    shape.append(64)
            tensor = self.evaluator.coupling * _contract(arrays, labels, output).reshape(shape)
        self.block_cache[key] = tensor
        return tensor

    def _component(self, blocks, pairs):
        key = (blocks, pairs)
        if key in self.component_cache:
            self.component_hits += 1
            return self.component_cache[key]
        self.component_evaluations += 1
        paired = {i for pair in pairs for i in pair}
        remaining = tuple(sorted(i for block in blocks for i in block if i not in paired))
        degree = len(remaining)

        # Contracting two legs of one f tensor identifies two antisymmetric
        # color indices, so the corresponding triple block is exactly zero.
        if any(len(block) == 3 and any(i in block and j in block for i, j in pairs)
               for block in blocks):
            result = degree, np.zeros(math.comb(self.degree, degree), complex), remaining
            self.component_cache[key] = result
            return result

        if self.evaluator.factorized_triple and any(len(block) == 3 for block in blocks):
            arrays, labels, output = self._factorized_component(blocks, pairs, remaining)
        else:
            edge = {i: p for p, pair in enumerate(pairs) for i in pair}
            external = {i: len(pairs) + p for p, i in enumerate(remaining)}
            arrays = [self._block(block, pairs) for block in blocks]
            labels = [[edge.get(i, external.get(i)) for i in block] for block in blocks]
            output = [external[i] for i in remaining]
        start = time.perf_counter()
        tensor = _contract(arrays, labels, output)
        self.contraction_seconds += time.perf_counter() - start
        if degree <= 1:
            form = np.asarray(tensor).reshape(-1)
        else:
            index, sign = _antisymmetry_table(self.degree, degree)
            form = np.asarray(tensor).reshape(-1)[index] @ sign
        result = degree, form, remaining
        self.component_cache[key] = result
        return result

    def _factorized_component(self, blocks, pairs, remaining):
        """Split each paired mode into its color and spin indices.

        Cubic blocks contribute two rank-three tensors instead of a dense
        64^3 tensor. Other blocks retain their already projected tensors.
        """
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
                        arrays.append(self.frame.reshape(8, 8, self.degree))
                        labels.append([a, b, external])
                    color.append(a)
                    spin.append(b)
                arrays.extend([STRUCTURE, self.evaluator.coupling * self.evaluator._spin_block(block, ann)])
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
                arrays.append(self._block(block, pairs).reshape(shape))
                labels.append(index)
        return arrays, labels, [outside[i][2] for i in remaining]

    @staticmethod
    def _components(blocks, pairs):
        owner = {i: b for b, block in enumerate(blocks) for i in block}
        parent = list(range(len(blocks)))

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for i, j in pairs:
            a, b = root(owner[i]), root(owner[j])
            parent[b] = a
        group = {}
        for b, block in enumerate(blocks):
            group.setdefault(root(b), []).append(block)
        result = []
        for current in group.values():
            labels = {i for block in current for i in block}
            result.append((tuple(current), tuple((i, j) for i, j in pairs if i in labels)))
        return tuple(result)

    def evaluate(self):
        real, imaginary = [], []
        for matching in iter_wick_matchings(self.evaluator.count, self.degree):
            ann = sum(1 << i for i, _ in matching.pairs)
            pair_set = set(matching.pairs)
            for blocks in self.evaluator._partitions(ann):
                # A Wick edge within a cubic f block repeats a color and
                # vanishes.  Within a pair block only its constant trace
                # survives; the interaction trace also repeats an f index.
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
                value = np.ones(1, complex)
                degree = 0
                remaining_order = []
                for component_blocks, component_pairs in self._components(blocks, matching.pairs):
                    next_degree, form, remaining = self._component(component_blocks, component_pairs)
                    if not np.any(form):
                        value = np.zeros(1, complex)
                        self.zero_diagram_count += 1
                        break
                    value = _wedge(value, degree, form, next_degree, self.degree)
                    degree += next_degree
                    remaining_order.extend(remaining)
                phase = matching.sign * _inversion_sign(remaining_order)
                scalar = phase * value[0]
                real.append(float(scalar.real))
                imaginary.append(float(scalar.imag))
        self.completed = True
        result = complex(math.fsum(real), math.fsum(imaginary))
        self.absolute_diagram_sum = math.fsum(math.hypot(r, i) for r, i in zip(real, imaginary))
        self.cancellation_ratio = (self.absolute_diagram_sum / abs(result) if result else
                                   (0.0 if self.absolute_diagram_sum == 0 else None))
        return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=4)
    parser.add_argument("--degree", type=int, nargs="+", default=[0, 2, 4])
    parser.add_argument("--coupling", type=float, default=0.2)
    parser.add_argument("--seed", type=int, default=690808)
    parser.add_argument("--seconds", type=float, default=45)
    parser.add_argument("--adjoint", type=int)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output")
    parser.add_argument("--factorized-triple", action=argparse.BooleanOptionalAction, default=True)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    x = rng.normal(size=(9, 8))
    if args.check:
        records = _check(x, rng)
        for record in records:
            print(json.dumps(record), flush=True)
        if args.output:
            Path(args.output).write_text(json.dumps(records, indent=2) + "\n")
        return
    charge = [ChargeData(v, args.coupling) for v in PARAMETER[:args.count]]
    if args.count == 8:
        charge = [ChargeData(v, args.coupling) for v in PARAMETER]
    if args.adjoint is not None:
        charge.insert(0, ChargeData(adjoint_parameter(PARAMETER[args.adjoint]), args.coupling))
    evaluator = ForestChargeEvaluator(charge, normalization=1 / 16 if len(charge) >= 8 else 1,
                                     factorized_triple=args.factorized_triple)
    records = []
    for degree in args.degree:
        frame = haar_frame(rng, degree)
        try:
            value, statistic = evaluator.amplitude(x, frame, max_seconds=args.seconds,
                                                    return_statistics=True)
            record = {"kind": "deterministic_forest_amplitude", "coupling": args.coupling,
                      "seed": args.seed, "amplitude": [value.real, value.imag], **statistic}
        except ForestBudgetExceeded as error:
            record = {"kind": "deterministic_forest_budget", "coupling": args.coupling,
                      "seed": args.seed, **error.statistics}
        print(json.dumps(record), flush=True)
        records.append(record)
    if args.output:
        Path(args.output).write_text(json.dumps(records, indent=2) + "\n")


def _check(x, rng):
    from eight_charge_high_grade import PositiveWordPoint

    records = []
    coupling = 0.2
    charges = [ChargeData(v, coupling) for v in PARAMETER[-2:]]
    evaluator = ForestChargeEvaluator(charges)
    scalar, stats = evaluator.amplitude(x, haar_frame(rng, 0), return_statistics=True)
    z = x[:6:2] + 1j * x[1:6:2]
    expected = -3j * coupling * np.einsum("abc,a,b,c", STRUCTURE, z[0], z[1], z[2])
    error = abs(scalar - expected)
    assert error < 1e-10, (scalar, expected)
    frame = haar_frame(rng, 2)
    pair = evaluator.amplitude(x, frame)
    creator = np.column_stack([charge.symbol(x)[0] for charge in charges])
    pair_error = abs(pair - np.linalg.det(frame.conj().T @ creator))
    assert pair_error < 1e-10, pair_error
    records.append({"kind": "top_pair_forest_check", "scalar_error": error,
                    "grade_two_error": pair_error, **stats})
    parameter = (PARAMETER[0] + adjoint_parameter(PARAMETER[0])) / np.sqrt(2)
    real_charge = ChargeData(parameter, 0.0)
    r2 = float(np.sum(x*x))
    for count, expected in ((2, (72-r2)/2),
                            (4, (r2*r2 - 148*r2 + 72*74)/4)):
        evaluator = ForestChargeEvaluator([real_charge] * count)
        value, stats = evaluator.amplitude(x, haar_frame(rng, 0), return_statistics=True)
        error = abs(value - expected)
        assert error < 1e-8, (count, value, expected)
        records.append({"kind": "free_hamiltonian_power_check", "error": error, **stats})

    # q_real^6=H^3 on the gauge-invariant Gaussian.  At X=0 the only
    # interaction correction is g^2[(Delta^2 V)/4 - sum_mu Y_mu^2]s.
    # Gaussian Wick integration gives (Delta^2 V)/4=1728; the Yukawa norm
    # is computed from the independently available q^2 grade-two symbol.
    unit_charge = ChargeData(parameter, 1.0)
    hu, _ = unit_charge.symbol_hessian()
    yukawa_norm = 0.0
    for coordinate in range(72):
        matrix = unit_charge.derivative_creation.T @ hu[:, coordinate, :]
        matrix -= matrix.T.copy()
        yukawa_norm += float(np.sum(np.abs(np.triu(matrix, 1))**2))
    interacting_charge = ChargeData(parameter, coupling)
    evaluator = ForestChargeEvaluator([interacting_charge] * 6)
    value, stats = evaluator.amplitude(np.zeros((9, 8)), np.empty((64, 0), complex),
                                       return_statistics=True)
    expected = 72 * 74 * 76 / 8 + coupling**2 * (1728 - yukawa_norm)
    error = abs(value - expected)
    assert error < 1e-8, (value, expected)
    records.append({"kind": "interacting_hamiltonian_cube_check", "coupling": coupling,
                    "yukawa_sum_norm_squared": yukawa_norm,
                    "quarter_potential_double_laplacian": 1728,
                    "actual": [value.real, value.imag], "expected": expected,
                    "error": error, **stats})

    charges = [ChargeData(v, coupling) for v in PARAMETER]
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    evaluator = ForestChargeEvaluator(charges, normalization=1 / 16)
    errors = {}
    for degree, direct in ((8, point.top_amplitude), (6, point.one_annihilator_amplitude)):
        frame = haar_frame(rng, degree)
        errors[str(degree)] = abs(evaluator.amplitude(x, frame) - direct(frame))
    adjoint = ChargeData(adjoint_parameter(PARAMETER[-1]), coupling)
    frame = haar_frame(rng, 9)
    value = ForestChargeEvaluator([adjoint] + charges, normalization=1 / 16).amplitude(x, frame)
    errors["9"] = abs(value - point.adjoint_top_amplitude(adjoint, frame))
    assert max(errors.values()) < 1e-9, errors
    records.append({"kind": "independent_high_grade_formula_check", "coupling": coupling,
                    "absolute_error_by_grade": errors})
    return records


if __name__ == "__main__":
    main()
