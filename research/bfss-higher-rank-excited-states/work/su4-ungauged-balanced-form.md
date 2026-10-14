# Ungauged SU(4) balanced form

Date: 2026-10-14. Batch: 044. Status: extension of the already fixed global SU(4) map to its complete ungauged joint charge graph, uniform over arbitrary spectators. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full. The fixed-rank induction boundary is recorded at the end; no global all-rank construction is asserted.

## Result

Keep exactly the global coordinate map $\Phi_s^{(4)}$ from [SU(4) cluster-compatible deformation](su4-cluster-compatible-deformation.md), including its existing partitions, partial gauge alignments, and actual lower-rank child maps. On the complete Cartesian Clifford space, before a Gauss constraint, let

$$
\mathscr H_4^{\rm ung}=L^2(\mathfrak{su}(4)^9;\mathcal F_4),
\qquad
q_4^{\rm ung}[u]
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{4,\alpha}u\|^2
=T[u]+V[u]+V_F[u]\ge0.
\tag{1}
$$

The spinor trace cancels the Gauss contribution. Let $\mathcal Q_4^{\rm ung}$ be the closure of the smooth compact Cartesian core in this joint charge norm. For a fixed sufficiently small parameter disk, the actual real half-density pullback has a holomorphic continuation with

$$
\boxed{
|q_{4,s}^{\rm ung}[u]-q_4^{\rm ung}[u]|
\le C|s|\bigl(q_4^{\rm ung}[u]+C\|u\|^2\bigr).
}
\tag{2}
$$

It is a closed sectorial form on the same domain. Each differential charge is a bounded holomorphic map $\mathcal Q_4^{\rm ung}\to\mathscr H_4^{\rm ung}$, and, on a smaller fixed disk,

$$
\boxed{
\sum_\alpha
\|(Q_{4,\alpha}(s)-Q_{4,\alpha}(0))u\|^2
\le C|s|^2\bigl(q_4^{\rm ung}[u]+C\|u\|^2\bigr).
}
\tag{3}
$$

Every estimate remains true after tensoring with an arbitrary spectator Hilbert space, with the same constants, and after restriction to diagonal gauge invariants for any strongly continuous unitary spectator representation. No bound on a spectator generator or on a child angular label is used.

The common domain here is the **joint** charge domain. On the ungauged space this statement does not identify each individual charge square with the Hamiltonian, nor assert that each individual maximal charge domain equals that joint domain.

## Why the physical argument needs an extension

In a scalar-center binary slice the eliminated longitudinal momentum has the form

$$
\xi_\ell=\mathsf H^{-*}
\bigl(G_{\mathfrak n}-\mathcal A^*p_h-\mathcal D^*p_Y\bigr).
\tag{4}
$$

For a physical state, the orbital part of $G_{\mathfrak n}$ is replaced by finite fermion spin. Before a Gauss constraint it is an unbounded coset derivative. Its cross term with $\mathcal D^*p_Y$ can have relative size $|B|/\rho$, which does not decay on a fixed relative cone. The physical binary estimate therefore cannot simply be reused after inserting an unbounded generator.

Use a true-normal comparison retaining the positive coset kinetic energy. This is the same repair as in [ungauged SU(3) balanced form](su3-ungauged-balanced-form.md), now for every one of the actual SU(4) partition types. The $2+1+1$ and regular maps already use true normal fibers; their extension requires restoring the full coset energy, rather than changing their coordinate map.

## Normal reference with full gauge momentum

For a partition $\mathcal P=(n_1,\ldots,n_r)$ of four with at least two blocks, put

$$
b=C+B,\qquad B=\bigoplus_aB^{(a)},\qquad
\mathfrak k_0=\mathfrak s\bigl(\bigoplus_a\mathfrak u(n_a)\bigr),
\qquad \mathfrak n=\mathfrak k_0^\perp.
\tag{5}
$$

The scalar coarse centers have gap at least $g\rho$, and $|B|<\epsilon g\rho$. Only blocks of size two or three have nonzero children. Set

$$
L_bw=(i[w,b_i])_i,\qquad
S_b=L_b^*L_b\asymp\rho^2I,\qquad
N_b=\ker L_b^*.
\tag{6}
$$

The gauge saturation of the full block-diagonal base is smooth on this external gap set, including every internal child collision. Its true normal coordinates are
$(g,b,Y)\mapsto\operatorname{Ad}_g(b+Y)$, $Y\in N_b$, $|Y|<K$.
Retain $g\in SU(4)/K_0$ with its associated-bundle identifications. The zero-section kinetic form is the sum of child Cartesian kinetic forms, center kinetic energy, and

$$
t_{\rm orb}[u]
=\frac12\int\langle\eta u,S_b^{-1}\eta u\rangle,
\tag{7}
$$

where $\eta$ is the full horizontal coset covector, including its residual bundle connection. It has arbitrary occupation. In particular no residual connection in (7) is replaced by a bounded representation matrix.

Use the scalar normal identification $T_b:N_C\to N_b$ from the [double-singleton construction](su4-double-singleton-form.md#scalar-normal-identification). It depends on the centers and the full children, has $D_BT_b=O(\rho^{-1})$, and has unit fiber Jacobian. In the fixed $N_C$ coordinate the child derivatives are the independent unreduced child derivatives. The induced normal connection has coefficient $O(\rho^{-1})$ times $Y\cdot p_Y$.

Let $H_f^N(b)$ be the spinor-averaged square of the true-normal external linear charge. The [normal charge calculation](su4-double-singleton-form.md#true-normal-frozen-form) uses only the finite operators $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ and therefore applies to these four partition types. With
$\kappa^2=\sum_a\sum_{i<j}|[B_i^{(a)},B_j^{(a)}]|^2$, it gives

$$
H_f^N\ge0,\qquad
\|M_N-V_{F,f}(b)\|\le C_g\kappa/\rho,
\qquad
T_Y+\rho^2|Y|^2\le C_g(H_f^N+\rho).
\tag{8}
$$

One may obtain the finite discrepancy either from the explicit Clifford contraction or from the [fixed-rank curvature estimate](commuting-curvature-induction.md), after verifying its vanishing on the full commuting child locus. The explicit contraction avoids any child gap assumption.

Use the nonnegative reference

$$
q_*=\sum_aq_{n_a}^{\rm ung}+t_C+t_{\rm orb}+q_f^N.
\tag{9}
$$

The second fundamental form of the coarse base has norm $O_g(\rho^{-1})$. Fermi coordinates therefore change its horizontal metric by $O_g(|Y|/\rho)$ relative to its full positive metric, including (7). The normal-frame connection uses $\rho^{-1}T_B$ and $\rho^{-1}T_Y$. The leading orbit density is $(\det S_b)^{1/2}$; its first two logarithmic base derivatives have sizes $O(\rho^{-1})$ and $O(\rho^{-2})$. The normal density has the same weighted bounds. These are statements about the full metric before imposing a Gauss constraint.

The actual potential has the child quartic, the external quadratic, curvature coupling $O(\kappa|Y|^2)$, triangle cubic $O(\rho|Y|^3)$, and $O(|Y|^4)$. The triangle term occurs for three or four coarse blocks and is retained. The transverse Yukawa term is $O(|Y|)$. Since $\rho$ depends only on the coarse centers,

$$
\int\rho^{-p}\sum_a(T_{B^{(a)}}+V_{B^{(a)}})[u]
\le R_0^{-p}\sum_aq_{n_a}^{\rm ung}[u]
+C\epsilon gR_0^{1-p}\|u\|^2,
\qquad p\ge1.
\tag{10}
$$

Equation (8) bounds the curvature coupling by $C\epsilon^2q_f^N+C\kappa/\rho$. Equation (10) controls its last term. The triangle cubic is bounded by $C_K\rho^{-1}q_f^N+C_K$. Combining these estimates with the full metric gives

$$
\boxed{
|q_4^{\rm ung}[u]-q_*[u]|
\le\left(C_g\epsilon^2+C_{g,K}R_0^{-1}\right)q_*[u]
+C_{g,K}\|u\|^2.
}
\tag{11}
$$

The coefficient can be made less than $1/2$. This identifies the actual local ungauged form completion with the positive reference graph. The derivation is also the SU(4) instance of the [general multi-child normal-block lemma](multi-child-ungauged-normal-form.md).

## Parameter and individual charge

In normal coordinates use

$$
(g,C,(B^{(a)})_a,y)
\longmapsto
\bigl(g,e^sC,(\Phi_s^{(n_a)}B^{(a)})_a,e^{-s/2}y\bigr).
\tag{12}
$$

For uniform scaling, (7) has factor $e^{-2s}$ and the complete fast charge has factor $e^{s/2}$. Every actual child map has the form $e^sB^{(a)}+\delta_s^{(a)}$ with bounded correction and bounded finite derivatives. Thus the orbit Gram changes from $e^{2s}S_b$ by $O(|s|\rho)$, and its relative inverse-metric change is $O(|s|/\rho)$. The bounded corrections change the fast derivative coefficients by $O(|s|/\rho)$ and its linear normal multiplier by $O(|s||Y|)$.

The lower-rank ungauged [SU(2)](su2-ungauged-balanced-form.md) and [SU(3)](su3-ungauged-balanced-form.md) results retain all spectator representations. They give the child common forms and bounded individual complex charges. The normal leading charge in (12) is the sum of those actual child charges, the center charge, the full coset momentum charge controlled by (7), and the full external linear charge controlled by (8). Its remaining derivative terms have $O(|Y|/\rho)$ coefficients, while density terms are $O(\rho^{-1})$ and normal quadratic multipliers are bounded on the fixed width. Equations (8)--(10) control each such term on $q_*+1$.

It follows directly from these first-order coefficients that each normal pulled-back charge is a bounded holomorphic map from this graph to $L^2$. The same estimates for anchored coefficients give the normal common-form bound (2). Holomorphy of the second-order form alone is not used to infer the individual charge bound.

## Undoing the gauge shear

In the moving coarse frame, the full gauge generators obey

$$
\boxed{
\|\rho^{-1}G_{\mathfrak n}u\|^2
+\|\rho^{-2}G_{\mathfrak k_0}u\|^2
\le C\bigl(q_*[u]+\|u\|^2\bigr).
}
\tag{13}
$$

Indeed the off-block generator differs from $\eta$ by a normal rotation $O(|Y|p_Y)$ and finite spin. Divide by $\rho$ and use (7)--(8). A residual generator is a sum of $B^{(a)}p_{B^{(a)}}$, normal $Yp_Y$, and finite spin. Its extra inverse radius allows (10), using $|B|\le\epsilon g\rho$. These are generator graph estimates, not representation bounds.

The original $3+1$ and $2+2$ maps use their established scalar-center fast slices. As in the [SU(3) comparison](su3-ungauged-balanced-form.md#comparison-with-the-given-binary-map), compare them with (12) by solving the target true-normal slice equation. The external inverse Gram in (6) gives

$$
|\Omega_s|\le C|s||Y|/\rho,
\qquad
|(g_s^{-1}dg_s)_{\mathfrak n}|\le C|s|/\rho,
\qquad
|(g_s^{-1}dg_s)_{\mathfrak k_0}|\le C_K|s|/\rho^2.
\tag{14}
$$

The residual bound follows because the leading gauge parameter is off block: a residual component requires a derivative of the moving projector or a product of the parameter and its derivative. After alignment the ambient map and its first two derivatives differ from the normal prescription by $O_K(|s|/\rho)$; the bounded second and third child derivatives control the child argument shifts. The weighted Cartesian estimate obtained from (1) with multiplication by $\rho^{-1}$ controls the resulting differential charge difference.

For real $s$, include the finite fermion rotation in the equivariant orbit shear $F_s(X)=\operatorname{Ad}_{g_s(X)}X$, and denote its combined unitary pullback by $K_s$. The exact gauge-covariant chain rule is

$$
Q_\alpha K_s-K_sQ_\alpha
=\sum_{j,A}\Theta_{\alpha,j}(g_s^{-1}\partial_jg_s)^A K_sG_A,
\tag{15}
$$

with the conventional factors of $i$ absorbed into the bounded Clifford coefficients. Equations (13)--(14) make the charge error $O(|s|)$ on the joint graph. This is the needed bound for the full ungauged shear; it need not decay with the exterior radius.

The coefficient identity continues holomorphically. Equivariance gives the inverse orbit map using the same source gauge parameter, and every resulting coefficient is a finite matrix expression. No bounded complex exponential of an unbounded orbital generator is asserted. Removing the finite fermion multiplier also preserves the graph: its derivative is $O(|s|/\rho)$ and its Clifford commutator multiplies the derivative and curvature terms by $O(|s|/\rho)$, controlled by the weighted Cartesian estimate.

This recovers the actual original binary prescriptions on the ungauged domain. The same argument applies to each already constructed overlap alignment, including partial activation. On a refined overlap the ambient differences in [SU(4) cluster overlap](su4-cluster-overlap.md) have the same weighted charge bound as before, now with the full coset form retained. All unbounded gauge action is accounted for by (13)--(15).

## Global completion for the fixed map

Use the already fixed finite SU(4) cover and partitions. In every inner channel the normal comparison, including the full orbit form, proves the anchored estimate. On low-potential overlaps use the preceding shear and weighted coefficient estimates. On the coercive support $V\ge c\rho^2$, the linear Yukawa multiplier is absorbed by the quartic, so the separate bosonic form controls the actual coordinate pullback. The bounded interior has ordinary local form estimates. None of these arguments changes a partition or a map in $\Phi_s^{(4)}$.

The invariant charge product rule and squared IMS partition give a uniform global bound on every $Q_{4,\alpha}(s):\mathcal Q_4^{\rm ung}\to\mathscr H_4^{\rm ung}$. Core coefficient holomorphy and this bound give operator holomorphy. Cauchy's estimate on a smaller disk proves (3). The spinor-averaged analytic pairing then gives (2). A small relative bound proves closed sectorial continuation on exactly the original joint graph; for real $s$, uniqueness of closure identifies it with the unitary coordinate pullback.

All estimates are valid for Hilbert-valued functions with the same constants. The spectator factor is kept in a fixed trivialization, so no spectator generator appears in the proof. Equivariance makes the real pullback commute with the diagonal gauge action; analytic continuation preserves this identity. Compact gauge averaging therefore restricts the common form to diagonal invariants. This proves the stated spectator-uniform extension.

## Fixed-rank induction boundary

The new extension supplies the actual SU(4) child required, in particular, by a rank-five $4+1$ channel. The companion [multi-child normal lemma](multi-child-ungauged-normal-form.md) isolates the local analytic step for an arbitrary fixed partition: its constants may depend on the total rank and on fixed geometric margins, but not on child size or spectator representation. The [fixed-rank cover](fixed-rank-cluster-cover.md) supplies the corresponding geometric cover and coercive cutoff estimates.

There remains a separate recursive compatibility requirement. At a noncommuting refined block base, an already blended lower-rank map must restrict to the product of the prescribed final-child maps, with the required normal first jet modulo coarse gauge. Bounded child corrections and common charge graphs alone do not imply this. Rank five exposes it when a surviving noncommuting child lies inside an SU(4) child's own slow partition transition. In rank four the analogous unrestricted-child collar had been placed on an exact lower-rank product plateau; the direct regular collar could instead use a commuting zero section.

The [partition-refinement overlap note](partition-refinement-overlap.md) derives the needed estimates under an explicit block-restriction and jet invariant. Low global potential excludes intermediate child coercive branches after the thresholds are chosen relative to their positive external gaps. The geometric chain property removes crossing collision descriptions. These observations explain how an induction could close, but they do not themselves prove that the already fixed maps and a single recursive cover satisfy that invariant on every relevant noncommuting collar.

Accordingly the proved global conclusion in this note is the ungauged extension (2)--(3) for the same SU(4) map. The new general statements are the local normal-block and conditional overlap lemmas, with the remaining invariant identified. No SU($N$) global deformation, all-rank Fredholm formula, or absence of higher-rank positive point spectrum is inferred without that final recursive compatibility proof.
