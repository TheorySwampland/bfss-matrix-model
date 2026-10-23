# SU(3) coherence mass interface

Date: 2026-10-23. Batch: 086. The actual binary-to-regular mixed coherence block has asymptotic Hilbert norm one half on a neutral inner oscillator excitation. Its complete energy-normalized graph size is of order \(\sqrt{p/R}\) for \(1\le p\le R\). The reverse row and the nested-vacuum part have the smaller known section-transition bound. The positive retained coherence form, rather than a vacuum-error estimate, controls the unsuppressed term. These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The exact row lift is [physical partition Feshbach assembly](su4-physical-partition-feshbach.md), specialized here to SU(3). The partition is the actual [numerical physical cover](su3-numerical-physical-cover.md). The other inputs are [numerical retained graph](su3-numerical-retained-graph.md), [numerical regular charge graph](su3-numerical-regular-charge-graph.md), [overlap transition](su3-overlap-transition.md), [numerical overlap extraction](su3-numerical-overlap-extraction.md), and the physical inner specialization of [fixed-rank complement and Schur form](fixed-rank-complement-schur.md). No batch-085 coefficient is recalculated.

## Exact physical row

Write \(W_\chi u=(\chi_a u)_a\), with the original real physical squared partition, including its core and coercive rows. Let

\[
\Pi=W_\chi W_\chi^*,\qquad
P=\operatorname{diag}P_a,\qquad Q=1-P,\qquad
G=P\Pi P,\qquad E=Q(1-\Pi)P=-Q\Pi P.
\tag{1}
\]

The binary projection \(P_b=J_bJ_b^*\) retains the complete physical SU(2) child. The regular projection \(P_r=J_rJ_r^*\) extracts all three root fast factors and retains the complete Cartan Clifford module. The core and coercive choices are \(P_c=1\) and \(P_e=0\).

In common physical coordinates, the exact row entry is

\[
\boxed{E_{da}=-Q_d M_{\chi_d\chi_a}P_a.}
\tag{2}
\]

Exact coordinate, positive half-density, and Clifford transport are included when different chart coordinates are used. The physical multiplier in (2) stays inside \(Q_d\). In particular, the cover denominator depends on fast variables. Neither \(-M_{\chi_d\chi_a}Q_dP_a\) nor the vanishing of the diagonal row follows from (2). In fact \(E_{aa}=-Q_aM_{\chi_a^2}P_a\) is an actual multiplier commutator. Core output rows and coercive input columns vanish for the stated projection choices.

## Complete graph bound

Fix a padded common annular overlap, using outer radius \(R<r_b<2R\), and let \(\delta R\) be a lower bound for every regular root gap there. The actual ordinary overlap permits the fixed choice \(\delta=2^{-16}\), with harmless further padding if necessary. Increase the fixed geometric onset to include the graph and overlap onsets of the cited notes. Both the binary and regular physical embeddings then obey

\[
\|J_a\|_{\mathcal V_a\to\mathcal V_o},\quad
\|J_a^*\|_{\mathcal V_o\to\mathcal V_a}\le2,
\qquad
\|Q_a\|_{\mathcal V_o\to\mathcal V_o}\le5,
\tag{3}
\]

where \(\|v\|_{\mathcal V_o}^2=\|v\|^2+q_{H_3}[v]\). The retained forms are \(k_b=H_2+T_9\) and \(k_r=T_{18}\), with the actual local minimal form domains. All child energies and all macro momenta remain in these forms.

The global four-row partition has collective gradient bound \(2^{62}\). Consequently \(h=\chi_r\chi_b\) satisfies \(\|h\|_\infty\le1/2\), \(\|Dh\|_\infty\le2^{62}\), and the physical charge product rule gives

\[
\|M_h\|_{\mathcal V_o\to\mathcal V_o}\le2^{63}.
\tag{4}
\]

This includes the actual potential and fixed-fast cutoffs; their derivatives have not been assigned an inverse-radius factor. The padded support places \(hJ_af\) in the target chart's minimal form domain. Projection then preserves that domain by (3).

Use the actual gaps \(q_{H_3}[Q_rv]\ge\delta R\|Q_rv\|^2/4\) and \(q_{H_3}[Q_bv]\ge R\|Q_bv\|^2/4\). Equations (3)--(4) give, with a convenient common constant,

\[
\boxed{\begin{aligned}
\|E_{rb}J_bf\|&\le2^{70}(\delta R)^{-1/2}\|f\|_{\mathcal V_b},\\
\|E_{br}J_rg\|&\le2^{70}R^{-1/2}\|g\|_{\mathcal V_r},\\
\|E_{da}J_af\|_{\mathcal V_o}&\le2^{67}\|f\|_{\mathcal V_a},\qquad (d,a)=(r,b),(b,r).
\end{aligned}}
\tag{5}
\]

The rounded constants dominate \(2\cdot5\cdot2^{63}\cdot2\) in the first two rows and \(5\cdot2^{63}\cdot2\) in the last. These are graph-to-Hilbert and graph-to-graph statements for the entire physical overlap, with the original multiplier and every child component retained.

For \(p=1+M\ge1\), put

\[
\|f\|_{a,p}^2=\|f\|^2+p^{-1}k_a[f].
\tag{6}
\]

Then \(\|f\|_{\mathcal V_a}\le\sqrt p\|f\|_{a,p}\), and in particular

\[
\boxed{\|E_{rb}J_b\|_{\mathcal V_{b,p}\to L^2}
\le2^{70}\delta^{-1/2}\sqrt{p/R}.}
\tag{7}
\]

No spectral calculus of a first-order minimal charge is required to define (6). Its positive graph operator is the one associated with the retained closed form.

## Inner complement and vacuum leg

On the comparable part of the overlap the full child has an actual separated inner SU(2) chart. Write its cut scalar embedding as \(J_2\), and set \(P_2=J_2J_2^*\), \(Q_2=1-P_2\). These are an auxiliary decomposition of the complete retained child, not a replacement for it. Use a padded inner chart and a smooth child cutoff \(\eta\) equal to one on the child projection of \(\operatorname{supp}(hJ_b)\). Its fixed-width fast collar and homogeneous slow collar have bounded charge commutators. Then the following decomposition is exact:

\[
E_{rb}J_bf
=-Q_rhJ_bJ_2J_2^*\eta f
\; -Q_rhJ_bQ_2\eta f.
\tag{8}
\]

The second term is the actual inner-complement interface. It is not removed. The fixed-rank complement theorem specialized to the physical SU(2) child, with its complete macro spectator, gives on this padded separated support

\[
\|Q_2\eta f\|
\le C_\delta R^{-1/2}\|f\|_{\mathcal V_b}.
\tag{9}
\]

Indeed its closed complementary form has a gap \(c_\delta R\), and \(Q_2\eta\) is bounded on the complete child-plus-macro graph. Thus (9) uses the actual inner fast gap. It does not assert a gap for the entire coarse child or for the complement of one child eigenstate. Equation (5) supplies a separately numerical bound without needing to evaluate the constant in (9).

For the first term in (8), let \(J_n=J_bJ_2\) and identify its scalar coefficients with those of \(J_r\) using the exact physical transition. The accepted embedding estimate is

\[
\|(J_r-J_n)g\|
\le C_\delta\bigl(R^{-3/2}\|g\|+R^{-2}\|\nabla g\|\bigr).
\tag{10}
\]

It includes the true normal coordinates, density, phase, and full Clifford action. It is a slow graph estimate, with no unrestricted Hilbert near-vacuum assertion.

The original multiplier can also be treated on these known scalar kernels. If \(h_0\) is its value on the common commuting base, the physical placement estimate gives

\[
\|hJ_rg-J_r(h_0g)\|
+\|hJ_ng-J_n(h_0g)\|
\le C_\delta R^{-3}\|g\|.
\tag{11}
\]

Here (11) concerns the known nested or direct scalar section. On the ordinary overlap the scalar placement error is \(O(d_r^2/R^2)\), and its second Gaussian moment is \(O_\delta(R^{-1})\). The change between the two commuting bases is \(O_\delta(|(Z,Y)|^2/R)\); multiplying by the \(O_\delta(R^{-1})\) derivative of \(h_0\) gives the same order. On the exceptional potential plateau, \(Q(X)\ge\zeta/4\) forces a fixed positive normal distance: the elementary bound \(\kappa(A+n)\le2|A||n|+|n|^2\) suffices. The sixth Gaussian moment makes this exceptional scalar-kernel tail \(O_\delta(R^{-3})\); fixed fast collars have the same bound. These moment arguments extend to the fixed polynomial oscillator state used below. No estimate of the normal moment of an unknown child input is used.

Since \(Q_bJ_n=0\) and \(Q_rJ_r=0\), (10)--(11) prove

\[
\boxed{\begin{aligned}
\|Q_bhJ_rg\|+\|Q_rhJ_ng\|
&\le C_\delta\bigl(R^{-3/2}\|g\|+R^{-2}\|\nabla g\|\bigr),\\
\|Q_r\chi_r^2J_rg\|&\le C_\delta R^{-3}\|g\|.
\end{aligned}}
\tag{12}
\]

In particular the reverse binary-output row is \(O_\delta(R^{-3/2})\) from the complete regular energy-normalized graph when \(p\le R\). The forward regular-output row contains the second term in (8), whose larger scale is (7). There is no corresponding claim that the complete binary diagonal commutator has the last rate in (12).

## Actual saturating family

Choose a commuting overlap shape for which the cover's close-pair switch has value \(1/2\). The two outer root switches are one. The definitions of the actual cover then give

\[
\phi_b=\phi_r=\tfrac12,
\qquad \chi_b=\chi_r=2^{-1/2},
\qquad h=\tfrac12,
\qquad \chi_e=0.
\tag{13}
\]

The core weight is zero at sufficiently large radius. The inner separation is a fixed positive fraction of \(R\). Place a normalized smooth slow packet of width \(\sqrt R\) around the scaled shape, with support in its strict annular and angular margins.

In the sixteen real inner normal coordinates \(Z\), let \(g_\omega\Omega\) be the actual uncut scalar root vacuum, with \(\omega\asymp R\). Its radial two-boson excitation is

\[
e_\omega(Z)
=\frac{\omega|Z|^2-8}{\sqrt8}\,g_\omega(Z)\Omega.
\tag{14}
\]

The squared Gaussian has \(\mathbb E(\omega|Z|^2)=8\) and variance eight, so (14) is normalized and orthogonal to the vacuum. It is neutral under the root torus, even, and covariant under the actual normal-frame action. Apply the original fixed smooth inner fast cut, project exactly off its normalized cut vacuum, and normalize again. The difference from (14), with the finite derivatives needed for the charge form, is exponentially small. Gauge reconstruction and the finite Weyl identification give an actual physical child coefficient; all retained slow Clifford factors remain present. A required rotational scalar restriction can be imposed on the slow packet since the radial excitation itself is invariant.

Call the resulting complete binary coefficient \(f_R\). Its compact slow support and strict fast cut place it in the actual minimal graph. It satisfies

\[
\|f_R\|=1,\qquad J_2^*f_R=0,\qquad
c_\delta R\le k_b[f_R]\le C_\delta R.
\tag{15}
\]

The lower bound is the actual inner complementary gap. For the upper bound, the inner oscillator energy is \(2\omega\); the slow packet derivative, section derivative, physical density and orbit terms have lower order, while every fixed polynomial oscillator moment is finite. Equivalently the fixed-rank physical reference graph comparison bounds the actual form by the same \(O(R)\) oscillator and slow graph. The outer lift remains a physical graph vector by (3).

The exact nested extraction annihilates it: \(J_n^*J_bf_R=0\). Applying the accepted numerical overlap extraction bound to the physical input \(J_bf_R\), whose charge norm is \(O_\delta(\sqrt R)\), gives

\[
\|J_r^*J_bf_R\|=O_\delta(R^{-3/2}).
\tag{16}
\]

The packet's relative shape variation is \(O(R^{-1/2})\). The physical weight placement and the known polynomial Gaussian moments consequently give \(\|(h-1/2)J_bf_R\|=o(1)\). Thus the actual original row satisfies

\[
\boxed{\|E_{rb}J_bf_R\|
=\|Q_rhJ_bf_R\|\longrightarrow\tfrac12.}
\tag{17}
\]

This is an actual interface family, with a complete child coefficient and the original cover weights. It is not a comparison-space counterexample. Equations (15)--(17) imply, uniformly for \(p\ge1\) and sufficiently large \(R\),

\[
\|E_{rb}J_b\|_{\mathcal V_{b,p}\to L^2}
\ge c_\delta\sqrt{\frac p{p+R}}.
\tag{18}
\]

Together with (7), this fixes the \(\sqrt{p/R}\) scale for \(1\le p\le R\). Form-energy control alone cannot replace it by the vacuum-transition scale \(R^{-3/2}\).

## Positive coherence form

Because \(\Pi\) and \(P\) are orthogonal projections on the actual row Hilbert space, their exact Gram identity is

\[
\boxed{E^*E=G-G^2\le1_P-G,\qquad
0\le G\le1_P,\qquad \|E\|\le\tfrac12.}
\tag{19}
\]

Every physical row cross Gram remains in this identity. The family above saturates the last bound asymptotically: on its single binary retained input, \(G\) tends to multiplication by \(1/2\), while the regular complementary output tends to \(-J_bf_R/2\).

For the auxiliary mass \(\gamma(1-\Pi)\), the retained diagonal form is exactly \(\gamma(1_P-G)\), and the mixed block is \(\gamma E\). If the single actual global complementary compression has lower bound \(D_f\ge a>M\), its resolvent at real \(E_0\le M\) obeys

\[
0\le\gamma^2E^*(D_f-E_0)^{-1}E
\le\frac{\gamma}{a-M}\,\gamma(1_P-G).
\tag{20}
\]

Thus the pure mass return is absorbed by the original positive coherence form when \(a-M>\gamma\). No polar inverse of \(G\), artificial near-commutation, or inner-child truncation is involved. Equation (20) does not separately estimate the charge--mass cross return; that term belongs to the complete global Schur calculation.

For an actual lifted source \(s_\chi\), put \(s_P=Ps_\chi\), \(s_Q=Qs_\chi\), and let \(b_{\rm ch}\) be the retained-to-complement charge-form block. The mixed coherence block stays in both the fast equation and the retained source reinjection:

\[
w=(D_f-z)^{-1}\bigl(s_Q-(b_{\rm ch}+\gamma E)f\bigr),
\qquad
s_{\rm eff}=s_P-(b_{\rm ch}^*+\gamma E^*)(D_f-z)^{-1}s_Q.
\tag{21}
\]

The same single global inverse acts on the complete source. For \(s_\chi=W_\chi s\), its norm and every source cross Gram remain those of the original physical source. A vanishing coercive input column of (2) does not remove the coercive component of \(s_Q\); likewise core sources remain in \(s_P\). All original cutoff, exceptional, and boundary-collar source columns stay in (21) whenever present. The complete global form and source treatment is [global fast return](su3-global-fast-return.md).

The local conclusion is the exact row (2), its complete graph map (5)--(7), the actual inner-complement term (8), and its sharp physical family (14)--(18). The large coarse-to-regular term belongs to the retained coherence principal. This note proves no global selected inverse or spectral exclusion.
