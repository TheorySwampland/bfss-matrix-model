"""Check new CAPD tail bounds using exact rational comparisons.

This is an output checker, not a replacement for CAPD's validated ODE enclosure.
The decimal interval endpoints are expanded by 10^-30 before comparison.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import re


PAD = Fraction(1, 10**30)
TAIL_KEYS = ("tail_u", "Ur", "Ua", "adapted_stable_norm")
Interval = tuple[Fraction, Fraction]


def rational_interval(text: str, limit: int = 1) -> Interval:
    match = re.fullmatch(r"\[\s*([^,]+),\s*([^\]]+)\]", text.strip())
    if match is None:
        raise ValueError(f"Invalid interval: {text!r}")
    lower, upper = (Fraction(x.strip()) for x in match.groups())
    if not -limit < lower <= upper < limit:
        raise ValueError(f"Printed interval exceeds its magnitude limit {limit}")
    return lower - PAD, upper + PAD


def add(*values: Interval) -> Interval:
    return tuple(sum(value[i] for value in values) for i in (0, 1))


def mul(a: Interval, b: Interval) -> Interval:
    candidates = [x * y for x in a for y in b]
    return min(candidates), max(candidates)


def scale(a: Interval, x: Fraction | int) -> Interval:
    return mul(a, (Fraction(x), Fraction(x)))


def square(a: Interval) -> Interval:
    ends = [x * x for x in a]
    return (Fraction(0) if a[0] <= 0 <= a[1] else min(ends), max(ends))


def inverse(a: Interval) -> Interval:
    if a[0] <= 0 <= a[1]:
        raise ValueError("Cannot invert an interval containing zero")
    return 1 / a[1], 1 / a[0]


def root(a: Interval) -> Interval:
    if a[0] < 0:
        raise ValueError("Cannot take the square root of a negative interval")
    factor = 10**40

    def floor(value: Fraction) -> Fraction:
        integer = isqrt(value.numerator * factor**2 // value.denominator)
        return Fraction(integer, factor)

    return floor(a[0]), floor(a[1]) + Fraction(1, factor)


def tail_from_state(state: dict[int, Interval]) -> dict[str, Interval]:
    if set(state) != set(range(15)):
        raise ValueError("Exactly fifteen raw state coordinates are required")
    state = state.copy()
    for index in (4, 5, 10, 11):
        state[index] = scale(state[index], -1)
    u = Fraction("0.00380280115")
    q = [scale(state[i], u) for i in range(6)]
    velocity = [scale(state[i + 6], u * u) for i in range(6)]
    rstar = root(scale(inverse(state[12]), Fraction(2, 3)))
    # Combine repeated linear terms before interval evaluation.
    ur = scale(add(velocity[4], scale(q[4], 3), scale(rstar, -4)), Fraction(1, 5))
    rho = scale(add(scale(q[4], 2), scale(velocity[4], -1), scale(rstar, -1)), Fraction(1, 5))
    ua = scale(add(velocity[0], scale(q[0], 4)), Fraction(1, 7))
    sigma = scale(add(scale(q[0], 3), scale(velocity[0], -1)), Fraction(1, 7))
    p1, p2 = add(q[1], velocity[1]), scale(velocity[1], -1)
    stable = [rho, sigma, p1, p2]
    for index, frequency_squared in (
        (5, Fraction(3, 20)),
        (2, Fraction(29, 140)),
        (3, Fraction(11, 20)),
    ):
        frequency = root((frequency_squared, frequency_squared))
        y = mul(add(velocity[index], scale(q[index], Fraction(1, 2))), inverse(frequency))
        stable.extend((q[index], y))
    d = root(add(*(square(value) for value in stable)))
    return {"tail_u": (u, u), "Ur": ur, "Ua": ua, "adapted_stable_norm": d}


def serial_interval(value: Interval) -> dict[str, object]:
    return {
        "lower_rational": [str(value[0].numerator), str(value[0].denominator)],
        "upper_rational": [str(value[1].numerator), str(value[1].denominator)],
        "lower_float_for_display": float(value[0]),
        "upper_float_for_display": float(value[1]),
    }


def parse_log(log: Path) -> tuple[int, dict, dict]:
    text = log.read_text()
    completion = re.findall(r"^completed=1 steps=(\d+)$", text, re.MULTILINE)
    if len(completion) != 1 or "FAIL:" in text:
        raise ValueError("Exactly one completed validated flow is required")
    groups: dict[str, dict[str, Interval]] = {}
    raw_states: dict[str, dict[int, Interval]] = {"whole": {}}
    current: str | None = None
    for line in text.splitlines():
        if line == "whole_parameter_box_tail":
            current = "whole"
            groups[current] = {}
        elif line in ("endpoint_sign=-1", "endpoint_sign=1"):
            current = "minus" if line.endswith("-1") else "plus"
            groups[current] = {}
            raw_states[current] = {}
        elif (match := re.fullmatch(r"(endpoint_)?x\[(\d+)\]=(.*)", line)):
            name = current if match.group(1) else "whole"
            if name not in raw_states:
                raise ValueError("A raw endpoint state appears before its label")
            index = int(match.group(2))
            if index in raw_states[name]:
                raise ValueError("Repeated raw state coordinate")
            raw_states[name][index] = rational_interval(match.group(3), 10**9)
        elif current and "=" in line:
            key, value = line.split("=", 1)
            if key in TAIL_KEYS:
                if key in groups[current]:
                    raise ValueError(f"Repeated {current}/{key}")
                groups[current][key] = rational_interval(value)
    if set(groups) not in ({"whole"}, {"whole", "minus", "plus"}):
        raise ValueError("Missing whole-family or endpoint output")
    for name, values in groups.items():
        if set(values) != set(TAIL_KEYS):
            raise ValueError(f"Incomplete tail output: {name}")
        if not values["tail_u"][0] < Fraction("0.00380280115") < values["tail_u"][1]:
            raise ValueError("Unexpected reference remaining time")

    return int(completion[0]), groups, raw_states


def check(
    log: Path,
    coefficient: Path,
    minus: Path | None = None,
    plus: Path | None = None,
) -> dict[str, object]:
    if (minus is None) != (plus is None):
        raise ValueError("Both separate endpoint logs must be supplied together")
    whole_steps, printed_groups, raw_states = parse_log(log)
    steps = {"whole": whole_steps}
    if minus is not None:
        for name, path in (("minus", minus), ("plus", plus)):
            count, printed, raw = parse_log(path)
            steps[name] = count
            printed_groups[name] = printed["whole"]
            raw_states[name] = raw["whole"]
    if set(raw_states) != {"whole", "minus", "plus"}:
        raise ValueError("Both endpoint enclosures are required")
    groups = {name: tail_from_state(value) for name, value in raw_states.items()}

    def inside(value: Interval, low: str, high: str) -> bool:
        return Fraction(low) < value[0] and value[1] < Fraction(high)

    conditions = {
        "whole_stable_norm_below_0.005": groups["whole"]["adapted_stable_norm"][1]
        < Fraction("0.005"),
        "whole_radial_below_0.0001": inside(
            groups["whole"]["Ur"], "-0.0001", "0.0001"
        ),
        "whole_axial_below_0.0054": inside(
            groups["whole"]["Ua"], "-0.0054", "0.0054"
        ),
        "minus_phase_positive_axial": inside(
            groups["minus"]["Ua"], "0.002", "0.003"
        ),
        "plus_phase_negative_axial": inside(
            groups["plus"]["Ua"], "-0.003", "-0.002"
        ),
    }
    for name in ("minus", "plus"):
        conditions[f"{name}_stable_norm_below_0.015"] = (
            groups[name]["adapted_stable_norm"][1] < Fraction("0.015")
        )
        conditions[f"{name}_radial_below_0.0001"] = inside(
            groups[name]["Ur"], "-0.0001", "0.0001"
        )
    refined = json.loads(coefficient.read_text())
    centers = {
        "mu": Fraction("0.4569465810444636"),
        "kappa": Fraction("0.7266024339384262"),
    }
    radius = Fraction("0.000000000001")
    coefficient_bounds = {}
    for key, center in centers.items():
        value = (
            Fraction(refined[key]["lower_decimal"]),
            Fraction(refined[key]["upper_decimal"]),
        )
        conditions[f"physical_{key}_inside_flight_box"] = (
            center - radius < value[0] <= value[1] < center + radius
        )
        coefficient_bounds[key] = serial_interval(value)
        # The separate runs use these exact rational centers and radii.
        # Their initialized MPFR intervals contain the rational endpoints.
        if minus is not None:
            endpoint_centers = {
                "mu": Fraction("0.45694658104446362537496662254768333661175"),
                "kappa": Fraction("0.72660243393842621844956179007820217171005"),
            }
            endpoint_radius = Fraction("5e-41")
            conditions[f"physical_{key}_inside_endpoint_box"] = (
                endpoint_centers[key] - endpoint_radius <= value[0]
                <= value[1] <= endpoint_centers[key] + endpoint_radius
            )
    return {
        "description": "Exact rational postcheck of the new CAPD MPFR finite flight.",
        "completed_steps": steps,
        "separate_endpoint_runs": minus is not None,
        "decimal_padding": "1e-30",
        "padding_reason": (
            "Raw state endpoints have magnitude below 10^9 and were printed "
            "with 42 significant decimal digits at 160-bit precision; 10^-30 "
            "strictly exceeds their possible decimal formatting error."
        ),
        "tail_recomputation": (
            "Exact rational interval arithmetic on padded raw state bounds, "
            "combining repeated linear terms before evaluation. Square roots "
            "use integer-square-root rational bounds with denominator 10^40."
        ),
        "conditions": conditions,
        "passed": all(conditions.values()),
        "tail_bounds": {
            name: {key: serial_interval(value) for key, value in values.items()}
            for name, values in groups.items()
        },
        "printed_tail_bounds": {
            name: {key: serial_interval(value) for key, value in values.items()}
            for name, values in printed_groups.items()
        },
        "physical_coefficient_bounds": coefficient_bounds,
        "scope": (
            "Tail chart, parameter inclusion, and endpoint sign checks. "
            "The whole-family and independent fixed-phase endpoint ODE "
            "enclosures are provided by the associated CAPD programs. "
            "No endpoint sign is inferred from the failed label restriction."
        ),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("log", type=Path)
    parser.add_argument(
        "--coefficient",
        type=Path,
        default=Path(__file__).with_name("spectator-coefficient-refinement.json"),
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument("--minus", type=Path)
    parser.add_argument("--plus", type=Path)
    args = parser.parse_args()
    result = check(args.log, args.coefficient, args.minus, args.plus)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)
    if not result["passed"]:
        raise SystemExit(1)
