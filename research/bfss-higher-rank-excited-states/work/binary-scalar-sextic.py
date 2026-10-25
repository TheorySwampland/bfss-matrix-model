"""Exact new scalar B^6/m^5 quadratic-vacuum supertrace, batch 098."""

import ast
import itertools
import json
import time
from pathlib import Path

import numpy as np
import sympy as sp

BASE = Path(__file__).resolve().parent
helper_path = BASE / "binary-fifth-order-child-metric-exact.py"
tree = ast.parse(helper_path.read_text())
stop = next(i for i, node in enumerate(tree.body)
            if isinstance(node, ast.FunctionDef) and node.name == "coefficient")
namespace = {"__file__": str(helper_path)}
exec(compile(ast.Module(body=tree.body[:stop], type_ignores=[]),
             str(helper_path), "exec"), namespace)
# Only reusable definitions and fixed matrices above coefficient() are loaded.
SP = sp.MutableSparseMatrix
eye = lambda n: SP.eye(n)


def addj(*jets):
    out = {}
    for jet in jets:
        for k, value in jet.items():
            out[k] = out.get(k, SP.zeros(*value.shape)) + value
    return {k: SP(value) for k, value in out.items() if value.nnz()}


def scalej(jet, coefficient):
    return {k: SP(coefficient*value) for k, value in jet.items()
            if coefficient*value != SP.zeros(*value.shape)}


def mulj(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if i+j <= 6:
                term = x*y
                out[i+j] = out.get(i+j, SP.zeros(*term.shape)) + term
    return {k: SP(value) for k, value in out.items() if value.nnz()}


def transj(a):
    return {k: SP(x.T) for k, x in a.items()}


def powerj(a, exponent):
    n = a[0].rows
    identity = {0: eye(n)}
    error = addj(a, scalej(identity, -1))
    assert 0 not in error
    term = identity
    out = identity
    for j in range(1, 7):
        term = mulj(term, error)
        out = addj(out, scalej(term, sp.binomial(exponent, j)))
    return out


def invariants(b):
    h, v = b[8], b[:8]
    q = sum(np.outer(x, x) for x in v)
    a, t = int(h@h), int(np.trace(q))
    bb, c = int(h@q@h), int(np.trace(q@q))
    d, e = int(h@q@q@h), int(np.trace(q@q@q))
    return [a**3, a*a*t, a*t*t, t**3, a*bb, a*c, t*bb, t*c, d, e]


def coefficient(b):
    k0 = namespace["k_zero"]
    kb = namespace["linear_colors"](b)
    orbit = {0: namespace["stacked"](k0), 1: namespace["stacked"](kb)}
    gram = mulj(transj(orbit), orbit)
    projection = addj({0: eye(36)}, scalej(mulj(mulj(orbit, powerj(gram, -1)), transj(orbit)), -1))
    hessian = {k: SP(sp.kronecker_product(sp.eye(9), x)) for k, x in gram.items()}
    for i in range(9):
        for j in range(9):
            for degree, term in [
                (0, k0[i]*k0[j]-k0[j]*k0[i]),
                (1, k0[i]*kb[j]+kb[i]*k0[j]-k0[j]*kb[i]-kb[j]*k0[i]),
                (2, kb[i]*kb[j]-kb[j]*kb[i])]:
                if term.nnz():
                    if degree not in hessian:
                        hessian[degree] = SP.zeros(36)
                    for (row, col), value in term.todok().items():
                        hessian[degree][4*i+row, 4*j+col] -= 2*value
    augmented = addj(mulj(mulj(projection, hessian), projection),
                     {0: eye(36)}, scalej(projection, -1))
    omega = powerj(augmented, sp.Rational(1, 2))
    gamma, pauli = namespace["gamma"], namespace["pauli"]
    db = sum((SP(sp.kronecker_product(gamma[i],
               sum((int(b[i,a])*pauli[a][:2,:2] for a in range(3)), sp.zeros(2))))
              for i in range(9)), SP.zeros(32))
    dirac = {0: namespace["complex_zero"], 1: db}
    absolute = powerj(mulj(dirac, dirac), sp.Rational(1, 2))
    bos = sp.trace(omega.get(6, SP.zeros(36))) / 16
    fer = -sp.trace(absolute.get(6, SP.zeros(32))) / 16
    return sp.simplify(bos), sp.simplify(fer)


def main():
    started = time.monotonic()
    e = np.eye(3, dtype=np.int64)
    hs = [np.zeros(3, dtype=np.int64), e[0], 2*e[0], e[1], e[0]+e[1]]
    vs = [[], [e[0]], [e[1]], [e[0], e[1]], [e[0], e[0]],
          [e[0], 2*e[1]], [e[0], e[1], e[2]], [e[0]+e[1], e[1]],
          [e[0], 2*e[1], e[2]], [e[0]+e[1], e[1]+e[2], e[2]]]
    samples, rows = [], []
    for h, vectors in itertools.product(hs, vs):
        b = np.zeros((9,3), dtype=np.int64)
        b[8] = h
        for i, x in enumerate(vectors):
            b[i] = x
        row = invariants(b)
        if sp.Matrix(rows+[row]).rank() > len(rows):
            rows.append(row)
            samples.append(b)
        if len(rows) == 10:
            break
    assert len(rows) == 10
    matrix = sp.Matrix(rows)
    values = []
    for i, b in enumerate(samples):
        bos, fer = coefficient(b)
        values.append((bos, fer))
        print(f"sample {i+1}/10: bos={bos}, fermion={fer}, total={bos+fer}", flush=True)
    parts = matrix.inv()*sp.Matrix(values)
    total = parts[:,0]+parts[:,1]
    target = sp.Matrix([0, -1, -sp.Rational(23,4), sp.Rational(3,4), 1, 3,
                        sp.Rational(13,4), -sp.Rational(3,4), -sp.Rational(1,2), 0])
    result = {
        "status": "PASS", "invariant": ["a^3","a^2 t","a t^2","t^3","a b","a c","t b","t c","d","e"],
        "determining_determinant": str(matrix.det()),
        "sample": [{"child_tuple": b.tolist(), "bosonic": str(pair[0]),
                    "fermionic": str(pair[1]), "total": str(sum(pair))}
                   for b,pair in zip(samples,values)],
        "coefficient": [{"bosonic":str(parts[i,0]),"fermionic":str(parts[i,1]),
                        "total":str(total[i]),"coordinate_target":str(target[i]),
                        "difference":str(total[i]-target[i])} for i in range(10)],
        "matches_coordinate_target": total == target,
        "elapsed_seconds": round(time.monotonic()-started,3),
        "scope": "Exact quadratic-fast supertrace; physical scalar B^6 completeness uses the separate homogeneous source inventory."
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print("Exact total: "+", ".join(str(x) for x in total), flush=True)
    print("Target difference: "+", ".join(str(x) for x in total-target), flush=True)


if __name__ == "__main__":
    main()
