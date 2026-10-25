# Binary moving response symbol

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) was reread fully, together with the current next step. The actual regularized response remains a controlled operator-valued symbol when its resolvent parameter, proper child cutoff and momentum cap vary with the center separation. Each center derivative gains one inverse separation in the vector, weighted derivative and multiplier estimates. The new scale currents are retained explicitly.

The inputs are the [threshold response](binary-ground-threshold-response.md), the [response force domain](binary-response-force-domain.md), the [response derivative envelope](binary-response-fast-graph-comparison.md), and the [proper ground cutoff](su2-ground-radial-cutoff.md). No physical coefficient or fixed-scale graph construction is repeated. A global physical graph, its exact normalization and the resulting parent intertwiner are separate.

## Parameter and statement

Use the fixed physical Cartesian child frame, in which

\[
H=H_2\ge0,\qquad G=\mathbf1_{\{0\}}(H),\quad P=1-G,
\qquad S=P\mathcal MG
\tag{MRS1}
\]

are independent of the center coordinate. Every norm below is from the full finite ground space to the complete physical child space, including its center Clifford spectator. On the exterior region \(m(C)=\sqrt{3/2}|C|\gg1\), fix

\[
0<\alpha<1,\qquad 2\alpha<\beta<1+\alpha,
\qquad \kappa=m^{-1},\quad K=m^\alpha,
\quad\Lambda=m^\beta.
\tag{MRS2}
\]

Let \(\rho=\langle B\rangle\), choose a fixed smooth radial cutoff \(\chi\) equal to one below one and zero above two, and put

\[
X_\kappa=(H+\kappa)^{-1}S,\qquad
\chi_* =\chi(4\rho/K),\qquad
Y(C)=P\chi_*X_\kappa.
\tag{MRS3}
\]

For \(0<\nu<1/2\), write \(r=(1-\nu)/2\), so \(1/4<r<1/2\). For every fixed center multi-index \(\eta\),

\[
\boxed{
\|\partial_C^\eta Y(C)\|
\le C_{\eta,\nu}m^{-|\eta|}\kappa^{-r}.
}
\tag{MRS4}
\]

Define the child derivative thresholds

\[
\sigma_0=\tfrac32,\qquad \sigma_1=1,
\qquad \sigma_j=\tfrac92-2j\quad(j\ge2).
\tag{MRS5}
\]

The simultaneous center/child estimate is

\[
\boxed{
\|\rho^{\sigma_j-\epsilon}
\partial_B^\gamma\partial_C^\eta Y(C)\|
\le C_{j,\eta,\epsilon}m^{-|\eta|}\kappa^{-1},
\qquad |\gamma|=j,\quad\epsilon>0.
}
\tag{MRS6}
\]

At child derivative order zero, the stronger actual multiplier bounds are

\[
\begin{split}
&\|\rho^{1/2-\epsilon}U\partial_C^\eta Y\|
+\|\rho^{-3/2-\epsilon}|F|^2\partial_C^\eta Y\|\\
&\qquad
+\|\rho^{-\epsilon}|F|\partial_C^\eta Y\|
\le C_{\eta,\epsilon}m^{-|\eta|}\kappa^{-1},
\qquad F=\nabla U.
\end{split}
\tag{MRS7}
\]

All derivative orders are fixed before taking the exterior limit. The strict weight and threshold endpoints are not included.

## Complex resolvent estimate

The weighted parameter derivatives are not assumed. For a real \(\kappa>0\), first take

\[
|z-\kappa|\le\kappa/2,\qquad
X(z)=(H+z)^{-1}S.
\tag{MRS8}
\]

On this disk \(\operatorname{Re}z\ge\kappa/2\), \(|z|\asymp\kappa\), and \(|E+z|\ge c(E+\kappa)\) for \(E\ge0\). The actual source spectral density near zero and its finite measure above a fixed positive energy therefore give

\[
\|X(z)\|\le C_\nu\kappa^{-r}
\tag{MRS9}
\]

uniformly on the disk. This retains all positive point and continuous source components.

The exterior-weight IMS proof for the real response extends to this disk by taking real parts of \((H+z)X(z)=S\). Its mass term is \(\operatorname{Re}z\), and its bounded exterior weights may be chosen at radius \(c_s\kappa^{-1/2}\). It gives the same two-term estimate

\[
\|\rho^sX(z)\|
\le C_s\left(\kappa^{-1}\|\rho^sS\|
+\kappa^{-s/2}\|X(z)\|\right).
\tag{MRS10}
\]

For each \(s<3/2\), choose an available threshold exponent \(\nu>s-1\). The right side is then \(O(\kappa^{-1})\). Ordinary weighted IMS also uses only the real part of the equation. The polynomial graph estimate and differentiated elliptic equations use \(|z|\le3\kappa/2\), so their constants are uniform on the disk. Thus every fixed weighted derivative and multiplier norm in (MRS6)--(MRS7), with \(Y\) replaced by \(X(z)\) and no center derivative, is \(O(\kappa^{-1})\).

To apply Cauchy's formula in these norms, let \(D\) be any one of the weighted differential or multiplication expressions just controlled. For every compact smooth test field \(\phi\), \(\langle DX(z),\phi\rangle=\langle X(z),D^*\phi\rangle\) is holomorphic. The uniform \(L^2\) bound extends weak holomorphy to every test vector and hence gives Hilbert-space holomorphy. The differential expression has its closed distributional graph, so its derivative is \(D\partial_zX(z)\). Cauchy's estimate therefore proves

\[
\boxed{
\begin{aligned}
\|\partial_\kappa^\ell X_\kappa\|
&\le C_{\ell,\nu}\kappa^{-\ell-r},\\
\|D\partial_\kappa^\ell X_\kappa\|
&\le C_{D,\ell}\kappa^{-\ell-1}
\end{aligned}
\qquad(\ell\ge0).
}
\tag{MRS11}
\]

Equivalently, \(\partial_\kappa^\ell X_\kappa=(-1)^\ell\ell!(H+\kappa)^{-\ell-1}S\), now with the justified weighted graph bounds. No weighted resolvent estimate on arbitrary right-hand sides is used.

## Moving proper cutoff

The radial functions obey

\[
|\partial_C^\eta\kappa|\le C_\eta m^{-|\eta|}\kappa,
\qquad
|\partial_C^\eta K|\le C_\eta m^{-|\eta|}K,
\qquad
|\partial_C^\eta\Lambda|\le C_\eta m^{-|\eta|}\Lambda.
\tag{MRS12}
\]

For \(|\eta|\ge1\), \(\partial_C^\eta\chi_*\) is supported where \(K/4\le\rho\le K/2\). Its further child derivatives satisfy

\[
|\partial_B^\gamma\partial_C^\eta\chi_*|
\le C_{\gamma,\eta}K^{-|\gamma|}m^{-|\eta|}.
\tag{MRS13}
\]

The Euler derivative \(m\partial_m\) acts as \(-\kappa\partial_\kappa\) on the resolvent and as \(-\alpha s\partial_s\) on \(\chi(s)\), \(s=4\rho/K\). Each ordinary center derivative is an inverse power of \(m\) times a finite combination of such Euler derivatives with bounded angular coefficients. Every \(\kappa\)-derivative loss in (MRS11) is therefore canceled by its accompanying power of \(\kappa\). The cutoff Leibniz terms use (MRS13) and the lower child derivative columns, which have stronger weights. This proves (MRS4)--(MRS7), including the projection discussed next.

For example the first derivative is the literal sum

\[
\partial_{C_i}Y
=(\partial_{C_i}\log m)P
\left[\kappa\chi_*(H+\kappa)^{-2}S
-\alpha s\chi'(s)X_\kappa\right].
\tag{MRS14}
\]

The second term has the sharper annular bound \(C m^{-1}\kappa^{-1}K^{-3/2+\delta}\), for every \(\delta>0\). Higher terms containing a differentiated cutoff have the analogous extra tail factor. The first term in (MRS14) has the general threshold bound \(C m^{-1}\kappa^{-r}\).

Write the ground subtraction as

\[
Y=\chi_*X_\kappa-Gc(C),\qquad c(C)=G\chi_*X_\kappa.
\tag{MRS15}
\]

Since \(GX_\kappa=0\) for every \(\kappa\), weighted pairing of the ground and response tails gives

\[
\boxed{
\|\partial_C^\eta c(C)\|
\le C_{\eta,\epsilon}m^{-|\eta|}\kappa^{-1}K^{-6+\epsilon}.
}
\tag{MRS16}
\]

The ground weight can approach \(9/2\) and the response weight \(3/2\). Cutoff derivatives remain on the same annulus, so differentiating this pairing keeps the sum of weights. The subtracted ground term consequently satisfies all the weaker envelopes asserted above.

For every fixed \(d\ge0\), with any fixed larger proper outer cutoff, (MRS6) also yields the finite-source version

\[
\|\rho^d\partial_B^\gamma\partial_C^\eta
(\chi_{cK}Y)\|
\le C_{d,j,\eta,\epsilon}m^{-|\eta|}\kappa^{-1}
\left(1+K^{(d-\sigma_j+\epsilon)_+}\right),
\qquad |\gamma|=j.
\tag{MRS17}
\]

This is the response estimate for each prescribed polynomial child word in a finite source family. The derivative of the moving outer cutoff is included.

## Hamiltonian and multiplier domain

The map \(C\mapsto Y(C)\) is smooth into both \(D(H)\) and \(D(\mathcal M)\), with their graph norms, locally on the exterior. The cut response is locally in the second Sobolev space with compact child support; the subtracted ground term belongs to both domains. The differentiated estimates below give the stated graph continuity. They do not place the uncut \(X_\kappa\) in \(D(\mathcal M)\).

The full multiplier estimate is

\[
\boxed{
\|\mathcal M\partial_C^\eta Y\|
\le C_{\eta,\delta}m^{-|\eta|}\kappa^{-1}K^{3/2+\delta},
\qquad
\|\mathcal M_+^{1/2}\partial_C^\eta Y\|
\le C_{\eta,\delta}m^{-|\eta|}\kappa^{-1}K^\delta.
}
\tag{MRS18}
\]

Indeed multiplication by \(\mathcal M\) commutes with the center derivatives and the scalar child cutoff; its weighted response norm has weight \(-3/2-\delta\). The positive-square-root estimate uses weight \(-\delta\). The finite ground subtraction is controlled separately by \(\mathcal MG\).

The exact Hamiltonian residual, retaining the inner cutoff commutator, is

\[
\mathcal R(C):=S-HY
=(1-\chi_*)S+\kappa\chi_*X_\kappa-[H,\chi_*]X_\kappa,
\]

\[
[H,\chi_*]=-(\nabla_B\chi_*)\cdot\nabla_B
-\tfrac12\Delta_B\chi_*.
\tag{MRS19}
\]

The source weights, (MRS11), and the weighted first child derivative prove

\[
\boxed{
\|\partial_C^\eta\mathcal R(C)\|
\le C_{\eta,\delta,\nu}m^{-|\eta|}
\left[
\kappa^{1-r}+K^{-3/2+\delta}
+\kappa^{-1}K^{-2+\delta}
\right].
}
\tag{MRS20}
\]

For \(|\eta|\ge1\), the constant source has zero derivative, so

\[
H\partial_C^\eta Y=-\partial_C^\eta\mathcal R.
\tag{MRS21}
\]

This is stronger than a generic graph-norm bound by \(m^{-|\eta|}\): the Hamiltonian action of a parameter derivative has the extra residual factor in (MRS20). At derivative order zero, \(HY=S-\mathcal R\).

## New center current

Let \(T_C=-\Delta_C/2\) and \(a=m^{-5}\). For a smooth center coefficient \(u(C)\), the scale dependence produces the literal current

\[
[T_C,Y]u
=-\sum_i(\partial_{C_i}Y)\partial_{C_i}u
-\tfrac12(\Delta_CY)u.
\tag{MRS22}
\]

Thus its order-five-weighted part is bounded fiberwise by

\[
\|a[T_C,Y]u\|
\le C_\nu\left(
m^{-6}\kappa^{-r}|\nabla_Cu|
+m^{-7}\kappa^{-r}|u|\right).
\tag{MRS23}
\]

Here and below the pointwise coefficient bounds can be squared and integrated in \(C\). The first coefficient is \(m^{-6+r}\), approaching but not including \(m^{-23/4}\). Terms involving a derivative of \(a\) have the same or stronger bound. The cutoff-derivative contribution in (MRS14) is smaller, with first-order coefficient \(m^{-6}\kappa^{-1}K^{-3/2+\delta}\). The ordered combined column and its normalization are not computed here.

## Moving cap and reconstruction cutoff

Define the moving child reconstruction cutoff

\[
T_m=\chi_{2K}\vartheta(p_B/\Lambda)\chi_K.
\tag{MRS24}
\]

Every positive-order center derivative of its momentum symbol has size \(O(m^{-j})\) and is supported in the high-frequency transition: the Euler derivative is \(-\beta\xi\cdot\partial_\xi\vartheta(\xi)\), \(\xi=p_B/\Lambda\). The fixed-source momentum tail still has the gain

\[
\frac{K^2}{\Lambda}=m^{2\alpha-\beta}\longrightarrow0.
\tag{MRS25}
\]

Equations (MRS11)--(MRS17) therefore bound every fixed number of center derivatives of every previously specified child cap source by an arbitrarily prescribed inverse power of \(m\), after choosing a sufficiently large but finite child derivative order. This includes the polynomial commutators with \(H\) and \(\mathcal M\), the differentiated momentum symbols in \([T_C,T_m]\), and separated proper-kernel tails. The constants depend on \(\alpha,\beta\), the requested finite source family and the strict exponents. They are not uniform as \(\beta\downarrow2\alpha\).

The remaining center derivatives of the proper reconstruction cutoff cannot be absorbed into those high-frequency tails. On a leading ground vector, for \(j\ge1\) and every \(s<9/2\),

\[
\|\partial_C^\eta T_mG\|
\le C_{\eta,s}m^{-j}K^{-s}+O(m^{-L}),
\qquad |\eta|=j.
\tag{MRS26}
\]

Consequently the leading-ground current has the explicit bound

\[
\|[T_C,T_m](Gu)\|
\le C_s\left(
m^{-1}K^{-s}|\nabla_Cu|
+m^{-2}K^{-s}|u|\right)
+O(m^{-L})(|u|+|\nabla_Cu|).
\tag{MRS27}
\]

Its first coefficient is better than \(m^{-5}\) by this available estimate precisely when one can choose \(s<9/2\) with \(1+\alpha s>5\), which requires \(\alpha>8/9\). For \(\alpha=17/18\), it admits every strict decay exponent below \(21/4\). This is a limitation of the proved ground-tail bound, not a lower bound on the actual current.

On the response, the same unsuppressed term is absent. Every derivative of \(\chi_*X_\kappa\) is supported inside the reconstruction plateau. Therefore a positive-order center derivative of \(T_m\) acting on that term has only the cap tails already estimated. The remaining term is the ground subtraction (MRS15). For \(|\eta|\ge1\), fixed \(\zeta\), and \(s<9/2\),

\[
\| (\partial_C^\eta T_m)(\partial_C^\zeta Y)\|
\le C_{\eta,\zeta,s,\epsilon}
m^{-|\eta|-|\zeta|}\kappa^{-1}K^{-6-s+\epsilon}
+O(m^{-L}).
\tag{MRS28}
\]

This controls all product-rule terms of \([T_C,T_m](aYu)\). Similarly, the child reconstruction commutator retains the fixed-scale estimate and its derivative factors:

\[
\|\partial_C^\eta([H,T_m]Y)\|
\le C_{\eta,\epsilon}m^{-|\eta|}\kappa^{-1}K^{-13/2+\epsilon}
+O(m^{-L}),
\tag{MRS29}
\]

while \(\partial_C^\eta([\mathcal M,T_m]Y)\) consists entirely of controlled cap sources. The inner child commutator in (MRS19) is already part of \(HY\) and is not counted again in (MRS29).

## Scope

The estimates justify all fixed parameter derivatives of the actual moving response, including its weighted child graph, force graph and literal new scale currents. For \(\alpha>8/9\), the inner response residual multiplied by \(a\), the response center current and the leading-ground moving-cutoff current all have an available decay exponent strictly beyond five. A global physical construction still has to retain the latter current, choose a sufficient fixed graph depth for the new cap ratios, and perform its coherent normalization and joining.

No weighted resolvent bound on arbitrary sources, strict-weight endpoint, uncut multiplier domain, propagated high graph or global parent intertwiner is inferred. These new moving-symbol bounds await independent review.
