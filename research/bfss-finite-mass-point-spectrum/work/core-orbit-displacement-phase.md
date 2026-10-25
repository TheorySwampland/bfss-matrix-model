# Actual orbit displacement in the interacting phase

Batch-93 update: the [invariant-moment theorem](core-thermal-invariant-moment.md#joint-physical-heat-at-the-unchanged-time) combines the same scalar displacement with actual clipped mixedness in one moment estimate. The [minimum-inertia phase floor](core-minimum-inertia-phase-floor.md) proves that the complete resulting comparison still has a positive extensive floor on one explicit large-radius patch for every fixed time and oscillator parameter. That limitation concerns the least-inertia scalar family, not the exact gauge integral or full inertia spectrum.

## Result and scope

The bosonic displacement and the thermal color character can be estimated in the same gauge integral. The resulting coefficient depends on the actual orbit inertia. Its Haar integral has an explicit large-rank rate at every positive coefficient, including the regime beyond the earlier moment estimate. This gives a configuration-dependent correction to the complete scalar and fermion phase, without changing the Yukawa time or spending another kinetic share.

The estimate also applies to the actual embedded Gaussian well with its spectator block. A finite stabilizer correction is retained explicitly. An anchored version remains valid throughout a tube of fixed Cartesian width about that orbit, even though the smallest nonzero inertia eigenvalue of nearby irreducible tuples can approach zero. No orbit reach assumption or derivative of the nearest-point map is needed for this phase comparison.

A second joint bound uses the same batch's total thermal mixedness. Hölder in the gauge variable combines its concentration estimate with the displacement rate, retaining both contributions without a matrix operator-norm cap or a change in thermal time.

The complete spatial integral and the finite patch sum remain. The result is a strict improvement on regions with suitable geometry; it is not a capacity below $256$. In particular no uniform inertia bound is inferred from the scalar radius and quartic constraints. These batch-92 derivations await independent review.

## The same interacting gauge integral

Use $d=N^2-1$, $h=d^{-1}$, $n=9d$, and the genuine full-Fock physical Dirichlet operator $L_D=-h^2\Delta_D^D+2U+2\Phi$. At native time $\beta=t/h$ and harmonic parameter $\ell=2t\omega\ge0$, put

$$
\begin{gathered}
q_{t,\ell}=\frac{\ell}{4th\sinh\ell},\qquad
H_{t,\ell}(r)=\frac{\ell(\ell-2\tanh(\ell/2))}{4t}r^2,\\
k_{t,\ell}=\left(\frac{\ell}{4\pi th\sinh\ell}\right)^{9d/2},\qquad
Z_F(y,t)=\operatorname{Tr}e^{-2t\Phi(y)/h},\qquad
\rho_y=Z_F(y,t)^{-1}e^{-2t\Phi(y)/h}.
\end{gathered}
\tag{1}
$$

The definitions at $\ell=0$ use their continuous limits. The accepted physical Golden--Thompson and scalar Mehler comparison gives

$$
\begin{aligned}
\operatorname{Tr}_{\rm ph}e^{-tL_D/h}
&\le k_{t,\ell}\int_D
e^{[H_{t,\ell}(|y|)-2tU(y)]/h}Z_F(y,t)\,\mathcal G_{t,\ell}(y)\,dy,\\
\mathcal G_{t,\ell}(y)
&=\int_{U(N)}e^{-q_{t,\ell}|y-gy|^2}
\left|\operatorname{Tr}(\rho_yU_g)\right|\,dg.
\end{aligned}
\tag{2}
$$

The original gauge action factors through $PU(N)$, so $U(N)$ and $SU(N)$ averages agree. All fermion parities and rotation types remain. Equation (2) takes the absolute value only after writing the scalar kernel and the actual thermal trace in one integral. For a proper constant color cut, first enlarge the physical form domain to the full Fock domain, as in [the thermal-character comparison](core-thermal-gauge-character.md#physical-heat-before-hölder). No Gaussian assertion about a compressed exponential is made.

Let $K_y$ be the actual Majorana covariance, and choose any measurable $a_y$ with $0\le a_y\le1-\|K_y\|^2$. The preceding Clifford attenuation argument supplies

$$
\left|\operatorname{Tr}(\rho_yU_g)\right|
\le e^{-2a_y(N^2-|\operatorname{Tr}g|^2)}.
\tag{3}
$$

For example $a_y=\operatorname{sech}^2(t\sqrt{d/N}\,\|A_y\|)$ uses the actual field norm. Other pointwise character bounds can replace (3) in (2); they must be combined with displacement before the Haar integral is estimated.

## Actual inertia and its commutant

On the complete complex matrix space let

$$
\Lambda_y=\sum_i\operatorname{ad}_{y_i}^*\operatorname{ad}_{y_i},\qquad
\mathcal A_y=\{y_i\}',\qquad
E_y=E_{\mathcal A_y}.
\tag{4}
$$

Here $E_y$ is Hilbert--Schmidt orthogonal projection onto the complete matrix commutant. If $\lambda_y>0$ is any lower bound on $\Lambda_y$ on $\mathcal A_y^\perp$, then every unitary $g$ satisfies

$$
\boxed{
|y-gy|^2=\sum_i\|[g,y_i]\|_{\rm HS}^2
\ge\lambda_y\|g-E_yg\|_{\rm HS}^2
=\lambda_y\left(N-\|E_yg\|_{\rm HS}^2\right).
}
\tag{5}
$$

This is a global chord estimate, not a local linearization of the orbit. It is the same complex-matrix extension used in [the quantitative well geometry](core-well-inverse-inertia.md#global-orbit-reach).

For an irreducible tuple $\mathcal A_y=\mathbb CI$, the projected norm is $|\operatorname{Tr}g|^2/N$. Thus the bosonic and fermionic exponents in (2) combine directly:

$$
\boxed{
\mathcal G_{t,\ell}(y)\le J_N(\gamma_y),\qquad
\gamma_y=2a_y+b_y,\qquad
b_y=\frac{q_{t,\ell}\lambda_y}{N}
=\frac{\ell d\lambda_y}{4tN\sinh\ell},
}
\tag{6}
$$

where

$$
J_N(\gamma)=\int_{U(N)}
e^{-\gamma(N^2-|\operatorname{Tr}g|^2)}\,dg,
\qquad \gamma\ge0.
\tag{7}
$$

There is one Haar integral in (6). It is not the product of separately averaged thermal and orbital factors. If $N\lambda_y$ has a positive limit, $b_y$ is extensive at fixed native time. Under scaling $y\mapsto ry$, inertia scales by $r^2$, while the field covariance and quartic phase keep their actual respective scaling.

## A finite-rank Haar formula and bound

Write $I_j$ for the modified Bessel function. A two-dimensional Gaussian integral followed by the Weyl formula gives the exact identity, for $\gamma>0$,

$$
\boxed{
J_N(\gamma)=e^{-\gamma N^2}\frac{N^2}{2\gamma}
\int_0^\infty s\,e^{-N^2s^2/(4\gamma)}
\det[I_{j-k}(Ns)]_{j,k=1}^N\,ds.
}
\tag{8}
$$

Indeed the Gaussian integral represents $e^{\gamma|\operatorname{Tr}g|^2}$; its phase is absorbed by the central invariance of Haar measure. Expanding the two Vandermonde determinants and integrating each eigenangle gives the displayed Bessel determinant. The same normalization appears in [Okuyama, *Wilson loops in unitary matrix models at finite N*, equations (2.3)--(2.4) and (7.3)](https://arxiv.org/pdf/1705.06542).

An entirely elementary upper bound is also useful. Set $p_N=N(N-1)/2$ and

$$
M(\gamma)=\max_{0\le x\le4}xe^{-\gamma x}
=\begin{cases}4e^{-4\gamma},&0\le\gamma\le1/4,\\
(e\gamma)^{-1},&\gamma\ge1/4.
\end{cases}
\tag{9}
$$

The moment bound $\int|\operatorname{Tr}g|^{2m}dg\le m!$ and the Weyl density yield

$$
\boxed{
J_N(\gamma)\le
\min\left\{1,\quad
\inf_{0\le b\le\gamma,\ b<1}\frac{e^{-bN^2}}{1-b},\quad
\frac{M(\gamma)^{p_N}}{N!}\right\}.
}
\tag{10}
$$

For the last term put $x_{ij}=|e^{i\theta_i}-e^{i\theta_j}|^2$; then $\sum_{i<j}x_{ij}=N^2-|\operatorname{Tr}g|^2$, and the Weyl integrand is $\prod_{i<j}x_{ij}e^{-\gamma x_{ij}}$. Equation (10) therefore gives a finite-rank gain for all sufficiently large coefficients without any asymptotic premise. The exact formula (8) is available when that elementary bound is too coarse.

## The full Haar rate

The normalized logarithm of (7) has the explicit limit

$$
\boxed{
-\frac1{N^2}\log J_N(\gamma)\longrightarrow\mathscr I(\gamma)
=\begin{cases}
\gamma,&0\le\gamma\le1,\\[2pt]
\gamma-\dfrac{s_\gamma}{2}+\dfrac12\log s_\gamma+\dfrac12,
&\gamma>1,
\end{cases}
\quad s_\gamma=\gamma+\sqrt{\gamma(\gamma-1)}.
}
\tag{11}
$$

This is the real positive-coupling double-trace unitary integral. The cited primary paper, equations (2.7) and (7.6)--(7.8), gives the corresponding free energy. The following variational argument also establishes the limit needed here, including the transition point and compact-uniform use inside a spatial integral.

For a probability measure $\mu$ on the unit circle write $m_1(\mu)=\int e^{i\theta}d\mu(\theta)$ and $\mathcal E(\mu)=\iint\log|e^{i\theta}-e^{i\phi}|\,d\mu(\theta)d\mu(\phi)$. The normalized Weyl formula implies

$$
\lim_{N\to\infty}\frac1{N^2}
\log\int e^{\gamma|\operatorname{Tr}g|^2}dg
=\sup_\mu\{\gamma|m_1(\mu)|^2+\mathcal E(\mu)\}.
\tag{12}
$$

Here is a direct justification of the variational passage. For the upper bound replace the logarithmic kernel by its truncation from below at $-M$. The empirical double integral differs from the off-diagonal sum by $M/N$, and compactness of probability measures bounds the integral by its supremum times a factor whose logarithm is $o(N^2)$. Decrease the continuous truncated kernels to the logarithmic kernel after taking a subsequence of maximizing measures; upper semicontinuity gives the required supremum. For the lower bound first use a smooth positive density with finite energy. Put eigenangles in disjoint small boxes around its quantiles. Their logarithmic energy converges to $\mathcal E(\mu)$, whereas the logarithm of the product box volume and the $N!$ normalization is only $O(N\log N)$. Smooth approximation, or Poisson convolution on the circle, recovers every finite-energy measure. The uniform density has energy zero, fixing the normalization in (12).

To evaluate the supremum, use

$$
\gamma|m|^2=\sup_{z\in\mathbb C}
\left\{\operatorname{Re}(\overline z m)-\frac{|z|^2}{4\gamma}\right\}.
\tag{13}
$$

Rotation of $\mu$ reduces $z$ to a real $s\ge0$. The single-trace variational value is

$$
F(s):=\sup_\mu\{s\operatorname{Re}m_1(\mu)+\mathcal E(\mu)\}
=\begin{cases}s^2/4,&0\le s\le1,\\
s-\frac12\log s-\frac34,&s\ge1.
\end{cases}
\tag{14}
$$

For clarity, (14) follows from the equilibrium densities

$$
\rho_s(\theta)=
\begin{cases}
\dfrac{1+s\cos\theta}{2\pi},&s\le1,\\[4pt]
\dfrac{s}{\pi}\cos(\theta/2)
\sqrt{s^{-1}-\sin^2(\theta/2)}\,
\mathbf1_{\{|\theta|\le2\arcsin(s^{-1/2})\}},&s\ge1.
\end{cases}
\tag{15}
$$

The first density satisfies the Euler equation by the Fourier series of the logarithmic kernel. In the second, the substitution $u=\sin(\theta/2)$ gives a normalized semicircle density. Its Cauchy transform shows that $s\cos\theta+2\int\log|e^{i\theta}-e^{i\phi}|\rho_s(\phi)d\phi$ is constant on the support. Outside the positive endpoint its derivative is $-2s\cos(\theta/2)\sqrt{\sin^2(\theta/2)-s^{-1}}\le0$, and the negative side is symmetric. It is therefore no larger off the support. These Euler inequalities prove maximality because $\mathcal E$ is negative semidefinite on signed measures of total mass zero, as its Fourier expansion shows. The first moments are $s/2$ and $1-1/(2s)$ respectively. Integrating $F'(s)$ from $F(0)=0$ yields (14).

Equations (12)--(14) reduce the double-trace variational value to $\sup_{s\ge0}\{F(s)-s^2/(4\gamma)\}$. For $\gamma\le1$ the maximum is zero. For $\gamma>1$ its maximum occurs at $s_\gamma$, and $s_\gamma^2/(4\gamma)=s_\gamma/2-1/4$. Subtracting that value from $\gamma$ proves (11). In particular

$$
\mathscr I(\gamma)=\frac12\log(2\gamma)+\frac34+O(\gamma^{-1})
\quad(\gamma\to\infty).
\tag{16}
$$

The derivative of $-N^{-2}\log J_N$ lies in $[0,1]$, directly from (7). The limit is continuous, so convergence in (11) is uniform on each bounded coefficient interval. This justifies using the same $o(N^2)$ error for a spatially varying $\gamma_y$ in a fixed bounded range. No uniform claim for coefficients tending to infinity with rank is needed.

## Complete phase with the retained geometry

On an irreducible region, (2) and (6) give the finite-rank bound

$$
\boxed{
\operatorname{Tr}_{\rm ph}e^{-tL_D/h}
\le k_{t,\ell}\int_D
e^{[H_{t,\ell}(|y|)-2tU(y)]/h}
Z_F(y,t)J_N(2a_y+b_y)\,dy.
}
\tag{17}
$$

If the domain also has other tuples, use their actual commutant integral from (5), or use $J_N(2a_y)$ there. One may choose the better of valid pointwise bounds before integrating.

For fixed $t,\ell$ on $|y|\le R$, the coefficient in (17) is automatically bounded: the complete complex-matrix trace satisfies $\operatorname{Tr}\Lambda_y=2N|y|^2$, so an irreducible gap obeys

$$
N\lambda_y\le\frac{2N^2|y|^2}{d},\qquad
0\le b_y\le\frac{\ell|y|^2}{2t\sinh\ell}.
\tag{18}
$$

Thus (11) turns the full integrand in (17) into the original scalar and Yukawa integrand times $\exp[-N^2\mathscr I(2a_y+b_y)+o(N^2)]$, uniformly on that region. The improvement over the same thermal-only estimate is exactly $\mathscr I(2a_y+b_y)-\mathscr I(2a_y)>0$ whenever $b_y>0$. The parameter $\ell$ still has its full scalar compensation in (1); choosing it costs nothing unrecorded.

Equation (16) identifies a limitation too. At small native time and fixed positive inertia scale, the displacement saving grows like only $\tfrac12\log(1/t)$ per $N^2$. It removes the expected one gauge-orbit dimension from the nine-matrix short-time prefactor; it cannot by itself remove all spatial entropy.

## The actual spectator block

Suppose the actual anchor tuple is $x_i\oplus0_k$, with active rank $m$, $m+k=N$, $m\ge k\ge1$, and scalar active commutant. Its complete commutant is $\mathbb CI_m\oplus M_k$. Write a unitary $g$ in these two blocks and put $a=\operatorname{Tr}g_{mm}/m$ and $z=\operatorname{Tr}g_{kk}/k$. Then

$$
\begin{aligned}
\|E_{\mathcal A}g\|^2-\frac{|\operatorname{Tr}g|^2}{N}
&=\frac{mk}{N}|a-z|^2+
\left\|g_{kk}-zI_k\right\|^2\\
&\le\frac{mk}{N}(1+|z|)^2+k(1-|z|^2)
\le\frac{4mk}{N}.
\end{aligned}
\tag{19}
$$

The last quadratic is increasing on $0\le|z|\le1$ when $m\ge k$. The matrix block is a contraction, and $|a|\le1$, so every step holds for arbitrary $g$, without any proximity to the stabilizer.

Let $\lambda$ be a genuine positive inertia lower bound off this commutant and set $b=q_{t,\ell}\lambda/N$. Equations (3), (5) and (19) give

$$
\boxed{
\mathcal G_{t,\ell}(y)
\le e^{4bmk}J_N(2a_y+b).
}
\tag{20}
$$

The penalty records the actual spectator block. For $m/N\to\alpha$, the displayed rate is $\mathscr I(2a_y+b)-4\alpha(1-\alpha)b$ when the coefficients converge; a negative value is replaced by a stronger available bound such as the thermal-only one.

For the accepted eight-direction Gaussian well, $\alpha=63/64$ and the [proved inertia bound](core-well-inverse-inertia.md#mixed-block-inertia) gives $\lambda\ge g(1-1/m)/(2m)$ for each fixed $g<g_*=(3/8)(4-\sqrt{15}/2)$. Hence at $\ell=0$ one may use $b\to g/(8\alpha t)$. The coefficient of its stabilizer debit is $4\alpha(1-\alpha)=63/1024$. This is an estimate on the actual well with its existing spectator block, rather than a replacement by a hypothetical irreducible well.

## A fixed-width anchored tube

The preceding gain is stable under a fixed Cartesian perturbation even though a newly opened small inertia eigenvalue would spoil (6). Fix an anchor $y_0$ with commutant $\mathcal A_0$ and positive inertia bound $\lambda_0$. If $y=y_0+z$, then for $0<\varepsilon<1$,

$$
\begin{aligned}
|y-gy|^2
&\ge(1-\varepsilon)|y_0-gy_0|^2
-(\varepsilon^{-1}-1)|z-gz|^2\\
&\ge(1-\varepsilon)\lambda_0
\left(N-\|E_{\mathcal A_0}g\|^2\right)
-4(\varepsilon^{-1}-1)|z|^2.
\end{aligned}
\tag{21}
$$

For the spectator-block anchor let $b_\varepsilon=(1-\varepsilon)q_{t,\ell}\lambda_0/N$. Applying (19) in the same integral, while retaining the *actual* covariance of $y$, proves

$$
\boxed{
\mathcal G_{t,\ell}(y)\le
\exp\!\left[4q_{t,\ell}(\varepsilon^{-1}-1)|z|^2+4b_\varepsilon mk\right]
J_N(2a_y+b_\varepsilon).
}
\tag{22}
$$

The same statement holds for $\operatorname{dist}(y,U(N)y_0)\le\delta$, with $|z|\le\delta$, by choosing a minimizing orbit point and conjugating the Haar variable. Compactness supplies such a point; uniqueness, smoothness and reach are irrelevant because (22) is only a pointwise phase estimate. No localization mask is differentiated here.

For example take the Gaussian well, $\ell=0$ and $\varepsilon=1/2$. Write $\alpha=63/64$ and $B=g/(16\alpha t)$. Whenever $2a_y+B\le1$, the rate improvement over the thermal-only estimate is at least

$$
\boxed{
\frac1t\left[
\frac{g}{16\alpha}\bigl(1-4\alpha(1-\alpha)\bigr)-\delta^2
\right]+o(1).
}
\tag{23}
$$

Thus every fixed $\delta^2<g(1-4\alpha(1-\alpha))/(16\alpha)$ gives a strict extensive gain throughout that tube in the stated coefficient regime. More generally the exact difference of the two $\mathscr I$ values in (22), with the two displayed debits, gives the criterion without this regime restriction. Taking $a_y=0$ is always valid, and does not discard the unchanged $Z_F(y,t)$ in the phase. These are fixed-width neighborhoods, unlike the shrinking tube used to prove the earlier source observation. Their volume and any covering multiplicity have not been estimated here.

## Joint total mixedness without a matrix cap

The new [total-mixedness character theorem](core-thermal-mixedness-character.md#haar-concentration-with-the-actual-color-dimension) can also be combined with displacement inside the same Haar integral. Its pointwise and concentration statements are

$$
|\chi_y(g)|\le\exp[-(T_y-F_y(g))/8],\qquad
F_y(g)\le T_y,\qquad
\log\int e^{\eta F_y(g)}dg\le32\eta^2T_y,
\tag{24}
$$

where $T_y=\operatorname{Tr}(I+K_y^2)$ is the actual total Majorana mixedness. In particular $T_y\ge16d\operatorname{sech}^2(\sqrt2t|y|)$ without a matrix operator-norm cap.

For an irreducible tuple use (5), weaken the nonpositive character exponent in (24) by $0\le\tau\le1$, and apply Hölder only to the Haar variable, with conjugate exponents $p>1$, $p'=p/(p-1)$. This gives

$$
\begin{aligned}
\mathcal G_{t,\ell}(y)
&\le e^{-\tau T_y/8}
\left(\int e^{p\tau F_y(g)/8}dg\right)^{1/p}
J_N(p'b_y)^{1/p'}\\
&\le e^{(-\tau/8+p\tau^2/2)T_y}J_N(p'b_y)^{1/p'}.
\end{aligned}
\tag{25}
$$

Choosing $\tau=1/(8p)$ proves the finite-rank joint bound

$$
\boxed{
\mathcal G_{t,\ell}(y)
\le\inf_{p>1}
e^{-T_y/(128p)}J_N(p'b_y)^{1/p'}.
}
\tag{26}
$$

This is a justified product because (25) estimates the two factors in their original joint Haar integral. It does not multiply independently obtained upper bounds on that integral. Neither the spatial interaction nor the thermal time has been changed by this use of Hölder.

At fixed $p$ the large-rank rate in (26) is $T_y/(128pN^2)+\mathscr I(p'b_y)/p'$. The endpoint $p\downarrow1$ recovers the mixedness bound, and $p\to\infty$ recovers the pure displacement bound. For $b_y\to b\in(0,1)$ choose $p=1/(1-b)$; since $p'b=1$, the limiting rate is at least

$$
\boxed{
b+(1-b)\liminf\frac{T_y}{128N^2}
\ge b+\frac{1-b}{8}\operatorname{sech}^2(\sqrt2tr)
}
\tag{27}
$$

when $|y|\to r$. This explicitly keeps an orbital and a thermal contribution at the unchanged field time. For the spectator anchor, or its fixed-width tube, multiply the right side of (26) by precisely the prefactor in (20) or (22), with the corresponding $b$. That follows from the same preceding chord inequalities and spends no additional estimate on the gauge restriction. The original spatial phase in (2) still remains in full.

## Precise remaining obstruction

The scalar variables $|y|^2$ and $U(y)$ do not determine the commutant or a positive irreducible inertia gap. The accepted well itself has $|y|^2\to3$, $U(y)\to4$ and an extensive spectator commutant. Arbitrarily small generic perturbations can make it irreducible while sending its newly positive smallest inertia eigenvalues to zero. Consequently a scalar well patch cannot simply be assigned a fixed positive $\lambda_y$ in (6). The anchored inequality (22) addresses a neighborhood of a specified orbit, but it does not provide a global cover of all allowed tuples or the cost of such a cover.

The general unsimplified consequence of (5) retains $\|E_yg\|^2$ inside the same thermal gauge integral. Stabilizers such as the Pauli commutant $I_2\otimes M_{N/2}$ are not covered by the small-spectator reduction (19). Their actual orbit dimension and thermal overlap require additional information. The [companion Pauli calculation](core-pauli-displacement-correlation.md) proves matching logarithmic displacement coefficients $3/8$ from this actual orbit, including a positive ground-overlap lower bound. Its matrix order $A\le k_{\rm diag}J_y(s)P_H$ also combines displacement with the actual thermal stabilizer trace after a constant Casimir compression. It makes no spatial-neighborhood or physical-heat lower assertion.

The formulas above retain the full quartic phase, exact full thermal multiplier, actual displacement and scalar oscillator compensation. The outstanding problem is to bound their complete spatial integral on every retained source patch and sum those capacities. No sign for that complete exponent, no strict capacity below $256$, and no increasing-rank point-spectrum conclusion is asserted.

## Provenance

The own-unit entry was reread in full, and the published batch-91 gauge diagonal and thermal-character results were inspected. Accepted inputs are the original physical heat comparison, the actual Clifford thermal state and character bound, and the previously proved Gaussian-well inertia. The joint mixedness corollary uses the finalized pointwise and concentration estimates in the same batch's linked total-mixedness note. The global commutant chord estimate, the joint coefficient, the finite-rank Haar bounds, the variational application to the full phase, the spectator correction, the fixed-width anchored estimate and the joint Haar-Hölder consequence are derived above. The external primary source is used for the exact unitary-integral normalization and standard single- and double-trace free energies; the limit and its required uniformity are also justified directly. The Markdown style skill is applied. No other research unit, forum, AGENTS2.md, metadata edit or commit is part of this note. The original finite-mass point-spectrum question remains unresolved.
