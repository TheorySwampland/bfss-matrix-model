"""New quadratic-fast complementary kinetic Weyl scalar, batch 100."""
import importlib.util
import itertools
import json
from pathlib import Path
import numpy as np
import sympy as s

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("cubic_defs_100",BASE/"binary-child-cubic-clifford.py")
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
zero=v.zero
sparse=v.sparse
kron=v.kron
gamma=v.gamma
d0=v.d0
eye=s.eye(64)
p0=sparse((eye-d0)/2)
q0=sparse((eye+d0)/2)
dcolor=[v.ad(q,v.fast,v.fast) for q in v.neutral]
derivatives=[kron(g,d) for g in gamma for d in dcolor]


def sign2(e):
    a=d0*e+e*d0
    return sparse(d0*(-e*e/2+3*a*a/8)-e*a/2)


def sign3(e):
    a=d0*e+e*d0
    return sparse(d0*(3*(a*e*e+e*e*a)/8-5*a*a*a/16)
                  +e*(-e*e/2+3*a*a/8))


lap_p0=-sum((sign2(e) for e in derivatives),zero(64))
direction=derivatives[0] # first transverse child color
p1=-direction/2
lap_p1=-sum(((sign3(direction+e)+sign3(direction-e)-2*sign3(direction))/2
            for e in derivatives),zero(64))
e2prime=sparse(q0*lap_p1*p0-p1*lap_p0*p0+q0*lap_p0*p1)
tangent=q0*p1*p0
uprime_ferm=s.simplify(s.trace(tangent.H*e2prime)/4)
print("fermionic transverse child divergence coefficient",uprime_ferm,flush=True)

# Fermion four-excitation part of the bare vacuum Laplacian.
j_sign=int(s.simplify(v.d0[0,1]/s.I))
creation=zero(64,32)
for alpha in range(16):
    chirality=1 if alpha<8 else -1
    for color in range(4):
        creation[4*alpha+color,2*alpha+color//2]=(1 if color%2==0 else s.I*chirality*j_sign)/s.sqrt(2)


def wedge(a,b):
    result={}
    for ij,x in a.items():
        for kl,y in b.items():
            seq=ij+kl
            if len(set(seq))<4:continue
            sign=(-1)**sum(seq[i]>seq[j] for i in range(4) for j in range(i+1,4))
            key=tuple(sorted(seq))
            result[key]=result.get(key,0)+sign*x*y
    return result


e4={}
norm_by_class=[]
for spatial in range(8):
    for color in range(4):
        matrix=sparse(-creation.T*derivatives[4*spatial+color]*creation/2)
        form={(i,j):s.simplify(matrix[i,j]) for i,j in itertools.combinations(range(32),2) if matrix[i,j]}
        norm=sum(s.conjugate(x)*x for x in form.values())
        norm_by_class.append(s.simplify(norm))
        for key,value in wedge(form,form).items():
            e4[key]=e4.get(key,0)+value
e4={key:s.simplify(value) for key,value in e4.items() if s.simplify(value)}
e4norm=s.simplify(sum(s.conjugate(x)*x for x in e4.values()))
print("fermion Laplacian fourth-chaos norm",e4norm,flush=True)


def omega3(pattern):
    child=[sum((co*v.neutral[c] for i,c,co in pattern if i==a),zero(3)) for a in range(9)]
    k1=[-s.I*v.ad(b,v.fast,v.fast) for b in child]
    l1=sparse(s.Matrix.vstack(*k1))
    lj=[v.l0,l1,zero(36,4),zero(36,4)]
    sj=v.mul(v.transpose(lj),lj)
    sinv=v.power_identity(sj,-1)
    orbit=v.mul(v.mul(lj,sinv),v.transpose(lj))
    pj=[s.eye(36)-orbit[0]]+[-x for x in orbit[1:]]
    gram=[sparse(v.u0.T*x*v.u0) for x in pj]
    tj=v.mul([sparse(x*v.u0) for x in pj],v.power_identity(gram,s.Rational(-1,2)))
    kj=[[v.k0[i],k1[i],zero(4),zero(4)] for i in range(9)]
    hj=[]
    for n in range(4):
        rows=[]
        for i in range(9):
            row=[]
            for j in range(9):
                comm=sum((kj[i][a]*kj[j][n-a]-kj[j][a]*kj[i][n-a]
                          for a in range(n+1)),zero(4))
                row.append((sj[n] if i==j else zero(4))-2*comm)
            rows.append(row)
        hj.append(sparse(s.BlockMatrix(rows).as_explicit()))
    mj=v.mul(v.mul(v.transpose(tj),hj),tj)
    return v.power_identity(mj,s.Rational(1,2))[3]


a4=sparse(v.j_color*dcolor[0]) if hasattr(v,"j_color") else sparse(s.I*v.k0[8]*dcolor[0])
a32=kron(s.eye(8),a4)
lap_omega_prime=-12*a32 # eight canonical center-transverse directions
omega_cross={}
for color,label,multiplicity in [(0,"parallel",1),(1,"orthogonal",2)]:
    cross=omega3([(8,0,1),(0,color,1)])+omega3([(8,0,1),(0,color,-1)])
    scalar=s.simplify(s.trace(a32*cross))
    omega_cross[label]=str(scalar)
    lap_omega_prime+=8*multiplicity*cross
    print("Trace longitudinal frequency times transverse third derivative",label,scalar,flush=True)
eprime=lap_omega_prime+a32
uprime_bos_long=s.simplify(s.trace(a32*eprime)/16-s.Rational(63,16)*s.trace(a32*a32))
uprime_bos_trans=s.Integer(21)
div_u=s.simplify(252+3*uprime_bos_long+24*uprime_bos_trans+24*uprime_ferm)
norm_e_r=s.Integer(909)+e4norm/4
print("boson longitudinal u derivative",uprime_bos_long,"div u",div_u,"<e,R e>",norm_e_r,flush=True)

accepted=json.loads((BASE/"binary-fifth-order-child-metric-exact.json").read_text())
weights=list(map(s.Integer,[12,24,0,0,0,0,48,144,48,96,192,432,1200,528]))
virtual=[s.Rational(row[1])+s.Rational(row[2]) for row in accepted["coefficient_component"]]
child_divdiv=-sum(w*c for w,c in zip(weights,virtual))/2
divdiv=child_divdiv-54-108
weyl_scalar=s.simplify(-divdiv/4+div_u/2-norm_e_r/4)
output={
    "batch":100,
    "fermionic_transverse_child_u_derivative":str(uprime_ferm),
    "fermion_four_excitation_laplacian_norm":str(e4norm),
    "fermion_four_excitation_support":len(e4),
    "frequency_third_jet_pairing":omega_cross,
    "bosonic_longitudinal_child_u_derivative":str(uprime_bos_long),
    "bosonic_transverse_child_u_derivative":str(uprime_bos_trans),
    "center_divergence_u":"252","total_divergence_u":str(div_u),
    "laplacian_boson_energy_weighted_norm":"909",
    "laplacian_total_energy_weighted_norm":str(norm_e_r),
    "accepted_metric_double_divergence_child":str(child_divdiv),
    "metric_double_divergence_center":"-54","metric_double_divergence_mixed":"-108",
    "total_metric_double_divergence":str(divdiv),
    "constant_weyl_scalar":str(weyl_scalar),
    "scope":"Bare quadratic-band complementary kinetic return -D*R D only; no static dressing, direct metric, density, gauge or canonical force term."
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps(output,indent=2),flush=True)
