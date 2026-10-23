# Binary compressed child metric

Date: 2026-10-23. Batch: 090. The [entry](../ENTRY.md) was read in full. This note computes the leading child-momentum coefficient in the direct compression of the actual physical kinetic operator onto the exact nonlinear affine band, transported into the true Kato normal chart. It uses the accepted binary differential and metric, and the accepted finite color contraction from [normal Yukawa variance](survivor-normal-yukawa-variance.md), (10). That color calculation is not repeated.

The resulting positive correction is $3/(2m^3)$ on each child momentum transverse to the center direction. It is a coefficient of the directly compressed operator. A momentum-dependent complementary graph, or a virtual Schur return, can change an effective kinetic coefficient and is not included in this calculation.

## Convention and scalar base

Use the real bracket $[A,B]_{\mathbb R}=(AB-BA)/i$ and the Hilbert–Schmidt metric on Hermitian matrices. Let $E_0=\operatorname{diag}(1,1,-2)/\sqrt6$ be the unit neutral center generator, and write

$$
C_i=r e_iE_0,\qquad |e|=1,\qquad
m=\sqrt{3/2}\,r.
\tag{1}
$$

The neutral color space is $\mathfrak k=\mathfrak{su}(2)\oplus\mathbb RE_0$, and the four-dimensional real off-block space is $\mathfrak f$. At the scalar base $B=0$, the true normal space is

$$
N_C=\{Y:\textstyle\sum_i e_iY_i=0\},
\qquad S=L^*L=m^2I_{\mathfrak f},
\qquad (Lw)_i=[C_i,w]_{\mathbb R}.
\tag{2}
$$

All momenta below use orthonormal coordinates for the trace metric. In particular the center momentum is conjugate to the coefficient of $E_0$, not to a center generator of squared norm two.

Let $\mathcal A_0:\mathfrak f\to\mathbb R^9\otimes\mathfrak k$ be the exact differential block

$$
(\mathcal A_0w)_i=[Y_i,w]_{\mathbb R}.
\tag{3}
$$

The canonical Kato normal isometry has zero normal connection at $B=0$ when center differentiation uses the canonical horizontal connection of $N_C$. Indeed its first variation in a child direction maps $N_C$ into the complementary orbit range, and horizontal center variation has the same property. Thus $C_t=0$ at this base. This does not set the orbit-range derivative $C_\ell$ to zero.

## Sign of the orbit-range derivative

For a neutral base covector $p=(p_i)$, invariance of the trace metric gives

$$
\mathcal A_0^*p=\sum_i[p_i,Y_i]_{\mathbb R},
\qquad
(dL[p])^*Y=-\sum_i[p_i,Y_i]_{\mathbb R}.
\tag{4}
$$

The minus sign in the second identity is the skew-adjointness of the real adjoint action. Therefore the exact normality derivative from the binary chart is

$$
\boxed{
C_\ell p=-S^{-1/2}(dL[p])^*Y
=m^{-1}\mathcal A_0^*p.
}
\tag{5}
$$

In particular $C_\ell$ and the leading block $N_0=m^{-1}\mathcal A_0^*$ have the same sign. Treating the affine condition $e\cdot Y=0$ as a fixed plane while differentiating the child would omit (5); it would not be the true Kato chart.

## Exact base metric at the scalar point

Keep the complete scaled coarse covector $k=S^{-1/2}\eta$. The exact inverse differential of [binary normal geometry](su3-explicit-binary-normal-geometry.md), (20), gives at $B=0$

$$
\xi_t=p_Y,\qquad
\xi_\ell=\mathsf H^{-*}(m k-\mathcal A_0^*p),\qquad
\xi_s=p-C_\ell^*\xi_\ell,
\qquad
\mathsf H=mI-m^{-1}\mathcal A_0^*\mathcal A_0.
\tag{6}
$$

To extract the coefficient quadratic in $p$, set the other independent covectors to zero only in this coefficient calculation. Define

$$
a=m^{-1}\mathcal A_0,\qquad D=aa^*=m^{-2}\mathcal A_0\mathcal A_0^*.
\tag{7}
$$

Then $\xi_s=(I-D)^{-1}p$ and $\xi_\ell=-a^*(I-D)^{-1}p$. Consequently the exact base–base inverse-metric block is

$$
\boxed{
G_{bb}=(I-D)^{-1}(I+D)(I-D)^{-1}
=(I+D)(I-D)^{-2}
=I+3D+O(D^2).
}
\tag{8}
$$

This expansion is uniform on every fixed fast radius $|Y|\le M$ once $m$ is sufficiently large. The two contributions $2D$ from $|\xi_s|^2$ and $D$ from $|\xi_\ell|^2$ explain the factor three. The complete operator still contains its $p\eta$ and $\eta^2$ terms; (8) extracts one coefficient without discarding them.

For fixed bounded nonzero $B$, the same exact adjoint identity gives $C_\ell=S^{-1/2}\mathcal A_0^*$. Expansion of the binary inverse differential then gives

$$
G_{bb}=I+3\mathcal A_0S^{-1}\mathcal A_0^*
+O_K(|Y|^4/m^4).
\tag{9}
$$

Here $S^{-1}=m^{-2}I+O_K(m^{-3})$ and $T_b-I=O_K(m^{-1})$. The $C_t$ terms involve the fast covector and do not alter this coefficient quadratic in the independent base momentum. Thus (8) also determines the leading $m^{-3}$ compressed coefficient throughout a fixed bounded-child set.

## Exact-band covariance

Let $I_m$ be a normalized column for the complete nonlinear affine band, with the full neutral identity, and transport it by the actual $Y=T_bz$ identification and gauge reconstruction. A fixed fast cutoff and its exact Gram normalization can be inserted inside the true chart. The weighted band estimates make their effect smaller than any prescribed fixed inverse power of $m$; the cutoff does not change the coefficient below.

The quadratic reference covariance is $(2m)^{-1}I+O_K(m^{-2})$ on $N_C$. The exact-band correction is $O_K(m^{-3/2})$ in each fixed scaled normal Schwartz seminorm. For the latter statement, apply the weighted complementary Sylvester inverse to the exact quadratic-column residual $(V_Y+V_4)I_q$; after division by $m$ its scaled seminorm is $O_K(m^{-3/2})$. The finite Gram normalization preserves that estimate. Thus the true normal covariance has

$$
I_m^*Y_i^aY_j^bI_m
=\frac{\delta^{ab}}{2m}(\delta_{ij}-e_ie_j)I_{\mathrm n}
+O_K(m^{-2}).
\tag{10}
$$

The error is a bounded matrix on the complete neutral fiber. No preferred neutral state or fermionic polarization is chosen.

The accepted color contraction is equivalently the quadratic-form identity

$$
\sum_{a\in\mathfrak f}\|[Z,t^a]_{\mathbb R}\|^2
=2\|Z_{\mathfrak{su}(2)}\|^2+6\|Z_{\mathbb RE_0}\|^2,
\qquad Z\in\mathfrak k.
\tag{11}
$$

Its two summands are orthogonal, so it also supplies zero child–center cross contraction. Using (4), (10) and (11),

$$
I_m^*\|\mathcal A_0^*p\|^2 I_m
=\frac1{2m}\left(
2|p_{B,\perp}|^2+6|p_{C,\perp}|^2
\right)I_{\mathrm n}
+O_K(m^{-2})|p|^2.
\tag{12}
$$

Here $p_{B,\perp}$ and $p_{C,\perp}$ are the spatial projections orthogonal to $e$, in respectively the child and normalized center color factors. Both child and center momenta parallel to $e$ give zero in the leading contraction.

## Directly compressed kinetic symbol

Let $K_1$ denote the direct compression $I_m^*H_{\mathrm{physical}}I_m$, with the true chart and its exact density flattening understood. Since $I_m$ is pointwise normalized, the coefficient quadratic in the independent base momentum is exactly $\tfrac12 I_m^*G_{bb}I_m$. Derivatives of the column, density and metric enter lower orders in that momentum.

Equations (8)–(12) give

$$
\boxed{
\sigma_{p_b^2}(K_1)
=\frac12|p_b|^2 I_{\mathrm n}
+\frac{3}{2m^3}|p_{B,\perp}|^2 I_{\mathrm n}
+\frac{9}{2m^3}|p_{C,\perp}|^2 I_{\mathrm n}
+O_K(m^{-4})|p_b|^2.
}
\tag{13}
$$

In an aligned frame $e=e_5$, the child contribution is $(3/(2m^3))\sum_{i\ne5}\sum_{a=1}^3(p_i^a)^2$. Its longitudinal child coefficient and the center radial coefficient vanish at this order. The center coefficient in (13) uses the orthonormal trace coordinate specified after (2).

The coarse covector and physical gauge-spin action remain in the full compression. Their mixed term is at most first order in the independent child momentum, while their orbit-square term is of order zero in that momentum. They therefore do not change (13). This statement does not set those operators to zero or replace an unrestricted orbital covector by a bounded spin before the metric calculation.

Finally, (13) is not the kinetic term of a completed Feshbach or dynamical effective operator. A complementary physical graph driven by slow momentum has its own return term, potentially at the same order. No cancellation with that term, scalar potential, radial force, or higher-rank spectral consequence is asserted. The new deduction awaits independent review.
