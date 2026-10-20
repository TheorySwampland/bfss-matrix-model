"""Batch066: fresh selected cubic commutators for complete geometric row.

Imports Hamiltonian construction but does not invoke an older certificate's
main calculation. Coefficients use QQ(i,sqrt(2),sqrt(3)).
"""
from pathlib import Path
import importlib.util
from collections import defaultdict
import itertools
import time

base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('geometric_engine',base/'late-triangle-bright-column.py')
e=importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)
V={key:val for key,val in e.H1.items() if len(key[1])==2 and all(m<e.CARTAN_START for m in key[1])}
assert all(e.energy(k) for k in V)
R={key:val/e.energy(key) for key,val in V.items()}
RV=defaultdict(lambda:e.ZERO,R)
e.add(RV,V,e.rational(1,2))
RV=e.clean(RV)

J=[[ (e.FIELD.convert(int(e.g[1][i,j]))+e.I*e.FIELD.convert(int(e.g[2][i,j])))/e.SQRT2 for j in range(8)] for i in range(8)]
Jbar=[[ (e.FIELD.convert(int(e.g[1][i,j]))-e.I*e.FIELD.convert(int(e.g[2][i,j])))/e.SQRT2 for j in range(8)] for i in range(8)]
weights=[]
for lam,mu in itertools.product(range(8),repeat=2):
    w=sum((Jbar[lam][nu]*J[mu][nu] for nu in range(8)),e.ZERO)
    if w: weights.append((lam,mu,w))
z={1:e.ONE/e.SQRT2,2:e.I/e.SQRT2}


def selected_key(lam,mu,q,placement):
    bos=(e.mode(1,2,q,False),) if placement==0 else (e.mode(0,1,q,False),)
    fer=(e.mode(0,2,lam), e.mode(0,1,mu,False) if placement==0 else e.mode(1,2,mu,False))
    return (bos,fer)


def source_contract(coefficient):
    result=e.ZERO
    for lam,mu,w in weights:
        for q in (1,2):
            for placement in (0,1):
                result+=w*z[q]*(1 if placement==0 else -1)*coefficient(selected_key(lam,mu,q,placement))
    return -result/(8*e.SQRT2)


def longitudinal_momentum_quadratic(a,w):
    B=defaultdict(lambda:e.ZERO)
    for b,c in e.EDGES:
        delta=e.FIELD.convert(int(a==b)-int(a==c))/(e.ce[b]-e.ce[c])
        e.add(B,e.mul(e.p0[b][c],e.t[w][c][b]),delta)
    return e.clean(B)


if __name__=='__main__':
    start=time.monotonic()
    print('Fresh geometric cubic: V monomials',len(V),'R+V/2 monomials',len(RV),'spin weights',len(weights),flush=True)
    for a,w in itertools.product(range(3),(1,2)):
        B=longitudinal_momentum_quadratic(a,w)
        c=e.I*source_contract(lambda k:e.bracket_coefficient(B.get,R,k,2))
        print('a,w',a+1,w,'<v,i[B,R] source>=',e.output(c),flush=True)
    print('Fresh contraction runtime',round(time.monotonic()-start,3),flush=True)
