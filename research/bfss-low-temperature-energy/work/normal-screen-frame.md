# Normal screen frame

An imaginary scalar in one spatial coordinate gives an explicit global unitary trivialization of the eight-direction cross normal bundle. The construction is equivariant under the residual \(U(n)\times U(1)\), is exactly isometric, and has a summed squared corner-derivative bound \(Cn/c\), independent of the spectator rank \(q\). It therefore resolves the linear frame and Gram-matrix issue identified in [fixed-spectator-tube.md](fixed-spectator-tube.md). It does not supply a normal-support cutoff, the complete tube Jacobian estimates, or a physical interacting energy comparison.

The complete [entry](../ENTRY.md) and [fixed spectator tube](fixed-spectator-tube.md) were read. The proof below is finite-dimensional and does not use a bundle compactness or topological triviality theorem. Equations (1)–(20) passed the [independent review](normal-screen-frame-review.md).

## Statement

Put \(W=M_{n,q}(\mathbb C)\), with its complex Hilbert–Schmidt inner product, and \(\mathscr W=W^{\oplus9}\). For Hermitian tuples \(A,B\), define the self-adjoint operators

\[
L_I Z=A_I Z-ZB_I,\qquad
L:W\longrightarrow\mathscr W,\quad LZ=(L_IZ)_I,\qquad
S^2=L^*L=\sum_I L_I^2.
\tag{1}
\]

Work on the open set \(\Omega=\{A:S^2>0\}\). Write \(J_9:W\to\mathscr W\) for the ninth-coordinate inclusion and \(J_8:W^{\oplus8}\to\mathscr W\) for the first eight coordinate inclusions. There is a smooth unitary operator \(\mathscr U(A)\) on \(\mathscr W\) such that

\[
\mathcal V(A)=\mathscr U(A)J_8,\qquad
\mathcal V(A)^*\mathcal V(A)=1,\qquad
\operatorname{Ran}\mathcal V(A)=\ker L(A)^*.
\tag{2}
\]

On every region where \(S^2\ge c1\), \(c>0\), it obeys

\[
\|D\mathscr U[H]\|_{\rm op}
\le \frac{12\pi}{\sqrt c}\|DL[H]\|_{\rm op},\qquad
\|D\mathscr U[H]\|_{\rm HS}
\le\frac{12\pi}{\sqrt c}\|DL[H]\|_{\rm HS}.
\tag{3}
\]

In particular, \(\|DL[H]\|_{\rm op}\le\|H\|_{\rm HS}\) and \(\|DL[H]\|_{\rm HS}=\sqrt q\,\|H\|_{\rm HS}\).

For a trace-orthonormal basis of all nine traceless Hermitian corner variations, index the associated derivatives by \(a\), and put \(h=n-n^{-1}\). Then, with \(C_0=1296\pi^2\),

\[
\boxed{\quad
\sum_a(D_a\mathscr U)^*(D_a\mathscr U)
\le C_0\frac h c\,1_{\mathscr W},\qquad
\sum_a(D_a\mathscr U)(D_a\mathscr U)^*
\le C_0\frac h c\,1_{\mathscr W}.
\quad}
\tag{4}
\]

For full Hermitian corner variations, the same statement holds with \(h=n\). Restriction to any linear subspace of those variations preserves the upper bound. The same estimates, with the appropriate domain and range identity operators, hold for \(\mathcal V\).

The residual group acts on \(A\) by \(A\mapsto VAV^*\), and on \(W\) by \(R_{V,z}Z=VZ\bar z\). The frame satisfies the exact covariance

\[
\mathcal V(VAV^*)
=R_{V,z}^{\oplus9}\mathcal V(A)
 (R_{V,z}^{\oplus8})^*.
\tag{5}
\]

## Imaginary-coordinate path

For \(t\ge0\), set

\[
N_t=L+itJ_9,\qquad
R_t=(N_t^*N_t)^{-1}=(S^2+t^2)^{-1},\qquad
P_t=N_tR_tN_t^*.
\tag{6}
\]

The middle equality is exact: the mixed term is \(itL_9-itL_9=0\), because \(L_9\) is self-adjoint. Thus \(N_t\) is injective throughout the path, with least singular value at least \(\sqrt{c+t^2}\). The orthogonal projections satisfy

\[
P_0=L(S^2)^{-1}L^*,\qquad
\lim_{t\to\infty}P_t=J_9J_9^*=:P_\infty.
\tag{7}
\]

Define the anti-Hermitian generator

\[
K_t=[\dot P_t,P_t],
\qquad
\dot T_t=K_tT_t,\quad T_0=1.
\tag{8}
\]

Since \(P_t^2=P_t\), its derivative is off-diagonal relative to \(P_t\), and \([K_t,P_t]=\dot P_t\). Consequently \(T_t\) is unitary and

\[
T_tP_0T_t^*=P_t.
\tag{9}
\]

The limit \(T_\infty\) exists in operator norm. To verify integrability rather than assume it, write, for \(t>0\), \(P_t\) as the range projection of \(iJ_9+t^{-1}L\). Its least singular value is at least one, because its Gram matrix is \(1+t^{-2}S^2\). The standard projection derivative formula, proved below, gives \(\|\dot P_t\|\le2\|L\|/t^2\). On bounded \(t\)-intervals the gap gives a bounded derivative. Therefore \(\int_0^\infty\|K_t\|\,dt<\infty\), locally uniformly in \(A\).

Set

\[
\mathscr U(A)=T_\infty(A)^*.
\tag{10}
\]

Taking limits in (9) proves \(\mathscr U P_\infty\mathscr U^*=P_0\), hence (2). Conjugating (6)–(8) by \(R_{V,z}^{\oplus9}\) and using uniqueness of the linear ordinary differential equation proves (5). In particular, a scalar residual phase causes no choice of frame or gauge.

## Quantitative differentiation

Here all operator norms are between their displayed finite-dimensional Hilbert spaces. Let

\[
X_t=N_t^+=R_tN_t^*,\qquad Q_t=1-P_t,\qquad E=iJ_9,
\qquad \sigma_t=\sqrt{c+t^2}.
\]

Then \(\|X_t\|\le\sigma_t^{-1}\), \(\|R_t\|\le\sigma_t^{-2}\), and \(\|E\|=1\). For a variation \(D=DL[H]\), differentiating \(P_t=N_tX_t\) and \(X_t=(N_t^*N_t)^{-1}N_t^*\) gives the exact formulas

\[
\begin{aligned}
\dot P_t&=Q_tEX_t+X_t^*E^*Q_t,\\
DP_t&=Q_tDX_t+X_t^*D^*Q_t,\\
DX_t&=-X_tDX_t+R_tD^*Q_t.
\end{aligned}
\tag{11}
\]

These formulas also prove the projection derivative estimate used above. The two summands in each projection derivative are mutually adjoint off-diagonal blocks, so its operator norm is bounded by the norm of the displayed single off-diagonal block; a factor two is also a valid bound.

Differentiate \(\dot P_t\) in (11). Before adding its adjoint, the four terms are

\[
-Q_tDX_tEX_t
-X_t^*D^*Q_tEX_t
-Q_tEX_tDX_t
+Q_tER_tD^*Q_t.
\tag{12}
\]

Thus \(D\dot P_t\) is a sum of eight terms, each of the form \(CDE\) or \(CD^*E\), where the product of the norms of the two surrounding operators is at most \(\sigma_t^{-2}\). Differentiating \(K_t=[\dot P_t,P_t]\) gives

\[
DK_t=[D\dot P_t,P_t]+[\dot P_t,DP_t].
\tag{13}
\]

The first commutator supplies sixteen such terms and the second supplies eight. Every term again has surrounding norm product at most \(\sigma_t^{-2}\). This proves, both in operator norm and in Hilbert–Schmidt norm,

\[
\|DK_t[H]\|_{\bullet}
\le \frac{24}{c+t^2}\|DL[H]\|_{\bullet}.
\tag{14}
\]

There is no bound on \(\|A\|\) or \(\|L\|\) in (14). For finite \(b\), Duhamel's formula for the unitary propagator gives

\[
DT_b[H]
=\int_0^b T_bT_t^*\,(DK_t[H])\,T_t\,dt.
\tag{15}
\]

The integrable majorant in (14) allows \(b\to\infty\), locally uniformly on \(\Omega\). Since \(\int_0^\infty(c+t^2)^{-1}dt=\pi/(2\sqrt c)\), (3) follows. Differentiation of the adjoint preserves both norms. Repeated differentiation of (11) gives an integrable majorant \(C_k\prod_j\|DL[H_j]\|\sigma_t^{-k-1}\) for the \(k\)-th base derivative of \(K_t\), \(k\ge1\); Duhamel's formula then gives smoothness of \(T_\infty\) on \(\Omega\). Thus the infinite endpoint introduces no differentiability assumption.

## Summed corner derivatives

Take a real trace-orthonormal Hermitian basis \(t_\alpha\) for the corner variations. For traceless variations,
\(\sum_\alpha t_\alpha^2=(n-n^{-1})1_n=h1_n\); for the full Hermitian space the same formula has \(h=n\). The derivative \(D_{I,\alpha}=D_aL\) has \(t_\alpha\otimes1_q\) in coordinate \(I\) and zero in the others. Consequently

\[
\sum_aD_a^*D_a=9h\,1_W,\qquad
\sum_aD_aD_a^*=h\,1_{\mathscr W}.
\tag{16}
\]

For any family \(F_a=C D_a E\) or \(F_a=C D_a^*E\), these identities imply that both its column norm and its row norm are at most \(3\sqrt h\,\|C\|\|E\|\). Here the column norm is \(\|\sum_aF_a^*F_a\|^{1/2}\), and the row norm is \(\|\sum_aF_aF_a^*\|^{1/2}\). Apply the triangle inequality in these two operator spaces to the twenty-four terms in (13):

\[
\left\|\sum_a(D_aK_t)^*(D_aK_t)\right\|^{1/2},
\quad
\left\|\sum_a(D_aK_t)(D_aK_t)^*\right\|^{1/2}
\le\frac{72\sqrt h}{c+t^2}.
\tag{17}
\]

In (15), every factor outside \(D_aK_t\) is unitary and is the same for all \(a\). Minkowski's integral inequality for the column and row operators therefore bounds either summed derivative norm of \(T_\infty\) by \(36\pi\sqrt{h/c}\). Taking the adjoint exchanges the row and column bounds. Squaring proves (4). Restriction by \(J_8\) cannot increase the column bound; for the row bound use \(J_8J_8^*\le1\).

For comparison, summing the Hilbert–Schmidt version of (3) over all nine traceless corner directions also gives

\[
\sum_a\|D_a\mathcal V\|_{\rm HS}^2
\le C_0\,\frac{q(n^2-1)}c.
\tag{18}
\]

Equation (4), rather than merely (18), is the useful bound for states with controlled excitation number.

## Fiber Fock spaces and scope

Second quantization of the isometry in (2) gives an exact equivariant isometry

\[
\Gamma_{\rm s}(\mathcal V(A)):
\Gamma_{\rm s}(W^{\oplus8})
\longrightarrow
\Gamma_{\rm s}(\mathscr W),
\tag{19}
\]

whose range is the bosonic Fock space over \(\ker L^*\), with the orbit directions in their vacuum. No Gram-matrix inversion or loss of singular values occurs at any particle number. On the \(k\)-particle sector, differentiation of the \(k\) tensor factors and (4) give

\[
\sum_a\|D_a\Gamma_{\rm s}(\mathcal V)\psi_k\|^2
\le C_0\frac h c\, k^2\|\psi_k\|^2.
\tag{20}
\]

Indeed, for each tensor position the column estimate is (4), and the triangle inequality for the direct sum over derivative indices contributes at most \(k\). Symmetrization preserves this upper bound. Finite particle sums are a core; the estimate extends to every vector in the number-operator domain. The conjugate frame obeys the same estimates. Thus (19)–(20) also hold for \(W^{\oplus8}\oplus\overline W^{\oplus8}\), with \(k\) the total occupation number, as used by the usual real oscillator realization of complex matrix coordinates.

Tensoring this construction with the identity on the complete physical cross-fermion space preserves its residual representation, all inner products, and its full dimension. It does not replace the actual fermions or discard charge sectors. Under the usual Gaussian oscillator identification, (2) supplies the corresponding unitary coordinate map on the Euclidean normal fibers; fixed Gaussian scales do not change its Gram matrix.

These are fiber and connection statements. A physical trial state still requires a compatible support inside the normal tube, derivatives of the base and tube measure factors, and bounds for the full interacting Hamiltonian. In particular (20) requires a second occupation moment if used directly; it does not infer such a bound from a first Casimir moment or from entropy. No rank-pressure inequality follows from this frame construction alone.
