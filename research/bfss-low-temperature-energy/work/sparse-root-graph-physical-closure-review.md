# Physical axial heat and graph closure review

## Disposition

**PASS.** This independent canonical review read the complete [source](sparse-root-graph-physical-closure.md), all 27 numbered equations, its three companion summaries, the complete [axial example](../msg/live-graph-closure-example18.md), and the final [example review](../msg/live-graph-closure-example-review18.md). The [entry](../ENTRY.md), [problem](../input/problem.md), and [physical closure task](../msg/live-graph-physical-closure-task18.md) fix the objective and normalization.

The axial proof has an existing complete independent pass. This review performed a full canonical readback, independently checked the assembly and normalization, and compared every raw display against that reviewed proof. A separate narrow check rederived the regulator factors in (25)–(27). The companion checks below use their independently reviewed results at their stated scope.

Equations (1) and (27) are finite bounds for the actual physical singlet Dirichlet trace on the explicit axial invariant family and its increasing exhaustion. The generic graph companions supply separate density, domain, and coherent-form results; their combination is not asserted to prove a general finite graph heat theorem. Only this new canonical review was created. The main proof and previously completed canonical files were not edited.

## Axial display audit

| Display | Checked content |
| --- | --- |
| (1) | The scalar allowance, Cartan Clifford factor, base oscillator factor, and complete fast occupation exponent agree with the closed-form and heat derivation below. The positive regulator has no additive subtraction. |
| (2)–(5) | The trace constraints, dimensions, whole Gram cap, nonempty domain, and actual \(SU(N)/T\) associated bundle are consistent. Ordering the simple eigenvalues removes Weyl multiplicity; residual torus conditions include every stabilizer. |
| (6)–(10) | The concrete smooth localizer, full Haar average, physical Weyl constant, finite-angle numerator, and exact weight use the same normalized flag measure. Both cutoff factors cancel before any derivative estimate. |
| (11)–(13) | Orthogonal projection onto the fixed linear axial slice retains coefficient one in every displayed direction. Vandermonde harmonicity holds in the physical traceless Cartan metric and makes the complete half-density potential zero. |
| (14)–(17) | The retained direction-one bosonic squares have the physical factor \(N/2\). The full \(F(Y)\) Clifford norm is bounded, while \(F(D)\) is retained. The physical comparator follows directly from the original Hamiltonian. |
| (18)–(20) | Root frequencies, bosonic and fermionic zero-point energies, the vacuum mismatch, Cartan multiplicity, and oscillator/fermion occupation powers have the stated normalization. The fast Dirichlet cap is extended only after the form comparison. |
| (21) | The shift is \(\mathcal R_N=\mathcal E_D+16\sqrt2(N^2-1)\tau\). Its nonnegative right side gives the actual physical core-to-closed-sum inclusion by applying the estimate to differences. |
| (22)–(23) | Constraint relaxation follows the physical isometry and form inclusion. The bundle theorem uses the actual base oscillator and the uniformly shifted fiber. Its base frequency is \(m\), and only the scalar base integral is enlarged to the complete space. |
| (24) | The scalar allowance divided by \(N^2\) tends to zero uniformly in rank for fixed \(b,L\) as \(r\) grows. This does not estimate a global localization cover. |
| (25)–(27) | The separation variance, original mass lower bound, half-regulator exponential, and remaining oscillator frequency \(m/\sqrt2\) are correct. The additional bound is combined with (1) by taking their minimum. |

## Measure and physical domain

The axial slice has \(9(N-1)\) base coordinates and \(8N(N-1)\) real fast coordinates. Its whole Gram cap implies \(|Y|_{\rm HS}^2<N\tau^2\) without a stronger rank-independent Hilbert–Schmidt restriction. The explicit configuration with adjacent gaps \(2r\) proves nonemptiness at the stated finite cutoff \(M\).

Every return between ordered axial representatives lies in the actual diagonal torus. Restriction therefore gives the full physical singlet isometry before any orbital kinetic contribution is discarded. No unpenalized angular Hilbert-space factor remains in the heat comparator.

The Weyl constant is
\[
\mathfrak c_N=\frac{(2\pi)^{N(N-1)/2}}{\prod_{j=1}^{N-1}j!}.
\]
It is part of the unitary normalization, not an extra trace multiplicity. The harmonicity argument uses the translation-invariant Vandermonde and the minimum degree of a nonzero alternating polynomial; removing the center direction leaves the same Laplacian identity. Thus \(u=\sqrt{\mathfrak c_N}Pf\) has exactly the flat kinetic form on the compact physical image.

A compact physical core has compact slice support inside the true axial product domain. The initial zero extension is consequently Dirichlet. At finite \(M,N\), all multiplication coefficients are bounded; the nonnegative sum estimate (21) passes this inclusion to the physical form closure. This is a proved image inclusion, not a replacement of a maximal weighted domain by an artificial Dirichlet domain.

The increasing-domain step also passes. Every compact core support in \(\mathcal O_\infty\) belongs to some \(\mathcal O_M\). Strong convergence of the zero-extended Dirichlet semigroups and lower semicontinuity of the positive trace preserve the common finite bound. No pointwise positivity of a fermionic kernel is needed.

## Interaction and heat normalization

The Gram-cap commutator column has norm at most \(2\tau\), and the row of eight gamma matrices has norm \(\sqrt8\). The complete \(16(N^2-1)\)-dimensional Majorana coefficient space then gives
\[
\|F(Y)\|\le16\sqrt2(N^2-1)\tau.
\]
This is a bound on the full Clifford operator. All Cartan and off-diagonal fermions remain present.

Each unordered root contributes sixteen real bosonic modes of frequency \(e_{ij}\), with ground energy \(8e_{ij}\), and sixteen complex fermionic modes of energy \(\omega_{ij}\), with ground energy \(-8\omega_{ij}\). The vacuum mismatch satisfies
\[
8\sum_{i<j}(\omega_{ij}-e_{ij})
\le\frac4r\sum_{i<j}|b_i-b_j|^2
=\frac{4N}{r}\sum_i|b_i|^2
\le\frac{4N^2b^2}{r}.
\]
The complete fast exponent is therefore \(16\binom N2=8N(N-1)\), and the Cartan factor is \(2^{8(N-1)}\).

The fiber shift \(\mathcal E_D\) is counted once: applying the bundle theorem to \(h_D+\mathcal E_D\) removes that shift from its fiber trace and leaves the total prefactor \(e^{\beta\mathcal R_N}\). The base kinetic coefficient \(1/(2N)\) and potential \(Nm^2|D|^2/2\) give frequency \(m\), yielding the exact hyperbolic-sine factor in (23). Enlarging this scalar integral does not extend the gapped fiber family to inadmissible backgrounds. Fixed-parameter diagonalization is used only to calculate its trace.

## Regulator boundary

For ordered traceless axial eigenvalues,
\[
\sum_i\lambda_i^2
=\frac1N\sum_{i<j}(\lambda_j-\lambda_i)^2,\qquad
\sum_{i<j}(j-i)^2=\frac{N^2(N^2-1)}{12}.
\]
Adjacent separation therefore gives (25). Multiplication by \(Nm^2/2\) gives denominator \(24\) in (26). Reserving half of the base regulator gives denominator \(48\) in the negative exponential of (27), while its other half leaves oscillator frequency \(m/\sqrt2\).

Both heat estimates remain valid on the exhaustion. Neither is claimed to dominate the other for all parameters. The fixed-\(m,r\) mass cost is of order \(N^4\), so the all-separated axial family lies outside the scale of a putative planar thermal cover. Its vanishing normalized local allowance neither removes this regulator cost nor justifies changing the prescribed order of limits.

## Companion scope audit

The [moving-normal density construction](../msg/live-graph-closure-density18.md), [associated-bundle proof](../msg/live-graph-closure-angle18.md), and [independent Haar calculation](../msg/live-graph-closure-haar18.md) establish the stated result on a separate small empty-graph tube. Their actual weight is \(C_Nj_0\det V\). The stronger Hilbert–Schmidt cap, exact full-group cancellation, actual Dirichlet image, normal kinetic coefficient one, base coefficient \(a_*/2\), and allowance \(20N^2/R^2\) are faithfully summarized. These facts do not identify its moving normal fiber with the axial fiber or establish its finite interacting heat trace. The regulator statement now explicitly uses the first-matrix eigenvalue gap \(g_{\rm ax}=r-2(s+\tau)>0\) supplied by Weyl's bound. It is correctly distinguished from the nine-vector root-gap lower bound \(R\).

The [normalized IMS lemma](../msg/live-graph-normalized-ims18.md), [domain synthesis](../msg/live-graph-closure-domain18.md), [domain check](../msg/live-graph-closure-domain-check18.md), and [complete domain review](../msg/live-graph-closure-domain-review18.md) justify the generic threshold summary. The actual physical image lies in the closed zero-extended moving-cap kinetic sum domain, with fast coefficient one. Its allowance \((C_1^2/\delta+\Lambda_j)/(2N)\) includes the full Haar normalization and the finite-angle Jacobian. Compactness proves finiteness at fixed rank, not useful rank or gap scaling. The threshold parameter is distinct from the density companion's Young parameter. A coherent differential-form comparison is not inferred from this kinetic inclusion.

The [Gauss completion](../msg/live-graph-closure-gauss18.md) and its [independent check](../msg/live-graph-closure-gauss-check18.md) justify the third summary. The inverse is \(V^{-*}\), all coefficients stay left of momenta, and the slow and normal orbital terms remain. The exact full-Fock Casimir gives the stated charge-only kinetic scale under uniform inverse control. It does not bound the entire Clifford-contracted differential correction. The actual closed coherent graph inequality uses the complete transported first-order column, preserves the original mass, and retains all density and affine-translation terms. Its output need not preserve the constrained physical image; the larger maximal weighted graph trace is only an extended positive trace.

The source correctly keeps these companion interfaces separate from the finite axial theorem. A general sparse-graph heat comparison still needs a common justified domain, control of the complete reduced graph column and its cross terms, and a useful rank-uniform allowance. No global cover, graph entropy bound, mass-removal theorem, full-sequence thermal limit, or low-temperature coefficient is concluded.

## Validation

All 31 raw display blocks in the canonical source are byte-identical to the reviewed axial example, and its numbered tags are exactly \(1,\ldots,27\). The added companion section contains scope summaries and links rather than altered axial equations. Local links and raw source hygiene were checked, including the distinction between literal LaTeX escapes and control bytes.
