# Fixed-rank coherent cluster cover

## Result and scope

For each fixed rank $N$, the original grouped first-cut maps admit a finite adaptive refinement with common physical cluster cutoffs. A terminal partition $\pi$ retains the entire graded product of the interacting modules of its blocks. Several blocks may be nontrivial and noncommuting. No retained block is replaced by a point sector, a fast vacuum, or its commuting coordinates.

At a stage with $k$ current blocks, a logarithmic scalar partition either stops all of those blocks or continues. On continuation, a real normalized selector chooses one sufficiently large block, and its original fixed-floor map opens that block. The selector's exact scalar connection is retained. Different histories use the same continuation rule whenever they reach the same physical partition. Their later conditional forest is consequently the same center-fiberwise operator after the genuine constant graded identifications.

The common scalar cover is indexed by the partition lattice, but its actual implementation never needs to evaluate a cutoff that splits an unresolved child. Simultaneously supported terminal partitions form a refinement chain. In a $k$-block terminal sector, all terminal center gaps are bounded below by $\kappa_k B$, where $\kappa_k$ depends only on the earlier threshold $a_{k-1}$. This dependence permits the successive small-parameter choices used in [the product logarithmic source estimate](cluster-logarithmic-source.md).

This is an eighty-fourth-batch geometric and exact algebraic construction, pending independent review. It supplies the cover and common-module interface for a fixed-rank curvature induction; it does not by itself prove that induction. Its inputs are [the partition intersection estimate](partition-graf-geometry.md#projection-lattice), [the physical scalar second jet](shared-child-assembly.md#complete-scalar-compatibility-on-a-shared-collar), the original grouped child maps, and the selected-gap support property used in [the rank-four construction](rank-four-coherent-cover.md). The matching analytic kernel statement is [the fixed-partition cluster comparison](fixed-partition-cluster-connection.md). No original floor, gate, band, cut, or scalar label is removed or changed.

## Hierarchy and lattice partition

Let $\mathcal P_N$ be the set of partitions of $\{1,\ldots,N\}$. Write $b\succ a$ when $b$ is strictly coarser than $a$, let $|a|$ be the number of blocks, and denote the one-block and discrete partitions by $\bot$ and $\top$. On

$$
E_N=\{x\in(\mathbb R^9)^N:\ \textstyle\sum_i x_i=0\},
\qquad R=|x|,\qquad B=(1+R^2)^{1/2},
\tag{1}
$$

let $P_a$ replace each coordinate by its block mean and put $r_a=|(1-P_a)x|$. Work outside $R\ge1$; the original bounded core remains. For the common coarsening $c=a\vee b$, the established estimate is

$$
r_c^2\le N^3(r_a^2+r_b^2).
\tag{2}
$$

Let $\alpha_*>0$ be a fixed lower bound for the original selected-gap constants for all ranks $2,\ldots,N$. For example, the conservative original bound permits $\alpha_*=(16N^{3/2})^{-1}$. Set

$$
a_1=\tfrac12,\qquad
\gamma_N=\min\!\left\{
\frac1{32\sqrt{2N^3}},\frac{\alpha_*}{128\sqrt N}
\right\}.
\tag{3}
$$

Choose successively, for $2\le k<N$,

$$
0<\delta_k\le\gamma_N a_{k-1},\qquad
L_k\ge1,\qquad a_k=\delta_ke^{-L_k}.
\tag{4}
$$

Additional analytic smallness requirements may shrink $\delta_k$ or enlarge $L_k$ at that stage. All thresholds remain fixed and positive before the energy limit.

Choose one smooth nondecreasing $h:\mathbb R\to[0,\pi/2]$, equal to zero below zero and to $\pi/2$ above one. Define

$$
\theta_k(s)=h\!\left(\frac{\log(s/a_k)}{L_k}\right),
\qquad c_k(s)=\cos\theta_k(s),\qquad s_k(s)=\sin\theta_k(s).
\tag{5}
$$

Use the constant values at $s=0$. Thus $c_k=1$ below $a_k$, $c_k=0$ above $\delta_k$, and $c_k^2+s_k^2=1$. Put $\eta_1=1$ and, at level $k$,

$$
\chi_a=\eta_{k-1}c_k(r_a/B)\quad(|a|=k),\qquad
\eta_k=\eta_{k-1}\prod_{|b|=k}s_k(r_b/B).
\tag{6}
$$

Finally put $\chi_\top=\eta_{N-1}$. For $N=2$ this simply means $\chi_\top=1$.

At a fixed level $k$, at most one cosine factor can be nonzero where $\eta_{k-1}\ne0$. Indeed, distinct $k$-block partitions $a,b$ have a common coarsening $c$ with $|c|<k$. If both radii are at most $\delta_kB$, then

$$
r_c\le\sqrt{2N^3}\,\delta_kB<a_{k-1}B.
\tag{7}
$$

If $|c|\ge2$, the previous residual requires $r_c\ge a_{|c|}B\ge a_{k-1}B$, a contradiction. If $c=\bot$, then $r_c=R\ge B/\sqrt2$, contradicting (3)–(4). Consequently each level has the exact quadratic identity

$$
\sum_{|a|=k}\chi_a^2+\eta_k^2=\eta_{k-1}^2,
\qquad
\boxed{\sum_{a\in\mathcal P_N\setminus\{\bot\}}\chi_a^2=1.}
\tag{8}
$$

The terminal supports have the stronger chain property. If supported $a,b$ were incomparable and $j=\min\{|a|,|b|\}$, their common coarsening would have fewer than $j$ blocks, and (2) would again give a radius below its earlier inner threshold. Thus all nonzero $\chi_a$ at a point form one refinement chain. This conclusion concerns the geometric cluster partition, independently of the original scalar-frame labels, which are all retained.

## Physical definition without splitting a child

The lattice expression has an equivalent coarsening-only form:

$$
\boxed{
\chi_a
=c_{|a|}(r_a/B)
\prod_{\substack{b\succ a\\|b|\ge2}}
s_{|b|}(r_b/B),
}
\tag{9}
$$

where $c_N=1$ for $a=\top$. To prove this, start on the support of the right side. If an omitted earlier partition $b$ had $c_{|b|}(r_b/B)\ne0$, then $b$ would be incomparable with $a$. Its common coarsening $c=a\vee b$ is a strict coarsening of $a$ with fewer than $|b|$ blocks. Equation (2) and (4) put $r_c$ below $a_{|c|}B$, so the displayed product is zero. The one-block case is impossible as above. Hence every omitted sine equals one wherever the right side is nonzero, proving (9).

For a physical partition $a$, write its blocks as $A$, their masses as $m_A=|A|$, their full traceless tuples as $Y_A$, and their means as $z_A\in\mathbb R^9$, with $\sum_A m_Az_A=0$. Define

$$
\begin{aligned}
\mathcal H_a^{\rm cl}&=\widehat\bigotimes_{A\in a}\mathcal H_{m_A},\\
r_a^2&=\sum_A|Y_A|^2,\qquad
|Z_a|^2=\sum_A m_A|z_A|^2,\qquad
B^2=1+r_a^2+|Z_a|^2.
\end{aligned}
\tag{10}
$$

Rank-one factors are trivial. Every nontrivial retained block has rank strictly below $N$, because the exterior partition has at least two blocks. The module includes every physical coordinate and fermion of every such block. If $b\succ a$, let $z_D$ be the mass-weighted mean of the $a$-blocks inside $D\in b$. The exact trace-metric identity is

$$
\boxed{
r_b^2
=r_a^2+\sum_{D\in b}\sum_{A\subset D}m_A|z_A-z_D|^2.
}
\tag{11}
$$

It follows by writing the full traceless tuple in $D$ as the block diagonal sum of $Y_A+(z_A-z_D)I_{m_A}$. No commutativity of the $Y_A$ is used. Therefore every factor in (9) is canonically defined on $\mathcal H_a^{\rm cl}$ and its centers. An incompatible partition never needs to be evaluated inside an unresolved child.

The resulting scalar is invariant under the constant mass-weighted Jacobi change and the genuine graded Weyl identification. Native ratios using a particular parent's relative center are not substituted for (9). Their denominators can differ at zero fast coordinate.

## Gap and common module

On a $k$-block sector with $\chi_a\ne0$,

$$
r_a\le\delta_kB,\qquad
r_b\ge a_{|b|}B\quad(b\succ a,\ |b|\ge2).
\tag{12}
$$

For an immediate coarsening $b$ merging two blocks $A,C$, (11) reads

$$
r_b^2=r_a^2+\mu_{AC}|z_A-z_C|^2,
\qquad
\mu_{AC}=\frac{m_Am_C}{m_A+m_C}\le\frac N4.
\tag{13}
$$

For $k=2$ use $b=\bot$ and $R\ge a_1B$. It follows for every pair of terminal blocks that

$$
|z_A-z_C|
\ge\frac{2}{\sqrt N}\sqrt{a_{k-1}^2-\delta_k^2}\,B
\ge\kappa_kB,
\qquad
\boxed{\kappa_k=\frac{a_{k-1}}{\sqrt N}.}
\tag{14}
$$

For $k=N$, set $\delta_N=0$. The lower bound $\kappa_k$ depends only on the preceding threshold, not on the current $\delta_k$, current $L_k$, or any later parameter.

A fixed enlarged collar may use $r_a\le2\delta_kB$ and $r_b\ge a_{|b|}B/2$ for strict coarsenings. Equations (3)–(4) leave the gap bound $\kappa_kB/2$, and hence also $\kappa_kB/4$, on that collar. The same generous hierarchy keeps enlarged incomparable collars disjoint. This fixed buffer is available before choosing the later thresholds.

Any merged block $D$ containing at least two terminal $a$-blocks has radius at least $\kappa_kB/\sqrt2$. Indeed, its weighted center variance is a sum of pair distances with total coefficient at least $1/2$. Each full tuple $Y_A$ has axial spectral width at most $2|Y_A|\le2\delta_kB$. Thus the original gap of any such opened merge, at least $\alpha_*\kappa_kB/\sqrt2$, cannot split a terminal block when (4) holds. This argument uses the spectral width of a full noncommuting tuple along the chosen axis, rather than simultaneous diagonalization of its nine matrices.

The genuine common module on this collar is (10), together with its $9(k-1)$ free center coordinates. Two native histories are compared only after their original nonpersistent-merge extractions have reached that module. For nested terminal patterns, their coarser member is the common unresolved module; further refinements inside it remain genuine child maps. No $\mathcal H_m$ is identified with a previously unextracted product.

## Adaptive realization

Begin with the original grouped rank-$N$ root map, retaining its core and every scalar, axis, ordering, band, and gate label. On an exterior root output there are two physical leaves. At each later stage let $p$ be the current partition, with $k=|p|$, full child radii $r_A=|Y_A|$, and

$$
r_p^2=\sum_{A\in p}r_A^2,
\qquad B_p^2=1+r_p^2+|Z_p|^2.
\tag{15}
$$

Use the following rule, identical on every history reaching $p$.

* Multiply by the unit scalar column $(c_k(r_p/B_p),s_k(r_p/B_p))$. The cosine branch stops all current leaves. The sine branch continues, and has $r_p\ge a_kB_p$.
* On continuation, use the normalized selector below to choose one nontrivial leaf. Apply that leaf's original fixed-floor rank map, with every other coordinate as spectator.
* An exterior child output has $k+1$ leaves. Repeat with the level $k+1$ profile. At $k=N$, stop.

Choose one fixed smooth nonnegative function $q$ with $q(u)=0$ for $u\le1/(4N)$ and $q(u)=1$ for $u\ge1/N$. For $r_p>0$ put

$$
u_A=\frac{r_A^2}{r_p^2},\qquad
v_A=\frac{q(u_A)}{\bigl(\sum_{C\in p}q(u_C)^2\bigr)^{1/2}},
\qquad V_p=(v_A)_{A\in p}.
\tag{16}
$$

Some $u_A\ge1/k\ge1/N$, so the denominator is at least one and $V_p^*V_p=1$. The rule is symmetric in the unordered leaves. Rank-one leaves have zero radius and zero selector weight. Every selected leaf obeys

$$
r_A\ge\frac{r_p}{2\sqrt N}\ge\frac{a_kB_p}{2\sqrt N}.
\tag{17}
$$

The selector can be smoothly extended inside the unused region $r_p<a_kB_p$ without changing the rule on continuation. One may interpolate, with a flat radial cutoff, to the symmetric constant unit column on the nontrivial leaves and then normalize the positive interpolation. Its ordinary derivatives are not assigned a small logarithmic-source estimate.

At most $N-2$ further splits occur after the root, so every exterior path has finite length. Let $R_*$ be the largest of the already fixed original floors for ranks at most $N$, and let $H_*^2$ bound the sum of squared original hard fast-gate radii over $N-1$ vertices. Increase the exterior threshold after fixing (4), for example above a fixed $N$-dependent multiple of

$$
\frac{R_*+H_*+1}{\alpha_*a_{N-1}}.
\tag{18}
$$

Then every selected operation is on its original exterior radial plateau. The original child core is zero there by its original support, not deleted. All original band factors and hard gates stay in the actual maps, and all extraction discards remain. A child-core output is retained as a terminal bounded-total-radius remainder: its bounded selected radius, together with (17), bounds the entire current $B_p$. The bounded remainder is part of the original core allocation.

At every original split, the physical and retained radii satisfy the exact support identity

$$
B_{\rm in}^2=B_{\rm out}^2+|t|^2.
\tag{19}
$$

Thus the total squared-radius change along a path is at most $H_*^2$. There is one common total radius at zero fast coordinate; the use of the actual stage radius in (15) introduces the usual quadratic fast displacement, rather than a change in any original floor.

## Why every history has the same cutoff

Fix a small $j$-block partition $b$, meaning $r_b\le\delta_jB$, and consider any continuing path through levels $\ell<j$. The selected leaf at level $\ell$ has radius at least $a_\ell B/(2\sqrt N)$, and its original selected gap is at least $\alpha_*a_\ell B/(2\sqrt N)$. By (4), this is much larger than the axial width $2\delta_jB$ of any full $b$-block. A leaf equal to one $b$-block is too small to receive a nonzero selector weight. Every earlier selected operation therefore opens a union of $b$-blocks and preserves each whole $b$-block.

The root obeys the same conclusion using its original gap of order $B$. At level $j$, the path's partition has $j$ blocks and coarsens $b$, so it is exactly $b$. In particular, a path cannot pass a nontrivial earlier sine factor without visiting its physical partition at the corresponding block count.

Suppose a path stops at $a$ with $|a|=k$. Its visited partitions are a chain $p_2\succ\cdots\succ p_k=a$. If any unvisited earlier partition $b$ had $s_{|b|}(r_b/B)<1$, the preceding argument would force that path to visit $b$. Hence every unvisited sine equals one, and the product of the path's stopping scalars is exactly

$$
c_k(r_a/B)\prod_{\ell=2}^{k-1}s_\ell(r_{p_\ell}/B)
=\chi_a
\tag{20}
$$

on the common zero-fast stratum. All selector coefficients and original scalar-frame coefficients remain separate normalized label factors. Thus the adaptive rule realizes the common lattice cover without evaluating off-path partitions in unrefined spaces.

The same preservation argument proves nesting directly on physical hard tubes. If two terminal histories have block counts $j\le k$, the longer history preserves the full small blocks of the $j$-block terminal state through stage $j$, and reaches that state there. Its later cuts only refine those blocks. Original hard normal variables perturb each axial interval by at most a fixed $N$-dependent amount. The margin in (4), followed by (18), preserves the conclusion. Cluster labels are transported by the actual slice maps; their gauge subspaces are not declared literally equal before that transport. Incomparable macroscopic terminal groupings have no exterior hard-kernel overlap.

## Exact scalar connection

For a current canonical product charge $T$, let $T^\oplus$ act on its selector copies. A real unit selector has

$$
A_V=T^\oplus V-VT=[T,V],\qquad
C_V=A_VV^*+VA_V^*,\qquad V^*A_V=0.
\tag{21}
$$

Therefore $C_V=C_V^*$ and

$$
(T^\oplus-C_V)V=VT.
\tag{22}
$$

If the incoming complete connection is $K$, retain

$$
K^V=C_V+VKV^*,\qquad
(T^\oplus-K^V)V=V(T-K).
\tag{23}
$$

Every mixed selector and ancestor label block is present. This is exact; $[T,V]$ is not inserted into a small source. If the next actual child map is $G$, its local correction is $U$, and

$$
\mathscr E=GT^\oplus-(D-U)G,\qquad
\Delta_G=1-G^*G,\qquad
\widehat K=U+GK^VG^*,
\tag{24}
$$

then the complete extraction mismatch is

$$
\boxed{
G(T^\oplus-K^V)-(D-\widehat K)G
=\mathscr E-GK^V\Delta_G.
}
\tag{25}
$$

The feedback includes the selector connection. Iterating (23)–(25) retains every preceding connection and every actual contraction defect. The logarithmic stop/continue columns instead use their stated source bound from [Cluster logarithmic source](cluster-logarithmic-source.md). For those columns use the scalar-copy convention below: within each copy, retain the complete incoming connection, including all original mixed root and axis blocks.

On a terminal $a$-collar, each earlier leaf is a union of terminal blocks, so its squared radius has the form (11). A leaf equal to a single persistent block lies on the zero plateau of the opening selector. When several large unions remain, their selector weights can vary with the persistent tuples. They are not generally constant, unlike the simplest rank-four case. At fixed preceding thresholds they satisfy

$$
\begin{aligned}
V(Y,Z)-V(0,Z)&=O_{N,\kappa_k}(|Y|^2/B^2),\\
D_YV(Y,Z)&=O_{N,\kappa_k}(|Y|/B^2),\\
D_Z(V(Y,Z)-V(0,Z))&=O_{N,\kappa_k}(|Y|^2/B^3).
\end{aligned}
\tag{26}
$$

Thus their zero-internal-tuple connections are center-and-label connections, with the conserved cluster parity factor. The actual internal derivative is of order $\delta_k/B$ on this collar and belongs to the shared-kernel comparison, not to a discarded derivative. Its constant can be fixed using $\kappa_k$ before the current $\delta_k$ is chosen.

The recursive center reference keeps the full original scalar columns and every selector. A selector term compressed by later original refinements has reference $G_\infty C_{V,\infty}G_\infty^*$, including those refinement scalar factors; their local connection is a separate summand. The complete unlocalized center column is normalized because every original scalar column and every selector column is normalized. Its reference acts on the whole module $\mathcal H_a^{\rm cl}$, and the canonical reference square dominates $\sum_{A\in a}H_{m_A}$ after the usual graded factorization.

## Universal conditional continuation

The following requirements are part of the construction, not optional choices of implementation.

* Every $\delta_k,L_k$ and every stop profile depends only on $k$ and the fixed initial rank $N$.
* The selector (16) is symmetric in the unordered current physical leaves and uses their full radii and the common total radius.
* The original map, floor, band, gate, and scalar profile for each rank is fixed once and used on every occurrence of that rank. All its axis and ordering labels are retained.
* At a current physical partition $a$, continuation uses no ancestor denominator, past selector decision, or history-specific threshold.

Consequently, after honest constant graded identification, any two macro histories reaching $a$ at stage $|a|$ have literally the same future conditional forest on $\mathcal H_a^{\rm cl}$. Denote that forest, or an analysis/synthesis compression formed from it, by $\mathcal C_a(Z_a)$. Use the common Jacobi convention that keeps the existing macro coordinates $Z_a$ as spectators and appends each new child's relative center inside its parent factor. In this convention $\mathcal C_a$ is fiberwise in $Z_a$: future maps act inside the persistent blocks. Dependence on $Z_a$ through the common $B$ is allowed. The symmetric rule is equivariant under any remaining constant permutation of the persistent physical blocks.

Each original child map is even on its own physical block. Scalar cutoffs and selectors preserve all block parities, and a refined block's parity is the product of its descendant parities. Thus $\mathcal C_a$ is even in each persistent block, with the genuine constant graded permutations understood. It also acts trivially on the existing center Clifford factor.

Let $K_{\infty,ST}(Z_a)$ be a leading macro connection mixing two compatible ancestor labels and acting only on center, label, and conserved cluster parity factors. Since the same $\mathcal C_a$ occurs on every such label,

$$
K_{\infty,ST}\mathcal C_a
=\mathcal C_a K_{\infty,ST}.
\tag{27}
$$

For an analysis map between label spaces, this is the corresponding intertwining identity with the identity lift of $K_\infty$ to future labels. Mere evenness would not prove (27) if the conditional forests were different operators $\mathcal C_{a,S}$ and $\mathcal C_{a,T}$. The universal rule is what excludes that leading difference. Nor does (27) assert $[D_{Z_a},\mathcal C_a]=0$: actual center derivatives of moving-radius profiles and conditional maps remain in the source/current formula.

## Actual scalar compatibility and parameter order

On a terminal physical stratum, the residual block-scalar torus has no fixed vector in any interblock Hom space. Hence a gauge-invariant scalar with one of the common restrictions above has zero first interblock fast jet, even when every retained $Y_A$ is noncommuting. The original scaled slice estimates give, at fixed cover parameters,

$$
\begin{aligned}
\chi(Y,Z,t)-\chi(Y,Z,0)&=O(|t|^2/B^2),\\
D_{Y,Z}\{\chi(Y,Z,t)-\chi(Y,Z,0)\}&=O(|t|^2/B^3),\\
D_t\chi&=O(|t|/B^2).
\end{aligned}
\tag{28}
$$

The same estimates apply to the selector coefficients; their persistent-tuple dependence is additionally recorded in (26). Opening a persistent block uses its exact trace-norm decomposition into descendant slow tuples, descendant relative centers, and fast normals. Consequently (9) continues to have the same restriction after any genuine further refinement.

Equations (8) and (20) are exact on common terminal strata. Every actual stagewise scalar column has its exact quadratic identity, but the intervening fast maps retain their Gram defects. In particular, $G(\chi u)$ is not silently replaced by $\chi^{\rm terminal}Gu$. The difference is the scalar extraction commutator controlled by (28), with the normal derivative retained when a charge is applied. The actual shared-kernel comparison and full Gram identity are the analytic interfaces for these errors.

The hierarchy permits an epsilon-first finite recursion. At level $k$, $\kappa_k=a_{k-1}/\sqrt N$ and every earlier threshold are already fixed. First choose $\delta_k$ to satisfy (4) and the desired small shared-kernel coefficient. Then choose $L_k$ large enough for the logarithmic source coefficient on the actual canonical product allocation. Use the maximum allocation over the finitely many physical patterns at that level; normalized original scalar-label norms are retained. The ordinary selector can increase a later canonical allocation constant, so the next level's $L$ is chosen afterward. No later threshold is used to define the current gap collar.

After all levels are fixed, choose the exterior threshold (18), take the low-energy limit, and then take any required fixed-inner-radius truncation limit. Earlier strong sources are transported by contractions and normalized scalar columns. The source proof must retain that contractive inheritance; it must not multiply an earlier small source by an unbounded collection of later derivative constants. Those later fixed constants can occur in strict higher-power energy or inner-radius remainder terms. This construction supplies the required geometry and common continuation for that bookkeeping, while leaving the induction's quantitative kernel and source estimates explicit.

## Coherent stopping source

At an active $k$-block state, let $K_k$ be the complete incoming retained connection and let $S_k=(c_k,s_k)^t$ be the stop/continue column, with its radii evaluated in that state. Use the two unchanged copies $K_k^\oplus=\operatorname{diag}(K_k,K_k)$ as the retained connection after this scalar operation. The exact equation is

$$
\boxed{
(T_k^\oplus-K_k^\oplus)S_k
-S_k(T_k-K_k)
=[T_k,S_k]-[K_k,S_k].
}
\tag{29}
$$

The first commutator has the logarithmic source bound. The second is strictly lower order because the cutoffs have the same common physical restriction on every compatible active history. This convention retains every original mixed root and axis block inside each copy. It does not create an unresolved leading block between a stopped coarse copy and a later refined copy.

Here the common-restriction statement is used on the actual active collar, not asserted on arbitrary ambient coefficients whose earlier continuation factors would vanish. The actual active coefficient carries the previous sine factors. Equations (19)–(20), with the original hard gates, imply that its exterior support lies in a fixed buffer of the region where every earlier coarse radius is at least its inner threshold. An earlier unvisited coarse plateau would force the path to visit that partition and give a zero continuation factor, exactly as in the proof of (20). Bounded hard normal variables only require enlargement of the fixed exterior radius.

Let $\Xi_{k,+}$ be a smooth buffer of this active region, equal to one on that actual support. On a nonconstant stopping collar $a_kB\le r_p\le\delta_kB$, the previous residual and selected-gap argument force every compatible $k$-stage history to describe the same physical partition $p$. Their two cutoff values thus differ only by the actual retained-coordinate shift $O(|t|^2/B)$ and the scalar second jet (28). Outside that collar the cosine is constant zero or one and the sine is constant one or zero; a nonzero commutator is still covered by the same buffered comparison. The inherited hard kernel has amplitude $O(B^{-1})$, while the cutoff difference is $O(|t|^2/B^2)$. Therefore

$$
\boxed{
\|B^3[K_k,c_k]\Xi_{k,+}\|
+\|B^3[K_k,s_k]\Xi_{k,+}\|
\le C_{N,\mathrm{fixed\ parameter}}.
}
\tag{30}
$$

The finite inner region is covered by the original bounded connection and enlarged fixed constant. The bounded squared-radius displacement (19) gives the equivalent input-weighted row with $B^3$ on the right of the commutator, as recorded explicitly in [the separate-copy kernel estimate](fixed-partition-cluster-connection.md#separate-scalar-copies-with-the-full-inherited-connection). Equation (30) is the buffered active-collar row needed in (29); an unrestricted operator bound on every unlocalized history space is unnecessary. Local scalar selector connections commute with these scalar cutoffs exactly; their later compressions are among the same actual hard kernels. No mixed original scalar label is omitted in (30).

For any available global-weight allocation $\|B^{-s}\eta_E\|\le C_sE^{s/2}$ with $1<s\le3$, (30) makes the second term in (29) $O_{\mathrm{parameter}}(E^{s/2})=o(\sqrt E)$. Only $[T_k,S_k]$ contributes the tunable leading logarithmic coefficient. Earlier source vectors are copied isometrically by $S_k$ and then transported contractively by later actual maps, as required by the parameter order above.
