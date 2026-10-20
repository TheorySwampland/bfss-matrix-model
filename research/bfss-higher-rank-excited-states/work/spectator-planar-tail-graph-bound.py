"""Exact arithmetic for the new quantified planar-tail graph.

Batch 069, 2026-10-20.  The polynomial coefficient certificate is
spectator-planar-tail-polynomial-bound.py.  This file checks the separate
Lyapunov--Perron, phase-bootstrap, and signed-residual arithmetic.
"""

from fractions import Fraction as F
import sys


def check_family_phase():
    """New continuation-only radial criterion; accepted graph bounds are inputs."""
    d0, ur0, ua0 = F("0.005"), F("0.0001"), F("0.0054")
    width = F("0.001")
    d, ur, ua, u_norm = F("0.0051"), F("0.0014"), F("0.0055"), F("0.0057")
    d_speed, ur_speed_lo, ur_speed_hi, ua_speed = (
        F("0.016"), F("1.20"), F("1.23"), F("0.011")
    )
    gr_bound, dgr_bound = F("0.000405"), F("0.066")

    assert ur**2 + ua**2 < u_norm**2
    assert F(5, 2) * d + u_norm / 2 < d_speed
    assert F("1.207") - F(7, 5) * ur - F(3, 5) * d > ur_speed_lo
    assert F("1.209") + F(7, 5) * ur + F(3, 5) * d < ur_speed_hi
    assert (10 * ua + 4 * d) / 7 < ua_speed
    assert d0 + width * d_speed < d
    assert ur0 + width * ur_speed_hi < ur
    assert ua0 + width * ua_speed < ua
    assert d < F("0.016")
    assert width * ur_speed_lo - ur0 - gr_bound == F("0.000695")
    assert ur_speed_lo - dgr_bound * d_speed > F("1.198")
    print("Family radial phase: |ell| <= 0.001; F' > 1.198.")
    print("Both radial endpoint sign margins are > 0.000695.")
    print("All new family-phase comparisons passed exactly.")


def main():
    mu_lo, mu_hi = F("0.456885"), F("0.457115")
    r_lo, r_hi = F("1.207"), F("1.209")
    assert r_lo**2 < 2 / (3 * mu_hi)
    assert r_hi**2 > 2 / (3 * mu_lo)

    # Euclidean sums of the stable and unstable Green bounds.
    k2, k3 = F("0.91"), F("0.65")
    assert F(13, 16) < k2**2
    assert F(41, 100) < k3**2
    assert F(68, 3) < F("4.8") ** 2

    cases = (
        dict(
            name="outer",
            radius=F("0.04"),
            graph_domain=F("0.0245"),
            initial_d=F("0.024"),
            phase_width=F("0.002"),
            bootstrap_d=F("0.0242"),
            bootstrap_ur=F("0.0026"),
            bootstrap_ua=F("0.0031"),
            bootstrap_u=F("0.0041"),
            d_speed=F("0.063"),
            ur_speed_lo=F("1.18"),
            ua_speed=F("0.0183"),
            ua_change=F("0.00004"),
            gr_bound=F("0.00164"),
            ga_bound=F("0.00156"),
            dgr_bound=F("0.379"),
            phase_derivative_lo=F("1.15"),
            residual_margin=F("0.0004"),
        ),
        dict(
            name="inner",
            radius=F("0.02"),
            graph_domain=F("0.016"),
            initial_d=F("0.015"),
            phase_width=F("0.001"),
            bootstrap_d=F("0.0151"),
            bootstrap_ur=F("0.0014"),
            bootstrap_ua=F("0.0031"),
            bootstrap_u=F("0.0035"),
            d_speed=F("0.04"),
            ur_speed_lo=F("1.19"),
            ua_speed=F("0.014"),
            ua_change=F("0.000014"),
            gr_bound=F("0.000405"),
            ga_bound=F("0.000385"),
            dgr_bound=F("0.066"),
            phase_derivative_lo=F("1.187"),
            residual_margin=F("0.0016"),
        ),
    )
    ur_initial, ua_initial = F("0.0001"), F("0.003")
    ua_sign_min, ur_speed_hi = F("0.002"), F("1.23")

    for case in cases:
        r = case["radius"]
        nonlinear = k2 * 10 * r**2 + k3 * 17 * r**3
        contraction = 2 * k2 * 10 * r + 3 * k3 * 17 * r**2
        assert case["graph_domain"] + nonlinear < r
        assert contraction < 1
        gr = r**2 + F(3, 5) * r**3
        ga = F(19, 20) * r**2 + F(3, 5) * r**3
        dgr = (2 * r + F(9, 5) * r**2) / (1 - contraction)
        assert gr < case["gr_bound"]
        assert ga < case["ga_bound"]
        assert dgr < case["dgr_bound"]

        d, ur, ua = (
            case["bootstrap_d"],
            case["bootstrap_ur"],
            case["bootstrap_ua"],
        )
        assert ur**2 + ua**2 < case["bootstrap_u"] ** 2
        assert F(5, 2) * d + F(1, 2) * case["bootstrap_u"] < case["d_speed"]
        assert r_lo - F(7, 5) * ur - F(3, 5) * d > case["ur_speed_lo"]
        assert r_hi + F(7, 5) * ur + F(3, 5) * d < ur_speed_hi
        assert (10 * ua + 4 * d) / 7 < case["ua_speed"]

        width = case["phase_width"]
        assert case["initial_d"] + width * case["d_speed"] < d
        assert ur_initial + width * ur_speed_hi < ur
        assert ua_initial + width * case["ua_speed"] < ua
        assert width * case["ua_speed"] <= case["ua_change"]
        assert d < case["graph_domain"]
        assert width * case["ur_speed_lo"] - ur_initial > case["gr_bound"]
        assert (
            case["ur_speed_lo"] - case["dgr_bound"] * case["d_speed"]
            > case["phase_derivative_lo"]
        )
        assert (
            ua_sign_min - case["ua_change"] - case["ga_bound"]
            >= case["residual_margin"]
        )
        print(
            f'{case["name"]}: contraction={float(contraction):.8f}, '
            f'|gr|<{float(case["gr_bound"]):.6f}, '
            f'|ga|<{float(case["ga_bound"]):.6f}, '
            f'|D|>{float(case["residual_margin"]):.6f}'
        )
    print("All new graph, phase, and sign comparisons passed exactly.")


if __name__ == "__main__":
    if sys.argv[1:] == ["family"]:
        check_family_phase()
    elif not sys.argv[1:]:
        main()
    else:
        raise SystemExit("Usage: spectator-planar-tail-graph-bound.py [family]")
