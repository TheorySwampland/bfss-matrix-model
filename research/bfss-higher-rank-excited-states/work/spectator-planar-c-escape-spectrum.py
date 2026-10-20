"""Exact new planar-c Hessian and complete rescaled spectrum, batch 066.

Run with: uv run --with sympy python spectator-planar-c-escape-spectrum.py
Accepted inputs are the tensor quartics and kinetic matrix, not an old
certificate. Tensor coordinates are not orthonormal; their Gram matrices
are retained explicitly.
"""
import sympy as s
x=s.symbols('al be ga de ep ze et')
al,be,ga,de,ep,ze,et=x
C=[s.Matrix([[al,be,ga],[be,de,ep],[ga,ep,-al-de]]),s.Matrix([[be,de,ep],[de,ze,et],[ep,et,-be-ze]]),s.Matrix([[ga,ep,-al-de],[ep,et,-be-ze],[-al-de,-be-ze,-ga-et]])]
Q=s.Matrix(3,3,lambda i,j:s.trace(C[i]*C[j]))
n=s.trace(Q)
Q0=Q-n*s.eye(3)/3
V=s.Rational(9,2)*s.trace(Q0*Q0)
Gc=s.hessian(n,x)/2
point=dict(zip(x,[s.Rational(1,2),0,0,-s.Rational(1,2),0,0,0]))
Hc=s.hessian(V,x).subs(point)
print('n,Q,V =',n.subs(point),Q.subs(point),V.subs(point))
print('critical residual =',s.simplify(s.Matrix([s.diff(V,z) for z in x]).subs(point)-3*Gc*s.Matrix([point[z] for z in x])))
print('c Hessian mass spectrum =',(Gc.inv()*Hc).eigenvals())
print('c rescaled L spectrum =',(s.Rational(2,3)*Gc.inv()*Hc-2*s.eye(7)).eigenvals())
a,b,u,v,w=s.symbols('a b u v w')
zz=[a,b,u,v,w]
S=s.Matrix([[a,u,v],[u,b,w],[v,w,-a-b]])
Vs=36*(-s.trace(S*S)*n+3*s.trace(S*S*Q)-sum(s.trace(S*Ci)**2 for Ci in C))
Vs=s.expand(Vs.subs(point))
Gs=s.hessian(2*s.trace(S*S),zz)/2
Hs=s.hessian(Vs,zz)
print('Vsc/mu =',s.factor(Vs))
print('shear Hessian /mu mass spectrum =',(Gs.inv()*Hs).eigenvals())
print('shear rescaled L spectrum =',(-s.Rational(2,3)*Gs.inv()*Hs-2*s.eye(5)).eigenvals())
B=S
Gb=s.hessian(s.trace(B*B),zz)/2
Vb=s.Rational(36,5)*s.trace(B*B*Q0).subs(point)
Hb=s.hessian(Vb,zz)
Lb=-s.Rational(1,3)*Gb.inv()*Hb-2*s.eye(5)
print('b Hessian /mu mass spectrum =',(Gb.inv()*Hb).eigenvals())
print('b rescaled L spectrum per copy =',Lb.eigenvals())
aa=s.symbols('ax ay az')
av=s.Matrix(aa)
Va=s.Rational(4,35)*(3*(av.T*Q*av)[0]-sum(z*z for z in aa)*2*n)
Ha=s.hessian(Va,aa).subs(point)
La=Ha-2*s.eye(3)
print('a Hessian mass spectrum =',Ha.eigenvals())
print('a rescaled L spectrum =',La.eigenvals())
Lc=s.Rational(2,3)*Gc.inv()*Hc-2*s.eye(7)
Ls=-s.Rational(2,3)*Gs.inv()*Hs-2*s.eye(5)
blocks=[('c',Lc,1),('s',Ls,1),('a',La,1),('b',Lb,6)]
stable=unstable=center=0
for name,mat,copies in blocks:
    for ell,mult in sorted(mat.eigenvals().items(),key=lambda z:z[0]):
        lamminus=(-3-s.sqrt(9+4*ell))/2
        lamplus=(-3+s.sqrt(9+4*ell))/2
        print(f'{name}: L={ell}, multiplicity={mult*copies}, roots={lamminus}, {lamplus}')
        if ell>0:
            unstable+=mult*copies
            stable+=mult*copies
        elif ell==0:
            center+=mult*copies
            stable+=mult*copies
        else:
            stable+=2*mult*copies
print('complete first-order count =',{'stable':stable,'center':center,'unstable':unstable})
assert (stable,center,unstable)==(83,3,4)
assert Lc.eigenvals()=={s.Integer(4):1,s.Rational(-12,5):2,s.Integer(0):3,s.Rational(-18,5):1}
assert Ls.eigenvals()=={s.Integer(10):1,s.Integer(4):2,s.Integer(-2):2}
assert Lb.eigenvals()=={s.Rational(-8,5):2,s.Rational(-14,5):2,s.Rational(-6,5):1}
print('All exact identities and dimension assertions passed.')
