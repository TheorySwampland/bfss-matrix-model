# Fixed-rank vacuum reduction

Date: 2026-10-16. Batch: 045, forward operator step. Status: a fixed real covariant projection on the actual physical form domain, its physical coefficient space, and real retained/mixed estimates for an arbitrary fixed partition. The [ENTRY](../ENTRY.md) was read in full. The calculation uses the actual [multi-child normal form](multi-child-ungauged-normal-form.md). Global-map comparison is restricted to low-potential test collars; a full-cone obstruction is stated below. The new deduction awaits independent review.

## Setting and fixed section

Fix $N=n_1+\cdots+n_r$, $r\ge2$, and a separated scalar-center cone with trace radius $\rho$, center gaps at least $\delta\rho$, complete children satisfying $\sum_a|B_a|\le\epsilon\rho$, and fixed external normal width. Constants may depend on this finite partition and the fixed widths. On a center annulus $\rho\asymp R$, use the exact density-flattened scalar-normal coordinate $Y=T_by$. The undeformed actual physical form has a positive equivalent reference

$$
q_{\rm ref}=\sum_aq_a^{\rm ung}
+t_C^{\rm hor}+t_{\rm orb}+q_{\rm ext}.
\tag{1}
$$

This reference is first formed before imposing Gauss invariance. Each child retains its complete graph with the other factors as spectators. Its restriction and completion give the actual physical form space $\mathcal V$.

Put $\kappa_a^2=\sum_{i<j}\|[B_{a,i},B_{a,j}]\|^2$ and $\kappa=\sum_a\kappa_a$. The external matrices $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ act separately on each block pair by left-minus-right multiplication. Therefore $\|[K_i,K_j]\|\le C\kappa$. The [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md) extends the construction of [normal fast Gaussian curvature](normal-fast-gaussian-curvature.md) to this finite color space: with $S=-\sum_iK_i^2$, $\mathcal D=\sum_iK_i\otimes\gamma^i$,

$$
\Omega=(\Pi_b(I_9\otimes S^{1/2})\Pi_b)|_{N_b},
\qquad J_F=\mathcal D(-\mathcal D^2)^{-1/2}.
$$

Take the normalized bosonic Gaussian with exponent $-Y^T\Omega Y/2$ and the fermion vacuum line of $J_F$. The Sylvester inverse and normality give

$$
\begin{aligned}
\|E_\alpha\chi\|_{\mathcal W_\rho^m}
&\le C_m\kappa\rho^{-3/2},&
\|H_{\rm ext}\chi\|_{\mathcal W_\rho^m}
&\le C_m\kappa/\rho,\\
\langle\chi,H_{\rm ext}\chi\rangle
&\le C\kappa^2/\rho^3,&
\|\nabla_b\chi\|_{\mathcal W_\rho^m}
&\le C_m/\rho .
\end{aligned}
\tag{2}
$$

Here $\mathcal W_\rho^m$ is a fixed finite oscillator norm in $\rho^{1/2}y,\rho^{-1/2}p_y$. These are matrix commutator estimates; no estimate of distance to a higher-rank commuting variety is used. At commuting children every individual external root oscillator cancels exactly against its fermion partner.

Choose the fermion phase by projecting the scalar-center vacuum onto the new line and normalizing with positive overlap. Small $\epsilon$ makes this overlap nonzero uniformly. The scalar block vacuum is even, neutral under the whole coarse center torus, equivariant under the residual block group, and has no additional scalar block-permutation character; these are the accepted [scalar fast-line properties](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Covariance of the finite matrix projection and positive-overlap normalization preserve each property. This concerns an equivariant section over the child base; it does not claim that its value is a child singlet at a fixed noncommuting tuple.

Here is the all-rank permutation argument. At scalar centers each oriented bifundamental color mode has sixteen complex fermion modes, eight filled and eight empty. Its ground state is even and its normal-ordered central charge vanishes. Exchanging such factors therefore contributes no Koszul sign. Reversing an oriented root exchanges particles and holes; in the filled eight-dimensional factor the reversal sign is $(-1)^{8(8-1)/2}=+1$. To fix the lift and eliminate a phase convention ambiguity, use the [natural exterior representation](../input/openai/threshold-bound-state/sections/02-algebra.tex) defined by $T=\gamma^1\gamma^2\gamma^3$. On last-six-axis center configurations the ground vacuum has nonzero overlap with the empty $T$-vacuum. The block group and block permutations preserve that empty vacuum, so positive-overlap normalization gives exactly equivariant sections. The scalar root Berry forms vanish, and the space of labeled distinct centers in $\mathbb R^9$ is connected. The permutation ratio is consequently constant and equals $+1$ everywhere. Finally, the equivariant spectral projection along $C+tB$, with positive-overlap normalization, preserves that transformation law for noncommuting children. This proves the assertion for any finite number and multiplicity of blocks.

Multiply by an invariant even cutoff supported strictly inside the fast Dirichlet boundary and normalize its fiber norm to one. Gaussian tails, together with every fixed finite derivative, are $O(R^{-M})$ for arbitrarily prescribed $M$. Continue to denote this fixed **real** section by $\chi$, and set

$$
Jf=\chi f,\qquad J^*u=\langle\chi,u\rangle_{\rm fast},
\qquad P=JJ^*,\qquad Q=1-P.
\tag{3}
$$

There is no complex moving vacuum projection. The slow Hilbert measure is flat after exact density flattening, so $J^*J=I$ exactly.

## Form-domain preservation

Because $\rho$ depends only on centers, the full child charge identity gives, for $p\ge1$,

$$
\int\rho^{-p}\sum_a(T_a+V_a)[u]
\le CR^{-p}\sum_aq_a^{\rm ung}[u]
+C_\epsilon R^{1-p}\|u\|^2.
\tag{4}
$$

No angular or energy cutoff enters this inequality. From $\kappa^2\le r\sum_a\kappa_a^2$ and fiber Cauchy–Schwarz,

$$
\begin{aligned}
q_{\rm ext}[Pu]
&\le C\int\rho^{-3}\kappa^2|J^*u|^2
+O(R^{-M})\|u\|^2\\
&\le CR^{-3}\sum_aq_a^{\rm ung}[u]
+C_\epsilon R^{-2}\|u\|^2.
\end{aligned}
\tag{5}
$$

The child potential matrices commute with the even fast projection, so $[Q_{a,\alpha},P]$ contains only derivatives of its section. Their fiber operator norms are $O(\rho^{-1})$ by (2). The same product rule applies to the horizontal center derivative. Coarse covariance controls the orbit graph: a normalized orbit derivative has scale $\rho^{-1}$; its commutator with $P$ is a finite Clifford-frame derivative and a Gaussian rotation moment of that same scale. No bound on an arbitrary orbital representation is used.

These observations and (5) prove on the compact physical core, and then by completion,

$$
J:\mathcal V_K\longrightarrow\mathcal V,\qquad
J^*:\mathcal V\longrightarrow\mathcal V_K,\qquad
P\mathcal V,\ Q\mathcal V\subset\mathcal V,
\tag{6}
$$

with uniform bounded norms. Slow Dirichlet traces are preserved fiberwise; the cut section has zero fast boundary trace. Here $\mathcal V_K$ is the physical slow form space identified next. Equation (5), rather than a uniform pointwise bound on $\kappa$, is essential for (6).

## Physical coefficient and normalization

On the ordered cover the residual group is $K_0=S(\prod_aU(n_a))$. Contracting a physical slice vector with the exactly equivariant, torus-neutral section leaves a coefficient invariant under each separate SU($n_a$) action on its child coordinates and child Clifford module. Conversely every such coefficient reconstructs a physical slice vector through $J$. Thus

$$
\mathscr H_K=
\left(\widehat\bigotimes_a\mathscr H_{n_a}^{\rm phys}\right)
\widehat\otimes
L^2(\mathbb R^{9(r-1)};\mathcal F_C),
\qquad
k_0=\sum_aq_a^{\rm phys}+t_C,
\tag{7}
$$

locally restricted by the slow base support. The hat denotes the graded Clifford tensor product. The center metric is the trace metric $\sum_an_a|dc_a|^2$ on $\sum_an_ac_a=0$. An orthonormal Jacobi coordinate change makes $t_C=\frac12\|\nabla_C\,\cdot\,\|^2$ on $\mathbb R^{9(r-1)}$; $\mathcal F_C$ has $16(r-1)$ real center fermions.

The child and center supercharges are odd on independent graded factors and anticommute across different factors. Their averaged square is exactly (7), without an extra multiplicity or cross-child potential. Coarse orbit derivatives are removed by the full parent Gauss law only after the ungauged graph has been constructed; their remaining finite spin and connection terms have inverse-radius coefficients and belong to the error, not to a new leading child constraint.

For equal-size blocks impose the actual normalizer action: graded permutation of the child factors, together with the induced orthogonal Jacobi-center transformation and its center Clifford action. The fixed fast line adds no scalar character. Identical child maps and invariant cutoffs commute with this action, so (6) and all estimates restrict to its fixed subspace. Further fixed physical symmetry restrictions may be imposed when preserved by the construction.

## Real retained and mixed block

The gap on the chosen complement follows from an exactly solvable comparison, rather than from a claim that the perturbed line remains a kernel. Put $W=I_9\otimes S^{1/2}$ and $|\mathcal D|=(-\mathcal D^2)^{1/2}$. The comparison operator

$$
H_{\rm app}=\tfrac12p_y^2+\tfrac12\langle Y,\Omega^2Y\rangle
-\tfrac12\operatorname{tr}_{N_b}\Omega
+V_{F,f}(b)+\tfrac14\operatorname{tr}_f|\mathcal D|
$$

has the uncut $\chi$ as its unique kernel and gap at least $c\rho$. Normality and the commutator bound imply

$$
\Pi_bW^2\Pi_b-\Omega^2
=\Pi_bW(1-\Pi_b)W\Pi_b=O(\kappa^2/\rho^2).
$$

The remaining bosonic quadratic difference is $O(\kappa)|Y|^2$. The identities $\operatorname{tr}_{N_b}\Omega=8\operatorname{tr}S^{1/2}+O(\kappa/\rho)$ and $\operatorname{tr}_f|\mathcal D|=16\operatorname{tr}S^{1/2}+O(\kappa/\rho)$ bound the scalar difference. Thus

$$
|q_{\rm ext}[u]-q_{\rm app}[u]|
\le C\kappa\rho^{-2}q_{\rm app}[u]
+C\kappa\rho^{-1}\|u\|^2.
$$

Since $\kappa/\rho^2\le C\epsilon^2$, both errors are absorbed on the orthogonal complement of the uncut line. The fixed cutoff changes the projection and these estimates by arbitrary inverse powers of $R$. Hence

$$
q_{\rm ext}[w]\ge cR\|w\|^2,\qquad w\in Q\mathcal V.
\tag{8}
$$

This is a gap on the complement of the chosen approximate line; it does not make $\chi$ an exact kernel at noncommuting children. Define $\mathcal V_Q=Q\mathcal V$. The gap and the child Yukawa estimate imply

$$
\|w\|\le CR^{-1/2}\|w\|_{\mathcal V_Q},\qquad
\|\nabla w\|+\|p_yw\|\le C\|w\|_{\mathcal V_Q},
\qquad
\|\nabla f\|+\|\kappa f\|
\le C R^{1/2}\|f\|_{\mathcal V_K}.
\tag{9}
$$

For the middle estimate, add $CR\|w\|^2$ when recovering separate bosonic kinetic energies from their cancelling forms, then use (8). This is why no angular restriction is needed.

The exact potential expansion has curvature, triangle and quartic remainders of sizes $\kappa|Y|^2$, $\rho|Y|^3$, and $|Y|^4$. The remaining Yukawa term is $O(|Y|)$. The cubic and Yukawa remainders are odd in $Y$, so their diagonal compressions vanish. Their fiber norms on $\chi$ are $O(R^{-1/2})$, while the quartic norm is $O(R^{-2})$. The curvature remainder and finite frozen-fermion discrepancy have fiber norm $C\kappa/R$. Young's inequality and (4) give

$$
\int\frac{\kappa}{\rho}|f|^2
\le CR^{-3/2}\sum_aq_a^{\rm phys}[f]
+C_\epsilon R^{-1/2}\|f\|^2.
\tag{10}
$$

The external vacuum energy in (2) is smaller by (4) with $p=3$.

Section derivatives and the scalar-normal connection contribute $C R^{-1}|\nabla f||f|$ and bounded Gaussian moments. The exact metric error has a fast factor $|Y|/\rho$; on the Gaussian its coefficient is $O(R^{-3/2})$. Equations (9)–(10) therefore prove

$$
|q_0[Jf,Jg]-k_0[f,g]|
\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\tag{11}
$$

For the mixed block, leading child and center terms cancel against $J^*w=0$ after the product rule; their surviving terms differentiate $\chi$. A curvature or frozen block is bounded by $R^{-3/2}\|w\|_{\mathcal V_Q}\|\kappa f\|$, hence by $CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}$. An odd cubic term gives $R^{-1/2}\|w\|\|f\|$ and the same rate. In a connection term $\Gamma_b y\cdot p_y$, transfer the finite fast derivative onto the Gaussian when it initially acts on $w$; $\Gamma_b=O(R^{-1})$ and all Gaussian rotation moments are bounded. The two resulting bounds are $R^{-1}\|\nabla w\|\|f\|$ and $R^{-1}\|w\|\|\nabla f\|$, both controlled by (9). The metric terms with $|Y|/\rho$ have the same or smaller rate. Thus

$$
|q_0[w,Jf]|+|q_0[Jf,w]|
\le CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\tag{12}
$$

These are full form bounds. They retain all child positions inside the relative cone and all angular and energy modes. No stronger complete-diagonal cancellation is required.

## Fixed section under the direct product map

For the actual local product deformation, let $U_t$ be the real physical pullback after exact density flattening, and let $V_t$ be the product of the fixed child pullbacks and center dilation. Define $J_t=U_tJV_t^{-1}$. In scalar-normal coordinates its fiber is $\mu^{d_f/2}\chi(b_t,\mu y)$, where $d_f=8(N^2-\sum_an_a^2)$ and $b_t=e^tb+\bigoplus_a\delta_{a,t}$.

Uniform scaling leaves this normalized section invariant, apart from the remote cutoff tail. The bounded child corrections change its dimensionless finite-matrix parameters by $O(R^{-1})$. The section difference and its first slow derivative are consequently $O(R^{-1})$ in every fixed oscillator norm. Its fast energy costs one factor $R$, giving

$$
\|J_t-J\|_{\mathcal V_K\to\mathcal V}\le CR^{-1/2},
\qquad
\|(J_t-J)^*\|_{\mathcal V\to\mathcal V_K}\le CR^{-1}.
\tag{13}
$$

The adjoint estimate uses the child charge product rule and the derivative of the section difference, not an assumed small norm for composition by a slowly shifted child coordinate.

Real unitary transport of (11)–(12), followed by (13), gives on the fixed $J,Q$ splitting

$$
PP=k_t+O_{\mathcal V_K\to\mathcal V_K^*}(R^{-1/2}),
\qquad
PQ,\ QP=O(R^{-1/2}),
\quad
k_t=\sum_aq_a^{\rm phys}(t)+e^{-2t}t_C.
\tag{14}
$$

All these statements concern the direct product chart. Its full complex charge graph supplies holomorphic bounded block maps, so the usual scalar-pairing two-constants argument transfers their decay to a smaller imaginary parameter. The [fixed-rank complement construction](fixed-rank-complement-schur.md) supplies the actual energy-dual inverse; the two mixed maps remain distinct at complex parameter.

## Actual global map and scope

The fixed-rank global map has the same refined base values and controlled aligned jets only in its low-potential test collar. Choose a slow base support with $V(b)\le\nu\rho^2$ and a sufficiently small fixed external width so the whole supported tube lies inside a larger such collar. The strong restriction/jet theorem and actual complex charge graphs then give a decaying aligned form difference. Since $J,J^*,P,Q$ preserve the form domains, this transfers (14) and its complex version to the actual global map on that support. Low-potential localization is a geometric/potential restriction, not a child energy or angular cutoff.

There is no corresponding full-cone claim for the global map. An explicit obstruction occurs at rank five in a $3+2$ cone. Take $B_1=\rho^{1/2}A$ with fixed generic noncommuting SU(3) tuple $A$, chosen so its child map is ordinary dilation and $V_1(B_1)=L\rho^2$ activates the global coercive weight. Keep the SU(2) child at a fixed point $B_0$ in its inner balanced region with nonzero fast coordinate. The normalized configuration approaches the scalar $3+2$ stratum, so the surviving channel prescriptions have the common product value, but their total global blend weight tends to $w_0<1$.

Along the gauge-invariant internal fast radial coordinate of $B_0$, the direct child derivative is $\mu=e^{-s/2}$, whereas the global blended derivative tends to $a_s=\lambda+w_0(\mu-\lambda)$. Therefore

$$
a_s^{-2}-\mu^{-2}
=-3(1-w_0)s+O(s^2).
\tag{15}
$$

This is a nonzero principal kinetic discrepancy. A physical compact packet in that child with radial frequency $M\gg\rho$ makes its $M^2$ kinetic energy dominate the other child's $O(\rho^2)$ energy. Vacuum compression retains the discrepancy in (15), so its norm relative to the full retained form does not decay with $R$. Derivatives of the slow blend weight and section produce lower-order terms and cannot remove this principal coefficient. This already rules out a vanishing full-cone $PP$ comparison with the prescribed child tensor model.

The projection-domain theorem, physical coefficient identification, real estimates (11)–(12), and direct-product result (14) remain valid. The actual-global conclusion is the low-potential localized one stated above. A global exterior argument must keep the coercive region as a separate piece.

