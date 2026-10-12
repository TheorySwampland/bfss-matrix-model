"""Coefficient-polynomial tensor contraction for the charge-forest engine.

``PolyTensor(c, offset)`` represents sum_j c[j] g**(offset+j). The leading
axis contains polynomial coefficients; all remaining axes are physical
einsum axes. The contraction path is optimized and cached using physical
shapes only. Each binary step then performs coefficient convolution, with
all products of a common output degree grouped into one tensor contraction.
Monomial factors propagate their offset without introducing zero padding.

Degree bookkeeping and convolution are exact: there is no interpolation,
FFT, stochastic inner contraction, or tolerance-based coefficient removal.
The coefficient arithmetic uses the supplied NumPy dtype and therefore has
the usual floating-point rounding when the inputs are floating point.

Run the bounded generic check and timing with:
    uv run --no-project --with numpy --with opt_einsum \
        python work/eight_charge_forest_polynomial_tensor.py --repeat 100
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from functools import lru_cache
import json
import operator
import time

import numpy as np
import opt_einsum as oe


@dataclass(frozen=True, slots=True)
class PolyTensor:
    """A coefficient array, trimmed at exact-zero endpoints without copying.

    The zero polynomial is canonicalized to one zero coefficient at offset
    zero. Integer offsets are accepted, including negative Laurent offsets;
    evaluating a negative offset at g=0 has its usual singular meaning.
    Input storage is not copied, except that boolean coefficients are promoted
    to integers, and must not be mutated after construction.
    """

    coefficients: np.ndarray
    offset: int = 0
    _is_zero: bool = field(init=False, repr=False)

    def __post_init__(self):
        coefficients = np.asarray(self.coefficients)
        offset = operator.index(self.offset)
        if coefficients.ndim < 1 or coefficients.shape[0] == 0:
            raise ValueError("coefficients must have a nonempty leading degree axis")
        if coefficients.dtype.kind not in "biufc":
            raise TypeError("coefficients must have a numeric NumPy dtype")
        if coefficients.dtype.kind == "b":
            coefficients = coefficients.astype(np.int64)
        first, stop = 0, len(coefficients)
        while first < stop and not np.any(coefficients[first] != 0):
            first += 1
        is_zero = first == stop
        if is_zero:
            coefficients, offset = coefficients[:1], 0
        else:
            while not np.any(coefficients[stop - 1] != 0):
                stop -= 1
            coefficients, offset = coefficients[first:stop], offset + first
        object.__setattr__(self, "coefficients", coefficients)
        object.__setattr__(self, "offset", offset)
        object.__setattr__(self, "_is_zero", is_zero)

    @property
    def degree_count(self):
        return self.coefficients.shape[0]

    @property
    def physical_shape(self):
        return self.coefficients.shape[1:]

    @property
    def degree(self):
        """Largest represented exponent; the canonical zero reports zero."""
        return self.offset + self.degree_count - 1

    @property
    def is_zero(self):
        return self._is_zero

    def evaluate(self, coupling):
        """Evaluate at one scalar coupling by Horner's rule."""
        if np.ndim(coupling) != 0:
            raise ValueError("coupling must be scalar")
        dtype = np.result_type(self.coefficients, coupling)
        value = np.zeros(self.physical_shape, dtype=dtype)
        for coefficient in self.coefficients[::-1]:
            value = value * coupling + coefficient
        return value * coupling**self.offset


@dataclass(frozen=True, slots=True)
class _Step:
    positions: tuple[int, ...]
    input_labels: tuple[tuple[int, ...], ...]
    output_labels: tuple[int, ...]
    output_shape: tuple[int, ...]


def _dimensions(shapes, labels):
    dimensions = {}
    for shape, indices in zip(shapes, labels):
        if len(shape) != len(indices):
            raise ValueError("each tensor needs one label per physical axis")
        local = {}
        for index, size in zip(indices, shape):
            if index in local and local[index] != size:
                raise ValueError("repeated labels within a tensor need equal dimensions")
            local[index] = size
            previous = dimensions.get(index, 1)
            if previous != size and previous != 1 and size != 1:
                raise ValueError(f"incompatible dimensions for label {index}")
            if previous == 1:
                dimensions[index] = size
    return dimensions


def _equation(labels, output):
    # Local relabeling also permits arbitrary, negative, or large integer labels.
    symbols = {}
    for indices in (*labels, output):
        for index in indices:
            if index not in symbols:
                symbols[index] = oe.get_symbol(len(symbols))
    return ",".join("".join(symbols[i] for i in row) for row in labels) + "->" + "".join(
        symbols[i] for i in output
    )


@lru_cache(maxsize=4096)
def _physical_plan(shapes, labels, output, optimize):
    equation = _equation(labels, output)
    path, _ = oe.contract_path(equation, *shapes, shapes=True, optimize=optimize)
    current_shapes, current_labels = list(shapes), list(labels)
    steps = []
    for selected in path:
        positions = tuple(selected)
        selected_set = set(positions)
        input_labels = tuple(current_labels[i] for i in positions)
        input_shapes = tuple(current_shapes[i] for i in positions)
        remaining = [row for i, row in enumerate(current_labels) if i not in selected_set]
        if remaining:
            needed = set(output).union(*(set(row) for row in remaining))
            result_labels = tuple(dict.fromkeys(
                index for row in input_labels for index in row if index in needed
            ))
        else:
            result_labels = output
        dimensions = _dimensions(input_shapes, input_labels)
        result_shape = tuple(dimensions[index] for index in result_labels)
        steps.append(_Step(positions, input_labels, result_labels, result_shape))
        for position in sorted(positions, reverse=True):
            current_shapes.pop(position)
            current_labels.pop(position)
        current_shapes.append(result_shape)
        current_labels.append(result_labels)
    return tuple(steps)


@lru_cache(maxsize=8192)
def _expression(labels, output, shapes):
    return oe.contract_expression(_equation(labels, output), *shapes, optimize="greedy")


def _contract_arrays(arrays, labels, output):
    shapes = tuple(np.shape(array) for array in arrays)
    return _expression(labels, output, shapes)(*arrays, backend="numpy")


def _degree_label(labels, output):
    return max((index for row in (*labels, output) for index in row), default=-1) + 1


def _unary(value, step):
    if step.input_labels[0] == step.output_labels:
        return value
    degree = _degree_label(step.input_labels, step.output_labels)
    coefficients = _contract_arrays(
        (value.coefficients,),
        ((degree,) + step.input_labels[0],),
        (degree,) + step.output_labels,
    )
    return PolyTensor(coefficients, value.offset)


def _binary(left, right, step):
    dtype = np.result_type(left.coefficients, right.coefficients)
    if left.is_zero or right.is_zero:
        return PolyTensor(np.zeros((1,) + step.output_shape, dtype=dtype))
    offset = left.offset + right.offset
    left_labels, right_labels = step.input_labels
    degree = _degree_label(step.input_labels, step.output_labels)
    if left.degree_count == right.degree_count == 1:
        value = _contract_arrays(
            (left.coefficients[0], right.coefficients[0]),
            step.input_labels, step.output_labels,
        )
        return PolyTensor(np.asarray(value)[None], offset)
    if left.degree_count == 1:
        value = _contract_arrays(
            (left.coefficients[0], right.coefficients),
            (left_labels, (degree,) + right_labels),
            (degree,) + step.output_labels,
        )
        return PolyTensor(value, offset)
    if right.degree_count == 1:
        value = _contract_arrays(
            (left.coefficients, right.coefficients[0]),
            ((degree,) + left_labels, right_labels),
            (degree,) + step.output_labels,
        )
        return PolyTensor(value, offset)

    count = left.degree_count + right.degree_count - 1
    coefficients = np.empty((count,) + step.output_shape, dtype=dtype)
    for total in range(count):
        first = max(0, total - right.degree_count + 1)
        stop = min(left.degree_count, total + 1)
        if stop == first + 1:
            value = _contract_arrays(
                (left.coefficients[first], right.coefficients[total - first]),
                step.input_labels, step.output_labels,
            )
        else:
            # Matching reversed slices sum all p+q=total products in one call.
            left_slice = left.coefficients[first:stop]
            right_slice = right.coefficients[total - stop + 1:total - first + 1][::-1]
            value = _contract_arrays(
                (left_slice, right_slice),
                ((degree,) + left_labels, (degree,) + right_labels),
                step.output_labels,
            )
        coefficients[total] = value
    return PolyTensor(coefficients, offset)


def _execute(arrays, plan):
    current = list(arrays)
    for step in plan:
        selected = tuple(current[index] for index in step.positions)
        if len(selected) == 1:
            result = _unary(selected[0], step)
        elif len(selected) == 2:
            result = _binary(*selected, step)
        else:
            # A user-supplied optimizer may request an n-ary contraction.
            # Expand that step to a binary physical-shape greedy path.
            subplan = _physical_plan(
                tuple(value.physical_shape for value in selected),
                step.input_labels, step.output_labels, "greedy",
            )
            result = _execute(selected, subplan)
        for position in sorted(step.positions, reverse=True):
            current.pop(position)
        current.append(result)
    if len(current) != 1:
        raise RuntimeError("physical contraction path did not produce one tensor")
    return current[0]


def contract_polynomial(arrays, labels, output, *, optimize="greedy") -> PolyTensor:
    """Contract polynomial tensors using their common physical einsum labels.

    Labels are arbitrary integers. Traces, repeated input labels, shared
    hyperedges, scalar physical tensors, and output permutations follow
    ordinary explicit-output einsum semantics. The empty scalar product is
    one. Plans depend only on physical shapes/labels and the optimizer.
    """
    arrays = tuple(arrays)
    labels = tuple(tuple(operator.index(index) for index in row) for row in labels)
    output = tuple(operator.index(index) for index in output)
    if len(arrays) != len(labels):
        raise ValueError("arrays and labels must have the same length")
    if any(not isinstance(array, PolyTensor) for array in arrays):
        raise TypeError("every array must be a PolyTensor")
    if len(set(output)) != len(output):
        raise ValueError("output labels must be distinct")
    shapes = tuple(array.physical_shape for array in arrays)
    dimensions = _dimensions(shapes, labels)
    if any(index not in dimensions for index in output):
        raise ValueError("every output label must occur in an input")
    if not arrays:
        return PolyTensor(np.ones(1))
    if any(array.is_zero for array in arrays):
        shape = tuple(dimensions[index] for index in output)
        dtype = np.result_type(*(array.coefficients for array in arrays))
        return PolyTensor(np.zeros((1,) + shape, dtype=dtype))

    # Canonical labels improve cache reuse across relabelings of the same graph.
    canonical = dict.fromkeys(index for row in labels for index in row)
    canonical = {index: number for number, index in enumerate(canonical)}
    labels = tuple(tuple(canonical[index] for index in row) for row in labels)
    output = tuple(canonical[index] for index in output)
    if isinstance(optimize, list):
        optimize = tuple(tuple(step) for step in optimize)
    plan = _physical_plan(shapes, labels, output, optimize)
    return _execute(arrays, plan)


def bounded_check(repeat=100):
    """Generic small networks only; this does not evaluate a BFSS trial."""
    rng = np.random.default_rng(691023)

    def random(shape, offset=0):
        return PolyTensor(rng.normal(size=shape) + 1j * rng.normal(size=shape), offset)

    chain = (
        [random((2, 3, 4)), random((1, 4, 2)), random((2, 2, 5)),
         random((2, 5, 3)), random((1, 3, 4), 1), random((2, 4, 2)),
         random((1, 2))],
        [[10, 20], [20, 30], [30, 40], [40, 50], [50, 60], [60, 70], [70]],
        [10],
    )
    fixtures = [
        ("chain_five_polynomial_factors", *chain),
        ("unary_trace", [random((3, 3, 3), 2)], [[7, 7]], []),
        ("unary_diagonal_transpose", [random((2, 3, 3, 2))], [[-5, -5, 99]], [99, -5]),
        ("binary_diagonal_transpose", [random((2, 2, 2, 3)), random((2, 3, 4))],
         [[11, 11, 19], [19, 27]], [27, 11]),
        ("shared_hyperedge", [random((2, 3, 2)), random((1, 3, 4)), random((2, 3))],
         [[0, 1], [0, 2], [0]], [2, 1]),
        ("broadcast", [random((2, 1, 3)), random((2, 4, 3))], [[0, 1], [0, 1]], [0]),
        ("scalar_product", [random((3,), 1), random((2,)), random((1,), 2)], [[], [], []], []),
        ("scalar_tensor", [random((2,)), random((2, 2, 3))], [[], [0, 1]], [1, 0]),
        ("zero_physical_axis", [PolyTensor(np.zeros((2, 0, 3))), random((2, 3, 2))],
         [[0, 1], [1, 2]], [2, 0]),
        ("empty", [], [], []),
    ]
    couplings = (0.0, 0.375, -1.25)
    maximum_error = 0.0
    started = time.perf_counter()
    for name, arrays, labels, output in fixtures:
        polynomial = contract_polynomial(arrays, labels, output)
        for coupling in couplings:
            if arrays:
                interleaved = [item for pair in zip(
                    (array.evaluate(coupling) for array in arrays), labels
                ) for item in pair]
                expected = oe.contract(*interleaved, output, optimize="greedy")
            else:
                expected = 1.0
            actual = polynomial.evaluate(coupling)
            np.testing.assert_allclose(actual, expected, rtol=2e-12, atol=2e-12, err_msg=name)
            difference = np.linalg.norm(np.ravel(actual - expected))
            maximum_error = max(maximum_error, float(difference / max(1, np.linalg.norm(np.ravel(expected)))))

    trimmed = PolyTensor(np.array([0, 0, 1e-300, 0]), 3)
    assert trimmed.offset == 5 and trimmed.degree_count == 1
    assert trimmed.coefficients[0] == 1e-300
    zero = PolyTensor(np.zeros((4, 2)), 7)
    assert zero.offset == 0 and zero.degree_count == 1 and zero.is_zero
    cancelled = contract_polynomial(
        [PolyTensor(np.array([[1, 1], [1, 1]])),
         PolyTensor(np.array([[1, 1], [1, -1]]))],
        [[0], [0]], [],
    )
    np.testing.assert_array_equal(cancelled.coefficients, [2, 2])
    assert cancelled.offset == 0
    # Explicitly exercise the n-ary-path fallback and empty physical tensors.
    scalar = contract_polynomial(
        [PolyTensor(np.array([1, 2])), PolyTensor(np.array([3, 4])), PolyTensor(np.array([5]))],
        [[], [], []], [], optimize=False,
    )
    np.testing.assert_array_equal(scalar.coefficients, [15, 50, 40])
    check_seconds = time.perf_counter() - started

    arrays, labels, output = chain
    polynomial = contract_polynomial(arrays, labels, output)
    expression = oe.contract_expression(
        _equation(tuple(map(tuple, labels)), tuple(output)),
        *(array.physical_shape for array in arrays), optimize="greedy",
    )
    started = time.perf_counter()
    for _ in range(repeat):
        polynomial = contract_polynomial(arrays, labels, output)
        for coupling in couplings:
            polynomial.evaluate(coupling)
    polynomial_seconds = (time.perf_counter() - started) / repeat
    started = time.perf_counter()
    for _ in range(repeat):
        for coupling in couplings:
            expression(*(array.evaluate(coupling) for array in arrays), backend="numpy")
    numeric_seconds = (time.perf_counter() - started) / repeat
    return {
        "status": "passed", "numpy": np.__version__, "opt_einsum": oe.__version__,
        "generic_fixture_count": len(fixtures), "couplings": couplings,
        "maximum_scaled_error": maximum_error, "bounded_check_seconds": check_seconds,
        "benchmark_repeat": repeat, "benchmark_output_offset": polynomial.offset,
        "benchmark_output_degree_count": polynomial.degree_count,
        "polynomial_then_three_evaluations_seconds": polynomial_seconds,
        "three_numeric_contractions_seconds": numeric_seconds,
        "timing_scope": "small generic seven-factor chain; not a BFSS throughput estimate",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, default=100)
    args = parser.parse_args()
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    print(json.dumps(bounded_check(args.repeat), indent=2))


if __name__ == "__main__":
    main()
