# Quantum obstruction in the full physical normal sector

Date: 2026-10-23. Batch: 079. The unit [ENTRY](../ENTRY.md) was read fully. The classical survivor and its terminal estimates are accepted inputs. The new [full bosonic normal calculation](anisotropic-survivor-full-bosonic-normal.md) supplies the constrained matrix modes used here.

There are four exact physical normal oscillators outside the old four-coordinate ansatz whose quadratic quantum evolution has local decay for every square-integrable initial state. Their frozen periodic evolution has no square-integrable Floquet eigenvector. This remains true after tensoring with arbitrary central Clifford transport, including the complete BFSS Yukawa operator evaluated on the orbit. The result concerns the physical quadratic normal model; it is not a spectral assertion for the nonlinear BFSS Hamiltonian.

## Physical coordinate

Use the accepted SU(3) orbit

\[
X_1=uT_1,\quad X_2=uT_2,\quad X_3=wT_3,\quad
X_4=wD,\quad X_5=eE,\quad X_6=\cdots=X_9=0,
\]

with \((T_i)_{jk}=-i\epsilon_{ijk}\), \(D=\operatorname{diag}(1,-1,0)\), and \(E=\operatorname{diag}(1,1,-2)/\sqrt3\). Put \(S=E_{12}+E_{21}\), so \(\operatorname{Tr}S^2=2\). For \(I=6,7,8,9\), the independent variations

\[
\delta X_I=y_I S,\qquad \delta P_I=\frac{p_I}{2}S
\tag{1}
\]

are canonical: \(\operatorname{Tr}(\delta P_I\,d\delta X_I)=p_I\,dy_I\). Their exact variational equations and normal Hamiltonian are

\[
y_I''+(8w^2+2u^2)y_I=0,
\qquad
H_\perp^{(2)}(t)=\sum_{I=6}^9
\left(\frac{p_I^2}{4}+(8w(t)^2+2u(t)^2)y_I^2\right).
\tag{2}
\]

They form an invariant block of the full bosonic Hessian along the actual survivor, not merely of the \(u=0\) limit. The [bosonic note](anisotropic-survivor-full-bosonic-normal.md) derives this from
\(\sum_J\operatorname{ad}_{X_J}^2S=(8w^2+2u^2)S\).

The linear Gauss constraint vanishes because both background \(X_I\) and \(P_I\) vanish in these spatial directions. These variations cannot be gauge tangents, for the same reason. They have zero first variation of every ordinary angular momentum because \(S\) is trace-orthogonal to every active background profile.

There is also a useful exact constraint statement. Adding arbitrary values of all four pairs (1) to the background gives

\[
\sum_{I=6}^9[y_IS,(p_I/2)S]=0.
\tag{3}
\]

Thus the four spectator coordinates carry no omitted quadratic bosonic Gauss charge, even when excited simultaneously. This differs from simultaneously exciting the two stretch/shear coordinates: their naive nonlinear embedding produces a quadratic Gauss term proportional to \(z p_\eta-\eta p_z\). No unconstrained six-coordinate nonlinear subsystem is asserted here.

The actual phase point has no continuous color stabilizer. Since \(u\not\equiv0\), uniqueness gives \((u,u')\ne(0,0)\) at every finite time. Together with \(eE\), the profiles \(T_1,T_2\) occurring in either \(X\) or \(P\) have trivial joint Lie-algebra centralizer. One may therefore use a local symplectic gauge slice even at a zero of \(u\), where a configuration-only slice can become singular. Equation (3) shows directly that the displayed normal directions survive that reduction. In the limiting binary chart they are also neutral under its residual U(1).

More precisely, let \(G(X,P)=\sum_I[X_I,P_I]\) be the bosonic momentum map, let \(\mathcal O_*(t)\) be the gauge-orbit tangent, and form the physical linear symplectic space

\[
W_*(t)=\ker dG_{(X_*,P_*)}/\mathcal O_*(t).
\tag{3a}
\]

The absence of a continuous stabilizer makes (3a) a smooth symplectic reduction. The eight-dimensional real space of the four pairs (1) injects into it as a symplectic subspace. The exact linearized flow preserves that subspace by (2); symplecticity then preserves its symplectic orthogonal complement. This proves the direct-sum splitting of the physical linear Hamiltonian flow used in the quantum model below. No further Gauss distribution constraint remains on this reduced tangent space.

This construction is the quantization of the smooth reduced tangent space, not a restriction of the unreduced quadratic operator to an arbitrary chosen distributional constraint. In a local nonlinear gauge slice, second-order Gauss terms determine the corresponding higher correction to gauge momentum. They do not impose an additional linear constraint on (3a). The exact BFSS wavefunction, its Clifford gauge covariance, and higher gauge-slice terms still require a separate semiclassical comparison. At the limiting binary phase point a U(1) stabilizer reappears, but it acts trivially on all four spectator pairs. The operator \(A\otimes I\) used below therefore commutes with that residual constraint; the spectator factor persists in its invariant subspace.

The quadratic ordinary angular momenta between spectator directions need not vanish. The BFSS question includes every rotation type and imposes no such extra constraint. Even if one additionally restricts the spectator oscillator to its SO(4)-invariant radial subspace, the dilation argument below is unchanged.

## Exact hyperbolic reduction

Set

\[
a_H=(H/4)^{1/4},\qquad K=K(1/2),
\qquad
\chi_8=\operatorname{arcosh}\left|\sqrt2\cos\frac{\pi\sqrt{17}}4\right|,
\qquad \lambda_8=\frac{a_H}{K}\chi_8>0.
\tag{4}
\]

The full bosonic calculation proves, for the actual equation (2), an exact symplectic conjugacy

\[
\Phi_8(t,0)=B(t)
\begin{pmatrix}e^{\lambda_8t}&0\\0&e^{-\lambda_8t}\end{pmatrix}
B(0)^{-1},\qquad B(t)-P(t+t_\infty)\longrightarrow0,
\tag{5}
\]

where \(B,B^{-1}\) are bounded and \(P\) is a periodic symplectic matrix. The full child period \(2K/a_H\) can be used. The half-period multipliers are negative, so a half-periodic real Floquet factor must instead be described as antiperiodic.

The proof of (5) uses the exact child time change and an integrable coefficient remainder, not only convergence of \(w\) to a periodic function. It establishes the numerical rate \(\lambda_8=0.4717918662\ldots\,a_H\). The four copies in (2) have the same conjugacy and rate.

Fix \(\hbar>0\). Weyl quantization of (2) gives the selfadjoint time-dependent quadratic Hamiltonian

\[
\widehat H_\perp^{(2)}(t)=\sum_{I=6}^9
\left(-\frac{\hbar^2}{4}\partial_{y_I}^2+
(8w(t)^2+2u(t)^2)y_I^2\right)
\quad\text{on }L^2(\mathbb R^4).
\tag{6}
\]

Its unitary propagator is the metaplectic lift of the fourfold direct sum of (5). After choosing continuous lifts, it has the form, up to a scalar phase,

\[
U_\perp(t,0)=\widehat B_4(t)\,\mathcal D_t\,\widehat B_4(0)^{-1},
\qquad
(\mathcal D_tf)(x)=e^{-2\lambda_8t}f(e^{-\lambda_8t}x).
\tag{7}
\]

The scaling prefactor is for four real coordinates. The corresponding generator is
\(-i\hbar\lambda_8(x\cdot\nabla+2)\). A change of sign of the chosen expanding canonical axis replaces \(t\) by \(-t\); both versions have the same conclusion.

## Local decay without a Gaussian hypothesis

For every \(f,g\in L^2(\mathbb R^4)\),

\[
\langle g,\mathcal D_tf\rangle\longrightarrow0
\qquad(t\longrightarrow\infty).
\tag{8}
\]

For functions supported in fixed annuli away from the origin, this follows from eventual disjointness of their supports under dilation. Such functions are dense in \(L^2\), and the dilation group is unitary, proving (8) for arbitrary vectors. Equivalently, radial logarithmic coordinates turn the dilation group into translation in one real variable, with the angular variable as a spectator.

The asymptotic periodicity in (5) makes \(\{\widehat B_4(t):t\ge0\}\) precompact in the strong operator topology, with strongly precompact adjoints. The two possible metaplectic signs do not affect this statement. If \(C\) is a compact operator, then

\[
\boxed{\quad
\|C U_\perp(t,0)f\|\longrightarrow0
\quad\text{for every }f\in L^2(\mathbb R^4).
\quad}
\tag{9}
\]

To verify (9), take any sequence \(t_j\to\infty\) and a subsequence on which \(\widehat B_4(t_j)\) and its adjoint converge strongly. Compactness implies operator-norm convergence of \(C\widehat B_4(t_j)\), while (8) sends the weakly convergent dilated vector to zero under the limiting compact operator. Every sequence has such a subsequence, giving the full limit.

For a positive compact normal localization observable \(A\), for example a positive quantization of a compact phase-space cutoff, (9) implies

\[
\boxed{\quad
\operatorname{Tr}\bigl(AU_\perp(t,0)\rho U_\perp(t,0)^*\bigr)
\longrightarrow0
\quad}
\tag{10}
\]

for every trace-class positive density matrix \(\rho\). Expand \(\rho\) in its eigenvectors and use dominated convergence. This includes a mixed normal marginal obtained by tracing out any other normal coordinate, slow degree of freedom, or fermion factor.

Equation (10) is a statement about bounded regions of canonical normal phase space. It does not claim pointwise configuration-space dispersion at every phase of the child oscillation: the periodic symplectic factor can focus one configuration coordinate while spreading its conjugate momentum.

## Floquet consequence and Clifford factor

For the exactly periodic \(u=0\) child, choose its full period \(T=2K/a_H\). The monodromy is metaplectically conjugate, up to a scalar phase, to \(\mathcal D_T\). By (8), this unitary has no nonzero square-integrable eigenvector. The same holds for its tensor product with an arbitrary unitary \(V\) on another Hilbert space:

\[
\boxed{\qquad
\sigma_p\bigl(U_\perp(T,0)\otimes V\bigr)=\varnothing.
\qquad}
\tag{11}
\]

Indeed, an eigenvector would have a normal marginal invariant under \(U_\perp(T,0)\). Its expectation of every positive compact \(A\) would remain constant under integer periods, contradicting (10) unless the marginal were zero. Finite-rank projections increasing strongly to the identity then give the contradiction with normalization.

The complete central BFSS Yukawa operator is a finite Hermitian matrix on the color Clifford module for every fixed orbit point. Its transport is unitary and may have nontrivial occupation mixing. A time-dependent gauge frame can add a central finite Clifford connection to it without changing this observation. On the quantization of (3a), the leading quadratic semiclassical model acts on the tensor product of the spectator factor, its symplectic complement, and the Clifford factor. The central Clifford transport commutes with the scalar normal evolution (6). Consequently it cannot remove (9), (10), or (11) on this explicitly specified model. Neither exact supersymmetric cancellation of the large cross-block oscillator energy nor a choice of central fermion polarization produces a square-integrable Floquet normal state around this child orbit in that model.

For the actual survivor the coefficients are asymptotically periodic and (9) still holds, while a literal one-period Floquet operator is no longer the correct object. The result says that the normal marginal cannot have a precompact localized orbit in this exact quadratic model. It makes no assertion about the spectrum of the full nonperiodic propagator.

## Semiclassical order and scope

In a semiclassical family written as

\[
H_\hbar=-\frac{\hbar^2}{2}\Delta+V(X)+\hbar H_F(X),
\]

displace by the classical phase point and set \(\delta X=\sqrt\hbar\,Y\). After the classical phase and linear terms are removed, the leading order is

\[
\hbar\left(\widehat H_{\mathrm{bos},2}(t)+H_F(X_*(t))\right).
\tag{12}
\]

Since the Yukawa matrix is linear in \(X\), its normal variation is exactly

\[
\hbar^{3/2}\,D_XH_F(X_*(t))[Y].
\tag{13}
\]

That term, the bosonic cubic and quartic terms, and the higher-order gauge-slice corrections are absent from the quadratic model. The hyperbolic growth makes a uniform long-time estimate for them difficult. Central Clifford unitarity is therefore not a justification for dropping (13) in the full BFSS operator.

The accepted scalar Gaussian theorem addresses a different Hamiltonian and does not supply this missing full-model comparison. The present obstruction extends the quadratic normal statement to arbitrary square-integrable states and identifies four omitted, exactly physical matrix directions. It neither excludes nonlinear localized BFSS eigenstates nor constructs them. The fixed-rank positive-point-spectrum assertion remains unresolved.

## Provenance

All mathematical premises used here come from this unit or from the displayed derivations. During delegation, one agent initially read `/Users/Reiko/Project/Research/Topic/bfss-matrix-model/research/bfss-finite-mass-point-spectrum/ENTRY.md` because its task message accidentally omitted the intended absolute unit path. That read was limited to the entry file; no mathematical work file was read and no file in that unit was written. Its content was excluded from this calculation, and all subsequent delegated tasks used the absolute intended unit path.
