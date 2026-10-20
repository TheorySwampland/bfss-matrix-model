# Spectator coefficient refinement

Date: 2026-10-20. Batch: 069. Status: new rigorous coefficient enclosures of width \(10^{-40}\), obtained for the precision required by the current planar-attachment problem. This is a targeted refinement of the earlier coarse coefficient input, not a rerun of its Floquet calculation. It does not certify a connecting flight by itself.

## Result

The actual coefficients of the averaged scalar model satisfy

$$
\boxed{
\begin{aligned}
0.4569465810444636253749666225476833366117
&<\mu\\
&<0.4569465810444636253749666225476833366118,\\
0.7266024339384262184495617900782021717100
&<\kappa\\
&<0.7266024339384262184495617900782021717101.
\end{aligned}}
\tag{1}
$$

All endpoints in (1) are exact decimal rationals. The [program](spectator-coefficient-refinement.py) and [result](spectator-coefficient-refinement.json) retain the rational endpoints, integral enclosures, precision, tolerance, software version and branch checks.

The accepted [coefficient record](perpendicular-positive-computation.txt) supplied the wider intervals
\(\mu\in[0.456885,0.457115]\) and
\(\kappa\in[0.7265196,0.7266804]\). Those intervals were sufficient for its Floquet-band purpose and remain valid. The new finite-flight shooting has a different precision requirement, motivating (1). The long floating-point decimals in the old exploratory integration were not certified endpoints; their final digits are not substituted for (1).

## Integral identity

Retain exactly the real integrals of [the original coefficient program](perpendicular-positive-bound.py):

$$
\begin{aligned}
I_0&=\int_0^{\pi/2}\frac{du}{\sqrt{1+\sin^2u}},\\
I_1&=\int_0^{\pi/2}\frac{\sin^2u\,du}{\sqrt{1+\sin^2u}},\\
I_2&=\int_0^{\pi/2}
\frac{\arccos(\sin^2u)^2}{4\sqrt{1+\sin^2u}}\,du,\\
\mu&=\frac{I_1}{I_0},\qquad
\kappa=\frac14+\frac{3I_2}{2I_0}.
\end{aligned}
\tag{2}
$$

The last coefficient also agrees with its analytic definition in [the shear core](nonlinear-breathing-core.md), equation (12). The following elementary replacement removes the apparent endpoint branch from the inverse cosine:

$$
\frac12\arccos(\sin^2u)
=\arcsin\!\left(\frac{\cos u}{\sqrt2}\right),
\qquad 0\le u\le\frac\pi2.
\tag{3}
$$

Both sides lie in \([0,\pi/4]\), and taking the cosine of twice the right side gives \(1-\cos^2u=\sin^2u\). Therefore the third integrand can be evaluated as

$$
\frac{\arcsin(\cos u/\sqrt2)^2}{\sqrt{1+\sin^2u}}.
\tag{4}
$$

Its inverse-sine argument stays between zero and \(1/\sqrt2\) on the real interval, away from both branch points. This changes neither \(I_2\) nor its physical normalization.

## Validated integration

The calculation uses Python-FLINT 0.9.0, 200-bit ball arithmetic, and `acb.integral` with absolute and relative tolerance targets \(2^{-170}\). The implementation follows the documented analytic-callback contract: the callback must report a nonfinite enclosure when analyticity on a requested complex ball cannot be established. See the [Python-FLINT integration documentation](https://python-flint.readthedocs.io/en/latest/acb.html#flint.acb.integral).

The square root in the denominator receives the integrator's `analytic` flag. The Python inverse-sine method has no such flag, so the callback explicitly checks

$$
-1<\operatorname{Re}\!\left(\frac{\cos u}{\sqrt2}\right)<1
\tag{5}
$$

for the entire requested ball when analyticity is required. This strip misses both inverse-sine cuts. If either strict comparison cannot be certified, the callback returns a nonfinite ball, allowing the integrator to subdivide. Entire trigonometric operations require no additional cut check. The constant positive square root of two has its fixed principal value.

Each complex integral is checked to be finite and to have an imaginary enclosure containing zero. Its exact integral is real by the real path and integrand. The positive enclosure \(I_0>1\) makes the two divisions in (2) valid.

Finally, each real result is multiplied by \(10^{40}\), rounded outward to integer endpoints, and checked against the original ball. Every resulting interval has width at most \(2\cdot10^{-40}\); both physical coefficient intervals in (1) have width exactly \(10^{-40}\). The assertions use interval comparisons and exact integers, rather than relying on the requested quadrature tolerance or rounded display alone.

## Calculation record and use

The new calculation was executed once:

```sh
uv run --with python-flint python \
    research/bfss-higher-rank-excited-states/work/spectator-coefficient-refinement.py \
    --output research/bfss-higher-rank-excited-states/work/spectator-coefficient-refinement.json
```

It completed in about \(0.009\) seconds. No old coefficient, Floquet or trajectory certificate was rerun.

The parameter rectangle in [the exact tail graph](spectator-planar-tail-graph-bound.md) contains (1). A finite-flight enclosure may now use any explicitly stated larger rational rectangle that contains these two intervals. In particular, sufficiently small boxes around the recorded sixteen-digit shooting constants can contain the actual coefficients, unlike a statement restricted to those literal decimal points.

This supplies the coefficient inclusion needed by that application. Continuity of the full shooting family, validated finite evolution, a common transverse endpoint section and entry into the stated tail graph box remain separate requirements.
