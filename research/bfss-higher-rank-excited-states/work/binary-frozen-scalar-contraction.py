"""Complete new frozen W/G Clifford-scalar contraction, batch 100.

Run: uv run --with numpy --with sympy python <script>
Only the 096 color, gamma and one/two-fast-particle definitions are loaded.
Its pair-source coefficient calculation and invariant solve are not executed.
"""

from collections import defaultdict
import hashlib
import itertools
import json
from pathlib import Path
import time

import sympy as sp


definition_path = Path(__file__).with_name("binary-neutral-quartic-contraction.py")
definition_text = definition_path.read_text().split("@lru_cache(None)\ndef pair_source", 1)[0]
assert "def pair_source" not in definition_text and "def main" not in definition_text
definition = {"__name__": "frozen_scalar_definition"}
exec(compile(definition_text, str(definition_path) + ":definition", "exec"), definition)
gauge = definition["gauge_column"]
yukawa = definition["yukawa_column"]
word = definition["word"]
difference = definition["difference"]
exact_gaussian = definition["exact_gaussian"]


def clean(source):
    return {key: exact_gaussian(value) for key, value in source.items() if value}


def add(target, source):
    for key, value in source.items():
        target[key] += value


def sources(p, q):
    """G and -W^2/2 columns times 16; g_a W column times 4 sqrt(2).

    For p<q the omitted center factor is restored in the scalar norm.
    For p=q include eta_p^2=1/2 and its center factor before summation.
    """
    is_diagonal = p == q
    multiplier = (1.5 if p % 4 == 3 else 0.5) if is_diagonal else 1

    def pair(left_p, right_q, left_q, right_p):
        return word(left_p, right_q) if is_diagonal else difference(left_p, right_q, left_q, right_p)

    gauge_source = defaultdict(complex)
    yukawa_source = defaultdict(complex)
    gauge_yukawa_source = defaultdict(complex)
    for a in range(4):
        terms = pair(gauge(a, p), gauge(a, q), gauge(a, q), gauge(a, p))
        for fermion, value in terms.items():
            gauge_source[((), fermion)] -= 2 * multiplier * value
    for mu in range(32):
        terms = pair(yukawa(mu, p), yukawa(mu, q), yukawa(mu, q), yukawa(mu, p))
        for fermion, value in terms.items():
            yukawa_source[((), fermion)] += multiplier * value
        for nu in range(32):
            terms = pair(yukawa(mu, p), yukawa(nu, q), yukawa(mu, q), yukawa(nu, p))
            boson = tuple(sorted((mu, nu)))
            for fermion, value in terms.items():
                yukawa_source[(boson, fermion)] += multiplier * value
        for a in range(4):
            terms = pair(gauge(a, p), yukawa(mu, q), gauge(a, q), yukawa(mu, p))
            for fermion, value in terms.items():
                gauge_yukawa_source[(a, mu, fermion)] -= multiplier * value
    gauge_source.pop(((), ()), None)
    yukawa_source.pop(((), ()), None)
    return gauge_source, yukawa_source, gauge_yukawa_source


def norm(source, weighted):
    total = 0j
    for key, value in source.items():
        weight = 1
        if weighted:
            boson, fermion = key
            assert (len(boson), len(fermion)) in ((2, 0), (0, 2), (2, 2))
            weight = 1 if (len(boson), len(fermion)) == (2, 2) else 2
            if boson and boson[0] == boson[1]:
                weight *= 2
        total += value.conjugate() * value * weight
    return int(exact_gaussian(total).real)


def cross(left, right):
    total = 0j
    for key, value in left.items():
        if key not in right:
            continue
        boson, fermion = key
        weight = 1 if (len(boson), len(fermion)) == (2, 2) else 2
        if boson and boson[0] == boson[1]:
            weight *= 2
        total += value.conjugate() * right[key] * weight
    return int(exact_gaussian(total).real)


started = time.monotonic()
scalar_sources = [defaultdict(complex) for _ in range(3)]
for p in range(64):
    for target, source in zip(scalar_sources, sources(p, p)):
        add(target, source)
scalar_sources = [clean(source) for source in scalar_sources]
g0, w0, y0 = scalar_sources

# Weighted source norms use four times the positive inverse; the source scales
# are 16 and 4 sqrt(2). Scalar neutral monomials have norm one.
scalar_rows = {
    "four_yukawa": -sp.Rational(norm(w0, True), 1024),
    "outer_gauge_yukawa": -sp.Rational(cross(g0, w0), 512),
    "gauge_square": -sp.Rational(norm(g0, True), 1024),
    "central_gauge_yukawa": sp.Rational(norm(y0, False), 256),
}
pair_numerators = {name: 0 for name in scalar_rows}
max_source_terms = 0
max_component = 0
pair_count = 0
for p, q in itertools.combinations(range(64), 2):
    g, w, y = [clean(source) for source in sources(p, q)]
    for source in (g, w, y):
        max_source_terms = max(max_source_terms, len(source))
        max_component = max(max_component, *(int(max(abs(z.real), abs(z.imag))) for z in source.values())) if source else max_component
    factor = 3 ** ((p % 4 == 3) + (q % 4 == 3))
    pair_numerators["four_yukawa"] += factor * norm(w, True)
    pair_numerators["outer_gauge_yukawa"] += factor * cross(g, w)
    pair_numerators["gauge_square"] += factor * norm(g, True)
    pair_numerators["central_gauge_yukawa"] += factor * norm(y, False)
    pair_count += 1

# Tr((eta_p eta_q)^* eta_p eta_q)/dim = 1/4 for p<q.
pair_rows = {
    "four_yukawa": -sp.Rational(pair_numerators["four_yukawa"], 4096),
    "outer_gauge_yukawa": -sp.Rational(pair_numerators["outer_gauge_yukawa"], 2048),
    "gauge_square": -sp.Rational(pair_numerators["gauge_square"], 4096),
    "central_gauge_yukawa": sp.Rational(pair_numerators["central_gauge_yukawa"], 1024),
}
rows = {name: scalar_rows[name] + pair_rows[name] for name in scalar_rows}
accepted_fold = sp.Integer(3456)
frozen_wg = sum(rows.values()) + accepted_fold
accepted_quartic_increment = sp.Rational(2079, 4)
frozen_wgu = frozen_wg + accepted_quartic_increment

# The connected neutral-scalar source is exactly -6 (|z|^2-16)P.
assert not g0
assert len(w0) == 32
assert all(key == ((key[0][0], key[0][0]), ()) and value == -48 for key, value in w0.items())
assert scalar_rows["four_yukawa"] == -288
assert pair_count == 2016
assert max_component < 2**12 and max_source_terms < 2**16
assert max(abs(value) for value in pair_numerators.values()) < 2**45

output = {
    "batch": 100,
    "definition_source": definition_path.name,
    "definition_sha256": hashlib.sha256(definition_text.encode()).hexdigest(),
    "old_coefficient_function_executed": False,
    "neutral_pair_count": pair_count,
    "source_max_term_count": max_source_terms,
    "source_max_gaussian_integer_component": max_component,
    "scalar_source_support": [len(source) for source in scalar_sources],
    "pair_integer_numerator": pair_numerators,
    "row": [
        {
            "name": name,
            "neutral_scalar_source": str(scalar_rows[name]),
            "neutral_pair_source": str(pair_rows[name]),
            "total": str(rows[name]),
        }
        for name in rows
    ],
    "accepted_normalization_fold": str(accepted_fold),
    "complete_frozen_WG_scalar": str(frozen_wg),
    "accepted_complete_quartic_frozen_increment": str(accepted_quartic_increment),
    "complete_frozen_WGU_scalar": str(frozen_wgu),
    "elapsed_seconds": round(time.monotonic() - started, 3),
    "full_Fock_matrix_constructed": False,
    "scope": "Complete frozen W/G/U scalar; scalar geometric operator S and differential/Born-Huang/direct higher geometric/Weyl sources are not counted here.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
