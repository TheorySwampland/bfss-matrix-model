# Frequency-resolved prefix defect and actual Gibbs curvature

## Result

The actual Gaussian prefix defect admits an exact positive decomposition by current excitation frequency. This replaces the operator-cap comparison by a frequency-weighted graph velocity and positive within-band occupation terms. The corresponding actual diffusion noise has a lower bound involving the radius, with no operator-norm cap.

There is a second cap-free estimate with a complete Itô interpretation. The exact $50N$ Casimir eigenvalue of the current linear BFSS field and the sharp $16N$ gap give a lower bound on the curvature of its regularized ground energy. The actual scalar-well gate makes this forcing uniformly extensive without using the color cap. Its balance with prefix response and the actual Gibbs drift is recorded below.

Neither result by itself proves a stronger weighted heat rate. A finite actual Gaussian-prefix example shows that the moving frequency metric can have negative curvature in a current Cartesian direction. Its metric-derivative terms cannot be discarded in an Itô argument. These are batch-86 forward derivations, pending independent review.

## Exact prefix response

Use native time, $d=N^2-1$, $m=16d$, and the actual one-particle field $a_y=2d\delta A_y$, $\delta=(Nd)^{-1/2}$. Let $R'=Ra(Y)$ and let $P$ be the graph projector of $(R^*,I)^T$ as in [the graph calculation](core-thermal-gibbs-graph.md). Write $J$ for its upper-left block, $S=2J-I$, $K=\operatorname{diag}(a,0)$ and $Q=P'$. Then

$$
\boxed{
S'=a-SaS,\qquad
\ell=\operatorname{Tr}|a|-\operatorname{Tr}Sa,\qquad
2\|Q\|_{\mathrm{HS}}^2
=\operatorname{Tr}(a^2-SaSa).
}
\tag{1}
$$

Indeed $J'=aJ+Ja-2JaJ$. Here $S=\tanh(\log(R^*R)/2)$ is the actual prefix polarization. It is not assumed to be the current thermal polarization, and every soft mode remains present.

## Exact frequency decomposition

In a current eigenbasis of $K$, with eigenvalues $\nu_i$, define

$$
\Omega=[K,P]=(I-2P)Q,\qquad
\mathcal W(K,P)
=\sum_{i,j}
\frac{|\Omega_{ij}|^2}{|\nu_i|+|\nu_j|},
\qquad
f_{ij}=\frac{|\nu_i\nu_j|}{|\nu_i|+|\nu_j|}.
\tag{2}
$$

Every term with zero denominator is defined as zero. The complete defect is exactly

$$
\boxed{
\begin{aligned}
\ell={}&\mathcal W(K,P)
+4\sum_{\nu_i,\nu_j>0}f_{ij}|(I-P)_{ij}|^2\\
&+4\sum_{\nu_i,\nu_j<0}f_{ij}|P_{ij}|^2.
\end{aligned}}
\tag{3}
$$

To prove this, use $(\nu_i-\nu_j)^2=(|\nu_i|+|\nu_j|)^2-4(\nu_i\nu_j)_+$, $\sum_j|P_{ij}|^2=P_{ii}$, and $\ell=2(\operatorname{Tr}K_+-\operatorname{Tr}PK)$. On the positive band, expanding $|(I-P)_{ij}|^2$ supplies the missing diagonal terms. All remaining terms are nonnegative. Formula (3) is invariant under basis changes inside degenerate eigenspaces.

For a native half path of duration $T=t/2$, the exact integrated prefix identity in [the Gibbs observability note](core-thermal-gibbs-observability.md) consequently gives

$$
\boxed{
\mathcal E_{\rm half}
\ge\frac14\int_0^T\mathcal W(K_u,P_u)\,du-4d\log2.
}
\tag{4}
$$

The positive remainder in (3), and the nonnegative instantaneous thermal remainder in the prefix identity, can both be retained. No operator-cap constant occurs in (3) or (4).

## Frequency-weighted innovation

For $\rho>0$ put $H_\rho=(K^2+\rho^2I)^{1/2}$ and $\mathcal S_{H_\rho}(X)=H_\rho X+XH_\rho$. The regularized metric $\|X\|_\rho^2=\langle X,\mathcal S_{H_\rho}^{-1}X\rangle_{\mathrm{HS}}$ has denominators $h_i+h_j$ in the $K$ eigenbasis, where $h_i=(\nu_i^2+\rho^2)^{1/2}$. Thus $\|\Omega\|_\rho^2\le\mathcal W(K,P)\le\ell$.

Let $a_j=a_{e_j}$ be the actual native Cartesian directions and $K_j=\operatorname{diag}(a_j,0)$. Under the actual scalar Gibbs bridge, or any finite-entropy tilt with the same diffusion coefficient, $dY=b\,du+\sqrt{2/d}\,dW$. Because $P$ has finite variation, the diffusion directions of $\Omega=[K,P]$ are $[K_j,P]$. Their weighted trace satisfies

$$
\boxed{
\frac2d\sum_j\|[K_j,P]\|_\rho^2
\ge\frac{64}{3}\,
\frac{d}{\sqrt{|y|^2+\rho^2/32}}.
}
\tag{5}
$$

Here is an explicit moment proof. The accepted sharp graph-noise bound and actual coordinate identities give

$$
\begin{aligned}
\sum_j\|[K_j,P]\|_{\mathrm{HS}}^2&\ge256d^2,\\
\sum_j a_j^2&=72dI,\qquad
\operatorname{Tr}a_y^2=128d|y|^2,\\
\sum_j\|\mathcal S_{H_\rho}[K_j,P]\|_{\mathrm{HS}}^2
&\le147456d^2|y|^2+4608\rho^2d^2.
\end{aligned}
\tag{6}
$$

For the last line, write $\Omega_j=[K_j,P]$. The inequalities $\sum_j\|K\Omega_j\|_{\mathrm{HS}}^2\le288d\operatorname{Tr}a^2$ and $\sum_j\|\Omega_j\|_{\mathrm{HS}}^2\le1152d^2$ follow by expanding the commutator, using $P\le I$ and $\sum K_j^2=72d\,\operatorname{diag}(I,0)$. Then $\|\mathcal S_{H_\rho}\Omega_j\|_{\mathrm{HS}}^2\le4\|H_\rho\Omega_j\|_{\mathrm{HS}}^2$ proves (6). Hölder's inequality in the joint matrix-entry and direction indices yields $\sum_j\|\Omega_j\|_\rho^2 \ge(\sum_j\|\Omega_j\|_{\mathrm{HS}}^2)^{3/2}/ (\sum_j\|\mathcal S_{H_\rho}\Omega_j\|_{\mathrm{HS}}^2)^{1/2}$, which is (5).

Equation (5) measures the diffusion covariance in the current metric. It is not the complete Itô drift of $\|\Omega\|_\rho^2$: the metric itself depends on the same stochastic configuration.

## Current ground-energy curvature

Define the regularized current ground trace and its effective soft capacity by

$$
\begin{aligned}
f_\rho(x)&=(x^2+\rho^2)^{1/2},\qquad
r_\rho(x)=\frac{x}{(x^2+\rho^2)^{1/2}},\\
p_\rho(y)&=\frac1m\operatorname{Tr}r_\rho(a_y)^2\in[0,1],\\
\Gamma_\rho(y)
&=\frac1d\Delta_y\operatorname{Tr}f_\rho(a_y)
=\frac4N\sum_{i,a}
D^2\operatorname{Tr}f_\rho(a_y)[B_{ia},B_{ia}].
\end{aligned}
\tag{7}
$$

The actual coordinate scaling in the last equality is $a_{e_{ia}}=2\sqrt{d/N}\,B_{ia}$. For $y\ne0$ there is the cap-free lower bound

$$
\boxed{
\Gamma_\rho(y)
\ge\frac{256}{5}\,
\frac{d}{|y|}\,p_\rho(y)^{3/2}.
}
\tag{8}
$$

The right side is interpreted as zero at $y=0$. To derive it, diagonalize $a$. For each off-diagonal entry put $u_{ij}=|r_\rho(\lambda_i)-r_\rho(\lambda_j)|\le2$ and $v_{ij}=|\lambda_i-\lambda_j|$. The Hessian divided differences are $u_{ij}/v_{ij}$, with their continuous values at degeneracies. Hölder's inequality gives

$$
\sum_B D^2\operatorname{Tr}f_\rho(a)[B,B]
\ge
\frac{\left(\sum_B\|[B,r_\rho(a)]\|_{\mathrm{HS}}^2\right)^{3/2}}
{4\left(\sum_B\|[B,a]\|_{\mathrm{HS}}^2\right)^{1/2}}.
\tag{9}
$$

Indeed apply Hölder to $u^2=(u/v)^{2/3}(u^4v^2)^{1/3}$ with weights $|B_{ij}|^2$, and then use $u^4\le16$. Diagonal Hessian terms are nonnegative and may be retained. The [sharp force Casimir](core-sharp-force-casimir.md) supplies $\sum_B\|[B,r_\rho(a)]\|_{\mathrm{HS}}^2\ge16N\|r_\rho(a)\|_{\mathrm{HS}}^2$, since $r_\rho(a)$ is traceless, and $\sum_B\|[B,a]\|_{\mathrm{HS}}^2=50N\|a\|_{\mathrm{HS}}^2$. The exact $50N$ eigenvalue is used only for the actual linear field $a$, not for its nonlinear function. Substituting these identities, $m=16d$, and $\|a_y\|_{\mathrm{HS}}=8\sqrt2\sqrt d\,|y|$ into (9) proves (8).

## Uniform forcing on the actual well

The actual Yukawa ground magnitude satisfies $\operatorname{Tr}|a_y|=8dG(y)$. Cauchy–Schwarz, written as $\operatorname{Tr}|a|=\operatorname{Tr}|r_\rho(a)|f_\rho(a)$, therefore gives

$$
\boxed{
p_\rho(y)\ge
\frac{G(y)^2}{4(8|y|^2+\rho^2)}.
}
\tag{10}
$$

This is a lower bound on the complete regularized capacity, not an assumption that no mode is soft. On the [actual scalar well](core-scalar-balance-well.md), $|y|^2<3+\epsilon$ and $G(y)>2U(y)+1/8>65/8-2\epsilon$. Thus (8)–(10) imply

$$
\boxed{
\Gamma_\rho(y)\ge c_{\epsilon,\rho}d,\qquad
c_{\epsilon,\rho}
=\frac{256}{5\sqrt{3+\epsilon}}
\left[
\frac{(65/8-2\epsilon)^2}
{4(8(3+\epsilon)+\rho^2)}
\right]^{3/2}>0.
}
\tag{11}
$$

The color-cap parameter does not enter this coefficient. As $\epsilon,\rho\downarrow0$, it tends to $274625/(11520\sqrt2)$, approximately $16.86$. This is a pointwise current-curvature forcing coefficient, not an entropy-rate coefficient.

## Exact Gibbs prefix balance

Let $\ell_\rho=\operatorname{Tr}f_\rho(a)-\operatorname{Tr}Sa$. Along the actual Gibbs diffusion or any finite-entropy tilt, write its complete drift as $b$. The Riccati equation (1), linearity of $a_y$, and Itô's formula give the exact balance

$$
\boxed{
d\ell_\rho
=\left[
\Gamma_\rho-2\|Q\|_{\mathrm{HS}}^2
+\operatorname{Tr}(r_\rho(a)-S)a_b
\right]du+dM_\rho,
}
\tag{12}
$$

where $dM_\rho=\sqrt{2/d}\sum_j \operatorname{Tr}(r_\rho(a)-S)a_j\,dW^j$. No current thermal state has replaced the prefix. The drift $b$ is the actual weighted drift, including any adapted control from a further path tilt.

Put $\mathcal C_\rho(y,b)=\operatorname{Tr}f_\rho(a_y)^{-1}a_b^2$. The contraction property of $S$ implies $\operatorname{Tr}f_\rho(a)(r_\rho(a)-S)^2\le2\ell_\rho$. Consequently

$$
\boxed{
\begin{aligned}
|\operatorname{Tr}(r_\rho(a)-S)a_b|
&\le\sqrt{2\ell_\rho\,\mathcal C_\rho(y,b)},\\
\mathcal C_\rho(y,b)&\le\frac{128d}{\rho}|b|^2,\\
d\langle M_\rho\rangle
&\le\frac{512}{\rho}\ell_\rho\,du.
\end{aligned}}
\tag{13}
$$

For the first line use weighted Hilbert–Schmidt Cauchy–Schwarz. The contraction estimate follows by expanding the square: its trace is at most $2\ell_\rho-\rho^2\operatorname{Tr}f_\rho(a)^{-1}$. The last line uses the actual coordinate map norm $\|a_z\|_{\mathrm{HS}}^2=128d|z|^2$. These estimates involve a regularization scale and the actual frequency-weighted control cost, not an operator-norm cap.

For any nonnegative compactly supported absolutely continuous time weight $w$ and $\gamma>0$, expectation of (12) yields the integrated inequality

$$
\boxed{
\mathbb E\int w\Gamma_\rho\,du
\le
2\mathbb E\int w\|Q\|_{\mathrm{HS}}^2\,du
+\mathbb E\int(|w'|+\gamma w)\ell_\rho\,du
+\frac1{2\gamma}\mathbb E\int w\mathcal C_\rho(Y,b)\,du.
}
\tag{14}
$$

The calculation can first be stopped and then passed to any finite-control-energy tilted law using the [actual drift-entropy identity](core-thermal-gibbs-drift-entropy.md). Endpoints and killing are unchanged. On paths in the actual well, the left side is at least $c_{\epsilon,\rho}d\int w$. Equation (14) records which response and drift terms must pay that forcing; it does not drop them.

Regularization also has an explicit entropy debit: $0\le\ell_\rho-\ell\le m\rho$. Thus the exact half-path prefix identity implies

$$
\mathcal E_{\rm half}
\ge\frac14\int_0^{t/2}\ell_\rho\,du
-2d\rho t-4d\log2.
\tag{15}
$$

Equations (12)–(15) retain the full regularized soft contribution rather than assuming a hard gap. They do not yet turn (11) into a lower bound on the required Gibbs entropy Laplace transform. To overcome the known scalar well, the two-half loss would need a weighted Laplace exponent exceeding $5td/4$, including its startup and regularization debits. The variance-response term in (14), the frequency-weighted drift cost, and the moving-metric terms have not been controlled strongly enough to establish that threshold.

## Why the moving metric needs its own response

The frequency metric in (2) is not convex in the current configuration at fixed prefix. This can occur for an actual finite BFSS prefix. Choose a color matrix with two eigenvalues. On its active adjoint sector, the native fields in two spatial directions are proportional to anticommuting Hermitian involutions $\Gamma_1,\Gamma_2$. Let that active one-particle dimension be $k$, let the common scale be $\lambda_0>0$, and take a previous constant field $\lambda_0\Gamma_2$ for time $u$. Its finite prefix has $S=s\Gamma_2$, $s=\tanh(u\lambda_0)$, while its zero color modes remain retained.

For the current actual Cartesian family $a(z)=\lambda_0(L_1\Gamma_1+z\Gamma_2)$ with $L_1>0$, direct substitution into (2) gives

$$
\boxed{
\mathcal W(z)
=\frac{k\lambda_0}{2}
\left[
\frac{s^2L_1^2}{\sqrt{L_1^2+z^2}}
+(1-s^2)\sqrt{L_1^2+z^2}
\right],
\qquad
\mathcal W''(0)
=\frac{k\lambda_0}{2L_1}(1-2s^2).
}
\tag{16}
$$

The second term is the retained finite-prefix soft contribution from the off-diagonal graph blocks. The curvature is strictly negative once $s>1/\sqrt2$, with no pure-state limit. A short continuous transition to the displayed current field preserves this strict inequality, so the prefix can be realized by continuous actual paths.

The example uses collinear color matrices and has $U=0$; it is not a counterexample inside the scalar well. It establishes a precise response issue: the positive covariance floor (5) cannot be inserted into a constant-metric Itô argument without the derivative and cross terms of the moving metric. In contrast, the complete scalar curvature in (12) already includes its second-derivative contribution explicitly.

## Scope and provenance

The own-unit ENTRY was reread in full. Accepted inputs are the full Gaussian graph and prefix identity, the sharp $16N$ force Casimir, the exact $50N$ eigenvalue for the current linear field, the actual scalar-well gate, and endpoint-resolved Gibbs drift accounting. The positive frequency decomposition, radius-controlled weighted innovation, current ground-curvature estimate, uniform actual-well forcing and regularized Gibbs prefix balance are derived here. A focused helper contributed the frequency decomposition, weighted-noise calculation and finite-prefix negative-curvature example. No independent review, numerical certificate, frozen-current thermal premise, external source, forum, other unit, AGENTS2.md, old-file edit, shared metadata edit or commit is used. No stronger weighted heat rate or resolution of the increasing-rank spectral question is claimed.
