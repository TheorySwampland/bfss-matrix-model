# Normal-tube physical form

The [nonlinear normal-fiber comparison](normal-fiber-completion.md) lifts to an actual closed singlet Dirichlet form of the original BFSS Hamiltonian on an injective regular normal tube. The exact Euclidean metric retains the full vertical kinetic coefficient. Flattening the fiber Jacobian costs at most \(8(N^2-1)/\rho^2\), giving total scalar cost \(986(N^2-1)/\rho^2\). The complete horizontal square, including its real Jacobian drift, remains in the comparison.

The [full derivation and independent review](normal-tube-metric-review.md) proves the metric identity, curvature estimate, Jacobian transformation, and physical form comparison. This note specifies the invariant domain, states the closed-form consequence, and records a separate constants check. The general metric agrees with [Haag–Lampart–Teufel, Lemma 4.1 and Section 4.3](https://arxiv.org/pdf/1402.1067); the BFSS bounds used here are derived in the linked review.

## Domain

For \(N\ge2\), let \(\mathcal E_N\) be the Euclidean space of nine traceless Hermitian matrices with inner product \(\langle X,Z\rangle=\sum_I\operatorname{Tr}(X_IZ_I)\), and set \(d=N^2-1\). Let \(\mathcal M_N\) be the smooth manifold of commuting tuples with pairwise distinct joint eigenvalue vectors. At a diagonal representative \(D\), put

\[
\Delta_{ab}=(D_{I,b}-D_{I,a})_{I=1}^9,
\qquad \omega_{ab}=|\Delta_{ab}|,
\qquad \rho(D)=\min_{a<b}\omega_{ab}>0.
\tag{1}
\]

The normal space consists exactly of off-diagonal Hermitian tuples satisfying \(\Delta_{ab}\cdot Y_{ab}=0\). Its dimension is \(8N(N-1)\); the base dimension is \(N^2+8N-9\).

Fix \(\rho_0>0\). Let \(\mathscr U\) be a gauge-invariant open normal-bundle domain over an invariant base region, such that

\[
\rho(C)\ge\rho_0,
\qquad a(Y):=\max_I\|Y_I\|_{\rm op}<\rho(C)/32.
\tag{2}
\]

Assume separately that \(\Phi(C,Y)=C+Y\) is injective on \(\mathscr U\). The shape bound below then makes \(\Phi\) a diffeomorphism onto an open gauge-invariant physical region \(\Omega\). The normal bundle may require several local orthonormal frames; all formulas below are frame invariant and agree on overlaps. No global frame, uniform injectivity radius, or complete tube cover is assumed or proved.

## Physical comparison

Write \(S_Y\) for the shape operator, \(A=1-S_Y\), \(J=\det A>0\), and \(\ell=\log J\). The exact volume is \(J\,d\mathrm{vol}_{\mathcal M_N}\,dY\). In local orthonormal tangent and normal frames, with normal connection matrix \(\omega_\mu\), set

\[
\mathcal H_\mu=e_\mu-(\omega_\mu y)^b\partial_{y^b},
\qquad
\mathcal D_\mu=\mathcal H_\mu-\tfrac12\mathcal H_\mu\ell.
\]

After the unitary transformation \(u=J^{1/2}\psi\), retain the exact horizontal form

\[
K_{\rm hor}^{J}[u]
=\frac1{2N}\int_{\mathscr U}
(A^{-2})_{\mu\nu}
\langle\mathcal D_\mu u,\mathcal D_\nu u\rangle
\,d\mathrm{vol}_{\mathcal M_N}\,dY
\ge0.
\tag{3}
\]

The base measure is unchanged, including its orbital gap factors. These formulas use the fixed Cartesian fermion frame. A moving unitary fermion frame contributes its skew-Hermitian connection inside \(\mathcal D_\mu\), without changing the vertical derivative or scalar potential.

Let \(H^D_{\Omega,N,m}\) be the full singlet Dirichlet restriction of the prescribed Hamiltonian. The pullback followed by \(J^{1/2}\) obeys the closed quadratic-form comparison

\[
\boxed{
\begin{aligned}
\widetilde H^D_{\Omega,N,m}\ge{}&
K_{\rm hor}^{J}
+\tfrac14N_{\rm b}(C)+F_{\rm exc}(C)
+M_m(C)+M_m(Y)-\frac{986d}{\rho(C)^2}\\
\ge{}&
K_{\rm hor}^{J}
+\tfrac14H_{\rm fast}^{(0)}(C)
+M_m(C)+M_m(Y)-\frac{986d}{\rho_0^2}.
\end{aligned}}
\tag{4}
\]

Here \(N_{\rm b}\) and \(F_{\rm exc}\) are the nonnegative bosonic and fermionic excitation operators from the [fiber theorem](normal-fiber-completion.md#complete-fermion-comparison), \(H_{\rm fast}^{(0)}=N_{\rm b}+F_{\rm exc}\), and \(M_m(Z)=Nm^2|Z|^2/2\). The statement holds for every \(m>0\) under (2), with no mass-dependent separation condition. It retains every fermion state and the complete nonlinear quartic and Yukawa multiplication operators.

To verify the lift, the exact metric gives vertical kinetic energy \(-\Delta_Y/(2N)\) plus (3) and the scalar potential

\[
V_J=\frac1{4N}\Delta_Y\ell
+\frac1{8N}|\nabla_Y\ell|^2
\ge-\frac{8d}{\rho(C)^2}.
\tag{5}
\]

The fiber theorem applies to the ordinary vertical kinetic term at each base point and costs \(978d/\rho(C)^2\). Moreover \(C\) is tangent to the commuting cone and \(Y\) is normal, so \(M_m(C+Y)=M_m(C)+M_m(Y)\). Fubini integration gives the first inequality in (4) on compact smooth bundle cores; \(F_{\rm exc}\ge0\) gives the second. Gauge invariance of the domain, pullback, and Jacobian preserves singlets. The nonnegative comparison forms, controlled by the original form plus \(986d/\rho_0^2\), extend the inequality by Dirichlet form closure. Local frames glue geometrically; no normal boundary is added beyond the actual domain \(\mathscr U\).

## Independent constants check

At a diagonal base point, write a tangent vector as \(T=H+v_K\), with \(H\) diagonal and \(v_K=[K,D]\) for off-diagonal anti-Hermitian \(K\). Then \(\|K\|_{\rm HS}\le\|v_K\|/\rho\) and

\[
\mathrm{II}(H,H')=0,
\quad\mathrm{II}(H,v_K)=P^\perp[K,H],
\quad\mathrm{II}(v_K,v_L)=P^\perp[K,[L,D]].
\tag{6}
\]

The last formula is symmetric after normal projection. Cauchy–Schwarz and \(\sum_I\|[Y_I,K]\|_{\rm HS}^2\le36a(Y)^2\|K\|_{\rm HS}^2\) give

\[
\|S_Y\|_{\rm op}
\le3(1+\sqrt5)\frac{a(Y)}\rho
\le10\frac{a(Y)}\rho\le\frac5{16}.
\tag{7}
\]

For the complete curvature square, use \(9(N-1)\) orthonormal Cartan vectors and \(N(N-1)\) unit gauge tangents \([t_{\gamma,s}/\omega_\gamma,D]\). In the Hilbert–Schmidt normalization, a root has squared Cartan evaluation sum two. Thus the mixed part of (6) contributes \(18/\omega_\gamma^2\) per real gauge generator. Two real generators per positive root and two orders give \(72\sum_{\gamma>0}\omega_\gamma^{-2}\le36N(N-1)/\rho^2\).

For fixed unit gauge tangent \(v_w\), the full-color Casimir identity \(\sum_A\|[t_A,Z]\|_{\rm HS}^2=2N\|Z\|_{\rm HS}^2\) bounds the sum over the other gauge tangent by \(2N/\rho^2\). Summing over \(w\) gives \(2N^2(N-1)/\rho^2\). Consequently

\[
\|\mathrm{II}\|^2
\le\frac{2N(N-1)(N+18)}{\rho^2}
\le\frac{40}{3}\frac{Nd}{\rho^2}.
\tag{8}
\]

Let \(S_b=S_{n_b}\). Differentiating \(\ell=\log\det A\) and using \(\sum_b\|S_b\|_{\rm HS}^2=\|\mathrm{II}\|^2\) gives

\[
\begin{aligned}
V_J&=\frac1{8N}\sum_b
\left[(\operatorname{Tr}A^{-1}S_b)^2
-2\operatorname{Tr}(A^{-1}S_bA^{-1}S_b)\right]\\
&\ge-\frac{\|\mathrm{II}\|^2}{4N(1-5/16)^2}
\ge-\frac{128}{121}\frac{(N-1)(N+18)}{\rho^2}
\ge-\frac{2560}{363}\frac d{\rho^2}
>-\frac{8d}{\rho^2}.
\end{aligned}
\tag{9}
\]

Cartan lines and each single-root orbit basis curve have tangent acceleration, so \(\operatorname{Tr}S_Y=0\). This minimality gives \(V_J(C,0)=-\|\mathrm{II}(C)\|^2/(4N)\); the lower bound (9) does not require it. The scalar cost in (4) is therefore \(978+8=986\), uniformly in rank and background amplitude.

## Scope

Equation (4) is a physical all-state form estimate on the stated injective region. The shape bound proves local nonsingularity, not global injectivity. A complete cover with controlled IMS error, overlap, and collision regions remains unresolved. The existing [relative orbit-tube localization](valley-quantum-localization.md) does not itself imply (2) or the injectivity assumption.

The real horizontal drift \(-\tfrac12\mathcal H_\mu\log J\) in (3) need not vanish and is not a skew-Hermitian connection. Positivity of (3) supplies no comparison with a standard base Laplacian or a unitary-connection heat trace. Dropping it leaves the continuous base without kinetic control. A full heat-trace upper bound, the mass-removed thermal limits, and the \(14/5\) law are not established here.

The subsequent [horizontal Jacobian theorem](horizontal-jacobian-bound.md) controls this real drift quantitatively. It retains at least one quarter of the standard unitary-connection horizontal kinetic form, with the total scalar cost rounded to \(987d/\rho_0^2\). That stronger local form comparison still uses the injectivity and regular-gap hypotheses stated here.

The further [regular-tube heat theorem](regular-tube-heat.md) derives the actual complete singlet Dirichlet trace bound under these hypotheses, using the quotient measure and finite-Hermite bundle estimates. It does not supply a controlled global cover or collision estimate.
