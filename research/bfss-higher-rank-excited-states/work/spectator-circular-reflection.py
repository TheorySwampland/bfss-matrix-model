"""Batch-055 reflection reduction of the accepted shear--spin-three tensor.

Run with:
  uv run --with sympy python research/bfss-higher-rank-excited-states/work/spectator-circular-reflection.py

The body below is copied from the successful new exploratory heredoc.
It substitutes into the accepted mixed tensor; it does not rerun the
periodic-cell coefficient calculation. The saved file was not rerun.
"""

import sympy as s
from itertools import product
x,y,z=s.symbols('x y z');d,e,f=s.symbols('d e f', real=True)
polys=[(x**3-3*x*y*y)/2,(3*x*x*y-y**3)/2,s.sqrt(s.Rational(3,20))*x*(4*z*z-x*x-y*y),s.sqrt(s.Rational(3,20))*y*(4*z*z-x*x-y*y),s.sqrt(s.Rational(3,2))*z*(x*x-y*y),s.sqrt(s.Rational(3,2))*2*x*y*z,z*(2*z*z-3*x*x-3*y*y)/s.sqrt(10)]
C=[]
for p in polys:
 C.append([s.Matrix(3,3,lambda j,k:s.diff(p,[x,y,z][i],[x,y,z][j],[x,y,z][k])/6) for i in range(3)])
u=s.symbols('u0:7',real=True);A=[sum((u[k]*C[k][i] for k in range(7)),s.zeros(3)) for i in range(3)]
Q=s.Matrix(3,3,lambda i,j:s.trace(A[i]*A[j]));n=s.trace(Q);S=s.Matrix([[d+e,f,0],[f,d-e,0],[0,0,-2*d]])
V=s.expand(-s.trace(S*S)*n+3*s.trace(S*S*Q)-sum(s.trace(S*A[i])**2 for i in range(3)))
M=(s.hessian(V,u)/2).applyfunc(s.simplify)
print('norm',s.simplify(n))
print('S block even /36mu',M[:4,:4])
print('S block odd /36mu',M[4:,4:])
print('cross zero',M[:4,4:]==s.zeros(4,3))
