# Gaussian width curve

Date: 2026-10-12. Status: a bounded common-sample curve of the dominant exterior grades finds no clearly improving width near the completed $\omega=3$ trial. This curve is deliberately partial. It is not a complete Rayleigh quotient, a variational bound, or an exclusion of the Gaussian family.

## Scope

The [complete finite-width calculation](eight-charge-full-energy.md) gives $E(3)=94.70\pm5.12$ statistically. To decide whether a second full run is justified, evaluate

$$
R_{\rm high}(\omega)
=\omega\frac{\frac12\mathbb E\bigl(\|G_{g,7}\|^2+\|G_{g,9}\|^2\bigr)}
{\mathbb E\bigl(\|F_{g,6}\|^2+\|F_{g,8}\|^2\bigr)},
\qquad g=\omega^{-3/2}.
$$

The norm grades $0,2,4$ and energy grades $1,3,5$ are absent. Their contributions depend on $\omega$. Consequently $R_{\rm high}$ has no asserted upper or lower relation to the full energy, and its ordering of widths need not persist after the omitted grades are included.

Use $128$ common bosonic points with seeds $3691000$ through $3691127$, the radial importance distribution from the full calculation, and four common Haar frames at each point. The fermion sums for grades $6,8,9$ are exact; grade $7$ uses positive outer sampling with deterministic amplitudes. The $\omega=3$ records are reused directly from the first $128$ samples of the existing $512$-point high-grade block. The smaller subset explains why its partial ratio differs from the full production sample and from the full energy; neither number replaces the completed result.

## Result

The [coarse curve](eight-charge-partial-width-curve.jsonl) at widths $1,2,3,4,6$ took $48.03$ seconds with three workers. The [local refinement](eight-charge-partial-width-refinement.jsonl) added widths $2.5,3.5,4.5$ in $35.99$ seconds, again reusing the width-three samples. Every uncertainty below is a delta-method standard error. The paired difference uses the common points and frames.

| Width $\omega$ | Partial ratio $R_{\rm high}$ | Paired difference from partial $\omega=3$ |
|---:|---:|---:|
| 1 | $505.19\pm64.83$ | $+405.63\pm64.99$ |
| 2 | $124.58\pm10.35$ | $+25.02\pm6.93$ |
| 2.5 | $103.93\pm8.76$ | $+4.37\pm2.48$ |
| 3 | $99.56\pm8.32$ | $0$ |
| 3.5 | $99.69\pm8.48$ | $+0.13\pm2.07$ |
| 4 | $102.13\pm9.07$ | $+2.57\pm3.93$ |
| 4.5 | $106.22\pm9.90$ | $+6.66\pm5.67$ |
| 6 | $125.21\pm12.93$ | $+25.65\pm10.28$ |

The shallow region is near $3$–$3.5$. No tested width produces a clear improvement in this partial calculation, so these data do not motivate another costly full run at a new width. This is a resource-allocation conclusion, not a statement about every width or the omitted grades. The intervals $(1/4,1)$ and $(6,10)$ were not scanned, and the existing analytic bounds outside $(1/4,10)$ remain a separate result.

The [driver](eight_charge_width_curve.py) records every point, contribution, complex grade-seven amplitude, seed, importance weight, and reuse flag. Its bootstrap uses paired resampling across widths. Reproduce from the unit root:

```sh
uv run --no-project --with numpy --with scipy --with opt_einsum python work/eight_charge_width_curve.py --samples 128 --width 1 2 3 4 6 --frames 4 --workers 3 --seed 3691000 --reuse work/eight-charge-positive-stratified-result.jsonl --output work/eight-charge-partial-width-curve.jsonl
uv run --no-project --with numpy --with scipy --with opt_einsum python work/eight_charge_width_curve.py --samples 128 --width 2.5 3 3.5 4.5 --frames 4 --workers 3 --seed 3691000 --reuse work/eight-charge-positive-stratified-result.jsonl --output work/eight-charge-partial-width-refinement.jsonl
```

## Coupling reuse

The [shared-coupling module](eight_charge_shared_coupling.py) reuses the exact quadratic dependence of the high-grade input jets. The symbols and their Jacobians are affine in $g$; the contracted scalars, replacement vectors, and their spatial derivatives have degree at most two. Three deterministic coefficient nodes determine these quadratic inputs. This does not interpolate complete amplitudes, and contains no inner Monte Carlo estimate. The determinants at each requested coupling are evaluated directly.

For five fresh widths and two common frames, the [bounded comparison](eight-charge-shared-coupling-result.json) reduces warm execution from $0.9502$ to $0.7455$ seconds per bosonic point, a factor of $1.275$. Norm and amplitude comparisons have relative errors below $2.8\times10^{-15}$. Peak resident memory was about $649$ MiB. The initial three-model cache costs $0.271$ seconds. When only three fresh widths are needed and the others can be reused, the original direct driver is at least competitive; therefore the completed refinement reused its existing width-three sample and directly evaluated only its three new widths.

The full amplitude is a higher-degree polynomial: $F_{g,k}$ has degree at most eight and $G_{g,k}$ degree at most nine. In particular, $F_{g,8}$ and $G_{g,9}$ are divisible by $g^2$, but $F_{g,6}$ and $G_{g,7}$ may start at $g$. The quadratic cache should not be mistaken for the full coupling polynomial.

## Polynomial continuation

The [coefficient forest implementation](eight-charge-forest-polynomial.md) now propagates coupling coefficients through the deterministic contractions themselves. It splits each singleton and pair block into its degree-zero and degree-one part and treats each cubic derivative block as a pure factor of $g$. Binary polynomial tensor contractions and exterior products return the ascending coefficient array of the complete amplitude, while sharing the forest traversal and caches. No coupling interpolation or stochastic inner estimator is used.

Both completed lowest-grade benchmarks are affordable:

| Word and grade | Full coefficient array | One fixed coupling | Relative comparison error |
|---|---:|---:|---:|
| Eight charges, grade 0 | $5.102$ s for nine coefficients | $1.95$–$2.06$ s | $1.48\times10^{-15}$ |
| Ninth adjoint charge, grade 1 | $34.624$ s for ten coefficients | $13.524$ s | $1.75\times10^{-16}$ |

The primitive coefficient cache occupies $6.65$–$7.47$ MB, excluding other caches and intermediates. Both constant coefficients vanish exactly in the computed arrays. The coefficient pass costs about $2.56$ fixed-coupling evaluations at these points, predicting roughly a factor $3.5$ saving over nine separate evaluations. Other grades and a full integrated polynomial curve have not been benchmarked by this extension. The [norm record](eight-charge-forest-polynomial-result.json) and [energy record](eight-charge-forest-polynomial-energy-result.json) retain every coefficient and comparison. No additional outer integration was launched after these feasibility measurements.

Once such coefficients $a_r(X,Q)$ are available, bosonic inversion gives

$$
a_r(-X,Q)=(-1)^{n+r}a_r(X,Q)
$$

for a word of $n$ charges. Therefore its antithetic positive observable can be evaluated without another forest calculation:

$$
\frac12\bigl(|a(g;X,Q)|^2+|a(g;-X,Q)|^2\bigr)
=\left|\sum_{r\ \mathrm{even}}a_rg^r\right|^2
+\left|\sum_{r\ \mathrm{odd}}a_rg^r\right|^2.
$$

This retains positivity while removing the odd powers of $g$ from the integrated estimator. A future complete width curve would still require integrating every exterior grade; polynomial reuse alone does not perform that integral.
