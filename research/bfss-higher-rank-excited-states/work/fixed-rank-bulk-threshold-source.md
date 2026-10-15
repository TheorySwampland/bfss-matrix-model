# Fixed-rank bulk threshold source

Date: 2026-10-16. Batch: 049. Status: an actual all-rank bulk source estimate with the full slow cutoff source retained explicitly. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review. It uses the complete leading normal-charge calculation identified below and the actual eigenvector complement theorem; no cancellation of the unresolved global conic source is assumed.

## Result

Fix a finite rank, a proper partition $\mathcal P$, and one separated relative child cone with fixed surrounding margins. All children remain complete inside the cone. At zero deformation use the fixed normalized fast embedding $J$, $P=JJ^*$, and $Q=1-P$ from the real normal construction. Let

$$
K=\sum_j H_{n_j}^{\rm phys}+T_C,
\qquad T_C=-\tfrac12\Delta_C,
\qquad S_\alpha^2=K,
\qquad r=\langle C\rangle .
\tag{1}
$$

The full center Clifford module and actual equal-block exchange restriction are included. The reference operators in (1) act on the full product coefficient space. A coefficient compactly supported in the padded slow cone is extended by zero into that space; no Dirichlet inverse of a restricted channel is used.

Let $H_N\psi=E\psi$, $0<E\le M$, and take a fixed finite normalized-charge orbit $(\zeta_I)_I$. For a real physical tube cutoff $\tau$, set

$$
L=J^*\tau,\qquad
f_I=L\zeta_I,\qquad
g_I=Q\tau\zeta_I,\qquad
M_a^2=\sum_I\|\rho^a\zeta_I\|^2,
\qquad \rho=\langle X\rangle .
\tag{2}
$$

The same fiber projection is used throughout the noncompact tube. Define the exact charge defect and its actual cutoff part by

$$
F_{\alpha,I}=S_\alpha f_I-LQ_\alpha\zeta_I,
\qquad
N_{\alpha,I}=J^*[Q_\alpha,\tau]\zeta_I,
\qquad
\mathcal B_{\alpha,I}=F_{\alpha,I}-N_{\alpha,I}.
\tag{3}
$$

Then, whenever $M_a<\infty$,

$$
\boxed{
\sum_{\alpha,I}
\|r^{a+5/2}\mathcal B_{\alpha,I}\|^2
\le C_{N,M,a,\mathcal P}M_a^2.
}
\tag{4}
$$

At $a=0$ the hypothesis is automatic, and the constant is uniform over $0<E\le M$. The estimate has no child angular, energy-window, point-spectrum, or threshold-distance restriction.

Equation (4) is the complete bulk estimate. The source $N_{\alpha,I}$ has not been discarded. Compact inner cutoffs and the coercive fast collars have every needed weight; the slow relative-cone and center-shape derivatives remain explicit.

## Actual charge input

The complete leading normal-charge contraction is recorded in [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md). In the true normal frame, write

$$
A_\alpha=J^*Q_\alpha J=S_\alpha+\Delta_\alpha,
\qquad
B_\alpha=Q Q_\alpha J,
\qquad
U_\alpha=J^*Q_\alpha Q .
\tag{5}
$$

These are actual local charge maps, initially on the physical compact core. The retained diagonal satisfies, on $r\asymp R$,

$$
\|\Delta_\alpha f\|
\le C R^{-3}
\bigl(\|\kappa f\|+\|\nabla_{B,C}f\|\bigr)
+C R^{-5/2}\|f\|.
\tag{6}
$$

Here $\kappa$ is the sum of complete child commutator norms. The improvement comes from the actual normal orbit-spin/half-density contraction, the covariance trace on each commuting external root, and the direct-sum commuting-curvature estimate. It is not inferred from the Hamiltonian's nonnegativity or from its earlier $O(R^{-2})$ retained form estimate.

For completeness, the off-diagonal first-order map has the coefficient structure

$$
B_\alpha f=\sum_j b_{\alpha j}\partial_j f+b_{\alpha0}f,
\qquad
\begin{aligned}
\|b_{\alpha j}\|_{\rm fast}&\le CR^{-3/2},\\
\|\partial_b b_{\alpha j}\|_{\rm fast}&\le CR^{-5/2},\\
\|b_{\alpha0}\|_{\rm fast}&\le C(\kappa R^{-3/2}+R^{-1}).
\end{aligned}
\tag{7}
$$

The norms may include the fixed finite oscillator moments needed for adjunction. The principal coefficient comes from the longitudinal term $Y\partial_b/r$; its first parameter derivative costs one more inverse radius. The frozen charge defect contributes $\kappa r^{-3/2}$ to the zeroth-order term. Vacuum differentiation, normal connection, quadratic fast bracket, gauge spin, and density supply the remaining $r^{-1}$ term.

Formal adjunction of (7), with the same exact density and physical constraints, gives on the actual complementary form domain

$$
\|U_\alpha w\|
\le CR^{-3/2}
\bigl(\|\nabla w\|+\|\kappa w\|\bigr)
+CR^{-1}\|w\|
\le CR^{-3/2}q_N[w]^{1/2}+CR^{-1}\|w\|.
\tag{8}
$$

For the last inequality, the complementary gap gives $q_N[w]\ge cR\|w\|^2$. The bounded local Yukawa matrix then allows the separate bosonic derivative and child curvature norms to be recovered from the complete cancelling form. The construction does not assume a separate unweighted bosonic bound on an arbitrary retained child vector.

The adjoint statement is justified first for compact physical core vectors. The bound in (8), closure of the actual complementary form, and density extend the map to that domain. The expression $U_\alpha$ is not assigned an undeclared operator domain by writing a formal compression of $Q_\alpha$.

## Weighted retained graph

Choose a bounded-overlap center partition $\sum_R\beta_R(r)^2=1$ and use one fixed projection, so $f_{I,R}=\beta_Rf_I$ and $g_{I,R}=\beta_Rg_I$ exactly. The localized eigenvalue identity and projection-domain bounds in [fixed-rank eigenvector complement](fixed-rank-eigenvector-complement.md) give

$$
\sum_{I,R}R^{2a}
\bigl(\|f_{I,R}\|_{\mathcal V_K}^2
+R^3\|g_{I,R}\|^2
+R^2q_N[g_{I,R}]\bigr)
\le C_{a,M}M_a^2 .
\tag{9}
$$

The fast and potential cutoff derivatives in that proof are paid before projection by transverse localization. Nothing in (9) assigns a coercive position support to a projected output.

The complete child charge identity gives, uniformly on each annulus,

$$
R^{-1}\bigl(
\|\nabla_B f_{I,R}\|^2+\|\kappa f_{I,R}\|^2
\bigr)
\le CR^{-1}\sum_jq_{n_j}^{\rm phys}[f_{I,R}]
+C_\epsilon\|f_{I,R}\|^2 .
\tag{10}
$$

This follows from $V_{F,j}\ge-C|B_j|\ge-C\epsilon R$ on the original relative cone. The center derivative is already controlled by $T_C$. Thus (6), (9), and (10) imply

$$
\sum_{\alpha,I}
\|r^{a+5/2}\Delta_\alpha f_I\|^2
\le C_{a,M}M_a^2 .
\tag{11}
$$

Derivatives of the scalar annular partition have size $R^{-1}$ and are multiplied by the $R^{-3}$ principal coefficient in (6), so they are smaller than the terms displayed in (11).

Similarly, multiplying (8) by $R^{a+5/2}$ and summing gives

$$
\sum_{\alpha,I}
\|r^{a+5/2}U_\alpha g_I\|^2
\le C\sum_{I,R}
\left(R^{2a+2}q_N[g_{I,R}]
+R^{2a+3}\|g_{I,R}\|^2\right)
\le C_{a,M}M_a^2 .
\tag{12}
$$

Commuting $U_\alpha$ past $\beta_R$ adds at most $CR^{-1}\|g_{I,R}\|$ on a slightly enlarged annulus. Its weighted cost is exactly covered by the mass term in (12). This verifies the global weighted statement without pretending that a first-order map commutes with the annular partition.

## Exact defect identity

The actual charge equation gives

$$
\begin{aligned}
LQ_\alpha\zeta_I
&=J^*Q_\alpha(\tau\zeta_I)
-J^*[Q_\alpha,\tau]\zeta_I\\
&=(S_\alpha+\Delta_\alpha)f_I
+U_\alpha g_I-N_{\alpha,I}.
\end{aligned}
\tag{13}
$$

Therefore

$$
\mathcal B_{\alpha,I}
=-\Delta_\alpha f_I-U_\alpha g_I.
\tag{14}
$$

Equations (11)--(14) prove (4). The actual complementary vector is used throughout; replacing it by a minimizing or frozen state is unnecessary.

The domain statements needed here follow from the actual physical form-domain preservation of $J,J^*,P,Q$. In particular $f_I$ lies in the full reference charge domain. Equation (13) is first a weak identity on compact slow tests and then an $L^2$ identity because its terms have the stated bounds. Bounded radial weights justify every intermediate calculation; (9), (11), and (12) give the closed weighted limits.

## Regularized Hamiltonian source

Let $R_0=(1+K)^{-1}$. On the full physical coefficient space, the exact charge-square identity implies in form duality

$$
(K-E)f_I
=S_\alpha F_{\alpha,I}
+F_\alpha(Q_\alpha\zeta_I).
\tag{15}
$$

Here $F_\alpha(\zeta)=S_\alpha L\zeta-LQ_\alpha\zeta$, so the last term is $\pm\sqrt E$ times another defect in the same normalized orbit. There is no division by $\sqrt E$ in the estimate.

Define the retained cutoff remainder

$$
\mathcal N_{E,I}
=R_0S_\alpha N_{\alpha,I}
+R_0N_\alpha(Q_\alpha\zeta_I).
\tag{16}
$$

The [all-weight channel regularizer](all-weight-channel-regularizer.md) preserves every fixed center weight for both $R_0$ and $R_0S_\alpha$. Its proof only uses the nonnegative full internal operator and the bounded center-weight commutator, and applies to every finite center dimension $9(k-1)$. Applying it to (15) and (4) proves

$$
\boxed{
\sum_I
\left\|r^{a+5/2}
\left(
[I-(1+E)(1+K)^{-1}]f_I-\mathcal N_{E,I}
\right)\right\|^2
\le C_{a,M}M_a^2 .
}
\tag{17}
$$

The regularizer is the unrestricted tensor realization. Its output need not preserve the original child cone, and no such support assertion is used.

This proves the precise additional bulk input missing in the batch-048 [threshold source criterion](fixed-rank-threshold-eigenvector-source.md). The old retained $R^{-2}$ form comparison alone would not have implied (17): the stronger individual charge contraction and the actual complementary reconstruction are both used.

## Remaining conic term

An inner radial cutoff produces a compact-region source. A derivative of the fixed fast cutoff or of the potential gate is supported where $V_N\ge c\rho^2$; [transverse eigenfunction localization](transverse-eigenfunction-localization.md) pays every finite weight there before extraction. These contributions may be absorbed into the right side of (17).

For a slow conic or shape cutoff, however, the available direct bound is only $|d\tau|\le C/r$. Its commutator in (3) must remain. The point-band part of a child-ratio source has the additional $r^{-3/2}$ gain proved in [the point-band conic estimate](fixed-rank-threshold-eigenvector-source.md#conic-source-through-nested-point-thresholds); for SU(4) that estimate includes every proper child point state, even at an inherited positive threshold.

The [SU(4) refinement neck calculation](su4-refinement-neck-current.md) cancels leading cutoff sources after their outputs have been transported into the same fine channel space. It also proves the full Hamiltonian matching estimate, including the inner complement and the scalar IMS term; its annular cost is $CR^{b-1}n_R^2$ for a radius weight of order $R^b$, which is summable at $b=1$. This local cancellation is not an estimate for an isolated coarse coefficient: the two reference Hamiltonians act on different child-plus-center spaces before that transport. The same note identifies the remaining deep regime $1\ll |x|\ll |y|$, where an inner $|x|^{-5/2}$ bulk estimate cannot be assigned an outer $|y|^{5/2}$ source weight. A global division or current argument must preserve that nested compatibility.

If the remaining $\mathcal N_{E,I}$ in a complete finite cover obeys the same uniform $5/2$ center weight at $a=0$, then the full-channel threshold division estimate gives $r^{1/2}f_I\in L^2$ uniformly for $0<E\le M$. The actual complement theorem and reconstruction would then prove a uniform full first moment and finite total positive point multiplicity below $M$. That last conic hypothesis is not asserted here.

The established result is (4) and its full regularized version (17), with complete child graphs and every inherited threshold retained. It closes the bulk half-power gap; it does not yet close the global continuous-neck problem or prove higher-rank point finiteness.

