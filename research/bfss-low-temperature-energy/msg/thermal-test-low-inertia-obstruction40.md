# Thermal test low inertia obstruction

The physical low-inertia trial states can satisfy substantially more than the known positive first-moment bounds. After a uniformly bounded dilation, they obey every linear flavor virial identity, stationarity against every scalar position multiplier in the stated test class, and the Gibbs double-commutator sign for every Hermitian coefficient multiplier of definite inversion parity. Nevertheless, any fixed inertia eigenvalue is below \(f_N/N\) with probability tending to one. These are pure trial states, not Gibbs states.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [physical moment obstruction](low-inertia-moment-obstruction38.md), [thermal current calculation](gibbs-stress19.md), and [current Gaussian count theorem](gaussian-inertia-count39.md) were read. The present result strengthens the inference obstruction in the first source. It does not establish actual Gibbs suppression or contradict the variational tube estimates.

## Statement

Fix \(m>0\), a positive integer \(j\), and a sequence

\[
f_N\longrightarrow\infty,\qquad f_N=N^{o(1)}.
\tag{1}
\]

Use the original trace-orthonormal coordinates, full fermion space, and Hamiltonian

\[
\begin{gathered}
d=N^2-1,\qquad D=9d,\qquad
\mathcal H_N=[L^2(\mathfrak h_N^9)\otimes\mathscr F_N]^{SU(N)},
\qquad \mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\\
H=T+V+M_m+F,\qquad
T=-\frac{\Delta}{2N},\qquad
V=\frac N4\sum_{I,J=1}^9\|[X_I,X_J]\|_{\mathrm{HS}}^2,\qquad
M_m=\frac{Nm^2}{2}R^2,\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,\\
\mathcal I_X=\sum_I\operatorname{ad}_{X_I}^2,
\qquad 0\le\lambda_1(X)\le\cdots\le\lambda_d(X).
\end{gathered}
\tag{2}
\]

Here \(\mathfrak h_N\) is the real space of traceless Hermitian matrices, and \(F\) is the complete original signed Yukawa multiplier. In particular, \(F(-X)=-F(X)\); it is not replaced by a scalar absolute value in \(H\).

For all sufficiently large \(N\), there is a unit physical vector \(\widetilde\Psi_N=\varphi_N\Omega_F\), with \(\varphi_N\) real, positive, even, and Schwartz, and \(\Omega_F\) the invariant fermion vacuum, such that

\[
\begin{gathered}
\sigma_N=|\widetilde\Psi_N\rangle\langle\widetilde\Psi_N|,
\qquad
\operatorname{Tr}\sigma_N(T+V+M_m+|F|)\le C_{j,m}N^2,
\qquad \operatorname{Tr}\sigma_NF=0,\\
\operatorname{Tr}\sigma_N\mathbf1_{\{\lambda_j>f_N/N\}}
\le C_{j,m}f_N^{-1/2}\longrightarrow0.
\end{gathered}
\tag{3}
\]

The constants are independent of the sequence \(f_N\); the eventual rank threshold may depend on that sequence. The index \(j\) is fixed, not growing with \(N\).

The same vector satisfies the following three classes of identities. The form definitions and test domains are given below.

* Every real gauge-invariant scalar position multiplier \(b\) in the test class has zero commutator expectation with \(H\).
* For every real \(9\times9\) matrix \(L\), the physical linear flavor generator \(D_L\) has zero virial expectation.
* Every physical Hermitian coefficient multiplier \(Y\) in the test class with \(Y(-X)=Y(X)\) or \(Y(-X)=-Y(X)\) has nonnegative double-commutator form.

More precisely,

\[
\begin{gathered}
q_H(\widetilde\Psi_N,b\widetilde\Psi_N)
-q_H(b\widetilde\Psi_N,\widetilde\Psi_N)=0,\\
D_L=\frac12\sum_{I,J,a}L_{IJ}
\bigl(x_J^ap_I^a+p_I^ax_J^a\bigr),
\qquad \langle i[H,D_L]\rangle_{\sigma_N}=0,\\
\mathfrak C_H(Y;\widetilde\Psi_N)
:=2q_H[Y\widetilde\Psi_N]
-2\operatorname{Re}q_H(\widetilde\Psi_N,Y^2\widetilde\Psi_N)
=\frac1N\int\varphi_N^2
\sum_{\mu=1}^{D}\|\partial_\mu Y\,\Omega_F\|^2\,dX\ge0.
\end{gathered}
\tag{4}
\]

The sesquilinear form \(q_H\) is the original physical Hamiltonian form. When operator commutators are defined, \(\mathfrak C_H(Y;\Psi)=\langle\Psi,[Y,[H,Y]]\Psi\rangle\). Neither the coefficient matrices of \(Y\) nor their derivatives need commute.

## Physical seed

Choose \(r=\max\{2,\lceil\sqrt{j+1}\rceil\}\), so \(k=r^2-1\ge j\), independently of \(N\). Fix a rank-\(r\) color projection \(P\). Let \(W\subset\mathfrak h_N\) consist of all off-diagonal blocks between \(P\) and \(1-P\), together with the traceless Hermitian matrices supported in \(P\). With \(Q_W\) its orthogonal projection, put

\[
\begin{gathered}
w=\dim W=2rN-r^2-1,\qquad
W^\perp=\{aI_r\oplus B:\ B=B^*,\ ra+\operatorname{Tr}B=0\},\\
h=\sqrt{f_N},\qquad
A=NI_d+\left(\frac{N^2}{h}-N\right)Q_W,
\qquad A_g=\operatorname{Ad}_g A\operatorname{Ad}_{g^{-1}},\\
\phi(X)=\int_{SU(N)}
\exp\left[-\frac14\sum_I\langle X_I,A_gX_I\rangle\right]dg,
\qquad
\Psi_0=\phi_0\Omega_F,\qquad \phi_0=\frac\phi{\|\phi\|_2}.
\end{gathered}
\tag{5}
\]

Eventually \(N>r\) and \(1\le h\le N\). The Haar measure is normalized. The [complete seed proof](low-inertia-moment-obstruction38.md) shows that \(\phi_0\) is positive, real, even, gauge invariant, and Schwartz. Because the same precision acts in each of the nine flavors, its bosonic factor is also invariant under \(O(9)\). No spatial-rotation invariance of \(\Omega_F\) is required or asserted.

Write \(T_0,V_0,M_0\) for its kinetic, quartic, and mass means. The seed bounds are

\[
\begin{gathered}
T_0\le\frac94(1+2r)N^2,\qquad
N\langle R^2\rangle_0\le9d,\qquad
V_0\le36d,\qquad M_0\le\frac{9m^2}{2}d,\\
\langle|F|\rangle_0\le12\sqrt2\,d,\qquad
\langle F\rangle_0=0,\qquad
\langle\lambda_j\rangle_0\le
\frac{36k}{k-j+1}\frac hN.
\end{gathered}
\tag{6}
\]

These bounds retain the original kinetic coefficient and every fermion direction. The seed proof obtains its kinetic estimate directly after positive gauge projection; the position mixture used next is not used as a mixture of kinetic or Gibbs states.

## Lower moment

The seed position density is a positive probability mixture of nine-flavor centered Gaussians indexed by \((g,g')\), each with the same color covariance in every flavor:

\[
C_{g,g'}=2(A_g+A_{g'})^{-1},\qquad
U_{g,g'}=W_g^\perp\cap W_{g'}^\perp,
\qquad W_g=\operatorname{Ad}_gW,
\qquad \operatorname{codim}U_{g,g'}\le2w.
\tag{7}
\]

On \(U_{g,g'}\), both precision operators equal \(NI_d\), so \(C_{g,g'}=N^{-1}I\) there. Self-adjointness makes that eigenspace reducing. Consequently, with \(P_U\) its orthogonal projection,

\[
C_{g,g'}\ge\frac1N P_U,
\qquad
N\langle R^2\rangle_0\ge9(d-2w),
\qquad M_0\ge\frac{9m^2}{2}(d-2w).
\tag{8}
\]

For the quartic lower bound, define the real bracket map \(\mathcal B(u\otimes v)=i[u,v]\). The trace-orthonormal adjoint Casimir gives both of its partial traces:

\[
\operatorname{Tr}_2(\mathcal B^*\mathcal B)
=\operatorname{Tr}_1(\mathcal B^*\mathcal B)=2NI_d,
\qquad
\operatorname{Tr}(\mathcal B^*\mathcal B)=2Nd.
\tag{9}
\]

Indeed, for a unit Hermitian traceless \(u\), summing \(\|[u,t^a]\|^2\) over a trace-orthonormal basis gives \(2N\). Polarization gives the partial-trace identities. If \(c=\operatorname{codim}U\) and \(Q=I-P_U\), then \(P_U\otimes P_U\ge I-Q\otimes I-I\otimes Q\). Positivity and (9) imply

\[
\begin{aligned}
\operatorname{Tr}\bigl[\mathcal B^*\mathcal B(P_U\otimes P_U)\bigr]
&\ge2Nd-4Nc\ge2N(d-4w),\\
\mathbb E_{g,g'}\|[X_I,X_J]\|^2
&=\operatorname{Tr}\bigl[\mathcal B^*\mathcal B(C_{g,g'}\otimes C_{g,g'})\bigr]
\ge\frac{2(d-4w)}N,\qquad I\ne J,\\
V_0&\ge\frac N4\cdot72\cdot\frac{2(d-4w)}N=36(d-4w).
\end{aligned}
\tag{10}
\]

The two flavors are independent within each component. The tensor inequality follows from \(C_{g,g'}\ge N^{-1}P_U\); it does not require two unrelated positive operators to commute. The component bounds integrate against the positive normalized mixture weights.

Finally, integration by parts for the normalized scalar function \(\phi_0\) and Cauchy--Schwarz give the ordinary \(D\)-dimensional uncertainty inequality

\[
\frac{D^2}{4}
\le\langle R^2\rangle_0\int|\nabla\phi_0|^2,
\qquad
T_0\ge\frac{D^2}{8N\langle R^2\rangle_0}
\ge\frac{9d}{8}.
\tag{11}
\]

For fixed \(r,m\), equations (6), (8), (10), and (11) put \(T_0,V_0,M_0\) between positive multiples of \(N^2\) once \(N\) is sufficiently large. In the remainder take \(d\ge8w\), which holds eventually for fixed \(r\).

## Virial adjustment

For \(a>0\), dilate in the original Cartesian coordinates:

\[
\phi_a(X)=a^{-D/2}\phi_0(X/a),\qquad
\Psi_a=\phi_a\Omega_F,\qquad
T_a=a^{-2}T_0,\quad V_a=a^4V_0,\quad M_a=a^2M_0,
\quad \langle F\rangle_a=0.
\tag{12}
\]

The equation

\[
T_0=2a^6V_0+a^4M_0
\tag{13}
\]

has a unique positive solution: its right side is continuous, strictly increasing from zero to infinity. It gives \(2T_a-4V_a-2M_a-\langle F\rangle_a=0\), the exact original virial relation.

The solution is bounded uniformly in \(N\) and \(f_N\). One explicit choice is

\[
a_-=(64+4m^2)^{-1/4},\qquad
a_+=\max\left\{1,\left(\frac{1+2r}{12}\right)^{1/6}\right\},
\qquad a_-\le a\le a_+.
\tag{14}
\]

For \(a\le1\), (13) and (6) bound its right side by \(a^4(72+9m^2/2)d\), while (11) bounds its left side below by \(9d/8\). This proves the lower bound. For \(a\ge1\), (10) and \(d\ge8w\) give \(T_0\ge36a^6d\). The seed upper bound and \(N^2/d\le4/3\), valid for \(N\ge2\), give \(T_0\le3(1+2r)d\), proving the upper bound.

Choose this \(a=a_N\) and set \(\varphi_N=\phi_a\). The homogeneity \(\lambda_j(aX)=a^2\lambda_j(X)\), (6), and Markov's inequality give

\[
\begin{gathered}
\langle T\rangle_a\le a_-^{-2}\frac94(1+2r)N^2,
\quad \langle V\rangle_a\le36a_+^4d,
\quad \langle M_m\rangle_a\le\frac{9m^2a_+^2}{2}d,
\quad \langle|F|\rangle_a\le12\sqrt2\,a_+d,\\
\Pr_a\{\lambda_j>f_N/N\}
\le a_+^2\frac{36k}{k-j+1}\,f_N^{-1/2}.
\end{gathered}
\tag{15}
\]

This proves (3). For example, \(j=5\) permits \(r=3\), \(k=8\), and \(a_+=1\), so the displayed probability constant is at most \(72\).

For a general real flavor matrix \(L\), the field \(v_I=\sum_JL_{IJ}X_J\) is gauge equivariant, and \(D_L\) in (4) preserves physical vectors. All rank-two flavor stress tensors from the scalar bosonic terms have expectations proportional to \(\delta_{IJ}\), because \(\phi_a\) is \(O(9)\)-invariant. The differentiated Yukawa term is linear in \(X\), so its expectation vanishes by evenness. Evaluating the scalar coefficient at \(L=I_9\) therefore gives

\[
\langle i[H,D_L]\rangle_a
=\frac{\operatorname{Tr}L}{9}(2T_a-4V_a-2M_a)=0.
\tag{16}
\]

This includes nonsymmetric \(L\); its trace-free part has zero expected variation. The argument uses only the bosonic spatial symmetry and oddness of the Yukawa multiplier, not a spatial symmetry of the chosen fermion vector.

## Scalar stationarity

For a real scalar multiplier \(b\), scalar potentials commute with it, and so does the full matrix-valued \(F\). With \(\Psi_a=\phi_a\Omega_F\), the kinetic cross form is real:

\[
q_T(\Psi_a,b\Psi_a)
=\frac1{2N}\int\nabla\phi_a\cdot
\bigl(b\nabla\phi_a+\phi_a\nabla b\bigr)\,dX\in\mathbb R.
\tag{17}
\]

The multiplication cross form is also real, since \(b\) is real and \(F\) is Hermitian. This proves the first line of (4). For smooth \(b\), the same computation is integration of \(\operatorname{div}(\phi_a^2\nabla b)\) in the differential commutator. It is a position-current identity and does not assert \([H,\sigma_N]=0\).

## Multiplier sign

Let \(Y(X)\) be any Hermitian coefficient multiplier in the test class. Expanding the kinetic form gives

\[
\begin{aligned}
2q_T[Y\Psi_a]
&=\frac1N\int\sum_\mu
\left[|\partial_\mu\phi_a|^2\|Y\Omega_F\|^2
+\phi_a^2\|\partial_\mu Y\,\Omega_F\|^2
+2\phi_a\partial_\mu\phi_a\,
\operatorname{Re}\langle Y\Omega_F,\partial_\mu Y\,\Omega_F\rangle\right]\,dX,\\
2\operatorname{Re}q_T(\Psi_a,Y^2\Psi_a)
&=\frac1N\int\sum_\mu
\left[|\partial_\mu\phi_a|^2\|Y\Omega_F\|^2
+\phi_a\partial_\mu\phi_a\,
\langle\Omega_F,\partial_\mu(Y^2)\Omega_F\rangle\right]\,dX.
\end{aligned}
\tag{18}
\]

Here and below the integrals are over the original Cartesian space. The product rule \(\partial_\mu(Y^2)=\{Y,\partial_\mu Y\}\) cancels the mixed terms exactly. Thus

\[
\mathfrak C_T(Y;\Psi_a)
=\frac1N\int\phi_a^2\sum_\mu
\|\partial_\mu Y\,\Omega_F\|^2\,dX\ge0,
\qquad
\mathfrak C_{V+M_m}(Y;\Psi_a)=0.
\tag{19}
\]

This cancellation does not require \(\Omega_F\) to be real. It also retains the first-order terms that appear if a matrix-valued double commutator is expanded as a differential operator.

Suppose now that \(Y(-X)=\epsilon Y(X)\), with \(\epsilon\in\{1,-1\}\). Since \(F(-X)=-F(X)\),

\[
[Y,[F,Y]](-X)=-[Y,[F,Y]](X),
\qquad
\mathfrak C_F(Y;\Psi_a)
=\int\phi_a^2\langle\Omega_F,[Y,[F,Y]]\Omega_F\rangle\,dX=0.
\tag{20}
\]

Combining (19) and (20) proves the last line of (4). The sign agrees with the ordinary Gibbs necessary condition: whenever the physical spectral form is finite, an actual Gibbs eigenbasis gives

\[
\langle[Y,[H,Y]]\rangle_{\rho_\beta}
=\sum_{u,v}(p_u-p_v)(E_v-E_u)|Y_{uv}|^2\ge0,
\qquad p_u=\frac{e^{-\beta E_u}}Z.
\tag{21}
\]

No Gibbs spectral representation is used for the trial state. The direct calculation (18)--(20) shows why the same sign can hold there without thermality.

The [crossed Yukawa multipliers](gibbs-stress19.md), \(Y_{IJ}=\sum_a x_J^a\partial_{x_I^a}F\), are physical Hermitian odd multipliers, so they are included. Multiplying them by any admissible even gauge-invariant scalar cutoff preserves that conclusion. In particular, smooth scalar cutoffs made from the inertia are even because \(\mathcal I_{-X}=\mathcal I_X\). Spectrally conditioning these same thermal signs therefore does not distinguish the constructed states from actual Gibbs states.

## Domain

All state assertions use the original invariant compactly supported smooth core and its prescribed closure. At each fixed \(N\), the lower bound \(A_g\ge NI_d\) and compactness of the gauge group bound every derivative of the seed by a polynomial times a Gaussian. Dilation by a finite positive \(a_N\) retains that property. The vector \(\Psi_a\), its image under \(H\), and its image under every \(D_L\) are square integrable. Multiplication by invariant even smooth radial cutoffs tending to one gives convergence in the kinetic, quartic, mass, and absolute Yukawa forms. These cutoffs also justify the integrations by parts and virial expectations. No gauge quotient or boundary at zero inertia is introduced.

For the scalar test in (4), take any real gauge-invariant locally \(W^{1,\infty}\) function \(b\) for which \(b\) and its weak first derivatives grow at most polynomially. Then \(b\Psi_a\) is in the original form domain, and (17) defines the commutator expectation without requiring second derivatives of \(b\). Smooth functions with polynomially bounded derivatives are a sufficient subclass.

For the matrix test, take a Hermitian locally \(W^{1,\infty}\) multiplier on the full original finite-dimensional \(\mathscr F_N\), with its norm and the norms of its weak first derivatives growing at most polynomially. Require gauge covariance,

\[
Y(gXg^{-1})=\mathscr U_F(g)Y(X)\mathscr U_F(g)^{-1},
\tag{22}
\]

where \(\mathscr U_F\) is the original fermion gauge action. Then \(Y\Psi_a\) and \(Y^2\Psi_a\) belong to the physical form domain. The products in (18)--(20) are integrable, and the weak product rule proves the identities directly. Convolution with a real even radial mollifier and multiplication by an even invariant radial cutoff preserve Hermiticity, gauge covariance, and either definite inversion parity. Smooth compactly supported approximation therefore gives the same formulas when desired. Polynomial physical multipliers, the original linear currents, and bounded admissible inertia cutoffs times those currents are all allowed. The constants describing a test may depend on \(N\); the identity itself is exact at each fixed rank.

The generator \(D_L\) is the Cartesian symmetric first-order generator of the invertible flavor flow \(X\mapsto e^{sL}X\), acting trivially on fermions. The flow commutes with gauge conjugation. Its derivative on the Schwartz vector gives (16) within the original physical domain. There is no replacement of the signed fermion operator and no assumption that a fixed conditional fermion state is thermally equilibrated.

## Scope

The result rules out deducing fixed-index low-inertia suppression from the stated positive moment orders together with all three test families in (4). The obstruction already occurs in the singlet sector with trivial external representation, which is contained in every charged family that includes degree zero. It remains a statement about a fixed inertia index.

The test families are restricted. A multiplier containing both inversion parities need not satisfy the cancellation in (20). General differential probes, nonlinear coordinate variations, complete physical stationarity, the KMS condition, passivity for arbitrary operators, and Gibbs variational minimality are not supplied by this construction. The source therefore gives no counterexample to actual Gibbs suppression, the earlier tube results, or the original BFSS limit claim. It proves no rank limit, regulator-removal limit, or low-temperature coefficient.

## Verification

Lacia derived the lower covariance and quartic moments, the bounded virial adjustment, and the definite-parity multiplier identity. The existing collaborator independently checked the entire bounded argument, including the full weak-derivative form cancellation and domain, and root separately rederived its constants, symmetry requirements, and scope before authorizing this source. The collaborator also checked that spectrally conditioned crossed-current signs are included. Lacia then read the complete written source, and the same collaborator freshly read every paragraph, all twenty-two displays, the inline calculations, and the relevant dependencies; the mathematical and domain audit passed without correction. Root also freshly read the full written source and passed every display, domain, and scope statement. The [sole full-source review](thermal-test-low-inertia-obstruction-review40.md) records the completed audit. This is shared development followed by separate complete-source verification, not blind independent discovery.
