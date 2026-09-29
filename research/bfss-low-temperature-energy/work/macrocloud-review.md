# Macrocloud review

The [normal-cloud geometric estimate](normal-cloud-geometry.md), equations (1)–(23), and the complete [macrocloud vacuum bound](macrocloud-vacuum.md), equations (1)–(18), pass independent review. In particular, the construction proves the actual singlet planar upper envelope

\[
0\le\limsup_{N\to\infty}
N^{-2}\inf\sigma(H_{N,m}|_{\rm singlet})
\le Cm
\]

for sufficiently small positive \(m\), with the prescribed unshifted Hamiltonian and rank-first order. It does not establish a planar vacuum limit, a thermal limit, or a stronger entropy exponent.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and these source notes were read. The [fixed-orbit tube](fixed-orbit-tube.md), equations (1)–(24), is a separately audited input: the root research agent independently read and passed its block-polar proof, normality cancellation, global uniqueness, no-focal argument, isometry, and core inclusion. The reviewer of the present note authored that tube source and does not count this as an independent review of their own writing. The complete flat normal-fiber calculation has its own [independent review](normal-cloud-energy-review.md); its coefficients were also checked directly when assembling the present audit.

## Geometric input

For clarity, the global tube input is stronger than a local inverse-function argument. With \(\rho\) the least full center separation and \(a(Y)=\max_I\|Y_I\|_{\rm op}\), it gives

\[
\|q+Y-p\|^2-\|Y\|^2
\ge
\left(1-\frac{6\sqrt2\,a(Y)}{\rho}\right)\|p-q\|^2
\]

for every point \(p\) on the fixed center orbit. Thus the orbit base point is globally unique whenever \(a(Y)<\rho/(6\sqrt2)\). The blockwise polar reduction is allowed in \(U(N)\), whose conjugation orbit equals the \(SU(N)\) orbit; singular diagonal blocks cause no problem. The normal map is an injective local diffeomorphism and hence a diffeomorphism onto an open physical region.

The exact volume is \(J\,d\mathrm{vol}_{\mathcal O}\,dY\), where \(J=\det(1-S_Y)>0\). Multiplication by \(J^{-1/2}\), with the orbit-volume normalization and the fermion gauge action, is therefore an exact singlet isometry. The cutoff support \(a(Y)\le\rho/64\) lies strictly inside the larger chart \(a(Y)<\rho/32\). Smooth invariant approximation puts the trial vector in the original physical form domain.

## Weighted curvature

The weighted adjoint contraction in geometry equation (5) can be verified without a representation-theoretic estimate. Give a cross color edge \(a,b\) weight \(w_{ab}=r_{ij}^{-2}\), and give every within-block edge weight zero. Write \(d_a=\sum_b w_{ab}\). Summing the two orthonormal real generators for each positive edge makes the weighted commutator Laplacian act as

\[
(d_a+d_b)Z_{ab}\quad(a\ne b),
\qquad
2(D-W_{\rm edge})z
\quad\hbox{on diagonal entries}.
\]

The first operator is bounded by \(2d_{\max}\), and the graph Laplacian is bounded by \(2d_{\max}\). Since \(d_{\max}\le N\mathsf B\), the source's bound \(4N\mathsf B\) follows, including on the traceless subspace.

For normalized orbit tangents \(v_t=[t,C]/r_t\),

\[
\mathrm{II}(v_t,v_s)=P_{\mathcal N}[t/r_t,v_s].
\]

Its symmetry follows after normal projection from the Jacobi identity. Summing the weighted commutator estimate over unit tangents proves

\[
\|\mathrm{II}\|^2\le4N^3\mathsf B,
\qquad
\|S_Z\|_{\rm HS}^2\le4N\mathsf B\|Z\|^2.
\]

The fixed orbit is not minimal. The source retains its mean curvature correctly, and its direct shape estimate \(6a(Y)/\rho\) is stronger than the conservative bound in the tube input.

The linear shape map \(L:Z\mapsto S_Z\) has operator norm at most \(2\sqrt{N\mathsf B}\) into Hilbert–Schmidt tangent operators. Hence, for \(\|S_Y\|\le\kappa=1/8\),

\[
|\nabla\log J|^2
=|L^\ast(1-S_Y)^{-1}|^2
\le\frac{4N\mathsf B\,\dim\mathcal O}{(1-\kappa)^2}
\le\frac{256}{49}N^3\mathsf B.
\]

Concavity of \(\log\det(1-S_Y)\) in normal directions makes \(\Delta\log J\le0\). The resulting upper bound \(V_J\le(32/49)N^2\mathsf B\) therefore holds without dropping an unbounded positive contribution.

## Horizontal term

In the equivariant orbit frame, horizontal transport changes the normal coordinate by the normal projection of \(-[K,Y]\). Consequently

\[
H_{[K,C]}\log J=-\langle\nabla\log J,[K,Y]\rangle.
\]

Parseval over the color generators and \(\rho\|K\|_{\rm HS}\le\|[K,C]\|\) give the source's bound

\[
|\nabla^h\log J|^2
\le36\,\frac{a(Y)^2}{\rho^2}|\nabla\log J|^2.
\]

This is the horizontal derivative with the normal connection included. On the cutoff support, it is at most \((9/1024)|\nabla\log J|^2\). The exact horizontal metric contributes the factor \((1-\kappa)^{-2}\); splitting the derivative from the real Jacobian drift gives the stated coefficient \(128/49<3\) on the bare horizontal kinetic form.

The remaining drift coefficient is

\[
\frac{256}{49}\,\frac9{1024}\,
\frac14\,\frac{64}{49}
=\frac{36}{2401}<\frac1{64}.
\]

Thus geometry equation (13) has the claimed constant. No derivative of \(J\) along the orbit is omitted.

## Gaussian angular count

For a skew normal-space operator \(\mathcal C\), differentiating the normalized real Gaussian gives a centered quadratic form. Its variance is exactly

\[
\|\mathcal L_{\mathcal C}\phi_W\|^2
=\frac18\operatorname{Tr}
W^{-1}[\mathcal C,W]W^{-1}[\mathcal C,W].
\]

There is no determinant derivative because the normal flow is orthogonal. The commutator with a symmetric \(W\) is symmetric, so the trace is nonnegative.

The internal-to-cross count was checked separately. For one fixed real generator joining blocks \(i,j\), the color Hilbert–Schmidt sum from the full block-diagonal space is \(n_i+n_j\). Normal projection leaves eight spatial directions. Both argument orders and the two real generators therefore give the factor \(4(p-1)\) in source equation (15). The assumption \(w\le\rho\) justifies

\[
\frac{(r_{ij}-w)^2}{r_{ij}^2}\le1.
\]

For a third block \(k\), a fixed real generator contributes at most \(2\operatorname{Tr}(P_{ik}P_{jk})\); summing the two real generators doubles this. Since \(\operatorname{Tr}(P_{ik}P_{jk})\le8\) and \(|r_{ik}-r_{jk}|\le r_{ij}\), the intervening inverse gap cancels. The complete three-block sum is bounded by the square of an inverse-distance row sum. These counts establish, with the kinetic factor \(1/(2N)\),

\[
T_{\rm boson,hor}
\le N^2\left(\mathsf A^2+
\frac{2f_\ast\mathsf A}{w}\right).
\]

The actual normal projection is retained throughout. A common minimum-gap replacement would not prove this estimate.

For the fermion term, write \(R=1_{16}\otimes\operatorname{ad}_t\), with \(\|t\|_{\rm HS}=1\). Then \(\|R\|_{\rm HS}^2=32N\). If \(\mathcal J\) is the orthogonal complex structure of a pure Gaussian fermion vector, its gauge-generator variance is

\[
\operatorname{Var}(Q_F(t))
=\frac1{16}\|[R,\mathcal J]\|_{\rm HS}^2
\le\frac14\|R\|_{\rm HS}^2
=8N.
\]

Stabilizer invariance forces the mean of every cross generator to vanish. Weighted summation gives \(T_{\rm fermion,hor}\le4N^2\mathsf B\). The boson–fermion cross term vanishes; the bosonic Gaussian derivative has zero mean. The purity and Gaussianity hypotheses are used here and are satisfied by the chosen fixed sea and internal vacua.

## Cutoff and form domain

The least precision is \(w\). For every unit vector \(v\), the normal projection representing \(v^\dagger Y_Iv\) has Hilbert–Schmidt norm at most one, so its Gaussian variance is at most \(1/(2Nw)\). A \(1/4\)-net of the complex unit sphere has cardinality at most \(9^{2N}\), and the operator norm is at most twice the maximum absolute quadratic form on this net. This proves

\[
\mathbb P\{a(Y)\ge s\}
\le18\exp\!\left[N\left(2\log9-\frac{ws^2}{4}\right)\right].
\]

At \(s=\rho/128\), the assumption \(w\rho^2\ge2^{20}\) gives a strictly negative exponent with a numerical margin. The deleted flat kinetic and multiplication terms have polynomial Gaussian moments at fixed cloud parameters. The Lipschitz cutoff derivative is bounded, so their expectation changes and the normalization error are \(o(N^2)\).

The source also differentiates the cutoff horizontally. Its squared derivative is bounded by

\[
\frac{4\cdot256^2N\mathsf B}{\rho^2}\|Y\|^2
\]

on the same exponentially small tail. Cauchy–Schwarz controls both this term and its cross term with the uncut horizontal derivative. The metric factor is bounded on the support. The Jacobian terms are controlled pointwise there. This closes the actual form estimate; no orbit derivative is replaced by a flat transverse derivative.

Combining the estimates and rounding \(128/49\) up to \(3\), the total coefficient of \(\mathsf B\) is at most

\[
12+\frac{32}{49}+\frac1{64}
=\frac{39729}{3136}<13.
\]

Thus the geometric correction in source equation (23) is indeed

\[
N^2\left(3\mathsf A^2+
\frac{6f_\ast\mathsf A}{w}+13\mathsf B\right)+o(N^2).
\]

Here \(E_{\rm flat}\) includes every multiplication term of \(H_{N,m}\), including the Yukawa term and the positive scalar regulator. There is no hidden mass subtraction.

## Grid and full-sequence assembly

The macrocloud uses \(K=M^9\), \(r_{ij}=M^5|i-j|\), and \(w=2M^{-3}\). The shell count in its equation (10) is valid: for \(\ell=|i-j|_\infty\ge1\), the number of lattice differences is at most \(18\cdot3^8\ell^8\). Since the summand \(x^{8-p}\) is increasing for \(p=1,2\),

\[
\sum_{\ell=1}^{M-1}\ell^{8-p}
\le\int_1^M x^{8-p}\,dx
\le\frac{M^{9-p}}{9-p}.
\]

The resulting rows obey \(A_M\le a_9M^{-6}\), \(B_M\le b_9M^{-12}\), with the stated numerical \(a_9,b_9\). The exact limiting center moment is

\[
Q_M=\frac34M^{10}(M^2-1).
\]

This follows by summing the variance \((M^2-1)/12\) in each of the nine coordinates, including the \(M^{10}\) scale. Also \(w\rho^2=2M^7\ge2^{20}\) for \(M\ge7\).

The independently reviewed flat energy contributes \(27M^{-12}/4+8M^{-6}A_M+57A_M^2/8\), with every displayed regulator term retained. Adding the geometric correction gives the coefficients \(11\) on \(M^{-6}A_M\), \(81/8\) on \(A_M^2\), and \(13\) on \(B_M\). Therefore valid explicit constants are

\[
C_0=\frac{27}{4}+11a_9+\frac{81}{8}a_9^2+13b_9,
\qquad
C_1=\frac32+2a_9.
\]

They give

\[
g_+(m)\le C_0M^{-12}+C_1m^2M^{12}
\]

for every fixed integer \(M\ge7\).

Rounding the block ranks does not restrict the rank sequence: for all sufficiently large \(N\), positive floor/ceiling block ranks exist, their fractions converge to \(M^{-9}\), and subtracting their weighted center mean changes no gap. The center moment converges to the displayed \(Q_M\). The orbit isometry and cutoff construction apply at each such rank.

Finally choose \(M=\lceil m^{-1/12}\rceil\) after establishing the fixed-\(M\) planar upper envelope. For \(0<m\le7^{-12}\),

\[
M^{-12}\le m,\qquad m^2M^{12}\le2^{12}m.
\]

The block count is therefore fixed throughout the rank limit at every fixed mass. The theorem follows with \(C=C_0+2^{12}C_1\). Positivity of the prescribed supersymmetric Hamiltonian and its positive mass term gives the lower inequality \(0\le g_+(m)\); the previously proved vacuum floor supplies the separately cited \(c_\ast m^2\) bound.

All requested source clarifications are resolved. No mathematical correction remains necessary. The reviewed claim is an \(O(m)\) planar vacuum upper envelope from one actual singlet vector at each sufficiently large rank, and its stated limitations are correct.

## Verification

The reviewer read and independently ran the [finite normal-space check](check-normal-cloud-geometry.py). All eight noncollinear cases passed, including unequal block ranks, the exact rank-eight internal-to-cross projection, the projected angular trace, the second fundamental form, and the mean-curvature vector. These finite checks support the normalization audit; the all-rank conclusion follows from the proofs above. Raw-byte control-character scans, display and inline math-delimiter counts, local links, and trailing-whitespace checks also passed for the source and review batch.
