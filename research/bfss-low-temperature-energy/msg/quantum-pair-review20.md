# Physical pair probe review

Lacia read the complete [equilibrium proposal](quantum-equilibrium-probe20.md), all sixteen numbered equations and all prose in the [pair calculation](quantum-pair-probe20.md), and the relevant inherited kinetic and weighted-gradient estimates. The root also checked the cited [primary theorem](https://arxiv.org/html/2311.18706), including its distinction between converging bounds on an interval of equilibrium values and uniqueness. This is a focused review of a bounded negative test, not a new general equilibrium theorem.

The final calculation passes with its explicitly limited scalar-relaxation scope.

| Equation | Check | Result |
| --- | --- | --- |
| (1)–(3) | Oscillator normalization, physical pair, centering, and commutator difference | Pass |
| (4)–(5) | Conditional quartic matrix, flavor counting, and full Yukawa commutator | Pass |
| (6)–(8) | Real thermal work, exact sum, and corrected conditional double commutator | Pass |
| (9)–(11) | Spin symmetry, virial substitution, and positive lower bound | Pass |
| (12)–(13) | Both ordinary Gibbs inequalities and exact scalar elimination | Pass |
| (14)–(15) | Analytic feasibility witness and its asymptotic moment scope | Pass |
| (16) | Retained individual interaction work and absence of an assumed sign | Pass |
| Domain | Physical spectral cutoff, finite work sums, and passage to the unbounded pair | Pass |

The proposal's scalar inequality follows directly from the ordinary singlet energy basis: normalize \(p_j|A_{ij}|^2\) by \(x=\langle A^*A\rangle\), then apply Jensen to the exponential of the energy difference. The mean exponential is \(y/x\), with \(y=\langle AA^*\rangle\), and the mean energy difference is \(c/x\). This fixes the sign in \(x\log(x/y)\le\beta c\). A harmonic annihilator saturates it with negative work. The finite physical cutoffs in the proposal and final calculation are different valid choices; neither silently replaces the original Gibbs state by a cutoff Gibbs state.

The root independently evaluated the conditional double commutator before the final source was written. With the notation of (4), the two useful identities are

\[
[B_I^*,D_{\mathsf A,I}]
=iNm\,x_I^{\mathsf T}\mathsf A_Ix_I
+\frac{i}{Nm}p_I^{\mathsf T}\mathsf A_Ip_I,
\qquad
[B_I^*,V_I]=\frac i mD_{\mathsf A,I}-2V_I.
\]

They give \(6V_I+2T_{\mathsf A,I}/m^2\), rather than the interchanged coefficients in an initial scratch calculation. The author corrected that sign error before freezing the source. The independent scalar oscillator check gives the same final coefficients. Taking a real thermal expectation removes only the imaginary expectation in (7); it does not assert an operator cancellation of the Hermitian momentum currents.

Spatial counting gives \(\sum_I V_I=2V\), which is needed for (10). Subtracting \(9m\delta=4(\tau+\mu)\) from the last expression for \(9C\) leaves \(8\tau+4v+2K_{\mathsf A}/m^2\ge0\). Thus the weak bound used in the feasibility witness already follows from the original virial identity and positivity. The witness sets \(L=\beta m\); it saturates the first scalar inequality and satisfies the second precisely because \(C\ge m\delta\).

The elimination in (13) is exact only for the two displayed scalar inequalities with the individual work left free. The final source correctly distinguishes that relaxation from a complete noncommutative moment matrix. Its witness respects asymptotic moment orders and is not a finite-rank numerical certificate or a family of BFSS states. It therefore supports the claimed absence of a new energy endpoint from this bounded test, without excluding a larger probe family. The actual mixed interaction work in (16) remains present.

For the domain, the inherited graph bound gives a finite thermal \(T^2\) moment, and the commuting momentum components imply \(T_I^2\le T^2\). Weighted gradient and polynomial radial moments control the other terms of the pair and its first commutator. Cauchy–Schwarz then makes the absolute energy-weighted matrix-element sums finite. Physical energy cutoffs justify the two work limits, their reality, and the double-commutator expectation. The reality of the pair mean additionally follows from cutoff stationarity of the physical multiplier \(x_I^2\), as the final text now states.

All sixteen equations, the full domain argument, the feasibility qualification, and the corrected final coefficients were checked on 2026-10-07. The bounded branch supplies no narrower energy interval, rank limit, mass-removal limit, or low-temperature coefficient.
