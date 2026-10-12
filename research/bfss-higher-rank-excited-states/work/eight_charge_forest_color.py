"""Deterministic SU(3) color contraction for the derivative-forest expansion.

Each vertex carries ``STRUCTURE[a, b, c]`` from ``moment_map_probe``. Each
internal edge identifies two ports, and each remaining port carries a complex
eight-vector. Products are bilinear: no complex conjugation is inserted.
All color sums are performed, in floating-point arithmetic, without sampling.

API example::

    edges = [((0, 2), (1, 0))]
    plan = compile_network(2, edges)
    value = plan({(0, 0): x, (0, 1): y, (1, 1): z, (1, 2): w})
    # Packed arrays avoid dictionary lookups, in plan.unary_ports order.
    value = plan.packed([x, y, z, w])

``vertices`` may instead be an ordered sequence of unique hashable labels.
Slot order is always 0, 1, 2, including for vertices with noninteger labels.
The cache depends on the normalized labeled topology, not on vector values.
Self-edges vanish exactly by antisymmetry. Disconnected components factor.

Measured on the research machine on 2026-10-12 with NumPy 2.5.4 and
opt_einsum 3.4.0, 300 repeated packed evaluations of each deterministic
fixture: four-edge chain 43.7/35.2 us, four-edge cycle 33.1/26.1 us,
four-edge branch 35.0/35.6 us (NumPy/opt_einsum); nine isolated vertices
36.5 us; nine vertices with four disjoint edges 34.1 us (NumPy).
Independent explicit internal-color enumeration agreed within 4.1e-15
relative error, and the fully contracted two-vertex tensor gave 48.
Timings are a local feasibility measurement, not a throughput guarantee.

Run the small deterministic diagnostic and benchmark with:
    uv run --no-project --with numpy --with scipy --with opt_einsum \
        python work/eight_charge_forest_color.py --repeat 300
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from dataclasses import dataclass
from functools import lru_cache
import itertools
import json
import time

import numpy as np
import opt_einsum as oe

from moment_map_probe import STRUCTURE


@dataclass(frozen=True)
class _VertexPlan:
    """Local contraction leaving only internal-edge indices open."""

    equation: str
    unary_indices: tuple[int, ...]
    edge_indices: tuple[int, ...]


@dataclass(frozen=True)
class _ComponentPlan:
    vertices: tuple[int, ...]
    equation: str
    expression: object


class ColorNetworkPlan:
    """Cached topology with checked mapping and faster packed-vector entry points.

    ``packed(unary, backend=...)`` accepts ``"numpy"`` (one direct einsum per
    connected component) or ``"opt_einsum"`` (a precompiled greedy path).
    Neither backend invokes an optimizer during amplitude evaluation.
    """

    def __init__(self, labels, edges):
        self.vertices = labels
        self.edges = edges
        self.zero = any(left[0] == right[0] for left, right in edges)
        occupied = {port: index for index, edge in enumerate(edges) for port in edge}
        self.unary_ports = tuple(
            (label, slot)
            for label in labels
            for slot in range(3)
            if (label, slot) not in occupied
        )
        unary_index = {port: index for index, port in enumerate(self.unary_ports)}
        vertex_plans = []
        for label in labels:
            unary_slots = tuple(slot for slot in range(3) if (label, slot) in unary_index)
            internal_slots = tuple(slot for slot in range(3) if (label, slot) in occupied)
            equation = "abc" + "".join(
                "," + "abc"[slot] for slot in unary_slots
            ) + "->" + "".join("abc"[slot] for slot in internal_slots)
            vertex_plans.append(_VertexPlan(
                equation,
                tuple(unary_index[(label, slot)] for slot in unary_slots),
                tuple(occupied[(label, slot)] for slot in internal_slots),
            ))
        self._vertex_plans = tuple(vertex_plans)

        # Factor connected components before constructing an einsum expression.
        label_index = {label: index for index, label in enumerate(labels)}
        adjacency = [set() for _ in labels]
        for left, right in edges:
            i, j = label_index[left[0]], label_index[right[0]]
            adjacency[i].add(j)
            adjacency[j].add(i)
        unseen = set(range(len(labels)))
        component_plans = []
        while unseen:
            root = min(unseen)
            pending, component = [root], set()
            while pending:
                current = pending.pop()
                if current not in component:
                    component.add(current)
                    pending.extend(adjacency[current] - component)
            unseen -= component
            indices = tuple(sorted(component))
            if len(indices) == 1:
                component_plans.append(_ComponentPlan(indices, "->", None))
                continue
            equation = ",".join(
                "".join(oe.get_symbol(edge) for edge in vertex_plans[index].edge_indices)
                for index in indices
            ) + "->"
            shapes = tuple((8,) * len(vertex_plans[index].edge_indices) for index in indices)
            expression = oe.contract_expression(equation, *shapes, optimize="greedy")
            component_plans.append(_ComponentPlan(indices, equation, expression))
        self._component_plans = tuple(component_plans)

    def __call__(self, unary, *, structure=STRUCTURE, backend="numpy"):
        """Check port coverage and vector shapes, then evaluate the network."""
        if not isinstance(unary, Mapping):
            raise TypeError("unary must map (vertex, slot) ports to color vectors")
        expected, supplied = set(self.unary_ports), set(unary)
        if supplied != expected:
            raise ValueError(
                f"Unary ports do not match topology: missing={expected - supplied!r}, "
                f"unexpected={supplied - expected!r}"
            )
        vectors = tuple(np.asarray(unary[port]) for port in self.unary_ports)
        if any(vector.shape != (8,) for vector in vectors):
            raise ValueError("Every unary vector must have shape (8,)")
        if np.shape(structure) != (8, 8, 8):
            raise ValueError("structure must have shape (8, 8, 8)")
        return self.packed(vectors, structure=structure, backend=backend)

    def packed(self, unary, *, structure=STRUCTURE, backend="numpy"):
        """Evaluate arrays in ``unary_ports`` order without per-call shape checks.

        ``structure`` must be a fully antisymmetric tensor of shape (8,8,8).
        An empty network has value one. A self-edge has value zero.
        """
        if backend not in ("numpy", "opt_einsum"):
            raise ValueError("backend must be 'numpy' or 'opt_einsum'")
        if len(unary) != len(self.unary_ports):
            raise ValueError("Wrong number of packed unary vectors")
        if self.zero:
            return 0j
        tensors = []
        for vertex in self._vertex_plans:
            if not vertex.unary_indices:
                tensors.append(structure)
                continue
            tensors.append(np.einsum(
                vertex.equation,
                structure,
                *(unary[index] for index in vertex.unary_indices),
                optimize=False,
            ))
        value = 1 + 0j
        for component in self._component_plans:
            if len(component.vertices) == 1:
                value *= tensors[component.vertices[0]]
            elif backend == "numpy":
                value *= np.einsum(
                    component.equation,
                    *(tensors[index] for index in component.vertices),
                    optimize=False,
                )
            else:
                value *= component.expression(
                    *(tensors[index] for index in component.vertices), backend="numpy"
                )
        return complex(value)


@lru_cache(maxsize=4096)
def _compile_cached(labels, edges):
    return ColorNetworkPlan(labels, edges)


def compile_network(vertices, edges=()):
    """Validate and cache a topology of at most nine vertices and four edges.

    Edges are pairs of distinct ports; a port is ``(vertex_label, slot)``.
    A port cannot appear in two edges. Edge orientation and edge input order
    have no effect on the value or cache key.
    """
    if isinstance(vertices, (int, np.integer)):
        if vertices < 0:
            raise ValueError("Vertex count must be nonnegative")
        labels = tuple(range(vertices))
    else:
        labels = tuple(vertices)
    if len(labels) > 9:
        raise ValueError("This utility is bounded to at most nine vertices")
    if len(set(labels)) != len(labels):
        raise ValueError("Vertex labels must be unique")
    index = {label: i for i, label in enumerate(labels)}
    normalized, used = [], set()
    for edge in edges:
        if len(edge) != 2:
            raise ValueError("Each edge must have exactly two ports")
        pair = []
        for port in edge:
            if len(port) != 2:
                raise ValueError("Each port must be (vertex, slot)")
            label, slot = port
            if label not in index or slot not in (0, 1, 2):
                raise ValueError(f"Unknown vertex or slot in port {port!r}")
            port = (label, int(slot))
            if port in used:
                raise ValueError(f"A color port is used more than once: {port!r}")
            used.add(port)
            pair.append(port)
        pair.sort(key=lambda port: (index[port[0]], port[1]))
        normalized.append(tuple(pair))
    if len(normalized) > 4:
        raise ValueError("This utility is bounded to at most four internal edges")
    normalized.sort(key=lambda edge: tuple((index[port[0]], port[1]) for port in edge))
    return _compile_cached(labels, tuple(normalized))


def contract_network(vertices, edges, unary, *, structure=STRUCTURE, backend="numpy"):
    """Contract an explicitly wired product of antisymmetric color tensors."""
    return compile_network(vertices, edges)(unary, structure=structure, backend=backend)


def _explicit_color_sum(plan, unary):
    """Independent reference: enumerate internal colors, then vertex external colors."""
    if plan.zero:
        return 0j
    sparse = tuple(zip(*np.nonzero(STRUCTURE)))
    total = 0j
    for assignment in itertools.product(range(8), repeat=len(plan.edges)):
        fixed = {
            port: assignment[edge_index]
            for edge_index, edge in enumerate(plan.edges)
            for port in edge
        }
        product = 1 + 0j
        for vertex in plan.vertices:
            subtotal = 0j
            for colors in sparse:
                if any(
                    (vertex, slot) in fixed and fixed[(vertex, slot)] != colors[slot]
                    for slot in range(3)
                ):
                    continue
                term = complex(STRUCTURE[colors])
                for slot in range(3):
                    if (vertex, slot) not in fixed:
                        term *= unary[(vertex, slot)][colors[slot]]
                subtotal += term
            product *= subtotal
        total += product
    return total


def _fixture(plan):
    """Nonrandom complex vectors; avoid accidentally real/Hermitian test data."""
    color = np.arange(1, 9, dtype=float)
    return {
        port: (np.sin(color * (index + 1) * 0.31)
               + 1j * np.cos(color * (index + 2) * 0.17)) / 3
        for index, port in enumerate(plan.unary_ports)
    }


def diagnostic_and_benchmark(repeat=300):
    """Meaningful sign, sum, cache, disconnected, and representative runtime checks."""
    case = {
        "empty": (0, ()),
        "isolated9": (9, ()),
        "one_edge": (2, (((0, 2), (1, 0)),)),
        "parallel2": (2, (((0, 0), (1, 1)), ((0, 2), (1, 0)))),
        "theta3": (2, (((0, 0), (1, 0)), ((0, 1), (1, 1)), ((0, 2), (1, 2)))),
        "chain4": (5, tuple(((i, 2), (i + 1, 0)) for i in range(4))),
        "cycle4": (4, tuple(((i, 2), ((i + 1) % 4, 0)) for i in range(4))),
        "branch4": (5, (((0, 0), (1, 0)), ((0, 1), (2, 0)),
                        ((0, 2), (3, 0)), ((3, 1), (4, 0)))),
        "disconnected9": (9, tuple(((2 * i, 2), (2 * i + 1, 0)) for i in range(4))),
        "self_edge": (1, (((0, 0), (0, 1)),)),
    }
    record = []
    max_relative_error = 0.0
    for name, (count, edges) in case.items():
        start = time.perf_counter()
        plan = compile_network(count, edges)
        compile_seconds = time.perf_counter() - start
        unary = _fixture(plan)
        packed = tuple(unary[port] for port in plan.unary_ports)
        reference = _explicit_color_sum(plan, unary)
        value = plan(unary)
        alternate = plan.packed(packed, backend="opt_einsum")
        np.testing.assert_allclose(value, reference, rtol=3e-12, atol=3e-12)
        np.testing.assert_allclose(alternate, reference, rtol=3e-12, atol=3e-12)
        max_relative_error = max(max_relative_error, abs(value - reference) / max(abs(reference), 1e-14))
        # Reverse edge orientation/order: same plan object, hence same signs.
        assert compile_network(count, tuple(edge[::-1] for edge in edges[::-1])) is plan
        timing = {}
        for backend in ("numpy", "opt_einsum"):
            for _ in range(5):
                plan.packed(packed, backend=backend)
            start = time.perf_counter()
            for _ in range(repeat):
                plan.packed(packed, backend=backend)
            timing[backend + "_microsecond"] = (time.perf_counter() - start) * 1e6 / repeat
        record.append({"case": name, "vertices": count, "edges": len(edges),
                       "value_real": value.real, "value_imag": value.imag,
                       "compile_second": compile_seconds, **timing})
    # Known normalization sum_{abc} f_{abc}^2 = 2 n (n^2 - 1) = 48 for SU(3).
    theta = compile_network(2, case["theta3"][1])
    np.testing.assert_allclose(theta({}), 48, rtol=1e-14)
    single = compile_network(("v",), ())
    unary = _fixture(single)
    swapped = dict(unary)
    swapped[("v", 0)], swapped[("v", 2)] = unary[("v", 2)], unary[("v", 0)]
    np.testing.assert_allclose(single(swapped), -single(unary), rtol=1e-13, atol=1e-14)
    equal = dict(unary)
    equal[("v", 2)] = equal[("v", 0)]
    np.testing.assert_allclose(single(equal), 0, atol=1e-14)
    return {"kind": "deterministic_color_network_diagnostic", "numpy": np.__version__,
            "opt_einsum": oe.__version__, "structure_nonzero": int(np.count_nonzero(STRUCTURE)),
            "repeat": repeat, "max_relative_error": max_relative_error,
            "case": record, "cache": _compile_cached.cache_info()._asdict()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, default=300)
    argument = parser.parse_args()
    if argument.repeat < 1:
        parser.error("--repeat must be positive")
    print(json.dumps(diagnostic_and_benchmark(argument.repeat), indent=2), flush=True)
