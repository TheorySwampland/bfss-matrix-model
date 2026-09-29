# Gibbs block irreducibility

At fixed positive mass and temperature, the actual full-singlet Gibbs position measure assigns exponentially small probability to a tuple admitting an almost reducing block of macroscopic rank. The block subspace is arbitrary and may depend on the configuration. No normal-coordinate tube, spectral separation, or prior localization near commuting matrices is assumed.

The result combines the actual Gaussian heat domination in [radial-core-reduction.md](radial-core-reduction.md) with a finite-dimensional covering argument. A deterministic coarea consequence then controls the bulk spectral width of every low-inertia color generator, while explicitly retaining the possibility of low-rank spikes. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read in full.

## Statement

Write \(d=N^2-1\), \(D=9d\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and let \(\mu_{N,m,\beta}\) be the position probability measure of the original singlet Gibbs state. For an orthogonal complex color projection \(P\), put

\[
\ell_P(X)^2
=\sum_{I=1}^9\|[P,X_I]\|_{\rm HS}^2.
\tag{1}
\]

This is exactly the squared Hilbert–Schmidt norm of the cross-block part of the tuple in the decomposition \(P\oplus(1-P)\).

Fix \(m>0\), a compact interval \(J\Subset(0,\infty)\) of inverse temperatures, \(0<\eta<1/2\), and \(\gamma>0\). There exist constants \(K<\infty\) and \(\varepsilon>0\), independent of rank and of \(\beta\in J\), such that, for all sufficiently large \(N\),

\[
\boxed{
\mu_{N,m,\beta}\left(
R^2>KN
\ \text{or}\
\exists P:\quad
\eta N\le\operatorname{rank}P\le(1-\eta)N,\
\ell_P(X)\le\varepsilon\sqrt N
\right)
\le 2e^{-\gamma N^2}.
}
\tag{2}
\]

The set is measurable: at each fixed rank the projection Grassmannian is compact and \(\ell_P(X)\) is jointly continuous, so its minimum over \(P\) is continuous in \(X\). It is invariant under simultaneous gauge conjugation. The constant \(\varepsilon\) may become very small as the mass varies; the theorem is not uniform as \(m\downarrow0\).

## Actual Gaussian domination

Set

\[
\Omega=\frac m{\sqrt2},\qquad
q_{\beta,m}=\Omega\tanh(\beta\Omega/2),\qquad
e_0(m)=\frac{27}{4}+\frac{9m^2}{8},
\]

\[
A_{\beta,m}
=8\log2+\frac{32\beta}{m^2}+\beta e_0(m)
-9\log[2\sinh(\beta\Omega/2)].
\tag{3}
\]

Let \(\nu_{N,q}\) be the centered Gaussian probability measure on the \(D\) real traceless matrix coordinates, with density

\[
d\nu_{N,q}(X)
=\left(\frac{Nq}{\pi}\right)^{D/2}
e^{-NqR^2}\,dX.
\tag{4}
\]

Each real coordinate has variance \(1/(2Nq)\). The matrix heat-kernel bound and genuine singlet Gaussian trial lower bound in the radial-core source imply, for every measurable position set \(B\),

\[
\mu_{N,m,\beta}(B)
\le e^{dA_{\beta,m}}\nu_{N,q_{\beta,m}}(B).
\tag{5}
\]

Indeed, the full matrix potential is bounded below by \(Nm^2R^2/4-32d/m^2\). Matrix Feynman–Kac norm domination bounds its diagonal kernel by the scalar frequency-\(\Omega\) oscillator kernel, multiplied by \(e^{32\beta d/m^2}\). Taking the fermion trace costs \(2^{8d}\). The scalar oscillator trace is \([2\sinh(\beta\Omega/2)]^{-9d}\), and its normalized diagonal is (4). Finally, the physical partition function is at least \(e^{-\beta d e_0(m)}\).

The passage from ambient heat to actual singlet probability uses \(0\le P_s e^{-\beta H}\le e^{-\beta H}\), followed by a position-indicator sandwich and a positive trace. It does not require a position indicator to commute with the Hamiltonian. In particular, (5) also applies to the individual net events below, even though a fixed color projection does not define a gauge-invariant event.

On \(J\), put

\[
q_-=\min_J q_{\beta,m}>0,\qquad
q_+=\max_J q_{\beta,m}<\infty,\qquad
A_+=\max_J\max\{A_{\beta,m},0\}.
\tag{6}
\]

The half-exponent Gaussian Chernoff bound gives

\[
\mu_{N,m,\beta}\{R^2>KN\}
\le
\exp\!\left[
N^2\left(A_++\frac92\log2-\frac{q_-K}{2}\right)
\right].
\tag{7}
\]

Choose \(K\ge1\) large enough that the bracket is at most \(-2\gamma\). This choice is fixed for the remainder of the proof.

## Projection net

For \(1\le n\le N/2\), every rank-\(n\) projection has the form \(P=UU^*\), where \(U:\mathbb C^n\to\mathbb C^N\) is an isometry. In the real \(2Nn\)-dimensional space of complex \(N\)-by-\(n\) matrices equipped with operator norm, a maximal \(\delta\)-separated set of such isometries has cardinality at most

\[
\mathscr N_{N,n}(\delta)\le(1+2/\delta)^{2Nn}.
\tag{8}
\]

To see this, the open operator-norm balls of radius \(\delta/2\) around the selected isometries are disjoint and lie in the ball of radius \(1+\delta/2\). Lebesgue volume scales with exponent \(2Nn\). Maximality supplies a \(\delta\)-net whose centers remain actual isometries. No comparison between Hilbert–Schmidt and operator norm is made here.

For two such isometries,

\[
\|UU^*-VV^*\|_{\rm op}\le2\|U-V\|_{\rm op},
\]

\[
|\ell_P(X)-\ell_Q(X)|
\le 2\|P-Q\|_{\rm op}R.
\tag{9}
\]

The second inequality follows by applying the triangle inequality to the tuple of commutators and using \(\|[P-Q,X_I]\|_{\rm HS}\le2\|P-Q\|_{\rm op}\|X_I\|_{\rm HS}\).

Take \(0<\varepsilon\le1\) and \(\delta=\varepsilon/(4\sqrt K)\). On \(R^2\le KN\), the existence of a rank-\(n\) projection with \(\ell_P(X)\le\varepsilon\sqrt N\) implies the existence of a net projection \(Q\) with

\[
\ell_Q(X)\le2\varepsilon\sqrt N,\qquad
\mathscr N_{N,n}\le(1+8\sqrt K/\varepsilon)^{2Nn}.
\tag{10}
\]

## Fixed-projection small ball

At fixed \(Q\), the cross-block Hermitian subspace in each of the nine matrices has \(2n(N-n)\) real dimensions. It is orthogonal to the block-diagonal subspace and is unaffected by the traceless constraint. Since the commutator norm equals the cross-block norm, under (4)

\[
2Nq\,\ell_Q(X)^2\sim\chi^2_h,
\qquad h=18n(N-n).
\tag{11}
\]

For \(0<x<h\), the Laplace-transform Chernoff bound gives

\[
\Pr\{\chi_h^2\le x\}
\le(e x/h)^{h/2}.
\]

For completeness, optimize \(e^{tx}(1+2t)^{-h/2}\) at \(t=(h/x-1)/2\), and drop the favorable factor \(e^{-x/2}\). With \(f=n/N\), taking \(x=8q\varepsilon^2N^2\) gives

\[
\nu_{N,q}\{\ell_Q\le2\varepsilon\sqrt N\}
\le
\left(\frac{4e q\varepsilon^2}{9f(1-f)}\right)^{9f(1-f)N^2},
\tag{12}
\]

provided \(8q\varepsilon^2<18f(1-f)\).

Replace a projection of rank greater than \(N/2\) by its complement, which has the same leakage. Combining (5), (10), (12) and a union bound over at most \(N\) ranks yields

\[
\begin{aligned}
&\mu_{N,m,\beta}\left\{
R^2\le KN,\quad
\exists P:\eta N\le\operatorname{rank}P\le(1-\eta)N,\
\ell_P\le\varepsilon\sqrt N
\right\}\\
&\quad\le
N\exp\left[
N^2\left(
A_+
+\sup_{\eta\le f\le1/2}\Phi_{\varepsilon,K,q_+}(f)
\right)\right],
\end{aligned}
\tag{13}
\]

where

\[
\Phi_{\varepsilon,K,q}(f)
=2f\log(1+8\sqrt K/\varepsilon)
+9f(1-f)\log\left(\frac{4e q\varepsilon^2}{9f(1-f)}\right).
\tag{14}
\]

This explicit bound is already uniform in all color subspaces. For \(0<\varepsilon\le1\),

\[
\Phi_{\varepsilon,K,q_+}(f)
\le
-[18f(1-f)-2f]\log(1/\varepsilon)+C_{K,q_+,\eta}
\le-7\eta\log(1/\varepsilon)+C_{K,q_+,\eta}.
\tag{15}
\]

Here the remaining terms are bounded on the compact interval \([\eta,1/2]\), and \(18f(1-f)-2f=f(16-18f)\ge7f\). Choose \(\varepsilon\) sufficiently small that (12) applies throughout this interval and the final bracket in (13) is at most \(-2\gamma\). For all sufficiently large \(N\), \(Ne^{-2\gamma N^2}\le e^{-\gamma N^2}\). Adding (7) proves (2).

## Bulk color inertia

The following deterministic consequence explains both the strength and the limitation of the probabilistic result. Suppose \(R^2\le KN\) and

\[
\ell_P(X)^2\ge\varepsilon^2N
\quad\text{whenever}\quad
k\le\operatorname{rank}P\le N-k,
\tag{16}
\]

where \(1\le k\le N/2\) is an integer. For any Hermitian color generator \(B\), let \(b_1\le\cdots\le b_N\) be its eigenvalues and define its orbit inertia

\[
\mathcal E_X(B)=\sum_I\|[B,X_I]\|_{\rm HS}^2.
\]

Then

\[
\boxed{
\mathcal E_X(B)\ge
\frac{\varepsilon^4}{K}\,
N(b_{N-k+1}-b_k)^2.
}
\tag{17}
\]

To prove this, diagonalize \(B\) and put \(w_{ab}=\sum_I|(X_I)_{ab}|^2\). The exact coarea identity and Cauchy–Schwarz give

\[
\begin{aligned}
\int_{\mathbb R}
\ell_{\mathbf1_{(t,\infty)}(B)}(X)^2\,dt
&=\sum_{a,b}w_{ab}|b_a-b_b|\\
&\le
\left(\sum_{a,b}w_{ab}\right)^{1/2}
\left(\sum_{a,b}w_{ab}|b_a-b_b|^2\right)^{1/2}\\
&=R\sqrt{\mathcal E_X(B)}.
\end{aligned}
\tag{18}
\]

For almost every \(t\) strictly between \(b_k\) and \(b_{N-k+1}\), the spectral projection in (18) has rank between \(k\) and \(N-k\). Therefore its integral is at least \(\varepsilon^2N(b_{N-k+1}-b_k)\). This proves (17), including degenerate spectra.

Equivalently, each such generator admits a decomposition

\[
B=cI+B_{\rm small}+E,\qquad
\operatorname{rank}B_{\rm small}\le2(k-1),\qquad
\|E\|_{\rm op}
\le\frac12\sqrt{
\frac{K\mathcal E_X(B)}{\varepsilon^4N}
}.
\tag{19}
\]

Take \(c=(b_k+b_{N-k+1})/2\), assign the outer \(k-1\) eigenvalues at each end to \(B_{\rm small}\), and leave the central deviations in \(E\). No tracelessness or bound on the largest eigenvalue is needed. In (2), one may use \(k=\lceil\eta N\rceil\), for all sufficiently large \(N\), to obtain (17)–(19) simultaneously for every Hermitian generator on the high-probability event.

## Bulk orbit spectrum

Define the positive operator on the real Hilbert space of traceless Hermitian color matrices

\[
\mathcal L_X B=\sum_I[X_I,[X_I,B]],
\qquad
\langle B,\mathcal L_XB\rangle_{\rm HS}=\mathcal E_X(B).
\tag{20}
\]

On the deterministic event (16), set \(\lambda_*=\varepsilon^4/K\), and let \(\mathcal S_X\) be the spectral subspace of \(\mathcal L_X\) for eigenvalues in \([0,\lambda_*]\). Its dimension obeys

\[
\boxed{
\dim_{\mathbb R}\mathcal S_X\le256rN,
\qquad r=2(k-1).
}
\tag{21}
\]

In particular, with \(k=\lceil\eta N\rceil\), at most \(512\eta N^2\) adjoint directions have inertia at most \(\lambda_*\), on the event in (2).

Indeed, every \(B\in\mathcal S_X\) satisfies \(\mathcal E_X(B)\le\lambda_*\|B\|_{\rm HS}^2\). Equation (17) bounds its central spectral width by \(\|B\|_{\rm HS}/\sqrt N\). Subtract the midpoint \(c\) used in (19). Since \(\operatorname{Tr}B=0\),

\[
\begin{aligned}
\|B\|_{\rm HS}^2
&\le\sum_i(b_i-c)^2\\
&\le\frac14\|B\|_{\rm HS}^2+4r\|B\|_{\rm op}^2.
\end{aligned}
\]

Here there are at most \(r\) outer eigenvalues, and \(|b_i-c|\le2\|B\|_{\rm op}\). Therefore

\[
\|B\|_{\rm HS}^2\le\frac{16}{3}r\|B\|_{\rm op}^2
\quad\text{for every }B\in\mathcal S_X.
\tag{22}
\]

For any real \(s\)-dimensional linear subspace of traceless Hermitian matrices, form the standard Gaussian \(G=\sum_{j=1}^s g_jB_j\) in an orthonormal Hilbert–Schmidt basis. For a complex unit vector \(v\), Bessel's inequality gives

\[
\operatorname{Var}(v^*Gv)
=\sum_j|\operatorname{Tr}(B_jvv^*)|^2\le1.
\]

A \(1/4\)-net of the complex unit sphere has at most \(9^{2N}\) points, by the same elementary volume argument in real dimension \(2N\). The Hermitian quadratic-form approximation gives \(\|G\|_{\rm op}\le2\max_v|v^*Gv|\) on that net. Consequently

\[
\Pr\{\|G\|_{\rm op}>t\}
\le\min\{1,2\exp(2N\log9-t^2/8)\},
\]

\[
\mathbb E\|G\|_{\rm op}^2
\le16N\log9+8\log2+8
\le48N,\qquad N\ge2.
\tag{23}
\]

Apply (22) to this Gaussian in \(\mathcal S_X\), and use \(\mathbb E\|G\|_{\rm HS}^2=s\). This proves (21).

Let \(F_X(a)=(N^2-1)^{-1}\operatorname{Tr}\mathbf1_{[0,a]}(\mathcal L_X)\). The probabilistic theorem and (21) give the actual Gibbs consequence

\[
\boxed{
\lim_{a\downarrow0}\limsup_{N\to\infty}
\sup_{\beta\in J}
\mathbb E_{\mu_{N,m,\beta}}F_X(a)=0.
}
\tag{24}
\]

For each fixed \(\eta>0\), use its \(\lambda_*>0\). At any \(a\le\lambda_*\), the expectation is at most \(512\eta N^2/(N^2-1)+2e^{-\gamma N^2}\) for sufficiently large \(N\). First take the rank upper limit, then send \(\eta\downarrow0\). Monotonicity in \(a\) proves (24). This is a bulk statement about the spectrum of the actual orbit inertia; it gives no uniform smallest-eigenvalue bound.

## Scope for rank comparison

The theorem excludes approximate reducing blocks whose two ranks are both macroscopic. It is an actual global position-probability bound, rather than a local Dirichlet estimate or a property of selected trial states. The proof does not assume a positive Euclidean fermion weight; it uses norm domination only after the full matrix heat operator has been formed.

Equation (19) gives coercivity of color inertia modulo a scalar and a matrix of small relative rank. It does not provide a positive lower bound for the smallest eigenvalue of the full orbit Gram operator. A generator concentrated on fewer than \(\eta N\) colors can still evade the conclusion. The choice of its exceptional color space may depend on the generator; no common gauge frame or common deleted corner has been constructed.

Consequently these estimates do not yet neutralize the gauge charge of an actual corner density, compare different ranks, or prove uniqueness of a limiting pressure. They also give no mass-uniform irreducibility scale, no mass-independent radius, and no target low-temperature coefficient.

## Review

The projection-net, small-ball and coarea arguments were independently derived and checked by the correlation collaborator before recording this source. The collaborator also supplied the Gaussian-subspace argument for the bulk orbit spectrum, which the root independently rederived. The [complete independent source audit](gibbs-block-irreducibility-review.md) passes all twenty-four equations, constants, measure and scope assertions.
