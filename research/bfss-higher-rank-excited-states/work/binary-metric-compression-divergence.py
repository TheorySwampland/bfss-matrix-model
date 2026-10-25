"""New metric-compression divergence at the binary scalar base, batch 100."""
import json
from pathlib import Path
import sympy as s

def unit(a,b):
    q=s.zeros(3);q[a,b]=1
    return q

def sym(a,b):
    return (unit(a,b)+unit(b,a))/s.sqrt(2)

def asym(a,b):
    return -s.I*(unit(a,b)-unit(b,a))/s.sqrt(2)

def bracket(a,b):
    return -s.I*(a*b-b*a)

fast=[sym(0,2),asym(0,2),sym(1,2),asym(1,2)]
neutral=[sym(0,1),asym(0,1),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
def real_ad(q):
    return s.Matrix([[s.simplify(s.trace(a*bracket(q,b))) for b in fast] for a in fast])

k=[real_ad(q) for q in neutral]
j=k[3]/s.sqrt(s.Rational(3,2))
symm=lambda a:(a+a.T)/2
shape=0
same=0
unequal=0
records=[]
for c,kc in enumerate(k):
    for d,kd in enumerate(k):
        # Unit mass, one transverse spatial direction.
        fprime=3*symm(kc.T*kd*j*kc)
        omega_long=-j*kd
        shape_pair=s.simplify(s.trace(fprime*omega_long))
        # Same transverse spatial index: S_ab term in Omega_ab.
        fab=3*symm(kc.T*kd)
        omega_same=-(kc*kd+kd*kc)/2
        same_pair=s.simplify(s.trace(fab*omega_same))
        # Unequal spatial indices: trace of the off-diagonal F and Omega blocks.
        unequal_pair=s.simplify(3*s.trace(kc.T*kd*(kc*kd-kd*kc)))
        shape+=shape_pair
        same+=same_pair
        unequal+=unequal_pair
        records.append({"color_a":c,"color_b":d,"shape_trace":str(shape_pair),
                        "same_spatial_frequency_trace":str(same_pair),
                        "unequal_spatial_magnetic_trace":str(unequal_pair)})
assert (shape,same,unequal)==(-72,90,36)
shape_total=8*shape
same_total=8*same
unequal_total=8*7*unequal
div_shape=-shape_total/4
div_same=-same_total/4
div_unequal=-unequal_total/4
divergence=div_shape+div_same+div_unequal
correction=-divergence/2
assert (div_shape,div_same,div_unequal,divergence,correction)==(144,-180,-504,-540,270)
result={"batch":100,"physical_source":"-1/2 div <I,delta_G_ab nabla_b I>",
        "mass_convention":"all displayed coefficients multiply m^-5",
        "new_color_trace":[{"sector":"normal shape","one_spatial_sum":str(shape)},
                           {"sector":"same transverse frequency","one_spatial_sum":str(same)},
                           {"sector":"unequal transverse magnetic","one_ordered_pair_sum":str(unequal)}],
        "color_pair":records,
        "divergence_shape":str(div_shape),"divergence_same_spatial":str(div_same),
        "divergence_unequal_spatial":str(div_unequal),
        "divergence_total":str(divergence),"compression_scalar_correction":str(correction),
        "leading_scalar_density_first_jet_complement":"0; leading density is fiberconstant S0(b)",
        "scope":"Compression divergence only. Does not recompute the bare metric Born-Huang term or include the slow Weyl lower term."}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({key:value for key,value in result.items() if key!="color_pair"},indent=2))
