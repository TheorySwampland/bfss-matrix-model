"""New polynomial Ward images for the physical ground sign, batch 101."""

import ast
import json
from pathlib import Path

import numpy as np
import sympy as sp

BASE = Path(__file__).resolve().parent
helper = BASE / "binary-force-supercharge-ward.py"
tree = ast.parse(helper.read_text())
stop = next(i for i, node in enumerate(tree.body)
            if isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "sample" for t in node.targets))
namespace = {"__file__": str(helper)}
exec(compile(ast.Module(body=tree.body[:stop], type_ignores=[]), str(helper), "exec"), namespace)
gamma = namespace["gamma"]
dirac = namespace["dirac"]
epsilon = namespace["epsilon"]
eye3 = np.eye(3, dtype=np.int64)


def raw_antisymmetric_twice(b, derivative):
    raw = np.zeros((48, 48), dtype=np.int64)
    for i in range(9):
        for j in range(9):
            for k in range(9):
                if j == k:
                    continue
                color = np.zeros((3, 3), dtype=np.int64)
                for a in range(3):
                    for c in range(3):
                        color[a, c] = sum(
                            int(derivative[i, a, j, bb])*epsilon(c, bb, d)*int(b[k, d])
                            for bb in range(3) for d in range(3))
                if np.any(color):
                    raw += np.kron(color, gamma[i] @ gamma[j] @ gamma[k])
    return raw-raw.T


def new_sample(rows):
    b = np.zeros((9, 3), dtype=np.int64)
    b[:len(rows)] = rows
    gram = b.T @ b
    tau = int(np.trace(gram))
    derivative_tau = np.zeros((9, 3, 9, 3), dtype=np.int64)
    derivative_a = np.zeros_like(derivative_tau)
    for i in range(9):
        for j in range(9):
            derivative_tau[i, :, j, :] = (
                tau*int(i == j)*eye3+2*np.outer(b[i], b[j]))
            derivative_a[i, :, j, :] = (
                gram*int(i == j)+int(b[i] @ b[j])*eye3+np.outer(b[j], b[i]))
    triple = np.zeros((48, 48), dtype=np.int64)
    for i in range(9):
        for j in range(i+1, 9):
            for k in range(j+1, 9):
                determinant = int(b[i] @ np.cross(b[j], b[k]))
                triple += determinant*np.kron(eye3, gamma[i] @ gamma[j] @ gamma[k])
    target_tau = 20*tau*dirac(b)-4*dirac(b @ gram)+8*triple
    target_a = 11*tau*dirac(b)-11*dirac(b @ gram)-4*triple
    residual_tau = raw_antisymmetric_twice(b, derivative_tau)-target_tau
    residual_a = raw_antisymmetric_twice(b, derivative_a)-target_a
    assert not np.any(residual_tau) and not np.any(residual_a)
    return {"child": b.tolist(), "tau_residual": int(np.max(np.abs(residual_tau))),
            "a_residual": int(np.max(np.abs(residual_a)))}


sample = [new_sample(rows) for rows in [
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[2, -1, 1], [0, 1, 2], [1, 2, 0], [-1, 0, 1]],
]]

# New scalar elimination and exact endpoint constants, not an old force run.
a, b, x, y, z = sp.symbols("a b x y z", real=True)
ward1 = a+sp.Rational(9, 4)*x-sp.Rational(1, 4)*y+sp.Rational(1, 2)*z
ward2 = b+sp.Rational(11, 16)*x+sp.Rational(5, 16)*y-sp.Rational(1, 4)*z
solution = sp.solve([ward1, ward2], [y, z])
residual = (a-b+x-y)/2
reduced = sp.expand(residual.subs(solution))
assert reduced == (11*a+13*b+32*x)/6
kappa = 16*sp.sqrt(sp.Rational(2, 3))
root = 2*sp.sqrt(78)-sp.sqrt(6)/2
force_floor = sp.simplify(root**2)
residual_floor = sp.simplify((root**2-kappa*root)/4)
assert force_floor == sp.Rational(627, 2)-12*sp.sqrt(13)
assert residual_floor == sp.Rational(659, 8)-19*sp.sqrt(13)
assert sp.Rational(659, 8)**2 > 19**2*13

record = {
    "status": "PASS",
    "new_polynomial_ward_sample": sample,
    "cubic_basis": ["tau V", "V(A B)", "s sqrt(2) f(T3)"],
    "ward_tau_B_cubic": ["9/4", "-1/4", "1/2"],
    "ward_A_B_cubic": ["11/16", "5/16", "-1/4"],
    "ground_residual_after_elimination": str(reduced),
    "ground_force_norm_squared_floor": str(force_floor),
    "ground_residual_floor": str(residual_floor),
    "ground_residual_floor_decimal": str(sp.N(residual_floor, 18)),
    "scope": "New full 48x48 Ward contractions and scalar elimination;"
             " the physical ground theorem and cutoff domains are proved in the note."
             " No old contraction, norm certificate, or physical coefficient was rerun.",
}
(BASE / "binary-ground-cubic-ward.json").write_text(json.dumps(record, indent=2)+"\n")
print("PASS: two new polynomial Ward images and exact positive ground constant")
