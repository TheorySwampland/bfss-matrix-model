# One weak inertia heat comparison

The adjoint multiplicity heat comparison extends to the actual invariant open region where only one collective inertia eigenvalue may be small. A quantitative spectral rounding lemma and a nearest-point argument give a canonical global two-block tube on the small-eigenvalue part. A frame built from full base words removes the need to order the two blocks. An invariant IMS partition then joins this tube to the shrinking-threshold word region, including the original full kinetic form and the cost of the partition.

For fixed \(m,g_0>0\) and a compact positive inverse-temperature interval, the resulting Dirichlet heat ratio against the original same-rank full-singlet partition function has logarithm \(O(N^{3/2}\log N)=o(N^2)\). No Gibbs support or conditional energy assumption is used. The remaining boundary excludes configurations with two small inertia eigenvalues, so this is not yet the unrestricted physical adjoint trace.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [two-block heat proof](two-block-adjoint-heat24.md), [unbounded-radius proof](unbounded-radius-adjoint-heat24.md), and [polynomial word proof](polynomial-word-charge-heat25.md) were read. The root requested the concrete gluing test and developed the shrinking-threshold compression input. The author and the same existing focused reviewer independently checked the rounding and nearest-point mechanisms, then exchanged complete calculations. The [completed full-source review](one-weak-inertia-heat-review25.md) passes all 37 displays and every proof, domain, heat, and scope paragraph. The root also read the entire source and independently recomputed the geometry, frame, radial form, and IMS and heat comparison. This records a full-source audit of shared development, rather than blind discovery.

## Statement

Put \(d=N^2-1\), and order the eigenvalues of the collective inertia on the real traceless Hermitian color space, equivalently its complexification, as

\[
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad
0\le\lambda_1(X)\le\lambda_2(X)\le\cdots.
\qquad
\mathcal D_{g_0}=\{X:\lambda_2(X)>g_0\}.
\tag{1}
\]

Let \(H_{\mathrm{adj}}^{\mathcal D_{g_0}}\) be the original componentwise Dirichlet Hamiltonian on
\([L^2(\mathcal D_{g_0})\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}\), with the full prescribed fermion fiber and kinetic coefficient \(1/(2N)\). Its heat trace is the adjoint multiplicity trace, without an extra factor \(d\). Let \(Z_s(\beta)\) denote the original full-singlet trace at the same rank and positive mass. For every \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), there are finite constants \(C_{m,g_0,I}\) and \(N_{m,g_0,I}\) such that

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\mathrm{adj}}^{\mathcal D_{g_0}}(\beta)}{Z_s(\beta)}
\le C_{m,g_0,I}N^{3/2}\log N,
\qquad N\ge N_{m,g_0,I}.
}
\tag{2}
\]

There is no norm cap in this statement. An empty source uses \(\log0=-\infty\).

## Spectral rounding

Write \(\varepsilon=\lambda_1(X)\), suppose \(\lambda_2(X)\ge g_0\), and assume

\[
\varepsilon\le\frac{g_0}{65536N}.
\tag{3}
\]

Choose a real Hermitian lowest eigenvector \(t\), normalized by \(\operatorname{Tr}t=0\) and \(\operatorname{Tr}t^2=1\). Only this pointwise argument chooses its sign. Set

\[
a=\operatorname{Tr}t^3,\quad M=\|t\|_{\mathrm{op}},
\quad q=t^2-at-I/N,\quad
\Delta=\sqrt{a^2+4/N}.
\]

The quadratic residual is orthogonal to both \(I\) and \(t\). Since \(\mathcal I_Xt=\varepsilon t\), its exact energy and the product commutator bound give

\[
g_0\|q\|_{\mathrm{HS}}^2
\le\langle q,\mathcal I_Xq\rangle
=\langle t^2,\mathcal I_Xt^2\rangle-a^2\varepsilon
\le4M^2\varepsilon.
\tag{4}
\]

If \(M\ge2\Delta\), evaluating the scalar polynomial at an eigenvalue of absolute value \(M\) gives
\(\|q\|_{\mathrm{HS}}\ge M^2-\Delta M-\Delta^2/4\ge7M^2/16\).
Equation (4) then gives \(M\le(32/7)\sqrt{\varepsilon/g_0}\). But \(M\ge2\Delta\ge4/\sqrt N\), which would force \(\varepsilon/g_0\ge49/(64N)\), contradicting (3). Therefore \(M<2\Delta\).

The two roots of \(z^2-az-1/N\) are separated by \(\Delta\). The distance of any real number to the nearer root is at most \(2|q(z)|/\Delta\). Consequently every eigenvalue of \(t\) lies within

\[
d_0=8\sqrt{\varepsilon/g_0}\le\frac1{32\sqrt N}
\tag{5}
\]

of one of these roots. The intervals are disjoint. Both contain eigenvalues: otherwise the variance bound for an interval of width \(2d_0\), together with \(\operatorname{Tr}t=0\), would give \(1=\operatorname{Tr}t^2\le Nd_0^2<1\).

Let \(P,Q\) project onto these two clusters, of ranks \(p,q\), with \(p+q=N\). Their block means define a traceless block-scalar matrix of norm \(m_0\), where
\(m_0^2\ge1-Nd_0^2\ge1023/1024\).
This bound uses the variance within each cluster interval. Each eigenvalue differs from its cluster mean by at most \(2d_0\). With \(\kappa=\sqrt{N/(pq)}\), the gap between any eigenvalues in opposite clusters is therefore at least
\(m_0\kappa-4d_0\ge\kappa/2\).
The commutator energy of \(t\) now bounds the actual off-block part:

\[
\boxed{
\sum_I\|X_I-PX_IP-QX_IQ\|_{\mathrm{HS}}^2
\le\frac{4pq}{N}\varepsilon
\le N\varepsilon.
}
\tag{6}
\]

This is a pointwise assertion about the original tuple. It does not replace \(X\) by a frozen base in any Hamiltonian.

## Nearest reducible tuple

Let \(\mathcal R\) be the complete physical reducible locus. A nearest tuple exists: minimize \(\sum_I\|[P,X_I]\|_{\mathrm{HS}}^2\) over the finite union of compact proper Grassmannians, and for each \(P\) take its orthogonal block-diagonal projection of \(X\). Write a minimizer as \(B\), its displacement as \(Y=X-B\), and \(\rho=\|Y\|\). Equation (6) and singular-value perturbation for \(L_XK=(i[K,X_I])_I\) imply

\[
\rho^2\le N\varepsilon\le\frac{g_0}{65536},
\qquad
\sqrt{\lambda_2(B)}
\ge\sqrt{\lambda_2(X)}-\|L_Y\|
\ge\sqrt{g_0}-2\rho
\ge\frac{127}{128}\sqrt{g_0}.
\tag{7}
\]

The traceless commutant of \(B\) is thus exactly one-dimensional. The finite-dimensional commutant of a Hermitian tuple is a complex \(*\)-algebra, so it is precisely \(\mathbb CP\oplus\mathbb CQ\) on two inequivalent irreducible blocks. This is a regular two-block base. Variation of the minimizing projection gives \(L_B^*Y=0\), while orthogonal block projection makes \(Y\) cross-block. Thus \(Y\) is a true normal vector.

The following uniform nearest-point statement also establishes global injectivity, rather than assuming it from the shape bound. Let \(B\) be any regular two-block tuple with \(\lambda_2(B)\ge G>0\), and let \(Y\in N_B\mathcal R\) satisfy \(\rho<\sqrt G/100\). Then \(B\) is the unique nearest reducible tuple to \(B+Y\).

To prove this, take another reducible tuple \(B'\), put \(D=B'-B\) and \(d_1=\|D\|\), and first consider \(d_1\le2\rho\). Choose any nontrivial proper projector \(P'\) commuting with \(B'\). Conditional expectation onto the commutant of \(B\) has the form
\(A=\mathbb E_B(P')=aP+bQ\), with \(a,b\in[0,1]\). Since \(\|\operatorname{ad}_{P'}\|_{\mathrm{HS}\to\mathrm{HS}}\le1\),

\[
e^2:=\|P'-A\|_{\mathrm{HS}}^2
\le\frac1G\sum_I\|[B_I,P']\|_{\mathrm{HS}}^2
=\frac1G\sum_I\|[D_I,P']\|_{\mathrm{HS}}^2
\le\frac{d_1^2}{G}.
\tag{8}
\]

Round each of \(a,b\) at \(1/2\). If \(P_{\mathrm r}\) is the resulting projection in \(\mathbb CP\oplus\mathbb CQ\), then

\[
\|P'-P_{\mathrm r}\|_{\mathrm{HS}}^2
=p\min(a,1-a)+q\min(b,1-b)
\le2[p\,a(1-a)+q\,b(1-b)]
=2e^2.
\tag{9}
\]

The round projection cannot be \(0\) or \(I\), because \(P'\) and its complement both have rank at least one and \(2e^2<1\). Hence it is \(P\) or \(Q\). Rename these two local block labels if necessary. Then \(\|P'-P\|_{\mathrm{op}}<1\), so the ranks agree. The canonical direct rotation has a cross-block Hermitian generator \(K\) such that
\(P'=e^{iK}Pe^{-iK}\) and \(k=\|K\|_{\mathrm{op}}\le4e\).
This follows directly from the principal-angle formula \(k=\arcsin\|P'-P\|_{\mathrm{op}}\).

Write \(B'=e^{iK}(B+H)e^{-iK}\), with \(H\) block diagonal, and put \(v=i[K,B]\). These two linear terms are orthogonal. The integral remainder of conjugation gives

\[
D=H+v+\mathcal E,\qquad
\|\mathcal E\|\le k\|v\|+2k\|H\|
\le\sqrt5\,k\|H+v\|.
\tag{10}
\]

This estimate depends on the actual first commutator with \(B\), rather than a bound on \(\|B\|_{\mathrm{op}}\). Since \(k\le4d_1/\sqrt G\le8\rho/\sqrt G\), one has \(\sqrt5k<1/2\), and therefore \(\|H+v\|\le2d_1\). Normality annihilates both linear terms in the pairing with \(Y\), giving

\[
|\langle Y,D\rangle|
\le\frac{8\sqrt5\,\rho}{\sqrt G}d_1^2,
\qquad
\|B+Y-B'\|^2
\ge\rho^2+
\left(1-\frac{16\sqrt5\,\rho}{\sqrt G}\right)d_1^2.
\tag{11}
\]

The coefficient is positive. If \(d_1>2\rho\), the strict triangle inequality lower bound \(\|B+Y-B'\|\ge d_1-\rho>\rho\) handles the competitor instead. This proves uniqueness over the entire reducible locus.

## Canonical tube

Fix \(G=g_0/2\), and let \(\Gamma_G\) be the regular two-block part of the reducible locus with \(\lambda_2(B)>G\). The unordered physical normal tube

\[
\mathcal U_G
=\left\{B+Y:
B\in\Gamma_G,\quad
Y\in N_B\Gamma_G,\quad
\|Y\|<\sqrt G/100\right\}
\tag{12}
\]

is globally injective by (8)–(11). The redundant descriptions \(P,Q\) and \(Q,P\) represent the same base and normal vector. The usual local two-block branch construction applies because the cross inertia has gap at least \(G\). Its shape bound is

\[
\|S_Y\|\le10\frac{\max_I\|Y_I\|_{\mathrm{op}}}{\sqrt G}
\le10\rho/\sqrt G<1/10.
\tag{13}
\]

Thus the normal map is locally a diffeomorphism, its image is open, and global uniqueness makes the local inverses agree. Both \(B(X)\) and \(Y(X)\) are smooth and gauge-equivariant on \(\mathcal U_G\). No orientation of its two minimal commutant projectors is asserted or required.

The preceding local branch and global projection argument also shows that \(\Gamma_G\) is embedded, with locally constant unordered block ranks. Indeed any sufficiently close reducible tuple is forced by (8)–(9) to have a block projector close to one of the two fixed projectors, after which the local constant-rank branch chart applies. The possibility of further reducibility is excluded by the strict second-inertia gap.

Equations (7), (12), and (13) give the actual inclusion

\[
\boxed{
\{X:\lambda_2(X)>g_0,\ \lambda_1(X)\le g_0/(65536N)\}
\subset\mathcal U_G.
}
\tag{14}
\]

There is a strict radius and base-gap margin in this inclusion. The tube is unbounded in the base radius, but its normal radius is fixed.

## Unlabeled frame

A global ordered pair \(P,Q\) need not exist when \(p=q\). The following construction uses only \(B,Y\), and hence supplies a frame on the entire canonical tube.

First impose a cap \(\max_I\|B_I\|_{\mathrm{op}}<R\). Put

\[
\delta=\frac{\sin^2(1)G}{36R^2},
\quad
\gamma=1-\delta,
\quad
\ell_N=\log(4N^4),
\quad
L=1+\lceil\delta^{-1}\ell_N\rceil,
\quad
\tau=\frac1{4N^4}.
\tag{15}
\]

On a nonempty capped base \(0<\delta<1\). Use the full \(N\times N\) matrices \(B_I\), including the child centers, to form the lazy nineteen-letter conjugation channel \(\Phi_B\): the identity letter has probability \(1/2\), and each \(e^{\pm iB_I/R}\) has probability \(1/36\). Its fixed space is exactly \(\mathbb CP\oplus\mathbb CQ\), with orthogonal conditional expectation \(\Pi_B\). The strong base gap gives
\(\|\Phi_B^L-\Pi_B\|_{2\to2}\le\gamma^L\le\tau\) and \(\gamma^{L-1}\le\tau\).

Let \(\mathcal D_B=\operatorname{End}P\oplus\operatorname{End}Q\) and \(\mathcal C_B=\mathcal D_B^\perp\), and denote their orthogonal projections by \(P_{\mathrm d},P_{\mathrm c}\). These spaces are independent of the order of \(P,Q\). Full words \(U_w(B)\), with probabilities \(a_w\), give a diagonal raw frame and Gram

\[
B_{\mathrm d}e_w=\sqrt{a_w}U_w(B),\qquad
S_{\mathrm d}=B_{\mathrm d}B_{\mathrm d}^*,\qquad
S_{\mathrm d,\infty}
=\frac1pP_{\operatorname{End}P}
+\frac1qP_{\operatorname{End}Q}.
\tag{16}
\]

The Gram is the Choi matrix of \(\Phi_B^L\), is supported exactly on \(\mathcal D_B\), and satisfies
\(\|S_{\mathrm d}-S_{\mathrm d,\infty}\|_{\mathrm{op}}\le N\tau\).
In particular its positive eigenvalues are between \(1/(2N)\) and \(3/(2\min(p,q))\). Its inverse square root below is the inverse on \(\mathcal D_B\), extended by zero on \(\mathcal C_B\). Then
\(W_{\mathrm d}=B_{\mathrm d}^*S_{\mathrm d}^{-1/2}\) obeys \(W_{\mathrm d}^*W_{\mathrm d}=P_{\mathrm d}\).

For \(\rho>0\), use the full Hermitian cross seed \(Z_I=Y_I/\rho\), so \(\sum_I\|Z_I\|_{\mathrm{HS}}^2=1\). Take two independent full words and define

\[
\begin{aligned}
B_{\mathrm c}e_{w,v,I}
&=\sqrt{a_wa_v}\,U_w Z_I U_v^*,\\
S_{\mathrm c}
&=B_{\mathrm c}B_{\mathrm c}^*
=(\Phi_B^L\otimes\overline{\Phi_B^L})
\left(\sum_I|Z_I\rangle\!\rangle\langle\!\langle Z_I|\right).
\end{aligned}
\tag{17}
\]

Each of the two cross orientations has seed weight \(1/2\), because \(Y_I\) is Hermitian. The limiting conditional expectation therefore sends its Gram to \(P_{\mathrm c}/(2pq)\). With \(s=pq\),

\[
\left\|S_{\mathrm c}-\frac1{2s}P_{\mathrm c}\right\|_{\mathrm{op}}\le\tau,
\qquad
\frac1{4s}P_{\mathrm c}\le S_{\mathrm c}\le\frac3{4s}P_{\mathrm c}.
\tag{18}
\]

This Gram is supported exactly on \(\mathcal C_B\). The analogous positive-subspace inverse gives \(W_{\mathrm c}^*W_{\mathrm c}=P_{\mathrm c}\). Thus

\[
W=(W_{\mathrm d},W_{\mathrm c}),\qquad
W^*W=I_{\mathcal M_N},\qquad
K=19^L+9\,19^{2L}\le10\,19^{2L}.
\tag{19}
\]

Restrict \(W\) to the external traceless source. Every raw column is covariant, as are both positive-subspace polar factors. The output components are physical full singlets. The fixed formulas contain no choice of \(P\) versus \(Q\), and their positive-subspace inverses are smooth on each constant-rank component. In particular both cross orientations and the relative scalar direction are present.

Here is a complete derivative bound, using local block representatives only to compute it. For diagonal base variations the projectors and \(\Pi_B\) are fixed. The full word proof, including the scalar child phase derivatives, gives
\(\sum_H\|(D_HW_{\mathrm d})\zeta\|^2\le8NL^2R^{-2}\|\zeta\|^2\).
For clarity, its raw row bound is \(L^2/R^2\), while
\(\sum_H\|D_HS_{\mathrm d}\|_{\mathrm{op}}^2\le N^4L^2\tau^2/(9R^2)\).
The larger upper eigenvalue \(3/(2\min(p,q))\) contributes at most \(L^2/[48N\min(p,q)R^2]\) to the polar-normalization piece, so the stated \(8N\) bound remains valid. The fixed commutant derivative is zero in these directions; no generic operator-norm-squared monotonicity under a basis change is used.

For the cross frame, opposite-word mixing sends \(\sum_I Z_I^*Z_I\) to within \(\tau\) of \(P/(2p)+Q/(2q)\). A derivative of either word therefore has raw row bound
\(L^2R^{-2}[1/(2\min(p,q))+\tau]\).
For normalized Hermitian cross-seed variations with \(h=\sum_I\|\dot Z_I\|^2\), their raw row bound is \([1/(2s)+\tau]h\). The conditional part of \(\dot Q_Z\) vanishes because both orientation weights remain \(1/2\), giving
\(\|\dot S_{\mathrm c,\mathrm{seed}}\|_{\mathrm{op}}\le2\tau\sqrt h\).

If a family of directions has raw row bound \(A\) and squared Gram-operator-norm sum \(D\), the spectral interval in (18) gives

\[
\sum_a\|(D_aW_{\mathrm c})\zeta\|^2
\le(8sA+24s^2D)\|\zeta\|^2.
\tag{20}
\]

The true normal-parallel diagonal lift has \(Y'=-S_YH\). The mixed two-block shape identity gives \(h_H=\sum_H\|D_HZ\|^2\le2N/G\). With \(C_0=N^2L^2\tau^2/(9R^2)\), differentiating the two channel factors and the seed gives

\[
\begin{aligned}
A&\le3\left[
\frac{2L^2}{R^2}\left(\frac1{2\min(p,q)}+\tau\right)
+\left(\frac1{2s}+\tau\right)h_H
\right],\\
D&\le8C_0+8\tau^2h_H.
\end{aligned}
\tag{21}
\]

The factor four for the two differentiated channel factors is included in \(8C_0\). Substitution in (20) gives at most \(32NL^2/R^2+64N/G\). In these diagonal base directions the orthogonal source projections \(P_{\mathrm d},P_{\mathrm c}\) are fixed. The derivative of \(W_{\mathrm d}\) acts only on \(P_{\mathrm d}\zeta\), and that of \(W_{\mathrm c}\) only on \(P_{\mathrm c}\zeta\), with distinct target summands. Their bounds therefore combine by taking the maximum, so the separate \(8NL^2/R^2\) bound is already covered. For normal derivatives, \(h_\perp=(16s-1)/\rho^2\), so (20) gives \(10h_\perp\le160s/\rho^2\). The diagonal frame has zero normal derivative.

For an orthonormal cross orbit basis, the normal-parallel lift is exact conjugation, because \(i[K,Y]\) is block diagonal. Covariance of the entire isometry gives \(D_{L_BK}W=-W\operatorname{ad}_{iK}\), including all implicit moving projections, and its row sum is at most \(2N/G\). The exact inverse tube metric contributes only \((1-\theta)^{-2}\) to the complete base derivative, with \(\theta=1/10\). Thus

\[
\boxed{
\sum_\alpha\|(\partial_{x_\alpha}W)\zeta\|^2
\le\left[
\frac{160s}{\rho^2}
+\frac1{(1-\theta)^2}
\left(\frac{32NL^2}{R^2}+\frac{80N}{G}\right)
\right]\|\zeta\|^2,\qquad\theta=\frac1{10}.
}
\tag{22}
\]

All these estimates are genuine operator row bounds where they act on the source; tensoring with the full fermion fiber changes no constant. The true \(B(X),Y(X)\), moving normal connection, and full ambient kinetic derivative are retained.

## Unbounded tube form

Use the radial partition of the unbounded-radius proof, now on the full physical radius \(r_X^2=\sum_I\operatorname{Tr}X_I^2\). Put \(A_N=N+G\), and use its cutoffs \(\xi_j\) and caps \(R_j^2=4\,2^jA_N\). They satisfy

\[
\sum_j\xi_j^2=1,\quad
\sum_j|\nabla\xi_j|^2\le c_f/A_N,\quad
\operatorname{supp}\xi_j\subset\{r_X^2<R_j^2/2\},\quad
\xi_j\ne0\Longrightarrow R_j^2\le8(A_N+r_X^2).
\tag{23}
\]

Since \(B\perp Y\), \(\|B\|\le r_X\). Each cutoff therefore has a strict margin inside its base operator-norm cap. For each shell use (15)–(22) with its fixed \(R_j,L_j,K_j\), and define \(V_{\mathrm l}f=(\xi_jW_jf)_j\). This is a countable isometry into original singlets. As in the radial proof, the cutoff/frame derivative mixed term has zero real part. The regular derivative contribution is bounded by
\(C_G N(A_N+r_X^2)\ell_N^2\), and the singular contribution remains \(160s/\rho^2\).

On each unordered-rank component, the weighted normal Hardy inequality in the original tube measure gives

\[
\int\frac{\|f\|^2}{\rho^2}\,dX
\le\frac{8N}{(16s-2)^2}T_\perp[f]
+\frac{8N}{(16s-2)G(1-\theta^2)}\|f\|^2.
\tag{24}
\]

The global bundle causes no extra term: this is the divergence identity for its normal radial vector field, and the mixed shape estimate holds on every base point. Summing over the components is legitimate. Since \(s\ge N-1\), set
\(h_N=160/[49(N-1)]\).
For every \(e>0\), the product rule and (22)–(24) yield

\[
T[V_{\mathrm l}f]
\le(1+\alpha_N)T[f]
+b_N\int(A_N+r_X^2)\|f\|^2\,dX,
\qquad
\alpha_N=e+h_N(1+e^{-1}),
\quad
b_N=C_G(1+e^{-1})\ell_N^2.
\tag{25}
\]

Enlarging the constant in \(b_N\) below will also include the auxiliary energy. The branch \(\rho=0\) has real codimension \(16pq\ge16\). Invariant radial cutoffs have squared derivative error \(O(\eta^{16pq-2})\) on compact supports. Thus the away-from-branch core is dense in the full tube Dirichlet form domain, and (25) extends by approximation across the branch. This is a domain assertion; it assumes no rank-uniform Gibbs localization.

Assign the \(j\)-th ancillary block the energy

\[
\beta_j^{\mathrm l}
=\frac2{\beta_-}[\log K_j+2\log(j+1)].
\qquad
\operatorname{Tr}_{\mathcal A_{\mathrm l}}e^{-uA_{\mathrm l}}<2
\quad(u\ge\beta_-/2).
\tag{26}
\]

Because \(\log K_j\le C_G R_j^2\ell_N\), its pointwise expectation is at most \(C_{G,I}(A_N+r_X^2)\ell_N\), absorbed into \(b_N=C_{G,I}(1+e^{-1})\ell_N^2\). All original multiplication expectations, including the complete signed Yukawa form, remain exactly preserved.

Let \(B_N=32d/m^2\), and \(\mathbb H_{\mathrm l}=H_s^{\mathrm{full}}\otimes I+I\otimes A_{\mathrm l}\). The original ambient bound \(H+B_N\ge T+Nm^2r_X^2/4\) gives the useful shifted form

\[
\begin{aligned}
q_{\mathbb H_{\mathrm l}+B_N}[V_{\mathrm l}f]
&\le(1+\eta_{\mathrm l})q_{H_{\mathrm{adj}}^{\mathcal U_G}+B_N}[f]
+d_{\mathrm l}\|f\|^2,\\
\eta_{\mathrm l}&=\alpha_N+\frac{4b_N}{Nm^2},
\qquad d_{\mathrm l}=b_N A_N.
\end{aligned}
\tag{27}
\]

Choose \(e=\ell_N/\sqrt N\). At fixed \(m,G,I\),

\[
\eta_{\mathrm l}=O(N^{-1/2}\log N),
\qquad d_{\mathrm l}=O(N^{3/2}\log N).
\tag{28}
\]

Initially these maps and forms are evaluated on compact equivariant cores, with only finitely many shells. The source shifted form controls the kinetic energy and radial moment; the usual Yukawa bound also controls the positive quartic form. Applying (27) to differences, and using the closed countable target form, proves extension to the entire tube Friedrichs domain. Boundary zero extension is justified by that core argument, without a boundary regularity assumption.

## Actual IMS cover

Set

\[
a_N=\frac{g_0}{131072N},\qquad b_N^{\mathrm h}=a_N/2.
\tag{29}
\]

Choose one smooth function \(\varphi:[0,\infty)\to[0,\pi/2]\), equal to zero on \([0,1]\) and to \(\pi/2\) on \([2,\infty)\), and define on \(\mathcal D_{g_0}\)

\[
\chi_{\mathrm l}
=\cos\varphi(\lambda_1/a_N),\qquad
\chi_{\mathrm h}
=\sin\varphi(\lambda_1/a_N),\qquad
\chi_{\mathrm l}^2+\chi_{\mathrm h}^2=1.
\tag{30}
\]

These are gauge invariant and smooth. The only nonconstant region has \(\lambda_1\le2a_N<g_0<\lambda_2\), where the lowest eigenvalue is simple; the functions are constant near every possible eigenvalue crossing and near \(\lambda_1=0\). By (14), the closed support of the low cutoff has a strict margin inside \(\mathcal U_G\). The closed support of the high cutoff has a strict margin inside \(\Omega_{b_N^{\mathrm h}}=\{\lambda_1>b_N^{\mathrm h}\}\).

The singular-value Lipschitz bound \(\|L_{\Delta X}\|\le2\|\Delta X\|\), or direct differentiation of the simple eigenvalue, gives \(|\nabla\lambda_1|\le4\sqrt{\lambda_1}\). On the transition interval this proves

\[
\sum_{\nu=\mathrm l,\mathrm h}|\nabla\chi_\nu|^2
\le\frac{32\|\varphi'\|_\infty^2}{a_N},
\qquad
\frac1{2N}\sum_\nu|\nabla\chi_\nu|^2
\le C_{\mathrm{IMS},g_0},
\tag{31}
\]

with a rank-independent constant. This is the actual overlap cost in the original kinetic normalization.

For the high branch use the full form construction of the polynomial word proof, not merely its heat conclusion. Its varying-threshold hypothesis holds here with \(s=1\), \(C_{\mathrm{adj}}=2N\), and \(b_N^{\mathrm h}=g_0/(262144N)\). Its isometry \(V_{\mathrm h}\), ancillary Hamiltonian \(A_{\mathrm h}\), and shifted form estimate therefore obey

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal A_{\mathrm h}}e^{-uA_{\mathrm h}}&<2
\quad(u\ge\beta_-/2),\\
q_{\mathbb H_{\mathrm h}+B_N}[V_{\mathrm h}f]
&\le(1+\eta_{\mathrm h})
q_{H_{\mathrm{adj}}^{\Omega_{b_N^{\mathrm h}}}+B_N}[f]
+d_{\mathrm h}\|f\|^2,\\
\eta_{\mathrm h}&=O(\sqrt{\log N/N}),\qquad
d_{\mathrm h}=O(N^{3/2}\sqrt{\log N}).
\end{aligned}
\tag{32}
\]

Here \(\mathbb H_{\mathrm h}=H_s^{\mathrm{full}}\otimes I+I\otimes A_{\mathrm h}\). The constants are uniform in rank by the explicit varying-threshold conditions of that proof.

Define a single physical isometry on the whole input region by

\[
Vf=(V_{\mathrm l}\chi_{\mathrm l}f,\,
V_{\mathrm h}\chi_{\mathrm h}f),\qquad
\mathcal A=\mathcal A_{\mathrm l}\oplus\mathcal A_{\mathrm h},\qquad
\mathbb H=H_s^{\mathrm{full}}\otimes I+I\otimes(A_{\mathrm l}\oplus A_{\mathrm h}).
\tag{33}
\]

The cutoff margins justify each branch's zero extension first on the compact core inside \(\mathcal D_{g_0}\). There is no sum of unspecified local patches or associated covering entropy; the single canonical tube and two fixed cutoff functions give the entire cover.

Put \(\eta_N=\max(\eta_{\mathrm l},\eta_{\mathrm h})\) and \(d_N=\max(d_{\mathrm l},d_{\mathrm h})\). Since each source \(H+B_N\) is nonnegative, increasing its coefficient to \(1+\eta_N\) in (27) and (32) is valid. The ordinary full Hamiltonian IMS identity is
\(\sum_\nu q_H[\chi_\nu f]=q_H[f]+(2N)^{-1}\int\sum_\nu|\nabla\chi_\nu|^2\|f\|^2\).
It follows that

\[
\boxed{
q_{\mathbb H}[Vf]
\le(1+\eta_N)q_{H_{\mathrm{adj}}^{\mathcal D_{g_0}}}[f]
+c_N\|f\|^2,
\qquad
c_N=\eta_NB_N+d_N+(1+\eta_N)C_{\mathrm{IMS},g_0},
}
\tag{34}
\]

\[
\eta_N=O(N^{-1/2}\log N),\qquad
c_N=O(N^{3/2}\log N),\qquad
\operatorname{Tr}_{\mathcal A}e^{-u(A_{\mathrm l}\oplus A_{\mathrm h})}<4
\quad(u\ge\beta_-/2).
\tag{35}
\]

Both cutoffs preserve the scalar and fermionic multiplication terms exactly after summation. All Fock modes and all external source components remain present. Applying (34) to differences of core approximants extends the isometry and form inequality to the full source Friedrichs domain.

## Heat and scope

The source has compact resolvent and finite heat trace by the ambient confinement estimate and its Dirichlet restriction. The full singlet and both ancillary operators have the compactness and heat summability established in their constructions. For sufficiently large \(N\), \(0<\eta_N\le1\). Min–max applied to (34), with \(u=\beta/(1+\eta_N)\), gives

\[
Z_{\mathrm{adj}}^{\mathcal D_{g_0}}(\beta)
\le4e^{u c_N}Z_s(u).
\tag{36}
\]

This is an indexed eigenvalue comparison through a form isometry; it does not replace Dirichlet heat by a position-restricted Gibbs trace. Integrating the established original full-singlet energy bound, with constant \(\mathcal E_{m,I}\) on \([\beta_-/2,\beta_+]\), returns the original temperature:

\[
\log\frac{Z_{\mathrm{adj}}^{\mathcal D_{g_0}}(\beta)}{Z_s(\beta)}
\le\log4+\frac{\beta}{1+\eta_N}
\left[c_N+\eta_N\mathcal E_{m,I}N^2\right]
=O_{m,g_0,I}(N^{3/2}\log N).
\tag{37}
\]

This proves (2). It applies to the actual full Dirichlet input region \(\lambda_2>g_0\), including all of its one-small-inertia part and the reducible branch, with no norm cap or assumed Gibbs localization. The physical Hamiltonian, mass, fermion space, singlet denominator, and inverse temperature remain those in the problem.

The condition on the second inertia eigenvalue remains an actual Dirichlet boundary. Configurations with two or more small inertia eigenvalues have not been covered or bounded here. The proof does not establish an unrestricted adjoint heat comparison, uniformity as the mass is removed, or any of the requested rank, regulator-removal, or low-temperature limits.
