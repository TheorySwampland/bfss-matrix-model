# SU(4) paired search

Date: 2026-10-12. Status: a new finite classical numerical exploration, not a spectral theorem or global minimization certificate. All runs finished. The search tests whether a bounded SU(4) color configuration can improve on the newly derived classical breakup envelope. It provides no favorable candidate.

## Model

Choose four trace-orthogonal traceless Hermitian matrices $A_i\in\mathfrak{su}(4)$ and prescribed positive charges $\lambda_1\ge\cdots\ge\lambda_4$. At one instant set

$$
X_{2i-1}=A_i,\quad X_{2i}=0,\quad
P_{2i-1}=0,\quad P_{2i}=\frac{\lambda_i A_i}{\operatorname{Tr}A_i^2},
\qquad X_9=P_9=0.
$$

The complete Gauss constraint holds term by term. Trace orthogonality makes the full angular two-form have exactly the four desired skew singular values. In the problem's trace normalization the energy is

$$
\mathcal E(A;\lambda)=\sum_{i=1}^4\frac{\lambda_i^2}{2\operatorname{Tr}A_i^2}
+\frac12\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2.
$$

The comparison is the exact classical proper-channel infimum derived in [SU(4) classical channel envelope](su4-classical-channel-envelope.md):

$$
\tau_{4,\rm cl}(\lambda)=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3}.
$$

This formula is a channel theorem. No global inequality $\mathcal E\ge\tau_{4,\rm cl}$ for the full SU(4) configuration space is assumed.

## Computation

The [script](su4_rotator_probe.py) expands each $A_i$ in the fifteen normalized generalized Gell-Mann matrices. It minimizes the exact objective under six orthogonality equations using SLSQP and analytic gradients. For each charge vector it uses one explicit $2+1+1$ channel start and four random orthogonal color frames, with random seed `690412`, tolerance $10^{-10}$, and a maximum of 2000 iterations. The channel seed uses two commuting Cartan matrices in the centralizer of the upper-left SU(2), followed by two optimized internal SU(2) axes.

Reproduce with:

```sh
uv run --with numpy --with scipy python research/bfss-higher-rank-excited-states/work/su4_rotator_probe.py
```

The [raw result](su4-rotator-result.jsonl) retains every run, including failure status, angular and constraint error, and all four radii. The angular error is measured from the singular values of the full nine-dimensional angular matrix, rather than from its four nominal plane entries alone.

| Charge vector | Runs | Final $\mathcal E/\tau_{4,\rm cl}$ range | Largest angular error | Final largest-radius range |
| --- | --- | --- | --- | --- |
| $(1,1,1,1)$ | 5 | $1.00001387$–$1.00002163$ | $1.44\times10^{-5}$ | $160.35$–$252.93$ |
| $(2,2,1,1)$ | 5 | $1.00003028$–$1.00007546$ | $2.02\times10^{-5}$ | $181.26$–$309.95$ |
| $(2,1,1,1/2)$ | 5 | $1.00001212$–$1.00005867$ | $1.63\times10^{-7}$ | $194.99$–$780.62$ |

All fifteen runs reached the iteration limit. Their final orthogonality errors were at most $6.18\times10^{-5}$. The large growing radii and energies close to the breakup value indicate channel escape; they do not certify convergence or an exact stationary state. The tiny positive differences are not rigorous energy margins and should not be used as upper or lower spectral certificates.

## Consequence

This finite screen supplies no bounded classical configuration below the available channel value. It therefore gives no reason to start a costly quantum trial calculation around these endpoints. It does not exclude a better paired color frame, a configuration outside the paired ansatz, a quantum correction producing binding, or embedded states above the threshold. An affirmative SU(4) route remains open, but another numerical scan should be motivated by a new structure or a candidate with a finite margin.
