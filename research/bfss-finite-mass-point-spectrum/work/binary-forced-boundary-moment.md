# Forced binary boundary moment

## Result

The sixteen actual parent equations give an exact forced relation among the regular massive-harmonic moments of the inner-boundary source. Its defect is a compact-collar expression containing the full Schur correction and the actual moving child-tube source. No homogeneous slow equation is substituted for the parent equation.

The new [weighted child inverse](binary-weighted-child-inverse.md) pays the required low-energy norms for the complete compact inner-boundary source. In fact it gives a stronger direct conclusion: the positive-child-energy response of that source has every center moment below ten, including a finite ninth moment. The full zero-child boundary data, noncompact moving-tube source and complete Schur bulk term remain in the physical equation.

There are three additional exact statements.

* The actual retained charge forcing is the compression of an orthogonal projection of the physical cutoff commutator. Its ordinary norm does not require differentiating that commutator.
* The angular raising maps at degrees zero and one have bounded left inverses on the full relative Clifford module. The forced moment relations isolate two contracted negative-child-energy norms, rather than imposing negative graph norms on the entire sixteen-row source.
* Compact child support must be used before separating the Schur terms or applying the child spectral projection. The separate normal-return terms need not preserve that support, although their complete sum does.

All constants are at fixed rank and fixed inner collar. This result gives neither an eleventh/thirteenth moment for the complete parent response nor a nonzero channel amplitude.

## Actual forcing projection

Use the actual physical Hamiltonian normal realization of [the inner-boundary source](binary-inner-boundary-source.md). To distinguish the normal projection from a charge, write

$$
\begin{aligned}
P&=JJ^*,\qquad P^\perp=1-P,\\
D&=P^\perp H_NP^\perp,\qquad B=P^\perp H_NJ,\\
\Gamma&=J-D^{-1}B,\qquad
F=J^*H_NJ-B^*D^{-1}B.
\end{aligned}
\tag{1}
$$

On the established normal Dirichlet form domain set

$$
A_\alpha=\mathcal Q_\alpha P^\perp,\qquad
\Pi_\alpha=A_\alpha D^{-1}A_\alpha^*.
\tag{2}
$$

The parent square identity gives $A_\alpha^*A_\alpha=D$. Consequently $A_\alpha D^{-1/2}$ is an isometry, its range is closed, and $\Pi_\alpha$ is the orthogonal projection onto that range. Products involving $A_\alpha^*$ are understood by this bounded extension. This does not assume that a charge preserves the normal Dirichlet operator domain.

Use the established cutoff-compatible physical realization of $J$ and $P$. For an actual common parent zero mode, choose a total scalar physical cutoff $\chi_{\rm total}=\chi_{\rm aux}\chi_{\rm side}$, where $\chi_{\rm aux}$ includes every required fast and outer-tube cutoff. It is chosen so that $x=\chi_{\rm total}\Psi_N$ is in the physical form domain and $P^\perp x$ is in the normal Dirichlet form domain. Put

$$
x=\chi_{\rm total}\Psi_N,\qquad
e_\alpha=[\mathcal Q_\alpha,\chi_{\rm total}]\Psi_N,\qquad
g=[H_N,\chi_{\rm total}]\Psi_N.
\tag{3}
$$

In particular, $e_\alpha=\chi_{\rm aux}[\mathcal Q_\alpha,\chi_{\rm side}]\Psi_N+[\mathcal Q_\alpha,\chi_{\rm aux}]\chi_{\rm side}\Psi_N$. Both terms, including every commutator inside $\chi_{\rm aux}$, are retained in $e_\alpha$ and in $g=\mathcal Q_\alpha e_\alpha$.

Then $\mathcal Q_\alpha x=e_\alpha$ and $g=\mathcal Q_\alpha e_\alpha$ in the form dual. With $h=J^*x$, the normal equation gives $x=\Gamma h+D^{-1}P^\perp g$. Since $P^\perp g=A_\alpha^*e_\alpha$,

$$
\boxed{
\mathcal Q_\alpha\Gamma h=(I-\Pi_\alpha)e_\alpha,\qquad
a_\alpha h=J^*(I-\Pi_\alpha)e_\alpha,\qquad
a_\alpha=J^*\mathcal Q_\alpha\Gamma.
}
\tag{4}
$$

In particular,

$$
\boxed{\|a_\alpha h\|\le\|e_\alpha\|.}
\tag{5}
$$

The same construction gives the exact form factorization

$$
\mathcal Q_\alpha\Gamma=(I-\Pi_\alpha)\mathcal Q_\alpha J,\qquad
F=(\mathcal Q_\alpha\Gamma)^*(\mathcal Q_\alpha\Gamma).
\tag{6}
$$

These identities hold for every parent charge with the same chosen $J$ and the complete cutoff in (3). They do not require a common kernel for the different fast charge matrices. The child-side contribution can subsequently be separated from the fast and outer-collar contributions, but the latter remain in the forcing. Removing an auxiliary cutoff requires its established collar estimate or the corresponding explicit boundary functional; it is not part of the exact identities (3)--(6).

## Complete slow defect

Let $H$ be the canonical physical child Hamiltonian and retain the full relative Clifford module. Write

$$
s_\alpha=Q_\alpha-i\sum_{i=1}^{9}c_{\alpha i}\partial_{C_i},
\qquad s_\alpha^2=L=H+K,\qquad K=-\Delta_C/2.
\tag{7}
$$

The coefficients $c_{\alpha i}$ include the child grading. They commute with $H$ and anticommute with the odd child charge as required by the graded tensor product. Define $V=F-L$ and $\ell=\Gamma^*g$. The actual equations become

$$
\boxed{
\begin{aligned}
r_\alpha:=s_\alpha h
&=(s_\alpha-a_\alpha)h+J^*(I-\Pi_\alpha)e_\alpha,\\
f:=Lh&=\ell-Vh.
\end{aligned}
}
\tag{8}
$$

The full retained $h$ occurs in both correction terms. Replacing $Vh$ by its identified child-zero cubic column would change this equation.

Take a smooth inner center cutoff $\eta$ and set $g_\partial=[K,\eta]h$, $m_\alpha=[s_\alpha,\eta]$. Since $[s_\alpha,L]=0$ and $[s_\alpha,[K,\eta]]=[L,m_\alpha]$,

$$
\boxed{
s_\alpha g_\partial
=[K,\eta]r_\alpha-m_\alpha f+L(m_\alpha h).
}
\tag{9}
$$

Every term on the right is supported in the fixed center collar. Initially $r_\alpha$ is locally $L^2$ and $f=Lh$ may be only a form-dual distribution. Equation (9) is used in that sense; a second slow derivative of the parent state is not assumed.

## Adjusted moment relation

Restrict to $P_*=\mathbf1_{(0,\lambda_*]}(H)$ with fixed $\lambda_*>0$. For a normalized spherical harmonic $Y_{jm}$, let

$$
p_{jm,\lambda}(C)
=r^jY_{jm}(\omega)
\sum_{k\ge0}\frac{\lambda^kr^{2k}}{2^kk!(j+9/2)_k}.
\tag{10}
$$

This is precisely the regular massive harmonic in [the sharp compact-source criterion](binary-inner-boundary-source.md#sharp-compact-source-criterion). Denote its moment map by $\mathcal M_j$, collecting the finitely many degree-$j$ harmonic components. The bounded-energy restriction makes the center-compact series converge.

Set $M_j=\mathcal M_j(g_\partial)$ and $N_{\alpha,j}=\mathcal M_j(s_\alpha g_\partial)$. The latter is well defined without $Q_\alpha g_\partial\in L^2$: $Q_\alpha P_*$ is bounded, and the center derivative is moved to (10). A compact-center $L$-exact distribution has zero adjusted moment, so (9) gives

$$
\boxed{
N_{\alpha,j}
=\mathcal M_j\!\left([K,\eta]r_\alpha-m_\alpha f\right).
}
\tag{11}
$$

For regular data its first term is the collar integral of $(\nabla\eta\cdot\nabla p_j^*+\tfrac12\Delta\eta\,p_j^*)r_\alpha$; the second is the pairing of $f$ with $-p_j^*m_\alpha$. The distributional version follows by smoothing. There is no integral of a growing massive harmonic over noncompact bulk. Substituting (8) retains both $Vh$ and the actual side commutator.

Identify harmonic coefficient vectors with solid harmonic polynomials, with their spherical $L^2$ norm. Define the sixteen-row raising and lowering maps by

$$
\begin{aligned}
(C_jP)_\alpha
&=\sum_i c_{\alpha i}
 \left(C_iP-\frac{|C|^2}{2j+7}\partial_iP\right),\\
(E_jP)_\alpha&=\sum_i c_{\alpha i}\partial_iP.
\end{aligned}
\tag{12}
$$

Termwise differentiation of (10), harmonic decomposition and integration by parts give

$$
\boxed{
\mathbf Q M_j+i(2j+7)C_{j-1}M_{j-1}
+i\frac{2H}{(2j+9)^2}E_{j+1}M_{j+1}=N_j.
}
\tag{13}
$$

Here $(\mathbf Q M_j)_\alpha=Q_\alpha M_j$; the lowering-degree term is absent at $j=0$. The factors use the normalized harmonics in (10). In particular the degree-one and degree-two raising coefficients are $9$ and $11$.

## Finite angular inverse

Both $C_0$ and $C_1$ are injective, including on arbitrary child multiplicity. The constant-degree Clifford identity gives $C_0^*C_0=8I$.

For degree one, use Hermitian orbital and relative-spin generators

$$
L_{ij}=-i(C_i\partial_j-C_j\partial_i),\qquad
J_{ij}=-\frac i4\theta^{\mathsf T}\gamma^i\gamma^j\theta.
\tag{14}
$$

The orbital Casimir is $8I$, while the full relative module has Casimir $18I$, as used in [the quadrupole calculation](binary-quadrupole-kernel.md#casimir-value). For $P=C\cdot v$, put $(Tv)_\alpha=\sum_i c_{\alpha i}v_i$. Direct Clifford contraction gives $(T^*T)_{ii}=8I$ and $(T^*T)_{ij}=4iJ_{ij}$ for $i\ne j$. Therefore

$$
T^*T=60I-2\mathcal C_{\rm tot},\qquad
\mathcal C_{\rm tot}=\sum_{i<j}(L_{ij}+J_{ij})^2\ge0.
\tag{15}
$$

Using normalized spherical averages gives $\|P\|^2=\|v\|^2/9$ and $\|C_1P\|^2=(72\|v\|^2-\langle v,T^*Tv\rangle)/81$. Hence

$$
\boxed{C_1^*C_1=\frac{12+2\mathcal C_{\rm tot}}9\ge\frac43I.}
\tag{16}
$$

Set $L_j=(C_j^*C_j)^{-1}C_j^*$ for $j=0,1$. Then $\|L_0\|=1/\sqrt8$ and $\|L_1\|\le\sqrt3/2$. No decomposition of $9\otimes256$ is needed. Child grading leaves these bounds unchanged.

On $P_*$ let $\mathbf S=\mathbf QH^{-1/2}$, so $\|\mathbf S\|=4$. Applying the left inverses to (13) yields

$$
\begin{aligned}
v_1&=\frac i{11}L_1\mathbf S M_2
-\frac{2H^{1/2}}{11\cdot13^2}L_1E_3M_3,\\
v_0&=\frac i9L_0\mathbf S v_1
-\frac2{9\cdot11^2}L_0E_2M_2,\\
\delta_1&=-\frac i{11}L_1N_2,\\
M_1&=H^{1/2}v_1+\delta_1,\\
M_0&=Hv_0-\frac i9L_0N_1+\frac i9L_0\mathbf Q\delta_1.
\end{aligned}
\tag{17}
$$

The norm of $(v_0,v_1)$ is bounded by a fixed multiple of $\|M_2\|+\sqrt{\lambda_*}\|M_3\|$. Since the angular maps commute with $H$,

$$
\boxed{
\begin{aligned}
&H^{-1/2}M_1,\ H^{-1}M_0\in\mathcal H\\
&\qquad\Longleftrightarrow\qquad
H^{-1/2}L_1N_2,\ H^{-1}L_0N_1\in\mathcal H.
\end{aligned}
}
\tag{18}
$$

The norms are bounded in either direction by the other pair plus $C(\|M_2\|+\sqrt{\lambda_*}\|M_3\|)$. Once the dipole condition holds, $\mathbf Q\delta_1=H\mathbf S H^{-1/2}\delta_1$ already belongs to $\operatorname{Ran}H$.

The identified [quadratic-primitive cubic pair](binary-quadratic-threshold-primitive.md) has $r_\alpha=H^{3/2}R_\alpha$ and $f=H^2F$ on the child-zero input. It satisfies (18) from the existing positive graph norms. More generally, compact-collar rows $r_\alpha=HR_\alpha$, $f=HF$ suffice. These statements do not identify the complete defect (8) with those rows.

## Compact physical payment

The new weighted child inverse pays the actual compact source $g_\partial$ directly, more strongly than checking (18) term by term. This step uses the combined raw source.

Choose the factor $\chi_{\rm side}=\chi(|U|/(\delta|c|))$ of $\chi_{\rm total}$ in the same physical chart as $J$. The operation $J^*$ integrates the fast variable at fixed $(C,U)$, so the auxiliary physical cutoffs do not change the support implication

$$
h=J^*\chi_{\rm total}\Psi_N
\quad\Longrightarrow\quad
\operatorname{supp}_Uh\subset\{|U|\le C\delta|C|\}.
\tag{19}
$$

On the fixed center collar, $h$ and $g_\partial$ have bounded child support. The native parent kinetic form and bounded fiber derivatives of $J$ there give local slow $H^1$ regularity. Thus $g_\partial\in L^2$; only its first center derivative is used. This also follows by approximation with the established physical cutoffs.

Let $\rho=(1+|U|^2)^{1/2}$, let $\rho\le L_\chi$ on this support, and let $P_+=1-\mathbf1_{\{0\}}(H)$. The [weighted inverse theorem](binary-weighted-child-inverse.md) includes the bounded weighted full zero-mode projection and gives

$$
\boxed{
\|H^{-1}P_+g_\partial\|_{L^2_C}
\le C_H\|\rho^2g_\partial\|_{L^2_C}
\le C_HL_\chi^2\|g_\partial\|_{L^2_C}.
}
\tag{20}
$$

The right side is applied before $P_+$ or the regular massive-harmonic series spreads the child support. This is a physical low-energy estimate, not an inference from positive graph regularity alone.

Put $w=H^{-1}P_+g_\partial$ and $b_\partial=(H+K)^{-1}P_+g_\partial$. The vector $w$ still has compact center support, say $|C|\le R_\eta$ with $R_\eta\ge1$. The [weighted response proof](binary-quadratic-threshold-primitive.md#weighted-response-including-the-source-region) applies with numerator power $1$ and center norm exponent $9/2$. Its far-source kernel identity is

$$
\int_{\mathbb R^9}|C|^9\|G_H(C)Hv\|^2\,dC=C\|P_+v\|^2.
\tag{21}
$$

The source-region bound is the joint spectral inequality $\lambda/(\lambda+|\xi|^2/2)\le1$. Combining it with compact-source Minkowski gives

$$
\boxed{
\|\langle C\rangle^{9/2}b_\partial\|
\le C R_\eta^{9/2}\|H^{-1}P_+g_\partial\|
\le C_HR_\eta^{9/2}L_\chi^2\|g_\partial\|.
}
\tag{22}
$$

Thus the endpoint ninth moment is finite, and $\int_{|C|>R}\|b_\partial\|^2=o(R^{-9})$. Since $Lb_\partial=0$ outside the compact source and $H\ge0$, center Caccioppoli gives $\|\nabla_Cb_\partial\|_{\mathcal A_R}\le CR^{-1}\|b_\partial\|_{\mathcal A_R^+}$. An annular quadratic-test boundary current is consequently at most $CR^{9/2}\|b_\partial\|_{\mathcal A_R^+}=o(1)$. Bounded moving observation rows with derivative $O(R^{-1})$ preserve this conclusion. A nonzero quadrupole asymptotic cannot come from this compact positive-child response.

The fractional extension in the same [weighted inverse theorem](binary-weighted-child-inverse.md#compact-source-response) gives $\|H^{-\nu}P_+g_\partial\|\le C_{H,\nu}\|\rho^{2\nu}g_\partial\|$ for $1\le\nu<5/4$. The right side is finite by the same raw compact support. Its proved response estimate at $q=4\nu+5$ therefore gives every center moment $q<10$, with the source region included. The endpoint ten and the eleventh/thirteenth moments are not asserted.

Equation (20) also pays (18): each adjusted $M_j$ is $H$ times the bounded compact-center moment of $w$, and (13) puts both contracted defect moments in the required classes. There is no need to assign separate negative child-energy bounds to the terms of (8), whose normal inverses can destroy the compact support visible in (19).

## Moving collar distinction

The constant in (20) grows quadratically with the child support radius. It is not a uniform estimate for the noncompact side collar. On $|C|\asymp R$, let $e_{\alpha,R}^{\rm side}$ be the localized child-side term $\chi_{\rm aux}[\mathcal Q_\alpha,\chi_{\rm side}]\Psi_N$ from (3). Define $m_R^\chi$ as in [the physical commutator norm](binary-inner-boundary-source.md#moving-child-tube-source), with the same auxiliary and center-cutoff factors included in its density. Then

$$
\|e_{\alpha,R}^{\rm side}\|^2=\frac{m_R^\chi}{2R^2}.
\tag{23}
$$

Applied to this annular input, the contraction in (5) bounds the global norm of its projected retained contribution by this ordinary norm. The other cutoff contributions in (3) remain separate. This does not commute the annular cutoff through $\Pi_\alpha$, or assert that $\Pi_\alpha$ commutes with $H$ or preserves child or center support. Even the raw compression $J^*e_{\alpha,R}^{\rm side}$, which retains support $|U|\lesssim R$, incurs

$$
\|H^{-1}P_+J^*e_{\alpha,R}^{\rm side}\|
\le C_H R^2\|e_{\alpha,R}^{\rm side}\|
\le C_H R\sqrt{m_R^\chi}.
\tag{24}
$$

The complete projected term requires its own weighted estimate. Applying a fixed compact-source estimate separately at every radius therefore does not produce the missing noncompact source budget from parent moments below five. The raw quadratic-amplitude norm budget still contains $R^{9/2}\sqrt{m_R^\chi}$; a cancellation or stronger source estimate is needed for its summation.

The physical equation retains $\eta(\ell-Vh)$ as well as $g_\partial$. This result controls the positive-child compact inner-boundary response through every center moment below ten. It does not remove child-zero inner-boundary moments, the noncompact side collar, or the full bulk correction. The original positive point-spectrum problem remains open.

## Provenance

The unit entry was reread in full for this batch. The forum is closed, no partner or other unit is used, and AGENTS2.md was not read. The Markdown style skill remains in use. A focused boundary helper derived the forced recurrence, its finite angular left inverses, and the normal-form projection identity. The compact physical support argument connects them to the separately owned weighted child inverse theorem. The earlier one-derivative interface, strong channel asymptotic and quadratic primitive are used unchanged.

The display-delimiter, equation-tag, local-link/anchor, whitespace and control-character checks passed. The regular massive-harmonic differentiation identities and angular lower-bound constants were checked with exact rational arithmetic through uv. These are reproduction and documentation checks, not an independent proof audit.

Only this new note belongs to this route. No old note, shared metadata or commit was changed. This is new exploration, pending independent review.
