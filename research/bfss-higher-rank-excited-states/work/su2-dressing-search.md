# SU(2) dressed channel search

Date: 2026-10-12. Status: exact finite-matrix form with exploratory Monte Carlo integration; no certified energy bound. All computations described here have finished.

## Purpose

The ordinary SU(3) type $\lambda=(8,8,8,0)$ admits the internal SU(2) channel $\mu=(7,7,3,0)$, as shown in [su2-explicit-threshold.md](su2-explicit-threshold.md). The previous exact two-state upper certificate for its threshold was $41.68549694\ldots$. The SU(3) shape trial's separately sampled energy was $42.3585\pm0.2808$; the quoted uncertainty is a bootstrap standard deviation, not a rigorous error bound. This calculation asks whether retaining all Yukawa powers substantially lowers the internal channel energy too.

## Exact trial

Use $D=27$, $Y=\sqrt\omega X$, $Z_{ja}=Y_{2j-1,a}+iY_{2j,a}$ for $j=1,2$, and

\[
P(Y)=\det(ZZ^T)^2,\qquad
\Psi_{s,\omega}(X)=P(Y)e^{-|Y|^2/2}e^{-sB(Y)}s_2.
\]

Here $s_2$ is the gauge-invariant fermionic highest vector of type $(3,3,3,0)$. The polynomial has degree eight and is harmonic. The state retains exact ordinary type $(7,7,3,0)$ because $B$ is a scalar under the total rotation and gauge actions. Normalizability and the charge domain follow from the Gaussian envelope and the linear growth of the finite matrix $B$. The exponential is evaluated without a fermion-space truncation.

The [polynomial dressed-trial derivation](polynomial-dressed-trial.md) gives the exact dimensionless kinetic functional

\[
T=\frac{43}{4}+\frac{s}{2}\langle b\rangle
+\frac12\langle\mathcal D\rangle
+\left\langle\operatorname{Im}\frac{\nabla P}{P}
\cdot\operatorname{Im}\alpha\right\rangle.
\]

The averages include $|P|^2e^{-|Y|^2}\|e^{-sB}s_2\|^2$. In particular, the polynomial phase term must be retained; applying the constant-seed Gaussian formula would give a different energy. The apparent quotient at a polynomial zero has the division-free weighted numerator given in the derivation. The implementation uses $\nabla_Z\log P=4(ZZ^T)^{-1}Z$ on samples, which avoid those zeros almost surely.

The one-particle Hermitian matrix has size $48$, with a $24$-column vacuum frame. Its exponential, Gram determinant, and first Fréchet derivative determine the norm, Yukawa mean $b$, metric $\mathcal D$, and connection $\alpha$. These are the same exact constructions used in [yukawa-dressed-trial.md](yukawa-dressed-trial.md). The physical energy and analytically optimal width are

\[
E(\omega)=\omega T+\frac{V}{\omega^2}+\frac{b}{\sqrt\omega},
\qquad
\omega^{3/2}=\frac{8V}{\sqrt{b^2+32TV}-b}.
\]

The source also implements the invariant shape factor $e^{-\eta V_4(Y)/|Y|^2}$ using the exact formula in the polynomial derivation. Both recorded runs use $\eta=0$.

## Sampling

Importance sampling uses the exact density proportional to $|P(Y)|^2e^{-\beta|Y|^2}$, rather than placing the polynomial in the importance weight. In the complex polar decomposition $Z=A^{1/2}U$, independently draw $A$ from complex Wishart with seven columns and covariance $I/\beta$, and draw a Haar complex two-frame $U$ in $\mathbb C^3$ with acceptance probability $|\det(UU^T)|^4$. The exact acceptance rate is $1/3$. The other fifteen real coordinates are independent Gaussians of variance $1/(2\beta)$. The remaining importance weight is

\[
\exp\bigl(\log\|e^{-sB(Y)}s_2\|^2-(1-\beta)|Y|^2\bigr).
\]

The polar factorization, rejection law, and normalization are proved in [polynomial-dressed-trial.md](polynomial-dressed-trial.md). No Markov chain or equilibration step is used. Each run retains every sample and uses 400 ordinary bootstrap resamples, recomputing normalized averages and the optimal width. Effective sample size is $(\sum w)^2/\sum w^2$. Bootstrap uncertainty does not control unobserved importance tails or certify a variational upper bound.

## Result

The pilot uses 4096 samples, seed 6908, and $\beta=0.75$.

| $s$ | Estimated energy | Bootstrap SD | Effective sample size |
| --- | --- | --- | --- |
| 0 | 47.2471 | 0.2018 | 1111.7 |
| 0.1 | 35.7471 | 0.0948 | 2340.2 |
| 0.2 | 33.4503 | 0.1653 | 1343.8 |
| 0.3 | 35.8361 | 0.4918 | 19.5 |
| 0.4 | 43.0963 | 1.0196 | 6.3 |

The last two rows have inadequate effective sample size and should not be treated as reliable energy estimates. The smallest pilot estimate also carries selection and importance-sampling uncertainty.

A new independent run fixes $s=0.2$, uses 4096 samples, seed 6909, and $\beta=0.65$. It gives

\[
\begin{aligned}
T&=10.60716061,&V&=307.80265440,&b&=-53.09408187,\\
\omega&=3.47179324,&E&=33.86752683,&\mathrm{ESS}&=2150.36.
\end{aligned}
\]

The bootstrap standard deviation of energy is $0.09690655$, with percentile interval $[33.66421,34.04579]$. The polynomial phase term contributes $1.37339802$ to $T$. The pilot and independent fixed-point estimates differ by $0.4172$, about $2.2$ combined quoted standard deviations; this is retained as a limitation, not hidden by reporting only the lower value. The independent fixed-point result is the primary statistical observation.

The sampled rejection rates are $0.330216$ and $0.335710$, against the exact value $1/3$. In the independent run the direct proposal means for total radius squared, active radius squared, and quartic potential are respectively $33.1813\pm0.1121$, $21.5514\pm0.0899$, and $319.4217\pm2.2587$, against exact values $33.0769$, $21.5385$, and $317.1598$. The pilot's corresponding means are somewhat low: $28.4858\pm0.0951$, $18.5398\pm0.0772$, and $234.8293\pm1.6228$, against $28.6667$, $18.6667$, and $238.2222$.

At $s=10^{-4}$ the determinant formula reproduces the pointwise second moment $8\sum_{I=1}^6|Y_I|^2$ to relative errors below $4.5\times10^{-8}$ in both recorded diagnostics. The undressed norm, Yukawa, metric, and phase assertions pass. These checks support the implementation but are not rigorous quadrature or a new proof of the trial formula.

## Reproduction

Run from the repository root with the recorded NumPy 2.5.4 and SciPy 1.18.1 versions:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/su2_dressing_probe.py --samples 4096 --seed 6908 --grid 0 .1 .2 .3 .4 --proposal-alpha .75 > research/bfss-higher-rank-excited-states/work/su2-dressing-result.jsonl
```

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/su2_dressing_probe.py --samples 4096 --seed 6909 --grid .2 --proposal-alpha .65 > research/bfss-higher-rank-excited-states/work/su2-dressing-selected-result.jsonl
```

The source is [su2_dressing_probe.py](su2_dressing_probe.py); the complete [pilot](su2-dressing-result.jsonl) and [fixed-point sample](su2-dressing-selected-result.jsonl) include metadata, every pointwise form contribution, sampler diagnostics, and summaries. The measured runtimes were 13.34 and 5.53 seconds. One BLAS thread is used.

## Implication

The internal channel appears substantially cheaper than the current SU(3) trial. Increasing precision near the existing SU(3) point is therefore unlikely to expose binding; a qualitatively different trial or an exact superspin restriction is more useful. The separate [finite Krylov calculation](su2-krylov-trial.md) supplies the exact upper certificate $\tau_{(8,8,8,0)}\le57977197/1505844<38.502$ independently of this statistical observation. Neither calculation supplies a channel lower bound, a prescribed color-conjugation label, or a new SU(3) eigenstate.
