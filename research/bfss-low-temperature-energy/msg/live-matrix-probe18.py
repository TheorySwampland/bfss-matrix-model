import numpy as np

def root(a,p):
 w,v=np.linalg.eigh(a)
 return (v*w**p)@v.conj().T

def calc(ds):
 n=len(ds); h=ds[0].shape[0]; D=np.concatenate(ds,axis=0)
 G=np.eye(n*h)+D@D.conj().T
 K=np.zeros((n*h,n*h),complex)
 S=np.eye(h)+sum(d@d for d in ds)
 for i in range(n):
  for j in range(n):
   K[i*h:(i+1)*h,j*h:(j+1)*h]=(S if i==j else 0)-ds[j]@ds[i]
 g=root(G,.5); gi=root(G,-.5)
 A=gi@root(g@K@g,.5)@gi
 return D.conj().T@A
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
for t in [1,10,100,1000]:
 for eps in [0,.001,.1,1,10]:
  d=.0001
  W=calc([t*sx,eps*sy])
  dW=(calc([t*sx,(eps+d)*sy])-calc([t*sx,(eps-d)*sy]))/(2*d)
  print(t,eps,np.linalg.norm(W,2),np.linalg.norm(dW,2))
print('full physical divergence')
basis=[sx/2**.5,sy/2**.5,sz/2**.5,(3/2)**.5*np.eye(2)]
for s in [2,8]:
 for t in [0,1,10,100]:
  ds=[t*sx]+[np.zeros((2,2),complex) for _ in range(s-1)]
  P=np.zeros((2*s,2*s),complex); step=1e-5
  for j in range(s):
   for b in basis:
    plus=[x.copy() for x in ds]; minus=[x.copy() for x in ds]
    plus[j]+=step*b; minus[j]-=step*b
    dw=(calc(plus)-calc(minus))/(2*step)
    ej=np.zeros((2,2*s),complex); ej[:,2*j:2*j+2]=b
    P+=ej.conj().T@dw
  H=-(P+P.conj().T)/2
  print(s,t,np.linalg.eigvalsh(H))
