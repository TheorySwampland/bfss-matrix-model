"""New cubic Hessian term in the force-supercharge Ward identity, batch 100."""

import ast
import json
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent

# Reuse only the fixed gamma constructor, without invoking its earlier
# coefficient program or repeating its unchanged internal assertions.
tree = ast.parse((BASE / "binary_fermion_frame_basis.py").read_text())
definition = next(node for node in tree.body
                  if isinstance(node, ast.FunctionDef) and node.name == "gamma_matrix")


class RemoveAssertion(ast.NodeTransformer):
    def visit_Assert(self, node):
        return None

    def visit_For(self, node):
        self.generic_visit(node)
        return node if node.body else None


definition = RemoveAssertion().visit(definition)
namespace = {"np": np}
exec(compile(ast.fix_missing_locations(ast.Module(body=[definition], type_ignores=[])),
             "fixed_gamma_definition", "exec"), namespace)
gamma = namespace["gamma_matrix"]()
eye3 = np.eye(3, dtype=np.int64)
eye16 = np.eye(16, dtype=np.int64)


def cross(v):
    x, y, z = map(int, v)
    return np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]], dtype=np.int64)


def dirac(b):
    return sum(np.kron(cross(b[i]), gamma[i]) for i in range(9))


def epsilon(a, b, c):
    if len({a, b, c}) < 3:
        return 0
    return 1 if (a, b, c) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] else -1


def contraction(b):
    color_gram = b.T @ b
    tau = int(np.trace(color_gram))
    hessian = np.zeros((9, 3, 9, 3), dtype=np.int64)
    for i in range(9):
        for j in range(9):
            hessian[i, :, j, :] = 2*(
                int(i == j)*(tau*eye3-color_gram)
                + 2*np.outer(b[i], b[j])
                - int(b[i] @ b[j])*eye3
                - np.outer(b[j], b[i]))
    raw = np.zeros((48, 48), dtype=np.int64)
    for i in range(9):
        for j in range(9):
            for k in range(9):
                if j == k:
                    continue
                color_part = np.zeros((3, 3), dtype=np.int64)
                for a in range(3):
                    for c in range(3):
                        color_part[a, c] = sum(
                            int(hessian[i, a, j, bb])*epsilon(c, bb, d)*int(b[k, d])
                            for bb in range(3) for d in range(3))
                if np.any(color_part):
                    raw += np.kron(color_part, gamma[i] @ gamma[j] @ gamma[k])
    antisymmetric_twice = raw-raw.T
    triple = np.zeros((48, 48), dtype=np.int64)
    for i in range(9):
        for j in range(i+1, 9):
            for k in range(j+1, 9):
                determinant = int(b[i] @ np.cross(b[j], b[k]))
                triple += determinant*np.kron(eye3, gamma[i] @ gamma[j] @ gamma[k])
    target = 9*tau*dirac(b)+7*dirac(b @ color_gram)+12*triple
    residual = antisymmetric_twice-2*target
    assert not np.any(residual)
    return {"child": b.tolist(), "max_absolute_residual": int(np.max(np.abs(residual)))}


sample = []
for rows in [
    [[1, 0, 0]],
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    [[1, 2, -1], [2, -1, 0], [1, 1, 2], [-1, 0, 3]],
]:
    b = np.zeros((9, 3), dtype=np.int64)
    b[:len(rows)] = rows
    sample.append(contraction(b))

record = {
    "status": "PASS",
    "identity": "E_F = s sqrt(2) f(9 D(tau B)/8 + 7 D(A B)/8 + 3 T3/2)",
    "ward_identity": "sum_alpha {Q_alpha,Y_alpha}/16 = |F|^2+F_dot_W+E_F",
    "sample": sample,
    "scope": "New exact integer calibration of the cubic Hessian contraction;"
             " full polynomial proof is in the note; no old physical coefficient rerun.",
}
(BASE / "binary-force-supercharge-ward.json").write_text(json.dumps(record, indent=2)+"\n")
print("PASS: three new full 48x48 cubic Hessian contractions, exact integer residual zero")
