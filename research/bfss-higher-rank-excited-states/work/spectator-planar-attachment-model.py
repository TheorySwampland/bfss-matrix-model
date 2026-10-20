"""New exploratory integration of the exact batch067 twelve-dimensional fixed space.

This is a diagnostic, not an interval certificate or an attachment theorem.
"""
import json
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import ellipj

MU = 0.4569465810444636
KAPPA = 0.7266024339384262
OMEGA = np.sqrt(KAPPA)
ENERGY = 3*KAPPA/4
ZAMP = (75*ENERGY/4)**0.25
SPINFREQ = np.sqrt(8*MU/25)*ZAMP
MASS_INV = np.array([1., 1., -3*MU/2, 1/2, -MU, -MU])
FIXED_BU = np.array([0.8490199947299744,0.5283607182112562])
FIXED_CU = np.array([0.21590978325867893,0.36592247805495776,
                     -0.8258162339923141,0.37082509788586404])

A,P,z,b,r,h = sp.symbols("A P z b r h", real=True)
mu,kappa = sp.symbols("mu kappa", positive=True)
qs = (A,P,z,b,r,h)
x = A/sp.sqrt(12)+P/2
y = A/sp.sqrt(12)-P/2
alpha = r/2+3*h/sp.sqrt(60)
d = -r/2+h/sp.sqrt(60)
Q1 = alpha**2+d**2+(alpha+d)**2
Q2 = 2*d**2
Q3 = 2*(alpha+d)**2
n = Q1+Q2+Q3
Vc = sp.Rational(9,2)*(Q1**2+Q2**2+Q3**2-n**2/3)
Vac = sp.Rational(4,35)*z**2*(3*Q3-2*n)
Vbc = 18*mu*b**2*(n/3-Q3)/5
Vsc = 36*mu*(-n*(x*x+y*y+(x+y)**2)
                +3*(x*x*Q1+y*y*Q2+(x+y)**2*Q3)
                -((2*x+y)*alpha+(x+2*y)*d)**2)
V = sp.expand(kappa*(A*A+P*P)**2/4 - 4*z**4/75
              +(kappa-sp.Rational(4,7))*b**4/4
              +(sp.Rational(2,3)*A*A+kappa*P*P/2)*b*b
              -8*mu*z*z*b*b/25 + Vc+Vac+Vbc+Vsc)
Vnum = sp.lambdify(qs, V.subs({mu:MU,kappa:KAPPA}), "numpy", cse=True)
grad = sp.lambdify(qs, [sp.diff(V,q).subs({mu:MU,kappa:KAPPA}) for q in qs],
                  "numpy", cse=True)
hessc = sp.lambdify((A,P,z), sp.hessian(V,(r,h)).subs({b:0,r:0,h:0,mu:MU,kappa:KAPPA}),
                   "numpy", cse=True)

def rhs(t,state):
    q = state[:6]
    return np.r_[state[6:], -MASS_INV*np.asarray(grad(*q))]

def energy(state):
    return .5*np.sum(state[6:]**2/MASS_INV)+Vnum(*state[:6])

def core(t,theta,phi):
    th = theta+OMEGA*t
    sn,cn,dn,_ = ellipj(phi+SPINFREQ*t,.5)
    return (np.cos(th),np.sin(th),ZAMP*cn,
            -OMEGA*np.sin(th),OMEGA*np.cos(th),-ZAMP*SPINFREQ*sn*dn)

def linear_unstable(theta,phi,kind):
    dim = 2 if kind=="b" else 4
    vec = np.ones(dim)/np.sqrt(dim)
    for left in np.arange(-80.,0.,2.):
        def lin(t,v):
            ca,cp,cz,*_ = core(t,theta,phi)
            if kind=="b":
                coeff = -(2*ca*ca/3+KAPPA*cp*cp/2)+8*MU*cz*cz/25
                return np.array([v[1],coeff*v[0]])
            return np.r_[v[2:], MU*np.asarray(hessc(ca,cp,cz))@v[:2]]
        sol = solve_ivp(lin,(left,left+2),vec,method="DOP853",rtol=2e-10,atol=1e-12)
        vec = sol.y[:,-1]
        vec /= np.linalg.norm(vec)
    if vec[0]<0: vec=-vec
    return vec

def initial(theta,phi,beps,ceps,cangle=None,fixed=False):
    ca,cp,cz,cad,cpd,czd = core(0,theta,phi)
    bu=FIXED_BU.copy() if fixed else linear_unstable(theta,phi,"b")
    cu=(FIXED_CU.copy() if fixed else linear_unstable(theta,phi,"c")) if cangle is None else np.array([np.cos(cangle),np.sin(cangle),0,0])
    state=np.array([ca,cp,cz,beps*bu[0],ceps*cu[0],ceps*cu[1],
                    cad,cpd,czd,beps*bu[1],ceps*cu[2],ceps*cu[3]])
    # Scale z by s and zdot by s^2. The exact constraint is quadratic in s^2.
    zer=state.copy(); zer[2]=zer[8]=0
    eother=energy(zer)
    spinbase=czd*czd/(3*MU)+4*cz**4/75
    cross=energy(state)-eother+spinbase
    s2=(cross+np.sqrt(cross*cross+4*spinbase*eother))/(2*spinbase)
    state[2]*=np.sqrt(s2); state[8]*=s2
    return state,bu,cu

def shoot(theta,phi=0.,beps=.01,ceps=.001,cangle=None,cap=10.,tmax=180.,fixed=False,rtol=2e-10):
    state,bu,cu=initial(theta,phi,beps,ceps,cangle,fixed=fixed)
    def event(t,y): return np.linalg.norm(y[:6])-cap
    event.terminal=True;event.direction=1
    sol=solve_ivp(rhs,(0,tmax),state,method="DOP853",rtol=rtol,atol=rtol/100,events=event)
    end=sol.y[:,-1]
    csize=np.linalg.norm(end[4:6])
    # Leading time-to-blowup estimate; not the nonlinear stable graph equation.
    u=np.sqrt(2/(3*MU))/max(csize,1e-30)
    normalized=u*end[:6]
    axial=(u*u*end[6]+4*u*end[0])/7
    return dict(theta=float(theta),phi=float(phi),beps=beps,ceps=ceps,cangle=cangle,
                t=float(sol.t[-1]),terminated=bool(sol.t_events[0].size),
                initial=state.tolist(),end=end.tolist(),bu=bu.tolist(),cu=cu.tolist(),
                H0=float(energy(state)),Hend=float(energy(end)),normalized=normalized.tolist(),
                axial=float(axial),c_fraction=float(csize/np.linalg.norm(end[:6])),
                samples=len(sol.t),rtol=rtol,fixed_seed=fixed)

if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else "grid"
    if mode=="polynomial":
        print("V =",sp.collect(V,(A,P,z,b,r,h)))
        print("Vsc =",sp.expand(Vsc))
    elif mode=="one":
        args=[float(v) for v in sys.argv[2:]]
        print(json.dumps(shoot(*args),sort_keys=True))
    else:
        for theta in np.linspace(0,2*np.pi,25)[:-1]:
            print(json.dumps(shoot(theta),sort_keys=True),flush=True)
