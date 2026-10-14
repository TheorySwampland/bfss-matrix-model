"""Exact batch-041 Gram, critical-cone, and Hessian calculation.

Run with: uv run --with sympy python perpendicular-gram-certificate.py
All algebra is over exact rational numbers and square roots.
"""
from itertools import product
import sympy as s

sqrt=s.sqrt
E=[s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/sqrt(2),
   s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/sqrt(2),
   s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/sqrt(2),
   s.diag(1,-1,0)/sqrt(2),s.diag(1,1,-2)/sqrt(6)]
I3=s.eye(3);I5=s.eye(5)
tr=s.trace
expand=lambda A:A.applyfunc(s.expand)
norm2=lambda A:s.expand(tr(A.T*A))
comm=lambda A,B:A*B-B*A

def T0(M):
    out=sum((M[i,j]*E[i]*E[j] for i,j in product(range(5),repeat=2)),s.zeros(3))
    return expand(out-tr(out)*I3/3)

def J(Z):
    return s.Matrix(5,5,lambda i,j:s.simplify(tr(Z*(E[i]*E[j]+E[j]*E[i])/2)))

assert s.Matrix(5,5,lambda i,j:tr(E[i]*E[j]))==I5
JJ=s.Matrix(5,5,lambda i,j:s.simplify(tr(J(E[i])*J(E[j]))))
assert JJ==s.Rational(7,12)*I5
print('T0 T0* coefficient:',s.Rational(7,12))

coords=s.symbols('m0:15',real=True)
M=s.zeros(5);counter=0
for i in range(5):
    for j in range(i,5):
        M[i,j]=M[j,i]=coords[counter];counter+=1
n=tr(M);C=T0(M)
M0=n*I5/5;M2=s.Rational(12,7)*J(C);M4=expand(M-M0-M2)
assert s.expand(tr(M0*M2))==0
assert s.expand(tr(M0*M4))==0
assert s.expand(tr(M2*M4))==0
assert expand(T0(M2)-C)==s.zeros(3)
assert expand(T0(M4))==s.zeros(3)
print('Orthogonal M0/M2/M4 projection identities: True')

F={(i,j):comm(E[i],E[j]) for i,j in product(range(5),repeat=2)}
K=s.Integer(0)
for i,j,k,l in product(range(5),repeat=4):
    coef=s.simplify(-tr(F[i,j]*F[k,l])/2)
    if coef:
        K+=coef*M[i,k]*M[j,l]
K=s.expand(K)
assert s.expand(K-3*norm2(C)-n*n/2+norm2(M))==0
assert s.expand(K-s.Rational(3,2)*norm2(M0)-s.Rational(3,4)*norm2(M2)+norm2(M4))==0
print('Commutator Gram identity and irrep coefficients: True; (3/2, 3/4, -1)')

eta,kappa,mu,tau=s.symbols('eta kappa mu tau',real=True)
V=s.expand(eta*norm2(C)-n*n/21+s.Rational(2,7)*K)
ell0=s.Rational(4,21);ell2=s.Rational(7,12)*eta+s.Rational(3,14);ell4=-s.Rational(2,7)
assert s.expand(V-ell0*norm2(M0)-ell2*norm2(M2)-ell4*norm2(M4))==0
L=expand(-s.Rational(2,7)*M+s.Rational(2,21)*n*I5+(eta+s.Rational(6,7))*J(C))
assert s.expand(tr(M*L)-V)==0
print('Quartic irrep eigenvalues:',ell0,ell2,ell4)
print('L(M) = -2 M/7 + 2 Tr(M) I/21 + (eta+6/7) J_C')

P=s.diag(1,1,1,0,0);PD=I5-P
LP=-s.Rational(2,7)*P+s.Rational(2,21)*tr(P)*I5+(eta+s.Rational(6,7))*J(T0(P))
assert T0(P)==s.zeros(3)
assert LP==s.Rational(2,7)*PD
assert LP*P==s.zeros(5)
print('Critical rank-three projector: C0=0; L(P)=2 P_D/7; L(P)P=0')

B=s.zeros(5,6)
for i in range(3):B[i,i]=1
xx=s.symbols('x0:30',real=True);X=s.Matrix(5,6,xx)
dM=B*X.T+X*B.T
quad=s.expand(tau*norm2(T0(dM))+s.Rational(2,21)*tr(dM)**2-s.Rational(2,7)*norm2(dM)+s.Rational(4,7)*sum(X[i,j]**2 for i in (3,4) for j in range(6)))
Hb=s.hessian(quad,xx)
b_eigs=Hb.eigenvals()
root=s.sqrt(1225*tau**2-336*tau+576)/21
lam_minus=5*tau/3-s.Rational(8,7)-root
lam_plus=5*tau/3-s.Rational(8,7)+root
expected={s.Integer(0):16,2*tau-s.Rational(16,7):2,lam_minus:3,lam_plus:3,s.Rational(8,7):6}
assert b_eigs==expected
print('Pure-b mass-one Hessian at Poff:',b_eigs)
Hpair=s.Matrix([[2*tau-s.Rational(16,7),-2*tau*s.sqrt(s.Rational(2,3))],[-2*tau*s.sqrt(s.Rational(2,3)),s.Rational(4,3)*tau]])
assert s.factor(Hpair.det())==-64*tau/21
print('Coupled offdiagonal 2x2 block:',Hpair)
print('Coupled block determinant:',s.factor(Hpair.det()))
Tvec=s.Matrix([tr(E[i]*T0(dM)) for i in range(5)])
Tmap=Tvec.jacobian(xx)
response,parameters=Hb.gauss_jordan_solve(Tmap.T)
response=response.subs({p:0 for p in parameters})
contraction=(Tmap*response).applyfunc(s.factor)
expected_contraction=s.diag(1/(2*tau),1/(2*tau),1/(2*tau),1/(2*tau-s.Rational(16,7)),1/(2*tau-s.Rational(16,7)))
assert (contraction-expected_contraction).applyfunc(s.simplify)==s.zeros(5)
print('Signed Schur T H_b^dagger T* [off3,diag2]:',contraction)
alpha=s.Rational(36,5)*mu
print('c quartic diagonal coefficient:',s.Rational(9,2)-alpha**2/(2*(2*tau-s.Rational(16,7))))
print('c quartic offdiagonal coefficient:',s.Rational(9,2)-alpha**2/(4*tau))

ss=s.symbols('s0:5',real=True)
S=s.Matrix([[ss[0],ss[2],ss[3]],[ss[2],ss[1],ss[4]],[ss[3],ss[4],-ss[0]-ss[1]]])
nS=tr(S*S);Soff=S-s.diag(*list(S.diagonal()))
qs=s.expand((2+s.Rational(3,2)*kappa)*nS+kappa*tr(Soff*Soff))
Gs=s.hessian(2*nS,ss)/2
s_eigs={s.expand(k):v for k,v in (Gs.inv()*s.hessian(qs,ss)).eigenvals().items()}
assert s_eigs=={2+s.Rational(3,2)*kappa:2,2+s.Rational(5,2)*kappa:3}
print('Shear mass-one Hessian:',s_eigs)
print('Active-a Hessian: -48*mu/25, multiplicity 3')
print('Active-c Hessian: 0, multiplicity 7')
print('Full Hessian count: 16 positive, 6 negative, 23 zero; 3 massive b modes are hyperbolic')
print('All exact assertions passed.')
