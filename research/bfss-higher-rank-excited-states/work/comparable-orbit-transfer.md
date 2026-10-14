# Comparable orbit transfer

Date: 2026-10-14. Batch: 043. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new induced-section and quotient-metric derivation. Inputs are the [comparable critical profile](perpendicular-varying-profile.md), the full operator and finite covariance in [weighted quartic core](weighted-quartic-core-operator.md#inherited-local-domain), and the new [quadratic logarithmic bound](comparable-quadratic-log-bound.md). No old certificate is rerun.

## Result

Fix the aligned critical point

$$
\omega=(s=0,\ c=\gamma C^\star,\ a=0,
b_4=\sqrt t\,O_1,\ b_5=\sqrt t\,O_2,\ b_6=\sqrt t\,O_3,\ b_7=b_8=b_9=0),
$$

$$
O_i=C_i^\star/\sqrt2,\qquad
(C_1^\star,C_2^\star,C_3^\star)
=(e_{23}+e_{32},e_{31}+e_{13},e_{12}+e_{21}),
\qquad t=1,\quad\gamma^2/t=1/10.
\tag{1}
$$

Let $K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6)$, $H=\operatorname{Stab}_{K_0}(\omega)$, $O=T_\omega(K_0\omega)$, and $N=O^\perp$ in the actual positive Euclidean trace metric. Then $\dim O=15$ and $\dim N=30$.

There is an exact isometric map $U_R$ from compact $H$-covariant profiles $\phi:N\to\operatorname{Hom}(V_{\lambda_0},\mathscr F)$ to physical sections supported in the tube

$$
y=Rk\omega+R^{-1/2}kz,\qquad [k,z]\in K_0\times_H N.
\tag{2}
$$

On profiles supported in $|z|\le\rho R^{3/2}$, for a fixed sufficiently small $\rho$, the actual transferred operator has the exact form

$$
\boxed{\quad
U_R^{-1}KU_R
=RQ_N+R^{-1/2}E_3+R^{-2}E_{4,R}.
\quad}
\tag{3}
$$

Here

$$
Q_N=\frac12D_z^{\mathsf T}G_ND_z
+\frac12\langle z,H_Nz\rangle+F(\omega),
\qquad
G_N=P_NG|_N,\quad H_N=H_\omega|_N,
\tag{4}
$$

$E_3$ is a fixed matrix-valued Weyl polynomial of total phase-space degree at most three, and $E_{4,R}$ has the precise polynomial-times-smooth-coefficient factorization given below. The complete Clifford matrix $F(\omega)$ remains in (4), and finite orbit charges remain in (3). No assumption that $G$ preserves $N$ is made.

At (1), $G_N$ is nondegenerate with signature $(20,10)$. All nonzero eigenvalues of the full dynamical matrix $GH_\omega$ survive in $G_NH_N$, including the certified complex growing modes. Combined with the logarithmic commutator, (3) gives the actual phase-space gap recorded in [comparable phase-space gap](comparable-phase-space-gap.md).

## Quotient metric

The principal kinetic matrix in the complete 45-dimensional normal space is

$$
G=\operatorname{diag}\!\left(I_5,\frac12I_{30},-\mu I_7,-\frac{3\mu}{2}I_3\right),
$$

in the order $(s,b,c,a)$. To test the compressed metric $G_N$, examine the restriction of $G^{-1}$ to the orbit tangent space $O$.

The twelve spatial orbit directions have only perpendicular components. Nine mix an occupied and an unused spatial direction and have squared Euclidean norm $t$; three rotate the occupied spatial frame and have squared norm $2t$. Their $G^{-1}$ norms are therefore $2t$ and $4t$, respectively.

For a color rotation around the third axis, its perpendicular derivative has an occupied spatial-rotation component and the additional derivative of $O_3$, namely $\sqrt2\operatorname{diag}(-1,1,0)$, up to sign. Subtracting the spatial tangent component leaves squared perpendicular norm $4t$. Its spin-three derivative has squared norm $24\gamma^2$: the two symmetric tensor patterns with index multisets $113$ and $223$ each have three entries of magnitude $2\gamma$. The analogous three color directions are mutually orthogonal, and their residual perpendicular parts are orthogonal to all spatial tangents.

Thus after this explicit spatial elimination, the remaining color block of the orbit $G^{-1}$ Gram form is

$$
\boxed{\quad
\left(8t-\frac{24\gamma^2}{\mu}\right)I_3.
\quad}
\tag{5}
$$

In particular its degeneracy occurs exactly at

$$
\gamma^2/t=\mu/3.
\tag{6}
$$

For $\gamma^2/t=1/10$ and the accepted $0.45<\mu<0.46$, the coefficient in (5) is at least $8t/3>0$. Hence $G^{-1}|_O$ is positive definite of rank fifteen.

For completeness, $G_N$ is degenerate precisely when $G^{-1}|_O$ is degenerate. Indeed a null vector of the compression satisfies $n\in N$ and $Gn\in O$, which is equivalent to a null vector of the restricted $G^{-1}$ form on $O$. When that restriction is nondegenerate, the $G$-orthogonal splitting

$$
\mathbb R^{45}=N\oplus G^{-1}O
$$

gives

$$
\operatorname{inertia}(G)
=\operatorname{inertia}(G_N)+\operatorname{inertia}(G^{-1}|_O).
$$

Since $G$ has signature $(35,10)$, (5) proves the signature $(20,10)$ asserted above. Above the threshold (6), the normal signature instead becomes $(23,7)$; exactly at the threshold the compression has a three-dimensional kernel. These are properties of the actual quotient metric, not of the uncompressed coordinate blocks.

## Descent of the dynamics

Because every point of $K_0\omega$ is critical, the scalar Hessian annihilates $O$. In the Euclidean decomposition $O\oplus N$,

$$
H_\omega=\begin{pmatrix}0&0\\0&H_N\end{pmatrix},\qquad
GH_\omega=
\begin{pmatrix}
0&G_{ON}H_N\\
0&G_NH_N
\end{pmatrix}.
\tag{7}
$$

Consequently the nonzero dynamical spectrum, including its algebraic multiplicities, is exactly that of $G_NH_N$. In Hamiltonian terms, zero orbit moment requires the cotangent variable to lie in $N$, and quotienting configuration by $O$ gives the quadratic form (4). The orbit component of $Gp$ is projected out by the quotient; it need not vanish.

At (1) the full Hessian has kernel dimension twenty, so $H_N$ has kernel dimension five. These are the two amplitude and three relative-orientation directions left after removing the fifteen-dimensional simultaneous orbit. They remain coordinates of the quadratic operator. The nonzero loxodromic symplectic block splits off from these and from the remaining modes. Its existence follows from (7) and the certified complex dynamical pair in the [comparable profile](perpendicular-varying-profile.md#certified-complex-exponent).

## Exact physical section

Let $\rho$ denote the given finite unitary action on $\operatorname{Hom}(V_{\lambda_0},\mathscr F)$. A profile satisfies

$$
\phi(hz)=\rho(h)\phi(z),\qquad h\in H.
\tag{8}
$$

For $L=R^{3/2}$, the map (2) is the ordinary Euclidean tubular map around the compact orbit, written as $y=Rk(\omega+z/L)$. Its density is

$$
dy=R^{15}R^{-30/2}J(z/L)\,d\sigma(kH)\,dz
=J(z/L)\,d\sigma(kH)\,dz,
\tag{9}
$$

where $d\sigma$ is the unit-radius orbit volume, $J(0)=1$, and $J$ is smooth, positive, and $H$-invariant on a fixed ball. The scale factors cancel exactly because there are fifteen orbit and thirty normal coordinates.

If $v_O=\operatorname{Vol}(K_0\omega)$, define

$$
(U_R\phi)\bigl(Rk\omega+R^{-1/2}kz\bigr)
=v_O^{-1/2}J(z/L)^{-1/2}\rho(k)\phi(z).
\tag{10}
$$

Equation (8) makes this independent of the representative of $[k,z]$. Equation (9) proves $\|U_R\phi\|=\|\phi\|$ exactly. A profile compactly supported inside the coordinate ball gives a smooth compact section, extended by zero beyond the tube, with exact full $K_0$ covariance.

The inherited conjugation and half-return conditions are imposed as well. If their finite actions preserve this orbit, they induce the corresponding extra isotropy conditions on the profile. If they map it to distinct symmetry-related orbits, use their finitely many image tubes with the prescribed signs and unitary fiber factors. Small enough relative tubes are disjoint in the latter case. This finite extension preserves the norm and estimates after a constant normalization. It does not replace orbit covariance by a bump around one representative.

## Exact gradient reduction

Choose an $H$-invariant complement $\mathfrak m$ of its Lie algebra in that of $K_0$. The map $\xi\mapsto\xi\omega$ identifies $\mathfrak m$ with $O$. For $u=z/L$, set

$$
\mathsf B(u)\xi=P_O\xi(\omega+u),\qquad
\mathsf C_z\xi=P_N\xi z.
$$

The first map is invertible near zero. Let $\mathcal T\phi$ be the $\mathfrak m^*$-valued finite fiber action specified by differentiating covariance. Without the density factor, the normal gradient is exactly $R^{1/2}D_z\phi$, while its orbit component solves

$$
R\mathsf B(u)^*p_O
=\mathcal T\phi-\mathsf C_z^*D_z\phi.
\tag{11}
$$

The half-density in (10) adds only smooth zeroth-order terms of size $R^{-1}$. More explicitly its normal contribution is $R^{-1}(i/2)\nabla_u\log J(u)$; the corresponding orbit correction has a smooth coefficient depending on $u$.

Thus the complete transformed ambient gradient, evaluated in the moving frame, is exactly

$$
\mathcal L_R=R^{1/2}\iota_ND_z+R^{-1}\mathcal B_R(z,D_z),
\tag{12}
$$

where $\iota_N:N\hookrightarrow\mathbb R^{45}$ and $\mathcal B_R$ is a first-order operator with coefficients smooth in $z/L$, multiplying either a finite fiber matrix or a word $z_jD_{z_k}$. Its coefficient functions and all their derivatives are bounded on a fixed smaller coordinate ball.

Individual ambient derivatives do not preserve scalar covariance. The correct kinetic identity uses the vector-valued gradient form:

$$
U_R^{-1}\left(\frac12D^{\mathsf T}GD\right)U_R
=\frac12\mathcal L_R^*G\mathcal L_R.
\tag{13}
$$

This follows directly from the physical gradient pairing, the isometry (10), and invariance of $G$ under $K_0$. It retains the orbit-normal mixed kinetic terms and their ordering corrections.

## Cubic and curved remainder

Taylor-expand the smooth coefficient functions of $\mathcal B_R$ at zero. Exactly on the smaller tube,

$$
\mathcal B_R=\mathcal B_0+L^{-1}\mathcal B_{1,R},
\tag{14}
$$

where $\mathcal B_0$ is a fixed polynomial differential operator of total degree at most two, and $\mathcal B_{1,R}$ is a finite sum of words of degree at most three times smooth functions of $z/L$. The integral Taylor formula supplies those functions, uniformly with all derivatives.

Combining (12)–(14), the leading kinetic term is $R D_z^{\mathsf T}G_ND_z/2$. Its cubic correction is

$$
E_{3,\mathrm{kin}}
=\frac12\left((\iota_ND_z)^*G\mathcal B_0
+\mathcal B_0^*G\iota_ND_z\right),
\tag{15}
$$

and the exact order-$R^{-2}$ kinetic remainder is

$$
E_{4,R,\mathrm{kin}}
=\frac12\left((\iota_ND_z)^*G\mathcal B_{1,R}
+\mathcal B_{1,R}^*G\iota_ND_z
+\mathcal B_R^*G\mathcal B_R\right).
\tag{16}
$$

The potential and full Clifford expansion are exact by homogeneity and criticality:

$$
\begin{aligned}
V_4(R\omega+R^{-1/2}z)
&=\frac R2\langle z,H_Nz\rangle
+\frac{R^{-1/2}}6D^3V_4(\omega)[z,z,z]+R^{-2}V_4(z),\\
F(R\omega+R^{-1/2}z)
&=RF(\omega)+R^{-1/2}F(z).
\end{aligned}
\tag{17}
$$

Thus $E_3=E_{3,\mathrm{kin}}+D^3V_4(\omega)[z,z,z]/6+F(z)$ and $E_{4,R}=E_{4,R,\mathrm{kin}}+V_4(z)$ prove (3).

For a global extension, extend the integral Taylor-remainder coefficient functions in $\mathcal B_{1,R}$ using an $H$-invariant cutoff on a slightly larger ball, and define $\mathcal B_R=\mathcal B_0+L^{-1}\mathcal B_{1,R}$ globally. A factor $z_j/L$ is absorbed into its smooth coefficient, so $\mathcal B_R$ still has degree at most two times bounded coefficient functions. Retain the symmetric form (13). After commuting derivatives across coefficients, the resulting $E_{4,R}$ is a finite sum of symmetrized terms

$$
p(Z)\,b(z/L),\qquad \deg p\le4,
\tag{18}
$$

with bounded smooth compactly supported coefficient functions $b$, together with polynomial terms such as $V_4(z)$. Here $Z=(z,D_z)$; matrix coefficients and bounded powers of $L^{-1}$ are allowed. The finite family of coefficient seminorms is uniform in $R$. This factorization is sufficient for the logarithmic commutator. An unrestricted isotropic Shubin claim is unnecessary: repeated spatial differentiation of a variable kinetic coefficient still leaves its quadratic momentum factor.

The global symmetric extension agrees with the actual transferred differential operator on every profile supported in the smaller tube. A nonlocal logarithmic multiplier may therefore be paired with this extension even when its application to the profile is not supported in the tube. The physical residual being estimated remains exactly the residual of (3).

## Logarithmic transfer

For a normalized profile define

$$
M_j(\phi)=\left(\sum_{\text{canonical words }W,\ |W|\le j}\|W\phi\|^2\right)^{1/2}.
$$

The [quadratic logarithmic bound](comparable-quadratic-log-bound.md) supplies a symmetric multiplier $A$ on the Schwartz test space of one loxodromic factor with $i[Q_N,A]\ge c_QI$, logarithmic norm control, and a one-degree commutator drop for polynomial coefficients. Average $A$ over $H$ and any finite isotropy extension from (10). Since $Q_N$ commutes with those actions, positivity persists. Canonical-word bounds are uniform under this fixed compact averaging, and the averaged multiplier preserves the physical profile covariance.

For (18), the smooth-coefficient commutator is controlled by its Fourier representation and Heisenberg translations: derivatives of the logarithm are bounded, so a coefficient at scale $L$ contributes one additional factor $L^{-1}$. The resulting bounds, detailed in [comparable phase-space gap](comparable-phase-space-gap.md), are

$$
\|[E_3,A]\phi\|\le C M_2(\phi),\qquad
\|[E_{4,R},A]\phi\|\le C\left(M_3(\phi)+L^{-1}M_4(\phi)\right).
\tag{19}
$$

Consequently, for every real $\lambda$,

$$
\boxed{\quad
\|(K-\lambda)U_R\phi\|
\ge
\frac{\left[cR-C\left(R^{-1/2}M_2+R^{-2}M_3+R^{-7/2}M_4\right)\right]_+}
{C\log(e+C M_1^2)}.
\quad}
\tag{20}
$$

In particular, for $M_j\le C_0M^j$ through $j=4$, $1\le M\le\varepsilon R^{3/4}$, and sufficiently small fixed $\varepsilon$, the residual is at least $cR/\log R$ for large $R$. The corresponding normal position scale is $R^{-1/2}M\le\varepsilon R^{1/4}$, and the leading physical normal momentum divided by $R$ has the same scale. These are explicit phase-space moment hypotheses, not automatic consequences of small exterior mass. All thirty normal variables, the exact fifteen orbit directions, and the full Clifford action remain represented in the transfer.

The companion phase-space note supplies the scalar cutoff cost and complementary-tail identity. The present result is an actual covariant transfer and a controlled-profile exclusion around the chosen comparable orbit. It does not exclude arbitrary global approximate eigenvectors with uncontrolled phase-space tails.
