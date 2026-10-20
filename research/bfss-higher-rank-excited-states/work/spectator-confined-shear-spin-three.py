"""New shear--spin-three spectator calculation.

Run with:
  uv run --with sympy python research/bfss-higher-rank-excited-states/work/spectator-confined-shear-spin-three.py

This file preserves the bodies of four successful exploratory heredoc runs.
Each numbered section below was executed separately. They have been assembled
without another arithmetic run; the original outputs are recorded alongside
this file. Repeated setup intentionally preserves those executed bodies.
"""

# 1. Complete mixed source and its three invariant contractions.
import sympy as s
from itertools import permutations

T=[s.Matrix(3,3,lambda j,k:-s.I*s.LeviCivita(i,j,k)) for i in range(3)]
x,y,u,v,w=s.symbols('x y u v w',real=True);S=s.Matrix([[x,u,v],[u,y,w],[v,w,-x-y]])
SS=[sum((S[i,j]*T[j] for j in range(3)),s.zeros(3)) for i in range(3)]
z=s.symbols('c0:7',real=True);a,b,c,d,e,f,g=z
ct={(0,0,0):a,(0,0,1):b,(0,0,2):c,(0,1,1):d,(0,1,2):e,(1,1,1):f,(1,1,2):g,(0,2,2):-a-d,(1,2,2):-b-f,(2,2,2):-c-g};ct={p:v for k,v in ct.items() for p in permutations(k)}
C=[s.Matrix(3,3,lambda j,k:ct[i,j,k]) for i in range(3)]
def com(a,b):return a*b-b*a
def src(a):return [sum((com(a[j],com(a[j],T[i]))+com(a[j],com(T[j],a[i]))+com(T[j],com(a[j],a[i])) for j in range(3)),s.zeros(3)).applyfunc(s.expand) for i in range(3)]
DS,DC,Dsum=src(SS),src(C),src([a+b for a,b in zip(SS,C)]);D=[(a-b-c).applyfunc(s.expand) for a,b,c in zip(Dsum,DS,DC)]
HD=[sum((com(D[j],com(T[j],T[i]))+com(T[j],com(D[j],T[i]))+com(T[j],com(T[j],D[i])) for j in range(3)),s.zeros(3)) for i in range(3)]
print('H Dsc = 2 Dsc:',all(s.expand(a-b)==0 for h,d in zip(HD,D) for a,b in zip(h,2*d)))
B=s.expand(-sum(s.trace(com(SS[i],SS[j])*com(C[i],C[j]))+s.trace((com(SS[i],C[j])+com(C[i],SS[j]))**2)/2 for i in range(3) for j in range(i+1,3)))
N=s.expand(sum(s.trace(d*d) for d in D));Q=s.Matrix(3,3,lambda i,j:s.trace(C[i]*C[j]));n=s.trace(Q)
J=[s.expand(s.trace(S*S)*n),s.expand(s.trace(S*S*Q)),s.expand(sum(s.trace(S*ci)**2 for ci in C))]
k=s.symbols('k0:3')
for name,p in [('Bsc',B),('Dsc norm square',N)]:
 ans=s.solve(s.Poly(p-sum(ki*ji for ki,ji in zip(k,J)),x,y,u,v,w,*z).coeffs(),k);print(name,ans)

# 2. Effective invariant coefficient and axial magnetic-weight spectrum.
import sympy as sy
from itertools import permutations
T=[sy.Matrix(3,3,lambda j,k:-sy.I*sy.LeviCivita(i,j,k)) for i in range(3)]
x,y,u,v,w=sy.symbols('x y u v w',real=True);S=sy.Matrix([[x,u,v],[u,y,w],[v,w,-x-y]])
SS=[sum((S[i,j]*T[j] for j in range(3)),sy.zeros(3)) for i in range(3)]
z=sy.symbols('c0:7',real=True);c0,c1,c2,c3,c4,c5,c6=z
ct={(0,0,0):c0,(0,0,1):c1,(0,0,2):c2,(0,1,1):c3,(0,1,2):c4,(1,1,1):c5,(1,1,2):c6,(0,2,2):-c0-c3,(1,2,2):-c1-c5,(2,2,2):-c2-c6};ct={p:a for k,a in ct.items() for p in permutations(k)}
C=[sy.Matrix(3,3,lambda j,k:ct[i,j,k]) for i in range(3)]
def com(a,b):return a*b-b*a
def ip(a,b):return sy.expand(sum(sy.trace(ai*bi) for ai,bi in zip(a,b)))
def src(a):return [sum((com(a[j],com(a[j],T[i]))+com(a[j],com(T[j],a[i]))+com(T[j],com(a[j],a[i])) for j in range(3)),sy.zeros(3)).applyfunc(sy.expand) for i in range(3)]
DS,DC,Dsum=src(SS),src(C),src([a+b for a,b in zip(SS,C)]);D=[(a-b-c).applyfunc(sy.expand) for a,b,c in zip(Dsum,DS,DC)]
B=sy.expand(-sum(sy.trace(com(SS[i],SS[j])*com(C[i],C[j]))+sy.trace((com(SS[i],C[j])+com(C[i],SS[j]))**2)/2 for i in range(3) for j in range(i+1,3)))
Q=sy.Matrix(3,3,lambda i,j:sy.trace(C[i]*C[j]));n=sy.trace(Q);N=ip(D,D)
J1=sy.expand(sy.trace(S*S)*n);J2=sy.expand(sy.trace(S*S*Q));h=sy.Matrix([sy.trace(S*ci) for ci in C]);J3=sy.expand((h.T*h)[0]);F=sy.expand(B+15*(J2-J1/3)-N/4)
a,b,c=sy.symbols('A B C');sol=sy.solve(sy.Poly(F-a*J1-b*J2-c*J3,x,y,u,v,w,*z).coeffs(),(a,b,c));print('Invariant coefficients:',sol)
Fa=sy.factor(F.subs({x:1,y:1,u:0,v:0,w:0}));print('Axial unnormalized polynomial:',Fa)
metric=sy.hessian(n,z)/2;M=sy.hessian(Fa,z)/2;A=metric.inv()*M
print('Axial mass-metric coefficients before dividing by shear norm 12:',A.eigenvals())
X,Y,Z=sy.symbols('X Y Z');pol=sy.expand(sum(ct[i,j,k]*[X,Y,Z][i]*[X,Y,Z][j]*[X,Y,Z][k] for i in range(3) for j in range(3) for k in range(3)))
rot=lambda p:sy.expand(X*sy.diff(p,Y)-Y*sy.diff(p,X))
coeff=lambda p:sy.Matrix([p.coeff(X,3),p.coeff(X,2).coeff(Y,1)/3,p.coeff(X,2).coeff(Z,1)/3,p.coeff(X,1).coeff(Y,2)/3,p.coeff(X,1).coeff(Y,1).coeff(Z,1)/6,p.coeff(Y,3),p.coeff(Y,2).coeff(Z,1)/3]);Lsq=-coeff(rot(rot(pol))).jacobian(z)
for m in range(4):
 basis=(Lsq-m*m*sy.eye(7)).nullspace();v0=basis[0];j=next(i for i in range(7) if v0[i]!=0);print('m',m,'coefficient',sy.simplify((A*v0)[j]/v0[j]),'multiplicity',len(basis))
print('commute:',sy.simplify(Lsq*A-A*Lsq)==sy.zeros(7))

# 3. Biaxial mass-one shear spectrum.
import sympy as s
from itertools import permutations
z=s.symbols('c0:7',real=True);a,b,c,d,e,f,g=z
ct={(0,0,0):a,(0,0,1):b,(0,0,2):c,(0,1,1):d,(0,1,2):e,(1,1,1):f,(1,1,2):g,(0,2,2):-a-d,(1,2,2):-b-f,(2,2,2):-c-g};ct={p:v for k,v in ct.items() for p in permutations(k)}
C=[s.Matrix(3,3,lambda j,k:ct[i,j,k]) for i in range(3)];Q=s.Matrix(3,3,lambda i,j:s.trace(C[i]*C[j]));n=s.trace(Q);S=s.diag(1,-1,0)
F=36*s.expand(-s.trace(S*S)*n+3*s.trace(S*S*Q)-sum(s.trace(S*ci)**2 for ci in C));M=s.hessian(F,z)/2;G=s.hessian(n,z)/2
print((G.inv()*M/4).eigenvals())

# 4. Compression to the biaxial positive eigenspace.
import sympy as s
from itertools import permutations
z=s.symbols('c0:7',real=True);a,b,c,d,e,f,g=z
ct={(0,0,0):a,(0,0,1):b,(0,0,2):c,(0,1,1):d,(0,1,2):e,(1,1,1):f,(1,1,2):g,(0,2,2):-a-d,(1,2,2):-b-f,(2,2,2):-c-g};ct={p:v for k,v in ct.items() for p in permutations(k)}
C=[s.Matrix(3,3,lambda j,k:ct[i,j,k]) for i in range(3)];Q=s.Matrix(3,3,lambda i,j:s.trace(C[i]*C[j]));n=s.trace(Q);S=s.diag(s.Rational(1,2),-s.Rational(1,2),0)
F=36*s.expand(-s.trace(S*S)*n+3*s.trace(S*S*Q)-sum(s.trace(S*ci)**2 for ci in C));G=s.hessian(n,z)/2;M=s.hessian(F,z)/2;delta=-3+6*s.sqrt(10)/5
vs=(M-delta*G).nullspace();norms=[s.simplify((v.T*G*v)[0]) for v in vs]
print('basis',vs,'norms',norms)
qsum=s.zeros(3)
for v,nm in zip(vs,norms):qsum+=Q.subs(dict(zip(z,v)))/nm
print('Q sum',qsum.applyfunc(s.simplify))
x,y=s.symbols('x y',real=True);weights=s.symbols('u v',real=True)
vec=sum((w*v/s.sqrt(nm) for w,v,nm in zip(weights,vs,norms)),s.zeros(7,1))
qplane=s.expand((s.Matrix([x,y,0]).T*Q*s.Matrix([x,y,0]))[0]).subs(dict(zip(z,vec)))
R=(s.hessian(qplane,weights)/2).applyfunc(s.simplify)
print('Q(a) restricted',R)
print('trace Q(a)',s.simplify(s.trace(R)))
print('det Q(a)',s.factor(R.det()))
print('trace potential / mu r²:',s.simplify(2*delta+s.Rational(4,35)*s.Symbol('t')*(3*qsum[0,0]-4)))
