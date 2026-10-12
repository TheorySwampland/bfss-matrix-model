# Coupling polynomial in the derivative forest

This note records a coefficient extension of [the deterministic forest engine](eight-charge-forest.md). The extension computes the complete amplitude polynomial in a common coupling, at one bosonic point and one Slater frame. It does not compute a norm or energy integral.

## Exact propagation

Let the ordered charge word have length \(n\le9\), and write the Gaussian-conjugated charge as \(q_i=\theta(S_i+D_i\partial_X)\). The forest blocks are

\[
S_i=S_{i,0}+gS_{i,1},\qquad
B_{ij}=D_i\partial_XS_j=B_{ij,0}+gB_{ij,1},\qquad
T_{ijk}=D_iD_j\partial_X^2S_k=gT_{ijk,1}.
\]

The existing engine's derivative partitions, Wick matchings, connected components, and exterior signs are independent of \(g\). Replacing each tensor by its ascending coefficient array and replacing multiplication by coefficient convolution therefore produces

\[
\mathcal A_n(X,Q;g)=\sum_{r=0}^n a_r(X,Q)g^r
\]

without evaluating at interpolation nodes. Arithmetic is complex floating point; “exact” refers to complete algebraic coefficient propagation, without finite differences, interpolation, stochastic inner estimation, or diagram truncation.

Connected components retain the cubic block's separate color and spin tensors. A monomial offset records explicit powers of \(g\), so an interaction-only block does not allocate a leading zero coefficient. Tensor contraction paths use the physical tensor dimensions. Binary contractions convolve coefficient degrees and retain exact zero trimming only; a numerical tolerance is not used to discard coefficients. The final diagram sum uses `math.fsum` separately on the real and imaginary parts of every coefficient.

## API

The implementation is [eight_charge_forest_polynomial.py](eight_charge_forest_polynomial.py), with tensor operations in [eight_charge_forest_polynomial_tensor.py](eight_charge_forest_polynomial_tensor.py). The original fixed-coupling engine is unchanged.

```python
from eight_charge_forest_polynomial import ForestPolynomialEvaluator

norm = ForestPolynomialEvaluator.positive()
a = norm.coefficients(x, frame)

numerator = ForestPolynomialEvaluator.positive(adjoint=7)
b, statistics = numerator.coefficients(
    x, odd_frame, max_seconds=60, return_statistics=True
)
```

Here `x.shape == (9, 8)`, `frame.shape == (64, k)`, and `odd_frame.shape == (64, ell)`. Allowed norm grades are \(k=0,2,4,6,8\); the ninth-charge numerator has \(\ell=1,3,5,7,9\). Returned arrays have length nine or ten, including any zero coefficients. Both positive constructors include the trial normalization \(1/16\). The displayed polynomials divide out the Gaussian. The general constructor accepts `ChargeData` objects and replaces their fixed couplings by the new common variable \(g\).

Use `numpy.polynomial.polynomial.polyval(g, a)` to evaluate an amplitude. A budget interruption raises the same `ForestBudgetExceeded` exception as the fixed-coupling engine and does not report a partial amplitude.

For the complete positive eight-charge word and its ninth-charge adjoint image, the constant coefficient vanishes structurally. The rightmost top parameter has its first three Jordan–Wigner bits zero. Acting by one gamma matrix changes at most one of those bits, whereas a creator mode requires at least two ones. Its free creator symbol is therefore zero, so the rightmost free charge kills the Gaussian vacuum. This observation supplies a guaranteed factor \(g\), but does not justify discarding further coefficients in general grades.

## Parity pairing

At fixed frame, the coefficient parity is

\[
a_r(-X,Q)=(-1)^{n+r}a_r(X,Q).
\]

Indeed, the free and interacting singleton pieces have spatial degrees one and two; the pair pieces have degrees zero and one; the triple has spatial degree zero and coupling degree one. Every coefficient of a block of size \(b\) consequently has spatial parity \((-1)^{b+r}\), and the block sizes sum to \(n\).

For real \(g\), define \(A_{\mathrm e}(g)=\sum_{r\text{ even}}a_rg^r\) and \(A_{\mathrm o}(g)=\sum_{r\text{ odd}}a_rg^r\). The positive antithetic observable is

\[
\frac{|\mathcal A_n(X,Q;g)|^2+|\mathcal A_n(-X,Q;g)|^2}{2}
=|A_{\mathrm e}(g)|^2+|A_{\mathrm o}(g)|^2.
\]

Thus a width scan can evaluate this parity-paired square at any coupling after one coefficient calculation. Reusing the same sampled \(X,Q\) also preserves correlations between widths. It does not turn a finite outer sample into a certified integral or a variational certificate.

## Bounded benchmark

The reproducible command is run from the research-unit directory:

```sh
uv run --no-project --with numpy --with scipy --with opt_einsum \
    python work/eight_charge_forest_polynomial.py \
    --count 8 --degree 0 --coupling 0.1 0.2 0.35 --seconds 60 \
    --output work/eight-charge-forest-polynomial-result.json
```

At seed `690821`, the complete eight-charge grade-zero coefficient array completed in **5.102 seconds**, visiting 35,209 diagrams. Its cached primitive coefficient blocks occupied 6.65 MB; this figure excludes the Python component cache and contraction intermediates. The three fixed-coupling comparisons took 2.062, 1.950, and 1.970 seconds. Their maximum relative difference, with denominator \(\max(1,|\mathcal A|)\), was \(1.48\times10^{-15}\). Thus this measured coefficient pass cost about 2.6 individual fixed-coupling evaluations, while supplying all nine coefficients. The constant coefficient was exactly zero. The largest coefficientwise diagram cancellation ratio was approximately 611, at coupling degree eight.

The complete coefficient array, comparison amplitudes, and diagram statistics are retained in [eight-charge-forest-polynomial-result.json](eight-charge-forest-polynomial-result.json). These are pointwise amplitude benchmarks, not integrated energy results.

The corresponding complete ninth-charge grade-one run used:

```sh
uv run --no-project --with numpy --with scipy --with opt_einsum \
    python work/eight_charge_forest_polynomial.py \
    --count 8 --adjoint 7 --degree 1 --coupling 0.2 --seconds 90 \
    --output work/eight-charge-forest-polynomial-energy-result.json
```

Its ten coefficients completed in **34.624 seconds**, visiting 314,441 diagrams. Primitive coefficient blocks occupied 7.47 MB, with the same memory qualification as above. A direct evaluation at \(g=0.2\) took 13.524 seconds and agreed to relative error \(1.75\times10^{-16}\). The constant coefficient was exactly zero; the largest coefficientwise cancellation ratio was approximately 89.2. The coefficient pass again cost approximately 2.56 fixed-coupling evaluations. All amplitudes and statistics are in [eight-charge-forest-polynomial-energy-result.json](eight-charge-forest-polynomial-energy-result.json).

These two completed lowest-grade measurements establish practical coefficient propagation on both the norm and energy sides. For nine coupling values, their measured cost predicts approximately a factor 3.5 saving over nine separate fixed-coupling amplitude evaluations at this point. Other grades, sample distributions, and integrated variance have not been benchmarked here. No width scan or outer integration was performed by this prototype.

The tensor backend independently checked ten small fixtures at three couplings, covering traces, repeated indices, transposes, shared indices across more than two factors, broadcasting, scalar and zero tensors, and an empty product. The largest scaled difference from ordinary tensor contraction was \(5.2\times10^{-16}\). Exact endpoint trimming retained a nonzero coefficient of size \(10^{-300}\).
