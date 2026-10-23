"""Fresh outward-rounded bounds for the all-phase full-matrix radial corridor."""

from __future__ import annotations

import json
from pathlib import Path

from flint import arb, ctx


def main() -> None:
    ctx.prec = 224
    two = arb(2)
    three = arb(3)
    amplitude = 1 / three.sqrt().sqrt()
    radius_max = arb(6).sqrt() * amplitude
    k_upper = arb.pi() * (1 + two.sqrt()) / 4
    radius_period_upper = two.sqrt() * k_upper / amplitude
    lower_radius = arb(3) / 4
    upper_radius = arb(5) / 4
    minimum_speed_squared = 2 - upper_radius**4 / 6
    minimum_flux_squared = 2 * lower_radius**2 - lower_radius**6 / 6
    window_duration_upper = (upper_radius - lower_radius) / minimum_speed_squared.sqrt()
    window_end_upper = arb(1) / 4 + radius_period_upper + window_duration_upper
    growth_rate = (arb(64) + 54) / 16
    input_distance = arb("1e-24")
    phase_distance_bound = arb(40).exp() * input_distance
    radius_error = phase_distance_bound / 8
    flux_error = (
        two.sqrt() * phase_distance_bound / 8
        + radius_max * phase_distance_bound
        + phase_distance_bound**2 / 8
    )
    radial_guard = arb("1e-4")
    outer_guard_radius = 1 + radial_guard
    core_passage_upper = two.sqrt() * outer_guard_radius * (
        1 + ((1 - outer_guard_radius**4 / 12).sqrt() ** -1 - 1) / 5
    )
    core_passage_end_upper = radial_guard + radius_period_upper + core_passage_upper
    guard_flux_squared = (
        2 * (1 - radial_guard) ** 2 - (1 - radial_guard) ** 6 / 6
    )

    assert amplitude > arb(3) / 4
    assert k_upper < 2
    assert radius_period_upper < 4
    assert radius_max < arb("1.862")
    assert minimum_speed_squared > 1
    assert minimum_flux_squared > 1
    assert (minimum_flux_squared - arb(8973) / 8192).contains(0)
    assert window_duration_upper < arb(1) / 2
    assert window_end_upper < 5
    assert growth_rate < 8
    assert phase_distance_bound < arb("2.4e-7")
    assert radius_error < arb("3e-8")
    assert flux_error < arb("5e-7")
    assert upper_radius - radius_error > 1
    assert lower_radius + radius_error < 1
    assert radius_max + radius_error < 2
    assert -1 + flux_error < arb("-0.999999")
    assert phase_distance_bound / 8 < 1
    assert core_passage_end_upper < 5
    assert guard_flux_squared > 1
    assert radius_error < radial_guard

    record = {
        "scope": "new period and full-matrix Gronwall/radial-flux bounds only",
        "arithmetic": {"library": "python-flint Arb", "precision_bits": ctx.prec},
        "all_assertions_passed": True,
        "breathing_bound": {
            "amplitude": str(amplitude),
            "radius_max": str(radius_max),
            "elliptic_integral_chord_upper": str(k_upper),
            "radius_period_upper": str(radius_period_upper),
            "window_minimum_speed_squared": str(minimum_speed_squared),
            "window_minimum_flux_squared": str(minimum_flux_squared),
            "window_duration_upper": str(window_duration_upper),
            "window_end_upper_after_quarter_time_delay": str(window_end_upper),
            "core_radial_guard": str(radial_guard),
            "complete_core_passage_duration_upper": str(core_passage_upper),
            "complete_core_passage_end_upper": str(core_passage_end_upper),
            "core_guard_minimum_flux_squared": str(guard_flux_squared),
        },
        "matrix_corridor": {
            "weighted_input_distance": "1e-24",
            "configuration_bootstrap_radius": 3,
            "time_horizon": 5,
            "differential_growth_bound": str(growth_rate),
            "phase_distance_at_time5_upper": str(phase_distance_bound),
            "radius_error_upper": str(radius_error),
            "flux_error_upper": str(flux_error),
            "coarse_phase_distance_bound": "2.4e-7",
            "coarse_radius_error_bound": "3e-8",
            "coarse_flux_error_bound": "5e-7",
            "inward_radius_one_speed_upper": "-0.999999",
            "full_flight_radius_upper": 2,
        },
        "not_computed": [
            "old trajectory or normal coefficient",
            "numerical canonical-chart constant C_gr or selected fixed Delta",
            "return to the shrinking normal extractor",
            "return to the original unscaled unit ball",
            "large-valley incidence or radiation",
            "cancellation of the new radial endpoint source",
        ],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
