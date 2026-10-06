# Sparse root graph physical slice review

## Disposition

**PASS for the stated partial physical result and conditional heat criterion.** This independent whole-assembly review read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [slice task](../msg/live-graph-slice-task18.md), and final [slice source](sparse-root-graph-slice.md), including all 25 numbered displays and the added slow-gradient estimate. It treats the independently passed coordinate, Gauss, bundle heat, and determinant derivative calculations as inputs and checks their interfaces and the resulting scope. Separate narrow checks covered the gauge/domain interface and the heat normalization and limit hypotheses.

The unconditional result is the quantitative chart, exact full-singlet restriction isometry, intrinsic kinetic floor with fast coefficient one, ordinary local determinant derivative estimates, and actual weighted form/extended trace comparison (19). The response does not identify that weighted trace with the frozen Dirichlet trace or prove the desired finite physical local heat allowance. No frozen source, status file, journal, or commit was changed by this review.

This review promotes the [original independent audit](../msg/live-graph-slice-review18.md), with titles, relative links, and provenance updated. Every mathematical display and scope qualification is unchanged.

## Coordinate and measure interface

Equations (1)–(6) match the accepted [coordinate theorem](../msg/live-graph-slice-coordinate18.md). The reference scale and frequencies are \(r_0,\Omega_0\); the actual diagonal has \(\Omega\), with the uniform lower gap \(r_{\rm a}=(1-\sqrt2\kappa_0)r_0\). The actual Gram cap is bounded by the uniform \(\tau_{\rm a}=(1+4\kappa_0)\tau_0\). These uniform constants, rather than varying pointwise extrema, are used in subsequent integrated estimates. The inverse-cap inclusion and possible reduction of the parameter cap preserve the distinction between reference and actual normal fibers.

The explicit positive cap parameters and omission of conditions on zero-dimensional factors ensure that the parameter domain is nonempty. The weighted-angle coordinate \(q=\Omega_0K\) and the full row/Gram caps are retained. There is no hidden Hilbert–Schmidt cap independent of rank and no upper fast-gap assumption.

The Jacobian in (6) is relative to \(dK\,dB\,dY_D\), with the leading \(\det_{\mathbb R}\Omega_0\) present. The vanishing normalized logarithmic allowance concerns \(J_q/j_P\), not that leading factor. The zero-angle Jacobian (9) instead uses the actual \(j_0(D)=\det_{\mathbb R}\Omega\) and the negative Schur correction \(-C_Y^*C_Y\). The product measure is distinct from induced surface measure, whose additional determinant factor is stated. Neither Jacobian is asserted to be the physical restriction weight \(W\).

Equations (7)–(8) retain the intrinsic normal horizontal derivative. Orthogonality of the slow, normal vertical, and forced longitudinal components gives fast coefficient exactly one at finite angle. Only the slow coefficient is reduced to the uniform constant \(a_0\). This is compatible with unrestricted fast frequencies; a uniform loss of the whole fast oscillator is not introduced.

## Determinant derivative interface

Equation (10) reproduces the passed [Schur derivative check](../msg/live-graph-density-schur-check18.md), including the physical factor \(1/(2N)\), the nonsymmetric inverse permitted by the proof, and the lower half-density allowance \(-H_{\rm loc}/(4N)\). Equation (11) reproduces the passed [slow horizontal check](../msg/live-graph-density-slow-check18.md) after replacing its \(m,\alpha,\eta,r\) by \(d_F,a,\varepsilon_Y,r_{\rm a}\). The forced longitudinal variation, frame derivative, and both inverse-frequency derivatives of the quadratic Schur term are included.

Both estimates concern \(\ell=\log\det V\) at zero orbit angle. The leading factor \(j_0\) is excluded from \(\ell\). The slow result is a first-derivative bound; it is not a slow Hessian estimate. The fast contracted Hessian bound may be used in an orthonormal eigenbasis of the positive surviving matrix \(v=I-\lambda\Omega^{-1}\), since that matrix is independent of the fast coordinate and \(0<v\le I\). The response keeps finite-angle averaging, localization, and Haar-normalization derivatives outside these proved estimates.

## Gauss and physical domain interface

Equations (12)–(16) match the [Gauss and measure theorem](../msg/live-graph-slice-gauss18.md). All original Gauss generators, the orbital Clifford connection, finite orbit-return conditions, and stabilizer constraints survive. The Maurer–Cartan form is not confined to \(F\); no slow graph subgroup or rootwise singlet quotient is used.

The full-group Haar saturation produces a bounded, nonempty invariant open set \(\mathcal O\), and the invariant adjoint Fock vacuum supplies nonzero compactly supported physical states there. The exact weight is

\[
W(p)=\frac{\int\eta(\Phi(K,p))j(K,p)\,dK}{\bar\eta(X(p))}.
\]

The norm identity is an isometry onto a closed constrained subspace, extended by equivariant disintegration for rough states. It is not a codimension trace of arbitrary \(L^2\) functions. Redistributing the invariant density by \(\eta/\bar\eta\) introduces no wavefunction cutoff and hence no IMS term by itself.

Equations (17)–(19) correctly combine invariant kinetic-density averaging with intrinsic gradient projection and the exact full multiplication potential. The orbital spin action remains in a discarded nonnegative complementary gradient component; no estimate of its full-Fock operator norm is needed. The comparison domain is the maximal weighted weak-Sobolev domain, with no artificial Dirichlet condition at a chart cutoff. Smooth positive local weight, locally smooth spanning derivative fields, and bounded multiplication potential give the stated closed semibounded comparison form. Its domain contains the isometric image of the physical invariant Dirichlet form domain.

Constraint relaxation therefore gives the extended positive trace bound even if the comparator does not preserve the physical image. The right side has not been proved finite. Equation (20) gives the correct positive Laplacian sign in the fast half-density potential on the compact smooth core. The response explicitly preserves the further domain inclusion needed to replace this maximal weighted form by a flat Dirichlet fiber sum, and it does not treat the coherent graph differential inequality as a pointwise potential bound.

## Bundle and heat normalization interface

Equations (21)–(22) invoke the accepted [bundle theorem](../msg/live-graph-slice-bundle-heat18.md) with its actual closed metric-unitary connection, uniformly semibounded measurable fiber family, zero-extended capped semigroups, and sum form on the closure of its intersection domain. Infinite-dimensional fibers and caps not preserved by normal transport are covered by that theorem. No positive fermionic path weight or derivative of a frozen oscillator/Clifford eigenbasis is assumed. The scalar kernel diagonal has the semigroup-diagonal meaning specified by the source.

The reference base heat bound uses the Dirichlet/Friedrichs realization, now explicit in (22) and the criterion following (23). In the physical traceless Cartan metric, the coefficient \(28\) and the nonnegative half-density potential agree with the source. The controlled quantity is \(j_0(B)k_t(B,B)\); a separate large orbit-density factor is not added to the base integral.

Equation (23) remains a conditional physical form inclusion. It requires the exact transported interaction, connection, density, and zero-extended Dirichlet sum domain. The original inverse-frequency penalty appears once inside \(\mathscr K_{B,\lambda}\), and the base regulator retains coefficient one. With \(\alpha,\kappa,\beta,m>0\), all frozen positivity hypotheses, uniform frozen constants, and the optional slow-edge gap hypothesis used to define \(\mathcal S\), equation (24) has the correct normalization:

\[
\left(\frac{N}{2\pi\alpha\kappa\beta}\right)^{9d_S/2}
\int_{\mathbb R^{9d_S}}e^{-\beta Nm^2|B|^2/2}\,dB
=(\alpha\kappa\beta^2m^2)^{-9d_S/2}.
\]

Thus \(N\) cancels exactly; the regulator is not inadvertently scaled by \(\alpha\). The scalar loss is \(e^{\beta\mathcal R_N}\), while frozen losses and occupations use inverse temperature \(\alpha\beta\). The complete slow Clifford multiplicity is \(2^{8d_S}\), and the fast occupation exponent is \(8d_F=16f\), with \(f\) the number of unordered fast pairs. No fermion is removed with the longitudinal bosonic coordinate.

## Density budget and limit boundary

Equation (25) uses the scalar derivative of the actual transported horizontal connection, including its affine translation lift when present. It does not silently replace that derivative by the unshifted normal derivative. The vertical integration-by-parts term has coefficient \(1/(4N)\); its gradient-square companion is nonnegative. The horizontal Young loss has coefficient \(a_0(\delta^{-1}-1)/(8N)\), retaining \(\kappa=a_0(1-\delta)\). Contracted \(O(N^3/r^2)\) bounds yield normalized losses \(O(r^{-2})\) for fixed \(\delta\), or \(O(r^{-1})\) for \(\delta=r^{-1}\), as stated. No conclusion is drawn for an arbitrarily faster vanishing \(\delta\).

The asymptotic paragraph now requires \(\alpha,\kappa\) to stay in fixed positive compact ranges uniformly in \(N,r\). Together with bounded graph/amplitude parameters, fixed positive \(\beta,m\), and the frozen large-gap choice, this supports the stated slow/base logarithmic scale and subsequent fast suppression. The order is \(N\to\infty\) at fixed \(r\), followed by large \(r\); it does not interchange either step with mass removal. The unknown physical remainder \(\mathcal R_N\) has not acquired a proved vanishing normalized bound merely from the frozen estimate.

The final boundary is accurate: control of the genuine Haar/localization density, transport of the coherent retained operator, and the associated closed-form domain inclusion remain open. The local result supplies no global cover, graph-label entropy estimate, mass-removal limit, physical pressure theorem, or prescribed low-temperature coefficient.
