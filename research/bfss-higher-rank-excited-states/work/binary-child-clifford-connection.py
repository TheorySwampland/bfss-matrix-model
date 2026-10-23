"""New child-color connection contractions, batch 094.

Run: uv run --with numpy --with sympy python <script>
Only reusable function definitions are loaded from the preceding center script;
its top-level center calculations are not executed.
"""

import ast
from pathlib import Path

import numpy as np
import sympy as sp


helper_path = Path(__file__).with_name("binary-center-clifford-connection.py")
helper_tree = ast.parse(helper_path.read_text())
helper_module = ast.Module(
    body=[
        node
        for node in helper_tree.body
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))
    ],
    type_ignores=[],
)
exec(compile(helper_module, str(helper_path), "exec"))


def exact_unit(row, column):
    return sp.eye(3)[:, row] * sp.eye(3)[column, :]


def exact_symmetric(row, column):
    return (exact_unit(row, column) + exact_unit(column, row)) / sp.sqrt(2)


def exact_antisymmetric(row, column):
    return -sp.I * (exact_unit(row, column) - exact_unit(column, row)) / sp.sqrt(2)


def exact_ad(generator, target, source):
    return sp.Matrix(
        [
            [sp.trace(left * (generator * right - right * generator)) for right in source]
            for left in target
        ]
    )


def numerical(matrix):
    return np.array(matrix, dtype=complex)


neutral_exact = [
    exact_symmetric(0, 1),
    exact_antisymmetric(0, 1),
    sp.diag(1, -1, 0) / sp.sqrt(2),
    sp.diag(1, 1, -2) / sp.sqrt(6),
]
fast_exact = [
    exact_symmetric(0, 2),
    exact_antisymmetric(0, 2),
    exact_symmetric(1, 2),
    exact_antisymmetric(1, 2),
]
j_exact = exact_ad(neutral_exact[-1], fast_exact, fast_exact) / sp.sqrt(sp.Rational(3, 2))
a_exact = [exact_ad(generator, fast_exact, neutral_exact) for generator in fast_exact]
a_color = [numerical(matrix) for matrix in a_exact]
j_color = numerical(j_exact)
gamma = real_gamma()
covariance = (np.eye(64) + np.kron(gamma[8], j_color)) / 2
vertex = [[np.kron(gamma[i], matrix) for matrix in a_color] for i in range(8)]
gauge = [np.kron(np.eye(16), matrix) for matrix in a_color]
maximum_error = 0.0
derivative = {}
breathing = {}
neutral_yukawa_derivative = {}

for color in range(3):
    d_exact = exact_ad(neutral_exact[color], fast_exact, fast_exact)
    r_exact = j_exact * d_exact
    b_exact = [
        sum((r_exact[b, a] * a_exact[b] for b in range(4)), sp.zeros(4))
        for a in range(4)
    ]
    s_exact = sp.zeros(4)
    s_exact[color, 3] = s_exact[3, color] = sp.sqrt(6)
    assert sp.simplify(-sum((a.T * r_exact * a for a in a_exact), sp.zeros(4))) == s_exact
    assert sp.simplify(sum((a.T * b for a, b in zip(a_exact, b_exact)), sp.zeros(4))) == -s_exact
    assert sp.simplify(
        sum((a.T * j_exact * b - b.T * j_exact * a for a, b in zip(a_exact, b_exact)), sp.zeros(4))
    ) == sp.zeros(4)
    assert sp.simplify(
        sum(
            (d_exact[a, b] * a_exact[a].T * j_exact * a_exact[b] for a in range(4) for b in range(4)),
            sp.zeros(4),
        )
    ) == s_exact
    d_color, r_color, s_color = map(numerical, (d_exact, r_exact, s_exact))
    neutral_color = numerical(exact_ad(neutral_exact[color], neutral_exact, neutral_exact))
    breathing[color] = r_color
    for spatial in range(9):
        neutral_yukawa_derivative[spatial, color] = np.kron(gamma[spatial], neutral_color)
    for tangent in range(8):
        spin = gamma[tangent] @ gamma[8] / 2
        fast_generator = np.kron(spin, r_color)
        derivative[tangent, color] = fast_generator
        target = np.kron(spin, s_color)
        differentiated_vertex = [
            [
                (
                    -np.kron(gamma[8], numerical(b_exact[a]))
                    if spatial == tangent else np.zeros((64, 64))
                )
                - fast_generator @ vertex[spatial][a]
                for a in range(4)
            ]
            for spatial in range(8)
        ]
        first = sum(
            -vertex[spatial][a].T @ covariance @ differentiated_vertex[spatial][a]
            + differentiated_vertex[spatial][a].T @ covariance @ vertex[spatial][a]
            for spatial in range(8) for a in range(4)
        ) / 16
        second_yukawa = sum(
            matrix.T @ fast_generator @ matrix for row in vertex for matrix in row
        ) / 8
        second_gauge = -sum(
            matrix.T @ fast_generator @ matrix for matrix in gauge
        ) / 4
        metric = sum(
            -d_color[a, b]
            * (
                gauge[a].T @ covariance @ vertex[tangent][b]
                + vertex[tangent][b].T @ covariance @ gauge[a]
            )
            for a in range(4) for b in range(4)
        ) / 2
        for actual, expected in (
            (first, -target / 2),
            (second_yukawa, -3 * target / 4),
            (second_gauge, target / 4),
            (metric, target),
            (first + second_yukawa + second_gauge + metric, np.zeros((64, 64))),
        ):
            maximum_error = max(maximum_error, close(actual, expected))

# The nonzero child-Yukawa insertion is retained before taking its first-order
# antisymmetric coefficient. Include all 27 derivative directions.
index = [(spatial, color) for spatial in range(9) for color in range(3)]
quantum_metric = np.zeros((27, 27), dtype=complex)
for left, (spatial, color) in enumerate(index):
    for right, (other_spatial, other_color) in enumerate(index):
        if spatial < 8 and other_spatial < 8:
            quantum_metric[left, right] = -np.trace(
                derivative[spatial, color] @ covariance
                @ derivative[other_spatial, other_color] @ covariance.T
            ) / 2
        elif spatial == other_spatial == 8:
            quantum_metric[left, right] = np.trace(breathing[color] @ breathing[other_color])
maximum_error = max(maximum_error, close(quantum_metric, 2 * np.eye(27)))
for right in range(27):
    insertion = sum(
        (quantum_metric[left, right] - quantum_metric[right, left])
        * neutral_yukawa_derivative[index[left]]
        for left in range(27)
    )
    maximum_error = max(maximum_error, close(insertion, np.zeros((64, 64))))

# The derivative of the common neutral Yukawa term in the first Yukawa graph
# gives a Hermitian overlap; the normalized connection takes its anti-Hermitian
# part, which is zero. This checks the actual neutral matrices for all directions.
variance_color = np.kron(np.eye(16), np.diag([2, 2, 2, 6]))
for matrix in neutral_yukawa_derivative.values():
    overlap = variance_color @ matrix / 4
    maximum_error = max(maximum_error, close(overlap, overlap.conj().T))

print("New child directions only: 3 colors x 8 transverse directions.")
print("Exact color tensor S_q = sqrt(6) (|q><E| + |E><q|).")
print("Normalized Berry ledger in eta^T (Gamma_i Gamma_e/2 tensor S_q) eta / m^4:")
print("  first Yukawa graph:       -1/2")
print("  second Yukawa graph:      -3/4")
print("  second gauge-square graph:+1/4")
print("  gauge-metric return:      +1")
print("  total:                     0")
print("Full 27-direction scalar quantum metric: 2 I / m^2, real symmetric.")
print("Common child-VF momentumgraph insertion: first-order coefficient 0.")
print("Common child-VF first-Yukawa-graph derivative: Hermitian overlap only.")
print("Longitudinal child connection: zero by the real breathing-source identity in the note.")
print(f"Maximum matrix-entry residual: {maximum_error:.3e}")
