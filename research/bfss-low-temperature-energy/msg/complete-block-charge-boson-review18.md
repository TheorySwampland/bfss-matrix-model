# Complete block boson charge review

## Verdict

All twenty-eight numbered equations and the complete prose in [Complete block boson charge](complete-block-charge-boson18.md) pass independent review. The capped joint sections disprove a uniform slow representation penalty extracted from the retained fast operator alone. The equivariant squeeze and its connection bounds are valid, and the compact phase test obstructs direct removal of the mixed derivative while retaining slow kinetic coefficient one. Neither result is a counterexample to a joint physical heat estimate or to the full Hamiltonian.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [charge task](complete-block-charge-task18.md), [prior comparison](complete-block-charge-prior18.md), and all three prior charge sources were read. The Gaussian, representation, and physical-core argument was independently derived before the final source was available, then checked against equations (1)–(19). A second checker independently confirmed its constants. The connection section (20)–(28) received a separate complete audit and an additional independent check; both passed. This review also read the full assembled source and the supporting [squeeze calculation](complete-block-charge-squeeze-check18.md).

The final wording correctly says that the cutoff vanishes for \(|Y|\ge\tau/2\); its closed support remains strictly inside the Gram cap. Essential skew-adjointness is asserted only on the full Euclidean fast fiber. On the compact core inside the bounded transformed cap, only skew-symmetry is used. These clarifications are resolved, and no correction remains outstanding.

## Equation audit

| Equation | Verification |
| --- | --- |
| (1)–(3) | The fixed base and cap are the actual complete-block comparison domain. The dimensions and physical oscillator coefficient are correct. The invariant axial sea has energy \(-E_0\), and every transverse Yukawa expectation vanishes on it. |
| (4)–(10) | The positive two-by-two matrix parameterizes the complete traceless axial space for the \(2+1\) partition. The compact slow bump has positive-volume support strictly inside the gap and transverse cap. The physical coordinates, Gaussian normalization, cutoff, uniform lower normalization, covariance, and unit norm are correct. |
| (11) | Ground-state transformation gives the exact cutoff-gradient energy. The estimate applies to the full retained \(h_B\), including arbitrary transverse slow matrices on the bump support. The optional fast mass adds only the stated uniform cost. |
| (12)–(15) | The eight complex doublets give overlap exponent eight. The Haar integral, cutoff comparison, integer-spin restriction, central neutrality, character-projector factor, and conservative low-spin sum are correct. |
| (16)–(19) | Joint invariance identifies the slow and dual fast type distributions. The inherited Casimir is \(2j(j+1)\), and the prior degree is \(2j\). The stated \(J_\kappa\) leaves at least half the probability above it and disproves both proposed fast-form penalties. |
| (20)–(22) | The determinant and squeeze direction are correct. Differentiation gives \(E_h=(\partial_hS)S^{-1}\), the positive connection sign, and the half-trace term. Complete slow-metric summation includes the relative centers and gives the stated row and column bounds without an upper axial frequency. |
| (23) | The supporting coefficient-map and creation-annihilation estimates give \(27N/(4r^2)\) in front of \(Q_b^2\) and \(3N(8d_f)/(8r^2)\) in front of the norm. The exact vacuum trace and physical kinetic factor are correct. Its operator-domain requirement is retained. |
| (24)–(27) | The normalized center direction, invariant phased fast bump, normalized slow bump, and compact support are admissible. The expectation in (25) is nonzero. Expansion gives exactly the sign and coefficient \(k/N\) in (27); all real-envelope cross terms vanish by skew-symmetry. |
| (28) | The exact axial slice-orbit coupling has no first-matrix slow component. It therefore annihilates the derivative of the relative-center phase. The complete orbital contribution, including fermionic charge, is independent of \(k\) and cannot compensate the particular linear divergence in (27). |

## Capped fast energy and charge

In the physical coordinates of (6), the Gaussian density has real covariance \((2N\Omega)^{-1}\). Since \(\Omega\ge rI\), the inner ball \(|Y|\le\tau/4\) has probability at least

\[
\delta=\Pr\{\chi_{32}^2\le Nr\tau^2/8\}>0.
\]

This establishes the normalization bound uniformly in the growing ratio. The fixed axial sea satisfies, with \(J=\operatorname{sign}M_0\),

\[
\langle\Omega_F,F_f(B)\Omega_F\rangle
=-\tfrac14\operatorname{Tr}(J(M_0+V))
=-E_0(B_1),
\]

because the transverse trace \(\operatorname{Tr}(JV)\) vanishes. Thus (11) concerns the actual retained fast family, rather than only its purely axial specialization. Choosing a test vector in the complete fermion module is legitimate for disproving an all-state form inequality and does not remove fermions from that operator.

For one complex doublet the unrestricted overlap is

\[
\frac{4\det\Omega}{\det(\Omega+g\Omega g^*)}
=\bigl(1+a_\rho|g_{12}|^2\bigr)^{-1}.
\]

The positive invariant cutoff bounds the normalized capped overlap by \(\delta^{-1}\) times the eightfold product. Character projection then gives exactly the factor \((2j+1)^2\). In fact,

\[
\sum_{j=0}^{J}(2j+1)^2
=\frac{4(J+1)^3-(J+1)}3,
\]

so the source's simpler upper bound is conservative. Conjugating a non-diagonal \(\Omega\) does not alter the integrated isotypic weights. The bounds consequently hold uniformly throughout the invariant base bump, not merely at one diagonal background.

The normalized family \(v_B\) is smooth and covariant. Its tensor product with the invariant slow bump and invariant fermion vectors is an actual residual-equivariant compact section. Inverse half-density multiplication and associated-bundle reconstruction give a physical compact singlet core state. Every slow coordinate varies over an open set; the construction does not rely on a measure-zero orbit or freeze transverse slow variables. Slow kinetic and regulator costs need only be finite for each \(\kappa\), as the source states.

## Connection and scope

The squeeze changes the fixed Gram cap into a moving cap. The full-Fock connection estimate controls \(D(Q_b)\), whereas a linear oscillator form generally controls only \(D(Q_b^{1/2})\). The source correctly keeps this distinction and does not absorb the quadratic number error into a linear gap.

For the phase family, all multiplication expectations and fixed occupation moments are independent of \(k\). The exact mixed kinetic term is linear in \(k\) with nonzero coefficient. The additional physical orbital square is phase-independent because the slice coupling has no axial slow component. This proves the stated limitation of direct coefficient-one connection removal, including that orbital addition, without asserting failure of every possible joint comparison.

The comparison with [cluster charge control](../work/cluster-charge-control.md) is accurate: the older scalar block-pair reference removes anisotropy by an amplitude-dependent comparison, while the present capped family has unbounded axial spread. The [charge-amplitude theorem](../work/charge-amplitude-control.md) controls a specified multiplication force and does not automatically control the mixed momentum term. The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) still requires its bounded symmetric domain and amplitude-dependent allowance.

The fixed-gap, growing-spread limit in (19) is distinct from the separate projected-vacuum large-gap test. No projected heat inequality, child-singlet recurrence, global cover, regulator interchange, or low-temperature law is disproved or established by the present form counterexamples. The positive squeeze estimates remain available for a future argument that also controls the slow dynamics and moving domain.

Only this companion review was created. The main source, prior source, and frozen files were not edited by this reviewer.
