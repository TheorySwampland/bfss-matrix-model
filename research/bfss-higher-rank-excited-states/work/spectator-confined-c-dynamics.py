import numpy as np
from scipy.integrate import solve_ivp
mu=.4569465810444636;kap=.7266024339384262
k=12*mu**2/25;rho=(k/kap)**.25;eta=1/(2*rho);t=np.sqrt(75*kap/16)
E0=np.diag([1.,1.,-2.])/np.sqrt(6);E2c=np.diag([1.,-1.,0.])/np.sqrt(2);E2s=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])/np.sqrt(2)
A=eta*E2c+np.sqrt(1-eta*eta)*E0;B=E2s

def ct(v):
 a,b,c,d,e,f,g=v
 return np.array([[[a,b,c],[b,d,e],[c,e,-a-d]],[[b,d,e],[d,f,g],[e,g,-b-f]],[[c,e,-a-d],[e,g,-b-f],[-a-d,-b-f,-c-g]]])
Craw=np.array([ct(v) for v in np.eye(7)])
G=np.einsum('aijk,bijk->ab',Craw,Craw)
w,v=np.linalg.eigh(G);C=np.einsum('ab,bijk->aijk',(v@np.diag(w**-.5)@v.T),Craw)
I=np.eye(7)
# Q[i,j]=sum C[i,k,l]*C[j,k,l] as a bilinear of coordinate a,b
Q=np.einsum('aikl,bjkl->abij',C,C)

def M(theta,phase=0):
 S=(A*np.cos(theta)+B*np.sin(theta))/np.sqrt(2)
 av=np.sqrt(t)*np.array([np.cos(rho*theta+phase),np.sin(rho*theta+phase),0.])
 contractions=np.einsum('jk,aijk->ai',S,C)
 Mc=36*mu*(-np.trace(S@S)*I+3*np.einsum('ij,abij->ab',S@S,Q)-contractions@contractions.T)+(4/35)*(3*np.einsum('i,j,abij->ab',av,av,Q)-2*t*I)
 return (Mc+Mc.T)/2

def generator(theta,phase):
 Mc=M(theta,phase)
 return np.block([[np.zeros((7,7)),I],[2*mu/kap*Mc,np.zeros((7,7))]])

def qr_growth(phase,T=200*np.pi,step=np.pi):
 Y=np.eye(14);acc=np.zeros(14);tm=0
 while tm < T-.1:
  sol=solve_ivp(lambda x,y:(generator(x,phase)@y.reshape((14,14))).ravel(),[tm,tm+step],Y.ravel(),rtol=2e-10,atol=2e-12,method='DOP853')
  Y,R=np.linalg.qr(sol.y[:,-1].reshape((14,14)));acc+=np.log(np.abs(np.diag(R)));tm+=step
 return acc/T
for p in [0,np.pi/4]:
 print('phase',p,'finite-time QR exponents theta=200pi',np.sort(qr_growth(p))[::-1],flush=True)
print('at theta=pi/2 phase_spectra',[(p,np.linalg.eigvalsh(M(np.pi/2,p-rho*np.pi/2))) for p in [0,np.pi/4]])
