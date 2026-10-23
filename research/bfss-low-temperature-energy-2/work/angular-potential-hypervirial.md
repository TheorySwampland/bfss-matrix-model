# Angular potential Hessian and hypervirial

The actual BFSS potential has an explicit angular Hessian consisting of color inertia, commutator curvature, and a gauge-orbit term. Gauss' law converts the last term in its angular kinetic contraction into the fermion gauge Casimir. The resulting angular Gibbs hypervirial has an explicit scalar contact, because the Euclidean Laplacian of the quartic potential is exactly \(16N^2|X|^2\).

There is also a pointwise positive-subspace statement for the full matrix potential \(V+F\). Outside a bosonic tangent subspace whose dimension is bounded by the soft color-inertia count and the commutator curvature, its spherical Hessian is positive for every fermion vector. The Yukawa contribution to the normalized Hessian has operator norm at most \(2w^{-3/2}\). This is a count of exceptional bosonic directions, not a count multiplied by the fermion Hilbert-space dimension.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The coordinate convention and Hodge identity are those of [gauge horizontal contact](gauge-horizontal-contact.md). The physical angular operator comes from [polar supercharge form](polar-supercharge-form.md), and the Yukawa norm is recorded in [polar thermal source](polar-thermal-source.md). This note complements the [angular force current identity](angular-force-current.md). All Gibbs expectations below are ordinary physical angular traces at a fixed positive radius; no identification with the conditional angular density of the full radial Gibbs state is made.

## Fixed-radius fiber

Put

\[
d=N^2-1,\qquad n=9d,\qquad
c=(2N)^{-1/2},\qquad r=|X|>0,
\qquad q_n=\frac{(n-1)(n-3)}4.
\tag{1}
\]

Let \(S_r\subset\mathbb R^{9d}\) be the sphere of radius \(r\), with its induced metric, gradient \(\nabla_r\), and Laplacian \(\Delta_r\). The finite-dimensional fermion Hilbert space is denoted by \(\mathscr F_N\). Restrict \(L^2(S_r)\otimes\mathscr F_N\) to the singlet subspace for the combined orbital and fermion gauge action. On this physical angular fiber the original angular operator is

\[
\boxed{
B_N(r)
=c^2\left(-\Delta_r+\frac{q_n}{r^2}\right)+V(X)+F(X).
}
\tag{2}
\]

The scalar \(q_n/r^2\) is the centrifugal term associated with the radial half-density convention. It is constant on \(S_r\). For every \(\beta>0\), define

\[
Z_{\rm ang}(\beta,r)
=\operatorname{Tr}_{\rm phys,ang}e^{-\beta B_N(r)},
\qquad
\rho_{\beta,r}^{\rm ang}
=Z_{\rm ang}^{-1}e^{-\beta B_N(r)}.
\tag{3}
\]

At fixed \(N,r>0\), this is the restriction of a smooth elliptic matrix operator on a compact sphere. Its heat trace and all heat-weighted differential forms used below are finite. The notation \(\langle\cdot\rangle_{\beta,r}^{\rm ang}\) refers to (3), and is abbreviated to \(\langle\cdot\rangle\) within the calculations.

## Coordinate geometry

Let \(\mathfrak g\) be the real Hilbert space of traceless Hermitian matrices, with inner product \(\langle Z_1,Z_2\rangle=\operatorname{Tr}(Z_1Z_2)\). Use the real bracket

\[
[Z_1,Z_2]_{\mathbb R}=\frac{[Z_1,Z_2]}i,
\qquad
\operatorname{Tr}(t_at_b)=\delta_{ab}.
\tag{4}
\]

For \(X=(X_1,\ldots,X_9)\in\mathfrak g^9\), define

\[
\begin{aligned}
\mathcal B(X)_{ij}&=[X_i,X_j]_{\mathbb R},\qquad i<j,\\
D_i z&=[X_i,z]_{\mathbb R},\\
(\mathcal A_Xz)_i&=D_i z=i[z,X_i],\\
\mathcal I_X&=\mathcal A_X^*\mathcal A_X=-\sum_iD_i^2,\\
(\ell_XY)_{ij}&=D_iY_j-D_jY_i,\qquad i<j,\\
\mathcal M_X&=I_9\otimes\mathcal I_X.
\end{aligned}
\tag{5}
\]

Thus \(\mathcal A_X\) is the infinitesimal gauge-orbit map, and \(\ell_X\) differentiates the commutator two-form. In this convention

\[
V(X)=\frac N2\sum_{i<j}|\mathcal B(X)_{ij}|^2.
\tag{6}
\]

The self-adjoint curvature operator on the real tuple space is

\[
(\mathcal C_XY)_i
=-\sum_j[\mathcal B(X)_{ij},Y_j]_{\mathbb R},
\qquad
\mathcal B(X)_{ji}=-\mathcal B(X)_{ij}.
\tag{7}
\]

The Hodge identity and its quadratic-form version are

\[
\boxed{
\mathcal A_X\mathcal A_X^*+\ell_X^*\ell_X
=\mathcal M_X+\mathcal C_X,
\qquad
\langle Y,\mathcal C_XY\rangle
=2\sum_{i<j}
\langle\mathcal B(X)_{ij},[Y_i,Y_j]_{\mathbb R}\rangle.
}
\tag{8}
\]

The normalization \(f_{acd}f_{bcd}=2N\delta_{ab}\) gives

\[
\boxed{\|\mathcal C_X\|_{\rm HS}^2=8V(X).}
\tag{9}
\]

These are pointwise finite-dimensional identities, proved in the Hodge section of [gauge horizontal contact](gauge-horizontal-contact.md#hodge-identity). They do not require a regular gauge orbit or a lower positive inertia eigenvalue.

## Potential Hessian

For a real tuple \(Y\),

\[
\mathcal B(X+tY)
=\mathcal B(X)+t\ell_XY+t^2\mathcal B(Y).
\]

Differentiating (6) twice and using (8) gives

\[
\begin{aligned}
\operatorname{Hess}_EV(X)[Y,Y]
&=N\|\ell_XY\|^2
+2N\sum_{i<j}
\langle\mathcal B(X)_{ij},[Y_i,Y_j]_{\mathbb R}\rangle\\
&=N\langle Y,(\ell_X^*\ell_X+\mathcal C_X)Y\rangle.
\end{aligned}
\]

Consequently the full Euclidean Hessian is

\[
\boxed{
\operatorname{Hess}_EV
=N\left(
\mathcal M_X+2\mathcal C_X-\mathcal A_X\mathcal A_X^*
\right).
}
\tag{10}
\]

Since \(V\) is homogeneous of degree four, its spherical Hessian on tangent vectors \(Y,Z\perp X\) is

\[
\boxed{
\operatorname{Hess}_{S_r}V[Y,Z]
=N\left\langle Y,
(\mathcal M_X+2\mathcal C_X-\mathcal A_X\mathcal A_X^*)Z
\right\rangle
-\frac{4V}{r^2}\langle Y,Z\rangle.
}
\tag{11}
\]

Define the horizontal tangent space

\[
\mathscr H_X
=\{Y\in\mathfrak g^9:
\langle X,Y\rangle=0,\ \mathcal A_X^*Y=0\}.
\tag{12}
\]

On this space the gauge-orbit term in (11) vanishes. The original Yukawa operator \(F(X)\) is linear in \(X\), so its Euclidean Hessian is zero and its spherical Hessian is

\[
\operatorname{Hess}_{S_r}F[Y,Z]
=-\frac{F(X)}{r^2}\langle Y,Z\rangle.
\tag{13}
\]

Here (13) is an identity of operators on \(\mathscr F_N\). Thus the Hessian of the full matrix potential, compressed to \(\mathscr H_X\otimes\mathscr F_N\), is

\[
\boxed{
\operatorname{Hess}_{S_r}(V+F)
=
N(\mathcal M_X+2\mathcal C_X)\otimes1
-I\otimes\frac{4V+F}{r^2},
}
\tag{14}
\]

with the bosonic operators on the right compressed to \(\mathscr H_X\). No pointwise sign of \(F\) has been assumed.

## Radial source and Laplacian

The curvature does not vanish on the radial tuple. Directly from (5) and (7),

\[
\mathcal A_X^*X=0,\qquad
\ell_XX=2\mathcal B(X),\qquad
\boxed{\mathcal C_XX=\mathcal M_XX.}
\tag{15}
\]

For example, the \(i\)-th component of the last equality is

\[
-\sum_j[\mathcal B(X)_{ij},X_j]_{\mathbb R}
=-\sum_j[X_j,[X_j,X_i]_{\mathbb R}]_{\mathbb R}.
\]

The gradient and its angular projection therefore have the exact forms

\[
\boxed{
\nabla_EV=N\ell_X^*\mathcal B(X)=N\mathcal M_XX,
\qquad
Y_V:=\nabla_rV
=N\mathcal M_XX-\frac{4V}{r^2}X.
}
\tag{16}
\]

The scalar \(V\) is gauge invariant, so \(Y_V\in\mathscr H_X\). In particular, the radial curvature contraction equals the positive inertia contraction:

\[
\langle X,\mathcal C_XX\rangle
=\langle X,\mathcal M_XX\rangle
=\frac{4V}{N}.
\tag{17}
\]

For the Laplacian, each pair in (6) contributes

\[
\Delta_{X_i}
\left(\frac N2|[X_i,X_j]_{\mathbb R}|^2\right)
=N\operatorname{Tr}_{\mathfrak g}\mathcal I_{X_j}
=2N^2|X_j|^2.
\]

Every matrix occurs in eight pairs. Summing both differentiated variables of each pair proves

\[
\boxed{\Delta_EV=16N^2r^2.}
\tag{18}
\]

The polar Laplacian and degree-four homogeneity then give

\[
\boxed{
\begin{aligned}
\Delta_rV
&=16N^2r^2-\frac{4(n+2)}{r^2}V,\\
\Delta_r^2V
&=-64N^2(n+2)+\frac{16(n+2)^2}{r^4}V.
\end{aligned}
}
\tag{19}
\]

In the second line \(r\) is fixed throughout the angular differentiation.

## Physical angular hypervirial

For a smooth real function \(f\) on \(S_r\), put

\[
D_f
=-i\left(
\nabla_rf\cdot\nabla_r+\frac12\Delta_rf
\right).
\tag{20}
\]

This is the symmetric generator of the vector field \(\nabla_rf\). If \(f\) is gauge invariant, it preserves the physical angular subspace. The scalar potential \(V\) has this property.

For a smooth angular spinor \(\psi\), integration by parts on the sphere gives the quadratic-form identity

\[
\begin{aligned}
\langle\psi,i[B_N(r),D_f]\psi\rangle
={}&2c^2\int_{S_r}
\operatorname{Hess}_{S_r}f(\nabla_r\psi,\nabla_r\psi)\,d\sigma_r\\
&-\frac{c^2}{2}\int_{S_r}
(\Delta_r^2f)|\psi|^2\,d\sigma_r\\
&-\int_{S_r}
\left\langle\psi,
(\nabla_rf\cdot\nabla_r(V+F))\psi
\right\rangle_{\mathscr F_N}\,d\sigma_r.
\end{aligned}
\tag{21}
\]

The Hessian contraction in (21) uses the Hermitian extension to fermion-valued gradients. The scalar centrifugal term in (2) commutes with \(D_f\). Formula (21) is intrinsic: the curvature terms generated while commuting covariant derivatives are already included by the covariant Hessian and the integration by parts.

Choose a physical orthonormal eigenbasis \(B_N(r)\psi_k=E_k\psi_k\), and set \(p_k=e^{-\beta E_k}/Z_{\rm ang}\). Define

\[
\mathcal H_V
:=\sum_k p_k\int_{S_r}
\operatorname{Hess}_{S_r}V(\nabla_r\psi_k,\nabla_r\psi_k)\,d\sigma_r.
\tag{22}
\]

Every diagonal expectation of the commutator in (21) is zero. For \(f=V\), one has \(\nabla_rV=Y_V\), \(Y_V\cdot\nabla_rV=|Y_V|^2\), and \(Y_V\cdot\nabla_rF=F(Y_V)\), where \(F(Y_V)\) is the original linear Yukawa map evaluated at the tuple \(Y_V(X)\). Summing (21) against \(p_k\) therefore proves

\[
\boxed{
\left\langle |Y_V|^2+F(Y_V)\right\rangle
=2c^2\mathcal H_V-\frac{c^2}{2}\langle\Delta_r^2V\rangle.
}
\tag{23}
\]

Using (19) and \(c^2=1/(2N)\) gives the explicit BFSS contact:

\[
\boxed{
\left\langle |Y_V|^2+F(Y_V)\right\rangle
=\frac{\mathcal H_V}{N}
+16N(n+2)
-\frac{4(n+2)^2}{Nr^4}\langle V\rangle.
}
\tag{24}
\]

The signed source \(F(Y_V)\) is retained. Fixed-radius elliptic regularity and heat smoothing justify the differential forms and the eigenbasis sum; no cyclic manipulation of an unregulated radial trace is needed.

## Gauss-Casimir insertion

Let \(G_F^a\) be the Hermitian fermion gauge generators in the orthonormal color basis (4), and let

\[
G_B^a=-i(\mathcal A_Xt_a)\cdot\nabla_r.
\]

Physical angular spinors satisfy

\[
(G_B^a+G_F^a)\psi=0.
\tag{25}
\]

Since the gauge-orbit vectors \(\mathcal A_Xt_a\) are tangent to \(S_r\), this implies pointwise

\[
\|\mathcal A_X^*\nabla_r\psi\|^2
=\sum_a\|G_F^a\psi\|^2.
\tag{26}
\]

Write \(G_F^2=\sum_a(G_F^a)^2\). For a real symmetric tuple-space matrix field \(K(X)\), use the shorthand

\[
\langle\nabla_r,K\nabla_r\rangle
:=\sum_kp_k\int_{S_r}
\langle\nabla_r\psi_k,K(X)\nabla_r\psi_k\rangle\,d\sigma_r.
\tag{27}
\]

Substitution of (11) and (26) into (22) proves the exact insertion

\[
\boxed{
\frac{\mathcal H_V}{N}
=
\left\langle\nabla_r,
\left(\mathcal M_X+2\mathcal C_X-\frac{4V}{Nr^2}I\right)
\nabla_r\right\rangle
-\langle G_F^2\rangle.
}
\tag{28}
\]

Thus the physical angular hypervirial retains an explicitly negative fermion gauge-Casimir term, rather than an unspecified vertical kinetic contribution. Equation (28) does not discard the curvature kinetic form or the horizontal derivative.

## Horizontal positive subspace

Define the normalized quantities

\[
w=\frac{r^2}{2N},\qquad
v=\frac V{N^2},\qquad
q_X=\frac{4V}{r^4}=\frac v{w^2},
\qquad
\widehat{\mathcal M}=\frac N{r^2}\mathcal M_X,
\qquad
\widehat{\mathcal C}=\frac N{r^2}\mathcal C_X.
\tag{29}
\]

The original Yukawa estimate is

\[
\|F(X)\|\le f_Nr,\qquad f_N=\sqrt{32Nd}.
\]

Consequently

\[
\boxed{
\left\|\frac F{r^4}\right\|
\le\varepsilon_X
:=\frac{f_N}{r^3}
=2\frac{\sqrt d}{N}w^{-3/2}
\le2w^{-3/2}.
}
\tag{30}
\]

Equations (9) and (14) give

\[
\|\widehat{\mathcal C}\|_{\rm HS}^2
=2N^2q_X
\tag{31}
\]

and the following operator lower bound on the horizontal tangent fiber:

\[
\boxed{
\frac1{r^2}\operatorname{Hess}_{S_r}(V+F)
\succeq
\left[
\widehat{\mathcal M}+2\widehat{\mathcal C}
-(q_X+\varepsilon_X)I
\right]\big|_{\mathscr H_X}\otimes1_{\mathscr F_N}.
}
\tag{32}
\]

For \(a>q_X+\varepsilon_X\), let

\[
m_a(X)
=\operatorname{Tr}_{\mathfrak g}
\mathbf1_{[0,\,ar^2/N]}(\mathcal I_X),
\qquad
\delta_X=a-q_X-\varepsilon_X>0.
\tag{33}
\]

There exists a real bosonic subspace \(E_X\subset\mathscr H_X\) such that

\[
\boxed{
\operatorname{codim}_{\mathscr H_X}E_X
\le
9m_a(X)+\frac{8N^2q_X}{\delta_X^2},
\qquad
\operatorname{Hess}_{S_r}(V+F)\big|_{E_X\otimes\mathscr F_N}\succ0.
}
\tag{34}
\]

To prove this, remove the spectral subspace of \(\widehat{\mathcal M}\) with eigenvalues at most \(a\), of dimension \(9m_a(X)\). Also remove the spectral subspace of \(\widehat{\mathcal C}\) with eigenvalues at most \(-\delta_X/2\). Its dimension is at most

\[
\frac{4\|\widehat{\mathcal C}\|_{\rm HS}^2}{\delta_X^2}
=\frac{8N^2q_X}{\delta_X^2}.
\]

Intersect the two remaining subspaces with \(\mathscr H_X\). On their intersection, the bosonic operator on the right of (32) is strictly positive. The lower bound in (32) then proves positivity on the entire tensor product \(E_X\otimes\mathscr F_N\), including sums of elementary tensor vectors. The two spectral subspaces need not commute.

The dimension bound in (34) is entirely bosonic. It selects the same positive bosonic subspace for every fermion vector and does not acquire a factor \(\dim\mathscr F_N\). It is not an upper bound of that numerical size on the total negative eigenvalue multiplicity of the tensor-product operator. No rank-uniform positive gap on \(E_X\) is asserted.

For example, on a region with \(q_X\le\eta\) and \(w\ge R^2\), any \(a>\eta+2R^{-3}\) gives

\[
\frac{\operatorname{codim}_{\mathscr H_X}E_X}{N^2}
\le
9\frac{m_a(X)}{N^2}
+\frac{8\eta}{(a-\eta-2R^{-3})^2}.
\tag{35}
\]

Thus the curvature contribution is small when \(\eta\) is small relative to the square of the chosen inertia threshold, while the actual soft-inertia fraction remains explicit.

## Scope

Equations (10), (18), (24), and (28) are exact statements about the original BFSS potential and the ordinary physical angular Gibbs state. Equation (34) is a pointwise positive-subspace theorem for the full matrix potential, including its Yukawa contribution. Singular gauge orbits cause no difficulty: the horizontal space is defined by a kernel, and no gauge-orbit pseudoinverse is used.

The hypervirial still contains the signed Yukawa source \(F(Y_V)\) and the curvature-weighted kinetic form. The positive-subspace statement retains all weak-inertia directions. Neither result alone controls the signed full-current temperature difference, supplies an angular heat-trace asymptotic, or replaces the full radial Gibbs state by the fixed-radius angular trace.
