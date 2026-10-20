"""Exact ordinary Spin(9) rows near the highest first weight in F_3^SU(3).

Run with:
uv run research/bfss-higher-rank-excited-states/work/su3-ordinary-spin9-face.py \
    --degree 8 --output <result.json>

Only integer Laurent polynomials and exact rational arithmetic are used.
Spin weights are doubled orthogonal coordinates; SU(3) weights are simple-root
coordinates. No Clifford matrix or BFSS Hamiltonian truncation is constructed.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from math import comb
from pathlib import Path
import time


def clean(polynomial):
    return {weight: value for weight, value in polynomial.items() if value}


def add_scaled(target, source, scale=1):
    for weight, value in source.items():
        target[weight] += scale * value


@lru_cache(None)
def spin7_orbit(weight):
    return tuple(sorted({
        tuple(sign * component for sign, component in zip(signs, permutation))
        for permutation in permutations(weight)
        for signs in product((-1, 1), repeat=3)
    }))


@lru_cache(None)
def su3_orbit(weight):
    pending = [weight]
    orbit = {weight}
    while pending:
        a, b = pending.pop()
        for reflected in ((b - a, b), (a, a - b)):
            if reflected not in orbit:
                orbit.add(reflected)
                pending.append(reflected)
    return tuple(sorted(orbit))


def multiply(left, right):
    result = defaultdict(int)
    if not left or not right:
        return {}
    dimension = len(next(iter(left)))
    if dimension == 2:
        for (a, b), left_value in left.items():
            for (c, d), right_value in right.items():
                result[(a + c, b + d)] += left_value * right_value
    elif dimension == 3:
        # Every three-variable input here is B3 Weyl invariant. Sum the mass of
        # each output orbit using just one representative of every left orbit.
        # Divide by the output orbit size before restoring its individual weights.
        if len(left) > len(right):
            left, right = right, left
        for (a, b, c), left_value in left.items():
            if not a >= b >= c >= 0:
                continue
            factor = len(spin7_orbit((a, b, c))) * left_value
            for (d, e, f), right_value in right.items():
                weight = tuple(sorted((abs(a + d), abs(b + e), abs(c + f)),
                                      reverse=True))
                result[weight] += factor * right_value
        expanded = {}
        for weight, mass in result.items():
            orbit = spin7_orbit(weight)
            assert mass % len(orbit) == 0
            coefficient = mass // len(orbit)
            if coefficient:
                expanded.update((member, coefficient) for member in orbit)
        return expanded
    else:
        raise ValueError("Only the required two- and three-dimensional tori.")
    return clean(result)


def partitions(total, ceiling=None):
    if total == 0:
        yield ()
        return
    if ceiling is None:
        ceiling = total
    for first in range(min(total, ceiling), 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def transpose(partition):
    return tuple(sum(value >= i for value in partition)
                 for i in range(1, partition[0] + 1)) if partition else ()


def schur_dimension(partition, dimension=8):
    result = Fraction(1)
    dual = transpose(partition)
    for i, row in enumerate(partition):
        for j in range(row):
            hook = row - j + dual[j] - i - 1
            result *= Fraction(dimension + j - i, hook)
    assert result.denominator == 1
    return result.numerator


@lru_cache(None)
def jacobi_trudi(partition):
    """Expand s_partition into products of complete symmetric functions."""
    length = len(partition)

    @lru_cache(None)
    def determinant(columns):
        row = length - len(columns)
        if not columns:
            return {(): 1}
        result = defaultdict(int)
        for position, column in enumerate(columns):
            degree = partition[row] - row + column
            if degree < 0:
                continue
            minor = determinant(columns[:position] + columns[position + 1:])
            sign = (-1) ** position
            for factors, coefficient in minor.items():
                key = tuple(sorted(factors + ((degree,) if degree else ()),
                                   reverse=True))
                result[key] += sign * coefficient
        return clean(result)

    answer = determinant(tuple(range(length)))
    assert all(sum(factors) == sum(partition) for factors in answer)
    return answer


def symmetric_characters(weights, maximum, exterior=False, copies=1):
    dimension = len(weights[0])
    zero = (0,) * dimension
    answer = [{zero: 1}]
    for degree in range(1, maximum + 1):
        numerator = defaultdict(int)
        for step in range(1, degree + 1):
            sign = (-1) ** (step - 1) if exterior else 1
            for weight in weights:
                shift = tuple(step * component for component in weight)
                for old_weight, coefficient in answer[degree - step].items():
                    target = tuple(a + b for a, b in zip(shift, old_weight))
                    numerator[target] += sign * copies * coefficient
        assert all(value % degree == 0 for value in numerator.values())
        answer.append(clean({weight: value // degree
                             for weight, value in numerator.items()}))
        assert all(value >= 0 for value in answer[-1].values())
        expected = (comb(copies * len(weights), degree) if exterior
                    else comb(copies * len(weights) + degree - 1, degree))
        assert sum(answer[-1].values()) == expected
    return answer


class SchurCharacter:
    def __init__(self, weights, maximum):
        self.dimension = len(weights)
        self.torus_dimension = len(weights[0])
        zero = (0,) * self.torus_dimension
        self.self_dual_determinant_one = (
            tuple(map(sum, zip(*weights))) == zero
            and sorted(weights) == sorted(tuple(-x for x in w) for w in weights)
        )
        self.complete = symmetric_characters(weights, maximum)
        self.product_cache = {(): {(0,) * len(weights[0]): 1}}
        self.character_cache = {}

    def complete_product(self, factors):
        if factors not in self.product_cache:
            self.product_cache[factors] = multiply(
                self.complete[factors[0]],
                self.complete_product(factors[1:]),
            )
        return self.product_cache[factors]

    def character(self, partition):
        original_dimension = schur_dimension(partition, self.dimension)
        if self.self_dual_determinant_one:
            padded = partition + (0,) * (self.dimension - len(partition))
            reduced = tuple(x - padded[-1] for x in padded if x > padded[-1])
            dual = tuple(padded[0] - x for x in reversed(padded) if x < padded[0])
            partition = min((reduced, dual), key=lambda p: (sum(p), p))
        if partition in self.character_cache:
            return self.character_cache[partition]
        result = defaultdict(int)
        for factors, coefficient in jacobi_trudi(partition).items():
            for weight, value in self.complete_product(factors).items():
                if self.torus_dimension == 3:
                    a, b, c = weight
                    if not a >= b >= c >= 0:
                        continue
                else:
                    a, b = weight
                    if not (2 * a >= b and 2 * b >= a):
                        continue
                result[weight] += coefficient * value
        result = clean(result)
        assert all(value >= 0 for value in result.values())
        expanded = {}
        for weight, coefficient in result.items():
            orbit = (spin7_orbit(weight) if self.torus_dimension == 3
                     else su3_orbit(weight))
            expanded.update((member, coefficient) for member in orbit)
        assert sum(expanded.values()) == original_dimension
        self.character_cache[partition] = expanded
        return expanded


ADJOINT = [(0, 0), (0, 0), (1, 0), (-1, 0), (0, 1), (0, -1),
           (1, 1), (-1, -1)]
SPINOR = list(product((-1, 1), repeat=3))
VECTOR = [(0, 0, 0)] + [
    tuple(2 * sign if axis == i else 0 for axis in range(3))
    for i in range(3) for sign in (-1, 1)
]


def root_denominator(roots):
    result = {(0, 0): 1}
    for root in roots:
        result = multiply(result, {(0, 0): 1, root: -1})
    return result


FULL_A2_DENOMINATOR = root_denominator(ADJOINT[2:])
NEGATIVE_A2_DENOMINATOR = root_denominator([(-1, 0), (0, -1), (-1, -1)])
assert FULL_A2_DENOMINATOR.get((0, 0)) == 6


def invariant_multiplicity(character):
    full = sum(value * character.get(tuple(-x for x in weight), 0)
               for weight, value in FULL_A2_DENOMINATOR.items())
    negative = sum(value * character.get(tuple(-x for x in weight), 0)
                   for weight, value in NEGATIVE_A2_DENOMINATOR.items())
    assert full == 6 * negative
    assert negative >= 0
    return negative


def weyl_rho(rank):
    rho = tuple(range(2 * rank - 1, 0, -2))
    answer = []
    for permutation in permutations(range(rank)):
        sign = (-1) ** sum(permutation[i] > permutation[j]
                           for i in range(rank) for j in range(i + 1, rank))
        for signs in product((-1, 1), repeat=rank):
            weight = tuple(signs[i] * rho[permutation[i]] for i in range(rank))
            determinant = sign
            for value in signs:
                determinant *= value
            answer.append((weight, determinant))
    return rho, answer


def exterior_vector():
    answer = []
    for degree in range(8):
        result = defaultdict(int)
        for selected in combinations(VECTOR, degree):
            weight = tuple(sum(term[i] for term in selected) for i in range(3))
            result[weight] += 1
        assert sum(result.values()) == comb(7, degree)
        answer.append(dict(result))
    return answer


def spin9_dimension(weight):
    rho = (7, 5, 3, 1)
    shifted = tuple(a + b for a, b in zip(weight, rho))
    answer = Fraction(1)
    for i in range(4):
        answer *= Fraction(shifted[i], rho[i])
        for j in range(i + 1, 4):
            answer *= Fraction(shifted[i] ** 2 - shifted[j] ** 2,
                               rho[i] ** 2 - rho[j] ** 2)
    assert answer.denominator == 1
    return answer.numerator


def spin9_casimir(weight):
    return Fraction(sum(x * (x + 2 * r)
                        for x, r in zip(weight, (7, 5, 3, 1))), 4)


def rational(value):
    value = Fraction(value)
    return {"numerator": value.numerator, "denominator": value.denominator}


def run(maximum):
    started = time.monotonic()
    gauge = SchurCharacter(ADJOINT, maximum)
    rotation = SchurCharacter(SPINOR, maximum)
    exterior_identity = symmetric_characters(
        ADJOINT, maximum, exterior=True, copies=8,
    )
    face = []
    degree_record = []
    for degree in range(maximum + 1):
        character = defaultdict(int)
        gauge_schur = []
        for partition in partitions(degree):
            if len(partition) > 8 or (partition and partition[0] > 8):
                continue
            dual = transpose(partition)
            multiplicity = invariant_multiplicity(gauge.character(dual))
            gauge_schur.append({
                "spinor_partition": list(partition),
                "adjoint_partition": list(dual),
                "gauge_invariant_multiplicity": multiplicity,
            })
            if multiplicity:
                add_scaled(character, rotation.character(partition), multiplicity)
        character = clean(character)
        assert all(value >= 0 for value in character.values())
        invariant_dimension = invariant_multiplicity(exterior_identity[degree])
        assert sum(character.values()) == invariant_dimension
        face.append(character)
        degree_record.append({
            "q": degree,
            "first_weight": rational(Fraction(32 - degree, 2)),
            "face_dimension": invariant_dimension,
            "face_weight_count": len(character),
            "face_weight_doubled": [
                [*weight, coefficient]
                for weight, coefficient in sorted(character.items())
            ],
            "skew_cauchy_coefficient": gauge_schur,
        })
        print(f"q={degree}: face_dimension={invariant_dimension}, "
              f"weights={len(character)}", flush=True)

    vector_exterior = exterior_vector()
    rho, alternant = weyl_rho(3)
    rows = []
    for degree in range(maximum + 1):
        residual = defaultdict(int)
        for r in range(min(7, degree // 2) + 1):
            add_scaled(residual, multiply(face[degree - 2 * r],
                                          vector_exterior[r]), (-1) ** r)
        residual = clean(residual)
        degree_rows = []
        values = range(degree % 2, degree + 1, 2)
        for tail in product(values, repeat=3):
            if not (32 - degree >= tail[0] >= tail[1] >= tail[2]):
                continue
            shifted = tuple(a + b for a, b in zip(tail, rho))
            multiplicity = sum(
                sign * residual.get(tuple(a - b for a, b in zip(shifted, wrho)), 0)
                for wrho, sign in alternant
            )
            assert multiplicity >= 0, (degree, tail, multiplicity)
            if not multiplicity:
                continue
            highest = (32 - degree,) + tail
            dimension = spin9_dimension(highest)
            casimir = spin9_casimir(highest)
            row = {
                "q": degree,
                "highest_weight_doubled": list(highest),
                "highest_weight": [rational(Fraction(value, 2)) for value in highest],
                "dynkin_label": [
                    (highest[0] - highest[1]) // 2,
                    (highest[1] - highest[2]) // 2,
                    (highest[2] - highest[3]) // 2,
                    highest[3],
                ],
                "multiplicity": multiplicity,
                "irrep_dimension": dimension,
                "isotypic_dimension": multiplicity * dimension,
                "quadratic_casimir": rational(casimir),
                "cartan_square_trace": rational(multiplicity * dimension * casimir / 36),
                "fermion_parity": "even" if degree % 2 == 0 else "odd",
            }
            degree_rows.append(row)
        rows.extend(degree_rows)
        degree_record[degree]["ordinary_row_count"] = len(degree_rows)
        degree_record[degree]["ordinary_multiplicity_sum"] = sum(
            row["multiplicity"] for row in degree_rows)
        degree_record[degree]["ordinary_isotypic_dimension"] = sum(
            row["isotypic_dimension"] for row in degree_rows)
        print(f"q={degree}: ordinary_rows={len(degree_rows)}, "
              f"copies={degree_record[degree]['ordinary_multiplicity_sum']}",
              flush=True)

    included_dimension = sum(row["isotypic_dimension"] for row in rows)
    total_dimension = 342992521134080
    assert included_dimension <= total_dimension
    if maximum == 32:
        assert included_dimension == total_dimension
        assert sum(row["isotypic_dimension"] for row in rows
                   if row["fermion_parity"] == "even") == total_dimension // 2
        assert sum(row["isotypic_dimension"] for row in rows
                   if row["fermion_parity"] == "odd") == total_dimension // 2
    return {
        "description": "Exact exhaustive ordinary Spin(9) rows at first weight "
                       "lambda_1=16-q/2, 0<=q<=maximum_q, in F_3^SU(3).",
        "maximum_q": maximum,
        "gauge_rank": 3,
        "bosonic_hermite_degree": 0,
        "arithmetic": "integer Laurent polynomial and exact rational",
        "known_full_gauge_singlet_dimension": total_dimension,
        "ordinary_row_count": len(rows),
        "ordinary_multiplicity_sum": sum(row["multiplicity"] for row in rows),
        "included_isotypic_dimension": included_dimension,
        "not_included_dimension": total_dimension - included_dimension,
        "included_cartan_square_trace": rational(sum(
            Fraction(row["cartan_square_trace"]["numerator"],
                     row["cartan_square_trace"]["denominator"]) for row in rows)),
        "degree": degree_record,
        "row": rows,
        "elapsed_seconds": time.monotonic() - started,
        "local_arithmetic_invariant": [
            "Newton divisions are exact and ambient symmetric/exterior dimensions agree.",
            "Every Schur weight coefficient is nonnegative and hook-content dimensions agree.",
            "Full and negative-root SU(3) constant terms agree.",
            "Skew-Cauchy face dimensions agree with direct gauge exterior-power characters.",
            "Extracted ordinary multiplicities and Weyl dimensions are nonnegative integers.",
        ],
        "scope": "Rows are fermion-observation representations, not Hamiltonian eigenstates. "
                 "No finite-domain eigenvalue or point-spectrum conclusion is inferred.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    if not 0 <= arguments.degree <= 32:
        parser.error("--degree must be between 0 and 32")
    result = run(arguments.degree)
    arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Saved {result['ordinary_row_count']} rows, "
          f"dimension={result['included_isotypic_dimension']}, "
          f"elapsed={result['elapsed_seconds']:.3f}s", flush=True)
