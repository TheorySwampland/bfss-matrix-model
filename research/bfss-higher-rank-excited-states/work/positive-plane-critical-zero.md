# Positive plane critical zero

Date: 2026-10-16. Batch: 045. The unit [ENTRY](../ENTRY.md) was reread fully. This note connects the accepted perpendicular critical-set classification to the positive-plane cone estimate. It records an existing answer to the coefficient question raised during the present batch; it does not claim a new classification or rerun its proof or certificate.

## Result

The nonzero critical-zero set of the pure-perpendicular quartic is **nonempty and completely classified**. It is the 16-dimensional tripod cone from [perpendicular critical stratum](perpendicular-critical-stratum.md). Consequently the positive-plane critical-zero obstruction cannot be removed by proving that this set is empty.

Let $W=\operatorname{Sym}_0(3,\mathbb R)$ with its trace inner product, let $b=(b_4,\ldots,b_9)\in W^6$, and define the orthonormal off-diagonal matrices

$$
E_{ij}=\frac{e_{ij}+e_{ji}}{\sqrt2}.
$$

For the accepted coefficient range $\kappa>4/7$, every nonzero critical point is, up to color $\operatorname{SO}(3)$ and spatial $\operatorname{SO}(6)$ rotation,

$$
\boxed{\quad
b_4=\sqrt t\,E_{23},\qquad
b_5=\sqrt t\,E_{31},\qquad
b_6=\sqrt t\,E_{12},\qquad
b_7=b_8=b_9=0,\qquad t>0.
\quad}
\tag{1}
$$

Thus the stationary-zero cone has dimension sixteen, and its unit link has dimension fifteen. Its spatial and color-Gram ranks are both three.

## Exact stationarity identity

Write

$$
M=\sum_a b_a\otimes b_a,\qquad
n=\operatorname{Tr}_W M,\qquad
C=\left(\sum_a b_a^2\right)_0,
\qquad \tau=\frac32\kappa+\frac27.
$$

The accepted invariant polynomial and its full thirty-coordinate gradient are

$$
\begin{aligned}
V_\perp(b)&=\tau\|C\|^2+\frac2{21}n^2-\frac27\operatorname{Tr}_W M^2,\\
\nabla_{b_a}V_\perp&=4L(M)b_a,\\
L(M)&=\tau J_C+\frac{2n}{21}I_W-\frac27M,\\
J_CX&=\frac12(CX+XC)-\frac13\operatorname{Tr}(CX)I_3.
\end{aligned}
\tag{2}
$$

At (1), if $O$ is the off-diagonal color subspace and $D=O^\perp$ is the diagonal traceless plane, then

$$
M=tP_O,\qquad n=3t,\qquad C=0,\qquad
L(M)=\frac{2t}{7}P_D.
\tag{3}
$$

Since every $b_a$ lies in $O$, (3) gives the complete gradient zero. It also gives $V_\perp=0$ directly. This is stationarity in all thirty variables, rather than cancellation only along the radial ray.

Conversely, the accepted [classification](perpendicular-critical-stratum.md#gram-stationarity) rewrites stationarity as

$$
\left(M-\frac n3I_W-aJ_C\right)M=0,
\qquad a=1+\frac{21}{4}\kappa>4.
\tag{4}
$$

Its occupied-eigenspace analysis excludes $C\ne0$ for this range. At $C=0$, (4) implies $M=(n/3)P$ with a rank-three projection $P$ and $T(P)=0$. The rank-two complementary projection corresponds to commuting symmetric matrices, hence to a Cartan plane; this identifies $P$ with a rotated $P_O$. The source note contains the complete argument, including repeated color eigenvalues and rank-degenerate cases.

## Cone-estimate consequence

The [positive-plane reduction](perpendicular-cone-gap.md) proves that every nonzero critical zero in the plane $x=(s,b)$ has $s=0$ and $\nabla_bV_\perp=0$. Combining that reduction with (1) gives the exact answer: its remaining critical-zero set is precisely this tripod cone.

The sentence after equation (42) of the cone-estimate note says that existence or emptiness was not determined **there**. It is a statement of that note's boundary, superseded for this coefficient question by the subsequent classification. No new search for zeros or symbolic rerun is required.

The cone is also critical for the complete scalar quartic at $s=c=a=0$, by the established parity restrictions. The full scalar Hessian has signature $(16,6,23)$, with three negative directions in the positive-kinetic perpendicular block; see [perpendicular Gram reduction](perpendicular-gram-reduction.md#full-hessian). The full Clifford term and all remaining coordinates must still be kept in a quantum estimate.

There is already an arbitrary-momentum supported estimate near this cone: [perpendicular widening multiplier](perpendicular-widening-multiplier.md) gives a residual gap of order $\varepsilon^{-1}R^{1/4}$ for $r\ge R$ and configuration widths at most $\varepsilon r^{1/4}$ in the cone-normal, shear, and negative-kinetic variables. It retains the full inherited fiber and covariance. It does not cover every intermediate angular approach to the cone, and localization of a general state still carries the explicit derivative-flux cost.

The new sign-swapped plane analysis can therefore use the complete positive-plane classification as an input. The remaining analytic issue is coverage and localization between the available supported regions, not an unknown nonzero critical set of the perpendicular polynomial. The full real approximate-point spectrum and the BFSS point-spectrum question remain unresolved.
