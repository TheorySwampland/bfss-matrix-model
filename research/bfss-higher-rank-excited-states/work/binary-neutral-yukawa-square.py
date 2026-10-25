"""New longitudinal/transverse child-Yukawa square contraction, batch 096.

Imports reusable vertex and invariant definitions only. The frozen-core
calculation is guarded by main and is not executed again.
"""

import importlib.util
import json
from pathlib import Path

import sympy as s

base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("quartic_vertex", base / "binary-neutral-quartic-contraction.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
record = json.loads((base / "binary-neutral-quartic-contraction.json").read_text())
selected = [tuple(item) for item in record["selected_monomial"]]
matrix = s.Matrix([[item.get(monomial, 0) for item in v.basis] for monomial in selected])

n_color = [v.ad(q, v.neutral, v.neutral) for q in v.neutral[:3]]
integer_color = []
for n in n_color:
    integer_color.append(n.applyfunc(lambda z: s.simplify(z / (s.I*s.sqrt(2)))))
assert all(entry.is_Integer for n in integer_color for entry in n)

force_square = []
force_form = []
for spatial in range(9):
    forms = []
    for a in range(3):
        forms.append(v.pair_form(
            (4*alpha+b, 4*beta+c, int(v.gamma[spatial][alpha, beta]*integer_color[a][b, c]))
            for alpha in range(16)
            for beta in range(16)
            for b in range(4)
            for c in range(4)
            if 4*alpha+b < 4*beta+c and v.gamma[spatial][alpha, beta]*integer_color[a][b, c]
        ))
    # F_ia = i sqrt(2) f_ia, with F_ia = (1/2) eta^T N_ia eta.
    force_form.append(forms)
    force_square.append(v.add(*[(-2, v.wedge(form, form)) for form in forms]))
longitudinal = force_square[8]
transverse = v.add(*[(1, entry) for entry in force_square[:8]])
vectors = [
    matrix.inv()*s.Matrix([form.get(monomial, 0) for monomial in selected])
    for form in (longitudinal, transverse)
]
frozen = s.Matrix([s.sympify(entry["total"]) for entry in record["basis_coefficient"]])
span = s.Matrix.hstack(*vectors)
solution = s.linsolve((span, frozen))


def child_frame_form(spin_matrix, a):
    return v.pair_form(
        (4*alpha+b, 4*beta+c, -int(spin_matrix[alpha, beta]*integer_color[a][b, c]))
        for alpha in range(16)
        for beta in range(16)
        for b in range(3)
        for c in range(3)
        if 4*alpha+b < 4*beta+c and spin_matrix[alpha, beta]*integer_color[a][b, c]
    )


def cross_frame_form(spin_matrix, a):
    return v.pair_form(
        (4*alpha+a, 4*beta+3, int(spin_matrix[alpha, beta]))
        for alpha in range(16)
        for beta in range(16)
        if spin_matrix[alpha, beta]
    )


frame_maps = []
identity = v.np.eye(16, dtype=int)
for r in range(7):
    terms = []
    for spatial in ([8] if r in (0, 1, 3, 4) else range(8)):
        spin_matrix = (identity if r in (0, 3)
                       else v.gamma[8] @ v.gamma[spatial] if r == 6
                       else v.gamma[spatial])
        for a in range(3):
            form = child_frame_form(spin_matrix, a) if r < 3 else cross_frame_form(spin_matrix, a)
            terms.append((1, v.wedge(form, force_form[spatial][a])))
    raw = v.add(*terms)
    # K=i*k and F=i*sqrt(2)*f; -(1/2)[K F]_4=(sqrt(2)/2) k wedge f.
    frame_maps.append(matrix.inv()*s.Matrix([
        s.sqrt(2)*raw.get(monomial, 0)/2 for monomial in selected
    ]))
frame_matrix = s.Matrix.hstack(*frame_maps)
frame_solution = s.linsolve((frame_matrix, frozen))
print(json.dumps({
    "date": "2026-10-25",
    "batch": 96,
    "force_definition": "F_ia = d_(B_i^a) V_F = (1/2) eta^T (Gamma_i tensor ad(q_a)|neutral) eta",
    "generator_normalization": "T_ij=Gamma_i Gamma_j",
    "coefficient": [
        {"basis": label, "longitudinal_force_square": str(a), "transverse_force_square": str(b)}
        for label, a, b in zip(v.labels, *vectors)
    ],
    "frozen_core_in_longitudinal_transverse_span": str(solution),
    "seven_frame_definition": "Qhat_r=epsilon_r f(A_r), epsilon=(-1,-1,-1,1,1,1,1), f(A)=(i/2) eta^T A eta; literal A_r from binary-fermion-frame-basis.md",
    "yukawa_convention": "Globally plus-Yukawa; batch097 label clarification in binary-yukawa-sign-convention.md; coefficient arrays unchanged",
    "constant_quartic_map": "-(1/2) sum_ia [(d_ia Qhat_r) F_ia]_Cl4",
    "seven_frame_map_rank": frame_matrix.rank(),
    "seven_frame_map": [
        {"basis": label, "coded_Q_0_to_Q_6": [str(frame_matrix[row, col]) for col in range(7)]}
        for row, label in enumerate(v.labels)
    ],
    "frozen_core_in_seven_frame_image_before_Gauss": str(frame_solution),
    "previous_frozen_calculation_rerun": False,
}, indent=2))
