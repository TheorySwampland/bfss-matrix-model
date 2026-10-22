# Saturation of the moving child-collar scale

## Result

The moving child collar is genuinely covered by physical refined channels, but that coverage does not make its cutoff source smaller than its natural $R^{-1}$ scale. Two actual packet constructions make the distinction precise.

* A normalized physical $SU(3)$ packet can lie entirely in an active $2+1$ child collar at radius $R$, with all sixteen charge norms $O(R^{-1})$ and cutoff-commutator norm bounded below by $cR^{-1}$.
* Normalized physical $SU(2)$ child packets at radius $R$ have positive-child spectral mass bounded below in a window $(0,\Lambda/R^2]$. They force the cost $R^{2\nu}$ for $H^{-\nu}P_+$, matching the radius weights of [the new child inverse](binary-weighted-child-inverse.md).

Consequently that inverse, applied to a raw side source of size $R^{-1}\sqrt{m_R}$, supplies an inverse child-energy factor at cost $R^{2\nu-1}\sqrt{m_R}$. It supplies no extra radial decay at the natural child threshold $\lambda\asymp R^{-2}$. These statements concern actual physical packets and actual operators. The packets are not exact parent zero modes, and no counterexample to amplitude nonvanishing is claimed.

## Actual three-center packet

Use the exact physical simultaneous lift in [the three-center note](three-center-channel.md), equations (6)–(12). Its full slice unitary $U_e$ includes the positive half-density, gauge action and fermions. Its compact normalized fast column $J_h$ is an isometry, includes every pair vacuum at its actual separation, and satisfies

$$
\begin{aligned}
J_h^*Q_{3,\alpha}J_h&=D_{C,\alpha},\\
\|(1-J_hJ_h^*)Q_{3,\alpha}J_h f\|
&\le C_\kappa\left(
\|\rho^{-1}f\|+\|\rho^{-3/2}\nabla_b f\|\right).
\end{aligned}
\tag{1}
$$

The fixed fast cutoff and all extra $SU(3)$ normal terms are part of this supplied estimate. No new oscillator ansatz is introduced.

Choose canonical Jacobi coordinates $(C,u)\in\mathbb R^9\oplus\mathbb R^9$ on the Cartan space: $C$ separates singleton $1$ from pair $23$, and $u$ separates the two members of that pair. Fix a small physical tube ratio $\delta>0$. Let the physical child cutoff be $\chi(|U|/(\delta|C|))$, and choose a compact open region of scaled Cartan points where

$$
|C|\asymp1,\qquad |u|\asymp\delta,
\qquad \left|\chi'\!\left(\frac{|u|}{\delta|C|}\right)\right|\ge c_0>0.
\tag{2}
$$

The three pair separations are bounded below by $\kappa\rho$ for a fixed $\kappa>0$ depending on $\delta$. Restrict further to one of the regular physical charts. Choose a normalized smooth compact profile $f$ there, with a fixed Cartan fermion vector, and set

$$
f_R(b)=R^{-9}f(b/R),\qquad
\Psi_R=U_e^*J_h f_R.
\tag{3}
$$

The exponent $9$ is half the dimension of the two relative centers. The profile is extended with the honest Weyl action on the labeled cover, or equivalently realized in one physical ordered chart. Include the corresponding unitary normalization, so $\|\Psi_R\|=1$. Its compact support in that chart makes the physical extension legitimate.

Equations (1) and (3) give

$$
\boxed{
\max_{1\le\alpha\le16}\|Q_{3,\alpha}\Psi_R\|
\le C_\delta R^{-1},
\qquad q_3[\Psi_R]\le C_\delta R^{-2}.
}
\tag{4}
$$

The actual child coordinate includes the inner fast coordinate, while changing from the simultaneous slice to the binary slice also changes slow coordinates by their established quadratic fast correction. On the fixed compact fast gate these changes are negligible compared with $R$. Choose (2) with a fixed interior margin. For all sufficiently large $R$, the entire packet remains in the active physical collar $|U|\asymp\delta|C|$, with $|C|\asymp R$, inside the enlarged binary tube.

The exact native physical symbol from [the inner-boundary note](binary-inner-boundary-source.md), equations (23)–(25), now gives

$$
\begin{aligned}
\|[Q_{3,\alpha},\chi_{\mathrm{side}}]\Psi_R\|^2
&=\frac12\int|\nabla_{\mathrm{native}}\chi_{\mathrm{side}}|^2
|\Psi_R|^2,\\
\boxed{\quad
c_\delta R^{-1}
\le\|[Q_{3,\alpha},\chi_{\mathrm{side}}]\Psi_R\|
\le C_\delta R^{-1}.\quad}
\end{aligned}
\tag{5}
$$

The lower bound already follows from the direct child-gradient component; the reconstructed kinetic square is retained and nonnegative. Thus the collar mass is one, and the weighted active-collar mass $R^2\int|\nabla\chi_{\mathrm{side}}|^2|\Psi_R|^2$ stays between positive fixed constants. These packets already lie in a genuine three-singleton physical channel. Refining the geometric cover cannot itself produce the extra factor $R^{-s}$ required by the stronger full-source budget.

## Sharp child inverse cost

At child rank two, use the corresponding exact normalized [single-pair Gaussian/sea lift](forest-ground-overlap.md#common-commuting-vacuum), with its physical density and Weyl convention. It is the one-pair instance of the lift used in (1); the additional three-center normal terms are absent. For a normalized compact profile on a regular nine-dimensional relative-center annulus, scale it as $R^{-9/2}f(c/R)$ and denote its physical lift by $g_R$. The same accepted column estimate gives

$$
\|g_R\|=1,\qquad
\operatorname{supp}g_R\subset\{cR\le\rho\le CR\},
\qquad q_H[g_R]\le C_1R^{-2},
\tag{6}
$$

where $H=H_2$ and $\rho$ is the actual child radius. These are smooth physical compact packets; (6) is a form-energy estimate, with no eigenvector assertion.

Let $P_0=\mathbf1_{\{0\}}(H)$ be the **full** child zero projection and $P_+=1-P_0$. The uniform zero-kernel moments from [the full-kernel observation note](binary-full-kernel-observation.md) imply, for every fixed $s<5/2$,

$$
\|P_0g_R\|
\le\|P_0\mathbf1_{\{\rho\ge cR\}}\|
\le C_sR^{-s}\longrightarrow0.
\tag{7}
$$

No uniqueness of a ground state is used. The physical spectral theorem and (6) give, for every $\Lambda>0$,

$$
\|\mathbf1_{(\Lambda/R^2,\infty)}(H)g_R\|^2
\le\frac{C_1}{\Lambda}.
\tag{8}
$$

Choose a fixed sufficiently large $\Lambda$. Equations (7)–(8) prove that, for all sufficiently large $R$,

$$
\boxed{
\|\mathbf1_{(0,\Lambda/R^2]}(H)g_R\|^2\ge\frac12,
\qquad
\|H^{-\nu}P_+g_R\|
\ge\frac{R^{2\nu}}{\sqrt2\,\Lambda^\nu}\quad(\nu>0).
}
\tag{9}
$$

If the inverse norm is infinite, the lower bound is understood in that extended sense. For $\nu=1/2$ and $1\le\nu<5/4$, the new weighted inverse theorem makes it finite and supplies the matching upper bound

$$
\|H^{-\nu}P_+g_R\|
\le C_\nu\|\langle\rho\rangle^{2\nu}g_R\|
\le C_\nu'R^{2\nu}.
\tag{10}
$$

The zero projection is bounded on the source weight because $4\nu<5$; thus a formulation of the inverse theorem with $P_+g_R$ inside the weighted norm gives the same bound. Equation (9) retains the entire positive spectral measure, including every allowed spectral type. It is not a positive point-spectrum existence claim. Equations (9)–(10) show that the radius power of this actual child inverse cannot be improved uniformly over compact physical sources.

## Cost for the noncompact side source

Suppose the raw retained side source $b_R$ has actual child support $\rho\le C R$ and

$$
\|b_R\|\le C R^{-1}\sqrt{m_R},
\tag{11}
$$

as for the physical charge commutator before additional projection cancellations. Applying the weighted child inverse and the bounded full zero projection yields

$$
\boxed{
\|H^{-\nu}P_+b_R\|
\le C_\nu R^{2\nu-1}\sqrt{m_R}.
}
\tag{12}
$$

For $\nu=1/2$ the right side is $C\sqrt{m_R}$; for $\nu=1$ it is $CR\sqrt{m_R}$. The available extra fractional power costs still more radius. Equivalently, $\|\mathbf1_{(0,\lambda]}(H)b_R\|\le C_\nu(\lambda R^2)^\nu\|b_R\|$. At $\lambda\asymp R^{-2}$ this gives no radial gain. The rescaled actual child sources $R^{-1}g_R$ from (6) saturate the operator powers in (12).

The compact inner-center boundary is different: its child support radius is fixed, so the same inverse theorem supplies a finite constant there. For the moving collar, the support radius grows with the center, and that cost must remain in every dyadic summation. Parent moments below five do not turn (12) into the side-mass moment above nine needed by the raw quadratic-amplitude source budget.

The two packet constructions establish sharp operator and low-energy-form costs. They do not assert that the particular side source of an exact parent zero mode realizes both worst cases. Removing that source still needs information using the exact zero equations or cancellation through genuinely compatible physical coarse and refined extractions. The flat child-kernel connection does not control this complementary child spectral mass. No complete exterior closure, amplitude injectivity, or nonvanishing follows here.

## Provenance

The unit entry was reread in full for batch 77. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was read. The Markdown style skill is applied. The actual simultaneous lift, native cutoff symbol and full-kernel moment bound are accepted inputs, not re-audited. The new points are their localized collar packet, the physical spectral lower bound, and the resulting sharp moving-radius cost. The child inverse is a separate contemporaneous derivation linked above. Only this new owned note is written; no historical note, shared metadata or commit is changed. The conclusions remain pending independent review.
