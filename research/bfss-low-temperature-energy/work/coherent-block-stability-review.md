# Coherent block stability review

This is the independent full-file audit of [coherent block stability](coherent-block-stability.md) by `/root/relative_heat_control/relative_window`. The complete source, [entry](../ENTRY.md), [problem](../input/problem.md), [block-normal nonlinear completion](block-normal-completion.md), and [block normal quadratic comparison](block-normal-quadratic.md) were read. The full-space positivity statement was checked against the traced supercharge calculation in [operator review](operator-review.md#clifford-check).

**Result: pass.** Equations (1)–(18), the normal trivialization, the complete fermion factors, the infinite-fiber approximation, the unrestricted two-block corollary, and the stated domain and physical scope are consistent. The final additions spelling out the polar angle bound and the two-block corollary were read and checked. No mathematical correction to the source is requested. The theorem concerns its prescribed canonical joint model; it does not identify that model with the physical BFSS horizontal operator.

## Normal identification and gap

For a block pair, write the column operator as \(R=R_0+E\), where \(R_0v=(c_s-c_t)v\), \(\omega=|c_s-c_t|\ge2g\), and \(\|E\|\le6a\). Thus \(R\) has lower singular value at least \(\omega-6a>0\).

The source's explicit polar angle bound is correct. Let \(P\) project onto \(\ker R^*\), and let \(\mathcal S_0=\ker R_0^*\). For \(y\in\mathcal S_0\),

\[
\|(1-P)y\|
=\|R(R^*R)^{-1}E^*y\|
\le\frac{6a}{\omega-6a}\|y\|
\le\frac3{29}\|y\|.
\]

Therefore \(P|_{\mathcal S_0}\) is injective and, by equal dimensions, is an isomorphism onto \(\ker R^*\). Its polar normalization is a smooth orthogonal identification. The same estimate holds on the closed internal amplitude domain. No comparison of the largest and smallest center frequencies is needed.

For a unit center direction \(\nu\), the perturbation of \(D_\nu\) has norm at most \(6a\). Hence \(D_\nu\ge(2g-6a)1\), and the operator Cauchy–Schwarz inequality gives \(\sum_ID_I^2\ge D_\nu^2\). Each curvature entry has norm at most \(4a^2\). The block Schur bound then gives \(\|E_{IJ}\|_{\mathrm{matrix}}\le32a^2\le g^2/4\). This verifies the nonlinear source's hypotheses and the boson frequency lower bound \(g/\sqrt2\).

The cross Dirac perturbation has norm at most \(\sum_I\|D_I-(c_{s,I}-c_{t,I})1\|\le18a\). Its unperturbed positive and negative eigenvalues have absolute value \(\omega\), so every cross-fermion excitation frequency is at least \(2g-18a>g\). This argument allows its spectral projections and vacuum to vary with the internal matrices.

## Internal coefficient and constant

The nonlinear source gives scalar cost \(1032d/(g/\sqrt2)^2=2064d/g^2\). Its curvature sum equals

\[
\sum_s(N-n_s)\sum_{I<J}\|[A_{s,I},A_{s,J}]\|_{\rm HS}^2
\le2V_{\rm int},
\]

because every block commutator is tracefree. Thus its quartic loss is exactly bounded by \(\varepsilon V_{\rm int}\), with \(\varepsilon=2(1+2\sqrt2)/g^3\).

The traced supercharge identity is valid on the full internal compact core, before Gauss projection. Replacing the standard rank coupling by the common ambient coupling \(1/N\) preserves that identity: its kinetic and potential supercharge coefficients are \(N^{-1/2}\) and \(N^{1/2}\), respectively. Dirichlet closure and a nonnegative scalar mass preserve positivity.

For one spatial matrix in a rank-\(n\) block, the fermionic norm is \(8\sum_{u<v}|\lambda_u-\lambda_v|\). The amplitude bound therefore gives \(8n(n-1)a\le8(n^2-1)a\). Summing nine spatial directions proves \(\|F_{\rm int}\|\le72d_{\rm int}a\).

The identity

\[
H_{{\rm int},m}-\varepsilon V_{\rm int}
=(1-\varepsilon)H_{{\rm int},m}
+\varepsilon(T_A+M_A+F_{\rm int})
\]

then gives the stated form comparison on every internal state, including charged sectors and states entangled with the fast variables. The added scalar cost is

\[
72\varepsilon d_{\rm int}a
=\frac92(1+2\sqrt2)\frac{d_{\rm int}}{g^2}.
\]

Since \(d_{\rm int}\le d\) and \(2064+\tfrac92(1+2\sqrt2)<2082\), the coefficient in source equation (8) is valid. The assumption \(g^3\ge4(1+2\sqrt2)\) gives \(\theta=1-\varepsilon\ge1/2\).

## Fast trace factor

The fixed color decomposition splits the Clifford space into internal, cross, and relative factors. The full normal Yukawa term can mix them in the original model; its all-state form estimate is applied before factorizing the comparison. In that comparison, \(\mathcal B(A)=(5/16)N_b(A)+F_{\rm exc}(A)\) acts trivially on internal fermions.

There are \(16Q\) real bosonic modes and \(16Q\) complex cross-fermion modes. The relative factor has dimension \(256^{K-1}\). The bosonic comparison frequencies are at least \(5g/(16\sqrt2)\), while the fermionic frequencies are at least \(g\). Consequently each boson–fermion factor is bounded by \(\coth(5\beta g/(32\sqrt2))\), proving the source's exponent \(16Q\) and multiplicity. No vacuum projection or hidden internal multiplicity occurs.

## Dirichlet enlargement and compression

The internal domain is bounded, as is the normal cone at each fixed rank. In the chosen normal coordinates, the original joint domain is open and its compact-core potentials are bounded on its closure for each fixed center configuration. Its Friedrichs realization is therefore well-defined.

The source first applies its form comparison on this joint Dirichlet domain, extends compactly supported states by zero, and enlarges the comparison domain to the complete fixed fast-coordinate space. This order is necessary: a Hermite projection would not generally preserve the original moving normal cone. Zero extension of the Dirichlet core is admissible even though the cone boundary depends on the internal variables.

After enlargement, the fixed Hermite projections \(P_j\) are independent of the base point and commute with the canonical internal derivatives. For fixed centers, the normal oscillator frequencies are bounded above on the bounded internal domain and bounded below by \(g/\sqrt2\). The fast form is therefore uniformly equivalent, up to a bounded scalar shift, to one fixed isotropic oscillator form. The full comparison form is equivalent to the sum of the internal Dirichlet Sobolev form and that oscillator form.

Hermite truncation converges in this fast form norm and in the internal Sobolev norm. Compact cutoffs in the fast radius return the approximants to the defining compact core. Hence the increasing finite-Hermite subspaces exhaust the comparison form. A moving frequency eigenbasis is never differentiated or used as the truncation basis.

For each finite compression, the matrix \(\mathcal B_j(A)=P_j\mathcal B(A)P_j\) is bounded on the base domain. Fiber min–max gives

\[
\operatorname{tr}_{\rm fast}e^{-\beta\mathcal B_j(A)}
\le\operatorname{Tr}_{\rm fast}e^{-\beta\mathcal B(A)}
\le C_{\beta,g}.
\]

This is a trace comparison, not an operator-monotonicity claim for the exponential.

## Golden–Thompson passage

The finite-fast-space Golden–Thompson step uses a trace-class internal heat operator and a bounded matrix-valued multiplication perturbation. Its standard bounded-perturbation form is sufficient. It can also be obtained from finite internal-energy compressions: finite-dimensional Golden–Thompson applies there; boundedness of the perturbation and convergence of the internal spectral projections give the required limit against the trace-class internal heat operator.

The partial trace over the finite fast space is particularly important. Because the fast comparison acts trivially on internal fermions,

\[
\operatorname{Tr}_{\rm fast}e^{-\beta\mathcal B_j(A)}
=f_j(A)1_{\mathcal F_{\rm int}},
\qquad 0\le f_j(A)\le C_{\beta,g}.
\]

Thus the Golden–Thompson right side is bounded by \(C_{\beta,g}\operatorname{Tr}e^{-\theta\beta H_{{\rm int},m}}\). This preserves the entire internal matrix heat operator; no entrywise positivity or scalar replacement of its fermion potential is required.

Form exhaustion gives strong convergence of the compressed heat semigroups, embedded as zero on the orthogonal complements. Lower semicontinuity of the trace for positive operators passes the uniform finite-compression bound to the infinite fast fiber. Finally, Dirichlet min–max and the original form comparison supply the factor \(e^{2082\beta d/g^2}\).

The internal Hamiltonian is a sum of independent block operators on a product domain, with ambient coupling \(1/N\) in every block. Its ordinary trace therefore factors exactly into the product stated in source equation (9). Rank-one blocks contribute one. Bounded Dirichlet domains give finite internal traces even at zero mass.

## Two-block corollary

For two blocks, the cubic pairing vanishes because the linear curvature term is cross block while \(Q(Y)\) is block diagonal. The complete normal quartic is nonnegative. Equation (12) of [block normal quadratic comparison](block-normal-quadratic.md#complete-two-block-normal-fiber) therefore holds on the entire normal space and gives

\[
H_{\rm fib}(A)
\ge\tfrac12N_b(A)+F_{\rm exc}(A)
-\varepsilon V_{\rm int}(A)-\frac{480d}{g^2}.
\]

The same internal coefficient repair adds at most \(\tfrac92c_*d_{\rm int}/g^2\). Since \(480+\tfrac92c_*<498\), the source's new scalar coefficient is valid. The retained bosonic frequencies are now at least \(g/(2\sqrt2)\); together with the fermion gap and the single relative Clifford factor, they give

\[
256\,\coth\!\left(\frac{\beta g}{4\sqrt2}\right)^{16n_1n_2}.
\]

This proves the constants and multiplicities in equation (18), with the same \(\theta\) and the same ordinary internal traces.

Removing the normal-amplitude cutoff is legitimate for this canonical two-block model. Uniform positive quadratic confinement absorbs the linear normal Yukawa potential into a bounded scalar shift, and the remaining normal quartic is nonnegative. Thus the unrestricted compact core has a semibounded Friedrichs closure. The established lower form comparison extends to that closure. The heat argument compresses only the quadratic comparison operator; it does not approximate the original quartic operator by Hermite truncation or discard a negative quartic term. No injectivity of a physical tube is needed to define the stated canonical model, and none is inferred.

## Scope

The resulting bound is an all-state form and ordinary heat-trace theorem for the specified joint model with canonical internal derivatives in a chosen normal trivialization. Its constants are uniform in the rank and center-frequency ratios. It does not bound the actual BFSS collision-tube trace until the physical horizontal connection, metric, and Jacobian are compared with this canonical internal kinetic form without an uncompensated kinetic loss. The source states this limitation explicitly and does not claim any of the required global or rank-first limits.
