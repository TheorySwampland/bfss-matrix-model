# Polynomial-time core quasimode

Date: 2026-10-14. Batch: 033. Status: a new quantitative actual-Hamiltonian construction, pending independent review. In the ordinary type $(6,6,6,0)$ and negative canonical conjugation sign, it improves the previous diagonal $o(h)$ core residual to $O(h^{1+\epsilon})$ for every fixed $0<\epsilon<1/8$, along a sequence with scaled energy exactly one. It produces compactly supported quasimodes, not eigenstates.

The unit [ENTRY](../ENTRY.md) was read in full. The inputs are the complete ambient principal-orbit linearization in [orbit stability](high-energy-orbit-stability.md), the actual [negative-sign stabilizer seed](extremal-angular-selection.md#core-sign), and the spectral-center selection in [stationary observation](stationary-high-energy-observation.md). No nonlinear stability premise is used. The polynomial time obtained here is much shorter than any proposed all-time confinement statement.

Batch 034 continuation: the [mixed-polarization instability](nonlinear-mixed-polarization.md) shows that the underlying classical orbit is nonlinearly unstable. This does not alter the construction below, which uses complete linearized flow bounds and a finite Hermite remainder on its stated time window, without assuming nonlinear stability.

Batch 035 continuation: [averaged cubic core](averaged-cubic-core.md) gives all 45 physical normal-slice modes, explicit periodic frames and removable averaged cubic data. It identifies the remaining equivariant quantum construction for a possible $O(h^{4/3})$ residual; the actual theorem below remains the proved rate.

The batch-036 [squeezed quantum core](squeezed-quantum-core.md) gives a different finite-order construction with scaled residual $O(h^{4/3})$ and bounded original-energy error in the same sector. It uses the full normal slice and cubic cancellation without assuming nonlinear stability or extending the time scale of the construction below. Its new graph transfer awaits independent review.

## Result

Let

$$
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F,
\qquad E=h^{-4/3}.
\tag{1}
$$

For every fixed $0<\epsilon<1/8$, there are $h_j\downarrow0$ and normalized smooth physical vectors $u_j$ in the fixed type and sign above, supported in one fixed compact configuration set, such that

$$
\boxed{\|(P_{h_j}-1)u_j\|\le C_\epsilon h_j^{1+\epsilon}.}
\tag{2}
$$

Their construction uses quantum propagation for core times $|t|\le h^{-\epsilon}$ near the group saturation of the principal breathing orbit. The support cutoff is taken outside the entire orbit. The original-energy residual is

$$
\|(H_3-E_j)\widetilde u_j\|
\le C_\epsilon E_j^{1/4-3\epsilon/4}.
\tag{3}
$$

This upper bound still grows with energy. For example $\epsilon=1/16$ gives scaled residual $O(h^{17/16})$ and original residual $O(E^{13/64})$. The conclusion must not be called an approximate eigenvalue with vanishing absolute error at the original energy scale.

## Ambient linear propagation

Choose the energy-one principal SU(2) orbit $z(t)=(x(t),\xi(t))$ with $x_i=q(t)T_i$ and turning amplitude $3^{-1/4}$. The prior Hessian calculation decomposes its full ambient bosonic variational equation into scalar equations with coefficients $0,2,6,12$ in

$$
\ddot y+\lambda q(t)^2y=0.
$$

This statement includes the longitudinal $\lambda=2$ blocks before Gauss restriction. It is therefore available for an ambient coherent packet, prior to physical projection. Every full-period block has multiplier one and a nilpotent part of square zero. If $F(t)$ is the complete symplectic fundamental matrix, periodicity of the coefficients gives

$$
\|F(t)\|+\|F(t)^{-1}\|
\le C(1+|t|),\qquad t\in\mathbb R.
\tag{4}
$$

Indeed write $t=nP+\tau$ with bounded $\tau$, and use $(I+N)^n=I+nN$ in each block. This uses the already computed actual monodromy, not an assumption of bounded linear motion. Compact gauge and rotation actions preserve (4) uniformly over the orbit saturation.

## Projected Gaussian

The ambient configuration dimension is $72$. At a nonzero turning point $x_0$, the connected stabilizer of the effective $G=\mathrm{SU}(3)\times\mathrm{Spin}(9)$ action is the diagonal Spin(3) times Spin(6), of dimension $18$. Since $\dim G=44$, the configuration orbit has dimension

$$
d=26.
\tag{5}
$$

Let $\xi_-$ be a unit negative-sign fermion vector in the stabilizer type $\mathbf1\boxtimes V_{(6,6,6)}$ constructed in the core-sign note. This type occurs in the restriction of $\lambda_0=(6,6,6,0)$. Define the unit ambient Gaussian

$$
\psi_h(x)=(\pi h)^{-18}
\exp[-|x-x_0|^2/(2h)]\,\xi_-.
\tag{6}
$$

Let $\Pi$ be the exact orthogonal projection onto gauge invariants of ordinary type $\lambda_0$ and conjugation sign minus. Canonical conjugation fixes $x_0$, so the sign projection already fixes (6). The other factors of $\Pi$ are compact-group averages. Their Gaussian overlap gives

$$
\|\Pi\psi_h\|^2=c_*h^{13}(1+O(\sqrt h)),
\qquad c_*>0.
\tag{7}
$$

To see both the power and positivity, write the norm squared as $\langle\psi_h,\Pi\psi_h\rangle$. The integrand is the fixed representation coefficient times $\exp[-|gx_0-x_0|^2/(4h)]$. Its stationary set is exactly the stabilizer. The normal Hessian is the positive orbit metric, giving $h^{d/2}$. Integrating the representation coefficient over the stabilizer gives a positive multiple of the squared projection of $\xi_-$ onto the stated common stabilizer type. This is nonzero by construction. The inherited finite central quotient only changes $c_*$.

Normalize

$$
v_h=\Pi\psi_h/\|\Pi\psi_h\|.
\tag{8}
$$

The denominator is allowed to shrink here because the propagation accuracy below is explicitly chosen to compensate its size. No unquantified projection is used.

The same local Gaussian integration, with finitely many derivatives, represents $v_h$ on a fixed normal slice as a Gaussian of width $\sqrt h$ times a smooth equivariant orbit coefficient and its asymptotic corrections. Tangential semiclassical derivatives are $O(h)$ and normal ones are $O(\sqrt h)$. Since $V_4=1$ on the orbit, this gives

$$
\|(P_h-1)v_h\|\le C\sqrt h,
\qquad \|P_h^kv_h\|\le C_k.
\tag{9}
$$

One cannot obtain (9) merely by dividing the unprojected energy estimate by the small norm in (7); the normal-slice estimate is essential. All these vectors are Schwartz and in the actual operator domain.

## Polynomial Hermite expansion

Translate and modulate along $z(t)$, include its classical action, rescale transverse variables by $\sqrt h$, and apply the metaplectic propagator of the actual quadratic Taylor Hamiltonian. Also include the finite-dimensional fermion transport generated by $V_F(x(t))$. These transformations are unitary before projection.

In this interaction representation the remaining equation is exactly

$$
i\partial_t a(t)
=\bigl[\sqrt h\,R_3(t)+hR_4(t)\bigr]a(t).
\tag{10}
$$

Here $R_3$ is a matrix polynomial in the unit-scale position and momentum operators of degree at most three; it includes the linear fermion variation. The operator $R_4$ is a scalar polynomial of degree four. There is no omitted higher Taylor remainder: $V_4$ is quartic and $V_F$ is linear. The metaplectic covariance and (4) bound their coefficients by

$$
|\operatorname{coeff}R_3(t)|\le C(1+|t|)^3,
\qquad
|\operatorname{coeff}R_4(t)|\le C(1+|t|)^4.
\tag{11}
$$

Conjugation by the finite fermion transport does not increase these operator-matrix norms. On this orbit it can also be written as the exponential of one fixed matrix times $\int_0^tq(s)\,ds$, but its periodicity is not required for the bounds.

Let $a_0$ be the standard Gaussian times $\xi_-$ and set $a_{-1}=0$. Recursively solve

$$
i\dot a_j=R_3a_{j-1}+R_4a_{j-2},
\qquad a_j(0)=0\quad(j\ge1).
\tag{12}
$$

Each $a_j$ is a finite Hermite combination of degree at most $3j$. Polynomial operator action and one time integration give, in every fixed Hermite graph norm,

$$
\|a_j(t)\|_m\le C_{j,m}(1+|t|)^{4j}.
\tag{13}
$$

For the quartic term the time exponent is $4(j-2)+5\le4j$, so the same induction covers both terms of (12). All constants are finite for each chosen order; convergence of an infinite series is not asserted.

Reconstruct the finite sum $\sum_{j=0}^J h^{j/2}a_j(t)$ in physical coordinates and call it $\psi_h^{[J]}(t)$. Its initial vector is exactly (6). Integrating its residual gives

$$
\frac1h\int_{-T}^T
\|(ih\partial_t-P_h)\psi_h^{[J]}(t)\|\,dt
\le C_J\bigl[\sqrt h(1+T)^4\bigr]^{J+1}
\tag{14}
$$

when $\sqrt h(1+T)\le1$. The last quartic residual is smaller than the displayed bound by a factor bounded by $\sqrt h(1+T)$. Formula (14) follows from the finite recurrence and does not invoke an unproved long-time Gaussian approximation.

The estimate also holds after a fixed number of $P_h$ factors. After the moving transformations, these factors are polynomial operators whose coefficients contain nonnegative powers of $\sqrt h(1+T)$ and bounded orbit coefficients. They therefore cost only finite Hermite graph norms in (13), not an additional negative power of $h$.

Project the approximate equation by $\Pi$ and divide by (7). The physical Hamiltonian commutes with this exact projection. Duhamel's formula using only the actual physical unitary group yields

$$
\left\|P_h^k\left[
e^{-itP_h/h}v_h
-\frac{\Pi\psi_h^{[J]}(t)}{\|\Pi\psi_h\|}
\right]\right\|
\le C_{J,k}h^{-13/2}
\bigl[\sqrt h(1+T)^4\bigr]^{J+1}.
\tag{15}
$$

This argument does not require an unprojected self-adjoint realization to propagate the trial packet: only the projected residual and the specified physical group enter Duhamel's formula.

For $T=h^{-\epsilon}$ with $\epsilon<1/8$, the bracket is $O(h^{1/2-4\epsilon})$. For every desired finite accuracy $h^M$, choose $J$ with

$$
(J+1)(1/2-4\epsilon)-13/2>M.
\tag{16}
$$

This compensates the complete group-projection loss. The bound (15) is then $O(h^M)$ throughout the polynomial interval.

Each reconstructed finite Hermite packet has spatial width at most $C\sqrt h(1+T)$ about the compact orbit. Its tail outside a fixed larger compact set is bounded by a polynomial times $\exp[-c/(h(1+T)^2)]$. A gauge-and-rotation invariant cutoff commutes with $\Pi$, so division by the polynomial normalization does not change this superalgebraic tail. Equations (15)–(16) therefore give arbitrary-power exterior tails for the exact physical evolution, in both $L^2$ and fixed local kinetic graph norms. The latter also follow by local IMS from the $k=0,1$ graph bounds and the bounded fermion potential on the cutoff annulus.

This derivation is in the Gaussian propagation framework discussed by [Combescure and Robert, *Semiclassical spreading of quantum wave packets and applications near unstable fixed points of the classical flow*](https://doi.org/10.3233/ASY-1997-14405). The polynomial time and the physical-projection loss here follow from the explicit recurrence (10)–(16), rather than importing a theorem for a globally subquadratic Hamiltonian into the quartic BFSS problem.

## Spectral-center selection

Fix a nonzero $\chi\in C_c^\infty((-1,1))$ and set

$$
w_h(e)=\int\chi(t/T)e^{ite/h}e^{-itP_h/h}v_h\,dt,
\qquad T=h^{-\epsilon}.
\tag{17}
$$

The exact Plancherel identities from the prior construction are now uniform:

$$
\begin{aligned}
\int\|w_h(e)\|^2\,de&=2\pi hT\|\chi\|_2^2,\\
\int\|(P_h-e)w_h(e)\|^2\,de
&=2\pi h^3T^{-1}\|\chi'\|_2^2.
\end{aligned}
\tag{18}
$$

Equation (9) and the Schwartz decay of the averaging Fourier transform show that all but $o(hT)$ of the first integral lies in

$$
I_h=(1-h^{1/4},1+h^{1/4}).
\tag{19}
$$

For example, the seed spectral mass outside the concentric interval of half this width is $O(h^{1/2})$ by (9). The remaining Fourier tail has argument of order $Th^{-3/4}\to\infty$.

Take a fixed compact configuration cutoff $\rho$ equal to one around the complete orbit, and include the exterior and annular kinetic tails needed for $[P_h,\rho]$ in the same Plancherel selection. Their time-integrated squared norms are $O(h^M)hT$ for every fixed $M$ by (15). Selecting the sum of the squared residual weighted by $(T/h)^2$ and these tails weighted by $h^{-4}$ gives an $e_h\in I_h$ with nonzero average and normalized vector $\widehat u_h$ satisfying

$$
\|(P_h-e_h)\widehat u_h\|\le C_\chi h/T,
\qquad
\|(1-\rho)\widehat u_h\|
+\|h\nabla\widehat u_h\|_{\operatorname{supp}\nabla\rho}
\le Ch^2.
\tag{20}
$$

A slightly wider exterior cutoff is included to control the norm before applying $\rho$. This selection does not divide by an unproved pointwise lower bound on $\|w_h(e)\|$. The weighted integral bound and the positive mass in (19) supply the required center.

After multiplying by $\rho$ and normalizing, the residual changes by at most $O(h^3)$, because

$$
[P_h,\rho]=-h^2\nabla\rho\cdot\nabla
-\frac{h^2}{2}\Delta\rho.
$$

All cutoffs are gauge, rotation and conjugation invariant. Thus the compact vector keeps the exact type and negative sign and has residual $O(h^{1+\epsilon})$ at $e_h$.

Finally, the exact dilation $x=e_h^{1/4}y$ replaces $h$ by $\widetilde h=he_h^{-3/4}$ and the energy by one. Since $e_h=1+O(h^{1/4})$, the residual and compact support bounds are unchanged up to constants. Choosing a decreasing subsequence of $\widetilde h$ proves (2).

## Stationary consequence

For any uniformly bounded detector supported outside that fixed compact core, (2) rules out a stationary mass estimate with residual coefficient $o(h^{-1-\epsilon})$. Thus the prior qualitative failure of a uniform $h^{-1}$ estimate now has a definite power improvement. This remains an obstruction on unrestricted physical test vectors, not on the exact Hermitian matching kernel.

The construction also supplies a definite window in [narrow-window core conormal control](narrow-window-core-conormal.md). Choose

$$
w_h=h^{1+\epsilon/2}.
\tag{21}
$$

Then $\delta_h/w_h=O(h^{\epsilon/2})\to0$ and $w_h/h^2=h^{-1+\epsilon/2}\to\infty$. The smooth retained core vector has norm tending to one, matching defect $O(h^{1+\epsilon})$, and complete conormal smaller than every power of $h$. Its original spectral window has halfwidth $E^{1/4-3\epsilon/8}$. Exact conormal vanishing or a global eigenstate still does not follow.

The exponent $1/8$ is the limit of this particular finite Hermite bookkeeping, coming from $\sqrt hT^4$. It is not asserted optimal. Nonlinear normal forms might extend it, but such an extension would need to control all relevant modes and their quantum propagation. The present result already retains every ambient bosonic mode and the actual fermion term, while making no nonlinear stability claim.
