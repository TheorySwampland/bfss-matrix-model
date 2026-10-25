"""New first-child jet of the center-momentum Clifford connection, batch 101.

Run: uv run --with numpy --with sympy python <script>
Only previous matrix definitions and finite-jet functions are loaded. Neither
the old child-connection fixtures nor any old coefficient solve is executed.
"""

import ast
import json
from pathlib import Path
from types import SimpleNamespace
import time

import sympy as s


base = Path(__file__).resolve().parent
definition_path = base / "binary-neutral-quartic-contraction.py"
definition_text = definition_path.read_text().split("@lru_cache(None)\ndef pair_source", 1)[0]
definition = {"__name__": "center_connection_definition"}
exec(compile(definition_text, str(definition_path) + ":definition", "exec"), definition)
v = SimpleNamespace(**definition)
sp = s.MutableSparseMatrix
zero = lambda n=64, m=None: sp.zeros(n, n if m is None else m)
kron = lambda a, b: sp(s.kronecker_product(a, b))
gamma = [sp(g.tolist()) for g in v.gamma]
j = v.j_color
d0 = kron(gamma[8], j)
C = sp((s.eye(64) + d0) / 2)
Ct = C.T
keys = [(0, 0), (1, 0), (0, 1), (1, 1)]

jet_path = base / "binary-mixed-child-connection.py"
jet_tree = ast.parse(jet_path.read_text())
names = {"clean", "add", "scale", "mul", "tr", "get", "power", "comm", "g2", "coefficient"}
functions = [node for node in jet_tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
assert {node.name for node in functions} == names
exec(compile(ast.Module(body=functions, type_ignores=[]), str(jet_path) + ":function", "exec"), globals())


def physical(matrix):
    matrix = sp((matrix + matrix.H) / 2)
    return sp((matrix - matrix.T) / 2).applyfunc(s.simplify)


def entries(matrix):
    return [[int(row), int(column), str(value)] for (row, column), value in sorted(matrix.todok().items()) if value]


def center_kappa(spatial):
    """New actual six-term normalization contraction for a center momentum."""
    center = v.neutral[3]
    dc = v.ad(center, v.fast, v.fast)
    rc = j * dc
    neutral_force = kron(gamma[spatial], v.ad(center, v.neutral, v.neutral)) / 2
    assert neutral_force == zero()
    vertex = [[kron(gamma[i], a) for a in v.a_color] for i in range(8)]
    gauge = [kron(s.eye(16), a) for a in v.a_color]
    nfast = kron(gamma[spatial], dc)
    if spatial < 8:
        tangent = kron(gamma[spatial] * gamma[8] / 2, rc)
        wd = -sum((k.H * C * tangent * k / 2 for row in vertex for k in row), zero())
        gd = -sum((k.H * C * tangent * k / 2 for k in gauge), zero())
        wprime = zero()
        yc = zero()
        for b in range(4):
            bc = sum((rc[a, b] * v.a_color[a] for a in range(4)), s.zeros(4))
            wp = -kron(gamma[8], bc)
            wprime += vertex[spatial][b].H * C * wp / 2
            gauge_source = sum((2 * s.I * dc[a, b] * gauge[a] for a in range(4)), zero())
            yc += vertex[spatial][b].H * C * gauge_source / 2
        hprime = sum((k.H * C * nfast * C * k / 2 for row in vertex for k in row), zero())
        gauge_force = s.I * (yc - yc.H) / 8
    else:
        orbital = zero()
        for i in range(8):
            for a in range(4):
                for b in range(4):
                    if rc[a, b]:
                        orbital += rc[a, b] * vertex[i][a].H * C * vertex[i][b]
        wd = -orbital / 4
        gd = zero()
        wprime = zero()
        hprime = orbital / 2 + sum((k.H * C * nfast * C * k / 2 for row in vertex for k in row), zero())
        gauge_force = zero()
    zd = gd - wd / 2
    raw = [
        ("even_graph_momentum_Gram", zd / 4),
        ("quadratic_derivative", hprime / 16),
        ("normal_Yukawa_derivative", -wprime / 8),
        ("Yukawa_derivative_column", -wd / 4),
        ("common_neutral_force", zero()),
        ("gauge_momentum", gauge_force),
    ]
    actual = [(label, physical(matrix)) for label, matrix in raw]
    total = sp(sum((matrix for _, matrix in actual), zero())).applyfunc(s.simplify)
    return actual, total


started = time.monotonic()
kappa_records = []
for spatial, label in [(8, "longitudinal"), (0, "transverse")]:
    components, total = center_kappa(spatial)
    assert total == zero(), entries(total)
    kappa_records.append({
        "direction": label,
        "component": [{"name": name, "entry": entries(matrix)} for name, matrix in components],
        "total_entry": entries(total),
    })

fixtures = [
    (8, 2, 8, 3),
    (8, 2, 0, 3),
    (0, 2, 8, 3),
    (0, 2, 0, 3),
    (0, 2, 1, 3),
]
labels = ["longitudinal_longitudinal", "longitudinal_transverse", "transverse_longitudinal", "same_transverse", "unequal_transverse"]
component_labels = ["first_static_graph", "second_static_graph", "gauge_metric_cross", "two_common_Yukawa_insertions", "canonical_force_frame"]
records = []
for fixture, label in zip(fixtures, labels):
    components = coefficient(*fixture)
    # F_C=0 and the new kappa_C contraction above independently fix these two
    # dynamical columns; they are not inferred from a zero static total.
    assert components[3] == zero() and components[4] == zero()
    total = sp(sum(components, zero())).applyfunc(s.simplify)
    records.append({
        "spatial_class": label,
        "fixture": list(fixture),
        "component": [
            {"name": name, "entry": entries(matrix)} for name, matrix in zip(component_labels, components)
        ],
        "total_entry": entries(total),
    })
    print(f"New center connection {label}: {total.nnz()} nonzero total entries; elapsed {time.monotonic()-started:.3f}s", flush=True)

output = {
    "batch": 101,
    "scope": "Full neutral-Clifford degree-two first child jet multiplying canonical center momentum at order m^-5",
    "center_kappa": kappa_records,
    "configuration": records,
    "old_child_configuration_or_coefficient_solve_executed": False,
    "largest_matrix_dimension": 64,
    "elapsed_seconds": round(time.monotonic() - started, 3),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"batch": 101, "total_nonzero_entry_count": [len(record["total_entry"]) for record in records], "elapsed_seconds": output["elapsed_seconds"]}, indent=2))
