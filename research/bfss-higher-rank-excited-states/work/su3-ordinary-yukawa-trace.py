"""Exact torus Wick insertion for ordinary Spin(9) Yukawa-square traces.

Use:
uv run research/bfss-higher-rank-excited-states/work/su3-ordinary-yukawa-trace.py \
    --degree 6 --output <result.json>

The companion character module supplies Schur polynomials and Weyl extraction.
No finite-dimensional approximation to the BFSS Hamiltonian is used.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import importlib.util
from itertools import product
import json
from pathlib import Path
import time


SPEC = importlib.util.spec_from_file_location(
    "spin9_face", Path(__file__).with_name("su3-ordinary-spin9-face.py"),
)
FACE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FACE)
COLOR = sorted(set(FACE.ADJOINT))
SPIN = FACE.SPINOR
MODE = [(spin, color) for spin in SPIN for color in COLOR]


def bracket(left, right):
    """Aggregate squared bracket in orthonormal complex root spaces."""
    zero = (0, 0)
    if left == zero and right == zero:
        return 0
    if left == zero or right == zero:
        return 2
    total = tuple(a + b for a, b in zip(left, right))
    if total == zero:
        return 2
    return int(total in COLOR)


def dot(left, right):
    return (2 * left[0] * right[0] + 2 * left[1] * right[1]
            - left[0] * right[1] - left[1] * right[0])


def parity(spin):
    return spin[0] * spin[1] * spin[2]


def quadratic_kernel():
    index = {mode: i for i, mode in enumerate(MODE)}
    kernel = defaultdict(int)

    def add(first, second, value):
        if value:
            kernel[tuple(sorted((index[first], index[second])))] += value

    for spin, color in MODE:
        opposite = tuple(-x for x in spin)
        for other in COLOR:
            add((spin, color), (opposite, other), 2 * bracket(color, other))
            transition = bracket(tuple(-x for x in other), color)
            add((spin, color), (spin, other), -transition)
            for axis in range(3):
                flipped = tuple(-x if i == axis else x
                                for i, x in enumerate(spin))
                add((spin, color), (flipped, other), -2 * transition)
        for other_spin, other_color in MODE:
            add((spin, color), (other_spin, other_color),
                parity(spin) * parity(other_spin) * dot(color, other_color))
    kernel = FACE.clean(kernel)
    assert all(first != second for first, second in kernel)
    assert sum(bracket(a, b) for a in COLOR for b in COLOR) == 48
    # At the identity all occupation parameters equal 1/2.
    assert Fraction(384) + 30 * 32 + Fraction(sum(kernel.values()), 4) == 864
    return kernel


def joint_character(maximum):
    gauge = FACE.SchurCharacter(FACE.ADJOINT, maximum)
    rotation = FACE.SchurCharacter(SPIN, maximum)
    output = []
    for degree in range(maximum + 1):
        current = defaultdict(lambda: defaultdict(int))
        for partition in FACE.partitions(degree):
            if len(partition) > 8 or (partition and partition[0] > 8):
                continue
            gauge_character = gauge.character(FACE.transpose(partition))
            spin_character = rotation.character(partition)
            for color, color_coefficient in gauge_character.items():
                target = current[color]
                for spin, spin_coefficient in spin_character.items():
                    target[spin] += color_coefficient * spin_coefficient
        output.append({color: dict(polynomial)
                       for color, polynomial in current.items()})
        print(f"joint q={degree}: "
              f"{sum(len(polynomial) for polynomial in current.values())} weights",
              flush=True)
    return output


def project(character, shift=(0, 0)):
    result = defaultdict(int)
    for weight, coefficient in FACE.FULL_A2_DENOMINATOR.items():
        color = tuple(-a - b for a, b in zip(weight, shift))
        for spin, value in character.get(color, {}).items():
            result[spin] += coefficient * value
    assert all(value % 6 == 0 for value in result.values())
    return FACE.clean({spin: value // 6 for spin, value in result.items()})


def inserted_face(joint, maximum, kernel):
    raw_face = [project(character) for character in joint]
    result = []
    for degree in range(maximum + 1):
        numerator = defaultdict(int)
        FACE.add_scaled(numerator, raw_face[degree], 6 * (384 + 30 * degree))
        # Keep the Haar denominator until all noninvariant monomials are added.
        for (first, second), coefficient in kernel.items():
            spin_a, color_a = MODE[first]
            spin_b, color_b = MODE[second]
            for power_a in range(1, degree):
                for power_b in range(1, degree - power_a + 1):
                    remainder = degree - power_a - power_b
                    spin_shift = tuple(power_a * a + power_b * b
                                       for a, b in zip(spin_a, spin_b))
                    color_shift = tuple(power_a * a + power_b * b
                                        for a, b in zip(color_a, color_b))
                    factor = coefficient * (-1) ** (power_a + power_b)
                    for haar_weight, haar_coefficient in FACE.FULL_A2_DENOMINATOR.items():
                        color = tuple(-a - b for a, b in zip(haar_weight, color_shift))
                        for spin, value in joint[remainder].get(color, {}).items():
                            target = tuple(a + b for a, b in zip(spin, spin_shift))
                            numerator[target] += factor * haar_coefficient * value
        assert all(value % 6 == 0 for value in numerator.values())
        current = FACE.clean({spin: value // 6 for spin, value in numerator.items()})
        assert all(value >= 0 for value in current.values())
        for spin, value in current.items():
            assert all(current.get(member) == value for member in FACE.spin7_orbit(spin))
        result.append(current)
        print(f"inserted q={degree}: trace={sum(current.values())}", flush=True)
    return raw_face, result


def extract(character, degree, vector_exterior, rho, alternant):
    residual = defaultdict(int)
    for r in range(min(7, degree // 2) + 1):
        FACE.add_scaled(residual, FACE.multiply(character[degree - 2 * r],
                                               vector_exterior[r]), (-1) ** r)
    rows = {}
    values = range(degree % 2, degree + 1, 2)
    for tail in product(values, repeat=3):
        if not 32 - degree >= tail[0] >= tail[1] >= tail[2]:
            continue
        shifted = tuple(a + b for a, b in zip(tail, rho))
        coefficient = sum(
            sign * residual.get(tuple(a - b for a, b in zip(shifted, wrho)), 0)
            for wrho, sign in alternant
        )
        assert coefficient >= 0, (degree, tail, coefficient)
        if coefficient:
            rows[(32 - degree,) + tail] = coefficient
    return rows


def run(maximum):
    started = time.monotonic()
    kernel = quadratic_kernel()
    joint = joint_character(maximum)
    face, inserted = inserted_face(joint, maximum, kernel)
    vector_exterior = FACE.exterior_vector()
    rho, alternant = FACE.weyl_rho(3)
    rows = []
    for degree in range(maximum + 1):
        multiplicities = extract(face, degree, vector_exterior, rho, alternant)
        traces = extract(inserted, degree, vector_exterior, rho, alternant)
        assert multiplicities.keys() == traces.keys()
        for weight, multiplicity in multiplicities.items():
            value = traces[weight]
            rows.append({
                "q": degree,
                "highest_weight_doubled": list(weight),
                "multiplicity": multiplicity,
                "irrep_dimension": FACE.spin9_dimension(weight),
                "quadratic_casimir": FACE.rational(FACE.spin9_casimir(weight)),
                "yukawa_square_multiplicity_trace": value,
                "yukawa_square_average": FACE.rational(Fraction(value, multiplicity)),
                "gaussian_yukawa_second_moment_coefficient":
                    FACE.rational(Fraction(value, 2 * multiplicity)),
                "full_yukawa_square_isotypic_trace": value * FACE.spin9_dimension(weight),
            })
    assert rows[0]["yukawa_square_multiplicity_trace"] == 384
    if maximum >= 2:
        assert rows[1]["highest_weight_doubled"] == [30, 2, 2, 0]
        assert rows[1]["yukawa_square_multiplicity_trace"] == 480
        assert sum(inserted[2].values()) == 12768
    return {
        "description": "Exact ordinary Spin(9) trace of Y=sum_ai (B_i^a)^2 "
                       "in the SU(3)-singlet constant fermion module.",
        "maximum_q": maximum,
        "arithmetic": "integer Laurent polynomial and exact rational",
        "quadratic_kernel_nonzero_unordered_pair": len(kernel),
        "degree": [{
            "q": q,
            "gauge_singlet_face_dimension": sum(face[q].values()),
            "gauge_singlet_face_yukawa_trace": sum(inserted[q].values()),
            "yukawa_trace_weight_doubled": [[*weight, coefficient]
                for weight, coefficient in sorted(inserted[q].items())],
        } for q in range(maximum + 1)],
        "row": rows,
        "elapsed_seconds": time.monotonic() - started,
        "scope": "Ordinary multiplicity-space traces, not a diagonalization "
                 "of Y on repeated types; no point-spectrum assertion.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=6)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 <= args.degree <= 12:
        parser.error("--degree must be between 0 and 12")
    answer = run(args.degree)
    args.output.write_text(json.dumps(answer, indent=2) + "\n")
    print(f"Saved {len(answer['row'])} rows in {answer['elapsed_seconds']:.3f}s",
          flush=True)
