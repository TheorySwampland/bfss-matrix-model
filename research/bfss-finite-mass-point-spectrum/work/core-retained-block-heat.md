# Finite operator capacity on the retained core

Batch-98 update: the [actual charge and entropy theorem](core-retained-capacity.md) gives a nonlinear kinetic eigenvalue comparison, finite-count bound and evaluated actual heat estimate. Radius-two time-two heat is below $e^{7.48d}$ but still above the needed threshold by this method; its moment relaxation has an all-parameter positive floor. The smaller radius-$7/5$ ball has actual gap $>9/16$ and heat below one, with a separate global inner occupation estimate.

## Result and scope

The actual retained-domain problem admits a rank-controlled reduction to a finite kinetic matrix. No spatial source is replaced by a favorable fiber, and the original quartic and proper compressed Yukawa matrix remain in that finite operator. A cutoff of order $d^2/\varepsilon$ in the generator's kinetic energy gives low-spectral error at most $\varepsilon$, an explicit full-heat comparison, and a direct source map with energy loss at most $h\varepsilon$ times its squared norm. Taking $\varepsilon\to0$ preserves an actual $o(h)$ source without a spectral filter.

There is also a chronological operator certificate whose slice cost is polynomial in rank. Symmetric splitting approximates the actual physical semigroup in operator norm using $O(h^{-2}\varepsilon^{-2})$ slices at fixed cap and time. The proof uses the nonnegativity of the actual physical operator for stability; a lower bound on the multiplication potential alone would not give the same result. It does not assert polynomial absolute trace accuracy.

Both constructions apply uniformly to bounded, possibly irregular and rank-dependent domains inside fixed native caps, including the domain retained after [actual block-tube depletion](core-actual-heat-source-bridge.md). The finite matrix can still have dimension $\exp[O(d\log d)]$. Its required capacity has not been evaluated below $256$. These batch-97 derivations await independent review.

## The actual retained realization

Let $D_N$ be a bounded gauge-invariant open domain contained in $\{|y|\le R,\ \tau(y)\le M/\sqrt N\}$, where $M,R$ are fixed and $\tau(y)=\|\sum_i y_i^2\|_{\mathrm{op}}^{1/2}$. Any already imposed constant full-color projection $P$ is retained. Work on the actual physical subspace of $L^2(D_N;P\mathcal F_N)$, with

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\\
L=-h^2\Delta_{D_N}^D+V_P\ge0,\qquad
V_P=2U I_P+2P\Phi P|_{P\mathcal F_N},\\
A=-h\Delta_{D_N}^D,\qquad
B=V_P/h,\qquad H=L/h=A+B.
\end{gathered}
\tag{1}
$$

Nonnegativity in (1) is the original physical form statement inherited by ordinary Dirichlet and constant-color restriction. The potential itself need not be positive.

The actual quartic obeys

$$
\begin{gathered}
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\mathrm{HS}}^2,\qquad
\|\Lambda_y\|\le4\tau(y)^2,\\
0\le U(y)\le\frac dN\tau(y)^2|y|^2
\le M^2R^2,\\
B\succeq-bI,\qquad
\|B\|\le v/h,\qquad
b=\frac{8\sqrt2R}{h},\qquad
v=2M^2R^2+8\sqrt2R.
\end{gathered}
\tag{2}
$$

For the quartic bound, use $\sum_{i<j}\|[y_i,y_j]\|^2 =\frac12\sum_i\langle y_i,\Lambda_y y_i\rangle \le2\tau(y)^2|y|^2$. The field estimate is $\|\Phi(y)\|\le4\sqrt2|y|$ and remains valid after the proper compression.

The containing set is convex, since $\tau$ is the operator norm of the matrix row. The derivative $(\nabla U)_k=(d/N)\sum_j[y_j,[y_j,y_k]]$ and the linear-field bound therefore give

$$
\|B(y)-B(z)\|\le L_B|y-z|,
\qquad
L_B=\frac{8(M^2R+\sqrt2)}h.
\tag{3}
$$

Straight segments may leave $D_N$ but remain in the larger convex containing set. Thus no boundary regularity or convexity of $D_N$ is required for (3).

## A direct finite kinetic source map

Let

$$
\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(A),\qquad
Q_\Lambda=I-\Pi_\Lambda,\qquad
H_\Lambda=\Pi_\Lambda H\Pi_\Lambda
\big|_{\operatorname{Ran}\Pi_\Lambda}.
\tag{4}
$$

The kinetic resolvent is compact at each rank, so $H_\Lambda$ is a finite self-adjoint matrix. It is nonnegative by form restriction. Its matrix entries contain the original multiplication potential $V_P$; no Gaussian formula for its compressed exponential is used.

For a form vector $\psi$, the elementary kinetic tail estimate is

$$
\|Q_\Lambda\psi\|^2
\le\frac{q_H[\psi]+b\|\psi\|^2}{\Lambda}.
\tag{5}
$$

Assume $\Lambda>b$. Since $A$ commutes with the cutoff, the off-diagonal block of $H$ is the bounded potential block. Completing its quadratic cross term gives

$$
\begin{aligned}
q_H[\psi]
&\ge q_H[\Pi_\Lambda\psi]
+(\Lambda-b)\|Q_\Lambda\psi\|^2
-2\|B\Pi_\Lambda\psi\|\,\|Q_\Lambda\psi\|\\
&\ge q_H[\Pi_\Lambda\psi]
-\frac{v^2}{h^2(\Lambda-b)}
\|\Pi_\Lambda\psi\|^2.
\end{aligned}
\tag{6}
$$

Consequently, if $\Lambda\ge b+v^2/(h^2\varepsilon)$ and an actual source map satisfies $\|T\|\le A_0$ and $q_L[Tu]\le e_N\|u\|^2$, then

$$
\boxed{
\begin{aligned}
\|(I-\Pi_\Lambda)T\|^2
&\le\frac{e_N/h+bA_0^2}{\Lambda},\\
T^*T-T^*\Pi_\Lambda T
&=T^*Q_\Lambda T,\\
q_L[\Pi_\Lambda Tu]
&\le(e_N+h\varepsilon A_0^2)\|u\|^2.
\end{aligned}
}
\tag{7}
$$

The source has only been projected by the kinetic spectral projection of its same ordinary Dirichlet target. That projection preserves the physical and already imposed color spaces, and its functions remain in the original domain. No pointwise block frame, replacement source or low spectral filter for $L$ is introduced.

This is a target map for a form-energy and heat-count argument. No small commutator with an individual supercharge, or preservation of a stopped charge equation under $\Pi_\Lambda$, is asserted. Those stronger source properties do not follow from (7).

If $e_N=o(h)$, $\varepsilon_N\to0$ and $A_0$ is bounded, (7) preserves the $o(h)$ energy budget and loses $O(h\varepsilon_N)$ of the Gram. For example,

$$
\varepsilon_N=\frac1{\log(N+1)},\qquad
\Lambda_N=b+\frac{v^2\log(N+1)}{h^2}
=O(d^2\log N)
\tag{8}
$$

suffices. If $T^*T\succeq g_NI_r$ with $\liminf g_N>0$, the resulting finite matrix $hH_{\Lambda_N}$ therefore has at least $r$ eigenvalues $o(h)$. Equivalently $H_{\Lambda_N}$ has at least $r$ eigenvalues tending to zero. This is an actual finite-dimensional consequence of the retained source.

## Schur counting with an explicit tail error

The finite matrix also gives a certified upper bound on the original low spectral count. Fix a native cutoff $E_*>0$, and choose

$$
\boxed{
\Lambda\ge b+\frac{E_*}{h}
+\frac{v^2}{h^2\varepsilon}.
}
\tag{9}
$$

For a generator energy $0\le E\le E_*/h$, the high block $D_E=Q_\Lambda(H-E)Q_\Lambda$ is bounded below by $\Lambda-b-E>0$. Completion of the high-block form gives the exact finite Schur matrix

$$
\begin{gathered}
\mathcal S_E
=H_\Lambda-E
-\Pi_\Lambda BQ_\Lambda D_E^{-1}
Q_\Lambda B\Pi_\Lambda,\\
H_\Lambda-E-\varepsilon I
\preceq\mathcal S_E
\preceq H_\Lambda-E.
\end{gathered}
\tag{10}
$$

The inverse is well defined on the high Hilbert space. Its norm and $\|B\|\le v/h$ give the lower bound in (10). The triangular change $q\mapsto q+D_E^{-1}Q_\Lambda Bp$ completes the quadratic form of $H-E$. Its high part is positive, so the number of nonpositive directions is exactly that of $\mathcal S_E$, including the zero eigenspace. Thus, writing $N_K(a)=\operatorname{rank}\mathbf1_{(-\infty,a]}(K)$,

$$
\boxed{
N_{H_\Lambda}(E)
\le N_H(E)
\le N_{H_\Lambda}(E+\varepsilon),
\qquad 0\le E\le E_*/h.
}
\tag{11}
$$

All counts are finite. This uses the actual operator, not an upper bound on its heat integrand.

If $\lambda_j(H)\le E_*/h$, ordinary min--max and (11) imply

$$
\lambda_j(H)\le\lambda_j(H_\Lambda)
\le\lambda_j(H)+\varepsilon.
\tag{12}
$$

The finite matrix has enough dimensions for every index in (12), as is already guaranteed by the right inequality in (11).

## A concrete finite heat-capacity certificate

Let $Z_D(t)=\operatorname{Tr}e^{-tH}$. For $t>s>0$, (12) on the low part and an exponential bound on the high part prove

$$
\boxed{
\operatorname{Tr}e^{-tH_\Lambda}
\le Z_D(t)
\le
e^{t\varepsilon}\operatorname{Tr}e^{-tH_\Lambda}
+e^{-(t-s)E_*/h}Z_D(s).
}
\tag{13}
$$

The complete ambient trace bound remains

$$
Z_D(s)\le e^{C_sd},\qquad
C_s=8\log2+8\sqrt2Rs
+\frac92\log\frac{eR^2}{18s}.
\tag{14}
$$

It follows from the full Fock rank, the potential lower bound, scalar Dirichlet heat domination and the containing ball volume. Physical and proper-color restriction only reduce that trace.

For the actual retained cap $R=M=2$, take $E_*=10$, $s=1/10$ and $t=2$. The established bound $C_{1/10}<16$ gives

$$
\boxed{
\begin{gathered}
\Lambda_N=
(16\sqrt2+10)d
+(32+16\sqrt2)^2d^2/\varepsilon,\\
\operatorname{Tr}e^{-2H_{\Lambda_N}}
\le Z_D(2)
\le
e^{2\varepsilon}\operatorname{Tr}e^{-2H_{\Lambda_N}}
+e^{-3d}.
\end{gathered}
}
\tag{15}
$$

This is a finite matrix certificate for the actual heat. With fixed $\varepsilon>0$, a strict margin below $256e^{-2\varepsilon}$ in its finite trace would give the corresponding strict actual capacity for all sufficiently large ranks. With $\varepsilon_N\to0$, the relative comparison tends to one. No numerical or analytic evaluation establishing that margin is supplied here.

Equation (15) applies to any of the retained domains inside the fixed cap, even if its boundary and block thresholds depend on rank. The actual block-tube heat bridge can be composed with it. The ordinary small-spectator region is not dropped in either comparison.

## A polynomial chronological approximation in operator norm

The chronological construction is complementary to the kinetic Schur certificate. Put

$$
S_\delta=e^{-\delta A/2}e^{-\delta B}e^{-\delta A/2},
\qquad
K_m(t)=S_{t/m}^{\,m},
\qquad
T_t=e^{-tH}.
\tag{16}
$$

The preceding [dyadic heat result](core-dyadic-dirichlet-heat.md) gives trace monotonicity and a fixed-rank trace limit, but its absolute trace error can be exponentially large in $d$. The following estimate instead controls the operator norm, without a Fock rank or volume factor.

First work on the ambient proper-color space. The kernel of $S_\delta$ is the free Brownian bridge kernel times the expectation of the ordinary killed-path indicator and $e^{-\delta B(X_{\delta/2})}$. The exact kernel uses the same indicator and the chronological evolution driven by $-B(X_s)$. On surviving paths, the bounded-potential Duhamel formula and (3) give

$$
\left\|e^{-\delta B(X_{\delta/2})}-F_\delta\right\|
\le e^{b\delta}L_B
\int_0^\delta|X_s-X_{\delta/2}|\,ds.
\tag{17}
$$

No sign of a chronological matrix trace is used. The killed indicator can be dropped only after taking this nonnegative error bound.

Integrate the resulting scalar error kernel over its endpoint before estimating it. This turns the bridge into free Brownian motion with generator $h\Delta$. Since $nh=9$,

$$
\sup_x\mathbb E_x
\int_0^\delta|X_s-X_{\delta/2}|\,ds
\le
2\int_0^{\delta/2}\sqrt{2nh\,u}\,du
=2\delta^{3/2}.
\tag{18}
$$

The Gaussian norm was bounded by its root mean square, so the coefficient $2$ is an explicit upper bound, not an optimality assertion. Time reversal gives the same column estimate. The operator-valued Schur test proves

$$
\|S_\delta-e^{-\delta H}\|
\le\epsilon_\delta:=
2L_Be^{b\delta}\delta^{3/2}.
\tag{19}
$$

The ambient estimate restricts unchanged to the reducing physical subspace. There is no missing gauge-endpoint drift term: the ambient endpoint integral was performed before this restriction. By contrast, the preceding trace estimate evaluated $x$ to $gx$ bridges directly and correctly retained their drift.

Only now use the actual physical nonnegativity $H\ge0$. It gives $\|e^{-\delta H}\|\le1$ and $\|S_\delta\|\le1+\epsilon_\delta$. Telescoping the $m$ factors yields

$$
\boxed{
\begin{aligned}
\|K_m(t)-T_t\|
&\le(1+\epsilon_{t/m})^m-1\\
&\le
\exp\left[
2L_Be^{bt/m}t\sqrt{t/m}
\right]-1.
\end{aligned}
}
\tag{20}
$$

This stability step avoids a factor $e^{bt}$; it would fail without a suitable lower bound on the actual physical generator.

For a desired operator error $\varepsilon_{\mathrm{op}}>0$, it is sufficient to take

$$
\boxed{
m\ge
\max\left\{
1,\ bt,\
\frac{4e^2L_B^2t^3}
{[\log(1+\varepsilon_{\mathrm{op}})]^2}
\right\}.
}
\tag{21}
$$

For $0<\varepsilon_{\mathrm{op}}\le1$, replacing the final term by $16e^2L_B^2t^3/\varepsilon_{\mathrm{op}}^2$ also suffices. Thus fixed cap and time need only $O(h^{-2}\varepsilon_{\mathrm{op}}^{-2})$ slices by this bound. In particular $m_Nh_N^2\to\infty$ gives operator-norm error $o(1)$ uniformly over these retained domains and proper color restrictions. This is a sufficient slice count, not a lower bound on the number actually needed.

## The actual source in the chronological certificate

For a bounded actual source with $\|T\|\le A_0$ and $q_L[Tu]\le e_N\|u\|^2$, scalar spectral calculus gives

$$
\begin{gathered}
\|(I-T_t)T\|\le\sqrt{te_N/h},\\
\|(K_m(t)-I)T\|
\le A_0\varepsilon_{\mathrm{op}}+\sqrt{te_N/h},\\
T^*T-\left(te_N/h+A_0^2\varepsilon_{\mathrm{op}}\right)I
\preceq T^*K_m(t)T
\preceq T^*T+A_0^2\varepsilon_{\mathrm{op}}I.
\end{gathered}
\tag{22}
$$

For the action estimate use $(1-e^{-x})^2\le x$; for the lower compression use $e^{-x}\ge1-x$. These statements retain the actual source and require no trace over the full fiber.

If in addition $T^*T\succeq gI_r$ on $r$ input dimensions, every normalized vector in $\operatorname{Ran}T$ has native energy at most $e_N/g$. Scalar spectral Jensen and min--max therefore give the stronger count

$$
\boxed{
\lambda_r(K_m(t))
\ge
\exp[-te_N/(hg)]-\varepsilon_{\mathrm{op}}.
}
\tag{23}
$$

The eigenvalues of the positive compact $K_m$ are ordered decreasingly. An actual $r=256$ source with $e_N=o(h)$ and nonvanishing Gram forces 256 finite-slice eigenvalues near one when the operator error tends to zero. No dyadic Loewner monotonicity of $K_m$ or its source compression is asserted.

More generally, let $\nu_K(a)=\operatorname{rank}\mathbf1_{[a,\infty)}(K)$ for $a>0$. Weyl's operator-norm bound gives a direct chronological count certificate:

$$
\boxed{
\nu_{K_m}(e^{-tE/h}+\varepsilon_{\mathrm{op}})
\le N_L(E)
\le
\nu_{K_m}(e^{-tE/h}-\varepsilon_{\mathrm{op}}),
}
\tag{24}
$$

when the lower threshold is positive. This is useful for a low-energy count even though the total-trace error remains uncontrolled by operator norm alone.

## A finite matrix version of the sliced certificate

If a finite matrix is desired for (23)--(24), use a kinetic cutoff once per symmetric slice. Set

$$
S_{\delta,\Lambda}
=\Pi_\Lambda S_\delta\Pi_\Lambda
\big|_{\operatorname{Ran}\Pi_\Lambda},
\qquad
F_{m,\Lambda}=S_{\delta,\Lambda}^{\,m},
\qquad \delta=t/m.
\tag{25}
$$

The outer kinetic factors give $\|(I-\Pi_\Lambda)S_\delta\| \le e^{b\delta-\delta\Lambda/2}$. Self-adjointness and a second telescoping argument therefore yield, with $\eta=m\epsilon_\delta$,

$$
\begin{gathered}
\|K_m-F_{m,\Lambda}\|
\le2m\,e^{b\delta+\eta-\delta\Lambda/2},\\
\Lambda\ge
\frac2\delta
\left[b\delta+\eta+
\log\frac{2m}{\varepsilon_{\mathrm G}}\right]
\quad\Longrightarrow\quad
\|F_{m,\Lambda}-T_t\|
\le\varepsilon_{\mathrm{op}}+\varepsilon_{\mathrm G}.
\end{gathered}
\tag{26}
$$

The finite matrix is extended by zero off its kinetic subspace in (26). Its entries are the exact physical kinetic Galerkin entries of the original matrix exponential $e^{-\delta B}$. Equation (24) applies with the total error, and (23) supplies the corresponding source-forced finite count. Since $F_{m,\Lambda}$ is a power of one positive matrix, its eigenvalue threshold can equivalently be tested on $S_{\delta,\Lambda}$ at the $m$th root of that threshold.

This finite sliced matrix and the simpler generator matrix $H_\Lambda$ in (4) are two different certificates. The direct generator certificate has the smaller cutoff requirement (9); the sliced version retains a concrete chronological factorization. Their errors are not silently interchanged.

## The finite dimension is still large

A scalar heat bound gives a transparent upper estimate for the kinetic cutoff dimension. Optimizing $\operatorname{rank}\Pi_\Lambda \le e^{s\Lambda}\operatorname{Tr}e^{-sA}$ at $s=n/(2\Lambda)$ yields

$$
\boxed{
\operatorname{rank}\Pi_\Lambda
\le
\dim(P\mathcal F_N)\,|D_N|
\left(\frac{e\Lambda}{2\pi n h}\right)^{n/2}
\le
256^d
\left(\frac{e^2R^2\Lambda}{81d}\right)^{9d/2}.
}
\tag{27}
$$

The second estimate uses the containing ball volume. For $\Lambda=O(d^2\log N)$, this is $\exp[O(d\log d)]$. Thus polynomial cutoff scale and polynomial slice count do not imply a polynomial matrix size or a feasible large-rank numerical calculation on the available machine.

The result is instead an exact operator reduction with explicit errors. A future analytic estimate on the finite matrix, or a certified numerical calculation at specified finite ranks, can use those errors without relying on a static phase upper bound.

## Composition with the almost-full block source

The [almost-full block restriction](core-almost-full-block-source.md) can be applied first on the same capped physical target. Write $a_N$ for its transition-region spectral bound and $\Delta_N$ for its localized IMS coefficient. For an original form source $T$, that theorem produces an actual scalar-multiplied row $T_{\mathrm g}$ with $\|T_{\mathrm g}\|\le A_0$, Gram loss at most $\delta_{\mathrm{geom},N}=2e_N/10+2A_0^2a_N^2$, and energy at most $e'_N=(1+\Delta_N/5)e_N+2\Delta_NA_0^2a_N^2$. For its full range $0<p<2$, $e_N=o(h)$ gives $e'_N=o(h)$ and $\delta_{\mathrm{geom},N}=o(h)$.

Use the kinetic projection of that actual good domain. Equations (7)--(9) then give the single finite target row $T_{\mathrm{fin}}=\Pi_\Lambda T_{\mathrm g}$ with

$$
\boxed{
\begin{aligned}
T_{\mathrm{fin}}^*T_{\mathrm{fin}}
&\succeq T^*T-
\left[
\delta_{\mathrm{geom},N}
+\frac{e'_N/h+bA_0^2}{\Lambda}
\right]I,\\
q_L[T_{\mathrm{fin}}u]
&\le(e'_N+h\varepsilon_NA_0^2)\|u\|^2.
\end{aligned}
}
\tag{28}
$$

Taking $\varepsilon_N\to0$ preserves the original nonvanishing Gram and its $o(h)$ form budget. Every function in this finite target still vanishes outside the actual retained domain. Thus the almost-full block condition is retained as a support condition, without choosing a moving block projector or discarding its small spectators. The charge-source estimate of the scalar geometric step is not identified with a charge-source estimate for the subsequent kinetic projection.

There is a corresponding full-heat composition. If the geometric restriction has low-eigenvalue error $\zeta_N$ and the proven heat bound $Z_{D_0}(2)\le e^{2d\zeta_N}Z_{D_{\mathrm g}}(2)+e^{-3d}$, then (15), now on $D_{\mathrm g}$, gives

$$
\boxed{
Z_{D_0}(2)
\le
e^{2d\zeta_N+2\varepsilon_N}
\operatorname{Tr}e^{-2H_{\Lambda_N,D_{\mathrm g}}}
+(1+e^{2d\zeta_N})e^{-3d}.
}
\tag{29}
$$

The almost-full block theorem supplies $d\zeta_N\to0$. The prior fixed tube deletion may already be included in $D_0$, as that theorem permits. All comparisons concern ordinary actual Dirichlet operators at the same physical normalization.

## The remaining capacity question

The constructions retain the whole surviving domain, including nearly full active blocks with small spectators. They are uniform under the already established invariant domain restrictions and under further rank-dependent restrictions that stay inside the fixed native caps. They neither claim a uniform spectral gap there nor delete a possible genuine soft or zero sector.

For an actual 256-column retained source, (7)--(8) force 256 near-zero levels of the finite generator matrix. Equations (15) and (23)--(26) give concrete sufficient finite tests for contradicting that count. The missing step is a useful upper evaluation of one of those finite capacities on the surviving domain. No such strict bound is claimed here, and the original exact positive point-spectrum question remains unresolved.

## Provenance

The unit entry was read in full and the current own-unit status was inspected; the own-unit worktree was clean at continuation. Accepted inputs are the original nonnegative physical Dirichlet/color form, native potential bounds, the actual block-tube source restriction and the bounded-potential killed-bridge representation. A narrow helper derived the midpoint operator-norm estimate and its source consequence. The finite kinetic source projection, Schur count, actual heat comparison, finite sliced matrix and dimension budget are derived here.

The Markdown style skill remains applied. No new external theorem beyond the displayed elementary form, spectral, Gaussian and Schur-test arguments is imported. Work is confined to this research unit and temporary files, with no AGENTS2.md, other research unit, forum, shared metadata edit or commit.
