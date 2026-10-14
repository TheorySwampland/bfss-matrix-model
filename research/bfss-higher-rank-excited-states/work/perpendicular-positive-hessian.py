import sympy as S
from itertools import permutations
T=[S.Matrix(3,3,lambda j,k:-S.I*S.LeviCivita(i,j,k)) for i in range(3)]
zero=S.zeros(3)
T4=T+[zero]
com=lambda a,b:a*b-b*a
simp=lambda x:x.applyfunc(S.expand)
inner=lambda A,B:S.expand(sum(S.trace(x*y) for x,y in zip(A,B)))
def source(A):
 return [simp(sum((com(A[j],com(A[j],T4[i]))+com(A[j],com(T4[j],A[i]))+com(T4[j],com(A[j],A[i])) for j in range(4)),S.zeros(3))) for i in range(4)]
def crosssource(A,B):
 dc=source([x+y for x,y in zip(A,B)]); da=source(A);db=source(B)
 return [simp(x-y-z) for x,y,z in zip(dc,da,db)]
def barecross(A,B):
 return S.expand(-sum(S.trace(com(A[i],A[j])*com(B[i],B[j]))+S.trace((com(A[i],B[j])+com(B[i],A[j]))**2)/2 for i in range(4) for j in range(i+1,4)))
x=S.symbols('alpha beta gamma delta eps zeta eta',real=True)
a,b,c,d,e,f,g=x
vv={(0,0,0):a,(0,0,1):b,(0,0,2):c,(0,1,1):d,(0,1,2):e,(1,1,1):f,(1,1,2):g,(0,2,2):-a-d,(1,2,2):-b-f,(2,2,2):-c-g}
Ct={kk:v for kk0,v in vv.items() for kk in permutations(kk0)}
C=[S.Matrix(3,3,lambda j,k:Ct[(i,j,k)]) for i in range(3)]+[zero]
v=S.symbols('v0:3',real=True)
A=[S.Matrix(3,3,lambda j,k:int(i==j)*v[k]+int(i==k)*v[j]-S.Rational(2,3)*int(j==k)*v[i]) for i in range(3)]+[zero]
DA=source(A)
print('Daa coefficient matrix',S.Matrix(3,3,lambda i,j:S.expand(S.trace(DA[i]*T[j])/2)))
for B,name in [(S.diag(1,-1,0),'biaxial'),(S.diag(1,1,-2),'axial')]:
 B4=[zero,zero,zero,B];B0=B**2-S.trace(B**2)*S.eye(3)/3;nB=S.trace(B**2)
 for p,par,pname in [(C,x,'c'),(A,v,'a')]:
  DP=source(p);Dcross=crosssource(p,B4);nP=inner(p,p);bare=barecross(p,B4)
  pp=S.Matrix(3,3,lambda i,j:S.expand(S.trace(DP[i]*T[j])/2));ppr=2*S.trace(B0*pp)
  nd=inner(Dcross,Dcross)
  if pname=='c':eff=S.expand(S.Rational(2,5)*bare+nd/20-nB*nP/5-S.Rational(3,5)*ppr)
  else:eff=S.expand(S.Rational(4,15)*bare-nd/27-S.Rational(4,15)*nB*nP-S.Rational(14,75)*ppr)
  metric=S.hessian(nP,par)/2;hess=S.hessian(eff,par)
  print(name,pname,'bare',bare,'Dcrossnorm',nd,'shearpair',ppr)
  print(name,pname,'eff / mu',eff)
  print(name,pname,'Hessian / mu mass-normalized B', (metric.inv()*hess/nB).eigenvals())
  if pname=='a':print('Dab pairing',S.Matrix([S.trace(t*Dcross[3]) for t in T]))
B=S.diag(1,-1,0);B4=[zero,zero,zero,B]
qq=S.Matrix(3,3,lambda i,j:S.trace(C[i]*C[j]));hh=S.Matrix([S.trace(ci*B) for ci in C[:3]])
alpha,beta=S.symbols('coef1 coef2')
expr=S.expand(barecross(C,B4)+(hh.T*hh)[0]-alpha*S.trace(B**2)*inner(C,C)-beta*S.trace(B**2*qq))
sol=S.solve(S.Poly(expr,*x).coeffs(),[alpha,beta]);print('invariant relation B+h2',sol)
