"""Exact coefficient bounds for the planar twelve-dimensional tail.

Batch 069, 2026-10-20.  This is a new bound, not a rerun of an older
certificate.  Source: spectator-planar-shear-matching.md, potential (2).
Run with:

    uv run python spectator-planar-tail-polynomial-bound.py

The state norm is the Euclidean direct sum on
    (Ur, rho, Ua, sigma, p1, p2,
     h, (h' + 3*h/2)/nu_h,
     z, (z' + 3*z/2)/nu_z,
     b, (b' + 3*b/2)/nu_b).

Put R=Ur+rho, a=Ua+sigma, p=p1+p2 and
    x=(R/sqrt(2), a/sqrt(2), p/sqrt(2), h, z, b).
The linear map from the state to x has operator norm one.

The six forcing rows are
    fr/5, fa/7, fp, fh/nu_h, fz/nu_z, fb/nu_b.
The first three occur twice in the twelve-dimensional vector field.

For each row, q2 is the square of an upper bound on its symmetric
quadratic matrix operator norm.  The values in t2 are the squared
Frobenius norms of its symmetric cubic coefficient tensor.  Thus both
tables bound the associated multilinear maps, including off-diagonal
arguments.  They imply the polynomial and derivative bounds directly.

For a monomial c*x**alpha of degree three, its contribution to t2 is
    c**2 / multinomial(3, alpha).
All squared coefficients and all calculations below are rational.
"""

from fractions import Fraction as F
from math import isqrt


MU_LO = F(91377, 200000)
MU_HI = F(91423, 200000)
KAPPA_LO = F(1816299, 2500000)
KAPPA_HI = F(1816701, 2500000)


def quadratic_square(mu):
    """Squares of row symmetric-matrix operator bounds.

    For r, the largest diagonal coefficient is 18*mu*r_star/5,
    since mu <= 1/2.  For h, the p-coordinate diagonal coefficient
    has modulus 24*mu**2*r_star.  It dominates the remaining 2x2
    block by Gershgorin: sqrt(30)<6 and 120*mu >= 48.
    The other four matrices each have just one off-diagonal pair.
    Use (mu*r_star)**2 = 2*mu/3.
    """
    return {
        "r": F(216, 25) * mu,
        "a": F(864, 49) * mu,
        "p": F(144, 5) * mu,
        "h": 384 * mu**3,
        "z": F(21504, 7105) * mu,
        "b": F(192, 55) * mu,
    }


def cubic_square(mu, kappa):
    """Squared Frobenius norms after the normalized configuration map."""
    return {
        "r": F(1345846, 459375) * mu**2 + F(22416, 625) * mu**4,
        "a": (
            F(22968, 1225) * mu**2
            + F(32, 147) * kappa**2
            + F(32, 1323)
        ),
        "p": F(34, 3) * kappa**2 + F(4992, 25) * mu**2,
        "h": F(20, 3)
        * (F(1104079, 91875) * mu**2 + F(282432, 625) * mu**4),
        "z": F(90112, 25375) * mu**2 + F(5376, 3625) * mu**4,
        "b": (
            F(20, 11) * (kappa - F(4, 7)) ** 2
            + F(20, 33) * kappa**2
            + F(15952, 4125) * mu**2
            + F(320, 297)
        ),
    }


def rational_sqrt_upper(value, digits=6):
    """Return a strict decimal rational upper bound, using integer arithmetic."""
    scale = 10**digits
    below = isqrt((value.numerator * scale**2) // value.denominator)
    return F(below + 1, scale)


def main():
    # These rational comparisons justify all branch and monotonicity choices.
    assert F(2, 5) < MU_LO <= MU_HI < F(1, 2)
    assert F(4, 7) < KAPPA_LO <= KAPPA_HI
    q2 = quadratic_square(MU_HI)
    t2 = cubic_square(MU_HI, KAPPA_HI)
    weight = {"r": 2, "a": 2, "p": 2, "h": 1, "z": 1, "b": 1}
    global_q2 = sum(weight[row] * q2[row] for row in weight)
    global_t2 = sum(weight[row] * t2[row] for row in weight)

    # These strict assertions are exact rational comparisons.
    assert global_q2 < F(9488, 1000) ** 2 < 10**2
    assert global_t2 < F(16101, 1000) ** 2 < 17**2
    assert q2["r"] < 2**2
    assert t2["r"] < F(3, 2) ** 2
    assert q2["a"] < F(57, 20) ** 2
    assert t2["a"] < F(21, 10) ** 2

    print("Strict rational upper bounds on row multilinear norms:")
    print("row   quadratic   cubic")
    for row in weight:
        q_upper = rational_sqrt_upper(q2[row])
        t_upper = rational_sqrt_upper(t2[row])
        print(f"{row:3s}   {float(q_upper):9.6f}   {float(t_upper):9.6f}")
    print("Global coefficient bounds: C2 = 10, C3 = 17.")
    print("For ||X|| <= radius:")
    print("  ||N(X)|| <= 10*radius^2 + 17*radius^3")
    print("  ||DN(X)|| <= 20*radius + 51*radius^2")
    print("Radial row: C2r = 2, C3r = 3/2.")
    print("Axial row: C2a = 57/20, C3a = 21/10.")
    print("All parameter endpoint comparisons passed in rational arithmetic.")


if __name__ == "__main__":
    main()
