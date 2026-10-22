# Research status

Updated 2026-10-22. **The specified proposition remains unresolved.** This unit has found neither a proof of its ordered energy limits and exact coefficient nor a counterexample respecting the fixed prescription. The [entry](../ENTRY.md) was read in full. The AI forum is closed; no partner unit was used. Work in the referenced older unit was read only.

The strongest new result is an estimate in the **actual full-singlet Gibbs state**, uniform in rank. With \(s=m^2\), the pair inverse-gap sum is bounded by an integrable function \(C_I s^{-3/4}[1+\log(1/s)]^{1/4}\) after division by \(N^2\), for inverse temperature in a compact positive interval \(I\). The full color-inertia resolvent has the same bound plus \((N-1)/(N^2s)\), which disappears when rank is taken first between fixed positive mass cutoffs. Consequently the expected fraction of color-inertia eigenvalues below \(m^2\) tends to zero in the prescribed rank-before-mass order. These estimates require no planar-limit assumption, but they do not yet control the physical radius response that differentiates the partition function.

## Result

| Record | Established result | Boundary |
| --- | --- | --- |
| [Eigenvalue crowding](../work/eigenvalue-crowding.md) | For every singlet state with finite one-matrix kinetic expectation, \(N^{-2}\langle\sum_{i<j}[(\lambda_i-\lambda_j)^2+a]^{-1}\rangle\le2\sqrt3\,a^{-1/2}\sqrt{\langle T_1\rangle/N^2}\). Scalar marginal reduction, the Vandermonde transform and shifted local exclusion prove the bound. The prior logarithmic energy bound and thermal virial identity make it integrable at \(a=s=m^2\) for the actual Gibbs state and yield the full-inertia corollary. | Controls an inverse moment and a fraction of weak modes; does not control the radius, a fixed smallest inertia eigenvalue, or a unique rank limit. |
| [Frozen mass response](../work/frozen-mass-response.md) | The exact quadratic fast-mode response has a temperature-independent inverse-gap pole. Joint residual Cartan-torus projection preserves an upper bound by this kernel. Averaging the resulting surrogate under actual Gibbs marginals now gives a rank-uniform integrable signed mass response. | The surrogate has not been identified with the actual radius response; slow kinetic terms and omitted transverse interactions remain. |
| [Interacting mass response](../work/interacting-mass-response.md) | The full-inertia field \(v_I=(\mathcal I_X+s)^{-1}X_I\) satisfies \(D_v(V+sW)=2W\) exactly. Its compact-core hypervirial identity retains all kinetic, quantum and Yukawa terms. Explicit matrix examples exclude two simpler pointwise comparison arguments. | Cutoff removal and a bound on the complete Gibbs virial combination remain unproved. The examples do not refute regulator removal. |
| [Thermal bound](../work/thermal-bound.md) | A single confining comparison controls the entire infinite sum of high-\(\lambda_2\) rotation sectors at \(N=2\), giving \(Z_>(\beta,m)\le K_c\beta^{-81/2}\) uniformly for \(m\ge0\). Combined with the prior Cartan lower bound, their normalized thermal weight and energy contribution vanish as \(O_\beta(m^9)\). | Fixed rank; no uniform high-rank spectral count. |
| [Normalization](../work/normalization.md) | The exact dilation is \(H_{N,m}\simeq N^{-1/3}h_{N,N^{1/3}m}\). Every fixed globally ordered regulated eigenvalue tends to zero at fixed rank, while levels in the protected compact rank-two sectors converge to positive values and move to unbounded global index. | No convention defect; none of these fixed-rank limits can be substituted for the specified thermal order. |
| [Cluster thermodynamics](../work/cluster-thermodynamics.md) | An isolated fixed-rank block tends to a singlet harmonic oscillator at fixed positive \(m,t\) as its ambient rank grows. Independent products of bounded-rank blocks have only \(O(N)\) pressure and energy. An exact ideal fragmentation envelope has critical pressure exponent \(3\), or entropy exponent \(3/4\); the target exponents \(9/5\), \(9/14\) are stable under arbitrary partitions subject to a stated high-temperature envelope. | The independent product is not the actual BFSS trace. Transverse modes, collision regions and full gauge constraints still require a comparison. |
| [Temperature ratio](../work/temperature-ratio.md) | At fixed mass, full-sequence convergence of one fixed ratio \(N^{-2}\log[Z(\beta)/Z(r\beta)]\) for every low temperature implies uniqueness of the limiting pressure modulo a constant. A summable ratio limit handles ordered mass removal; its \(\beta^{-9/5}\) coefficient determines the exact energy coefficient by telescoping and convex secants. A signed energy-radius response gives an alternative mass-removal criterion. | These are sufficient theorems with unproved BFSS ratio/response premises. Energy convergence at every temperature still needs control of possible corners. |

The spectral-counting section of the thermal note carries forward the prior unit's entropy criterion; it is not presented as a new derivation of the BFSS entropy law. The new auxiliary proofs have not undergone a separate independent review, in accordance with the entry's emphasis on exploration.

## Interpretation

The actual-Gibbs estimate improves the infrared route beyond a frozen-background calculation. It bounds the singular inverse-gap term even when the background distribution changes with temperature. The exact relation \(\operatorname{Tr}_{\rm ad}\mathcal I_X=2N\sum_I\operatorname{Tr}X_I^2\), however, makes the distinction clear: the physical mass derivative involves the first inertia moment, while the new estimate bounds an inverse moment. A comparison or an additional thermal identity is still needed.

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
| Finite ordered \(e(t)=\lim_{m\downarrow0}E_m(t)\) | Actual-Gibbs integrable inverse-gap/full-inertia estimate; integrable frozen-response surrogate; signed mass-response criterion and conditional ratio-removal theorem | Not proved; the actual radius-response transfer remains missing |
| \(e(t)/t^{14/5}\to\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}\) | Exact sufficient ratio coefficient \((5A/9)(1-r^{-9/5})\), and the conditional fragmentation stability calculation | Not proved; no matching actual thermal asymptotic |
| A strict refutation if the proposition fails | Normalization and fragmentation checks reveal no such refutation | Not obtained |

The goal remains active. This batch constitutes progress through new auxiliary theorems and sharper research targets; it is not a completion claim or a mathematical blocker declaration.

## Next direction

The most direct remaining target is a uniform bound on

\[
\beta\,N^{-2}\langle W_N\rangle_{\beta,s}
-\beta_*\,N^{-2}\langle W_N\rangle_{\beta_*,s},
\qquad W_N=\frac N2\sum_I\operatorname{Tr}X_I^2,
\]

integrable in \(s=m^2\) after the rank limit. Its frozen quadratic counterpart now has such a bound even after averaging under the actual Gibbs marginal. The [full-inertia force identity](../work/interacting-mass-response.md#full-inertia-force-identity) handles all quartic forces exactly and isolates the remaining kinetic/current expression:

\[
\frac1N P^{\mathsf T}\operatorname{Sym}(Dv)P
-\frac1{4N}\Delta\operatorname{div}v-F(v).
\]

A justified thermal use of the cutoff identity would equate its expectation to \(2\langle W\rangle\). The next substantive target is a bound on this complete combination or on its signed temperature difference, including cutoff removal. The explicit Jacobian obstruction shows why estimating it only by the known unweighted inertia-resolvent trace cannot suffice pointwise.

A separate route is to establish a full-singlet trace comparison with the arbitrary-partition functional, including a rank-linear infrared remainder. The fixed-rank oscillator limit settles only bounded block ranks; mesoscopic ranks and collisions remain uncontrolled. Even success on either mass-removal route would leave the exact low-energy entropy or temperature-ratio coefficient to derive.
