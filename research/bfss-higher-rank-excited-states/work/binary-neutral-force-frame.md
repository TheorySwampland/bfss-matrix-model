# Binary neutral force frame

Date: 2026-10-25. Batch: 096. This note evaluates the actual mixed normalization coefficient in [the differential source inventory](binary-fifth-order-differential-source.md) and completes the child-independent static Weyl quartic in the single positive-Gram Cartesian representative. The complete neutral bilinear matrices give $\kappa_{ea}=F_{ea}/4$ and $\kappa_{\alpha a}=5F_{\alpha a}/16$ for transverse $\alpha$. These are exact contractions of the specified graph comparison, including the derivative of the quadratic fast Hamiltonian, the true-normal Yukawa derivative, the gauge-momentum source, and the common child-Yukawa insertion. The remaining physical Gauss and current sectors are kept separate.

## Fixed graph comparison

Use the unit-mass coefficients $Y=WP$, $d_a=m\partial_{B_a}I_0$, $F_a=\partial_{B_a}V_F$ and $R=Qh_0^{-1}Q$ from the source inventory. Here $a$ is a combined child spatial/color index. The common force produces the static graph $m^{-3}R^2d_aF_a$. Its isolated squared norm cancels against the normalized higher graph; the mixed core and odd sources survive in the coefficient-unitary comparison.

The source inventory derives $I_{\mathrm{seq}}=I_{\mathrm{can}}(1+K)$ with

$$
K=i m^{-5}\sum_a\kappa_ap_a+\cdots,
\qquad
H_{\mathrm{can}}=H_{\mathrm{seq}}-[H_2,K]+\cdots.
\tag{1}
$$

This fixes the sign and frame of the term being calculated. It is not an optional change made to fit the frozen answer. Substitution of its complete derivative source into the cross Gram gives

$$
\begin{aligned}
\kappa_a={}&\operatorname{Herm}(Z^*R^2d_a)
+\frac1{16}Y^*H'_aY
-\frac18\operatorname{Herm}(Y^*W'_aP)\\
&-\frac14\operatorname{Herm}(Y^*Wd_a)
+\frac1{16}\operatorname{Herm}(Y^*[F_a,Y])
+\frac i8(Y^*c_a-c_a^*Y).
\end{aligned}
\tag{2}
$$

All terms in (2) are neutral bilinears after taking the indicated Clifford degree. The actual matrices $H'_a,W'_a,c_a$ are given explicitly in equations (8)–(9) of the source inventory. In particular the transverse gauge source has its physical factor two. The term involving $[F_a,Y]$ is the common neutral Sylvester insertion and cannot be dropped.

## Exact finite contraction

The [new exact script](binary-neutral-force-frame.py) reuses the gamma and color definitions of the frozen-contraction module without running its coefficient calculation. It evaluates (2) directly as $64\times64$ neutral matrices over rational numbers and radicals. A longitudinal and a transverse derivative in one child color determine the complete seven-class bilinear tensor by color and Spin(8) covariance. Full matrix proportionality is checked, including child–center and center–center entries; no neutral state is selected.

For a matrix multiplying $\eta^TM\eta$, the script first takes its Hermitian part and then its antisymmetric transpose part. Comparing with $F_a=\eta^TN_a\eta/2$ fixes the Majorana normalization. Its [exact output](binary-neutral-force-frame.json) is

| Term in (2), in units of $F_a$ | Longitudinal | Transverse |
| --- | ---: | ---: |
| $\operatorname{Herm}(Z^*R^2d_a)$ | $1/4$ | $1/4$ |
| $Y^*H'_aY/16$ | $0$ | $0$ |
| $-\operatorname{Herm}(Y^*W'_aP)/8$ | $0$ | $-1/16$ |
| $-\operatorname{Herm}(Y^*Wd_a)/4$ | $1/2$ | $3/8$ |
| $\operatorname{Herm}(Y^*[F_a,Y])/16$ | $-1/2$ | $-1/2$ |
| $i(Y^*c_a-c_a^*Y)/8$ | $0$ | $1/4$ |
| Total | $1/4$ | $5/16$ |

Every residual entry is exactly zero. The resulting coefficient is

$$
\boxed{
\kappa_{ea}=\frac14F_{ea},
\qquad
\kappa_{\alpha a}=\frac5{16}F_{\alpha a},
\quad \alpha\perp e.
}
\tag{3}
$$

One cancellation in the longitudinal column is particularly useful for keeping the physical sources intact. If $R_a=J\,\operatorname{ad}(q_a)|_{\mathfrak f}$, then the bosonic multiplier $H'_{\mathrm{bos}}=\sum_I z_I^TR_az_I$ obeys $H'_{\mathrm{bos}}P=-2d_{ea}$. Its contribution to the bilinear part of $Y^*H'Y$ is $+4F_{ea}$. The fast fermion one-particle block contributes $-4F_{ea}$. Thus

$$
[Y^*H'_{ea}Y]_2=4F_{ea}-4F_{ea}=0.
\tag{4}
$$

Both parts are retained in the exact script. The mixed contractions in the other rows likewise include the true normal derivative and the physical Gauss source.

## Static quartic in the specified normalization

Equation (1) contributes the constant Weyl quartic

$$
\boxed{
\Delta K_{5,\mathrm{force}}^{(4)}
=\frac1{m^5}\left[
\frac14\sum_aF_{ea}^2+
\frac5{16}\sum_{\alpha\perp e,a}F_{\alpha a}^2
\right]_4.
}
\tag{5}
$$

This is the full mixed normalization contribution in the inventory, not the norm of the force-generated graph alone. Neutral commutators and its $Bp_B$ partners remain in the complete operator comparison.

Let $G_4=[(y^s+y^c)^2]_4$. The [exact force-square map](binary-neutral-yukawa-square.md) and [frozen contraction](binary-neutral-quartic-contraction.md) then give the complete $B=p_B=p_C=0$ Weyl Clifford-grade-four coefficient in this Cartesian graph convention:

$$
\boxed{
m^5\left(K_{5,\mathrm{frozen}}^{(4)}
+\Delta K_{5,\mathrm{force}}^{(4)}\right)
=
\frac1{16}\left[
-\sum_aF_{ea}^2+
\sum_{\alpha\perp e,a}F_{\alpha a}^2
\right]_4
-\frac58G_4.
}
\tag{6}
$$

The first term of (6) belongs to the known constant-quartic map of a child-linear fermionic coordinate function. This membership alone does not establish removal: the full ordered momentum and multiplication partners in [the fermionic stress identity](binary-fermionic-stress-identity.md) must agree with the actual operator.

The direct-source completeness follows from the differential inventory. Ordinary derivatives of the static graph and scalar insertions have neutral degree at most two. The isolated force-square top grade cancels, while its even and odd mixed words are all included in (2). Weyl ordering of a scalar $B^2p_B^2$ coefficient adds only scalar terms; ordering of a neutral-bilinear $Bp_B$ coefficient has degree at most two. Neither supplies an additional Cartesian constant quartic. Applying physical Gauss identities to these sectors is a separate operation.

The physical Gauss identity gives $G_4=12I-L_{\mathrm{child}}^2$, so (6) also has the exact representative

$$
\frac1{16}\left[
-\sum_aF_{ea}^2+
\sum_{\alpha\perp e,a}F_{\alpha a}^2
\right]_4
-\frac{15}{2}I+\frac58L_{\mathrm{child}}^2.
\tag{7}
$$

The scalar in (7) is a lower Clifford contraction and is retained. It cannot be inferred by replacing exterior products with unordered Majorana products.

## Remaining physical coefficient

The scalar $B^2p_B^2$ metric and neutral-bilinear $Bp_B$ connection can contribute additional current representatives under the physical Gauss relation. The [new actual metric jet](binary-fifth-order-child-metric.md) is nonzero and supplies the first sector. Its [coordinate and Gauss decomposition](binary-fifth-order-child-metric.md#coordinate-and-gauss-decomposition) organizes the numerically identified rational table without upgrading its certification status. The next child jet of the neutral connection and the ordered combination of all current terms remain to be determined.

Consequently (6) is the established complete Cartesian constant quartic in a fixed graph convention; it is not yet the complete Gauss-reorganized physical order-five operator. In particular (7) cannot be used to claim a scalar shift, a nonzero invariant quartic after physical reorganization, or a coordinate cancellation while its current partners are absent. The full source remainder remains $O(R^{-5})$, with complete child output. No old coefficient calculation, full Fock build or child-gap inversion is used. The new exact contraction and its physical comparison await independent review.
