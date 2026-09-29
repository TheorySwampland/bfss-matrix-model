# Fixed-rank Cartesian infrared bound

This note extends the full nine-dimensional Cartan lower construction from \(SU(2)\) to every fixed matrix rank. It uses actual singlet trial subspaces in a normal tube around the regular commuting manifold. All Hamiltonian coefficients, the positive scalar regulator, and the energy zero are those of [the problem](../input/problem.md).

Unlike the complete [SU(2) result](relative-spectral-bound.md), the theorem below is a lower bound. A matching full-trace upper bound at higher rank is not proved. The order here fixes \(N\) before taking \(m\downarrow0\), and supplies no conclusion about the prescribed rank-first sequence.

## Statement

Fix \(N\ge2\), and write

\[
r=N-1,\qquad p=\frac{N(N-1)}2,\qquad
k=9r,\qquad q=256^r.
\]

For the physical singlet counting function and ordinary heat trace,

\[
\mathscr N_{N,m}(u)=\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,u]}(H_{N,m}),
\qquad
Z_{N,m}(\beta)=\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}},
\]

the bounds are

\[
\boxed{
\liminf_{m\downarrow0}m^k\mathscr N_{N,m}(u)
\ge\frac{256^{N-1}}{N!\,k!}u^k,
\qquad u>0,
}
\tag{1}
\]

and

\[
\boxed{
\liminf_{m\downarrow0}m^kZ_{N,m}(\beta)
\ge\frac{256^{N-1}}{N!}\beta^{-k},
\qquad\beta>0.
}
\tag{2}
\]

Every estimate in the construction is uniform on a fixed compact set of separated Cartan configurations, with constants allowed to depend on that set and on \(N\). No uniformity in rank is asserted.

## Regular commuting tube

Let \(\mathfrak h\) be the traceless real diagonal Cartan subspace, with its Hilbert–Schmidt metric. Write

\[
D=(D_1,\ldots,D_9)\in\mathfrak h^9,
\qquad
\Delta_{ab}=(D_{I,b}-D_{I,a})_{I=1}^9\in\mathbb R^9,
\qquad
\omega_{ab}=|\Delta_{ab}|.
\tag{3}
\]

Use the chamber

\[
\mathcal C=\{D\in\mathfrak h^9:
D_{1,1}<D_{1,2}<\cdots<D_{1,N}\}.
\tag{4}
\]

The first diagonal matrix is used only to label the simultaneous eigenvectors. The full bosonic configuration is not restricted by diagonalizing its first matrix. In particular, the normal constraint below uses all nine components of every vector \(\Delta_{ab}\).

Let \(G=SU(N)\), with maximal torus \(T\). The map

\[
(gT,D)\longmapsto Q(g,D)=(gD_Ig^{-1})_{I=1}^9
\tag{5}
\]

embeds \(G/T\times\mathcal C\) in the ambient real bosonic space. It is injective because the strictly ordered spectrum of \(D_1\) fixes the labels; its differential is injective because all root gaps of \(D_1\) are nonzero. Its image is a regular part of the commuting manifold.

The induced base metric has the orthogonal splitting

\[
|dQ|^2=|dD|^2+
\sum_{a<b}\omega_{ab}^2
\left(|\theta_{ab,1}|^2+|\theta_{ab,2}|^2\right),
\tag{6}
\]

where the \(\theta\)'s are the two real root components of the color-orbit tangent in an orthonormal Lie-algebra convention. Accordingly, relative to a fixed invariant probability measure \(d\nu(gT)\), the base volume has density

\[
J_0(D)=c_N\prod_{a<b}\omega_{ab}^2,
\qquad c_N>0.
\tag{7}
\]

The constant \(c_N\) will be removed by an exact isometry and causes no loss in the spectral coefficient.

At a diagonal base point, the normal vectors have zero Cartan part and satisfy the rootwise constraints

\[
Y_{ab}\in\mathbb C^9,
\qquad \Delta_{ab}\cdot Y_{ab}=0.
\tag{8}
\]

Use orthonormal real coordinates on these spaces. Below, \(|Y_{ab}|^2\) denotes their squared norm for one root, so \(|Y|^2=\sum_{a<b}|Y_{ab}|^2\). Thus \(|Y_{ab}|\) is \(\sqrt2\) times the norm of the raw complex off-diagonal entries; its square includes the contribution from the conjugate entry. There are eight complex, or sixteen real, fast coordinates for every positive root, for a total of \(16p\). The ambient dimension checks:

\[
9(N^2-1)=9r+2p+16p.
\]

The normal-tube map is

\[
\Phi(g,D,Y)=\bigl(g(D_I+Y_I)g^{-1}\bigr)_{I=1}^9.
\tag{9}
\]

Here \(Y\) is an associated normal-bundle coordinate: changing \(g\) by a torus element rotates its root components. The real normal norm and the Gaussian used below are invariant under this change.

Fix any compact \(K\Subset\mathcal C\), and choose a slightly larger open set with compact closure in \(\mathcal C\). The normal map is injective in a uniform neighborhood of the compact embedded set \(G/T\times K\). One can see this directly from the inverse function theorem: its differential at \(Y=0\) is the orthogonal sum of the base tangent and normal spaces; finitely many local neighborhoods cover the compact base, and distinct base points outside these neighborhoods have positive minimum ambient separation. Shrinking the normal radius prevents a second representation. The same argument is made inside the chosen larger set so that no base boundary is involved.

Homothety of the commuting manifold then gives a constant \(\rho_K>0\) such that (9) is injective over \(D\in RK\) whenever \(|Y|<\rho_KR\), for all \(R>0\). For finitely many slow boxes below, one common compact set and one common injective tube will be used.

## Metric and Jacobian estimate

Let \(S_Y\) be the shape operator of the commuting manifold in the normal direction \(Y\), and let \(D^\perp Y\) be its metric normal connection. Differentiating the Euclidean normal map gives the exact orthogonal decomposition

\[
d\Phi=(I-S_Y)v\ \oplus\ D^\perp Y,
\qquad
|d\Phi|^2=|(I-S_Y)v|^2+|D^\perp Y|^2,
\tag{10}
\]

where \(v=dQ\) is a base tangent vector. In a local orthonormal normal frame, \(D^\perp Y=dY+\Omega(v)Y\). The differential is triangular in tangent and normal output, so its volume is exactly

\[
dX=J(D,Y)\,dD\,dY\,d\nu(gT),
\qquad
J(D,Y)=J_0(D)\det(I-S_Y).
\tag{11}
\]

The determinant is positive on a sufficiently small tube.

On \(D\in RK\), all \(\omega_{ab}\) lie between \(c_KR\) and \(C_KR\). Homothety and smoothness on the compact base give

\[
\|S_Y\|\le C_K|Y|/R.
\tag{12}
\]

The normal-frame connection coefficients, measured against a unit base tangent, are \(O_K(R^{-1})\). This can also be checked in the explicit root frames: each \(\Delta_{ab}/|\Delta_{ab}|\) has first component positive, so the minimal spatial rotation from \(e_1\) gives a smooth frame of its perpendicular space; its slow derivatives are \(O_K(R^{-1})\). A unit color-orbit tangent has group parameter of size \(O_K(R^{-1})\) by (6). Finitely many local frames on the compact orbit give uniform constants.

Take the shrinking tube

\[
|Y|<\rho_R,\qquad \rho_R=R^{-1/4},
\qquad R\ge R_K.
\tag{13}
\]

Equations (10)–(12) imply the following coarse inverse-metric bound relative to the base metric (6) and the Euclidean fast metric:

\[
g_{\rm tube}^{-1}\le
(1+C_KR^{-5/4})\,g_{\rm ref}^{-1}.
\tag{14}
\]

It can be read either in the normal covariant coframe or in compatible local product frames. In the latter frames, the extra normal-connection cross terms are also \(O_K(|Y|/R)\), so the same bound holds after increasing the constant. All estimates on amplitudes below include these frame derivatives. Thus (14) is not a prescription to omit a connection.

The density (11) obeys, on the same tube,

\[
|\nabla_Y\log J|\le C_K/R,
\qquad
|\nabla_{\rm base}\log J|_{g_{\rm base}^{-1}}
\le C_K/R.
\tag{15}
\]

For the first inequality, differentiate the determinant in (11), using the linearity of \(S_Y\) in \(Y\). For the second, differentiate (7) and the smooth scaled coefficients in the determinant. Metric normal-frame rotations preserve the reference fiber measure; their effect on the scalar density is included in the same bound. All constants in (12)–(15) may depend on fixed \(N,K\).

The reason for shrinking the tube is quantitative: even if the small factor in (14) multiplies the entire fast kinetic energy, that energy is only \(O_K(R)\), leaving an error \(O_K(R^{-1/4})\). Exact cancellation therefore survives this coarse metric estimate.

## Fast ground space

At each diagonal base point, the quadratic part of the scalar potential is

\[
V_2(D,Y)=\frac N2\sum_{a<b}\omega_{ab}^2|Y_{ab}|^2.
\tag{16}
\]

Indeed,

\[
\sum_{I<J}|\Delta_IY_J-\Delta_JY_I|^2
=|\Delta|^2|Y|^2-|\Delta\cdot Y|^2,
\]

and the last term vanishes by (8). Each root therefore has sixteen real oscillators of mass \(N\), frequency \(\omega_{ab}\), and total ground energy \(8\omega_{ab}\). Let \(g_D(Y)\) be their normalized product Gaussian. In orthonormal real coordinates it is

\[
g_D(Y)=\prod_{a<b}
\left(\frac{N\omega_{ab}}\pi\right)^4
\exp\!\left(-\frac{N\omega_{ab}}2|Y_{ab}|^2\right).
\tag{17}
\]

The Yukawa operator splits exactly as \(F(D+Y)=F_0(D)+F_1(Y)\). For every positive root, the two real color species form sixteen complex charged fermions. The matrix \(\Gamma\cdot\Delta_{ab}\) has eight eigenvalues \(+\omega_{ab}\) and eight eigenvalues \(-\omega_{ab}\). Filling the eight negative modes gives the unique fast fermion ground state with energy \(-8\omega_{ab}\). Consequently the complete fast zero-point energy cancels:

\[
\left(-\frac1{2N}\Delta_Y+V_2+F_0\right)
\bigl(g_Dv\bigr)=0
\tag{18}
\]

for every vector \(v\) in the fast ground space tensored with the Cartan fermions.

The residual torus charge of a root is its root character times the occupation number minus eight. Hence every filled fast ground state is torus-neutral. The \(16r\) real Cartan fermions are absent from \(F_0\), are torus-neutral, and give the full multiplicity \(q=2^{8r}=256^r\).

There is a smooth orthonormal ground frame \(v_1(D),\ldots,v_q(D)\) over \(\mathcal C\). For each root separately, lift the minimal spatial rotation from \(e_1\) to \(\Delta_{ab}/\omega_{ab}\) to its sixteen complex fermion modes, and fill the rotated negative subspace. Tensor these root vacua with a fixed Cartan Clifford basis. The rotation is smooth on the positive first hemisphere and preserves the number eight in every root, so torus neutrality is exact. On \(RK\), its slow derivative is \(O_K(R^{-1})\) in operator norm on the complete \(q\)-dimensional input space.

Choose a smooth radial cutoff \(\chi\), equal to one for arguments at most \(1/2\) and zero for arguments at least one, and set

\[
\widehat g_{R,D}(Y)=
\frac{\chi(|Y|/\rho_R)g_D(Y)}
{\|\chi(|Y|/\rho_R)g_D\|_2}.
\tag{19}
\]

The fast Gaussian width is \(O_K(R^{-1/2})\), smaller than \(\rho_R=R^{-1/4}\). Thus normalization, cutoff kinetic errors, and their slow derivatives differ from the uncut expressions by polynomial factors times \(e^{-c_KR^{1/2}}\). Uniformly on \(RK\),

\[
\langle |Y|^j\rangle\le C_{K,j}R^{-j/2},
\qquad
\|\nabla_Y\widehat g_{R,D}\|_2\le C_KR^{1/2}.
\tag{20}
\]

The combined slow and normalized color-orbit derivatives of the boson and fermion amplitudes have norm at most \(C_K/R\). For slow derivatives, differentiate the Gaussian frequencies, the root frames, and the fermion frame. For a color-orbit derivative, the finite fermion color generator is divided by an orbit length of order \(R\); the corresponding normal-frame generator is a linear combination of \(Y_i\partial_{Y_j}\), whose norm on these Gaussians is bounded because all frequency ratios stay in a compact interval. The radial cutoff is preserved by metric normal-frame rotations. These observations give an operator bound for all \(q\) components together.

## Physical isometry

For a smooth \(q\)-component envelope \(f\) compactly supported in the interior of \(RK\), define in the tube

\[
(I_Rf)(\Phi(g,D,Y))=
U_F(g)J(D,Y)^{-1/2}\widehat g_{R,D}(Y)
\sum_{h=1}^q f_h(D)v_h(D),
\tag{21}
\]

and extend by zero. The torus acts on each bosonic root plane by an orthogonal phase rotation, preserving (19) and (11); it acts trivially on the fermion ground frame. Thus (21) is independent of the representative of \(gT\) and is exactly gauge-equivariant. The adjoint gauge action on the full fermion space is an honest \(SU(N)\) representation; its center acts trivially, as is also seen by pairing the sixteen Majorana species into eight complex adjoint copies. There is no residual lift sign.

The density (11), the probability normalization of \(\nu\), and the normalized fast amplitudes give the exact isometry

\[
\|I_Rf\|^2=\int_{RK}|f(D)|^2\,dD.
\tag{22}
\]

There is no gauge-volume loss. The ordered chamber has already removed the Weyl multiplicity.

The compact slow support lies inside a common injective regular tube, and the fast cutoff vanishes near its boundary. Formula (21) is therefore a smooth compactly supported invariant vector. Approximation by such envelopes also proves form-domain admissibility for the Dirichlet trial functions below. Distinct slow supports have disjoint physical supports because their normal footpoints are unique; this is why the boxes must use one common tube.

## Compressed form

For fixed \(N,K\), sufficiently large \(R\), and every \(m>0\), there is a constant \(C_K\) such that

\[
\boxed{
\begin{aligned}
q_{H_{N,m}}[I_Rf]\le{}&
\frac{1+C_KR^{-1/2}}{2N}
\int|\nabla_Df|^2\,dD\\
&+\int\left[\frac{Nm^2}2|D|^2
+C_KR^{-1/4}+\frac{C_Km^2}{R}\right]|f(D)|^2\,dD.
\end{aligned}
}
\tag{23}
\]

Here is a term-by-term justification. Flattening the Jacobian changes the fast derivative to \(\nabla_Y-\frac12\nabla_Y\log J\). Its cross term is bounded, using (15) and (20), by \(C_KR^{-1/2}\); its square term is \(O_K(R^{-2})\). Before these corrections, the fast kinetic and quadratic potential cancel \(F_0\) by (18). The cutoff adds only an exponentially small oscillator error. The additional coefficient \(C_KR^{-5/4}\) from (14) multiplies fast kinetic energy \(O_K(R)\), giving the stated \(O_K(R^{-1/4})\) error.

For the slow and orbit derivatives, (15) and the amplitude derivative bound after (20) leave the flat slow derivative of \(f\), plus a fiber operator of norm at most \(C_K/R\). Cauchy's inequality with parameter \(R^{-1/2}\) bounds this part by

\[
\frac{1+C_KR^{-1/2}}{2N}\int|\nabla_Df|^2
+C_KR^{-3/2}\int|f|^2.
\tag{24}
\]

The bound holds on the whole \(q\)-component span, not merely on individual trial vectors.

The scalar potential has the exact expansion \(V=V_2+V_3+V_4\), where the last two terms are cubic and quartic in \(Y\). At fixed rank,

\[
|V_3(D,Y)|\le C_N|D|\,|Y|^3,
\qquad 0\le V_4(Y)\le C_N|Y|^4,
\qquad \|F_1(Y)\|\le C_N|Y|.
\tag{25}
\]

Since \(|D|\le C_KR\), (20) bounds their absolute expectations by \(C_KR^{-1/2}\), \(C_KR^{-2}\), and \(C_KR^{-1/2}\), respectively. Thus no parity assertion is needed for these remainders. Finally \(D\) and \(Y\) are orthogonal, so the scalar mass contributes exactly \(Nm^2|D|^2/2\) plus at most \(C_Km^2/R\). Combining these estimates proves (23).

## Spectral coefficient

Set \(R=m^{-1}\) and use the unitary slow rescaling \(s=mD\). On any fixed compact set \(K\Subset\mathcal C\), (23) gives the form comparison

\[
I^*H_{N,m}I\le
(1+o(1))\left(-\frac{m^2}{2N}\Delta_s\right)
+\frac N2|s|^2+o(1)
\tag{26}
\]

on \(q\)-component envelopes, with errors uniform over their entire form domain. No operator equality with a Cartan Hamiltonian is asserted.

Take finitely many disjoint Dirichlet cubes whose closures lie in the chamber and in one common compact regular neighborhood. Bound the potential on each cube by its supremum and use a fixed positive energy margin. The isometry, common normal-footpoint map, and (26) give orthogonal physical subspaces with every Rayleigh quotient below the specified threshold. Min–max applies to their direct sum. The elementary cube lattice count for the slow kinetic energy gives the phase-volume lower bound

\[
\liminf_{m\downarrow0}m^k\mathscr N_{N,m}(u)
\ge\frac{q}{(2\pi)^k}
\int_{s\in\mathcal C}\!\int_{\mathbb R^k}
\mathbf1\left\{\frac{|p|^2}{2N}+
\frac N2|s|^2\le u\right\}\,dp\,ds.
\tag{27}
\]

To obtain this integral, refine the boxes, exhaust the chamber by compact regular sets, and finally remove the energy margin. The phase region is bounded, and the omitted first-matrix coincidence hyperplanes have zero measure. Although constants in (23) can diverge near those hyperplanes, the mass limit is taken first for each finite compact family; no uniform boundary estimate is required.

The \(N!\) permutations of the first diagonal entries partition \(\mathfrak h^9\) up to these null hyperplanes. Their phase volumes agree by orthogonality of the Weyl action. Hence the chamber contributes exactly \(1/N!\) of the full phase integral. The canonical change \(Q=\sqrt N\,s\), \(P=p/\sqrt N\) has combined Jacobian one and turns the energy into \((|P|^2+|Q|^2)/2\). The full \(2k\)-dimensional ball has volume \((2\pi)^ku^k/k!\). This proves (1).

Since \(H_{N,m}\ge0\), Stieltjes integration and Fatou's lemma give

\[
\begin{aligned}
\liminf_{m\downarrow0}m^kZ_{N,m}(\beta)
&\ge\frac{q\beta}{N!\,k!}
\int_0^\infty e^{-\beta u}u^k\,du\\
&=\frac{q}{N!}\beta^{-k},
\end{aligned}
\tag{28}
\]

which is (2).

## Charged two-particle ball estimate

A short consequence of the already proved [SU(2) upper argument](su2-global-heat-upper.md) supplies a representation-uniform internal-cluster estimate. Let \(\mathcal R\) be any finite-dimensional unitary representation of \(SU(2)\), and put

\[
\mathcal R_+=\ker\bigl(\mathcal R(-1)-1\bigr),
\qquad d_+=\dim\mathcal R_+.
\]

Let \(H^{\mathcal R,D}_{2,m}(L)\) be the Friedrichs Dirichlet realization on \(|X|<L\) of the original BFSS differential expression tensored with \(1_{\mathcal R}\), restricted to the combined gauge-invariant space

\[
\bigl[L^2(\{|X|<L\})\otimes\mathcal F_2
\otimes\mathcal R\bigr]^{SU(2)}.
\]

This definition uses the differential expression before the original singlet restriction. For every fixed \(\beta>0\), a finite constant \(C_\beta\), independent of \(L\), \(m\ge0\), and \(\mathcal R\), satisfies

\[
\boxed{
\operatorname{Tr}e^{-\beta H^{\mathcal R,D}_{2,m}(L)}
\le d_+C_\beta(1+L)^9.
}
\tag{29}
\]

The center acts trivially on the bosonic and BFSS fermion factors, so only \(\mathcal R_+\) can contribute to the combined invariants. Apply the SU(2) proof with a fixed IMS radius, for example four, and intersect every localization region with the ball. The vertical gauge generator becomes the sum of the fermionic and external generators. Its quadratic form remains nonnegative and can be dropped; the remaining mechanical connection is still unitary. Its coefficient norm may depend on the chosen representation, but the connection heat estimate uses only unitarity and has no Casimir-dependent constant. The complete fast fiber trace is multiplied by exactly \(d_+\).

In the principal cone, the ball condition implies that the slow principal coordinate satisfies \(r<L\). After zero extension and enlargement of the fast fiber, the scalar slow comparison is the free Dirichlet operator on the annulus \(2<r<L\). For this coarse bound the Weyl restriction can also be dropped. Its trace is at most

\[
(\pi\beta)^{-9/2}\operatorname{vol}(B_9(L)).
\]

The finite-Hermite bundle argument and its form-core passage are unchanged for each fixed representation, and the resulting trace constant is uniform in that representation. The central and noncone pieces have the same scalar quartic comparison as before; dropping combined invariance multiplies their mass-independent bounds by \(d_+\). The fixed IMS error is absorbed in \(C_\beta\). This proves (29) at \(m=0\); a positive scalar mass can only decrease the Dirichlet heat trace by form ordering. No positivity assertion from a singlet supercharge identity on a charged space is required.

In particular, with \(L=\delta/m\),

\[
\limsup_{m\downarrow0}m^9
\operatorname{Tr}e^{-\beta H^{\mathcal R,D}_{2,m}(\delta/m)}
\le d_+C_\beta\delta^9.
\tag{30}
\]

This is a genuine small-volume bound for an isolated charged two-particle cluster. It does not estimate its coupling to other clusters and therefore does not close a higher-rank upper proof.

## Scope and verification

The factors in (1) and (2) have explicit origins: \(9(N-1)\) full Cartan position directions, their physical kinetic and scalar-mass coefficients, \(256^{N-1}\) Cartan fermion states, and the Weyl quotient \(N!\). Gauge averaging loses no multiplicity because (21) is an exact isometry. The fast modes occupy an open tube of nonzero measure, rather than the commuting locus itself.

These lower bounds establish the complete expected Cartan infrared power and coefficient as a lower contribution for every fixed rank. They do not prove leading-pole equality, a relative heat bound, a mass-uniform Gibbs-energy upper bound, or any statement uniform in rank. At higher rank a complete upper proof must also control partially separated cluster strata and their charged internal spaces. That missing estimate cannot be supplied by dropping those sectors from the ordinary trace.

The construction was developed independently in two normal-coordinate calculations. The [separate written audit](fixed-rank-cartesian-review.md) checked the complete source, including tube injectivity and homothety, the metric and Jacobian bounds, the root-coordinate normalization, the residual gauge action, the full-component derivative estimate, exact isometry, common-tube Dirichlet transfer, phase coefficient, and the charged SU(2) ball estimate. It found three missing addition signs in displayed formulas; these were corrected before the final audit passed. An additional independent read checked the complete lower proof. No rank-uniform estimate or higher-rank upper comparison is inferred from these checks.
