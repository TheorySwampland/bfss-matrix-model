# Weighted charge control on the actual point packet

## Result and scope

The weighted upper bound left open in the preceding batch has an exact energy–mass form on the actual physical point multiplet. For every power $0\le\beta\le1$, uniformly in bounded radial truncations, the positive range energy equals $q^2$ times the actual weighted output mass, up to a controlled weighted inverse-square error. The full canonical stopped plus free energy has the same estimate with coefficient one. No arbitrary multiplicative loss is necessary.

There is also a comparison of physical and output weighted mass which does not assume that either limiting moment exists. It uses the positive actual Gram defect, the smooth physical filter, and the original radial covariance of the kernels. Consequently, at positive mass, a uniform bound on the weighted range energy is equivalent to the desired weighted position norm. The new upper bound does not manufacture that bound: its leading mass term is precisely the still unknown quantity.

If such a moment diverges, the same estimates produce normalized escaping packets from the actual physical eigenvector. They satisfy every canonical charge equation asymptotically, remain asymptotically in the physical compatible range, and return through the actual synthesis with asymptotically unit norm. This is a concrete alternative to the moment conclusion, not a new independently chosen channel packet.

The original sharp stopped projection, angular neck order and full inherited source remain. The old polar return Gram is retained below; high physical return of a complete packet does not imply high return of an individual old-band component without controlling its complementary component.

This is a sixtieth-batch forward derivation. The exact entry was reread in full. The accepted [physical range coercivity](stopped-physical-range-coercivity.md), [physical range identity](stopped-physical-range-current.md), and [actual polar transport](stopped-canonical-range-variation.md) are used as interfaces without a new review.

## Actual point equation and radial weight

Use the complete actual physical analysis and the same smooth energy filters as in the preceding two batches:

$$
\begin{aligned}
F&=HA,\qquad M=F^*F,\qquad D=I-M,\qquad Z=Fb,\\
\Pi&=Fa^2F^*,\qquad K=I-\Pi,\qquad
W=2\Pi-\Pi^2=I-K^2,\qquad 0\le W\le I.
\end{aligned}
\tag{1}
$$

The full correction is $B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$. Neither its mixed inherited entries nor the relative integrations and phases inside $F$ are changed.

Let $\Psi$ be the actual positive point multiplet, with $q>0$, and choose the filters to equal one near its energy. Hilbert norms and pairings below include the Hilbert–Schmidt norm in its finite right multiplet factor:

$$
\begin{aligned}
Q_\alpha\Psi&=q\Psi\Gamma_\alpha,\qquad
\Gamma_\alpha^*=\Gamma_\alpha,\qquad \Gamma_\alpha^2=I,\qquad b\Psi=\Psi,\\
\eta&=F\Psi,\qquad
C_\alpha=B_\alpha Z,\qquad \varepsilon_\alpha=E_\alpha b,\\
T_\alpha\eta&=q\eta\Gamma_\alpha-C_\alpha\Psi+\varepsilon_\alpha\Psi .
\end{aligned}
\tag{2}
$$

All left analysis operators commute with the right matrices. Equation (2) is the complete intertwining identity on the actual input, not an equation obtained after substituting a canonical band projection.

Choose smooth bounded radial truncations with

$$
\begin{aligned}
0\le w_\Lambda(r)&\le r^\beta,\qquad
|w_\Lambda'(r)|\le C_\beta r^{\beta-1},\qquad
w_\Lambda(r)\longrightarrow r^\beta,\\
w&=w_\Lambda(\Omega_{\rm out}),\qquad
w_0=w_\Lambda(\Omega_{\rm phys}),\qquad 0\le\beta\le1 .
\end{aligned}
\tag{3}
$$

The constants in the proof are independent of $\Lambda$. For fixed $\Lambda$, every vector used below is in the relevant charge form domain by the bounded multiplier product rule.

Use the preceding batch's two-sided weighted operator notation
$\mathcal R_s$: a map has order $s$ when the finitely many needed variants
$\Omega_{\rm out}^{p+s}L\Omega_{\rm in}^{-p}$ are bounded. Adjoint and composition retain this accounting. The accepted inputs are

$$
\begin{gathered}
Z,\Pi,W,T_\alpha Z\in\mathcal R_0,\qquad
C_\alpha\in\mathcal R_1,\qquad
\varepsilon_\alpha\in\mathcal R_{5/2},\\
KZ=Fa^2Db\in\mathcal R_{3/2},\qquad
KT_\alpha Z\in\mathcal R_1,\qquad
\Pi C_\alpha\in\mathcal R_{5/2},\\
wF-Fw_0\in\mathcal R_{2-\beta},\qquad
[w,\Pi]\in\mathcal R_{1-\beta}.
\end{gathered}
\tag{4}
$$

The last line concerns the actual total radii. It does not assert covariance of an arbitrarily selected old center through the original physical return.

## Weighted tangential connection

The positive modification of the range cutoff preserves its strong connection row:

$$
WC_\alpha=(2I-\Pi)\Pi C_\alpha\in\mathcal R_{5/2},
\qquad
[W,w]=2[\Pi,w]-\Pi[\Pi,w]-[\Pi,w]\Pi
\in\mathcal R_{1-\beta}.
\tag{5}
$$

It is important to commute the weight in the displayed order. Equations (4)–(5) give

$$
\boxed{
\begin{aligned}
WwC_\alpha
&=wWC_\alpha+[W,w]C_\alpha
\in\mathcal R_{2-\beta},\\
KwZ
&=wKZ+[w,\Pi]Z
\in\mathcal R_{1-\beta}.
\end{aligned}}
\tag{6}
$$

The first line loses half a power relative to $wWC_\alpha$, because the smooth physical filter commutator is retained. The second line likewise retains that commutator rather than treating $\Pi$ as a scalar multiplier.

For example, $(wZ)^*WwC_\alpha$ has order $2-2\beta$. The square $(KwZ)^*(KwZ)$ has the same order. A self-adjoint operator of this order has the form bound

$$
|\langle u,L_\Lambda u\rangle|
\le C_\beta\|\Omega_{\rm phys}^{\beta-1}u\|^2,
\qquad L_\Lambda=L_\Lambda^*\in\mathcal R_{2-2\beta}.
\tag{7}
$$

This follows by taking the two-sided variant with exponent $p=-(1-\beta)$. Thus the inverse-square order before weighting remains explicit.

## Uniform range energy–mass balance

Define the same weighted range energy as in the preceding batch:

$$
\mathfrak h_{W,w}[\Psi]
=\frac1{16}\sum_\alpha
\|W^{1/2}wT_\alpha\eta\|^2 .
\tag{8}
$$

Expanding (2), using right Clifford unitarity, gives the exact identity

$$
\begin{aligned}
\mathfrak h_{W,w}[\Psi]-q^2\|w\eta\|^2
={}&-q^2\|Kw\eta\|^2\\
&-\frac{2q}{16}\sum_\alpha
\operatorname{Re}\langle w\eta\Gamma_\alpha,WwC_\alpha\Psi\rangle\\
&+\frac1{16}\sum_\alpha\|W^{1/2}wC_\alpha\Psi\|^2\\
&+\frac{2q}{16}\sum_\alpha
\operatorname{Re}\langle w\eta\Gamma_\alpha,Ww\varepsilon_\alpha\Psi\rangle\\
&-\frac2{16}\sum_\alpha
\operatorname{Re}\langle wC_\alpha\Psi,Ww\varepsilon_\alpha\Psi\rangle\\
&+\frac1{16}\sum_\alpha\|W^{1/2}w\varepsilon_\alpha\Psi\|^2 .
\end{aligned}
\tag{9}
$$

The first two lines are controlled by (6)–(7). For the connection square it is already enough to use $0\le W\le I$ and $wC_\alpha\in\mathcal R_{1-\beta}$. The cross term with the mass and $\varepsilon_\alpha$ has order $5/2-2\beta$, and the other error terms are stronger. The fixed positive radius floor therefore permits the common bound

$$
\boxed{
\left|\mathfrak h_{W,w_\Lambda}[\Psi]
-q^2\|w_\Lambda F\Psi\|^2\right|
\le C_{\beta,q}\|\Omega_{\rm phys}^{\beta-1}\Psi\|^2,
\qquad 0\le\beta\le1 .
}
\tag{10}
$$

This is a two-sided estimate on the actual point packet. It is not an operator replacement of $Q_\alpha M Q_\alpha$ by $q^2M$ on an arbitrary input space. The finite right multiplet action in (2) is used before taking the norm.

## Canonical energy with coefficient one

Write $T_\alpha=S_\alpha+D_{{\rm free},\alpha}$ in the fine canonical product convention. Every newly released free center is included in $D_{\rm free}$. The exact product form identity gives
$\mathfrak q_T=\mathfrak q_{\rm leaf}+\mathfrak q_{\rm free}$.

Let $G_{\alpha,w}=[T_\alpha,w]$. This is a skew-adjoint Clifford multiplier and
$G_{\alpha,w}Z\in\mathcal R_{1-\beta}$. Since it commutes with the scalar $w$ and the right matrix,

$$
\operatorname{Re}
\langle w\eta\Gamma_\alpha,G_{\alpha,w}\eta\rangle=0 .
\tag{11}
$$

Indeed $wG_{\alpha,w}\Gamma_\alpha^R$ is skew-adjoint. This exact cancellation is what avoids a $1+\epsilon$ loss in the leading mass.

The accepted normal estimate and weight commutator give
$KwT_\alpha Z\in\mathcal R_{1-\beta}$.
Use $T_\alpha(w\eta)=wT_\alpha\eta+G_{\alpha,w}\eta$, the exact identity $W+K^2=I$, and (2). Then

$$
\begin{aligned}
\mathfrak q_T[w\eta]-\mathfrak h_{W,w}[\Psi]
={}&\frac1{16}\sum_\alpha\|KwT_\alpha\eta\|^2
+\frac1{16}\sum_\alpha\|G_{\alpha,w}\eta\|^2\\
&+\frac2{16}\sum_\alpha
\operatorname{Re}\langle
-wC_\alpha\Psi+w\varepsilon_\alpha\Psi,
G_{\alpha,w}\eta\rangle .
\end{aligned}
\tag{12}
$$

Every term on the right has the form bound (7). Combining (10)–(12) proves

$$
\boxed{
\left|
\mathfrak q_{\rm leaf}[w_\Lambda\eta]
+\mathfrak q_{\rm free}[w_\Lambda\eta]
-q^2\|w_\Lambda\eta\|^2
\right|
\le C_{\beta,q}\|\Omega_{\rm phys}^{\beta-1}\Psi\|^2 .
}
\tag{13}
$$

In particular the actual weighted free kinetic energy is bounded above by $q^2\|w_\Lambda\eta\|^2$ plus the displayed controlled error. The stopped energy remains nonnegative; it is not silently bounded strictly below or above $q^2$ times the mass.

There is also a useful norm estimate directly from the product rule:

$$
\boxed{
\left(\frac1{16}\sum_\alpha
\|(T_\alpha-q\Gamma_\alpha^R)w_\Lambda\eta\|^2\right)^{1/2}
+\|Kw_\Lambda\eta\|
\le C_{\beta,q}\|\Omega_{\rm phys}^{\beta-1}\Psi\| .
}
\tag{14}
$$

For the charge part use
$-wC_\alpha\Psi+w\varepsilon_\alpha\Psi+G_{\alpha,w}\eta$.
For the compatible-range part use (6). This is an unconditional weighted source estimate through $\beta=1$; it is not the stronger stopped-band numerator estimate needed for threshold-uniform division.

## Physical and output weighted mass

The actual metric cannot be removed from the preceding energy identities by assertion. Nevertheless it gives a noncircular comparison of the two truncated mass norms.

Put $v_\Lambda=w_0\Psi$. Take a real smooth compact physical filter $c$ equal to one near $q^2$. Then

$$
v_\Lambda=cv_\Lambda+r_\Lambda,\qquad
r_\Lambda=[w_0,c]\Psi,\qquad
\|r_\Lambda\|\le C_\beta
\|\Omega_{\rm phys}^{\beta-1}\Psi\| .
\tag{15}
$$

The identity uses $c\Psi=\Psi$; it does not use $c^2=c$. The last estimate is the same smooth-filter commutator as before.

Because $0\le D\le I$ and $cDc\in\mathcal R_{3/2}$,

$$
0\le\langle v_\Lambda,cDc\,v_\Lambda\rangle
\le C\|\Omega_{\rm phys}^{-3/4}v_\Lambda\|^2 .
\tag{16}
$$

For any fixed $\epsilon>0$, split the last scalar norm into bounded and large total radius. Since $w_\Lambda(r)\le r^\beta$, uniformly in $\Lambda$ it is at most
$\epsilon\|v_\Lambda\|^2+C_{\epsilon,\beta}\|\Psi\|^2$, after choosing the radius for this Gram estimate. Expanding (15) inside the positive form of $D$, and using Young's inequality for $r_\Lambda$, proves

$$
\langle v_\Lambda,Dv_\Lambda\rangle
\le\epsilon\|v_\Lambda\|^2
+C_{\epsilon,\beta}\|\Psi\|^2 .
\tag{17}
$$

Here the radius split makes a decaying Gram error relatively small with respect to mass. It is not an absorption of the scale-critical inverse-square error in (10) or (13).

Finally $wF\Psi=Fv_\Lambda+(wF-Fw_0)\Psi$. The radial covariance error has order $2-\beta$. Its cross term with $Fv_\Lambda$ has the form bound of order $2-2\beta$, by the two-sided weighted estimate; it need not be bounded using an unknown positive moment. Contraction of $F$, (17), and this covariance estimate give

$$
\boxed{
\begin{aligned}
(1-\epsilon)\|w_{0,\Lambda}\Psi\|^2
-C_{\epsilon,\beta}\|\Psi\|^2
&\le \|w_\Lambda F\Psi\|^2,\\
\|w_\Lambda F\Psi\|^2
&\le\|w_{0,\Lambda}\Psi\|^2
+C_\beta\|\Omega_{\rm phys}^{\beta-1}\Psi\|^2 .
\end{aligned}}
\tag{18}
$$

Every norm in this argument is finite at each truncation. No limiting position norm was assumed.

## Exact scope of the resulting moment criterion

Since $q>0$, equations (10), (18) and Fatou's lemma show, for $0\le\beta\le1$,

$$
\boxed{
\begin{aligned}
\sup_\Lambda\mathfrak h_{W,w_\Lambda}[\Psi]<\infty
&\ \Longleftrightarrow\
\Omega_{\rm out}^{\beta}F\Psi\in L^2\\
&\ \Longleftrightarrow\
\Omega_{\rm phys}^{\beta}\Psi\in L^2 .
\end{aligned}}
\tag{19}
$$

The same equivalence holds with the full weighted canonical energy from (13) in place of $\mathfrak h_{W,w_\Lambda}$. For the forward implication, (10) bounds $q^2\|w_\Lambda\eta\|^2$; for the reverse implication, $w_\Lambda\le\Omega^\beta$ and the uniformly bounded error suffice.

At $\beta=1/2$, (10) and (13) have the known error
$C\|\Omega_{\rm phys}^{-1/2}\Psi\|^2$.
Their leading term is still $q^2\|w_\Lambda\eta\|^2$. Thus they identify exactly the missing uniform upper bound; they do not prove $\|\Omega^{1/2}\Psi\|<\infty$. At $\beta=1$ the error is controlled by the original $L^2$ norm, but the leading weighted mass is again unknown.

For clarity, a strict independent margin would close the argument. If one proved on these same actual truncated columns, with some fixed $\mu>0$,

$$
\mathfrak q_{\rm leaf}[w_\Lambda\eta]
+\mathfrak q_{\rm free}[w_\Lambda\eta]
-q^2\|w_\Lambda\eta\|^2
\ge\mu\|w_\Lambda\eta\|^2-C_0\|\Psi\|^2,
\tag{20}
$$

then (13) would bound the mass uniformly and (19) would yield the corresponding position norm. An actual stopped spectral lower gap above $q^2$, valid on the weighted column, is one sufficient condition for (20). Neither the common upper leaf window nor the original band containing open channels and thresholds supplies that condition. No sharp band is moved through a weight or an analysis map to create it.

## The alternative when the moment diverges

There is a precise unconditional alternative to (19). Suppose, for some $0<\beta\le1$, that the output moment is infinite. Choose truncations along which
$L_\Lambda=\|w_\Lambda\eta\|\longrightarrow\infty$, and define

$$
\xi_\Lambda=\frac{w_\Lambda\eta}{L_\Lambda},
\qquad
\ell_\Lambda=\|w_{0,\Lambda}\Psi\|,
\qquad
u_\Lambda=\frac{w_{0,\Lambda}\Psi}{\ell_\Lambda}.
\tag{21}
$$

The bounds (18), with arbitrarily small fixed $\epsilon$, imply $L_\Lambda/\ell_\Lambda\to1$. Radial covariance, (14), and the physical product rule give

$$
\boxed{
\begin{gathered}
\|\xi_\Lambda-Fu_\Lambda\|\longrightarrow0,\qquad
\|(T_\alpha-q\Gamma_\alpha^R)\xi_\Lambda\|\longrightarrow0
\quad\text{for all }\alpha,\\
\|(Q_\alpha-q\Gamma_\alpha^R)u_\Lambda\|\longrightarrow0
\quad\text{for all }\alpha,\qquad
\|K\xi_\Lambda\|\longrightarrow0 .
\end{gathered}}
\tag{22}
$$

For the physical charge, its unnormalized numerator is precisely
$[Q_\alpha,w_0]\Psi$, bounded by
$C\|\Omega_{\rm phys}^{\beta-1}\Psi\|$.
Both normalized families converge weakly to zero: on each bounded total-radius region their unnormalized numerator is bounded, while the denominator diverges; bounded-radius cutoffs approximate any fixed $L^2$ test vector.

Contraction of $F$ and the first line of (22) imply $\|Fu_\Lambda\|\to1$. Positivity of the actual Gram defect then yields

$$
\boxed{
\|D^{1/2}u_\Lambda\|\longrightarrow0,\qquad
\|F^*\xi_\Lambda-u_\Lambda\|\longrightarrow0,\qquad
\langle\xi_\Lambda,W\xi_\Lambda\rangle\longrightarrow1 .
}
\tag{23}
$$

The synthesis estimate follows from
$F^*\xi_\Lambda-u_\Lambda
=F^*(\xi_\Lambda-Fu_\Lambda)-Du_\Lambda$
and $D^2\le D$.
Equations (10), (13) additionally give

$$
\frac{\mathfrak h_{W,w_\Lambda}[\Psi]}{L_\Lambda^2}\longrightarrow q^2,
\qquad
\mathfrak q_{\rm leaf}[\xi_\Lambda]
+\mathfrak q_{\rm free}[\xi_\Lambda]\longrightarrow q^2 .
\tag{24}
$$

These are escaping common-charge packets obtained from the original eigenvector. They retain the actual physical return and are asymptotically compatible in the strong norm stated in (22). No norm estimate for a squared Hamiltonian residual is inferred by differentiating the small charge residual.

Existence of such charge packets is not a contradiction at an energy contained in canonical open channels or at a stopped threshold. To rule them out one still needs an actual propagation, spectral or current margin. The alternative supplies a specified family on which such a margin can be tested.

## What the old polar Gram does and does not supply

Keep one original stopped band in its original order and its accepted old-center polar isometry $U$. Let $P_U=UU^*$. Its actual physical return and range Gram are

$$
\mathcal K_a=aF^*U,\qquad
G=\mathcal K_a^*\mathcal K_a=U^*\Pi U,\qquad
G_W=U^*WU,\qquad
G\le G_W\le2G .
\tag{25}
$$

The original angular factors remain inside $F^*=A^*H^*$. For an old-center weight $w_z$, $w_zU=Uw_z$, so
$\|W^{1/2}w_zUv\|^2=\langle w_zv,G_Ww_zv\rangle$.
This controls $\gamma\|\mathbf1_{[\gamma,1]}(G)w_zv\|^2$, without claiming that the spectral projection commutes with $w_z$ or a derivative.

Even the high compatibility of (22) does not remove the complementary old polar component. Write
$v_\Lambda=U^*\xi_\Lambda$ and
$r_\Lambda=(I-P_U)\xi_\Lambda$, using this notation only in the next identity. Then

$$
\boxed{
(I-G)v_\Lambda
=U^*K\xi_\Lambda-U^*Kr_\Lambda .
}
\tag{26}
$$

The first term tends to zero by (22); the second has not been shown to do so. If an additional actual coverage estimate gave $\|r_\Lambda\|\to0$, then the old polar component would have asymptotically full return. Without that estimate, the complete physical Gram conclusion in (23) cannot be transferred to the selected old-band component.

The normalized original input equation also remains explicit. With
$\chi=A\Psi$, original sharp $P$, and the original exterior band Gram $M_I$,
$\widehat v=M_I^{1/2}P\chi$ satisfies

$$
(T_{I,\alpha}-q\Gamma_\alpha^R)\widehat v
=M_I^{1/2}P(s_\alpha-B_{0,\alpha}\chi)
+[T_{I,\alpha},M_I^{1/2}]P\chi .
\tag{27}
$$

The commutator is strong, while the critical source contains the full $\chi$. Its inherited polar operator is still $U^*HB_0H^*U$. Equations (10)–(24), which concern the complete physical column, do not replace either expression by $PB_0P$, nor do they give the stopped numerator weights $5/2$ and $3/2$ for the remaining $PB_0\chi$.

## Remaining requirement

The weighted upper-bound algebra is now closed on the actual point packet, including every normal source and the complete inherited correction. What remains is a positive margin controlling the mass in that balance, or an argument excluding its specific compatible escaping packets. The inverse-square error has no proved absorption coefficient; moving the exterior radius does not change that scale-critical issue.

The old maps $P\kappa_{\rm ang}F_c^*$ and $F_c\kappa_{\rm ang}P$ retain their orders. No new old-center moment, full first total-radius moment, or finite-mass point-spectrum conclusion is asserted from the present energy balance alone.

## Source use

Only this unit's accepted [physical range coercivity](stopped-physical-range-coercivity.md), [physical range identity](stopped-physical-range-current.md), [actual polar transport](stopped-canonical-range-variation.md), and [stopped-band propagation criterion](stopped-band-propagation.md) were used. One existing helper contributed the weighted balance and Gram comparison; no further delegation was made. No external source, forum, numerical calculation or symbolic research calculation was used. Only this new note was written in this batch.

## Subsequent development

The sixty-first batch derives a point-origin positive free virial and reduces its complete connection current to one explicit actual Clifford commutator pairing. A subleading bound on that pairing would force stopped-energy concentration; both that bound and the compact observation needed for a child atom remain open. See the [new derivation](stopped-compatible-escape-current.md).
