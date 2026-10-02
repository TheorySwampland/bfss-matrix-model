# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.3"]
# ///

"""Audit the complete off-locus divergence in the three-color ordered chart.

Run from the repository root:
    uv run research/bfss-low-temperature-energy/work/ordered-oblique-divergence-check.py

The deterministic seed is 4317. Only NumPy is needed. The independent check
of the actual quadratic Hessian expands commutators of full 3-by-3 matrices;
the moving divergence then uses central differences in all 32 block
directions. Printed errors are numerical diagnostics, not a symbolic proof.
"""

import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, solve

s2=np.sqrt(2.0)
E=[np.array([[1,0],[0,-1]],complex)/s2,
   np.array([[0,1],[1,0]],complex)/s2,
   np.array([[0,-1j],[1j,0]],complex)/s2,
   np.sqrt(1.5)*np.eye(2)]

def hsqrt(A):
    vals, vecs=eigh((A+A.conj().T)/2)
    if vals[0] <= 0:
        raise ValueError(('nonpositive', vals[0]))
    return (vecs*np.sqrt(vals))@vecs.conj().T

def coefficient(D, full=False):
    S=sum(d@d for d in D)
    A=D[0]@D[0]
    L=-np.vstack(D[1:])
    G=np.eye(16)+L@solve(A,L.conj().T)
    K=np.zeros((16,16),complex)
    for j in range(8):
        for k in range(8):
            K[2*j:2*j+2,2*k:2*k+2]=(S if j==k else 0)+D[j+1]@D[k+1]-2*D[k+1]@D[j+1]
    Gh=hsqrt(G)
    Om=hsqrt(Gh@K@Gh)
    F=Gh@Om@solve(Gh,np.eye(16))
    T=solve(S,L.conj().T@F)
    if full:
        return T,G,K,Gh,eigvalsh(K)[0]
    return T

def quadratic_direct(D,y):
    B=[]
    Y=[np.zeros((3,3),complex)]
    for d in D:
        b=np.zeros((3,3),complex)
        b[:2,:2]=d
        b-=np.trace(b)*np.eye(3)/3
        B.append(b)
    for j in range(8):
        z=y[2*j:2*j+2]/s2
        yy=np.zeros((3,3),complex)
        yy[:2,2]=z
        yy[2,:2]=z.conj()
        Y.append(yy)
    out=0.
    for i in range(9):
        for j in range(i+1,9):
            c=B[i]@B[j]-B[j]@B[i]
            lin=B[i]@Y[j]-Y[j]@B[i]+Y[i]@B[j]-B[j]@Y[i]
            quad=Y[i]@Y[j]-Y[j]@Y[i]
            out+=np.vdot(lin,lin).real+2*np.vdot(c,quad).real
    return out

def finite_divergence(r,R,h):
    D=[np.zeros((2,2),complex) for _ in range(9)]
    D[0]=r*np.eye(2,dtype=complex)
    D[1]=np.diag([R,0.]).astype(complex)
    _,G,K,Gh,kmin=coefficient(D,True)
    M=np.zeros((16,16),complex)
    minpert=1e300
    for j in range(1,9):
        for e in E:
            Dp=[d.copy() for d in D]; Dm=[d.copy() for d in D]
            Dp[j]+=h*e; Dm[j]-=h*e
            Tp,*_,kp=coefficient(Dp,True)
            Tm,*_,km=coefficient(Dm,True)
            deriv=(Tp-Tm)/(2*h)
            Aterm=np.zeros((16,16),complex)
            Aterm[2*(j-1):2*j,:]=e@deriv
            M+=(Aterm+Aterm.conj().T)/4
            minpert=min(minpert,kp,km)
    Mz=Gh@M@Gh
    return M,Mz,minpert

rng=np.random.default_rng(4317)
D=[np.zeros((2,2),complex) for _ in range(9)]
D[0]=np.eye(2);D[1]=np.diag([10.,0.])
for j in range(1,9):
    D[j]=D[j]+sum(rng.normal()*e for e in E)*1e-4
_,G,K,Gh,kmin=coefficient(D,True)
errors=[]
for trial in range(10):
    y=rng.normal(size=16)+1j*rng.normal(size=16)
    errors.append(abs(quadratic_direct(D,y)-np.vdot(y,K@y).real))
print('Actual full-matrix quartic quadratic check max abs error:',max(errors),'min K:',kmin)
for R in [0.,1.,10.,100.,1000.]:
    w=np.hypot(1.,R)
    pred=np.array([-.5*(2/w**3+1/w),-.5*(2+1/w)]+[-.5*(2/w+w),-.5*(1+1/w+w)]*7)
    print('R=',R,'pred physical=',pred[[0,1,2,3]],'pred normalized=',(pred*np.array([w*w,1]+[1]*14))[[0,1,2,3]])
    for eps in [1e-2,3e-3,1e-3,3e-4]:
        h=eps/max(1.,R)
        M,Mz,mink=finite_divergence(1.,R,h)
        diag=M.diagonal().real
        print(' h',h,'offdiag',norm(M-np.diag(diag)),'maxerr',max(abs(diag-pred)),'minK',mink,'z four',Mz.diagonal().real[[0,1,2,3]],'eigz min/max',eigvalsh(Mz)[[0,-1]])
