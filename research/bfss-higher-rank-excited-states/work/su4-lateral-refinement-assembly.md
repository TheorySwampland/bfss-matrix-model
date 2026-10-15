# SU(4) lateral refinement assembly

Date: 2026-10-16. Batch: 051. Status: an actual common-refinement realization of the lateral retained rows, including the $2+2$ incidence, and a uniform $5/2$ source estimate after an explicit matrix connection is inserted. Its cubic-current mismatch has a summable quadratic bound. The physical coarse complementary projection and positivity of the common principal field remain separate calculations. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Finite incidence

Use the padded finite cover in [fixed-rank cluster cover](fixed-rank-cluster-cover.md), with its strict diameter-gap margins on closed supports. On a commuting overlap every active partition is a component partition of the same proximity graph. The active partitions therefore form a chain. An incompatible closed overlap is compact away from the normalized commuting set and is coercive after scaling.

For SU(4), the possible nontrivial chains are

$$
31\prec211\prec1111,
\qquad
22\prec211\prec1111,
\tag{1}
$$

with levels allowed to be omitted and with all physical label permutations included. Thus a direct identification of crossing $31$ and $22$ models is unnecessary. Likewise, two incompatible choices of the retained pair in a $211$ chart do not have a noncoercive common support with these margins. Their transitions are resolved by the appropriate coarser or finer member of (1).

On each padded incidence patch choose the finest partition $\mathcal F$ before extracting any coefficient. Its retained space is

$$
\begin{array}{c|c|c}
\mathcal F&K_{\mathcal F}&\text{free center dimension}\\ \hline
211&H_2+T_{18}&18\\
1111&T_{27}&27.
\end{array}
\tag{2}
$$

The $H_2$ in (2) is complete, including its continuum, and all center Clifford factors and physical exchange conditions are retained. A patch with only one active coarse row needs no lateral comparison: its exact model remains $H_3+T_9$ or $H_2\widehat\otimes1+1\widehat\otimes H_2+T_9$.

Every newly resolved internal center gap on a noncoercive interface is comparable to the total annular radius $R$. This follows from the fixed fine-center gap and the weighted variance identity for the grouped centers. The construction therefore never extracts a new inner vacuum at scale $L\ll R$ in a lateral interface. Those regions stay inside the exact coarse row of [hybrid threshold row](su4-hybrid-threshold-row.md).

## Shared physical support

For a chosen incidence patch, take each participating physical extraction on a strictly larger padded patch. Its auxiliary slow cutoff is one on the support of every partition weight and derivative that uses that extraction. The radial cutoffs are placed as in the hybrid construction: the old coarse radial cutoff changes only where the extension coefficient is already selected, and the fine inner cutoff changes only where that extension coefficient is zero. Fast-boundary and potential-gate derivatives remain on their coercive support.

The new lateral partition is then imposed on these padded, unpartitioned representatives. Its derivatives are the terms to be combined by the matrix connection below. They are not included in a claimed small bulk residual. In particular, the lateral term retained in the batch-050 hybrid equation has not been dropped: it is now the derivative of this common partition.

On a finest-chart patch the slow weights can be chosen as functions of its center coordinates alone. The terminal child remains inside a fixed smaller relative cone. A transition at that terminal cone boundary is assigned to the next finest partition, where the corresponding new center is a center variable. The finite support construction provides the necessary padding before that reassignment. Bounded fast-coordinate extensions of these weights can be constant on the complete support of every vacuum kernel; their remaining derivatives are coercive. This ensures that the retained weights commute with the complete terminal Hamiltonian in (2).

If two incidence patches meet, use the finest reference among the active chain on the intersection before applying their partition. There are finitely many chains and finite depth. Equal-block relabeling is implemented by the actual unitary Jacobi and Clifford identification. No literal intersection of arbitrary noncommuting flag projectors is used.

## Actual comparison for the complete chain

Let $J_a$ be a participating coarse external embedding and $T_a$ its refinement embedding into the coarse children, both viewed in the common fine coordinates. Let $J_{\mathcal F}$ denote the direct fine embedding.

At the common block-diagonal fine base, every frozen color operator $K_i=\operatorname{ad}(b_i)$ preserves the decomposition into colors already external to the coarse partition and colors resolved inside its children. The orbit Gram matrix, true normal projection, bosonic frequency matrix, and fermion complex structure split on this same orthogonal sum. The uncut fast vacuum line therefore factors at that base.

This argument gives all cases in (1). For $22\prec211$, one SU(2) child is resolved and the other complete $H_2$ is a spectator. For $22\prec1111$, use the product of the two inner fast projections. For $31\prec1111$, use the direct three-center inner projection in the SU(3) child. Choosing the direct projection on a triple overlap avoids any assumption that independently cut nested embeddings compose exactly.

The remaining section, coordinate, and density errors have the same bounds as in the actual [refinement neck comparison](su4-refinement-neck-current.md):

$$
b'=b+O(|Z|^2/R),\qquad
Z'=Z+O(|Z|^2/R),\qquad
U_F=1+O(|Z|/R),
\qquad \||Z|^m\chi\|\le C_mR^{-m/2}.
\tag{3}
$$

For $\mathcal F=211$, the possible phase discrepancy vanishes to first order on the commuting locus of the sole terminal SU(2) child. The existing curvature estimate bounds its value by $C\kappa_2/R^2$. The physical quartic comparison bounds
$\|\kappa_2\psi_R\|^2\le Cq_4[\psi_R]+CR\|\psi_R\|^2$.
For $\mathcal F=1111$ there is no terminal child curvature. Thus the same actual-state estimate applies to every incidence:

$$
\|f_{a,R}-f_{*,R}\|
\le C_MR^{-3/2}n_R,
\tag{4}
$$

where $f_*$ is the direct fine extraction and $\sum_Rn_R^2\le C_M\|\psi\|^2$. The bound is uniform over the full retained child and center angular spaces. Its proof uses the ordinary physical kinetic estimate only with its explicit $R^{1/2}$ loss, just as in (3).

The actual inner complementary reconstruction on each incidence has graph norm $O(R^{-1})n_R$ and Hilbert norm $O(R^{-3/2})n_R$. The retained adjoint charge estimate turns its feedback into $O(R^{-5/2})n_R$. The exact same argument applies to a product of resolved child projections: the complement has at least one excitation with gap $cR$, and every unresolved child Hamiltonian is a nonnegative spectator. Consequently the padded retained representatives satisfy, on the support used in the lateral calculation,

$$
(S_{\mathcal F}-q)f_a=b_a,
\qquad
\|b_{a,R}\|\le C_MR^{-5/2}n_R,
\qquad |q|\le\sqrt M.
\tag{5}
$$

There is no ordinary lateral cutoff in $b_a$ under the support placement above. Applying (5) to the difference of two representatives and using (4) gives the stronger actual full-graph comparison

$$
\boxed{
\|f_{a,R}-f_{b,R}\|_{\mathcal V_{\mathcal F}}
\le C_MR^{-3/2}n_R,
\qquad
\mathcal V_{\mathcal F}=D(K_{\mathcal F}^{1/2}).
}
\tag{6}
$$

Annular cutoffs in this estimate add $O(R^{-1})$ times (4), which is smaller. Equation (6) is proved using the actual charge equations; it is not obtained by differentiating a small coordinate pullback on arbitrary form-domain inputs.

## Corrected extension preserves the retained row

The [local corrected lift](su4-local-coarse-charge-lift.md) is $T_{a,q}=T_a+Z_{a,q}$ with $T_a^*Z_{a,q}=0$. Its domain argument uses the actual complementary gap and charge estimates, so the same construction applies to the direct or product inner projections just listed, with the other children retained as spectators. No new self-adjoint compressed charge is assumed.

The dyadic assembly in the hybrid construction preserves this orthogonality exactly. If

$$
\mathcal L_{a,q}
=\sum_j\beta_j(T_a+Z_{a,q,j})\beta_j,
\qquad \sum_j\beta_j^2=1,
\tag{7}
$$

then

$$
\boxed{T_a^*\mathcal L_{a,q}=1.}
\tag{8}
$$

Indeed the slow multipliers commute with $T_a$, and each correction is pointwise complementary. On a hybrid transition its retained output is therefore

$$
T_a^*u_a
=(1-\kappa_a)f_{a,\rm nested}+\kappa_a f_*,
\tag{9}
$$

while on the completed extension $\kappa_a=1$ it equals $f_*$ exactly. Equation (6) remains valid after the blend in (9), since $d\kappa_a=O(R^{-1})$ on its comparable-scale transition. Thus corrected extension introduces no additional retained transition matrix or phase ambiguity into the lateral calculation.

Equation (8) is a left-inverse identity. It does not make $\mathcal L_{a,q}$ unitary, nor does it identify its physical complementary range with that of another row.

## Matrix source

On the common fine retained space choose the real lateral squared partition $\theta=(\theta_a)_a$, with $\sum_a\theta_a^2=1$ and $|d^j\theta_a|\le C_jR^{-j}$. Set

$$
(I f)_a=\theta_a f,\quad P=II^*,\quad
\Gamma_k=[P,\partial_kP],\quad
S_\Gamma=S_c-i\sum_kc_k(\partial_k+\Gamma_k),
\tag{10}
$$

where $S_{\mathcal F}=S_c-i\sum_kc_k\partial_k$. The matrix connection acts only on the finite row index and commutes with the complete terminal child. The exact identities and domains are given in [common refinement matrix current](su4-common-refinement-matrix-current.md).

For the actual matrix coefficient and its retained average,

$$
F_a=\theta_af_a,\qquad
\bar f=\sum_a\theta_a^2f_a,
\tag{11}
$$

the exact covariant source is

$$
\begin{aligned}
((S_\Gamma-q)F)_a
={}&\theta_ab_a\\
&-i\sum_kc_k\left[
(\partial_k\theta_a)(f_a-\bar f)
+\theta_a\sum_b\theta_b(\partial_k\theta_b)(f_b-\bar f)
\right].
\end{aligned}
\tag{12}
$$

Every ordinary lateral derivative now multiplies a difference controlled by (6). Equations (5), (6), and (12) prove the actual finite-cover estimate

$$
\boxed{
\sum_{\text{incidence patch }\ell}\sum_R
R^5\|(S_{\Gamma_\ell}-q)F_{\ell,R}\|^2
\le C_M\|\psi\|^2.
}
\tag{13}
$$

The finite patch multiplicity is included in $C_M$. Radial annuli in (13) localize norms of the already formed source; they are not additional unmatched cutoffs in the equation. When a further partition is needed on an intersection of incidence patches, it is included among the $\theta_a$ after taking their common finest reference. Formula (12) then accounts for its derivative as well. Incompatible intersections are coercive and were excluded at the beginning.

The estimate covers the complete retained lateral incidence list (1), including both sides of the original hybrid lateral term. It is stronger than cancellation of a scalar sum after separate source norms have been taken. The uncorrected direct sum $(\theta_af_a)_a$ would still have individual $R^{-1}$ sources; (13) is for the explicitly defined covariant charge in (10).

## Signed current and mismatch

Let $A$ be a common center current on a finest patch and let $A_\Gamma$ use the same connection (10). For a real vector field $v$,

$$
A=-i\left(v\cdot\nabla+\tfrac12\operatorname{div}v\right).
\tag{14}
$$

The construction is valid for a nonradial or nongradient $v$; it does not require $v\cdot d\theta_a=0$. Exactly,

$$
S_\Gamma I=IS_{\mathcal F},\qquad A_\Gamma I=IA,
\qquad [S_\Gamma,P]=[A_\Gamma,P]=0,
\tag{15}
$$

and therefore

$$
I^*i[S_\Gamma^2,A_\Gamma]I=i[K_{\mathcal F},A].
\tag{16}
$$

For comparison, the ordinary scalar localization would leave the signed term

$$
\sum_a\theta_a i[K_{\mathcal F},A]\theta_a
=i[K_{\mathcal F},A]
+\sum_a(d\theta_a)^T(\operatorname{sym}Dv)d\theta_a.
\tag{17}
$$

At cubic current weight this multiplier is of order $R$ and cannot be charged to an unknown first moment. Equation (16) cancels it exactly on the coherent row range, with its actual sign.

Let $e=(1-P)F$. Equation (6) gives $\|e_R\|_{\mathcal V_{S_\Gamma^2}}\le C_MR^{-3/2}n_R$. Both operators in (15) preserve $P$, so their current has no linear cross term between $I\bar f$ and $e$. If the common center field has the cubic-current bounds $|d^jv|\le C_jR^{4-j}$, then

$$
\left|\mathfrak C_\Gamma[e_R]\right|
\le CR^3\|e_R\|_{\mathcal V_{S_\Gamma^2}}^2
\le C_Mn_R^2.
\tag{18}
$$

The first inequality includes the connection curvature in $S_\Gamma^2$. It is not a replacement of that square by a covariant scalar Laplacian. The curvature is $O(R^{-2})$, its derivative is $O(R^{-3})$, and it annihilates $P$; the remaining annular terms satisfy the stated graph bound. Summing (18) proves

$$
\boxed{
\left|\sum_{\ell,R}
\left(\mathfrak C_{\Gamma_\ell}[F_{\ell,R}]
-\mathfrak C_\ell[\bar f_{\ell,R}]\right)\right|
\le C_M\|\psi\|^2.
}
\tag{19}
$$

Thus the retained lateral mismatch costs a bounded quadratic remainder for any shared cubic center field with these coefficient bounds. No positivity of that field is inferred from (19).

## Physical boundary of the result

The projection $P$ in (10) is a finite row-index projection after common retained extraction. It is distinct from every physical inner fast projection $T_aT_a^*$. Equations (13) and (19) solve the retained lateral source and signed-IMS assembly problem. They do not justify switching a current off on a physical coarse complementary vector, and they do not make the corrected lifts unitary.

The deep $31$ and $22$ rows keep the exact full child operators throughout. On their interfaces, the physical complementary block and the change of its current must be estimated separately. Finally a common principal field still needs its actual positive commutator estimate, including its zero-order term. A generic convex Graf smoothing is insufficient for that purpose, as shown in [Graf current switching obstruction](graf-current-switching-obstruction.md).

Accordingly no global SU(4) first-moment or point-finiteness conclusion is asserted here. The established new inputs are the complete SU(4) retained incidence realization, its uniform matrix charge-source bound (13), and its summable cubic-current mismatch (19), with all child continua retained.
