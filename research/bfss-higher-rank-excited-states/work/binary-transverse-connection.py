"""Actual same-transverse-direction connection slice, batch 097.

Finite bivariate Gaussian/Sylvester jets retain the moving true normal and
fast fermion frames. Reuses definitions, without running prior coefficients.
"""

import ast
import importlib.util
import json
from pathlib import Path

import sympy as s

base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("vertex",base/"binary-neutral-quartic-contraction.py")
v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
sp=s.MutableSparseMatrix
zero=lambda n=64,m=None:sp.zeros(n,n if m is None else m)
kron=lambda a,b:sp(s.kronecker_product(a,b))
gamma=[sp(g.tolist()) for g in v.gamma]
j=v.j_color
d0=kron(gamma[8],j)
C=sp((s.eye(64)+d0)/2); Ct=C.T
keys=[(0,0),(1,0),(0,1),(1,1)]


def clean(j): return {k:sp(x) for k,x in j.items() if x.nnz()}
def add(*items):
    out={}
    for item in items:
        for k,x in item.items(): out[k]=out[k]+x if k in out else x.copy()
    return clean(out)
def scale(j,c): return clean({k:c*x for k,x in j.items()})
def mul(a,b):
    out={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if i+k<=1 and j+l<=1:
                key=i+k,j+l
                out[key]=out.get(key,zero(x.rows,y.cols))+x*y
    return clean(out)
def tr(a): return {k:sp(x.T) for k,x in a.items()}
def get(j,k,n,m=None): return j.get(k,zero(n,m))
def power(j,a):
    identity={(0,0):sp.eye(j[0,0].rows)}
    error=add(j,scale(identity,-1))
    return add(identity,scale(error,a),scale(mul(error,error),a*(a-1)/2))
def comm(a,b): return a*b-b*a
def g2(a): return sp((a-a.T)/2).applyfunc(s.simplify)

# B_1=q3, p_1=q1. Both are trace-orthonormal color coordinates.
spatial=0
h,u=v.neutral[2],v.neutral[0]
hb=v.ad(h,v.fast,v.fast); hp=v.ad(u,v.fast,v.fast)
nb=kron(gamma[spatial],v.ad(h,v.neutral,v.neutral))
np_=kron(gamma[spatial],v.ad(u,v.neutral,v.neutral))
kb=[zero(4) for _ in range(9)]; kp=[zero(4) for _ in range(9)]
kbase=[zero(4) for _ in range(9)]
kbase[8]=sp(-s.I*j);kb[spatial]=sp(-s.I*hb);kp[spatial]=sp(-s.I*hp)
stack=lambda xs:sp(s.Matrix.vstack(*xs))
L={(0,0):stack(kbase),(1,0):stack(kb),(0,1):stack(kp)}
S=mul(tr(L),L); Sinv=power(S,-1)
P=add({(0,0):sp.eye(36)},scale(mul(mul(L,Sinv),tr(L)),-1))
U=sp(36,32,{(i,i):1 for i in range(32)})
T=mul(mul(P,{(0,0):U}),power(mul(mul({(0,0):U.T},P),{(0,0):U}),-s.Rational(1,2)))
ki=[{k:sp(x[4*i:4*i+4,:]) for k,x in L.items()} for i in range(9)]
H={k:kron(s.eye(9),x) for k,x in S.items()}
for i in range(9):
    for z in range(9):
        bracket=add(mul(ki[i],ki[z]),scale(mul(ki[z],ki[i]),-1))
        for degree,x in bracket.items():
            H.setdefault(degree,zero(36))
            for (a,b),val in x.todok().items(): H[degree][4*i+a,4*z+b]-=2*val
Omega=power(mul(mul(tr(T),clean(H)),T),s.Rational(1,2))
D={(0,0):d0,(1,0):kron(gamma[spatial],hb),(0,1):kron(gamma[spatial],hp)}
Dsq=mul(D,D)
absolute=power(Dsq,s.Rational(1,2))
sign=mul(D,power(Dsq,-s.Rational(1,2)))
bridge=scale(add({(0,0):sp.eye(64)},mul(sign,{(0,0):d0})),s.Rational(1,2))
O=mul(bridge,power(mul(tr(bridge),bridge),-s.Rational(1,2)))
energy=mul(mul(tr(O),absolute),O)
dtilde=mul(mul(tr(O),D),O)

raw_vertex=[kron(gamma[i],a) for i in range(9) for a in v.a_color]
K={}
for degree in keys:
    K[degree]=[zero() for _ in range(32)]
    for (row,mu),value in get(T,degree,36,32).todok().items():
        K[degree][mu]+=value*raw_vertex[row]
Krot={degree:[zero() for _ in range(32)] for degree in keys}
for od,om in O.items():
    for kd,columns in K.items():
        degree=od[0]+kd[0],od[1]+kd[1]
        if degree in Krot:
            for mu in range(32): Krot[degree][mu]+=om.T*columns[mu]
K=Krot


def act(degree,columns):
    om=get(Omega,degree,32); en=get(energy,degree,64)
    n=nb if degree==(1,0) else np_ if degree==(0,1) else zero()
    out=[en*x-x*n for x in columns]
    for (mu,nu),value in om.todok().items(): out[mu]+=value*columns[nu]
    return out


Z={(0,0):[x/2 for x in K[0,0]]}
for degree in [(1,0),(0,1)]:
    ec=act(degree,Z[0,0])
    Z[degree]=[(x-y)/2 for x,y in zip(K[degree],ec)]
ebp=act((1,0),Z[0,1]); epb=act((0,1),Z[1,0]); emix=act((1,1),Z[0,0])
Z[1,1]=[(a-b-c-d)/2 for a,b,c,d in zip(K[1,1],ebp,epb,emix)]
ob,op,obp=[get(O,k,64) for k in [(1,0),(0,1),(1,1)]]
tb,tp,tbp=[get(T,k,36,32) for k in [(1,0),(0,1),(1,1)]]
tf0=op; tf1=obp+ob.T*op
omega1=U.T*tbp+tb.T*tp
omb,omp,ombp=[get(Omega,k,32) for k in [(1,0),(0,1),(1,1)]]
cy0=sp.eye(32)/2;cy1=-omb/2

# First-graph covariant Berry derivative, including both moving frames.
first_raw=zero()
normal=[zero() for _ in range(32)]
for (mu,nu),value in omega1.todok().items(): normal[mu]+=value*Z[0,0][nu]
for mu in range(32):
    z0,zb,zp,zbp=[Z[k][mu] for k in keys]
    first_raw+=(z0.H*C*(zbp+normal[mu])+zb.H*C*zp)/2
    first_raw+=z0.H*C*tf1*C*z0/2
for (mu,nu),value in cy1.todok().items():
    first_raw+=value*Z[0,0][mu].H*C*Z[0,1][nu]

G0=[kron(s.eye(16),a) for a in v.a_color]
Gb=[ob.T*g for g in G0]
si1=get(Sinv,(1,0),4)


def boson_pair(weight,kleft,zright):
    out=zero()
    for (mu,nu),value in weight.todok().items():
        out-=value*(kleft[mu].T*C*zright[nu]).H
    return out


def fermion_pair(cy,zleft,t,kright,sa=None,ga=None,gb=None):
    out=zero()
    for (mu,nu),value in cy.todok().items():
        out+=value*zleft[mu].H*C*t*Ct*kright[nu]
    if sa is not None:
        for (a,b),value in sa.todok().items():
            out-=value*ga[a].H*C*t*Ct*gb[b]/2
    return out


w0=omp/4
w1=(ombp-omb*omp-omp*omb)/4
m0=boson_pair(w0,K[0,0],Z[0,0])
m1=boson_pair(w1,K[0,0],Z[0,0])+boson_pair(w0,K[1,0],Z[0,0])+boson_pair(w0,K[0,0],Z[1,0])
m0+=fermion_pair(cy0,Z[0,0],tf0,K[0,0],sp.eye(4),G0,G0)
m1+=fermion_pair(cy1,Z[0,0],tf0,K[0,0])
m1+=fermion_pair(cy0,Z[1,0],tf0,K[0,0])
m1+=fermion_pair(cy0,Z[0,0],tf1,K[0,0],sp.eye(4),G0,G0)
m1+=fermion_pair(cy0,Z[0,0],tf0,K[1,0])
for (a,b),value in si1.todok().items(): m1-=value*G0[a].H*C*tf0*Ct*G0[b]/2
for a in range(4): m1-=(Gb[a].H*C*tf0*Ct*G0[a]+G0[a].H*C*tf0*Ct*Gb[a])/2
# First perturbation of the fast two-excitation energy.
te=comm(get(dtilde,(1,0),64),tf0)
me=boson_pair((omb*omp+omp*omb)/4,K[0,0],Z[0,0])
me+=fermion_pair(cy0,Z[0,0],te,K[0,0],sp.eye(4),G0,G0)
second_raw=-m1/2+me/4+comm(m0,nb)/4

# Actual gauge-metric source and its first child jet.
lp0=sum((kp[i]*U[4*i:4*i+4,:] for i in range(9)),zero(4,32))
lpb=sum((kp[i]*tb[4*i:4*i+4,:] for i in range(9)),zero(4,32))
cg0=[zero() for _ in range(32)];cgb=[zero() for _ in range(32)]
for (a,mu),value in lp0.todok().items():
    cg0[mu]-=2*value*G0[a];cgb[mu]-=2*value*Gb[a]
for (a,mu),value in (lpb+si1*lp0).todok().items(): cgb[mu]-=2*value*G0[a]
gauge=zero()
for mu in range(32):
    gauge-=(cgb[mu].H*C*Z[0,0][mu]+cg0[mu].H*C*Z[1,0][mu]
            +Z[1,0][mu].H*C*cg0[mu]+Z[0,0][mu].H*C*cgb[mu])/2
for (mu,nu),value in cy1.todok().items():
    gauge-=value*(cg0[mu].H*C*Z[0,0][nu]+Z[0,0][mu].H*C*cg0[nu])

first=g2(-s.I*(first_raw-first_raw.H)/2)
second=g2(-s.I*(second_raw-second_raw.H))
gauge=g2(gauge)
even=g2(-s.I*comm(nb,np_)/8)
canonical=g2(-5*s.I*comm(nb,np_)/32)
total=sp(first+second+gauge+even+canonical).applyfunc(s.simplify)

# Complete four-tensor same-transverse-direction target.
ec=sp(v.ad(v.neutral[1],v.neutral,v.neutral)/(s.I*s.sqrt(2)))
xc=zero(4);xc[1,3],xc[3,1]=1,-1
basis=[kron(s.eye(16),ec)*s.I/2,kron(gamma[8],ec)*s.I/2,
       kron(s.eye(16),xc)*s.I/2,kron(gamma[8],xc)*s.I/2]
labels=["J dot L_perp","J_chiral dot L_perp","cross I","cross Gamma_e"]
gram=s.Matrix([[s.trace(a.H*b) for b in basis] for a in basis])
def expand(matrix):
    coeff=[s.simplify(x) for x in gram.inv()*s.Matrix([s.trace(a.H*matrix) for a in basis])]
    residual=sp(matrix-sum((x*b for x,b in zip(coeff,basis)),zero())).applyfunc(s.simplify)
    assert residual==zero(),residual
    return [str(x) for x in coeff]
records={name:expand(matrix) for name,matrix in [
    ("first_static_graph",first),("second_static_graph",second),("gauge_metric_cross",gauge),
    ("static_geometric_sum",first+second+gauge),("two_common_Yukawa_insertions",even),
    ("canonical_force_frame",canonical),("sum",total)]}
print(json.dumps({"date":"2026-10-25","batch":97,
    "slice":"B_1=q3,p_1=q1; all other child components zero",
    "convention":"globally plus-Yukawa matrices; ad(q)=+i sqrt(2) E(q); J=f(E)",
    "basis":labels,"coefficient_in_m^-5":records,
    "normal_connection_retained":True,"all_full_neutral_matrix_residuals":0,
    "previous_coefficient_calculations_rerun":False},indent=2))
