# Gaussian noise memory and the retained cancellation

The exact auxiliary-noise representation of the balance-penalized fermion propagator has a Gaussian polar memory for each noise realization. Its changing-Schatten entropy identity remains exact: the noise acts by instantaneous unitary left multiplication and has no direct Schatten drift. This does not make the noise average Gaussian.

At native time $\beta=td$, the auxiliary noise has one-particle strength $\kappa/\beta$. On every capped bosonic path, the mean change of the full-Fock memory entropy per color dimension is $O(\sqrt{\kappa/\beta}+\kappa/\beta)$. Therefore, throughout the source-compatible range $\kappa=o(d)$, taking absolute values before averaging the auxiliary noise cannot yield a new fixed extensive gain over the unpenalized Gaussian-memory bound. The coherent cancellation between the noisy Gaussian propagators must be retained if this representation is to exploit the penalty at that scale.

This is a limitation of that specific upper-bound procedure, not a lower bound on the genuine penalized heat. The exact noisy representation remains valid and preserves the relevant cancellation. This batch-82 derivation uses [the noise representation](core-balance-noise-representation.md) and the complete Gaussian entropy normalization in [the chronological memory theorem](core-thermal-path-entropy.md). The own-unit entry was reread in full; no other unit, forum, `AGENTS2.md`, or unchanged certificate was accessed.

## Conditional noisy path

Fix an actual continuous bosonic path on $0\le s\le\beta$ in the bounded native cap. All matrices below are conditional on that path. Use

$$
B_s=\Phi_s+2U_sI,\qquad
\beta\,2\Phi_s=\mathcal Q(G_s),\qquad
\sup_s\|G_s\|\le L,
\qquad m=16d.
\tag{1}
$$

The full Fock dimension is $2^{m/2}$. Let $W_s$ be a real auxiliary Wiener process independent of the bosonic path. The exact noisy fermion propagator solves the Itô equation

$$
d\mathcal U_s=
-(2\Phi_s+\kappa B_s^2)\mathcal U_s\,ds
+i\sqrt{2\kappa}\,B_s\mathcal U_s\,dW_s,
\qquad \mathcal U_0=I.
\tag{2}
$$

Equivalently, its Stratonovich drift is $-2\Phi_s$. For a continuous deterministic coefficient path this equivalence is understood through the displayed Itô equation; no differentiability of the bosonic path is needed. Its expectation is exactly the chronological propagator for $2\Phi_s+\kappa B_s^2$. The scalar bosonic factor $e^{-2\int U_sds}$ remains outside this fermion propagator in the complete native heat path.

The scalar part $2U_sI$ of the noise contributes a unit-modulus phase. After removing that phase, every realization is a product of quadratic CAR exponentials. Thus its positive polar powers are Gaussian even though their noise average, and the original penalized evolution, generally are not.

## Exact noisy Schatten identity

The right Gram has no martingale term. Direct Itô multiplication gives

$$
\boxed{\qquad
d(\mathcal U_s^*\mathcal U_s)
=-4\mathcal U_s^*\Phi_s\mathcal U_s\,ds.
\qquad}
\tag{3}
$$

The two drift terms involving $\kappa B_s^2$ cancel its quadratic variation exactly. This proves that the changing-Schatten calculation can be made with an absolutely continuous Gram, without suppressing an Itô correction.

Set

$$
\rho_s=\frac{e^{-2\beta\Phi_s}}{Z_s},\qquad
Z_s=\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi_s},\qquad
\sigma_s^\kappa=
\frac{(\mathcal U_s\mathcal U_s^*)^{\beta/(2s)}}
{\operatorname{Tr}(\mathcal U_s\mathcal U_s^*)^{\beta/(2s)}},
\qquad
\mathcal E_\kappa=
\frac1\beta\int_0^\beta D(\sigma_s^\kappa\Vert\rho_s)\,ds.
\tag{4}
$$

The proof of the accepted entropy identity now applies pathwise using (3), with its left memory state recovered by cyclicity. It gives exactly

$$
\boxed{\qquad
\log\|\mathcal U_\beta\|_1
=\frac1\beta\int_0^\beta\log Z_s\,ds-\mathcal E_\kappa.
\qquad}
\tag{5}
$$

The initial Schatten limit is zero. Indeed the singular values of $\mathcal U_s$ are bounded above and below by $e^{\pm2s\sup\|\Phi\|}$, independently of the unitary noise, so the same argument as for the deterministic identity applies. No positivity of the chronological trace is assumed.

## Actual one-particle strength

Use the one-particle conjugation convention of the Gaussian memory theorem. After suppressing the scalar phase, the noisy matrix $R_s^\kappa$ obeys

$$
\begin{aligned}
dR_s^\kappa
&=R_s^\kappa\frac{G_s}{\beta}\,ds
-i\frac{\sqrt{\kappa/2}}\beta R_s^\kappa G_s\circ dW_s\\
&=R_s^\kappa
\left(\frac{G_s}\beta-\frac{\kappa G_s^2}{4\beta^2}\right)ds
-i\frac{\sqrt{\kappa/2}}\beta R_s^\kappa G_s\,dW_s.
\end{aligned}
\tag{6}
$$

The factor and right-multiplication order follow from $\Phi_s=\mathcal Q(G_s)/(2\beta)$ and the conjugation convention. For $\theta=s/\beta$, unitary noise increments and the bounded Hermitian drift give the pathwise singular-value bounds

$$
\|R_s^\kappa\|,\ \|(R_s^\kappa)^{-1}\|\le e^{L\theta},
\qquad
\widehat G_s^\kappa=
\frac1{2\theta}\log[(R_s^\kappa)^*R_s^\kappa],
\qquad
\|\widehat G_s^\kappa\|\le L,
\qquad
\sigma_s^\kappa=\varrho_{\widehat G_s^\kappa}.
\tag{7}
$$

These inequalities can be obtained on products of exact unitary noise increments and Hermitian drift increments, then passed to the stochastic limit. They do not depend on the auxiliary sample. Let $R_s^0$ be the deterministic unpenalized evolution and put $r=\kappa/\beta$.

The following conditional mean-square estimate is uniform over all bounded coefficient paths in (1):

$$
\boxed{\quad
\mathbb E_W\|R_s^\kappa-R_s^0\|_{\rm HS}^2
\le m e^{2L\theta}
\left(rL^2\theta+\frac{r^2L^4\theta^2}{8}\right).
\quad}
\tag{8}
$$

For a direct proof, let $V(u,s)$ be the deterministic right evolution generated by $G_s/\beta$, with $\|V(u,s)\|\le e^{L(s-u)/\beta}$, and set $a=\sqrt{\kappa/2}/\beta$. Variation of constants in (6) gives

$$
\begin{aligned}
R_s^\kappa-R_s^0
={}&-ia\int_0^sR_u^\kappa G_uV(u,s)\,dW_u\\
&-\frac{a^2}{2}\int_0^sR_u^\kappa G_u^2V(u,s)\,du.
\end{aligned}
\tag{9}
$$

The future factor $V(u,s)$ is deterministic under the conditional bosonic path, so the stochastic integrand is adapted to the auxiliary noise. Itô isometry, Cauchy–Schwarz for the ordinary integral, $\|G\|_{\rm HS}\le\sqrt m L$, and (7) prove (8). All stochastic estimates here are conditional on the original bosonic path; no weighted bosonic-path probability is assumed.

## Memory comparison

The positive matrices $(R_s^\kappa)^*R_s^\kappa$ and $(R_s^0)^*R_s^0$ have spectra in $[e^{-2L\theta},e^{2L\theta}]$. The resolvent formula for the logarithm and (7) give

$$
\|\widehat G_s^\kappa-\widehat G_s^0\|_{\rm HS}
\le\frac{e^{3L\theta}}\theta
\|R_s^\kappa-R_s^0\|_{\rm HS}.
\tag{10}
$$

Taking square roots in (8) and integrating the resulting $\theta^{-1/2}$ bound proves

$$
\boxed{\quad
\int_0^1\mathbb E_W
\|\widehat G_{\beta\theta}^\kappa-
\widehat G_{\beta\theta}^0\|_{\rm HS}\,d\theta
\le\sqrt m\,e^{4L}
\left(2L\sqrt r+\frac{L^2r}{\sqrt8}\right).
\quad}
\tag{11}
$$

There is no nonintegrable initial-memory singularity in this $L^1$ estimate.

The exact Gaussian entropy formula also gives a useful Lipschitz bound. If $\|H_0\|,\|H_1\|,\|G\|\le L$, then

$$
\boxed{\quad
|D(\varrho_{H_1}\Vert\varrho_G)
-D(\varrho_{H_0}\Vert\varrho_G)|
\le\frac{L\sqrt m}{4}\|H_1-H_0\|_{\rm HS}.
\quad}
\tag{12}
$$

To verify it, write the exact entropy as $\mathcal F(G)-\mathcal F(H)+\tfrac12\operatorname{Tr}(G-H)C_H$. On the trace-free Gaussian Lie algebra its differential in $H$ is $\tfrac12\operatorname{Tr}(G-H)DC_H[\dot H]$. The divided differences of the logistic function give $\|DC_H\|_{{\rm HS}\to{\rm HS}}\le1/4$. Finally $\|G-H\|_{\rm HS}\le2L\sqrt m$ throughout the segment, proving (12).

Combining (11)–(12), with $m=16d$, yields

$$
\boxed{\quad
\mathbb E_W|\mathcal E_\kappa-\mathcal E_0|
\le d\,\epsilon_L(r),\qquad
\epsilon_L(r)=e^{4L}
\left(8L^2\sqrt r+\sqrt2L^3r\right).
\quad}
\tag{13}
$$

This is an unconditional auxiliary-noise estimate for each fixed capped bosonic path. In particular, at $\beta=td$ and $\kappa_N=o(d)$, its right side is $o(d)$ for fixed native time and cap.

## What a noise triangle loses

Let $T_\beta^0$ be the unpenalized chronological fermion propagator on the same bosonic path. Equations (5) and (13), followed by scalar Jensen for $e^{-x}$, give

$$
\boxed{\quad
\mathbb E_W\|\mathcal U_\beta\|_1
\ge\|T_\beta^0\|_1
\exp[-d\epsilon_L(\kappa/\beta)].
\quad}
\tag{14}
$$

On the other hand, the exact penalized propagator is $T_\beta^\kappa=\mathbb E_W\mathcal U_\beta$, so the noise-triangle upper comparison is

$$
|\operatorname{Tr}T_\beta^\kappa|
\le\|T_\beta^\kappa\|_1
\le\mathbb E_W\|\mathcal U_\beta\|_1.
\tag{15}
$$

Equation (14) is a lower bound on the rightmost upper-bound procedure in (15). It is not a lower bound on the genuine penalized propagator, its chronological trace, or the physical heat. For $\kappa=o(d)$ that procedure cannot improve the unpenalized trace-norm comparison by a new factor $e^{-cd}$ with fixed $c>0$, uniformly on the capped paths. The statement persists after multiplication by the positive bosonic action weight and integration over the original killed paths, because (14) is uniform and pointwise in those paths.

The cancellation which (15) drops can be recorded exactly by

$$
\mathfrak C_\kappa[Y]=
\frac{\|\mathbb E_W\mathcal U_\beta\|_1}
{\mathbb E_W\|\mathcal U_\beta\|_1}\in[0,1].
\tag{16}
$$

There can be additional polar cancellation in the chronological trace. Neither factor is controlled by (13).

For a constant bosonic path, all instantaneous fields commute and the distinction is explicit:

$$
\mathcal U_\beta
=e^{-2\beta\Phi}e^{i\sqrt{2\kappa}\,B W_\beta},
\qquad
\mathcal E_\kappa=\mathcal E_0=0,
\qquad
\boxed{\mathfrak C_\kappa=q_\kappa
=\frac{\operatorname{Tr}e^{-2\beta\Phi-\beta\kappa B^2}}
{\operatorname{Tr}e^{-2\beta\Phi}}.}
\tag{17}
$$

Thus all of the frozen balance gain lies in auxiliary-noise cancellation in this example, while the noisy Gaussian memory has no gain at all. For moving noncommuting paths the same exact representation retains both mechanisms, but the frozen expression in (17) no longer evaluates their cancellation.

## Scope

The exact representation permits Gaussian CAR calculations for each auxiliary sample, while preserving the full original Fock module, scalar phase and bosonic history. The estimate above identifies a quantitative limit of taking its absolute value too early at precisely the penalty range allowed by the actual source Gram. It does not rule out an effective cancellation estimate, a positive replica estimate retaining the original scalar phase, or the genuine moving quadratic dual comparison in [the clipped-dual heat construction](core-joint-clipped-dual-heat.md).

No spatial source, covariance, environment or zero-frequency mode was removed in this calculation. It changes neither the actual source assumptions nor the relative depletion requirement of the preceding two-temperature source theorem. The complete joint heat and the increasing-rank finite-mass point-spectrum question remain unresolved.
