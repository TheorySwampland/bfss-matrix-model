# Fixed-rank hybrid current source

Date: 2026-10-20. Batch: 060. Status: an actual source and current-transfer theorem for every fixed finite matrix rank, conditional only on the separately specified common principal field. The proof uses the full finite partition lattice, a simultaneous product-complement charge correction, and the complete terminal-child graph. It has no induction hypothesis concerning child point spectra, moments, or limiting absorption. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Statement

Fix \(n\ge2\) and \(M<\infty\). For a proper labeled partition \(\mathcal P\) of \(\{1,\ldots,n\}\), with at least two blocks, write

$$
K_{\mathcal P}
=\sum_{G\in\mathcal P}H_{|G|}^{\mathrm{phys}}+T_{C_{\mathcal P}},
\qquad
T_{C_{\mathcal P}}=-\tfrac12\Delta_{C_{\mathcal P}},
\qquad
d_{\mathcal P}=9(|\mathcal P|-1),
\qquad
S_{\mathcal P}^2=K_{\mathcal P}.
\tag{1}
$$

Singleton internal operators are zero. The full center Clifford module and actual graded exchange restriction are included. Every nontrivial child in (1) remains its complete physical operator.

Let \(H_n\psi=E\psi\), \(0\le E\le M\). There is a finite padded system of hybrid channel rows and common-refinement rows for which the actual two-column sources and transfer defects satisfy

$$
\boxed{
\begin{aligned}
\mathfrak S_{n,M}(\psi)^2
:={}&
\sum_{\mathcal P,R}R^5
\bigl(\|B_{\mathcal P,R}\|^2+\|B'_{\mathcal P,R}\|^2\bigr)\\
&+\sum_{\ell,R}R^5
\bigl(\|F_{\Gamma_\ell,R}\|^2+\|G_{\Gamma_\ell,R}\|^2\bigr)\\
&+\sum_{\iota,R}R^5
\bigl(\|\kappa_{\iota,R}\|^2+\|\kappa'_{\iota,R}\|^2\bigr)\\
&+\sum_{\ell,R}R^3\|e_{\ell,R}\|_{\mathcal V_\ell}^2\\
&+\sum_{\iota,R}
\left(R^3\|p_{\mathrm{macro},\iota}g_{\iota,R}\|^2
+R\|g_{\iota,R}\|^2\right)
\le C_{n,M}\|\psi\|^2 .
\end{aligned}}
\tag{2}
$$

The partner terms of the last two lines are understood as well, or are paid by the factor \(M\) after the scalar-charge decomposition below. Here \(\ell\) runs through the finite incidence patches, \(\iota\) through physical projection changes, \(e\) is the mismatch of retained rows in one complete common space, and \(g\) is the physical complementary coefficient of an inner extraction. Their exact constructions are given below.

The \(B,B'\) are bulk defects after the hybrid radial matching. The \(F_\Gamma,G_\Gamma\) are the covariant common-row sources that include the ordinary lateral columns. Formula (2) is not a separate weighted bound on each ordinary geometric cutoff column before that assembly. Its annular sums localize already formed sources, rather than adding unmatched derivatives to their equations.

All constants are uniform in \(E\in[0,M]\), in arbitrary ratios of unresolved inner and outer scales, and over all retained angular and spectral labels. They can depend on \(n\), \(M\), and finitely many selected geometric margins. No estimate uniform as \(n\to\infty\) or \(M\to\infty\) is asserted.

For every common center field satisfying the explicit matching and current-energy hypotheses in the final section, (2) gives

$$
|\text{assembled bulk and ordinary interface current}|
\le\epsilon\mathcal E_\nu
+C_{\epsilon,n,M}\|\psi\|^2,
\tag{3}
$$

uniformly in its bounded-regularization parameter \(\nu\). This is the source half of a fixed-rank first-moment proof. Existence and positivity of such a principal field are separate geometric statements.

## Input and scalar charge

Use the [fixed-rank cluster cover](fixed-rank-cluster-cover.md), [actual retained charge estimate](fixed-rank-retained-supercharge.md), [eigenvector complement estimate](fixed-rank-eigenvector-complement.md), and [bulk threshold source](fixed-rank-bulk-threshold-source.md). These established estimates hold for every fixed partition and retain all complete child factors. At zero extra moment, their physical annular control satisfies

$$
\sum_R n_R^2\le C_{n,M}\|\psi\|^2,
\qquad
\sum_{\mathcal P,R}R^5
\bigl(\|b_{\mathcal P,R}\|^2+\|b'_{\mathcal P,R}\|^2\bigr)
\le C_{n,M}\|\psi\|^2 .
\tag{4}
$$

Fast-boundary, potential-gate, and incompatible normalized-shape contributions have the required polynomial weights by [transverse localization](transverse-eigenfunction-localization.md). They are estimated on the actual parent support before extracting a coefficient.

For \(E>0\), fix one physical charge \(Q\). Its restrictions to the energy-\(E\) eigenspace have the orthogonal projections

$$
\Pi_\pm(E)=\tfrac12(1\pm E^{-1/2}Q),
\qquad
q=\pm\sqrt E,
\qquad
\|\Pi_\pm(E)\|\le1.
\tag{5}
$$

Construct the rows on the two components separately. Every map below is linear for fixed \(q\), so the charge partner of a row \(f\) is exactly \(h=qf\), and the second source is \(G=qF\). The lifts may depend on \(q\); no simultaneous diagonalization of the other physical charges is used. The actual input estimates (4) are applied to the finite normalized-charge orbit of each component, whose squared norm is bounded independently of \(E\).

The source norm in (2) includes both components. To return any final physical weighted estimate to the original state, use
\(\|W\psi\|^2\le2\|W\Pi_+\psi\|^2+2\|W\Pi_-\psi\|^2\),
first with bounded \(W\). Orthogonality of the input components gives at most a factor two, with no inverse-energy loss.

## Zero energy

The endpoint \(E=0\) is obtained directly, without defining a normalized charge there. Since \(Q_\alpha^2=H_n\), a zero eigenvector belongs to every charge domain and satisfies \(Q_\alpha\psi=0\). Use the singleton family \(\{\psi\}\), set \(q=0\), and take \(h=0\), \(G=0\) in every exact two-column equation.

The actual complement proof uses the positive-energy orbit only to control the local masses and the norms of \(Q_\alpha\zeta_I\). For the singleton family these latter norms vanish. Its localization identity becomes
\(q_n[\eta\psi]=\tfrac12\||\nabla\eta|\psi\|^2\);
its positive complementary form is \(D_R-0\ge cR\); and the second term of the weak cutoff source, which contains \(Q_\alpha\psi\), is zero. The retained graph and complementary bounds in (4) therefore remain valid. The transverse localization input already covers every eigenfunction, including zero energy.

The bulk proof is the same actual identity involving \(\Delta f+Ug\). Its second source \(F(Q_\alpha\psi)\) vanishes. Every correction below is proved for \(|q|\le\sqrt M\), including \(q=0\), and every high-macro-momentum inverse uses only the nonnegative complete internal operator and an upper energy ceiling. Linear lifting and the finite-row connection preserve \(h=G=0\).

Consequently no estimate in (2) or (3) requires \(E>0\). This is a direct zero-eigenstate argument, not a limit of positive eigenvalues. With the separate positive-field mass estimate, it gives the same first-moment bound on the entire zero eigenspace. Uniform tails and local Rellich compactness would then also give its finite dimension, without an additional assumption about that eigenspace.

## Partition lattice and common scale

Order proper labeled partitions by refinement, writing \(\mathcal P\prec\mathcal F\) when \(\mathcal F\) is strictly finer. There are finitely many such partitions for fixed \(n\), and a strict chain has at most \(n-2\) nontrivial refinement steps. The cover's diameter-gap condition makes the active partitions at every commuting overlap a chain. An incompatible closed overlap is away from the normalized commuting set and is coercive.

For a compatible incidence choose the finest reference \(\mathcal F\), including on intersections of incidence patches. The common reference retains arbitrary noncommuting terminal children. It is defined by the common fine normal chart, not by taking literal intersections of noncommuting actual flag projectors.

Given \(\mathcal P\prec\mathcal F\), let

$$
\mathcal A(\mathcal P,\mathcal F)
=\{G\in\mathcal P:\ r_G:=|\{A\in\mathcal F:A\subset G\}|\ge2\}
\tag{6}
$$

be the active coarse blocks. The other coarse blocks are unchanged spectators. With \(n_A=|A|\), \(n_G=|G|\), and \(\bar c_G=n_G^{-1}\sum_{A\subset G}n_Ac_A\), each active group's new internal center radius satisfies the exact variance identity

$$
L_G^2
:=\sum_{A\subset G}n_A|c_A-\bar c_G|^2
=\frac1{n_G}\sum_{\substack{A<B\\A,B\subset G}}
n_An_B|c_A-c_B|^2.
\tag{7}
$$

Every required fine gap is at least \(g_{\mathcal F}R\) on the selected physical annulus. Since \(\mathcal A\) is finite and every active group contains two fine blocks,

$$
c_{n,\mathcal F}R\le L_G\le C_nR
\quad(G\in\mathcal A).
\tag{8}
$$

Thus every direct or skipped incidence resolves all its active children at comparable scales. Finitely many normalized shape pieces make their constants uniform within the fixed cover.

The complete child \(H_{n-1}\) can occur in a deep single row, and a common finest row can contain \(H_{n-2}\). Neither requires any spectral decomposition. If an internal radius is \(L\ll R\), that child is not active in (6); its entire Hamiltonian stays in the coarser row. The finite chain is used only when a genuine comparable-scale interface is reached. This separates refinement depth from the uncontrolled numerical size of an inner-to-outer ratio.

## Simultaneous active product

The active model spaces factor by coarse child, with the usual graded tensor convention. For each \(G\in\mathcal A\), let \(T_G\) be the actual even direct embedding for the partition \(\mathcal F|_G\) of that child. Define

$$
T=\widehat\bigotimes_{G\in\mathcal A}T_G\otimes1_{\mathrm{sp}}\otimes1_y,
\qquad
P_G=T_GT_G^*,\qquad
P=\prod_{G\in\mathcal A}P_G,\qquad
Q_f=1-P .
\tag{9}
$$

Here \(y\) consists of the unchanged macro centers of \(\mathcal P\). The retained active centers are \(x=(x_G)_{G\in\mathcal A}\). In the abstract full product spaces,

$$
\begin{aligned}
S_o^2&=\sum_{G\in\mathcal A}H_{|G|}
+H_{\mathrm{sp}}+T_y,\\
S_f^2&=\sum_{A\in\mathcal F,\ A\subset G,\ G\in\mathcal A}H_{|A|}
+H_{\mathrm{sp}}+T_x+T_y,
\qquad H_{\mathrm{sp}}\ge0 .
\end{aligned}
\tag{10}
$$

No spectator coordinate, energy, or angular restriction is imposed on these operator realizations. A terminal child created inside an active refinement still obeys that refinement's fixed geometric relative-cone condition, such as \(|B_{\mathrm{term}}|\le\epsilon L_G\), on the local input. Retaining its complete Hamiltonian means that no point, energy, or angular projection is made; it does not remove this geometric hypothesis. The coefficient operators themselves are the full product realizations extended beyond the cone in the usual way.

The product gap must be obtained from actual local forms. For each active child, the retained form comparison, mixed \(O(R^{-1})\) estimate, and actual complementary gap give, after Young's inequality,

$$
q_G[w]\ge
c_G k_G[T_G^*w]
+c_GR\|(1-P_G)w\|^2
-C_GR^{-1/2}\|w\|^2.
\tag{11}
$$

These Hilbert-valued form inequalities tensor with every other factor. Summing them, adding the nonnegative spectator and macro forms, and using the commuting-projection inequality
\(\sum_G(1-P_G)\ge1-\prod_GP_G\)
proves, for sufficiently large \(R=R(n,M)\),

$$
\boxed{
q_o[w]\ge c_nR\|w\|^2
\quad\text{on the actual product complement }w=Q_fw .
}
\tag{12}
$$

The full product form remains in the left side. Its graph controls all active and spectator energies; the displayed gap does not replace that graph by a frozen fast form.

There is also an exact finite-set charge structure. Set
\(\Delta=T^*S_oT-S_f\), \(B=Q_fS_oT\), and \(U=T^*S_oQ_f\). The complete charge is a sum of single-child charges and unchanged center/spectator charges. Evenness of \(T_G\) makes the unchanged charges intertwine exactly. The summand \(B_G\) lands in the sector with precisely \(G\) complementary and every other active factor retained. These sectors are orthogonal.

Conversely, \(U\) annihilates every sector having two or more active complementary factors: one summand of \(S_o\) can change only one active factor before the complete retained bra \(T^*\) is applied. Therefore \(U\) sees only
\(w_G=(1-P_G)\prod_{H\ne G}P_Hw\).
The uniform product projection form bounds and the established individual charge estimates give

$$
\boxed{
\begin{aligned}
\|\Delta v\|&\le C_nR^{-5/2}\|v\|_{\mathcal V_f},\\
\|Bv\|&\le C_nR^{-1}\|v\|_{\mathcal V_f},\\
\|Uw\|&\le C_n\left(R^{-3/2}\|w\|_{\mathcal V_o}
+R^{-1}\|w\|\right).
\end{aligned}}
\tag{13}
$$

All triangle, normal, density, and Gauss terms within a refined child are already included in the fixed-rank charge input. Between distinct active coarse children, (10) is an exact graded tensor sum; the number of active children creates no new mixed fast interaction. This proves (12)–(13) for any finite active set, rather than by enumerating low-rank partitions.

## Local correction and unrestricted spectator

Take active input annuli \(L_G\asymp L\), fixed separated active cones, and \(|y|\le CL\). The [minimal-charge construction](su4-local-coarse-charge-lift.md), now using (12)–(13), gives a correction

$$
\boxed{
\begin{aligned}
\|Z_{q,L}v\|_{\mathcal V_o}
&\le C_{n,M}L^{-1}\|v\|_{\mathcal V_f},\\
\|Z_{q,L}v\|
&\le C_{n,M}L^{-3/2}\|v\|_{\mathcal V_f},\\
\|(S_o-q)(T+Z_{q,L})v-T(S_f-q)v\|
&\le C_{n,M}L^{-5/2}\|v\|_{\mathcal V_f},\\
T^*Z_{q,L}&=0.
\end{aligned}}
\tag{14}
$$

The output has compact padded support in the active local coordinates and \(|y|\le C'L\). It need not preserve support in the unchanged spectator child coordinates, and \(Z_{q,L}\) is not claimed to equal an active correction tensor the spectator identity.

For precision, the minimal complementary operator is \(C=Q_fS_oQ_f\), on the closure of the compact active/macro physical core with the complete spectator domain. Orthogonality of its two charge output rows and (12)–(13) give

$$
\|(C-q)w\|\ge c_{n,M}\|w\|_{\mathcal V_o},
\qquad
\|(C-q)w\|\ge c_{n,M}L^{1/2}\|w\|.
\tag{15}
$$

Thus \(C-q\) has closed range, and its inverse on that range has form norm \(O(1)\) and Hilbert norm \(O(L^{-1/2})\). Surjectivity or self-adjointness of the minimal compressed charge is not assumed.

The only domain issue introduced by complete spectator factors is handled exactly. Let \(E_J=\mathbf1_{[0,J]}(H_{\mathrm{sp}})\). It commutes with \(S_o,T,P,Q_f\) and the active/macro collar multipliers. Tensor-core graph density shows that it preserves the minimal compressed domain; it then commutes with both \(C\) and \(C^*\), so the cokernel is invariant. The spectator charge is bounded on its range. The fast kernels are finite rank in the active fast and finite Clifford fibers and tensor the identity on the spectator Hilbert space; their operator-valued Friedrichs bounds survive this tensoring. The interior argument, mollifying only active and macro coordinates, first gives

$$
(C-q)\xi E_Ju=Q_f[S_o,\xi]E_Ju,
\qquad \xi E_Ju\in\mathcal V_o^0,
\qquad u\in\ker(C-q)^*.
\tag{16}
$$

By (15), these vectors are Cauchy in the full graph as \(J\to\infty\); (16) therefore holds with \(u\) itself. The temporary spectral truncation is removed before defining the asserted map and its bound.

Nested interior collars suppress the cokernel component of \(Bv\) by any specified inverse power of \(L\). The same argument trims the fast boundary. The surviving active/macro slow cutoff costs \(L^{-1}\) times the inverse's \(L^{-1/2}\) Hilbert gain. Since \(Bv=O(L^{-1})\|v\|_{\mathcal V_f}\), its residual is \(O(L^{-5/2})\). The retained residual \(\Delta v+UZ_{q,L}v\) has the same order by (13). This proves (14) for the unrestricted spectator.

This is one correction for the complete active product. It is not a composition of independently corrected children; no associativity or unitarity of such corrections is needed.

## Deep hierarchy and hybrid source

Use (14) only in an extension region \(L\ge c\langle y\rangle\). A squared partition in the active scale alone, \(\sum_j\beta_j(x)^2=1\), defines

$$
\mathcal L_q=\sum_j\beta_j(T+Z_{q,L_j})\beta_j,
\qquad
\mathcal D_q=(S_o-q)\mathcal L_q-T(S_f-q).
\tag{17}
$$

The two principal partition terms vanish separately because \(\sum_j\beta_j\,d\beta_j=0\). The remaining term has size
\(L_j^{-1}\|Z_{q,L_j}\beta_jv\|=O(L_j^{-5/2})\|\beta_jv\|_{\mathcal V_f}\).
Every output satisfies \(\langle y\rangle\le C'L_j\), and finite overlap is counted in the active scale. Hence

$$
\boxed{
\|\langle y\rangle^{5/2}\mathcal D_qv\|^2
\le C_{n,M}\|v\|_{\mathcal V_f}^2,
\qquad
T^*\mathcal L_q=1 .
}
\tag{18}
$$

Spreading in spectator child coordinates does not affect this center weight. No separate outer dyadic partition is introduced.

Choose a shared interface \(\kappa=\eta t(L/\langle y\rangle)\), with \(t=0\) in the deep coarse region and \(t=1\) in the completed extension. For actual padded extractions \(f_o,f_f\), define

$$
u_o=(1-\kappa_o)f_o+\mathcal L_q(\kappa_ff_f).
\tag{19}
$$

The exact equation is

$$
\begin{aligned}
(S_o-q)u_o
={}&(1-\kappa_o)(b_o+n_o)+T\kappa_f(b_f+n_f)\\
&-[S_o,\kappa_o]f_o+T[S_f,\kappa_f]f_f
+\mathcal D_q(\kappa_ff_f).
\end{aligned}
\tag{20}
$$

Place the original coarse radial cutoff where the extension is already selected and the fine inner cutoff where it is zero, as in [hybrid threshold row](su4-hybrid-threshold-row.md). Their remaining compact terms are bounded; their surviving lateral terms remain explicit in (20).

On the radial transition, \(L\asymp\langle y\rangle\). The actual coarse-to-fine Hilbert comparison below is \(O(R^{-3/2})n_R\), while \(|dt|=O(R^{-1})\). The principal-symbol discrepancy is \(O(|z|/R)\); its fast moment is \(O(R^{-1/2})\), giving the additional \(O(R^{-5/2})\) symbol defect. Equations (4), (18), and (20) then prove

$$
\|\langle y\rangle^{5/2}
\bigl[(S_o-q)u_o-N_{\mathrm{lat}}\bigr]\|
\le C_{n,M}\|\psi\|.
\tag{21}
$$

Here \(N_{\mathrm{lat}}\) contains both sides of every ordinary lateral column in (20). It is assembled below.

The padded output of (14) cannot enter a sufficiently deep cone \(L/\langle y\rangle<c_*\), so \(u_o=f_o\) there. In particular the coarse Hamiltonian stays exact through every deeper internal hierarchy. Its source is the original outer bulk source from (4); no inner \(L^{-5/2}\) error has been created there.

For a skipped incidence use the direct embeddings in (9). On intersections use their common finest reference. Refinement depth is finite, and no successive-lift composition is presumed. This is why (21) has no factor \((R/L)^{5/2}\), even for a hierarchy with arbitrarily many strongly separated numerical scales at fixed rank.

## Extraction with arbitrary terminal rank

Let \(\mathcal F\) be a common finest reference and \(\mathcal P\) any active coarsening. The terminal algebra is the direct sum
\(\bigoplus_{A\in\mathcal F}\mathfrak{su}(|A|)\).
Its largest block can have rank \(n-2\). At the common fine block-diagonal base, every \(\operatorname{ad}(b_i)\) preserves the orthogonal decomposition into the already external colors and the newly resolved colors inside each active coarse child. Therefore the orbit Gram matrix, true normal projection, bosonic frequency, and fermion complex structure split on those same summands. The uncut vacuum lines factor exactly.

The actual positive-overlap sections can differ by a scalar phase \(\sigma\). It equals one when every terminal child commutes: the same real positive root determinant overlaps are then used in all factors. The fixed normalized cone supplies uniform finite section derivatives. Apply [commuting-curvature induction](commuting-curvature-induction.md) to the entire terminal direct sum, with all children varied together. It gives

$$
|\sigma-1|\le C_nR^{-2}\kappa_{\mathcal F},
\qquad
\kappa_{\mathcal F}^2
=\sum_{A\in\mathcal F}\sum_{i<j}
\|[B_{A,i},B_{A,j}]\|^2.
\tag{22}
$$

No one-child vanishing assertion is applied with another child frozen at a noncommuting value.

The coordinate and displaced-base calculation in [actual refinement neck](su4-refinement-neck-current.md) uses only this orthogonal color splitting, the finite normal Gram inverse, and comparable fast gaps. It therefore gives, at fixed \(n\),

$$
b'=b+O(|Z|^2/R),\quad
Z'=Z+O(|Z|^2/R),\quad
U_F=1+O(|Z|/R),\quad
\||Z|^m\chi\|\le C_{n,m}R^{-m/2}.
\tag{23}
$$

The parent quartic comparison and local Yukawa bound control
\(\|\kappa_{\mathcal F}w\|^2+\|\nabla w\|^2
\le C_nq_n[w]+C_nR\|w\|^2\).
Thus for the actual direct and nested extractions,

$$
\|(L_{\mathcal P}-L_{\mathcal F})w\|
\le C_nR^{-3/2}\|w\|+C_nR^{-2}q_n[w]^{1/2}.
\tag{24}
$$

The same calculation applied to a shared physical ordinary cutoff symbol gains one more inverse power, giving \(O(R^{-5/2})n_R\). Coercive cutoff tails were paid before extraction.

The actual two-column coarse equation, the product gap (12), and its mixed form estimate give the inner reconstruction

$$
f_o=Tf_{\mathrm{nested}}+g,\qquad
\|g_R\|_{\mathcal V_o}\le C_{n,M}R^{-1}n_R,\qquad
\|g_R\|\le C_{n,M}R^{-3/2}n_R.
\tag{25}
$$

The adjoint estimate (13) makes its retained feedback \(O(R^{-5/2})n_R\). On the supports of the padded, unpartitioned representatives, their ordinary auxiliary cutoffs equal one, and

$$
(S_{\mathcal F}-q)f_a=b_a,\qquad
\|b_{a,R}\|\le C_{n,M}R^{-5/2}n_R,\qquad
\|f_{a,R}-f_{b,R}\|\le C_{n,M}R^{-3/2}n_R .
\tag{26}
$$

Subtracting these actual charge equations and using \(S_{\mathcal F}^2=K_{\mathcal F}\) proves the crucial retained graph comparison

$$
\boxed{
\|f_{a,R}-f_{b,R}\|_{D(K_{\mathcal F}^{1/2})}
\le C_{n,M}R^{-3/2}n_R .
}
\tag{27}
$$

The corrected left inverse in (18) preserves (27) through the hybrid blend and makes a completed extension's retained output exactly \(f_{\mathcal F}\). This stronger bound is only for retained rows in the common complete space. The full coarse correction \(Zf\) and physical complement \(g\) retain only the \(O(R^{-1})\) full graph estimate.

## Common-row source and signed partition

On each common finest patch choose all remaining real squared partition weights after padding, with \(\sum_a\theta_a^2=1\) and \(|d^j\theta_a|\le C_jR^{-j}\). The weights depend on the fine centers; a terminal-child boundary is assigned to a finer reference before this choice. The entire finite partition of incidence-patch intersections is included at this stage. Define

$$
If=\theta f,\qquad
P_\theta=II^*,\qquad
\Gamma_j=[P_\theta,\partial_jP_\theta],\qquad
S_\Gamma=S_{\mathrm{child}}
-i\sum_jc_j(\partial_j+\Gamma_j).
\tag{28}
$$

The connection acts only on the finite row index and commutes with every complete terminal Hamiltonian. With \(U_a=\theta_af_a\), \(V=qU\), and \(\bar f=\sum_a\theta_a^2f_a\), the exact two-column source is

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
\tag{29}
$$

Therefore (26)–(27) imply

$$
\|F_{\Gamma,R}\|+\|G_{\Gamma,R}\|
\le C_{n,M}R^{-5/2}n_R,\qquad
\|e_R\|_{\mathcal V_{S_\Gamma^2}}
\le C_{n,M}R^{-3/2}n_R,
\quad e=(1-P_\theta)U .
\tag{30}
$$

Every lateral derivative now multiplies an actual row difference. This is the complete source assembly, not a cancellation performed after separately estimating the ordinary \(R^{-1}\) columns. The finite number of partitions, chains, and normalized patches bounds the total multiplicity in (30).

For a common current \(A_\nu=-i(v_\nu\cdot\nabla+\tfrac12\operatorname{div}v_\nu)\), let \(A_{\Gamma,\nu}\) use the same connection. The exact algebra from [common-refinement matrix current](su4-common-refinement-matrix-current.md) is dimension independent:

$$
S_\Gamma I=IS_{\mathcal F},\qquad
A_{\Gamma,\nu}I=IA_\nu,\qquad
[S_\Gamma,P_\theta]=[A_{\Gamma,\nu},P_\theta]=0.
\tag{31}
$$

Ordinary scalar localization would give

$$
\sum_a\theta_a i[K_{\mathcal F},A_\nu]\theta_a
=i[K_{\mathcal F},A_\nu]
+\sum_a(d\theta_a)^T(\operatorname{sym}Dv_\nu)d\theta_a .
\tag{32}
$$

The last multiplier can have size \(R\). Covariant compression by \(I\) cancels it with its actual sign before absolute values. Because both operators in (31) preserve \(P_\theta\), the current contains no linear term in \(e\). If \(|\partial^jv_\nu|\le C_jR^{4-j}\) through order three, its remaining term obeys

$$
|\mathfrak C_{\Gamma,\nu}[e_R]|
\le C_nR^3\|e_R\|_{\mathcal V_{S_\Gamma^2}}^2
\le C_{n,M}n_R^2.
\tag{33}
$$

The curvature of \(\Gamma\) is included in \(S_\Gamma^2\); it is not replaced by a scalar covariant Laplacian. Its value and derivative are \(O(R^{-2})\) and \(O(R^{-3})\), and it annihilates the common row. The other terms obey the same quadratic bound.

## Physical projection transfer

Suppose on an incidence collar that the common field depends only on the unchanged macro centers \(y\) of the coarse partition. It is independent of every newly resolved direction and every retained child variable. Then \(P=TT^*\) in (9) is independent of \(y\), and both the center current and its charge commutator commute exactly with \(P\).

The additional estimate needed beyond (25) concerns only the macro derivative:

$$
\boxed{
\|p_y g_R\|\le C_{n,M}R^{-3/2}n_R.
}
\tag{34}
$$

Here is its rank-independent input. Three nested padded equations have bulk columns \(O(R^{-5/2})n_R\) and ordinary cutoff multipliers \(M_{j\nu,R}(y)\), acting on the full internal space, with
\(\|\partial_y^\alpha M_{j\nu,R}\|\le C_\alpha R^{-1-|\alpha|}\) for \(|\alpha|\le2\). On a fixed high-momentum region above \(2\sqrt{2M+1}\), \(S_o-q\) has a uniform inverse to the full graph because \(S_o^2\ge|p_y|^2/2\). Separated momentum cutoffs make the low-to-high multiplier term \(O(R^{-3})\). Three padded equations yield a high-momentum graph tail \(O(R^{-5/2})n_R\). Since \([P,p_y]=0\), the low-momentum part is bounded by the Hilbert estimate in (25), proving (34).

This Fourier argument allows any fixed macro dimension \(9(|\mathcal P|-1)\). Its multiplier bounds are operator-valued and do not require bounded child energy. Applied to a single common local lift for all three padded inputs, \(T^*(T+Z)=1\) makes its ordinary symbols \(TM_{j\nu,R}T^*\). Their macro derivatives have the same bounds, so (34) also holds for the correction \(Z_{q,R}f\). No derivative of its closed-range inverse is taken.

The exact retained charge and scalar-cutoff-symbol defects satisfy

$$
\begin{aligned}
r_f&=\Delta f_{\mathrm{nested}}+Ug,\qquad
L_\vartheta=[S_o,\vartheta]T-T[S_f,\vartheta],\\
\|r_{f,R}\|+\|r_{h,R}\|
&\le C_{n,M}R^{-5/2}n_R,\qquad
\|L_\vartheta\|\le C_nR^{-5/2}.
\end{aligned}
\tag{35}
$$

For the localized complete source columns, exact subtraction gives

$$
\kappa=T^*F_{o,\vartheta}-F_{f,\vartheta}
=\vartheta r_f-L_\vartheta^*f_o,\qquad
\kappa'=T^*G_{o,\vartheta}-G_{f,\vartheta},\qquad
\|\kappa_R\|+\|\kappa'_R\|
\le C_{n,M}R^{-5/2}n_R .
\tag{36}
$$

All inherited ordinary columns remain in this identity. Equations (4), (21), (30), and (34)–(36) establish every term of the source norm (2).

## Current hypothesis and consequence

The conditional geometric input is one fixed compatible family of bounded-regularized principal fields, with the following properties.

* In a row (1), the current differentiates only free centers and commutes with the complete retained child operator.
* On every actual comparison support, the principal fields agree after the Jacobi and Clifford identification. In a projection-switch collar, the common field is independent of the newly resolved directions, as assumed before (34).
* Its coefficient bounds are \(|\partial^jv_\nu|\le C_jR^{4-j}\), \(0\le j\le3\), uniformly in \(\nu\).
* Its positive current energy controls the source pairings:

$$
\|R^{-5/2}A_\nu u\|^2
+\|R^{-5/2}i[S,A_\nu]u\|^2
\le C_n\mathcal E_\nu[u].
\tag{37}
$$

No positivity theorem for an arbitrary convex smoothing is inferred from these assumptions.

For \(Su=v+F\), \(Sv=Eu+G\), and the convention that the inner product is conjugate-linear in its first entry, the exact weak identity is

$$
\mathfrak C_\nu[u]
=2\operatorname{Re}i
\left(\langle G,A_\nu u\rangle-\langle A_\nu v,F\rangle\right)
+2\operatorname{Re}\langle F,i[S,A_\nu]u\rangle.
\tag{38}
$$

At fixed \(\nu\), bounded coefficients and product-form regularization justify it with only the unweighted charge graphs. An auxiliary compact cutoff is removed at fixed \(\nu\) before any limit in the current regularization. No differentiated source or first moment is presumed.

Use (2), (37), and Young's inequality on the bulk and covariant sources. For a physical projection change, (34) and macro independence give

$$
|\mathfrak C_\nu[g_R]|
\le C_n\left(R^3\|p_y g_R\|^2+R\|g_R\|^2\right)
\le C_{n,M}n_R^2 .
\tag{39}
$$

Subtract the coarse and retained versions of (38), keeping both full source columns. Formula (36) shows that the remaining projection pairings cost
\(\epsilon\mathcal E_\nu+C_{\epsilon,n,M}n_R^2\).
Subtracting the already controlled bulk part gives the same bound for the complete ordinary complementary cutoff current. This does not replace the complementary equation by one with its inner coupling omitted.

Finally apply the signed covariant cancellation (31)–(33) and sum over the finite incidence system. This proves (3). The ordinary partition error has not been bounded by the unknown first moment, and the full \(O(R^{-1})\) complementary graph has not been substituted into a cubic free-center current.

If the chosen common field additionally has a positive mass remainder comparable with a bounded regularization of \(R\), absorption in (3), physical reconstruction, and monotone convergence yield the fixed-rank first moment, uniformly for \(0\le E\le M\). This consequence requires that separate positive-field theorem. No child first-moment theorem is required to prove the source norm itself.

## New scope

The first cases not already present in the rank-five incidence list include \(51\prec411\), with a complete SU(4) terminal child; \(42\prec222\), with three simultaneous noncommuting terminal SU(2) blocks; and \(222\prec111111\), with three active child refinements at once. Equations (22)–(27) handle the first two using the arbitrary direct-sum curvature estimate. Equations (11)–(16) handle the third using the finite-set product complement and exact spectator domain. They introduce no new hypothesis.

More generally the argument depends on the finite partition lattice and the fixed-rank local normal estimates, rather than on a bound of two active children or on a list of particular ranks. There is no first higher-rank source obstruction under these established inputs. Constants are allowed to grow with the finite number of child factors, patches, and refinement levels.

This theorem extends the [rank-five hybrid source](su5-hybrid-weighted-source.md) to every fixed finite rank. It preserves complete child dynamics through all deep hierarchies and closes the weighted source and current-transfer obligation for a compatible positive field. It does not construct that field, prove an all-rank first moment without it, control large-energy or large-rank constants, or decide the original positive-point-spectrum question.
