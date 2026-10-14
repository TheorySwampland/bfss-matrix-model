import mpmath as mp
import numpy as np
from scipy.special import ellipj,ellipk
from scipy.integrate import solve_ivp
mp.mp.dps=40
I0=mp.quad(lambda q: 1/mp.sqrt(1-q**4),[0,mp.mpf('.5'),1])
mu=mp.quad(lambda q:q*q/mp.sqrt(1-q**4),[0,mp.mpf('.5'),1])/I0
Q2=mp.quad(lambda q:mp.acos(q*q)**2/(4*mp.sqrt(1-q**4)),[0,mp.mpf('.5'),1])/I0
kappa=mp.mpf(1)/4+mp.mpf(3)/2*Q2
beta=(kappa-mp.mpf(4)/7)/4
print('mu',mu,'kappa',kappa,'beta',beta)
lam={
's0':2*kappa/beta,'s2':mp.mpf(4)/(3*beta),'s1':(mp.mpf(1)/3+3*kappa/4)/beta,
'c3':12*mu**2/(5*beta),'c2':0,'c1':-36*mu**2/(25*beta),'c0':-48*mu**2/(25*beta),
'a':24*mu**2/(25*beta),'b-radial':6,'b-same-tangent':2,
'b-other-commuting':-2-mp.mpf(4)/(21*beta),'b-other-noncommuting':1+mp.mpf(8)/(21*beta)}
T=float(2*ellipk(.5)/np.sqrt(2))
for name,v in lam.items():
 l=float(v)
 def f(t,y):
  q=ellipj(np.sqrt(2)*t,.5)[1]
  L=np.array([[0.,1.],[-l*q*q,0.]])
  return (L@y.reshape(2,2)).ravel()
 sol=solve_ivp(f,[0,T],np.eye(2).ravel(),rtol=1e-12,atol=1e-13,method='DOP853')
 M=sol.y[:,-1].reshape(2,2);tr=np.trace(M);spec=np.linalg.eigvals(M)
 print(name,'lambda',l,'halfperiod trace',tr,'multipliers',spec,'deterr',np.linalg.det(M)-1)
