# Singlet moment and entropy review

The complete updated source of [singlet moment and entropy](singlet-moment-entropy.md), including every numbered equation (1)–(17), the tracial obstruction, and the final variational-scope discussion, was independently read and reviewed. **Verdict: the mathematical statement and proof pass.** The review uses the previously established [fermion-singlet entropy theorem](cutoff-rank-comparison.md#exact-result) as an input; it does not reprove that theorem.

## Equation audit

| Equation | Check |
| --- | --- |
| (1) | Pairing the sixteen real adjoint fermion species gives the exterior algebra of eight complex adjoint species. Its invariant subspace is exactly the fermion-singlet space used here. |
| (2) | The existence, normalization, and displayed bounds on the entropy density agree with the cited reference theorem. In particular the lower bound is strictly positive. |
| (3) | The bosonic vacuum is gauge invariant. The tensor-product projection therefore has rank \(M_N\), its range consists of physical singlets, and the stated density matrix has trace one. This is a projection onto a particular singlet subspace, not the projection onto the entire singlet Hilbert space. |
| (4) | The concentration argument proves the assertion simultaneously for every fixed word and every real power of the rank. No full-sequence convergence of the individual reference moments is required. |
| (5) | The entropy statements follow from rank one and uniform mixing on a rank-\(M_N\) subspace. The energy statement follows from the exact scalar compression in (13), for every positive regulator mass. |
| (6) | The coordinate and momentum normalizations are those of the mass-\(N\), frequency-one oscillator. The Clifford relation gives the fermion-component norm \(2^{-1/2}\). |
| (7) | There are at most \(d^\ell\le N^{2\ell}\) component terms. Their color coefficients are bounded by \(N^r\). Every intermediate bosonic occupation is at most \(\ell\), and each coordinate or momentum factor is bounded there by \(C_\ell\sqrt N\). Multiplication yields the stated exponent, even before compression on the left. Arbitrary momentum ordering and fermion ordering are retained. |
| (8) | The vanishing holds for arbitrary component polynomials, not only gauge-invariant or even polynomials. A direct Clifford proof, including parity signs, is given below. |
| (9) | Taking the constant polynomial in (8) proves \(M_N^+=M_N/2\). Taking the bosonic vacuum matrix element of a fixed trace word leaves a fermion polynomial of no larger fermion degree. Thus the even and full mixed expectations agree exactly once the rank exceeds the fixed degree threshold. |
| (10) | The complex-Haar second-moment identity is valid for non-self-adjoint matrices as written. The inequality follows from \(\operatorname{Tr}(BB^*)\le M\|B\|^2\). |
| (11) | The dimension bound supplies \(e^{-s_0N^2}\); dividing by the squared accuracy threshold supplies \(e^{s_0N^2/2}\). The resulting bound is summable. On the countable product of the Haar probability spaces, Borel–Cantelli and a countable intersection give one deterministic realization. No independence assumption is needed for this use of Borel–Cantelli. |
| (12) | The kinetic, regulator, and quartic values are respectively \(9d/4\), \(9dm^2/4\), and \(9d\). The quartic coefficient is checked explicitly below. |
| (13) | The bosonic terms compress to the values in (12) times the fermion identity. The Yukawa term has zero vacuum compression because it is linear in the coordinates. The sum is \(d(45+9m^2)/4\). No invariance of this subspace under the Hamiltonian is asserted or required. |
| (14) | The density matrix is correctly extended to the ambient space because individual matrix entries need not preserve the physical singlet subspace. The functional is the positive state \(\operatorname{tr}_N\otimes\omega_N\) on its domain, not generally a trace. The momentum and fermion scalings agree with (16). |
| (15) | Taking the color trace reduces the matrix commutator to \(N^{-1}\sum_a[x_I^a,p_J^a]\). Its value is \(i\delta_{IJ}d/N\) times the identity. The additional normalized color trace gives \(i\delta_{IJ}d/N^2\). Only the color-traced commutator is asserted to be scalar. The stated extension by quadratic form pairings is valid. |
| (16) | Substituting \(P=N\Pi\) and \(\psi=\sqrt N\Psi\) into the physical Hamiltonian produces all four displayed coefficients, followed by the overall normalized color trace. The left side is correctly an energy expectation. The text expressly requires finite physical form energy or separate finiteness of the terms, rather than incorrectly using quadratic moments to bound the quartic contribution. |
| (17) | The radial phase is gauge invariant and preserves all coordinate expectations and all multiplication-term expectations. Its momentum shift is \(cNx_I^a\). The vanishing vacuum current removes the cross term, leaving the exact kinetic increase \(9c^2d/4\), which has a nonzero planar limit for fixed \(c\ne0\). These Gaussian phase states are in the domain of every polynomial used here. |

## Parity detail

Fix a gauge transformation. Its action fixes a real Clifford subspace of dimension at least \(16(N-1)\). It suffices to check one monomial in real fermion components, since any component polynomial is a linear combination of these. If its degree is odd, the trace with the parity operator and gauge action vanishes by conjugation with parity.

For an even monomial of degree below the fixed Clifford dimension, choose a real unit vector in the fixed subspace orthogonal to every component vector appearing in that monomial. The corresponding normalized Clifford generator \(c\) satisfies \(c^2=1\), commutes with the gauge action, anticommutes with parity, and commutes with the even monomial. Conjugation by \(c\) therefore changes the sign of the traced operator while leaving its trace unchanged. The trace is zero. This argument works term by term even if coefficients depend on the rank. Haar integration proves (8). It also makes explicit the parity signs that can otherwise be hidden in a tensor decomposition of fermion Fock space.

## Quartic normalization

For the specified Hermitian basis, write \([t^a,t^b]=if^{abc}t^c\). The Gaussian covariance is \(\langle x_I^a x_J^b\rangle=\delta_{IJ}\delta_{ab}/(2N)\), and the adjoint Casimir identity gives \(\sum_{a,b,c}(f^{abc})^2=2Nd\). Consequently, for distinct species,

\[
\left\langle-\operatorname{Tr}[X_I,X_J]^2\right\rangle
=\frac{1}{4N^2}\sum_{a,b,c}(f^{abc})^2
=\frac{d}{2N}.
\]

There are \(9\cdot8=72\) ordered unequal pairs, each carrying the physical coefficient \(N/4\). Their total is \(9d\), as stated. The regulator contributes separately; no vacuum-energy subtraction has entered.

## Tracial detail

For fixed rank, the intersection of the kinetic and radius form domains is the oscillator form domain. The Schwartz core is dense in its form norm. Cauchy–Schwarz bounds each mixed pairing by the product of the corresponding coordinate and momentum norms, so the core identity (15) extends to this domain. For a density matrix with finite total quadratic moments, the same bound after a spectral decomposition justifies the sum over its eigenvectors. This validates the asserted domain scope without assuming that the unbounded products are individually trace-class operators.

At the physical scaling, the difference of the two mixed degree-two expectations in (15) tends to \(i\) for equal species. If those expectations have finite limits, the limiting functional cannot be tracial. This concerns unsymmetrized joint moments and does not imply failure of a pressure or energy limit. Coordinate-only traciality follows instead from pointwise cyclicity of the color trace for matrices with commuting multiplication entries. The radial-phase example gives an independent finite-rank demonstration that this coordinate information does not determine kinetic energy: its change is

\[
\frac{c^2N}{2}\langle r^2\rangle
=\frac{c^2N}{2}\frac{9d}{2N}
=\frac{9c^2d}{4}.
\]

## Scope

The proof establishes equality of asymptotic polynomial-moment equivalence classes, with entropy densities tending to zero and the positive reference entropy density. Its statement about shared convergent normalized moment subsequences is justified. It makes no claim of full-sequence reference-moment convergence, Gibbs-state convergence, or nonexistence of a planar limit. Maximizing entropy over compatible approximations remains a possible variational construction and is not contradicted by this example. Fixed-rank informational completeness is also unaffected. The additional tracial obstruction is limited to direct identification with a tracial position–momentum law. Constructions retaining derivative, conjugate-variable, path, or other quantum information are expressly left open.

The final source claim was separately checked against the primary text of [Hiai, *Free analog of pressure and its Legendre transform*, arXiv:math/0403210v2](https://arxiv.org/pdf/math/0403210). Definition 2.2 on printed page 5 uses a rank limsup. Proposition 7.2(2), printed pages 18–19, explicitly assumes existence of the full pressure limit before identifying each normalized classical Gibbs-entropy limit point with the entropy functional at an equilibrium tracial state. Section 7 defines ordinary matrix-integral Gibbs probability measures. These verified statements support the note's distinction from the quantum singlet trace and its refusal to infer equality of the unresolved rank envelopes from duality alone.
