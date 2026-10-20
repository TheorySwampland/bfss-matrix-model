# Fixed-rank recursive homogeneous generator

Date: 2026-10-20. Batch: 064. Status: an actual recursive unfiltered generator construction, its original-support homogeneous bound, weighted ground-image estimate, self-adjoint filtered realization, and mixed homogeneous generator estimate at every fixed rank. The signed ordinary-source comparison is a separate input to its first current; relative Dini regularity is not asserted here. The [ENTRY](../ENTRY.md) was read in full. These deductions await independent review.

The arbitrary-form input is [fixed-rank homogeneous extraction](fixed-rank-homogeneous-extraction.md). Its pre-Hardy annular estimates, including bounded-gradient coercive cutoff collars, are used without an energy restriction. Ground-shift Hardy is supplied by [all-rank zero Green](all-rank-zero-green.md), and every physical zero mode has the moments \(\rho^s\phi\in L^2\) for \(s<5/2\) from [fixed-rank inherited-threshold moment](fixed-rank-inherited-threshold-moment.md). The domain calculation extends the actual kernel argument in [SU(3) low-current domain](su3-low-current-domain.md), with the full recursive child operators retained.

## Recursive operator

Fix a finite rank ceiling. At rank \(n\), write

$$
H_n=Q_n^2,\qquad
\rho_n=\langle X\rangle,\qquad
\Pi_n=\Pi_0(H_n),\qquad
P_n=1-\Pi_n .
\tag{1}
$$

The construction works for each physical real supercharge; there are finitely many such choices. Use a fixed finite padded cover of the type in homogeneous extraction. For channel \(a\), let \(L_a=J_a^*\tau_a\) be its actual cut extraction and

$$
S_a^2=\sum_{G\in\mathcal P_a}H_{|G|}+T_{C_a},
\qquad
r_a=|C_a|,\qquad
a_{C_a}=\frac12(C_a\cdot p_{C_a}+p_{C_a}\cdot C_a).
\tag{2}
$$

All nontrivial children are complete physical Hilbert spaces. The scalar cutoff and fast section are the actual ones, with density, gauge reconstruction and Clifford conventions included. The exterior onset is fixed and positive.

Starting with the vanishing singleton operator, define recursively on the compatible smooth core

$$
\begin{aligned}
\mathcal A_{n,\mathrm{raw}}
&=\sum_a L_a^*a_aL_a,
&
a_a&=a_{C_a}+\sum_{G\in\mathcal P_a}\mathcal A_{|G|}^0,\\
\mathcal A_m^0
&=P_m\mathcal A_{m,\mathrm{raw}}P_m
=\mathcal A_{m,\mathrm{raw}}+D_m .
\end{aligned}
\tag{3}
$$

Here \(D_m\) is the finite-rank ground correction constructed below. Initially (3) is a symmetric densely defined operator; its closure is used when discussing its unfiltered domain. Self-adjointness of the unfiltered sum is not required for the later construction. The child operators in (3) have no internal energy filter.

The induction will prove simultaneously the weighted generator estimate, existence of \(\mathcal A_{m,\mathrm{raw}}\Pi_m\), and boundedness of \(D_m\). Thus (3) does not presume the desired ground-domain statement.

## Original-support estimate

Assume the lower-rank unfiltered generator estimates have been proved. For a child input \(h\) they give

$$
\|\mathcal A_{m,\mathrm{raw}}h\|
\le C_m\bigl(\|\rho_mQ_mh\|+\|h\|\bigr),
\qquad \|D_mh\|\le C_m\|h\|.
\tag{4}
$$

For \(f_a=L_av\), the original physical input support satisfies \(\rho_{|G|}\le Cr_a\) for every child. Apply (4) to this supported input before expanding its ground projection. The equality \(\mathcal A_m^0=\mathcal A_{m,\mathrm{raw}}+D_m\) then gives

$$
\|r_a^{-1}a_af_a\|
\le C\left(\|S_af_a\|+\|r_a^{-1}f_a\|\right).
\tag{5}
$$

The center dilation is controlled by the positive free center kinetic energy, and the anticommuting product charges give
\(\sum_G\|Q_Gf_a\|^2+\|q_{C_a}f_a\|^2=\|S_af_a\|^2\). No ordinary internal gradient is estimated by \(H_{|G|}+1\), and no support preservation by \(P_m\) is used.

The accepted homogeneous extraction estimate therefore proves

$$
\boxed{
\sum_a\|r_a^{-1}a_aL_av\|^2
\le C_n\|Q_nv\|^2,
\qquad v\in D(Q_n)\cap P_n\mathcal H_n .
}
\tag{6}
$$

The same bound holds for the finite padded extractions. This is the original-support estimate required for the bulk current pairings in the extraction theorem.

## Annular weighted construction

The stronger estimate needed for the ground images follows from the outer radius of each channel. Let \(\beta_R(r_a)\) be a smooth dyadic partition, with a fixed enlargement whenever a derivative is taken. Every complete child operator, including its nonlocal ground correction, commutes exactly with \(\beta_R\). Only the center dilation contributes:

$$
[a_a,\beta_R(r_a)]
=[a_{C_a},\beta_R(r_a)]
=-iC_a\cdot\nabla\beta_R(r_a),
\qquad
\|[a_a,\beta_R]\|\le C .
\tag{7}
$$

For \(f_{a,R}=\beta_RL_av\), the pre-Hardy extraction estimate is

$$
\|S_af_{a,R}\|+R^{-1}\|f_{a,R}\|
\le C\left(\|\eta_RQ_nv\|+R^{-1}\|\eta_Rv\|\right).
\tag{8}
$$

The enlarged physical annuli \(\eta_R\) have bounded overlap. In (8), the fixed fast-cutoff derivatives have already been controlled by the coercive-collar argument. They are not falsely replaced by \(O(R^{-1})\) multipliers. The estimate holds for arbitrary physical form vectors before any ground orthogonality is imposed.

Apply (4) on the original input cone of \(f_{a,R}\), then use (7)--(8). This gives

$$
\|\beta_Ra_aL_av\|
\le C\left(R\|\eta_RQ_nv\|+\|\eta_Rv\|\right).
\tag{9}
$$

A nonlocal child output can leave its internal input cone, but it still has the same outer coordinate \(C_a\). The left factor \(L_a^*=\tau_aJ_a\) restores the physical output cone. On that output support, \(\rho_n\asymp r_a\). Thus each term of (3) has physical output only in a fixed enlargement of the same outer annulus, and summing (9) proves

$$
\boxed{
\|\rho_n^s\mathcal A_{n,\mathrm{raw}}v\|
\le C_{n,s}
\left(
\|\rho_n^{s+1}Q_nv\|+\|\rho_n^sv\|
\right),
\qquad s\ge0 .
}
\tag{10}
$$

The estimate holds on the weighted charge domain displayed on the right. The finite number of channels only changes its constant. In particular, it closes the induction hypothesis (4).

For completeness, the same annular proof with weight \(R^{-1}\) gives the weighted extension

$$
\|\rho_n^{-1}\mathcal A_{n,\mathrm{raw}}v\|
\le C_n\left(\|Q_nv\|+\|\rho_n^{-1}v\|\right).
\tag{11}
$$

Equation (11) on all of \(D(Q_n)\) is a statement about the completed weighted output map. It does not place every form vector in the unweighted domain of \(\mathcal A_{n,\mathrm{raw}}\).

To justify (10), first use finite radial sums on the smooth physical core. Approximate a vector in its weighted charge domain by compact radial cutoffs, then by the physical compact smooth core. The scalar charge product rule bounds the cutoff error by its displayed weighted mass. Symmetry makes the raw operator closable, while closedness of multiplication by \(\rho_n^s\) identifies the weighted limit. For \(s=0\), this proves that its closure contains
\(\{v\in D(Q_n):\rho_nQ_nv\in\mathcal H_n\}\). No self-adjoint realization of an overlapping unfiltered sum is invoked.

## Ground image and two-sided tail

If \(\phi\in\ker H_n\), then \(Q_n\phi=0\). Its established spatial moments and (10) imply

$$
\boxed{
\|\rho_n^s\mathcal A_{n,\mathrm{raw}}\phi\|
\le C_{n,s}\|\rho_n^s\phi\|<\infty,
\qquad 0\le s<5/2 .
}
\tag{12}
$$

The domain passage can be seen directly. For \(\chi_L=\chi(\rho_n/L)\), with \(\chi=1\) near the origin,

$$
\|\rho_n^{s+1}Q_n((1-\chi_L)\phi)\|
\le C_s\|\mathbf1_{\rho_n\asymp L}\rho_n^s\phi\|
\longrightarrow0 .
\tag{13}
$$

The other term in (10) is the weighted tail of \(\phi\). Thus the compact approximants converge in the raw generator graph and in its weighted output graph.

Since the ground space is finite dimensional, \(\mathcal A_{n,\mathrm{raw}}\Pi_n\) is bounded finite rank. Define

$$
D_n
=-\Pi_n\mathcal A_{n,\mathrm{raw}}
-\mathcal A_{n,\mathrm{raw}}\Pi_n
+\Pi_n\mathcal A_{n,\mathrm{raw}}\Pi_n .
\tag{14}
$$

The first term is interpreted as the bounded adjoint of the second. This is a bounded self-adjoint finite-rank operator, and \(\mathcal A_n^0=\mathcal A_{n,\mathrm{raw}}+D_n\) annihilates the ground space on both sides. Its finite-rank factors are ground vectors and their raw generator images. Consequently

$$
\boxed{
\begin{aligned}
\|\rho_n^sD_n\|+\|D_n\rho_n^s\|&<\infty,\\
\|\mathbf1_{\rho_n>R}D_n\|
+\|D_n\mathbf1_{\rho_n>R}\|
&\le C_{n,s}R^{-s},
\qquad 0\le s<5/2 .
\end{aligned}
}
\tag{15}
$$

Any \(1<s<5/2\) is therefore available for a signed neck comparison. The induction first uses (12) at \(s=0\) to obtain boundedness of \(D_n\), and only then records all its stronger tails. There is no circular dependence on a weighted ground correction at the next rank.

This proof uses exact commutation with each channel's outer radius. It does not require one global adapted weight to commute with all overlapping child ground projections. It also provides a stronger ground-image conclusion for these raw projected generators than the previously established weighted bound for the geometric true-flow generator.

## Finite geometric expansion

To realize the parent-filtered operator, separate the bounded child ground corrections in (3) and recursively expand the remaining raw child terms. At fixed rank this gives a finite identity

$$
\mathcal A_{n,\mathrm{raw}}
=\mathcal A_{n,\mathrm{geom}}+\mathcal B_n,
\qquad
\mathcal A_{n,\mathrm{geom}}
=\sum_j T_jd_jT_j^*,
\qquad
\mathcal B_n=\mathcal B_n^*\in\mathcal B(\mathcal H_n).
\tag{16}
$$

Each \(T_j\) is a product of actual nested cut fast embeddings. The retained variables may include unresolved complete physical children. The operator \(d_j\) is dilation in one center-coordinate factor, with all other retained variables spectators. Each term in \(\mathcal B_n\) is a bounded child ground correction lifted through finitely many bounded embeddings. It need not be compact on the parent space.

The estimate before the final embedding in the proof of (9), iterated through the finite chain, gives for each component

$$
\|d_jT_j^*v\|
\le C_j\left(\|\rho_nQ_nv\|+\|v\|\right).
\tag{17}
$$

It follows by applying the lower-rank component estimate to the actually supported child input and then the parent extraction estimate. It does not cancel a nonisometric cutoff embedding. This distinction is necessary because \(T_j\) contains the actual spatial cutoffs.

Use mass-normalized Jacobi coordinates. In each exact slice the ambient matrix norm is the orthogonal sum of the retained center, child and fast norms. Gauge reconstruction preserves this norm, and the density only changes the Hilbert-space measure. Repeating the identity through a nested chain gives

$$
\rho_n^2=m_j^2+\sum_{\ell\in j}|Y_\ell|^2
\quad\text{on the kernel of }T_j,
\qquad
E_j:=\rho_n^2T_j-T_jm_j^2 .
\tag{18}
$$

Here \(m_j^2\) is one plus the squared norm of all retained coordinates. The real Gaussian section estimates in [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md) give a bounded fourth fast moment at every level; each inner onset is fixed away from zero. Integrating the outer normalized fiber first and then continuing down the finite chain proves

$$
\|E_j\|\le C_j,\qquad
\|m_jT_j^*v\|\le C_j\|\rho_nv\|.
\tag{19}
$$

No moment of an unknown complementary vector enters this calculation.

For a smooth compact \(v\), insert
\(T_j^*\rho_n^2v=m_j^2T_j^*v+E_j^*v\) in the radius commutator. The scalar term is controlled by
\(|i[d_j,m_j^2]|\le C_jm_j^2\), and the other two terms pair \(d_jT_j^*v\) with \(E_j^*v\). Equations (17)--(19) yield

$$
\left|
\langle\mathcal A_{n,\mathrm{geom}}v,\rho_n^2v\rangle
-\langle\rho_n^2v,\mathcal A_{n,\mathrm{geom}}v\rangle
\right|
\le C\|\rho_nv\|^2
+C\|v\|\left(\|\rho_nQ_nv\|+\|v\|\right).
\tag{20}
$$

In particular no derivative of \(E_j^*v\) is required.

## Filtered self-adjoint realization

Fix a real \(F\in C_c^\infty(\mathbb R)\) with \(F(0)=1\). The physical charge has bounded scalar-cutoff symbol. Its Fourier functional calculus therefore gives bounded first and second commutators of \(F(H_n)\) and \(Q_nF(H_n)\) with \(\rho_n\). In particular,

$$
\begin{aligned}
\|\rho_nF(H_n)v\|
+\|\rho_nQ_nF(H_n)v\|
&\le C_F\|\rho_nv\|,\\
\|[F(H_n),\rho_n^2]v\|
&\le C_F\|\rho_nv\|.
\end{aligned}
\tag{21}
$$

The same argument supplies every fixed finite polynomial weight needed in a core approximation. It uses the physical first-order charge, not weighted Schrödinger propagation.

Apply (20) to \(F(H_n)v\), commute the two outer filters through \(\rho_n^2\), and use (10) and (21). For
\(\mathcal A_{\mathrm{geom},F}=F(H_n)\mathcal A_{n,\mathrm{geom}}F(H_n)\), this gives

$$
\|\mathcal A_{\mathrm{geom},F}v\|
\le C_F\|\rho_nv\|,
\qquad
\left|
\langle\mathcal A_{\mathrm{geom},F}v,\rho_n^2v\rangle
-\langle\rho_n^2v,\mathcal A_{\mathrm{geom},F}v\rangle
\right|
\le C_F\|\rho_nv\|^2 .
\tag{22}
$$

The physical compact smooth core is a core for multiplication by \(\rho_n^2\). Equation (22) is the comparison-operator commutator criterion already used in the SU(3) domain construction. It proves essential self-adjointness of \(\mathcal A_{\mathrm{geom},F}\) on that core. Its closure contains \(D(\rho_n)\), and both the physical compact smooth core and \(D(\rho_n)\) are operator cores.

The bounded self-adjoint term \(F(H_n)\mathcal B_nF(H_n)\) preserves these statements. Denote the resulting self-adjoint operator by \(\mathcal A_{\mathrm{raw},F}\). Since every ground vector is in \(D(\rho_n)\), \(\mathcal A_{\mathrm{raw},F}\Pi_n\) is bounded finite rank. Hence

$$
\boxed{
A_n
=P_n\mathcal A_{\mathrm{raw},F}P_n
=\overline{F(H_n)P_n\mathcal A_{n,\mathrm{raw}}P_nF(H_n)}
}
\tag{23}
$$

is self-adjoint on \(D(\mathcal A_{\mathrm{raw},F})\), with the same two cores, and \(A_n\Pi_n=\Pi_nA_n=0\). The compression in (23) is interpreted as the corresponding bounded finite-rank perturbation on that domain.

The construction also proves

$$
\boxed{
\langle A_n\rangle^\sigma\rho_n^{-\sigma}\in\mathcal B(\mathcal H_n),
\qquad 0\le\sigma\le1 .
}
\tag{24}
$$

The endpoint follows from the bound by \(\|\rho_nv\|\), and intermediate exponents follow by interpolation.

## Mixed homogeneous bound

Ground-shift Hardy and (11) first give
\(\|\rho_n^{-1}\mathcal A_{n,\mathrm{raw}}v\|\le C\|Q_nv\|\) on \(P_nD(Q_n)\), in the weighted sense. Ground removal on the left requires more than boundedness of \(D_n\), because the unweighted inverse charge is not bounded. Equation (12) at \(s=1\) supplies the needed estimate:

$$
\left|
\langle\mathcal A_{n,\mathrm{raw}}\phi,v\rangle
\right|
\le
\|\rho_n\mathcal A_{n,\mathrm{raw}}\phi\|\,
\|\rho_n^{-1}v\|
\le C_\phi\|Q_nv\|,
\qquad v\in P_nD(Q_n).
\tag{25}
$$

Finite dimensionality controls the full left ground subtraction. Spatial charge functional calculus gives
\(\rho_n^{-1}F(H_n)\rho_n\in\mathcal B\), while \(F(H_n)\) commutes with \(Q_n\) and \(P_n\). Applying these facts first on the weighted core of (23) proves

$$
\boxed{
\rho_n^{-1}A_nQ_n^{-1}P_n\in\mathcal B,
\qquad
P_nQ_n^{-1}A_n\rho_n^{-1}\in\mathcal B .
}
\tag{26}
$$

The notation denotes bounded homogeneous extensions from the dense charge range, and the second map is the adjoint of the first. It does not assert an unweighted bounded inverse or a gap above zero.

## First-current interface

The construction above already makes the bulk pairings in the exact physical charge-current identity legitimate in the homogeneous norm. Combining (6) with the bulk extraction tail gives, outside \(r_a>R\),

$$
\left|
\sum_a\langle F_a^{\mathrm b}u,a_aL_av\rangle
\right|
\le C_nR^{-1/2}\|Q_nu\|\,\|Q_nv\|.
\tag{27}
$$

The omitted charge mass is controlled by the extraction theorem as well. The ordinary source \(N_a=J_a^*[Q_n,\tau_a]\) remains signed. Equation (6) does not make \(r_aN_a\) homogeneous, and no such estimate is used here.

For reference, suppose an actual signed ordinary-source and refinement calculation establishes

$$
\mathfrak c_{Q_n}(\mathcal A_{n,\mathrm{raw}})[u,v]
=\langle u,Q_nv\rangle+\mathfrak r_n[u,v],
\qquad
|\mathfrak r_n[u,v]|
\le C_n\|Q_nu\|\,\|Q_nv\|,
\quad u,v\perp\ker H_n .
\tag{28}
$$

Then the self-adjoint realization just proved turns this weak identity into actual bounded charge and Hamiltonian commutators for \(A_n\). Indeed the remainder has a bounded homogeneous representation
\(\mathfrak r_n[u,v]=\langle Q_nu,R_nQ_nv\rangle\), with \(R_n=R_n^*\) bounded, and

$$
\begin{aligned}
i[Q_n,A_n]
&=F(H_n)\bigl(Q_n+Q_nR_nQ_n\bigr)F(H_n),\\
i[H_n,A_n]
&=F(H_n)\bigl(2H_n+H_nR_nQ_n+Q_nR_nH_n\bigr)F(H_n).
\end{aligned}
\tag{29}
$$

Both operators are bounded because the fixed filter is on both sides. Charge resolvents preserve \(D(\rho_n)\) by their bounded scalar-radius commutator; the weak resolvent identity on this operator core therefore proves \(Q_n,H_n\in C^1(A_n)\). If \(F=1\) on \([0,\delta]\), (29) implies
\[
\mathbf1_{(0,\delta]}(H_n)i[H_n,A_n]\mathbf1_{(0,\delta]}(H_n)
\ge (2-2\|R_n\|\sqrt\delta)\,H_n\mathbf1_{(0,\delta]}(H_n).
\]
This implication is conditional on (28); the generator estimate alone does not prove its signed cancellation.

A common-refinement identity for the assembled raw child is likewise not inferred from a single channel formula. A child normalized cover can refine a terminal child of the parent comparison. Its chains must be grouped back into that complete terminal-child generator. Neither the finite expansion (16) nor (26) by itself proves a full homogeneous intertwiner
\(Q_n^{-1}(A_nT-Ta)S\), and neither makes a persistent child current compact when its outer child center escapes.

The actual result of this note is the recursive generator, the complete original-support estimate (6), the ground tails (15), and the self-adjoint and mixed homogeneous bounds (23)--(26). A physical first-current theorem requires the signed source comparison (28); relative Dini regularity of persistent complete-child terms remains an additional operator task.
