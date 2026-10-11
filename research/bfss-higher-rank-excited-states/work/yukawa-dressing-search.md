# Yukawa dressing search

Date: 2026-10-12. Status: exploratory statistical evaluation of an exact physical trial family; no certified subthreshold energy or eigenvalue is obtained. The exact functional, symmetry and domain derivations are in [yukawa-dressed-trial.md](yukawa-dressed-trial.md). All calculations use the specified SU(3) normalization and ordinary Spin(9) type $(8,8,8,0)$.

## Result

Retaining all Yukawa powers substantially lowers the numerical trial energy compared with the approximately $69.06$ value of the complete seed/Yukawa-image radial family. A pure Gaussian amplitude gives energy about $44.2$ near dimensionless dressing $s=0.175$. Adding the invariant amplitude $\exp[-\eta V_4(Y)/|Y|^2]$ gave a selected candidate at $(s,\eta)=(0.2,0.5)$. A separate fixed-parameter sample estimates

$$
\boxed{\mathcal E(0.2,0.5)\simeq42.3585,
\qquad \text{bootstrap standard deviation }0.2808.}
$$

Its effective sample size is about 761 out of 4096, and the ordinary bootstrap percentile interval is $[41.8045,42.8993]$. These are sampling diagnostics, not rigorous integration bounds. The actual threshold is already known to satisfy the exact upper bound

$$
\tau_{(8,8,8,0)}\leq
\frac{29724-\sqrt{17744953}}{612}
=41.68549694\ldots
$$

from [su2-explicit-threshold.md](su2-explicit-threshold.md). The selected numerical trial therefore supplies no demonstrated binding margin. Even an exactly evaluated trial below this particular upper bound would not suffice: binding requires a lower bound on the actual threshold, which may be smaller.

The family is not analytically excluded. The calculation resolves the apparent favorable crossing in the smaller exploratory sample into a candidate whose separate estimate is higher. It does not locate the global minimum over dressing or shape parameters and does not prove that no better member exists.

## Finite-matrix implementation

The [source](yukawa_dressing_probe.py) constructs real symmetric $16\times16$ gamma matrices from an exact anticommuting set of real Pauli tensor products. It verifies every Clifford relation and the isotropy of the annihilator frame. The color structure constants are imported from the existing trace-orthonormal implementation in [moment_map_probe.py](moment_map_probe.py).

At a sampled $Y\in\mathbb R^{9\times8}$, let $h=iM(Y)$, diagonalize it once, and rotate the 72 constant derivative matrices into that basis. The same diagonalization serves every sampled value of $s$. The exponential Fréchet divided difference is evaluated as

$$
s\,e^{s(h_i+h_j)/2}
\operatorname{sinhc}\!\left(s(h_i-h_j)/2\right),
$$

using its continuous power series near zero. A Cholesky factor of the positive Gram matrix gives the orthonormal frame and the exact first-derivative kinetic expression. The calculation uses neither a truncated exponential nor a Fock-space truncation. Floating-point roundoff is not enclosed by interval arithmetic.

For shape reweighting, each sample retains

$$
\log\mathcal Z_s,\quad b_s,\quad\sum_k\mathcal D_k,
\quad V_4,\quad f=V_4/r^2,\quad |\nabla f|^2,
\quad\nabla f\cdot\operatorname{Re}\alpha.
$$

The kinetic coefficient follows the integrated identity (37) in the exact note. For every $(s,\eta)$, the width is minimized analytically using its equation (28). Thus the reported energy includes width optimization but no additional numerical optimizer over $s$ or $\eta$.

The executable diagnostic checks the undressed norm, zero Yukawa expectation and zero derivative metric, and checks the small-$s$ norm against the exact pointwise second moment $12\sum_{I\leq6,a}(Y_I^a)^2$. The independent two-mode Fock identity check belongs to the preceding formula derivation and was not repeated. BLAS thread counts are fixed to one. The runs used NumPy 2.5.4 and SciPy 1.18.1 through `uv`.

## Sampling method

For independent coordinates of proposal variance $v$, the unnormalized target log weight, up to a sample-independent constant, is

$$
\log w_{s,\eta}(Y)
=\log\mathcal Z_s(Y)-2\eta f(Y)
-\left(1-\frac1{2v}\right)|Y|^2.
$$

Every coefficient is estimated by its self-normalized weighted sample mean. Effective sample size is $(\sum w)^2/\sum w^2$. Four hundred ordinary bootstrap resamples repeat the ratio estimates and analytic width optimization. Common samples correlate grid points; minima selected from them have selection bias. Bootstrap intervals do not control an unsampled importance tail and are not confidence certificates for the variational theorem.

An optional exploratory control variate replaces the raw potential mean by

$$
\widehat{\mathsf V}_{\rm cv}
=\widehat{\mathsf V}_{\rm target}
+216-\widehat{\mathsf V}_{\rm base}.
$$

The base mean uses weights for the undressed variance-$1/2$ Gaussian. This fixes the zero-dressing potential exactly in the original proposal and is asymptotically consistent, but broad proposals gave poor base overlap and increased uncertainty. Therefore the expanded run's raw energy, and the later runs without this correction, are used for the substantive comparison. Both versions are retained in the expanded record. In particular its corrected value $41.9191$ at $s=0.175$ is not adopted as evidence of binding; its raw value is $44.1679$.

## Pilot and expanded sample

The first [pilot record](yukawa-dressing-result.jsonl) contains 256 Gaussian samples with seed 6904 and proposal variance $1/2$, at $s=0,.025,.05,.1,.15,.2,.3$. It uses the potential control variate. The undressed optimized energy is the exact value $54\sqrt[3]3=77.88147680\ldots$. At $s=.15$, the estimate is $46.2925$ with effective sample size 18; at $.2$ and $.3$, the effective sizes are only 4.75 and 1.55. These strong-dressing pilot values are inadequate for a threshold comparison.

The [expanded record](yukawa-dressing-expanded-result.jsonl) uses 2048 independent samples, seed 6905, variance $.75$, and a narrower dressing grid. The direct ratio estimates are:

| $s$ | Raw energy | Bootstrap standard deviation | Effective sample size |
| ---: | ---: | ---: | ---: |
| .100 | 51.4994 | .2922 | 395 |
| .125 | 47.3319 | .2260 | 658 |
| .150 | 44.8729 | .2141 | 853 |
| .175 | 44.1679 | .2715 | 595 |
| .200 | 44.8682 | .4762 | 134 |

The recorded `omega` field accompanies the optional corrected estimator used in that historical run; `raw_energy` separately minimizes width with the raw coefficients. The latter is the direct energy reported in this table. The base control mean has effective size about 91 and differs appreciably from its known value, explaining the larger corrected-estimator uncertainty.

## Shape sample

The [shape record](yukawa-shape-result.jsonl) uses 1024 new samples with seed 6906, variance $.65$, $s=.125,.15,.175,.2$, and $\eta=0,.1,.25,.5,1$. No potential control variate is used. Representative estimates are:

| $s$ | $\eta$ | Energy | Bootstrap standard deviation | Effective sample size |
| ---: | ---: | ---: | ---: | ---: |
| .150 | 0 | 44.6715 | .3139 | 369 |
| .150 | .5 | 44.2454 | .5632 | 255 |
| .175 | 0 | 43.1323 | .5306 | 137 |
| .175 | .5 | 42.3879 | .4370 | 276 |
| .200 | 0 | 43.1347 | .9122 | 48 |
| .200 | .5 | 41.2358 | .6561 | 126 |

The last point is the lowest estimate in that finite grid. It lies slightly below the known threshold upper certificate, but its uncertainty and selection from the same sample prevent interpreting this crossing as a result. Several $\eta=1$ points also have low effective sizes. All 20 summaries, including these weak-overlap cases, remain in the record.

The [separate selected-point record](yukawa-selected-result.jsonl) fixes $(s,\eta)=(.2,.5)$ before generating 4096 new samples, seed 6907 and variance $.75$. It gives

$$
\mathsf T=21.30414576,\qquad
\mathsf V=429.79553475,\qquad
\mathsf b=-120.01309034,\qquad
\omega_*=2.96208914.
$$

Its energy and uncertainty are those quoted at the start. The approximately 1.12 upward change from the exploration estimate is compatible with the earlier sample's uncertainty and illustrates the need to separate parameter selection from evaluation. No further parameter scan was run in this batch.

## Reproduction

The current source includes every stage's options. It now records shape quantities in every sample, including when the shape grid consists only of zero. The pilot's historical rows contain the first five fields; the expanded rows additionally contain the base log weight; later records contain all nine fields named in their metadata. The numerical formulas for those shared fields are unchanged.

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/yukawa_dressing_probe.py --samples 256 --seed 6904 --control-variate
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/yukawa_dressing_probe.py --samples 2048 --seed 6905 --grid .1 .125 .15 .175 .2 --proposal-variance .75 --control-variate
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/yukawa_dressing_probe.py --samples 1024 --seed 6906 --grid .125 .15 .175 .2 --proposal-variance .65 --shape-grid 0 .1 .25 .5 1
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/yukawa_dressing_probe.py --samples 4096 --seed 6907 --grid .2 --proposal-variance .75 --shape-grid .5
```

Output is JSONL, containing diagnostics, every sampled scalar record, and summaries. Gaussian configurations are reproducible from the recorded seed and the initial diagnostic draw. These commands reproduce research estimates, not a proof-verification gate. The exact trial functional may be useful in future work, but a certified energy below a genuine threshold lower bound is still missing.
