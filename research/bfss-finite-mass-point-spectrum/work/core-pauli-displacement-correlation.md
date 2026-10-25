# Pauli displacement and the retained ground overlap

Batch-93 update: the actual seed below now extends to a positive-volume neighborhood through the [coherent spatial theorem](core-coherent-spatial-phase-lower.md), with the original exponential, displacement and quartic retained. It gives a large-time floor for the uncompressed comparison at fixed oscillator parameter and for $\ell=o(t)$, taking rank first. It does not give a physical heat or arbitrary compressed lower bound. The [thermal moment theorem](core-thermal-invariant-moment.md#exact-pauli-specialization) also evaluates the exact Pauli mixedness spectrum.

## Result and scope

The actual Pauli ground contribution to the physical gauge diagonal has a logarithmic displacement cost with coefficient $3/8$ per $N^2$. This coefficient is half the dimension of the Pauli gauge orbit, divided by $N^2$. Both sides are proved: a lower bound retains the genuine ground Slater overlap and bosonic displacement in one group integral, while an upper bound uses the actual Pauli commutant and finite-dimensional Haar volume. The previous linear displacement debit is therefore replaced by the correct logarithmic scale for this concrete fiber.

The displacement upper bound also multiplies the exact Pauli thermal stabilizer factor in a valid matrix-order comparison, including any constant full-color Casimir compression. This product follows from the norm and support of the same physical diagonal; it is not an independent multiplication of unrelated entropy estimates.

The lower bound remains a pointwise statement for the uncompressed field. No neighborhood integral, physical heat lower bound or full-color-compressed ground weight is inferred. These batch-92 derivations await independent review.

## Actual fiber and gauge integral

Retain the tuple and full ground vector of [the preceding Pauli fiber calculation](core-gauge-diagonal-fiber.md). In particular

$$
\begin{gathered}
N=2m,\qquad d=N^2-1,\qquad x^2=a^2+b^2,\qquad a,b>0,\\
y_1=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad y_i=0\ (i\ge3),\\
U(y)=\frac{2d}{N^2}a^2b^2,
\qquad\Phi(y)\psi_0=-\frac{4Nx}{\sqrt d}\psi_0.
\end{gathered}
\tag{1}
$$

The ground vector fills the whole negative one-particle band and leaves all zero modes empty. It is invariant under the full stabilizer. We may use $G=U(N)$, since the gauge representation and coordinate action ignore its central phase. The stabilizer is then exactly $H=I_2\otimes U(m)$, of real dimension $m^2$. Its orbit has dimension $N^2-m^2=3N^2/4$.

Let $n=y/x$ and define the actual displacement, scalar return integral and ground contribution by

$$
\begin{aligned}
r_y(g)&=1-\langle n,gn\rangle
=\frac{\|gy-y\|^2}{2x^2},\\
J_y(s)&=\int_G e^{-s r_y(g)}\,dg,\\
I_0(s)&=\frac{\langle\psi_0,A(y)\psi_0\rangle}{k_{\rm diag}(y)}
=\int_G e^{-s r_y(g)}\varphi_0(g)\,dg,\qquad
\varphi_0(g)=\langle\psi_0,U_g\psi_0\rangle.
\end{aligned}
\tag{2}
$$

The preceding Kramers determinant argument proves $0\le\varphi_0(g)\le1$ for every $g$. Both $r_y$ and $\varphi_0$ are left and right $H$ invariant. Consequently $0\le I_0(s)\le J_y(s)\le1$. The ordinary oscillator diagonal $k_{\rm diag}$ and the actual scalar potential are not altered here.

## A quadratic fidelity estimate near the stabilizer

Suppose $\|u-I_N\|_{\rm op}\le\delta<1/2$. Its action $V_u=I_8\otimes\operatorname{Ad}_u$ on the complex one-particle space satisfies $\|V_u-I\|\le2\delta$. Let $P_-$ be the negative one-particle projection. Its complex rank is $2N^2$, and the ground overlap is the nonnegative determinant of $M=P_-V_uP_-$ on its range. Unitarity gives the sharper block identity

$$
M^*M=I-B^*B,\qquad
B=(I-P_-)V_uP_-,\qquad \|B\|\le2\delta.
\tag{3}
$$

It follows that $\det M\ge(1-4\delta^2)^{N^2}$. The bosonic displacement satisfies $r_y(u)\le2\delta^2$. Hence, simultaneously and without separating the two group variables,

$$
\boxed{
e^{-s r_y(hu)}\varphi_0(hu)
\ge e^{-2s\delta^2}(1-4\delta^2)^{N^2},
\qquad h\in H,\quad\|u-I\|_{\rm op}\le\delta.
}
\tag{4}
$$

The same is true for right translates. Compared with a direct bound on $M-I$, (3) retains the quadratic small-angle loss required for the displacement scale.

## Finite Haar bounds

For an integer $n\ge1$ define the explicit constant

$$
B_n=\left(\frac1{4\pi n}\right)^n
\prod_{j=1}^{n-1}\left(\frac{j}{\pi n}\right)^{2(n-j)}.
\qquad
\frac{\log B_n}{n^2}\longrightarrow-\log\pi-\frac32.
\tag{5}
$$

The eigenangle packet used in the preceding note gives, for $0<\rho\le1$, $\mu_{U(n)}\{\|u-I\|_{\rm op}\le\rho\}\ge B_n\rho^{n^2}$. Indeed place ordered eigenangles in intervals $[j\rho/n,(j+1/2)\rho/n]$ and include all permutations. The Weyl factor $1/n!$ cancels these permutations, and each chord difference is at least $\rho|i-j|/(\pi n)$. This proves the finite formula, whose logarithmic limit is a Riemann sum.

We also need an elementary upper bound on small stabilizer balls. For $0<\delta<1/2$, the condition $\|u-I\|_{\rm op}\le2\delta$ confines every principal eigenangle to $[-\alpha,\alpha]$, $\alpha=2\arcsin\delta$. Bounding the Weyl chord factors by $2\alpha$ gives

$$
\boxed{
\mu_{U(m)}\{\|u-I\|_{\rm op}\le2\delta\}
\le\frac{(\alpha/\pi)^m(2\alpha)^{m(m-1)}}{m!}
\le(4\arcsin\delta)^{m^2}.
}
\tag{6}
$$

For later use, the normalized Frobenius ball in the full group has a different explicit upper bound:

$$
\boxed{
\mu_{U(N)}\{\|u-I\|_{\rm HS}\le\varepsilon\sqrt N\}
\le D_N\varepsilon^{N^2},
\qquad
D_N=\frac{(2\pi)^{-N/2}2^{-N^2/2}
\left(\prod_{j=1}^{N-1}j!\right)
\left((\pi/2)\sqrt N\right)^{N^2}}
{\Gamma(N^2/2+1)}.
}
\tag{7}
$$

To prove (7), use principal eigenangles in $[-\pi,\pi]$. Their squared Euclidean norm is at most $(\pi^2/4)N\varepsilon^2$, because $|e^{i\theta}-1|\ge2|\theta|/\pi$. The Weyl chord product is at most the ordinary Vandermonde square. Its integral over a Euclidean ball of radius $R$ is $R^{N^2}(2\pi)^{N/2}2^{-N^2/2}\prod_{j=1}^N j!/\Gamma(N^2/2+1)$. This follows by radial integration from the Gaussian Vandermonde integral; the latter follows by expanding the determinant in monic Hermite polynomials and using their Gaussian squared norms. Dividing by $N!(2\pi)^N$ proves (7). In particular

$$
\frac{\log D_N}{N^2}\longrightarrow\log(\pi/2)-\frac14.
\tag{8}
$$

All bounds remain valid when their right side exceeds one. No small-ball asymptotic is substituted for the finite-rank inequalities.

## Lower bound retaining the complete stabilizer

Take a maximal family of points in $H$ separated by more than $2\delta$ in operator norm. Their radius-$2\delta$ balls cover $H$, so (6) gives at least $(4\arcsin\delta)^{-m^2}$ centers. The corresponding radius-$\delta$ balls in $G$ are disjoint. On every such ball, (4) holds, and its Haar measure is at least $B_N\delta^{N^2}$. Because the ground overlap is nonnegative outside these balls too, restriction of the integral is valid. We obtain the finite-rank joint bound

$$
\boxed{
I_0(s)\ge
B_N\delta^{N^2}(4\arcsin\delta)^{-m^2}
(1-4\delta^2)^{N^2}e^{-2s\delta^2},
\qquad0<\delta<1/2.
}
\tag{9}
$$

The useful choices below have $4\arcsin\delta<1$, so the stabilizer packing factor is explicitly larger than one. This is the step that replaces the full-group dimension by the orbit dimension.

For a simple uniform form, set

$$
\delta_0=\frac29,\qquad
c_0=\frac{4\arcsin\delta_0}{\delta_0},\qquad
\sigma=\frac{s}{N^2},\qquad
\delta=\frac{\delta_0}{\sqrt{1+\sigma}},\qquad
\zeta_N=\frac{3N^2}{8}.
\tag{10}
$$

Since $\arcsin\delta/\delta$ is increasing, (9) yields the completely explicit estimate

$$
\boxed{
I_0(s)\ge L_N(1+s/N^2)^{-\zeta_N},
\qquad
L_N=B_Nc_0^{-m^2}\delta_0^{3N^2/4}
(1-4\delta_0^2)^{N^2}e^{-2\delta_0^2N^2}.
}
\tag{11}
$$

Here the displacement debit uses $s\delta^2\le N^2\delta_0^2$. The constant has the exact leading limit

$$
\begin{aligned}
-\frac{\log L_N}{N^2}&\longrightarrow C_L,\\
C_L&=\log\pi+\frac32+\frac14\log c_0
-\frac34\log\delta_0-\log(1-4\delta_0^2)+2\delta_0^2
\approx4.440285.
\end{aligned}
\tag{12}
$$

In particular the original $e^{-2s}$ estimate is replaced by a logarithmic cost in $s/N^2$, while retaining the same actual ground vector.

## Pauli displacement controls distance from the commutant

Write a unitary matrix uniquely as $g=\sum_{\alpha=0}^3\sigma_\alpha\otimes A_\alpha$, where $\sigma_0=I_2$. The Hilbert--Schmidt conditional expectation onto the commutant is $\mathbb E_Hg=I_2\otimes A_0$. Direct Pauli multiplication gives

$$
\begin{aligned}
\|gy-y\|^2
&=\frac8N\left[a^2\|A_1\|_{\rm HS}^2
+(a^2+b^2)\|A_2\|_{\rm HS}^2+b^2\|A_3\|_{\rm HS}^2\right],\\
r_y(g)&\ge\frac{\kappa}{N}\|g-\mathbb E_Hg\|_{\rm HS}^2,
\qquad\kappa=\frac{2\min(a^2,b^2)}{a^2+b^2}\in(0,1].
\end{aligned}
\tag{13}
$$

The balanced Pauli tuple $a=b$ has $\kappa=1$. A polar unitary of $\mathbb E_Hg$ lies in $H$ and has Frobenius distance from $g$ at most $2\|g-\mathbb E_Hg\|_{\rm HS}$. Thus $r_y(g)\le r$ implies distance at most $2\sqrt{Nr/\kappa}$ from the actual stabilizer. This is the actual matrix commutant, not a scalar trace constraint on $g$.

## Upper bound with the same orbit exponent

For $0<z\le1$, a maximal operator-norm $z$-separated set in $H$ is a $z$-net. Its disjoint radius-$z/2$ balls and (5) bound its cardinality above by $B_m^{-1}(2/z)^{m^2}$. Apply this with $z=\sqrt{r/\kappa}$ when $r\le\kappa$. By (13), the displacement sublevel is contained in the union of normalized Frobenius balls of radius $3z$ around those net points. Equation (7) therefore proves

$$
\boxed{
\mu_G\{r_y(g)\le r\}
\le\min\{1,K_N(r/\kappa)^{\zeta_N}\},
\qquad
K_N=\max\left\{1,\frac{3^{N^2}2^{m^2}D_N}{B_m}\right\}.
}
\tag{14}
$$

For $r\ge\kappa$ the same bound is immediate from $K_N\ge1$. Integrating the distribution function against $se^{-sr}$ gives the full finite-rank upper bound

$$
\boxed{
I_0(s)\le J_y(s)
\le\min\left\{1,
\frac{K_N\Gamma(\zeta_N+1)}{(\kappa s)^{\zeta_N}}
\right\},\qquad s>0.
}
\tag{15}
$$

The value at $s=0$ is bounded by one. The constants in (5), (8) give

$$
\begin{aligned}
\frac{\log K_N}{N^2}&\longrightarrow
C_D=\log(3\pi/2)+\frac14\log(2\pi)+\frac18,\\
C_U&=C_D+\frac38\left(\log(3/8)-1\right)
\approx1.391853.
\end{aligned}
\tag{16}
$$

Consequently, for a fixed positive $\sigma$ and fixed amplitudes,

$$
\boxed{
\begin{aligned}
\liminf_N\frac{\log I_0(\sigma N^2)}{N^2}
&\ge-C_L-\frac38\log(1+\sigma),\\
\limsup_N\frac{\log I_0(\sigma N^2)}{N^2}
&\le\min\left\{0,C_U-\frac38\log(\kappa\sigma)\right\}.
\end{aligned}
}
\tag{17}
$$

The two bounds establish the coefficient $3/8$ of $\log\sigma$ as $\sigma\to\infty$ after the increasing-rank bounds, without assuming the normalized logarithm has a limit at each $\sigma$. The same coefficient is uniform when $\kappa$ stays bounded below. At a commuting endpoint $\kappa\to0$ the stabilizer enlarges, and no uniform continuation of that assertion is made.

## Matrix-order comparison with the thermal factor

The exact physical diagonal is positive and supported on the stabilizer invariant space: $A=P_HAP_H$. The Bochner integral in (2) has operator norm at most $k_{\rm diag}J_y(s)$, because each $U_g$ is unitary and the scalar coefficient is positive. For any vector $v$, apply this bound to $P_Hv$. This proves the stronger matrix-order statement

$$
\boxed{0\le A(y)\le k_{\rm diag}(y)J_y(s)P_H.}
\tag{18}
$$

Let $P$ be any constant full-color Casimir projection. It commutes with $A$ and $P_H$, while $P_H$ commutes with the actual field. Apply (18), followed by scalar spectral Jensen on an eigenbasis of $P\Phi P$ in the simultaneous $P$ and $H$-invariant space. Exactly as in the previous fiber comparison, this gives

$$
\boxed{
\operatorname{Tr}_{P\mathcal F}
\left(PA(y)P\,e^{-2\beta P\Phi(y)P}\right)
\le k_{\rm diag}(y)J_y(s)Z_H(\beta;y).
}
\tag{19}
$$

Here $Z_H$ is the exact Pauli thermal stabilizer trace in [the preceding note, equations (6)--(10)](core-gauge-diagonal-fiber.md#exact-thermal-stabilizer-correlation). Thus its actual field correlation and the new displacement estimate (15) can be used together. No commutation of $P$ with $\Phi$ is required, and the ordinary surviving color complement is included. This does not authorize multiplication by an additional independent Casimir entropy saving; the resulting further color correlation remains a separate problem.

For the original uncompressed field, the actual ground contribution simultaneously gives

$$
\boxed{
\begin{aligned}
e^{-2\beta U(y)}\operatorname{Tr}\left(A(y)e^{-2\beta\Phi(y)}\right)
&\ge k_{\rm diag}(y)
\exp\left[\beta\left(\frac{8Nx}{\sqrt d}-\frac{4d}{N^2}a^2b^2\right)\right]I_0(s),\\
e^{-2\beta U(y)}\operatorname{Tr}_{P\mathcal F}
\left(PA(y)P e^{-2\beta P\Phi(y)P}\right)
&\le k_{\rm diag}(y)e^{-2\beta U(y)}J_y(s)Z_H(\beta;y).
\end{aligned}
}
\tag{20}
$$

The first line uses a genuine eigenvector of the uncompressed field. Its lower bound is not transferred to $P\Phi P$.

## Native implication and remaining gap

For balanced amplitudes and native time $\beta=td$, (11) and the first line of (20) improve the previous joint lower exponent to

$$
\liminf_N\frac1d\log\left[
\frac{e^{-2tdU(y)}\operatorname{Tr}(A(y)e^{-2td\Phi(y)})}{k_{\rm diag}(y)}
\right]
\ge t(8x-x^4)-C_L-\frac38\log(1+\sigma),
\qquad s/N^2\longrightarrow\sigma.
\tag{21}
$$

The bosonic displacement is now retained in the same integral as the true ground overlap, with the correct orbit logarithmic scale. For the ordinary oscillator with fixed parameter $\ell=2\beta h\omega$, the exact displacement parameter is $s=\omega x^2/(h\sinh\ell)$, so $s/N^2\to x^2\ell/(2t\sinh\ell)$. The logarithmic gauge factor at small $t$ therefore has coefficient $3/8$ for this Pauli stratum. The radial action and normalization in $k_{\rm diag}$ remain untouched.

These are pointwise statements. The Pauli orbit still has zero ambient measure, and neither a sufficient neighborhood integral nor actual source capture has been proved. The compressed upper bound (19) is useful for the real capacity target, but the corresponding compressed lower correlation remains unavailable. The full physical kinetic energy can still compensate the negative fiber energy, as the earlier Pauli oscillator calculation demonstrates. No physical heat lower bound, global heat-capacity conclusion or exact point-spectrum statement follows from (21).

## Provenance

The unit entry and the published preceding Pauli fiber note were read in full. Accepted inputs are the actual Pauli normalization, stabilizer, ground Slater vector with nonnegative Kramers overlap, physical diagonal positivity and support, and the exact thermal stabilizer factor. The quadratic fidelity estimate, stabilizer packing, finite Frobenius-ball bound, actual commutant displacement, matching logarithmic exponent and matrix-order product comparison are derived here. The Markdown style skill is applied. No external source, numerical spectral experiment, other unit, forum, AGENTS2.md, shared metadata edit or commit is part of this focused derivation.
