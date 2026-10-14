"""New batch-042 mixed critical-cone Hessian and dynamical certificate.

Run with uv run --with sympy python <this-file>.
Uses established quartic coefficients; it does not rerun their certificates.
"""
import json
import sympy as s

mu, tau, x = s.symbols('mu tau x', positive=True)
alpha = s.Rational(36, 5) * mu
k = s.sqrt(s.Rational(2, 3))
v = s.Matrix([1, -k])
Hb = s.Matrix([[2*tau-s.Rational(16, 7), -2*tau*k],
               [-2*tau*k, s.Rational(4, 3)*tau]])
mixed = s.Rational(4, 1) * alpha * s.sqrt(x/5) * v
H = Hb.row_join(mixed).col_join(mixed.T.row_join(s.Matrix([[s.Rational(144, 5)*x]])))
G = s.diag(s.Rational(1, 2), s.Rational(1, 2), -mu)
K = G*H
lam = s.symbols('lam')
p = s.Poly(K.charpoly(lam).as_expr(), lam)
e1 = s.factor(s.trace(K))
e2 = s.factor(p.coeff_monomial(lam))
e3 = s.factor(K.det())
D = 30*tau-s.Rational(144, 7)-s.Rational(5, 3)*alpha**2
assert s.simplify(e1-(5*tau/3-s.Rational(8, 7)-s.Rational(144, 5)*mu*x)) == 0
assert s.simplify(e2-(-16*tau/21-s.Rational(8, 5)*mu*D*x)) == 0
assert s.simplify(e3-s.Rational(256, 105)*mu*(9*tau-alpha**2/2)*x) == 0
print('Dynamical cubic: lam^3 - e1 lam^2 + e2 lam - e3')
print('e1 =', e1)
print('e2 =', e2)
print('e3 =', e3)

# Verify the new c-to-Q metric factor directly from its seven-coordinate tensor.
a,b,c,d,e,f,g = s.symbols('a b c d e f g', real=True)
cc = s.Matrix([a,b,c,d,e,f,g])
C = [s.Matrix([[a,b,c],[b,d,e],[c,e,-a-d]]),
     s.Matrix([[b,d,e],[d,f,g],[e,g,-b-f]]),
     s.Matrix([[c,e,-a-d],[e,g,-b-f],[-a-d,-b-f,-c-g]])]
Q = s.Matrix(3,3,lambda i,j:s.trace(C[i]*C[j]))
Q0 = Q-s.trace(Q)*s.eye(3)/3
normc = s.trace(Q)
Gc = s.hessian(normc,cc)/2
O = [s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/s.sqrt(2),
     s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/s.sqrt(2),
     s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/s.sqrt(2)]
DD = [s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
Qvec = s.Matrix([s.trace(E*Q0) for E in O+DD])
at_star={a:0,b:0,c:0,d:0,e:1,f:0,g:0}
U = Qvec.jacobian(cc).subs(at_star)
assert Q0.subs(at_star)==s.zeros(3)
assert U.rank()==3
assert (U*Gc.inv()*U.T).applyfunc(s.simplify)==s.diag(s.Rational(16,5),s.Rational(16,5),s.Rational(16,5),0,0)
print('Spin-three moment derivative rank: 3; nonzero squared singular value: 16/5')

# Use already accepted coarse rational enclosures, not a new integration.
mu_lo,mu_hi=s.Rational(45,100),s.Rational(46,100)
kappa_lo,kappa_hi=s.Rational(72,100),s.Rational(74,100)
tau_lo=s.Rational(3,2)*kappa_lo+s.Rational(2,7)
tau_hi=s.Rational(3,2)*kappa_hi+s.Rational(2,7)
beta_lo=(kappa_lo-s.Rational(4,7))/4
beta_hi=(kappa_hi-s.Rational(4,7))/4
D_lo=s.factor(D.subs({tau:tau_lo,mu:mu_hi}))
chiO_lo=s.factor((9-alpha**2/(2*tau)).subs({tau:tau_lo,mu:mu_hi}))
chiD_hi=s.factor(9-(s.Rational(36,5)*mu_lo)**2/(12*beta_hi))
assert D_lo>0 and chiO_lo>0 and chiD_hi<0
print('Certified lower bound D:',D_lo)
print('Certified lower bound chi_O = 9-alpha^2/(2 tau):',chiO_lo)
print('Certified upper bound chi_D = 9-alpha^2/(12 beta):',chiD_hi)
print('For every x>0: e2<0 and e3>0; exactly one positive real dynamical eigenvalue.')

# Exact discriminant polynomial; numerical coefficient values are diagnostic.
disc=s.Poly(s.discriminant(p.as_expr(),lam),x)
mu_mid=s.Rational('0.4569465810')
kappa_mid=s.Rational('0.7266024339')
tau_mid=s.Rational(3,2)*kappa_mid+s.Rational(2,7)
disc_values=[float(z.subs({mu:mu_mid,tau:tau_mid})) for z in reversed(disc.all_coeffs())]
print('Discriminant coefficients in increasing x degree, diagnostic:',json.dumps(disc_values))
print('Positive discriminant roots, diagnostic:',[str(z) for z in s.nroots(disc.as_expr().subs({mu:mu_mid,tau:tau_mid}),maxsteps=200) if abs(s.im(z))<s.Rational(1,10**10) and s.re(z)>0])

# A rational Bernstein enclosure certifies a genuinely complex pair at x=1/10.
# Every polynomial value on [0,1]^2 is a convex combination of these coefficients.
uu,vv=s.symbols('uu vv',real=True)
complex_test=s.Poly(s.expand(disc.as_expr().subs(x,s.Rational(1,10)).subs(
    {mu:mu_lo+(mu_hi-mu_lo)*uu,tau:tau_lo+(tau_hi-tau_lo)*vv})),uu,vv)
du,dv=complex_test.degree(uu),complex_test.degree(vv)
power=dict(complex_test.terms())
bernstein=[]
for i in range(du+1):
    for j in range(dv+1):
        value=sum((coefficient*s.binomial(i,a)/s.binomial(du,a)
                   *s.binomial(j,b)/s.binomial(dv,b)
                   for (a,b),coefficient in power.items() if a<=i and b<=j),s.Integer(0))
        bernstein.append(value)
disc_upper=max(bernstein)
assert disc_upper<0
shear_lower=2+s.Rational(5,2)*kappa_lo-72*mu_hi/s.Integer(10)
assert shear_lower>0
print('Certified discriminant upper bound at x=1/10:',disc_upper)
print('Certified discriminant upper bound, decimal:',s.N(disc_upper,10))
print('Certified shear eigenvalue lower bound at x=1/10:',shear_lower)

# Relative color rotation about the third axis: projection squared = sin(2theta)^2.
theta=s.symbols('theta',real=True)
R=s.Matrix([[s.cos(theta),-s.sin(theta),0],[s.sin(theta),s.cos(theta),0],[0,0,1]])
RotO=[R*E*R.T for E in O]
Proj=s.Matrix(2,3,lambda i,j:s.trigsimp(s.trace(DD[i]*RotO[j])))
assert (Proj.T*Proj-s.diag(0,0,s.sin(2*theta)**2)).applyfunc(s.trigsimp)==s.zeros(3)
beta_mid=(kappa_mid-s.Rational(4,7))/4
chiO_mid=9-(s.Rational(36,5)*mu_mid)**2/(2*tau_mid)
chiD_mid=9-(s.Rational(36,5)*mu_mid)**2/(12*beta_mid)
angle=s.asin(s.sqrt(chiO_mid/(chiO_mid-chiD_mid)))/2
threshold=(2+s.Rational(5,2)*kappa_mid)/(72*mu_mid)
print('Relative-angle Schur eigenvalues: chi_O, chi_O, chi_O cos(2theta)^2 + chi_D sin(2theta)^2')
print('Critical relative angle in degrees, diagnostic:',s.N(angle*180/s.pi,12))
print('Aligned shear crossing x=gamma^2/t, diagnostic:',s.N(threshold,12))
print('All exact assertions passed.')
