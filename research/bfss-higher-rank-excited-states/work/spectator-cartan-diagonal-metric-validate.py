from pathlib import Path
import json
from flint import arb,acb,ctx
ctx.prec=100
R=arb;C=acb
raw=json.loads(Path(__file__).with_name('spectator-cartan-diagonal-metric.json').read_text(),parse_float=str)
modes=[tuple(x) for x in raw['modes']];Ps=[[[R(x) for x in row] for row in mat] for mat in raw['coefficient']]
sigma=R(raw['sigma']);dim=4;N=128;cut=8
pi=R.pi();aa=R(1);bb=1/R(2).sqrt()
for _ in range(10):aa,bb=(aa+bb)/2,(aa*bb).sqrt()
alpha=aa.union(bb);nome=(-pi).exp()
cs=[16*alpha**2*n*nome**n/(1-nome**(2*n)) for n in range(1,cut+1)]
tail=16*alpha**2*nome**(cut+1)*((cut+1)-cut*nome)/((1-nome)**2*(1-nome**(2*cut+2)))
def zero():return [[C(0) for _ in range(4)] for _ in range(4)]
def scale(M,x):return [[v*x for v in row] for row in M]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
def matmul(A,B):return [[sum([A[i][k]*B[k][j] for k in range(4)],C(0)) for j in range(4)] for i in range(4)]
def trans(A):return list(map(list,zip(*A)))
def fnorm(M):return sum([abs(v).abs_upper()**2 for row in M for v in row],R(0)).sqrt()
pcoef={}
for (kind,n),P in zip(modes,Ps):
 P=[[C(x) for x in row] for row in P]
 if kind=='constant':pcoef[0]=P
 elif kind=='cos':
  pcoef[n]=add(pcoef.get(n,zero()),scale(P,R(1)/2));pcoef[-n]=add(pcoef.get(-n,zero()),scale(P,R(1)/2))
 else:
  pcoef[n]=add(pcoef.get(n,zero()),scale(P,C(0,-R(1)/2)));pcoef[-n]=add(pcoef.get(-n,zero()),scale(P,C(0,R(1)/2)))
Psum=sum([fnorm(P) for P in Ps],R(0))
P1=sum([fnorm(P)*2*n for (kind,n),P in zip(modes,Ps)],R(0))
P2=sum([fnorm(P)*(2*n)**2 for (kind,n),P in zip(modes,Ps)],R(0))
assert Psum<2800 and P1<3500

def hcoeff(mu,kap):
 w2=6*mu/(5*kap.sqrt());nu=alpha*w2.sqrt();eps=1-2/(3*kap)
 B0=zero();B0[0][2]=B0[1][3]=C(1);B0[2][0]=C(w2*mu);B0[3][1]=C(w2*mu+eps);B0[2][3]=C(2);B0[3][2]=C(-2)
 bcoef={0:B0}
 for n,c in enumerate(cs,1):
  M=zero();M[2][0]=M[3][1]=C(w2*c/2);bcoef[n]=M;bcoef[-n]=M
 h={n:scale(P,C(2*sigma,-2*n*nu)) for n,P in pcoef.items()}
 for n,B in bcoef.items():
  for m,P in pcoef.items():
   key=m+n;val=add(matmul(trans(B),P),matmul(P,B));h[key]=add(h.get(key,zero()),scale(val,-1))
 return h,w2
fullmu=R('0.456885').union(R('0.457115'));fullkap=R('0.7265196').union(R('0.7266804'))
hfull,w2full=hcoeff(fullmu,fullkap)
H2=sum([fnorm(M)*(2*n)**2 for n,M in hfull.items()],R(0))
Ploss=(pi/N)**2*P2/8
Hloss=(pi/N)**2*H2/8
Tloss=2*Psum*w2full*tail
print('precision_bits grid modes cn_cutoff',ctx.prec,N,len(modes),cut,flush=True)
for name,val in [('P_Fourier_norm_sum',Psum),('P_phase_derivative_bound',P1),('P_phase_second_bound',P2),('H_phase_second_bound',H2),('P_interpolation_loss',Ploss),('H_interpolation_loss',Hloss),('elliptic_tail_loss',Tloss)]:print(name,str(val),flush=True)
assert Ploss<4
assert Hloss+Tloss<R(1)/20

def ldl(M,floor):
 D=[];L=[[R(int(i==j)) for j in range(4)] for i in range(4)]
 for i in range(4):
  d=M[i][i]-floor-sum([L[i][k]**2*D[k] for k in range(i)],R(0))
  assert d>0,('pivot',i,str(d))
  D.append(d)
  for j in range(i+1,4):L[j][i]=(M[j][i]-sum([L[j][k]*L[i][k]*D[k] for k in range(i)],R(0)))/d
 return [d.lower() for d in D]
def evalp(ph):
 M=[[R(0) for _ in range(4)] for _ in range(4)]
 for (kind,n),P in zip(modes,Ps):
  factor=R(1) if kind=='constant' else ((2*n*ph).cos() if kind=='cos' else (2*n*ph).sin())
  M=[[M[i][j]+factor*P[i][j] for j in range(4)] for i in range(4)]
 return M
def evalh(ph,h):
 M=[[x.real for x in row] for row in h[0]]
 for n in range(1,max(h)+1):
  z=C((2*n*ph).cos(),(2*n*ph).sin());T=h.get(n,zero())
  M=[[M[i][j]+2*(T[i][j]*z).real for j in range(4)] for i in range(4)]
 return M
minP=None;minH=None
for j in range(N):
 piv=ldl(evalp(pi*j/N),R(20));val=min(piv);minP=val if minP is None or val<minP else minP
print('P vertex floor20 minLDLpivot',str(minP),flush=True)
# Subdivision controls parameter dependence in the vertex enclosures.
mu0=R('0.456885');mu1=R('0.457115');k0=R('0.7265196');k1=R('0.7266804')
for ib in range(32):
 for jb in range(8):
  mul=mu0+(mu1-mu0)*ib/32;muh=mu0+(mu1-mu0)*(ib+1)/32
  kal=k0+(k1-k0)*jb/8;kah=k0+(k1-k0)*(jb+1)/8
  h,w2=hcoeff(mul.union(muh),kal.union(kah))
  for j in range(N):
   piv=ldl(evalh(pi*j/N,h),R(11)/20);val=min(piv);minH=val if minH is None or val<minH else minH
  print('certified parameter band',ib,jb,flush=True)
print('H vertex floor11/20 minLDLpivot',str(minH),flush=True)
print('continuous P lower bound',str(R(20)-Ploss),flush=True)
print('continuous H lower bound',str(R(11)/20-Hloss-Tloss),flush=True)
print('CERTIFIED: P >= 16 I, ||P|| < 2800, ||P_phase|| < 3500, -nu P_phase-B^T P-P B+P/100 >= I/2 throughout accepted parameters and all phases',flush=True)
