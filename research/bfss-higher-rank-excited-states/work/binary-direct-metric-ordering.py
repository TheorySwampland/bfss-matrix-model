"""New Weyl scalar from the already certified direct inverse metric, batch 100."""
from collections import defaultdict
import json
from pathlib import Path
import sympy as s

BASE=Path(__file__).resolve().parent
polynomial=[defaultdict(int) for _ in range(14)]
h=lambda a:a
v=lambda i,a:3+3*i+a


def put(k,bs,ps):
    polynomial[k][(tuple(sorted(bs)),tuple(sorted(ps)))]+=1


for a in range(3):
    for b in range(3):
        put(0,[h(a),h(a)],[h(b),h(b)])
        put(1,[h(a),h(b)],[h(a),h(b)])
        for i in range(8):
            put(2,[h(a),h(a)],[v(i,b),v(i,b)])
            put(3,[h(a),h(b)],[v(i,a),v(i,b)])
            put(4,[v(i,a),v(i,a)],[h(b),h(b)])
            put(5,[v(i,a),v(i,b)],[h(a),h(b)])
            put(6,[h(a),v(i,a)],[h(b),v(i,b)])
            put(7,[h(a),v(i,b)],[h(a),v(i,b)])
            put(8,[h(a),v(i,b)],[v(i,a),h(b)])
            for j in range(8):
                put(9,[v(i,a),v(i,a)],[v(j,b),v(j,b)])
                put(10,[v(i,a),v(i,b)],[v(j,a),v(j,b)])
                put(11,[v(i,a),v(j,a)],[v(i,b),v(j,b)])
                put(12,[v(i,a),v(j,b)],[v(i,a),v(j,b)])
                put(13,[v(i,a),v(j,b)],[v(j,a),v(i,b)])

weights=[]
for poly in polynomial:
    weights.append(sum((4 if bs[0]==bs[1] else 2)*coefficient
                       for (bs,ps),coefficient in poly.items() if bs==ps))
assert weights==[12,24,0,0,0,0,48,144,48,96,192,432,1200,528]
data=json.loads((BASE/"binary-fifth-order-child-metric-exact.json").read_text())
direct=[s.Rational(row[0]) for row in data["coefficient_component"]]
child=sum(w*c for w,c in zip(weights,direct))/2

# n=9 spatial dimensions and m=sqrt(3/2)|C|.
n=s.Integer(9)
kappa2=s.Rational(3,2)
# K_CC=(9/2)m^-3(I-ee^T).
center=s.Rational(9,2)*(-(n-1)*(n-5)*kappa2)
# Contracting the direct mixed symbol's B derivative gives
# (-9-3-3n+15) kappa e/m^4 for each of three child colors.
mixed=3*(-9-3-3*n+15)*(n-5)*kappa2
total=s.simplify(child+center+mixed)
scalar=total/4
assert (child,center,mixed,total,scalar)==(-684,-216,-432,-1332,-333)
output={
    "batch":100,
    "input":"Accepted exact direct component of all14 B^2 p_B^2 invariants; no old physical matrix jet rerun",
    "new_four_derivative_invariant_weight":weights,
    "double_divergence_child":str(child),
    "double_divergence_center":str(center),
    "double_divergence_mixed":str(mixed),
    "double_divergence_total":str(total),
    "weyl_scalar":str(scalar),
    "ordering":"p_a K_ab p_b = OpW(K_ab p_a p_b) + (partial_a partial_b K_ab)/4",
    "scope":"Only the direct scalar-principal ordering; the section compression divergence is separate."
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps(output,indent=2))
