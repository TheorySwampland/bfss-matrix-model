# Scalar logarithmic localization review

The [scalar logarithmic localization](scalar-logarithmic-localization.md) passes an independent audit of all twenty equations. The logarithmic cutoff proof transfers to the exact scalar minimum and the exact soft potential after their established stability shifts. It preserves the physical mass and every kinetic and quartic coefficient. The resulting allowance is \(O(N^{-1})\), and the bulk comparison includes the required soft entropy offset. The remaining valley heat trace is not estimated.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [review](scalar-fermion-heat-reduction-review.md), [logarithmic valley localization](logarithmic-valley-localization.md), and its [review](logarithmic-valley-localization-review.md) were read. The normalization and statement of the [bosonic heat theorem](bosonic-heat-bound.md#statement) were also checked directly. A separate algebra audit verified the heat prefactors and soft-parameter comparison.

## Scalar input and partition

Source (1)–(2) use the exact scalar operators on scalar bosonic singlets. The finite-dimensional fermion trace only defines a multiplication potential; it does not add a fermion tensor factor to the scalar Hilbert space. Its elementary bounds are

\[
\epsilon_F-c_bd\le v_b\le\epsilon_F,
\qquad c_b=\frac{8\log2}{b}.
\tag{1}
\]

Together with the established \(\epsilon_F\ge-aR\) and \(\mathcal H_{\min,\mu}\ge-C_*d\), these give both \(v_b\ge-aR-c_bd\) and \(\mathcal A_{b,\mu}\ge-(C_*+c_b)d\). These are valid at zero mass and on invariant Dirichlet restrictions. The difference in (1) is bounded multiplication, so the minimum and soft operators have the same closed form domain at each fixed \(b>0\), including their Dirichlet domains. No stability assertion for the lower inertia relaxation follows.

Source (3)–(5) reproduce the earlier invariant logarithmic partition and its constants. The renamed threshold \(\zeta_N\) avoids confusing its configuration dependence with the new heat time \(t_N\). The gradient estimate still includes the derivative of this moving threshold. The strict support margins place each cutoff inside its enlarged open domain. Neither the partition nor its constants depends on mass or the soft parameter.

In particular, the coefficient \(\varepsilon_N=2/(8Nd-1)\), the radial shell cost \(A_N\), and the final constant \(C_N\) are unchanged. The orders \(\varepsilon_N=O(N^{-3})\) and \(C_N=O(N^{-2})\) are correct.

## Shifted iteration

The condition \(k\ge c\) in source (6) is essential and is satisfied in both applications. For a compact vector supported in \(R\le R_{\max}\), it gives

\[
E_0(f)\le q_{\mathcal Q_\mu}[f]+(aR_{\max}+cd)\|f\|^2
\le q'[f]+aR_{\max}\|f\|^2.
\tag{2}
\]

On the support of \(g_j\), the pointwise bound \(V\ge2a\rho\ge2aR\) gives

\[
V+U+kd\ge V-aR+(k-c)d\ge\frac V2.
\tag{3}
\]

Thus \(E_j\le2q'[g_jf]\). The complementary localized vector has nonnegative shifted energy. The constant shift has no IMS error because \(g_j^2+h_j^2=1\), so the two-cutoff IMS identity and the gradient estimate give

\[
E_j(f)\le2q'[f]+\lambda E_{j-1}(f).
\tag{4}
\]

At \(j=1\), the preceding expectation is exactly \(E_0\). At \(j\ge2\), the current transition begins where the preceding cutoff has reached one. This verifies the nesting used in source (10). Iterating (4) and inserting (2) produces the coefficient

\[
2\frac{1-\lambda^j}{1-\lambda}+\lambda^j
=\frac2{1-\lambda}-\frac{1+\lambda}{1-\lambda}\lambda^j
\le\frac2{1-\lambda}
\tag{5}
\]

in front of \(q'[f]\). Its simplification uses \(q'\ge0\), not positivity of the original unshifted scalar form.

The radial shell partition is the same one already audited for the physical operator. Its IMS cost remains \(A_N\), since a constant shift cancels from that identity as well. The shell choice obeys \(\lambda^{j_s}\sqrt N\,2^{s+1}\le4\sqrt N\lambda^3\), and the corresponding \(g_{j_s}\) is one throughout the final transition on that shell. Summing gives the first line of source (11). Multiplication by \(2\eta\) and addition of \(D_N\|f\|^2\) yield

\[
\|W_N^{1/2}f\|^2
\le\frac{4\eta}{1-\lambda}q'[f]
+\left(\frac{4\eta}{1-\lambda}A_N+8\eta a\sqrt N\lambda^3+D_N\right)\|f\|^2.
\tag{6}
\]

This is precisely source (11), with the old \(\varepsilon_N,C_N\). Substitution of \(q'=q_{\mathcal Q_\mu}+kd\|\cdot\|^2\) proves source (7), including the sign and size of the added \(\varepsilon_Nkd\) allowance.

## Closed form and heat trace

The extension from the compact scalar singlet core is valid. The scalar differential operators are locally bounded-potential semibounded operators, and their Friedrichs closures define the forms. The positive-mass core can also be recovered from the massless form by radial cutoff and then compact-core approximation, since the mass is bounded on each compact support.

Applying (6) to differences of core approximants bounds multiplication by \(W_N^{1/2}\) in the shifted form norm. Closedness of that multiplication operator identifies its limit with the actual product. This does not require separate kinetic, quartic, and absolute negative-potential integrability for arbitrary zero-mass form vectors.

On any fixed compact support, the strict scalar margins give a positive Euclidean distance from the relevant domain complement. Each localized smooth vector is therefore in the corresponding Dirichlet core. The nonnegative shifted local forms and the IMS estimate extend the localization map \(Jf=(\chi_{\mathrm v}f,\chi_{\mathrm b}f)\) to their closed direct sum. Its \(L^2\) isometry follows from the squared partition identity; surjectivity is neither assumed nor needed.

Let \(E_j\) be the full unshifted eigenvalues and \(\mu_j\) the eigenvalues of the full local direct sum. The form comparison gives

\[
\mu_j\le(1+\varepsilon_N)E_j+B_{N,k},
\qquad B_{N,k}=C_N+\varepsilon_Nkd.
\tag{7}
\]

Rearranging (7) and exponentiating the scalar eigenvalues gives exactly source (12), at \(t_N=t/(1+\varepsilon_N)\) and with prefactor \(e^{t_NB_{N,k}}\). Negative eigenvalues do not change this argument. Operator monotonicity of the exponential is not used.

At positive mass, the lower pointwise bound \(U\ge-aR-cd\) and the confining mass give an oscillator comparison, hence compact resolvent and finite traces. At zero mass, if the local direct-sum trace is finite, its shifted form embedding is compact; continuity of \(J\) and its \(L^2\) isometry imply compactness of the full shifted form embedding. The same eigenvalue argument then applies. If the right side is infinite, the extended-real inequality is automatic. Thus no massless trace finiteness is assumed in source (12).

## Minimum and bulk

Source (13) applies the lemma with \(c=0\) and \(k=C_*\), giving exactly \(B_N^{\min}=C_N+\varepsilon_NC_*d\). Since \(\varepsilon_Nd=O(N^{-1})\), the stated mass-independent order \(B_N^{\min}=O(N^{-1})\) is correct.

The bulk domain satisfies \(u>\zeta_N-\Delta>2\). Hence its minimum-potential operator dominates \(T^D+V/2\), after dropping the nonnegative regulator. Enlarging the scalar Dirichlet domain and forgetting scalar singlet invariance can only increase the comparison trace. Quartic dilation makes \(T+V/2\) unitarily equivalent to \(2^{-1/3}(T+V)\). The bosonic theorem therefore gives exactly \(\mathfrak B_N(s)\) in source (14), including the exponent \(\kappa_N=27(N^2+N-2)/4\).

All Hilbert spaces in this bulk comparison are scalar, so there is no fermion multiplicity. Its finite bound also proves zero-mass bulk heat finiteness. The valley term remains uncontrolled.

## Soft parameter and entropy

Source (15) uses \(k_b=C_*+c_b\), keeping the soft parameter \(b\) fixed while the heat time changes. Its localization allowance is exactly \(C_N+\varepsilon_N(C_*+c_b)d\). On the bulk, the remaining scalar lower comparison is

\[
\mathcal A_{b,\mu}^{\mathrm b,D}\ge T^D+\frac V2-c_bd,
\qquad
Z_{b,\mu}^{\mathrm b,D}(s)\le e^{sc_bd}\mathfrak B_N(s).
\tag{8}
\]

The entropy factor in (8) is necessary even though the operator is scalar. It arises from its potential and is not an additional fermion-space dimension.

The entropy derivative in source (16) has the correct positive sign. Integrating its bounds gives source (17), including a bounded potential difference and equality of the form domains at distinct fixed parameters. At \(b=\beta\) and \(b'=\beta_N\), the upper potential difference is \(\varepsilon_Nc_\beta d\), which yields both heat inequalities in source (18). If a zero-mass trace is finite, bounded form difference supplies the compactness needed for the same min–max argument; otherwise the inequalities are interpreted in the extended sense.

Source (19) changes the valley parameter to \(\beta_N\) only after localization at \(b=\beta\). The bulk remains estimated at the original frozen parameter, so its entropy factor is \(e^{\beta_Nc_\beta d}\). In combination with the outside prefactor, this gives the exact identity

\[
e^{\beta_NB_N^{\rm soft}(\beta)}e^{\beta_Nc_\beta d}
=2^{8d}e^{\beta_NB_N^{\min}},
\tag{9}
\]

because \((1+\varepsilon_N)\beta_N=\beta\). This independently verifies source (20). No entropy factor is lost or counted twice. Rematching the bulk parameter as well would give a larger valid bound; the source correctly retains the sharper frozen-parameter bulk estimate.

For zero mass, the physical-to-scalar comparison needed before (19) follows first on bounded invariant Dirichlet balls. The matrix path estimate is valid there; exhaustion, the established massless scalar lower bound, and positive trace lower semicontinuity give the extended-real global comparison. This supplies the zero-mass extension beyond the initially positive-mass global statement in the scalar reduction.

At fixed \(\beta\), both the outside localization exponent and the soft-parameter comparison exponent are \(O_\beta(N^{-1})\). The latter comparison holds at one fixed heat time. It does not control the change from time \(\beta_N\) back to \(\beta\) for a fixed valley operator.

## Scope

The source proves a global scalar localization with controlled IMS error and an explicit scalar bulk heat bound. It keeps the exact fermion minimum or the exact soft potential, the same regulator, and the full kinetic and quartic terms. Its stability shifts are analytical lower-bound devices, not changes to the physical vacuum energy.

Neither the remaining scalar valley trace nor a mass-uniform thermal slope is established. The result therefore gives no global mass-uniform heat bound, full-sequence rank limit, thermal limit, or low-temperature coefficient. Within this stated scope, the mathematical audit passes.
