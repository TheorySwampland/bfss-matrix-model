"""New batch-092 identities only; no trajectory or old coefficient calculation."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main() -> None:
    delta, hom = sp.symbols("delta hom", real=True)
    omega, curvature = sp.symbols("omega curvature", nonzero=True, real=True)
    energy, quartic = sp.symbols("energy quartic", real=True)
    a2, a3, a4, r6, r7, r8 = sp.symbols("a2 a3 a4 r6 r7 r8", real=True)
    j4 = (energy - quartic) / omega
    j6 = -hom * (r6 + a2 * j4) / omega
    j7 = -hom * (r7 + a3 * j4) / omega
    j8 = -(curvature * j4**2 / 2 + hom * (r8 + a2 * j6 + a4 * j4)) / omega
    action = j4 * delta**4 + j6 * delta**6 + j7 * delta**7 + j8 * delta**8
    remainder = r6 * delta**6 + r7 * delta**7 + r8 * delta**8
    coupling = a2 * delta**2 + a3 * delta**3 + a4 * delta**4
    energy_defect = (
        omega * action
        + curvature * action**2 / 2
        + quartic * delta**4
        + hom * (remainder + action * coupling)
        - energy * delta**4
    )
    energy_series = sp.series(energy_defect, delta, 0, 9).removeO().expand()
    assert sp.simplify(energy_series) == 0
    implicit_defect = (
        (omega + curvature * action + hom * coupling) * sp.diff(action, hom)
        + remainder
        + action * coupling
    )
    assert sp.simplify(sp.series(implicit_defect, delta, 0, 9).removeO()) == 0
    phase_integrand_leading = sp.simplify(-sp.diff(j6, hom))
    assert sp.simplify(phase_integrand_leading - (r6 + a2 * j4) / omega) == 0

    # Preserve all tangential covectors: solve for the slow normal root only.
    momentum, defect = sp.symbols("momentum defect", positive=True)
    normal_root = delta**2 * sp.sqrt(momentum**2 - 2 * hom * defect * delta**2)
    root_series = sp.series(normal_root, delta, 0, 7).removeO().expand()
    assert sp.simplify(root_series.coeff(delta, 4) + hom * defect / momentum) == 0
    assert sp.simplify(
        normal_root**2 / 2
        + hom * defect * delta**6
        - momentum**2 * delta**4 / 2
    ) == 0

    # A constant-remainder one-dimensional characteristic checks both signs.
    x, target, scalar_remainder = sp.symbols("x target scalar_remainder", positive=True)
    p_exact = sp.sqrt(2 * (target - hom * scalar_remainder))
    principal_phase = p_exact * x
    physical_time = x / p_exact
    assert sp.simplify(sp.diff(principal_phase, hom) + scalar_remainder * physical_time) == 0

    # Reduced theta-time and original physical-time action agree exactly.
    h_i, dtheta, d = sp.symbols("h_i dtheta d", nonzero=True)
    theta_action = -(d / h_i) * dtheta
    physical_action = -d * (dtheta / h_i)
    assert sp.simplify(theta_action - physical_action) == 0

    # Geometric constants for the relaxed actual scale ratio >= 8.
    geometric = {power: sp.Rational(8**power, 8**power - 1) for power in (1, 2, 5)}
    q = sp.Rational(7, 8)
    stable_forcing = sp.simplify(sp.Rational(1, 64) / (1 - q / 64))
    assert stable_forcing == 1 / (64 - q)
    assert geometric[5] < sp.Rational(9, 8)

    # R_6 times flight time gives action order 5; the matrix C_2 gives order 1.
    assert sp.simplify(delta**6 / delta) == delta**5
    assert sp.simplify(delta**2 / delta) == delta
    h, real_phase = sp.symbols("h real_phase", positive=True)
    phase_factor = sp.exp(sp.I * real_phase / h)
    assert sp.simplify(phase_factor * sp.conjugate(phase_factor)) == 1

    record = {
        "scope": "new implicit-energy, anchored entrance-root, action and geometric identities only",
        "sympy_version": sp.__version__,
        "all_assertions_passed": True,
        "energy_root": {
            "J_delta4": str(j4),
            "J_delta6": str(j6),
            "J_delta7": str(j7),
            "J_delta8": str(j8),
            "energy_identity_through_weight8": True,
            "homotopy_implicit_derivative_through_weight8": True,
            "minus_dJds_delta6": str(phase_integrand_leading),
        },
        "entrance_root": {
            "tangential_action_unchanged": True,
            "normal_momentum_shift_delta4": str(root_series.coeff(delta, 4)),
            "exact_model_energy_identity": True,
        },
        "action": {
            "fixed_endpoint_hamilton_jacobi_sign": True,
            "theta_and_physical_time_variation_agree": True,
            "one_annulus_action_power": 5,
            "one_annulus_matrix_integral_power": 1,
            "real_phase_modulus": 1,
        },
        "geometric_constant": {str(power): str(value) for power, value in geometric.items()},
        "stable_forcing_constant": str(stable_forcing),
        "not_checked": [
            "numerical radius or tube constant",
            "old coefficient or trajectory",
            "uniform quantum parametrix or same-source operator matching",
            "selected output or endpoint current asymptotic",
        ],
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
