"""Actual remaining mixed-direction connection coefficients, batch 098.

Finite bivariate Gaussian/Sylvester jets retain the moving true normal and
fast fermion frames. Six new configurations determine twenty coefficients.
No preceding slice or coefficient calculation is executed.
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

def coefficient(bsp,bcol,psp,pcol):
    h,u=v.neutral[bcol],v.neutral[pcol]
    hb=v.ad(h,v.fast,v.fast); hp=v.ad(u,v.fast,v.fast)
    nb=kron(gamma[bsp],v.ad(h,v.neutral,v.neutral))
    np_=kron(gamma[psp],v.ad(u,v.neutral,v.neutral))
    kb=[zero(4) for _ in range(9)]; kp=[zero(4) for _ in range(9)]
    kbase=[zero(4) for _ in range(9)]
    kbase[8]=sp(-s.I*j);kb[bsp]=sp(-s.I*hb);kp[psp]=sp(-s.I*hp)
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
    D={(0,0):d0,(1,0):kron(gamma[bsp],hb),(0,1):kron(gamma[psp],hp)}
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
    kappa=s.Rational(1,4) if psp==8 else s.Rational(5,16)
    canonical=g2(-s.I*kappa*comm(nb,np_)/2)
    total=sp(first+second+gauge+even+canonical).applyfunc(s.simplify)


    return [first,second,gauge,even,canonical]


def main():
    import time
    started=time.monotonic()
    basis_spec=importlib.util.spec_from_file_location("connection_basis",base/"binary-linear-connection-basis.py")
    basis_module=importlib.util.module_from_spec(basis_spec)
    basis_spec.loader.exec_module(basis_module)
    fixtures=[
        (8,2,0,0), (8,2,0,2),
        (0,2,8,0), (0,2,8,2),
        (0,2,1,0), (0,2,1,2),
    ]
    old_labels={
        "child_E_Le_I","child_E_Lp_I","child_E_Le_e","child_E_Lp_e",
        "cross_Le_I","cross_Lp_I","cross_Le_e","cross_Lp_e",
    }
    component_labels=["first_static_graph","second_static_graph","gauge_metric_cross",
                      "two_common_Yukawa_insertions","canonical_force_frame"]
    permutation=[16*(i%4)+i//4 for i in range(64)]
    all_basis=[];values=[]
    for number,fixture in enumerate(fixtures,1):
        b=v.np.zeros((9,3),dtype=int);p=v.np.zeros((9,3),dtype=int)
        bsp,bcol,psp,pcol=fixture
        b[bsp,bcol]=1;p[psp,pcol]=1
        labels,raw=basis_module.basis(b,p,v.gamma)
        active=[i for i,label in enumerate(labels) if label not in old_labels]
        matrices=[sp(raw[i][v.np.ix_(permutation,permutation)].tolist())*s.I/2 for i in active]
        all_basis.append(matrices)
        values.append(coefficient(*fixture))
        print(f"New mixed configuration {number}/6 completed in {time.monotonic()-started:.3f}s",flush=True)
    new_labels=[labels[i] for i in active]
    gram=s.zeros(20);rhs=s.zeros(20,5)
    for matrices,columns in zip(all_basis,values):
        for i,a in enumerate(matrices):
            for j,b in enumerate(matrices):
                gram[i,j]+=s.trace(a.H*b)
            for j,b in enumerate(columns):
                rhs[i,j]+=s.trace(a.H*b)
    determinant=s.simplify(gram.det())
    assert determinant!=0
    solved=(gram.inv()*rhs).applyfunc(s.simplify)
    totals=[s.simplify(sum(solved[i,j] for j in range(5))) for i in range(20)]
    # These are the six newly calculated outputs, not rechecks of prior slices.
    for matrices,columns in zip(all_basis,values):
        for j,column in enumerate(columns):
            residual=sp(column-sum((solved[i,j]*matrices[i] for i in range(20)),zero())).applyfunc(s.simplify)
            assert residual==zero(),residual
    result={
        "date":"2026-10-25","batch":98,
        "convention":"Globally plus-Yukawa; literal root28 matrices with f(A)=i eta^T A eta/2; ad(q)=+i sqrt(2) E",
        "new_configuration":[list(item) for item in fixtures],
        "determining_gram_rank":20,"determining_gram_determinant":str(determinant),
        "full_64_by_64_component_residuals":"exactly zero",
        "coefficient":[
            {"basis":label,"component":{name:str(solved[i,j]) for j,name in enumerate(component_labels)},"total":str(totals[i])}
            for i,label in enumerate(new_labels)
        ],
        "inherited_coefficients_not_rerun":{
            label:("1" if label=="child_E_Le_I" else "0") for label in sorted(old_labels)
        },
        "largest_matrix_dimension":64,
        "elapsed_seconds":round(time.monotonic()-started,3),
        "previous_slice_or_coefficient_calculations_rerun":False,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(f"Exact new coefficient rank:20; Gram determinant:{determinant}",flush=True)
    for label,value in zip(new_labels,totals):
        print(label+": "+str(value),flush=True)
    print("All new full-matrix component residuals vanish exactly.",flush=True)


if __name__=="__main__":
    main()
