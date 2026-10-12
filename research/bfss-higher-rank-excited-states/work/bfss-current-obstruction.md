# BFSS current obstruction

Date: 2026-10-12. Status: exact BFSS principal-symbol and symmetry identities, with an exact free-channel comparison. These are obstructions to a proposed proof mechanism, not an absence or existence theorem for the BFSS positive point spectrum. The derivation has not been independently reviewed.

## Result

The current argument in [infinite valley transport](infinite-valley-transport.md) has a specific obstruction in BFSS: the full slow Clifford module survives in the fast-vacuum band, and every nonempty sector of that band selected by a parity-preserving symmetry retains zero-current vectors. At a direction compatible with one fixed charge, its two longitudinal-current eigenspaces are isomorphic under the charge's Spin(7) stabilizer. Thus the toy's conclusion that zero current forces a linearly growing fast energy cannot follow from these current and symmetry data alone.

The statement survives residual gauge and Weyl actions. Fixing a nonzero charge eigenvalue is not a parity-invariant condition, so the algebraic argument alone must not be applied to that eigenspace. An explicit free-channel construction addresses this distinction: a single positive charge eigenvalue admits both current signs in every allowed stabilizer type, and the multidimensional slow charge has nonzero square-integrable half-space solutions with zero normal current and no fast excitation. This comparison retains the actual BFSS slow Clifford symbol; it omits the interactions and moving-fast-vacuum corrections of the full operator.

## Exact charge and current

Use the normalization of the [problem statement](../input/69-bfss-higher-rank-excited-states.md). Let \(d=N^2-1\), write the real color bracket as \([X,Y]_{\mathfrak g}=(XY-YX)/i\), and let \(v\in\mathbb R^{16}\) be a unit real spinor. The fixed charge is

\[
Q_v=\sum_{a,I}\psi^a(\Gamma^Iv)p_I^a
-\sum_{a,I<J}\psi^a(\Gamma^{IJ}v)
[x_I,x_J]_{\mathfrak g}^a,
\qquad \psi^a(w)=\sum_\alpha w_\alpha\psi_\alpha^a.
\tag{1}
\]

This is the massless charge in the supplied [charge-algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex), equation labelled “deformed-charge”; on the physical Hilbert space \(Q_v^2=h_N\). The multiplier in (1) is Hermitian. The constant principal matrices

\[
A_I^a=\psi^a(\Gamma^Iv)
\]

satisfy

\[
\{A_I^a,A_J^b\}
=\delta^{ab}v^T\Gamma^I\Gamma^Jv
=\delta^{ab}\delta_{IJ}.
\tag{2}
\]

The antisymmetric part of the middle expression vanishes because \(v\) is real and \(\Gamma^{IJ}\) is real skew. For any real configuration-space conormal \(\nu=(\nu_I^a)\), define

\[
A(\nu)=\sum_{a,I}\nu_I^a A_I^a,
\qquad A(\nu)^2=\frac{|\nu|^2}{2}\mathbf1.
\tag{3}
\]

A distributional solution \(Q_v\Psi=\lambda\Psi\), with real \(\lambda\), obeys the exact continuity equation

\[
\sum_{a,I}\partial_{x_I^a}j_I^a=0,
\qquad j_I^a=\Psi^*A_I^a\Psi.
\tag{4}
\]

This identity follows by subtracting the equation and its adjoint; no Born–Oppenheimer approximation occurs. Local elliptic regularity, or the standard weak formulation with smooth compact cutoffs, gives its distributional meaning.

Let \(t=\nu\cdot x\) for a unit fixed \(\nu\), and suppose a solution is square-integrable on the entire half-space \(t>R\). Integrate (4) against a compactly supported function of \(t\) and transverse cutoffs that tend to one. The cutoff error is bounded by a constant times the inverse cutoff radius times the local \(L^2\) mass. Consequently

\[
J_\nu(t)=\int_{\nu^\perp}\Psi(t,z)^*A(\nu)\Psi(t,z)\,dz
\]

is constant. Since \(|J_\nu(t)|\le\|\Psi(t,\cdot)\|^2/\sqrt2\), its integrability forces

\[
J_\nu(t)=0\quad\text{for almost every }t>R.
\tag{5}
\]

For a global positive-energy BFSS eigenvector, one can project to \(Q_v=\pm\sqrt E\), as in the toy discussion, so (5) is an exact necessary condition on each nonzero projected vector. It is a signed Clifford expectation, not a vanishing norm. Gauge invariance does not invalidate the Cartesian continuity equation; the collection \(j_I^a\) transforms covariantly under color rotations.

## Fast-vacuum parity

Consider a regular fully separated commuting configuration, and write \(r=N-1\) for the Cartan rank. The frozen physical fast Hamiltonian has a unique fast-vacuum line \(\Omega(c)\), tensored with the unconstrained slow Clifford module

\[
F_s\cong\mathbb C^{2^{8r}},
\qquad
\{\xi_\alpha^a,\xi_\beta^b\}
=\delta^{ab}\delta_{\alpha\beta},
\quad 1\le a,b\le r.
\tag{6}
\]

The fast-line assertion and its residual gauge neutrality are those of the supplied [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), lemma labelled “fast-line”. Here it is used only to identify the instantaneous normal fiber, not to assert an invariant subspace of the exact Hamiltonian.

For a conormal \(n=(n_I^a)\) tangent to the Cartan configuration space, the restriction of the exact principal coefficient to this band is

\[
A_s(n)=\sum_{a,I}n_I^a\xi^a(\Gamma^Iv),
\qquad A_s(n)^2=\frac{|n|^2}{2}\mathbf1.
\tag{7}
\]

Let \(\Pi_s\) denote slow fermion parity. Then

\[
\Pi_s A_s(n)\Pi_s=-A_s(n).
\tag{8}
\]

The fast vacuum has definite parity, because its line is one-dimensional and its Hamiltonian is even. Thus the restriction of total fermion parity to \(\Omega(c)\otimes F_s\) is a fixed sign times \(\Pi_s\).

Let \(P\) be any orthogonal projection in this fiber commuting with parity. The compressed current \(C=P A_s(n)P\), acting on \(\operatorname{ran}P\), satisfies

\[
\Pi_s C\Pi_s=-C.
\tag{9}
\]

Its spectrum is symmetric about zero. In particular, a semidefinite compression must vanish. If \(P\) also commutes with \(A_s(n)\), and \(n\ne0\), the eigenvalues \(+|n|/\sqrt2\) and \(-|n|/\sqrt2\) have equal multiplicity in every nonzero such sector.

An even simpler obstruction does not need \(P\) to commute with the current. Every nonzero parity-stable sector contains a nonzero parity-homogeneous vector \(s\). For that vector

\[
\langle s,A_s(n)s\rangle=0
\quad\text{for every }n,
\qquad
\langle\Omega\otimes s,H_{\rm fast}(c)\Omega\otimes s\rangle=0.
\tag{10}
\]

Therefore zero current, even for every slow conormal, together with any such symmetry restriction does not imply a positive fast-energy bound. An inequality of the form

\[
\langle\Phi,H_{\rm fast}(c)\Phi\rangle
\ge b|c|\|\Phi\|^2,\qquad b>0,
\tag{11}
\]

cannot be deduced solely from those algebraic conditions. Equation (10) disproves it on the normal fiber.

This conclusion includes ordinary gauge, Weyl, and rotation symmetry projections whenever they preserve the band or are used covariantly over it: their implementers are even and commute with total parity. A Weyl transformation permutes the Cartan factors through sixteen copies of its real rank-\(r\) action, hence acts with determinant \(+1\) on the \(16r\) slow fermions; its Clifford implementer preserves slow parity. Gauge invariance is not a projection to one current sign. Even spectral symmetries, including superspin projections when defined and preserving the channel band, also commute with parity. The assumption that a projection preserves the band is essential; an exact differential or nonlocal symmetry need not induce a pointwise fiber projection.

The projection to \(Q_v=\lambda\ne0\) itself is not even. Indeed \(\Pi Q_v\Pi=-Q_v\). Accordingly (10) does not exhibit an exact positive-energy BFSS charge eigenfunction and does not rule out an inequality using additional consequences of its differential equation.

## Stabilizer at fixed charge

Choose a spatial axis \(e_9\) and a unit real \(v\) with \(\Gamma^9v=v\). The subgroup of \(\operatorname{Spin}(9)\) fixing \(v\) is \(\operatorname{Spin}(7)\); it fixes the axis \(e_9\). Under this subgroup the sixteen spinor directions split as

\[
\mathbb R^{16}=\mathbb Rv\oplus W_7\oplus W_8,
\quad W_8=\operatorname{span}\{\Gamma^iv:1\le i\le8\},
\tag{12}
\]

where \(W_7=v^\perp\cap\ker(\Gamma^9-1)\). A concrete orthonormal basis of \(W_7\) is \(\Gamma^1\Gamma^jv\), \(2\le j\le8\). All nine kinetic spinors belong to \(\mathbb Rv\oplus W_8\). The seven remaining fermions are absent from the free fixed-charge kinetic symbol; the commutator multiplier in (1) generally includes them.

For one Cartan factor and conormal \(e_9\), the current \(A=\xi(v)\) is a Spin(7) scalar, with eigenvalues \(\pm1/\sqrt2\). Parity intertwines the two eigenspaces and commutes with Spin(7), so they are equivalent Spin(7) representations. Each has dimension \(128\). More explicitly each is

\[
\mathbf1\oplus\mathbf7\oplus2\,\mathbf8
\oplus\mathbf{21}\oplus\mathbf{35}\oplus\mathbf{48}.
\tag{13}
\]

One way to identify this representation is to restrict the even slow Spin(9) module \(\mathbf{44}\oplus\mathbf{84}\). Under Spin(7), the spatial vector is \(\mathbf1\oplus\mathbf8\), so the traceless symmetric square gives \(\mathbf1\oplus\mathbf8\oplus\mathbf{35}\), while its third exterior power gives \(\mathbf7\oplus\mathbf{21}\oplus\mathbf8\oplus\mathbf{48}\). The maps \(s\mapsto s\pm\sqrt2 A s\) identify that parity module with the respective current eigenspaces. The parity intertwining argument extends immediately to any number of Cartan factors without needing their full branching decomposition.

This pairing survives the fixed positive-charge condition in the free longitudinal channel. For \(q=-iA\partial_t\), \(k>0\), and \(Au_\pm=\pm u_\pm/\sqrt2\), both

\[
e^{ikt}u_+,\qquad e^{-ikt}u_-
\tag{14}
\]

have charge eigenvalue \(k/\sqrt2\). They carry opposite currents and identical Spin(7) type. Selecting a stabilizer representation cannot select one propagation direction. The larger Spin(8) fixing the spatial axis rotates \(v\), so it is not a symmetry of that single fixed charge.

A reflection condition can instead force zero current within the vacuum band. In the same free longitudinal model, \(S=\Pi_sR\), where \((Rf)(t)=f(-t)\), commutes with \(q\). The constraint \(S\Psi=\eta\Psi\), \(\eta=\pm1\), on a superposition of (14) is \(u_-=\eta\Pi_su_+\); it forces equal incoming and outgoing norms. The resulting standing wave has zero current and zero fast energy. It is not square-integrable. A Weyl identification of opposite rays has the same limitation: away from its fixed set it relates fibers at different points and imposes no one-sign constraint on a local fiber.

## Exact free half-space solution

The extra slow coordinates introduce a differential obstruction in addition to the preceding fiber algebra. Put \(D=9r\ge9\), let \(t>0\) be one slow coordinate and \(z\in\mathbb R^{D-1}\) the others, and consider the actual free BFSS slow charge

\[
q_s=-iA_1\partial_t-i\sum_{j=2}^D A_j\partial_{z_j},
\qquad\{A_i,A_j\}=\delta_{ij}.
\tag{15}
\]

Fix \(\lambda>0\). Choose a small compact momentum set \(K\subset\{k:|k|^2>2\lambda^2\}\), and write

\[
\kappa(k)=\sqrt{|k|^2-2\lambda^2},
\quad
M(k)=i\kappa(k)A_1+\sum_{j=2}^D k_j A_j.
\tag{16}
\]

The Clifford identity gives \(M(k)^2=\lambda^2\mathbf1\). Thus \((1+M(k)/\lambda)/2\) is a smooth projection, not an orthogonal one, onto a nonzero \(\lambda\)-eigenspace. Choose a nonzero smooth \(u(k)\) supported in a sufficiently small such \(K\) and satisfying \(M(k)u(k)=\lambda u(k)\). Then

\[
\Psi(t,z)=\mathcal F^{-1}_{k\to z}
\bigl[e^{-\kappa(k)t}u(k)\bigr]
\tag{17}
\]

is an exact nonzero solution of \(q_s\Psi=\lambda\Psi\), and Plancherel gives

\[
\|\Psi\|^2_{t>0}
=\int_K\frac{\|u(k)\|^2}{2\kappa(k)}\,dk<\infty.
\tag{18}
\]

Taking the imaginary part of \(u(k)^*M(k)u(k)=\lambda\|u(k)\|^2\) gives

\[
u(k)^*A_1u(k)=0.
\tag{19}
\]

Hence (17) has zero integrated normal current on every slice. Tensoring with a fixed fast-vacuum line yields a free normal-band solution with identically zero fast energy. The solution is evanescent because its tangential momentum exceeds the energy shell; it supplies an actual fixed-charge square-integrable example, rather than only the algebraic vector (10).

Equation (17) is defined on a half-space with freely supplied inner boundary data. It is not a solution of the full BFSS equation, nor a counterexample to free Rellich uniqueness on the entire exterior of a ball. In particular, it makes no assertion about matching across every direction and cluster face. Its relevance is precise: a one-ended estimate based on the canonical current and the slow Clifford symbol cannot be upgraded to the toy's fast-gap coercivity by retaining the same argument. The tangential slow dynamics must be used.

## Remaining requirement

The existing [constant-fermion commutant result](exact-intertwiner.md#constant-fermion-alternative), with its physical-core preservation hypothesis, already implies that a constant endomorphism commuting with the full fixed charge is scalar: commuting with \(Q_v\) implies commuting with \(h_N\), whose constant commutant is \(\mathbb C\mathbf1\oplus\mathbb C\Pi\), and \(\Pi\) anticommutes with \(Q_v\). No new constant symmetry is supplied here.

The genuinely new information is the explicit sign pairing in the actual BFSS fast-vacuum Clifford band and its fixed-charge consequence. The two-component polynomial toy can turn zero current plus a reflection into compulsory fast excitation. Every nonempty even symmetry sector of the BFSS vacuum band contains zero-current vectors, while its fixed-charge incoming and outgoing modes carry the same stabilizer representation. This says nothing against a reducing symmetry sector whose vacuum-band intersection is already zero; it obstructs using current to remove a vacuum band that the selected symmetry sector actually contains.

A useful next step therefore needs more than a one-charge current and an algebraic symmetry projection. Possibilities include a global identity using all slow directions, a differential relation between the charge equation and the full moving fast-vacuum projection, or a constraint on interior-to-exterior Cauchy matching. None is obtained here. The all-rank unbounded positive-point-spectrum assertion remains unresolved.
