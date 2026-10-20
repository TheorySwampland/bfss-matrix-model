import numpy as np
from scipy.integrate import solve_ivp
mu=.4569465810444636
kappa=.7266024339384262
k=12*mu*mu/25
rho=(k/kappa)**.25
eta=1/(2*rho)
t=np.sqrt(75*kappa/16)
E0=np.diag([1.,1.,-2.])/np.sqrt(6)
E2c=np.diag([1.,-1.,0.])/np.sqrt(2)
E2s=np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])/np.sqrt(2)
E1c=np.array([[0.,0.,1.],[0.,0.,0.],[1.,0.,0.]])/np.sqrt(2)
E1s=np.array([[0.,0.,0.],[0.,0.,1.],[0.,1.,0.]])/np.sqrt(2)
basis=np.array([E0,E2c,E2s,E1c,E1s])
A=eta*E2c+np.sqrt(1-eta*eta)*E0
B=E2s
I=np.eye(5)
def matrix(theta):
 E=A*np.cos(theta)+B*np.sin(theta)
 v=np.einsum('ij,kij->k',E,basis)
 T=np.einsum('ij,ajk,bki->ab',E@E,basis,basis)
 M=.5*((2-kappa/2)*I+(3*kappa-4)*T+kappa*np.outer(v,v))-(8*mu/25)*t*I
 return M/kappa

def rhs(theta,y):
 Q=matrix(theta)
 L=np.block([[np.zeros((5,5)),I],[-Q,np.zeros((5,5))]])
 return (L@y.reshape((10,10))).ravel()
r=solve_ivp(rhs,[0,np.pi],np.eye(10).ravel(),rtol=1e-11,atol=1e-13,method='DOP853')
M=r.y[:,-1].reshape((10,10))
J=np.block([[np.zeros((5,5)),I],[-I,np.zeros((5,5))]])
print('mu kappa k rho eta amplitude_ratio_squared',mu,kappa,k,rho,eta,t)
print('positive_b_lower',kappa/2-8*mu*t/25)
print('coeff_period_pi, monodromy')
print(M)
print('eigenvalues',np.linalg.eigvals(M))
print('symplectic_defect',np.linalg.norm(M.T@J@M-J))
print('periodic coefficient smallest eigenvalue', min(np.linalg.eigvalsh(matrix(q))[0] for q in np.linspace(0,np.pi,1001)))
