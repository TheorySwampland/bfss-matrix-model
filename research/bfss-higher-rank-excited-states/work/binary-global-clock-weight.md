# Binary global clock weight

Date: 2026-10-20. Batch: 067. Status: a new two-sided spatial weight factorization for the globally energy-compressed physical clock defect in the original ordinary sector. The momentum field covers every open channel shell in a fixed nonthreshold window. The proof retains closed channels, the complete complementary block, the actual Dirichlet collar, and every geometric transition. Constants have a finite polynomial loss in the distance to the actual child thresholds. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

## Result

Work in the restored physical ordinary type \(\Lambda_*=(6,6,6,0)\) and its original conjugation sign. The [ordinary child reduction](binary-uniform-child-moment.md) puts the complete retained child in \(\Pi_{>2}\), where the exact child Hamiltonian \(A_h\) has compact resolvent. This reduction is imposed on the complete physical construction before using the following threshold assertion.

Choose a positive observation interval \(I_h\), a slightly larger interval \(I_h^+\) in one fixed compact positive energy range, and

$$
0<d_h\le1,\qquad
\operatorname{dist}(I_h^+,\sigma(A_h|_{\Pi_{>2}}))\ge4d_h.
\tag{1}
$$

Only the finitely many actual thresholds below the fixed energy ceiling matter in (1), but all their multiplicities remain. Choose a real \(\chi_h\in C_c^\infty(I_h^+)\), equal to one near \(I_h\), with

$$
\|\partial_E^j\chi_h\|_\infty\le C_jd_h^{-j}
\tag{2}
$$

at the finite orders used below. The support may be narrowed to meet (1); an interval crossing a threshold is not covered by this result.

There is an actual symmetric properly supported physical clock \(T_h\), constructed by extending the momentum field of [quadratic clock comparison](binary-quadratic-clock-comparison.md) across all open shells and gluing all binary ends, for which

$$
\mathcal V_h
=\chi_h(H_h)
\left(\frac ih[H_h,T_h]-1\right)
\chi_h(H_h)
\tag{3}
$$

has, for each fixed \(1/2<\theta<1\), the factorization

$$
\boxed{
\mathcal V_h=\rho^{-\theta}B_{h,\theta}\rho^{-\theta},
\qquad
\|B_{h,\theta}\|
\le C_\theta(1+d_h^{-1})^{M_\theta},
\qquad
\rho=\langle x\rangle.
}
\tag{4}
$$

Here \(M_\theta\) is a fixed finite integer, independent of the child-window rank, the angular multiplicities, and \(h\). It records finitely many cutoff derivatives, Fourier moments, and graph estimates specified below. Thus (4) is a fixed-\(h\), nonthreshold result with an explicit polynomial type of threshold-separation loss. It is not a uniform semiclassical bound when no polynomial lower bound for \(d_h\) is known.

The factorization is for the actual globally compressed defect, including its core part. It does not assert positivity of \(B_{h,\theta}\), removal of physical poles, or a bound for the core resolvent.

## Every open shell

On each retained end put \(K_h=A_h+|p_y|^2/2\), initially on the full free center space. Choose a radial smooth \(g_h(p)\), with \(0\le g_h\le1\), equal to one near \(p=0\) and at sufficiently large \(|p|\), and equal to zero on every kinetic shell meeting \(\operatorname{supp}\chi_h(K_h)\). The upper momentum transition can be fixed above \(2(E_{\max}+1)\) in \(|p|^2\). The lower transition is placed at \(|p|^2\asymp d_h\). Define

$$
b_h(p)=(1-g_h(p)^2)\frac p{|p|^2},
\qquad
T_{K,h}=\frac12\bigl(y\cdot b_h(p_y)+b_h(p_y)\cdot y\bigr).
\tag{5}
$$

The zero neighborhood of \(1-g_h^2\) makes \(b_h\) smooth at zero, and the upper cutoff makes it compactly supported. Its finite symbol seminorms satisfy

$$
\|\partial_p^\alpha b_h\|_\infty
\le C_\alpha(1+d_h^{-1})^{(|\alpha|+1)/2},
\qquad
\|\partial_p^\alpha g_h\|_\infty
\le C_\alpha(1+d_h^{-1})^{|\alpha|/2}.
\tag{6}
$$

For an open child energy \(\lambda<\inf I_h^+\), every shell in the spectral support has \(|p|^2/2\ge4d_h\). A closed retained energy \(\lambda>\sup I_h^+\) has no such shell. Consequently, on the entire retained direct sum,

$$
g_h(p_y)\chi_h(K_h)=0,
\qquad
\frac ih[K_h,T_{K,h}]-1=-g_h(p_y)^2.
\tag{7}
$$

The second identity is the exact quadratic kinetic commutator. No child level is discarded. The cancellation in (7) would fail for an unprojected child continuum meeting \(I_h^+\); the actual compact-resolvent \(\Pi_{>2}\) reduction is essential.

On the original strictly open source plateau, \(b_h=p/|p|^2\), so (5) agrees with the original channel clock there. Outside that plateau it also covers every other open shell relevant to the global energy filter.

## Actual block compression

Use the complete fixed scaled child window and normalized physical projection of [scaled exterior interaction](binary-scaled-exterior-interaction.md). Its ceiling lies above the whole window in (1) with a fixed additional buffer. It retains all its child states and angular degrees. The exterior onset \(R_0\) is sufficiently large for this fixed ceiling and the geometric form estimates, and does not increase merely because \(d_h\) is small.

In an interior binary annulus of radius \(R\), write the actual local physical splitting as

$$
\overline H_h=
\begin{pmatrix}K_h+E&C^*\\ C&D\end{pmatrix},
\qquad
N_0=(K_h+1)\oplus D .
\tag{8}
$$

The complete complementary \(D\) has a fixed spectral margin above \(\operatorname{supp}\chi_h\). It includes both the fast complement and the omitted high child states. The uniform child graph, cutoff Gram bounds, and actual block estimates give

$$
\begin{aligned}
\|(K_h+1)^{-1/2}E(K_h+1)^{-1/2}\|
&\le Ch^2R^{-2},\\
\|D^{-1/2}C(K_h+1)^{-1/2}\|
&\le ChR^{-1},
\end{aligned}
\tag{9}
$$

with the common-form equivalence \(N_0\asymp \overline H_h+c_*\). The complementary high-child margin is fixed by the chosen complete ceiling, rather than by the minimum spacing of the retained child levels.

Take the projected clock

$$
T_{\rm loc}
=\mathcal I T_{K,h}\mathcal I^*+QT_{{\rm can},h}Q,
\qquad
T_{{\rm can},h}
=\frac12\bigl(y\cdot b_h(p_{\rm lab})+b_h(p_{\rm lab})\cdot y\bigr).
\tag{10}
$$

The physical covariant inclusion, frame connection, and laboratory boost are transformed together. The finite common-form commutator calculation of the quadratic-clock note gives

$$
\frac ih[\overline H_h,T_{\rm loc}]-1
=
\begin{pmatrix}
-g_h^2+E_T&C_T^*\\
C_T&D_T-1
\end{pmatrix},
\tag{11}
$$

where

$$
\begin{aligned}
\|(K_h+1)^{-1/2}E_T(K_h+1)^{-1/2}\|
&\le C(d_h)h^2R^{-2},\\
\|D^{-1/2}C_T(K_h+1)^{-1/2}\|
&\le C(d_h)hR^{-1},\\
\|D^{-1/2}(D_T-1)D^{-1/2}\|
&\le C(d_h).
\end{aligned}
\tag{12}
$$

Here and below \(C(d_h)\le C(1+d_h^{-1})^M\), with a fixed finite \(M\) at each displayed finite collection of estimates. These losses come from (2) and (6). External differentiation retains the contracted charge cancellation and its radial powers; no derivative of the child quartic potential or inverse child-level spacing is inserted. The high-child cutoff derivatives are covered by the complete-window exponential bound.

The local smooth spectral calculus of (8)–(9), with its actual right and left spectral margins, gives

$$
\|(K_h+1)^{1/2}P\chi_h(\overline H_h)\|\le C(d_h),
\qquad
\|D^{1/2}Q\chi_h(\overline H_h)\|
\le C(d_h)hR^{-1}.
\tag{13}
$$

For the second estimate use the \(Q\)-row resolvent identity and \(\chi_h(D)=0\). The resolvents map between the common form and its dual. The almost-analytic integral needs only finitely many derivatives from (2). It applies to arbitrary bounded-energy input; no captured-source hypothesis is used.

The off-shell momentum term is best kept as a square. In the full free retained realization (7), the block resolvent identity gives

$$
\|g_hP\chi_h(\overline H_h)\|
\le C(d_h)hR^{-1}.
\tag{14}
$$

Indeed \(P\chi_h(\overline H_h)P-\chi_h(K_h)\) contains either one \(E\) insertion or two mixed insertions and is \(O(C(d_h)h^2R^{-2})\); \(P\chi_h(\overline H_h)Q\) has one mixed insertion and is \(O(C(d_h)hR^{-1})\). Multiplication by \(g_h\) kills the unperturbed term exactly. The actual Dirichlet correction to this statement is retained in the next section.

Thus the double-compressed momentum defect is

$$
-\chi_hP g_h^2P\chi_h
=-(g_hP\chi_h)^*(g_hP\chi_h).
\tag{15}
$$

The other three blocks in (11) use (12)–(13). Their \(PP\), mixed, and \(QQ\) bounds are respectively \(h^2R^{-2}\), \((hR^{-1})(hR^{-1})\), and \((hR^{-1})^2\), with the polynomial factors already stated. Therefore the actual central annular compression obeys

$$
\boxed{
\|\mathcal V_{h,R}^{\rm bulk}\|
\le C(d_h)h^2R^{-2},
}
\tag{16}
$$

up to the finite-order, weighted localization tails retained below. In particular the complete \(Q\) block has not been removed.

## Dirichlet remainder

Equation (7) is not asserted for an unmodified momentum operator on a Dirichlet domain. Let \(J\) be zero extension from the actual exterior retained domain, and compare its exact Dirichlet and full free spectral functions. On a child energy \(\lambda\), put

$$
\Delta_\lambda
=J\chi_h(K_{\lambda,D})
-\chi_h(K_{\lambda,0})J.
\tag{17}
$$

For \(\lambda\le E_{\max}\), write the scalar spectral function as
\(F_\lambda(s)=\chi_h(\lambda+s^2/2)\), which is even. The cosine-wave calculus for the Dirichlet and full Laplacians gives the actual domain comparison. At wave time \(\tau\), the difference can connect only points whose two distances from the boundary have sum at most \(h|\tau|\). Both cosine groups have norm at most one. Fourier moments of \(F_\lambda\), uniformly over the retained \(\lambda\), therefore give, for each prescribed integer \(N\),

$$
\|\rho^N\Delta_\lambda\rho^N\|
\le C_{N,R_0}(1+d_h^{-1})^{M_N}.
\tag{18}
$$

One can obtain (18) by sandwiching the wave difference in boundary-distance strips of width \(h|\tau|\), whose radius is at most \(C(R_0+h|\tau|)\), and then integrating their operator norms. A finite number of derivatives of \(F_\lambda\) bounds the required Fourier moment; each derivative is controlled by (2) on a fixed energy range. For \(\lambda>\sup\operatorname{supp}\chi_h\), both spectral functions vanish since the kinetic Dirichlet operator is nonnegative.

The kernel of \(g_h(hD)\) has a low-momentum length scale \(h/\sqrt{d_h}\), and a fixed high-momentum transition. Its finite weighted convolution norms also cost only powers of \(1+d_h^{-1}\). As the full free product vanishes exactly,

$$
g_h(hD)J\chi_h(K_{\lambda,D})
=g_h(hD)\Delta_\lambda.
\tag{19}
$$

This is the actual boundary remainder. Its double compression is again the negative square in (15), with \(g_hP\chi_h\) replaced by the expression in (19). Equation (18) controls it with any fixed two-sided spatial weight.

On an annulus a distance comparable with \(R\) from the inner boundary, the wave integral in (17) starts at \(|\tau|\ge cR/h\). Increasing its finite Fourier order gives

$$
C_{N,P}h^N(1+d_h^{-1})^{M_{N,P}}R^{-P}
\tag{20}
$$

in the required norm and fixed energy-weighted graph, for prescribed finite \(N,P\). Local annular Dirichlet comparisons have the same estimate between separated interior collars. The fixed first collar is retained in the compact part of the clock defect. No normal momentum is commuted through the Dirichlet boundary.

## Global geometry

Use the invariant exterior radius \(\widetilde r\asymp\rho\), equal to the center radius on the physical column support, from [global exterior Feshbach reduction](global-exterior-feshbach.md). On every binary end choose nested conic cutoffs equal to one near that complete support. Their normal transitions lie outside it. The clock is cut off near the fixed inner boundary before zero extension.

All binary ends are included. The principal channel clock consequently cancels the identity on every energetically admitted end, rather than only on the original outgoing packet. There are three remaining geometric contributions.

The fixed radial onset is compact. Its commutator, and the term \(-1\) in the region where the clock is zero, have a bounded energy-compressed form by the actual global cutoff estimate of [quadratic clock comparison](binary-quadratic-clock-comparison.md), equations (12)–(14). Smooth spectral locality below gives their weighted noncompact tails.

Conic, child, and fast transitions are chosen in regions with the actual growing local coercivity \(c\rho\). In the child transition, internal coercivity on \(\Pi_{>2}\) controls \(|B|\asymp r\); the fast complement retains its growing gap. The regular singleton scalar vacuum is absent in the original ordinary sector with third coordinate greater than four. The remaining regular and noncommuting pieces have the existing growing gap. These are the same physical pieces used in the complementary lower bound of the global exterior note. They cover the parts of infinity outside the admitted binary supports.

Here the decay of a globally bounded-energy vector can be proved without a global raw kinetic bound. Let \(\mathsf E_\Lambda\) be the full physical spectral projection below a fixed energy ceiling and let \(\eta_j\) be nested scalar cutoffs in such a forbidden annular region. Apply the actual scalar IMS identity and the local \(cR\) lower bound. Taking the operator norm over \(\operatorname{Ran}\mathsf E_\Lambda\) before passing to the next collar gives

$$
(cR-\Lambda)\|\eta_j\mathsf E_\Lambda\|^2
\le C h^2R^{-2}\|\eta_{j-1}\mathsf E_\Lambda\|^2,
\qquad
\|\eta_j\mathsf E_\Lambda\|
\le ChR^{-3/2}\|\eta_{j-1}\mathsf E_\Lambda\|.
\tag{21}
$$

The bounded-energy term is legitimate in this operator-norm form because
\(\eta_jH\mathsf E_\Lambda=\eta_j\mathsf E_\Lambda H\mathsf E_\Lambda\).
Keeping the localized form on the left gives its charge graph as well. The local kinetic identity adds only its already recorded finite radial loss, which is absorbed by increasing the number of collars. Consequently each prescribed finite weighted norm of the transition contribution is bounded after finitely many steps. The actual intrinsic slow/fast contraction in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md) is retained in the cutoff current; no longitudinal metric term is discarded.

Finally, use covariant chart definitions, including the connection, on any angular overlap. A partition \(\sum_a\eta_a^2=1\) inside an allowed end changes a common clock by

$$
\sum_a\eta_aT_{\rm loc}\eta_a-T_{\rm loc}
=\frac12\sum_a[\eta_a,[T_{\rm loc},\eta_a]].
\tag{22}
$$

The finite symbol calculus of the compact \(b_h\) makes (22) \(O(C(d_h)h^2r^{-1})\) in the relevant graph. Its normalized Hamiltonian commutator has size \(O(C(d_h)h^2r^{-2})\). Thus angular chart gluing has the same grade as (16). A change of frame is made in both the inclusion and the momentum connection; separate frame derivatives are not estimated as unrelated clock errors. Cluster transitions outside the column support are covered by (21).

This construction gives one symmetric properly supported physical clock \(T_h\). All transition terms remain in (3).

The endpoint interfaces are explicit: the local definition (10) gives \(T_{\rm loc}\mathcal I=\mathcal I T_{K,h}\) exactly on the future captured cones, and (5) agrees with the original \(T_K\) on the original source momentum plateau. The compact momentum field, the normalized projections and the properly supported chart construction also give

$$
\|T_h\rho^{-1}\|\le C(1+d_h^{-1})^M.
$$

Indeed \(T_{{\rm can},h}=y\cdot b_h(p)-(ih/2)\operatorname{div}b_h(p)\); commuting \(y\) across \(b_h(p)\) introduces only its bounded first momentum derivative, and \(r\asymp\rho\) on the end support. The finite gluing and compact-core pieces have the same weighted bound.

## Off-annulus decay

The global locality statement uses the actual self-adjoint physical supercharge:

$$
Q_h^2=H_h,\qquad
[Q_h,a]=O(h\|\nabla a\|_\infty)
\tag{23}
$$

for scalar Lipschitz \(a\). Its wave group \(e^{i\tau Q_h}\) therefore has propagation speed \(O(h)\), independently of the unbounded matrix potential. Write
\(\chi_h(H_h)=\widetilde\chi_h(Q_h)\), where
\(\widetilde\chi_h(q)=\chi_h(q^2)\).
On the fixed positive energy range, each required Fourier moment of \(\widetilde\chi_h\) costs a fixed finite power of \(1+d_h^{-1}\).

For separated physical annuli, finite propagation and Fourier tail integration give

$$
\|\eta_j\chi_h(H_h)\eta_k\|
\le C_N(1+d_h^{-1})^{M_N}
\left(\frac h{\operatorname{dist}(\operatorname{supp}\eta_j,
\operatorname{supp}\eta_k)}\right)^N .
\tag{24}
$$

Insert the energy-weighted function \(q\widetilde\chi_h(q)\) for the charge graph. The locally required kinetic graph follows from its local physical form identity with the finite radius loss retained. Thus (24) applies to the two filtered slots of (3). The properly supported clock kernel has the corresponding finite-order spatial tails from (6); the Hamiltonian itself is local.

The same argument controls the tails of compact onset and Dirichlet-collar terms. Equations (20)–(24) are quantitative finite-order bounds. No unweighted \(O(h^\infty)\) remainder is silently assigned a spatial moment.

## Weighted sum

Take one compact inner piece and a bounded-overlap dyadic partition of the physical exterior, with \(R_j\asymp2^jR_0\). On comparable far annuli the binary bulk contribution has the bound (16). The growing-gap transition terms have every required stronger finite-order bound from (21). The boundary and smooth-filter comparison terms have (20), and the noncomparable annuli have (24).

After multiplication by \(\rho^\theta\) in both slots, the bulk block is bounded by

$$
C(d_h)h^2R_j^{2\theta-2}.
\tag{25}
$$

It is uniformly bounded for the stated \(\theta<1\). Choose the finite orders in (20) and (24) larger than the two weight powers and the finite graph losses. The row and column sums of the remaining dyadic block norms then converge geometrically. The compact block is bounded with the same polynomial type of \(d_h^{-1}\) loss, and its noncompact tails are included by (24).

The operator-valued Schur sum proves

$$
\|\rho^\theta\mathcal V_h\rho^\theta\|
\le C_\theta(1+d_h^{-1})^{M_\theta}.
\tag{26}
$$

It uses suprema over the full retained child and angular spaces, not a sum of individual level estimates. Define \(B_{h,\theta}\) as the bounded extension in (26); this proves (4) on the physical Hilbert space.

## Scope

The new factor controls the whole compressed clock defect, including the off-shell momentum term, high-child and fast components, compact core, and geometric collar. In a pole-subtracted nonthreshold argument it can be combined with an actual weighted physical smoothing estimate. That separate estimate retains the core residence and its \(h\)-dependent resolvent constant.

Neither (4) nor the gap-dependent choice of clock gives a uniform \(T_KW^*\) graph bound as \(h\to0\). The polynomial in \(d_h^{-1}\), the physical smoothing constant, and any finite-time endpoint terms must all remain in such a conclusion.
