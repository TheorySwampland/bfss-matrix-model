# Physical eigenstate momentum tail

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) was read in full. This note proves an all-order Cartesian derivative estimate for an actual BFSS eigenvector, and consequently rapid phase-space tails above any strict square-root-radius momentum scale. The estimate uses the actual nonnegative quartic potential and the linear Yukawa term. It does not require a finite oscillator expansion, a channel projection, or separate unweighted kinetic energy as a premise.

The normalization is the one in [weighted moment regularity](weighted-moment-regularity.md). For SU(3), the available physical radius moments are supplied by [zero accumulation exclusion](su3-zero-accumulation.md), equation (3). The result here concerns derivatives of the whole parent vector; transferring it through a particular channel map still requires that map's actual derivative and kernel bounds.

## Result

Fix a finite rank and an energy ceiling. Write the Cartesian Hamiltonian on the physical gauge-invariant space as

$$
H=-\frac12\Delta_X+V_4(X)+V_F(X),\qquad
V_4=\sum_{a=1}^{A}q_a(X)^2\ge0,
\qquad \|V_F(X)\|\le C\langle X\rangle.
\tag{PM1}
$$

Each real $q_a$ is a homogeneous quadratic commutator component, with its fixed normalization absorbed into $q_a$. The finite matrix $V_F$ is linear and Hermitian. Put $\rho=\langle X\rangle$ and suppose

$$
H\Psi=E\Psi,\qquad 0\le E\le E_{\max},\qquad
\Psi\in D(H),\qquad \rho^b\Psi\in L^2.
\tag{PM2}
$$

Here $b$ is any fixed real number for which the last premise holds. For every integer $m\ge0$,

$$
\boxed{
\sum_{|\nu|\le m}\|\rho^{b-|\nu|/2}\partial_X^\nu\Psi\|
\le C_{m,b,N,E_{\max}}\|\rho^b\Psi\|.
}
\tag{PM3}
$$

There are also the separate potential graph bounds, for every fixed $j\ge0$,

$$
\begin{aligned}
\sum_{|\nu|=j}\|\rho^{b-(j+1)/2}V_4^{1/2}\partial_X^\nu\Psi\|
&\le C_j\|\rho^b\Psi\|,\\
\sum_{|\nu|=j}\|\rho^{b-(j+2)/2}V_4\partial_X^\nu\Psi\|
&\le C_j\|\rho^b\Psi\|.
\end{aligned}
\tag{PM4}
$$

The derivatives are ordinary Cartesian derivatives of the full spinor, which need not themselves be gauge invariant. Equations (PM3)--(PM4) are weighted statements. They do not assert finite unweighted derivatives of every order from a fixed finite moment.

In particular every positive-energy SU(3) eigenvector has (PM3)--(PM4) for every $b<5/2$, with constants uniform on a fixed bounded positive-energy interval, by the cited parent moment result.

## Uniform local scale

Fix $X_0$ and let $r_0=\rho(X_0)$. Use the local coordinates

$$
X=X_0+r_0^{-1/2}y,
\qquad
\nu(y)=\Psi(X_0+r_0^{-1/2}y),
\qquad |y|<3.
\tag{PM5}
$$

The rescaled equation is

$$
\left(-\frac12\Delta_y+W(y)+B(y)\right)\nu
=\frac E{r_0}\nu,
\quad
W=\sum_a\widetilde q_a^2,
\quad
\widetilde q_a=r_0^{-1/2}q_a(X),
\quad B=r_0^{-1}V_F(X).
\tag{PM6}
$$

Although the values of $\widetilde q_a$ can be large, every positive-order derivative is bounded uniformly in $X_0$. Indeed

$$
\partial_y^\beta\widetilde q_a
=r_0^{-(1+|\beta|)/2}(\partial_X^\beta q_a)(X),
\quad
|\partial_Xq_a(X)|\le C\rho(X),
\quad
\partial_X^\beta q_a=0\quad(|\beta|>2).
\tag{PM7}
$$

Since $\rho(X)\asymp r_0$ in this fixed scaled ball, (PM7) proves the assertion. All derivatives of $B$ of any prescribed fixed order are uniformly bounded as well. Consequently

$$
W\ge0,
\qquad
|\partial_y^\beta W|\le C_\beta(1+\sqrt W)
\quad(|\beta|\ge1),
\qquad
\|\partial_y^\beta B\|\le C_\beta.
\tag{PM8}
$$

These inequalities retain the potentially large value of the quartic potential. An ordinary local elliptic estimate whose constant depends on $\sup W$ would not establish the uniform claim.

The physical eigen-equation is also an equation of Cartesian distributions before restricting its tests to gauge invariants. To see this, average an arbitrary compact smooth spinor test over the compact gauge group. The Hamiltonian is equivariant and $\Psi$ is invariant, so its pairing with the original test equals its pairing with the invariant average. This justifies using the local Cartesian balls in (PM5). Local elliptic regularity gives smoothness; all constants used below are proved separately and uniformly.

## Local graph estimate

Let $A_0=-\Delta_y/2+W$ and take a smooth compactly supported vector $v$ inside the scaled ball. Integration by parts gives the exact identity

$$
\|A_0v\|^2
=\frac14\|\Delta v\|^2+\|Wv\|^2
+\int W|\nabla v|^2
-\frac12\int (\Delta W)|v|^2.
\tag{PM9}
$$

The last term satisfies

$$
\left|\int(\Delta W)|v|^2\right|
\le \varepsilon\|Wv\|^2+C_\varepsilon\|v\|^2
\tag{PM10}
$$

by (PM8) and the scalar inequality $1+\sqrt W\le\varepsilon W^2+C_\varepsilon$. Therefore, uniformly in the potentially large constant part of $W$,

$$
\boxed{
\|D^2v\|+\|Wv\|+\|\sqrt W\nabla v\|
\le C(\|A_0v\|+\|v\|).
}
\tag{PM11}
$$

Here the ordinary Fourier identity for compactly supported $v$ controls all second derivatives by $\Delta v$. All integrations in (PM9) are over the same local chart, with $v$ extended by zero away from its compact support.

For a local solution (PM6), the cutoff energy identity and boundedness of $B$ and $E/r_0$ first imply

$$
\|\nabla\nu\|_{B_2}+\|\sqrt W\nu\|_{B_2}
\le C\|\nu\|_{B_{5/2}}.
\tag{PM12}
$$

For example, apply the equation to $\chi^2\nu$, retain $W\ge0$, and keep the exact $|\nabla\chi|^2$ term. There is no use of a nonnegative Yukawa term. Applying (PM11) to a further cutoff of $\nu$, with its first-order cutoff commutator bounded by (PM12), gives the order-two estimate.

More generally, nested cutoffs inside $B_3$ yield, for each fixed $m\ge2$,

$$
\begin{aligned}
&\sum_{|\beta|\le m}\|\partial_y^\beta\nu\|_{B_1}
+\sum_{|\beta|\le m-1}\|\sqrt W\partial_y^\beta\nu\|_{B_1}\\
&\hspace{22mm}
+\sum_{|\beta|\le m-2}\|W\partial_y^\beta\nu\|_{B_1}
\le C_m\|\nu\|_{B_3}.
\end{aligned}
\tag{PM13}
$$

For completeness, suppose the estimate is known through derivative order $m$. Apply (PM11) to a cutoff of $\partial_y^\alpha\nu$, $|\alpha|=m-1$, and differentiate (PM6). The potential commutator is the finite sum

$$
[A_0,\partial_y^\alpha]\nu
=-\sum_{0<\beta\le\alpha}{\alpha\choose\beta}
(\partial_y^\beta W)\partial_y^{\alpha-\beta}\nu.
\tag{PM14}
$$

Every term is bounded by a previously controlled ordinary derivative or $\sqrt W$ times a derivative of order at most $m-2$. The derivatives of $B\nu$ have only bounded coefficients. The cutoff commutator uses at most $m$ derivatives of $\nu$, already controlled on a slightly larger ball. Equation (PM11) then supplies derivatives through order $m+1$, $\sqrt W$ times order $m$, and $W$ times order $m-1$. A finite nested-radius induction proves (PM13). The number of cutoffs and constants depend on $m$, which is fixed; they do not depend on $X_0$.

## Annular summation

Let $\mathcal A_R=\{R\le\rho\le2R\}$, $R\ge2$, and choose a fixed larger annulus $\widetilde{\mathcal A}_R$. Cover $\mathcal A_R$ by balls of radius comparable to $R^{-1/2}$ whose triple enlargements have bounded overlap and lie in $\widetilde{\mathcal A}_R$. Such a cover has an overlap bound depending only on the Cartesian dimension. Scaling (PM13) back to $X$ and summing the squared local estimates gives

$$
\|\partial_X^\nu\Psi\|_{\mathcal A_R}
\le C_\nu R^{|\nu|/2}\|\Psi\|_{\widetilde{\mathcal A}_R}.
\tag{PM15}
$$

The same calculation gives

$$
\begin{aligned}
\|V_4^{1/2}\partial_X^\nu\Psi\|_{\mathcal A_R}
&\le C_\nu R^{(|\nu|+1)/2}\|\Psi\|_{\widetilde{\mathcal A}_R},\\
\|V_4\partial_X^\nu\Psi\|_{\mathcal A_R}
&\le C_\nu R^{(|\nu|+2)/2}\|\Psi\|_{\widetilde{\mathcal A}_R}.
\end{aligned}
\tag{PM16}
$$

The scaling Jacobian is identical on both sides of each local $L^2$ estimate. It produces no extra radius power. Multiply the squared inequalities by the indicated powers of $R$, sum over dyadic annuli, and include one compact ball. Finite overlap proves (PM3)--(PM4).

## Actual high momentum tail

Choose $\vartheta\in C_c^\infty(\mathbb R^{9(N^2-1)})$ equal to one near zero, and smooth annular multipliers $\eta_R$ with $|\partial^\beta\eta_R|\le C_\beta R^{-|\beta|}$. Their supports lie in $\mathcal A_R$. Fix

$$
L_R=R^{1/2+\epsilon},\qquad \epsilon>0,
\qquad p_X=-i\nabla_X.
\tag{PM17}
$$

The elementary Fourier multiplier inequality and (PM15) give, for every fixed $m$,

$$
\boxed{
\|(1-\vartheta(p_X/L_R))\eta_R\Psi\|
\le C_m R^{-m\epsilon}\|\Psi\|_{\widetilde{\mathcal A}_R}.
}
\tag{PM18}
$$

All derivatives of the literal annular multiplier are included by the product rule. The conclusion concerns the whole physical eigenvector, with no fast-band restriction.

The nonlocal output also has a controlled position weight. For every fixed real $t\ge0$,

$$
\|\rho^t(1-\vartheta(p_X/L_R))\eta_R\Psi\|
\le C_{m,t}R^{t-m\epsilon}\|\Psi\|_{\widetilde{\mathcal A}_R}.
\tag{PM19}
$$

For integer $t$, commute coordinate monomials through the Fourier multiplier. A positive-order momentum derivative of its symbol is supported where $|p_X|\asymp L_R$, has its displayed inverse power of $L_R$, and still admits an arbitrary $L_R^{-m}|p_X|^m$ factor. The derivatives of $X^\alpha\eta_R\Psi$ are bounded by $C R^{|\alpha|+m/2}\|\Psi\|_{\widetilde{\mathcal A}_R}$. This proves (PM19) for integer weights. Weighted $L^2$ interpolation proves the intermediate real weights. No literal spatial support is assigned to the Fourier output.

One may instead retain an outer annular cutoff. Let $\eta_R^{\rm in}$ be an enlarged smooth annular multiplier equal to one near $\operatorname{supp}\eta_R$, and define the locally finite phase-space remainder

$$
\mathcal T_{R_0,\epsilon}\Psi
=\sum_{\substack{R\ge R_0\\ R\ {\rm dyadic}}}
\eta_R(1-\vartheta(p_X/L_R))\eta_R^{\rm in}\Psi.
\tag{PM20}
$$

For any fixed $s\ge0$ and $M\ge0$, (PM18), bounded overlap on the output, and (PM2) imply

$$
\boxed{
\|\rho^s\mathcal T_{R_0,\epsilon}\Psi\|
\le C_{s,M,b,\epsilon}R_0^{-M}\|\rho^b\Psi\|.
}
\tag{PM21}
$$

Choose $m$ so that $m\epsilon\ge s+M-b$ and sum the squared estimates. The inner cutoff's larger annuli also have bounded overlap. This is a genuine high-momentum tail estimate for a specified physical phase-space operator, not a claim that a globally high Fourier frequency alone has rapid spatial decay.

## Use and limitation

The ground physical construction has an internal center momentum scale $\Lambda=m^\beta$ with $\beta>1/2$. Equations (PM18)--(PM21) supply the parent regularity needed to pay arbitrary fixed powers beyond such a scale, provided the actual extraction, coordinate change and positive Gram transport the corresponding derivatives with their stated bounds. The separate termwise transport is essential: $p_X$ cannot simply be identified with a channel covariable after a nonlocal map.

The positive-window construction's internal scale can be exactly $m^{1/2}$. The present estimate gives no rapid tail at that endpoint. Even the normalized fast Gaussian has transverse momentum of order $m^{1/2}$, so a strict margin in (PM17) is necessary for the whole-parent statement. A sharper result for a slow extracted covariable must use its actual charge or projection structure.

Finally, an aggregate source estimate in a high negative Sobolev norm cannot be upgraded merely by quoting (PM3). If a source of differential order $J$ is inverted only by a second-order equation, interpolation against the derivative ladder loses approximately $(J-2)/2$ radius powers. Actual termwise inverse-radius coefficients or a first-order charge identity are needed to avoid that loss. Equations (PM3)--(PM21) supply a physical regularity input for those arguments; they do not exclude parent eigenvectors or prove channel completeness. These deductions await independent review.
