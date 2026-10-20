# /// script
# dependencies = ["sympy"]
# ///
"""Exact new bosonic quintic rows at r/s=3/2, with s=1.

Run with uv run --no-project binary_late_triangle_bosonic.py.
The complex-null projection is essential: a single real transverse
polarization leaves trace terms and gives the wrong physical LL row.
This certificate does not evaluate the full decorated P004 tensor.
"""
import sympy as s
roots=((0,1),(1,0),(0,2),(2,0),(1,2),(2,1))
pols=('y','f','g')
modes=tuple((a,b,p) for a,b in roots for p in pols)
cs={m:s.Symbol('C%d%d%s'%(m[0]+1,m[1]+1,m[2])) for m in modes}
as_={m:s.Symbol('A%d%d%s'%(m[0]+1,m[1]+1,m[2])) for m in modes}
vs=tuple(cs.values())+tuple(as_.values()); n=len(modes)
weights=tuple(s.Rational(1) if {a,b}=={0,2} else s.Rational(3,2) for a,b,p in modes)
be=s.diag(-s.Rational(1,2),0,s.Rational(1,2)); by=s.diag(0,s.sqrt(2),0)
t={p:s.zeros(3) for p in pols}; mom={p:s.zeros(3) for p in pols}
for a,b,p in modes:
    w=weights[modes.index((a,b,p))]; scale=3 if p=='y' and {a,b}!={0,2} else 1
    t[p][a,b]=scale*(cs[a,b,p]+as_[b,a,p])/s.sqrt(2*w)
    mom[p][a,b]=s.I*s.sqrt(w/2)*(cs[a,b,p]-as_[b,a,p])/scale
comm=lambda a,b:a*b-b*a
orb=sum((comm(t[p],mom[p]) for p in pols),s.zeros(3))
p0=s.zeros(3);p1=s.zeros(3)
for a,b in roots:
    de=be[a,a]-be[b,b];dy=by[a,a]-by[b,b]
    p0[a,b]=-dy*mom['y'][a,b]/de;p1[a,b]=-orb[a,b]/de
C3=-sum(s.trace(comm(by,t[p])*comm(t['y'],t[p])) for p in ('f','g'))+s.trace(p0*p1)
Q4=-sum(s.trace(comm(t[p],t[q])**2) for j,p in enumerate(pols) for q in pols[j+1:])/2+s.trace(p1*p1)/2
convert=lambda e:{k:s.simplify(v) for k,v in s.Poly(s.expand(e),*vs).terms() if v!=0}
C=convert(C3);Q=convert(Q4)
print('sizes',len(C),len(Q),flush=True)
S={}
for k,v in C.items():
    de=sum(weights[i]*(k[i]-k[n+i]) for i in range(n))
    if de==0: raise ValueError(('resonant cubic',k,v))
    S[k]=-v/de

def bracket(F,G):
    out={}
    for a,x in F.items():
        for b,y in G.items():
            for i in range(n):
                z=a[n+i]*b[i]-a[i]*b[n+i]
                if z:
                    k=list(map(sum,zip(a,b)));k[i]-=1;k[n+i]-=1;k=tuple(k)
                    out[k]=out.get(k,0)+z*x*y
    return {k:s.simplify(v) for k,v in out.items() if s.simplify(v)!=0}
D=bracket(C,S); print('quartic bracket',len(D),flush=True)
# Extract only requested root T+ -> P target exponents.
targets=[]
for p in ('f','g'):
  for q in ('f','g'):
    for nf in range(3):
      ng=2-nf
      mono=as_[0,1,p]*as_[1,2,q]*cs[0,2,'f']**nf*cs[0,2,'g']**ng*cs[2,0,'y']
      k=s.Poly(mono,*vs).monoms()[0]
      weight=(s.I if p=='g' else 1)*(s.I if q=='g' else 1)*(-s.I)**ng/s.Integer(4)
      targets.append((p+q+str(nf),k,weight))

def bracket_target(F,G,k):
    out=0
    # a+b=k+e_i+e_ni
    for a,x in F.items():
        for i in range(n):
            b=[k[j]-a[j]+(j==i)+(j==n+i) for j in range(2*n)]
            if min(b)<0:continue
            b=tuple(b);y=G.get(b)
            if y is not None:
                z=a[n+i]*b[i]-a[i]*b[n+i]
                if z:out+=z*x*y
    return s.simplify(out)
qtotal=s.S.Zero;dtotal=s.S.Zero
for name,k,weight in targets:
    q=bracket_target(Q,S,k);d=bracket_target(D,S,k)/3
    print(name,'H2S1=',q,'triple=',s.simplify(d),'total=',s.simplify(q+d),flush=True)

    qtotal+=weight*q;dtotal+=weight*d
print('NULL_LL',s.simplify(qtotal),s.simplify(dtotal),s.simplify(qtotal+dtotal),flush=True)
assert s.simplify(qtotal-s.Rational(8,3)) == 0
assert s.simplify(dtotal+s.Rational(8,3)) == 0
assert s.simplify(qtotal+dtotal) == 0

# The RR source has two bosonic short-root orders.  The displayed
# real f component has one incoming and one newly created z, so its
# coefficient equals the complex-null row without a trace ambiguity.
for p, q in (('y','f'), ('f','y')):
    mono=as_[0,1,p]*as_[1,2,q]*cs[0,2,'y']**2*cs[2,0,'f']
    k=s.Poly(mono,*vs).monoms()[0]
    direct=bracket_target(Q,S,k)
    triple=s.simplify(bracket_target(D,S,k)/3)
    print('RR_BB',p+q,direct,triple,s.simplify(direct+triple),flush=True)
    assert direct == -s.Rational(11,6)
    assert triple == s.Rational(4,3)
    assert s.simplify(direct+triple) == -s.Rational(1,2)
