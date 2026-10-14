# Physical kinetic cost of the four-block endpoint

## Result

The stabilizer-invariant endpoint from [the preceding construction](core-stabilizer-endpoint.md) extends uniquely to a physical equivariant section along its entire gauge orbit. Its forced orbital derivative is determined by an explicit color inertia operator. At the actual four-block configuration, every positive inertia eigenvalue is of order $N^{-1}$, while a color space of dimension $4k^2-1$ remains in its kernel. Consequently small color-active kinetic energy at scale $N^{-1}$ is compatible with ordinary orbital kinetic energy of order one. The inverse inertia must be retained when converting a scalar active derivative estimate into an ordinary physical derivative estimate.

These are forty-sixth-batch direct differential and representation calculations, pending independent review. The result is a calculation on an actual gauge orbit, with its induced Euclidean metric. It does not construct a normalizable low-energy packet near that orbit. The new [centralizer normal calculation](core-endpoint-normal.md) identifies a separate forced derivative for sections that continue to satisfy the potential endpoint equation.

Set

$$
N=8k,\qquad d=N^2-1,\qquad h=d^{-1},\qquad q=99/100.
\tag{1}
$$

Let $n=n(q)$ be the actual unit four-block configuration, and $y=xn$, with $x$ in a fixed compact subset of $(0,\infty)$. If $\psi$ is invariant under its connected stabilizer $H=S(U(k)^4)$, the associated physical orbit section has exact ordinary kinetic density

$$
\boxed{
\mathcal E_{\mathrm{orb}}(\psi)
=h^2\sum_{a,b}(\Lambda_y^+)_{ab}
\langle\rho_a\psi,\rho_b\psi\rangle,
\qquad
\Lambda_y=\sum_{i=1}^9\operatorname{ad}_{y_i}^*
\operatorname{ad}_{y_i}.
}
\tag{2}
$$

Here $\rho_a$ are the self-adjoint fermion color generators and $\Lambda_y^+$ is the inverse on the orthogonal complement of the stabilizer algebra, extended by zero on that algebra. Define the color Casimir quadratic form

$$
\mathcal C_F[\psi]=\sum_a\|\rho_a\psi\|^2.
\tag{3}
$$

The exact inertia spectrum below gives

$$
\boxed{
\frac{h^2N}{2(1+q)x^2}\mathcal C_F[\psi]
\le\mathcal E_{\mathrm{orb}}(\psi)
\le\frac{h^2N}{2(1-q)x^2}\mathcal C_F[\psi].
}
\tag{4}
$$

On the complete BFSS fermion module $\mathcal C_F\le24Nd$. Thus every invariant fiber vector has $\mathcal E_{\mathrm{orb}}\le C\|\psi\|^2$ on such an annulus. This upper bound by itself is far above the mass packet energy. It states the size of the forced ordinary derivative; the normalized Hamiltonian also contains the Yukawa and bosonic potential terms.

## Exact color inertia

Use the Hermitian trace-orthonormal Pauli basis $\tau_j=\sigma_j/\sqrt2$. Each of the four color blocks is $\mathbb C^2\otimes\mathbb C^k$. In block $a$, the two separate spatial directions $2a-1,2a$ contain respectively $A_q\tau_1,A_q\tau_2$; the common ninth matrix contains $C_q\tau_3$ in all four blocks. The amplitudes are

$$
A_q^2=\frac{1-q}{N},\qquad C_q^2=\frac{2q}{N}.
\tag{5}
$$

The real color bracket is the one used in [the actual-frame convention](core-polar-endpoint.md#actual-frame), so $\operatorname{ad}_{n_i}$ is skew-adjoint on the Hermitian coefficient space. Its positive sum of squares has the following complete spectrum:

| Eigenvalue of $\Lambda_n$ | Real multiplicity | Color component |
| --- | ---: | --- |
| $0$ | $4k^2-1$ | Block-diagonal $I_2\otimes\operatorname{Herm}(k)$, with the total trace removed |
| $2A_q^2$ | $24k^2$ | Off-diagonal block entries with equal $\tau_3$ sign |
| $4A_q^2$ | $4k^2$ | Block-diagonal $\tau_3\otimes\operatorname{Herm}(k)$ |
| $2(A_q^2+C_q^2)$ | $32k^2$ | Opposite-sign off-diagonal entries and block-diagonal $\tau_1,\tau_2$ components |

For the block-diagonal part, direct Pauli commutators give eigenvalues zero on $I_2$, $4A_q^2$ on $\tau_3$, and $2(A_q^2+C_q^2)$ on $\tau_1,\tau_2$. Multiplication by the $k^2$ real Hermitian coefficients and then by four gives the displayed diagonal multiplicities.

For an off-diagonal block $Z$ connecting two different occupied blocks, the four separate spatial matrices give $2A_q^2 Z$. The ninth matrix gives

$$
C_q^2\bigl(\tau_3^2Z+Z\tau_3^2-2\tau_3Z\tau_3\bigr)
=C_q^2\bigl(Z-2\tau_3Z\tau_3\bigr).
\tag{6}
$$

The two equal-sign entries of the $2\times2$ matrix have zero contribution from (6), and the two opposite-sign entries have contribution $2C_q^2$. Each type has real dimension $4k^2$ in one unordered block pair. There are six pairs, which proves the remaining multiplicities.

They sum to $d=64k^2-1$. Their weighted sum is $2N$, in agreement with the adjoint Casimir and $|n|=1$. In particular, if $\mathfrak h$ denotes the common centralizer,

$$
\ker\Lambda_n=\mathfrak h,
\qquad\dim\mathfrak h=4k^2-1,
\tag{7}
$$

and at the fixed value in (1),

$$
\boxed{
\frac{2(1-q)}{N}I_{\mathfrak h^\perp}
\le\Lambda_n|_{\mathfrak h^\perp}
\le\frac{2(1+q)}{N}I_{\mathfrak h^\perp}.
}
\tag{8}
$$

The numerical endpoints are $0.02/N$ and $3.98/N$. Since $\Lambda_{xn}=x^2\Lambda_n$, the same scale persists at the radius $x=3$ used to satisfy the scalar core barrier.

## Physical section along the orbit

Let $U(g)$ be the actual fermionic color representation. Fix the convention that a physical wave function obeys $\Psi(gy)=U(g)\Psi(y)$; using the opposite convention changes a derivative sign and leaves every formula below unchanged. For an invariant vector $\psi$, the assignment

$$
\Psi_\psi(gy)=U(g)\psi
\tag{9}
$$

is well-defined and smooth on the gauge orbit. The full stabilizer must be used in this statement. The eight separate spatial matrices force a commuting color transformation to preserve each occupied block, and each Pauli pair then forces its action to be $I_2\otimes u_a$. Its exact subgroup in $SU(N)$ is

$$
\widetilde H
=\left\{(u_1,u_2,u_3,u_4)\in U(k)^4:
\left(\prod_a\det u_a\right)^2=1\right\}.
\tag{9a}
$$

It has two components, and $H=S(U(k)^4)$ is its identity component. The central element $z=e^{2\pi i/N}I_N$ belongs to the other component: its four $u_a$ blocks have product determinant $z^{4k}=-1$. Consequently $\widetilde H=H\cup zH$. The center acts trivially on the actual fermion representation (13), since it acts trivially on each adjoint factor. Thus an $H$-invariant vector is invariant under $\widetilde H$ as well. This proves the well-definedness needed in (9), including the discrete stabilizer component.

The tangent map to the orbit is

$$
\mathcal G_y:\mathfrak{su}(N)\longrightarrow
\bigl(\mathfrak{su}(N)\bigr)^9,
\qquad
\mathcal G_y\xi=([\xi,y_i]_{\mathfrak g})_{i=1}^9.
\tag{10}
$$

It satisfies $\mathcal G_y^*\mathcal G_y=\Lambda_y$, and its kernel is $\mathfrak h$. Every orbit direction is orthogonal to $y$ and therefore is an angular direction. Differentiating (9) gives

$$
\partial_{\mathcal G_y\xi}\Psi_\psi
=i\rho(\xi)\psi.
\tag{11}
$$

Choose an orthonormal eigenbasis $e_a$ of $\Lambda_y$ on $\mathfrak h^\perp$, with positive eigenvalues $\lambda_a$. The vectors $\mathcal G_y e_a/\sqrt{\lambda_a}$ are an orthonormal tangent frame on the orbit. Summing the squared norms of (11) in this frame proves (2). Since $\rho(\xi)\psi=0$ for $\xi\in\mathfrak h$, the complete Casimir sum equals its sum over $\mathfrak h^\perp$. Equation (8) then proves (4).

All endpoint and multiplier identities propagate along the orbit by gauge covariance. In particular the subspace $\mathcal U_\sigma^H$ constructed previously gives orbit sections obeying

$$
S_b\Psi_\psi=0,\qquad
\|(f+2x^3V)\Psi_\psi\|\le Ch\|\Psi_\psi\|
\tag{12}
$$

at every point of this orbit, with the same constant as at its base point. These are pointwise identities along a lower-dimensional submanifold. They do not give a wave function in the ambient configuration-space Hilbert space.

## Casimir scale

For completeness, the Casimir bound used above follows by the same highest-weight argument as [the coefficient-row bound](core-low-degree-yukawa.md#maximum-color-casimir), now applied to all sixteen real fermion species. Pairing these species gives the exact color representation

$$
\mathcal S\simeq
\Lambda^\bullet\bigl(\mathfrak{sl}_N(\mathbb C)\otimes\mathbb C^8\bigr).
\tag{13}
$$

There is no vacuum character because the adjoint generators have zero trace. In the root normalization $|\alpha|^2=2$, every highest weight in (13) is dominated by $16\varrho$, where $\varrho$ is the Weyl vector. Indeed each of eight exterior copies chooses each positive and negative root at most once, so $16\varrho-\lambda$ is a nonnegative sum of positive roots for every dominant constituent. Hence

$$
\mathcal C_F\le C(16\varrho)I
=288|\varrho|^2I
=24Nd\,I.
\tag{14}
$$

Combining (4) and (14) gives the explicit uniform upper bound

$$
\mathcal E_{\mathrm{orb}}(\psi)
\le\frac{12N^2}{(1-q)x^2d}\|\psi\|^2.
\tag{15}
$$

This argument gives an upper bound on all invariant vectors. It does not claim that the selected residual-energy vectors attain the maximal Casimir, or that their orbital energy is small.

## What the active derivative measures

For an arbitrary differentiable fermion-valued section, the scalar active derivative from [the curl calculation](core-curl-coercivity.md) has pointwise quadratic density

$$
\mathcal K_y(\Psi)
=h^2\sum_{a,k,i}|[y_k,\partial_i]_{\mathfrak g}^{a}\Psi|^2
=h^2\sum_i\langle\partial_i\Psi,\Lambda_y\partial_i\Psi\rangle.
\tag{16}
$$

It vanishes on every derivative whose color component lies in $\mathfrak h$. There are $9(4k^2-1)$ independent such ambient derivative directions at this configuration, all orthogonal to both the orbit and the radial direction.

To describe the forced orbit contribution precisely, take the minimal ambient gradient compatible with (11), namely the gradient with zero component normal to the orbit:

$$
\nabla^{\mathrm{orb}}\Psi_\psi
=i\mathcal G_y\Lambda_y^+\rho\psi.
\tag{17}
$$

Each color component of (17) belongs to $\mathfrak h^\perp$. Thus (8) applied to (16) gives

$$
\boxed{
\frac{2(1-q)x^2}{N}\mathcal E_{\mathrm{orb}}(\psi)
\le\mathcal K_y(\nabla^{\mathrm{orb}}\Psi_\psi)
\le\frac{2(1+q)x^2}{N}\mathcal E_{\mathrm{orb}}(\psi).
}
\tag{18}
$$

In particular (15) yields

$$
\mathcal K_y(\nabla^{\mathrm{orb}}\Psi_\psi)
\le C N^{-1}\|\psi\|^2.
\tag{19}
$$

Here $\mathcal K_y(\nabla^{\mathrm{orb}}\Psi_\psi)$ denotes substitution of the displayed gradient into the quadratic expression (16). It is not asserted to be an additive summand of the active energy of an arbitrary extension: the color inertia need not preserve the ambient decomposition into orbit and normal directions.

At fixed finite rank a smooth physical extension of (9) to a tubular neighborhood exists. For example, orthogonal projection onto the compact orbit is equivariant on a sufficiently small tubular neighborhood, and pullback of (9) by this projection has derivative (17) on the orbit. Neither the width of this neighborhood nor the derivative away from the orbit is uniform in rank. This extension also need not preserve the endpoint condition away from the orbit.

The exact formulas separate two remaining issues. On $\mathfrak h^\perp$, recovering ordinary kinetic energy costs a factor of order $N$ because of (8). In $\mathfrak h$, the active principal symbol has an exact kernel, so no inverse estimate is available even at fixed rank. A physical extension satisfying the endpoint equation must address both its normal variation and the complete charge equation. The pointwise endpoint multiplicity, the orbital formula above, and a small active derivative bound do not separately resolve that coupled problem.

## Centralizer normal contribution

The independently derived [normal connection](core-endpoint-normal.md#endpoint-derivative) makes the second issue quantitative. Put $r=4k^2-1$, $m=9r$, $\nu=\sqrt{2V}$, and $M=E^{\mathsf T}F$. At the same actual configuration,

$$
\|M\|=t=\sqrt{\frac{891}{39700}}<1.
\tag{20}
$$

If a differentiable section satisfies $P_\sigma\Psi=\Psi$ near this configuration, differentiation in its $m$ orthonormal centralizer directions forces

$$
\boxed{
\frac{h^2}{x^2}\sum_{j=1}^{m}
\|(1-P_\sigma)\nabla_j\Psi\|^2
\ge\frac{4mh^2}{x^2(1+t)}\|\Psi\|^2.
}
\tag{21}
$$

At $x=3$ the coefficient divided by $h$ converges to $1/[4(1+t)]$. Unlike the orbit derivative, these forced derivatives are entirely invisible to (16) at the base point because their color directions lie in $\ker\Lambda_y$. Thus the exact endpoint equation imposes an ordinary angular kinetic cost at order $h$ even in directions where the scalar active derivative vanishes identically.

This positive ordinary kinetic term cannot simply be added as a lower bound for $L$. In the conventions of that note, set

$$
a_\alpha=c(Ee_\alpha)+i\sigma c(Fe_\alpha),\qquad
H_\sigma=I-i\sigma M,\qquad
\mathcal B_{\alpha\gamma}
=\sum_{j=1}^{m}c(D_je_\alpha)c(D_je_\gamma),
\tag{22}
$$

where $D_j$ are the coefficient maps of the centralizer coordinate directions. Its [normal supercharge formula](core-endpoint-normal.md#normal-supercharge-source) is

$$
\boxed{
(1-P_\sigma)(Q_\alpha^{\mathfrak h}+x^2t_\alpha)\Psi
=\frac i2\sum_\beta a_\beta^*
\left[
\sigma x^2\nu\,\delta_{\beta\alpha}
-\frac h{2x}\sum_\gamma
(H_\sigma^{-1})_{\beta\gamma}\mathcal B_{\alpha\gamma}
\right]\Psi.
}
\tag{23}
$$

Both terms belong to the same active one-excitation space. The residual Clifford matrix $\mathcal B$ has diagonal $mI$ and operator norm at most $16m$, so its prefactor has scale $hm=O(1)$. The radial charge and all other angular derivatives remain in the full equation. Formula (23), together with the exact orbital derivative (11), supplies the actual coupled system that an extension of the invariant endpoint must solve. No claim that it has or lacks low-energy solutions is made here.

## Yukawa expectation forces orbital energy

The color Casimir gives a complementary lower bound coupling the finite fermion fiber to its physical orbital derivative. This argument applies at an arbitrary fixed configuration $y$ and does not require a potential endpoint. Write $\lambda_* =\|\Lambda_y\|$, $\Phi(y)=\delta\sum_j y_jF_j$, and let $\psi$ be a nonzero vector invariant under its stabilizer. If $\lambda_*>0$, then

$$
\boxed{
\mathcal C_F[\psi]
\ge\frac{N^2|\langle\psi,\Phi(y)\psi\rangle|^2}
{240\lambda_*\|\psi\|^2},\qquad
\mathcal E_{\mathrm{orb}}(\psi)
\ge\frac{h^2N^2|\langle\psi,\Phi(y)\psi\rangle|^2}
{240\lambda_*^2\|\psi\|^2}.
}
\tag{24}
$$

To prove this, the exact color tensor transformation law of the Yukawa coefficient gives the finite-dimensional double-commutator identity

$$
\sum_a[\rho_a,[\rho_a,\Phi]]=2N\Phi.
\tag{25}
$$

It is the adjoint color Casimir acting on each of the nine color vectors $y_i$; it is not the fermion Casimir acting by left multiplication. In the first commutator the coefficient column is, up to an irrelevant factor of modulus one, $\delta\mathcal G_y^*(F_j\psi)_j$. Since $\|\mathcal G_y\|^2=\lambda_*$ and the full Yukawa coefficient column obeys $\delta^2\sum_jF_j^2\le240I$, one has

$$
\sum_a\|[\rho_a,\Phi]\psi\|^2
\le240\lambda_*\|\psi\|^2.
\tag{26}
$$

Pair (25) with $\psi$. Self-adjointness of $\rho_a$ and skew-adjointness of its first commutator give

$$
N\langle\psi,\Phi\psi\rangle
=\operatorname{Re}\sum_a
\langle\rho_a\psi,[\rho_a,\Phi]\psi\rangle.
\tag{27}
$$

Cauchy--Schwarz and (26) prove the first inequality in (24). The exact orbital formula (2) gives $\mathcal E_{\mathrm{orb}}\ge h^2\lambda_*^{-1}\mathcal C_F$, which proves the second. When $\lambda_*=0$, every $y_i$ is zero in $\mathfrak{su}(N)$ and $\Phi=0$, so there is no nonzero Yukawa expectation to consider.

This result can also be expressed in terms of the actual one-particle frequency $\mu(y)=\|A(y)\|$. Spinor trace orthogonality yields, for every color vector $\xi$,

$$
\langle\xi,\Lambda_y\xi\rangle
=\frac1{16}\sum_{\alpha=1}^{16}
\|A(y)(\xi\otimes e_\alpha)\|^2
\le\mu(y)^2\|\xi\|^2.
\tag{28}
$$

Thus $\lambda_*\le\mu^2$. On a configuration with $\mu\le C N^{-1/2}$, a Yukawa expectation bounded away from zero forces $\mathcal C_F[\psi]\ge cN^3\|\psi\|^2$ and $\mathcal E_{\mathrm{orb}}(\psi)\ge c'\|\psi\|^2$. The lower bound has ordinary kinetic scale one, even though the active kinetic density can have scale $N^{-1}$.

For the specific invariant endpoint subspace used above, take $x=3$, $q=99/100$, and $\|\psi\|=1$. Its multiplier constraint gives

$$
\langle\psi,\Phi\psi\rangle=-2x^4V_N+O(h),
\qquad
\lambda_*=\frac{2(1+q)x^2}{N},
\qquad V_N=\frac{397}{20000}\frac d{N^2}.
\tag{29}
$$

Substitution in (24) proves the uniform positive orbital cost

$$
\boxed{
\mathcal E_{\mathrm{orb}}(\psi)
\ge c_* -Ch,\qquad
c_*=
\frac{81(397/20000)^2}{240(199/100)^2}
>3\times10^{-5}.
}
\tag{30}
$$

The $N^4/d^2$ prefactor cancels exactly against the square of $d/N^2$ in $V_N$. This lower bound holds uniformly on the whole previously constructed invariant subspace, not only on individual residual eigenvectors. It supplies a necessary physical derivative cost omitted by a pointwise multiplier count. It is not a spectral exclusion: $L$ includes the negative Yukawa term, and the coefficient in (30) is much smaller than its magnitude at this configuration. A complete lower bound must retain that coupling and the other derivative directions.
