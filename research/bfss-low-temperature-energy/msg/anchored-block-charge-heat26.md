# Anchored block charge heat comparison

An exact multiplication frame routes every cross-block adjoint component through one largest block. Its singular derivative depends only on the star normal radii joining that anchor. No inverse radius of a direct pair of small blocks occurs. The complete moving-frame derivative, a partial weighted Hardy inequality, and compressed child word frames give a same-rank adjoint multiplicity heat comparison on a chosen labeled regular block tube.

For fixed block count, positive base inertia gap, positive mass, and uniform tube geometry, the logarithm of the heat ratio against the original full-singlet partition function is \(O(N^{3/2})=o(N^2)\). The final tube has no radius or matrix-norm cap and includes all star-radius zero sets in its Dirichlet form domain. Its smooth global labeling and injective normal parametrization are explicit assumptions. No global labeling, cover of an actual third-inertia-eigenvalue region, or unrestricted charged comparison is inferred.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [block normal geometry](../work/block-normal-geometry.md), [two-block frame](two-block-adjoint-heat24.md), [unbounded-radius construction](unbounded-radius-adjoint-heat24.md), [one-weak-inertia proof](one-weak-inertia-heat25.md), and [compressed word proof](polynomial-word-charge-heat25.md) were read. The root proposed the anchor mechanism, exact seed multiplication factorization, and partial weighted Hardy estimate. Lacia derived the composition normalization, full moving-frame calculation, and resulting form and heat theorem. The same existing collaborator independently checked those mechanisms and constants during development. The completed source received the sole [full-file review](anchored-block-charge-heat-review26.md). This records joint development without describing it as blind discovery.

## Statement

Fix \(k\ge2\), ranks \(n_0,\ldots,n_{k-1}\ge1\) with sum \(N\), and choose the anchor label so \(n_0=\max_i n_i\ge N/k\). Let \(\mathcal B\) be a selected smooth invariant embedded regular block branch with globally labeled equivariant orthogonal projectors \(P_i(B)\) of ranks \(n_i\). In a block representative \(B_I=\bigoplus_i B_I^i\). Assume

\[
\operatorname{Comm}(B)=\mathcal C_B=\bigoplus_{i=0}^{k-1}\mathbb C P_i,
\qquad
\mathcal I_B=\sum_{I=1}^9\operatorname{ad}_{B_I}^2,
\qquad
\mathcal I_B|_{\mathcal C_B^\perp}\ge G I,
\qquad G>0.
\tag{1}
\]

The inertia in (1) has no kinetic coefficient \(1/N\). Thus each nontrivial child has adjoint gap at least \(G\), and every cross intertwiner has that gap. All block-diagonal globally traceless tuples are tangent to the chosen branch. The remaining tangent directions are cross-block orbit directions \(L_BK=(i[K,B_I])_I\).

Let \(\Omega\) be the image of a chosen invariant open normal-bundle region under a globally injective normal map with smooth equivariant inverse,

\[
X=B(X)+Y(X),\qquad
Y\in N_B\mathcal B=\{Y\text{ cross-block}:L_B^*Y=0\},
\qquad
\rho=\|Y\|<\eta\sqrt G,\qquad
\|S_Y\|\le\theta<1.
\tag{2}
\]

Here \(\eta>0\) and \(\theta<1\) are fixed. The region may contain \(Y=0\) and every star-radius zero set. The labels are part of the assumptions even when ranks coincide. Neither (1) nor the shape bound alone is asserted to imply global injectivity. No upper bound on \(B\), \(X\), or their operator norms is imposed.

Normal space is the orthogonal sum of its block-pair fibers. For \(a=1,\ldots,k-1\), write

\[
Y^a=P_aYP_0+P_0YP_a,\qquad
\rho_a=\|Y^a\|,\qquad
s_a=n_an_0,\qquad
c_a=\dim_{\mathbb R}N_{a0}=16s_a.
\tag{3}
\]

The norms include the sum over all nine matrices. Let \(\Pi_a\) be the orthogonal projection of the external matrix space onto all ordered cross sectors incident to block \(a\); it excludes \(\operatorname{End}P_a\). These projections depend on \(B\) and are constant in each normal fiber. Their sum has eigenvalue one on star sectors, two on non-anchor cross sectors, and zero on diagonal sectors, so \(\sum_a\Pi_a\le2I\).

Let \(H_{\mathrm{adj}}^\Omega\) be the original componentwise Dirichlet Hamiltonian on
\([L^2(\Omega)\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}\), with the full prescribed fermion fiber, mass \(m>0\), and kinetic coefficient \(1/(2N)\). Its trace is the adjoint multiplicity trace, with no factor \(N^2-1\). Denote it by \(Z_{\mathrm{adj}}^\Omega\), and write \(Z_{\mathrm{sing}}\) for the original full-singlet trace at the same rank and mass. For every compact \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), the theorem is

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\mathrm{adj}}^\Omega(\beta)}
{Z_{\mathrm{sing}}(\beta)}
\le C_{m,G,\eta,\theta,k,I}N^{3/2},
\qquad N\ge N_{m,G,\eta,\theta,k,I}.
}
\tag{4}
\]

The constants are uniform over the ranks and selected labeled tubes satisfying these assumptions. An empty source uses \(\log0=-\infty\).

## Directional geometry

At a block representative, split the branch tangent orthogonally into all block-diagonal variations \(H\) and cross-orbit variations \(v_K=L_BK\). Let \(Q_B\) be the orthogonal projection onto normal space. Differentiating the block chart gives

\[
\mathrm{II}(H,H')=0,\qquad
\mathrm{II}(H,v_K)=Q_B i[K,H],\qquad
\mathrm{II}(v_K,v_L)=Q_B i[K,v_L].
\tag{5}
\]

The last expression is symmetric after normal projection, since its antisymmetric part is an orbit tangent by the Jacobi identity. Choose an orthonormal orbit tangent basis \(v_j=L_BK_j\). The gap implies \(\sum_j|K_j\rangle\langle K_j|\le G^{-1}I\) on the cross Hermitian generator space.

For any normal \(Z\), completeness over the diagonal tangent directions gives
\(\sum_{H,j}|\langle Z,\mathrm{II}(H,v_j)\rangle|^2
=\sum_j\|P_{\mathrm{diag}}i[Z,K_j]\|^2
\le2N\|Z\|^2/G\).
The last inequality uses the full trace-orthonormal color Casimir. Counting both transpose mixed blocks doubles this. For the orbit-orbit contribution, Bessel's inequality over the orthonormal \(v_l\) gives
\(\sum_{j,l}|\langle Z,i[K_j,v_l]\rangle|^2
\le\sum_j\|[K_j,Z]\|^2\le2N\|Z\|^2/G\). Hence

\[
\operatorname{Tr}S_Z^2
\le\frac{6N}{G}\|Z\|^2,
\qquad
\sum_H\|S_ZH\|^2\le\frac{2N}{G}\|Z\|^2,
\qquad
\operatorname{Tr}S_Z=0.
\tag{6}
\]

For the last identity, diagonalize \(L_B^*L_B\) separately in each block-pair generator space. Every resulting \(K_j\) is supported in one pair, so \(i[K_j,v_j]\) is block diagonal and has zero normal projection. Diagonal affine lines also have zero second fundamental form. This proves minimality without imposing a mixed-only shape matrix; in more than two blocks the orbit-orbit shape entries need not vanish.

The exact normal metric and measure are
\(ds^2=|(I-S_Y)dB|^2+|dz+\omega(dB)z|^2\) and
\(dX=J\,d\mathrm{vol}_{\mathcal B}\,dz\), where \(J=\det(I-S_Y)>0\). Keep this original measure and the original wavefunction. At fixed \(B\) and fixed other edge coordinates, (6) implies

\[
\frac{\partial_{\rho_a}\log J}{\rho_a}
=-\frac{\operatorname{Tr}[(I-S_Y)^{-1}S_{Y^a}]}{\rho_a^2}
\ge-\frac{6N\rho}{G(1-\theta)\rho_a}.
\tag{7}
\]

Indeed \(\operatorname{Tr}S_{Y^a}=0\), so one may subtract identity from the inverse and use
\((I-S_Y)^{-1}-I=(I-S_Y)^{-1}S_Y\). Hilbert–Schmidt Cauchy–Schwarz with (6) gives exactly (7). No symmetry of the full shape spectrum is needed.

For a Hilbert-valued compact test away from \(\rho_a=0\), complete the square
\(\nabla_{z_a}f+\alpha z_a f/\rho_a^2\), with \(\alpha=(c_a-2)/2\), in the measure \(J\,dz\). Put \(D=6N/[G(1-\theta)]\). The drift term is bounded below by \(-D\rho/\rho_a\). Young's inequality absorbs half of \(\alpha^2\int|f|^2/\rho_a^2\) and leaves \(D^2\int\rho^2|f|^2/2\). Consequently

\[
\boxed{
\int_\Omega\frac{\|f\|^2}{\rho_a^2}\,dX
\le\frac{16N}{(c_a-2)^2}T_a[f]
+\frac{144N^2}{(c_a-2)^2G^2(1-\theta)^2}
\int_\Omega\rho^2\|f\|^2\,dX,
\quad
T_a[f]=\frac1{2N}\int_\Omega\|\nabla_{z_a}f\|^2\,dX.
}
\tag{8}
\]

The radial vector field of this edge bundle is intrinsic, so local orthonormal fiber coordinates give the same global identity. A base partition of unity adds no vertical derivative. Compact support handles any additional tube boundary by zero extension; no product-domain assumption is used.

## Child frame

Temporarily impose \(\max_I\|B_I\|_{\mathrm{op}}<R\). For child \(i\), remove its center only inside the auxiliary frame:
\(A_I^i=B_I^i-\operatorname{Tr}(B_I^i)I_{n_i}/n_i\). This leaves its conjugation inertia unchanged and gives \(\|A_I^i\|_{\mathrm{op}}<2R\). Use the compressed word frame on that traceless tuple with scale \(2R\) and threshold \(g=G/2\), so the actual gap has a strict margin. Put

\[
P_R=100\bigl(3+N+2R+(2R)^{-1}+g+g^{-1}\bigr),
\qquad \Lambda_R=\log P_R.
\tag{9}
\]

The [sampled polar-frame construction](polynomial-word-charge-heat25.md#sampled-polar-frame) gives, for \(n_i\ge2\), an exact smooth covariant analysis map \(W_i:\mathcal M_{n_i}\to\mathbb C^{q_i}\) with

\[
W_i^*W_i=I,\qquad
\log q_i\le271\Lambda_R,\qquad
\sum_\alpha(\partial_\alpha W_i)^*(\partial_\alpha W_i)
\le Q_i I,\qquad
Q_i\le C\left[\frac{n_i}{G}\Lambda_R+1\right].
\tag{10}
\]

This is a full-matrix bound, including the scalar summand. To see that the cited operator estimates give it directly, their normal and residual bounds act on all of \(\mathcal M_{n_i}\), while the Lie Casimir on
\(\mathbb C I\oplus\mathcal M_{n_i}^0\) is at most \(2n_i I\). No assumption that the residual preserves those two summands is needed. For \(n_i=1\), take the constant identity analysis on \(\mathbb C\), with \(q_i=1\) and \(Q_i=0\).

All coordinate derivatives in (10) are those of the traceless child tuple. Orthogonal projection from diagonal base variations to that tuple is contractive for this operator-row bound, and child-center variations have zero derivative. Choose one fixed word-list construction for each child rank, using the same list whenever two child ranks agree, and pad the coefficient spaces with zeros to a common dimension \(q_{\max}=\max_iq_i\). These choices preserve every bound in (10). Intrinsic evaluation on \(\operatorname{End}P_i\) requires no choice of a global basis in that block. Covariance under \(SU(n_i)\) is equally covariance under \(U(n_i)\), because the action on \(\mathcal M_{n_i}\) is conjugation. No child Hamiltonian or child fermion sector is introduced.

## Exact star factorization

For \(\rho_a>0\), define \(Z_I^a=\sqrt2P_aY_IP_0/\rho_a\), so \(\sum_I\|Z_I^a\|_{\rm HS}^2=1\). Define the complex-bilinear multiplication map

\[
\mu_Z:
\mathcal M_{n_a}\otimes\mathcal M_{n_0}\otimes\mathbb C^9
\longrightarrow\operatorname{Hom}(\mathbb C^{n_0},\mathbb C^{n_a}),
\qquad
\mu_Z(A\otimes B\otimes e_I)=AZ_IB,
\qquad
J_Z=\mu_Z^*.
\tag{11}
\]

There is no adjoint on \(B\). In orthonormal matrix units,
\(\mu_Z(E_{pq}\otimes E_{rs}\otimes e_I)=(Z_I)_{qr}E_{ps}\). Therefore

\[
\mu_Z\mu_Z^*=I,\qquad
J_Z^*J_Z=I,\qquad
(D J_Z)^*(D J_Z)=
\left(\sum_I\|D Z_I\|_{\rm HS}^2\right)I.
\tag{12}
\]

The last identity follows by applying the same matrix-unit sum to \(D Z\). The analysis \(J_Z\) is complex-linear in its input matrix, although it depends conjugate-linearly on the seed. Both facts are compatible with (12).

Set

\[
W_{a0}=(W_a\otimes W_0\otimes I_9)J_{Z^a},
\qquad W_{a0}^*W_{a0}=I.
\tag{13}
\]

For unitary block transformations \(V_a,V_0\),
\(\mu_{V_aZV_0^*}(\operatorname{Ad}_{V_a}A\otimes
\operatorname{Ad}_{V_0}B\otimes e_I)
=V_a\mu_Z(A\otimes B\otimes e_I)V_0^*\).
Thus (13) is covariant, including the relative central \(U(1)\) character, which is carried by \(J_Z\). The center-independent child frames do not remove that character. Taking adjoints of the synthesis columns gives a covariant opposite-orientation isometry \(W_{0a}\). Equivalently,
\(W_{0a}(\zeta)=\overline{W_{a0}(\zeta^*)}\); two conjugations make this complex-linear.

For fixed \(B\), a seed-family variation with
\(h=\sum_\alpha\sum_I\|D_\alpha Z_I^a\|^2\) has derivative-row cost exactly \(h\), since both child analyses are isometries. In particular,
\[
\sum_{\alpha\in N_{a0}}
(\partial_\alpha W_{a0})^*(\partial_\alpha W_{a0})
=\frac{16s_a-1}{\rho_a^2}I
\le\frac{16s_a}{\rho_a^2}I.
\]
For a diagonal base family, the three derivative terms in (13) instead give the bound \(3(Q_a+Q_0+h)\). These estimates remain valid with arbitrary auxiliary coefficients.

## Anchor composition

For two distinct non-anchor labels \(a,b\), multiplication has the canonical adjoint

\[
\mu_{ab}(A\otimes B)=AB,\qquad
\mu_{ab}\mu_{ab}^*=n_0 I_{\operatorname{Hom}(b,a)},
\qquad
J_{ab}=\mu_{ab}^*/\sqrt{n_0}.
\tag{14}
\]

Indeed \(\mu_{ab}^*(E_{ij})=\sum_{\alpha=1}^{n_0}E_{i\alpha}\otimes E_{\alpha j}\). The map \(J_{ab}\) is an isometry and intertwines every block unitary action, with the anchor action cancelling between its two factors. Define

\[
W_{ab}=(W_{a0}\otimes W_{0b})J_{ab},
\qquad W_{ab}^*W_{ab}=I.
\tag{15}
\]

If \(A_u,B_v\) are the exact Parseval synthesis columns of the two star analyses, the composed synthesis columns are \(A_uB_v/\sqrt{n_0}\). Their Gram is exactly identity. In frozen-base normal directions, only \(W_{a0}\) changes with \(Y^a\), and only \(W_{0b}\) changes with \(Y^b\). These coordinate families are orthogonal, so their derivative-row bounds add without a product-rule factor two or a factor \(n_an_b\). Common base directions, where both factors can vary, will use the two-term product inequality below.

Assemble the child traceless analyses, the \(k\) scalar contractions \(\operatorname{Tr}(P_i\zeta)/\sqrt{n_i}\), both orientations of every star, and (15) for every other ordered cross sector. The normalized block identities are orthonormal; these \(k\) coefficients give an isometry on the traceless block-scalar subspace with one redundant output relation. This avoids a choice of basis in that \((k-1)\)-dimensional subspace. Denote the full map on \(\mathcal M_N^0\) by \(W_R\). It is exactly isometric and covariant. Its coefficient count satisfies

\[
W_R^*W_R=I,\qquad
K_R\le128k^2(\max_iq_i)^4,\qquad
\log K_R\le C\bigl(\log k+\Lambda_R\bigr),
\qquad
\sum_{\alpha\in N_{a0}}
(\partial_\alpha W_R)^*(\partial_\alpha W_R)
\le\frac{16s_a}{\rho_a^2}\Pi_a.
\tag{16}
\]

The elementary count includes at most \(kq_{\max}\) child coefficients, \(k\) scalar coefficients, \(18(k-1)q_{\max}^2\) star coefficients, and \(81(k-1)(k-2)q_{\max}^4\) non-anchor coefficients. Distinct external sectors have distinct target summands. Their normal bounds therefore assemble as the incidence operator in (16), without a count of cross sectors. The frame ignores direct non-anchor normal seeds, while retaining those external source sectors exactly.

Its coefficient arrays have a block label for each child or scalar sector and an ordered pair of block labels for each cross sector, together with the common chosen anchor. The remaining indices are word indices and one or two spatial seed indices. If labels and the anchor are relabeled together, the arrays transform only by that block-index permutation: equal-rank children use the same padded analysis, and all multiplication maps are canonical. One may add zero slots for unused ordered block triples without changing the estimates. This precision is permutation covariance of the labeled construction; it does not by itself choose an anchor or define a global unlabeled frame.

## Moving frame

For a diagonal base direction \(H\), use the true normal-parallel lift \(Y'=-S_YH\). The mixed second fundamental form in (5) pairs an edge-supported \(Z\) only with orbit generators in that edge. Hence
\(P_{a0}S_YH=S_{Y^a}H\), and (6) gives
\(\sum_H\|D_HZ^a\|^2\le2N/G\). The star radius has zero derivative in this lift because its displacement is an orbit tangent orthogonal to \(Y^a\). The block projectors, the scalar channels, and \(J_{ab}\) are fixed in these diagonal directions. The three-term star derivative and two-term composition derivative therefore imply

\[
\sum_H\|(D_HW_R)\zeta\|^2
\le\left[12\sum_iQ_i+\frac{24N}{G}\right]\|\zeta\|^2.
\tag{17}
\]

For a non-anchor sector the intermediate bound is
\(6(Q_a+Q_b+2Q_0+4N/G)\); it is at most the displayed bound. The direct star, child, and scalar sectors obey the same upper bound.

For an orbit tangent \(v_K=L_BK\), exact conjugation transports \(Y\) by \(i[K,Y]\). In a multiblock branch this has the generally nonzero normal component \(\nu_K=Q_B i[K,Y]\). The true normal-parallel derivative is consequently

\[
D_{v_K}^{\rm hor}W_R
=-W_R\operatorname{ad}_{iK}
-D_YW_R[\nu_K].
\tag{18}
\]

This formula includes moving projectors and the multiplication intertwiners. Treating the conjugation path itself as normal-parallel would omit its second term.

Put \(v_i=\sum_I\|P_iY_I\|_{\rm HS}^2\), so \(\sum_i v_i=\rho^2\). Since every diagonal block of \(Y\) is zero, full Hermitian completeness gives

\[
\begin{aligned}
\sum_t\sum_I\|P_a[t,Y_I]P_0\|_{\rm HS}^2
&=n_av_0+n_0v_a,\\
\sum_j\|\nu_{K_j}^a\|^2
&\le\frac2G(n_av_0+n_0v_a)
\le\frac{2s_a\rho^2}{G},\\
h_a^{\rm orb}:=\sum_j\|D Z^a[\nu_{K_j}^a]\|^2
&\le\frac{2s_a\rho^2}{G\rho_a^2}.
\end{aligned}
\tag{19}
\]

For the first line the general additional term is
\(-2\operatorname{Re}[\operatorname{Tr}(P_aY_I)
\operatorname{Tr}(P_0Y_I)]\), which vanishes here; the scalar generator also commutes and may be omitted. The factor two in the second line converts a rectangular block to the real Hermitian star norm. Normal projection is contractive and preserves each pair fiber. Finally differentiation of \(Y^a/\rho_a\) is a real orthogonal projection divided by \(\rho_a\).

The seed derivative in a direct star has row \(h_a^{\rm orb}\). A composed sector has at most two incident stars; the two-term bound gives
\(\sum_j\|D_YW_R[\nu_{K_j}]\zeta\|^2
\le2\sum_a h_a^{\rm orb}\|\Pi_a\zeta\|^2\).
Combining (18) with a second two-term inequality and the full adjoint Casimir yields

\[
\sum_j\|(D_{v_j}^{\rm hor}W_R)\zeta\|^2
\le\frac{4N}{G}\|\zeta\|^2
+\frac{8\rho^2}{G}\sum_a\frac{s_a}{\rho_a^2}
\|\Pi_a\zeta\|^2.
\tag{20}
\]

Converting all horizontal derivatives through the exact inverse metric costs at most \((1-\theta)^{-2}\). The vertical derivatives remain unchanged. Thus the complete original Euclidean derivative satisfies

\[
\boxed{
\begin{aligned}
\sum_\alpha\|(\partial_{x_\alpha}W_R)\zeta\|^2
&\le A_R\|\zeta\|^2
+\Gamma\sum_a\frac{s_a}{\rho_a^2}\|\Pi_a\zeta\|^2,\\
A_R&=\frac{12\sum_iQ_i+28N/G}{(1-\theta)^2}
\le C_{G,\theta}N\Lambda_R,\\
\Gamma&=16+\frac{8\eta^2}{(1-\theta)^2}.
\end{aligned}
}
\tag{21}
\]

This is an operator-row bound, including arbitrary entanglement with the full fermion fiber. In particular no small-block factor was lost in composing the rectangular analyses.

## Partial Hardy absorption

Apply (8) to \(f=\Pi_a\Psi\). Each \(\Pi_a\) is constant under its normal derivative. The coordinate families \(z_a\) are disjoint, even though the incidence projections overlap, so \(\sum_aT_a[\Pi_a\Psi]\le T_\perp[\Psi]\le T[\Psi]\). The bound \((16s_a-2)^2\ge196s_a^2\), together with \(\sum_a\Pi_a\le2I\), gives

\[
\begin{aligned}
\frac{\Gamma}{2N}\sum_a s_a
\int_\Omega\frac{\|\Pi_a\Psi\|^2}{\rho_a^2}\,dX
&\le h_NT[\Psi]+D_H\|\Psi\|^2,\\
h_N&=\max_a\frac{8\Gamma s_a}{(16s_a-2)^2}
\le\frac{2\Gamma}{49n_0}\le\frac{2\Gamma k}{49N},\\
D_H&=\frac{36\Gamma\eta^2N}
{49n_0G(1-\theta)^2}
\le\frac{36\Gamma\eta^2k}
{49G(1-\theta)^2}.
\end{aligned}
\tag{22}
\]

The scalar remainder before using \(\rho^2\le\eta^2G\) is at most
\(36\Gamma N\rho^2/[49n_0G^2(1-\theta)^2]\). There is no extra factor \(k\) from summing the edge kinetic terms or their scalar remainders.

For every \(\varepsilon>0\), the product rule, the actual kinetic normalization, and (21)–(22) give on the capped region

\[
T[W_R\Psi]
\le(1+\alpha_N)T[\Psi]
+(1+\varepsilon^{-1})
\left(\frac{A_R}{2N}+D_H\right)\|\Psi\|^2,
\qquad
\alpha_N=\varepsilon+h_N(1+\varepsilon^{-1}).
\tag{23}
\]

Initially work away from the finite union of sets \(\rho_a=0\). Each is a smooth normal subbundle of codimension \(c_a\ge16\). On a compact subset of the tube, its measure is comparable to smooth product measure, and all coordinate changes have bounded derivatives. Gauge-invariant cutoffs in \(\rho_a\), flat near zero, have squared derivative error \(O(\epsilon^{c_a-2})\). A finite product of these cutoffs proves density of the away-from-star-zero equivariant core in the entire tube Dirichlet form domain. This does not impose a new Dirichlet boundary at a star zero. The singular pointwise frame may be assigned any value on these measure-zero sets.

## Radial assembly

Set \(a_N=N+G\), \(r_X^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
u(X)=\log_2(1+r_X^2/a_N),\qquad
R_j^2=4\,2^j a_N,\qquad
\chi_j(X)=\frac{f(u(X)-j)}{[\sum_{l\ge0}f(u(X)-l)^2]^{1/2}},
\quad j\ge0,
\tag{24}
\]

where a fixed nonnegative \(f\in C_c^\infty((-1,1))\) is positive on \([-3/4,3/4]\). The denominator is bounded below for \(u\ge0\), and at most two summands are nonzero. Exactly as in the cited unbounded-radius proof,

\[
\sum_j\chi_j^2=1,\qquad
\sum_j|\nabla\chi_j|^2\le\frac{c_f}{a_N},\qquad
\operatorname{supp}\chi_j\subset\{r_X^2<R_j^2/2\},\qquad
\chi_j\ne0\ \Longrightarrow\ R_j^2\le8(a_N+r_X^2).
\tag{25}
\]

These are invariant smooth functions, including at the origin. Since \(B\) is block diagonal and \(Y\) is cross-block, \(\|B\|^2\le r_X^2\). Thus each closed shell support has a strict margin inside the base cap \(\max_I\|B_I\|_{\rm op}<R_j\). Construct \(W_j=W_{R_j}\) using one fixed word list for each child rank and this shell. Its parameters are constants when differentiating. The multiplication by \(\chi_j\) permits smooth zero extension across that artificial cap, away from star zeros.

Write \(P_j=P_{R_j}\), \(K_j=K_{R_j}\), and \(\mathcal A=\bigoplus_{j\ge0}\mathbb C^{K_j}\). On a nonzero shell, for fixed \(G>0\) and \(N\ge2\),
\(\log P_j\le C_G\log N+\tfrac12\log(1+r_X^2/a_N)\le C_G\log N+r_X^2/(2a_N)\).
Define \((V\Psi)_j=\chi_jW_j\Psi\), extended by zero from \(\Omega\) into the full configuration space. Covariance makes each coefficient a physical full singlet, and \(V^*V=I\). The cross term between derivatives of \(\chi_j\) and \(W_j\) has zero real part because \(W_j^*\partial W_j\) is skew Hermitian. Equations (21) and (25) give the pointwise operator-row bound

\[
\begin{aligned}
V&:\mathcal H_{\rm adj}^\Omega\longrightarrow
\mathcal H_{\rm sing}^{\rm full}\otimes\mathcal A,\qquad V^*V=I,\\
\sum_\alpha\|(\partial_{x_\alpha}V)\zeta\|^2
&\le\left[\frac{c_f}{a_N}
+C_{G,\theta}N\left(\log N+\frac{r_X^2}{a_N}\right)\right]\|\zeta\|^2
+\Gamma\sum_a\frac{s_a}{\rho_a^2}\|\Pi_a\zeta\|^2.
\end{aligned}
\tag{26}
\]

Apply (22) only after summing the shell rows in (26). This retains the same \(h_N\), rather than repeating a Hardy estimate with shell derivatives.

## Auxiliary energy

Put a diagonal nonnegative operator \(A\) on \(\mathcal A\), with its \(j\)-th block equal to the scalar

\[
e_j=\frac2{\beta_-}\,[\log K_j+2\log(j+1)],\qquad
\operatorname{Tr}_{\mathcal A}e^{-tA}
\le\sum_{j\ge0}(j+1)^{-2}<2,
\quad t\ge\beta_-/2.
\tag{27}
\]

The finite multiplicity \(K_j\) is included exactly. Moreover \(e_j\to\infty\). Since \(\log(j+1)\le C\log P_j\), the coefficient estimate (16) and the shell bound imply

\[
\sum_je_j\chi_j(X)^2
\le C_{G,I}\left(\log N+\log k+\frac{r_X^2}{a_N}\right).
\tag{28}
\]

Only this auxiliary label Hamiltonian depends on the interval \(I\). The physical rank, mass, coupling, and singlet projection are the original ones.

## Physical form

Write the source as \(H=H_{\rm adj}^\Omega=T+V_4+Nm^2r_X^2/2+F\), where \(V_4\ge0\) is the original quartic multiplication potential and \(F\) is the complete signed Yukawa operator on \(\mathcal F_N\). The pointwise isometry \(V\) acts on position and the external adjoint fiber and commutes with \(F\). It therefore preserves separately the quartic, scalar mass, and Yukawa forms. In particular this is neither a child Hamiltonian estimate nor an estimate after discarding fermion sectors.

Let \(\mathbb H=H_{\rm sing}^{\rm full}\otimes I+I\otimes A\). The product rule, (22), and (26)–(28) give, for every \(\varepsilon>0\),

\[
\begin{aligned}
q_{\mathbb H}[V\Psi]
&\le q_H[\Psi]+\alpha_N T[\Psi]
+b_\varepsilon\left[(\log N+k)\|\Psi\|^2
+\frac1{a_N}\int_\Omega r_X^2\|\Psi(X)\|^2\,dX\right],\\
\alpha_N&=\varepsilon+h_N(1+\varepsilon^{-1}),\qquad
b_\varepsilon=C_{G,\eta,\theta,I}(1+\varepsilon^{-1}).
\end{aligned}
\tag{29}
\]

Enlarge the fixed constant in \(b_\varepsilon\) to include \(c_f\). The term \(k\) pays the scalar Hardy remainder in (22), and also bounds \(\log k\). No moment of a charged Gibbs state occurs in (29).

The established [ambient confinement estimate](../work/operator-audit.md#confinement-estimate) is componentwise and remains valid with the external matrix fiber and any source Dirichlet restriction:

\[
H+B_N\ge T+\frac{Nm^2}{4}r_X^2,\qquad
B_N=\frac{32(N^2-1)}{m^2}.
\tag{30}
\]

Both positive quantities in (30) are retained. Define

\[
\begin{gathered}
\lambda_N=\alpha_N+\frac{4b_\varepsilon}{a_NNm^2},\qquad
d_N=b_\varepsilon(\log N+k),\qquad
c_N=d_N+\lambda_NB_N,\\
\boxed{\ q_{\mathbb H}[V\Psi]
\le(1+\lambda_N)q_H[\Psi]+c_N\|\Psi\|^2.\ }
\end{gathered}
\tag{31}
\]

Equivalently, \(q_{\mathbb H+B_N}[V\Psi]\le(1+\lambda_N)q_{H+B_N}[\Psi]+d_N\|\Psi\|^2\). This absorbs the growing shell radius in the original scalar mass term, without changing the physical target mass.

## Domain and heat comparison

First prove (26)–(31) on the invariant compact smooth core inside \(\Omega\), away from the star zero sets. Only finitely many shells occur on the support of each core vector; strict cap margins give valid smooth zero extensions into the full configuration space. The capacity argument after (23) removes the auxiliary avoidance of star zeros. Thus this core is dense in the entire source Dirichlet form domain, including those zero sets; no extra boundary is imposed there.

By (30), the source Friedrichs form norm controls \(T\) and \(r_X^2\). The same pointwise Yukawa estimate used in (30) also leaves \(V_4\) controlled, so each of the signed physical multiplication forms above is well defined. Apply the shifted version of (31) to differences of core approximants. The target form is closed and bounded below, so \(V\) maps the full source form domain continuously into that of \(\mathbb H\), with (31) unchanged. This argument needs no regularity of the additional boundary of \(\Omega\), and applies to an arbitrary open normal region satisfying (2).

At each fixed rank the oscillator comparison in (30), zero extension, and local Rellich compactness imply compact resolvent and finite heat trace for the source. The full singlet Hamiltonian has the same properties. The auxiliary operator has finite block multiplicities and \(e_j\to\infty\), so the target has compact resolvent; (27) supplies heat summability at the temperatures used below.

Choose \(\varepsilon=N^{-1/2}\). For fixed \(m,G,\eta,\theta,k,I\), (22) and (29)–(31) yield

\[
\begin{aligned}
h_N&=O(k/N),\qquad
\alpha_N=O_k(N^{-1/2}),\qquad b_\varepsilon=O(\sqrt N),\\
\lambda_N&=O_{m,G,\eta,\theta,k,I}(N^{-1/2}),\qquad
d_N=O_{G,\eta,\theta,k,I}(\sqrt N\log N),\qquad
c_N=O_{m,G,\eta,\theta,k,I}(N^{3/2}).
\end{aligned}
\tag{32}
\]

In particular \(0<\lambda_N\le1\) for all sufficiently large ranks. Put \(t=\beta/(1+\lambda_N)\). The form isometry and min–max principle give the indexed eigenvalue inequality
\(\lambda_l(\mathbb H)\le(1+\lambda_N)\lambda_l(H)+c_N\). Summation and (27) imply

\[
Z_{\rm adj}^\Omega(\beta)
\le e^{tc_N}\operatorname{Tr}e^{-t\mathbb H}
\le2e^{tc_N}Z_{\rm sing}(t),\qquad \beta\in I.
\tag{33}
\]

This uses indexed eigenvalues; it does not require operator monotonicity of the exponential. The source trace remains the adjoint multiplicity trace throughout.

The established [full-singlet energy bound](../work/interacting-rank-control.md#gibbs-moment) gives
\(\mathcal E_{m,I}=\sup_{N\ge2,\,v\in[\beta_-/2,\beta_+]}N^{-2}\langle H_{N,m}\rangle_{{\rm sing},v}<\infty\).
Integrating \(-\partial_v\log Z_{\rm sing}(v)=\langle H_{N,m}\rangle_{{\rm sing},v}\) from \(t\) to \(\beta\) proves

\[
\log\frac{Z_{\rm adj}^\Omega(\beta)}{Z_{\rm sing}(\beta)}
\le\log2+\frac{\beta}{1+\lambda_N}
\left[c_N+\lambda_N\mathcal E_{m,I}N^2\right]
\le C_{m,G,\eta,\theta,k,I}N^{3/2}.
\tag{34}
\]

This proves (4), uniformly in \(\beta\in I\) and the allowed block ranks.

## Scope

The theorem controls the original full-fermion adjoint multiplicity heat trace on a selected labeled regular block tube, without a radius cap. For fixed block count, the largest-anchor choice yields \(h_N=O(k/N)\); all singular derivatives and Hardy absorptions use only its star normal radii. Every external cross sector is retained by exact multiplication through that anchor. Compressed child frames reduce the radial cost enough to give \(O(N^{3/2})\), with no logarithmic factor in the leading heat exponent.

Smooth global labels, a smooth injective normal parametrization, and the uniform geometry in (1)–(2) are assumptions of this theorem. The proof does not construct an unlabeled frame, cover a region defined by the actual third inertia eigenvalue of \(X\), or control the complement of the selected tube. It supplies neither gluing across its Dirichlet boundary nor an unrestricted charged comparison. No bound uniform as \(m\downarrow0\) or proof of the prescribed final limits is asserted.
