"""Exact new momentum-frame force contraction, batch 096.

Evaluate only the newly derived kappa coefficient. Reuse vertex definitions
without executing the frozen quartic or any earlier coefficient calculation.
"""

import importlib.util
import json
from pathlib import Path

import sympy as s

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("quartic_vertex", base / "binary-neutral-quartic-contraction.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
sparse = s.SparseMatrix
kron = lambda a, b: sparse(s.kronecker_product(a, b))
gamma = [sparse(g.tolist()) for g in v.gamma]
identity = s.eye(16)
j = v.j_color
covariance = (s.eye(64) + kron(gamma[8], j))/2
vertex = [[kron(gamma[i], a) for a in v.a_color] for i in range(8)]
gauge = [kron(identity, a) for a in v.a_color]
zero = lambda: sparse(64, 64, {})
gram = sum((k.H*covariance*k/2 for row in vertex for k in row), zero())


def physical(matrix):
    matrix = sparse((matrix + matrix.H)/2)
    return sparse((matrix-matrix.T)/2).applyfunc(s.simplify)


def proportional(matrix, target):
    matrix = physical(matrix)
    target = physical(target)
    pivot = next((key for key, val in target.todok().items() if val), None)
    assert pivot is not None
    value = s.simplify(matrix[pivot]/target[pivot])
    residual = sparse(matrix-value*target).applyfunc(s.simplify)
    assert residual == zero(), (value, residual)
    return value


records = []
for spatial, label in [(0, "transverse"), (8, "longitudinal")]:
    # One color in each spatial class determines the covariant seven-class
    # bilinear tensor; full 64x64 matrix proportionality is checked exactly.
    child = v.neutral[0]
    d_color = v.ad(child, v.fast, v.fast)
    r_color = j*d_color
    f_matrix = kron(gamma[spatial], v.ad(child, v.neutral, v.neutral))/2
    f_commutator = -gram*(2*f_matrix)
    if spatial < 8:
        t = kron(gamma[spatial]*gamma[8]/2, r_color)
        wd = -sum((k.H*covariance*t*k/2 for row in vertex for k in row), zero())
        gd = -sum((k.H*covariance*t*k/2 for k in gauge), zero())
        wprime = zero()
        yc = zero()
        for b in range(4):
            b_color = sum((r_color[a,b]*v.a_color[a] for a in range(4)), s.zeros(4))
            wp = -kron(gamma[8], b_color)
            wprime += vertex[spatial][b].H*covariance*wp/2
            c = sum((2*s.I*d_color[a,b]*gauge[a] for a in range(4)), zero())
            yc += vertex[spatial][b].H*covariance*c/2
        hprime = zero()
        gauge_force = s.I*(yc-yc.H)/8
    else:
        orbital = zero()
        for i in range(8):
            for a in range(4):
                for b in range(4):
                    if r_color[a,b]:
                        orbital += r_color[a,b]*vertex[i][a].H*covariance*vertex[i][b]
        wd = -orbital/4
        gd = zero()
        wprime = zero()
        nfast = kron(gamma[8], d_color)
        hprime = orbital/2 + sum((
            k.H*covariance*nfast*covariance*k/2
            for row in vertex for k in row
        ), zero())
        gauge_force = zero()
    zd = gd-wd/2
    terms = [
        ("Herm(Z* R^2 d)", zd/4),
        ("Y* Hprime Y /16", hprime/16),
        ("-Herm(Y* Wprime P)/8", -wprime/8),
        ("-Herm(Y* W d)/4", -wd/4),
        ("Herm(Y* [F,Y])/16", f_commutator/16),
        ("i(Y*c-c*Y)/8", gauge_force),
    ]
    coefficients = [(name, proportional(matrix, f_matrix)) for name, matrix in terms]
    total_matrix = sum((matrix for _, matrix in terms), zero())
    total = proportional(total_matrix, f_matrix)
    assert total == sum(value for _, value in coefficients)
    records.append({
        "direction": label,
        "term_in_units_F": [{"term": name, "coefficient": str(value)} for name, value in coefficients],
        "kappa_over_F": str(total),
        "all_64_by_64_residual_entries": 0,
    })

print(json.dumps({
    "date": "2026-10-25", "batch": 96,
    "source_formula": "kappa=Herm(Z*R^2 d)+Y*HprimeY/16-Herm(Y*WprimeP)/8-Herm(Y*Wd)/4+Herm(Y*[F,Y])/16+i(Y*c-c*Y)/8",
    "source_formula_owner": "physical_kinetic_source; comparison of sequential and single normalized graphs",
    "exact_coefficient": records,
    "previous_coefficient_calculations_rerun": False,
}, indent=2))
