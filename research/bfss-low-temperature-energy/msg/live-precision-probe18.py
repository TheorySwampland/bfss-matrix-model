import numpy as np

def root(a,p):
 w,v=np.linalg.eigh((a+a.conj().T)/2)
 return (v*np.maximum(w,1e-14)**p)@v.conj().T

def calc(e,ds):
 n=len(ds); h=e.shape[0]; D=np.concatenate(ds,axis=0)
 ei=np.linalg.inv(e); G=np.eye(n*h)+D@ei@ei@D.conj().T
 K=np.zeros((n*h,n*h),complex); S=e@e+sum(d@d for d in ds)
 for i in range(n):
  for j in range(n):
   K[i*h:(i+1)*h,j*h:(j+1)*h]=(S if i==j else 0)-ds[j]@ds[i]
 g=root(G,.5); gi=root(G,-.5); A=gi@root(g@K@g,.5)@gi
 return ei@ei@D.conj().T@A,A
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
basis=[sx/2**.5,sy/2**.5,sz/2**.5,(3/2)**.5*np.eye(2)]
def move(e,ds):
 s=len(ds);P=np.zeros((2*s,2*s),complex); step=1e-4
 for j in range(s):
  for b in basis:
   plus=[x.copy() for x in ds]; minus=[x.copy() for x in ds]
   plus[j]+=step*b; minus[j]-=step*b
   dw=(calc(e,plus)[0]-calc(e,minus)[0])/(2*step)
   ej=np.zeros((2,2*s),complex); ej[:,2*j:2*j+2]=b
   P+=ej.conj().T@dw
 H=-(P+P.conj().T)/2; A=calc(e,ds)[1];ai=root(A,-.5)
 return np.linalg.eigvalsh(ai@H@ai)
for E in [1,10,100]:
 for t in [0,1,10,100]:
  for s in [2,8]:
   e=np.diag([1.,E]); ds=[t*sx]+[np.zeros((2,2),complex) for _ in range(s-1)]
   w=move(e,ds)
   print('e,t,s,min,max',E,t,s, w[0],w[-1])
rng=np.random.default_rng(9418)
for E in [1,10,100]:
 for scale in [1,10,100]:
  mins=[]; maxs=[]
  for _ in range(10):
   ds=[]
   for j in range(3):
    a=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); ds.append(scale*(a+a.conj().T)/2)
   w=move(np.diag([1.,E]),ds); mins.append(w[0]);maxs.append(w[-1])
  print('random',E,scale,min(mins),max(maxs))
