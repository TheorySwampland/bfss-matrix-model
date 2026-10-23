"""New batch-095 weighted-radius identities; no old coefficient or trajectory."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main() -> None:
    q1, q2, p1, p2 = sp.symbols("q1 q2 p1 p2", real=True)
    dq1, dq2, dp1, dp2 = sp.symbols("dq1 dq2 dp1 dp2", real=True)
    q_squared = q1**2 + q2**2
    radius_fourth = q_squared**2 + p1**2 + p2**2
    actual_derivative = sum(
        sp.diff(radius_fourth, coordinate) * velocity
        for coordinate, velocity in zip(
            (q1, q2, p1, p2), (dq1, dq2, dp1, dp2), strict=True
        )
    )
    expected_derivative = (
        4 * q_squared * (q1 * dq1 + q2 * dq2)
        + 2 * (p1 * dp1 + p2 * dp2)
    )
    assert sp.expand(actual_derivative - expected_derivative) == 0

    rho, cq, cp = sp.symbols("rho cq cp", positive=True)
    derivative_bound = (4 * rho**3 * cq * rho**2 + 2 * rho**2 * cp * rho**3) / (
        4 * rho**3
    )
    speed_constant = cq + cp / 2
    assert sp.simplify(derivative_bound - speed_constant * rho**2) == 0

    radius0, rate, time = sp.symbols("radius0 rate time", positive=True)
    lower = radius0 / (1 + rate * radius0 * time)
    upper = radius0 / (1 - rate * radius0 * time)
    assert sp.simplify(sp.diff(lower, time) + rate * lower**2) == 0
    assert sp.simplify(sp.diff(upper, time) - rate * upper**2) == 0
    assert sp.simplify(1 / lower - 1 / radius0 - rate * time) == 0
    assert sp.simplify(1 / upper - 1 / radius0 + rate * time) == 0
    assert sp.Rational(1, 1) / (1 + sp.Rational(1, 2)) > sp.Rational(1, 2)
    assert sp.Rational(1, 1) / (1 - sp.Rational(1, 2)) == 2

    target, start = sp.symbols("target start", positive=True)
    approach_time = (1 / target - 1 / start) / rate
    assert sp.simplify(lower.subs({radius0: start, time: approach_time}) - target) == 0

    h, native_scale, delta_fixed, m = sp.symbols(
        "h native_scale delta_fixed m", positive=True
    )
    shrinking = h ** sp.Rational(1, 3) * native_scale
    assert sp.simplify(h / shrinking**2) == h ** sp.Rational(1, 3) / native_scale**2
    assert sp.simplify(h ** sp.Rational(4, 3) / shrinking**4) == native_scale**-4
    assert sp.simplify(1 / shrinking) == h ** -sp.Rational(1, 3) / native_scale
    fixed_separation = m * delta_fixed / 2 - m * delta_fixed / 4
    assert sp.simplify(fixed_separation - m * delta_fixed / 4) == 0

    record = {
        "scope": "new actual-flow weighted-radius and reinjection-scale identities only",
        "sympy_version": sp.__version__,
        "all_assertions_passed": True,
        "radius": {
            "definition": "(|Q|^4+|P|^2)^(1/4)",
            "differentiated_fourth_power_identity": True,
            "speed_constant": str(speed_constant),
            "speed_bound": "abs(rho_dot) <= (C_Q+C_P/2)*rho^2",
            "reciprocal_speed_bound": "abs(d(1/rho)/dt) <= C",
        },
        "finite_passage": {
            "lower_comparison": str(lower),
            "upper_comparison": str(upper),
            "five_time_condition": "5*C*M*Delta <= 1/2",
            "returned_radius_lower": "m*Delta/2",
            "returned_radius_upper": "2*M*Delta",
            "fixed_microlocal_gap": str(fixed_separation),
        },
        "later_reentry": {
            "necessary_local_time": str(approach_time),
            "old_window_inverse_scale": "h^(-1/3)/L_h",
            "cutoff_nonstationary_gain": "h^(1/3)/L_h^2",
            "normalized_energy_ratio": "L_h^(-4)",
        },
        "not_computed": [
            "old coefficient, certificate or trajectory",
            "numerical chart supremum or allowed Delta",
            "absence of eventual long-time reinjection",
            "an unknown complementary-source cancellation",
            "spectrum or original minimal domain",
        ],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
