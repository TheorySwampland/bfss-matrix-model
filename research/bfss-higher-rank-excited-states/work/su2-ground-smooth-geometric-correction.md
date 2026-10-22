# SU(2) ground-smooth geometric correction

Date: 2026-10-22. Batch: 076. Status: an unfiltered weighted bound for the actual rank-two geometric generator, three generator derivatives of the complete ground space, and a bounded ground-annihilating correction with three relative Hamiltonian currents. The proof uses the actual fast complement and the known moments below \(5/2\); it does not assume a third physical spatial moment. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed operator

Let \(H=H_2=Q_\alpha^2\) be the original physical SU(2) Hamiltonian, let \(\rho=\langle X\rangle\), and let \(G\) be the self-adjoint generator of the complete rank-two balanced coordinate flow. This is the true flow of the field in [balanced chart](su2-balanced-chart.md), with its fixed inner and fast transition, rather than the generally nongroup parameter family. Put

$$
\Pi=\mathbf1_{\{0\}}(H),\qquad P=1-\Pi,\qquad
\mathcal D_s=\{u:\rho^su\in D(Q_\alpha)\}.
\tag{1}
$$

The charge graph does not depend on the choice of physical \(\alpha\). All ground vectors and every finite ground coordinate are retained. In particular no uniqueness or rotational type of the ground state is assumed.

The first result is the actual unfiltered estimate

$$
\boxed{
\|\rho^sGu\|
\le C_s\bigl(\|\rho^{s+1}Q_\alpha u\|+\|\rho^su\|\bigr),
\qquad s\in\mathbb R.
}
\tag{2}
$$

It is first an estimate on the physical smooth core. Whenever the right side is finite, \(u\in L^2\), and the displayed differential image is in \(L^2\), its extension is the complete-flow realization of \(G\). No spectral factor, ground projection, or eigenvector equation is used in (2).

For the entire ground space the consequences are

$$
\boxed{
\begin{aligned}
G\Pi &: \ker H\longrightarrow\mathcal D_s,
&&s<\frac52,\\
G^2\Pi,\ G^3\Pi &: \ker H\longrightarrow\mathcal D_s,
&&s<\frac32.
\end{aligned}
}
\tag{3}
$$

The constants are uniform on the ground-space unit ball. Negative \(s\) are included; the positive ranges in (3) are the useful ones.

## Annular charge estimate

Use a finite padded version of the actual rank-two scalar channel cover, completed by the original compact and coercive pieces. On an exterior annulus \(r\asymp R\), with \(\rho\asymp r\) on the channel support, set

$$
\tau u=Jf+g,\qquad f=J^*\tau u,\qquad
g=(1-JJ^*)\tau u,\qquad S^2=-\frac12\Delta_x .
\tag{4}
$$

The exact density, intrinsic frame, physical gauge reconstruction, and compact fast profile are included in \(J\). The complement is the full fast complement. It is formed before any finite spectral restriction.

The raw absorption in [homogeneous extraction](su3-homogeneous-extraction.md), equations (7)–(10), and its explicit coercive-collar refinement in [fixed-rank extraction](fixed-rank-homogeneous-extraction.md), equations (9), (12)–(14), apply at rank two with the free retained charge. Before any use of Hardy they give

$$
\begin{aligned}
\|Sf\|+\|Q_\alpha g\|
&\le C\,a_R(u),\\
\|g\|&\le C R^{-1/2}a_R(u),\\
a_R(u)&=\|\eta_RQ_\alpha u\|+R^{-1}\|\eta_Ru\|.
\end{aligned}
\tag{5}
$$

Here \(\eta_R\) is one fixed enlargement with bounded overlap. For clarity, the two inequalities that are absorbed are
\[
\|Sf\|\le C a_R(u)+\varepsilon\|Q_\alpha g\|,
\qquad
\|Q_\alpha g\|\le C(a_R(u)+\|Sf\|).
\]
The first uses the actual adjoint charge block \(Ug=O(R^{-3/2})Q_\alpha g+O(R^{-1})g\); the second follows from \(Q_\alpha g=Q_\alpha(\tau u)-Q_\alpha Jf\). Increasing the fixed exterior onset makes \(\varepsilon\) small.

Fixed-width cutoff derivatives are retained. Their support has \(V_4\ge cR^2\), and the nested-collar estimate bounds the associated charge source by \(C a_R(u)\). Thus (5) does not replace every physical derivative by \(O(R^{-1})\).

The physical kinetic estimate, with its actual linear Yukawa loss, is

$$
\|\nabla g\|
\le C\bigl(\|Q_\alpha g\|+R^{1/2}\|g\|\bigr)
\le C a_R(u).
\tag{6}
$$

Since the complete field and its divergence have sizes \(O(R)\) and \(O(1)\), respectively, (6) implies

$$
\|Gg\|\le C R\,a_R(u).
\tag{7}
$$

This is where the full-fast gap pays the ordinary kinetic loss. Applying the ordinary kinetic inequality directly to \(\tau u\) would instead leave an unnecessary \(R^{3/2}\|\tau u\|\) term.

On the retained component, the exact rank-two section calculation in [geometric generator bridge](su3-geometric-recursive-generator-bridge.md), equations (10)–(11), has no child term:

$$
GJf=J a_xf+K_Jf,\qquad
a_x=\frac12(x\cdot p_x+p_x\cdot x),\qquad
\|K_Jf\|\le C\|f\|.
\tag{8}
$$

Equation (8) retains the covariant frame and physical half-density. The Gaussian Euler derivative cancels the balanced fast dilation exactly. Derivatives of the compact fast profile have the established rapidly decreasing Gaussian bra bound. The fixed inner collar is included in \(K_J\). In the rank-two principal-axis tube the global field equals the product field on the chosen extracting plateau; its transition is treated by the separate coercive piece.

On the annulus,
\[
\|a_xf\|\le C(R\|Sf\|+\|f\|).
\]
Equations (5), (7), and (8) therefore give

$$
\|G(\tau u)\|
\le C\bigl(R\|\eta_RQ_\alpha u\|+\|\eta_Ru\|\bigr).
\tag{9}
$$

On the coercive piece, ordinary kinetic coercivity and the same nested cutoffs give (9) directly. The compact piece follows from ordinary local ellipticity and bounded coefficients of \(G\). For the finite squared cover one has the exact first-order identity \(G=\sum_a\tau_aG\tau_a\). Its cutoff derivatives cancel by \(\sum_a\tau_a^2=1\).

Multiply (9) by \(R^s\), sum its square over a dyadic partition, and use the bounded overlap. The extra radial current satisfies \([G,\beta_R]=O(1)\) on its annulus, whereas \([Q_\alpha,\beta_R]=O(R^{-1})\). These are precisely the mass terms already present on the right of (9). This proves (2) for every fixed real \(s\).

For its domain assertion, first remove bounded radial cutoffs. The \(G\)-commutator of such a cutoff is uniformly bounded on its escaping annulus, so both the vector and its displayed \(G\) image converge in the complete-flow graph. Local smooth approximation and averaging over the compact gauge group supply the physical core. This also justifies (2) for the weighted graph vectors used below.

## Ground derivative

Write the actual differential commutators, without factors of \(i\), as

$$
Q_0=Q_\alpha,\qquad Q_j=[Q_{j-1},G],\qquad j=1,2,3.
\tag{10}
$$

The first two are the true-flow charge currents of [balanced flow regularity](su4-balanced-flow-regularity.md). The third is the rank-two base case of [positive reference derivative](su3-positive-reference-derivative-resolvent.md), equations (8)–(14), before the separate penalty calculation. Each satisfies \(Q_j:D(Q_\alpha)\to L^2\). Its first-order differential coefficient is bounded. Conjugating by \(\rho^s\) therefore adds only the multiplication coefficient \(O_s(\rho^{-1})\), giving the actual weighted bound

$$
\|\rho^sQ_ju\|
\le C_{j,s}\bigl(\|\rho^sQ_\alpha u\|+\|\rho^su\|\bigr),
\qquad j=1,2,3.
\tag{11}
$$

This argument uses the bounded principal coefficients of the literal differential currents. It does not assert that every graph-bounded operator preserves polynomial weights.

Let \(\phi\in\ker H\). The accepted [ground moment](zero-mode-moment.md) gives \(\rho^s\phi\in L^2\) for every \(s<5/2\), and \(Q_\alpha\phi=0\) for every \(\alpha\). The scalar charge product rule puts \(\phi\) in \(\mathcal D_s\) for these \(s\).

Applying (2) directly to \(\phi\), the first term on its right vanishes. Hence \(G\phi\) has the same Hilbert moments. The distribution identity

$$
Q_\alpha G\phi=Q_1\phi
\tag{12}
$$

and (11) give the same charge moments. Closedness of the maximal physical charge identifies (12) with its operator-domain action. Thus \(G\phi\in\mathcal D_s\) for every \(s<5/2\).

Apply (2) again to \(G\phi\). This consumes one of its charge weights, so \(G^2\phi\in L^2_s\) for \(s<3/2\). The exact reordered identity is

$$
Q_\alpha G^2\phi
=2Q_1G\phi-Q_2\phi.
\tag{13}
$$

Both terms on the right have Hilbert moments \(s<5/2\), by (11) and the result for \(G\phi\). Consequently \(G^2\phi\in\mathcal D_s\) for \(s<3/2\), while its charge image separately has all moments below \(5/2\).

A third use of (2), now exploiting that stronger charge-image statement, gives \(G^3\phi\in L^2_s\) for \(s<3/2\). Finally

$$
Q_\alpha G^3\phi
=3Q_1G^2\phi-3Q_2G\phi+Q_3\phi
\tag{14}
$$

has moments \(s<3/2\). This proves (3). The reordered identities (13)–(14) are distribution identities between actual first-order differential operators; all their right sides have just been put in the claimed weighted Hilbert spaces. They therefore do not presume a domain for an intermediate expression such as \(GQ_1\phi\).

The complete ground space is finite dimensional by the accepted zero-energy core construction. Equivalently the ground moment bounds and the closed graph argument already give uniform constants on its unit ball. This makes every map in (3) bounded.

## Ground-annihilating generator

Choose an orthonormal ground basis \(\Phi:\mathbb C^m\to\ker H\), and set

$$
V=G\Phi,\qquad A_0=\Phi^*G\Phi,\qquad v=PG\Phi.
\tag{15}
$$

The exact correction and corrected operator are

$$
\begin{aligned}
K&=-V\Phi^*-\Phi V^*+\Phi A_0\Phi^*,\\
G^0&=G+K=PGP.
\end{aligned}
\tag{16}
$$

The last equality is the closed operator identity on \(D(G)\). In particular \(G^0\) is self-adjoint on that domain, strongly reduces \(P\), and is zero on the complete ground space. The correction is bounded, self-adjoint, and finite rank.

The result \(\Phi\mathbb C^m\subset D(G^3)\) implies

$$
\boxed{K\in C^2(G)\quad\text{in operator norm}.}
\tag{17}
$$

Indeed every first or second orbit derivative of the finite sum in (16) contains only \(G^j\Phi\) with \(j\le3\). Equation (3) also places all these vectors in the physical charge graph and in \(L^2_{1+\epsilon}\) for any fixed \(0<\epsilon<1/2\). These stronger placements are needed for the relative current below.

The original \(H\), its coupling, and its complete physical domain have not been altered. Equation (16) changes the conjugate operator only. It is not a penalty Hamiltonian or a shifted ground eigenvalue.

## Relative geometric form

Define on the physical core

$$
\|u\|_{\mathcal E}^2
=\|Q_\alpha u\|^2+\|\rho^{-1}u\|^2,
\qquad
C_j=\operatorname{ad}_{iG}^{\,j}H,\quad j=1,2,3,
\tag{18}
$$

with the convention \(C_1=i[H,G]\). Here \(\mathcal E\) denotes the completion in the displayed norm. The actual rank-two geometric calculation gives

$$
\boxed{|C_j[u,w]|\le C_j'\|u\|_{\mathcal E}\|w\|_{\mathcal E},
\qquad j=1,2,3.}
\tag{19}
$$

The inverse-square mass in (18) is essential. To see why it suffices, use the exact inner expression from [global balanced form](su2-global-balanced-form.md), equations (18)–(22):
\[
H=T_C+H_{\mathrm f}+V_4(Y)+V_F(Y)+E_{\mathrm{met}},
\qquad H_{\mathrm f}\ge0.
\]
Its metric remainder is bounded by \(C r^{-2}\) times the horizontal center kinetic form plus an inverse-square mass. The fast quartic term is nonnegative. Let \(P_{\mathrm f}\) be the uncut frozen fast-vacuum projection in this calculation and \(Q_{\mathrm f}=1-P_{\mathrm f}\). This projection is used only to estimate the fiber quadratic form; it does not replace the actual compact channel embedding in (4).

The linear fast Yukawa term has zero vacuum diagonal, by the even fast vacuum and the linear fast coordinate. The oscillator moments and the full oscillator gap imply

$$
\begin{aligned}
P_{\mathrm f}V_F(Y)P_{\mathrm f}&=0,\\
\|V_F(Y)P_{\mathrm f}\|&\le Cr^{-1/2},\\
\|Q_{\mathrm f}u\|&\le Cr^{-1/2}\|H_{\mathrm f}^{1/2}u\|.
\end{aligned}
\tag{20}
$$

The oscillator inequality also gives
\(\|YQ_{\mathrm f}u\|\le Cr^{-1}\|H_{\mathrm f}^{1/2}u\|\).
Separating the vacuum-complement and complement-complement pairings therefore yields

$$
|\langle u,V_F(Y)u\rangle|
\le\varepsilon\langle u,H_{\mathrm f}u\rangle
+C_\varepsilon\|r^{-1}u\|^2
+\frac{C}{r^{3/2}}\langle u,H_{\mathrm f}u\rangle.
\tag{21}
$$

For a sufficiently large fixed onset the last term is absorbed. Thus the actual inner physical form controls \(T_C+H_{\mathrm f}+V_4(Y)\) modulo \(Cr^{-2}\). The real balanced flow scales these three principal terms by \(e^{-2t}\), \(e^t\), and \(e^{-2t}\), respectively, while it scales \(V_F(Y)\) by \(e^{-t/2}\). The first three Lie derivatives of the exact metric remainder keep its same inverse-square coefficient class. This proves (19) on the inner plateau.

The true-flow correction to this plateau has only compact or fixed-fast coercive support at rank two. Its required differentiated coefficients are bounded by the explicit finite Euler-jet calculation in the cited flow notes. On the noncompact coercive support, \(V_4\ge c\rho^2\), so the separate kinetic and potential form controls each differentiated term once the exterior onset is large. Compact terms are controlled by the physical graph and \(\rho^{-1}\). In the physical IMS assembly, a bounded-gradient fast-cutoff error is supported in that same coercive region; outside a larger compact set it is an arbitrarily small fraction of its positive local form. The remaining compact error is \(C\|\rho^{-1}u\|^2\). Absorbing the former proves the global bound (19).

This deduction concerns the first three derivatives of the true flow. It does not identify the blended analytic family with a group. On the exact plateau the two agree to every order used here; every difference is handled on the stated coercive or compact transition.

## Corrected relative current

The flow of \(G\) is locally bounded on \(\mathcal E\). Indeed (19) for \(j=1\) controls the derivative of the charge form, and \(|V\cdot\nabla\rho^{-2}|\le C\rho^{-2}\) controls the other term in (18). Gronwall and closure give the assertion.

Every vector \(G^j\Phi\), \(j\le3\), belongs to \(\mathcal E\) and defines a bounded functional on \(\mathcal E\), because its first spatial moment is finite:
\[
|\langle G^j\phi,u\rangle|
\le\|\rho G^j\phi\|\,\|\rho^{-1}u\|.
\]
Consequently \(K\) and its first two \(G\)-orbit derivatives are bounded on \(\mathcal E\) and its dual. The ordinary bounded-perturbation Duhamel expansion on these spaces transfers (19) to the actual corrected flow and gives

$$
\operatorname{ad}_{iG^0}^{\,j}H
\in\mathcal B(\mathcal E,\mathcal E^*),
\qquad j=1,2,3.
\tag{22}
$$

One may equivalently obtain (22) by expanding the three commutators: every new term is a composition of a form \(C_j:\mathcal E\to\mathcal E^*\) with one of the bounded operators \(K\), \([G,K]\), or \([G,[G,K]]\) on the appropriate endpoint. The actual corrected group preserves \(\mathcal E\), so these core formulas extend by Duhamel. Its second current has a locally Lipschitz orbit in this form norm.

The established ground-shift Hardy inequality gives
\[
\|\rho^{-1}u\|\le C\|Q_\alpha u\|,\qquad u\in PD(Q_\alpha).
\]
The projection \(P\) is bounded on \(\mathcal E\), and it commutes with \(G^0\). Restricting (22) therefore proves the homogeneous estimates

$$
\boxed{
\left|\operatorname{ad}_{iG^0}^{\,j}H[u,w]\right|
\le C_j\|H^{1/2}u\|\,\|H^{1/2}w\|,
\quad u,w\in PD(H^{1/2}),\quad j=1,2,3.
}
\tag{23}
$$

For example the exact first two corrected forms are

$$
\begin{aligned}
C_1^0&=PC_1P,\\
C_2^0&=PC_2P+Hvv^*+vv^*H
\qquad\text{on }P.
\end{aligned}
\tag{24}
$$

The signs in (24) use \(C_1=i[H,G]\). The finite-rank terms are not omitted. Their placements in (23) follow from the actual ground derivatives, rather than from treating the ground projection as a compactly supported multiplier.

If \(E_\lambda=\mathbf1_{[a\lambda,b\lambda]}(H)\), with fixed \(0<a<b<\infty\), then (23) gives the concrete normalization

$$
\boxed{
\|E_\lambda\,\operatorname{ad}_{iG^0}^{\,j}H\,E_\lambda\|
\le C_{j,b}\lambda,\qquad j=1,2,3.
}
\tag{25}
$$

Thus the localized first three current constants of \(H/\lambda\) remain bounded for this fixed corrected rank-two conjugate. This removes the persistent rank-two ground contribution from a future product current. It does not by itself transfer (25) to a parent operator with a complete SU(3) child, prove a weighted positive-boundary resolvent-square estimate for that parent, or assign a small-energy growth rate to the unchanged penalty reference.
