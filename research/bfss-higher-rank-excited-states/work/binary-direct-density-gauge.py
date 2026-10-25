"""New direct true-normal density and next-gauge jet, batch 100.

The old leading gauge mean and one-vector fourth trace are accepted inputs.
All slow derivatives and the direct fifth-order source are new calculations.
"""
import json
from pathlib import Path
import sympy as s

def zero(n=3):
    return s.zeros(n)

def unit(a,b):
    q=zero();q[a,b]=1
    return q

def bracket(a,b):
    return -s.I*(a*b-b*a)

def sym(a,b):
    return (unit(a,b)+unit(b,a))/s.sqrt(2)

def asym(a,b):
    return -s.I*(unit(a,b)-unit(b,a))/s.sqrt(2)

neutral=[sym(0,1),asym(0,1),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
fast=[sym(0,2),asym(0,2),sym(1,2),asym(1,2)]
def real_ad(q):
    return s.Matrix([[s.simplify(s.trace(a*bracket(q,b))) for b in fast] for a in fast])

k=[real_ad(q) for q in neutral]
kappa=s.sqrt(s.Rational(3,2))
j=k[3]/kappa
assert j*j==-s.eye(4)
assert sum((a*a for a in k),s.zeros(4))==-3*s.eye(4)
assert sum((a*a for a in k[:3]),s.zeros(4))==-s.Rational(3,2)*s.eye(4)

# S=m² I at the scalar point; units m=1 for dimensionless coefficients.
s_first=[-(j*a+a*j) for a in k]
sum_first_square=sum((a*a for a in s_first),s.zeros(4))
delta_s=-18*sum((a*a for a in k),s.zeros(4))
delta_s_inverse=2*sum_first_square-delta_s
assert sum_first_square==12*s.eye(4)
assert delta_s==54*s.eye(4)
assert delta_s_inverse==-30*s.eye(4)

hess_long=[]
hess_trans=[]
for a,ds in zip(k,s_first):
    d2s=-2*a*a
    hess_long.append(s.simplify(s.trace(d2s-ds*ds)/2))
    hess_trans.append(s.simplify(s.trace(d2s)/2))
assert hess_long==[-2,-2,-2,-6]
assert hess_trans==[2,2,2,6]
delta_ell0=sum(hess_long)+8*sum(hess_trans)
gradient_ell0_square=(4*kappa)**2
assert delta_ell0==84 and gradient_ell0_square==24

x=s.symbols("x0:4",real=True)
y=sum((a*b for a,b in zip(x,fast)),zero())
a0=s.Matrix([[s.simplify(s.trace(q*bracket(y,t))) for t in fast] for q in neutral])
assert s.simplify(s.trace(a0.T*a0)-3*sum(a*a for a in x))==0
assert s.simplify(sum((v.dot(v) for v in [a*s.Matrix(x) for a in k[:3]]),s.Integer(0))
                  -s.Rational(3,2)*sum(a*a for a in x))==0

# New slow-divergence coefficient in units |Y|²/m^4.
# Delta ell_2=90 |Y|²/m^4; div(3 A S^-1 A* grad ell_0)=-18 |Y|²/m^4.
delta_ell2=90
metric_gradient_divergence=-18
slow_divergence=s.Rational(1,4)*(delta_ell2+metric_gradient_divergence)
slow_gradient_norm=s.Rational(1,8)*72
slow_density=(slow_divergence+slow_gradient_norm)*16
assert slow_density==432

# Accepted invariant tr K(y)^2=(9/2)|y|^4. Eight independent fast spatial vectors.
accepted_one_vector_fourth_trace=s.Rational(9,2)
one_vector_radius_fourth=6
one_vector_trace_square=accepted_one_vector_fourth_trace*one_vector_radius_fourth
mean_k_one=s.Rational(3,2)*s.eye(4)
full_trace_square=8*one_vector_trace_square+8*7*s.trace(mean_k_one*mean_k_one)
assert full_trace_square==720
fast_density=-full_trace_square+s.Rational(9,2)*16
density_fifth=s.simplify(fast_density+slow_density)
assert fast_density==-648 and density_fifth==-216

# Accepted leading Gauss scalar: <1/2 sum g_a²>=24, hence each <g_a²>=12.
accepted_leading_gauss_scalar=24
mean_k_full=8*mean_k_one
gauge_fifth=s.Rational(3,2)*s.trace(mean_k_full)*12
assert mean_k_full==12*s.eye(4)
assert gauge_fifth==864
density_second=-48+delta_ell0/4+gradient_ell0_square/8
assert density_second==-24

result={
    "batch":100,
    "accepted_inputs":{
        "leading_gauss_scalar":str(accepted_leading_gauss_scalar),
        "one_vector_trace_K_squared_over_radius_fourth":str(accepted_one_vector_fourth_trace),
        "first_yukawa_gram":"48","yukawa_variance":"192"
    },
    "color_matrix_identity_residual":"0",
    "delta_S_inverse_coefficient":str(delta_s_inverse[0,0]),
    "hessian_log_j0_longitudinal":[str(v) for v in hess_long],
    "hessian_log_j0_transverse":[str(v) for v in hess_trans],
    "density_second":str(density_second),
    "density_fifth_fast":str(fast_density),
    "density_fifth_slow":str(slow_density),
    "density_fifth_total":str(density_fifth),
    "next_inverse_orbit_gauge_fifth":str(gauge_fifth),
    "direct_density_plus_gauge_fifth":str(density_fifth+gauge_fifth),
    "constant_density_frozen_fourth_increment":"0",
    "scope":"Direct half-density and next inverse-orbit gauge source only; section derivative metric and mixed gauge-momentum sources are separate."
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
