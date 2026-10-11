"""Exact obstruction to pointwise Gaussian closure after two middle charges.

Run from the research-unit root:
    uv run --no-project --with sympy python work/eight_charge_gaussian_closure.py

The first middle charge has no derivative correction on the holomorphic
rank-two boundary. The second does. This certificate works in a three-color
SU(2) subalgebra with unit cyclic bracket constants, using effective coupling
h. For trace-orthonormal SU(3), h = sqrt(2) g at the same embedded coordinate
triple. Every displayed fermion mode has an embedded color; spectators cannot
alter this coefficient because their symbols vanish at the configuration and
single derivative color traces contain a repeated antisymmetric index.

All algebra is exact over Q(i)[h]. A pure even fermionic Gaussian with exterior
components b0, b2, b4 must satisfy 2 b0 b4 - b2 wedge b2 = 0. A nonzero displayed
coefficient therefore disproves Gaussian closure. It does not exclude finite
Gaussian mixtures or establish a trial-energy value.
"""

import itertools
from collections import defaultdict

from sympy import I, Poly, expand, symbols
bits=list(itertools.product((0,1),repeat=4)); neg=[b for b in bits if sum(b[:3])>=2]; ni={b:i for i,b in enumerate(neg)}
def gamma(i,b):
 if i==8:return b,(-1)**sum(b)
 p=i//2;s=(-1)**sum(b[:p]);t=list(b);t[p]=1-t[p]
 if i%2:s*=I if b[p]==0 else -I
 return tuple(t),s
def C(b):
 s=1
 for i in (7,5,3,1):b,q=gamma(i,b);s*=q
 return b,s

def vector_gamma(v,i,a):
 b,q=gamma(i,v);return {(a,b):q}
def addvec(*vs):
 out=defaultdict(int)
 for v in vs:
  for k,x in v.items():out[k]+=x
 return {k:v for k,v in out.items() if v}
def scale(v,s):return {k:s*x for k,x in v.items() if s*x}
def eps(a,b,c):
 if len({a,b,c})<3:return 0
 return (-1)**sum(x>y for i,x in enumerate((a,b,c)) for y in (a,b,c)[i+1:])
def bracket(x,y):return [sum(eps(a,b,c)*x[a]*y[b] for a in range(3) for b in range(3)) for c in range(3)]
def potential(v,x):
 out=defaultdict(int)
 for i in range(9):
  for j in range(i+1,9):
   b,s=gamma(j,v);b,t=gamma(i,b)
   for a,z in enumerate(bracket(x[i],x[j])):out[a,b]-=s*t*z
 return {k:v for k,v in out.items() if v}
def pd(v,x,ix,ax):
 out=defaultdict(int);unit=[int(a==ax) for a in range(3)]
 for i in range(9):
  for j in range(i+1,9):
   if i!=ix and j!=ix:continue
   br=bracket(unit,x[j]) if i==ix else bracket(x[i],unit)
   b,s=gamma(j,v);b,t=gamma(i,b)
   for a,z in enumerate(br):out[a,b]-=s*t*z
 return {k:v for k,v in out.items() if v}
def cliff(w,state):
 out=defaultdict(int)
 for (a,b),z in w.items():
  if b in ni:
   p=a*8+ni[b];m=1<<p
   for mask,value in state.items():
    if not mask&m:out[mask|m]+=z*value*(-1)**((mask&(m-1)).bit_count())
  else:
   t,s=C(b);p=a*8+ni[t];m=1<<p
   for mask,value in state.items():
    if mask&m:out[mask^m]+=z*s*value*(-1)**((mask&(m-1)).bit_count())
 return {k:v for k,v in out.items() if v}
def stateadd(*vs):return addvec(*vs)
def wedge(a,b):
 out=defaultdict(int)
 for ma,va in a.items():
  for mb,vb in b.items():
   if ma&mb:continue
   sign=(-1)**sum((mb&((1<<p)-1)).bit_count() for p in range(24) if ma&(1<<p))
   out[ma|mb]+=va*vb*sign
 return {k:v for k,v in out.items() if v}
def degree(s,k):return {m:v for m,v in s.items() if m.bit_count()==k}
def state_deriv_boundary(x,ix,ax,g):
 z=[[x[2*i][a]+I*x[2*i+1][a] for a in range(3)] for i in range(3)]
 top0=(0,0,0,0);top1=(0,0,0,1)
 u0=cliff(potential(top0,x),{0:1});u1=cliff(potential(top1,x),{0:1})
 du0=cliff(pd(top0,x,ix,ax),{0:1});du1=cliff(pd(top1,x,ix,ax),{0:1})
 dW=0
 if ix<6:
  dz=[[0]*3 for _ in range(3)];dz[ix//2][ax]=I if ix%2 else 1
  dW=sum(dz[0][a]*bracket(z[1],z[2])[a]+z[0][a]*(bracket(dz[1],z[2])[a]+bracket(z[1],dz[2])[a]) for a in range(3))
 return stateadd({0:-3*I*g*dW},scale(wedge(du0,u1),g*g),scale(wedge(u0,du1),g*g))
def boundary(x,g):
 z=[[x[2*i][a]+I*x[2*i+1][a] for a in range(3)] for i in range(3)]
 W=sum(z[0][a]*bracket(z[1],z[2])[a] for a in range(3))
 u0=cliff(potential((0,0,0,0),x),{0:1});u1=cliff(potential((0,0,0,1),x),{0:1})
 return stateadd({0:-3*I*g*W},scale(wedge(u0,u1),g*g))
def fullsymbol(v,x,g):
 return addvec(scale(potential(v,x),g),*[scale(vector_gamma(v,i,a),I*x[i][a]) for i in range(9) for a in range(3)])
def symbol_deriv(v,x,ix,ax,g):return addvec(scale(pd(v,x,ix,ax),g),scale(vector_gamma(v,ix,ax),I))
def trial(x,g,v1,v2):
 b=boundary(x,g);w1=fullsymbol(v1,x,g);w2=fullsymbol(v2,x,g)
 dB={(i,a):state_deriv_boundary(x,i,a,g) for i in range(9) for a in range(3)}
 correction=stateadd(*[scale(cliff(vector_gamma(v1,i,a),db),-I) for (i,a),db in dB.items()])
 assert not correction,correction
 b1=cliff(w1,b)
 b2=cliff(w2,b1)
 for (i,a),db in dB.items():
  derivative=stateadd(cliff(symbol_deriv(v1,x,i,a,g),b),cliff(w1,db))
  b2=stateadd(b2,scale(cliff(vector_gamma(v2,i,a),derivative),-I))
 crit1=wedge(degree(b1,1),degree(b1,3))
 crit2=stateadd(scale(degree(b2,4),2*b2.get(0,0)),scale(wedge(degree(b2,2),degree(b2,2)),-1))
 return b1,b2,crit1,crit2


def main():
    # Normalize every intermediate coefficient in the exact polynomial ring.
    # This also removes components that cancel algebraically.
    namespace = globals()
    for name in ("addvec", "scale", "cliff", "wedge"):
        original = namespace[name]
        def normalized(*args, _original=original):
            result = {key: expand(value) for key, value in _original(*args).items()}
            return {key: value for key, value in result.items() if value != 0}
        namespace[name] = normalized
    namespace["stateadd"] = namespace["addvec"]

    x = [[0] * 3 for _ in range(9)]
    x[0][0] = x[2][1] = x[4][2] = 1
    h = symbols("h", real=True)
    first, second = (0, 0, 1, 0), (0, 0, 1, 1)
    b1, b2, first_defect, second_defect = trial(x, h, first, second)
    local = cliff(fullsymbol(second, x, h), b1)
    selected_modes = [(2, (1, 1, 0, 0)), (2, (1, 1, 0, 1)),
                      (2, (1, 1, 1, 0)), (2, (1, 1, 1, 1))]
    mask = sum(1 << (8 * color + ni[weight]) for color, weight in selected_modes)
    assert first_defect == {}
    assert b2[0] == -12 * h**2
    assert local[0] == -3 * h**2
    assert second_defect[mask] == 18 * h**6
    assert all(Poly(value, h).domain.is_Exact for value in second_defect.values())
    print("First middle derivative correction: exactly zero")
    print("First odd Gaussian defect: exactly zero")
    print("Second output scalar:", b2[0])
    print("Pointwise-product scalar:", local[0])
    print("Selected four-mode Gaussian defect:", second_defect[mask])
    print("Selected modes (zero-based color, spinor bits):", selected_modes)
    print("Physical SU(3) defect after h=sqrt(2)g: 144*g**6")


if __name__ == "__main__":
    main()
