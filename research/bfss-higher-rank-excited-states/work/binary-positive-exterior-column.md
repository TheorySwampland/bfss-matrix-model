# Binary positive exterior column

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) and current next step 2 were read fully. The corrected positive-window physical column now has one coherent exterior realization. Its response parameter, proper child cutoffs, bounded fast graph and normal-form map all use the actual center radius. There are no separate annular columns to match. Exact physical normalization survives globally, and every derivative of the moving response and cutoff is retained.

For a fixed finite complete positive child window, the exterior column $\mathbb W_R^{\rm ext}$ is isometric on its coefficient space and obeys

$$
\boxed{
\|(H_{\rm phys}\mathbb W_R^{\rm ext}
-\mathbb W_R^{\rm ext}H_{W,R})f\|
\le C_W\sum_{|\mu|\le J}
\|r^{-5-\epsilon}p_C^\mu f\|,
\qquad \operatorname{supp}_C f\subset\{r>R\}.
}
\tag{1}
$$

Here $r=|C|$, $J$ is fixed and $\epsilon>0$ is the fixed source exponent specified below. The source estimate retains complete physical child and fast output. Only the original inner center cutoff is needed when applying this column to a global reference evolution. The same batch's center estimate then gives an all-time outgoing parent comparison of order $R^{-2}$, as stated at the end. This does not exclude the higher-rank point spectrum. These deductions await independent review.

## One radial coefficient family

Let $P$ be a fixed finite sum of entire positive physical eigenspaces of $H=H_2$, with all center Clifford components retained, and put $Q=1-P$. Use the same full force multiplier and finite reference as in the [physical response graph](binary-positive-physical-response-graph.md):

$$
\mathcal M=\frac14\bigl(|\nabla U|^2+V_F(\nabla U)\bigr),
\qquad
H_{W,R}=T_C+H|_P+a_R(C)P\mathcal MP.
\tag{2}
$$

The nonnegative coefficient $a_R$ has only an inner smoothing, equals $m(C)^{-5}$ for $r\ge R$, and satisfies the derivative bounds of that construction. Here $m(C)=\sqrt{3/2}r$.

On the exterior use the actual radius, with no choice of an annular scale:

$$
\delta(C)=r^{-q},
\qquad K(C)=r^{1/4},
\qquad \Lambda(C)=K(C)^2=r^{1/2}.
\tag{3}
$$

The exponents are those of the finite source construction: for a fixed source index $N\ge4$, set $q=1/[2(3N+1)]$, $\epsilon=q/2$ and $J=N+64$, increasing fixed center graph orders if needed before fixing $N$. In particular $q<1/4$ and $q(3N+1/2)<1/2$.

Let $X_\delta=\sum_e(H-e-i\delta)^{-1}Q\mathcal MP_e$ be the complete response and $B_\delta=i(X_\delta-X_\delta^*)$. Define the radial unitary and proper child localization by

$$
V(C)=e^{ia_R(C)B_{\delta(C)}},
\qquad
T(C)=\chi_{2K(C)}\vartheta(p_B/\Lambda(C))\chi_{K(C)}.
\tag{4}
$$

The new [radial response theorem](binary-positive-radial-response.md) proves, for each fixed derivative order,

$$
\begin{aligned}
\|\rho^s\partial_B^\nu\partial_C^\mu X_{\delta(C)}\|
&\le C_{s,\nu,\mu}r^{-|\mu|}
\delta(C)^{-(s+2|\nu|+1/2)},\\
\|\mathcal M\partial_C^\mu X_{\delta(C)}\|
&\le C_\mu r^{-|\mu|}\delta(C)^{-7/2}.
\end{aligned}
\tag{5}
$$

The result follows from analytic resolvent derivatives before applying the chain rule. Each derivative of $\delta(C)$ supplies the factor of $\delta$ needed to cancel the additional inverse power from that resolvent derivative. Derivatives of $K$ and $\Lambda$ in $T(C)$ are included as well. On $VP$, those differentiated cutoff terms are smaller than every prescribed inverse power of $r$ in each fixed source norm. This uses $K\delta\to\infty$ and $\Lambda\delta^2\to\infty$, not vanishing of the uncut response.

The exact center connection of the varying response is

$$
\begin{aligned}
G(C)&=a_R(C)B_{\delta(C)},\\
\mathcal A_j(C)
&=-iV(C)^*\partial_jV(C)
=\int_0^1e^{-isG(C)}\partial_jG(C)e^{isG(C)}\,ds,\\
V^*T_CV&=\frac12\sum_j(p_{C,j}+\mathcal A_j)^2.
\end{aligned}
\tag{6}
$$

In particular $\partial_jG=(\partial_ja_R)B+a_R(\partial_j\delta)\partial_\delta B$. Both summands remain. On $r>R$,

$$
\|\mathcal A_j\|\le Cr^{-6+q/2},
\qquad
\|\partial_k\mathcal A_j\|\le Cr^{-7+q/2},
\qquad
\left\|\sum_j\mathcal A_j^2\right\|\le Cr^{-12+q}.
\tag{7}
$$

Thus varying the response adds a genuine center current of the same allowed order as the coefficient derivative. It does not create an uncontrolled derivative of a frozen parameter.

## Common exterior graph

Construct the column on the coefficient Hilbert space over

$$
\Omega_R=\{C:r>R/16\}.
\tag{8}
$$

The global binary bundle is the injective true-normal bundle in [the normal-foot theorem](su3-numerical-binary-normal-foot.md), equations (3) and (27)–(29): $r>2^{20}$, $|B|<2^{-12}r$ and $|Y|<1$. Increase $R$ once so that the full enlarged child support, a fixed multiple of $r^{1/4}$, lies in that region throughout $\Omega_R$. Take the common fast normal cutoff strictly inside $|Y|<1$, as allowed by the established Gaussian source bounds. The theorem's overlap uniqueness identifies the singleton flag and the complete slow/fast tuple, and makes the foot gauge and spatial-rotation equivariant. Thus changing an angular coordinate patch does not select a different physical binary foot.

The intermediate coefficient space for $I_q$, $\mathcal J_R$ and $\mathcal U_R$ is the intrinsic physical child cone $C\in\Omega_R$, $|B|<c_{\rm ch}r$, with fixed $0<c_{\rm ch}<2^{-12}$. Their isometry or unitary identities refer to that space. The bare injection is not an isometry from an unrestricted child-coordinate space into this chart. The unrestricted physical child response enters through $T(C)$ in $Z=T(C)VP$; for large $R$ its proper support lies strictly inside the intrinsic cone. The finite Gram in (16) then normalizes this localized input exactly.

The global fast vacuum is the $\operatorname{Spin}(8)$-singlet unit section in the authorized [fast-line proof](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line`, its “A compatible phase” paragraph and `fast:section-choice`. That proof also fixes the even tensor-product and block-permutation covariance. Use its canonical Kato extension and the actual normalized tensor graph from [the bounded physical fast graph](binary-ground-fast-graph-comparison.md#bounded-fast-graph). Projection, positive-fast inversion, tensor contraction and positive-Gram normalization respect these actual chart unitaries. Consequently the same radial formulas define one physical bundle map on all angular patches. The physical normal connection is retained; no angular cutoff, and hence no additional angular cutoff current, is introduced.

The coefficients of the finite fast recursion and of the ordered normal-form generators are the same geometric formulas at every $C$. They use (3), with internal center and child momentum plateaus of scale $r^{1/2}$ and proper kernels.

Choose the center kernels properly supported in

$$
|C-C'|\le c\min(r,r'),
\tag{9}
$$

with one sufficiently small fixed $c>0$. The radial scales at the two ends are then comparable. The finite recursion ratios are the pointwise versions of the preceding source construction:

$$
K/m=O(r^{-3/4}),
\quad \Lambda/m^2=O(r^{-3/2}),
\quad \Lambda/(Km)=O(r^{-3/4}),
\quad K^3/(m\Lambda)=O(r^{-3/4}).
\tag{10}
$$

A center derivative of a radial cutoff supplies $r^{-1}$ times its spatial or momentum Euler derivative. The former is controlled by (5) on the actual input; the latter is the same momentum-cap source already paid by the finite Sobolev graph. Consequently the differentiated recursion has the same small parameter. The existing finite recursion and Gram depth and its finite source indices can be used uniformly on all exterior annuli.

For precision about the global norm, the properly supported kernel bounds and their fixed center derivatives give, for each fixed radial weight $s$ and needed center graph order $j$,

$$
\|r^sX^{\rm fast}r^{-s}\|_{H_C^j\to H_C^j}
\le C_{s,j}R^{-3/4}.
\tag{11}
$$

The output graph includes the finite normal source enlargement. To obtain (11), apply the finite local coefficient estimates on comparable radii in (9) and the operator-valued Schur bound to the momentum kernels. Conjugating by $r^s$ multiplies their kernels by $(r/r')^s$ and differentiating this factor costs another inverse radius. The same argument gives arbitrary off-plateau decay from integration by parts in the smooth momentum kernels. None of these estimates requires a projection of the intermediate child output.

The next subsection specifies the exact inner support of $X^{\rm fast}$. Once that buffer is imposed, let

$$
\mathcal J_R
=(I_q+X^{\rm fast})
(I+(X^{\rm fast})^*X^{\rm fast})^{-1/2}.
\tag{12}
$$

The complement relation $I_q^*X^{\rm fast}=0$ is imposed in the actual fast fibers. Hence $\mathcal J_R^*\mathcal J_R=I$ exactly on the intrinsic exterior child-cone coefficient space. The inverse square root is a global bounded functional calculus on that space. Its convergent series is bounded in every fixed weighted center graph in (11), for sufficiently large $R$. It is not replaced by unrelated normalizations on different annuli.

The normal-form generators likewise use their one radial formula, with moving proper child cutoffs. Their exact cutoff-unitary evolution defines one operator $\mathcal U_R$ on the same intrinsic exterior child-cone coefficient space. The small vector-field and matrix bounds from the physical source construction hold pointwise in $r$. Center derivatives of the moving child cutoffs are again paid by (5). Thus $\mathcal U_R$ and its inverse preserve every finite weighted source graph needed below.

## Exact inner buffer and operator domain

A small nonlocal Gram tail is not sufficient to justify zero extension across a chart boundary. Use one smooth common radial buffer $\eta_R$, zero on $r\le R/8$ and one on $r\ge R/4$. Also use a smooth child-boundary buffer $\zeta_{\rm ch}(C,B)$, equal to one for $|B|\le c_{\rm ch}r/2$ and zero for $|B|\ge3c_{\rm ch}r/4$. Put $\beta_R=\eta_R\zeta_{\rm ch}$ and impose this common buffer on both sides of every complementary graph kernel:

$$
X^{\rm fast}=\beta_RX_0^{\rm fast}\beta_R.
\tag{13}
$$

The normal-form generators vanish on the same inner neighborhood and near the intrinsic child-cone boundary. Their flow stays in that cone over $\Omega_R$ and is the identity near its boundaries. The child buffer is one on all enlarged sublinear source plateaus for sufficiently large $R$, so it changes none of the stated source estimates. Every moving cutoff and response in (3)–(4) is smooth on the inner neighborhood; no singular formula at $C=0$ is used.

Put $A=(X^{\rm fast})^*X^{\rm fast}$. It has the exact form $A=\beta_RB\beta_R$, with bounded $B$. For every $n\ge1$,

$$
A^n=\beta_RB(\beta_R^2B)^{n-1}\beta_R,
\qquad
(I+A)^{-1/2}-I=\beta_R\mathcal L_R\beta_R.
\tag{14}
$$

The second identity is the convergent analytic series, including its exact tail. Thus every nontrivial Gram term has a literal left buffer at both chart boundaries. The bare input $ZNf$ is already localized by $T(C)$ strictly inside the child cone; if $f$ is supported in $r>R$, its normal-form image is also separated from the inner center boundary. Every nontrivial term in (12) is supported in $r>R/8$ and $|B|<3c_{\rm ch}r/4$. The reconstructed vector therefore vanishes on open neighborhoods of both artificial chart boundaries. Its smooth zero extension belongs to the actual physical Hamiltonian domain on the source core. This assertion precedes, and is independent of, any estimate of the tail's size.

Derivatives of $\eta_R$ do produce an inner source. It is small for inputs supported in $r>R$, but it is not set to zero. Here is the quantitative separation argument. Fix the required finite source graph and a desired inverse-radius loss $L$. In the analytic series of (14), keep finitely many terms through order $n_0$. Choose the fixed properness constant $c$ in (9) small enough that these finite products cannot connect $r>R$ to the buffer transition $r<R/4$. The remaining series has weighted graph norm bounded by a fixed power of the small bound (11). Increasing $n_0$ pays the finite polynomial Hamiltonian source loss and the chosen $L$. Conjugating this tail by a fixed radial weight gives the same bound for an input arbitrarily far out in the exterior, rather than merely an unweighted error near the first annulus.

This proves, in particular, that the inner-buffer source on the indicated inputs is bounded by

$$
C_LR^{-L}\sum_{|\mu|\le J}\|r^{-5-\epsilon}p_C^\mu f\|.
\tag{15}
$$

The exact support factor in (14) proves the domain assertion; the small-norm argument proves (15). Neither is used as a substitute for the other. All constants and the properness choice are fixed before varying $R$.

## Single finite-window normalization

The proper response column and its finite Gram are pointwise in the center coordinate:

$$
Z(C)=T(C)V(C)P,
\qquad
G(C)=Z(C)^*Z(C),
\qquad N(C)=G(C)^{-1/2}|_P.
\tag{16}
$$

The moving-cutoff estimate and all of its center derivatives imply, for each fixed $L$ and derivative order,

$$
\partial_C^\mu(G-P)=O(r^{-L}),
\qquad
\partial_C^\mu(N-P)=O(r^{-L}).
\tag{17}
$$

For sufficiently large $R$, the finite positive inverse exists at every point of $\Omega_R$. Define the one exterior column

$$
\boxed{
\mathbb W_R^{\rm ext}
=\mathcal J_R\mathcal U_R^* ZN,
\qquad
(\mathbb W_R^{\rm ext})^*\mathbb W_R^{\rm ext}=I
\quad\hbox{on }L^2(\Omega_R;\operatorname{Ran}P).
}
\tag{18}
$$

The equality is exact because the first factor is isometric, the second is unitary and $(ZN)^*(ZN)=P$. The graph's center momentum cap is internal, so it does not destroy this finite pointwise normalization. On actual source inputs the proper child radius is a fixed multiple of $r^{1/4}$, and the finite normal-form flow stays in a slightly larger sublinear cone. The complete response is present before that proper localization; (5) pays everything that is removed.

## Global source and absence of artificial interface currents

At each actual center point the complete response equation cancels $a_RQ\mathcal MP$ before the physical graph is applied. The remaining source terms have the following radial bounds, on the fixed finite center Sobolev class:

$$
\begin{array}{c|c}
\text{source}&\text{radial coefficient bound}\\ \hline
\text{complete response residual}&r^{-5-q/2}\\
\text{full force conjugation remainder}&r^{-10+7q/2}\\
\text{moving response center current}&r^{-6+q/2}(1+|p_C|)\\
\text{connection divergence and square}&r^{-7+q/2}+r^{-12+q}\\
\text{physical order-six source}&r^{-6}+r^{-11+q(3N+1/2)}\\
\text{proper cutoff and finite Gram source}&O(r^{-L})
\end{array}
\tag{19}
$$

In the third row the derivative of $B_{\delta(C)}$ is included, as required by (6). In the fifth row the response retains its actual amplitude $a_R$ in every differentiated source norm. The child and center cap currents, all normalization derivatives and the buffered global-Gram tail are included in the last row, with (15) controlling the latter at the inner boundary.

For the stated $q$, every coefficient in (19) is bounded by $Cr^{-5-\epsilon}$. The finite physical source estimates therefore give (1) first on $C_c^\infty(\{r>R\};P)$ and then by closure on its indicated weighted Sobolev class. One way to check the global summation is to use a dyadic partition only on the already defined operator

$$
\mathcal D_R=H_{\rm phys}\mathbb W_R^{\rm ext}
-\mathbb W_R^{\rm ext}H_{W,R}.
\tag{20}
$$

Comparable-radius blocks have the bounds (19); noncomparable blocks have the arbitrary weighted decay supplied by the proper kernels and (14). The block Schur estimate sums their squares to the right side of (1). Derivatives of estimating cutoffs cost additional inverse radii.

There is no expression $\sum_j\mathbb W_j\chi_j$ in this construction. In particular it produces no mismatch current $\sum_j\mathbb W_j[T_C,\chi_j]$ between independently normalized annular columns. The partition just described estimates one global source operator; it is not part of the physical map. The actual moving-radius currents are precisely those retained in (6), (7), (17) and (19).

The same column may be composed with the fixed finite-window averaging unitary when $E_->24^{4/3}$. Its additional radial current is $O(r^{-6})$, so (1) is unchanged, with the strictly positive finite reference $T_C+H|_P+a_RA_\tau$.

## The remaining literal inner current

Let $\chi_R^{\rm ext}$ vanish for $r\le R$ and equal one for $r\ge2R$, and let $u(t)=e^{-itH_{W,R}}f$. The global physical comparison is now

$$
\begin{aligned}
&\|e^{-itH_{\rm phys}}\mathbb W_R^{\rm ext}\chi_R^{\rm ext}f
-\mathbb W_R^{\rm ext}\chi_R^{\rm ext}u(t)\|\\
&\quad\le
C_W\int_0^{|t|}\sum_{|\mu|\le J}
\|r^{-5-\epsilon}p_C^\mu(\chi_R^{\rm ext}u(s))\|\,ds
+\int_0^{|t|}\|[T_C,\chi_R^{\rm ext}]u(s)\|\,ds.
\end{aligned}
\tag{21}
$$

Both terms in $[T_C,\chi_R^{\rm ext}]=-\nabla\chi_R^{\rm ext}\cdot\nabla_C-(\Delta_C\chi_R^{\rm ext})/2$ remain. There is no outer collar or artificial dyadic interface term. The left propagator is the full physical Hamiltonian, so (21) keeps every physical return and every child component.

The same batch's [outgoing center collar theorem](binary-outgoing-center-collar.md) supplies the precise time norm needed in (21). With $w_R=\langle C/R\rangle^{-2}$, its full finite-reference estimate is

$$
\int_0^\infty\sum_{|\mu|\le J}\|w_Rp_C^\mu u(t)\|\,dt
\le C_{W,J}R^2
\sum_{|\mu|\le J'}\|w_R^{-1}p_C^\mu f\|.
\tag{22}
$$

Since $r^{-5-\epsilon}\le CR^{-5-\epsilon}w_R$ on $r>R$, this bounds the first integral in (21) over the entire forward half-line by $CR^{-3-\epsilon}$ times the displayed initial norm. For arbitrary data in this dense weighted Sobolev class the inner current is finite, though it need not be small.

For the concrete outgoing family in that theorem,

$$
f_R(C)=e^{ik\cdot C}R^{-9/2}F(C/R),
\qquad
F\in C_c^\infty(\{X_1\ge4\};P),
\quad k_1\ge k_0>0,
\quad |k|\le K_0,
\tag{23}
$$

the weighted initial norms are uniform and the complete integrated inner current is $O(R^{-2})$. The free contribution is superalgebraic; the full finite-reference perturbation is retained in that bound. Since $\chi_R^{\rm ext}f_R=f_R$, (21) gives the actual outgoing parent theorem

$$
\boxed{
\sup_{t\ge0}
\|e^{-itH_{\rm phys}}\mathbb W_R^{\rm ext}f_R
-\mathbb W_R^{\rm ext}\chi_R^{\rm ext}e^{-itH_{W,R}}f_R\|
\le C_{W,F,k_0,K_0}R^{-2}.
}
\tag{24}
$$

This conclusion uses the one exterior physical isometry and the actual center-current bound. It does not assume that the quantum reference remains in an annulus or follows a classical center trajectory.

The abstract transfer statement in the center note also applies: (1), (18), (22) and reference local decay make

$$
\Omega_R^+
=\operatorname*{s-lim}_{t\to\infty}
e^{itH_{\rm phys}}\mathbb W_R^{\rm ext}\chi_R^{\rm ext}
e^{-itH_{W,R}}
\tag{25}
$$

an isometric channel map. It intertwines the full reference evolution, and its range is absolutely continuous for the parent Hamiltonian. On the outgoing prepared family, the Cook budget gives $\|\Omega_R^+f_R-\mathbb W_R^{\rm ext}f_R\|\le CR^{-2}$, and consequently

$$
\|P_{\rm pp}(H_{\rm phys})\mathbb W_R^{\rm ext}f_R\|
\le CR^{-2}.
\tag{26}
$$

The constants concern this fixed child window and this outgoing family. The isometry is not claimed asymptotically complete for the whole parent Hamiltonian. Interior incidence, other collision descriptions, growing child windows and the existence or absence of higher-rank positive point spectrum remain outside this result.
