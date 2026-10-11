# Exact eigenstate extraction at the mass scale

Status: complete elementary operator argument and conditional BFSS interface; no conclusion about the existence question. Written 2026-10-12.

## Why a mass limit is insufficient

Let \(A_N=2Nh_N\). An affirmative answer to #70 requires a positive point of \(\sigma_{\mathrm p}(A_N)\) in one fixed compact subset of \((0,\infty)\) at arbitrarily large ranks. A candidate calculation of a limiting mass operator, even with very accurate quasimodes, needs an additional argument preserving a spectral atom at finite rank.

The following nonnegative example makes this distinction quantitative. It is a comparison model, not an approximation to BFSS.

On \(\mathcal K=\mathbb C\oplus L^2((0,\infty),dx)\), let \(M_x\) be multiplication by \(x\), choose \(e>0\), and set

\[
 v(x)=xe^{-x},\qquad
 A_t=\begin{pmatrix}e&t\langle v,\cdot\rangle\\tv&M_x\end{pmatrix},
 \qquad D(A_t)=\mathbb C\oplus D(M_x).
\]

This is self-adjoint by bounded perturbation. Direct integration gives

\[
 \|v\|^2=\frac14,\qquad
 \|x^{-1/2}v\|^2=\frac14.
\]

Completing the quadratic form yields

\[
 \langle (a,f),A_t(a,f)\rangle
 =\left\|x^{1/2}f+ta\,x^{-1/2}v\right\|^2
   +\left(e-\frac{t^2}{4}\right)|a|^2.
\]

Hence \(A_t\ge0\) whenever \(t^2\le4e\). Also

\[
 \|A_t-A_0\|=\frac{|t|}{2},\qquad
 \|(A_t-e)(1,0)\|=\frac{|t|}{2}.
\]

In particular \(A_t\) converges to \(A_0\) in norm resolvent as \(t\to0\), and \((1,0)\) is a normalized quasimode at the fixed mass \(e\).

Nevertheless, for every \(0<t<2\sqrt e\), the point spectrum of \(A_t\) is empty. To prove this, suppose \(A_t(a,f)=\lambda(a,f)\).

* If \(\lambda>0\) and \(a\ne0\), the second component forces \(f(x)=-ta\,v(x)/(x-\lambda)\). Since \(v(\lambda)>0\), this is not locally square integrable.
* If \(\lambda>0\) and \(a=0\), multiplication by \(x\) has no eigenvector, so \(f=0\).
* At \(\lambda=0\), the second component gives \(f=-tae^{-x}\), and the first gives \((e-t^2/4)a=0\). Strict inequality forces the zero vector.
* Negative eigenvalues are excluded by nonnegativity.

For any sequence \(t_N\downarrow0\), define the toy rank Hamiltonian \(\widetilde h_N=A_{t_N}/(2N)\). It has no positive eigenvalue, while

\[
 \left\|\left(\widetilde h_N-\frac{e}{2N}\right)(1,0)\right\|
 =\frac{t_N}{4N}.
\]

The residual can decay faster than any requested rate by choosing \(t_N\) accordingly. Even a common Hilbert space, norm-resolvent convergence of the mass operator, and these quasimodes therefore do not imply #70. This example also shows why an arbitrarily small nonzero decay width cannot be replaced by an exact zero width.

## Open-channel condition

For a candidate finite-rank channel decomposition, write an operator schematically as

\[
 H=\begin{pmatrix}H_c&V^*\\V&H_o\end{pmatrix}.
\]

If \((u,w)\) is an exact eigenvector at real \(E\), it must satisfy

\[
 (H_o-E)w=-Vu,\qquad (H_c-E)u+V^*w=0.
\]

Thus \(Vu\) must lie in the actual operator range of \(H_o-E\), with a square-integrable inverse image. This is stronger than the existence of an outgoing generalized inverse.

When a limiting absorption principle and suitable channel regularity justify boundary values, the Feshbach equation becomes

\[
 [H_c-E-V^*(H_o-E-i0)^{-1}V]u=0,
\]

and its imaginary part requires

\[
 \langle u,\Gamma(E)u\rangle=0,\qquad
 \Gamma(E)=\pi V^*\delta(H_o-E)V\ge0.
\]

This is only a conditional interface for BFSS: no such global finite-rank decomposition or limiting absorption estimate has been established here. Its meaning is concrete. An affirmative construction needs an exact non-radiating vector satisfying both this condition and the real equation. A negative argument could prove that every proposed core vector couples to an open channel, while also treating eigenvectors with zero component in the proposed core space. Rotation-channel availability alone proves neither assertion.

## Consequence for the embedding route

The formal mass scale in [channel-scaling.md](channel-scaling.md) is a useful candidate mechanism. Before attempting numerical precision on its collective levels, one must decide which structural argument could retain exact finite-rank atoms after the omitted modes are restored. The representation result in [rank-geometry.md](rank-geometry.md) removes the simplest large-rank protection argument based on an absent Spin(9) channel. It does not prove that the actual coupling \(V\) or \(\Gamma(E)\) is nonzero.

The next useful target is therefore an explicit coupling or exact decoupling identity for a principal-embedding state, or a different reducing subspace whose spectral behavior can be controlled. A resonance construction by itself would leave the original question unresolved.
