"""New small Clifford calibration and exact force-spin spectrum, batch 099."""

import json
from pathlib import Path

import sympy as sp

BASE = Path(__file__).resolve().parent
I = sp.I
eye2 = sp.eye(2)
pauli = [sp.Matrix([[0, 1], [1, 0]]),
         sp.Matrix([[0, -I], [I, 0]]),
         sp.Matrix([[1, 0], [0, -1]])]


def cross(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


color = [cross(sp.eye(3)[:, a]) for a in range(3)]
sigma = sp.symbols("sigma_1:4", real=True)
spectral = sp.symbols("lambda")
matrix = sum((I * sigma[a] * sp.kronecker_product(color[a], pauli[a])
              for a in range(3)), sp.zeros(6))
q = sum(x*x for x in sigma)
product = sp.prod(sigma)
characteristic = sp.factor(matrix.charpoly(spectral).as_expr())
expected = (spectral**3 - q*spectral + 2*product)**2
assert sp.expand(characteristic - expected) == 0

# A two-spinor Clifford realization calibrates the universal algebraic
# contractions. The proof for sixteen spinors is in the companion note.
clifford = []
for site in range(3):
    for direction in [0, 1]:
        factors = [pauli[2] if j < site else
                   pauli[direction] if j == site else eye2 for j in range(3)]
        clifford.append(sp.kronecker_product(*factors) / sp.sqrt(2))
eta = [[clifford[2*a + alpha] for alpha in range(2)] for a in range(3)]
zero = sp.zeros(8)
current = [sum((I*color[a][b, c]*eta[b][alpha]*eta[c][alpha]/2
                for b in range(3) for c in range(3) for alpha in range(2)), zero)
           for a in range(3)]
current_square = sum((x*x for x in current), zero)
cubic = [sum((current[a]*eta[a][alpha] for a in range(3)), zero)
         for alpha in range(2)]
assert sum((x*x for x in cubic), zero) == 2*current_square

gamma = [pauli[0], pauli[2]]
force = [[1, 2, -1], [2, -1, 3]]
gradient = [sum((force[i][a]*gamma[i][alpha, beta]*eta[a][beta]
                 for i in range(2) for a in range(3) for beta in range(2)), zero)
            for alpha in range(2)]
force_norm_squared = sum(x*x for row in force for x in row)
assert (sum((x*x for x in gradient), zero)
        - force_norm_squared*sp.eye(8)).applyfunc(sp.expand) == zero
force_matrix = sum((sp.kronecker_product(cross(force[i]), gamma[i])
                    for i in range(2)), sp.zeros(6))
bilinear = sum((I*force_matrix[a, b]*clifford[a]*clifford[b]/2
                for a in range(6) for b in range(6)), zero)
cross_term = sum((gradient[a]*cubic[a]+cubic[a]*gradient[a]
                  for a in range(2)), zero)
assert (cross_term-2*bilinear).applyfunc(sp.expand) == zero

record = {
    "status": "PASS",
    "six_dimensional_characteristic_polynomial": str(characteristic),
    "universal_contraction_for_n_spinors": {
        "sum_K_alpha_squared": "(n/2+1) J_squared",
        "sum_A_alpha_squared": "n |force|^2/2",
        "sum_A_K_anticommutator": "2 f(D(force))",
    },
    "small_clifford_calibration": {
        "spinor_count": 2,
        "fermion_count": 6,
        "matrix_dimension": 8,
        "force": force,
        "all_residuals_zero": True,
    },
    "physical_sixteen_spinor_completion":
        "|force|^2/4 + k force_dot_W + 144 k^2 J_squared"
        " = sum_alpha (A_alpha+16 sqrt(2) s k K_alpha)^2/32",
    "sharp_force_yukawa_norm_bound": "16 sqrt(2/3) |force|",
    "sharp_pointwise_lower_bound": "-512 k^2/3",
    "scope": "Clifford identity and norm bound; actual V3 is supplied by"
             " separate physical calculation; c0 remains uncomputed.",
}
(BASE / "binary-force-clifford-completion.json").write_text(
    json.dumps(record, indent=2) + "\n")
print("PASS: exact 6x6 characteristic polynomial and 8x8 Clifford contractions")
