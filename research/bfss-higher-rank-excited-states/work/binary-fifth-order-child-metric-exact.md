# Exact fifth-order child metric

Date: 2026-10-25. Batch: 097. The [entry](../ENTRY.md) was read in full and the published batch-096 status inspected. This note certifies all fourteen coefficients of the actual scalar $m^{-5}B^2p_B^2$ principal tensor by exact sparse matrix Taylor arithmetic. The result agrees entry by entry with the previously numerical table in [the child metric calculation](binary-fifth-order-child-metric.md). That earlier floating calculation is not rerun.

The exact [script](binary-fifth-order-child-metric-exact.py), [structured output](binary-fifth-order-child-metric-exact.json), and [execution output](binary-fifth-order-child-metric-exact.txt) record a new determining set with determinant $-2$. Every sample and every solved coefficient is rational, and the determining-system residual is exactly zero. The normal connection and actual magnetic Hessian remain in the calculation.

## Physical coefficient

Let $h=B_e$, $u=p_{B,e}$, $v_i=B_i$, and $w_i=p_{B,i}$ for $i\perp e$, all in trace-orthonormal child color coordinates. The complete principal coefficient is

$$
k_{BB,B^2}^{(5)}=m^{-5}\sum_{r=1}^{14}c_r\mathcal I_r,
\tag{1}
$$

with the following exact values.

| $r$ | Invariant $\mathcal I_r$ | $c_r$ |
| ---: | --- | ---: |
| 1 | $|h|^2|u|^2$ | $-1/2$ |
| 2 | $(h\cdot u)^2$ | $-5/2$ |
| 3 | $|h|^2\sum_i|w_i|^2$ | $3/2$ |
| 4 | $\sum_i(h\cdot w_i)^2$ | $0$ |
| 5 | $|u|^2\sum_i|v_i|^2$ | $7/4$ |
| 6 | $\sum_i(u\cdot v_i)^2$ | $-1/4$ |
| 7 | $\sum_i(h\cdot v_i)(u\cdot w_i)$ | $-1/2$ |
| 8 | $(h\cdot u)\sum_i v_i\cdot w_i$ | $13/2$ |
| 9 | $\sum_i(h\cdot w_i)(u\cdot v_i)$ | $0$ |
| 10 | $(\sum_i|v_i|^2)(\sum_j|w_j|^2)$ | $-3/8$ |
| 11 | $\sum_{ij}(v_i\cdot w_j)^2$ | $0$ |
| 12 | $\sum_{ij}(v_i\cdot v_j)(w_i\cdot w_j)$ | $-3/4$ |
| 13 | $(\sum_i v_i\cdot w_i)^2$ | $-3/4$ |
| 14 | $\sum_{ij}(v_i\cdot w_j)(v_j\cdot w_i)$ | $3/4$ |

This invariant list is complete: zero transverse indices give two contractions, two transverse indices give seven, and four transverse indices give five. At this degree the child SU(2) adjoint invariants are products of color Kronecker pairings. The transverse Spin(8) invariants are also Kronecker pairings; its epsilon tensor requires eight indices. Simultaneous exchange of the two $B$ factors and of the two momentum factors leaves precisely the five contractions in the last group. Thus determining the fourteen coefficients determines the whole scalar tensor, including noncommuting child tuples.

## Exact Taylor arithmetic

The physical finite-matrix formula is the accepted expression (8) of [the preceding metric note](binary-fifth-order-child-metric.md#actual-finite-jet). Its three summands are the direct inverse metric, the covariant two-boson return, and the particle–hole return. The new calculation changes the arithmetic and determining set, not that physical formula.

Work in the finite polynomial algebra

$$
\mathbb Q(i)[\varepsilon,\delta]/(\varepsilon^3,\delta^2),
\qquad B\mapsto\varepsilon B+\delta p.
\tag{2}
$$

The $\delta$ coefficient differentiates the actual Kato frame and oscillator in the momentum direction. The term $\varepsilon^2\delta$ is retained. All matrix inverse and fractional-power operations about the identity use the exact finite binomial expansion through total degree three. For example,

$$
(I+E)^\alpha
=\sum_{j=0}^{3}\binom\alpha jE^j
\quad\text{in the algebra (2), if }E(0,0)=0.
\tag{3}
$$

The noncommuting factors remain in their original order. The Kato isometry is $T=PU(U^TPU)^{-1/2}$ with $P=I-L(L^TL)^{-1}L^T$. Its derivative contributes $\omega_p=T^T\partial_pT$ to

$$
\nabla_p\Omega=\partial_p\Omega+[\omega_p,\Omega].
\tag{4}
$$

The calculation retains (4) throughout. It also retains the magnetic block $-2[K_i,K_j]$ in the normal Hessian, so it is not a commuting-root extrapolation.

The inverse of $\mathscr L_\Omega:X\mapsto\Omega X+X\Omega$ is solved coefficientwise. Since $\Omega_0=I$, each new coefficient is obtained by subtracting previously determined products and dividing by two. The fermionic calculation similarly expands $|\mathcal D|$, its spectral projections and the three successive Lyapunov inverses in the exact particle–hole denominator. Only sparse matrices of sizes at most $36\times36$ are used.

To eliminate radicals from the arithmetic, the samples use unnormalized Pauli matrices as child inputs. Their real fast-color adjoints have integer entries, and the complex Dirac matrices have entries in $\mathbb Q(i)$. The real gamma matrices are signed integer matrices from the established representation. A Pauli input has trace-orthonormal color coordinate $\sqrt2$; because the target is quadratic in both $B$ and $p$, each computed Pauli sample is divided by four. This restores the convention in (1) exactly.

## Determining configuration

Let $a,b$ be orthogonal unit color vectors and let $\alpha,\beta$ be distinct transverse spatial directions. All unlisted coordinates below are zero. The recorded values are after the Pauli normalization just described.

| Sample | Nonzero child coordinate | Nonzero momentum | $m^5k_{BB,B^2}^{(5)}$ |
| ---: | --- | --- | ---: |
| 1 | $h=a$ | $u=b$ | $-1/2$ |
| 2 | $h=a$ | $u=a$ | $-3$ |
| 3 | $h=a$ | $w_\alpha=b$ | $3/2$ |
| 4 | $h=a$ | $w_\alpha=a$ | $3/2$ |
| 5 | $v_\alpha=a$ | $u=b$ | $7/4$ |
| 6 | $v_\alpha=a$ | $u=a$ | $3/2$ |
| 7 | $h=v_\alpha=a$ | $u=w_\alpha=b$ | $9/8$ |
| 8 | $h=a,\ v_\alpha=b$ | $u=a,\ w_\alpha=b$ | $45/8$ |
| 9 | $h=a,\ v_\alpha=b$ | $u=b,\ w_\alpha=a$ | $11/8$ |
| 10 | $v_\alpha=a$ | $w_\beta=b$ | $-3/8$ |
| 11 | $v_\alpha=a$ | $w_\beta=a$ | $-3/8$ |
| 12 | $v_\alpha=a$ | $w_\alpha=b$ | $-9/8$ |
| 13 | $v_\alpha=a$ | $w_\alpha=a$ | $-9/8$ |
| 14 | $v_\alpha=a,\ v_\beta=b$ | $w_\alpha=a,\ w_\beta=b$ | $-9/2$ |

Let $M_{sr}=\mathcal I_r(B_s,p_s)$. Exact integer arithmetic gives

$$
\boxed{\det M=-2.}
\tag{5}
$$

Hence these samples determine the entire invariant tensor. The script solves the determining system separately for the direct, bosonic and fermionic components, then sums them. Their exact component coefficients also agree with the preceding numerical identification; the structured output records every entry. This is an exact evaluation of a new determining set, not a numerical agreement threshold.

## Consequence and scope

The fourteen-coefficient metric table is now established by exact finite arithmetic. In particular the coordinate/current decomposition in [the preceding metric note](binary-fifth-order-child-metric.md), (11)–(12), is now an identity for the actual principal tensor, rather than only for a numerically identified table.

This conclusion preserves the full child Gauss condition. It does not replace a principal current symbol by an unordered product of orbital or fermionic generators. Weyl ordering, its scalar constants, the actual $Bp_B$ Clifford-degree-two connection, and the coordinate potential/Clifford partners must remain in the separate physical normal-form calculation. The present task evaluates none of those coefficients and claims no improved propagated remainder or spectral statement. The new exact calculation awaits independent review.
