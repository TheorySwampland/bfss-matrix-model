# Frozen transverse mass response

Status: exact auxiliary calculation. The fixed-background oscillator response has a uniform cancellation in the signed quantity proposed in [temperature ratio](temperature-ratio.md). Residual Cartan-torus projection retains a useful positive integral bound. No comparison with the full interacting BFSS response has been proved here.

The auxiliary model is the [frozen transverse trace](../../bfss-low-temperature-energy/work/thermal-infrared-bound.md#exact-frozen-transverse-trace): diagonalize and freeze \(X_1=X\), retain the other eight matrices' kinetic energy, their quadratic commutator coupling to \(X\), the Yukawa term linear in \(X\), and their scalar mass. Omitted transverse quartic and Yukawa interactions are not replaced by a claimed trace inequality.

## Exact pair

For one positive root let \(r=|\lambda_i(X)-\lambda_j(X)|\), \(s=m^2>0\), and \(\Omega=\sqrt{r^2+s}\). An equivalent pair Hamiltonian consists of sixteen real oscillators of kinetic mass \(N\) and frequency \(\Omega\), together with sixteen complex fermion modes with energies \(\pm r/2\). Its unprojected ordinary trace is

\[
z(\beta;r,s)
=\left[\frac{\cosh(\beta r/2)}{\sinh(\beta\Omega/2)}\right]^{16}.
\tag{1}
\]

There is no energy subtraction. The lowest pair energy is \(8(\Omega-r)\ge0\). In particular, the large-separation vacuum contribution is \(4s/r+O(s^2/r^3)\), rather than exactly zero at positive mass.

The logarithmic mass response and thermal energy are

\[
\begin{aligned}
A_\beta(r,s)&=-\partial_s\log z
=\frac{4\beta}{\Omega}\coth\frac{\beta\Omega}{2},\\
U_\beta(r,s)&=-\partial_\beta\log z
=8\left[\Omega\coth\frac{\beta\Omega}{2}
-r\tanh\frac{\beta r}{2}\right].
\end{aligned}
\tag{2}
\]

The fermion factor in (1) is independent of \(s\) at frozen \(r\); this is why it disappears from \(A_\beta\). It remains essential to the energy and the distribution of \(r\) when the background is allowed to vary.

For every \(r\ge0\), \(s>0\), and \(\beta\ge\beta_*>0\),

\[
\boxed{0\le A_\beta(r,s)-A_{\beta_*}(r,s)
\le\frac23(\beta^2-\beta_*^2).}
\tag{3}
\]

To prove this, put \(x=\beta\Omega/2\). Then

\[
\partial_\beta A_\beta
=\frac4\Omega\left(\coth x-x\operatorname{csch}^2x\right),
\qquad
0\le\coth x-x\operatorname{csch}^2x\le\frac{2x}{3}.
\]

The lower inequality is \(\sinh x\cosh x\ge x\). For the upper inequality, multiplication by \(\sinh^2x\) reduces it to

\[
x\cosh(2x)-\frac32\sinh(2x)+2x\ge0.
\]

Its power series has zero coefficients at orders one and three and nonnegative coefficients at every higher odd order: the coefficient of \(x^{2n+1}\) is \(2^{2n}(2n-2)/(2n+1)!\) for \(n\ge1\). Integrating \(0\le\partial_\beta A_\beta\le4\beta/3\) proves (3). It also proves \(0\le\partial_sU_\beta\le4\beta/3\) for this fixed pair. No corresponding sign is asserted for the full BFSS energy derivative.

The useful pole decomposition is

\[
A_\beta(r,s)=\frac8{r^2+s}+R_\beta(r,s),
\qquad 0\le R_\beta(r,s)\le\frac23\beta^2.
\tag{4}
\]

It follows by integrating the same derivative bound from \(\beta=0\), where \(A_\beta\to8/\Omega^2\). Thus the potentially nonintegrable pole is independent of temperature at every fixed background. Formula (3) remains uniform at collisions \(r=0\), even though the unanchored trace diverges there as \(s\downarrow0\).

## Frozen rank bound

There are \(N(N-1)/2\) positive roots. The frozen transverse model also has \(8(N-1)\) real Cartan oscillators of frequency \(m\), and a mass-independent Cartan fermion factor. One real oscillator contributes \(\beta(4m)^{-1}\coth(\beta m/2)\) to \(-\partial_s\log Z\), so (3) gives the exact rank-uniform bound

\[
\left|\frac1{N^2}\partial_s
\log\frac{Z_{\rm fast}(X;\beta,s)}{Z_{\rm fast}(X;\beta_*,s)}\right|
\le\frac13(1-N^{-2})|\beta^2-\beta_*^2|.
\tag{5}
\]

This estimate is uniform over every frozen matrix \(X\). Integrating in \(s\) makes the local anchored logarithm uniformly Lipschitz down to zero mass, with no additive energy subtraction. It does not assert the same inequality for the ratio of traces after integrating or quantizing \(X\).

## Residual Cartan projection

For one root, insert its residual \(\mathrm U(1)\) charge angle \(\theta\). The eight complex bosonic coordinates give a denominator \([2(\cosh\beta\Omega-\cos\theta)]^8\). The eight positive and eight negative one-particle fermion energies, with centered charge, give the numerator \([2(\cosh\beta r+\cos\theta)]^8\). Therefore the charge-zero trace is exactly

\[
z_0(\beta;r,s)
=\int_0^{2\pi}\frac{d\theta}{2\pi}
\left[\frac{\cosh\beta r+\cos\theta}
{\cosh\beta\Omega-\cos\theta}\right]^8.
\tag{6}
\]

The integrand is nonnegative. Differentiation gives a weighted expectation,

\[
-\partial_s\log z_0
=\frac{4\beta}{\Omega}\sinh(\beta\Omega)
\left\langle\frac1{\cosh(\beta\Omega)-\cos\theta}\right\rangle.
\]

Since the denominator is at least \(\cosh(\beta\Omega)-1\),

\[
0\le-\partial_s\log z_0
\le A_\beta(r,s)
\le\frac8{r^2+s}+\frac23\beta^2.
\tag{7}
\]

This upper bound survives the joint residual Cartan-torus projection at arbitrary rank. Its integral is the product of the factors in (6) with coupled angles \(\theta_i-\theta_j\), integrated over the rank-\((N-1)\) torus. Differentiating its logarithm gives the expectation of the sum of the nonnegative pair responses. Each denominator admits the same bound separately; factorization of the projected trace is unnecessary. With the Cartan oscillator factor included, the result is

\[
\frac{-\partial_s\log Z_{{\rm fast},T}(X;\beta,s)}{N^2}
\le
\frac{4(N-1)}{N^2s}
+\frac8{N^2}\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+s}
+\frac{\beta^2}{3}(1-N^{-2}).
\tag{8}
\]

Equation (8) concerns this residual-torus-projected frozen auxiliary model. It is not a decomposition of the full \(\mathrm{SU}(N)\)-singlet BFSS trace. In particular, the slow kinetic term, changes of gauge slice, and omitted interactions have not been bounded. Nor does (7) by itself prove the signed monotonicity (3) after projection, because the angular weights depend on temperature.

## Background redistribution

Suppose merely for illustration that a positive effective model averages the unprojected pair response over different distributions \(\mu_{\beta,s}\) and \(\mu_{\beta_*,s}\) of the background. Formula (4) yields

\[
\begin{aligned}
\langle A_\beta\rangle_{\mu_{\beta,s}}
-\langle A_{\beta_*}\rangle_{\mu_{\beta_*,s}}
={}&8\left[
\left\langle(r^2+s)^{-1}\right\rangle_{\mu_{\beta,s}}
-\left\langle(r^2+s)^{-1}\right\rangle_{\mu_{\beta_*,s}}
\right]\\
&+\langle R_\beta\rangle_{\mu_{\beta,s}}
-\langle R_{\beta_*}\rangle_{\mu_{\beta_*,s}}.
\end{aligned}
\tag{9}
\]

The last line is bounded uniformly in \(r,s\); the inverse-gap expectation difference is the remaining singular quantity. The pointwise cancellation (3) cannot replace this difference by a same-background expectation without controlling redistribution. The projected estimate (8) instead suggests bounding each inverse-gap expectation separately by an integrable function of \(s\), allowing an additional \(o_N(1)/s\) term. Such a bound would control the frozen response after averaging, provided the model-to-trace transfer were justified. It would not by itself identify the actual BFSS radius response with (8).

The naive free-Cartan separation limit has an additional rank dependence. In the unprojected relative Cartan oscillator model with the physical kinetic mass \(N\), the nine-vector separation of two labels satisfies

\[
\mathbb E_\beta|x_i-x_j|^2
=\frac9{Nm}\coth\frac{\beta m}{2}
\sim\frac{18}{\beta Nm^2}\qquad(m\downarrow0\text{ at fixed }N).
\tag{10}
\]

For the single frozen matrix gap, omit the factor nine. Thus large separation in the fixed-rank small-mass limit does not remain a uniform hypothesis when rank is taken first at fixed mass. Equation (10) describes the free auxiliary oscillator ensemble, not the interacting BFSS distribution or a proof that it concentrates near collision. It identifies the precise rank dependence that a separated-pair approximation would have to overcome.

## Actual-marginal surrogate

The [eigenvalue-crowding estimate](eigenvalue-crowding.md) now controls the kernel in (8) under an actual singlet state \(\rho\):

\[
\frac1{N^2}\mathbb E_\rho\sum_{i<j}
\frac1{(\lambda_i(X_1)-\lambda_j(X_1))^2+s}
\le\sqrt{12}\,s^{-1/2}
\sqrt{\frac{\langle T_1\rangle_\rho}{N^2}}.
\tag{11}
\]

Here \(T_1\) is the original kinetic energy in the distinguished matrix. Define an explicitly auxiliary observable by averaging the frozen response under the actual BFSS Gibbs marginal of that matrix:

\[
\widetilde A_{N,\beta,s}
=\frac1{N^2}\mathbb E_{\rho_{N,\beta,s}}
\left[-\partial_s\log Z_{{\rm fast},T}(X_1;\beta,s)\right],
\qquad
k_{N,\beta,s}=\frac{\langle T_1\rangle_{\rho_{N,\beta,s}}}{N^2}.
\]

The derivative inside this expectation is taken at frozen \(X_1\). It does not differentiate the Gibbs marginal and is not asserted equal to \(\beta\mathcal R_{N,s}(\beta)\) in the temperature-ratio note.

For \(\beta,\beta_*\) in a compact positive interval \(I\), (3), (8), and (11) give

\[
\begin{aligned}
|\widetilde A_{N,\beta,s}-\widetilde A_{N,\beta_*,s}|
\le{}&8\sqrt{12}\,s^{-1/2}
\left(\sqrt{k_{N,\beta,s}}+\sqrt{k_{N,\beta_*,s}}\right)\\
&+\frac{N-1}{3N}(\beta^2+\beta_*^2)
+\frac{N-1}{3N^2}|\beta^2-\beta_*^2|.
\end{aligned}
\tag{12}
\]

To see why the Cartan \(1/(Ns)\) term is absent, split the frozen response into its neutral Cartan oscillator contribution and its projected root contribution. The former is independent of the background and cancels its universal pole before averaging; (3) bounds its remaining signed difference. Each root contribution is nonnegative, so its two expectations may be bounded separately by (7) and (11).

The same crowding note combines the established thermal-energy and virial bounds to give, uniformly in \(N\) and \(\beta\in I\) for small \(s>0\),

\[
s^{-1/2}\sqrt{k_{N,\beta,s}}
\le C_I s^{-3/4}[1+\log(1/s)]^{1/4}.
\]

Consequently

\[
|\widetilde A_{N,\beta,s}-\widetilde A_{N,\beta_*,s}|
\le C_I\left(1+s^{-3/4}[1+\log(1/s)]^{1/4}\right),
\tag{13}
\]

an integrable bound at zero mass, uniform in rank. Thus changing the actual one-matrix marginal with temperature does not obstruct the proposed signed estimate for this precisely defined frozen surrogate. The unresolved step is a controlled relation between the actual full radius response and the frozen surrogate, including the slow coordinate, transverse interactions, and gauge-slice kinetic terms. No such relation follows from the crowding estimate or the exact oscillator formula alone.
