# Binary prepared spectral response

Date: 2026-10-16. Batch: 053. Status: the complete prepared binary column has an explicit $O(h^{-1})$ compressed physical resolvent, an $O((h\eta)^{-1/2})$ observation of arbitrary physical sources at height $\eta$, and a uniform physical time observation estimate. For the unchanged completed source, its energy-dependent resolvent response has maximal and real-boundary $L^2_E$ bounds of order $h^{11/2}$. The prepared mixed jump of the actual $O(h^5)$ comparison error has $L^2_E$ order $h^{9/2}$. These estimates require no global LAP constant, point separation or channel completeness. They do not identify the prepared physical observation with the original incoming Cauchy row. The linear seed normalization, compression estimate, maximal boundary argument, time signs and exact dilation were independently reviewed in this batch.

The unit [entry](../ENTRY.md) was read in full. Inputs are the retained time graph and exact coarea transform in [prepared good energy](binary-prepared-good-energy.md), the complete source in [terminal channel completion](binary-terminal-channel-completion.md), and its unchanged physical time norm in [completed-source real boundary](binary-completed-source-real-boundary.md). The distinction between the prepared observation and the original incoming row is the one isolated in [one-ended spectral jump](binary-one-ended-spectral-jump.md).

## Complete linear preparation

Keep the actual scaled physical and comparison operators

$$
H_h=\mathbb H_h,\qquad K_h=A_h+\tfrac12p_y^2,
\qquad H_hW_h=W_hK_h,
\qquad W_h^*W_h=1.
\tag{1}
$$

The wave operator is the established future binary channel, with every retained child label and fermionic component. No assertion that its range exhausts the continuous physical subspace is used.

Let $\mathscr B_h$ be the original captured seed space. Retain the linear complete coefficient map

$$
\mathcal A_h f=f+\sum_{j=1}^4a_{j,h}(f),
\qquad B_h=W_h\mathcal A_h.
\tag{2}
$$

The source graph gives constants independent of $h$ and the seed dimension such that

$$
\|\mathcal A_h\|\le M_0,
\qquad \|T_K\mathcal A_h\|\le M_1.
\tag{3}
$$

Here $T_K$ is the actual radial time operator, equal to $ih\partial_E$ in the exact comparison energy representation on the retained outer momentum plateaux. All four histories remain in (2).

For a chosen unit seed one may divide its prepared vector by its scalar norm, which is bounded below. That operation is not a linear map on the entire seed space. Operator statements below use (2). A fixed linear Gram normalization $\mathcal A_h(\mathcal A_h^*\mathcal A_h)^{-1/2}$ is also allowed when desired: $\mathcal A_h$ is bounded below on the original seed space and the inverse Gram factor is uniformly bounded. No seed-dependent scalar normalization is silently used as an operator.

Use the exact coarea transform $\mathscr U_h$ of $K_h$, with zero extension outside the actual smooth annular momentum support. It retains the full child spectral measure, including its point spectrum. Write

$$
\beta_h=\mathscr U_h\mathcal A_h,
\qquad
\|\beta_h v\|_{L^2_E}\le M_0\|v\|,
\qquad
\|\partial_E\beta_h v\|_{L^2_E}\le\frac{M_1}{h}\|v\|.
\tag{4}
$$

The varying energy fibers have the common Hilbert-space realization from the coarea construction. No derivative of the child spectral measure is taken.

## Physical density and Carleson bound

The Hilbert-valued one-dimensional Sobolev estimate gives a simultaneous almost-everywhere operator bound

$$
\boxed{
\|\beta_h(E)\|^2\le\kappa_h^2,
\qquad \kappa_h^2:=\frac{2M_0M_1}{h}.
}
\tag{5}
$$

Apply the scalar estimate to each seed vector in a countable dense set and extend by continuity to obtain the common version in (5). Its constant does not involve the seed dimension.

Exact intertwining identifies the physical prepared spectral measure:

$$
B_h^*P_{H_h}(dE)B_h=\beta_h(E)^*\beta_h(E)\,dE.
\tag{6}
$$

Consequently every measurable set $J$ satisfies

$$
\boxed{
0\le B_h^*P_{H_h}(J)B_h
\le\min\{M_0^2,\kappa_h^2|J|\}\,1_{\mathscr B_h}.
}
\tag{7}
$$

This is a physical source-specific spectral Carleson bound. Every true parent eigenprojection is annihilated exactly because $\operatorname{Ran}W_h$ is absolutely continuous. The child point spectrum remains inside the comparison spectral representation; the strictly open outer momentum plateaux give (4) through its thresholds without a point-separation constant.

## Compressed physical inverse

For $z\notin\mathbb R$, put $R_h(z)=(H_h-z)^{-1}$. Then

$$
B_h^*R_h(z)B_h
=\mathcal A_h^*(K_h-z)^{-1}\mathcal A_h.
\tag{8}
$$

The imaginary part of (8) is controlled by (5), but the real part needs an additional argument. For seed vectors $v,w$, define

$$
g_{v,w}(E)=\langle\beta_h(E)v,\beta_h(E)w\rangle.
\tag{9}
$$

Equations (4)--(5) imply

$$
\begin{aligned}
\|g_{v,w}\|_2
&\le C M_0^{3/2}(M_1/h)^{1/2}\|v\|\|w\|,\\
\|g_{v,w}'\|_2
&\le C M_0^{1/2}(M_1/h)^{3/2}\|v\|\|w\|.
\end{aligned}
\tag{10}
$$

Splitting its Fourier transform at a variable frequency gives

$$
\|\widehat g_{v,w}\|_1
\le C\|g_{v,w}\|_2^{1/2}\|g_{v,w}'\|_2^{1/2}
\le\frac{CM_0M_1}{h}\|v\|\|w\|.
\tag{11}
$$

The Fourier multiplier of either Cauchy boundary kernel is a bounded half-line indicator. The same is true of its finite-height version, with an additional exponential factor of modulus at most one. Therefore

$$
\boxed{
\sup_{z\notin\mathbb R}
\|B_h^*R_h(z)B_h\|
\le\frac{CM_0M_1}{h}.
}
\tag{12}
$$

Both real boundary values exist in operator norm and are continuous. For example, (10) and the Fourier formula give the explicit vertical estimate

$$
\|B_h^*R_h(E\pm i\eta)B_h
-B_h^*R_h(E\pm i0)B_h\|
\le C M_0^{1/2}M_1^{3/2}h^{-3/2}\eta^{1/2}.
\tag{13}
$$

The analogous horizontal estimate has $|E-E'|^{1/2}$ in place of $\eta^{1/2}$. These are bounds for the actual prepared compression, including both signs and all real energies. They are not estimates of the full physical resolvent norm.

## One prepared observation

The same density controls a resolvent whose source is arbitrary. The spectral identity gives

$$
\begin{aligned}
\|B_h^*R_h(E+i\eta)\|^2
&=\|B_h^*R_h(E+i\eta)R_h(E-i\eta)B_h\|\\
&\le\kappa_h^2\int_{\mathbb R}
\frac{d\lambda}{(\lambda-E)^2+\eta^2}
=\frac{\pi\kappa_h^2}{|\eta|}.
\end{aligned}
\tag{14}
$$

Thus

$$
\boxed{
\|B_h^*R_h(E\pm i\eta)f\|
\le C(h\eta)^{-1/2}\|f\|,
\qquad \eta>0.
}
\tag{15}
$$

The constants hereafter absorb the fixed graph constants in (3). There is no assumption that $f$ is captured, spatially compact or in the channel range. Its point component is killed by the prepared observation, rather than estimated through a point-projection norm.

For the full unchanged completed source let

$$
\|\mathcal F_h^\sharp(t)\|\le Ch^6(1+t)^{-3},
\qquad
\widehat{\mathcal F}_T(E)
=\int_T^\infty e^{iEt/h}\mathcal F_h^\sharp(t)\,dt.
\tag{16}
$$

The norm may be taken on a fixed input column, or in the original source-map operator norm. All terminal, collar and time-gluing terms remain in $\mathcal F_h^\sharp$. In particular its noncompact terminal wave-operator term is not assigned an artificial support. Since $\|\widehat{\mathcal F}_T(E)\|\le Ch^6(1+T)^{-2}$, (15) gives

$$
\boxed{
\|B_h^*R_h(E\pm i\eta)\widehat{\mathcal F}_T(E)\|
\le Ch^{11/2}\eta^{-1/2}(1+T)^{-2}.
}
\tag{17}
$$

At $\eta=h^2$ this is $O(h^{9/2})=o(h^{13/3})$. More generally, $\eta/h^{7/3}\to\infty$ is sufficient for the same strict comparison. This is a uniform finite-height observation of the actual complete source.

## Mixed density and boundary

For any physical vector $f$, set

$$
\xi_f(E)=(\mathscr U_hW_h^*f)(E),
\qquad d_f(E)=\beta_h(E)^*\xi_f(E).
\tag{18}
$$

The exact mixed spectral measure is absolutely continuous and obeys

$$
B_h^*P_{H_h}(dE)f=d_f(E)\,dE,
\qquad
\|d_f\|_{L^2_E(\mathscr B_h)}\le\kappa_h\|f\|.
\tag{19}
$$

The Hilbert transform is bounded on Hilbert-valued $L^2$, and the Poisson maximal inequality applies to its norm. Writing the Cauchy transform as the Poisson extension of the Hilbert transform plus its Poisson imaginary part proves

$$
\boxed{
\left\|\sup_{\eta>0}
\|B_h^*R_h(E\pm i\eta)f\|_{\mathscr B_h}
\right\|_{L^2_E}
\le C h^{-1/2}\|f\|.
}
\tag{20}
$$

The boundary values exist almost everywhere and in $L^2_E$. This is a strong $L^2$ estimate with constants independent of the Hilbert-space dimension, rather than a weak-type estimate for arbitrary finite-variation measures.

In particular, for the actual comparison error $\delta_h$ with $\|\delta_h\|\le Ch^5$,

$$
\begin{aligned}
\left\|\sup_{\eta>0}
\|B_h^*R_h(E\pm i\eta)\delta_h\|
\right\|_{L^2_E}&\le Ch^{9/2},\\
B_h^*(R_h^-(E)-R_h^+(E))\delta_h
&=-2\pi i\,d_{\delta_h}(E),
\qquad \|d_{\delta_h}\|_2\le Ch^{9/2}.
\end{aligned}
\tag{21}
$$

No $T_KW_h^*\delta_h$ graph is used. The mixed return and jump of the same actual error are smaller than $h^{13/3}$ in this global $L^2_E$ norm. This alone is not a pointwise comparison on an $h$-width energy interval: Cauchy--Schwarz averaging there would lose a further $h^{-1/2}$.

For a source operator $D_h$ of norm $O(h^5)$, the same estimate is dimension independent as an operator from its input space into $L^2_E(\mathscr B_h)$. It does not assert a rank-free bound for the $L^2_E$ norm of the pointwise full matrix operator norm. The latter is a different quantity.

## Varying completed source

The actual energy-dependent source in (16) has a stronger direct real-boundary statement. For each fixed time $t$, apply (20) to $\mathcal F_h^\sharp(t)$, then retain its actual Fourier phase. Minkowski's inequality gives

$$
\begin{aligned}
&\left\|\sup_{\eta>0}
\|B_h^*R_h(E\pm i\eta)\widehat{\mathcal F}_T(E)\|
\right\|_{L^2_E}\\
&\qquad\le
\int_T^\infty
\left\|\sup_{\eta>0}
\|B_h^*R_h(E\pm i\eta)\mathcal F_h^\sharp(t)\|
\right\|_{L^2_E}\,dt\\
&\qquad\le Ch^{-1/2}\int_T^\infty
\|\mathcal F_h^\sharp(t)\|\,dt.
\end{aligned}
\tag{22}
$$

Here $|e^{iEt/h}|=1$, and the resolvent is applied to the complete physical source before any estimate. Consequently

$$
\boxed{
\left\|\sup_{\eta>0}
\|B_h^*R_h(E\pm i\eta)\widehat{\mathcal F}_T(E)\|
\right\|_{L^2_E}
\le Ch^{11/2}(1+T)^{-2}.
}
\tag{23}
$$

This holds for each fixed original source column. It also gives the corresponding operator bound into $L^2_E$ when the source-map norm is used in the time integral. An almost-everywhere maximal bound for a full matrix in operator norm is not inferred by interchanging its supremum over inputs with the energy integral.

The boundary in (23) exists both almost everywhere and strongly in $L^2_E$. To see this directly, the time integral of the fixed-source maximal functions belongs to $L^2_E$ by (22). It is finite almost everywhere and dominates the time-integrated Cauchy limits. Fubini and dominated convergence then give the stated limit. The same maximal argument permits an additional damping $e^{-\eta t/h}$ in the source transform, because $t\ge T\ge0$.

For $T=0$, let $0<\epsilon<2/3$ and restrict to an actual window of length $O(h)$. The set where the maximal response exceeds $h^{13/3+\epsilon}$ has measure

$$
\boxed{
|\mathcal Z_h|
\le Ch^{7/3-2\epsilon}=o(h).
}
\tag{24}
$$

The set is independent of spectral height and includes both boundary signs after taking a union. It may be intersected with the separately established full stationary normalizer set. Equation (24) controls the prepared observation of the same complete varying source; it does not identify that observation with the stationary incoming extractor.

## Time interpretation

The prepared observation has an explicit uniform physical smoothing estimate. By semiclassical Plancherel and (19),

$$
\begin{aligned}
\int_{\mathbb R}\|B_h^*e^{-itH_h/h}u\|^2\,dt
&=2\pi h\int_{\mathbb R}\|d_u(E)\|^2\,dE\\
&\le 2\pi h\kappa_h^2\|u\|^2
\le C\|u\|^2.
\end{aligned}
\tag{25}
$$

Extend $f_T(t)=\mathbf1_{t\ge T}\mathcal F_h^\sharp(t)$ by zero on the rest of the real line. With Fourier convention $\widehat f(E)=\int e^{iEt/h}f(t)dt$, define the damped advanced response by

$$
u_{-,\eta}(t)
=-\frac ih\int_t^\infty
e^{i(s-t)H_h/h}e^{-\eta(s-t)/h}f_T(s)\,ds.
\tag{26}
$$

Its Fourier transform is

$$
\widehat u_{-,\eta}(E)
=R_h(E-i\eta)\widehat{\mathcal F}_T(E).
\tag{27}
$$

The retarded formula has $+i/h$, integration from $-\infty$ to $t$, and $e^{-i(t-s)H_h/h}$; it gives $R_h(E+i\eta)\widehat{\mathcal F}_T(E)$. These signs correspond to solving $(H_h-ih\partial_t)u=f_T$ at zero damping.

For every source time $s$, restriction to its advanced or retarded half-line cannot increase the $L^2_t$ norm in (25), and the damping has modulus at most one. Minkowski therefore gives

$$
\|B_h^*u_{\pm,\eta}\|_{L^2_t}
\le\frac Ch\|f_T\|_{L^1_t\mathcal H}
\le Ch^5(1+T)^{-2}.
\tag{28}
$$

The same bound holds at zero damping, and dominated convergence in the fixed-source observation norm gives convergence there. Semiclassical Plancherel contributes the factor $\sqrt{2\pi h}$ and recovers

$$
\|B_h^*R_h(E\pm i\eta)\widehat{\mathcal F}_T(E)\|_{L^2_E}
\le Ch^{11/2}(1+T)^{-2}.
\tag{29}
$$

Thus the real-boundary estimate is also a direct physical Duhamel observation estimate. It uses only the complete $L^1_t$ source norm, retaining the cancellation responsible for its sixth-order grade.

## Exact dilation and boundary

The physical scaling is

$$
L=h^{-2/3},\qquad
H_h=L^{-1}U_LH_3U_L^*.
\tag{30}
$$

Let $\widetilde B_h=U_L^*B_h$. Equation (12) becomes the explicit growing-energy, growing-column estimate

$$
\boxed{
\sup_{\lambda\notin\mathbb R}
\|\widetilde B_h^*(H_3-\lambda)^{-1}\widetilde B_h\|
\le C L^{1/2}.
}
\tag{31}
$$

Indeed the scaled compression is $L$ times the unscaled compression and $h^{-1}=L^{3/2}$. Its unscaled prepared density is also bounded by $CL^{1/2}$, while the unscaled one-observation bound is $CL^{1/4}|\operatorname{Im}\lambda|^{-1/2}$. These statements follow from exact dilation of the prepared columns, not from a local weighted LAP on a growing unscaled window. The scaled child thresholds remain $L^{-1}\sigma_{\rm p}(H_2)$ and the parent poles remain $L^{-1}\sigma_{\rm p}(H_3)$; neither set needs a spacing assumption in this argument.

The observation throughout is $B_h^*=\mathcal A_h^*W_h^*$. It is not the original finite-section row $\Gamma_{2,h}(E)\mathcal C_-$. In particular, the estimates do not provide a lower bound for $A_{\rm orig}(E)\alpha_q(E)$ from the one-ended jump problem, and they do not prove that the original stationary detector is nonzero on the prepared channel. The new completed estimates are the prepared physical compression, arbitrary-source one-observation bound, full-source maximal real boundary, and their exact time interpretation. Converting them into the original incoming observation still requires the same-source stationary identification and its complete Cauchy normalization.
