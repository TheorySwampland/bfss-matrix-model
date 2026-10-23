# SU(3) high boundary inverse

Date: 2026-10-23. Batch: 091. The actual full core/exterior matching operator has a coercive high boundary frequency block at every nonreal energy in the active window. On the unit physical sphere, a cutoff \(L\ge C_0(1+M)/\sqrt\zeta\) suffices, and the inverse of that compressed block has boundary \(L^2\) norm at most \(C/L\). The proof keeps the entire exterior operator, including unknown child and parent point branches. It uses a negative-energy physical Poisson estimate and the actual nonreal Dirichlet resolvent, rather than an assumed outgoing inverse.

The research [entry](../ENTRY.md) was read fully. The actual matching map is that of [matched conormal response](su3-matched-conormal-response.md). The [complete angular exclusion](su3-complete-angular-exclusion.md) is an accepted restriction on candidate point states. The companion [invariant boundary frequency](su3-invariant-boundary-frequency.md) explains why that ordinary angular restriction does not itself bound the full boundary frequency. The new result below supplies an inverse for the latter high-frequency block. Its fixed collar constants are not numerically evaluated. These deductions await independent review.

## Actual physical boundary

Use \(\Omega=\{\rho<1\}\), \(\Sigma=S^{71}\), and the full physical gauge-singlet SU(3) operator \(H\). Let

\[
H_D=H_{\Omega,D}\oplus H_{{\rm ext},D}\ge0
\tag{1}
\]

be the direct sum of its two physical Dirichlet realizations. The exterior is the whole physical region \(\rho>1\), not a chosen collection of product channels. Its unknown point and continuous spectrum are retained in (1).

For a nonreal energy, the two physical Poisson fields with common boundary value define

\[
\mathcal M(z)=\Lambda_\Omega(z)+\Lambda_{\rm ext}(z),
\tag{2}
\]

with both normals outward from their own domains and conormal \(\partial_n/2\). This is the actual matching operator in the form-dual sense already established. It also represents the fully reconstructed retained Schur problem: the unit sphere lies in the flat physical core, removing its interior changes only the \(P_c=1\) row, and the single global fast compression is unchanged. Every conic connection and coherence term remains in that reconstruction.

For this estimate use the equivalent fixed spherical Sobolev norms

\[
A_\Sigma=(1-\Delta_\Sigma)^{1/2},
\qquad
\|h\|_{H^{1/2}}=\|A_\Sigma^{1/2}h\|,
\qquad
\|h\|_{H^{-1/2}}=\|A_\Sigma^{-1/2}h\|.
\tag{3}
\]

The scalar sphere operator is tensored with the complete Clifford module and restricted to the physical boundary space. It commutes with gauge symmetry, ordinary Spin(9), fermion parity and the prescribed conjugation sign. Its full spherical degree \(\ell\) has frequency \(\sqrt{1+\ell(\ell+70)}\), which is not the ordinary Spin(9) first row.

## Negative-energy Poisson estimate

For \(a\ge1\), let

\[
\mathcal P_a h
=\bigl(\mathcal P_\Omega(-a)h,\mathcal P_{\rm ext}(-a)h\bigr)
\tag{4}
\]

be the actual pair of negative-energy Poisson fields. There are constants \(c>0\) and \(C_P<\infty\), depending only on the fixed unit collar and the rank-three coefficient bounds, such that for every \(a\ge1\),

\[
\boxed{\begin{aligned}
\langle h,\mathcal M(-a)h\rangle
&\ge c\|h\|_{H^{1/2}}^2,\\
\|\mathcal P_a h\|_{L^2(\Omega)\oplus L^2({\rm ext})}
&\le C_P\|h\|_{H^{-1/2}}.
\end{aligned}}
\tag{5}
\]

The constants in (5) are uniform in the parent energy, in \(a\), in every angular label and in the number of child channels.

For the first line, glue the two fields in (4) across their common trace to obtain a global physical form vector \(u\). Green's formula and the negative-energy Poisson equation give

\[
\langle h,\mathcal M(-a)h\rangle
=q_H[u]+a\|u\|^2.
\tag{6}
\]

A fixed compact cutoff equal to one around \(\Sigma\), the actual charge product rule and the bounded physical potential on that collar give
\(\|h\|_{H^{1/2}}\le C_T(q_H[u]+\|u\|^2)^{1/2}\).
Taking \(c=C_T^{-2}\) proves the first line of (5). This argument uses the nonnegative global form after the traces are glued; it does not assert positivity of an arbitrary free-boundary interior form.

For the second line, put \(v=(H_D+a)^{-1}f\). Nonnegativity of the actual Dirichlet operators yields

\[
\|v\|\le a^{-1}\|f\|,
\qquad
q_{H_D}[v]\le a^{-1}\|f\|^2.
\tag{7}
\]

Localize on fixed nested collars of \(\Sigma\), using zero extension of the Dirichlet vector and the charge product rule. Its local \(H^1\) norm is at most \(C a^{-1/2}\|f\|\). On \(\rho\le2\), the literal physical bounds are \(V\le16\), \(\|V_F\|\le56\). The equation

\[
\Delta v=2(V+V_F+a)v-2f
\tag{8}
\]

and the fixed localization commutator therefore give a local \(L^2\) bound for \(\Delta v\), with coefficient independent of \(a\). The fixed smooth Dirichlet boundary estimate on the ball and on a bounded annular collar then gives

\[
\|v\|_{H^2(U_0)}
+\|\partial_n v/2\|_{H^{1/2}(\Sigma)}
\le C\|f\|.
\tag{9}
\]

All geometry in (9) is fixed. The annulus estimate does not use convexity of its inner boundary: the usual integration-by-parts Hessian identity has a bounded curvature term, which is absorbed by the trace interpolation estimate and the already controlled \(H^1\) norm. The argument applies componentwise to the scalar principal part, while the matrix multiplication potential is bounded by its operator norm. Thus it introduces no angular or child multiplicity factor.

Green's identity identifies \(\mathcal P_a^*f\) with minus the sum of the two outward conormals of \((H_D+a)^{-1}f\). Equation (9), followed by duality, proves the second line of (5), first for smooth physical traces and then on \(H^{-1/2}\). In particular, (5) estimates an actual global exterior Poisson operator by a compact collar calculation and a genuine negative-energy inverse.

## Exact energy change

Fix

\[
p=1+M,
\quad a=p,
\quad z=E+i\zeta,
\quad 0\le E\le M,
\quad 0<\zeta\le1.
\tag{10}
\]

The exact Poisson resolvent identity is

\[
\mathcal P(z)
=\mathcal P_a+(z+a)(H_D-z)^{-1}\mathcal P_a.
\tag{11}
\]

The two-sided physical Green identity, with the same outward normals as in (2), consequently gives

\[
\boxed{
\mathcal M(z)-\mathcal M(-a)
=-(z+a)\mathcal P_a^*\mathcal P_a
-(z+a)^2\mathcal P_a^*(H_D-z)^{-1}\mathcal P_a.
}
\tag{12}
\]

Every return through the actual exterior is contained in the single resolvent in (12). Since \(H_D\) is self-adjoint, \(\|(H_D-z)^{-1}\|\le\zeta^{-1}\), even when \(E\) is an unknown parent or child spectral value. Also \(|z+a|\le3p\). Equations (5) and (12) yield

\[
\left|\langle h,[\mathcal M(z)-\mathcal M(-a)]k\rangle\right|
\le\frac{12C_P^2p^2}{\zeta}
\|h\|_{H^{-1/2}}\|k\|_{H^{-1/2}}.
\tag{13}
\]

No small imaginary part was dropped, and no norm estimate for a real outgoing resolvent is inserted.

## Actual high-frequency inverse

Let

\[
Q_L=\mathbf1_{[L,\infty)}(A_\Sigma),
\qquad L\ge1.
\tag{14}
\]

For \(h\in Q_LH^{1/2}\), the fixed spectral norms satisfy

\[
\|h\|_{H^{-1/2}}
\le L^{-1}\|h\|_{H^{1/2}},
\qquad
\|h\|_{H^{1/2}}^2\ge L\|h\|_{L^2}^2.
\tag{15}
\]

Thus (5) and (13) imply

\[
\operatorname{Re}\langle h,\mathcal M(z)h\rangle
\ge\left(c-\frac{12C_P^2p^2}{\zeta L^2}\right)
\|h\|_{H^{1/2}}^2.
\tag{16}
\]

Define the fixed constant

\[
C_0=\max\{1,\sqrt{24}\,C_P/\sqrt c\}.
\tag{17}
\]

For \(L\ge C_0p/\sqrt\zeta\), the actual compressed boundary operator is coercive. The coercive form theorem and (15) prove

\[
\boxed{\begin{aligned}
T_L(z)&=Q_L\mathcal M(z)Q_L\text{ is invertible},\\
\|T_L(z)^{-1}\|_{Q_LH^{-1/2}\to Q_LH^{1/2}}
&\le2/c,\\
\|T_L(z)^{-1}\|_{Q_LL^2\to Q_LL^2}
&\le\frac2{cL}.
\end{aligned}}
\tag{18}
\]

Here \(T_L\) is defined by its actual closed boundary form. Equation (18) concerns the inverse of the compressed operator. It is not the different compression \(Q_L\mathcal M(z)^{-1}Q_L\), which can receive a large return through the low-frequency space.

The cut \(Q_L\) commutes with ordinary Spin(9) and the physical constraints. Therefore (18) remains valid after restriction to the complete remaining ordinary range of batch 090, or to any of its ordinary summands, with the same constants. It does not suppress high shape frequencies merely because the ordinary first row is bounded.

At the active height from complete physical capture,

\[
\zeta_M=2^{-19500}\sqrt M\,(1+M)^{-5},
\qquad
L_M=C_0\,2^{9750}M^{-1/4}(1+M)^{7/2}
\tag{19}
\]

satisfies the required inequality. Thus the sufficient boundary frequency grows as \(M^{13/4}\) at high energy, with fixed collar constants. The complementary low-frequency physical boundary space is finite-dimensional at each \(M\). All coefficients in its matching operator still come from the full physical exterior, not a finite child model.

## What this resolves

The estimate (18) is an actual inverse component of the complete retained matching problem. Its energy and height dependence are obtained without a radiation lower bound, a child threshold gap, a conormal source chosen at its own energy, or an assumed absence of point states. It permits exact elimination of the high boundary frequencies at the active height.

It does not bound the remaining low boundary block after that elimination. In particular a physical eigenpole can still enter the full inverse through that block and feed back into high boundary traces. The finite dimension at a fixed height supplies no singular-value lower bound, no eigenvalue-count theorem near child thresholds, and no full localized resolvent estimate. As \(\zeta\downarrow0\), the present sufficient cut diverges; (18) is not a fixed-cutoff real-axis limiting absorption theorem.

The companion fixed-sector harmonic construction shows why a separate estimate of this kind is needed even after the complete ordinary cutoff. The unresolved task is now the actual coupled return on the remaining boundary frequencies, where the complete core and exterior point branches still meet.
