"""New direct metric-on-section and gauge/Yukawa scalar, batch 100."""
import importlib.util
import json
from pathlib import Path
import sympy as s

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("vertices_100",BASE/"binary-neutral-quartic-contraction.py")
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
sp=s.SparseMatrix
kron=lambda a,b:sp(s.kronecker_product(a,b))
gamma=[sp(g.tolist()) for g in v.gamma]
j=v.j_color
c=(s.eye(64)+kron(gamma[8],j))/2
gauge=[kron(s.eye(16),a) for a in v.a_color]
vertex=[kron(gamma[0],a) for a in v.a_color]
zero=lambda:sp(64,64,{})
rows=[]
for color,label,multiplicity in [(0,"child transverse",24),(3,"center transverse",8)]:
    dc=v.ad(v.neutral[color],v.fast,v.fast)
    rc=j*dc
    t=kron(gamma[0]*gamma[8]/2,rc)
    nfast=kron(gamma[0],dc)
    n=kron(gamma[0],v.ad(v.neutral[color],v.neutral,v.neutral))
    assert c*nfast*c==zero()
    r=[-s.I*sum((dc[a,b]*gauge[a] for a in range(4)),zero()) for b in range(4)]
    wp=[-kron(gamma[8],sum((rc[a,b]*v.a_color[a] for a in range(4)),s.zeros(4))) for b in range(4)]
    # Every scalar trace includes Gaussian covariance 1/2 and neutral trace 1/2.
    r_wp=s.simplify(sum(s.trace(rb.H*c*wb)/4 for rb,wb in zip(r,wp)))
    r_wd=s.simplify(-sum(s.trace(rb.H*c*t*kb)/4 for rb,kb in zip(r,vertex)))
    r_comm=s.simplify(-sum(s.trace(rb.H*c*kb*n)/4 for rb,kb in zip(r,vertex)))
    y_rd=s.simplify(-sum(s.trace(kb.H*c*t*rb)/4 for kb,rb in zip(vertex,r)))
    r_u=s.simplify(-r_wp/2-r_wd/2+r_comm/4)
    coefficient=s.simplify(-2*s.im(r_u)+s.im(y_rd))
    rows.append({
        "direction":label,"multiplicity":multiplicity,
        "R_Wprime":str(r_wp),"R_W_d":str(r_wd),
        "R_common_commutator":str(r_comm),"Y_R_d":str(y_rd),
        "R_u":str(r_u),"mixed_gauge_scalar":str(coefficient)
    })
mixed=sum(s.Rational(row["mixed_gauge_scalar"])*row["multiplicity"] for row in rows)
# The direct bb-metric pairs only transverse derivatives of the bare section.
metric_gram=8*(3*2*1+6*3)
metric_bh=s.Rational(3,2)*metric_gram
assert metric_gram==192 and metric_bh==288
result={"batch":100,"normalization":"single positive static graph; Weyl extraction before evaluation",
        "new_mixed_gauge_contraction":rows,"mixed_gauge_scalar_sum":str(mixed),
        "bare_metric_derivative_contraction":str(metric_gram),"bare_metric_born_huang":str(metric_bh),
        "sum_of_allocated_metric_terms":str(mixed+metric_bh),
        "scope":"Direct metric terms on bare plus first Yukawa static section; excludes density, gauge-square, ordinary static Born-Huang, and complementary derivative return."}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
