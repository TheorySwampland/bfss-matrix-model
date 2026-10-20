import json
import numpy as np
from scipy.special import ellipj,ellipk
from scipy.integrate import solve_ivp
mu=.4569465810444636;kap=.7266024339384262;sigma=1/200
alpha=np.pi/(2*ellipk(.5));omega2=6*mu/(5*np.sqrt(kap));nu=alpha*np.sqrt(omega2)
eps=1-2/(3*kap);J=np.array([[0.,-1.],[1.,0.]])
def B(ph):
 W=omega2*ellipj(ph/alpha,.5)[1]**2
 return np.block([[np.zeros((2,2)),np.eye(2)],[W*np.eye(2)+eps*np.diag([0.,1.]),-2*J]])
sol=solve_ivp(lambda ph,x:(B(ph)@x.reshape(4,4)/nu).ravel(),[0,np.pi],np.eye(4).ravel(),rtol=2e-11,atol=2e-13,method='DOP853')
print('nu epsilon sigma',nu,eps,sigma,flush=True)
print('periodic diagonal monodromy eigenvalues',np.linalg.eigvals(sol.y[:,-1].reshape(4,4)),flush=True)
basis=[]
for i in range(4):
 for j in range(i,4):
  M=np.zeros((4,4));M[i,j]=M[j,i]=1 if i==j else 1/np.sqrt(2)
  basis.append(M)
basis=np.array(basis)
N=12;JJ=64
modes=[('constant',0)]+[(kind,n) for n in range(1,N+1) for kind in ('cos','sin')]
blocks=[];right=[]
for ph in np.arange(JJ)*np.pi/JJ:
 bb=B(ph)
 M=np.einsum('aij,bij->ab',basis,2*sigma*basis-np.einsum('ij,bjk->bik',bb.T,basis)-np.einsum('bij,jk->bik',basis,bb))
 fs=[];ds=[]
 for kind,n in modes:
  if kind=='constant':f,d=1.,0.
  elif kind=='cos':f,d=np.cos(2*n*ph),-2*n*np.sin(2*n*ph)
  else:f,d=np.sin(2*n*ph),2*n*np.cos(2*n*ph)
  fs.append(f);ds.append(d)
 blocks.append(np.concatenate([f*M-nu*d*np.eye(10) for f,d in zip(fs,ds)],axis=1))
 right.append(np.einsum('aij,ij->a',basis,np.eye(4)))
mat=np.vstack(blocks);rhs=np.concatenate(right)
vec,res,rank,s=np.linalg.lstsq(mat,rhs,rcond=1e-13)
Ps=np.einsum('ma,aij->mij',vec.reshape(len(modes),10),basis)
Ps=np.round(Ps,10)
mins=1e100;maxs=0;maxres=0
for ph in np.arange(1024)*np.pi/1024:
 P=np.zeros((4,4));DP=P.copy()
 for (kind,n),coef in zip(modes,Ps):
  if kind=='constant':f,d=1.,0.
  elif kind=='cos':f,d=np.cos(2*n*ph),-2*n*np.sin(2*n*ph)
  else:f,d=np.sin(2*n*ph),2*n*np.cos(2*n*ph)
  P+=f*coef;DP+=d*coef
 bb=B(ph);H=-nu*DP-bb.T@P-P@bb+2*sigma*P
 mins=min(mins,np.linalg.eigvalsh(P)[0]);maxs=max(maxs,np.linalg.norm(P,2));maxres=max(maxres,np.linalg.norm(H-np.eye(4),2))
print('N grid rank min_singular',N,JJ,rank,s[-1],flush=True)
print('sample minP maxP HminusI',mins,maxs,maxres,flush=True)
print('Fourier norm sums P derivatives',*[sum(np.linalg.norm(coef,'fro')*(2*n)**power for (kind,n),coef in zip(modes,Ps)) for power in range(4)],flush=True)
with open('/tmp/spectator-cartan-diagonal-metric.json','w') as f:json.dump({'sigma':'0.005','description':'P=P0+sum Pc_n cos(2n phi)+Ps_n sin(2n phi)','modes':modes,'coefficient':Ps.tolist()},f,indent=2)
