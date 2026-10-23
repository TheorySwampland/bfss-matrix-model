# SU(3) low pole column

Date: 2026-10-23. Batch: 094. At an actual core Dirichlet level, the direct low matching inverse has a height-independent bound on its entire residue-source column, including the complementary boundary output. Its full reconstructed physical volume norm is at most one and its physical form energy is at most the core energy. The genuine Schur inverse on the residue range has norm at most \(8L\zeta/\lambda\). Every exterior branch remains present. The inverse on the complementary source range is not controlled.

The research [entry](../ENTRY.md) was read fully. The direct low block and its quantitative residue are those of [low boundary core pole](su3-low-boundary-core-pole.md). The fixed physical trace estimate and full two-sided Poisson realization are those of [high boundary inverse](su3-high-boundary-inverse.md). The source-specific estimate below concerns the direct block, before the [high-mediated return](su3-exponential-boundary-return.md) is restored. These new deductions await independent review.

## Actual interface realization

Let \(q_H\ge0\) be the full physical SU(3) Hamiltonian form, with form domain \(\mathscr V_H\). The common trace on the unit physical sphere is denoted by \(\tau\). The actual local trace estimate supplies a fixed \(C_T\) such that

\[
\|\tau u\|_{H^{1/2}(\Sigma)}
\le C_T\bigl(q_H[u]+\|u\|^2\bigr)^{1/2},
\qquad u\in\mathscr V_H.
\tag{1}
\]

It follows by localizing the physical charge form on a fixed compact collar, where the matrix potential is bounded. No global kinetic-energy estimate by \(H\) is being assumed.

For full spherical degree cuts \(P_L=\mathbf1_{\{\ell<L\}}\) and \(Q_L=1-P_L\), define

\[
\mathscr V_L=\{u\in\mathscr V_H:Q_L\tau u=0\},
\qquad
H_L\text{ associated with }q_H|_{\mathscr V_L}.
\tag{2}
\]

The trace continuity in (1) makes this a closed form subspace. It is dense in the physical bulk Hilbert space, since physical test vectors supported away from the sphere are dense there. Thus \(H_L\) is an actual nonnegative self-adjoint interface realization. It uses the original physical differential expression on the entire ball and the entire exterior. The high boundary trace is zero; the low conormal sum is matched by its natural form boundary condition. This is a boundary constraint, not a projection onto selected exterior child states.

Write

\[
\mathcal F_L=P_LL^2(\Sigma)_{\rm phys},
\quad
J_L=A_\Sigma^{-1/2}|_{\mathcal F_L},
\quad A_\Sigma=(1-\Delta_\Sigma)^{1/2},
\quad
D_L(z)=J_L^*\mathcal M(z)J_L,
\tag{3}
\]

where \(\mathcal M=\Lambda_\Omega+\Lambda_{\rm ext}\) uses both outward conormals. For nonreal \(z\), the actual optical identity implies that \(D_L(z)\) is invertible: a nonzero boundary vector has a nonzero Poisson field, so its imaginary quadratic form is strict. Only existence of this finite inverse is used here, not a quantitative bound on arbitrary boundary sources.

## Source from the core eigenspace

Let \(\lambda\le M\) be a unit-ball physical Dirichlet level, \(L\ge256\sqrt{1+M}\) an integer, and

\[
\mathcal E_\lambda=\ker(H_{\Omega,D}-\lambda),
\quad
B_\lambda a=\tfrac12\partial_n a|_\Sigma,
\quad
C_\lambda=J_L^*B_\lambda,
\quad
C_\lambda^*C_\lambda\ge\gamma_\lambda I,
\quad
\gamma_\lambda=\frac{\lambda}{8L}.
\tag{4}
\]

The final inequality is the established quantitative low conormal capture. Every such \(\lambda\) is at least \(620\).

Let \(I_\lambda a\) be the zero extension of \(a\) from the ball to the full physical space. It lies in \(\mathscr V_L\), has zero trace, and satisfies

\[
\|I_\lambda a\|=\|a\|,
\qquad
q_H[I_\lambda a]=\lambda\|a\|^2,
\qquad
(H_L-\lambda)I_\lambda a=\tau^*B_\lambda a
\quad\text{in }\mathscr V_L^*.
\tag{5}
\]

The last expression means the boundary functional restricted to \(\mathscr V_L\); its high-degree part pairs with zero trace. Equation (5) does not put the zero-extended eigenvector in the operator domain of \(H_L\).

For \(z=\lambda+i\zeta\), \(0<\zeta\le1\), define

\[
U_\lambda(z)a
=I_\lambda a+(z-\lambda)(H_L-z)^{-1}I_\lambda a
=(H_L-\lambda)(H_L-z)^{-1}I_\lambda a.
\tag{6}
\]

The last product is a bounded spectral multiplier applied to the form vector \(I_\lambda a\). It is not an unsupported application of \(H_L\) to that vector. Equation (6) solves the form-dual equation with source (5). In each open side of the sphere it solves the homogeneous physical equation.

Let \(h_\lambda(z)a\in\mathcal F_L\) be its normalized boundary value, so
\(\tau U_\lambda(z)a=J_Lh_\lambda(z)a\). The two physical Poisson fields with this common trace reconstruct \(U_\lambda(z)a\). Their low conormal equation is exactly

\[
\boxed{
D_L(z)h_\lambda(z)a=C_\lambda a,
\qquad
h_\lambda(z)=D_L(z)^{-1}C_\lambda.
}
\tag{7}
\]

All exterior atoms, continuum components and child branches enter through this actual interface realization.

## Complete column estimate

At the center energy \(z=\lambda+i\zeta\), the multiplier in (6) obeys

\[
\left|\frac{t-\lambda}{t-\lambda-i\zeta}\right|\le1
\qquad(t\ge0).
\tag{8}
\]

The spectral theorem, including the physical form norm, gives

\[
\boxed{\begin{aligned}
\|U_\lambda(\lambda+i\zeta)a\|&\le\|a\|,\\
q_H[U_\lambda(\lambda+i\zeta)a]&\le\lambda\|a\|^2,\\
\|D_L(\lambda+i\zeta)^{-1}C_\lambda a\|
&\le C_T\sqrt{1+\lambda}\,\|a\|.
\end{aligned}}
\tag{9}
\]

The last line uses (1) and the isometry of \(J_L:\mathcal F_L\to H^{1/2}\). It controls the entire normalized low boundary output, not only its projection back onto the conormal source range. No factor \(1/\zeta\), exterior spectral gap, or child truncation appears in (9).

Let \(R_\lambda\) be the orthogonal projection in \(\mathcal F_L\) onto \(\operatorname{ran}C_\lambda\). Since \(C_\lambda:\mathcal E_\lambda\to\operatorname{ran}C_\lambda\) is invertible with inverse norm at most \(\gamma_\lambda^{-1/2}\), (9) implies the unit-source bounds

\[
\boxed{\begin{aligned}
\|D_L(\lambda+i\zeta)^{-1}R_\lambda\|
&\le C_T\sqrt{\frac{8(1+\lambda)L}{\lambda}},\\
\|\mathcal P_D(\lambda+i\zeta)J_L
 D_L(\lambda+i\zeta)^{-1}R_\lambda\|
&\le\sqrt{\frac{8L}{\lambda}}.
\end{aligned}}
\tag{10}
\]

The volume norm in the second line is the direct sum of the complete physical interior and exterior. Since their traces agree, this pair is the global physical form vector used in (9). These estimates hold on the specified residue source range; they do not bound \(D_L^{-1}\) on all sources.

## Genuine residue-range Schur inverse

Put \(T_\lambda=1-R_\lambda\). At \(z=\lambda+i\zeta\), the complete Poisson identity and its exact core eigenspace coefficient give

\[
-\operatorname{Im}\langle h,D_L(z)h\rangle
=\zeta\|\mathcal P_D(z)J_Lh\|^2
\ge\frac1\zeta\|C_\lambda^*h\|^2.
\tag{11}
\]

The compression \(D_{TT}=T_\lambda D_L(z)T_\lambda\) is invertible on its finite-dimensional range by the same strict imaginary-part argument. Define the actual Schur operator

\[
S_\lambda(z)
=D_{RR}-D_{RT}D_{TT}^{-1}D_{TR}.
\tag{12}
\]

No estimate of \(D_{TT}^{-1}\) is inserted. For \(x\in\operatorname{ran}R_\lambda\), set
\(y=-D_{TT}^{-1}D_{TR}x\). Then
\(\langle x+y,D_L(z)(x+y)\rangle=\langle x,S_\lambda(z)x\rangle\),
while \(C_\lambda^*y=0\). Hence (4) and (11) prove

\[
\boxed{\begin{aligned}
-\operatorname{Im}\langle x,S_\lambda(\lambda+i\zeta)x\rangle
&\ge\frac{\gamma_\lambda}{\zeta}\|x\|^2,\\
\|S_\lambda(\lambda+i\zeta)^{-1}\|
=\|R_\lambda D_L(\lambda+i\zeta)^{-1}R_\lambda\|
&\le\frac{8L\zeta}{\lambda}.
\end{aligned}}
\tag{13}
\]

This is a genuine inverse after eliminating the residue complement, with every off-diagonal coupling retained. Combined with (10), it bounds the full residue-source column and its much smaller return into the residue range. It does not make the complementary inverse small.

## Exact possible complement limit

Let \(E_\lambda^L=\mathbf1_{\{\lambda\}}(H_L)\), with no assumption that this projection is nonzero. Dominated convergence in the spectral measure of the form vector \(I_\lambda a\) gives

\[
U_\lambda(\lambda+i\zeta)a
\longrightarrow (1-E_\lambda^L)I_\lambda a
\quad\text{in }\mathscr V_H,
\qquad \zeta\downarrow0.
\tag{14}
\]

Since \(I_\lambda a\) has zero trace, the full boundary column consequently has the limit

\[
\boxed{
D_L(\lambda+i\zeta)^{-1}C_\lambda a
\longrightarrow
-A_\Sigma^{1/2}\tau E_\lambda^L I_\lambda a
\in\ker C_\lambda^*.
}
\tag{15}
\]

The target belongs to the kernel because (11), or the exact core Poisson coefficient, gives
\(\|C_\lambda^*h_\lambda(\lambda+i\zeta)a\|\le\zeta\|a\|\).
Thus any surviving complementary trace is precisely an overlap with an eigenprojection of the actual interface operator \(H_L\). If that projection vanishes at \(\lambda\), the column tends to zero, but no rate follows. Equation (15) asserts neither existence of an interface eigenvector nor existence of a point state of the unconstrained physical Hamiltonian.

The result is confined to \(z=\lambda+i\zeta\) and the conormal residue source range. General low boundary forcing, energy offsets from \(\lambda\), and the full complementary inverse remain separate obligations. Restoring the completed high-mediated return requires its own source and trace estimate; it is not silently included in (9)--(15).
