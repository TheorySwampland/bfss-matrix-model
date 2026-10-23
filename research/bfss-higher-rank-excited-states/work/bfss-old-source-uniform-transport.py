"""Batch-093 algebra and scale ledger; no old coefficient or trajectory run."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main() -> None:
    theta, action, x, momentum = sp.symbols("theta action x momentum", real=True)
    delta, nu, h = sp.symbols("delta nu h", positive=True)
    epsilon = delta * nu
    q = sp.Function("q")(theta, action, x, momentum)
    b = sp.Function("b")(theta, action, x, momentum)

    def bracket(left: sp.Expr, right: sp.Expr) -> sp.Expr:
        return (
            sp.diff(left, theta) * sp.diff(right, action)
            - sp.diff(left, action) * sp.diff(right, theta)
            + delta
            * (
                sp.diff(left, x) * sp.diff(right, momentum)
                - sp.diff(left, momentum) * sp.diff(right, x)
            )
        )

    first_scalar_weyl = sp.expand(bracket(q, b) * q + bracket(q * b, q))
    assert sp.simplify(first_scalar_weyl) == 0
    # i/epsilon [Op(k),Op(chi)] has the Hamilton field {chi,k}.
    chi, k = sp.Function("chi")(x, momentum), sp.Function("k")(x, momentum)
    assert sp.simplify(-bracket(k, chi) - bracket(chi, k)) == 0

    root = sp.symbols("root", real=True)
    aa, bb, cc, dd, uu, vv, ww = sp.symbols("aa bb cc dd uu vv ww", real=True)
    residual = sp.Matrix(
        [
            [aa + momentum * uu, bb + sp.I * cc + momentum**2 * vv],
            [bb - sp.I * cc + momentum**2 * vv, dd + momentum * ww],
        ]
    )
    q0 = 2 + momentum**2
    b0 = momentum - root
    kn = -residual.subs(momentum, root) / q0.subs(momentum, root) ** 2
    numerator = residual + q0**2 * kn
    assert numerator.subs(momentum, root) == sp.zeros(2)
    qn = numerator / (2 * q0 * b0)
    reconstructed = 2 * q0 * b0 * qn - q0**2 * kn
    assert (reconstructed - residual).applyfunc(sp.simplify) == sp.zeros(2)
    assert (kn - kn.conjugate().T).applyfunc(sp.simplify) == sp.zeros(2)
    assert (qn - qn.conjugate().T).applyfunc(sp.simplify) == sp.zeros(2)
    root_limit = qn.applyfunc(lambda entry: sp.limit(entry, momentum, root))
    derivative_limit = sp.diff(numerator, momentum).subs(momentum, root) / (
        2 * q0.subs(momentum, root)
    )
    assert (root_limit - derivative_limit).applyfunc(sp.simplify) == sp.zeros(2)

    # Every listed quantity is an operator/current scale, not a coefficient value.
    ledger = {
        "scalar_fast_third_moyal": sp.simplify(nu**3 * delta**2 / epsilon),
        "scalar_slow_third_moyal": sp.simplify(epsilon**3 / epsilon),
        "matrix_first_fast_commutator": sp.simplify(epsilon * nu / epsilon),
        "higher_factor_first_fast_commutator": sp.simplify(
            nu**2 * delta * nu / epsilon
        ),
        "principal_fast_barrier_correction": sp.simplify(delta**2 / delta),
        "factor_current": sp.simplify(nu**4 / epsilon),
        "outer_norm_nu6_current": sp.simplify(nu**6 / epsilon),
    }
    expected = {
        "scalar_fast_third_moyal": nu**2 * delta,
        "scalar_slow_third_moyal": nu**2 * delta**2,
        "matrix_first_fast_commutator": nu,
        "higher_factor_first_fast_commutator": nu**2,
        "principal_fast_barrier_correction": delta,
        "factor_current": nu**3 / delta,
        "outer_norm_nu6_current": nu**5 / delta,
    }
    for key, value in expected.items():
        assert sp.simplify(ledger[key] - value) == 0

    delta0 = h ** sp.Rational(2, 9)
    nu0 = h / delta0**4
    epsilon0 = h / delta0**3
    powers = {
        "old_comparison": sp.simplify(delta0**5 / h),
        "fast_parameter": sp.simplify(nu0),
        "slow_parameter": sp.simplify(epsilon0),
        "factor_current_sum": sp.simplify(h**3 / delta0**13),
        "chart_current_sum": sp.simplify(h / delta0),
        "outer_norm_nu6_current_sum": sp.simplify(h**5 / delta0**21),
        "rest_mass": sp.simplify(nu0),
        "rest_norm": sp.simplify(sp.sqrt(nu0)),
    }
    expected_powers = {
        "old_comparison": sp.Rational(1, 9),
        "fast_parameter": sp.Rational(1, 9),
        "slow_parameter": sp.Rational(1, 3),
        "factor_current_sum": sp.Rational(1, 9),
        "chart_current_sum": sp.Rational(7, 9),
        "outer_norm_nu6_current_sum": sp.Rational(1, 3),
        "rest_mass": sp.Rational(1, 9),
        "rest_norm": sp.Rational(1, 18),
    }
    for key, power in expected_powers.items():
        assert sp.simplify(powers[key] - h**power) == 0
    assert sp.simplify(delta0 - nu0**2) == 0
    assert sp.simplify(epsilon0 - nu0**3) == 0

    # Rewriting delta >= nu^2 with nu=h/delta^4 gives delta^9 >= h^2.
    assert sp.simplify(delta / (h / delta**4) ** 2) == delta**9 / h**2
    geometric = {power: sp.Rational(8**power, 8**power - 1) for power in (1, 4, 13, 21)}
    for power, value in geometric.items():
        assert sp.simplify(value * (1 - sp.Rational(1, 8**power))) == 1

    # A 2m-step localized mass recursion gives norm nu^m, not mass nu^m.
    m = 6
    remainder_order = 2 * m + 3
    assert remainder_order - 3 == 2 * m
    outer_mass_power = 2 * m
    outer_norm_power = sp.Rational(outer_mass_power, 2)
    assert outer_norm_power == m

    record = {
        "scope": "new finite Weyl-factor algebra and anisotropic current ledger only",
        "sympy_version": sp.__version__,
        "all_assertions_passed": True,
        "factorization": {
            "symmetric_scalar_first_weyl_bracket_zero": True,
            "heisenberg_bracket_order_chi_k": True,
            "hermitian_matrix_residual_recursion": True,
            "divided_difference_root_limit": True,
            "factor_order": 3,
            "normalized_remainder_order": 4,
        },
        "commutator_and_current_scale": {key: str(value) for key, value in ledger.items()},
        "overlap_h_power": {key: str(value) for key, value in expected_powers.items()},
        "geometric_constant": {str(key): str(value) for key, value in geometric.items()},
        "outer_localization": {
            "nested_mass_steps": 2 * m,
            "pseudolocal_remainder_order": remainder_order,
            "outer_mass_nu_power": outer_mass_power,
            "outer_norm_nu_power": int(outer_norm_power),
            "epsilon_at_least_nu_cubed_on_overlap": True,
        },
        "not_checked": [
            "old coefficient or trajectory",
            "numerical symbol constant or terminal radius",
            "global reinjection or endpoint-source cancellation",
            "positive eigenvalue or minimal-domain claim",
        ],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
