# Spectator volume control review

Independent review of [Spectator volume control](spectator-volume-control.md), including all 23 displayed equations, for the [fixed-spectator tube](fixed-spectator-tube.md) on the enlarged cone from [fixed-spectator reach](fixed-spectator-reach.md). The complete [entry](../ENTRY.md), [problem](../input/problem.md), and relevant tube notes were read. This review concerns two measure-change contributions. It does not bound the horizontal derivative of the normal Jacobian or prove a full energy-recovery estimate.

Both proposed estimates pass, including the constants 576, 144, and 72 and the complex trace factor in the base determinant.

## Orbit convention

Let \(M=n+q\), \(D=A\oplus B\), and let \(E=\operatorname{Herm}_0(M)^9\) have its real Hilbert–Schmidt metric. The fixed spectator \(B\) has a positive adjoint gap, and the corner–spectator intertwiner has a positive gap. At \(D\), let

\[
\mathfrak m=
\left\{\begin{pmatrix}0&Z\\-Z^*&0\end{pmatrix}:Z\in M_{n,q}(\mathbb C)\right\}
\oplus\mathfrak{su}(q)
\]

with real anti-Hermitian Hilbert–Schmidt metric. Define \(\mathcal O_DK=([K,D_I])_I\), and define its positive Gram operator \(\Gamma_D=\mathcal O_D^*\mathcal O_D\). Write

\[
F(D)=\operatorname{Tr}_{\mathbb R}\Gamma_D^{-1}.
\]

For \(L_IZ=A_IZ-ZB_I\), put \(G=\sum_I L_I^2=\mathcal L_{A,B}^*\mathcal L_{A,B}\). Each \(L_I\) is self-adjoint on the complex Hilbert space \(W=M_{n,q}(\mathbb C)\). A cross generator corresponding to \(Z\) has squared norm \(2\|Z\|_{\rm HS}^2\), and its orbit tangent has squared norm \(2\sum_I\|L_IZ\|_{\rm HS}^2\). Consequently the cross block of \(\Gamma_D\) is the realification of \(G\), with no extra scalar factor. Hence

\[
\boxed{
F(D)=2\operatorname{Tr}_{\mathbb C}G^{-1}
+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}.}
\tag{1}
\]

The spectator term is a real trace; identifying anti-Hermitian with Hermitian generators by multiplication by \(i\) preserves it. A zero-dimensional spectator sector when \(q=1\) contributes zero.

## Tangent contraction

The tangent space splits orthogonally as the internal traceless corner variations and the orbit image \(\mathcal O_D\mathfrak m\). Denote the first projection by \(P_A\). For \(\xi=H+[K,D]\), the curve

\[
D(t)=e^{tK}(D+tH)e^{-tK}
\]

lies in the fixed-spectator base and has initial velocity \(\xi\). Its acceleration is \(2[K,H]+[K,[K,D]]\). With \(P_N\) the orthogonal normal projection, this proves

\[
\mathrm{II}(\xi,\xi)=P_N[K,\xi+H].
\tag{2}
\]

The map \(\mathcal K:T_D\mathcal M_B\to\mathfrak m\) recovering \(K\) vanishes on the internal corner directions and inverts \(\mathcal O_D\) on its image. Its squared Hilbert–Schmidt norm is exactly \(F(D)\).

Let \(0\le T\le2I\) be a self-adjoint operator on the real tangent space, and let \(e_l\) be an orthonormal tangent basis. Put

\[
\eta_l=T^{1/2}e_l,\qquad
K_l=\mathcal K\eta_l,\qquad
V_l=(I+P_A)\eta_l.
\]

Then

\[
\sum_l\|K_l\|_{\rm HS}^2
=\operatorname{Tr}(\mathcal K T\mathcal K^*)\le2F(D).
\tag{3}
\]

Viewed as vectors in the ambient space \(E\), the frame \(V_l\) has covariance at most \(8I_E\), because \(\|I+P_A\|\le2\). For each spatial component \(I\), this implies

\[
\sum_l V_{l,I}^2
\preceq8\sum_{a=1}^{M^2-1}(t^a)^2
=8\left(M-\frac1M\right)I_M
\preceq8M I_M.
\tag{4}
\]

Here the implication from frame covariance to matrix squares is justified by positivity of the linear map sending a rank-one covariance \(|V\rangle\langle V|\) to \(V^2\). It is not an entrywise comparison of matrix squares.

Matrix row–column Cauchy–Schwarz gives, for every spatial component,

\[
\begin{aligned}
\left\|\sum_l K_lV_{l,I}\right\|_{\rm HS}
&\le\left(\sum_l\|K_l\|_{\rm HS}^2\right)^{1/2}
\left\|\sum_lV_{l,I}^2\right\|_{\rm op}^{1/2},\\
\left\|\sum_l V_{l,I}K_l\right\|_{\rm HS}
&\le\left\|\sum_lV_{l,I}^2\right\|_{\rm op}^{1/2}
\left(\sum_l\|K_l\|_{\rm HS}^2\right)^{1/2}.
\end{aligned}
\]

Each commutator sum therefore has norm at most \(8\sqrt{MF(D)}\). The weighted mean-curvature vector is

\[
\mathcal H_T
=\sum_{a,b}T_{ab}\mathrm{II}(e_a,e_b)
=P_N\left(\sum_l[K_l,V_l]\right).
\]

Summing the squared component bounds over the nine matrices yields

\[
\boxed{\quad
\|\mathcal H_T\|^2\le576M F(D).
\quad}
\tag{5}
\]

The estimate holds without a bound on the norm of the corner tuple and without replacing \(F(D)\) by its cruder gap majorant.

## Vertical half-density

At fixed base point \(D\), let \(Y\) lie in the injective normal cone with \(\|S_Y\|_{\rm op}\le1/2\). Write

\[
J(D,Y)=\det(I-S_Y),\qquad
\ell(D,Y)=\log J(D,Y),\qquad
T_Y=(I-S_Y)^{-1}.
\]

Then \(0<T_Y\le2I\). With an orthonormal normal basis \(\nu_\alpha\), differentiation in the Euclidean fiber variables gives

\[
\partial_\alpha\ell=-\operatorname{Tr}(T_YS_{\nu_\alpha}),
\qquad
\nabla_Y\ell=-\mathcal H_{T_Y},
\]

and

\[
\Delta_Y\ell
=-\sum_\alpha\operatorname{Tr}
(T_YS_{\nu_\alpha}T_YS_{\nu_\alpha})\le0.
\tag{6}
\]

Every trace on the right is the squared Hilbert–Schmidt norm of \(T_Y^{1/2}S_{\nu_\alpha}T_Y^{1/2}\). Thus no commutativity between shape operators is required.

On compactly supported smooth sections of the cone, flattening the fiber density by \(\psi=J^{-1/2}u\) gives the exact vertical form

\[
\int J|\nabla_Y\psi|^2\,dY
=\int\left(|\nabla_Yu|^2+U_J|u|^2\right)\,dY,
\qquad
U_J=\frac14|\nabla_Y\ell|^2+\frac12\Delta_Y\ell.
\]

Equations (5) and (6) prove

\[
\boxed{\quad U_J(D,Y)\le144M F(D),\qquad
\frac{U_J(D,Y)}{2M}\le72F(D).\quad}
\tag{7}
\]

The second inequality includes the physical kinetic coefficient \(1/(2M)\). It is an upper bound on the vertical scalar correction, not a claim that the correction is nonnegative or bounded in absolute value by the same expression.

## Base determinant

The fixed-spectator base density is a constant times

\[
f(A)=\det_{\mathbb C}G(A).
\]

Its logarithm is \(h=\log f\). Use the real flat metric on the nine traceless Hermitian corner matrices; their traces may have fixed nonzero values. For an orthonormal traceless Hermitian basis \(t^a\), identify \(W\) with \(\mathbb C^n\otimes\mathbb C^q\) and let \(E_a=t^a\otimes I_q\). Then

\[
\partial_{Ia}G=L_IE_a+E_aL_I,
\qquad
\partial_{Ia}^2G=2E_a^2.
\tag{8}
\]

Let \(\operatorname{Tr}_q\) be the partial trace over the spectator factor, and let \(P_{\rm Herm,0}\) be real orthogonal projection onto traceless Hermitian \(n\times n\) matrices. Cyclicity gives

\[
\nabla_Ih
=2P_{\rm Herm,0}\operatorname{Tr}_q(G^{-1}L_I).
\]

Both Hermitian and traceless projections are contractions, and partial trace obeys \(\|\operatorname{Tr}_q Z\|_{\rm HS}\le\sqrt q\|Z\|_{\rm HS}\). Consequently

\[
\begin{aligned}
|\nabla_Ah|^2
&\le4q\sum_I\|G^{-1}L_I\|_{\rm HS}^2\\
&=4q\operatorname{Tr}\left(G^{-2}\sum_IL_I^2\right)
=4q\operatorname{Tr}_{\mathbb C}G^{-1}.
\end{aligned}
\tag{9}
\]

The equality in the second line follows by cyclicity before summing over \(I\); it does not assume that \(G\) commutes with individual \(L_I\).

The completeness identity \(\sum_a(t^a)^2=(n^2-1)I_n/n\) and nine spatial indices give

\[
\Delta_AG=18\frac{n^2-1}{n}I_W.
\]

The second derivative of the logarithmic determinant therefore satisfies

\[
\begin{aligned}
\Delta_Ah
&=\operatorname{Tr}(G^{-1}\Delta_AG)
-\sum_{I,a}\operatorname{Tr}
(G^{-1}\partial_{Ia}G\,G^{-1}\partial_{Ia}G)\\
&\le18\frac{n^2-1}{n}\operatorname{Tr}_{\mathbb C}G^{-1}.
\end{aligned}
\tag{10}
\]

Every subtracted term is nonnegative because \(\partial_{Ia}G\) is self-adjoint. The complex determinant in \(f\) is precisely the square root of the real determinant of the cross metric. There is consequently no additional factor of two in (8)–(10).

For the isolated flat corner derivative square, \(\psi=f^{-1/2}u\) gives

\[
\int f|\nabla_A\psi|^2\,dA
=\int\left(|\nabla_Au|^2+U_f|u|^2\right)\,dA,
\qquad
U_f=\frac14|\nabla_Ah|^2+\frac12\Delta_Ah.
\]

Combining (9) and (10) proves the claimed bound

\[
\boxed{\quad
U_f(A)\le
\left[q+9\frac{n^2-1}{n}\right]
\operatorname{Tr}_{\mathbb C}G(A)^{-1}.
\quad}
\tag{11}
\]

This is the potential before multiplying by any physical kinetic coefficient or applying a further comparison to the tube's horizontal metric.

With the physical coefficient \(1/(2M)\), the coefficient in (11) is at most \(9/2\), hence certainly at most 5 as asserted in the source. The half-density identity also remains valid for a metric-compatible Hilbert-bundle connection in place of the flat derivative: the real covariant pairing \(2\operatorname{Re}\langle u,\nabla_Iu\rangle\) equals \(\partial_I\|u\|^2\), which is the only identity used to integrate the cross term by parts. This observation does not change the metric coefficients of the full tube.

## Domain and scope

All differential identities are valid on the positive-gap regular base and its normal cone where \(J>0\). The integration-by-parts statements hold first on compactly supported smooth sections, or on a Dirichlet core inside such a patch. They also hold for sections valued in the fixed finite-dimensional ambient fermion space.

For a uniformly gapped localized patch, (1) gives

\[
F(D)\le\frac{2nq}{c}+\frac{q^2-1}{g},
\qquad
\operatorname{Tr}_{\mathbb C}G^{-1}\le\frac{nq}{c}.
\]

These are finite constant majorants at fixed rank. A global form statement on a region where the gaps approach zero needs the corresponding integrability and form-domain argument; pointwise smoothness alone does not supply it.

More precisely, the source's extension of the vertical inequality is valid on the closure of its compact Dirichlet core for the flat vertical form plus \(L^2(F(D)\,d\operatorname{vol}\,dY)\). The displayed inequality makes the half-density transforms Cauchy in the physical vertical form whenever the original sections are Cauchy in this norm. For a section described directly rather than by this closure, its Dirichlet approximation and weighted integrability are the required hypotheses. The inequality is not being extended to arbitrary sections merely because \(J>0\).

Finally, if \(q=\zeta n\), \(0<\zeta\le1\), and the localized translated-spectator estimates give \(c\gtrsim\Lambda^2\zeta\), \(g\gtrsim\Lambda^2\), then

\[
F(D)\le\frac{2nq}{c}+\frac{q^2-1}{g}
\le C\frac{n^2}{\Lambda^2}.
\]

Both reviewed physical scalar allowances have this order. With \(\Lambda=\zeta^{-1/6}\), they and the stated spectator quartic scale \(n^2\zeta\Lambda^4\) are \(O(n^2\zeta^{1/3})\). This scale conclusion follows from the proven inverse-inertia trace estimate and has no hidden tangent-dimension factor.

The full normal-tube kinetic form contains the horizontal derivative of \(\log J\), the normal connection, and the factor \((I-S_Y)^{-2}\). Equations (7) and (11) control only the specified vertical correction and isolated flat-base density correction. They cannot be substituted for a bound on that complete horizontal square. No recovery map energy estimate, rank-pressure inequality, or target thermal limit follows from these two estimates alone.
