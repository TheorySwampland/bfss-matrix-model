import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipj
mu=.4569465810444636; kap=.7266024339384262
rho=(12*mu**2/(25*kap))**.25
E0=np.diag([1.,1.,-2.])/np.sqrt(6); E2=np.diag([1.,-1.,0.])/np.sqrt(2)
BAS=np.array([E0,E2,np.array([[0,1,0],[1,0,0],[0,0,0]])/np.sqrt(2),np.array([[0,0,1],[0,0,0],[1,0,0]])/np.sqrt(2),np.array([[0,0,0],[0,0,1],[0,1,0]])/np.sqrt(2)])
def ct(v):
 a,b,c,d,e,f,g=v
 return np.array([[[a,b,c],[b,d,e],[c,e,-a-d]],[[b,d,e],[d,f,g],[e,g,-b-f]],[[c,e,-a-d],[e,g,-b-f],[-a-d,-b-f,-c-g]]])
Craw=np.array([ct(v) for v in np.eye(7)])
G=np.einsum('aijk,bijk->ab',Craw,Craw)
w,v=np.linalg.eigh(G); C=np.einsum('ab,bijk->aijk',v@np.diag(w**-.5)@v.T,Craw)
Q=np.einsum('aikl,bjkl->abij',C,C)
I7=np.eye(7);I5=np.eye(5)
amp2=np.sqrt(225*kap/16); zfreq=3**.25*rho

def mats(t,phase):
 S=(E0*np.cos(t)+E2*np.sin(t))/np.sqrt(2)
 z2=amp2*ellipj(zfreq*t+phase,.5)[1]**2
 hh=np.einsum('jk,aijk->ai',S,C)
 Mc=36*mu*(-np.trace(S@S)*I7+3*np.einsum('ij,abij->ab',S@S,Q)-hh@hh.T)+(4/35)*z2*(3*Q[:,:,2,2]-2*I7)
 v=np.einsum('ij,kij->k',S,BAS)
 T=np.einsum('ij,ajk,bki->ab',S@S,BAS,BAS)
 Mb=(2-kap/2)*np.trace(S@S)*I5+(3*kap-4)*T+kap*np.outer(v,v)-(8*mu/25)*z2*I5
 return (2*mu/kap)*Mc,-Mb/kap

def probe(phase,T=100*np.pi):
 Yc=np.eye(14);Yb=np.eye(10);acc_c=np.zeros(14);acc_b=np.zeros(10)
 def rhs(t,y):
  mc,mb=mats(t,phase)
  yc=y[:196].reshape(14,14); yb=y[196:].reshape(10,10)
  return np.r_[np.vstack((yc[7:],mc@yc[:7])).ravel(),np.vstack((yb[5:],mb@yb[:5])).ravel()]
 for n in range(round(T/np.pi)):
  sol=solve_ivp(rhs,[n*np.pi,(n+1)*np.pi],np.r_[Yc.ravel(),Yb.ravel()],method='DOP853',rtol=2e-9,atol=2e-11)
  Yc,R=np.linalg.qr(sol.y[:196,-1].reshape(14,14));acc_c+=np.log(np.abs(np.diag(R)))
  Yb,R=np.linalg.qr(sol.y[196:,-1].reshape(10,10));acc_b+=np.log(np.abs(np.diag(R)))
 print('phase',phase,'T',T,'c',np.sort(acc_c/T)[::-1],'b',np.sort(acc_b/T)[::-1],flush=True)
print('mu kappa rho amp2 cnfreq',mu,kap,rho,amp2,zfreq,flush=True)
probe(0.)
probe(np.pi/4)
