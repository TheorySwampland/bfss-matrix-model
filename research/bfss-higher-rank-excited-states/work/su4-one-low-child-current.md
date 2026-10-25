# SU(4) one low child current

Date: 2026-10-25. Batch: 105. Status: one sufficiently shrinking continuous child cap supplies a strong outer source weight for the complete two-child current even when the other child is unrestricted. This controls the actual \(QC\) and \(CQ\) source sectors through every remaining-child and outer threshold. The same width gain controls the exact cap-order difference across the physical interior cut, and places every term of the corresponding interior field-cap equation in its stated source space. The complementary reduced continuous currents and bounded-energy \(CC\) source remain. The unit [entry](../ENTRY.md), current status and next step 5 were read in full.

## Actual complete current

Keep the original physical field, source metrics and both residuals:

\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,
\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\tag{1}
\]

On the actual \(22\) row use

\[
\begin{gathered}
h_i=H_2^{(i)}=D_i^2,\qquad
K=h_1+h_2+T_Y,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^9,\\
m=\langle Y\rangle,\qquad a=J_{22}^*\zeta_{22}u,\\
(K-z)a=S
=J_{22}^*\zeta_{22}F-\Delta_{22}a-\mathcal M_{22}^*g_{22}
+J_{22}^*[H_4,\zeta_{22}]u,\\
\|a\|_{\mathcal V^{\rm out}_{-1}}
+\|S\|_{\mathcal Y_0}\le CN.
\end{gathered}
\tag{2}
\]

These are the unchanged complete product, same-field equation and norms used in [ground mixed current](su4-ground-mixed-current.md). The full physical graph is \((1,D_1,D_2,p_Y)\), with every gauge, graded Clifford and center multiplicity retained. Every original proper/probe column, physical cut, source coisometry, cut Gram and independent old residual remains in (1)–(2).

Let \(\theta_i\) be the actual auxiliary interior cuts at child radii \(r_i\asymp m^{\alpha_i}\), \(0<\alpha_i<1\), and put
\[
\Theta=\theta_1\theta_2,
\qquad \mathcal J=[K,\Theta],
\qquad \ell=1-\min\{\alpha_1,\alpha_2\}.
\]
The two complete sources are still \(\Theta S+\mathcal Ja\) and \((1-\Theta)S-\mathcal Ja\). The full current includes both child derivatives, both outer derivatives and the mixed zeroth-order derivative of the product cut.

For a bounded-overlap outer partition \(\sum_R\pi_R=1\), \(R=2^n\), its actual annular source has the supported representation

\[
\begin{gathered}
F_R=\pi_R\mathcal Ja
=f_{R,0}+D_1f_{R,1}+D_2f_{R,2}
+\sum_{j=1}^9p_{Y_j}f_{R,j+2},\\
\operatorname{supp}f_{R,j}
\subset\{m\asymp R,\ r_i\le CR^{\alpha_i}\},
\qquad
\sum_{R,j}R^{-2\ell}\|f_{R,j}\|^2\le CN^2.
\end{gathered}
\tag{3}
\]

This is the complete current representation already established in batch 103. The derivatives of the annular partition and all original ordered zeroth-order companions are in its coefficients. No nonlocal square root is used to assign them a child support.

## One width gain with an unrestricted other factor

For \(0<\delta_i<1/2\), set \(b_i=2-\delta_i\), and keep the accepted physical spectral-width estimate
\[
\|\chi_L f(h_i/\varepsilon)(1-G_i)\|
+\|f(h_i/\varepsilon)(1-G_i)\chi_L\|
\le C_f\min\{1,(L\sqrt\varepsilon)^{b_i}\},
\]
where \(G_i=\mathbf1_{\{0\}}(h_i)\). This is [shrinking child band gain](su4-shrinking-child-band-gain.md), equation (4), including its charge endpoints and finite family of differentiated rescaled profiles.

Choose one common auxiliary family of annular caps for the source assembly:

\[
\begin{gathered}
Q_{i,R}=\chi_i\!\left(h_i/(\varepsilon_{i,0}R^{-2\nu_i})\right)(1-G_i),
\qquad \nu_i>\alpha_i,\\
C_{i,R}=(1-G_i)
\left[1-\chi_i\!\left(h_i/(\varepsilon_{i,0}R^{-2\nu_i})\right)\right],\\
1=G_i+Q_{i,R}+C_{i,R},
\qquad g_i=b_i(\nu_i-\alpha_i).
\end{gathered}
\tag{4}
\]

Each \(\varepsilon_{i,0}\) and its fixed enlargements lie in the actual continuous threshold window and below the positive point gap. These are proof caps; the original spectral caps in (1)–(2) are unchanged. If stronger exponents \(\nu_i\) are chosen here, the same new auxiliary family is used consistently in every complementary source identity. No estimate for a previous wider band is inferred merely by renaming its cap.

For each coefficient in (3), insert a first-child ball equal to one on its support. Applying the reflected first-child width gain gives
\[
\|Q_{1,R}f_{R,j}\|\le C R^{-g_1}\|f_{R,j}\|.
\]
The other child factor is bounded and acts on a different tensor component. In particular
\[
\|Q_{1,R}C_{2,R}f_{R,j}\|
\le \|Q_{1,R}f_{R,j}\|
\le C R^{-g_1}\|f_{R,j}\|.
\]
The source need not be a tensor product. The order is exactly the displayed action after the current coefficient. The second-child spectral factor may destroy its second-child spatial support, but it neither destroys its first-child support before \(Q_{1,R}\) is applied nor changes its outer annulus.

Each constant annular factor commutes with \(D_1,D_2,p_Y\). Keeping the full graph-dual representation therefore proves the new source estimate

\[
\boxed{
\begin{aligned}
\left\|\sum_RQ_{1,R}C_{2,R}\pi_R\mathcal Ja\right\|
_{\mathcal Y^{\rm out}_{\sigma_1}}&\le CN,
&\sigma_1&\le g_1-\ell,\\
\left\|\sum_RC_{1,R}Q_{2,R}\pi_R\mathcal Ja\right\|
_{\mathcal Y^{\rm out}_{\sigma_2}}&\le CN,
&\sigma_2&\le g_2-\ell.
\end{aligned}
}
\tag{5}
\]

For example, the first square sum is bounded by
\[
\sum_{R,j}R^{2\sigma_1}
\|Q_{1,R}C_{2,R}f_{R,j}\|^2
\le C\sum_{R,j}R^{2(\sigma_1-g_1+\ell)}
R^{-2\ell}\|f_{R,j}\|^2.
\]
The weighted graph product rule includes the bounded logarithmic derivatives of the outer weight. A strict inequality \(\sigma_i<g_i-\ell\) also gives a vanishing source tail when large input annuli are removed.

The same estimate holds with the other factor replaced by the identity or any bounded reducing child spectral factor. Its purpose here is the full complementary sector, whose second-child energy has no low upper bound.

## Full selected complementary response

Regard \(A=h_1+h_2\ge0\) as the complete physical child on its tensor Hilbert space. Its form is exactly the sum of the two child forms. The [unrestricted child return](su4-ground-unrestricted-child-return.md), equation (4), gives
\[
(A+T_9-z)^{-1}_\pm:
\mathcal Y^{\rm out}_\sigma\to\mathcal V^{\rm out}_{-t},
\qquad \tfrac12<t<1,\quad \sigma>2-t,
\]
with operator-norm continuous selected limits. This theorem resolves the full spectral measure of \(A\); it does not need an SU(3) trace or a free-position identification of either child.

Consequently

\[
\boxed{
\begin{aligned}
g_1-\ell>2-t
&\Longrightarrow
(K-z)^{-1}_\pm\sum_RQ_{1,R}C_{2,R}\pi_R\mathcal J:
\mathcal V^{\rm out}_{-1}\to\mathcal V^{\rm out}_{-t},\\
g_2-\ell>2-t
&\Longrightarrow
(K-z)^{-1}_\pm\sum_RC_{1,R}Q_{2,R}\pi_R\mathcal J:
\mathcal V^{\rm out}_{-1}\to\mathcal V^{\rm out}_{-t},
\end{aligned}
}
\tag{6}
\]

boundedly and in operator norm continuously on each selected side. Choose the source exponent strictly between \(2-t\) and the corresponding upper bound in (5). Both physical child charges and all nine outer derivatives remain in the output. Every second-child point, continuum and high-energy component is retained, including fibers whose child energy equals the parent energy and therefore leave zero outer kinetic energy.

This is different from the two-low-child estimate. Only one child supplies decay in (5); the stronger outer source exponent pays the unrestricted product threshold. The precise sufficient cap choices are
\[
\nu_i>\alpha_i+\frac{\ell+2-t}{b_i}
\]
for each of the two sectors one wishes to control.

For a common concrete choice,
\[
\alpha_1=\alpha_2=\tfrac35,\qquad
b_1=b_2=\tfrac74,\qquad
\nu_1=\nu_2=\tfrac85,\qquad t=\tfrac45,
\]
one has \(\ell=2/5\), \(g_1=g_2=7/4\), and
\[
g_i-\ell=\tfrac{27}{20}>2-t=\tfrac65.
\]
Thus source weight \(5/4\) is admissible in both \(QC\) and \(CQ\) sectors. The already established four-sector bounds remain valid for this common narrower auxiliary cap family.

## Exact cap order across the interior

The same mechanism gives a physical field comparison without commuting a cap through a cutoff. Define smooth outer-dependent factors
\[
P_1(Y)=\chi_1(h_1/(\varepsilon_{1,0}m^{-2\nu_1}))(1-G_1),
\]
\[
C_2(Y)=(1-G_2)
\left[1-\chi_2(h_2/(\varepsilon_{2,0}m^{-2\nu_2}))\right],
\qquad M_{QC}(Y)=P_1(Y)C_2(Y).
\]
They are not identified with the dyadic source multiplier in (5). Each outer derivative of \(M_{QC}\), through order two, costs \(m^{-j}\) and still contains a low first-child spectral profile of the kind covered by the width estimate. Derivatives of \(C_2\) are included; the other factor is never treated as constant in \(Y\).

For the actual interior \(\Theta\), both orders obey

\[
\boxed{
M_{QC}\Theta,\quad \Theta M_{QC}:
\mathcal V^{\rm out}_{-1}\longrightarrow
\mathcal V^{\rm out}_{g_1-1}
\quad\text{bounded}.
}
\tag{7}
\]

For the first order use the reflected first-child bound on the input support of \(\Theta\). For the second use the local first-child bound on the output support. The bounded second-child cutoff and its derivatives retain the full remaining form. A child derivative through \(\Theta\) gives its actual bounded scalar charge commutator; an outer derivative through \(M_{QC}\) gives the low spectral profile just described. All such terms have the same gain or a stronger one. This proves (7) with both physical child endpoints and all outer derivatives.

In particular the literal order defect is controlled:

\[
\boxed{
g_1\ge1-t
\quad\Longrightarrow\quad
(M_{QC}\Theta-\Theta M_{QC})a
\in\mathcal V^{\rm out}_{-t},
\qquad \|\cdot\|\le CN.
}
\tag{8}
\]

This asserts a bounded difference, not equality of the two operators. It keeps both nonlocal child outputs. It does not move an original physical extraction, a different coarse Jacobi frame or a source Gram through the cap. The symmetric result holds for \(C_1P_2\) with gain \(g_2\).

## Complete smooth field-cap source

The full commutator of the smooth multiplier is

\[
\boxed{
[K,M_{QC}]
=[T_Y,M_{QC}]
=-\nabla_YM_{QC}\cdot\nabla_Y
-\tfrac12\Delta_YM_{QC}.
}
\tag{9}
\]

In particular
\[
\Delta_Y(P_1C_2)
=(\Delta_YP_1)C_2+P_1\Delta_YC_2
+2\nabla_YP_1\cdot\nabla_YC_2.
\]
All three terms stay in (9). The exact interior field equation is

\[
\boxed{
(K-z)M_{QC}\Theta a
=M_{QC}\Theta S+M_{QC}\mathcal Ja
+[T_Y,M_{QC}]\Theta a.
}
\tag{10}
\]

Each of its three sources now has a concrete placement:

\[
\boxed{
\begin{aligned}
M_{QC}\Theta S&\in\mathcal Y^{\rm out}_{g_1},\\
M_{QC}\mathcal Ja&\in\mathcal Y^{\rm out}_{g_1-\ell},\\
[T_Y,M_{QC}]\Theta a&\in L^2_{g_1}({\rm out}),
\end{aligned}
\qquad
\text{each norm is at most }CN.
}
\tag{11}
\]

For the first line localize a complete graph-dual representation of \(S\) by \(\Theta\). Its coefficients, including the derivatives of \(\Theta\), are supported in the first-child ball of radius \(Cm^{\alpha_1}\). Reflecting the low cap gives \(m^{-g_1}\). Moving an outer derivative into its displayed dual coefficient retains \(\partial_YM_{QC}\), which has the same width gain and one further outer power. The child charges commute with the spectral factors. This proves the first line without a Hilbert-source assumption on \(S\).

For the second line use the same supported current representation as in (3), at each outer annulus, with the actual smooth low profile and all its derivative companions. Its only loss is \(\ell\). A constant spectral envelope can be inserted as the identity on that annulus if desired; it does not replace the varying multiplier.

For the third line retain the complete first and second derivatives in (9). The first term contains \(m^{-1-g_1}\nabla_Y(\Theta a)\), measured through the reflected first-child width estimate. The critical input supplies \(m^{-1}\nabla_Ya\); the derivative of \(\Theta\) is also retained. The second term is one further outer power stronger. Thus this is a full Hilbert source with weight \(g_1\).

Under the stronger condition in (6), all three sources in (10) lie in a common space \(\mathcal Y^{\rm out}_\sigma\) with \(\sigma>2-t\). The unrestricted product theorem gives a selected regular response for each term separately. On the original nonreal form cores, uniqueness identifies their sum with \(M_{QC}\Theta a\). Its boundary interpretation therefore retains the entire equation, including both moving spectral derivatives and the original physical forcing.

The complementary field has the exact equation
\[
(K-z)M_{QC}(1-\Theta)a
=M_{QC}(1-\Theta)S-M_{QC}\mathcal Ja
+[T_Y,M_{QC}](1-\Theta)a.
\]
The current cancels on addition, before any estimate. The last complementary cap source lacks the interior first-child support used in (11); it is not assigned the same gain. The full field \(M_{QC}a\) is consequently not declared regular by this local passage.

## Full source assembly and remaining shell

For every outer annulus keep exactly

\[
\boxed{
1=(G_1+Q_{1,R}+C_{1,R})(G_2+Q_{2,R}+C_{2,R}).
}
\tag{12}
\]

The new selected estimates (5)–(6) control the \(Q_{1,R}C_{2,R}\) and \(C_{1,R}Q_{2,R}\) current entries for the stated common cap choice. They join the four completed \(GG,GQ,QG,QQ\) current slots without changing the source. The same partition and caps applied to the opposite current \(-\mathcal Ja\) give exact cancellation separately in all nine slots. The complete \(\Theta S\) and \((1-\Theta)S\), every original proper/probe column and all original source and cut metrics remain in the paired equations.

The companion [complementary high and point current](su4-complement-high-point-current.md) further isolates the genuinely fixed high-child part of \(QC,CQ,CC\) after the actual current. The already established weighted gapped inverse makes those pieces regular when \(\min_i\alpha_i+t>1\). For each actual reduced ground/complement current, its finite positive-point piece has arbitrary positive outer source weight by reflecting the proper cutoff source against the complete fixed Schwartz eigenspace. The exact remainder is its bounded-energy continuous moving shell. No threshold estimate is inferred merely from the lower moving cutoff.

Thus the still-uncontrolled sources include the bounded-energy \(CC\) current, with any remaining mixed positive-point entries, and the actual bounded continuous reduced currents on \(v_i=G_i a\), after their controlled ground transport, fixed high energy and positive-point pieces have been retained separately. The positive-point removal was proved for those reduced single-child currents; it is not an estimate of every point/continuous entry inside the full \(CC\) product. Neither cap narrowing nor (8) eliminates these source slots. The remaining \(31\) equation is still

\[
\begin{aligned}
K_{31}&=H_3+T_9,\qquad a_{31}=J_{31}^*\zeta_{31}u,\\
(K_{31}-z)a_{31}
&=J_{31}^*\zeta_{31}F-\Delta_{31}a_{31}
-\mathcal M_{31}^*g_{31}+J_{31}^*[H_4,\zeta_{31}]u.
\end{aligned}
\tag{13}
\]

The source in (13) is exactly (1). The arbitrary-child positive-source inverse is available if the necessary literal source exponent is proved; the present first-child width estimate was established only on the actual \(22\) tensor product and is not assigned to a physical \(H_3\) interior. No SU(3) threshold trace, full row identification or global inverse follows.

The source maps above are bounded on the supplied critical graph and, where (10) is used, the complete weight-zero source space. Strong input convergence gives strong positively weighted source and regular selected convergence. Weak input convergence gives weak selected convergence through the reflected bounds. The direct field comparison (7) needs only critical convergence. No compactness or weak-to-strong statement is inferred from the outer gain alone.
