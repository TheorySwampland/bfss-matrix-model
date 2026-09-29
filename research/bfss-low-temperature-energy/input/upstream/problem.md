# 21. The BFSS low-temperature energy coefficient with a fixed infrared prescription

[Main comparison table](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/d0c8131eb9f51453042d264498160cf9bb410486/research/hep-th-open-problems-significance-2026-09-28.md#problem-21) · [Review record](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/d0c8131eb9f51453042d264498160cf9bb410486/research/a-grade-review-2026-09-29.md)

Stable problem ID: 21. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** For each \(N\ge2\), use the center-of-mass-removed BFSS gauge-singlet Hilbert space \([L^2(\mathbb R^{9(N^2-1)})\otimes\mathbb C^{2^{8(N^2-1)}}]^{SU(N)}\). In an orthonormal traceless Hermitian basis \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), set \(X_I=x_I^at^a\), \(P_I=-i\partial_{x_I^a}t^a\), and \(\psi_\alpha=\psi_\alpha^at^a\), with \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\). Fix real symmetric \(16\times16\) gamma matrices \(\Gamma^I\) with \(\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}\). Let \(H_N\) be the self-adjoint closure on the invariant compactly supported smooth core of
\[
\frac12\operatorname{Tr}\!\left(\frac1N\sum_IP_I^2-\frac N2\sum_{I,J}[X_I,X_J]^2-\sum_{I,\alpha,\beta}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]\right).
\]
Thus \(g_N^2N=\lambda=1\). For \(m>0\), define \(H_{N,m}\) by the Friedrichs form sum \(H_N+\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2\), with no additive subtraction, and put
\[
E_{N,m}(t)=
\frac{\operatorname{Tr}_{\rm singlet}(H_{N,m}e^{-H_{N,m}/t})}
 {N^2\operatorname{Tr}_{\rm singlet}(e^{-H_{N,m}/t})}.
\]
These are ordinary canonical traces over all singlets. Prove that some \(t_0>0\) has the following property: for every fixed \(t\in(0,t_0)\), there is \(m_0(t)>0\) such that all full-sequence limits \(E_m(t)=\lim_{N\to\infty}E_{N,m}(t)\) exist finitely for \(0<m<m_0(t)\), and \(e(t)=\lim_{m\downarrow0}E_m(t)\) exists finitely. Finally prove
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}
\simeq7.407166.
\]

**Precision A.** The coupling convention \(g_N^2=1/N\), canonical operator domain, positive scalar regulator, ordinary full-singlet trace, absence of vacuum-energy subtraction, and order \(N\to\infty\), then \(m\downarrow0\), then \(t\downarrow0\) are fixed. For finite \(N\) and positive \(m,t\), confinement makes the heat and energy traces finite. Existence and finiteness of the three stated limits are mathematical conclusions, not unspecified definitions. The correspondence of this particular regulator prescription to the black-D0 coefficient remains part of the candidate claim; it is not assumed from BMN or metastable-branch simulations.

**Scope: candidate formalization / subproblem.** A candidate formalization of the leading term in the black-hole equation of state.

**Existing baseline.** [Catterall–Wiseman, 27 September 2009, §3.3, equations (33)–(35)](https://arxiv.org/html/0909.4947v1), explicitly proposes an isotropic scalar mass, large N first, and regulator removal afterward to extract black-hole thermodynamics despite the finite-N infrared divergence. The exact leading gravity coefficient is given in [Kadoh–Kamata, 29 March 2015, §5, equations (84)–(85) in the HTML rendering](https://arxiv.org/html/1503.08499v1). [Pateloudis et al., v2 dated 13 March 2023](https://arxiv.org/html/2210.04881v2), supplies precision numerical tests using a distinct BMN deformation; that is evidence rather than proof of this full-trace scalar-regulator proposition. [Dias–Santos, published 24 April 2026](https://link.springer.com/article/10.1007/JHEP04%282026%29197), predicts another low-temperature phase at \(t\sim N^{-5/9}\), which does not by itself refute the specified sequential limit at fixed positive t. Targeted searches through 29 September 2026 found no proof or refutation.

**Pure theoretical physics: Tier 2, upper.** Directly derives a central quantitative prediction of non-BPS black-hole thermodynamics with control beyond existing numerics. The rating credits only the leading equation of state; the holographic setting does not turn it into a breakthrough establishing the full duality.

**Mathematics: Tier 2, upper.** Proves the combined large-N, regulator-removal, and low-temperature limits of a noncompact quantum matrix model and their exact scaling law. This rates the direct analytical content without presuming a method applicable across models.

**Cross-field contribution.** Derives a gravitational thermodynamic prediction from limits in quantum matrix statistical mechanics.

**Limits.** Regulator independence, all thermodynamic corrections, real-time dynamics, and full gauge/gravity equivalence require separate proofs.

**Plausible range and confidence.** Physics: Tier 2 lower–Tier 2 upper, medium. Mathematics: Tier 2 lower–Tier 2 upper, medium.

## Well-posedness and open-status check

**Verdict: PASS after clarification; retain A as a candidate formalization.** The main danger is confusing a precise proposed limit with an already established identification of its thermodynamic sector. The original scalar regulator and order of limits are viable definitions. The revision explicitly fixes the canonical operator, \(g_N^2=1/N\) at \(\lambda=1\), the form-sum domain, and quantifier order. In particular, importing the \(g=1\) Hamiltonian from the zero-state problem without its N-dependent rescaling would change this coefficient problem. The displayed matrix trace is the ordinary N-dimensional trace; the thermal trace runs over the entire invariant Hilbert space.

At every fixed positive mass and finite N, the harmonic term confines all bosonic directions. The remaining fermionic potential is a finite matrix growing at most linearly in the coordinates, so the total potential is bounded below by a confining quadratic potential up to a constant. This gives finite positive canonical partition function and finite energy trace. The operator formulation entails neither a supertrace nor phase quenching. No mass-dependent vacuum-energy subtraction is made. Controlling that contribution when removing the mass is part of the task, rather than permission to alter the proposed observable.

The massless finite-N thermal expression is divergent along separated-brane directions, which is why the order matters. [Catterall–Wiseman, 27 September 2009, §3.3](https://arxiv.org/html/0909.4947v1), explicitly proposes the same positive scalar mass and large-N-before-zero-mass strategy. Its argument that the divergent moduli contribution is subleading is physical evidence, not a uniform estimate proving the claimed energy limit. Its dimensionless source parameter is mass divided by temperature; at each fixed t, its removal agrees with the present prescription, but finite source values should not be equated. Establishing a free-energy limit alone would also not justify differentiating it to obtain this energy limit without additional control.

The exact coefficient is the gravity prediction recorded by [Kadoh–Kamata, 29 March 2015, §5](https://arxiv.org/html/1503.08499v1). The [13 March 2023 Pateloudis et al. revision](https://arxiv.org/html/2210.04881v2) uses BMN simulations; its deformation and treatment of flat directions cannot be silently identified with this full canonical trace. The [2026 Dias–Santos gravity phase diagram](https://arxiv.org/html/2510.07379v1) has a transition scale proportional to \(N^{-5/9}\); that double-scaling regime does not contradict taking N infinite at each fixed positive t first.

Fresh searches for analytical BFSS thermal coefficients, regulator limits, and 2025–2026 resolutions were completed **29 September 2026**. No proof or refutation of this prescription was located. The gap is all three limits, including controlled regulator removal, and their exact coefficient. Keep both Tier 2 upper assessments and the candidate/subproblem scope; neither a theorem for all holographic observables nor regulator independence is claimed.
