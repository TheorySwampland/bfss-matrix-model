# Thermal Bures geometry and actual source calibration

Batch 84 continuation: the [moment calibration](core-thermal-moment-calibration.md) replaces full-density proximity by explicit actual second- and fourth-moment debits and retains scalar Fisher energy. A polynomial-rank pointwise density can match every required moment while remaining far in trace norm; no such matching is assumed for the actual source. The [nonthermal covariance metric](core-nonthermal-covariance-metric.md) shows why covariance alone is insufficient, while the [force-orbit Fisher bound](core-nonthermal-force-fisher.md) gives a separate actual nonthermal coercivity whose spatial or Gibbs transport remains unpaid. The missing addition sign before the metric in (24) is repaired; the preceding trace-distance estimate remains valid.

## Result

The full finite-Fock thermal field has a strictly positive native kinetic cost arising from its spatially changing fermion density. The cost has a rank-uniform lower bound without differentiating a sharp spectral band, assuming a one-particle gap, or paying an exponential condition number. The sharper complete force Casimir is the essential input.

For the actual source, this thermal cost is a calibration with an explicit local density error. It cannot be inserted without that error: a source with subexponential column rank is almost maximally separated in trace norm from the full thermal density on a fixed cap at fixed native time. The new result retains this distinction. It neither bounds the full heat trace nor proves actual source avoidance of the scalar well.

These are batch-83 derivations pending independent review. The own-unit entry was read in full. All fermions, both parities and arbitrary auxiliary source columns remain present.

## Actual matrix density and kinetic energy

Let $\Psi(y)$ be a finite or Hilbert–Schmidt column of full Fock-valued $H^1_0(D)$ functions. Define its actual pointwise density, spatial mass and normalized conditional density by

$$
\Gamma=\Psi\Psi^*,\qquad p=\operatorname{Tr}_{\mathcal F}\Gamma,
\qquad \rho=p^{-1}\Gamma\quad(p>0).
\tag{1}
$$

For a positive matrix $\Gamma$ and a self-adjoint tangent $X$, define

$$
\mathfrak g_\Gamma(X)
=\frac12\sum_{a,b:\lambda_a+\lambda_b>0}
\frac{|X_{ab}|^2}{\lambda_a+\lambda_b},
\tag{2}
$$

where $\lambda_a$ are the eigenvalues of $\Gamma$. A tangent outside the supported quadratic-form domain has infinite value. In the density derivatives induced by (1), the zero/zero block vanishes almost everywhere; singular points can also be treated by a positive regularization and lower semicontinuity.

The actual kinetic energy satisfies

$$
\boxed{
\sum_\mu\|\partial_\mu\Psi\|_{\rm HS}^2
\ge\sum_\mu\mathfrak g_\Gamma(\partial_\mu\Gamma)
=|\nabla\sqrt p|^2
+p\sum_\mu\mathfrak g_\rho(\partial_\mu\rho).
}
\tag{3}
$$

Here and below $\mu$ ranges over all $9d$ physical coordinate directions. To prove the first inequality at a positive density, solve $X=\Gamma A+A\Gamma$ with $A=A^*$. For $Y=\partial\Psi$, one has $X=Y\Psi^*+\Psi Y^*$, so

$$
\operatorname{Re}\operatorname{Tr}(A\Psi)^*Y
=\frac12\operatorname{Tr}AX
=\operatorname{Tr}\Gamma A^2,
\qquad
\|A\Psi\|_{
\rm HS}^2=\operatorname{Tr}\Gamma A^2
=\mathfrak g_\Gamma(X).
\tag{4}
$$

Cauchy–Schwarz proves the claim. It is the minimization over purification derivatives, so no chosen auxiliary gauge improves it. Substituting $\Gamma=p\rho$ in (2) proves the second identity in (3): the cross term is proportional to $\operatorname{Tr}\partial\rho=0$. Finite-column approximation and regularization prove the stated generality. This argument is local in the actual physical coordinates and survives gauge restriction.

## Exact thermal metric on the full Fock space

Use the accepted quadratic-Majorana convention and native normalization

$$
\begin{gathered}
Q(G)=\frac14\sum_{a,b}c_aG_{ab}c_b,
\qquad \{c_a,c_b\}=2\delta_{ab},\\
d=N^2-1,\quad h=d^{-1},\quad\beta=\tau d,
\quad\delta=(Nd)^{-1/2},\\
G_y=2\beta\delta\mathcal A_y,
\qquad \mathcal A_y=\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{y_i},\\
\sigma_y=\frac{e^{-Q(G_y)}}{\operatorname{Tr}_{\mathcal F}e^{-Q(G_y)}},
\qquad C_y=(I+e^{G_y})^{-1},
\qquad J_y=I-2C_y=\tanh(G_y/2).
\end{gathered}
\tag{5}
$$

Thus $Q(G)=\beta(2\Phi)$. At every finite rank and time $\sigma$ is strictly positive. The one-particle dimension is $m=16d$; $G$ is Hermitian and purely imaginary antisymmetric. In a one-particle eigenbasis, the complete thermal metric is exactly

$$
\boxed{
\mathfrak g_\sigma(d\sigma)
=\frac14\sum_{a,b}
\frac{|(dC)_{ab}|^2}{c_a+c_b-2c_ac_b}
=\frac18\sum_{a,b}
\frac{|(dJ)_{ab}|^2}{1-j_aj_b}.
}
\tag{6}
$$

This identity includes the scalar normalization of $\sigma$. It is not the Hilbert–Schmidt metric of $C$ alone. A direct finite-Fock proof uses the canonical positive/negative frequency pairs. A variation of one frequency gives the classical two-state metric $dp^2/[4p(1-p)]$. An off-diagonal number-preserving quadratic entry mixes the occupations $10$ and $01$; their probability difference is $p_1-p_2$ and their probability sum is $p_1+p_2-2p_1p_2$. A pairing entry mixes $00$ and $11$ and gives the same formula with one one-particle probability replaced by its hole probability. The remaining mode probabilities sum to one. Each off-diagonal quadratic transition occurs four times in the doubled one-particle matrix, giving the factor $1/4$ in the first formula. These diagonal, hopping and pairing variations span the actual quadratic tangent space. Continuity handles degeneracies and zero frequencies, proving (6) without a gap premise.

For $T_\mu=\partial_\mu G$, functional calculus gives

$$
(\partial_\mu J)_{ab}
=\frac{j_a-j_b}{g_a-g_b}(T_\mu)_{ab},
\qquad
T_{ia}=2\beta\delta\,\gamma_i\otimes\operatorname{ad}_{t_a}.
\tag{7}
$$

The divided difference has its continuous value on a repeated eigenvalue. No local eigenframe derivative is needed.

## A native kinetic floor without an exponential cap loss

The [sharp force Casimir](core-sharp-force-casimir.md) proves the full matrix-space gap $16N$ and the exact eigenvalue $50N$ on the actual field $G$. Put

$$
\begin{aligned}
S&=\sum_\mu\|[J,T_\mu]\|_{\rm HS}^2,
\\
T&=\sum_{\mu,a,b}
|j_a-j_b|^2|g_a-g_b|^2|(T_\mu)_{ab}|^2.
\end{aligned}
\tag{8}
$$

Since $\operatorname{Tr}J=0$, the two Casimir identities and $|j_a-j_b|\le2$ give

$$
S\ge\frac{64\beta^2}{d}\|J\|_{
\rm HS}^2,
\qquad
T\le4\sum_\mu\|[G,T_\mu]\|_{
\rm HS}^2
=\frac{800\beta^2}{d}\|G\|_{
\rm HS}^2.
\tag{9}
$$

In (6), $1-j_aj_b\le2$. Discard its nonnegative diagonal contribution and apply Cauchy–Schwarz to the remaining scalar sums, obtaining

$$
\sum_\mu\mathfrak g_\sigma(\partial_\mu\sigma)
\ge\frac1{16}\frac{S^2}{T}
\ge\frac8{25}\frac{\beta^2}{d}
\frac{\|J\|_{
\rm HS}^4}{\|G\|_{
\rm HS}^2}.
\tag{10}
$$

If $G\ne0$, then $S>0$ and $T>0$ by the first inequality in (9); thus no division by a zero spectral difference is implicit. The exact physical second moment is

$$
\|G_y\|_{
\rm HS}^2=\frac{128\beta^2}{d}|y|^2,
\qquad
\nu_\tau(y):=\frac1{16d}\operatorname{Tr}J_y^2.
\tag{11}
$$

Consequently the native thermal geometry obeys

$$
\boxed{
h^2\sum_\mu\mathfrak g_{\sigma_y}(\partial_\mu\sigma_y)
\ge\frac{16}{25}\frac{\nu_\tau(y)^2}{|y|^2}.
}
\tag{12}
$$

At the origin the right side has continuous value zero. The result retains every soft mode. For fixed $N$ and $y\ne0$, the large-time limit yields

$$
\liminf_{\tau\to\infty}
h^2\sum_\mu\mathfrak g_{\sigma_y}(\partial_\mu\sigma_y)
\ge\frac{16}{25|y|^2}
\left(\frac{\operatorname{rank}\mathcal A_y}{16d}\right)^2.
\tag{13}
$$

This is a geometric cost of the field, not a lower bound on the kinetic energy of an arbitrary source. In particular no actual source is assumed to follow the instantaneous sea.

On the usual aggregate color cap, where $\|G_y\|\le12\tau M_0$, the decreasing scalar ratio $\tanh(x/2)/x$ and (11) imply the explicit rank-uniform consequence

$$
\nu_\tau(y)\ge
\frac{|y|^2}{18M_0^2}\tanh^2(6\tau M_0),
\qquad
h^2\sum_\mu\mathfrak g_{\sigma_y}(\partial_\mu\sigma_y)
\ge\frac{4|y|^2}{2025M_0^4}\tanh^4(6\tau M_0).
\tag{14}
$$

The bound does not decay exponentially as time grows. The coefficient displayed here is not claimed sufficient to overcome the known scalar well.

## Exact calibration of an arbitrary physical source

Let $A_\mu=A_\mu^*$ be the thermal symmetric logarithmic derivative divided by two:

$$
\partial_\mu\sigma=\sigma A_\mu+A_\mu\sigma,
\qquad
\operatorname{Tr}\sigma A_\mu=0,
\qquad
\Lambda_\sigma=-h^2\sum_\mu
(\partial_\mu A_\mu+A_\mu^2).
\tag{15}
$$

All these fields are smooth at finite rank and time, including one-particle degeneracies. For an actual compactly supported column, completion of the matrix square gives

$$
\boxed{
h^2\int_D\|\nabla\Psi\|_{
\rm HS}^2
=h^2\sum_\mu\int_D
\|\partial_\mu\Psi-A_\mu\Psi\|_{
\rm HS}^2
+\int_D\operatorname{Tr}\Gamma\Lambda_\sigma.
}
\tag{16}
$$

The cross term is integrated in the original physical coordinates. Ordinary zero trace gives the same identity by form closure. Differentiating $\operatorname{Tr}\sigma A_\mu=0$ pointwise proves

$$
\operatorname{Tr}\sigma\partial_\mu A_\mu
=-2\operatorname{Tr}\sigma A_\mu^2,
\qquad
\operatorname{Tr}\sigma\Lambda_\sigma
=h^2\sum_\mu\mathfrak g_\sigma(\partial_\mu\sigma).
\tag{17}
$$

Thus (16) has an exact thermal reference value, with no derivative of the actual conditional density required for comparison.

There is an explicit rank-uniform norm bound for the calibration. Let $K=Q(G)$, $X_\mu=\partial_\mu K$ and $m_\mu=\operatorname{Tr}\sigma X_\mu$. Finite-dimensional spectral calculus gives

$$
A_\mu=-\frac12 f(\operatorname{ad}_K)X_\mu
+\frac12m_\mu I,
\qquad
f(x)=\frac{\tanh(x/2)}{x/2}.
\tag{18}
$$

The elementary logarithmic derivative of the product for $\cosh(x/2)$ gives the positive partial-fraction expansion

$$
f(x)=\sum_{n=0}^\infty
\frac8{a_n^2+x^2},
\qquad a_n=(2n+1)\pi.
\tag{19}
$$

Each $a_n^2/(a_n^2+x^2)$ is the characteristic function of the centered Laplace density $(a_n/2)e^{-a_n|s|}$. The weights $8/a_n^2$ sum to one. Hence $f(\operatorname{ad}_K)$ is an average of unitary conjugations with a positive measure $\mu$ satisfying $\int|s|d\mu(s)\le1/\pi$.

The [sharp component-current variance](core-component-wick-influence.md), applied to all nine spatial directions, gives

$$
\sum_\mu X_\mu^2\le vI,
\qquad v=960\beta^2.
\tag{20}
$$

Kadison's inequality for the average in (19), together with $\sum m_\mu^2\le v$, yields $\sum A_\mu^2\le vI$. Differentiating the unitary-conjugation formula and pairing the two current sums by the row/column inequality bounds

$$
\left\|\sum_\mu\partial_\mu
\bigl[f(\operatorname{ad}_K)X_\mu\bigr]\right\|
\le\frac{2v}{\pi}.
\tag{21}
$$

Indeed for each auxiliary time $s$ the Duhamel derivative is an integral of two products of unitary conjugates of $X_\mu$, whose summed norm is at most $2v|s|$. The field $X_\mu$ is constant in $y$, so no second derivative of $K$ occurs. For the scalar term, differentiation of the finite-Fock mean gives the negative Duhamel covariance. Its absolute summed value is at most $v$: in the eigenbasis of $\sigma$, the logarithmic mean of two eigenvalues is at most their arithmetic mean, and the subtracted mean square is nonnegative. Therefore

$$
\boxed{
\|\Lambda_\sigma\|
\le960\tau^2\left(\frac32+\frac1\pi\right)
=:\mathcal C_\tau.
}
\tag{22}
$$

No one-particle or full-Fock operator-norm cap is needed for (22). The large coefficient is retained explicitly rather than interpreted as a useful heat rate.

Combining (12), (16), (17) and (22) gives an actual source inequality:

$$
\boxed{
h^2\int_D\|\nabla\Psi\|_{
\rm HS}^2
\ge\int_Dp(y)\frac{16\nu_\tau(y)^2}{25|y|^2}\,dy
-\mathcal C_\tau
\int_Dp(y)\|\rho_y-\sigma_y\|_1\,dy.
}
\tag{23}
$$

It is valid with arbitrary source covariance and environment. The fields are gauge covariant and the resulting scalar form is gauge invariant, so the inequality restricts to the original physical space. No thermal approximation of $\rho$ is part of the statement.

For the complete native Hamiltonian on $|y|\le R$, the exact full-Fock norm bound $\|2\Phi_y\|\le8\sqrt2|y|$ gives the further comparison

$$
\begin{aligned}
\langle\Psi,\mathscr H_D\Psi\rangle
\ge{}&\int_Dp\left[
2U+\operatorname{Tr}(\sigma\,2\Phi)
+h^2\sum_\mu\mathfrak g_\sigma(\partial_\mu\sigma)
\right]\\
&-(\mathcal C_\tau+8\sqrt2R)
\int_Dp\|\rho-\sigma\|_1.
\end{aligned}
\tag{24}
$$

The norm bound follows from $\|Q(A)\|=\operatorname{Tr}|A|/4$ and the actual second moment in (11). Positivity of the calibrated scalar expression, or smallness of its density error, is not asserted on the scalar well.

## Low column rank prevents thermal tracking

There is a concrete limitation to treating the error in (23) as small. Suppose the actual source has at most $M$ auxiliary columns at a point. Then $\operatorname{rank}\rho\le M$. If $\|G_y\|\le L$, the product of all $8d$ thermal mode probabilities gives

$$
\lambda_{\max}(\sigma_y)
\le(1+e^{-L})^{-8d},
\qquad
\boxed{
\|\rho_y-\sigma_y\|_1
\ge2\left[1-M(1+e^{-L})^{-8d}\right]_+.
}
\tag{25}
$$

For the second inequality, measure the support projection of $\rho$ and its complement. It has probability one under $\rho$ and at most $M\lambda_{\max}(\sigma)$ under $\sigma$; the resulting two-outcome trace distance gives (25). Thus fixed or subexponential column rank is almost maximally separated from the thermal state at fixed native time on a fixed cap. In particular a fixed-width point-multiplet column does not follow the full thermal density merely because its total energy is small. No rank restriction is imposed on the original question; (25) applies exactly when the indicated source construction has that column bound.

This limitation concerns comparison with the particular full Gibbs density, not comparison with every quasifree state. Pure Gaussian lines have low rank and can carry their own nontrivial kinetic geometry. The distinct [balance fluctuation constraint](core-balance-graph-uncertainty.md) uses actual charge equations instead of thermal tracking. The reversible [Gibbs Dirichlet representation](core-thermal-gibbs-dirichlet.md) retains a different exact interface for the full heat.

## Remaining use

The sharp force identities and (6)–(14) quantify the spatial cost omitted by independent pointwise thermal selection. Equations (16)–(24) specify exactly how that cost enters an arbitrary actual source, including the comparison error. The missing step is a suitable source-dependent density field or a stronger comparison that controls this error while retaining the scalar Fisher term and the full potential. No heat closure, positive-state exclusion or finite-mass point-spectrum answer follows from the thermal cost alone.

This note uses accepted own-unit conventions, the new sharp force Casimir and elementary finite-dimensional derivations displayed here. It introduces no external premise, numerical certificate or independent old-proof audit. No other unit, forum or AGENTS2.md was consulted.
