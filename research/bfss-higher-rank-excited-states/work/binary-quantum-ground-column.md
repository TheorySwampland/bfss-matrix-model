# Binary quantum ground column

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) was reread fully. This note constructs a corrected physical ground column with the center coordinate kept quantum. It cancels the complete leading continuous-child source and gives an actual parent Hamiltonian defect. Its propagation consequence retains the center cutoff current and all transitions of the physical Hamiltonian.

The inputs are the [ground fast-graph comparison](binary-ground-fast-graph-comparison.md), the [threshold response](binary-ground-threshold-response.md), its [multiplier domain](binary-response-force-domain.md), and the new [response fast-graph comparison](binary-response-fast-graph-comparison.md). The preceding coefficients and source calculations are not repeated.

## Statement

Let $H=H_2\ge0$ be the complete physical child Hamiltonian, $G=\mathbf1_{\{0\}}(H)$, $P=1-G$, and retain the entire finite center Clifford spectator. Write

$$
\mathcal M=\tfrac14(|\nabla U|^2+\nabla U\cdot\nabla V_F),\qquad
A=G\mathcal MG,\qquad S=P\mathcal MG,
\qquad m=\sqrt{3/2}|C|.
\tag{QGC1}
$$

Fix nested center annular patches $\mathcal A\Subset\mathcal A_1\Subset\mathcal A_2$, all separated from $C=0$. They may be chosen within one angular chart. Choose a real nonnegative $a_R\in C_b^\infty(\mathbb R^9)$ satisfying

$$
a_R(C)=m(C)^{-5}\quad(C/R\in\mathcal A_2),\qquad
\|\partial_C^j a_R\|_\infty\le C_jR^{-5-j},
\qquad h_R=T_C+a_RA,\quad T_C=-\tfrac12\Delta_C.
\tag{QGC2}
$$

Only its value on the indicated patch enters the physical source theorem. The bounded finite matrix potential makes $h_R$ self-adjoint on $H^2_C\otimes\operatorname{Ran}G$.

There is an isometric physical column $\mathcal W_R$ on center coefficients supported in $R\mathcal A_1$, and a fixed finite integer $J_C$, such that

$$
\boxed{
\|(H_{\rm phys}\mathcal W_R-\mathcal W_R h_R)u\|
\le \epsilon_R\,\mathfrak c_{J_C}(u),\qquad
\epsilon_R=o(R^{-\gamma})\quad\text{for every }\gamma<\frac{91}{16},
}
\tag{QGC3}
$$

where

$$
\mathfrak c_{J_C}(u)=\sum_{|\alpha|\le J_C}\|p_C^\alpha u\|_{L^2_C\otimes\operatorname{Ran}G},\qquad
u\in H_C^{J_C},\quad \operatorname{supp}u\subset R\mathcal A_1.
\tag{QGC4}
$$

The estimate is uniform on bounded sets of this norm. The order is fixed by the finite source construction described below, independently of $R$. In particular it applies to the bounded-carrier profiles of the preceding theorem. Every continuous-child output is retained; there is no left ground projection in (QGC3).

## Retained response column

Choose

$$
\kappa=R^{-1},\qquad K=R^{7/8},\qquad \Lambda=R^{29/16},\qquad
X_\kappa=(H+\kappa)^{-1}S,\qquad Y_R=P\chi_{K/4}X_\kappa.
\tag{QGC5}
$$

The response cutoff lies strictly inside the reconstruction cutoff $\chi_K$. The two response scales are independent: the multiplier-domain theorem did not require $K=\kappa^{-1}$. Thus (QGC5) has $K/m\to0$ on the actual binary cone.

Put $r=(1-\nu)/2$ with $0<\nu<1/2$. The actual domain and source estimates give

$$
\begin{aligned}
&GY_R=0,\qquad Y_R:\operatorname{Ran}G\longrightarrow D(H)\cap D(\mathcal M),\\
&\|Y_R\|\le C_\nu\kappa^{-r},\qquad
\|\mathcal MY_R\|\le C_\delta\kappa^{-1}K^{3/2+\delta},\\
&\|HY_R-S\|\le C_{\delta,\nu}
\bigl(\kappa^{(1+\nu)/2}+K^{-3/2+\delta}+\kappa^{-1}K^{-2+\delta}\bigr).
\end{aligned}
\tag{QGC6}
$$

Here and below $0<\delta<1/2$ is strict. These are full-output operator norms from the finite ground space. The last line contains both the proper child cutoff current and the actual threshold regularization error.

Set $D_R(C)=G-a_R(C)Y_R$. A direct domain calculation for $K_R=T_C+H+a_R\mathcal M$ gives

$$
\boxed{
K_RD_R-D_Rh_R
=a_R(S-HY_R)-[T_C,a_R]Y_R
+a_R^2(Y_RA-\mathcal MY_R),
}
\tag{QGC7}
$$

with

$$
[T_C,a_R]u=-\nabla a_R\cdot\nabla u-\tfrac12(\Delta a_R)u.
\tag{QGC8}
$$

Equation (QGC7) contains the actual quantum center derivative. No trajectory has been substituted for $C$. It also retains the nonlinear complementary multiplier $\mathcal MY_R$ rather than stopping at a first insertion.

The norm of the right side of (QGC7), applied to $u$, is bounded by a constant times

$$
\begin{split}
&R^{-5}\bigl(\kappa^{(1+\nu)/2}+K^{-3/2+\delta}
+\kappa^{-1}K^{-2+\delta}\bigr)\|u\|\\
&\quad+R^{-6}\kappa^{-r}(\|p_Cu\|+R^{-1}\|u\|)
+R^{-10}(\kappa^{-r}+\kappa^{-1}K^{3/2+\delta})\|u\|.
\end{split}
\tag{QGC9}
$$

With (QGC5), and with the strict weights chosen sufficiently close to their available endpoints, this is $O(R^{-23/4+\varepsilon})\mathfrak c_1(u)$ for every fixed $\varepsilon>0$. The nonlinear multiplier term is smaller, $O(R^{-123/16+\varepsilon})\|u\|$. In particular the retained response error is better than the physical rate in (QGC3).

## Physical normalization

Use the proper child localization

$$
T_R=\chi_{2K}\vartheta(p_B/\Lambda)\chi_K
\tag{QGC10}
$$

and the bounded normalized fast graph and cutoff normal-form map from the preceding physical construction. Denote their composition by $\mathcal F_R=J_R\mathcal U_R^*$. Before applying $T_R$, this composition is an exact isometry on the coefficient chart. Explicitly, the bounded complementary graph satisfies $I_q^*X_R^{\rm fast}=0$, and

$$
J_R=(I_q+X_R^{\rm fast})(I+(X_R^{\rm fast})^*X_R^{\rm fast})^{-1/2},
\qquad J_R^*J_R=I,\qquad \mathcal F_R^*\mathcal F_R=I.
\tag{QGC11}
$$

These are operator identities even when the graph contains center momentum cutoffs and its own positive normalization is not a multiplication operator. That internal normalization is already completed in (QGC11). It is not identified with the separate finite ground Gram below.

Define the finite matrix functions

$$
B_R(C)=D_R(C)^*T_R^*T_RD_R(C),\qquad
N_R(C)=B_R(C)^{-1/2},\qquad
\boxed{\mathcal W_R=\mathcal F_RT_RD_RN_R.}
\tag{QGC12}
$$

Because $T_R$ acts only in the child variable, $B_R$ is a pointwise matrix in the finite ground and spectator space. Equation (QGC11) proves $\mathcal W_R^*\mathcal W_R=I$ on the coefficient chart. No unbounded differential Gram is inverted in (QGC12).

For $b<9$ and $s<9/2$, the actual ground tail and the momentum-cap estimates imply

$$
\begin{aligned}
\|B_R-I\|&\le o(K^{-b})
+C_sR^{-5}\kappa^{-r}K^{-s}+CR^{-10}\kappa^{-2r},\\
\|\partial_C^jB_R\|&\le C_{j,s}R^{-j}
\bigl(R^{-5}\kappa^{-r}K^{-s}+R^{-10}\kappa^{-2r}\bigr),\qquad j=1,2.
\end{aligned}
\tag{QGC13}
$$

For the cross term, use $GY_R=0$ and
$GT_R^*T_RY_R=G(T_R^*T_R-I)Y_R$; the adjoint ground tail supplies $K^{-s}$. The constant term $GT_R^*T_RG-I$ has the stronger squared-tail bound and has zero center derivative. The derivative estimates for $N_R$ follow from finite positive matrix functional calculus, with uniform constants once $B_R$ lies between $I/2$ and $2I$. The same argument gives uniform bounds at every fixed higher center derivative order needed in (QGC4).

Consequently $[h_R,N_R]=[T_C,N_R]+a_R[A,N_R]$ is included in the source. Its norm on $u$ is bounded by

$$
\begin{split}
C_sR^{-1}\bigl(R^{-5}\kappa^{-r}K^{-s}+R^{-10}\kappa^{-2r}\bigr)
(\|p_Cu\|+R^{-1}\|u\|)\\
+CR^{-5}\bigl(o(K^{-b})+R^{-5}\kappa^{-r}K^{-s}
+R^{-10}\kappa^{-2r}\bigr)\|u\|.
\end{split}
\tag{QGC14}
$$

It is smaller than (QGC9) at (QGC5). In particular the ground Gram cannot create an uncanceled order-one center kinetic source.

## Source graph and center norm

The original ground source contributes

$$
C_\varepsilon\left[R^{-6}+R^{-7}(1+K^{3/2+\varepsilon})\right]\mathfrak c_{J_C}(u)
+o(K^{-\beta})\mathfrak c_{J_C}(u),\qquad \beta<13/2.
\tag{QGC15}
$$

The new response estimate controls the actual retained remainder and normal-form action on $a_RY_R$ by $O(R^{-125/16+\varepsilon})\mathfrak c_{J_C}(u)$. Its proof supplies the ordinary high derivative envelope of the response, every $[H,\vartheta]$ and $[\mathcal M,\vartheta]$ term, and the cutoff-unitary source. These are not inferred by assigning ground decay to $X_\kappa$.

There is no new large outer child cutoff current: on the compact part $\chi_{K/4}X_\kappa$, the spatial $\chi_K$ and its derivatives are on a plateau. On the subtracted ground part,

$$
[H,\chi_K]Y_R=-[H,\chi_K]G\,G\chi_{K/4}X_\kappa,
\tag{QGC16}
$$

so its norm after multiplication by $a_R$ is at most
$C R^{-5}\kappa^{-r}o(K^{-\beta})$. The response momentum-cap corrections are arbitrarily small powers of $R$ by the companion derivative envelope. The literal homological cutoff current at $K/4$ has already been retained in (QGC6).

Here is a precise sufficient choice of the center norm, without an unspecified child Schwartz seminorm. Fix the graph depth and positive-Gram expansion depth at 256 as in the preceding construction, fix the finite coefficient Taylor depth needed for its $O(R^{-8})$ source, and fix the finite normal-form commutator expansion at the same source accuracy. Let $d_C$ be the largest center differential order among this finite family of source operators, including the final two Hamiltonian derivatives. Take

$$
J_C=d_C+32.
\tag{QGC17}
$$

This defines one fixed integer from the stated finite construction. No bound uniform in construction depth is required. Each center differential monomial then acts continuously from the explicit space in (QGC4).

If a globally bounded center extension of the fast graph is needed, insert nested smooth center momentum cutoffs at $|p_C|\lesssim R^{1/2}$ inside its correction kernels. They preserve the left complementary range and hence (QGC11). This cap is below the child cap $\Lambda$ and preserves every small ratio used in the bounded graph recursion. The coefficients on the annular patch vary on scale $R$, so their center cap commutators have additional factors $R^{-1}R^{-1/2}$. The fixed normal-form coordinate changes shift the capped center momentum by at most $O(R^{-4}K^3\Lambda+R^{-6}K^5\Lambda)=O(R^{7/16})$, within a larger $R^{1/2}$ plateau. For an omitted center tail, the extra 32 derivatives in (QGC17) yield $R^{-16}$ beyond every center differential order in the finite source family. The source operator bound $O(R^4)$ on the bounded phase support therefore leaves $O(R^{-12})\mathfrak c_{J_C}(u)$; differentiated cap collars are included by the same product rule. Thus no hard center momentum support is assumed in (QGC4).

The graph, chart and fast normal collars contribute $O(R^{-8})\mathfrak c_{J_C}(u)$, using the companion response envelope and the same finite phase construction. This source family is in the physical Hamiltonian domain: prove it first on smooth center profiles, where the proper cutoffs and bounded kernels justify every action, and then use the displayed source bounds and closedness of $H_{\rm phys}$ to extend to (QGC4).

Apply the physical graph identity to $T_RD_RN_Ru$, insert (QGC7), and keep $[h_R,N_R]$. The remaining child commutators are (QGC16) and the estimated momentum-cap sources. Equations (QGC9), (QGC14)--(QGC17) give (QGC3), since

$$
R^{-7}K^{3/2}=K^{-13/2}=R^{-91/16},
\qquad R^{-23/4}=R^{-92/16}.
\tag{QGC18}
$$

The strict weights explain why neither endpoint is asserted. If $\mathcal W_R^{(0)}$ is the uncorrected ground preparation built with the same fast map and cutoffs, the correction itself satisfies

$$
\|\mathcal W_R-\mathcal W_R^{(0)}\|
\le C_\varepsilon R^{-19/4+\varepsilon}
\tag{QGC19}
$$

on the same annular coefficient space. This follows from $a_RY_R$ and the finite Gram difference. It is a comparison of two normalized physical preparations, not an estimate of the uncut child ground tail.

## Exact propagation budget

Choose $\zeta_R(C)=\zeta(C/R)$ supported in $R\mathcal A_1$ and equal to one on $R\mathcal A$. Let $w(t)=e^{-ith_R}f$ and $u(t)=\zeta_Rw(t)$. Suppose the explicit norm in (QGC4) is integrable on the time interval in question. The actual center current is

$$
[h_R,\zeta_R]w=[T_C,\zeta_R]w
=-\nabla\zeta_R\cdot\nabla w-\tfrac12(\Delta\zeta_R)w.
\tag{QGC20}
$$

Since $\mathcal W_R$ is fixed in time, its exact Hamiltonian defect and the full physical unitary give

$$
\boxed{
\begin{split}
\|e^{-itH_{\rm phys}}\mathcal W_R\zeta_Rf
-\mathcal W_R\zeta_Re^{-ith_R}f\|
\le{}&\epsilon_R\int_0^{|t|}\mathfrak c_{J_C}(\zeta_Rw(s))\,ds\\
&+\int_0^{|t|}\|[T_C,\zeta_R]w(s)\|\,ds,
\end{split}
}
\tag{QGC21}
$$

with the reflected interval for negative time. The Duhamel propagator on the left leg is $e^{-i(t-s)H_{\rm phys}}$. It includes every repeated transition, the complete complementary child dynamics, and every physical channel. This is a norm estimate from an exact source identity, not a first Dyson insertion.

For example, if the stated center norm stays bounded and the integrated collar current is $\eta_R(T)$, the bound is $T\epsilon_R+\eta_R(T)$. A travel window $T=O(R)$ has bulk error $o(R^{-\gamma+1})$ for every $\gamma<91/16$.

One may instead choose the extension $a_R$ in (QGC2) to be the exterior, inner-smoothed coefficient of the separate [center smoothing comparison](binary-center-smoothing-comparison.md). Its derivative smoothing theorem then gives the concrete combined budget

$$
\|e^{-iTH_{\rm phys}}\mathcal W_R\zeta_Rf
-\mathcal W_R\zeta_Re^{-iTh_R}f\|
\le C\epsilon_R R\sqrt T\,\|f\|_{H_C^{J_C}}+\eta_R(T).
\tag{QGC21a}
$$

Indeed every derivative of $\zeta_Rw$ is supported at $|C|\asymp R$, so its unweighted norm is at most $CR$ times the corresponding $|C|^{-1}$ weighted derivative norm; apply the global time-square estimate and Cauchy--Schwarz on $[0,T]$. At $T=R^5$ the bulk term is $o(R^{7/2-\gamma})\|f\|_{H_C^{J_C}}$ for every $\gamma<91/16$.

A fixed annulus does not by itself make $\eta_R(T)$ small. A finite-carrier packet generally leaves such an annulus on the travel scale, so a frozen $R^5$ phase window cannot be obtained by ignoring (QGC20). The finite center reference has the separate all-time $O(R^{-3})$ comparison with free evolution; that result does not remove the physical collar term here.

## Quantum form obstruction

The prescribed-coupling energy identity cannot be promoted to the quantum center by replacing its scalar parameter with $a_R(C)$. To see a definite obstruction, choose the fixed constant $c$ from the positive force bound so that $N=\mathcal M+c\ge I+|F|^2/8$. On the tensor form core, the new commutator is

$$
i[T_C,a_RN]=\tfrac12(p_C\cdot\nabla a_R+\nabla a_R\cdot p_C)N.
\tag{QGC22}
$$

It has no bound by a constant times the base form
$\|\psi\|^2+q_{T_C}(\psi)+q_H(\psi)+q_{a_RN}(\psi)$, even with $R$ fixed and the center restricted to a small ball where $\nabla a_R\ne0$.

Indeed choose a nonzero compact smooth physical child section $v$ on a regular noncommuting orbit chart, extend it equivariantly around the compact gauge orbit, and normalize it. A compact scalar bump on the quotient makes this an equivariant compactly supported field in all child coordinates; its support may be chosen where $|F|>0$. Scaling commutes with the gauge action, so $v_L(B)=L^{-27/2}v(B/L)$ remains physical. The leading scalar part of $N$ then gives $q_N(v_L)=n_6L^6+O(L^3+1)$ with $n_6>0$, while the homogeneous potential and the scaled kinetic term give $q_H(v_L)=O(L^4+L+1)$. Choose a real normalized center bump $\eta$ in that small ball, and set $f_L(C)=e^{ip_L\cdot C}\eta(C)$, with $p_L$ directed along the nonzero average of $\nabla a_R$ and $|p_L|=\sqrt{a_*}\,L^3$, where $a_*>0$ is a fixed representative value on the ball. For $\psi_L=f_L\otimes v_L$, direct evaluation yields

$$
\begin{aligned}
q_{T_C}(\psi_L)+q_H(\psi_L)+q_{a_RN}(\psi_L)+\|\psi_L\|^2
&=O(a_*L^6+L^4+1),\\
|\langle\psi_L,i[T_C,a_RN]\psi_L\rangle|
&\asymp |\overline{\nabla a_R}|\sqrt{a_*}\,L^9.
\end{aligned}
\tag{QGC23}
$$

The quotient grows as a positive constant times $L^3$. For the actual annular coefficient its dimensional prefactor is of order $R^{-7/2}$. The test is on the full child space for a fixed center region; it diagnoses the missing global form estimate, not an admissible large-$L$ physical binary cone.

On a literal child support $\rho\le cK$, the polynomial bound $\|N^{1/2}\|\le C(1+K^3)$ instead gives the quantitative local estimate

$$
|\langle\psi,i[T_C,a_RN]\psi\rangle|
\le C R^{-7/2}(1+K^3)\bigl(q_{T_C}(\psi)+q_{a_RN}(\psi)\bigr).
\tag{QGC23a}
$$

This follows by putting one $N^{1/2}$ on each side of the center derivative and applying Cauchy--Schwarz, using $a_R\asymp R^{-5}$ on the annular patch. At $K=R^{7/8}$ its coefficient is $O(R^{-7/8})$; a direct Gronwall argument has the time budget $TR^{-7/8}$, which is not small at $T=R^5$. Without a child support restriction, a sufficient additional graph controls $N^{1/2}p_C\psi$ together with $N^{1/2}\psi$; the common base form controls neither their required product nor the first norm.

This obstruction does not invalidate the corrected finite-source construction. Equations (QGC6)--(QGC17) supply its particular multiplier, derivative and cutoff domains directly. It rules out an unjustified transfer of the scalar moving-coupling energy estimate to all quantum-center states.

## Scope

The new conclusion is an isometric physical ground column with a full parent Hamiltonian defect below order five, after canceling the leading complete child source. The response fits inside the physical cone and has explicit multiplier and finite source domains. Its exact propagation budget is (QGC21), including the center current.

No invariance of the bare ground subspace, exact positive eigenstate, exponentially long lifetime, or global parent propagation theorem follows without the remaining center localization or exterior reconstruction estimates. The separate finite-matrix center scattering comparison concerns the reference $h_R$, while (QGC3) concerns its physical reconstruction. These new deductions await independent review.
