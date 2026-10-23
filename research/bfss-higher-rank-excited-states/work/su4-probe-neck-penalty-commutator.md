# SU(4) probe neck penalty commutator

Date: 2026-10-23. Batch: 084. Status: the literal finite-probe commutator with the original scalar coarse neck has every prescribed positive total source weight, compactly from the original negative Hilbert or graph input. Both nonlocal legs and the actual momentum-cap order are retained. The original probe has every fixed child moment; no modified-atom moment is used. A separate child-only padding factor leaves an explicit persistent commutator. The support specification in the global residual does not by itself remove that companion. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original finite probe

Keep the original child reference and source column of [inherited threshold reference](su4-inherited-threshold-reference.md), equations (2)–(4):

$$
C_3=(C_{\mathrm p},B),\qquad B=B_3:\mathbb C^m\longrightarrow\mathscr H_3,
\qquad
h_3=H_3+C_{\mathrm p}C_{\mathrm p}^*+BB^*.
\tag{1}
$$

The source direct sum in (1) is the original one. This literal physical penalty therefore has no proper–probe cross summand. Its source Gram need not be diagonal: \(C_{\mathrm p}^*B\), the corresponding entries of the complete fast source metric, and every cross entry of the global fast feedback remain unchanged.

The columns are the prescribed smooth compact spectral images

$$
Bv=\sqrt{t_3}\sum_{j=1}^m v_j\eta_0(h_{3,0})u_j,
\qquad
\|\rho_3^N B\|<\infty\quad\text{for every fixed }N\ge0,
\qquad \rho_3=\langle X_3\rangle.
\tag{2}
$$

Here \(u_j\) are the original compact smooth physical probes. This is the actual construction in [zero probe spectral factor](su4-zero-probe-spectral-factor.md), equation (2), together with the physical weighted functional calculus in [reference filtered domain](su4-reference-filtered-domain.md), equations (34)–(39). Constants depend on \(N\); there is no finite moment ceiling. The weighted local graph moments also hold, although the principal estimate below needs only the Hilbert moments.

Restore the spectator identity on \(L^2_y\), and set

$$
r=\langle y\rangle,\qquad
\varrho=\langle X_3,y\rangle,\qquad
L=H_3+T_y,\qquad
\mathcal H_b=\{u:\varrho^b u\in L^2\},\qquad
\mathcal Y_b=(\mathcal D_{-b})^*.
\tag{3}
$$

The graph \(\mathcal D_b\) is the original physical product charge graph. The bounded penalty gives the equivalent modified-child product form graph, without a new child spectral projection.

## Literal scalar neck

Denote the original homogeneous scalar coarse neck or its admitted scalar cone padding by \(\Pi_N(X_3,y)\). For a collar its deep value is zero; for coarse-cone padding it is one. A fixed outer activation factor can be included in that scalar deep value \(\pi_{\mathrm d}(y)\). The actual cutoff geometry gives

$$
d_N=\Pi_N-\pi_{\mathrm d},\qquad
\operatorname{supp}d_N
\subset\{\rho_3\ge cr\}\ \cup\ \{r\le R_0\}.
\tag{4}
$$

All these multipliers are real and bounded. The second set includes the fixed outer activation region. This is the original physical-radius cone of [deep child return source](su4-deep-child-return-source.md), equations (3)–(4). Its complementary deep-face support is explicitly retained in [regular child two-sided current](su4-regular-child-two-sided-current.md), after equation (16). Equation (4) concerns the actual scalar neck factor, not an additional child-only padding or the support of a propagated field.

Set \(E_B=d_NB\). Since \(\pi_{\mathrm d}(y)\) commutes with \(B\), the exact nonlocal commutator is

$$
\boxed{
K_B:=[BB^*,\Pi_N]=BE_B^*-E_BB^*.
}
\tag{5}
$$

At fixed \(y\) its kernel is

$$
K_B(X_3,X_3';y)
=\sum_j B_j(X_3)B_j(X_3')^*
\bigl(\Pi_N(X_3',y)-\Pi_N(X_3,y)\bigr).
\tag{6}
$$

Thus one endpoint may lie deep inside the coarse cone while the other lies on its complement. Both terms in (5) are needed. In particular \(BE_B^*\) does not inherit the output support of \(E_B\).

## Positive physical source map

For each fixed \(a,N\ge0\), the original moments and (4) give the fiberwise estimates

$$
\|\varrho_y^a B\|\le C_a r^a,\qquad
\|\varrho_y^a E_B(y)\|\le C_{a,N}r^{-N},
\qquad \varrho_y=\langle X_3,y\rangle.
\tag{7}
$$

On \(\rho_3\ge cr\), one has \(\varrho_y\le C\rho_3\); the \((a+N)\)-th probe moment pays \(r^{-N}\). For bounded \(r\), a finite weighted column norm proves the same estimate with a larger constant. No moment of a modified child atom occurs.

For fixed \(s,t\ge0\), preserve the literal two orders:

$$
\begin{aligned}
\varrho_y^tBE_B(y)^*\varrho_y^s
&=(\varrho_y^tB)(\varrho_y^sE_B(y))^*,\\
\varrho_y^tE_B(y)B^*\varrho_y^s
&=(\varrho_y^tE_B(y))(\varrho_y^sB)^*.
\end{aligned}
\tag{8}
$$

Choosing \(N>\max\{s,t\}\) in (7) gives a uniform fiber norm. Integration proves

$$
\boxed{
K_B:\mathcal H_{-s}\longrightarrow\mathcal H_t
\hookrightarrow\mathcal Y_t
\quad\text{boundedly for every fixed }s,t\ge0.
}
\tag{9}
$$

The map into \(\mathcal Y_t\) is compact. Apply (9) first at weight \(t+1\). Its output outside total radius \(R\) has norm \(O(R^{-1})\) in \(\mathcal H_t\), hence in \(\mathcal Y_t\). On a fixed physical ball, the charge form controls the ordinary first derivative up to a bounded local Yukawa term. Local Rellich and duality make compactly supported \(L^2\) embed compactly into the physical form dual. Output truncation proves the assertion without differentiating the incoming field. The total radius controls both child and spectator escape.

In particular,

$$
\boxed{
K_B:\mathcal D_{-1}\longrightarrow\mathcal Y_t,\qquad
K_B:\mathcal D_{-\sigma}\longrightarrow\mathcal Y_t,
\quad \tfrac12<\sigma<1,\quad t>1,
\quad\text{compactly}.
}
\tag{10}
$$

This also holds from the original outer-weighted product graphs, since \(\mathcal D_{-s}^{(y)}\hookrightarrow\mathcal H_{-s}\). It estimates a literal current on a supplied negative field; no selected inverse is applied to negative forcing.

For the parent source, retain the original cut outer physical column \(I_c\) in its left slot. Its Gaussian normalization, fixed fast moments and actual cut support preserve each prescribed total Hilbert weight. Thus

$$
I_cK_B:\mathcal H_{-s}\longrightarrow
L_t^2(\mathscr H_4)\hookrightarrow\mathcal Y_{4,t}
\quad\text{compactly into }\mathcal Y_{4,t}.
\tag{11}
$$

The same tail and local-duality proof gives compactness. This uses the original physical column placement recorded in [point-neck physical source](su4-point-neck-physical-source.md), equation (5), and does not replace \(I_c\) by an uncut column outside its chart.

## Original cap order

Use the smooth outer caps \(\kappa_0(T_y),\kappa_1(T_y)\) of [mixed deep-product selection](su4-mixed-deep-product-selection.md), equations (3)–(5). They satisfy \(\kappa_0^2+\kappa_1^2=1\), with input weights \(-1\) and \(-\sigma\) on every coordinate of the same complete fiber. The exact expression is

$$
K_Bu=K_B\kappa_0(\kappa_0u)+K_B\kappa_1(\kappa_1u).
\tag{12}
$$

The smooth outer caps preserve each fixed polynomially weighted Hilbert graph. Apply (9) to the two displayed terms. This proves

$$
\boxed{
K_B:\mathcal V_-^{\mathrm{mix},y}\longrightarrow\mathcal Y_t,
\qquad t>1,\qquad\text{compactly}.
}
\tag{13}
$$

No cap has been moved through \(\Pi_N\), \(E_B\), or \(K_B\). The output embeds into the exact positive hybrid dual: write \(f=\kappa_0(\kappa_0f)+\kappa_1(\kappa_1f)\) in its quotient norm, and use \(t>1\) to supply both required outer source weights. The overlapping frame metric remains intact. Reflection gives \(-K_B\), with every cap and physical lift in its reversed adjoint slot.

## Additional padding companion

The localizer in [global incidence residual](su4-global-incidence-residual.md), equation (14), is specified to equal one near the complete support of \(\tau\), with zero extension. That condition alone does not prove (4) for the whole localizer.

If its literal factorization includes a child-only padding, \(\pi_c=p(X_3)\Pi_N\), then

$$
\boxed{
[BB^*,\pi_c]=[BB^*,p]\Pi_N+pK_B.
}
\tag{14}
$$

The second term has (9)–(13), since \(p\) is an admitted bounded physical multiplier. If \(\Pi_N\) is a collar with zero deep value, the first term has the same gain: its input is on the actual neck and the moments of \(B,pB\) control both output columns. For a coarse cone with deep value one, a nonzero \([BB^*,p]\) is instead persistent in the spectator. The moments in (2) do not give it positive outer decay.

This limitation concerns the literal probe operator. If \([BB^*,p]v\ne0\) for a compact smooth physical child test \(v\), tensor \(v\) with a fixed localized smooth outer packet translated to \(Re_1\), and multiply by \(R^s\). Its negative graph norm of weight \(-s\) stays bounded. The coarse-cone factor tends to one on the translated packet and fixed child support. Testing the output against a compact child vector with nonzero commutator pairing and a similarly translated outer packet, normalized by \(R^t\), gives growth of order \(R^{s+t}\) in positive outer form-dual weight \(t\). One can choose the packet with Fourier support in a nonzero original cap sector; translation preserves that sector. Thus the nonzero persistent term has no map \(\mathcal D_{-s}^{(y)}\to\mathcal Y_t^{(y)}\) for \(s,t>0\). This is not a counterexample to a global selected kernel equation.

The finite-probe contribution is therefore proved for the original scalar neck in (4). An extra child-only companion remains exactly (14); it must be cancelled in the global residual, retained in the principal operator, or supplied with an actual outer neck. The scalar neck estimate does not perform any of those further operations.

## Residual scope

The literal physical penalty satisfies

$$
[C_3C_3^*,\pi_c]
=[C_{\mathrm p}C_{\mathrm p}^*,\pi_c]+[BB^*,\pi_c].
\tag{15}
$$

This direct-sum identity does not erase the proper–probe entries of \(C_3^*C_3\), \(M_d\), \(jM_d^{-1}\), or the global residual's \(\mathbf E\). All massive feedback and its cross entries remain in their original positions. The new estimate is (9)–(13), for both nonlocal finite-probe legs after the actual caps, with the additional padding companion (14) kept explicit.
