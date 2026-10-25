"""Assemble completed scalar records once; no physical coefficient is rerun."""
import json
from pathlib import Path
import sympy as s

BASE=Path(__file__).resolve().parent
sources=[
("frozen_WGU","binary-frozen-scalar-contraction.json","complete_frozen_WGU_scalar"),
("direct_density","binary-direct-density-gauge.json","density_fifth_total"),
("next_gauge_square","binary-direct-density-gauge.json","next_inverse_orbit_gauge_fifth"),
("ordinary_WG_Born_Huang","binary-static-born-huang-scalar.json","complete_ordinary_WG_Born_Huang_scalar"),
("bare_metric_section_form","binary-direct-section-metric.json","bare_metric_born_huang"),
("metric_compression_divergence","binary-metric-compression-divergence.json","compression_scalar_correction"),
("mixed_gauge_Weyl_scalar","binary-direct-section-metric.json","mixed_gauge_scalar_sum"),
("direct_metric_Weyl_scalar","binary-direct-metric-ordering.json","weyl_scalar"),
("quadratic_kinetic_Weyl_scalar","binary-quadratic-kinetic-scalar.json","constant_weyl_scalar"),
]
rows=[]
for label,file,key in sources:
    record=json.loads((BASE/file).read_text())
    value=s.Rational(record[key])
    rows.append({"source":label,"coefficient":str(value),"record":file,"key":key})
accepted=[
    {"source":"ordinary_quartic_Born_Huang","coefficient":"-315/2",
     "record":"binary-quartic-mixed-scalar.json","key":"born_huang_sum"},
    {"source":"canonical_force_frame","coefficient":"66",
     "record":"binary-fast-quartic-return.json","key":"canonical_force_frame_scalar_contribution"},
]
total=sum((s.Rational(r["coefficient"]) for r in rows+accepted),s.Integer(0))
result={"batch":100,"representative":"single positive-Gram true-normal Cartesian Weyl scalar",
        "new_source":rows,"accepted_input":accepted,
        "leading_density_frozen_increment":"0",
        "constant_c0":str(total),
        "nonconstant_child_residual":"(|grad U|^2 + grad U dot grad V_F)/4",
        "scope":"Complete specified scalar and child-multiplier class; other center/differential monomials and full O(R^-5) remainder remain separate."}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
