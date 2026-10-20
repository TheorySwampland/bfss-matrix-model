import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipj, ellipk
mu=.4569465810444636;kappa=.7266024339384262
rho=(12*mu*mu/(25*kappa))**.25
P=4*ellipk(.5)/np.sqrt(2.)
def q2(t):return ellipj(np.sqrt(2.)*t,.5)[1]**2
print('rho',rho,'quartic period',P,'interval',200*np.pi)
for phase in (0.,P/4):
 Y=np.eye(2); logs=np.zeros(2); worst=0.
 for j in range(200):
  def fun(t,y):
   coeff=q2(t)-2*rho*rho*q2(rho*t+phase)
   return (np.array([[0.,1.],[-coeff,0.]])@y.reshape(2,2)).ravel()
  sol=solve_ivp(fun,(j*np.pi,(j+1)*np.pi),Y.ravel(),method='DOP853',rtol=2e-11,atol=2e-13)
  if not sol.success:raise RuntimeError(sol.message)
  Z=sol.y[:,-1].reshape(2,2);worst=max(worst,abs(np.linalg.det(Z)-np.linalg.det(Y)))
  Y,R=np.linalg.qr(Z);logs+=np.log(np.abs(np.diag(R)))
 print('phase',phase,'finite-time QR rates',logs/(200*np.pi),'step determinant defect',worst)
