"""New normal/gauge force coupling and four-dimensional gauge-block jet.

This does not rerun the accepted physical or fermionic vacuum calculation.
Run with uv run --with numpy --with sympy python <this file>.
"""

import importlib.util
import itertools
import json
import time
from pathlib import Path

import numpy as np
import sympy as sp


BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("scalar_jet", BASE / "binary-scalar-sextic.py")
jet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jet)
ns = jet.namespace
SP = sp.MutableSparseMatrix


def force(b):
    gram = b.T @ b
    return 4 * b @ (np.trace(gram) * np.eye(3, dtype=np.int64) - gram)


def gauge_coefficient(b):
    kb = ns["linear_colors"](b)
    kf = ns["linear_colors"](force(b))
    orbit = {0: ns["stacked"](ns["k_zero"]), 1: ns["stacked"](kb)}
    gram = jet.mulj(jet.transj(orbit), orbit)
    numerator = jet.mulj(jet.transj(orbit), {3: ns["stacked"](kf)})
    half_inverse = jet.powerj(gram, -sp.Rational(1, 2))
    gauge = jet.addj(gram, jet.mulj(jet.mulj(half_inverse, numerator), half_inverse))
    difference = jet.addj(jet.powerj(gram, sp.Rational(1, 2)),
                          jet.scalej(jet.powerj(gauge, sp.Rational(1, 2)), -1))
    # Vacuum factor 1/2, and degree-six conversion B_phys=sqrt(2)*B_Pauli.
    gauge_value = sp.trace(difference.get(6, SP.zeros(4))) / 16
    cross_value = sum(sp.trace(k.T*k) for k in kf[:8]) / 64
    return sp.simplify(gauge_value), sp.simplify(cross_value)


def orbit_identity(b):
    k = [x+y for x, y in zip(ns["k_zero"], ns["linear_colors"](b))]
    orbit = ns["stacked"](k)
    gram = orbit.T*orbit
    matrix = SP(sp.kronecker_product(sp.eye(9), gram))
    for i in range(9):
        for j in range(9):
            commutator = k[i]*k[j]-k[j]*k[i]
            for (row, column), value in commutator.todok().items():
                matrix[4*i+row, 4*j+column] -= 2*value
    residual = matrix*orbit-orbit*gram-ns["stacked"](ns["linear_colors"](force(b)))
    return residual.nnz()


def main():
    started = time.monotonic()
    e = np.eye(3, dtype=np.int64)
    hs = [np.zeros(3, dtype=np.int64), e[0], 2*e[0], e[1], e[0]+e[1]]
    vs = [[], [e[0]], [e[1]], [e[0], e[1]], [e[0], e[0]],
          [e[0], 2*e[1]], [e[0], e[1], e[2]], [e[0]+e[1], e[1]],
          [e[0], 2*e[1], e[2]], [e[0]+e[1], e[1]+e[2], e[2]]]
    rows, samples = [], []
    for h, vectors in itertools.product(hs, vs):
        b = np.zeros((9, 3), dtype=np.int64)
        b[8] = h
        for i, value in enumerate(vectors):
            b[i] = value
        row = jet.invariants(b)
        if sp.Matrix(rows+[row]).rank() > len(rows):
            rows.append(row)
            samples.append(b)
        if len(rows) == 10:
            break
    determining = sp.Matrix(rows)
    values = sp.Matrix([gauge_coefficient(b) for b in samples])
    parts = determining.inv()*values
    # Accepted coordinate partner, reused rather than recomputed here.
    partner = sp.Matrix([0, -1, -sp.Rational(23, 4), sp.Rational(3, 4), 1, 3,
                         sp.Rational(13, 4), -sp.Rational(3, 4), -sp.Rational(1, 2), 0])
    longitudinal_force = sp.Matrix([0, 0, 1, 0, 0, 0, -2, 0, 1, 0])
    total_force = sp.Matrix([0, 1, 3, 1, -1, -2, -4, -2, 3, 1])
    assert parts[:, 0] == partner+longitudinal_force
    assert parts[:, 1] == total_force-longitudinal_force
    generic = np.array([[1, 2, -1], [0, 1, 3], [2, -1, 0], [1, 0, 1],
                        [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], [2, 1, 1]],
                       dtype=np.int64)
    identity_residual = orbit_identity(generic)
    assert identity_residual == 0
    record = {
        "status": "PASS", "batch": 100,
        "new_calculation": "four-dimensional gauge-block square-root jet and leading normal/gauge force coupling",
        "invariant": ["a^3", "a^2 t", "a t^2", "t^3", "a b", "a c", "t b", "t c", "d", "e"],
        "determining_determinant": str(determining.det()),
        "orbit_identity_residual_nnz": identity_residual,
        "orbit_identity_fixture": generic.tolist(),
        "gauge_coefficient": [str(x) for x in parts[:, 0]],
        "cross_coefficient": [str(x) for x in parts[:, 1]],
        "gauge_minus_coordinate_partner": [str(x) for x in parts[:, 0]-partner],
        "total_minus_coordinate_partner": [str(x) for x in parts[:, 0]+parts[:, 1]-partner],
        "sample": [{"child_tuple": b.tolist(), "gauge": str(values[i, 0]),
                    "cross": str(values[i, 1])} for i, b in enumerate(samples)],
        "elapsed_seconds": round(time.monotonic()-started, 3),
        "scope": "No physical/fermion vacuum rerun, no c0 determination, no quantum field redefinition or removal claim."
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({key: record[key] for key in ["status", "determining_determinant",
          "orbit_identity_residual_nnz", "gauge_coefficient", "cross_coefficient",
          "total_minus_coordinate_partner", "elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
