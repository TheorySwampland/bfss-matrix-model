"""Derivative-forest topology and Wick signs for the finite charge product.

This module has no spin/color basis dependency. Charge labels follow the
left-to-right order Q_0 ... Q_(n-1), where Q_i = S_i(X) + D_i^mu d_mu
and D_i is constant. Every derivative therefore hits a later multiplication
coefficient or a boundary factor. Each connected block is a star whose
largest charge label is its multiplication root. Quadratic S gives blocks
of size at most three. All forest Leibniz coefficients are one.

Default boundary_capacities=() means that the full charge product acts on
the constant ket after Gaussian conjugation. The folded boundary can also
be represented: use (3,) for its scalar cubic, or (2, 2) for its two quadratic
fermion factors. Boundary root b has label n+b and is not a charge vertex.

Run the bounded deterministic check with:
    uv run --no-project python work/eight_charge_forest_basis.py --check
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import lru_cache
import itertools
import json
import math
import operator
from typing import Iterator, Sequence


@dataclass(frozen=True, slots=True)
class ForestTopology:
    """A derivative leaf has targets[i]>=0; a charge root has targets[i]=-1.

    roots, incoming, and block_masks have matching positions. Roots and
    incoming leaves are in ascending label order. A boundary block mask
    includes its boundary-root bit, which is above all charge bits.
    """

    targets: tuple[int, ...]
    roots: tuple[int, ...]
    incoming: tuple[tuple[int, ...], ...]
    block_masks: tuple[int, ...]

    @property
    def derivative_count(self) -> int:
        return sum(target >= 0 for target in self.targets)

    @property
    def blocks(self) -> tuple[tuple[int, tuple[int, ...]], ...]:
        return tuple(zip(self.roots, self.incoming))


@dataclass(frozen=True, slots=True)
class WickMatching:
    """Internal vacuum pairs and the ordered, unpaired creation columns.

    For F_ij=<vac|theta_i theta_j|vac>, multiply sign*prod(F_ij) by the
    ordinary Slater determinant of the creation columns in remaining order.
    The Slater bra convention is <vac|a(u_k)...a(u_1).
    """

    pairs: tuple[tuple[int, int], ...]
    remaining: tuple[int, ...]
    sign: int

    @property
    def remaining_mask(self) -> int:
        return sum(1 << index for index in self.remaining)


def _capacities(
    charge_count: int,
    boundary_capacities: Sequence[int],
    charge_capacities: int | Sequence[int],
) -> tuple[int, tuple[int, ...], tuple[int, ...]]:
    count = operator.index(charge_count)
    if count < 0:
        raise ValueError("charge_count must be nonnegative")
    boundary = tuple(operator.index(value) for value in boundary_capacities)
    try:
        capacity = operator.index(charge_capacities)
    except TypeError:
        charge = tuple(operator.index(value) for value in charge_capacities)
        if len(charge) != count:
            raise ValueError("one capacity is required for each charge")
    else:
        charge = (capacity,) * count
    if any(value < 0 for value in boundary + charge):
        raise ValueError("polynomial derivative capacities must be nonnegative")
    return count, boundary, charge


def iter_forest_targets(
    charge_count: int,
    boundary_capacities: Sequence[int] = (),
    charge_capacities: int | Sequence[int] = 2,
) -> Iterator[tuple[int, ...]]:
    """Stream compact target tuples without constructing topology objects.

    Traversal is deterministic: at each charge, choose multiplication first,
    then attach to each available root. Charges are visited right to left.
    """
    count, boundary, charge = _capacities(
        charge_count, boundary_capacities, charge_capacities
    )
    targets = [-1] * count
    available = list(range(count, count + len(boundary)))
    capacity = list(charge + boundary)

    def visit(index: int) -> Iterator[tuple[int, ...]]:
        if index < 0:
            yield tuple(targets)
            return
        targets[index] = -1
        available.append(index)
        yield from visit(index - 1)
        available.pop()
        for root in available:
            if capacity[root] == 0:
                continue
            targets[index] = root
            capacity[root] -= 1
            yield from visit(index - 1)
            capacity[root] += 1
        targets[index] = -1

    yield from visit(count - 1)


def topology_from_targets(
    targets: Sequence[int], boundary_count: int = 0
) -> ForestTopology:
    """Decode compact targets, rejecting invalid edges or derivative roots."""
    targets = tuple(operator.index(value) for value in targets)
    boundary_count = operator.index(boundary_count)
    if boundary_count < 0:
        raise ValueError("boundary_count must be nonnegative")
    count = len(targets)
    roots = tuple(index for index, target in enumerate(targets) if target == -1)
    roots += tuple(range(count, count + boundary_count))
    incoming = {root: [] for root in roots}
    for leaf, target in enumerate(targets):
        if target == -1:
            continue
        if target <= leaf or target not in incoming:
            raise ValueError("each derivative must target a later multiplication root")
        incoming[target].append(leaf)
    leaves = tuple(tuple(incoming[root]) for root in roots)
    masks = tuple((1 << root) | sum(1 << leaf for leaf in group)
                  for root, group in zip(roots, leaves))
    return ForestTopology(targets, roots, leaves, masks)


def iter_forests(
    charge_count: int,
    boundary_capacities: Sequence[int] = (),
    charge_capacities: int | Sequence[int] = 2,
) -> Iterator[ForestTopology]:
    """Stream the exact finite product-rule forest expansion."""
    boundary = tuple(boundary_capacities)
    for targets in iter_forest_targets(charge_count, boundary, charge_capacities):
        yield topology_from_targets(targets, len(boundary))


def forest_counts_by_order(
    charge_count: int,
    boundary_capacities: Sequence[int] = (),
    charge_capacities: int | Sequence[int] = 2,
) -> tuple[int, ...]:
    """Count forests by derivative count, without enumerating forests.

    Roots of equal remaining capacity are equivalent for this count. Their
    multiplicity is retained when a derivative chooses one of those roots.
    """
    count, boundary, charge = _capacities(
        charge_count, boundary_capacities, charge_capacities
    )
    maximum = max(boundary + charge, default=0)
    profile = tuple(boundary.count(value) for value in range(1, maximum + 1))

    @lru_cache(maxsize=None)
    def visit(index: int, profile: tuple[int, ...]) -> tuple[int, ...]:
        if index < 0:
            return (1,)
        added = list(profile)
        if charge[index]:
            added[charge[index] - 1] += 1
        result = list(visit(index - 1, tuple(added))) + [0]
        for slot, multiplicity in enumerate(profile):
            if not multiplicity:
                continue
            reduced = list(profile)
            reduced[slot] -= 1
            if slot:
                reduced[slot - 1] += 1
            for degree, value in enumerate(visit(index - 1, tuple(reduced))):
                result[degree + 1] += multiplicity * value
        return tuple(result)

    return visit(count - 1, profile)


def count_forests(
    charge_count: int,
    boundary_capacities: Sequence[int] = (),
    charge_capacities: int | Sequence[int] = 2,
) -> int:
    return sum(forest_counts_by_order(
        charge_count, boundary_capacities, charge_capacities
    ))


def count_wick_matchings(vertex_count: int, unpaired_count: int) -> int:
    """Return n!/(k! 2^m m!), with n=k+2m; incompatible k gives zero."""
    count, unpaired = operator.index(vertex_count), operator.index(unpaired_count)
    if count < 0:
        raise ValueError("vertex_count must be nonnegative")
    if unpaired < 0 or unpaired > count or (count - unpaired) % 2:
        return 0
    pairs = (count - unpaired) // 2
    return math.factorial(count) // (
        math.factorial(unpaired) * 2**pairs * math.factorial(pairs)
    )


def iter_wick_matchings(
    vertex_count: int, unpaired_count: int
) -> Iterator[WickMatching]:
    """Enumerate partial Wick pairings, including crossings past unpaired legs.

    Removing a pair in positions 0 and j contributes (-1)^(j-1). Remaining
    vertices retain their original order, so no further determinant sign is
    needed. Pair endpoints are always increasing.
    """
    count, unpaired = operator.index(vertex_count), operator.index(unpaired_count)
    if count_wick_matchings(count, unpaired) == 0:
        return

    def visit(
        active: tuple[int, ...], needed: int
    ) -> Iterator[WickMatching]:
        if not active:
            yield WickMatching((), (), 1)
            return
        first, tail = active[0], active[1:]
        if needed:
            for item in visit(tail, needed - 1):
                yield WickMatching(item.pairs, (first,) + item.remaining, item.sign)
        if len(active) > needed:
            for position, second in enumerate(tail):
                rest = tail[:position] + tail[position + 1:]
                phase = -1 if position % 2 else 1
                for item in visit(rest, needed):
                    yield WickMatching(((first, second),) + item.pairs,
                                       item.remaining, phase * item.sign)

    yield from visit(tuple(range(count)), unpaired)


def bounded_check() -> dict[str, object]:
    """Check small forest counts and Wick signs against a two-mode Fock ket."""
    expected = (1, 1, 2, 5, 14, 46, 166, 652, 2780, 12644)
    assert tuple(count_forests(count) for count in range(10)) == expected
    for count, boundary in ((0, ()), (4, ()), (3, (3,)), (3, (2, 2))):
        forests = list(iter_forests(count, boundary))
        assert len(forests) == count_forests(count, boundary)
        assert len({forest.targets for forest in forests}) == len(forests)
        actual = tuple(sum(f.derivative_count == order for f in forests)
                       for order in range(count + 1))
        assert actual == forest_counts_by_order(count, boundary)

    creator = ((1, 2), (0, 1j), (2, -1), (1j, 1))
    annihilator = ((2, -1j), (1, 0), (-1, 2), (0, 3))

    def apply(index: int, ket: list[complex]) -> list[complex]:
        result = [0j] * 4
        for mask, value in enumerate(ket):
            for mode in range(2):
                bit = 1 << mode
                phase = (-1) ** ((mask & (bit - 1)).bit_count())
                coefficient = annihilator[index][mode] if mask & bit else creator[index][mode]
                result[mask ^ bit] += phase * coefficient * value
        return result

    checks = 0
    for count in (3, 4):
        ket = [1, 0, 0, 0]
        for index in reversed(range(count)):
            ket = apply(index, ket)
        for occupied_count in range(3):
            matchings = list(iter_wick_matchings(count, occupied_count))
            assert len(matchings) == count_wick_matchings(count, occupied_count)
            for occupied in itertools.combinations(range(2), occupied_count):
                amplitude = 0j
                for matching in matchings:
                    value = matching.sign
                    for left, right in matching.pairs:
                        value *= sum(annihilator[left][mode] * creator[right][mode]
                                     for mode in range(2))
                    remaining = matching.remaining
                    if occupied_count == 1:
                        value *= creator[remaining[0]][occupied[0]]
                    elif occupied_count == 2:
                        left, right = remaining
                        value *= (creator[left][0] * creator[right][1]
                                  - creator[left][1] * creator[right][0])
                    amplitude += value
                assert amplitude == ket[sum(1 << mode for mode in occupied)]
                checks += 1
    return {"forest_count_n8": expected[8], "forest_count_n9": expected[9],
            "two_mode_amplitude_checks": checks, "status": "passed"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--charges", type=int, default=8)
    parser.add_argument("--boundary", type=int, nargs="*", default=[])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = {"charge_count": args.charges, "boundary_capacities": args.boundary,
              "forest_count_by_derivative_order": forest_counts_by_order(args.charges, args.boundary),
              "forest_count": count_forests(args.charges, args.boundary),
              "wick_count_by_unpaired_count": {
                  str(k): count_wick_matchings(args.charges, k)
                  for k in range(args.charges % 2, args.charges + 1, 2)}}
    if args.check:
        result["bounded_check"] = bounded_check()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
