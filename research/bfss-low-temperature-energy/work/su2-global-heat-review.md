# SU(2) global heat review

This independent audit concerns the fixed-rank upper bound in [SU(2) global heat upper](su2-global-heat-upper.md), not the rank-first limit in [the problem](../input/problem.md). The target is

\[
\limsup_{m\downarrow0}m^9Z_{2,m}(\beta)\le128\beta^{-9},\qquad \beta>0.
\]

The complete written construction passes the checks below. In particular, the global IMS partition, the singlet-preserving isometry, the direction of both form comparisons, and the Weyl-even Galerkin passage were checked against the final draft. No substantive gap was found. A distinct reviewer also checked the matching lower construction in [SU(2) infrared count](su2-infrared-count.md), including the complete 256-component fiber and Weyl half-space factor.

## Quotient geometry

Write the principal-color slice as \(X=(a,b,z)\), where \(z=rn\), \(a,b\perp n\), and \(A\) has rows \(a,b\). Put \(G=AA^{\mathsf T}\), \(B=r^2I_2-G\), and \(C=r^2I_2+G\). Work in the cone \(|A|<\eta r\), with fixed \(0<\eta<1\), and in \(r>R>0\).

The intrinsic fast fiber is \(n^\perp\oplus n^\perp\). There is no global real frame of \(n^\perp\) over \(S^8\); the argument must use this bundle or compatible local frames. Let \(DA\) be its natural covariant differential, \(w=dn\), and let \(\theta\in\mathbb R^2\) parametrize infinitesimal color rotations mixing the principal row with the other two rows. Direct differentiation gives

\[
ds^2=dr^2+|DA|^2+w^{\mathsf T}(r^2I+A^{\mathsf T}A)w
-4r\theta^{\mathsf T}Aw+\theta^{\mathsf T}C\theta.
\]

The Schur complement is

\[
M=r^2I+A^{\mathsf T}A-4r^2A^{\mathsf T}C^{-1}A.
\]

Its six inactive angular eigenvalues are \(r^2\); the other two, including their limiting values when a singular value vanishes, are

\[
\frac{(r^2-\sigma_j^2)^2}{r^2+\sigma_j^2}.
\]

Hence \(M\le r^2I\) in the cone. The fast Euclidean kinetic coefficient is unchanged. The statement refers to the covariant coframe; it does not justify discarding the natural fast-frame connection.

The determinant identity

\[
\det C\det M=r^{12}(\det B)^2
\]

and the Cartesian slow polar density \(r^8\) give

\[
J=\frac{\det(r^2I_2-G)}{r^2}.
\]

Constant gauge volume and covering multiplicity only change the constant in the unitary identification. They do not modify the kinetic operator. The disconnected residual symmetry must still be retained to recover the Weyl factor.

For equivariant fermion-valued functions, eliminating the two color rotations produces a unitary slow connection and a separate nonnegative vertical-charge term. The mechanical connection has angular one-form proportional to

\[
2r(C^{-1}A\,dn)\cdot K_{1,2},
\]

where the \(K_j\) are finite-dimensional fermion color generators. Its Cartesian coefficients are bounded by \(C/r\) throughout the enlarged fiber because \(\|C^{-1}A\|\le1/(2r)\). Thus this connection extends smoothly to every \(A\) for \(r>R\). The natural \(SO(8)\) frame connection acts by unbounded fast angular-momentum operators and must be retained.

## Jacobian correction

After replacing \(M^{-1}\) by its lower bound \(r^{-2}I\) and dropping the separate positive vertical form, the remaining weighted kinetic form is the flat-base, Euclidean-fast covariant form with measure \(J\,dz\,dA\). Let \(u=J^{1/2}\psi\). Since the natural angular connection preserves \(G\), and the mechanical connection acts only on fermions, the scalar correction before multiplication by the physical kinetic coefficient \(1/4\) is

\[
\begin{aligned}
V_J&=\frac12\left(\partial_r^2+\frac8r\partial_r+\Delta_A\right)\log J
+\frac14\left((\partial_r\log J)^2+|\nabla_A\log J|^2\right)\\
&=\operatorname{Tr}B^{-1}-2r^2\operatorname{Tr}B^{-2}-\frac6{r^2}.
\end{aligned}
\]

In particular, \(V_J(0)=-8/r^2\), and \(|V_J|\le C_\eta/r^2\) throughout the cone. This identity is valid directly on compactly supported sections and extends to the Dirichlet form. Neumann restriction would create a transformed boundary term and cannot be substituted silently.

## Arbitrary-state cancellation

At each fixed slow point, let \(\omega=\sqrt2r\). The sixteen real fast bosons have oscillator operator \(\omega(N_b+8)\). The fermionic principal term has minimum \(-8\omega\), sixteen independent excitation modes of frequency \(\omega\), and a 256-dimensional Cartan factor. Consequently

\[
H_{\mathrm f}=\omega(N_b+N_f)\ge0,
\qquad
\operatorname{Tr}_{\mathrm{fiber}}e^{-sH_{\mathrm f}}
=256\coth(s\omega/2)^{16}.
\]

The remaining Yukawa term is \(F_A=\sum_{j=1}^{16}q_jB_j\), with finite-dimensional Hermitian \(B_j\). They commute with the bosonic annihilators. Since \(q_j=(a_j+a_j^*)/(2\sqrt\omega)\), completing each annihilator square proves

\[
F_A\ge-\delta\omega N_b-\frac{C}{\delta r^2}
\ge-\delta H_{\mathrm f}-\frac{C}{\delta r^2},
\qquad0<\delta<1.
\]

No ground-state projection is used. A conservative coefficient follows from \(\|B_j\|\le8\sqrt2\): one may take \(C=256\) in this inequality. The author's sharper coefficient \(C=160\) follows from the previously reviewed [Casimir bound](cluster-trace-upper.md#cross-coordinate-yukawa-estimate): \((80/3)N(N^2-1)=160\) at \(N=2\), and the eight spatial directions give \(\sum_jB_j^2\le1280\). The square-completion remainder is \(1280/(4\delta\omega^2)=160/(\delta r^2)\). Either constant gives the same limit.

Together with the nonnegative remaining scalar quartic and fast regulator terms, this gives the Dirichlet cone form comparison

\[
H_{2,m}\ge\frac14\nabla^*\nabla+(1-\delta)H_{\mathrm f}+m^2r^2-\frac{C_{\eta,\delta}}{R^2}.
\]

The form comparison is made after the weighted unitary identification. Zero extension from the Dirichlet cone and removal of the continuous residual equivariance enlarge the comparison Hilbert space. The Weyl condition remains imposed.

## Infinite fiber

The required trace estimate can be proved without assuming an infinite-dimensional bundle Feynman–Kac theorem. Let \(P_L\) be the fast total-Hermite projection at a fixed positive oscillator frequency, tensored with the complete fermion space. It is globally defined because the total oscillator is \(SO(8)\)-invariant. It also commutes with the Weyl action.

The natural frame connection preserves \(P_L\). Compression of the mechanical connection gives a finite-dimensional metric connection. For a section \(u=P_Lu\), the exact restricted kinetic form splits as

\[
\|\nabla u\|^2=\|P_L\nabla u\|^2+\|(1-P_L)\nabla u\|^2.
\]

Discarding the last square gives a lower finite-rank comparison form. If \(D_L(z)=(1-\delta)P_LH_{\mathrm f}(z)P_L\), the fiber min–max principle gives

\[
\operatorname{tr}e^{-\beta D_L(z)}
\le\operatorname{Tr}e^{-\beta(1-\delta)H_{\mathrm f}(z)}
\le C_{R,\beta,\delta}
:=256\coth\!\left(\frac{\beta(1-\delta)\sqrt2R}{2}\right)^{16}.
\]

For a finite-rank Hermitian bundle, the connection contributes unitary Brownian parallel transport. The relevant finite-rank Feynman–Kac formula is covered by [Güneysu, Theorem 2.11](https://arxiv.org/abs/1109.0151); the theorem permits noncomplete open manifolds and nonnegative locally integrable matrix potentials. Here the exterior open manifold is equipped with its minimal, or Dirichlet, realization.

For a time partition into \(k\) equal intervals, Schatten Hölder gives

\[
\left\|U_0e^{-\beta D_L(z_1)/k}U_1\cdots e^{-\beta D_L(z_k)/k}U_k\right\|_1
\le\prod_{j=1}^k\left(\operatorname{tr}e^{-\beta D_L(z_j)}\right)^{1/k}
\le C_{R,\beta,\delta}.
\]

The same bound holds with any unitary inserted to identify the final fiber with the initial fiber. It therefore controls both the ordinary diagonal trace and the twisted off-diagonal trace. Brownian integration leaves the scalar exterior oscillator kernel as the only spatial factor. No commutation of the connection and the fast Hamiltonian is needed.

The passage \(L\to\infty\) uses the exact restricted form before its nonnegative square is discarded. Compact-base, smooth Schwartz-fast sections are a core for the closed enlarged comparison form. Fixed-frequency Hermite projections approximate this core in the fast derivative, polynomial-weight, and natural angular-momentum graph norms; the mechanical connection is bounded on the exterior. Thus their union is a form core. Strong form convergence and lower semicontinuity of the positive heat trace yield the infinite-fiber estimate from the uniform finite-rank bound.

## Weyl factor

The residual group is \(O(2)\), with \((A,z)\mapsto(RA,(\det R)z)\). The Weyl involution includes its fermion color action. In a representative convention it sends \((z,a,b)\) to \((-z,a,-b)\). The fermionic representation descends to \(SO(3)\): a full color rotation contributes \((-1)^{16}=1\). Hence the chosen Weyl lift is genuinely involutive.

The projected connection, fast operator, Dirichlet exterior domain, and Hermite projection all preserve this action. The even trace is

\[
\frac12\left(\operatorname{Tr}e^{-\beta K_L}+\operatorname{Tr}(We^{-\beta K_L})\right).
\]

The preceding Schatten bound gives

\[
\left|\operatorname{Tr}(We^{-\beta K_L})\right|
\le C_{R,\beta,\delta}\int_{|z|>R}k^D_{m,\beta}(z,-z)\,dz
\le2^{-9}C_{R,\beta,\delta}.
\]

For the last step, dominate by the free kernel of \(-\Delta/4\), whose integral at antipodal arguments over all \(\mathbb R^9\) is \(2^{-9}\). The ordinary diagonal trace is at most

\[
C_{R,\beta,\delta}\,[2\sinh(\beta m/2)]^{-9}.
\]

Consequently the Weyl-even comparison trace is at most one half of the sum of these two bounds. The antipodal contribution is \(O(1)\) as \(m\downarrow0\). Merely dividing an unrestricted trace by two without this twisted estimate would not suffice.

The comparison direction survives Galerkin approximation: the exact restricted form is larger than the finite-rank connection form, so its even heat trace is smaller. Form-core exhaustion is then applied to the exact restrictions. No comparison of twisted traces under form ordering is asserted or needed.

## Global localization

The principal singular value is smooth wherever \(|A|^2/r^2\) is sufficiently small. A gauge-invariant smooth angular cutoff supported inside such a region, combined with a radial cutoff at scale \(R\), gives a partition into a principal cone, a compact region, and a noncone exterior. The angular transition lies where the principal eigenvalue has a uniform relative gap. All cutoff gradients are bounded by \(C_\eta/R\).

Outside a slightly smaller principal cone, the singular values obey a fixed positive quartic lower bound

\[
V(X)\ge c_\eta|X|^4.
\]

The fermion norm is at most \(C|X|\). The compact and noncone pieces therefore admit Dirichlet comparison operators with finite heat trace uniformly in \(m\), after dropping the positive regulator. These are finite remainders for each fixed \(R\); no uniformity in \(R\) is required.

For completeness, the spectral direction in the IMS step is as follows. If \(\mathcal L\psi=(\chi_j\psi)_j\), then \(\mathcal L\) is an isometry, preserves singlets because the cutoffs are gauge invariant, and satisfies

\[
q_H[\psi]+c_R\|\psi\|^2\ge q_{\mathcal A}[\mathcal L\psi],
\qquad c_R\le C_\eta/R^2,
\]

where \(\mathcal A\) is the enlarged direct-sum comparison. Min–max gives \(\lambda_k(H)+c_R\ge\lambda_k(\mathcal A)\), and therefore

\[
\operatorname{Tr}e^{-\beta H}\le e^{\beta c_R}\operatorname{Tr}e^{-\beta\mathcal A}.
\]

Enlarging the summand Hilbert spaces has the correct direction. The cone summand retains the Weyl-even condition throughout the enlargement and Galerkin passage.

Fixing \(\delta\in(0,1)\), taking \(m\downarrow0\) first, and then \(R\to\infty\), removes the finite remainders, the inverse-square shift, and the fast excited-state factor. Since \(C_{R,\beta,\delta}\to256\), the resulting coefficient is \(128\beta^{-9}\).

## Lower cross-check

A separate lower-bound audit checked the same determinant and metric directly. On the slow Weyl half-space \(z_1>0\), the color sphere is covered once, so the gauge-volume normalization \((4\pi)^{-1/2}\) is correct. The fast fermion vacuum has eight occupied charged modes, hence residual charge \(N_{\mathrm f}-8=0\), while the entire Cartan Clifford space has dimension \(256\).

A smooth spin frame exists on this hemisphere, with derivatives bounded by \(C/r\); one explicit one-particle representative is \([1+(\Gamma\cdot n)\Gamma^1]/\sqrt{2(1+n_1)}\). The natural fast-frame connection annihilates the scalar Gaussian and Jacobian amplitudes. Thus the exact fast kinetic coefficient remains available for cancellation. The remaining derivative norm is \(O(r^{-1})\); Cauchy with parameter \(R^{-1/2}\) yields the stated \(CR^{-3/2}\) form error and asymptotically exact slow kinetic coefficient. The quartic Gaussian moments, parity cancellation of the transverse Yukawa term, regulator error \(Cm^2/R\), and phase volume \(128/9!\) pass this independent check.
