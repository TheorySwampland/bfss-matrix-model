# Child squeeze in the actual first-cut connection

The batch-83 [rank-four assembly](rank-four-curvature-threshold.md) uses the weighted squeeze graph and regular three-center row below in a compatible two-stage refinement. Its [coherent cover](rank-four-coherent-cover.md) and [cluster connection comparison](rank-four-cluster-connection.md) keep mixed terminal patterns explicit: on a shared deep child module the center-reference paired commutator cancels before either leg is assigned a fully broken vacuum. The resulting rank-four whole-window theorem remains a fixed-rank statement pending independent review.

## Result

At rank three, the bounded rank-two squeeze has a sub-charge paired commutator with the complete grouped first-cut connection on the actual shrinking parent interval. The proof uses different mechanisms in a deep two-block region and in a regular three-center region. It localizes only a bounded commutator form, so no new inverse-radius source is added to a charge equation.

Keep the original fixed root and child floors. Let $F$ be the actual grouped first-cut map from [the paired construction](paired-first-cut-curvature.md), and let

$$
K_\alpha=\Gamma\mathcal C^r_\alpha\Gamma^*,
\qquad
C=\operatorname{diag}_c C_{2,R_2}
\tag{1}
$$

on its exterior copies. The operator $C_{2,R_2}$ is exactly the bounded, gated physical squeeze of [the physical current](physical-squeeze-current.md), equation (23); it is not an ungated oscillator replacement. The rank-one child has zero correction. Constant ordering and Weyl identifications, both child placements and the conserved grading are retained.

For $u\in\operatorname{Ran}\mathbf1_{(0,E]}(h_3)$, put $\eta=Fu$. Then

$$
\boxed{
\sup_{\|u\|\le1}
\left|\langle\eta,i[K_\alpha,C]\eta\rangle\right|
=o(\sqrt E),\qquad E\downarrow0.
}
\tag{2}
$$

The rate is a two-limit statement at fixed rank and floors. No useful rank-uniform constant is claimed. A finite-rank ground repair of $C$ is already covered by [finite-column transport](first-cut-finite-column-transport.md), so (2) also applies after removing its complete child ground block, at an additional $O(E)$ paired cost. The physical compression consequence still uses the complete current and source identities; this note proves only the commutator interface (2).

## Actual input budget

In a first-cut copy let $x$ be its physical rank-two coordinate and $c$ its free canonical center, and put

$$
B=(1+|x|^2+|c|^2)^{1/2},\qquad r_2=|x|.
\tag{3}
$$

The actual weighted extraction and the whole-window Hardy hierarchy give, uniformly for unit $u$ in the stated interval,

$$
\|\eta\|\le1,\qquad
\mathfrak q_{\rm can}[\eta]\le C E,
\qquad
\|B^{-s}\eta\|\le C_sE^{s/2}
\quad(s=1,3/2,2).
\tag{4}
$$

Here $\mathfrak q_{\rm can}$ contains both the entire child Hamiltonian and $-\Delta_c/2$. Equation (4) is the actual all-form allocation from [the charge envelope](physical-charge-form-envelope.md), followed by [weighted Hardy](point-weighted-hardy-escape.md). Gated input/output radius comparison transfers its weights; no radius is commuted through the extraction as an identity.

The child Yukawa multiplier is bounded below by $-C\langle x\rangle$. Apply its genuine scalar form identity to $B^{-2}\eta$, retaining the full nonnegative quartic term before dropping it. Charge multiplication and (4) give

$$
\|B^{-2}\nabla_{x,c}\eta\|
\le C\left(\mathfrak q_{\rm can}[\eta]^{1/2}
+\|B^{-3/2}\eta\|\right)
\le C\sqrt E.
\tag{5}
$$

The same weighted gradient estimate holds with $\eta$ replaced by $C\eta$ on the left, with the right side of the first inequality unchanged up to a fixed constant. To see this, differentiate the actual two finite-rank fast kernels in the definition of $C_{2,R_2}$. A slow derivative differentiates the input or a coefficient of size $C/(R_2+r_2)$; a fast derivative of the normalized Gaussian or its quadratic squeeze costs $C\langle r_2\rangle^{1/2}$. The chart differentials and scalar partition have their original uniform fixed-rank bounds. Both fast endpoints remain in the original tube. Thus

$$
\|B^{-2}\nabla_{x,c}(C\eta)\|
\le C\left(\|B^{-2}\nabla_{x,c}\eta\|
+\|B^{-3/2}\eta\|\right).
\tag{6}
$$

The same radius comparison gives $\|B^{-s}C\eta\|\le C_s\|B^{-s}\eta\|$ for the finite weights used below. These statements do not assert that $C$ has a bounded unweighted charge commutator.

## Scalar separation without a charge source

Choose a fixed small $\delta>0$, below the original root gap-to-radius constant by a fixed factor. In each branch take smooth real $\theta_c,\zeta_c$ with

$$
\theta_c^2+\zeta_c^2=1,
\quad
\theta_c=1\ (r_2\le\delta B),
\quad
\theta_c=0\ (r_2\ge2\delta B).
\tag{7}
$$

If one pair is this close relative to the total radius, every active grouped first cut separates that pair from the singleton. This follows from the exact plateau statement in [the paired theorem](paired-first-cut-curvature.md), equations (24)–(27). A second different close pair would force all three center distances to be small relative to the total radius. Consequently the ratio in (7) has the same physical meaning on active overlaps in its transition region. Different-axis coordinate changes perturb it only by their genuine fast-coordinate displacement.

The resulting diagonal multipliers satisfy the bounded weighted commutator estimates

$$
\|B^2[C,\theta]\|+\|B^2[C,\zeta]\|
+\|B^2[K_\alpha,\theta]\|
+\|B^2[K_\alpha,\zeta]\|\le C_\delta.
\tag{8}
$$

For the child squeeze, its two gated fast endpoints have the same child slow coordinate and $|x|^2=B_2^2+|t_2|^2$. On the transition $r_2\asymp_\delta B$, their ratio difference is at most $C_\delta B^{-2}$, even using only the fixed hard gate. For the root connection, active chart transitions keep total physical radius and change the close-pair slow coordinate by $O(t^2/B)$. The ratio difference is $O_\delta(B^{-2}|t|^2)$, and the connection itself has size $C/B$. The exact linear fast change, positive density, Gaussian and spin action have bounded weighted kernels. The fixed fast gates therefore prove the stronger root bound needed in (8), without differentiating an input vector. Smooth plateau continuation handles the inactive labels.

Since $K_\alpha$, $C$, $\theta$ and $\zeta$ are bounded, ordinary commutator algebra and (8) imply

$$
\langle\eta,i[K_\alpha,C]\eta\rangle
=\sum_{a\in\{\theta,\zeta\}}
\langle a\eta,i[K_\alpha,C]a\eta\rangle+O_\delta(E).
\tag{9}
$$

One may obtain (9) by the double-commutator identity for $\sum a^2=1$ and expand each double commutator by the product rule. Every remaining factor contains one commutator in (8), and bounded radius transport by $C,K_\alpha$ gives the error $C_\delta\|B^{-2}\eta\|\|\eta\|$. This is a partition of a bounded form. No charge is applied to $\theta\eta$ to create a new leading source. When its ordinary energy is needed below, its scalar charge commutator is paid as a squared form cost $C_\delta\|B^{-1}\eta\|^2=O_\delta(E)$.

## Deep two-block part

On the support of $\theta$, use the exact free-center reference $C_{\infty,\alpha}$ of [finite-column transport](first-cut-finite-column-transport.md). Here it is a center/label multiplication operator on the entire child Hilbert space, with the child grading retained. Since the child squeeze is even,

$$
[C_{\infty,\alpha},C]=0.
\tag{10}
$$

The same actual chart calculation as in that transport theorem, before inserting a fixed child column, has two different types of error. The common section and the exact full-background linear fast identification differ from their central values by $C|x|/|c|$. The internal scalar derivative has size $C|x|/|c|^2$. Their complete connection contribution is therefore bounded by $C\delta/B$ on this support. The nonlinear gauge-spin and density error has Gaussian size $CB^{-5/2}$, and the actual slow displacement contributes $CB^{-3}\nabla_{x,c}$.

More explicitly, after a finite enlarged sign cover and the genuine slow-coordinate flows, the paired estimate is

$$
\begin{aligned}
|\langle v,(K_\alpha-C_{\infty,\alpha})w\rangle|
\le{}&C\delta\,\|B^{-1}v\|\,\|w\|\\
&+C_\delta\|B^{-1}v\|
\left(\|B^{-3/2}w\|+
\|B^{-2}\nabla_{x,c}w\|\right),
\end{aligned}
\tag{11}
$$

for the two vectors needed here, $v=\theta\eta$ and $w=C\theta\eta$, and for their exchanged pairing. The flow Jacobian is uniformly bounded and its radii are comparable. The gated squeeze changes the child radius squared by a bounded amount, so its deep output lies in a fixed enlargement of the same tube for large $B$; the remaining bounded-radius part is absorbed using (4). Equation (11) is a Sobolev kernel estimate, not an ambient operator-norm identity. The common-band cutoff is one on the small tube by $e_0/\delta_0\le C|x|^4/|c|^4$. Original gate tails have arbitrary polynomial decay.

Combining (4)–(6), (8), (10) and (11) gives

$$
\boxed{
|\langle\theta\eta,i[K_\alpha,C]\theta\eta\rangle|
\le C\delta\sqrt E+C_\delta E.
}
\tag{12}
$$

The coefficient of the first term is uniform for sufficiently small $\delta$; all other constants may depend on it. No child ground projection or spectral interval is used in this step.

## Comparable child and actual refinement

Put $v=\zeta\eta$. It satisfies the budget (4), with constants depending on $\delta$, and its child radius is at least $\delta B$. Refine that actual rank-two child with its original map $F_2$, retaining the fixed child core. Outside a fixed total-radius ball the core is zero on this support. Write

$$
\xi=F_2v,\qquad d=v-F_2^*\xi.
\tag{13}
$$

These are actual coefficients and the actual reconstruction defect. The full child form allocation and the shared row norm give

$$
\|\xi\|\le1,
\qquad \|\nabla_{\rm Cartan}\xi\|\le C_\delta\sqrt E,
\qquad \|B^{-s}\xi\|\le C_{\delta,s}E^{s/2}\qquad(s=1,3/2,2).
\tag{14}
$$

The free Cartan derivative in (14) includes both center coordinates after refinement. The child cutoff cost is the squared form cost noted after (9). No forced coefficient is put into a sharp child spectral interval.

The weighted normal-gap and discarded-vector estimates at the actual child give, for each large auxiliary radius $S$,

$$
\boxed{
\|B^{-1}d\|
\le C_\delta S^{-3/2}\sqrt E
+C_\delta E+C_{\delta,S}E^{3/4}.
}
\tag{15}
$$

Here is the rate bookkeeping. On $B>S$, the child fast gap is at least $c_\delta B$. Insert the weight $B^{-1}$ in its original normal budget, keeping the local mass weight instead of replacing it by the floor. The squared estimate is bounded by

$$
C_\delta\left(S^{-3}\mathfrak q_{\rm can}[v]
+\|B^{-2}v\|^2\right).
\tag{16}
$$

The original fast tail is kept separately. Its corresponding squared bound is $C_\delta(S^{-4}\mathfrak q_{\rm can}[v]+\|B^{-3/2}v\|^2)$, from the weighted physical potential estimate on the original gate shell. It therefore contributes $C_\delta S^{-2}\sqrt E+C_\delta E^{3/4}$, which is included in (15) after increasing its constants. The scalar frame reconstruction defect is synthesized from these actual normal and tail pieces; at rank two the common-band cutoff is one. These are the weighted versions of the actual normal and discard estimates in [the threshold-error theorem](normal-curvature-threshold-error.md), with both members of the original gate pair retained before a nonnegative term is dropped. On $B\le S$, gated radius comparison and boundedness of reconstruction give $C_{\delta,S}\|B^{-3/2}v\|$, which is $O_{\delta,S}(E^{3/4})$. The retained child core on the comparable branch also has bounded total radius and obeys this latter estimate. Equations (4), (16) prove (15). In particular,

$$
\|B^{-1}d\|=o(\sqrt E)
\quad\text{at fixed }\delta,
\tag{17}
$$

by taking $E\downarrow0$ before $S\to\infty$.

## Three-center squeeze kernel

Every fully broken chart occurring in (13) has all three pair distances at least $c_\delta B$. The root cross gaps supply two distances, and the child selected gap supplies the third. It therefore lies in a regular cone of [the simultaneous three-center construction](three-center-channel.md). Different root cuts may select different child pairs, but their commuting reference is the same product of the three pair vacua at their actual differences. Block-mean frequencies are not used.

At that commuting reference let $J_{\rm all}$ be the full vacuum column and let $S_{ab}$ be the column in which the $(ab)$ pair vacuum is replaced by its dilation squeeze $A_{t_{ab}}\chi_{ab}$. For any frozen physical Clifford coefficient $\Theta$, including its full color components,

$$
\boxed{J_{\rm all}^*\Theta S_{ab}=0.}
\tag{18}
$$

For a Cartan Clifford coefficient this is the zero bosonic squeeze overlap. For an off-diagonal Clifford coefficient it follows already from fast fermion parity. Thus no assertion that a fast Clifford commutes with the squeeze is needed. Its actual noncommutation is recorded in [the fast-Clifford calculation](child-squeeze-fast-clifford.md).

For precise operator notation, put $J_{\rm nested}=F_{2,\rm ext}^*$ on the fully broken child coefficient space, and let $R_s$ be the original child squeeze extraction row, including its child scalar factors and gates. Put $S_{\rm nested}=R_s^*$. Both maps have the unchanged parent first-cut index as a direct-sum index. Their composition with the parent $\Gamma^*$ in (1) is the physical nested synthesis. In particular, the parent scalar factors already in $K_\alpha$ are counted once, not inserted again in $J_{\rm nested}$. These actual kernels have the following comparison on a shell $B\asymp R$:

$$
\|J_{\rm nested}^*K_\alpha S_{\rm nested}\xi_R\|
\le C_\delta\left(R^{-5/2}\|\xi_R\|
+R^{-3}\|\nabla_{\rm Cartan}\xi_R\|\right).
\tag{19}
$$

Every original root and child scalar factor is therefore included in the composite operator in (19). The same calculation covers the retained-to-squeeze overlap $R_sF_{2,\rm ext}^*$ without $K_\alpha$, with both powers improved by one. To derive it, use the exact full-background linear identification and the nonlinear transition of [the actual three-center overlap](three-center-channel.md), equations (23)–(27), or [the cross-tree kernel calculation](forest-ground-overlap.md). At the commuting tuple, the three vacuum factors associate exactly. The child squeeze is a degree-two Gaussian polynomial in its own pair; under the linear normal-coordinate change its Euler generator is unchanged. Hence the leading matrix element is exactly (18), for whichever pair is the child in each tree.

The amplitude and ancestor-section changes have size $C_\delta R^{-3/2}$, with a fixed polynomial in the scaled fast coordinates. Multiplication by the root connection costs $R^{-1}$. One extra degree-two Gaussian polynomial changes only a fixed Gaussian moment, not its radius exponent. The true slow displacement has averaged size $R^{-2}$ and acts on the center coefficient by the integral first-order Taylor formula, giving $R^{-3}\nabla\xi_R$. The positive half-density, full fermion gauge action, Weyl action and compact gates are retained in exactly these estimates. Equation (18) is the ungated leading Gaussian identity; replacing that Gaussian by each original compact gate leaves an exponentially small Gaussian-polynomial tail, absorbed into (19). Nonconstant root gap profiles are differentiated only where their relevant gap is a fixed fraction of $R$; a vanishing internal gap lies on the collision plateau. Thus the scalar insertion has the same regular kernel bounds on the finite enlarged overlap cover. This proves (19), rather than identifying different nested fast spaces by declaration.

The physical child squeeze is the sum of its retained-to-squeeze and squeeze-to-retained kernels. Inserting (13) in its exact expression, the terms containing $d$ cost $C_\delta\|B^{-1}d\|$ after the root connection. The pure retained term is (19). The child Gram and retained-to-squeeze overlaps are retained in this expansion; their leading terms are respectively the exact scalar frame and zero, and their remainders are the just described polynomial-Gaussian comparison. Equivalently, one may use the exact formula $C=-3(F_2^*R_s+R_s^*F_2)/2$ and expand $R_s v=R_sF_2^*\xi+R_sd$ before making the comparison. No inverse Gram operator is introduced.

Pair (19) with the actual retained coefficient. The mass term is bounded by $C_\delta\|B^{-1}\xi\|\|B^{-3/2}\xi\|$. The derivative term is bounded by $C_\delta\|B^{-1}\xi\|\|B^{-2}\nabla\xi\|$. Equations (14) and (17) therefore give

$$
\boxed{
|\langle\zeta\eta,i[K_\alpha,C]\zeta\eta\rangle|
\le C_\delta\|B^{-1}d\|+C_\delta E
=o(\sqrt E).
}
\tag{20}
$$

## Limit and core

Before either geometric limit, equations (9), (12), (15) and (20) give the more explicit bound $C\delta\sqrt E+C_\delta(S^{-3/2}+S^{-2})\sqrt E+C_{\delta,S}(E^{3/4}+E)$. Thus

$$
\limsup_{E\downarrow0}E^{-1/2}
\sup_{\|u\|\le1}
|\langle Fu,i[K_\alpha,C]Fu\rangle|
\le C\delta+C_\delta(S^{-3/2}+S^{-2}).
\tag{21}
$$

First $\delta$ and $S$ are fixed while $E\downarrow0$. Then $S\to\infty$ at that fixed $\delta$, and finally $\delta\downarrow0$ proves (2). This order of limits does not claim a quantitative uniform power law.

Extend $C$ by zero on the retained root core. The actual core-to-exterior connection has compact physical radial support, as in [the explicit core block](first-cut-finite-column-transport.md), equations (18)–(19). Its paired contribution is $O(E^{3/4})$ by the physical compact-core norm, boundedness of $C$ and the unchanged root maps. The opposite orientation has the same estimate. These terms are included when (2) is used in the full current; no core is assigned a free-center Hamiltonian.

The exact unit entry was reread in full. The Markdown style skill is applied. The proof uses accepted own-unit all-form allocations, weighted Hardy, exact physical slice transitions and regular three-center kernels. A focused helper derived the separate fast-Clifford normal-leg identity, which prevents a false commutation shortcut in (18). No external source, numerical premise, other research unit, AGENTS2.md, metadata change or commit is part of this note. The new derivation awaits independent review. It does not by itself settle the increasing-rank finite-mass point-spectrum question.
