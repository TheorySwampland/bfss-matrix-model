"""Certified coefficient intervals for the new planar attachment problem.

Run:
uv run --with python-flint python \
    research/bfss-higher-rank-excited-states/work/spectator-coefficient-refinement.py \
    --output <result.json>

This refines the earlier coarse Riemann enclosure because the new finite-flight
shooting needs much narrower parameter uncertainty. It does not rerun a Floquet
calculation. The inverse-sine integrand removes the endpoint branch in acos.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import time

import flint
from flint import acb, arb, ctx


def integrand(kind):
    def evaluate(point, analytic):
        sine = point.sin()
        denominator = (1 + sine * sine).sqrt(analytic=analytic)
        if kind == 0:
            return 1 / denominator
        if kind == 1:
            return sine * sine / denominator
        argument = point.cos() / acb(2).sqrt()
        # asin has cuts (-infinity,-1] and [1,infinity). Its Python method
        # has no analytic flag, so check a sufficient cut-free strip here.
        if analytic and not (-1 < argument.real and argument.real < 1):
            return acb("nan")
        angle = argument.asin()
        return angle * angle / denominator
    return evaluate


def enclosure(value, digits=40):
    scale = 10**digits
    lower = int((value * scale).lower().floor().unique_fmpz())
    upper = int((value * scale).upper().ceil().unique_fmpz())

    def decimal(integer):
        sign = "-" if integer < 0 else ""
        text = str(abs(integer)).zfill(digits + 1)
        return sign + text[:-digits] + "." + text[-digits:]

    lo, hi = decimal(lower), decimal(upper)
    assert arb(lo) < value and value < arb(hi)
    assert upper - lower <= 2
    return {
        "arb_ball": value.str(60, more=True),
        "lower_decimal": lo,
        "upper_decimal": hi,
        "lower_rational": [str(lower), str(scale)],
        "upper_rational": [str(upper), str(scale)],
        "width_rational": [str(upper - lower), str(scale)],
    }


def run():
    started = time.monotonic()
    ctx.prec = 200
    tolerance = arb(2) ** -170
    values = [
        acb.integral(
            integrand(kind), acb(0), acb.pi() / 2,
            rel_tol=tolerance, abs_tol=tolerance,
            deg_limit=200, eval_limit=100000, depth_limit=30,
        )
        for kind in range(3)
    ]
    assert all(value.is_finite() and value.imag.contains(0) for value in values)
    i0, i1, i2 = [value.real for value in values]
    assert i0 > 1
    mu = i1 / i0
    kappa = arb(1) / 4 + 3 * i2 / (2 * i0)
    result = {
        "description": "Certified refined coefficients for the actual averaged "
                       "scalar model, for the new planar attachment precision.",
        "python_flint_version": flint.__version__,
        "precision_bits": ctx.prec,
        "relative_and_absolute_tolerance": "2^-170",
        "integration_interval": "[0, pi/2]",
        "integrand": [
            "1/sqrt(1+sin(u)^2)",
            "sin(u)^2/sqrt(1+sin(u)^2)",
            "asin(cos(u)/sqrt(2))^2/sqrt(1+sin(u)^2)",
        ],
        "I0": enclosure(i0),
        "I1": enclosure(i1),
        "I2": enclosure(i2),
        "mu": enclosure(mu),
        "kappa": enclosure(kappa),
        "analytic_branch_check": "sqrt forwards the integrator analytic flag; "
                                "asin requires -1 < Re(argument) < 1 "
                                "whenever analytic=True.",
        "scope": "Coefficient enclosure only; no finite flight or Floquet claim.",
        "elapsed_seconds": time.monotonic() - started,
    }
    for name in ("mu", "kappa"):
        interval = result[name]
        assert Fraction(interval["upper_decimal"]) > Fraction(interval["lower_decimal"])
        print(f"{name}: [{interval['lower_decimal']}, {interval['upper_decimal']}]",
              flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Saved in {result['elapsed_seconds']:.3f}s", flush=True)
