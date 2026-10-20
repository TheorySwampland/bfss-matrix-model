"""Exact planar spin-one coupling in an orthonormal spin-three tensor basis.

Preserved from the successful inline SymPy calculation, without rerunning.
The accepted coupling coefficient is input; this script only evaluates its
matrix in the requested harmonic basis and the common-commutant dimensions.

Reproduction:
    uv run --with sympy python \
        research/bfss-higher-rank-excited-states/work/spectator-circular-planar-spin-one.py
"""

import sympy as s
import itertools
x,y,z=s.symbols('x y z'); v=(x,y,z)
p=[x**3-3*x*y*y,3*x*x*y-y**3,x*(4*z*z-x*x-y*y),y*(4*z*z-x*x-y*y),z*(x*x-y*y),2*x*y*z,z*(2*z*z-3*x*x-3*y*y)]
t=[]
for f in p:
 C=s.MutableDenseNDimArray.zeros(3,3,3)
 for i,j,k in itertools.product(range(3),repeat=3): C[i,j,k]=s.diff(f,v[i],v[j],v[k])/6
 n=s.simplify(sum(a*a for a in C._array));print('norm2',n)
 t.append(C/s.sqrt(n))
B=[]
for d,e in [(0,0),(1,1),(0,1)]:
 B.append(s.Matrix(7,7,lambda u,v:s.simplify(sum((t[u][d,j,k]*t[v][e,j,k]+t[u][e,j,k]*t[v][d,j,k])/2 for j,k in itertools.product(range(3),repeat=2)))))
K0=(B[0]+B[1])/2;Kc=(B[0]-B[1])/2;Ks=B[2]
for block in [list(range(4)),list(range(4,7))]:
 for name,A in [('K0',K0),('Kc',Kc),('Ks',Ks)]:print(name,'=',A.extract(block,block))
 print('potential / (4 A²/175)')
 for name,A in [('M0',5*(3*K0-2*s.eye(7))),('Mc',15*Kc),('Ms',15*Ks)]:print(name,'=',A.extract(block,block))
 # commutant nullity
 d=len(block);X=s.Matrix(d,d,s.symbols('X:'+str(d*d))); eq=[]
 for A in [K0,Kc,Ks]:
  Z=A.extract(block,block);eq.extend(list(X*Z-Z*X))
 print('commutant dimension',len(s.linsolve(eq,list(X)).free_symbols))
