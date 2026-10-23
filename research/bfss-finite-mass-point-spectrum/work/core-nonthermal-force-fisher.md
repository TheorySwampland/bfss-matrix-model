# Nonthermal force Fisher coercivity

The batch-85 [pressure-gradient calibration](core-pressure-gradient-calibration.md) gives an actual spatial bound through constant-force Bures duality and retained second/fourth moments. The [gauge-orbit Fisher theorem](core-gauge-orbit-fisher.md) instead uses exact color covariance to identify spatial tangents. Neither result identifies the full force-orbit tangent below with an arbitrary actual density derivative.

## Result and scope

Every full-Fock density with a nonzero actual Yukawa mean has a quantitative force-orbit Bures cost. On a fixed native color cap this cost is of order $Nd$, including densities that are highly non-Gaussian, singular, or correlated with an arbitrary spectator environment. No commutation of the density with the Yukawa field, small balance variance, thermal approximation or fermion-sector selection is required.

The essential estimate concerns the full quadratic force row under unitary evolution. Its Fourier frequencies are bounded by the one-particle field width, even though the many-body field has an extensive spectral width. An explicit absolutely summable translation identity gives the required row derivative bound. The actual force Casimir then converts the Yukawa mean into a Bures lower bound.

This is an algebraic force-variation theorem. Its tangent is $-i[F,\rho]$, not a spatial derivative of the actual conditional density. Applying it to spatial kinetic energy or a Gibbs innovation requires the corresponding actual transport identity; no such replacement is made here. These batch-84 conclusions await independent review.

## Physical force normalization

Use the complete Clifford module with $m=16d$ Majoranas, where $d=N^2-1$, $h=d^{-1}$, and $\{c_a,c_b\}=2\delta_{ab}$. For a Hermitian imaginary-skew one-particle matrix $A$, set

$$
\mathcal Q(A)=\frac14\sum_{a,b}c_aA_{ab}c_b,
\qquad
[\mathcal Q(A),\mathcal Q(B)]=\mathcal Q([A,B]).
\tag{1}
$$

Let $t_a$ be trace-orthonormal color generators and $D_a=\operatorname{ad}_{t_a}$. Define the unscaled forces, actual native field and normalized currents by

$$
\begin{gathered}
B_{ia}=\gamma_i\otimes D_a,\qquad F_{ia}=\mathcal Q(B_{ia}),
\qquad \delta=(Nd)^{-1/2},\\
J_y=\delta\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},
\qquad \Phi_y=\mathcal Q(J_y),
\qquad \mathcal J_{ia}=2\delta F_{ia}.
\end{gathered}
\tag{2}
$$

Thus $\mathcal J_{ia}=\partial_{y_i^a}(2\Phi_y)$. The accepted native moment and [sharp force Casimir](core-sharp-force-casimir.md) give

$$
\operatorname{Tr}J_y^2=32h|y|^2,
\qquad
\sum_{i,a}[F_{ia},[F_{ia},\Phi_y]]=50N\Phi_y.
\tag{3}
$$

The [complete component-current variance](core-component-wick-influence.md#complete-component-current-and-its-exact-variance) gives $\sum_a(2\delta F_{ia})^2\le320I/3$ for each spatial index. Summing the nine positive operator inequalities yields

$$
S_F:=\sum_{i,a}F_{ia}^2\le240Nd\,I.
\tag{4}
$$

This upper bound is sufficient below. No simultaneous sharpness of the nine individual bounds is asserted.

## A quadratic row Bernstein identity

Let $J$ be any fixed Hermitian imaginary-skew one-particle matrix, let $\Phi=\mathcal Q(J)$, and let $F_\mu=\mathcal Q(A_\mu)$ be any finite row of Hermitian quadratic observables. Regard

$$
R(t)v=\bigl(e^{it\Phi}F_\mu e^{-it\Phi}v\bigr)_\mu
\quad\text{as a map }\mathcal F\longrightarrow
\ell^2(\{\mu\})\otimes\mathcal F.
\tag{5}
$$

Its norm is independent of real $t$:

$$
\|R(t)\|^2=\left\|\sum_\mu F_\mu^2\right\|.
\tag{6}
$$

The quadratic commutator relation in (1) gives $e^{it\Phi}\mathcal Q(A)e^{-it\Phi}=\mathcal Q(e^{itJ}Ae^{-itJ})$. In an eigenbasis of $J$, every frequency is therefore a difference of two one-particle eigenvalues. Consequently every matrix entry of $R(t)$ is a finite exponential sum with frequencies in $[-\Omega,\Omega]$, where $\Omega=2\|J\|_{\rm op}$.

The scalar identity

$$
i\omega
=\frac{4\Omega}{\pi^2}
\sum_{k\in\mathbb Z}
\frac{(-1)^k}{(2k+1)^2}
\exp\!\left(\frac{i\pi(k+\tfrac12)\omega}{\Omega}\right),
\qquad |\omega|\le\Omega,
\tag{7}
$$

has an elementary Fourier proof. On $[-1,1]$, expand $iz$ in the orthogonal half-integer modes $e^{i\pi(k+1/2)z}$. Integration by parts gives coefficient $4(-1)^k/[\pi^2(2k+1)^2]$. The coefficients are absolutely summable, so the series converges uniformly and also has the correct endpoint values. Their absolute sum is one. Scaling $z=\omega/\Omega$ proves (7), with total absolute coefficient sum $\Omega$.

Apply (7) to each of the finitely many frequencies in (5). Equations (6) and (7) imply

$$
\begin{aligned}
R'(0)
&=\frac{4\Omega}{\pi^2}
\sum_{k\in\mathbb Z}\frac{(-1)^k}{(2k+1)^2}
R\!\left(\frac{\pi(k+\tfrac12)}{\Omega}\right),\\
\|R'(0)\|&\le\Omega\|R(0)\|.
\end{aligned}
\tag{8}
$$

The sum converges in operator norm. If $J=0$, its derivative is zero directly. Since the entries of $R'(0)$ are $i[\Phi,F_\mu]$, this proves the operator bound

$$
\boxed{
\left\|\sum_\mu\bigl(i[F_\mu,\Phi]\bigr)^2\right\|
\le4\|J\|_{\rm op}^2
\left\|\sum_\mu F_\mu^2\right\|.
}
\tag{9}
$$

This estimate does not replace the one-particle width by $\|\Phi\|$. It also does not require the input density to commute with $\Phi$. Applying it to the actual force family in (2) gives

$$
\boxed{
\sum_{i,a}\bigl(i[F_{ia},\Phi_y]\bigr)^2
\le960Nd\,\|J_y\|_{\rm op}^2 I.
}
\tag{10}
$$

The row norm in (9) is why no number-of-forces or Fock-dimension multiplier appears beyond (4).

## Bures dual and the actual mean

For a density matrix $\rho$ and a trace-zero Hermitian tangent $X$, use the Bures quadratic form

$$
\mathfrak g_\rho(X)
=\frac12\sum_{a,b:\,p_a+p_b>0}
\frac{|X_{ab}|^2}{p_a+p_b},
\qquad
\rho=\operatorname{diag}(p_a).
\tag{11}
$$

The supported limiting convention applies to singular densities. For every self-adjoint observable $A$, the elementary weighted Cauchy inequality gives

$$
|\operatorname{Tr}XA|^2
\le4\mathfrak g_\rho(X)\operatorname{Var}_\rho A.
\tag{12}
$$

Indeed one can subtract $\operatorname{Tr}\rho A$ from $A$, use the weights $p_a+p_b$, and note that $\sum_{a,b}(p_a+p_b)|A_{ab}|^2=2\operatorname{Tr}\rho A^2$. This proof includes zero eigenvalues by the same supported convention.

Put

$$
\mu_y=\operatorname{Tr}\rho\Phi_y,\qquad
X_{ia}=-i[F_{ia},\rho],\qquad
O_{ia}=i[F_{ia},\Phi_y],\qquad
\mathcal I_F(\rho)=\sum_{i,a}\mathfrak g_\rho(X_{ia}).
\tag{13}
$$

Cyclicity and the exact identity (3) give

$$
\sum_{i,a}\operatorname{Tr}X_{ia}O_{ia}
=-\sum_{i,a}\operatorname{Tr}\rho[F_{ia},[F_{ia},\Phi_y]]
=-50N\mu_y.
\tag{14}
$$

Apply (12) separately and Cauchy to the finite force sum. Equations (10) and (14) prove

$$
\begin{aligned}
(50N\mu_y)^2
&\le4\mathcal I_F(\rho)
\sum_{i,a}\operatorname{Var}_\rho O_{ia}\\
&\le3840Nd\,\|J_y\|_{\rm op}^2\mathcal I_F(\rho).
\end{aligned}
\tag{15}
$$

Therefore, for $J_y\ne0$,

$$
\boxed{
\mathcal I_F(\rho)
\ge\frac{125N}{192d}
\frac{\mu_y^2}{\|J_y\|_{\rm op}^2}.
}
\tag{16}
$$

At $J_y=0$, also $\mu_y=0$, and the un-divided inequality (15) is the appropriate statement. The result applies to every finite-Fock density, including the partial trace of a pure state with any environment.

An uncapped comparison can be obtained by replacing (10) with the universal quadratic variance bound $\operatorname{Var}_\rho\mathcal Q(A)\le m\operatorname{Tr}A^2/16$. Using the one-particle $50N$ identity and $\operatorname{Tr}J_y^2=32h|y|^2$ gives the weaker but cap-free bound

$$
\mathcal I_F(\rho)
\ge\frac{25N}{64}\frac{\mu_y^2}{|y|^2},
\qquad y\ne0.
\tag{17}
$$

No constant in (16) or (17) depends on the rank of $\rho$.

## Native cap and force variance

On the accepted aggregate color cap $\sum_i y_i^2\le M_0^2I_N/N$, the actual field satisfies $\|J_y\|_{\rm op}\le6hM_0$, as in the [thermal metric calculation](core-thermal-bures-calibration.md#exact-thermal-metric-on-the-full-fock-space). Substitution in (16) yields

$$
\boxed{
\mathcal I_F(\rho)
\ge\frac{125}{6912M_0^2}Nd\,\mu_y^2.
}
\tag{18}
$$

For the native currents $\mathcal J_{ia}=2\delta F_{ia}$, homogeneity of (11) consequently gives

$$
\boxed{
\sum_{i,a}
\mathfrak g_\rho\bigl(-i[\mathcal J_{ia},\rho]\bigr)
\ge\frac{125}{1728M_0^2}\mu_y^2.
}
\tag{19}
$$

The orbit metric is bounded above by the ordinary variance of its generator:

$$
\mathfrak g_\rho(-i[A,\rho])
=\frac12\sum_{a,b}
\frac{(p_a-p_b)^2}{p_a+p_b}|A_{ab}|^2
\le\operatorname{Var}_\rho A.
\tag{20}
$$

To verify the last inequality, subtract the mean of $A$ and use $(p_a-p_b)^2\le(p_a+p_b)^2$. Thus the right sides of (16), (18) and (19) also lower-bound the corresponding sum of actual force variances. Equality between variance and the orbit metric holds for a pure state, but purity is not required for the lower bound.

For an actual conditional density $\rho_y$ with spatial law $p(y)\,dy$ supported in the cap, (19) can be integrated without changing that law:

$$
\int p(y)\sum_{i,a}
\mathfrak g_{\rho_y}\bigl(-i[\mathcal J_{ia},\rho_y]\bigr)\,dy
\ge\frac{125}{1728M_0^2}
\int p(y)\mu_y^2\,dy.
\tag{21}
$$

In a normalized shrinking scalar well, $U\to4$ and the accepted actual balance estimate $\int p(y)(\mu_y+2U(y))^2dy=O(h)$ imply $\int p(y)\mu_y^2dy\to64$. Hence

$$
\liminf\int p(y)\sum_{i,a}
\mathfrak g_{\rho_y}\bigl(-i[\mathcal J_{ia},\rho_y]\bigr)\,dy
\ge\frac{125}{27M_0^2}.
\tag{22}
$$

This consequence uses the local mean-square bound only to evaluate the right side; the pointwise theorem (19) itself needs no balance assumption. It asserts a positive algebraic innovation budget for an actual well source, not its capture or avoidance.

## Sharp pure Gaussian benchmark

There is also a mean-independent benchmark on pure quasifree states. Their Hermitian covariance $K$ satisfies $K^2=I_m$, and the exact Wick variance gives

$$
\sum_{i,a}\operatorname{Var}_\rho F_{ia}
=\frac1{16}\sum_{i,a}\|[B_{ia},K]\|_{\rm HS}^2
\ge16Nd.
\tag{23}
$$

The last step is the sharp $16N$ one-particle gap, using $\operatorname{Tr}K=0$ and $\operatorname{Tr}K^2=16d$. Equality is attained by the allowed pure covariance $K=i\gamma_u\gamma_v\otimes I_d$ for orthonormal spatial vectors $u,v$. It lies in the equality space of that gap, and every force mean vanishes by the spin Clifford trace. Consequently the sharp pure-quasifree variance infimum is $16Nd$.

This also gives an actual eigenvector of $S_F$. The pure Gaussian vacuum is a unique extremal eigenvector of $\mathcal Q(K)$. The operator $S_F$ is invariant under Spin(9), so it commutes with this spin-rotation generator and preserves its one-dimensional extremal space. Thus, for that vacuum,

$$
S_F\psi=16Nd\,\psi,
\qquad
\lambda_{\min}(S_F)\le16Nd.
\tag{24}
$$

A matching lower bound for arbitrary non-Gaussian states is not proved here. In particular, neither the covariance gap alone nor (23) implies a state-independent $16Nd$ lower bound for $S_F$ or for its variance on general states. Equations (16)–(22) retain their separate, nonthermal mean-dependent scope.

## Relation to source and heat transport

The [nonthermal covariance metric](core-nonthermal-covariance-metric.md) shows that covariance information alone can lose a factor of order $d$ for correlated full-Fock densities. The estimate here avoids that loss for the specific force orbit by retaining the actual quadratic bandwidth and the exact force Casimir.

An actual spatial conditional density has tangent $\partial_{y_i^a}\rho_y$, while (19) has tangent $-i[\mathcal J_{ia},\rho_y]$. An arbitrary density need not identify these tangents. Likewise a future Gibbs kernel derivative need not equal an instantaneous force commutator. The force floor can contribute to a physical kinetic or heat estimate only after these actual transport terms and their errors are supplied.

The exact own-unit entry was reread in full. The current upper bound, native cap and Casimir are accepted own-unit inputs at their stated scopes. The row translation, Bures dual and mean-dependent coercivity are derived above. All fermions, parities, environment correlations and the original conditional law remain. No external theorem, numerical Fock truncation, other research unit, forum, AGENTS2.md, shared metadata edit or commit was used. The increasing-rank finite-mass point-spectrum question remains unresolved.
