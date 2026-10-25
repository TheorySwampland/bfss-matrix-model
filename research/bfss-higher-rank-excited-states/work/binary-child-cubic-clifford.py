"""Actual cubic-child neutral bilinear from new third static jets, batch 099.

The cubic comparison module is imported for its proved basis only; none of its
coefficient calculations runs. All fast coefficients below are newly evaluated.
"""
import importlib.util
import json
import time
from pathlib import Path

import numpy as np
import sympy as s

BASE = Path(__file__).resolve().parent
ORDER = 3


def sparse(a):
    return s.MutableSparseMatrix(a)


def zero(n, m=None):
    return s.MutableSparseMatrix(n, n if m is None else m, {})


def kron(a, b):
    return sparse(s.kronecker_product(a, b))


def const(a):
    return [sparse(a)] + [zero(a.rows, a.cols) for _ in range(ORDER)]


def mul(a, b):
    return [sum((a[k] * b[n-k] for k in range(n+1)),
                zero(a[0].rows, b[0].cols)) for n in range(ORDER+1)]


def transpose(a):
    return [x.T for x in a]


def power_identity(a, exponent):
    """Binomial matrix series about identity, no commuting-jet assumption."""
    n = a[0].rows
    assert a[0] == s.eye(n)
    delta = [zero(n)] + a[1:]
    result = const(s.eye(n))
    term = const(s.eye(n))
    for k in range(1, ORDER+1):
        term = mul(term, delta)
        result = [x + s.binomial(exponent, k)*y for x, y in zip(result, term)]
    return [sparse(x) for x in result]


def unit(a, b):
    m = zero(3)
    m[a, b] = 1
    return m


def sym(a, b):
    return (unit(a,b)+unit(b,a))/s.sqrt(2)


def asym(a, b):
    return -s.I*(unit(a,b)-unit(b,a))/s.sqrt(2)


def ad(g, target, source):
    return sparse([[s.simplify(s.trace(a*(g*b-b*g))) for b in source] for a in target])


local = [s.eye(2), s.Matrix([[0,1],[1,0]]), s.diag(1,-1), s.Matrix([[0,1],[-1,0]])]
triples = [(0,0,3),(0,3,1),(1,3,2),(2,3,2),(3,0,2),(3,1,1),(3,2,1)]
gamma = [kron(local[3],kron(kron(local[a],local[b]),local[c])) for a,b,c in triples]
gamma += [kron(local[1],s.eye(8)),kron(local[2],s.eye(8))]
neutral = [sym(0,1),asym(0,1),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
fast = [sym(0,2),asym(0,2),sym(1,2),asym(1,2)]
acol = [ad(t,fast,neutral) for t in fast]
gauge = [kron(s.eye(16),a) for a in acol]
vertices = [[kron(g,a) for a in acol] for g in gamma]
center = neutral[3]/s.sqrt(s.Rational(3,2))
k0 = [zero(4) for _ in range(8)]+[-s.I*ad(center,fast,fast)]
l0 = sparse(s.Matrix.vstack(*k0))
u0 = sparse(s.Matrix.vstack(s.eye(32),s.zeros(4,32)))
d0 = sum((kron(g,s.I*k) for g,k in zip(gamma,k0)),zero(64))


def mode_action(matrix, columns):
    out = [zero(64) for _ in range(32)]
    for (r,c), value in matrix.todok().items():
        out[r] += value*columns[c]
    return out


def normal_vertex(t):
    out = [zero(64) for _ in range(32)]
    for (r,c),value in t.todok().items():
        out[c] += value*vertices[r//4][r%4]
    return out


def actual_static(b):
    # b is integral and the physical child coordinates are sqrt(2)*b.
    child = [sum((s.sqrt(2)*int(b[i,a])*neutral[a] for a in range(3)),zero(3))
             for i in range(9)]
    k1 = [-s.I*ad(x,fast,fast) for x in child]
    l1 = sparse(s.Matrix.vstack(*k1))
    lj = [l0,l1,zero(36,4),zero(36,4)]
    sj = mul(transpose(lj),lj)
    sinv = power_identity(sj,-1)
    orbit = mul(mul(lj,sinv),transpose(lj))
    pj = [s.eye(36)-orbit[0]]+[-x for x in orbit[1:]]
    gram = [sparse(u0.T*x*u0) for x in pj]
    tj = mul([sparse(x*u0) for x in pj],power_identity(gram,s.Rational(-1,2)))
    kj = [[k0[i],k1[i],zero(4),zero(4)] for i in range(9)]
    hj = []
    for n in range(4):
        rows=[]
        for i in range(9):
            row=[]
            for j in range(9):
                comm = sum((kj[i][a]*kj[j][n-a]-kj[j][a]*kj[i][n-a]
                            for a in range(n+1)),zero(4))
                row.append((sj[n] if i==j else zero(4))-2*comm)
            rows.append(row)
        hj.append(sparse(s.BlockMatrix(rows).as_explicit()))
    mj = mul(mul(transpose(tj),hj),tj)
    omega = power_identity(mj,s.Rational(1,2))
    rj = power_identity(mj,s.Rational(-1,4))
    d1 = sum((kron(g,s.I*k) for g,k in zip(gamma,k1)),zero(64))
    dj = [d0,d1,zero(64),zero(64)]
    d2j = mul(dj,dj)
    absj = power_identity(d2j,s.Rational(1,2))
    signj = mul(dj,power_identity(d2j,s.Rational(-1,2)))
    cj = [(s.eye(64)+signj[0])/2]+[x/2 for x in signj[1:]]
    nj = sum((kron(g,ad(x,neutral,neutral)) for g,x in zip(gamma,child)),zero(64))
    vj = [normal_vertex(t) for t in tj]
    wj = []
    for n in range(4):
        terms = [mode_action(rj[a],vj[n-a]) for a in range(n+1)]
        wj.append([sum((term[i] for term in terms),zero(64))/s.sqrt(2) for i in range(32)])

    def ej(n, columns):
        orbital = mode_action(omega[n],columns)
        return [o+absj[n]*v-(v*nj if n==1 else zero(64)) for o,v in zip(orbital,columns)]

    zj = []
    for n in range(4):
        value=[x.copy() for x in wj[n]]
        for a in range(1,n+1):
            part=ej(a,zj[n-a])
            value=[x-y for x,y in zip(value,part)]
        zj.append([sparse(x/2) for x in value])
    product=zero(64)
    for a in range(4):
        for c in range(4-a):
            d=3-a-c
            for w,z in zip(wj[a],zj[d]):
                product += w.H*cj[c]*z
    yuk = sparse(-(product+product.H)/2)
    gau = zero(64)
    for a in range(4):
        for bcol in range(4):
            for j in range(4):
                if sinv[j][a,bcol]:
                    gau += sinv[j][a,bcol]*gauge[a].H*cj[3-j]*gauge[bcol]/2
    # Returned M multiplies eta^T M eta; divide by 2i to express
    # s sqrt(2) f(A) at physical B=sqrt(2)*b in the integral cubic basis.
    result=[]
    for matrix in (yuk,gau):
        matrix=sparse((matrix-matrix.T)/2).applyfunc(s.simplify)
        result.append(sparse(matrix/(2*s.I)).applyfunc(s.simplify))
    return result


def load_basis():
    spec=importlib.util.spec_from_file_location("cubic_basis_099",BASE/"binary-cubic-partner-comparison.py")
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fixture(items):
    b=np.zeros((9,3),dtype=np.int64)
    for i,a,value in items:
        b[i,a]=value
    return b


def main():
    start=time.monotonic()
    basis_module=load_basis()
    gn=np.array([np.array(g.tolist(),dtype=np.int64) for g in gamma])
    # Sparse samples span all 36 cubic tensors; two different h:v ratios
    # distinguish invariant factors with the same spin/color support.
    samples=[
        fixture([(8,0,1)]),
        fixture([(0,0,1)]),
        fixture([(8,0,1),(0,0,1),(0,1,1)]),
        fixture([(8,0,2),(0,0,1),(0,1,1)]),
        fixture([(8,0,1),(0,1,1),(1,2,1)]),
        fixture([(8,0,1),(0,0,1),(0,1,1),(1,2,1)]),
        fixture([(0,0,1),(1,1,1),(2,2,1)]),
        fixture([(0,0,1),(0,1,1),(1,1,1),(2,2,2)]),
    ]
    perm=[16*a+alpha for alpha in range(16) for a in range(4)]
    bases=[]
    for b in samples:
        labels,array=basis_module.cubic_basis(b,gn)
        bases.append([sparse(m[np.ix_(perm,perm)].tolist()) for m in array])
    gram=s.zeros(36)
    for matrices in bases:
        for i in range(36):
            for j in range(i,36):
                value=sum(x*matrices[j][a,c] for (a,c),x in matrices[i].todok().items())
                gram[i,j]+=value
                if i!=j:
                    gram[j,i]+=value
    rank=gram.rank()
    print("Cubic sample Gram rank:",rank,flush=True)
    assert rank==36
    inverse=gram.inv()
    vectors=[s.zeros(36,1) for _ in range(3)]
    records=[]
    for index,(b,matrices) in enumerate(zip(samples,bases)):
        yuk,gau=actual_static(b)
        q=sum(np.outer(x,x) for x in b)
        trace=int(np.trace(q))
        grad=np.array([2*(trace*x-q@x) for x in b])
        force=zero(64)
        for i in range(9):
            weight=s.Rational(1,4) if i==8 else s.Rational(5,16)
            for a in range(3):
                cross=basis_module.cc(np.kron(basis_module.cross_matrix(np.eye(3,dtype=np.int64)[a]),gn[i]))
                force+=weight*int(grad[i,a])*sparse(cross[np.ix_(perm,perm)].tolist())
        for vector,matrix in zip(vectors,(yuk,gau,force)):
            for j,base in enumerate(matrices):
                vector[j]+=sum(x*matrix[a,c] for (a,c),x in base.todok().items())
        records.append((yuk,gau,force))
        print("Completed new cubic sample",index+1,"/",len(samples),flush=True)
    coeff=[inverse*v for v in vectors]
    for matrices,actual in zip(bases,records):
        for column,matrix in zip(coeff,actual):
            residual=matrix-sum((c*b for c,b in zip(column,matrices)),zero(64))
            assert residual==zero(64),residual
    total=sum(coeff,s.zeros(36,1))
    rows=[{"basis":label,"static_yukawa":str(a),"direct_gauge":str(b),
           "canonical_scalar_force":str(c),"total":str(d)}
          for label,a,b,c,d in zip(labels,*coeff,total)]
    result={"batch":99,"physical_coordinate":"B=sqrt(2)*integer_fixture",
            "normalization":"V3=s sqrt(2) f(A), f(A)=i eta^T A eta/2; s=+1",
            "sample":[b.tolist() for b in samples],"basis_rank":rank,
            "gram_determinant":str(gram.det()),"full_matrix_residual":"0",
            "coefficient":rows,"elapsed_seconds":time.monotonic()-start}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)


if __name__=="__main__":
    main()
