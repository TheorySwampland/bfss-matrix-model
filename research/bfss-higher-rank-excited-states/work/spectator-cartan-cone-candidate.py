import json
import numpy as np
import cvxpy as cp
from scipy.special import ellipk, ellipj
mu=.4569465810444636;kap=.7266024339384262
rho=(12*mu**2/(25*kap))**.25;omega=3**.25*rho;ellK=ellipk(.5);nu=np.pi*omega/(2*ellK)
a0=.25+1/(3*kap);a1=-.25+1/(3*kap)
modes=[(0,n) for n in range(1,5)]+[(m,n) for m in range(1,3) for n in range(-4,5)]
v=cp.Variable((len(modes),3));b0=cp.Variable()
constraints=[]
for th in np.arange(24)*np.pi/24:
 for ph in np.arange(24)*np.pi/24:
  arg=np.array([2*m*th+2*n*ph for m,n in modes]);freq=np.array([2*(m+n*nu) for m,n in modes])
  sin=np.sin(arg);cos=np.cos(arg)
  aa=sin@v[:,0];bb=b0+cos@v[:,1];cc=sin@v[:,2]
  da=(freq*cos)@v[:,0];db=(-freq*sin)@v[:,1];dc=(freq*cos)@v[:,2]
  stiff=a0+a1*np.cos(2*th)-omega**2*ellipj(2*ellK*ph/np.pi,.5)[1]**2
  H=cp.bmat([[da-2*stiff*bb,db+aa-stiff*cc],[db+aa-stiff*cc,dc+2*bb]])
  constraints.append(H>>np.eye(2))
weights=np.array([1+.1*(m*m+n*n) for m,n in modes])
prob=cp.Problem(cp.Minimize(cp.sum_squares(cp.multiply(weights[:,None],v))+.1*cp.square(b0)),constraints)
prob.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_feas=1e-9,tol_gap_rel=1e-9,max_iter=200)
print('status',prob.status,'objective',prob.value,'nu',nu,flush=True)
if v.value is None:raise RuntimeError(prob.status)
vals=np.round(v.value,10);bval=round(float(b0.value),10)
result={'description':'Q11 and Q22 sine modes; Q12 cosine modes plus b0; frequencies 2m theta+2n phi','modes':[list(p) for p in modes],'coefficient':vals.tolist(),'b0':bval}
with open('/tmp/cartan-scalar-cone-certificate.json','w') as f:json.dump(result,f,indent=2)
minimum=1e6;maxq=0;maxdet=-1e6
for th in np.arange(96)*np.pi/96:
 for ph in np.arange(96)*np.pi/96:
  arg=np.array([2*m*th+2*n*ph for m,n in modes]);freq=np.array([2*(m+n*nu) for m,n in modes])
  sin=np.sin(arg);cos=np.cos(arg)
  aa,cc=sin@vals[:,0],sin@vals[:,2];bb=bval+cos@vals[:,1]
  da,db,dc=(freq*cos)@vals[:,0],(-freq*sin)@vals[:,1],(freq*cos)@vals[:,2]
  stiff=a0+a1*np.cos(2*th)-omega**2*ellipj(2*ellK*ph/np.pi,.5)[1]**2
  H=np.array([[da-2*stiff*bb,db+aa-stiff*cc],[db+aa-stiff*cc,dc+2*bb]])
  Q=np.array([[aa,bb],[bb,cc]])
  minimum=min(minimum,np.linalg.eigvalsh(H)[0]);maxq=max(maxq,np.linalg.norm(Q,2));maxdet=max(maxdet,np.linalg.det(Q))
print('sample min H',minimum,'maxQ',maxq,'maxdetQ',maxdet,'b0',bval,flush=True)
print('coefficients',vals,flush=True)
