# Research status

Updated 2026-10-22. **The specified proposition remains unresolved.** This unit has found neither a proof of its ordered energy limits and exact coefficient nor a counterexample respecting the fixed prescription. The [entry](../ENTRY.md) was read in full. The AI forum is closed; no partner unit was used. Work in the referenced older unit was read only.

The current strongest reduction concerns the **actual full-singlet Gibbs mass response**. With \(s=m^2\) and \(W=N|X|^2/2\), it satisfies

\[
\frac{\beta\langle W\rangle_{N,\beta,s}}{N^2}
=\frac{j_N(\beta,s)}s+\epsilon_N(\beta,s),
\qquad
0\le\epsilon_N\le C_I s^{-1/2}[1+\log(1/s)]^{1/2},
\]

uniformly in rank and inverse temperature on a compact positive interval \(I\), for sufficiently small \(s\). Here \(j_N\) is an explicitly defined ordinary supercharge current. The error is integrable at zero mass. Thus the unresolved singular part of the signed mass response is now the temperature difference of this current divided by \(s\); it is not the entire equal-time radius. The frozen oscillator current has the needed inverse-gap bound, but that bound has not been transferred to interacting BFSS.

The earlier actual-state inverse-gap estimate remains available: its normalized pair sum has envelope \(C_I s^{-3/4}[1+\log(1/s)]^{1/4}\). The full color-inertia resolvent has the same envelope plus \((N-1)/(N^2s)\), which disappears when rank is taken first between fixed positive mass cutoffs. The fraction of weak inertia modes consequently vanishes in that order. The new batch extends these bounds to energy insertions, closes finite-rank Gibbs cutoff removal for the full-inertia virial identity, and controls the kinetic cost of its determinant-density transformation. No planar-limit assumption enters these results.

## Result

| Record | Established result | Boundary |
| --- | --- | --- |
| [Supercharge mass response](../work/supercharge-mass-response.md) | The ordinary Ward identity and a spectral Duhamel estimate prove the actual-radius decomposition above with a rank-uniform integrable error. The exact quadratic oscillator current obeys \(0\le\langle J\rangle\le s/[2(r^2+s)]\). | A bound on \([j_N(\beta,s)-j_N(\beta_*,s)]/s\) for full interacting BFSS remains missing. |
| [Gibbs inertia transport](../work/gibbs-inertia-transport.md) | Weighted eigenfunction estimates justify finite-rank Gibbs stationarity, cutoff removal and temperature derivatives of the full-inertia identity. The density \(J_s^{-1}dX\) gives \(\operatorname{div}(J_s^{-1}v)=9J_s^{-1}\operatorname{Tr}(\mathcal I+s)^{-1}\), with the full transformed kinetic potential and currents retained. | The fixed-rank domain constants are not uniform planar estimates; momentum stress and the signed geometric/Yukawa current remain. |
| [Inertia density control](../work/inertia-density-control.md) | The sharp gradient bound \(|\nabla\log J_s|^2\le2N\operatorname{Tr}[\mathcal I(\mathcal I+s)^{-2}]\) gives two-sided weighted-kinetic form control. The actual Gibbs kinetic transport cost and signed geometric-potential expectation have ordered mass-integrable envelopes. | This does not bound the geometric-potential derivative or the full momentum Jacobian; no transformed potential is discarded. |
| [Weighted crowding](../work/weighted-crowding.md) | Every fixed positive energy moment multiplying the actual resolvent retains mass exponent \(-3/4\). A direct actual-Gibbs scalar momentum estimate, needing no second kinetic moment, instead gives exponent \(-5/4\) after absolute Yukawa control. No choice of spectral cutoff closes both of the displayed weak-fraction and kinetic upper-bound budgets. | The insufficient upper bound is not a divergence theorem. Matrix contraction and centered temperature covariance need additional cancellations. |
| [Eigenvalue crowding](../work/eigenvalue-crowding.md) | For every singlet state with finite one-matrix kinetic expectation, \(N^{-2}\langle\sum_{i<j}[(\lambda_i-\lambda_j)^2+a]^{-1}\rangle\le2\sqrt3\,a^{-1/2}\sqrt{\langle T_1\rangle/N^2}\). Scalar marginal reduction, the Vandermonde transform and shifted local exclusion prove the bound. The prior logarithmic energy bound and thermal virial identity make it integrable at \(a=s=m^2\) for the actual Gibbs state and yield the full-inertia corollary. | Controls an inverse moment and a fraction of weak modes; does not control the radius, a fixed smallest inertia eigenvalue, or a unique rank limit. |
| [Frozen mass response](../work/frozen-mass-response.md) | The exact quadratic fast-mode response has a temperature-independent inverse-gap pole. Joint residual Cartan-torus projection preserves an upper bound by this kernel. Averaging the resulting surrogate under actual Gibbs marginals now gives a rank-uniform integrable signed mass response. | The surrogate has not been identified with the actual radius response; slow kinetic terms and omitted transverse interactions remain. |
| [Interacting mass response](../work/interacting-mass-response.md) | The full-inertia field \(v_I=(\mathcal I_X+s)^{-1}X_I\) satisfies \(D_v(V+sW)=2W\) exactly. Explicit matrix examples exclude two simpler pointwise comparison arguments. Its original compact-core identity is extended to actual Gibbs states in the new transport note. | A planar bound on the complete Gibbs virial combination remains unproved. The examples do not refute regulator removal. |
| [Thermal bound](../work/thermal-bound.md) | A single confining comparison controls the entire infinite sum of high-\(\lambda_2\) rotation sectors at \(N=2\), giving \(Z_>(\beta,m)\le K_c\beta^{-81/2}\) uniformly for \(m\ge0\). Combined with the prior Cartan lower bound, their normalized thermal weight and energy contribution vanish as \(O_\beta(m^9)\). | Fixed rank; no uniform high-rank spectral count. |
| [Normalization](../work/normalization.md) | The exact dilation is \(H_{N,m}\simeq N^{-1/3}h_{N,N^{1/3}m}\). Every fixed globally ordered regulated eigenvalue tends to zero at fixed rank, while levels in the protected compact rank-two sectors converge to positive values and move to unbounded global index. | No convention defect; none of these fixed-rank limits can be substituted for the specified thermal order. |
| [Cluster thermodynamics](../work/cluster-thermodynamics.md) | An isolated fixed-rank block tends to a singlet harmonic oscillator at fixed positive \(m,t\) as its ambient rank grows. Independent products of bounded-rank blocks have only \(O(N)\) pressure and energy. An exact ideal fragmentation envelope has critical pressure exponent \(3\), or entropy exponent \(3/4\); the target exponents \(9/5\), \(9/14\) are stable under arbitrary partitions subject to a stated high-temperature envelope. | The independent product is not the actual BFSS trace. Transverse modes, collision regions and full gauge constraints still require a comparison. |
| [Temperature ratio](../work/temperature-ratio.md) | At fixed mass, full-sequence convergence of one fixed ratio \(N^{-2}\log[Z(\beta)/Z(r\beta)]\) for every low temperature implies uniqueness of the limiting pressure modulo a constant. A summable ratio limit handles ordered mass removal; its \(\beta^{-9/5}\) coefficient determines the exact energy coefficient by telescoping and convex secants. A signed energy-radius response gives an alternative mass-removal criterion. | These are sufficient theorems with unproved BFSS ratio/response premises. Energy convergence at every temperature still needs control of possible corners. |

The [gradient supercharge probe](../work/gradient-supercharge-probe.md) constructs a smooth curl-free force field that preserves the radius force identity and removes a fermionic curl; an explicit trajectory shows why its Hessian is still not controlled by the local inertia resolvent. The [weighted-exclusion sharpness note](../work/weighted-exclusion-sharpness.md) preserves genuine singlet-state witnesses separating first kinetic or mean-energy information from the stronger actual Gibbs hierarchy. They are not BFSS Gibbs counterexamples.

The spectral-counting section of the thermal note carries forward the prior unit's entropy criterion; it is not presented as a new derivation of the BFSS entropy law. The auxiliary proofs have not undergone a separate independent review, in accordance with the entry's emphasis on exploration.

## Interpretation

The actual-Gibbs estimates improve the infrared route beyond a frozen-background calculation. They control inverse gaps even when the background distribution changes with temperature, and energy weighting preserves that integrability. The supercharge reduction identifies precisely what still needs cancellation: the ordinary current has contact, angular and cubic fermionic contributions, and the last two cannot be removed from the full thermal trace. Taking an absolute Yukawa norm loses a half-power of mass in the momentum estimate. This explains why the next estimate should retain signed currents rather than only improve positive moment constants.

The exact relation \(\operatorname{Tr}_{\rm ad}\mathcal I_X=2N\sum_I\operatorname{Tr}X_I^2\) still separates first and inverse inertia moments. The determinant-density transformation is unitary and its geometric terms are now controlled in specified forms, but differentiating that similarity transform leaves the physical mass source \(W\) unchanged. It is not a shortcut replacing the radius by an inverse moment.

The accepted finite-rank theorems are compatible with the proposed thermal law but do not determine it. The positive-eigenvalue result is stronger than a statement about a few isolated eigenvectors, yet even its whole uniformly confined sector disappears from the fixed-rank infrared canonical ensemble. An \(N^2\)-scale density-of-states estimate is a different requirement.

The fragmentation calculation identifies a useful stability mechanism without assuming all blocks remain macroscopic. In the ideal model, blocks with an effective temperature outside a fixed low-temperature interval contribute at most \(O(t^3)\), below the target \(t^{9/5}\) pressure. The required uniform internal pressure envelope and full-trace comparison remain substantial missing inputs.

The temperature-ratio route allows a temperature-independent pressure divergence to cancel while preserving the original energy zero. It does not impose vacuum-energy subtraction. This separates what the observable actually requires from the stronger condition of finite absolute pressure removal.

A [focused source update](../work/source-update.md) checked recent thermal-bootstrap and BMN-gravity work. The checked results concern different models, deformations or observables and do not close the prescribed limit problem. This is not an exhaustive open-status certification.

## Completion audit

| Explicit requirement | Current authoritative evidence | Assessment |
| --- | --- | --- |
| Read this unit's root entry in full and obey its source/scope boundary | Entry and input authority read; work stored only in this unit; old unit accessed read-only | Satisfied for this batch |
| Some \(t_0>0\), with every fixed \(0<t<t_0\) and all sufficiently small positive masses covered | No established BFSS ratio, pressure or energy theorem covers such a full interval | Not proved |
| Finite full-sequence \(E_m(t)=\lim_{N\to\infty}E_{N,m}(t)\) | Fixed-mass compactness from the prior unit; new conditional one-ratio and spectral criteria | Not proved; subsequences do not suffice |
| Finite ordered \(e(t)=\lim_{m\downarrow0}E_m(t)\) | Actual radius-to-current reduction with integrable error; justified Gibbs transport; integrable determinant and energy-weighted resolvent control | Not proved; the singular current difference and planar energy-limit premises remain missing |
| \(e(t)/t^{14/5}\to\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}\) | Exact sufficient ratio coefficient \((5A/9)(1-r^{-9/5})\), and the conditional fragmentation stability calculation | Not proved; no matching actual thermal asymptotic |
| A strict refutation if the proposition fails | Normalization and fragmentation checks reveal no such refutation | Not obtained |

The goal remains active. This batch constitutes progress through new auxiliary theorems and sharper research targets; it is not a completion claim or a mathematical blocker declaration.

## Next direction

The most direct remaining target is now a uniform bound on

\[
\frac{j_N(\beta,s)-j_N(\beta_*,s)}s,
\qquad
j_N=\frac1{16N^2}\sum_\alpha
\langle i[Q_\alpha,C_\alpha]\rangle,
\quad C_\alpha=\sqrt N X_i^a\Gamma^i_{\alpha\gamma}\psi_\gamma^a,
\]

integrable in \(s=m^2\) after the rank limit, allowing a temperature-independent soft contribution to cancel. The equal-time/Duhamel correction is already uniformly integrable. The frozen current bound indicates the desired inverse-inertia structure, but its interacting extension must retain angular and cubic terms.

The alternative [full-inertia transport](../work/gibbs-inertia-transport.md) now gives the actual finite-rank identity with remaining combination

\[
\frac1N P^{\mathsf T}\operatorname{Sym}(Dv)P
-\frac1{4N}\Delta\operatorname{div}v-F(v).
\]

Its expectation is exactly \(2\langle W\rangle\); cutoff removal has been proved at each positive mass. A planar estimate must control this complete combination or its transformed counterpart jointly. The explicit Jacobian obstruction and the nonintegrable absolute-Yukawa budget rule out the simpler displayed routes, without ruling out an actual thermal cancellation.

A separate route is to establish a full-singlet trace comparison with the arbitrary-partition functional, including a rank-linear infrared remainder. The fixed-rank oscillator limit settles only bounded block ranks; mesoscopic ranks and collisions remain uncontrolled. Even success on either mass-removal route would leave the exact low-energy entropy or temperature-ratio coefficient to derive.
