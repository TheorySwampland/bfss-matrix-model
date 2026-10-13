# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact trace extraction for the triangle--pair coefficient.

Run with uv run research/bfss-higher-rank-excited-states/work/triangle-pair-transition.py.
This checks the finite bosonic coefficient, not any spectral conclusion.
"""

import json

import sympy as sp


def commutator(left, right):
    return left * right - right * left


def main():
    a, b, z, x, y, w = sp.symbols("a b z X Y Z", positive=True)
    s = a + b
    diagonal = [-a, 0, b]
    transverse = [0, z, 0]
    velocity = sp.symbols("v1 v2 v3", real=True)
    oscillator_factor = 1 / sp.sqrt(8 * a * b * s)
    patterns = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
    first_order = []
    contact = []

    # Spatial index 0 is the bend eta; 1 is an orthogonal polarization f.
    # Retain only the root monomial removing 12 and 23 and creating 13.
    # This avoids any Fock cutoff and directly extracts the trace vertex.
    for pattern in patterns:
        coordinate = [sp.zeros(3) for _ in range(2)]
        momentum = [sp.zeros(3) for _ in range(2)]
        root_data = [
            (1, 0, x, a, -1),
            (2, 1, y, b, -1),
            (0, 2, w, s, 1),
        ]
        for spatial, (row, col, monomial, frequency, sign) in zip(
            pattern, root_data, strict=True
        ):
            coordinate[spatial][row, col] = monomial / sp.sqrt(2 * frequency)
            momentum[spatial][row, col] = (
                sp.I * sign * frequency * coordinate[spatial][row, col]
            )

        bend = sp.diag(*transverse)
        potential = -sp.trace(
            commutator(bend, coordinate[1])
            * commutator(coordinate[0], coordinate[1])
        )
        orbital_gauss = sum(
            (commutator(q, p) for q, p in zip(coordinate, momentum, strict=True)),
            sp.zeros(3),
        )
        slow_gauss = commutator(coordinate[0], sp.diag(*velocity))
        linear = sp.zeros(3)
        orbital = sp.zeros(3)
        slow = sp.zeros(3)
        for row in range(3):
            for col in range(3):
                if row == col:
                    continue
                separation = diagonal[row] - diagonal[col]
                linear[row, col] = (
                    (transverse[row] - transverse[col])
                    * momentum[0][row, col]
                    / separation
                )
                orbital[row, col] = orbital_gauss[row, col] / separation
                slow[row, col] = slow_gauss[row, col] / separation

        first_order.append(
            sp.simplify(
                (potential + sp.trace(linear * orbital))
                / (x * y * w * z * oscillator_factor)
            )
        )
        contact.append(
            sp.factor(
                sp.trace(orbital * slow)
                / (sp.I * x * y * w * oscillator_factor)
            )
        )

    expected_first = [-2, 2 * s / a, 2 * s / b]
    expected_contact = [
        (b - a) * (velocity[0] - velocity[2]) / s**2,
        (b + s) * (velocity[0] - velocity[1]) / a**2,
        -(a + s) * (velocity[1] - velocity[2]) / b**2,
    ]
    for actual, expected in zip(first_order, expected_first, strict=True):
        assert sp.simplify(actual - expected) == 0
    for actual, expected in zip(contact, expected_contact, strict=True):
        assert sp.simplify(actual - expected) == 0

    # Exact finite polarization Gram matrix; eta is basis vector zero.
    k_matrix = sp.zeros(64, 8)
    for i in range(8):
        for j in range(8):
            for k in range(8):
                k_matrix[8 * i + j, k] = (
                    -int(i == j and k == 0)
                    + s / a * int(i == 0 and j == k)
                    + s / b * int(j == 0 and i == k)
                )
    gram = sp.simplify(k_matrix.T * k_matrix)
    d_perpendicular = (s / a) ** 2 + (s / b) ** 2
    expected_gram = sp.diag(d_perpendicular + 8, *([d_perpendicular] * 7))
    assert sp.simplify(gram - expected_gram) == sp.zeros(8)

    print(
        json.dumps(
            {
                "status": "all exact symbolic identities passed",
                "polarization_pattern_eta_0_f_1": patterns,
                "first_coefficient_in_z_F": [str(v) for v in first_order],
                "contact_coefficient_in_i_F": [str(v) for v in contact],
                "gram_eigenvalue_perpendicular": str(d_perpendicular),
                "gram_eigenvalue_parallel_minus_perpendicular": 8,
                "scope": "finite coefficient only; no propagation or spectrum check",
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
