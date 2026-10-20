# SU(5) hybrid weighted source

Date: 2026-10-20. Batch: 059. Status: the actual rank-five two-column source and refinement-current transfer, with complete child operators retained through arbitrarily deep internal hierarchies. The weighted source is the covariant common-row source, together with the explicitly controlled physical projection changes; it is not a bound on every isolated ordinary cutoff column. This deduction uses the checked local constructions cited below and awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. Positivity of a common rank-five principal field is a separate input.

## Result

Fix \(M<\infty\), and let \(H_5\psi=E\psi\), \(0<E\le M\). The six proper channel types and their complete product operators are

$$
\begin{array}{c|c|c}
a&K_a&\dim C_a\\ \hline
41&H_4+T_9&9\\
32&H_3\widehat\otimes1+1\widehat\otimes H_2+T_9&9\\
311&H_3+T_{18}&18\\
221&H_2\widehat\otimes1+1\widehat\otimes H_2+T_{18}&18\\
2111&H_2+T_{27}&27\\
11111&T_{36}&36 .
\end{array}
\tag{1}
$$

The center Clifford factors and actual equal-block exchange restrictions are understood. Every \(H_j\) is the complete physical operator. No child energy or point projection is inserted.

The construction below gives actual hybrid rows, common refined rows, and a summable annular control sequence

$$
\sum_R n_R^2\le C_M\|\psi\|^2.
\tag{2}
$$

Their two-column bulk defects, covariant lateral sources, and physical projection-switch defects satisfy the complete outer source budget

$$
\boxed{
\begin{aligned}
\mathfrak S_5^2
:={}&\sum_{a,R}R^5
\bigl(\|B_{a,R}\|^2+\|B'_{a,R}\|^2\bigr)\\
&+\sum_{\ell,R}R^5
\bigl(\|F_{\Gamma_\ell,R}\|^2+\|G_{\Gamma_\ell,R}\|^2\bigr)\\
&+\sum_{\iota,R}R^5
\bigl(\|\kappa_{\iota,R}\|^2+\|\kappa'_{\iota,R}\|^2\bigr)\\
&+\mathfrak Q_5^2
\le C_M\|\psi\|^2,
\end{aligned}}
\tag{3}
$$

where the additional quadratic transfer norm is

$$
\mathfrak Q_5^2
=\sum_{\ell,R}R^3\|e_{\ell,R}\|_{\mathcal V_\ell}^2
+\sum_{\iota,R}
\left(
R^3\|p_{\mathrm{macro},\iota}g_{\iota,R}\|^2
+R\|g_{\iota,R}\|^2
\right).
\tag{4}
$$

The same terms for the charge partner are included in (4); equivalently they can be bounded by \(M\) times the displayed terms after the charge decomposition below. Here \(\ell\) labels the finite common-refinement patches, \(\iota\) labels changes of physical retained projection, \(e\) is the finite-row mismatch, and \(g\) is the physical inner complementary coefficient. The norms and exact source definitions are supplied below. Annuli in (3) localize already formed sources; they do not introduce new unpaired annular cutoff sources.

The estimate is uniform as \(E\downarrow0\), as any unresolved child scale becomes arbitrarily small relative to an outer scale, and over every child angular and spectral type. Its constants may depend on \(M\), the fixed rank, and the chosen finite geometric margins. There is no claim uniform in increasing \(M\).

For a common bounded-regularized principal field with the matching and positive-energy properties specified in the final section, (3) is sufficient to absorb all bulk and ordinary conic current terms. In particular, no additional \(H_4\) point-state moment or threshold limiting absorption estimate is required by this source transfer.

## Input and charge convention

The [fixed-rank bulk source](fixed-rank-bulk-threshold-source.md) gives, for an actual extraction on any padded chart in (1),

$$
S_af_a=h_a+B_a+N_a,\qquad
S_ah_a=Ef_a+B'_a+N'_a,
\qquad
\sum_{a,R}R^5
\bigl(\|B_{a,R}\|^2+\|B'_{a,R}\|^2\bigr)
\le C_M\|\psi\|^2 .
\tag{5}
$$

The \(N_a,N'_a\) contain the ordinary slow cutoff columns. Their separate \(R^{5/2}\) norms are not asserted. Fast-boundary and potential-gate terms are paid on their actual physical support by [transverse eigenfunction localization](transverse-eigenfunction-localization.md), before any extraction. The [fixed-rank eigenvector complement](fixed-rank-eigenvector-complement.md) and the associated retained graph estimate supply the sequence (2).

For a fixed physical charge \(Q\), decompose the energy-\(E\) eigenspace into its \(q=\pm\sqrt E\) eigenspaces. The maps

$$
\Pi_\pm(E)=\frac12\left(1\pm E^{-1/2}Q\right)
\quad\text{on }\ker(H_5-E)
\tag{6}
$$

are orthogonal contractions. Their displayed inverse square root does not produce an estimate with an inverse-energy constant. Work on each component separately and then sum. Every coefficient constructed linearly from that component has the charge partner \(h=qf\); its source partner is consequently \(G=qF\). The finite normalized-charge orbit used in the actual bulk and complement estimates has norm bounded by a rank-dependent constant times \(\|\psi\|\), and every unnormalized partner costs at most \(\sqrt M\).

This choice is useful because the corrected lift below depends on \(q\). One does not apply one \(q\)-dependent lift to incompatible charge eigenspaces or assume it commutes with all sixteen normalized charges.

The collection in (3) includes the rows for both signs, whose unweighted input norms sum to \(\|\psi\|^2\). Any final physical weighted bound returns to an arbitrary \(\psi=\psi_++\psi_-\) by \(\|W\psi\|^2\le2\|W\psi_+\|^2+2\|W\psi_-\|^2\), first for bounded \(W\) and then by monotone passage. This costs at most a factor two. Apply the same argument to each member of the finite normalized-charge orbit if that entire orbit is used in the current theorem. No simultaneous eigenbasis of the anticommuting physical charges is asserted.

## Finite rank-five incidence

The [fixed-rank cover](fixed-rank-cluster-cover.md) supplies strict diameter-gap margins. On a noncoercive overlap the active partitions form a refinement chain. The rank-five chains are generated by

$$
\begin{array}{lll}
41\prec311\prec2111\prec11111,
&\qquad&
41\prec221\prec2111\prec11111,\\
32\prec311\prec2111\prec11111,
&&
32\prec221\prec2111\prec11111 .
\end{array}
\tag{7}
$$

Every physical block labeling and every skipped level is included. For example, \(32\prec311\) resolves the SU(2) factor and retains the complete SU(3) spectator, whereas \(32\prec221\) resolves the SU(3) factor into \(2+1\) and retains the complete SU(2) spectator. A direct \(41\prec2111\) comparison uses the actual \(2+1+1\) extraction inside SU(4).

Choose the finest reference partition on each incidence patch before extracting. If a coarse block is resolved into at least two blocks of that reference, its new center radius \(L\) satisfies

$$
cR\le L\le CR.
\tag{8}
$$

The lower bound is the weighted variance identity applied to the fixed fine-center gap; the upper bound is immediate from the ambient annulus. If several children are resolved on one skipped incidence, all their new gaps have the same comparability. Thus no lateral interface extracts an inner vacuum at \(L\ll R\).

Regions with such a deep unresolved hierarchy remain inside the exact coarser operator in (1). This includes an arbitrarily deep SU(3) or \(2+2\) hierarchy inside the SU(4) factor of \(41\). A boundary at which a retained child must be resolved is assigned to the next finer reference, with padding chosen before localization. Incompatible closed incidence pieces are away from the normalized commuting set and are physically coercive.

The parent quartic comparison in the fixed-rank cover is used when assigning coercive pieces. A position support statement is never transferred through an internal spectral projection, and no such projection is used here.

## Corrected local lift with complete spectator

Consider a direct refinement of one or several children. Write its exact coarse and fine product charges as

$$
\begin{aligned}
S_o^2&=H_{\mathrm{act},o}+H_{\mathrm{sp}}+T_y,\\
S_f^2&=H_{\mathrm{act},f}+H_{\mathrm{sp}}+T_x+T_y,
\end{aligned}
\qquad H_{\mathrm{sp}}\ge0 .
\tag{9}
$$

The newly resolved active centers \(x\) have scale \(L\), and \(y\) contains every unchanged macro center. The spectator operator is the complete sum of all unchanged child factors. Let \(T\) be the direct normalized active vacuum embedding, or the product of the active embeddings if several distinct children are resolved at comparable scale. It is even, is the identity on the spectator factors and \(y\), and includes the true normal density and Clifford identification.

For inputs supported on a smaller active annulus and cone, with \(|y|\le CL\), the proof of [local coarse charge lift](su4-local-coarse-charge-lift.md) gives

$$
\boxed{
\begin{aligned}
\|Z_{q,L}v\|_{\mathcal V_o}
&\le C_ML^{-1}\|v\|_{\mathcal V_f},\\
\|Z_{q,L}v\|
&\le C_ML^{-3/2}\|v\|_{\mathcal V_f},\\
\|(S_o-q)(T+Z_{q,L})v-T(S_f-q)v\|
&\le C_ML^{-5/2}\|v\|_{\mathcal V_f},\\
T^*Z_{q,L}&=0 .
\end{aligned}}
\tag{10}
$$

Its output has compact padded support in the active chart and \(|y|\le C'L\). There is no assertion of compact support in the unchanged spectator child coordinates. The inverse used to construct \(Z_{q,L}\) may be nonlocal in those variables. Nor is \(Z_{q,L}\) asserted to factor as a correction tensor the spectator identity.

Here is the precise extension of the local proof. Put \(P=TT^*\), \(Q_f=1-P\), \(B=Q_fS_oT\), \(U=T^*S_oQ_f\), and let \(C=Q_fS_oQ_f\) initially act on the complementary compact active/macro core with the full spectator form domain. The [fixed-rank charge bounds](fixed-rank-retained-supercharge.md) imply

$$
\begin{aligned}
\|T^*S_oT-S_f\|_{\mathcal V_f\to L^2}&\le CL^{-5/2},\\
\|Bv\|&\le CL^{-1}\|v\|_{\mathcal V_f},\\
\|Uw\|&\le C\left(L^{-3/2}\|w\|_{\mathcal V_o}
+L^{-1}\|w\|\right),\\
\|S_ow\|^2&\ge cL\|w\|^2.
\end{aligned}
\tag{11}
$$

The graded spectator charge cancels exactly from \(B\) and \(U\). Its nonnegative square strengthens the last line. For clarity, the product gap follows from the actual forms, not only the frozen fiber gaps. For each independently resolved active factor, the retained form comparison, mixed \(O(L^{-1})\) bound, and actual complementary gap give, by Young's inequality,

$$
q_i[w]\ge cL\|(1-P_i)w\|^2-CL^{-1/2}\|w\|^2.
$$

All active \(L_i\) are comparable to \(L\). Sum this inequality and use \(\sum_i(1-P_i)\ge1-\prod_iP_i\); on the product complement, the scalar loss is absorbed for large \(L\). Product projection form bounds and the finite sum of active charge defects give the other lines of (11). Arbitrarily separated active scales are not assigned their maximum scale: their deeper factors remain exact children. The proof therefore does not require a gap or bounded energy for \(H_{\mathrm{sp}}\).

Orthogonality of the two output rows gives \(\|Cw\|^2=\|S_ow\|^2-\|Uw\|^2\). Its minimal closure satisfies, for \(|q|\le\sqrt M\) and sufficiently large \(L\),

$$
\|(C-q)w\|\ge c_M\|w\|_{\mathcal V_o},
\qquad
\|(C-q)w\|\ge c_M\sqrt L\,\|w\|.
\tag{12}
$$

Thus the inverse on its closed range has form norm \(O(1)\) and Hilbert norm \(O(L^{-1/2})\). No self-adjointness or surjectivity of this minimal compressed charge is presumed.

The local interior graph lemma used to control its cokernel also admits the complete spectator. To verify this without imposing a spectator position cutoff, use \(\mathbf1_{[0,J]}(H_{\mathrm{sp}})\). These spectral truncations commute with \(S_o,T,P,Q_f\) and every active/macro collar multiplier. On each truncated subspace the spectator charge is bounded, so the existing active/macro Friedrichs argument applies to a cokernel vector \(u\) and gives

$$
(C-q)(\xi u)=Q_f[S_o,\xi]u,
\qquad \xi u\in\mathcal V_o^0,
\tag{13}
$$

first with the spectral truncation. Estimate (12) makes the truncated vectors Cauchy in the full graph as \(J\to\infty\), proving (13) for the unrestricted spectator. These truncations are removed in the proof and are absent from the resulting maps.

Nested interior collars then give an arbitrarily high inverse-power bound on the cokernel projection of the compact active source \(Bv\). The same collar argument trims the fast boundary. The remaining slow active/macro cutoff costs \(L^{-1}\) times the inverse's \(L^{-1/2}\) Hilbert bound. Since \(Bv=O(L^{-1})\|v\|_{\mathcal V_f}\), the complementary residual is \(O(L^{-5/2})\). The retained residual is \((T^*S_oT-S_f)v+UZ_{q,L}v\) and has the same rate by (11). This proves (10) with the stated complete spectator.

## Hybrid resummation and the outer weight

Apply (10) only on the extension region \(L\ge c\langle y\rangle\). Choose a squared partition in the active inner scale alone, \(\sum_j\beta_j(x)^2=1\), and define

$$
\mathcal L_qv=\sum_j\beta_j(T+Z_{q,L_j})(\beta_jv),
\qquad
\mathcal E_q=(S_o-q)\mathcal L_q-T(S_f-q).
\tag{14}
$$

The two principal partition terms vanish separately by \(\sum_j\beta_j\,d\beta_j=0\). The only additional term is \([S_o,\beta_j]Z_{q,L_j}\beta_jv\), of size \(L_j^{-5/2}\|\beta_jv\|_{\mathcal V_f}\). Every output has \(\langle y\rangle\le C'L_j\), and the active annular supports have finite overlap. Hence

$$
\boxed{
\|\langle y\rangle^{5/2}\mathcal E_qv\|^2
\le C_M\sum_j\|\beta_jv\|_{\mathcal V_f}^2
\le C_M\|v\|_{\mathcal V_f}^2,
\qquad T^*\mathcal L_q=1 .
}
\tag{15}
$$

There is no additional partition in \(y\). The possible spreading of the correction in \(y\) is paid by its padded bound \(C'L_j\), and spreading in spectator child variables does not alter the center weight. The complete spectator operator remains present in both form norms.

For a shared radial interface, take \(\kappa=\eta t(L/\langle y\rangle)\), with \(t=0\) in a deep coarse cone and \(t=1\) in its completed extension. Let \(f_o,f_f\) be padded actual coarse and direct-fine coefficients. The hybrid row is

$$
u_o=(1-\kappa_o)f_o+\mathcal L_q(\kappa_ff_f).
\tag{16}
$$

The coarse and fine multipliers agree throughout the complete compact fast support of \(T\). Their radial transition has \(L\asymp\langle y\rangle\), and their lateral derivatives are retained. Padded support in (10) implies that \(u_o=f_o\) in a sufficiently deep cone. In the \(41\) row, its charge there is exactly the complete \(H_4+T_9\) charge, independently of every hierarchy inside \(H_4\).

The exact hybrid equation is

$$
\begin{aligned}
(S_o-q)u_o
={}&(1-\kappa_o)(b_o+n_o)+T\kappa_f(b_f+n_f)\\
&-[S_o,\kappa_o]f_o+T[S_f,\kappa_f]f_f
+\mathcal E_q(\kappa_ff_f).
\end{aligned}
\tag{17}
$$

The support placement is the one in [hybrid threshold row](su4-hybrid-threshold-row.md): the original coarse radial cutoff changes where the extension is already selected, and the fine inner radial cutoff changes where that extension is zero. Fixed inner remainders are bounded. The surviving ordinary terms are the explicitly retained lateral columns.

On the comparable collar the actual comparison proved below gives

$$
\|f_o-Tf_f\|\le C_MR^{-3/2}n_R,
\qquad
\|([S_o,t_o]T-T[S_f,t_f])v\|
\le CR^{-5/2}\|v\|.
\tag{18}
$$

The second bound uses the \(O(|z|/R)\) principal-symbol difference, \(dt=O(R^{-1})\), and the \(R^{-1/2}\) fast Gaussian moment. Thus the radial matching part of (17) is \(O(R^{-5/2})n_R\). Its bulk part has the same outer weighted norm by (5) and (15). This proves

$$
\|\langle y\rangle^{5/2}
\bigl[(S_o-q)u_o-N_{\mathrm{lat}}\bigr]\|
\le C_M\|\psi\|.
\tag{19}
$$

The formula for \(N_{\mathrm{lat}}\) is the complete ordinary remainder in (17), including both terms with \(d\eta\). It is subsequently assembled by the finite-row connection below, rather than discarded or separately assigned the norm in (19).

The construction uses direct embeddings into each participating coarse child on a common incidence patch. It never assumes that independently cut successive embeddings, or successive corrected lifts, compose exactly. At greater internal depth, an unresolved child stays inside the exact operator until its own new centers satisfy (8). Consequently no term \(L^{-5/2}\) from a deep inner interaction is multiplied by an uncontrolled outer \(R^{5/2}\).

## Actual extraction with noncommuting terminal child

The extension of the [actual neck comparison](su4-refinement-neck-current.md) to (7) uses the same finite-dimensional calculation, with one new terminal possibility: \(H_3\), or two simultaneously noncommuting \(H_2\) factors.

At the common fine block-diagonal base, each \(\operatorname{ad}(b_i)\) preserves the orthogonal color decomposition into already external colors and newly resolved inner colors. The orbit Gram matrix, true normal projection, bosonic frequency, and fermion complex structure split on that decomposition. Thus their uncut vacuum lines factor exactly, with no commutativity assumption on terminal children.

The actual positive-overlap sections can differ by a phase. Its ratio is one whenever all terminal children commute. The root determinant sections then have real positive overlaps in the fixed small reference cones. The phase ratio is a smooth scalar with uniform normalized derivatives on the padded cone. The [direct-sum commuting-curvature estimate](commuting-curvature-induction.md) therefore gives

$$
|\sigma-1|\le CR^{-2}\kappa_{\mathrm{term}},
\qquad
\kappa_{\mathrm{term}}^2
=\sum_j\sum_{i<k}\|[B_{j,i},B_{j,k}]\|^2.
\tag{20}
$$

This applies to the whole terminal direct sum at once. It does not freeze one noncommuting child and apply a vanishing claim to another.

The displaced-base and coordinate comparison remains

$$
b'=b+O(|Z|^2/R),\qquad
Z'=Z+O(|Z|^2/R),\qquad
U_F=1+O(|Z|/R),\qquad
\||Z|^m\chi\|\le C_mR^{-m/2}.
\tag{21}
$$

All newly resolved fast frequencies are comparable to \(R\) by (8). Fixed fast-cutoff differences are smaller than every prescribed inverse power. On the actual physical annulus, the parent quartic comparison and Yukawa bound imply

$$
\|\kappa_{\mathrm{term}}w\|^2+\|\nabla w\|^2
\le Cq_5[w]+CR\|w\|^2.
\tag{22}
$$

Apply the fundamental theorem of calculus to the coordinate displacement in (21), and use (20)–(22). The direct and nested extractions \(L_*,L_a\), applied to the same padded physical input, obey

$$
\|(L_a-L_*)w\|
\le CR^{-3/2}\|w\|+CR^{-2}q_5[w]^{1/2}.
\tag{23}
$$

For a shared ordinary cutoff symbol, its value and derivative have one additional inverse power. The corresponding extracted-source difference is \(O(R^{-5/2})n_R\). This calculation is made on the physical input; it does not assume that a Clifford multiplier preserves a separately cancelling charge graph.

The inner complementary reconstruction uses the two actual coarse charge equations, the \(cR\) inner gap, and the mixed form bound \(O(R^{-1})\). The unchanged child factors are nonnegative spectators. Hence

$$
f_o=Tf_n+g,\qquad
\|g_R\|_{\mathcal V_o}\le C_MR^{-1}n_R,\qquad
\|g_R\|\le C_MR^{-3/2}n_R.
\tag{24}
$$

The retained adjoint estimate in (11) makes its feedback \(O(R^{-5/2})n_R\). On an incidence support the padded unpartitioned retained representatives therefore satisfy

$$
(S_{\mathcal F}-q)f_a=b_a,\qquad
\|b_{a,R}\|\le C_MR^{-5/2}n_R,\qquad
\|f_{a,R}-f_{*,R}\|\le C_MR^{-3/2}n_R.
\tag{25}
$$

The auxiliary extraction cutoff is one on this support. Ordinary derivatives to be assembled have not yet been imposed. Subtracting the two actual charge equations in (25), and using \(S_{\mathcal F}^2=K_{\mathcal F}\), upgrades (23) to

$$
\boxed{
\|f_{a,R}-f_{b,R}\|_{\mathcal V_{\mathcal F}}
\le C_MR^{-3/2}n_R,
\qquad \mathcal V_{\mathcal F}=D(K_{\mathcal F}^{1/2}).
}
\tag{26}
$$

This is an actual-state graph estimate. It is not obtained by differentiating a small coordinate pullback on arbitrary graph-domain inputs.

For a corrected hybrid extension, \(T^*\mathcal L_q=1\) in (15) gives
\(T^*u_o=(1-\kappa)f_n+\kappa f_*\).
Consequently (26) persists through its transition and the completed extension has exactly the common retained row. The corrected lift is not declared unitary.

The improvement (26) belongs to these retained common-space coefficients. The full coarse correction \(Z_{q,R}f\), and the physical complementary coefficient \(g\), still have only the \(O(R^{-1})\) full graph bound in (10) and (24). Their stronger macro derivative estimate is proved separately below. Confusing either complementary graph with (26) would give an unproved \(O(R^{-3/2})\) full graph assertion and an incorrect summability argument.

## Covariant two-column source

On a fixed finest patch choose all remaining real squared partition weights after the padded representatives, with
\(\sum_a\theta_a^2=1\) and \(|d^j\theta_a|\le C_jR^{-j}\). They depend on the fine center variables. A terminal-child cone boundary is assigned to a finer patch before this choice. Fast extensions are constant throughout the vacuum supports, and their remaining derivatives are coercive.

Let \(Iu=\theta u\), \(P_\theta=II^*\), and define the finite-row connection

$$
\Gamma_j=[P_\theta,\partial_jP_\theta],\qquad
S_\Gamma=S_{\mathrm{child}}
-i\sum_jc_j(\partial_j+\Gamma_j).
\tag{27}
$$

The complete terminal child commutes with this connection. Put \(U_a=\theta_af_a\), \(V_a=qU_a\), \(\bar f=\sum_a\theta_a^2f_a\), and \(e=(1-P_\theta)U\). The exact source is

$$
\begin{aligned}
F_{\Gamma,a}
:={}&(S_\Gamma U-V)_a\\
={}&\theta_ab_a
-i\sum_jc_j\left[
(\partial_j\theta_a)(f_a-\bar f)
+\theta_a\sum_b\theta_b(\partial_j\theta_b)(f_b-\bar f)
\right],\\
G_\Gamma
:={}&S_\Gamma V-EU=qF_\Gamma .
\end{aligned}
\tag{28}
$$

Every ordinary lateral derivative now multiplies an actual row difference. Equations (25)–(26) yield

$$
\boxed{
\|F_{\Gamma,R}\|+\|G_{\Gamma,R}\|
\le C_MR^{-5/2}n_R,\qquad
\|e_R\|_{\mathcal V_{S_\Gamma^2}}
\le C_MR^{-3/2}n_R .
}
\tag{29}
$$

This includes both sides of the ordinary lateral source in (19). When incidence patches overlap, take the finest member of their active chain and include the additional partition in \(\theta\) before (27). The number and depth of these patches are finite by (7). Thus (29) proves the covariant-source part of (3).

The construction is the rank-five realization of [lateral refinement assembly](su4-lateral-refinement-assembly.md) and [common refinement matrix current](su4-common-refinement-matrix-current.md). The new terminal \(H_3\) and double-\(H_2\) cases are covered by (20)–(26), with the complete child graph in every step.

## Physical projection switch

Let \(P=TT^*\) be an actual inner physical projection on a comparable collar and \(g=(1-P)f_o\) as in (24). Suppose a common current on this collar depends only on the unchanged macro coordinates and is independent of every newly resolved coordinate. Then \(P\) is macro independent and commutes exactly with that current and its charge commutator.

The argument of [retained projection current](su4-projection-switch-current.md) is dimension independent. Three nested padded equations have ordinary cutoff symbols \(M_{j\nu,R}\) with

$$
\|\partial_y^\alpha M_{j\nu,R}\|
\le C_\alpha R^{-1-|\alpha|},
\qquad |\alpha|\le2,
\tag{30}
$$

acting as bounded operators on the entire internal space. Above a fixed macro momentum \(2\sqrt{2M+1}\), the inverse of \(S_o-q\) maps \(L^2\) to the complete graph uniformly, since \(S_o^2\ge |p_y|^2/2\). Separated momentum cutoffs make the low-to-high multiplier term \(O(R^{-3})\); three padded equations then make the high-momentum graph tail \(O(R^{-5/2})n_R\). Since \(P\) commutes with \(p_y\), its low-momentum part is bounded by (24), giving

$$
\boxed{
\|p_y g_R\|\le C_MR^{-3/2}n_R .
}
\tag{31}
$$

This holds for nine, eighteen, or twenty-seven unchanged macro coordinates. It improves only their free derivative. The full internal complementary graph in (24) remains \(O(R^{-1})\).

For the corrected lift, use a common enlarged local lift on the three padded inputs. Its exact left inverse gives the padded equations with ordinary symbols \(TM_{j\nu,R}T^*\). Because \(T\) is macro independent, those symbols retain (30). The same argument proves (31) for \(Z_{q,R}f\), even though its inverse need not be local in spectator child variables.

For a shared scalar cutoff \(\vartheta\), the exact retained defect and symbol defect satisfy

$$
\begin{aligned}
r_f&=(T^*S_oT-S_f)f_n+T^*S_o(1-P)g,\\
L_\vartheta&=[S_o,\vartheta]T-T[S_f,\vartheta],\\
\|r_{f,R}\|+\|r_{h,R}\|
&\le C_MR^{-5/2}n_R,\qquad
\|L_\vartheta\|\le CR^{-5/2}.
\end{aligned}
\tag{32}
$$

The same exact subtraction as in the projection-current note gives, for both localized source columns,

$$
\kappa=T^*F_{o,\vartheta}-F_{n,\vartheta}
=\vartheta r_f-L_\vartheta^*f_o,
\qquad
\kappa'=T^*G_{o,\vartheta}-G_{n,\vartheta},
\qquad
\|\kappa_R\|+\|\kappa'_R\|
\le C_MR^{-5/2}n_R .
\tag{33}
$$

All inherited ordinary columns are included in \(F_{o,\vartheta},G_{o,\vartheta}\). Equations (24), (29), (31), and (33) prove (3)–(4).

## Signed current transfer

This section states exactly what the source theorem supplies to a principal-field construction. Suppose the chosen bounded regularization has a field \(v_N\), an associated current \(A_N\), and positive energy \(\mathcal E_N\), uniformly in its regularization parameter, such that on each exterior annulus

$$
|\partial^jv_N|\le C_jR^{4-j}\quad(0\le j\le3),
\qquad
\|R^{-5/2}A_Nu\|^2
+\|R^{-5/2}i[S,A_N]u\|^2
\le C\mathcal E_N[u].
\tag{34}
$$

Require that the principal fields agree on every actual incidence collar and are independent there of the newly resolved directions and retained child variables. These are geometric hypotheses; no assertion that an arbitrary smooth convex field has them is made.

Let \(A_{\Gamma,N}\) use the connection (27). Its exact algebra is

$$
S_\Gamma I=IS_{\mathcal F},\qquad
A_{\Gamma,N}I=IA_N,\qquad
[S_\Gamma,P_\theta]=[A_{\Gamma,N},P_\theta]=0,
\qquad
I^*i[S_\Gamma^2,A_{\Gamma,N}]I=i[K_{\mathcal F},A_N].
\tag{35}
$$

For comparison, ordinary scalar localization has the sign-exact identity

$$
\sum_a\theta_a\,i[K_{\mathcal F},A_N]\,\theta_a
=i[K_{\mathcal F},A_N]
+\sum_a(d\theta_a)^T(\operatorname{sym}Dv_N)d\theta_a.
\tag{36}
$$

The last multiplier can have size \(R\). Equation (35) cancels it on the common row before an absolute-value estimate is taken; it is not paid with an unproved first moment. Since both operators preserve \(P_\theta\), the current has no term linear in \(e\). Its remaining contribution obeys

$$
|\mathfrak C_{\Gamma,N}[e_R]|
\le CR^3\|e_R\|_{\mathcal V_{S_\Gamma^2}}^2
\le C_Mn_R^2.
\tag{37}
$$

The connection curvature is included in \(S_\Gamma^2\). It has size \(R^{-2}\), its derivative has size \(R^{-3}\), and it annihilates the common row; its other current terms obey the same bound.

For the physical projection change, macro independence gives exact commutation with \(P=TT^*\). Thus the complementary current is bounded by

$$
|\mathfrak C_N[g_R]|
\le C\left(R^3\|p_y g_R\|^2+R\|g_R\|^2\right)
\le C_Mn_R^2.
\tag{38}
$$

One must combine its complete two-column source identity before estimating ordinary cutoff terms. With \(D_N=i[S,A_N]\), that identity is

$$
\mathfrak C_N[u]
=2\operatorname{Re}i
\left(\langle G,A_Nu\rangle-\langle A_Nv,F\rangle\right)
+2\operatorname{Re}\langle F,D_Nu\rangle,
\qquad Su=v+F,\quad Sv=Eu+G.
\tag{39}
$$

It uses an inner product conjugate-linear in its first entry. At a projection switch, subtract the nested retained identity from the coarse identity and use (33). The difference is the complementary current (38), plus source pairings with \(\kappa,\kappa'\). By (34), those pairings are at most
\(\epsilon\mathcal E_N+C_{\epsilon,M}n_R^2\).
Subtracting the already bounded bulk contribution leaves exactly the same bound for the full ordinary complementary cutoff current. No isolated equation for \(g\) with its inner coupling omitted is used.

Consequently (3), (34), and Young's inequality control all bulk terms in (39), while (35)–(38) and the joint projection identity control every ordinary conic term:

$$
\boxed{
|\text{complete assembled source and interface current}|
\le\epsilon\mathcal E_N+C_{\epsilon,M}\|\psi\|^2 .
}
\tag{40}
$$

At each fixed regularization parameter, the coefficients of \(A_N\) are bounded. The product-form regularization and auxiliary compact cutoff argument from [global SU(4) current](su4-global-current-first-moment.md) applies with arbitrary complete internal operator and center dimension. It justifies (39) from the unweighted charge graph; no differentiated bulk source or prior first moment is assumed.

If a common rank-five field additionally supplies a positive mass term comparable to the regularized \(R\)-weight, (40) is the source input needed to prove a rank-five first moment by absorption and physical reconstruction. This note establishes that input and its exact scope. It does not independently prove the field's Hessian or fourth-derivative positivity, a threshold LAP, increasing-energy estimates, or absence of positive BFSS point spectrum.
