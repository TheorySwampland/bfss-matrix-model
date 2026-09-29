# Pressure review

This is an independent adversarial review of [pressure-limit.md](pressure-limit.md) against the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The [operator audit](operator-audit.md) was also inspected. The pressure estimates and conditional reductions pass the review. No normalization error, invalid trace comparison, or assertion of a proved full-sequence limit was found. This verdict concerns the stated partial result, not the candidate low-temperature law.

## Constant check

The orthonormal fundamental trace convention gives the adjoint Casimir \(2N\). Consequently, the real antisymmetric coefficient matrix of the Yukawa interaction satisfies

\[
\|A(x)\|_{\mathrm{HS}}^2
=16\sum_{I,a,b,c,c'}f^{abc}f^{abc'}x_I^cx_I^{c'}
=32Nr^2.
\]

For one skew block, \(i a\psi_1\psi_2\) has eigenvalues \(\pm a/2\), since the Clifford generators have squares \(1/2\). On the full irreducible Clifford module the independent block signs give

\[
\|V_F\|=\frac14\operatorname{tr}|iA|
\leq\frac14\sqrt{16d}\sqrt{32N}\,r
=\sqrt{32Nd}\,r.
\]

The equality refers to the full fermion module; the upper bound remains valid after imposing the singlet condition. Splitting the regulator into two equal terms and minimizing the scalar quadratic gives

\[
\frac{Nm^2}{4}r^2-\sqrt{32Nd}\,r
\geq-\frac{32d}{m^2}.
\]

Thus the shift \(32d/m^2\), frequency \(m/\sqrt2\), and fermion multiplicity \(2^{8d}\) in the heat-trace estimate are correct.

For the normalized Gaussian used in the pressure note,

\[
\langle x_I^a x_J^b\rangle
=\frac{\delta_{IJ}\delta_{ab}}{2N\omega}.
\]

For each of the \(9\cdot8=72\) ordered unequal pairs, the commutator square has expectation \(d/(2N\omega^2)\). Multiplication by the Hamiltonian coefficient \(N/4\) and summation give \(9d/\omega^2\). The kinetic and mass terms give \(9d\omega/4\) and \(9dm^2/(4\omega)\). In particular, \(c_m(2)=27/4+9m^2/8\). No unordered-pair factor or vacuum-energy subtraction is missing.

The exact target constant evaluates to \(A=7.407166148768204\ldots\), and \(K=5A/9=4.115092304871224\ldots\). This numerical check verifies the conversion used in the conditional pressure formula; it supplies no evidence that this formula holds for BFSS.

## Form and trace check

The lower form bound controls the harmonic-oscillator form norm by the shifted regulated form norm. Since the oscillator form domain has compact embedding into the finite-dimensional-fermion-valued \(L^2\) space, the regulated form domain also embeds compactly. Restricting to the closed invariant subspace preserves this conclusion.

The subsequent heat-trace inequality uses ordered eigenvalues: form comparison gives the lower bound on every regulated eigenvalue, and extending the oscillator trace from the invariant subspace to the full Hilbert space can only increase it. This is valid even though the exponential is not operator monotone. The estimate at half the inverse temperature, together with a finite lower spectral bound, controls every absolute polynomial energy moment. Hence the pressure derivatives in inverse temperature are legitimate.

The trial state really is a singlet. The eight complex adjoint fermion species realize the Fock space as an exterior algebra. The induced \(SU(N)\) action fixes its exterior vacuum, and the radial Gaussian is invariant under the orthogonal adjoint action on the bosonic coordinates. No invariance under spatial spin rotations is required. Smooth radial cutoffs approximate the Gaussian in the regulated form norm because all its polynomial moments and derivative moments are finite. Scalar Jensen applied to its spectral probability measure therefore gives the stated partition-function lower bound.

There is one compressed justification worth making explicit: differentiation in \(s=m^2\) concerns an unbounded form perturbation. It is valid here. On a compact positive-\(s\) interval, the forms have a common domain and are mutually equivalent after a constant shift, by the oscillator bound. More strongly, the nonnegativity established in the operator audit gives

\[
q_{N,s}[u]=q_N[u]+s\,b_N[u],
\qquad b_N[u]=\frac N2\|ru\|^2,
\qquad 0\leq b_N[u]\leq s^{-1}q_{N,s}[u].
\]

The common-domain form family is analytic locally in positive \(s\). Its local spectral comparison and the heat trace at a smaller inverse temperature control the trace of the form perturbation. Equivalently, one can differentiate finite spectral clusters and control their tail by \(\lambda e^{-\beta\lambda}\), using \(b_N\leq q_{N,s}/s\). The trace derivative is consequently

\[
\partial_s\log Z_{N,\sqrt s}(\beta)
=-\beta\,\frac N2\langle r^2\rangle_{\beta,\sqrt s},
\]

where the expectation of \(r^2\) is a form expectation and is finite. Division by \(N^2\) reproduces equation (6). This step does not assume that \(r^2\) commutes with the Hamiltonian.

## Compactness and derivative check

The replacement of \((d/N^2)B_m\) by \(U_m=\max\{0,B_m\}\) is needed when \(B_m<0\) and is done correctly. Likewise, \(-\beta(d/N^2)c_m\geq-\beta c_m=L_m\). Convexity gives

\[
\frac{p(\beta)-p(\beta-h)}h
\leq p'(\beta)
\leq\frac{p(\beta+h)-p(\beta)}h.
\]

Negating and inserting the pressure bounds gives exactly equation (5), including both signs. Bounds on the larger interval therefore give equiboundedness and equicontinuity on each compact interior interval. The diagonal Arzelà–Ascoli extraction is valid at each fixed mass. It neither selects a common limit among different subsequences nor proves differentiability of the limiting pressure.

At a differentiability point of a pointwise finite convex limit, the two limiting secants squeeze every derivative of the approximants. The lemma and its use for the energy are correct. A finite convex function on a real interval can have at most countably many nondifferentiability points, but this leaves a gap relative to a claim at every temperature. The note explicitly preserves this gap.

The proposed full-sequence pressure route is sufficient when its convergence and differentiability assumptions hold on a common open inverse-temperature interval. Applying the lemma to an arbitrary sequence of masses tending to zero proves the mass limit of energies there. Finite pressure convergence is a stronger requirement than the original energy statement and is correctly labeled sufficient rather than necessary.

## Regulator check

Positive form order implies that pressure increases as the mass decreases. Together with the fixed-mass lower bound, a putative planar pressure therefore has a zero-mass limit in \(\mathbb R\cup\{+\infty\}\). It need not have a finite limit. Nor does this order imply an order on thermal energies; the two-level counterexample in the note has the claimed negative derivative.

Integrating the proposed radius estimate in the variable \(s\), rather than in \(m\), gives

\[
\frac\beta2\int_{m^2}^{M^2}\frac{a_N}{s}\,ds
=\beta a_N\log(M/m).
\]

The coefficient and integrable-power term in equation (8) are correct. For fixed \(m,M>0\), the last term vanishes when \(N\to\infty\). Assuming the stated full-sequence fixed-mass pressures, the remaining bound is uniform as \(m\downarrow0\) and proves finite pressure removal. The order of these operations is essential; sending \(m\downarrow0\) in the finite-\(N\) bound does not give this conclusion.

The simple consequence \(R_{N,s}\leq2E_{N,\sqrt s}/s\) of positivity is not the missing radius estimate: it generally has a nonvanishing planar coefficient multiplying \(1/s\). Thus the form argument justifying differentiation must not be mistaken for a proof of equation (7). The pressure note does not make that mistake.

The added regulator-energy conclusion also passes an independent secant check. Convexity in \(s\) has a direct proof that needs no unbounded second derivative: the Gibbs variational formula writes

\[
\log Z_{N,\sqrt s}(\beta)
=\sup_\rho\left\{S(\rho)-\beta\operatorname{Tr}\rho(H_N+sW)\right\},
\qquad W=Nr^2/2,
\]

as a supremum of affine functions on the common positive-mass form domain. It is enough to take finite-rank density matrices with finite form energy. The backward secant then gives

\[
0\leq\frac{s\langle W\rangle}{N^2}
\leq\frac2\beta\bigl(p_{N,\sqrt{s/2}}-p_{N,\sqrt s}\bigr).
\]

Full-sequence pressure convergence at each positive mass and a finite mass-removal limit imply that the right side vanishes after first taking \(\limsup_N\), then \(s\downarrow0\). No mass derivative of a limiting pressure is needed, and a limit of the regulator expectation at each fixed \(s\) is not asserted.

The original Duhamel-covariance justification for this convexity involved a compressed extra step: energy moments established by eigenvalue comparison do not, on their own, prove all coordinate moments for an unbounded \(W\). That step can be supplied by matrix heat-kernel domination using the pointwise lower bound on the potential, but the variational proof above avoids it. This proof clarification was reported to the root researcher.

Finally, for \(q=\beta m\) fixed, \(s=q^2/\beta^2\), so the exact finite-mass chain rule is

\[
-\left.\frac{d}{d\beta}\log Z_{N,m}(\beta)\right|_q
=\langle H_{N,m}\rangle-2s\langle W\rangle.
\]

Thus the two normalized energy conventions have the same iterated limit under the stated finite-pressure hypotheses. This is a conditional consequence, not a license to subtract the regulator contribution at finite mass.

## Low-temperature check

Let \(\alpha=9/5\), \(K>0\), and suppose the finite pressure satisfies \(p_0(\beta)=s_*+K\beta^{-\alpha}+o(\beta^{-\alpha})\). At each fixed \(h\in(0,1)\), the remainders at \(\beta\), \((1-h)\beta\), and \((1+h)\beta\) remain little-o of \(\beta^{-\alpha}\). The forward and backward convex secants give the displayed bounds on \(-g(\beta)/(K\beta^{-\alpha-1})\). Sending \(h\downarrow0\) then gives the factor \(\alpha\), hence \(\alpha K=A\). This proves the derivative asymptotic even for arbitrary subgradient choices and does not differentiate a little-o term formally.

Conversely, where energy is identified with the negative pressure derivative, the asymptotic \(A\beta^{-14/5}\) is integrable at infinity. Integration therefore yields a finite limiting constant \(s_*\) and the correction \((5A/9)\beta^{-9/5}+o(\beta^{-9/5})\). The converse is valid under precisely that pressure identification. A linear term in pressure would encode a nonzero vacuum-energy density and invalidate this particular asymptotic. Its absence is an assumption to prove for the specified unsubtracted Hamiltonian, as the note states.

## Verdict

The reviewed result establishes explicit finite-\(N\) confinement and trace bounds, fixed-mass pressure compactness, and valid conditional routes from pressure to energy. The principal unproved claims remain full-sequence planar uniqueness, differentiability at every required temperature, adequate radius control after the planar limit, and the pressure coefficient for the full ordinary singlet trace. None is supplied by the constants, compactness, or convex derivative lemma. The note is suitable as a record of partial progress and must not serve as evidence that the exploration target is solved.
