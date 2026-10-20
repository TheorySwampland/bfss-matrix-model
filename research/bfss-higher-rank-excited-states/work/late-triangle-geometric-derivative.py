"""Fresh selected fixed-variable geometry derivative, batch065."""
from pathlib import Path
import importlib.util
from collections import defaultdict
import itertools

base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('engine',base/'late-triangle-bright-column.py')
e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
J=[[ (e.FIELD.convert(int(e.g[1][i,j]))+e.I*e.FIELD.convert(int(e.g[2][i,j])))/e.SQRT2 for j in range(8)] for i in range(8)]
z={1:e.ONE/e.SQRT2,2:e.I/e.SQRT2}
def conjugate(x):
    return e.FIELD.from_sympy(e.sp.conjugate(e.FIELD.to_sympy(x)))
def key(lam,mu,q,placement):
    bos=(e.mode(1,2,q,False),) if placement==0 else (e.mode(0,1,q,False),)
    fer=(e.mode(0,2,lam), e.mode(0,1,mu,False) if placement==0 else e.mode(1,2,mu,False))
    return (bos,fer)
for a,w in itertools.product(range(3),(1,2)):
    C=defaultdict(lambda:e.ZERO); dV=defaultdict(lambda:e.ZERO)
    for b,c in e.EDGES:
        delta=e.FIELD.convert(int(a==b)-int(a==c))/(e.ce[b]-e.ce[c])
        e.add(C,e.mul(e.t[w][b][c],e.spin[c][b]),delta)
        e.add(dV,e.mul(e.p[w][b][c],e.spin[c][b]),-delta)
    C=e.clean(C); dV=e.clean(dV)
    vals=[]
    for poly in (C,dV):
        M=[[sum((z[q]*(poly.get(key(lam,mu,q,0),e.ZERO)-poly.get(key(lam,mu,q,1),e.ZERO)) for q in z),e.ZERO) for mu in range(8)]for lam in range(8)]
        c=sum((conjugate(J[lam][nu])*M[lam][mu]*J[mu][nu] for lam,mu,nu in itertools.product(range(8),repeat=3)),e.ZERO)*(-e.ONE/(8*e.SQRT2))
        vals.append(c)
    assert vals[1]==e.I*e.rational(3,2)*vals[0]
    print('a,w',a+1,w,'<v,C source>=',e.output(vals[0]),'<v,dV source>=',e.output(vals[1]))
