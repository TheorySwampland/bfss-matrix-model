"""Numerical check of the moving-normal Schur Jacobian at orbit angle zero.

Run with: uv run --with numpy research/bfss-low-temperature-energy/work/check-graph-slice-schur.py
This checks finite-rank signs and normalization, not the physical Haar density.
"""

import numpy as np
from math import sqrt

def check(N, seed):
    rng=np.random.default_rng(seed)
    basis=[]; pairs=[]; kind=[]
    for k in range(1,N):
        v=np.zeros(N); v[:k]=1; v[k]=-k
        basis.append(np.diag(v/sqrt(k*(k+1))).astype(complex)); pairs.append(None); kind.append('d')
    for i in range(N):
        for j in range(i+1,N):
            t=np.zeros((N,N),complex); t[i,j]=t[j,i]=1/sqrt(2)
            basis.append(t); pairs.append((i,j)); kind.append('r')
            t=np.zeros((N,N),complex); t[i,j]=-1j/sqrt(2); t[j,i]=1j/sqrt(2)
            basis.append(t); pairs.append((i,j)); kind.append('i')
    ts=np.array(basis); d=len(ts)
    fast=[a for a,p in enumerate(pairs) if p is not None and p[1]-p[0]!=1]
    slow=[a for a in range(d) if a not in fast]
    diag=list(range(N-1)); df=len(fast)
    ds=rng.normal(size=(N,9))*5; ds-=ds.mean(axis=0)
    D=np.array([np.diag(ds[:,I]) for I in range(9)],complex)
    def coeff(X): return np.einsum('aij,Iji->Ia',ts,X).real.reshape(-1)
    def matrix(c): return np.einsum('Ia,aij->Iij',c.reshape(9,d),ts)
    def orbit(X):
        return np.stack([coeff(1j*(ts[a]@X-X@ts[a])) for a in fast],axis=1)
    omega=np.array([np.linalg.norm(ds[pairs[a][0]]-ds[pairs[a][1]]) for a in fast])
    inv=np.diag(1/omega); R=orbit(D)@inv
    normalcols=[]
    for a in fast:
        i,j=pairs[a]; u=(ds[i]-ds[j])/omega[fast.index(a)]
        _,_,vh=np.linalg.svd(u[None,:],full_matrices=True)
        for v in vh[1:]:
            cc=np.zeros((9,d)); cc[:,a]=v; normalcols.append(cc.reshape(-1))
    Z=np.stack(normalcols,axis=1)
    Y=matrix(Z@rng.normal(size=8*df)*.03)
    ac=np.zeros((9,d)); ac[:,slow]=rng.normal(size=(9,len(slow)))*.03
    ac[:,diag]=0
    A=matrix(ac)
    pdiag=np.zeros((9*d,9*d))
    for I in range(9):
        for a in diag: pdiag[I*d+a,I*d+a]=1
    def pieces(YY):
        C=pdiag@orbit(YY)@inv
        T=R.T@orbit(D+A+YY)@inv
        V=T-C.T@C
        return C,T,V
    C,T,V=pieces(Y)
    base=[]
    for I in range(9):
        for a in slow:
            H=np.zeros((9,N,N),complex); H[I]=ts[a]
            II=np.zeros_like(H)
            if a in diag:
                for i in range(N):
                    for j in range(i+1,N):
                        if j-i==1: continue
                        dv=ds[i]-ds[j]; w2=dv@dv
                        val=(ts[a,i,i]-ts[a,j,j])*Y[I,i,j]
                        II[:,i,j]=-dv*val/w2
                        II[:,j,i]=II[:,i,j].conj()
            base.append(coeff(H+II))
    B=np.stack(base,axis=1)
    jac=np.concatenate([B,Z,orbit(D+A+Y)@inv],axis=1)
    sj,lj=np.linalg.slogdet(jac); sv,lv=np.linalg.slogdet(V)
    rel=abs(np.exp(lj-lv)-1)
    # Exact derivative of the nonlinear Schur determinant on its fast normal fiber.
    grads=[]; hess=[]; Vinv=np.linalg.inv(V)
    for col in Z.T:
        E=matrix(col)
        Ca=pdiag@orbit(E)@inv; Ta=R.T@orbit(E)@inv
        Va=Ta-Ca.T@C-C.T@Ca
        Vaa=-2*Ca.T@Ca
        grads.append(np.trace(Vinv@Va))
        hess.append(np.trace(Vinv@Vaa)-np.trace(Vinv@Va@Vinv@Va))
    # Directional finite difference for the full residual determinant.
    v=rng.normal(size=Z.shape[1]); v/=np.linalg.norm(v); E=matrix(Z@v); hh=1e-4
    fp=np.linalg.slogdet(pieces(Y+hh*E)[2])[1]; fm=np.linalg.slogdet(pieces(Y-hh*E)[2])[1]
    fd=(fp-fm)/(2*hh); exact=np.dot(grads,v)
    assert rel<1e-10 and abs(fd-exact)<1e-8
    print(dict(N=N,seed=seed,ambient=9*d,fast_color=df,jacobian_relative_error=rel,
               directional_gradient_error=abs(fd-exact),log_gradient_squared=float(np.dot(grads,grads)),
               log_laplacian=float(sum(hess)),min_singular_V=float(np.linalg.svd(V,compute_uv=False)[-1])))
for N in (3,4,5):
    for seed in (18,29): check(N,seed)
