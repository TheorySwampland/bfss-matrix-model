"""New ordinary W/G static-graph Born-Huang scalar, batch 100.

Run: uv run --with numpy --with sympy python <script>
Only old color/gamma/one-fermion definitions are loaded; no prior coefficient
function runs. Small unnormalized creation-state dictionaries suffice.
"""

from collections import Counter, defaultdict
import itertools
import json
from math import factorial
from pathlib import Path
import time

import numpy as np
import sympy as sp


definition_path = Path(__file__).with_name("binary-neutral-quartic-contraction.py")
definition_text = definition_path.read_text().split("@lru_cache(None)\ndef pair_source", 1)[0]
definition = {"__name__": "static_born_huang_definition"}
exec(compile(definition_text, str(definition_path) + ":definition", "exec"), definition)
gauge_column = definition["gauge_column"]
yukawa_column = definition["yukawa_column"]
exact_gaussian = definition["exact_gaussian"]
vacuum = {((), 0): 1}


def clean(source):
    return {key: exact_gaussian(value) for key, value in source.items() if value}


def boson_step(boson, mode):
    count = boson.count(mode)
    if count:
        changed = list(boson)
        changed.remove(mode)
        yield tuple(changed), count
    yield tuple(sorted(boson + (mode,))), 1


def fermion_step(mask, mode, annihilation, creation):
    sign = -1 if (mask & ((1 << mode) - 1)).bit_count() % 2 else 1
    coefficient = annihilation if (mask >> mode) & 1 else creation
    return mask ^ (1 << mode), sign * coefficient


majorana = []
for spin in range(16):
    chirality = 1 if spin < 8 else -1
    for color in range(4):
        mode = 2 * spin + color // 2
        if color % 2:
            coefficient = 1j * chirality * definition["j_sign"]
            majorana.append((mode, -coefficient, coefficient))
        else:
            majorana.append((mode, 1, 1))


def linear_action(terms, source):
    out = defaultdict(complex)
    for (boson, mask), value in source.items():
        for boson_mode, column, multiplier in terms:
            fermion, coefficient = fermion_step(mask, *column)
            for next_boson, boson_coefficient in boson_step(boson, boson_mode):
                out[(next_boson, fermion)] += value * multiplier * coefficient * boson_coefficient
    return clean(out)


w_terms = [[(mu, yukawa_column(mu, p), 1) for mu in range(32)] for p in range(64)]
y_columns = [linear_action(terms, vacuum) for terms in w_terms]


def matrix_entries(matrix):
    entries = []
    for row, column, value in ((r, c, matrix[r, c]) for r in range(matrix.rows) for c in range(matrix.cols)):
        if value:
            value = complex(sp.simplify(value))
            entries.append((row, column, exact_gaussian(value)))
    return entries


def inner(left, right):
    total = 0j
    for (boson, mask), value in left.items():
        if (boson, mask) in right:
            weight = 1
            for count in Counter(boson).values():
                weight *= factorial(count)
            total += value.conjugate() * right[(boson, mask)] * weight
    return exact_gaussian(total)


records = []
started = time.monotonic()
for color_index, color_label, multiplicities, rho_squared in (
    (0, "child", (3, 24), sp.Rational(1, 2)),
    (3, "center", (1, 8), sp.Rational(3, 2)),
):
    rho = sp.sqrt(rho_squared)
    color = definition["neutral"][color_index]
    d_color = definition["ad"](color, definition["fast"], definition["fast"]) / rho
    r_color = sp.simplify(definition["j_color"] * d_color)
    r_entries = matrix_entries(r_color)
    for spatial, spatial_label, multiplicity in ((8, "longitudinal", multiplicities[0]), (0, "transverse", multiplicities[1])):
        gamma = sp.Matrix(definition["gamma"][spatial].tolist())
        nfast = sp.kronecker_product(gamma, d_color)
        n_entries = matrix_entries(nfast)
        nneutral = sp.kronecker_product(
            gamma, definition["ad"](color, definition["neutral"], definition["neutral"]) / rho
        )
        force_by_column = [[] for _ in range(64)]
        for row, column, value in matrix_entries(nneutral):
            assert row % 4 != 3 and column % 4 != 3
            force_by_column[column].append((row, value))

        def hprime_four(source):
            out = defaultdict(complex)
            for (boson, mask), value in source.items():
                for a, b, coefficient in n_entries:
                    intermediate, first = fermion_step(mask, *majorana[b])
                    final, second = fermion_step(intermediate, *majorana[a])
                    out[(boson, final)] += value * coefficient * first * second
                if spatial == 8:
                    for direction in range(8):
                        for a, b, coefficient in r_entries:
                            for intermediate, first in boson_step(boson, 4 * direction + b):
                                for final, second in boson_step(intermediate, 4 * direction + a):
                                    out[(final, mask)] += 2 * value * coefficient * first * second
            return clean(out)

        d_eight = {key: -value for key, value in hprime_four(vacuum).items()}
        assert all(len(boson) + mask.bit_count() == 2 for boson, mask in d_eight)
        d_norm = rho_squared * sp.Rational(int(inner(d_eight, d_eight).real), 64)
        sums = {"u_norm": 0, "wprime_pairing": 0, "w_u_pairing": 0}
        maximum_u_support = 0
        for p in range(64):
            if spatial < 8:
                chirality = 1 if p // 4 < 8 else -1
                wp_terms = [
                    (4 * spatial + b, gauge_column(a, p), -chirality * coefficient)
                    for a, b, coefficient in r_entries
                ]
            else:
                wp_terms = []
            wp_vacuum = linear_action(wp_terms, vacuum)
            wp_d = linear_action(wp_terms, d_eight)
            w_d = linear_action(w_terms[p], d_eight)
            h_y = hprime_four(y_columns[p])
            force_y = defaultdict(complex)
            for row, coefficient in force_by_column[p]:
                for key, value in y_columns[row].items():
                    force_y[key] += coefficient * value
            u_thirty_two = defaultdict(complex)
            for source, numerator in ((h_y, 4), (w_d, -4), (wp_vacuum, -32)):
                for key, value in source.items():
                    boson, mask = key
                    energy = len(boson) + mask.bit_count()
                    assert energy in (2, 4)
                    assert numerator % energy == 0
                    u_thirty_two[key] += (numerator // energy) * value
            for key, value in force_y.items():
                u_thirty_two[key] -= 8 * value
            u_thirty_two = clean(u_thirty_two)
            maximum_u_support = max(maximum_u_support, len(u_thirty_two))
            factor = 3 if p % 4 == 3 else 1
            sums["u_norm"] += factor * int(inner(u_thirty_two, u_thirty_two).real)
            sums["wprime_pairing"] += factor * int(inner(wp_d, y_columns[p]).real)
            sums["w_u_pairing"] += factor * int(inner(w_d, u_thirty_two).real)

        rows = {
            "half_u_norm": rho_squared * sp.Rational(sums["u_norm"], 32768),
            "half_d_Hprime_RZ": 6 * rho_squared * sp.trace(r_color ** 2) if spatial == 8 else sp.Integer(0),
            "minus_half_d_Gprime": sp.Integer(0),
            "minus_half_d_G_d": -12 * d_norm,
            "quarter_d_Wprime_Y": rho_squared * sp.Rational(sums["wprime_pairing"], 512),
            "minus_half_d_W_u": -rho_squared * sp.Rational(sums["w_u_pairing"], 8192),
            "E2_term": -36 * d_norm,
            "Gram_term": -24 * d_norm,
        }
        value = sp.simplify(sum(rows.values()))
        records.append({
            "color": color_label,
            "spatial": spatial_label,
            "multiplicity": multiplicity,
            "direction_factor_squared": str(rho_squared),
            "derivative_norm": str(d_norm),
            "new_integer_contractions": sums,
            "maximum_u_source_terms": maximum_u_support,
            "term": {key: str(term) for key, term in rows.items()},
            "coefficient": str(value),
            "multiplicity_weighted_coefficient": str(value * multiplicity),
        })

total = sum(sp.Rational(record["coefficient"]) * record["multiplicity"] for record in records)
output = {
    "batch": 100,
    "source": "Ordinary static-column Born-Huang W/G graph only, all 36 slow directions",
    "record": records,
    "complete_ordinary_WG_Born_Huang_scalar": str(total),
    "elapsed_seconds": round(time.monotonic() - started, 3),
    "old_coefficient_calculation_executed": False,
    "full_Fock_matrix_constructed": False,
    "excluded": [
        "accepted U Born-Huang cross", "direct Gbb metric correction",
        "mixed gauge-momentum source", "quadratic kinetic complementary return",
        "direct higher geometric/density jet", "Weyl lower terms", "canonical force-frame scalar"
    ],
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
