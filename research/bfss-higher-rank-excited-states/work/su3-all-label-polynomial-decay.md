# SU(3) all-label polynomial decay

Date: 2026-10-12. Status: a weighted extension of the completed actual coupled-current argument. Every positive SU(3) eigenfunction has every spatial moment below order five, without an angular restriction. Away from the positive SU(2) point-energy set it is Schwartz. The continuous child, the actual moving cutoff, and the full Hamiltonian neck current are retained. These deductions have not been independently reviewed.

## Result

Let $H_3$ be the actual physical SU(3) Hamiltonian, let $\rho_3=(1+\|X\|^2)^{1/2}$, and put

$$
\Sigma_2^+=\sigma_{\mathrm p}(H_2)\cap(0,\infty).
\tag{1}
$$

The [SU(2) positive-eigenfunction theorem](su2-positive-eigenfunction-decay.md) makes this set finite below each finite ceiling, counting multiplicity. For every actual eigenvector,

$$
\boxed{
H_3\psi=E\psi,\quad E>0
\quad\Longrightarrow\quad
\rho_3^s\psi\in L^2\quad(0\le s<5/2).
}
\tag{2}
$$

Equivalently, $\int\rho_3^p|\psi|^2<\infty$ for every $0\le p<5$. There is no ordinary-type, superspin, or color-sign restriction. Moreover,

$$
\boxed{
E\notin\Sigma_2^+
\quad\Longrightarrow\quad
\psi\text{ is Schwartz in the ambient matrix coordinates.}
}
\tag{3}
$$

For each compact $\mathcal I\Subset(0,\infty)$ and $s<5/2$, (2) has a uniform bound $\|\rho_3^s\psi\|\le C_{s,\mathcal I}\|\psi\|$ on the actual point-spectral subspace in $\mathcal I$. For arbitrary finite $s$, the same assertion holds on the nonresonant point subspace in $\mathcal I$. One way to obtain these uniform statements is the already proved finite total point multiplicity on $\mathcal I$, together with the energywise bounds below. The current proof also gives uniform finite-order estimates directly on compact energy sets separated from $\Sigma_2^+$.

No constant uniform as $E\downarrow0$ is obtained. At an energy in $\Sigma_2^+$, the endpoint $p=5$ and a Schwartz conclusion are not asserted. The result neither constructs a positive eigenvalue nor excludes one.

## Induction statement

Keep the finite normalized-charge orbit $\{\zeta_I\}$ of a fixed positive-energy eigenvector. Define

$$
\mathcal M_a^2=\sum_I\|\rho_3^a\zeta_I\|^2.
\tag{4}
$$

The new step is

$$
\boxed{
\mathcal M_a<\infty
\quad\Longrightarrow\quad
\mathcal M_{a+1/2}\le C_{a,E}\mathcal M_a,
}
\tag{5}
$$

provided either $a+1/2<5/2$ or $E\notin\Sigma_2^+$. More generally one may take any target $t\le a+1/2$, with $t<5/2$ in the resonant case. The initial value $\mathcal M_0$ is a fixed finite multiple of $\|\psi\|$.

The proof extends the [coupled escape current](su3-coupled-escape.md); its completed first-moment argument is used as an input, rather than re-proved here. The radius-weight dependence of its full Hamiltonian neck estimate is essential. Its charge-transport estimate alone is insufficient for (5).

## Actual weighted source

In a proper channel let $r=\langle y\rangle$ denote the outer center radius, $\beta=\langle B\rangle$ the child radius, and $K=H_2-\Delta_y/2=S_\alpha^2$. The original coefficient $f_I=L\zeta_I$ is supported in $\beta\le C\delta r$. No such support is assigned after an internal spectral projection.

The [actual source map](su3-continuous-source-map.md), equations (10), (14), and (22), already proves the following for every finite $a\ge0$:

$$
\begin{aligned}
\sum_R R^{2a}\bigl(\|f_{I,R}\|^2+q_K[f_{I,R}]\bigr)
&\le C_{a,E}\mathcal M_a^2,\\
\|r^{a+3/2}g_I\|
+\|r^{a+1}g_I\|_{D(H_3^{1/2})}
&\le C_{a,E}\mathcal M_a,\\
F_I:=S_\alpha f_I-LQ_\alpha\zeta_I
&=F_I^{\mathrm{bulk}}+[S_\alpha,\vartheta]f_{+,I},\\
\|r^{a+5/2}F_I^{\mathrm{bulk}}\|
+\|r^{a+1}F_I\|
&\le C_{a,E}\mathcal M_a.
\end{aligned}
\tag{6}
$$

Here $R$ runs through dyadic radii, $g_I$ is the actual fast complement, and the enlarged coefficient $f_{+,I}$ has the same weighted graph estimate. The internal transition obeys $\beta\asymp r$ and $|d\vartheta|\le C/r$. The local physical estimate is $T_B+V_{4,B}\le H_2+CR$ on that transition; global coercivity of $T_B+V_{4,B}$ by $H_2$ is not assumed.

These estimates are for the original eigenstate and its charge orbit. They follow by multiplying the actual annular inequalities by $R^{2a}$ and using the physical charge localization identity. They do not follow by treating $r^a\psi$ as an eigenstate. The compatible scalar extraction and its actual inner complement have the corresponding weighted annular estimates.

Define the bounded Hamiltonian residual

$$
G_I=\bigl[I-(1+E)(1+K)^{-1}\bigr]f_I
=S_\alpha(1+K)^{-1}F_I
+(1+K)^{-1}F_{Q,I}.
\tag{7}
$$

Here $F_{Q,I}$ is the same charge defect applied to $Q_\alpha\zeta_I$. The [all-weight center regularizer](all-weight-channel-regularizer.md) preserves every finite power of $r$ over the full nonnegative child spectrum. Consequently

$$
\|r^{a+1}G_I\|\le C_{a,E}\mathcal M_a.
\tag{8}
$$

## Point-child division

Fix $\Lambda>E+1$ and set

$$
P_b=\mathbf1_{[0,\Lambda]}(H_2)P_{\mathrm{pp}},\qquad
P_h=\mathbf1_{(\Lambda,\infty)}(H_2).
\tag{9}
$$

The positive part of $P_b$ has finite rank and consists of Schwartz vectors. The ground space has only the separate [zero-mode moment estimate](zero-mode-moment.md), namely $D(\beta^q)$ for every $q<5/2$. Closedness of the multiplier on the closed ground space, combined with the finite positive band, gives

$$
\|\beta^{3/2}P_b\|<\infty.
\tag{10}
$$

This is the only child-position moment used in every step of the induction. In particular, no assertion that a child ground state is Schwartz is needed.

Write $[S_\alpha,\vartheta]=\sum_j\Gamma_{\alpha j}\partial_j\vartheta$ in the physical internal and center coordinates. As in the [continuous reconstruction](su3-continuous-reconstruction.md), extend $P_b$ by zero off the physical internal space if an individual Clifford symbol component is considered. For fixed $y$, adjunction and (10) give

$$
\|P_b\Gamma_{\alpha j}\partial_j\vartheta(\cdot,y)\|
=\|\overline{\partial_j\vartheta(\cdot,y)}\Gamma_{\alpha j}^*P_b\|
\le Cr^{-5/2}.
\tag{11}
$$

The center weight commutes with $P_b$. Multiplying (11) by $r^{a+5/2}$ therefore costs only the already known norm $\|r^a f_{+,I}\|$, for every $a$. Together with the bulk estimate and (7), this yields

$$
\boxed{\|r^{a+5/2}P_bF_I\|+\|r^{a+5/2}P_bG_I\|
\le C_{a,E,\Lambda}\mathcal M_a.}
\tag{12}
$$

There is no accumulation of child-position weight in this argument.

Split $P_b$ into its finitely many positive child energies and its zero-energy space. On a nonresonant level $\lambda\ne E$, [all-order center division](all-order-channel-division.md) loses one weight. It is Hilbert-valued, so the zero-energy multiplicity causes no problem. On the resonant level $\lambda=E$, the [nine-dimensional threshold inverse](threshold-channel-decay.md#weighted-radial-inverse) loses two weights and gives output $t<5/2$, uniformly over all spherical harmonic degrees. An $L^2$ solution is the unique Fourier quotient in both cases.

Thus, whenever $t\le a+1/2$ and either $t<5/2$ or there is no resonant level,

$$
\|r^tP_bf_I\|\le C_{a,t,E}\mathcal M_a.
\tag{13}
$$

Applying this to every orbit member and using
$S_\alpha f_I=LQ_\alpha\zeta_I+F_I$
upgrades (13) to

$$
\boxed{\sum_I\|r^tP_bf_I\|_{D(K^{1/2})}^2
\le C_{a,t,E}\mathcal M_a^2.}
\tag{14}
$$

Indeed, $P_b$ commutes with the slow charge and with $r$, the projected source in (12) has more than weight $t$, and the derivative of $r^t$ costs only $r^{t-1}P_bf_I$. Bounded truncations justify this charge product rule before passage to the limit.

At positive parent energy, the child ground level is always nonresonant. The exceptional set in (3) therefore contains only positive child point energies.

## Closed-band graph

In child spectral and center Fourier variables, the exact inverse on $P_h$ has multiplier

$$
m_E(\lambda,p)=\frac{1+\lambda+|p|^2/2}{\lambda+|p|^2/2-E}
=1+\frac{1+E}{\lambda+|p|^2/2-E},\qquad \lambda>\Lambda.
\tag{15}
$$

Its momentum derivatives of every prescribed finite order are uniformly bounded. The Hilbert-valued product rule and interpolation consequently preserve every finite center-weight space, uniformly over this whole child band. Equation (8) gives

$$
\|r^{a+1}P_hf_I\|\le C_{a,E}\mathcal M_a.
\tag{16}
$$

The same estimate holds on the complete charge orbit. Commuting the slow charge through a bounded truncation of $r^{a+1}P_h$ costs $Cr^aP_hf_I$; the source has weight $a+1$ in (6). Hence

$$
\boxed{\sum_I\|r^{a+1}P_hf_I\|_{D(K^{1/2})}^2
\le C_{a,E}\mathcal M_a^2.}
\tag{17}
$$

This includes high child point and continuous spectrum. No internal position support is assigned to $P_hf_I$.

## Weight and orbit energy

Set $b=2a+1$ and use bounded increasing weights

$$
w_{N,b}(r)=\left(\frac{Nr}{N+r}\right)^b,\qquad
m_{N,b}=w_{N,b}^{1/2}.
\tag{18}
$$

For every fixed derivative order,

$$
0\le w_{N,b}\le r^b,\qquad
|\partial_r^k w_{N,b}|\le C_{b,k}\frac{w_{N,b}}{r^k},\qquad
\frac{w_{N,b}}r\le r^{2a}.
\tag{19}
$$

The bounded-weight charge-orbit identity gives

$$
\sum_I\|m_{N,b}LQ_\alpha\zeta_I\|^2
=E\sum_I\|m_{N,b}f_I\|^2.
\tag{20}
$$

Expanding $S_\alpha(m_{N,b}f_I)$ by the exact source equation proves

$$
\boxed{
\sum_Iq_K[m_{N,b}f_I]
=E\sum_I\|m_{N,b}f_I\|^2
+O_{a,E}(\mathcal M_a^2),
}
\tag{21}
$$

uniformly in $N$. For clarity, its source cross term is bounded by

$$
\left|\int w_{N,b}\langle LQ_\alpha\zeta_I,F_I\rangle\right|
\le \|r^aLQ_\alpha\zeta_I\|\,
\|r^{a+1}F_I\|.
\tag{22}
$$

Terms containing $[S_\alpha,m_{N,b}]$ have coefficients bounded by $C_b w_{N,b}/r$, or by $C_b w_{N,b}/r^2$ after squaring. They are also paid by (6). Thus (21) does not assume the target moment $a+1/2$.

The identical estimate holds for regular scalar coefficients and for enlarged original coefficients. In the physical partition it also bounds the localized weighted graph sum by a constant times the unknown weighted mass plus $C\mathcal M_a^2$.

## Positive weighted bulk

Use the same actual child generator as in the completed current proof,

$$
A_{\mathrm{eff}}=\eta(H_2)A_2\eta(H_2)+C_T,
\qquad B_{\mathrm{eff}}=i[H_2,A_{\mathrm{eff}}],
\tag{23}
$$

where $\eta=1$ on $[0,\Lambda]$, $C_T$ is the bounded finite-time correction with fixed energy support, and

$$
P_cB_{\mathrm{eff}}P_c
\ge2H_2\eta(H_2)^2P_c-\varepsilon P_c.
\tag{24}
$$

This inequality includes the zero end of the child continuous spectrum. On an original coefficient supported in $\beta\le C\delta r$, the established graph bound is

$$
\|A_{\mathrm{eff}}f\|
\le C_\eta\delta\|rQ_2f\|+C_{\eta,T}\|f\|_{D(Q_2)}.
\tag{25}
$$

The leading constant is independent of $T$ and the cone width. Every internal operator in (23) commutes exactly with $w_{N,b}(r)$ and $m_{N,b}(r)$. Polynomial weighted boundedness in the child coordinate is therefore not required for $C_T$; the original physical cutoffs remain on both sides of the inserted current.

This also gives an explicit physical weighted bound. For every finite real $s$, the actual inserted bounded operator satisfies

$$
\rho_3^sL^*C_TL\rho_3^{-s}
=(\rho_3^sL^*r^{-s})\,C_T\,(r^sL\rho_3^{-s})\in\mathcal B(L^2).
\tag{25a}
$$

Both outside factors are bounded because the tube radius is comparable to $r$ on the original extraction and restored embedding supports. Thus the nonlocal child output is cut back into the physical tube before its physical position is measured. The same factorization applies to bounded internal filters and the bounded charge commutators of $C_T$. Unfiltered Schrödinger evolution is not assumed bounded on polynomial position spaces.

In a proper chart insert

$$
a_{N,b}=w_{N,b}(r)A_{\mathrm{eff}}
+\tfrac12\{w_{N,b}(r),a_y\}.
\tag{26}
$$

The child part of its Hamiltonian current gives $2q_{H_2}[m_{N,b}f]-(\varepsilon+\nu)\|m_{N,b}f\|^2$ up to $C\mathcal M_a^2$. Equation (14) pays the point component and its bounded-operator cross terms. Equation (17) pays the high-energy defect $H_2(1-\eta^2)$.

The outer free current is bounded below by $2q_{T_y}[m_{N,b}f]-C_b\|r^af\|^2$: the radial derivative of $w_{N,b}$ is nonnegative, while the zero-order and weight-derivative errors are bounded by $C_b r^{b-2}$. The mixed term obeys

$$
\left|\operatorname{Re}\langle p_yf,(\nabla w_{N,b})A_{\mathrm{eff}}f\rangle\right|
\le C_{b,\eta}\delta q_K[m_{N,b}f]
+C_{b,\eta,T}\|r^af\|_{D(K^{1/2})}^2.
\tag{27}
$$

For its bounded remainder, use $|dw_{N,b}|\le C_b w_{N,b}/r\le C_b r^{2a}$. For its growing part, use (25) and $r|dw_{N,b}|\le C_b w_{N,b}$. This identifies exactly the already available and the absorbable contributions.

Combining with (21), the proper bulk is at least

$$
\bigl((2-C_{b,\eta}\delta)E-\varepsilon-\nu\bigr)
\sum_I\|m_{N,b}f_I\|^2-C_{a,E}\mathcal M_a^2.
\tag{28}
$$

The regular scalar current has the corresponding positive bound without a child correction. The [weighted child-current calculation](su3-weighted-child-current.md) records the estimates for (23)--(28) and the bounded-weight domain passage.

## Full neck and filter

The actual matched Hamiltonian neck estimate of the coupled-current proof has, for a radius weight of order $R^b$, the bound

$$
|\mathfrak N_{\mathrm{matched},R,N}|
\le C_{b,E,\delta}R^{b-1}n_R^2.
\tag{29}
$$

Here the weighted source and graph estimates allow $\sum_RR^{2a}n_R^2\le C\mathcal M_a^2$. This uses the actual inner complement and the scalar $H^1$ matching, not a derivative of an $L^2$ comparison. At $b=2a+1$, (29) has exactly the affordable weight $R^{2a}$. The charge-transport and bulk residual terms have the smaller cost $R^{b-3/2}n_R^2$, and the common scalar quadratic IMS term costs $R^{b-2}n_R^2$.

The spectral filter adds a separate full Hamiltonian product term. Put $q=1-\eta(H_2)^2$ and $D=\eta A_2\eta-A_2$. The established filtered-neck argument, with $w=w_{N,b}$ left symbolic, gives for every $\mu>0$

$$
\begin{aligned}
|\mathfrak N(wD,\theta;u_R)|
\le{}&\mu w(R)\,d_R^2
+C_\mu w(R)R\|Q_2q\theta u_R\|^2\\
&+C_\mu\frac{w(R)}R\|u_R\|^2.
\end{aligned}
\tag{30}
$$

In this formula $d_R$ is the original annular retained graph norm, not a sequence inflated by weighted source norms. The first term has the weighted graph sum

$$
\sum_Rw(R)d_R^2
\le C_{a,E,\delta}M_N^{\mathrm{all}}+C_{a,E,\delta}\mathcal M_a^2,
\tag{31}
$$

by the physical weighted localization identity, actual extraction, and complementary reconstruction. Its coefficient can be made small after fixing the cone.

The second term of (30) is paid by (17), since $w(R)R\le R^{2a+2}$. Moving $\theta$ through $q$ costs $\|Q_2[q,\theta]\|\le C/R$, leaving only $R^{2a}\|u_R\|^2$. The third term is directly bounded by that same weight. A bounded correction such as $C_T$, or the bounded commutator part of $D=-A_2q+[\eta,A_2]\eta$, has (30) with the high-energy term omitted. Thus no repeated commutation of $C_T$ through an internal polynomial weight occurs.

Finally, proper and regular currents use $r$ and the common slow radius $\rho=(r^2+|x|^2)^{1/2}$. On the overlap $|x|\le C\delta r$, so

$$
|w_{N,b}(\rho)-w_{N,b}(r)|
\le C_b\delta^2w_{N,b}(\rho).
\tag{32}
$$

The principal conic cutoff derivative is $O((\delta R)^{-1})$. Its leading current error is therefore $C_b\delta$ times the positive weighted scalar graph. The actual chart remainders are bounded by (29). For each fixed finite $b$, shrinking the cone absorbs this leading loss; constants depending on that cone multiply only the already affordable remainder.

## Closure

Take first compact outer cutoffs in the exact physical weak-current identity. The generator acts only on original retained coefficients; the $5/2$ bulk residual is paired before angular product terms are separated. On an $R$ annulus its size is $O(w_{N,b}(R)R)$, so Cauchy--Schwarz with (6) bounds its bulk contribution by $C\mathcal M_a^2$ whenever $b\le2a+1$.

For each fixed $N$, $w_{N,b}$ is bounded and the generator grows at most linearly in radius. The completed outer-cutoff argument therefore applies with a constant depending on $N$: its errors are unweighted graph tails, which tend to zero. The estimates above are uniform in $N$ after this limit. Neither a target spatial moment nor membership in the domain of an unbounded assembled global generator is assumed.

Choose $\varepsilon,\nu$ small relative to $E$, then $\delta$ small for the fixed exponent $b$, and finally $\mu$ small in (30). Equations (21), (28)--(32), and the regular scalar current yield

$$
0\ge c_{a,E}M_N^{\mathrm{all}}-C_{a,E}\mathcal M_a^2,
\qquad c_{a,E}>0.
\tag{33}
$$

The exact finite physical partition, isometric fast embeddings, and (6) reconstruct

$$
\|w_{N,b}(\rho_3)^{1/2}\zeta_I\|^2
\le C M_N^{\mathrm{all}}+C_{a,E}\mathcal M_a^2.
\tag{34}
$$

The complementary norm has weight $a+3/2$, which exceeds the target $b/2=a+1/2$. The compact and massive pieces obey the same required bound. Monotone convergence in (33)--(34) proves (5). For a smaller target $t\le a+1/2$, take $b=2t$; every remainder has a no larger power, and the same proof applies.

Starting at $a=0$, (5) gives $a=1/2,1,3/2,2$. From $a=2$, its smaller-target version gives every $t<5/2$. This proves (2). If $E\notin\Sigma_2^+$, point-channel division permits every finite target, so iteration gives every polynomial norm of $\psi$ and of its charge orbit.

Compact gauge averaging identifies the physical weak eigen-equation with the ambient elliptic matrix equation. Its coefficients are polynomials of degree at most four. Translation-uniform interior elliptic estimates on a bounded-overlap cover by unit balls bound every derivative by a finite polynomial in the ball center times a local $L^2$ norm. The all-order moments pay every such polynomial. Local Sobolev embedding then proves the Schwartz conclusion (3), by the same final argument as for SU(2).

## Threshold limit

The continuous-child current introduces no finite polynomial-weight ceiling. The only ceiling in this proof comes from division on a genuine positive child point level $H_2=E$, where the outer operator is the nine-dimensional zero-energy Laplacian. A nonzero scalar monopole can give an $r^{-7}$ tail, whose squared moment converges exactly for $p<5$.

For a fixed finite ordinary-type sum, one may replace the unrestricted degree zero by the lowest admitted relative harmonic degree, as in the existing threshold division theorem. Cancellation of threshold multipoles can potentially continue the bootstrap. No new all-label multipole-filtration theorem is needed for (2)--(3), and none is asserted here without tracking those cancellations in the actual resonant projected residual.

The strengthened decay applies to every angular sector and both signs, including the low-type continuous-child problem left outside the earlier high-superspin theorem. It does not identify the finite core matching matrix or its kernel and does not settle existence or absence of positive point spectrum.
