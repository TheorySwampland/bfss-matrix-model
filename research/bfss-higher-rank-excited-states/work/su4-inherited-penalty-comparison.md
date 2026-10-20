# SU(4) inherited penalty comparison

Date: 2026-10-20. Batch: 057. Status: an actual compatible lift of positive SU(2) point penalties through the $31$, $22$, and $211$ hierarchy, with a decaying potential comparison and its first-current comparison. The comparison retains complete child spaces and uses arbitrary form vectors. It supplies the inherited-channel part of a regular-reference construction; it does not prove the complete reference LAP or the original physical threshold inverse. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Model family

Fix an energy ceiling $M$, and put

$$
\pi_2^+=\mathbf1_{(0,M]}(H_2)P_{\rm pp}(H_2),
\qquad
V_2=\gamma\pi_2^+,
\qquad \gamma>M.
\tag{1}
$$

The entire positive point projection in this band is finite rank and has Schwartz columns by [positive SU(2) decay](su2-positive-eigenfunction-decay.md). The ground projection is not included. A ground child at energy zero already has the correct positive total-energy current supplied by its free centers, so it need not be shifted to remove a positive inherited threshold.

Use the same physical proper-channel extractions as in the [SU(3) penalty reference](positive-threshold-penalty-reference.md), with a common squared frame partition. Let

$$
V_3
=\sum_{b\ {\rm proper\ in}\ 3}L_{32,b}^*V_2L_{32,b}+W_3,
\qquad H_3^{\rm r}=H_3+V_3.
\tag{2}
$$

Here $W_3\ge0$ is the prescribed finite reference correction. Its columns have every required finite spatial and local graph moment. It can be zero. The finite sum version of the SU(3) penalty construction applies because all columns in (1) are positive-energy Schwartz columns. The existence and atom-removal choice of $W_3$ are lower-rank inputs; they are not derived by a parent-channel compactness argument.

The corresponding parent model penalties are

$$
\begin{array}{c|c|c}
a&K_a&V_a\\ \hline
31&H_3+T_9&V_3\otimes1\\
22&H_2\otimes1+1\otimes H_2+T_9&
V_2\otimes1+1\otimes V_2\\
211&H_2+T_{18}&V_2\otimes1\\
1111&T_{27}&0.
\end{array}
\tag{3}
$$

All identities in (3) act on the complete physical child spaces and include the center Clifford module and actual permutation action. In particular $K_{31}+V_{31}$ retains the entire spectrum of the actual modified child $H_3^{\rm r}$. No assertion that $V_3$ commutes with $H_3$ or with its individual charges is made.

Choose one finite invariant physical squared cover, subordinate to the padded hierarchy of [cluster-compatible deformation](su4-cluster-compatible-deformation.md). Write its cut extractions as

$$
L_a=J_a^*\chi_a,\qquad
\sum_a\chi_a^2=1
\tag{4}
$$

on the noncoercive exterior. The remaining coercive chart has model penalty zero. Compact inner cutoffs and every compact fast cutoff are included. A frame refinement contributes its squared sum inside the same physical channel; it does not introduce another copy of $V_a$.

Define the actual bounded positive operator

$$
\boxed{
V_4=\sum_aL_a^*V_aL_a,\qquad
H_4^{\rm r}=H_4+V_4.
}
\tag{5}
$$

It is self-adjoint on $D(H_4)$, has the original charge-form domain, and satisfies $H_4^{\rm r}\ge H_4\ge0$. These statements follow from boundedness and positivity of the actual cut lifts. The operator in (5) is not a finite-rank parent perturbation.

## Common refinement and incidence

Consider first a $31\leftrightarrow211$ collar. Use the exact trace-metric Jacobi coordinates $(x,y)$ and retain the complete SU(2) tuple $B_2$. On a padded annulus,

$$
|x|\asymp |y|\asymp R,\qquad |B_2|<\epsilon R.
\tag{6}
$$

Let $J_o$ be the outer $31$ section, let $T$ be the inner $32$ section, and let $J_f$ be the direct $211$ section. The nested section is $J_n=J_oT$. The physical inner term of (2) that survives in this collar is exactly the cut lift of $V_2$ through $T$. All incompatible inner proper terms have a positive-point tail on a child-ratio transition and decrease faster than any prescribed inverse power of $R$. The fixed inner radial cutoff is on its plateau.

The $W_3$ term also decreases to every required order on this collar: the SU(3) child radius is comparable with $R$, while both finite columns of $W_3$ have all the required moments. Thus the two surviving parent descriptions are

$$
J_nV_2J_n^*,\qquad J_fV_2J_f^*.
\tag{7}
$$

This is an equality of which internal operator must be compared, before making any approximation of the two physical sections.

For $22\leftrightarrow211$, one of the two SU(2) blocks breaks into singletons. At the fine block-diagonal base the external color space splits as

$$
\mathfrak n_f=\mathfrak n_{\rm broken\ child}\oplus\mathfrak n_{\rm old\ outer}.
\tag{8}
$$

Every frozen block adjoint map preserves this splitting. The orbit metric, normal projection, Gaussian matrix and fermion complex structure therefore split as well. There is one inner connecting root pair and four old outer root pairs. The same nested-versus-direct vacuum comparison consequently applies. The $V_2$ term on the surviving compact pair becomes the $211$ penalty in (3). The term on the breaking pair is rapidly decreasing, because that pair's own radius is comparable with $R$ and its positive-point columns are Schwartz.

On a $211\leftrightarrow1111$ collar the remaining pair radius is comparable with $R$, so its penalty disappears by the same tail estimate. Binary-to-regular overlaps have the corresponding iterated description.

There is no additional incidence coefficient. At a fine configuration with one retained compact pair, every active coarse description reduces to the same single $V_2$ on that pair. Equation (4) then gives its coefficient one. Deep in a $22$ chart with two compact pairs, the two summands in (3) intentionally count two different pairs. When one pair breaks, precisely its own summand disappears. Equal-block exchange preserves their sum. Ordered chart labels or repeated frame coordinates must not be counted as new physical channels.

## Physical cutoff placement

On a common refinement collar, choose the scalar part of the common squared cover as a function of the common center coordinates. It then commutes with the internal $V_2$. The child-ratio cutoffs can retain their original physical placement: on the finite positive-point column they are equal to one except for a rapidly decreasing child tail.

This prescription can be implemented inside the padded invariant cover. The common scalar functions are pulled back from the intrinsic fine stratum, extended over its normal fibers, and averaged over the finite physical permutation action. The inner and fast cutoffs keep their original fixed support margins.

If the preexisting physical cutoff is expressed using the coarse child radius instead, its replacement by the common scalar cutoff has an adequate error on the penalty range. Orthogonality of the trace decomposition gives on (6)

$$
|B_3|^2=c|x|^2+|B_2|^2+|Z_{\rm in}|^2.
\tag{9}
$$

A smooth homogeneous ratio cutoff consequently changes by
$O(R^{-2}(|B_2|^2+|Z_{\rm in}|^2))$ on that range. The finite positive-point column has every required $B_2$ moment and the vacuum has Gaussian fast moments. The normalized physical coordinate change adds only the smaller terms described below. Thus this replacement costs $O(R^{-2})$ in the needed cut-lift norm. No general claim that an arbitrary conic cutoff commutes with a nonlocal child projection is used.

## Arbitrary-vector section estimate

The comparison uses the arbitrary-form-vector calculation in [refinement neck current](su4-refinement-neck-current.md), equation (4), rather than its later eigenstate-only graph estimate (13). At the common fine base, the Gaussian and fermion vacuum lines factor exactly. Their positive-overlap sections may differ by a phase. That phase equals one with vanishing first derivatives on the commuting retained-child locus. The commuting-curvature estimate controls it and its derivative by $C\kappa_2/R^2$ and $C\kappa_2/R^3$.

The displaced-base and normal-coordinate terms have

$$
b'=b+O(|Z|^2/R),\qquad
Z'=Z+O(|Z|^2/R),\qquad
U_F=1+O(|Z|/R).
\tag{10}
$$

All fine frequencies on the fixed collar are comparable with $R$. Thus the nested outer-section dependence on the inner fast coordinate is $O(R^{-3/2})$, and
$\||Z|^m\Omega\|\le C_mR^{-m/2}$.
The true density is included in both maps.

For the cut extractions $E_n=J_n^*$ and $E_f=J_f^*$, the resulting estimate is

$$
\boxed{
\|(E_n-E_f)u\|
\le CR^{-3/2}\|u\|+CR^{-2}q_4[u]^{1/2}
}
\tag{11}
$$

for every physical form vector. When the estimate is separately applied to $Q_\alpha u$, its own form norm must be used. There is no claim that $q_4[Q_\alpha u]$ is controlled by $q_4[u]$ for an arbitrary vector. Only the displayed estimate is needed for the potential comparison.

For clarity, the same geometric proof gives the corresponding embedding estimate

$$
\|(J_n-J_f)v\|
\le C\bigl(R^{-3/2}\|v\|+R^{-2}\|v\|_{\mathcal V_{K_f}}\bigr)
\le CR^{-3/2}\|v\|_{\mathcal V_{K_f}}
\tag{12}
$$

on the original relative cone. In proving (12), a slow coordinate displacement in (10) is applied by the fundamental theorem of calculus. The required ordinary slow derivative is bounded by the local estimate
$\|\nabla v\|+\|\kappa_2v\|\le C\|v\|_{\mathcal V_{K_f}}+CR^{1/2}\|v\|$.
This accounts for the half-power in (12). The estimate extends by the actual zero-trace closure and retains the physical output cutoff.

The finite operator $V_2$ preserves the complete slow charge graph, since it is a full internal spectral projection. On its range, the stronger fixed Schwartz derivative bounds are available as well. Equations (11)--(12), and the bounded extraction of the full physical graph into the full slow graph, give

$$
\boxed{
\|(J_nV_2J_n^*-J_fV_2J_f^*)u\|
\le CR^{-3/2}\|u\|_{\mathcal V},
\qquad \mathcal V=D((H_4+1)^{1/2}).
}
\tag{13}
$$

Indeed expand the difference as
$(J_n-J_f)V_2J_n^*+J_fV_2(J_n^*-J_f^*)$.
The first term uses (12) on a graph-preserved input, and the second uses (11). In particular the two-slot form bound follows directly even without using the strengthened embedding statement. No small $H^1\to H^1$ norm for a coordinate translation has been presumed.

The same proof applies to (8). At the $211\to1111$ refinement, and to disappearing terms in the other refinements, the bound is rapid rather than $R^{-3/2}$. Formula (13) is therefore the bottleneck for the actual inherited potential.

## Shifted model comparison

Keep all physical cutoffs in their original slots. On each padded model annulus, the common-cutoff calculation, (7), (13), and the incidence identity (4) give

$$
\boxed{
\mathcal G_a:=V_aL_a-L_aV_4:
\mathcal V\longrightarrow\mathscr H_a,\qquad
\|\mathbf1_{\{r_a>R\}}\mathcal G_a\|_{\mathcal V\to\mathscr H_a}
\le CR^{-3/2}.
}
\tag{14}
$$

The indicator is implemented by a smooth cutoff with fixed padding when localizing a differential graph. Fixed inner collars contribute bounded compact-region terms. In the $31$ model, the complete operator $V_3$ is kept in the deep child region. It is replaced by its inner $V_2$ lift only on the actual refinement collar where (6) holds. Thus (14) never assigns an outer weight to a deep inner remainder.

One way to verify the assembly in (14) is to insert the squared partition between the two sides. On a common refinement, replace each local physical penalty by the reference representative in (7) before summing. Its leading coefficient is $\sum_b\chi_b^2=1$; its internal projection commutes with the common center cutoffs. The commutators caused by the original child-ratio and coarse-radius cutoffs are exactly the rapid tails and the $R^{-2}$ correction described after (9). The differences between local representatives are (13). Incompatible physical pair descriptions have disjoint deep supports or the same rapidly decreasing point-column tail.

All terms are radially local up to the already present finite-column tails. A bounded-overlap dyadic sum therefore proves the exterior statement in (14). The symmetric form version and its adjoint have the same rate. This is a comparison on arbitrary form vectors, not a consequence of the homogeneous eigen-equation.

The exact charge-square identity now gives, as a form identity,

$$
(K_a+V_a-z)L_a-L_a(H_4^{\rm r}-z)
=S_a\mathcal F_a+\mathcal F_aQ_4+\mathcal G_a,
\qquad
\mathcal F_a=S_aL_a-L_aQ_4.
\tag{15}
$$

The established arbitrary-vector extraction bound has
$r_a\mathcal F_a:\mathcal V\to\mathscr H_a$ bounded. Since $V_4$ is bounded, $(H_4^{\rm r}-z)^{-1}$ has the original $D(H_4)$ graph bound, polynomial in the inverse imaginary part on bounded spectral sets. Thus both charge-defect terms in (15) retain their exterior power bound; (14) is the additional inherited-penalty term.

No modified supercharge is introduced. Even when $V_a$ does not commute with $S_a$, its positivity gives $K_a+V_a\ge S_a^2$ as forms. The model resolvent consequently has bounded maps
$S_aR_a(z)$, $R_a(z)S_a$, and $S_aR_a(z)S_a$ with the usual polynomial nonreal-parameter bounds. These are sufficient for the form-resolvent interpretation of (15).

Almost analytic functional calculus therefore supplies the actual shifted insertion

$$
f(K_a+V_a)L_aF(H_4^{\rm r})
-L_af(H_4^{\rm r})F(H_4^{\rm r}),
\tag{16}
$$

compact with a positive power tail, for fixed smooth compact $f,F$. Its output cutoff remains in $L_a^*$. Nonlocal model spectral factors are not assigned support in the original cone. The local compactness and polynomial truncated graph bounds follow by the same physical elliptic and internal-truncation argument as [resolvent current compression](su4-resolvent-current-compression.md); the new finite-column kernels have every needed spatial moment.

## First potential current

Let $G_4$ be the actual complete balanced geometric generator and let $g_a$ be its complete product model. Keep the exact lower-rank terms $i[V_3,G_3]$ and $i[V_2,G_2]$ in the model currents. In particular a persistent inner operator is not replaced by a compact parent operator.

The weak first commutator $i[V_4,G_4]$ is bounded from $\mathcal V$ to $\mathcal V^*$. This follows by differentiating the actual cut-lift kernels. On a plateau, the common slow transport differentiates $V_a$ by its own child generator; the center dilation commutes with its spectator identity. Normal transport and density terms are controlled by the finite oscillator moments and the full charge graph. Slow cutoff derivatives have bounded contraction with the balanced field. A fixed fast-cutoff derivative has coercive support and is estimated in the physical graph.

The differentiated comparison requires more than differentiating the norm inequality (13). Use the finite coefficient derivatives behind (10), together with the Euler bounds in [balanced flow regularity](su4-balanced-flow-regularity.md), equations (7)--(11). Under the physical and common model transports, their common slow derivative cancels. The remaining contributions are as follows.

* The derivative of the phase ratio uses its actual $R^{-3}\kappa_2$ derivative and the finite child columns.
* The displaced slow argument is differentiated through the relative vector field. The leading second derivatives on the input cancel between the two transports; the remaining term is a first derivative with the differentiated displacement coefficient.
* Fast differentiation of the Gaussian costs $R^{1/2}$, while the normal field mismatch is $O((|Z|+|Z|^2)/R)$ and its first derivatives are $O(R^{-1})$.
* The normal-frame and full-fermion gauge matrices have the same finite derivative bounds. The physical Gauss identity is used before taking their norm.
* The bounded recursive child correction is differentiated at the child coordinate. The Euler calculation prevents an outer radius from multiplying an uncontrolled derivative at a smaller child scale.

Every term is bounded on the original two charge-graph slots. Allowing the local ordinary-kinetic loss $R^{1/2}$ gives the sufficient annular remainder

$$
\boxed{
|\mathcal C_R[u,v]|
\le CR^{-1/2}\|u\|_{\mathcal V}\|v\|_{\mathcal V}.
}
\tag{17}
$$

This deliberately weaker rate suffices; no optimized differentiated power is required. Terms containing a disappearing positive-point column or $W_3$ are rapid. On a deep $31$ plateau the full child current is retained, so (17) involves no conversion of an inner $|x|$ power into an outer $|y|$ power.

The common squared cover is essential here as well. After replacing the active penalties by the same fine representative, its leading partition derivative is
$G_4(\sum_a\chi_a^2)=0$.
The actual physical-to-common-coordinate difference, the $R^{-2}$ cutoff replacement in (9), and their first derivatives are included in (17). Independent unsummed cutoff currents would only give bounded, generally persistent terms.

Let $F$ be a fixed smooth compact reference energy factor. The resulting first-current comparison is

$$
\boxed{
F(H_4^{\rm r})\,i[V_4,G_4]\,F(H_4^{\rm r})
=\sum_a(L_aF(H_4^{\rm r}))^*
i[V_a,g_a](L_aF(H_4^{\rm r}))
+\mathcal K_V,
}
\tag{18}
$$

where $\mathcal K_V$ is compact with a positive power tail. The factor $F(H_4^{\rm r})$ has a uniformly bounded original physical charge graph because $H_4^{\rm r}\ge H_4$; it is not replaced by $F(H_4)$.

For a finite physical-radius truncation, the kernels and their required derivatives have polynomial bounds, the positive child columns permit rapid internal truncation, and smooth reference energy factors give local elliptic regularity. Rellich compactness applies to the truncated form after these factors. Dyadic summation of (17), together with the already established coercive-cover tail, proves compactness and the power approximation. The argument proves a comparison of the first current; it does not assert an unfiltered operator-norm $C^2$ theorem for $V_4$.

## Regularity of the compact error

The compact error in (18) has approximants $\mathcal K_{V,L}$ for which

$$
\|\mathcal K_V-\mathcal K_{V,L}\|\le CL^{-\epsilon},
\qquad
\|[A,\mathcal K_{V,L}]\|\le CL^p
\tag{19}
$$

with some $\epsilon>0$ and finite $p$. Here $A$ is any separately realized compact-energy-filtered balanced generator with the corresponding polynomial local graph bounds, optionally plus a specified bounded child correction. The second estimate uses only finitely many local coefficient derivatives, those local graph bounds, and the boundedness of that correction. It neither constructs the filtered generator for the new reference nor requires global compactness of the child current.

Consequently

$$
\|e^{itA}\mathcal K_Ve^{-itA}-\mathcal K_V\|
\le C(L^{-\epsilon}+|t|L^p).
\tag{20}
$$

Choosing $L=|t|^{-1/(p+\epsilon)}$ gives a positive Hölder modulus and hence a Dini modulus. This establishes the regularity of the compact comparison error. The complete model currents in (18), and any new bounded time-average correction, still require their own child/spectator regularity argument. They have not been made compact by (19).

## Scope

Equations (14)--(18) establish the physical inherited-penalty transfer needed to replace the degenerate $31$ and continuous-$22$ edge by products with the actual reference children. The inherited $211$ branch with $H_2=e>0$ receives precisely $\gamma$ from (1), so that its model bottom moves from $e$ to $e+\gamma>M$. The branch is shifted together with its entire two-center continuum. At the $22$ edge the same term is present before the other child is refined. This is why a penalty on only the finite parent binary point opening would have been insufficient.

The construction does not rely on a strict child current inferred from positive total energy, on a child continuum being a point eigenspace, or on a compact child operator being compact after tensoring with a spectator. The exact deep child operator is retained until a genuine comparable-scale refinement is made.

A complete physical regular reference still needs its full shifted product-current positivity, the domain and Dini estimate for the chosen filtered generator and persistent corrections, and any final finite parent probe. Those are distinct from the compatibility established here. Returning from that reference to the original $H_4$ also requires the threshold return, its kernel identification, and true parent point removal.
