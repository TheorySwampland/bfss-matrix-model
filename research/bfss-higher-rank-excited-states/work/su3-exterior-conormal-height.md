# SU(3) exterior conormal height

Date: 2026-10-23. Batch: 089. The actual complete physical exterior has a quantitative positive-height damping floor on boundary values equal to a fixed-ball core conormal. A reflected physical core eigenvector proves this floor directly from a compact collar. The estimate is proportional to the imaginary height and therefore does not supply a nonzero real-axis radiation margin. Its input is a prescribed Dirichlet value \(B_\lambda a\), not the matched conormal force \(\operatorname{tr}^*B_\lambda a\). These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The actual core, conormal and sign convention are [retained core conormal](su3-retained-core-conormal.md). The numerical eigenvector and boundary estimates are [retained core residue](su3-retained-core-residue.md). The exterior retains the physical operator and the exact coherent lift of [global fast return](su3-global-fast-return.md), with the same Schur column as [global charge return](su3-global-charge-return.md). No child spectrum, angular type or continuum component is removed.

## Actual exterior Poisson map

Keep the fixed ball \(\Omega=\{\rho<1\}\), its boundary \(\Sigma\), and the physical exterior \(\Omega_e=\{\rho>1\}\). Its inward radial direction is the outward normal of the exterior:

\[
n_e=-\partial_\rho\quad\text{on }\Sigma.
\tag{1}
\]

Let \(H_{e,D}\) be the self-adjoint operator of the physical exterior Dirichlet charge form. It includes the complete SU(3) gauge-singlet space, full fermion module, every proper-cluster child, and the actual continuum. For \(\operatorname{Im}z>0\), the spectral theorem gives its resolvent. For a smooth physical boundary value \(h\), choose a compact physical extension \(e_h\) in a collar and define

\[
\mathcal P_e(z)h
=e_h-(H_{e,D}-z)^{-1}(H_3-z)e_h.
\tag{2}
\]

The result is independent of the extension. It is the unique square-integrable exterior solution of \((H_3-z)u=0\) with trace \(h\). Possible positive point branches and all child thresholds remain in the resolvent; no real-axis outgoing existence statement is needed for (2).

Define the physical outward conormal map by

\[
\mathcal N_e(z)h
=\left.\tfrac12\partial_{n_e}\mathcal P_e(z)h\right|_\Sigma.
\tag{3}
\]

The map is also defined weakly on the physical \(H^{1/2}\) trace space. With inner products conjugate-linear in the first entry, the actual weak Green identity gives

\[
\boxed{-\operatorname{Im}\langle h,\mathcal N_e(z)h\rangle
=(\operatorname{Im}z)\|\mathcal P_e(z)h\|_{L^2(\Omega_e)}^2.}
\tag{4}
\]

This is the nonreal Poisson identity for the self-adjoint exterior realization. It can be obtained from (2) and the closed-form Green pairing; it does not assume separate global bounds on the unweighted kinetic and potential terms. The exterior normal in (1) is essential for its sign.

## Exact retained reconstruction

The same map can be represented in the already constructed retained system without replacing the exterior by a product channel. Remove \(\Omega\) only from the full physical core row. Since \(P_c=1\), \(Q_c=0\), and the partition is flat on a neighborhood of \(\overline\Omega\), this does not change the complementary form domain or its single compression \(D_f\). In particular it uses exactly the same \(R_f(z)=(D_f-z)^{-1}\).

Lift \(u=\mathcal P_e(z)h\) by the original physical row isometry and write

\[
Wu=f+w,\qquad f=PWu,\qquad w=QWu,
\qquad b=b_\chi-\gamma E_\chi.
\tag{5}
\]

The boundary trace is entirely in the retained core row. A smooth boundary extension can be placed entirely inside the flat plateau, where its mixed columns vanish. Thus the fast equation on the resulting affine form domain has zero boundary source, and

\[
\boxed{w=-R_f(z)bf,\qquad
\mathcal S(z)f=0\text{ in the exterior},\qquad
f_c|_\Sigma=h.}
\tag{6}
\]

All equalities use the original form columns and conic domains. Conversely, reconstruction from (6) yields the physical Poisson field: its incoherent component has zero boundary trace and solves the auxiliary self-adjoint equation at nonreal \(z\), hence vanishes. The physical conormal is read from the original core-row derivative, which agrees with that of \(u\) on the flat collar. No boundary term from the physical Green form is discarded.

Since the coherent lift is an isometry and \(P,Q\) are orthogonal, (4) becomes

\[
-\operatorname{Im}\langle h,\mathcal N_e(z)h\rangle
=(\operatorname{Im}z)
\bigl(\|f\|^2+\|R_f(z)bf\|^2\bigr).
\tag{7}
\]

Thus a retained calculation must keep the complementary reconstruction norm in this identity. There is no assertion that the exterior boundary response equals the response of the positive retained principal with its return deleted.

## Compact reflected test

Let \(\lambda\ge90\), let \(a\in Z_\lambda=\ker(H_{\Omega,D}-\lambda)\), and put

\[
h=B_\lambda a=\left.\tfrac12\partial_n a\right|_\Sigma.
\tag{8}
\]

The established core bounds, homogeneous in \(a\), are

\[
\begin{aligned}
\tfrac\lambda2\|a\|^2&\le\|h\|_{L^2(\Sigma)}^2
\le\tfrac{3\lambda}2\|a\|^2,\\
\|\nabla a\|&\le\sqrt{2(\lambda+28)}\|a\|,\qquad
\|D^2a\|\le2(\lambda+29)\|a\|.
\end{aligned}
\tag{9}
\]

These bounds hold on the whole eigenspace, including its degeneracy. The full Clifford and gauge actions stay present.

On \(1<r=\rho<3/2\), let \(\Phi(r\omega)=(2-r)\omega\). Using the smooth switch \(H\) of the numerical cover, put

\[
\kappa(r)=1-H(4r-5),\qquad
v_a(r\omega)=\kappa(r)\,a((2-r)\omega),
\tag{10}
\]

and extend by zero for \(r\ge3/2\). Here \(\kappa=1\) through \(r=5/4\), and \(\kappa=0\) at \(r=3/2\). The bounds are \(|\kappa'|\le12\), \(|\kappa''|\le192\). Reflection and this radial multiplier commute with the physical gauge action and every retained fermion component.

The reflected field belongs to the actual exterior Dirichlet operator domain, has compact collar support, and obeys

\[
v_a|_\Sigma=0,\qquad
\left.\tfrac12\partial_{n_e}v_a\right|_\Sigma=h.
\tag{11}
\]

The second sign is positive: radial reflection changes the derivative sign once, and the exterior outward normal changes it again.

All constants in the collar test can be made numerical. The physical dimension is 72. The ratio of exterior to reflected interior volume density is at most \(3^{71}\), so the pullback has \(L^2\) norm at most \(2^{57}\). Also

\[
\|D\Phi\|\le1,\qquad |\Delta\Phi|\le142,
\qquad |\Delta\kappa|\le1044.
\tag{12}
\]

For the vector Laplacian, \(\Delta\Phi=-2(72-1)X/r^3\). The Hessian contraction in the chain rule costs at most \(\sqrt{72}<9\). Thus

\[
\begin{aligned}
\|v_a\|&\le2^{57}\|a\|,\\
\|\Delta v_a\|
&\le2^{57}\bigl(9\|D^2a\|+166\|\nabla a\|+1044\|a\|\bigr).
\end{aligned}
\tag{13}
\]

The literal matrix potential satisfies \(\|V+F\|\le72\) on this collar, using \(V\le\rho^4\), \(\|F\|\le28\rho\). Equations (9) and (13) give the ample uniform bound

\[
\boxed{\|(H_{e,D}-\overline z)v_a\|
\le2^{80}(\lambda+|z|+1)\|a\|.}
\tag{14}
\]

This test uses an actual core eigenvector and the actual physical coefficients in the exterior collar. It is not a model Poisson function or an asymptotic packet.

## Positive-height damping floor

Let \(u=\mathcal P_e(z)B_\lambda a\). Apply Green's identity against the compact test (10). Its zero boundary value, conormal (11), and the equation for \(u\) give

\[
\boxed{\langle u,(H_{e,D}-\overline z)v_a\rangle
=-\|B_\lambda a\|_{L^2(\Sigma)}^2.}
\tag{15}
\]

There is no boundary-at-infinity term because \(v_a\) is compactly supported. Cauchy--Schwarz and (9), (14) imply

\[
\|\mathcal P_e(z)B_\lambda a\|
\ge\frac{\lambda}{2^{81}(\lambda+|z|+1)}\|a\|.
\tag{16}
\]

In particular, for \(z=\lambda+i\eta\), \(0<\eta\le\lambda\), the denominator in parentheses is at most \(4\lambda\). Combining (4) and (16), with a small rounding allowance, proves

\[
\boxed{B_\lambda^*\bigl[-\operatorname{Im}\mathcal N_e(\lambda+i\eta)\bigr]B_\lambda
\ge2^{-170}\eta\,I_{Z_\lambda}.}
\tag{17}
\]

This is a lower bound on the actual complete exterior response, not on a selected finite set of radiating channels. On \(Y_\lambda=\operatorname{Ran}B_\lambda\), (9) also gives

\[
-\operatorname{Im}\langle h,\mathcal N_e(\lambda+i\eta)h\rangle
\ge2^{-171}\frac\eta\lambda\|h\|_{L^2(\Sigma)}^2.
\tag{18}
\]

If \(\mathcal T\) is the fixed physical trace norm used in the core residue note, its bound \(\|B_\lambda a\|_{\mathcal T}\le2\lambda\|a\|\) gives the weaker trace-space version

\[
-\operatorname{Im}\langle h,\mathcal N_e(\lambda+i\eta)h\rangle
\ge2^{-172}\eta\lambda^{-2}\|h\|_{\mathcal T}^2,
\qquad h\in Y_\lambda.
\tag{19}
\]

The constants do not depend on the eigenspace multiplicity, the exterior onset, the child spectral decomposition, or the existence of unknown real positive point branches.

## Scale and input distinction

At the active physical height \(\eta=2^{-19500}\sqrt\lambda\,(1+\lambda)^{-5}\), the guaranteed eigenspace floor in (17) is

\[
2^{-19670}\sqrt\lambda\,(1+\lambda)^{-5}I_{Z_\lambda}.
\tag{20}
\]

This tends to zero with the height. By comparison, the already proved interior pole on the same prescribed boundary value obeys

\[
-\operatorname{Im}\langle B_\lambda a,
\mathcal N_\Omega(\lambda+i\eta)B_\lambda a\rangle
\ge\frac{\lambda^2}{4\eta}\|a\|^2.
\tag{21}
\]

Equations (17) and (21) describe guaranteed scales, not an upper comparison on the true exterior response. Both imaginary forms have the same sign with their respective outward normals. Core-pole cancellation in the physical resolvent occurs through the solved boundary matching and its source reconstruction, not by canceling these two positive imaginary forms at a fixed prescribed value.

The input in (17) is the Dirichlet value \(h=B_\lambda a\). A matched conormal force \(\operatorname{tr}_\Sigma^*B_\lambda a\) instead determines its boundary value through the full matching equation. That value is not prescribed to equal \(B_\lambda a\). Thus (17) cannot be substituted as a lower bound for the matched forced field or for radiation generated by that force. The actual force identity and its separate quantitative bounds are [matched conormal response](su3-matched-conormal-response.md).

The estimate establishes a strict finite-height response using only an actual collar and the complete exterior realization. It supplies no height-independent lower radiation bound, no quantitative real-axis leakage, and no inverse for the pole-cancelled boundary system. Those require additional control of the actual matched boundary value and the exterior continuum; they are not consequences of local conormal nonvanishing.
