from pathlib import Path
import json
from flint import arb, ctx
ctx.prec=100
A=arb
DATA=Path(__file__).with_name('spectator-cartan-cone-certificate.json')
raw=json.loads(DATA.read_text(),parse_float=str)
modes=[tuple(x) for x in raw['modes']]
coef=[[A(v) for v in row] for row in raw['coefficient']]
b0=A(raw['b0'])
mu=A('0.456885').union(A('0.457115'))
kap=A('0.7265196').union(A('0.7266804'))
pi=A.pi(); agma=A(1);agmb=1/A(2).sqrt()
for _ in range(10):
 agma,agmb=(agma+agmb)/2,(agma*agmb).sqrt()
agm=agma.union(agmb)
q=(-pi).exp();omega2=6*mu/(5*kap.sqrt());nu=agm*omega2.sqrt()
a0=A(1)/4+1/(3*kap);a1=-A(1)/4+1/(3*kap)
CUT=8
cncoef=[16*agm**2*n*q**n/(1-q**(2*n)) for n in range(1,CUT+1)]
tail=16*agm**2*q**(CUT+1)*((CUT+1)-CUT*q)/((1-q)**2*(1-q**(2*CUT+2)))
# Uniform Fourier norm sums for Q and its derivatives. Sine diagonal and
# cosine off-diagonal matrices are kept separate for safe triangle bounds.
def qnorm(mx=0,my=0,directional=False):
 ans=A(2).sqrt()*abs(b0) if mx==my==0 and not directional else A(0)
 for (m,n),(aa,bb,cc) in zip(modes,coef):
  weight=A(abs(2*m))**mx*A(abs(2*n))**my
  if directional:weight*=abs(2*(m+n*nu))
  ans+=weight*((aa*aa+cc*cc).sqrt()+A(2).sqrt()*abs(bb))
 return ans
C0=qnorm();Cx=qnorm(1);Cy=qnorm(0,1);Cxx=qnorm(2);Cyy=qnorm(0,2)
# Bounds are for the truncated stiffness, which is enough for interpolation.
K0=abs(a0-omega2*mu)+abs(a1)+omega2*sum(cncoef,A(0))
Anorm=A(1).union(K0).abs_upper()
Ax=2*abs(a1);Axx=4*abs(a1)
Ay=omega2*sum([2*n*c for n,c in enumerate(cncoef,1)],A(0))
Ayy=omega2*sum([(2*n)**2*c for n,c in enumerate(cncoef,1)],A(0))
Hxx=qnorm(2,directional=True)+2*Axx*C0+4*Ax*Cx+2*Anorm*Cxx
Hyy=qnorm(0,2,directional=True)+2*Ayy*C0+4*Ay*Cy+2*Anorm*Cyy
N=128
interpolation=(pi/N)**2*(Hxx+Hyy)/8
tail_loss=2*C0*omega2*tail
print('precision_bits',ctx.prec,'grid',N,'cn_cutoff',CUT,flush=True)
for name,value in [('mu',mu),('kappa',kap),('AGM',agm),('nu',nu),('Q_norm_sum',C0),('H_theta_theta_bound',Hxx),('H_phi_phi_bound',Hyy),('interpolation_loss',interpolation),('cn_tail',tail),('tail_loss',tail_loss)]:
 print(name,str(value),flush=True)
assert C0 < 32
GRID_FLOOR=A(9)/10
FLOOR=A(3)/4
assert interpolation+tail_loss < GRID_FLOOR-FLOOR
min_p1=None;min_p2=None;max_qdet=None
# Direct interval boxes certify Q's inertia on the complete phase torus.
# Vertex values certify H; second-derivative interpolation covers each cell.
for i in range(N):
 th=pi*i/N
 thc=pi*A(2*i+1)/(2*N)+A(0, str((pi/(2*N)).upper()))
 for j in range(N):
  ph=pi*j/N
  phc=pi*A(2*j+1)/(2*N)+A(0, str((pi/(2*N)).upper()))
  qa=qc=da=db=dc=A(0);qb=b0
  qac=qcc=A(0);qbc=b0
  for (m,n),(aa,bb,cc) in zip(modes,coef):
   arg=2*(m*th+n*ph);sn=arg.sin();cs=arg.cos();freq=2*(m+n*nu)
   qa+=aa*sn;qb+=bb*cs;qc+=cc*sn
   da+=freq*aa*cs;db-=freq*bb*sn;dc+=freq*cc*cs
   argc=2*(m*thc+n*phc);snc=argc.sin();csc=argc.cos()
   qac+=aa*snc;qbc+=bb*csc;qcc+=cc*snc
  stiffness=a0+a1*(2*th).cos()-omega2*(mu+sum([c*(2*n*ph).cos() for n,c in enumerate(cncoef,1)],A(0)))
  h11=da-2*stiffness*qb;h12=db+qa-stiffness*qc;h22=dc+2*qb
  p1=h11-GRID_FLOOR
  assert p1 > 0,('pivot1',i,j,str(p1))
  p2=h22-GRID_FLOOR-h12*h12/p1
  assert p2 > 0,('pivot2',i,j,str(p2))
  detc=qac*qcc-qbc*qbc
  assert detc < 0,('detQcell',i,j,str(detc))
  lo1=p1.lower();lo2=p2.lower();up=detc.upper()
  min_p1=lo1 if min_p1 is None or lo1<min_p1 else min_p1
  min_p2=lo2 if min_p2 is None or lo2<min_p2 else min_p2
  max_qdet=up if max_qdet is None or up>max_qdet else max_qdet
 if i%32==31:print('completed theta rows',i+1,flush=True)
print('minimum interval LDL pivots',str(min_p1),str(min_p2),flush=True)
print('maximum cell determinant upper bound',str(max_qdet),flush=True)
print('continuous H lower bound',str(GRID_FLOOR-interpolation-tail_loss),flush=True)
print('CERTIFIED: H >= 3/4 I, ||Q|| < 32, det Q < 0 on all phases and accepted coefficient intervals',flush=True)
