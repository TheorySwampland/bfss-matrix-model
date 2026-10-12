# Deterministic charge amplitude

Date: 2026-10-12. Status: implemented full finite-coupling pointwise Slater amplitudes for every exterior grade of the eight-charge trial and its ninth adjoint-charge image. This supplies the deterministic inner amplitude required by [positive Slater reconstruction](eight-charge-slater-batch007.md). It does not by itself evaluate a bosonic integral or establish binding.

## Forest

Remove the unit Gaussian and write the ordered charge word as

$$
q_1\cdots q_n1,
\qquad q_i=\sum_r\theta_r\left(S_i^r(X)+\sum_\mu D_i^{r\mu}\partial_\mu\right).
$$

The derivative coefficient $D_i$ is constant and $S_i$ has degree at most two. Every derivative therefore hits a later multiplication coefficient. A multiplication coefficient receives at most two derivatives. The exact expansion is indexed by set partitions of the charge labels into blocks of sizes one, two, and three, with the largest label in each block as its multiplication root. The corresponding coefficient tensors are

$$
S_i,
\qquad B_{ij}^{rs}=\sum_\mu D_i^{r\mu}\partial_\mu S_j^s,
\qquad T_{ijk}^{rst}=\sum_{\mu\nu}D_i^{r\mu}D_j^{s\nu}\partial_\mu\partial_\nu S_k^t.
$$

Each forest has coefficient one. Fermion factors retain the original charge order, including when the charge labels belonging to different blocks interleave. There are $2,780$ forests at $n=8$ and $12,644$ at $n=9$ before spin-polarization zeros are removed. The [forest topology module](eight_charge_forest_basis.py) generates these partitions and partial Wick pairings with their signs.

## Coefficient

Use the shared [charge coefficient module](eight_charge_common.py). For a charge parameter $v_i$, put $K_i^I=\gamma^Iv_i$ and $G_i^{IJ}=\gamma^{IJ}v_i$. The Gaussian-conjugated symbol is

$$
S_i^{A,a}=i\sum_I X_I^A(K_i^I)_a-g\sum_{I<J,B,C}f_{BCA}X_I^BX_J^C(G_i^{IJ})_a.
$$

Before projecting each fermion leg onto its creator or annihilator coefficient, the derivative blocks are

$$
B_{ij}^{A,a;C,c}=\delta_{AC}\sum_I(K_i^I)_a(K_j^I)_c
+ig\sum_{I,J,B}f_{ABC}X_J^B(K_i^I)_a(G_j^{IJ})_c,
$$

$$
T_{ijk}^{A,a;B,b;C,c}=g f_{ABC}\sum_{I,J}(K_i^I)_a(K_j^J)_b(G_k^{IJ})_c.
$$

These formulas retain the nonzero [cubic derivative block](eight-charge-cubic-obstruction.md). The default contraction keeps its color and spin factors separate throughout each connected-component contraction; the paired fermion mode is split into an eight-dimensional color index and an eight-dimensional spin index. A dense reference backend is retained as `factorized_triple=False`. Structurally zero spin tensors are removed before forest generation; no small floating-point coefficient is discarded by a tolerance.

## Contraction

A grade-$k$ amplitude of an $n$-charge word has $m=(n-k)/2$ internal vacuum pairs. A pair connects an annihilator coefficient at its earlier charge label to a creator coefficient at its later label; the remaining creator legs contract against the columns of the supplied frame $Q\in\mathbb C^{64\times k}$. The number of partial pairings before zeros is

$$
\frac{n!}{k!\,2^m m!}.
$$

For each forest and pairing, join forest blocks along their Wick edges. Each connected component is contracted separately. Its remaining Slater indices are antisymmetrized into a small exterior form in $\Lambda^\bullet\mathbb C^k$. Exterior multiplication combines the component forms; the final coefficient receives both the Wick sign and the sign that restores the original order of unpaired charge labels. Components repeated in different diagrams are cached at the fixed point and frame.

Two exact color zeros are used. A Wick edge within a cubic block identifies two indices of $f_{ABC}$ and vanishes. Within a pair block its interaction trace vanishes for the same reason, leaving only the explicitly evaluated constant spin trace. The code removes such diagrams before numerical tensor contraction.

The implementation sums all remaining complex amplitudes before taking an absolute square. It contains no sampled inner contraction. It uses complex128 arithmetic, without an interval bound on roundoff.

## Interface

The [evaluator](eight_charge_forest.py) supports both complete states:

```python
from eight_charge_forest import ForestChargeEvaluator

norm_word = ForestChargeEvaluator.positive(g)
energy_word = ForestChargeEvaluator.positive(g, adjoint=7)
amplitude, statistics = norm_word.amplitude(X, Q, return_statistics=True)
```

Here `X.shape == (9, 8)`, `Q.shape == (64, k)`, the negative-weight spin basis is lexicographic, and fermion modes are color-major. The supplied frame need not be orthonormal for amplitude evaluation; orthonormality is required for the Haar reconstruction formula. Both constructors include the trial prefactor $1/16$ and divide out $e^{-|X|^2/2}$. The energy word prepends the adjoint of the chosen positive charge, with indices $0,\ldots,7$ in the shared middle-six-then-top-two order. Its squared norm contributes the energy numerator with an additional factor $1/2$.

For other ordered words, use `ForestChargeEvaluator(charges, normalization=...)` with `ChargeData` objects. Optional `max_seconds` and `max_diagrams` bounds raise `ForestBudgetExceeded` with statistics; they never return a truncated amplitude as a completed result.

## Evaluation

The [default norm record](eight-charge-forest-factorized-norm-result.json) and [default energy record](eight-charge-forest-factorized-energy-result.json) contain completed evaluations at a generic Gaussian-generated point, $g=0.2$, seed $690808$. Every required grade was evaluated. The [dense norm record](eight-charge-forest-norm-result.json) and [dense energy record](eight-charge-forest-energy-result.json) retain the first complete reference calculation. Representative measured times are:

| Word | Exterior grade | Dense reference | Default factorization |
|---|---:|---:|---:|
| Eight charges | 8 | 0.006 s | 0.006 s |
| Eight charges | 6 | 0.039 s | 0.038 s |
| Eight charges | 4 | 0.305 s | 0.319 s |
| Eight charges | 2 | 3.67 s | 1.97 s |
| Eight charges | 0 | 7.44 s | 2.06 s |
| Ninth adjoint charge | 9 | 0.012 s | 0.011 s |
| Ninth adjoint charge | 7 | 0.111 s | 0.106 s |
| Ninth adjoint charge | 5 | 1.77 s | 1.69 s |
| Ninth adjoint charge | 3 | 17.5 s | 11.9 s |
| Ninth adjoint charge | 1 | 32.6 s | 14.6 s |

These bounded runs used one numerical thread per word, with other team work active; they are measured costs rather than isolated-machine throughput guarantees. The largest block cache fell from about $582$ MB to $4.8$ MB. This measures the cached numerical block arrays, not total process memory. The high-grade specialized formulas remain faster than this general engine.

The [backend comparison](eight-charge-forest-factorization-check.json) compares all ten complete amplitudes: the maximum absolute change is $2.85\times10^{-14}$. The default statistics also report $\sum_r|a_r|/|\sum_r a_r|$ over the coherent diagram sum. At this point the largest ratio is about $176.4$, in energy grade one. This diagnostic quantifies diagram cancellation; it is not a rigorous bound on all tensor-contraction roundoff.

Reproduce each completed record from the unit root:

```sh
uv run --no-project --with numpy --with scipy --with opt_einsum python work/eight_charge_forest.py --count 8 --degree 8 6 4 2 0 --seconds 90 --output work/eight-charge-forest-factorized-norm-result.json
uv run --no-project --with numpy --with scipy --with opt_einsum python work/eight_charge_forest.py --count 8 --adjoint 7 --degree 9 7 5 3 1 --seconds 90 --output work/eight-charge-forest-factorized-energy-result.json
```

## Check

The [bounded check record](eight-charge-forest-check.json) contains the following independent identities:

* The exact two-top-charge scalar and grade-two boundary, with discrepancies below $3\times10^{-15}$.
* The scalar actions of $q_{\mathrm{real}}^2=H_0$ and $q_{\mathrm{real}}^4=H_0^2$ on the Gaussian in $72$ coordinates, with discrepancies below $3\times10^{-13}$.
* The independent high-grade formulas for norm grades eight and six and energy grade nine, with discrepancies below $8\times10^{-15}$ in the persisted run.
* The interacting six-charge identity $q_{\mathrm{real}}^6=H_g^3$ at $X=0$, which includes cubic derivative blocks.

For the last check, write $H_g=-\Delta/2+g\sum_\mu X_\mu Y_\mu+g^2V$. The only interaction contribution to the scalar value of $H_g^3(e^{-|X|^2/2}s)$ at zero is

$$
g^2\left(\frac14\Delta^2V-\sum_\mu\langle s,Y_\mu^2s\rangle\right)
=g^2(1728-576).
$$

The quartic potential gives $\Delta^2V/4=1728$; the separately computed grade-two Yukawa action gives $\sum_\mu\|Y_\mu s\|^2=576$. Thus the expected scalar is

$$
\frac{72\cdot74\cdot76}{8}+1152g^2.
$$

At $g=0.2$ the engine returns $50662.07999999997$, agreeing with $50662.08$ to $2.91\times10^{-11}$ absolute error. This is a nonzero interacting check, beyond a free endpoint or a pure creator determinant.

## Cost limit

The dominant remaining cost is the lowest grade of the ninth-charge state. The [color contraction utility](eight_charge_forest_color.py) separately implements the at-most-four-edge color network reduction, with measured four-edge scalar costs around $26$–$44$ microseconds after fixing spatial, spin, and Slater-column assignments. That utility is not the contraction backend of the full evaluator; the implemented cubic factorization instead separates color and spin directly inside the component tensor network. Further summation simplifications remain possible.

The next numerical task is a positive outer integration using the exact amplitudes. The pointwise values above are neither an integrated norm nor an energy estimate.
