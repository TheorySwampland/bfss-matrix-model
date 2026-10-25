# Binary fifth-order scalar source

Date: 2026-10-25. Batch: 098. The [entry](../ENTRY.md) was read in full and the published batch-097 status inspected. This note inventories the constant scalar coefficient $c_0/m^5$ in the globally plus-Yukawa, single positive-Gram, true-normal Cartesian reduction. The complete neutral fiber is retained. The coefficient means the neutral Clifford scalar in the Weyl symbol at $B=p_B=p_C=0$, before a further slow-coordinate or physical-current reorganization.

The new bounded calculation gives the pure fast-quartic self-return $-945/(4m^5)$ and the separate scalar $66/m^5$ in the already determined canonical force-frame comparison. These are [specified contributions](binary-fast-quartic-return.md), not a value of $c_0$. The remaining contractions below are open. In particular the scalar compatibility target $105/4$ is not used to assign any missing coefficient.

## Exact operator to expand

The source is the actual half-density Hamiltonian, not a frozen Yukawa/gauge polynomial alone. In the notation of [the physical kinetic source](binary-physical-kinetic-source.md), its kinetic part is

$$
T_{\mathrm{flat}}=\frac12\mathcal D^*G\mathcal D+V_j,
\qquad
V_j=\frac14\operatorname{div}_{\nu}(G\,d\log j)
+\frac18|d\log j|_G^2,
\qquad
j=|\det\mathsf H|.
\tag{1}
$$

Here $G$ and $\mathsf H$ are given by the exact inverse differential of [the binary normal geometry](su3-explicit-binary-normal-geometry.md#exact-differential-and-density). The normal connection $C_t$, coarse orbital differential and its divergence are retained. Physical equivariance supplies the full off-block fermion gauge action; the residual child condition remains $L^c+S_N^c=0$. Neither operation permits setting all orbital or child derivatives to zero before their products are formed.

At the scalar base set $y=m^{-1/2}z$, $P=I_0I_0^*$, $Q=1-P$ and $R=Qh_0^{-1}Q$ with $H_f=mh_0$. The lowest sources include

$$
\begin{array}{c|c|c}
\text{source}&\text{size on a fixed fast column}&\text{neutral degree}\\ \hline
V_Y&m^{-1/2}&1\\
V_g&m^{-2}&\le2\\
V_{4,f},\ \text{scalar geometric and density source}&m^{-2}&0\\
-i(\nabla I_0)\cdot p&m^{-1}p&0\\
H_{pg},\ -i(\nabla X_Y)\cdot p&m^{-5/2}p&1.
\end{array}
\tag{2}
$$

The leading graphs have $X_Y=O(m^{-3/2})$, a second static graph of size $m^{-3}$, and $X_p=O(m^{-2}p)$. Every derivative in (2) is the true normal derivative, including its action on the fast polynomial. The scalar Born–Huang term and its complementary column are obtained by applying the slow part of (1) to $I_0$; they are not a separate potential to add twice.

## Frozen return and fold

One part of the calculation can be organized by a pointwise frozen fast operator

$$
m\bigl(h_0+\lambda W+\lambda^2 A+\lambda^3 B_3+\lambda^4 C_4\bigr),
\qquad \lambda=m^{-3/2},\qquad W=m^{1/2}V_Y.
\tag{3}
$$

Here $A$ must contain every order-$m^{-2}$ operator assigned to this frozen piece, including its action on complementary columns. $B_3$ and $C_4$ denote any direct sources at orders $m^{-7/2}$ and $m^{-5}$ assigned to the same piece. A pointwise Born–Huang expectation alone does not specify the required complementary operator. Derivative terms that have not actually been transferred into (3) remain in the differential ledger below.

For $PWP=0$ and $RWP=WP/2$, the normalized fourth coefficient of (3) is

$$
\begin{aligned}
K_4^{\mathrm{fr}}={}&-Z_A^*RZ_A+\frac14PWAWP
-\frac12\{M_2,K_2\}\\
&+PC_4P-PWRB_3P-PB_3RWP,\\
Z_A={}&Q(A-WRW)P,\qquad
K_2=PAP-PWRWP,\qquad M_2=PWR^2WP=48I.
\end{aligned}
\tag{4}
$$

This extends the [frozen-core identity](binary-fifth-order-neutral-quartic-ledger.md#normalized-fourth-return) without discarding scalar grade. It displays all four-Yukawa, two-$A$, three placements of two Yukawa vertices and one $A$, direct fourth-source, and first/third-source cross words for that frozen decomposition. If $A=G+U+S$ denotes gauge, pure fast quartic and the remaining scalar fast operator, then $-Z_A^*RZ_A$ includes all pairwise crosses among $QGP$, $QUP$, $QSP$ and $QW^2P/2$. The central word $PWAWP/4$ also needs all three parts. Knowledge of their vacuum means does not determine these contractions.

The folded normalization term in (4) cannot be omitted at scalar grade. For the restricted $W,G$ core alone, the accepted inputs give $K_2=(24-96)I=-72I$, so its fold is $+3456I$. This is a subtotal in that restricted core, not a summand that may be added unchanged after its source decomposition is enlarged. The accepted complete order-two scalar cancellation is

$$
54+42+0-96=0,
\tag{5}
$$

with the terms identified in [the vacuum coefficient](binary-vacuum-coefficient.md#static-coefficient). The older affine split of the net gauge/density zero into $+24$ and $-24$ does not identify the separate true-normal operators. Neither (5) nor $M_2=48I$ cancels derivative contributions from the positive graph metric.

The new exact quartic calculation determines only the $U$ self-word in (4):

$$
-P U R U P=-\frac{945}{4}I,
\qquad
\|QU P\|^2=504,
\quad
\|(UP)_{N_b=2}\|^2=441,
\quad
\|(UP)_{N_b=4}\|^2=63.
\tag{6}
$$

The gauge and scalar-geometric crosses, the central $WUW$ word, the scalar contraction of the four-Yukawa/gauge core, and the consistently enlarged fold are not evaluated here.

## Direct geometric jet

The exact formula (1) supplies direct order-five terms in addition to its order-two vertices. At $B=0$ the density already illustrates the necessary depth. Since $S=m^2I$ and $C_\ell=\mathcal A_0^*/m$,

$$
\log j=4\log m-\operatorname{tr}D
-\frac12\operatorname{tr}D^2+\cdots,
\qquad D=\frac{\mathcal A_0^*\mathcal A_0}{m^2}.
\tag{7}
$$

Thus two fast derivatives of the quartic-$Y$ term, two slow derivatives of the quadratic-$Y$ term, and the corresponding products of density gradients can all have order $m^{-5}$ after Gaussian compression. The metric in (1), including its mixed blocks, multiplies and differentiates these terms. The next $Y^2$ coefficient of the inverse orbit metric likewise gives an order-$m^{-5}$ Gauss-square expectation. Its scalar Clifford contraction is not excluded by the degree argument used for the quartic neutral sector.

The required direct geometric quantity is the scalar constant Weyl coefficient of the full order-five jet of (1), after its lower jets already assigned to (3) or to a return are subtracted. Equation (7) is a source identifier, not a separate additive density answer: taking its flat fast Laplacian alone would miss the metric, slow and mixed divergences. This direct jet has not been contracted in the present batch.

## Differential return and positive normalization

Ordinary differentiation of the nonlinear static dressing contributes scalar grade at the same order. With the positive-normalized static column expanded through its second graph, the kinetic compression contains the complete versions of

$$
\frac12\sum_a(\nabla_aX_Y)^*\nabla_aX_Y,
\qquad
\operatorname{Re}\sum_a(\nabla_aI_0)^*\nabla_aX_2,
\qquad
\nabla_a\bigl(X_Y^*X_Y\bigr),
\tag{8}
$$

as well as the $G-I$ cross terms and complementary derivative returns. Here $a$ runs over center and child coordinates. The last expression indicates the derivatives of the Gram factor; its actual ordered coefficient must be obtained from the normalized operator, not inserted as a multiplication term by itself. The second graph in (8) includes the scalar fast sources, which were irrelevant to the previous Clifford-degree-four inventory. The leading metric is $X_Y^*X_Y=48m^{-3}I$ at $B=0$, but its center derivatives and second child jet are relevant at order five.

Mixed gauge-momentum terms also act on the section and on its graph. For example $H_{pg}=O(m^{-5/2}p)$ acting on a section derivative of size $m^{-1}$ produces an odd complementary source of size $m^{-7/2}$; its return with $V_Y$ has order $m^{-5}$. Such a source can be placed in $B_3$ in (3) only after that differential action is performed. It must then be removed from the differential subtotal. This is one reason a frozen $W,G$ contraction alone cannot determine $c_0$.

The common child potential is also retained throughout elimination. In particular the linear child Yukawa $V_F(B)$ has nonzero forces $F_a=\partial_{B_a}V_F$ even at $B=0$. The momentum graph produces the static force column $m^{-3}R^2d_aF_a$, where $d_a=m\nabla_aI_0$. Its isolated squared norm is not an extra scalar contribution: the normalized symmetric inverse expansion cancels that force square, leaving nested commutators. The [child connection source](binary-fifth-order-child-connection-source.md#second-common-yukawa-insertion) retains the resulting second common insertion and its operator order. Its specified $Bp$ commutator terms have zero ordering divergence in their contracted sums.

The independent comparison between sequential dressing and the single positive-Gram graph has already fixed $\kappa_{ea}=F_{ea}/4$ and $\kappa_{\alpha a}=5F_{\alpha a}/16$. The new scalar contraction gives

$$
\left[\frac12\sum_a\{\kappa_a,F_a\}\right]_0=66.
\tag{9}
$$

This is a scalar contribution of that specified frame comparison. The rest of the sequential scalar reduction is still required. When the single canonical graph is calculated directly, (9) is already inside that calculation and must not be added again.

## Ordered extraction

The distinction between a constant Weyl coefficient and a frozen multiplication operator matters in this ledger. The [certified scalar child metric](binary-fifth-order-child-metric-exact.md) has an $m^{-5}B^2p_B^2$ symbol. In a divergence-ordered operator the conversion to Weyl form includes its second child derivatives. Center-dependent order-$m^{-3}p_C^2$ coefficients likewise admit order-five scalar lower terms after two center derivatives. Mixed center/child coefficients require their mixed derivatives. They must be composed and ordered before $B=p=0$ is imposed.

These lower terms are contained in the full block calculation below. They are not extra corrections to add to an already Weyl-ordered result. The neutral-bilinear $Bp_B$ sector creates at most Clifford degree two under ordinary ordering, but its later physical-current/Gauss rewrite has its own lower scalar contractions. That physical representative must be compared with the Cartesian $c_0$ only after all current and Casimir partners are included. The known quartic Gauss identity does not by itself determine a scalar energy shift.

For an unambiguous way to close every remaining entry, trivialize the quadratic range and its complement and write the full operator (1), its potentials and all normal derivatives in blocks $H_{PP},H_{PQ},H_{QP},H_{QQ}$. The formal complementary graph satisfies

$$
H_{QP}+H_{QQ}X-XH_{PP}-XH_{PQ}X=0,
\qquad \mathcal M=1+X^*X,
\tag{10}
$$

and its single positive-Gram retained operator is

$$
H_{\mathrm{can}}
=\mathcal M^{1/2}(H_{PP}+H_{PQ}X)\mathcal M^{-1/2}.
\tag{11}
$$

Products and adjoints in (10)–(11) are differential-operator products and adjoints on half-densities. In a symbol implementation they are Weyl products, including derivatives of the projections and frame. The desired number is exactly

$$
c_0=\left[\operatorname{Coeff}_{m^{-5}}
\sigma_{\mathrm W}(H_{\mathrm{can}})
\right]_{B=p_B=p_C=0,\ \mathrm{Cl}\,0},
\tag{12}
$$

Here $\operatorname{Coeff}_{m^{-5}}$ removes the displayed inverse-mass power. The leading inverse in (10) is only the positive fast inverse. No child spectral inverse or choice of neutral occupation is used. Equations (10)–(12) give an exhaustive operator prescription; equations (3)–(9) partition its sources only if their overlaps are subtracted consistently.

## Completion boundary

The remaining scalar work consists of the complete frozen scalar contraction with all order-two scalar sources and its fold, the direct higher geometric/density/gauge jet, the ordinary and force-dependent differential return with positive normalization, and the ordered lower terms of the already identified momentum tensors. Each is fixed by the actual operator and graph prescription above; none is fixed by the previously completed neutral quartic alone.

The present batch evaluates the bounded quartic self-return (6) and the separate frame scalar (9), with exact finite color/Gaussian checks. It does not sum a complete $c_0$, infer cancellation from a compatibility target, improve the order-five remainder, or make a spectral conclusion. The new source organization and its remaining contractions await independent review.
