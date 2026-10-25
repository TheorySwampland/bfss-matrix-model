# Binary outgoing center collar

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) was read fully. This note proves an integrable quantum-center propagation estimate, controls the complete inner cutoff current for an explicit outgoing class, and gives an abstract transfer from a global exterior physical column to an actual isometric wave operator. The required global physical column is a separate hypothesis, stated explicitly below. No annular survival or scalar trajectory is assumed. The new deductions await independent review.

## Center operator

Work on $\mathscr H=L^2(\mathbb R^9;\mathfrak h)$ with a fixed finite internal Hilbert space. Let

$$
H_0=-\tfrac12\Delta_C+E,\qquad H_R=H_0+V_R(C),\qquad
w_R(C)=\langle C/R\rangle^{-2},\qquad R\ge1.
\tag{OC1}
$$

Here $E$ is any fixed Hermitian matrix, and $V_R$ is a smooth bounded Hermitian matrix potential. Assume that, for every derivative needed below,

$$
\|w_R^{-1}(\partial_C^\beta V_R)w_R^{-1}\|_{L^\infty}
\le v_\beta R^{-5-|\beta|}.
\tag{OC2}
$$

The actual finite references $V_R=a_RP\mathcal MP$ and $V_R=a_RG\mathcal MG$ satisfy (OC2), when $a_R$ is smoothly cut off inside a fixed multiple of $R$ and equals $m(C)^{-5}$ throughout the exterior. Their full matrices need not commute with $E$ or have a sign. Constants may depend on that fixed window and its finite derivative family; no uniformity over growing child windows is asserted.

Define the explicit initial norm

$$
\mathfrak F_{R,J}(f)
=\sum_{|\beta|\le J}\|w_R^{-1}p_C^\beta f\|.
\tag{OC3}
$$

For each fixed integer $J\ge0$, and sufficiently large $R$, the result is

$$
\boxed{
\begin{aligned}
\sum_{|\beta|\le J}\int_0^\infty
\|w_Rp_C^\beta e^{-itH_R}f\|\,dt
&\le C_JR^2\mathfrak F_{R,J}(f),\\
\sum_{|\beta|\le J}\int_0^\infty
\|w_Rp_C^\beta(e^{-itH_R}-e^{-itH_0})f\|\,dt
&\le C_JR^{-1}\mathfrak F_{R,J}(f).
\end{aligned}}
\tag{OC4}
$$

These are time-integrated norms, stronger for the present purpose than the time-square-integrable norms in [center smoothing comparison](binary-center-smoothing-comparison.md). The initial spatial weight in (OC3) is an additional hypothesis. Compact smooth outgoing packets satisfy it uniformly in $R$.

## Integrable free kernel

Let $v_R(C)=\langle C/R\rangle^{-5}$. The exact free Schrödinger kernel and Cauchy–Schwarz give

$$
\|v_Re^{-itH_0}v_R\|
\le(2\pi|t|)^{-9/2}\|v_R\|_2^2
\le C(R^2/|t|)^{9/2}.
\tag{OC5}
$$

The internal factor $e^{-itE}$ is unitary and commutes with the scalar weights. Thus the same constant works at every internal threshold, with no dimension factor. Equivalently, the scalar weighted kernel dominates the norm of the vector-valued integral. Unitarity also bounds (OC5) by one.

Interpolate the analytic family $v_R^ze^{-itH_0}v_R^z$ on $0\le\operatorname{Re}z\le1$. On the first boundary its norm is at most one; on the second it has the bound (OC5), since the additional imaginary powers are unitary multipliers. At $z=2/5$, $v_R^{2/5}=w_R$. Consequently

$$
\boxed{
\|w_Re^{-itH_0}w_R\|
\le k_R(t):=C\min\{1,(R^2/|t|)^{9/5}\},
\qquad \int_0^\infty k_R(t)\,dt\le c_0R^2.
}
\tag{OC6}
$$

Only the explicitly integrable exponent $9/5>1$ is used. This argument uses the exact free kernel, not a nontrapping assertion for an interacting Hamiltonian.

## Complete finite potential

Put $B_R=w_R^{-1}V_Rw_R^{-1}$ and $b_R=\|B_R\|\le v_0R^{-5}$. Multiplying the exact bounded-potential Duhamel formula by $w_R$ yields

$$
w_Ru(t)=w_Re^{-itH_0}f
-i\int_0^t w_Re^{-i(t-s)H_0}w_RB_Rw_Ru(s)\,ds,
\qquad u(t)=e^{-itH_R}f.
\tag{OC7}
$$

On a finite time interval, convolution with (OC6) and (OC3) gives

$$
\|w_Ru\|_{L^1_tL^2}
\le c_0R^2\|w_R^{-1}f\|
+c_0R^2b_R\|w_Ru\|_{L^1_tL^2}.
\tag{OC8}
$$

Take $R$ large enough that $c_0v_0R^{-3}\le1/2$. Absorb the last term and increase the interval to $[0,\infty)$. This proves the first line of (OC4) for $J=0$ without any prior assumption of integrability.

For derivatives, commute $p_C^\beta$ through the equation relative to $H_0$. The entire forcing is

$$
p_C^\beta(V_Ru)
=V_Rp_C^\beta u
+\sum_{0<\gamma\le\beta}c_{\beta\gamma}
(\partial_C^\gamma V_R)p_C^{\beta-\gamma}u.
\tag{OC9}
$$

The first term is absorbed with the same constant as in (OC8). Every other coefficient has norm at most $v_\gamma R^{-5-|\gamma|}$ between the two $w_R$ factors. Induction on $|\beta|$ therefore proves the first line of (OC4), with constants independent of the time interval. All these commutators are literal matrix products; the internal matrices have not been diagonalized simultaneously.

Apply (OC6) once more to the Duhamel expression for $p_C^\beta(u-e^{-itH_0}f)$. Using the first line gives

$$
\|w_Rp_C^\beta(u-e^{-itH_0}f)\|_{L^1_tL^2}
\le C_J R^2\sum_{\gamma\le\beta}
R^{-5-|\gamma|}R^2\mathfrak F_{R,J}(f)
\le C_JR^{-1}\mathfrak F_{R,J}(f).
\tag{OC10}
$$

This proves the second line. Smooth finite-time domain arguments justify the commutations, and density extends them to (OC3). No conservation of an ordinary momentum derivative is asserted.

The same convolution estimate with $f=w_Rg$ proves

$$
\int_0^\infty\|w_Re^{-itH_R}w_R\|\,dt
\le\frac{c_0R^2}{1-c_0R^2b_R}.
\tag{OC11}
$$

It also implies $\|w_Re^{-itH_R}f\|\to0$ for every $f\in\mathscr H$. For initial data in (OC3), use (OC7): the free term tends to zero by (OC6), and a bounded kernel tending to zero convolved with an $L^1$ function tends to zero. Approximation and unitarity give the assertion for all initial data.

The Laplace transform of (OC11), and adjunction on the other side, bound $w_R(H_R-z)^{-1}w_R$ uniformly for nonreal $z$. The imaginary part bounds the Poisson integral of the spectral measure of $w_Rg$ uniformly, so that measure is absolutely continuous. The range of the positive multiplier $w_R$ is dense. Hence $H_R$ is purely absolutely continuous. This conclusion is for the finite reference; it is not an absence theorem for the parent.

## Outgoing free packet

Fix a compact set $\mathcal K\subset\{X_1>4\}$ and a smooth vector-valued $F$ supported in $\mathcal K$. Let

$$
f_R(C)=R^{-9/2}e^{ik\cdot C}F(C/R),
\qquad k_1\ge k_0>0,\qquad |k|\le k_1^*,
\tag{OC12}
$$

where $k_0,k_1^*$ and $\mathcal K$ are fixed. For $F$ in a bounded set of any required finite Sobolev norm, $\mathfrak F_{R,J}(f_R)$ is uniformly bounded. The center packet is a genuine wavefunction; no center path is prescribed.

For every fixed derivative order $J$ and every requested $L>0$,

$$
\boxed{
\sum_{|\beta|\le J}\int_0^\infty
\|\mathbf1_{\{|C|\le2R\}}p_C^\beta e^{-itH_0}f_R\|\,dt
\le C_{J,L,F}R^{-L}.
}
\tag{OC13}
$$

Here is a direct estimate valid also at very small and very large times. In the free kernel phase, for $|C|\le2R$ and $Y/R\in\mathcal K$,

$$
\partial_{Y_1}\left(\frac{|C-Y|^2}{2t}+k\cdot Y\right)
=\frac{Y_1-C_1}{t}+k_1\ge\frac{2R}{t}+k_0.
\tag{OC14}
$$

Integration by parts $n$ times in $Y_1$ gives, after taking the norm over the output ball,

$$
\|\mathbf1_{\{|C|\le2R\}}p_C^\beta e^{-itH_0}f_R\|
\le C_{n,J,F}R^9t^{-9/2}
\bigl[R(k_0+R/t)\bigr]^{-n}.
\tag{OC15}
$$

Every derivative of the inverse phase gradient is paid by the same factor, because $t(k_0+R/t)\ge R$. Center derivatives may first be moved to $f_R$, where they produce only bounded carrier factors and scaled derivatives of $F$. Integrating (OC15) on $0<t<R$ and $t\ge R$ gives $C_{n,J,F}R^{11/2-n}$ for $n>7/2$. Choosing $n$ sufficiently large proves (OC13). The constant requires only finitely many additional derivatives of $F$ for each stated $L$.

## Actual inner current

Choose a fixed radial smooth function $\chi_R(C)=\chi(|C|/R)$, zero for $|C|\le R$ and one for $|C|\ge2R$. The reference potential and internal matrix commute with this scalar multiplier. Its complete current is

$$
[H_R,\chi_R]=[T_C,\chi_R]
=-\nabla\chi_R\cdot\nabla_C-\tfrac12\Delta\chi_R.
\tag{OC16}
$$

On its support, $w_R$ is bounded below by a fixed positive constant. Apply (OC13) to the free part and (OC10) to the difference. The two actual terms of (OC16) then give

$$
\boxed{
\int_0^\infty\|[T_C,\chi_R]e^{-itH_R}f_R\|\,dt
\le C_F R^{-2}.
}
\tag{OC17}
$$

The leading power is $R^{-1}$ from the cutoff gradient times the $R^{-1}$ integrated perturbation difference. The cutoff Laplacian is smaller. The free contribution can be made smaller than any prescribed inverse power by (OC13).

For generic initial data in (OC3) there is still the finite, but not small, estimate

$$
\int_0^\infty\|[T_C,\chi_R]e^{-itH_R}f\|\,dt
\le C R\mathfrak F_{R,1}(f).
\tag{OC18}
$$

That finiteness is sufficient for the wave-operator existence argument. Smallness of the prepared-state comparison uses the additional outgoing condition (OC12).

## Exterior physical transfer

The following hypothesis states exactly what a global physical reconstruction must supply. Let $H_{\rm phys}$ be self-adjoint on the complete physical Hilbert space. Suppose there is an isometry

$$
\mathcal I_R:L^2(\{|C|>R\};\mathfrak h)\longrightarrow\mathscr H_{\rm phys}
\tag{OC19}
$$

whose Hamiltonian action is defined on compact smooth exterior coefficient inputs and satisfies, for some fixed $J\ge2$ and $\gamma>2$,

$$
\boxed{
\|(H_{\rm phys}\mathcal I_R-\mathcal I_RH_R)g\|
\le C\sum_{|\beta|\le J}\||C|^{-\gamma}p_C^\beta g\|,
\qquad \operatorname{supp}g\subset\{|C|>R\}.
}
\tag{OC20}
$$

All output in this estimate is physical, with no left child projection. The map must be one global exterior column, including its actual domain and normalizations. An independently chosen column on each annulus does not imply (OC19)–(OC20). An angular cutoff would contribute its own current and is not included in these hypotheses.

Put $B_R=\mathcal I_R\chi_R$ in this section only; it is a contraction on the full coefficient Hilbert space. The exact transfer defect is

$$
H_{\rm phys}B_R-B_RH_R
=(H_{\rm phys}\mathcal I_R-\mathcal I_RH_R)\chi_R
+\mathcal I_R[T_C,\chi_R].
\tag{OC21}
$$

On $|C|>R$, $|C|^{-\gamma}\le C_\gamma R^{-\gamma}w_R$ for $\gamma\ge2$. Derivatives of $\chi_R$ have their supported inverse-radius factors. Equations (OC4) and (OC20) therefore imply

$$
\int_0^\infty
\|(H_{\rm phys}\mathcal I_R-\mathcal I_RH_R)
\chi_Re^{-itH_R}f\|\,dt
\le C R^{2-\gamma}\mathfrak F_{R,J}(f).
\tag{OC22}
$$

Together with (OC18), this makes (OC21) integrable on a dense weighted smooth input space. The domain identity extends to these evolved inputs by outer compact cutoffs, the displayed source bounds and closedness of $H_{\rm phys}$. In particular, one does not assume the evolving center has compact support.

The strong limit

$$
\boxed{
\Omega_R^+=\operatorname*{s-lim}_{t\to+\infty}
e^{itH_{\rm phys}}B_Re^{-itH_R}
}
\tag{OC23}
$$

exists first on that dense space by the integrable exact defect and then on all of $\mathscr H$ by the uniform contraction bound. Local decay following (OC11) gives
$\|(1-\chi_R)e^{-itH_R}f\|\to0$. Exact isometry in (OC19) now gives

$$
\|\Omega_R^+f\|=\|f\|,\qquad
e^{-isH_{\rm phys}}\Omega_R^+
=\Omega_R^+e^{-isH_R},\qquad s\in\mathbb R.
\tag{OC24}
$$

Thus the range of $\Omega_R^+$ is absolutely continuous for the actual parent, because the reference is purely absolutely continuous. This proves an isometric channel wave operator, not asymptotic completeness of the parent.

For the outgoing packet (OC12), $\chi_Rf_R=f_R$. Combining (OC17) and (OC22) proves both the all-time forward comparison and its infinite-time endpoint:

$$
\boxed{
\begin{aligned}
\sup_{t\ge0}\|e^{-itH_{\rm phys}}\mathcal I_Rf_R
-\mathcal I_R\chi_Re^{-itH_R}f_R\|
&\le C_F(R^{-2}+R^{2-\gamma}),\\
\|\Omega_R^+f_R-\mathcal I_Rf_R\|
&\le C_F(R^{-2}+R^{2-\gamma}).
\end{aligned}}
\tag{OC25}
$$

For the physical source exponents above five, the result is $O(R^{-2})$. In particular, if $P_{\rm pp}(H_{\rm phys})$ denotes the entire parent point projection,

$$
\|P_{\rm pp}(H_{\rm phys})\mathcal I_Rf_R\|
\le C_FR^{-2}.
\tag{OC26}
$$

The full repeated physical evolution is present in (OC21)–(OC25). There is no first-insertion approximation and no omitted complementary return.

## Scope

The center statements (OC4), (OC13) and (OC17) are unconditional for the specified finite references and outgoing family. The physical statements (OC23)–(OC26) require the actual global column (OC19)–(OC20), with its full Hamiltonian domain. They cannot be applied directly to the annular columns of batch 105. The same fixed inner smoothing is used for the reference and the column; no angular or artificial annular current is silently removed.

When that global construction is supplied, the result describes the scattering and small point overlap of this explicit prepared channel family. It does not exclude every parent eigenstate, prove a positive eigenvalue, or decide the original higher-rank assertion.
