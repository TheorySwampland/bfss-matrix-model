import json, math, time
from pathlib import Path
from fractions import Fraction as Fr
from flint import arb, acb, ctx
ctx.prec=80
obj=json.loads(Path(__file__).with_name('spectator-circular-cone-certificate.json').read_text())
freq=[(int(m),int(n),typ) for m,n,typ in obj['frequency']]
Qs=[[[arb(x) for x in row] for row in mat] for mat in obj['Q']]
def verify(rho_left,rho_right):
 shift=arb(obj['shift']);rho=arb(str((rho_left+rho_right)/2),str((rho_right-rho_left)/2));Ndim=6
 # Exact rational containment in the pre-existing coefficient enclosure.
 rlo=Fr(obj['rho_lower']);rhi=Fr(obj['rho_upper'])
 assert rlo**4 < 12*Fr('0.456885')**2/(25*Fr('0.7266804'))
 assert rhi**4 > 12*Fr('0.457115')**2/(25*Fr('0.7265196'))
 def zero():return [[acb(0) for j in range(6)] for i in range(6)]
 def addto(d,k,M,f=acb(1)):
  if k not in d:d[k]=zero()
  for i in range(6):
   for j in range(6):d[k][i][j]+=f*M[i][j]
 def realcomplex(M):return [[acb(x) for x in row] for row in M]
 Qf={}
 for (m,n,typ),Q in zip(freq,Qs):
  if (m,n)==(0,0):addto(Qf,(0,0),realcomplex(Q));continue
  factor=acb(arb('0.5')) if typ=='c' else acb(0,arb('-0.5'))
  addto(Qf,(m,n),realcomplex(Q),factor)
  addto(Qf,(-m,-n),realcomplex(Q),factor.conjugate())
 # Exact harmonic odd system: x'' + rho²(K_s(theta)+G_a(psi)/7)x=0.
 h=(4*rho*rho-1).sqrt();a=arb(5)/2;b=5*rho;c=3*arb(5).sqrt()*h/2
 K0=[[a*a/2,arb(0),a*c/2],[arb(0),b*b/2,arb(0)],[a*c/2,arb(0),c*c/2+arb(15)/2]]
 Kc=[[a*a/2,arb(0),a*c/2],[arb(0),-b*b/2,arb(0)],[a*c/2,arb(0),c*c/2+arb(15)/2*(1-4*rho*rho)]]
 Ks=[[arb(0),a*b/2,arb(0)],[a*b/2,arb(0),b*c/2],[arb(0),b*c/2,arb(0)]]
 for i,k in enumerate([5,5,7]):K0[i][i]+=arb(k)/7
 Kpc=[[arb(0),arb(0),arb(15).sqrt()/7],[arb(0),arb(0),arb(0)],[arb(15).sqrt()/7,arb(0),arb(0)]]
 Kps=[[arb(0),arb(0),arb(0)],[arb(0),arb(0),arb(15).sqrt()/7],[arb(0),arb(15).sqrt()/7,arb(0)]]
 def kin(M,mean=False):
  out=zero()
  for i in range(3):
   for j in range(3):out[i+3][j]=-rho*rho*M[i][j]
  if mean:
   for i in range(3):out[i][i+3]=acb(1)
  return out
 Af={(0,0):kin(K0,True)}
 for k,M,typ in [((1,0),Kc,'c'),((1,0),Ks,'s'),((0,1),Kpc,'c'),((0,1),Kps,'s')]:
  f=acb(arb('0.5')) if typ=='c' else acb(0,arb('-0.5'))
  addto(Af,k,kin(M),f);addto(Af,(-k[0],-k[1]),kin(M),f.conjugate())
 Hf={}
 for (m,n),Q in Qf.items():addto(Hf,(m,n),Q,acb(-2*shift,2*(m+rho*n)))
 for ka,A in Af.items():
  for kq,Q in Qf.items():
   M=zero()
   for i in range(6):
    for j in range(6):
     for l in range(6):M[i][j]+=A[l][i]*Q[l][j]+Q[i][l]*A[l][j]
   addto(Hf,(ka[0]+kq[0],ka[1]+kq[1]),M)
 def frob(M):
  return sum((abs(z)**2 for row in M for z in row),arb(0)).sqrt()
 Bt=sum(((2*m)**2*frob(M) for (m,n),M in Hf.items()),arb(0))
 Bp=sum(((2*n)**2*frob(M) for (m,n),M in Hf.items()),arb(0))
 Qbound=sum((frob(M) for M in Qf.values()),arb(0))
 print('rho',rho,'H Fourier count',len(Hf),flush=True)
 print('second-derivative Frobenius bounds',Bt,Bp,'Qnorm bound',Qbound,flush=True)
 # Bilinear interpolation between certified corner matrices on a torus grid:
 # ||H - H_interpolant|| <= (pi/N)^2 (Bt+Bp)/8.
 N=128
 interp=(arb.pi()/N)**2*(Bt+Bp)/8
 print('N',N,'interpolation error',interp,flush=True)
 # Require H at every grid corner >= 1/2 I; interpolation then gives global margin.
 margin=arb(1)/2
 half=[(k,M) for k,M in Hf.items() if k[0]>0 or(k[0]==0 and k[1]>0)]
 H0=Hf[(0,0)]
 # all phases at grid nodes reduce exactly mod N
 cos=[(2*arb.pi()*j/N).cos() for j in range(N)]
 sin=[(2*arb.pi()*j/N).sin() for j in range(N)]
 def ldl_positive(H):
  L=[[arb(0) for _ in range(6)] for _ in range(6)];D=[]
  for i in range(6):
   p=H[i][i]-sum((L[i][k]**2*D[k] for k in range(i)),arb(0))
   if not p>0:return False,p
   D.append(p);L[i][i]=arb(1)
   for j in range(i+1,6):L[j][i]=(H[j][i]-sum((L[j][k]*L[i][k]*D[k] for k in range(i)),arb(0)))/p
  return True,min((d.lower() for d in D))
 smallest=arb(100000);started=time.time()
 for it in range(N):
  for ip in range(N):
   H=[[H0[i][j].real for j in range(6)] for i in range(6)]
   for (m,n),M in half:
    idx=(m*it+n*ip)%N;co=cos[idx];si=sin[idx]
    for i in range(6):
     for j in range(i+1):H[i][j]+=2*(M[i][j].real*co-M[i][j].imag*si)
   for i in range(6):H[i][i]-=margin
   ok,p=ldl_positive(H)
   if not ok:
    print('FAIL',it,ip,'pivot',p,'seconds',time.time()-started,flush=True);raise SystemExit(1)
   if p<smallest:smallest=p
  if it%16==15:print('verified rows',it+1,'min pivot',smallest,'seconds',time.time()-started,flush=True)
 assert margin-interp>0
 print('GLOBAL H LOWER',margin-interp,'normQ',Qbound,'strict growth above shift',(margin-interp)/(2*Qbound),flush=True)
 # Exact rational inertia of Q at theta=psi=0.
 Qzero=[[sum((Fr(obj['Q'][k][i][j]) for k,(_,_,typ) in enumerate(freq) if typ=='c'),Fr(0)) for j in range(6)] for i in range(6)]
 L=[[Fr(0) for j in range(6)] for i in range(6)];D=[]
 for i in range(6):
  p=Qzero[i][i]-sum((L[i][k]**2*D[k] for k in range(i)),Fr(0));assert p
  D.append(p);L[i][i]=Fr(1)
  for j in range(i+1,6):L[j][i]=(Qzero[j][i]-sum((L[j][k]*L[i][k]*D[k] for k in range(i)),Fr(0)))/p
 print('exact rational Q inertia',sum(d>0 for d in D),sum(d<0 for d in D),'pivots approx',[float(d) for d in D],flush=True)

for band in range(8):
 left=Fr(obj["rho_lower"])+(Fr(obj["rho_upper"])-Fr(obj["rho_lower"]))*band/8
 right=Fr(obj["rho_lower"])+(Fr(obj["rho_upper"])-Fr(obj["rho_lower"]))* (band+1)/8
 print("RHO BAND",band+1,str(left),str(right),flush=True)
 verify(left,right)
print("CERTIFIED ALL 8 RHO BANDS",flush=True)
