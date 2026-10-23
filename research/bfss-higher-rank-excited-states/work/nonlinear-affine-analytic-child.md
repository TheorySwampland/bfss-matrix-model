# Nonlinear affine analytic child

Date: 2026-10-23. Batch: 088. The [entry](../ENTRY.md) was read in full. This note gives a complex child-coordinate neighborhood of radius proportional to the binary separation for the exact nonlinear affine spectral band. It strengthens the finite-order child derivative statement in [nonlinear affine weighted band](nonlinear-affine-weighted-band.md) to Cauchy bounds at every order in each fixed normal Schwartz seminorm.

The constants in a normal seminorm are allowed to depend on that seminorm. Their growth as its order increases is not estimated. This distinction prevents the child analyticity result from being used by itself as an exponentially accurate physical reduction.

## Exact complex family

Fix a real center frame, real $m\ge m_0(K)$, and a real child base point $B_0$ with $|B_0|\le K$. Use $x=\sqrt m\,z$. After subtracting the scalar child potential and dividing by $m$, the exact affine operator is

$$
\mathcal H_m(B)
=H_0+m^{-1}L_1(B,x)+m^{-2}L_2(B,x)
+m^{-3/2}V_Y(x)+m^{-3}V_4(x).
\tag{1}
$$

The coefficients have the meaning recorded in the weighted-band note: $L_1$ is linear in the complete child coordinate, $L_2$ is quadratic in it, both have normal polynomial degree at most two, and $V_4\ge0$ is the exact scalar normal quartic. All neutral Clifford components are retained. Extend each real polynomial in the child coordinates holomorphically to $B\in\mathbb C^{27}$, without replacing any coordinate by its complex conjugate.

Subtracting $V(B)$ in (1) matters. Its complex continuation grows quartically when $|B-B_0|$ is of order $m$. Keeping that scalar inside a fixed contour would obscure the band with a large translation. The subtraction changes neither the affine spectral projection nor its range.

For the real operator at $B_0$, let $R_0(\zeta)=(\mathcal H_m(B_0)-\zeta)^{-1}$ and $\Gamma=\{|\zeta|=1/2\}$. The accepted band gap and weighted energy estimate give, uniformly on $\Gamma$,

$$
\|R_0(\zeta)\|\le4,
\qquad
\|\langle x\rangle^2R_0(\zeta)\|\le C_K.
\tag{2}
$$

For $\delta=B-B_0$, the difference $D_m(B)=\mathcal H_m(B)-\mathcal H_m(B_0)$ is a quadratic polynomial multiplier and satisfies

$$
\|D_m(B)\langle x\rangle^{-2}\|
\le C_K\left(
\frac{|\delta|}{m}
+\frac{K|\delta|+|\delta|^2}{m^2}
\right).
\tag{3}
$$

Thus there is $c_K>0$, independent of $m$ and of every derivative order below, such that

$$
|B-B_0|<c_Km
\quad\Longrightarrow\quad
\sup_{\zeta\in\Gamma}\|D_m(B)R_0(\zeta)\|<1/4.
\tag{4}
$$

The constant can be decreased at later steps without changing this conclusion.

## Fixed contour and domain

At each fixed positive $m$, use the operator domain of $\mathcal H_m(B_0)$. Equation (2) makes every difference (3) bounded from that graph domain to $L^2$. The factorization

$$
\mathcal H_m(B)-\zeta
=\bigl(I+D_m(B)R_0(\zeta)\bigr)
\bigl(\mathcal H_m(B_0)-\zeta\bigr)
\tag{5}
$$

therefore defines a closed holomorphic family on this common domain throughout (4). Its inverse is

$$
R_m(B,\zeta)
=R_0(\zeta)\bigl(I+D_m(B)R_0(\zeta)\bigr)^{-1},
\qquad \|R_m(B,\zeta)\|\le 16/3.
\tag{6}
$$

The positive quartic coefficient $m^{-3}$ has not been changed or removed. In particular (5) does not assume a common limiting domain at $m=\infty$, or an oscillator operator bound for $V_4$.

Define the Riesz projection using the fixed counterclockwise contour,

$$
P_m(B)=\frac1{2\pi i}\oint_\Gamma
(\zeta-\mathcal H_m(B))^{-1}\,d\zeta.
\tag{7}
$$

It is holomorphic, has constant rank $2^{32}$, and agrees with the complete orthogonal low-band projection on the real base. For nonreal $B$ it is generally an oblique projection. The resolvent identity gives $\|P_m(B)-P_m(B_0)\|\le C_Kc_K$ throughout the complex ball. The real projection is $O_K(m^{-1})$ from the scalar oscillator projection $P_0$. Decreasing $c_K$ and then increasing $m_0(K)$ ensures

$$
\|P_m(B)-P_0\|\le1/4
\tag{8}
$$

on that entire ball. No individual neutral eigenvalue or eigenline has been separated.

## Fixed normal seminorm on the same ball

Write $\mathcal H_m(B)=-\Delta_x/2+\mathcal W_m(B,x)$. By (3), a further fixed decrease of $c_K$ preserves the uniform matrix lower bound

$$
\operatorname{Re}\mathcal W_m(B,x)
\ge c_0|x|^2-C_K,
\qquad
\|\partial_x^\beta\mathcal W_m(B,x)\|
\le C_{K,\beta}\langle x\rangle^4.
\tag{9}
$$

Here $\operatorname{Re}\mathcal W=(\mathcal W+\mathcal W^*)/2$. The quartic remains real and nonnegative. These bounds use only that $|B|/m$ is small, so their constants are uniform across the complex ball, although $|B|$ itself can grow proportionally to $m$.

The weighted energy identity from the preceding note applies after taking its real part. For a scalar real weight $w$, the multiplication by the non-Hermitian matrix potential causes no extra commutator: its contribution is exactly the quadratic form of $\operatorname{Re}\mathcal W$ on $wu$. Consequently the saturated-weight exterior argument and weighted elliptic bootstrap give, for every fixed pair of normal orders $a,k$,

$$
\mathfrak s_{a,k}(R_m(B,\zeta)f)
\le C_{K,a,k}\mathfrak s_{A,L}(f),
\qquad
\mathfrak s_{a,k}(P_m(B)\,\cdot)\le C_{K,a,k},
\tag{10}
$$

for suitable finite $A,L$. The seminorm is $\mathfrak s_{a,k}(u)=\sum_{|\beta|\le k}\|\langle x\rangle^a\partial_x^\beta u\|$. The constants in (10) do not depend on the point in the ball. In the projection induction, self-adjointness is unnecessary: $P_m$ commutes with $\mathcal H_m$, and both $P_m$ and $\mathcal H_mP_m$ are uniformly bounded by their contour integrals. This supplies the same lower-weight induction as on the real base.

This argument deliberately does not sum a Neumann series in each Schwartz norm. Such a series could impose a seminorm-dependent radius. Instead, the $L^2$ Neumann argument fixes the contour once, and the real-part coercivity in (9) supplies every fixed seminorm on that same neighborhood.

## Cauchy bound

Holomorphy in the strengthened operator seminorms follows from the $L^2$ holomorphy and their local bounds. One direct justification first uses a higher weighted Sobolev bound in (10) to obtain continuity in a fixed lower seminorm by interpolation, then applies the $L^2$ Cauchy formula and closedness of $\langle x\rangle^a\partial_x^\beta$. This identifies the stronger derivative with the same contour derivative.

For a unit complex direction $v$, the one-variable Cauchy estimate at the real point $B_0$ gives

$$
\boxed{
\mathfrak s_{a,k}\bigl(\partial_v^jP_m(B_0)\,\cdot\bigr)
\le C_{K,a,k}\,j!\,(c_Km)^{-j}
}
\tag{11}
$$

after a harmless fixed decrease of $c_K$. For a multiindex $\alpha$, a polydisk inside the ball gives the analogous bound $C_{K,a,k}\alpha!(c'_Km)^{-|\alpha|}$; the dimension factor is absorbed into $c'_K$. These estimates hold at every finite derivative order on the full neutral band. Their radius is independent of that order.

## Holomorphic normalized column

Let $I_0$ be the fixed scalar oscillator/fast-fermion ground column, tensored with the neutral identity, in the scaled center frame. It is independent of $B$. By (8),

$$
G_m(B)=I_0^*P_m(B)I_0,
\qquad \|G_m(B)-I\|\le1/4.
\tag{12}
$$

The inverse square root defined by its binomial series at $I$ is holomorphic and uniformly bounded. Hence

$$
\boxed{
I_m(B)=P_m(B)I_0G_m(B)^{-1/2}
}
\tag{13}
$$

is a holomorphic column into the exact nonlinear band, with uniformly bounded fixed normal seminorms and the same Cauchy estimate (11). On the real base it is an isometry because $P_m=P_m^*=P_m^2$. Off the real base it is a holomorphic extension of that isometry, not a Hermitian isometry. Its holomorphic left inverse is $G_m^{-1/2}I_0^*P_m$, which equals its adjoint only on the real base.

## Limit for physical recursion

Equations (11) and (13) control arbitrarily many child derivatives at fixed normal seminorm order. They do not bound the sequence $C_{K,a,k}$ as $a$ or $k$ tends to infinity. A repeated physical correction can increase normal polynomial degree or normal derivative order with the correction order. Substituting $a,k\sim j$ into (11) therefore introduces an uncontrolled sequence of constants. The result does not establish a factorial bound for that whole recursion, an optimally truncated exponentially small source, or control of an exponentially long odd crossing.

The exact physical gauge metric, density, mixed slow derivatives and time/localization terms also remain separate from the affine complex family. The useful new input is a genuine radius proportional to $m$ for the exact nonlinear child-band projection and its normalized column, with all neutral states retained. The new deductions await independent review.
