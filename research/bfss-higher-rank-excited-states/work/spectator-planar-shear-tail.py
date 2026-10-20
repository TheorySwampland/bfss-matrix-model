"""Batch 068: polynomial jet of the actual planar-c axial matching graph.

This evaluates a local Taylor polynomial, not a certified escape test.
The physical state keys are A, P, z, b, r, h and their velocities
dA, dP, dz, db, dr, dh. The profile convention is documented in the
companion spectator-planar-shear-matching.md note.
"""

from math import sqrt


def oscillator_integral(m, frequency_squared, position, velocity):
    """Integral of exp(-(m-3)s) times the squared linear oscillator."""
    w = velocity + 1.5 * position
    denominator = m * m + 4 * frequency_squared
    return (
        (m * m + 2 * frequency_squared) * position * position
        + 2 * m * position * w
        + 2 * w * w
    ) / (m * denominator)


def tail_polynomial(remaining_time, state, mu, kappa):
    """Return radial phase and axial matching residuals through their jets.

    First solve radial_phase_residual = 0 in remaining_time locally.
    Then axial_residual is the cubic matching approximation. Its error is
    O(stable_size**4), provided the state is in the local planar chart.
    """
    u = remaining_time
    if u <= 0:
        raise ValueError("remaining_time must be positive")
    r_star = sqrt(2 / (3 * mu))

    scaled = {}
    for name in ("A", "P", "z", "b", "r", "h"):
        scaled[name] = u * state[name]
        scaled["d" + name] = u * u * state["d" + name] - scaled[name]

    radial_displacement = scaled["r"] - r_star
    radial_unstable = (scaled["dr"] + 4 * radial_displacement) / 5
    R = (radial_displacement - scaled["dr"]) / 5
    axial_unstable = (scaled["dA"] + 5 * scaled["A"]) / 7
    A = (2 * scaled["A"] - scaled["dA"]) / 7

    p = scaled["P"]
    dp = scaled["dP"]
    p1 = 2 * p + dp
    p2 = -p - dp
    h, dh = scaled["h"], scaled["dh"]
    z, dz = scaled["z"], scaled["dz"]
    b, db = scaled["b"], scaled["db"]

    def ih(m):
        return oscillator_integral(m, 3 / 20, h, dh)

    def iz(m):
        return oscillator_integral(m, 29 / 140, z, dz)

    def ib(m):
        return oscillator_integral(m, 11 / 20, b, db)

    radial_quadratic = (
        -mu * r_star * R * R / 5
        + 18 * mu * mu * r_star * A * A / 55
        + 3 * mu * r_star * ih(4) / 25
        + 16 * mu * r_star * iz(4) / 175
        - 12 * mu * mu * r_star * ib(4) / 25
    )
    axial_quadratic = -36 * mu * r_star * R * A / 77

    k_r = -1014 * mu / 539
    k_a = -kappa / 7 + 864 * mu * mu / 385
    k_p = -kappa / 7
    k_h = 1062 * mu / 1925
    k_z = 384 * mu / 13475
    k_b = -4 / 21 - 288 * mu * mu / 1925
    l_h = 72 * mu / 175
    l_z = 384 * mu / 1225
    l_b = -288 * mu * mu / 175

    planar_integral = p1 * p1 / 9 + p1 * p2 / 5 + p2 * p2 / 11
    axial_cubic_bracket = (
        k_r * R * R / 15
        + k_a * A * A / 17
        + k_p * planar_integral
        + k_h * ih(10)
        + k_z * iz(10)
        + k_b * ib(10)
        + l_h * (ih(4) - ih(10)) / 6
        + l_z * (iz(4) - iz(10)) / 6
        + l_b * (ib(4) - ib(10)) / 6
    )
    signed_cubic_forcing = (
        24 * sqrt(3) * mu * (p1 * ih(6) + p2 * ih(7)) / 35
    )
    axial_cubic = -A * axial_cubic_bracket + signed_cubic_forcing
    stable_size = sqrt(
        R * R
        + A * A
        + p * p
        + dp * dp
        + h * h
        + dh * dh
        + z * z
        + dz * dz
        + b * b
        + db * db
    )
    return {
        "remaining_time": u,
        "radial_unstable": radial_unstable,
        "radial_stable": R,
        "radial_quadratic": radial_quadratic,
        "radial_phase_residual": radial_unstable - radial_quadratic,
        "axial_unstable": axial_unstable,
        "axial_stable": A,
        "axial_quadratic": axial_quadratic,
        "axial_cubic": axial_cubic,
        "signed_cubic_forcing": signed_cubic_forcing,
        "axial_residual": axial_unstable - axial_quadratic - axial_cubic,
        "stable_size": stable_size,
        "p1": p1,
        "p2": p2,
    }
