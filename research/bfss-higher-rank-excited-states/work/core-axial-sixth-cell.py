"""Axial shear/cubic fixed-action periodic-cell sixth coefficient.

Run with:
    uv run --with sympy --with mpmath python core-axial-sixth-cell.py

The symbolic assertions are exact. Fourier values are high-precision
numerical evaluations, not interval enclosures or a phase-space normal form.
"""

import json

import mpmath as mp
import sympy as sp


def symbolic_cell():
    r, s, b, q, u, x, y, epsilon = sp.symbols("r s b q U x y epsilon")
    potential = (
        3 * r**4 + r * s**3 / (2 * sp.sqrt(3)) + s**4 / 16
        + r**2 * b**2 - 5 * r * s * b**2 / sp.sqrt(3)
        + 7 * s**2 * b**2 / 12 + b**4 / 4
    )
    correction = [
        -y**2 * q / 12,
        sp.sqrt(3) * x**2 * u / 2 - 5 * y**2 * q / (2 * sp.sqrt(3)),
        5 * x * y / sp.sqrt(3),
    ]
    substitution = {
        r: q + epsilon**2 * correction[0],
        s: epsilon * x + epsilon**2 * correction[1],
        b: epsilon * y * q + epsilon**2 * correction[2],
    }
    local = sp.expand(potential.subs(substitution)).coeff(epsilon, 6)
    local_expected = (
        x**6 * (3 * q * u**3 / 16 + 9 * u**2 / 32)
        + x**4 * y**2 * (-q**2 * u**2 / 2 - 16 * q * u + sp.Rational(175, 36))
        + x**2 * y**4 * (5 * q**3 * u / 16 + sp.Rational(3685, 96) * q**2)
    )
    assert sp.expand(local - local_expected) == 0
    source = [
        sp.expand(sp.diff(potential, variable).subs(substitution)).coeff(epsilon, 3)
        for variable in [r, s, b]
    ]
    source_expected = [
        x**3 / (2 * sp.sqrt(3)) + 5 * sp.sqrt(3) * x * y**2 * q**2,
        x**3 * (sp.Rational(3, 2) * q * u + sp.Rational(1, 4))
        - 18 * x * y**2 * q**2,
        x**2 * y * (-sp.Rational(31, 2) * q - 5 * q**2 * u)
        + 9 * y**3 * q**3,
    ]
    assert all(sp.expand(left - right) == 0
               for left, right in zip(source, source_expected))
    return {
        "potential": str(potential),
        "second_cell": [str(value) for value in correction],
        "unprojected_third_source": [str(value) for value in source_expected],
        "local_sixth": str(local_expected),
        "assertions_passed": True,
    }


def multiply(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] = result.get(i + j, mp.mpf(0)) + a * b
    return result


def mean_product(left, right):
    return sum((a * right.get(-i, mp.mpf(0)) for i, a in left.items()), mp.mpf(0))


def numerical_cell(size):
    elliptic_k = mp.ellipk(mp.mpf("0.5"))
    elliptic_e = mp.ellipe(mp.mpf("0.5"))
    omega = mp.pi * mp.sqrt(2) / (2 * elliptic_k)
    nome = mp.exp(-mp.pi)
    mu = 2 * elliptic_e / elliptic_k - 1
    cosine = [
        2 * mp.sqrt(2) * mp.pi / elliptic_k
        * nome**(n + mp.mpf("0.5")) / (1 + nome**(2 * n + 1))
        for n in range(size)
    ]
    q = {sign * (2 * n + 1): value / 2
         for n, value in enumerate(cosine) for sign in [-1, 1]}
    u = {i: value / (i * omega)**2 for i, value in q.items()}
    q2 = multiply(q, q)
    u2 = multiply(u, u)
    qu = multiply(q, u)
    k = qu[0]
    f = dict(qu)
    f[0] = mp.mpf(0)
    g = dict(q2)
    g[0] = mp.mpf(0)

    def poisson_pair(left, right):
        return sum((value * right.get(-i, mp.mpf(0)) / (i * omega)**2
                    for i, value in left.items() if i), mp.mpf(0))

    ff = poisson_pair(f, f)
    fg = poisson_pair(f, g)
    gg = poisson_pair(g, g)
    moment_q2u2 = mean_product(q2, u2)
    moment_qu3 = mean_product(qu, u2)

    def q2_exact(index):
        if index == 0:
            return mu
        if index % 2:
            return mp.mpf(0)
        n = abs(index) // 2
        return 2 * mp.pi**2 / elliptic_k**2 * n * nome**n / (1 - nome**(2 * n))

    qvector = mp.matrix([value / mp.sqrt(2) for value in cosine])
    hvector = mp.matrix([
        (((2 * i + 1) * omega)**2 / 2 - 1 / (3 * mu)) * qvector[i]
        for i in range(size)
    ])
    bordered = mp.matrix(size + 1)
    source = mp.matrix(size + 1, 1)
    for i in range(size):
        ki = 2 * i + 1
        source[i] = hvector[i]
        for j in range(size):
            kj = 2 * j + 1
            bordered[i, j] = (
                ((ki * omega)**2 if i == j else 0)
                - 2 * (q2_exact(ki - kj) + q2_exact(ki + kj))
            )
        bordered[i, size] = qvector[i]
        bordered[size, i] = qvector[i]
    solution = mp.lu_solve(bordered, source)
    green_h = mp.fdot(hvector, solution[:size])
    coefficient = [
        -mu / 288 + 9 * ff / 8 + 3 * moment_qu3 / 16 + 9 * u2[0] / 32,
        mp.mpf(115) / 24 - 103 * k / 8 - 27 * moment_q2u2 / 4 - 27 * fg,
        195 * mu / 4 - 15 * k / (2 * mu) + 162 * gg,
        81 * green_h / 2,
    ]
    values = {
        "mu": mu, "omega": omega, "k": k, "kappa": mp.mpf("0.25") + 3 * k / 2,
        "mean_U2": u2[0], "mean_q2U2": moment_q2u2, "mean_qU3": moment_qu3,
        "green_ff": ff, "green_fg": fg, "green_gg": gg,
        "green_hh": green_h, "cubic_gap_lower_bound": 9 * omega**2 - 2,
        "coefficient_x6": coefficient[0], "coefficient_x4y2": coefficient[1],
        "coefficient_x2y4": coefficient[2], "coefficient_y6": coefficient[3],
        "projected_solve_multiplier": solution[size],
        "projection_residual": mp.fdot(qvector, solution[:size]),
        "q3_U_identity_residual": mean_product(multiply(q2, q), u) - mu / 2,
    }
    return {"cosine_mode_count": size, **{key: mp.nstr(value, 45) for key, value in values.items()}}


mp.mp.dps = 70
result = {
    "sympy_version": sp.__version__, "mpmath_version": mp.__version__,
    "precision_decimal_digits": mp.mp.dps,
    "scope": "Scalar zero-slow-momentum, zero-classical-charge periodic-cell energy; A=1",
    "numerical_status": "High-precision Fourier/Galerkin evaluation; no interval certification",
    "symbolic": symbolic_cell(),
    "fourier": [numerical_cell(size) for size in [12, 20, 28]],
}
print(json.dumps(result, indent=2, sort_keys=True))
