"""Exact finite-matrix identities for the batch 093 strain calculation."""

import json
from pathlib import Path

import sympy as sp


def main():
    u = sp.symbols("u", positive=True)
    e = sp.Matrix([0, 0, 1])
    x = sp.Matrix([1, 0, 0])
    y = sp.Matrix([0, 1, 0])
    eye = sp.eye(3)
    project = e * e.T
    tangent_x = e * x.T + x * e.T
    tangent_y = e * y.T + y * e.T
    skew_x = e * x.T - x * e.T
    skew_xy = x * y.T - y * x.T
    strain = eye - 3 * project
    comm = lambda a, b: a * b - b * a
    zero = lambda m: all(sp.simplify(c) == 0 for c in m)
    sinh = (u - 1 / u) / 2
    cosh_minus_one = (u + 1 / u) / 2 - 1
    # K = exp(-A) d(exp(A)); the scalar radial factor cancels here.
    direct_k = (eye + (u - 1) * project) * (1 / u - 1) * tangent_x
    checks = {
        "exact_tangent_maurer_cartan": zero(
            direct_k + sinh * tangent_x + cosh_minus_one * skew_x
        ),
        "tangent_curvature_commutator": zero(
            comm(tangent_x, tangent_y) - skew_xy
        ),
        "radial_curvature_commutator": zero(
            comm(strain, tangent_x) + 3 * skew_x
        ),
        "strain_direction_commutator": zero(
            comm(strain, -3 * tangent_x) - 9 * skew_x
        ),
    }
    b1, b2 = sp.symbols("b1 b2", real=True)
    polynomial = b1**3 * b2**2 + 2 * b1 * b2 + b2**4
    generator_1 = lambda f: -sp.I * (b1 * sp.diff(f, b1) + f / 2)
    generator_2 = lambda f: -sp.I * (
        b2 * sp.diff(f, b1) + b1 * sp.diff(f, b2)
    )
    generator_bracket = lambda f: -sp.I * (
        b2 * sp.diff(f, b1) - b1 * sp.diff(f, b2)
    )
    checks["differential_lie_sign"] = sp.expand(
        generator_1(generator_2(polynomial))
        - generator_2(generator_1(polynomial))
        - sp.I * generator_bracket(polynomial)
    ) == 0
    a = sp.symbols("a", real=True)
    checks["connection_leading_coefficient"] = sp.limit(
        (sp.cosh(3 * a) - 1) / a**2, a, 0
    ) == sp.Rational(9, 2)
    checks["radial_curvature_leading_coefficient"] = sp.limit(
        -9 * sp.sinh(3 * a) / a, a, 0
    ) == -27
    assert all(checks.values()), checks
    result = {
        "status": "PASS",
        "sympy_version": sp.__version__,
        "checks": checks,
        "scope": "Finite algebra and sign checks; not a full BFSS spectral proof.",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
