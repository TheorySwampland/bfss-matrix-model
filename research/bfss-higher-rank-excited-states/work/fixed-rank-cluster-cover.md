# Fixed-rank cluster cover

Date: 2026-10-14. Batch: 044. Status: a finite-dimensional cover, overlap, and physical localization argument for each fixed matrix rank. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review. This note does not assert an all-rank analytic deformation theorem.

## Result and convention

Fix $N\ge2$. Use the trace metric on nine traceless Hermitian $N\times N$ matrices and write

$$
\rho=|X|,\qquad
V(X)=\tfrac12\sum_{i<j}\|[X_i,X_j]\|^2,
\qquad
\mathcal K_N=\{V=0,\ |X|=1\}.
$$

Constants below may depend on $N$, fixed normalized shape margins, and fixed fast widths. No uniformity as $N\to\infty$ is claimed.

There is a finite invariant exterior cover by scalar cluster charts for proper partitions of $N$, together with a region where $V\ge c\rho^2$. A chart has the actual normal coordinate

$$
X=C+B+Y,\qquad
C_i=\sum_a c_{ai}P_a,\qquad
B_i\in\bigoplus_a\mathfrak{su}(n_a),\qquad
\sum_i(c_{ai}-c_{bi})Y_i^{ab}=0.
\tag{1}
$$

Its fixed center shape satisfies $\min_{a\ne b}|c_a-c_b|\ge g|C|$, and its relative widths satisfy $|B|+|Y|<\epsilon|C|$, with $\epsilon$ sufficiently small compared with $g$. Every child is retained in full within that cone. Fixed absolute fast cutoffs are imposed only on $Y$.

The relative margins can be chosen so that all active partitions at a commuting overlap form a refinement chain. At a noncommuting overlap this is a statement about compatible reference flags and their smooth continuations, not an assertion that arbitrary actual projector families commute or have literal intersections.

## Finite normalized hierarchy

The commuting set $\mathcal K_N$ is compact. Simultaneous diagonalization describes its points by $N$ joint eigenvalue vectors in $\mathbb R^9$, counted with multiplicity and with zero total mean. A scalar stratum is indexed by an unordered proper partition $(n_1,\ldots,n_r)$ with $r\ge2$. Its boundary in $\mathcal K_N$ consists of strata obtained by merging centers and therefore having fewer blocks. A one-center tuple is zero and does not occur on the unit sphere.

Construct neighborhoods in increasing order of the number of centers. The two-center strata are compact. Choose small invariant neighborhoods with inner and outer margins. Having treated every stratum with fewer than $r$ centers, remove their smaller open neighborhoods from the closure of each $r$-center stratum. The remainder is compact and belongs to the genuine $r$-center stratum, so its distinct center vectors have a positive minimum separation. Choose its relative normal tube, again with nested margins. Continue through $r=N$.

There are finitely many partition types and finitely many compact shape pieces. This gives a finite cover of $\mathcal K_N$. The relative widths can be decreased at each stage to meet any prescribed finite collection of local cone requirements; the later trimmed shape constants are then chosen after those decreases. All shapes are enlarged slightly inside their stratum before taking normal coordinates, so an artificial shape boundary does not enter the normal-foot construction.

The scalar stratum is a smooth embedded manifold modulo equal-size permutations. Its tangent consists of center variations and off-block gauge directions. The off-block flag Hessian is a negative sum of $|c_a-c_b|^2|u_{ab}|^2$, giving a uniform normal tube on each trimmed compact set. This is the same finite-dimensional flag argument explicitly recorded for SU(4) in [cluster cover](su4-cluster-cover.md#intrinsic-coordinate-and-external-curvature), with arbitrary fixed block ranks in the displayed Hessian. Its normal space is exactly (1). Homogeneity gives bounded first coordinate derivatives and inverse-radius higher derivative bounds.

## External coercivity

Let $\mathfrak n$ denote the off-block color space. With $(L_CY)_{ij}=[C_i,Y_j]+[Y_i,C_j]$, the normal condition in (1) gives the root-pair identity

$$
\|L_CY\|^2
=\sum_{a<b}|c_a-c_b|^2\|Y^{ab}\|^2
\ge g^2|C|^2|Y|^2.
\tag{2}
$$

The exact off-block curvature is

$$
\Pi_{\mathfrak n}[X,X]
=L_CY+L_BY+\Pi_{\mathfrak n}[Y,Y],
\qquad
\|L_BY\|\le C_N|B||Y|.
\tag{3}
$$

Also $\|[Y,Y]\|\le C_N|Y|^2$. Choosing the relative width sufficiently small compared with $g$ proves

$$
\boxed{V(X)\ge c_{N,g}\rho^2|Y|^2.}
\tag{4}
$$

No commutativity of a child was used. In particular the off-block quadratic term in (3), present for three or more blocks, has not been omitted.

The diagonal projection gives the additional exact comparison

$$
\Pi_{\mathfrak k}[X,X]=[B,B]+\Pi_{\mathfrak k}[Y,Y],
\qquad
\sum_a V(B_a)\le C_N(V(X)+|Y|^4)\le C_{N,g}V(X).
\tag{5}
$$

The last inequality uses the relative fast width and (4). This prevents hidden cancellation of a child quartic by the quadratic fast bracket.

## Fixed width and partition

Choose homogeneous invariant shape cutoffs $\eta_j$ supported strictly inside the finite relative charts, with $\sum_j\eta_j^2\ge s_0>0$ on a normalized neighborhood of $\mathcal K_N$. Outside that neighborhood, normalized compactness gives $V\ge v_0\rho^4$.

Choose fast cutoffs $\beta_j=1$ on $|Y_j|\le K$ and zero on $|Y_j|\ge2K$, inside larger fixed local fast tubes. From (4), there is $\delta>0$ such that, for sufficiently large $\rho$,

$$
V(X)\le2\delta\rho^2
\quad\Longrightarrow\quad
\sum_j\eta_j^2\ge s_0
\quad\text{and}\quad
\beta_j=1\text{ for every active }\eta_j.
\tag{6}
$$

With $h=0$ below $\delta$ and $h=1$ above $2\delta$, put

$$
\psi=h(V/\rho^2),\qquad
D^2=\sum_j\eta_j^2\beta_j^2+\psi^2,\qquad
\chi_j=D^{-1}\eta_j\beta_j,\quad\chi_\infty=D^{-1}\psi.
\tag{7}
$$

Then $D$ is uniformly positive and the squared sum of the $\chi$ is one. Their gradients split into $O(\rho^{-1})$ homogeneous shape derivatives and bounded derivatives supported where $V\ge c\rho^2$. For the potential cutoff this follows from $|\nabla V|\le C_N\rho\sqrt V$ on its transition; for a fast cutoff it follows from (4). A smaller potential threshold gives a larger coercive collar. Add one compact interior piece with a radial squared partition.

Thus every point outside the fixed-fast-width channel tubes is coercive as claimed. No global bound involving the distance to the entire singular commuting variety is used. The invariant functions can be obtained by compact-group averaging, and the unordered flag construction already respects equal-block permutations. Slow-base support margins permit a separate slow cutoff before a local Dirichlet boundary.

## Chain at a commuting overlap

Let $x_1,\ldots,x_N$ be the joint eigenvalue vectors of a commuting tuple, including multiplicities. For a block partition $\mathcal P$, define

$$
D_{\mathcal P}=\max_{A\in\mathcal P}\operatorname{diam}\{x_a:a\in A\},
\qquad
G_{\mathcal P}=\min_{A\ne B}\min_{a\in A,b\in B}|x_a-x_b|.
\tag{8}
$$

A scalar chart can be narrowed, including its closure margin, so that

$$
D_{\mathcal P}<\tfrac14G_{\mathcal P}
\tag{9}
$$

at every commuting point of its support. Indeed an internal eigenvalue displacement is bounded by $|B|$, so $D_{\mathcal P}\le2|B|$, while $G_{\mathcal P}\ge\min|c_a-c_b|-2|B|$. A width small compared with the chart gap proves (9). At a commuting point, (4) forces $Y=0$, so its intrinsic flag really groups joint eigenspaces; a repeated joint eigenvalue cannot be split between externally separated blocks.

For any $t\in(D_{\mathcal P},G_{\mathcal P})$, form the graph whose edges connect joint eigenvalues at distance less than $t$. Its connected-component partition is exactly $\mathcal P$: each block is already a complete graph, and no edge joins different blocks. Connected components of this graph become only coarser as $t$ increases. Hence any two partitions satisfying $D<G$ are comparable, and all active partitions at a commuting overlap form a chain. The finest one is their common refinement.

This observation rules out crossing cluster patterns on the commuting locus without making a rank-five exception. It also excludes incomparable equal-depth patterns there. Finite normalized overlap pieces whose closure has no compatible commuting reference are compact away from $\mathcal K_N$ and thus satisfy $V\ge c\rho^4$.

Around a compatible commuting overlap, choose a smaller patch in the finest active chart. There are finitely many possible incidence patterns and a finite compact subcover. The finer normal tube retains arbitrary noncommuting terminal children. Its own estimate (4) puts the part outside a fixed finer fast width into the coercive region. This supplies the common local geometry needed on low-potential overlaps. It does not identify noncommuting flag projectors by taking their literal intersections.

## Common fine base

Fix the finest reference partition $\mathcal R$ in one such patch and set its external fast coordinate to zero:

$$
b_{\mathcal R}=C_{\mathcal R}+\bigoplus_{a\in\mathcal R}B_a.
\tag{10}
$$

The terminal $B_a$ may be noncommuting. If $\mathcal P$ is an active coarsening of $\mathcal R$, summing the fine projectors over each coarse group makes (10) exactly block diagonal. That grouped flag is stationary for the coarse scalar normal-foot problem. On the chosen narrow overlap it lies in the nondegenerate unique coarse flag neighborhood, so it is exactly the intrinsic coarse flag of (10). This uses stationary normal-foot uniqueness, not merely the smallness of a projector commutator.

For $X=b_{\mathcal R}+Y_{\mathcal R}$, smooth homogeneous flag estimates give a coarse-flag change $O(|Y_{\mathcal R}|/\rho)$. Any gauge alignment between actual flags must still be constructed through the external Gram inverse; its existence and derivative estimates are analytic-coordinate input separate from the chain lemma.

The common base (10) is sufficient to state the required recursive value identity:

$$
b_{\mathcal R}\longmapsto
e^sC_{\mathcal R}+\bigoplus_a\Phi_{n_a,s}(B_a).
\tag{11}
$$

Geometry proves the common block identification. It does not, by itself, prove that independently blended lower-rank maps all restrict to (11). That value identity and its normal derivative compatibility must be maintained in a separate analytic induction. A bounded correction $\Phi_{m,s}(B)-e^sB$ alone would not imply it.

## Intermediate child threshold

Suppose the already chosen lower-rank constructions have coercive transition thresholds $\nu_m>0$: a coercive child branch of size $m$ is supported where $V_m(B)\ge\nu_m|B|^2$. There are finitely many relevant sizes and shape margins for fixed $N$.

If a coarse group contains at least two distinct fine blocks, its child radius is bounded below by a fixed multiple of the global radius. Indeed, with weighted mean $\bar c_G$,

$$
\sum_{a\in G}n_a|c_a-\bar c_G|^2
=\frac1{n_G}\sum_{a<b\in G}n_an_b|c_a-c_b|^2
\ge c_Ng_{\mathcal R}^2\rho^2.
\tag{12}
$$

Adding the orthogonal terminal internal tuples cannot decrease that radius. For such an intermediate child, (5), or its fixed-width version, gives

$$
V_m(B_G)\le C_N\bigl(V(X)+K^4\bigr).
\tag{13}
$$

At $Y_{\mathcal R}=0$ the additive fast term is absent. If this child were in its coercive transition, (12)--(13) would force

$$
C_N\bigl(V(X)+K^4\bigr)
\ge\nu_m c_Ng_{\mathcal R}^2\rho^2.
\tag{14}
$$

Choose the global low-potential threshold $\delta_N$ below one half of the minimum of these finitely many positive coefficients divided by $C_N$, and then increase the exterior radius to absorb $C_NK^4$. Equation (14) is incompatible with $V(X)\le\delta_N\rho^2$. Thus no such intermediate child uses its coercive ordinary-dilation branch on the global low-potential overlap.

A terminal fine child is not subject to (12); its entire previously defined map remains in (11). Low-channel transition branches of an intermediate child can also remain active. Their common value and normal jet still require the analytic compatibility just distinguished from geometry.

## Physical cutoff estimate and scope

For the actual physical form at fixed rank, $q_N=T+V+V_F\ge0$ and $\|V_F(X)\|\le C_N\rho$. The scalar IMS argument with $m=\tfrac12\langle X\rangle^{-1/2}$ gives

$$
\|\langle X\rangle^{-1/2}\nabla u\|
\le C_N\|u\|_{\mathcal Q_N}.
\tag{15}
$$

On the coercive collar, an invariant bounded-gradient localization controls the separate kinetic energy and $\rho^2$-weighted norm. Consequently the exact cutoff commutator of any actual bounded-metric common-domain coordinate deformation satisfies

$$
\|[H_{N,\theta},\chi]\|_{\mathcal Q_N\to\mathcal Q_N^*}
\le C R^{-1/2}
\tag{16}
$$

on the noncompact support $\rho>R$; its bounded-gradient coercive part is $O(R^{-1})$. Bounded-interface terms are compact by local $H^1$ control and Rellich. The precise scalar commutator and half-density cancellation are the dimension-independent calculations in [SU(4) cluster cover](su4-cluster-cover.md#actual-form-commutator).

There is no new obstruction at rank five in the finite cover, curvature bound, chain criterion, or child-threshold exclusion. These statements do not establish the missing analytic induction: actual common-base values, aligned normal jets, uniform individual transformed-charge bounds, and the resulting global common-form realization must be proved for the chosen recursively blended maps. No all-rank Fredholm or spectral conclusion is asserted here.
