# SU(3) retained core conormal

Date: 2026-10-23. Batch: 088. The entire physical Dirichlet form space of a fixed ball lies in the exact null space of the retained coherence penalty and every global fast-return column. Its remaining coupling is the genuine compact-core conormal. Consequently the actual interior Dirichlet-to-Neumann map retains its unbounded sequence of poles, with nonzero positive residues and the specified outward-normal sign. This obstructs an unscreened core elimination uniform across those poles; it does not imply physical eigenvalues or a large full outgoing resolvent. These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The global forms, projections and single inverse are those of [global fast return](su3-global-fast-return.md) and [global charge return](su3-global-charge-return.md). The existing physical Cauchy-uniqueness input is recorded in [stationary core spectral response](stationary-core-spectral-response.md); the conormal sign convention agrees with [global matching identity](global-matching-identity.md). The new point is the exact placement of this full physical core inside the current retained principal. No packet construction, child spectral truncation, or new outgoing-inverse criterion is used.

## Exact interior embedding

Keep \(p=1+M\), \(R_0\ge2^{800}p\), \(\gamma=2p\), and all actual row domains. Fix the physical ambient ball and its boundary

\[
\Omega=\{X:\rho(X)<1\},\qquad \Sigma=\partial\Omega.
\tag{1}
\]

The full gauge and finite permutation restrictions, and the full fermion module, are retained. The ambient second-order principal part is \(-\Delta_X/2\). Since \(\overline\Omega\) lies strictly inside the flat core plateau,

\[
\chi_c=1,\qquad \chi_b=\chi_r=\chi_e=0,
\qquad d\chi=0,\qquad \Lambda=0
\tag{2}
\]

on an open neighborhood of \(\overline\Omega\). Also \(P_c=1\) and \(Q_c=0\).

Let \(H_{\Omega,D}\) be the self-adjoint operator of the actual physical Dirichlet Hamiltonian form \(q_{\Omega,D}\). Let \(I_\Omega u\) denote zero extension into the core row, with every other row zero. Its domain is the physical minimal form space of \(\Omega\). Because the boundary trace of \(u\) is zero, the first-order charge of the extension is simply the zero extension of \(S_3u\). Thus \(I_\Omega\) is an isometry into \(P\mathscr H\) and maps the complete Dirichlet form domain into \(P\mathscr V\).

Use the existing notation \(\Pi_\chi=WW^*\), \(G=P\Pi_\chi P\), \(E_\chi=Q\Pi_\chi P\), and

\[
\mathfrak a_{\rm ret}[f]=q_P[f]+\gamma\langle f,(1-G)f\rangle,
\qquad q_P[f]=\|\mathcal D_\chi f\|^2.
\tag{3}
\]

Equations (2) give the exact identities

\[
\boxed{\begin{aligned}
\Pi_\chi I_\Omega&=I_\Omega,\qquad GI_\Omega=I_\Omega,\qquad E_\chi I_\Omega=0,\\
\mathcal D_\chi I_\Omega u&=e_c\,\widetilde{S_3u},\\
\mathfrak a_{\rm ret}[I_\Omega u,I_\Omega v]&=q_{\Omega,D}[u,v].
\end{aligned}}
\tag{4}
\]

Here a tilde means zero extension. The coherence penalty vanishes on this infinite-dimensional physical form space, for every value of \(\gamma\).

The global charge column is defined by

\[
\langle w,b_\chi f\rangle
=\langle\mathcal D_\chi w,\mathcal D_\chi f\rangle,
\qquad w\in Q\mathscr V.
\tag{5}
\]

For \(w\in Q\mathscr V\), its core component is zero. The core component of \(\mathcal D_\chi w\) is also zero throughout the plateau (2), since its possible row mixing is \(\Lambda\). Pairing with the second line of (4) proves

\[
\boxed{b_\chi I_\Omega=0,\qquad
(b_\chi-\gamma E_\chi)I_\Omega=0.}
\tag{6}
\]

These are exact form-column identities on the full interior Dirichlet form space. They are not estimates for a special test family. Core approximation extends them from smooth compact physical functions to that whole form space.

## Every fast return vanishes there

The actual Schur form is

\[
\mathcal S(z)
=\mathfrak a_{\rm ret}-z
-(b_\chi-\gamma E_\chi)^*R_f(z)(b_\chi-\gamma E_\chi).
\tag{7}
\]

For every \(z\) for which the single global fast inverse exists, (6) annihilates the charge return, the pure coherence return, and both charge--coherence cross returns whenever either form argument lies in \(\operatorname{Ran}I_\Omega\). In particular

\[
\boxed{I_\Omega^*\mathcal S(z)I_\Omega
=H_{\Omega,D}-z}
\tag{8}
\]

as closed forms on the interior Dirichlet domain. Every energy derivative of the fast-return term vanishes on the same columns. Moving \(R_0\) farther out or increasing the coherence mass changes neither (4), (6), nor (8), since the fixed ball remains in the same flat plateau.

Equation (8) is a form compression, not a reducing-subspace assertion for the full retained operator. A second-order operator applied to the zero extension generally produces the boundary source derived next. This distinction prevents an artificial compact-core eigenstate from being declared a physical one.

## Genuine boundary source

Use inner products conjugate-linear in the first entry, and the outward normal \(n\) of \(\Omega\). Let

\[
Z_\lambda=\ker(H_{\Omega,D}-\lambda),\qquad
B_\lambda\phi=\tfrac12\partial_n\phi\big|_\Sigma,
\qquad \phi\in Z_\lambda.
\tag{9}
\]

The Dirichlet eigenfunctions are smooth up to the smooth boundary. Let \(\operatorname{tr}_\Sigma\) take the core-row boundary value of an arbitrary retained form test vector, and let \(\operatorname{tr}_\Sigma^*\) denote its form-dual adjoint. Integration by parts with the actual matrix potential gives

\[
\boxed{\mathcal S(z)I_\Omega\phi
=(\lambda-z)I_\Omega\phi
+\operatorname{tr}_\Sigma^*B_\lambda\phi.}
\tag{10}
\]

The sign of the boundary source is positive. Explicitly, the kinetic term in the pairing is

\[
\frac12\int_\Omega\nabla\overline v\cdot\nabla\phi
=-\frac12\int_\Omega\overline v\,\Delta\phi
+\frac12\int_\Sigma\overline v\,\partial_n\phi.
\tag{11}
\]

All other coefficients are multiplication operators on this physical ambient core. Equations (4) and (6) remove the coherence and fast-return terms from this calculation exactly.

At \(z=\lambda\), the sole residual in (10) is therefore the retained surface source. It is a form-dual source, not an \(L^2\) vector and not an omitted complementary source. The source is supported strictly inside the flat core, so its physical lift has no \(Q\) component. No fast reinjection estimate acts on it.

The conormal map in (9) is injective. If both the Dirichlet value and \(B_\lambda\phi\) vanish, zero extension of \(\phi\) solves the polynomial matrix elliptic equation across \(\Sigma\) without a surface source. The physical elliptic Cauchy uniqueness argument then gives \(\phi=0\). This uses the full ambient fermion equation and does not replace the core by a scalar model or a finite angular sum.

## Unscreened core return

The physical Dirichlet operator on the fixed ball has compact resolvent: its coefficients are bounded there, its shifted form is equivalent to the Dirichlet \(H^1\) form, and the physical gauge restriction is a closed reducing restriction. The physical space is infinite-dimensional, so it has an unbounded sequence of positive Dirichlet eigenvalues, each with finite multiplicity.

For \(z\) away from this spectrum, let \(u(z,h)\) solve the actual interior homogeneous equation with boundary value \(h\), and define the outward core map

\[
\mathcal N_\Omega(z)h=\tfrac12\partial_nu(z,h)\big|_\Sigma.
\tag{12}
\]

This is only the bounded-domain Poisson problem. No exterior inverse or outgoing condition is assumed. More generally, if \((H_3-z)u=s_{\rm int}\) in \(\Omega\), put \(a=P_\lambda u\). Green's identity gives the exact pole-coordinate equation

\[
\boxed{(\lambda-z)a+B_\lambda^*h=P_\lambda s_{\rm int}.}
\tag{13}
\]

For \(s_{\rm int}=0\), the coefficient is \(a=(z-\lambda)^{-1}B_\lambda^*h\). Taking its conormal yields, near an isolated Dirichlet level,

\[
\boxed{\mathcal N_\Omega(z)
=\mathcal N_{\Omega,\rm reg}(z)
+\frac{B_\lambda B_\lambda^*}{z-\lambda}.}
\tag{14}
\]

The regular term is holomorphic near \(\lambda\). The positive residue \(B_\lambda B_\lambda^*\) is nonzero and has rank \(\dim Z_\lambda\), by injectivity. In particular a boundary direction \(h\) with \(B_\lambda^*h\ne0\) has the real pole term

\[
\frac{\|B_\lambda^*h\|^2}{E-\lambda},
\tag{15}
\]

which is negative below the level and positive above it. Thus the unscreened map from the physical trace space to its conormal dual cannot be uniformly bounded across the Dirichlet spectrum. For an interior source the same pole contributes \(B_\lambda(\lambda-z)^{-1}P_\lambda s_{\rm int}\), with the source sign fixed by (13). Neither source leg is suppressed by (6).

The ball, its Hamiltonian and its conormals are independent of the exterior onset. For any sufficiently high Dirichlet level one may take a parent window containing it; enlarging \(R_0\) proportionally to that window still leaves exactly the same pole in (14). The small global fast-return norm therefore cannot provide a bound on this unscreened core elimination.

The conclusion concerns the interior return only. Retaining the pole coordinates in (13), or coupling the core to its full exterior value and conormal data, can regularize these poles. The exterior includes the complete binary child spectrum and the original conic domains; none has been removed here. Equations (10) and (14) prove neither a physical positive eigenvalue nor a lower bound for the complete outgoing resolvent. They identify the actual core coupling that the next propagation estimate must control.
