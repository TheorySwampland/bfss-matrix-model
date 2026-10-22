# SU(4) one-charge filtered fast bootstrap

Date: 2026-10-23. Batch: 080. Status: the actual filtered full-fast analysis gains three halves of a Hilbert weight and one charge-graph weight. The proof uses the supported physical field in the minimal compressed-charge domain and applies the existing one-power estimate to one fixed filtered charge image. No inverse on a charge cokernel is used. Consequently the complete-frame Gram and its kinetic normalization gain three powers and are compact at critical weight one. The earlier frame note remains unchanged. The unit [entry](../ENTRY.md) was read fully for this batch. These deductions await independent review.

## Original supported field

Use exactly the physical partition, full-fast projections and fixed filters of [complete low-energy frame](su4-complete-low-energy-frame.md). Write \(q=Q_4\), \(H=q^2\), and on an original padded exterior channel row put

$$
P_a=J_aJ_a^*,\qquad Q_a=1-P_a,\qquad
f_a=J_a^*\chi_a\psi(H)u,\qquad
g_a=Q_a\chi_a\psi(H)u.
\tag{1}
$$

The entire retained child remains in \(f_a\). The projection is taken before any finite child point restriction. The original \(\chi_a\) vanishes near every artificial boundary of the larger physical row. Projection preserves this minimal form domain: it does not change the retained coordinate, and the fast kernel of \(J_a\) is compactly supported strictly inside the padded fast tube. Thus \(g_a\) belongs to the actual minimal domain of the compressed charge
\[
C_a=Q_aqQ_a,
\qquad B_a=Q_aqJ_a.
\]
This is a closed compressed operator with its minimal domain, not a presumed self-adjoint Dirichlet charge. Its cokernel may be nonzero.

For the physical field (1), the charge product rule gives the exact identity

$$
\boxed{
C_ag_a
=Q_a\chi_aq\psi(H)u
-B_af_a
+Q_a[q,\chi_a]\psi(H)u.
}
\tag{2}
$$

Every original cutoff remains in this order. In particular the first term does not commute \(\chi_a\) through a spectral filter, and the last term is retained.

## Compressed-charge gap

On a padded annulus \(r_a\asymp R\), the actual full-fast form gap and extraction block satisfy
\[
\|q w\|^2\ge cR\|w\|^2,
\qquad
\|P_aqw\|\le C\bigl(R^{-3/2}\|qw\|+R^{-1}\|w\|\bigr),
\qquad Q_aw=w.
\]
These are the same complete-child blocks used in the original row construction. Since
\(\|qw\|^2=\|C_aw\|^2+\|P_aqw\|^2\), increasing the fixed exterior radius gives

$$
\boxed{
R^{1/2}\|w\|+\|w\|_{\mathcal D(q)}
\le C\|C_aw\|.
}
\tag{3}
$$

The equivalence with the minimal charge graph also proves closedness on that domain. No surjectivity or self-adjointness is inferred. The proof below uses (3) only for the actual field and its admitted scalar localizations; there is no application of an inverse to an arbitrary vector outside \(\operatorname{Ran}C_a\).

## One additional charge image

Choose one fixed larger smooth filter \(\psi_1\), equal to one on \(\operatorname{supp}\psi\). Then
\[
q\psi(H)=\psi_1(H)q\psi(H).
\]
The accepted one-power fast estimate in [resolvent current compression](su4-resolvent-current-compression.md), equation (2), applied in the same literal row order, gives

$$
\boxed{
Q_a\chi_aq\psi(H)
=\bigl(Q_a\chi_a\psi_1(H)\bigr)q\psi(H):
\mathcal H_b\longrightarrow\mathcal H_{b+1}.
}
\tag{4}
$$

Here \(q\psi(H)\) is a fixed smooth compact function of the physical charge and is bounded on every required weighted Hilbert space by the finite-propagation calculus already used in the frame construction. Equation (4) uses no homogeneous eigen-equation, threshold inverse or shrinking energy factor.

The original complete retained extraction is bounded into its weighted first graph. The actual off-diagonal charge block has
\[
\|B_af\|\le C\bigl(R^{-3/2}\|f\|_{\mathcal V_{K_a}}+R^{-1}\|f\|\bigr)
\]
on each annulus. Therefore
\[
B_af_a\in\mathcal H_{b+1},\qquad
\|B_af_a\|_{\mathcal H_{b+1}}
\le C_b\|u\|_{\mathcal H_b}.
\]
The differentiated annular or scalar weight factors in this first-order block have stronger powers. No ordinary kinetic bound on an unrestricted child continuum is substituted for its complete retained graph.

The last term of (2) has the same Hilbert gain, including the original gates. On a homogeneous slow transition, \(|[q,\chi_a]|\le Cr_a^{-1}\). On a fixed-fast or potential-gate transition its coefficient is only bounded, but its actual support lies on the original coercive collar. The padded physical localization there gives
\[
\|r_a v\|_{\mathrm{smaller\ collar}}
\le C\|v\|_{\mathcal D(q),\mathrm{larger\ collar}}.
\]
Apply this to the weighted \(\psi(H)u\). Its fixed energy filter has the required weighted charge graph. Thus the first charge commutator itself has a Hilbert gain before projection:

$$
\boxed{
Q_a[q,\chi_a]\psi(H):
\mathcal H_b\longrightarrow\mathcal H_{b+1}.
}
\tag{5}
$$

The adapted row weights commute with \(Q_a\) and are equivalent to the physical radius on the original padded row. Hence projection after the collar estimate does not remove its weight. The fixed inner collar retains its finite constants and all core siblings.

Combining (2), (4), and (5), and summing the finite original row set, proves

$$
\boxed{
\sum_a\|C_ag_a\|_{\mathcal H_{b+1}}^2
\le C_b\|u\|_{\mathcal H_b}^2.
}
\tag{6}
$$

For an exterior coercive row \(P_a=0\), the same equation has no \(B_af_a\) term and the physical charge gap is stronger. It gives at least the estimate used below. A full core row has \(Q_a=0\).

## Weighted minimal-domain estimate

The weight commutators in passing from (6) to the graph are explicit. Let \(\beta_R\) be the compatible annular partition and test (3) on
\[
w_R=\beta_R r_a^{b+1}g_a.
\]
All these scalar factors commute with \(Q_a\). Their charge commutator has size \(O_b(R^b)\), so
\[
C_aw_R
=\beta_R r_a^{b+1}C_ag_a
+[C_a,\beta_Rr_a^{b+1}]g_a.
\]
The second term is controlled by the already bounded \(\mathcal H_b\) norm of \(g_a\), using a fixed larger annulus and bounded overlap. Equivalently its exterior part can be absorbed against (3). Finite radial truncations justify the calculation in the minimal domain; the closed charge graph permits their removal. Consequently

$$
\begin{aligned}
\|g_a\|_{\mathcal H_{b+3/2}}
+\|g_a\|_{\mathcal D_{b+1}}
&\le C_b\bigl(
\|C_ag_a\|_{\mathcal H_{b+1}}
+\|g_a\|_{\mathcal H_b}\bigr),\\
\boxed{\quad
Q U\psi(H):\mathcal H_b
\longrightarrow\mathscr H_{b+3/2}\cap\mathscr V_{b+1}.
\quad}
\end{aligned}
\tag{7}
$$

The graph on the right is the full physical row charge graph. Equation (3) controls the retained extraction of \(qg_a\) as well as \(C_ag_a\); the conclusion is not merely a compressed-charge graph norm. No cokernel estimate, Sylvester equation or independently selected fast solution occurs.

## Critical frame consequence

Keep the exact operators \(t=QU\psi(H)\), \(E=t^*t\), \(N=(1-E)^{-1/2}\) and \(W\) of the unchanged frame note. Reflecting (7), then using a larger fixed physical filter on the left, gives

$$
\boxed{
E:\mathcal H_b\longrightarrow\mathcal D_{b+3},
\qquad
\|E\|_{\mathcal H_b\to\mathcal H_b}
\le C_bR_0^{-3}.
}
\tag{8}
$$

The small norm uses the exterior support and the two reflected \(3/2\) endpoint gains. The same convergent binomial normalization now yields
\[
N-1:\mathcal H_b\longrightarrow\mathcal D_{b+3}.
\]
Its fixed physical energy factors on both sides remain exactly those of the earlier construction. Hence \(H(N-1)\), the bounded extension of \((N-1)H\), and their reflected placements have three powers as well. In particular, uniformly for \(z\) near the parent interval,

$$
\boxed{
N(H-z)N-(H-z):
\mathcal D_{-1}\longrightarrow\mathcal Y_1
\quad\text{is compact and norm-holomorphic}.
}
\tag{9}
$$

Its exterior truncation has norm \(O(R^{-1})\). On bounded physical regions the fixed smooth energy factors supply local regularity, and Rellich compactness applies. This is the critical-weight compactness that did not follow from the earlier two-power frame bound.

The isometry, unchanged source Gram, high-energy completion and exact selected reference pencil are the same operators already constructed there. Equation (9) improves their normalization estimate; it does not erase the original kinetic connection or establish the remaining unmodified global source-return Fredholm comparison.
