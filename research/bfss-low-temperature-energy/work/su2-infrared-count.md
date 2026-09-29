# SU(2) infrared count

This note constructs genuine singlet trial subspaces in the complete nine-dimensional commuting valley of the Hamiltonian in [the problem](../input/problem.md). It proves a fixed-rank lower count with the full Cartan infrared power and its Cartan coefficient. The Hamiltonian retains the specified energy zero and positive scalar mass. The construction is an isometric compression, not a replacement of the BFSS trace by an auxiliary Cartan trace.

## Statement

For the original \(SU(2)\) singlet Hamiltonian, set

\[
\mathscr N_{2,m}(u)=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,u]}(H_{2,m}).
\]

The lower bounds are

\[
\boxed{
\liminf_{m\downarrow0}m^9\mathscr N_{2,m}(u)
\ge\frac{128}{9!}u^9,
\qquad u>0,
}
\tag{1}
\]

and

\[
\boxed{
\liminf_{m\downarrow0}m^9Z_{2,m}(\beta)
\ge128\beta^{-9},
\qquad\beta>0.
}
\tag{2}
\]

These are fixed-rank lower statements. The matching upper estimate is proved separately in [SU(2) global heat upper](su2-global-heat-upper.md), and their combined heat and Gibbs-energy consequences are recorded in [relative spectral bound](relative-spectral-bound.md). No assertion uniform in rank follows from this construction.

## Principal-color tube

Use \(t^a=\sigma^a/\sqrt2\), so \([t^a,t^b]=i\sqrt2\epsilon_{abc}t^c\). Regard the bosonic configuration as a real \(3\times9\) matrix \(X\), with the color index labeling rows. In a color frame whose third axis is a principal eigenvector of \(XX^{\mathsf T}\), write the rows as

\[
X=(a,b,z),\qquad
z\in\mathbb R^9,\quad
a,b\in z^\perp,
\quad r=|z|,
\quad q^2=|a|^2+|b|^2.
\tag{3}
\]

We use the tube \(r>R\ge4\), \(q<1\). There the eigenvalue \(r^2\) is strictly larger than either eigenvalue of

\[
G=AA^{\mathsf T},\qquad A=\begin{pmatrix}a^{\mathsf T}\\b^{\mathsf T}\end{pmatrix},
\]

so the principal color line is unique and smooth. Its sign is fixed by \(z_1>0\). This excludes only the slow equator, which will have zero phase volume in the final exhaustion. It also removes the simultaneous sign identification of the principal color axis and \(z\); hence the slow space is the half-space

\[
\mathcal H=\{z\in\mathbb R^9:z_1>0\}.
\tag{4}
\]

The remaining rotation of the first two color axes is an \(SO(2)\) frame freedom. It rotates \((a,b)\) and acts on the fermions. Reduced wavefunctions must be equivariant under this freedom. The construction below is invariant under it and therefore defines a global singlet independently of the local color frame.

Put \(u=z/r\). Choose orthonormal coordinates on \(u^\perp\) using a smooth spatial rotation carrying \(e_1\) to \(u\). The usual minimal rotation is smooth with bounded derivatives on \(u_1\ge0\), because its denominator is \(1+u_1\). Different tangent frames rotate \(a,b\) simultaneously, and all scalar amplitudes used below are invariant under these rotations.

## Metric and measure

Let \(\xi\in\mathbb R^2\) be the infinitesimal color rotation of the principal axis, and let \(D a,D b\) denote the tangent-frame covariant fast differentials. Direct differentiation of \(X\), using \(a\cdot u=b\cdot u=0\), gives the metric

\[
\begin{aligned}
ds^2={}&dr^2+|D a|^2+|D b|^2
+r^2|du|^2+|Adu|^2\\
&+\xi^{\mathsf T}(r^2I_2+G)\xi
-4r\,\xi^{\mathsf T}Adu.
\end{aligned}
\tag{5}
\]

In this covariant coframe, the radial and sixteen fast blocks are exactly Euclidean. The fast block has no metric correction multiplying its oscillator energy; the natural frame connections remain part of the covariant derivatives.

For completeness, each singular value \(\sigma\) of \(A\) contributes the angular/color block

\[
\begin{pmatrix}
r^2+\sigma^2&-2r\sigma\\
-2r\sigma&r^2+\sigma^2
\end{pmatrix},
\]

whose determinant is \((r^2-\sigma^2)^2\). The six remaining spatial angular directions have coefficient \(r^2\). Dividing the resulting volume by the factor \(r^8\) already present in \(dz= r^8dr\,du\) gives

\[
dX=J(r,A)\,dz\,da\,db\,d\Omega_n,
\qquad
J(r,A)=\frac{\det(r^2I_2-G)}{r^2},
\tag{6}
\]

where \(n\in S^2\) is the principal color axis and \(d\Omega_n\) has area \(4\pi\). Formula (6) may equivalently be read in overlapping local color frames; their \(SO(2)\) transition functions preserve every displayed measure. On the tube, \(J>0\).

Two uniform estimates will suffice for the upper form bound on trial states. If \(v=rdu\) and \(\eta=r\xi\), the angular/color part of (5) obeys

\[
ds^2_{\rm ang,col}
\ge(1-2/r)(|v|^2+|\eta|^2),\qquad q\le1,
\]

because the cross term has magnitude at most \(2q(|v|^2+|\eta|^2)/r\), and the other corrections are positive. Its inverse is therefore bounded above by

\[
(1+4/r)I\qquad(r\ge4)
\tag{7}
\]

in the normalized angular/color variables. Also,

\[
|\nabla_A\log J|\le Cq/r^2,
\qquad
|\partial_r\log J|\le C/r.
\tag{8}
\]

These follow directly from (6) and \(\|G\|\le q^2\le1\). The constants here and below are finite numerical constants at the fixed rank \(N=2\); their values may increase from line to line. Neither \(J\) nor its scalar amplitudes has a spatial angular derivative in a covariant tangent frame.

## Fast ground space

In these coordinates the kinetic, quartic, and mass normalizations are

\[
T=-\tfrac14\Delta_X,
\qquad
V=2r^2q^2+2\det G,
\qquad
M=m^2(r^2+q^2).
\tag{9}
\]

The quartic identity is exact: \(\sum_{I<J}|x_I\times x_J|^2=r^2q^2+\det G\), and the chosen basis gives \(V=2\sum_{I<J}|x_I\times x_J|^2\).

The sixteen-dimensional fast oscillator

\[
h_r=-\tfrac14(\Delta_a+\Delta_b)+2r^2q^2
\]

has frequency \(\sqrt2r\), ground energy \(8\sqrt2r\), and normalized real ground function

\[
g_r(A)=\left(\frac{2\sqrt2r}{\pi}\right)^4
\exp(-\sqrt2r q^2).
\tag{10}
\]

Split the Yukawa term as \(F=F_0(z)+F_A(a,b)\). The first term is the exact fermionic Hamiltonian of the commuting background \((0,0,z)\), and the second is linear in \(a,b\). Pairing the two transverse color species produces sixteen complex fast fermions. Since \(\Gamma\cdot u\) has eight eigenvalues of each sign, the lowest energy of \(F_0\) is

\[
-8\sqrt2r.
\tag{11}
\]

The fast ground state fills eight of the sixteen modes, so it has zero residual \(SO(2)\) charge: that charge is the occupation number minus eight. The sixteen real Cartan fermions are absent from \(F_0\) and generate a \(256\)-dimensional space. Thus the complete ground space in (11) has dimension \(256\), and every vector in it is residual-\(SO(2)\)-invariant.

There is a smooth orthonormal frame \(v_1(u),\ldots,v_{256}(u)\) of this ground space on \(u_1>0\), with uniformly bounded first angular derivatives. One construction rotates a fixed frame at \(e_1\) by the spin lift of the minimal spatial rotation from \(e_1\) to \(u\). Spatial rotations commute with color rotations, so residual charge zero is preserved. The minimal rotation and its lift are smooth on a neighborhood of the closed hemisphere \(u_1\ge0\), which gives the derivative bound. The finite-dimensional color generators also have uniformly bounded norms on these vectors.

## Singlet isometry

Choose a smooth radial cutoff \(\chi(q)\), equal to one for \(q\le1/2\) and zero for \(q\ge1\), and normalize

\[
\widehat g_r=\chi g_r/c(r),
\qquad c(r)=\|\chi g_r\|_{L^2(\mathbb R^{16})}.
\tag{12}
\]

The function \(c(r)\) is bounded away from zero for \(r\ge4\) and tends to one exponentially. For \(f=(f_1,\ldots,f_{256})\in C_c^\infty(\mathcal H\cap\{r>R\};\mathbb C^{256})\), use the reduced seed

\[
\Phi_f(z,A)=J(r,A)^{-1/2}\widehat g_r(A)
\sum_{h=1}^{256}f_h(z)v_h(u).
\tag{13}
\]

If a local color rotation \(g(n)\) takes the third axis to \(n\), define the physical vector by

\[
(I_Rf)(X)=(4\pi)^{-1/2}U_F(g(n))\Phi_f(z,A).
\tag{14}
\]

Changing \(g(n)\) by a residual \(SO(2)\) rotation rotates \(A\), while \(J\), \(\widehat g_r\), and every \(v_h\) are invariant under that simultaneous frame change. Consequently (14) is well-defined globally on the tube and is exactly gauge-equivariant, which is the singlet condition for fermion-valued wavefunctions. The adjoint gauge representation on the fermion Fock space factors through \(SO(3)\), so the choice of an \(SU(2)\) lift introduces no sign ambiguity.

Equations (6), (12), and orthonormality of the frame give the exact norm identity

\[
\|I_Rf\|^2=\int_{\mathcal H}|f(z)|^2\,dz.
\tag{15}
\]

The support avoids the principal-eigenvalue degeneracy and the sign-selection boundary, and the cutoff avoids the tube boundary. Local coordinate smoothness and equivariance therefore make (14), extended by zero, a smooth compactly supported invariant vector. Extension by form closure applies to the Dirichlet trial functions used below. This proves singlet admissibility without treating the commuting locus itself as a Hilbert subspace.

## Compressed form estimate

There are constants \(C\) and \(R_*\ge4\) such that for \(R\ge R_*\), all \(m>0\), and the above vector-valued envelopes,

\[
\boxed{
\begin{aligned}
\langle I_Rf,H_{2,m}I_Rf\rangle
\le{}&\frac{1+CR^{-1/2}}4\int|\nabla f|^2\,dz\\
&+\int\left[m^2|z|^2+CR^{-3/2}+\frac{Cm^2}{R}\right]|f(z)|^2\,dz.
\end{aligned}
}
\tag{16}
\]

The coefficient of the slow kinetic term tends to its exact free value. The proof keeps the fast kinetic coefficient unchanged until after its zero-point cancellation.

First, the uncut Gaussian has

\[
\langle q^2\rangle_{g_r}=\frac{2\sqrt2}{r},
\qquad
\langle q^4\rangle_{g_r}=\frac9{r^2},
\qquad
\|\partial_rg_r\|^2=\frac2{r^2}.
\tag{17}
\]

The same expressions are bounded by constant multiples of the displayed powers after the fixed cutoff and normalization. The cutoff oscillator identity is

\[
\langle\widehat g_r,h_r\widehat g_r\rangle
=8\sqrt2r+
\frac1{4c(r)^2}\int|\nabla\chi|^2g_r^2\,dA.
\tag{18}
\]

The remainder is bounded by a polynomial in \(r\) times \(e^{-cr}\), and hence by \(C/r^2\) for \(r\ge4\).

Flattening the Jacobian changes each fast derivative to \(\partial_A-\tfrac12\partial_A\log J\). By (8), the cross term with the main Gaussian derivative \(\nabla_Ag_r=-2\sqrt2r A g_r\) is bounded in absolute value by

\[
C\,r^{-1}\langle q^2\rangle_{\widehat g_r}\le C/r^2.
\]

The square of the Jacobian derivative is smaller, and terms containing \(\nabla\chi\) are exponentially small. Since the fast metric in (5) is exactly Euclidean, these are all fast kinetic corrections. Combining (18) with (11) therefore leaves an error at most \(C/r^2\), with the complete \(8\sqrt2r\) cancellation intact.

Next, the radial derivative of the normalized scalar amplitude, after flattening, has fiber norm at most \(C/r\), by (8) and (17). The angular derivative of the fermion frame has norm at most \(C\), and the scalar amplitude is angularly invariant. The color derivatives act through bounded fermionic color generators; any residual frame connection annihilates the seed because its total residual \(SO(2)\) charge is zero. Applying the inverse-metric bound (7) and Cauchy's inequality with parameter \(R^{-1/2}\) gives the slow kinetic upper bound

\[
\frac{1+CR^{-1/2}}4\int|\nabla f|^2
+CR^{-3/2}\int|f|^2.
\tag{19}
\]

This estimate is valid for arbitrary superpositions of all \(256\) components: the frame and its derivative are bounded operators from \(\mathbb C^{256}\) into the fixed fermion space. No separate estimate on individual basis vectors is being substituted for an operator bound on their span.

Finally, \(\det G\le q^4/4\), so the remaining quartic expectation is at most \(C/r^2\). The expectation of \(F_A\) is exactly zero: it is linear in \(A\), while the flattened probability density \(\widehat g_r^2dA\) is even and the fermion frame is independent of \(A\). The regulator contributes \(m^2r^2+Cm^2/r\). These estimates, (18), and (19) prove (16).

## Spectral count

Fix a compact region \(K\Subset\mathcal H\), in the scaled variable \(s=mz\), with positive distance from the origin. On its physical dilation \(K/m\), one has \(r\ge c_K/m\). Thus (16), followed by the unitary rescaling of the slow envelope, becomes

\[
I^*H_{2,m}I
\le (1+o(1))\left(-\frac{m^2}{4}\Delta_s\right)
+|s|^2+o(1)
\tag{20}
\]

as an upper quadratic-form comparison on \(\mathbb C^{256}\)-valued envelopes supported in \(K\). Both error bounds are uniform over the entire envelope space at that compact region. Here the isometry is chosen using \(R=c_K/(2m)\); its formula on the supported envelopes is (13)–(14).

Take finitely many disjoint Dirichlet cubes with closures in \(\mathcal H\) and bounded union away from the origin. On each cube, bound \(|s|^2\) by its supremum and take the kinetic Dirichlet spectral subspace below the remaining energy allowance. Equation (20) bounds every Rayleigh quotient on the direct sum, including all \(256\) fermionic components. The images are orthonormal by (15), so min–max applies to the original singlet Hamiltonian.

The elementary positive-orthant lattice count for a cube \(Q\) is

\[
\lim_{m\downarrow0}m^9
\operatorname{Tr}\mathbf1_{[0,v]}\left(-\frac{m^2}4\Delta_Q^D\right)
=\frac{|Q|}{(2\pi)^9}
\operatorname{vol}\{p\in\mathbb R^9:|p|^2/4\le v\}.
\tag{21}
\]

The factors \(1+o(1)\) and \(o(1)\) in (20) do not change this limit after an arbitrarily small fixed energy margin. Refining the cube grid, exhausting \(\mathcal H\), and then sending the margin to zero yields

\[
\liminf_{m\downarrow0}m^9\mathscr N_{2,m}(u)
\ge\frac{256}{(2\pi)^9}
\int_{s_1>0}\!\int_{\mathbb R^9}
\mathbf1\{\tfrac14|p|^2+|s|^2\le u\}\,dp\,ds.
\tag{22}
\]

The integrand is compactly supported. The excluded slow equator and origin have zero phase volume, so the exhaustion loses no leading coefficient. With \(q=\sqrt2s\) and \(\xi=p/\sqrt2\), the combined Jacobian is one and the energy is \((|q|^2+|\xi|^2)/2\). The full \(18\)-dimensional oscillator ball has volume \((2\pi)^9u^9/9!\). The half-space contributes \(1/2\), giving (1).

The heat-trace consequence follows from positivity and Stieltjes integration:

\[
Z_{2,m}(\beta)=\beta\int_0^\infty e^{-\beta u}\mathscr N_{2,m}(u)\,du.
\]

Fatou's lemma and (1) give

\[
\liminf_{m\downarrow0}m^9Z_{2,m}(\beta)
\ge\frac{128\beta}{9!}\int_0^\infty e^{-\beta u}u^9\,du
=128\beta^{-9},
\]

which proves (2).

## Scope and verification

The coefficient \(128=256/2\) has two separate origins: the full Cartan fermion ground space and the Weyl identification. Gauge averaging introduces no further loss, because the map (14) is an exact isometry into singlets. The fast Gaussian is an actual transverse wavefunction of nonzero measure, and the principal-axis coordinates are only used on a regular tube with a compact fast cutoff.

This proves a lower infrared coefficient for the full trace at \(N=2\). The separately proved [global upper estimate](su2-global-heat-upper.md) controls every fast excitation and the complement of the tube; the [combined result](relative-spectral-bound.md) establishes the fixed-rank heat asymptotic and Gibbs-energy limit. Those upper conclusions are not inferred from these trial states, and the combined fixed-rank result does not establish the rank-first mass-removal problem.

An independent lower audit confirmed the metric determinant, Jacobian, smooth frame construction, residual gauge charge, complete 256-component derivative form estimate, Weyl coefficient, and form-domain transfer. The [global heat review](su2-global-heat-review.md) records that distinct lower review alongside its independent confirmation of the final upper construction. The upper-bound author also checked that the coordinates, oscillator normalization, charge-zero ground space, and Weyl factor agree between the two proofs. The lower proof does not assume the upper heat-trace conclusion.
