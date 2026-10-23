# Survivor physical second graph

Date: 2026-10-23. Batch: 087. The [entry](../ENTRY.md) was read in full. This note removes the complete complementary $R^{-1}$ source of the [first physical graph](survivor-physical-first-graph.md), while retaining its full matrix differential compression in the coefficient Hamiltonian. It uses the exact nonlinear affine low band, rather than identifying a finite Gaussian truncation with that band.

The resulting physical reconstruction has source $O_K(R^{-2})$ on a fourth-order slow and scaled orbital differential graph. The child coordinate and kinetic operator remain quantum variables throughout. A matched change to a moving survivor frame preserves the source by an exact identity that includes the time derivative of the reconstruction. Localization still contributes its own source. No integrable error along the infinite survivor or exponentially long validity is proved.

## Exact nonlinear column

Work on the open bounded-child annulus of the preceding note,

$$
R<r<2R,\qquad |B|<K,\qquad m=\sqrt{3/2}\,r,
\tag{1}
$$

including $B_e\ne0$. Let $H_a(b)$ be the complete nonlinear affine fiber, $P(b)$ its full low-band projection, and $I_q(b)$ the quadratic reference column. The band has rank $2^{32}$, spectrum in $[-C_K,C_K]$, and complementary spectrum at least $m-C_K$. Define its exact normalized column and finite matrix by

$$
I=P I_q(I_q^*P I_q)^{-1/2},\qquad
A=I^*H_aI,\qquad
H_aI=IA,\qquad Q=1-P.
\tag{2}
$$

No neutral eigenline is selected. The inverse in (2) exists because the two band projections differ by $O_K(R^{-3/2})$.

The [weighted nonlinear band calculation](nonlinear-affine-weighted-band.md) supplies, for every fixed finite set of normal indices and base derivative orders,

$$
\|z^\alpha\partial_z^\beta\nabla_b^jI\|
\le C_{K,\alpha,\beta,j}R^{(|\beta|-|\alpha|)/2-j}.
\tag{3}
$$

The corresponding scaled orbital derivatives include the full finite Clifford/frame action on the column. The coefficient's unrestricted orbital derivatives remain separate. Four base derivatives suffice below. Also $A$ and each required fixed base derivative are uniformly bounded on (1). The scalar child quartic has not been differentiated through a spectral gap: it is a retained multiplication operator whose derivatives are bounded because $|B|<K$.

The proof of (3) uses the rescaled variable $x=\sqrt m\,z$. After subtracting the scalar child potential and dividing the fiber Hamiltonian by $m$, its potential is bounded below by $c|x|^2-C$ and has uniformly bounded polynomial coefficients of degree at most four. Its positive quartic remains in the domain. Weighted energy identities and elliptic bootstrap give a uniform Schwartz resolvent on Schwartz sources and uniform Schwartz bounds on the finite low band. The fixed contour encloses the whole band, so its differentiated formula never divides by an internal neutral energy difference. This is the additional estimate needed to replace the finite column used in batch 086.

## Actual retained operator

Choose a normal cutoff $\chi_0$, equal to one on $|z|\le1/3$ and supported in $|z|<1/2$. Let

$$
I_c=\chi_0 I(I^*\chi_0^2I)^{-1/2}.
\tag{4}
$$

Then $I_c^*I_c=1$. Equation (3) gives arbitrary fixed inverse powers of $R$ for its difference from $I$ in every normal and base graph used below. Gaussian tails are not assumed for the exact nonlinear band; its uniform moments suffice.

Let $\widetilde H$ be the exact BFSS differential operator after the true Kato normal change, exact half-density flattening and gauge reconstruction. All expressions involving it initially act on smooth coefficient functions compactly supported in (1). Define

$$
K_0=T_{\mathrm{slow},0}+A,
\qquad
E=\widetilde H I_c-I_cK_0,
\qquad
L=I_c^*E,
\qquad
K_1=K_0+L=I_c^*\widetilde H I_c.
\tag{5}
$$

The operator $T_{\mathrm{slow},0}$ is the complete reference child/center and scaled orbital kinetic operator from the first-graph note. Thus $K_1$ is the actual physical band compression. It includes the exact child kinetic, quartic and neutral Yukawa terms, all retained geometric and density terms, the band connection, and the coarse orbital contribution. It is a symmetric matrix differential operator on the coefficient core. No scalar potential is substituted for $L$.

Write $\mathfrak G_{j,R}(f)$ for the sum of norms of all ordered words of length at most $j$ in the independent child/center derivatives and $k=S^{-1/2}\eta$. Then the first-graph source proof, now using (3), gives

$$
\|Ef\|+\|Lf\|\le C_KR^{-1}\mathfrak G_{2,R}(f).
\tag{6}
$$

The proof is unchanged at the operator level: the true-normal potential difference is bounded by $C_K(|z|^2+R^{-1}|z|+R^{-1}|z|^4)$; the [complete kinetic source](binary-physical-kinetic-source.md) uses the exact inverse metric, its divergence and the $O_K(R^{-2})$ density term. Here the affine part has no truncation residual because (2) is exact. Fast cutoff commutators have arbitrarily high fixed inverse powers.

The second-order principal coefficients of $L$ are a small perturbation of the reference metric in its scaled frame. The first-order and multiplication terms are bounded on the bounded-child base. On a fixed coefficient domain with the chosen boundary condition, $K_1$ therefore has the corresponding lower-bounded elliptic self-adjoint realization. Propagation inside that domain does not by itself remove its physical localization cost.

## Complementary source coefficient

After a fixed local ordering of the coefficient covariant derivatives, expand

$$
QE=\sum_{|\alpha|\le2}F_\alpha(b,z)D_s^\alpha,
\qquad QF_\alpha=F_\alpha.
\tag{7}
$$

Each $F_\alpha$ is a column from the full neutral coefficient fiber into the fast Hilbert space. In scaled normal Schwartz seminorms, it and its required fixed base derivatives satisfy

$$
\|F_\alpha\|_{\mathcal S,q}
+\|\nabla_bF_\alpha\|_{\mathcal S,q}
+\|\nabla_b^2F_\alpha\|_{\mathcal S,q}
\le C_{K,q}R^{-1}.
\tag{8}
$$

Base differentiation need not improve this power. For example the true-normal quadratic discrepancy contains bounded child curvature coefficients times $z^2$; differentiating that bounded child coefficient still leaves a column of size $R^{-1}$. Formula (8), rather than an unjustified additional power for each derivative of the geometric source, is sufficient.

The columns in (7) include, among others, $Q\Delta V_2I$, the derivatives of $I$ in the reference slow kinetic operator, and the actual $bz$ and $bo$ inverse-metric terms. Their $P$ components belong to $L$. Gauge-spin, density and frame contributions are included in this same expansion; they are not independent omitted errors.

## Nonlinear fast inverse

For each coefficient solve the finite-input Sylvester equation

$$
H_{a,Q}X_\alpha-X_\alpha A=-F_\alpha,
\qquad QX_\alpha=X_\alpha,
\qquad H_{a,Q}=QH_aQ.
\tag{9}
$$

Its two spectra have distance at least $m-C_K$. One explicit solution is the negative contour integral

$$
X_\alpha=-\frac1{2\pi i}
\oint_{|\zeta|=m/2}
(H_{a,Q}-\zeta)^{-1}F_\alpha(\zeta-A)^{-1}\,d\zeta.
\tag{10}
$$

The contour encloses every eigenvalue of $A$ and none of $H_{a,Q}$. The weighted resolvent bound gives one factor $m^{-1}$ from each inverse and a contour length $O(m)$. Consequently

$$
\|X_\alpha\|_{\mathcal S,q}
+\|\nabla_bX_\alpha\|_{\mathcal S,q}
+\|\nabla_b^2X_\alpha\|_{\mathcal S,q}
\le C_{K,q}R^{-2}.
\tag{11}
$$

The derivative statement uses (8) and the differentiated weighted inverse; it does not require derivatives of $F_\alpha$ to be smaller than $F_\alpha$. All columns in (10) belong to the affine operator domain, and (9) is an actual Hilbert-space equation.

Define the differential reconstruction correction

$$
X=\sum_{|\alpha|\le2}X_\alpha D_s^\alpha.
\tag{12}
$$

It has norm $C_KR^{-2}$ from the second coefficient graph to the physical fiber space. It is deliberately not asserted to be a bounded operator on the entire unfiltered coefficient $L^2$ space.

## Full source after cancellation

Choose a second cutoff $\chi_1$, equal to one on $\operatorname{supp}\chi_0$ and supported in $|z|<3/4$, and let $\mathcal U$ be the exact physical reconstruction from the flattened chart. Put

$$
\mathcal J_2=\mathcal U(I_c+\chi_1X).
\tag{13}
$$

Its output lies in the full BFSS operator domain on the coefficient core. The new correction has arbitrary fixed inverse-power normal collar bounds by (11). Its cutoff commutator is therefore absorbed at order $R^{-2}$ after choosing finitely many sufficiently high moments.

To see the cancellation, first omit these arbitrarily small collar differences. Equations (5) and (7) give

$$
\widetilde H(I_c+X)-(I_c+X)K_1
=QE+\widetilde HX-XK_0-XL
+O_{K,N}(R^{-N})D_s^{\le2}.
\tag{14}
$$

The displayed negligible term accounts for using the exact affine projection $P$ in (7) and the cutoff projection $I_cI_c^*$ in (5). The pure fast coefficient terms in $\widetilde HX-XK_0$ are exactly $-QE$ by (9).

Every remaining term can be identified and bounded. Commuting the reference slow kinetic operator through the coefficient columns of $X$ uses their first and second derivatives in (11). Moving $A$ through the ordered slow derivatives in (12) uses its bounded derivatives. The actual metric and true-normal potential differences acting on $X$ contribute at most $C_KR^{-3}\mathfrak G_{4,R}$. Finally $XL$ has the same $R^{-3}$ bound, including derivatives of the coefficients of $L$. The reference commutators can be as large as $R^{-2}$ and are retained at that order. Therefore

$$
\boxed{
\|H_3\mathcal J_2f-\mathcal J_2K_1f\|
\le C_KR^{-2}\mathfrak G_{4,R}(f).
}
\tag{15}
$$

The highest-order principal terms of the common slow kinetic operator cancel in its commutator with $X$; allowing the fourth graph covers all remaining ordered derivative products without a symbol truncation. The complete child multiplication operators are used on the bounded-child base, so no unproved high-energy child graph or child spectral gap has entered.

The reconstruction obeys

$$
\|\mathcal J_2f-\mathcal U I_cf\|
\le C_KR^{-2}\mathfrak G_{2,R}(f).
\tag{16}
$$

Its squared norm differs from $\|f\|^2$ by at most $C_KR^{-4}\mathfrak G_{2,R}(f)^2$, up to arbitrarily small collar terms, because each uncut $X_\alpha$ lies in $Q$. No global differential Gram inverse is taken. In particular (13) is a controlled reconstruction on its stated differential graph, not a new bounded isometry on unrestricted coefficient $L^2$.

## Time frame and localization

For a coefficient solution with an integrable fourth graph, (15) gives the ambient Duhamel source cost

$$
C_KR^{-2}\int_0^T\mathfrak G_{4,R}(f(t))\,dt.
\tag{17}
$$

The comparison keeps the full child evolution generated by $K_1$; it does not replace the child operator by the prescribed scalar function $w(t)$.

The time-frame term can be retained exactly. Let $V_t$ and $W_t$ be differentiable physical and coefficient frame unitaries on the relevant cores. Use the matched definitions

$$
\begin{aligned}
H_t&=V_t^*H_3V_t-iV_t^*\dot V_t,\\
K_t&=W_t^*K_1W_t-iW_t^*\dot W_t,\\
J_t&=V_t^*\mathcal J_2W_t.
\end{aligned}
\tag{18}
$$

Direct differentiation gives the exact identity

$$
\boxed{
H_tJ_t-J_tK_t-i\dot J_t
=V_t^*(H_3\mathcal J_2-\mathcal J_2K_1)W_t.
}
\tag{19}
$$

Thus a moving survivor coordinate frame introduces no missing time term when both generators and the reconstruction are transformed together. The right side still pays for the fourth graph of $W_tf$. Formula (19) does not authorize dropping the frame generators or evaluating the band at a moving classical point while retaining the old coefficient equation.

An independently chosen physical localization multiplier $\chi(t,X)$ adds exactly

$$
[H_3,\chi]\mathcal J_2f-i\dot\chi\mathcal J_2f,
\qquad
[H_3,\chi]=-(\nabla_X\chi)\cdot\nabla_X-\tfrac12\Delta_X\chi.
\tag{20}
$$

These terms include entry, exit and moving-boundary costs; (15) does not bound them without information about the coefficient packet. The near-isometry and the differential graph bound alone do not prove persistent mass in a survivor tube.

Even with a uniformly bounded fourth graph and negligible localization source, (17) only yields $O_K(T/R^2)$ on a fixed annulus. Along the accepted survivor $r(t)\asymp\log(2+t)$, the available absolute majorant $r(t)^{-2}$ is not integrable. This says that the present estimate is insufficient, not that the actual residual has a nonzero lower bound or that further cancellation is impossible. Exponentially long control still requires a quantified all-orders or oscillatory mechanism and the physical tube estimate. The original spectral assertion remains unresolved. The new deductions await independent review.
