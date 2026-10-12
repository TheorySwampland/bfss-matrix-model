# Complete eight-charge energy

Date: 2026-10-12. Status: the full finite-coupling eight-charge trial and its ninth-charge energy image now have deterministic scalar amplitude evaluators in every exterior grade. A positive outer integration is implemented. The result and its statistical limitation are recorded below; neither the amplitudes nor a statistical quotient alone certify an eigenvalue.

## Trial

Use the exact superspin construction in [eight-charge trial](superspin-eight-charge-trial.md). For the normalized bosonic Gaussian of width $\omega>0$, write $Y=\sqrt\omega X$ and $g=\omega^{-3/2}$. With the common factor $\omega^4$ and the Gaussian removed, let

$$
F_g(Y)=\frac1{16}q_1(g)\cdots q_8(g)s,
\qquad G_g(Y)=q_8(g)^\dagger F_g(Y).
$$

Here the charges are conjugated by the unit Gaussian; the dagger is their adjoint in the Gaussian-weighted inner product, equivalently the conjugate of the physical adjoint charge. The eight parameters are the six middle positive weights followed by the two highest positive weights, in the order fixed by [the common coefficient module](eight_charge_common.py). They mutually anticommute on gauge-invariant states, so $q_8F_g=0$. The normalization $\{q_8,q_8^\dagger\}=2H_g$ gives

$$
E(\omega)=\omega\frac{M(g)}{N(g)},\qquad
N(g)=\int\pi^{-36}e^{-|Y|^2}\|F_g(Y)\|^2\,dY,
\qquad
M(g)=\frac12\int\pi^{-36}e^{-|Y|^2}\|G_g(Y)\|^2\,dY.
$$

The factors $\omega^8$ and the normalized Gaussian measure cancel in this ratio. The source state belongs to exact superspin $(9,9,9,0)$ and canonical conjugation sign $+$. Its norm is nonzero for every $\omega>0$. All contributions of the polynomial $F_g$, including the derivative terms and all powers of $g$, are retained.

## Amplitude

The [forest evaluator](eight-charge-forest.md) evaluates every grade $k=0,2,4,6,8$ of $F_g$ and every grade $k=1,3,5,7,9$ of $G_g$. It expands the Gaussian-conjugated differential word into derivative forests with blocks of size at most three, retains the original fermion order, and sums its deterministic tensor contractions before an absolute square is taken. Cubic color/spin factorization reduces the largest stored block cache to $4.8$ MB. A full lowest-grade amplitude takes about $15$ seconds on the available machine; the other grades are cheaper.

The high grades use [specialized determinant formulas](eight_charge_high_grade.py) and the [grade-seven adjoint formula](eight_charge_adjoint_high_grade.py). At fixed $Y$, [exact fermion summation](eight_charge_high_grade_norm.py) evaluates $\|F_{g,6}\|^2$, $\|F_{g,8}\|^2$, and $\|G_{g,9}\|^2$ together in about $0.01$ seconds. It decomposes the exterior states relative to the span of the eight creator vectors. An adjugate formula avoids an inverse and retains rank-seven configurations. The [high-grade derivation](eight-charge-high-grade-norm.md) gives the exterior decomposition, cofactor signs, rank-seven extension, and APIs. This is an exact finite-dimensional fermion sum, evaluated in complex128 arithmetic; no bosonic integral is performed by this step.

Independent checks include the two-highest-charge boundary, the interacting identity $q_{\rm real}^6=H_g^3$ at $Y=0$, agreement of all ten amplitudes with the dense forest backend, and high-grade amplitude reconstruction at creator rank eight and seven. The largest discrepancy in the last reconstruction is $7.5\times10^{-16}$ relative. See the [forest check](eight-charge-forest-check.json), [backend comparison](eight-charge-forest-factorization-check.json), [high-grade amplitude record](eight-charge-high-grade-result.json), [grade-seven record](eight-charge-adjoint-grade-seven-result.json), and [exact norm record](eight-charge-high-grade-norm-result.json). These floating-point checks do not supply an interval certificate.

Two independent implementations are retained as useful intermediate methods: [sparse normal ordering](eight-charge-normal-order-amplitude.md), complete through six charges within the memory budget, and [Gaussian jets](eight_charge_gaussian_jet.py), complete through six charges using about $43$ MB of stored jets. The complete eight-charge result uses the forest implementation.

## Positive integral

For an orthonormal Haar frame $Q\in\mathbb C^{64\times k}$, put $a_k(Y,Q)=\langle Q_1\wedge\cdots\wedge Q_k,F_{g,k}(Y)\rangle$, and similarly for $G_g$. The [Slater identity](eight-charge-slater-batch007.md) is

$$
\mathbb E_Q\binom{64}{k}|a_k(Y,Q)|^2=\|F_{g,k}(Y)\|^2.
$$

Thus every sampled term is positive and unbiased before forming a quotient. The inner amplitude is always deterministic. In particular, the method never squares a noisy amplitude estimator. Grade zero needs no frame sampling.

The bosonic Gaussian radius satisfies $t=|Y|^2\sim\operatorname{Gamma}(36,1)$. The direction is uniform on $S^{71}$. To reduce high-degree radial variation, the integration samples $t$ from the fixed mixture

$$
q(t)=0.1\,p_{36}(t)+0.3\,p_{44}(t)+0.6\,p_{52}(t),
\qquad
w(t)=\frac{p_{36}(t)}{q(t)}
=\left(0.1+0.3\frac{t^8}{(36)_8}+0.6\frac{t^{16}}{(36)_{16}}\right)^{-1}.
$$

The weight is positive and at most ten. No radial range is truncated. The mixture is selected before the production sample and is unchanged throughout it.

The [stratified driver](eight_charge_positive_stratified.py) uses four independent sample blocks. Within a block, norm and energy share the bosonic point and the Haar flag to retain their covariance:

| Block | Norm contribution | Energy contribution before physical $\omega$ | Fermion integration |
|---|---|---|---|
| 0 | Grade 0 | Half of grade 1 norm | Scalar / one Haar frame |
| 1 | Grade 2 | Half of grade 3 norm | One shared Haar flag |
| 2 | Grade 4 | Half of grade 5 norm | One shared Haar flag |
| 3 | Grades 6 and 8 | Half of grades 7 and 9 norm | Exact for 6, 8, 9; four Haar frames for 7 |

The integrated norm and scaled numerator are the sums of the four independent block means. If $\widehat E=\omega\widehat M/\widehat N$, the reported delta-method variance is

$$
\widehat{\operatorname{Var}}(\widehat E)
=\widehat N^{-2}\sum_{b=0}^3\frac1{n_b}
\widehat{\operatorname{Var}}_b\bigl(\omega M_b-\widehat E N_b\bigr).
$$

A separate percentile bootstrap resamples within each block. The raw records contain every completed sample, its seed, contribution, and timing; the low-grade records also retain the complex amplitudes and cancellation statistics.

## Result

The [four-point allocation pilot](eight-charge-positive-integral-pilot.jsonl) first evaluated all ten grades at $\omega=3$. Its ratio was $68.17$ with an unstable small-sample error estimate because one sample dominated the norm. This pilot was used only to allocate computation and is not included in the production estimate.

The [production record](eight-charge-positive-stratified-result.jsonl) uses sample counts $(8,16,128,512)$, three worker processes, $\omega=3$, and independent seed series beginning at $691000$. It completed in $304.95$ seconds and gives

$$
\widehat N=94\,680\,924.58,\qquad
\widehat M=2\,988\,909\,737.52,
\qquad
\boxed{\widehat E(3)=94.7047\pm5.1227}
$$

where the uncertainty is the delta-method standard error, not a certified interval. The $2,000$-replicate bootstrap percentile interval is $[85.3985,105.5892]$. Every grade is included. The block means are:

| Block | Norm mean | Scaled numerator mean | Contribution to estimated energy variance |
|---|---:|---:|---:|
| 0 | $3.87506\times10^3$ | $1.86744\times10^5$ | $5.41\times10^{-7}$ |
| 1 | $5.01587\times10^5$ | $2.28899\times10^7$ | $0.02168$ |
| 2 | $8.59518\times10^6$ | $3.56155\times10^8$ | $14.17387$ |
| 3 | $8.55803\times10^7$ | $2.60968\times10^9$ | $12.04609$ |

This is a statistically resolved finite-width evaluation, well above the existing exact channel certificate

$$
\tau^W_{(9,9,9,0),+}\le\frac{51\,534\,881}{1\,043\,076}
=49.40664055\ldots
$$

from the [superspin-nine channel trial](superspin-nine-channel-trial.md). Consequently this width gives no numerical binding candidate. The result does not exclude a better width or another seed. The large movement from the four-point pilot is one reason that pilot was treated only as an allocation experiment; its uncertainty was not reliable. Further sampling at this width should chiefly target blocks two and three if improved numerical precision is needed.

A later [common-sample width curve](eight-charge-width-curve.md) checks the dominant grades at eight widths between one and six. It finds no clearly improving candidate and motivates no additional full run. That curve omits lower grades and does not replace this complete single-width result or exclude the family.

Reproduce from the research unit root:

```sh
uv run --no-project --with numpy --with scipy --with opt_einsum python work/eight_charge_positive_stratified.py --counts 8 16 128 512 --workers 3 --omega 3 --seed 691000 --output work/eight-charge-positive-stratified-result.jsonl
```

## Limit

The implemented amplitudes close the previous missing finite-coupling evaluation step. The remaining integral is numerical. A statistically resolved energy remains distinct from a rigorous variational upper bound, and a single width does not exclude the complete Gaussian family. Exact Gaussian moments or interval-enclosed integration would be needed to turn a successful subthreshold comparison into a proof.

For future numerical optimization, the [prospective grade-seven norm factorization](eight-charge-high-grade-norm.md#prospective-grade-seven-norm) would replace its Haar sampling by an exact fermion sum. Its four orthogonal exterior sectors contain $2\,028\,216$ complex coefficients, about $32.5$ MB in complex128. Reusable two-forms reduce the proposed fill to order $10^8$ complex products per bosonic point. This extension is derived but not implemented or timed; the completed production result uses the four-frame estimator above.
