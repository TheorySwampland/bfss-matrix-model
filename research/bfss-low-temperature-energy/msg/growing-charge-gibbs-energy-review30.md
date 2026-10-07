# Growing charge Gibbs energy review

Lacia freshly read the entire completed [source](growing-charge-gibbs-energy30.md), including every paragraph, all 24 numbered displays, the three charge-budget corollaries after (22), and the final fixed-deletion application. The accepted source has SHA256 `a80a1dbcf0928a8d23319a060bee6736489d4a49bb7e46f2fda683a0ec8d7c6e`. Each later addition was checked against the preceding accepted version; the final delta consists exactly of the provenance paragraph and the fixed-deletion application. This is the sole full-file review. The reviewer checked the oscillator current and Jacobi identity during development; the present audit is complete verification, not blind independent discovery.

**Verdict: accepted.** No mathematical correction is required. The actual charged Gibbs means in (2), the fermion-only trial for \(q\le8(n-1)\), and the actual spectral localization in (24) follow with the stated uniformity and physical normalization. The larger charge-budget corollary is also valid.

## Oscillator form check

The trace-orthonormal Casimir is \(2n\), and the one-flavor \(k\)-particle representation has Casimir at most \(2k(n-1+k)\). Dominance of the highest weight proves this bound on every irreducible constituent, including arbitrary entanglement with the remaining modes. With the convention \(a_u=\sum_Iu_Ia_I\), the complex polarization in (7) has the correct signs and yields the factor \(8\). The same estimate applies to \(B^\dagger\).

The normal-ordered coefficients in (8) reproduce the Jacobi identity exactly. The single contraction in \(B^\dagger B\) is \(2nQ_J\), and the current cross term has the displayed negative sign. Positivity of the sum of the two commuting currents gives the factor \(10\) in (9). The commutator of the annihilation pair has two single contractions and one double contraction, totaling \(2n(Q_I+Q_J+d)\).

The ordered spatial sum contains 72 pairs. Its quartic coefficient is \(1/(16n\omega^2)\), and the four oscillator terms are precisely \(A+A^\dagger+iB-iB^\dagger\). Their squared-norm estimate gives \(36d+684L+648L^2/n\), as in (10). The subsequent scalar inequalities justify the constant 1000 uniformly for \(n\ge2\). The argument also bounds the expectation by the corresponding \(Q,Q^2\) moments, so finite-number truncation and closedness of the positive multiplication form prove (11) on \(D(Q)\). This does not require \(V\) to preserve a number cutoff.

## Physical trial check

The complete [creation polar screen](creation-polar-screen29.md) was reread. Its binary-tree witness gives separately homogeneous covariants of degree at most \(2\lfloor\log_2n\rfloor+1\). Their values span the adjoint at one complex tuple, so tensoring and applying an equivariant surjection onto \(E\) produces a nonzero homogeneous \(E\)-valued polynomial. Its component functions transform as \(E^*\) under pullback. Thus (12) supplies the required invariant oscillator vector with the correct dual, without a conditioning or real-configuration assumption. The ordinary vacuum treats \(q=0\).

At fixed total number, the terms changing number by two have zero quadratic expectation. Bosonic parity gives zero Yukawa expectation even for an entangled external carrier. The polynomial-Gaussian trial lies in the original physical form domain. Consequently (13) and \(L_{n,q}=O_B(n\log n)\) give (14), with no external-dimension energy penalty. For the added corollary, \(L_{n,q}\le Cn^{3/2}\) gives \(L_{n,q}^2/n\le C^2n^2\), while \(q\log d=O_C(n^{3/2})\). The same trial and heat argument therefore proves the stated extension to \(q=O(n^{3/2}/\log n)\).

The [author-hosted Berenstein–Zelevinsky paper](https://pages.uoregon.edu/arkadiy/triple.pdf) was independently consulted. Theorem 6, printed page 14, states the type-A equivalence used in (15), with a nonnegative integral simple-root difference. Since the smallest coefficient of \(2\rho\) is \(n-1\), (16) follows. Splitting \(q\le8(n-1)\) into eight groups and choosing one constituent from each group proves occurrence of the required carrier in the eight original exterior species. This argument requires occurrence only; it does not presume that tensor-power multiplicities survive. The invariant carrier tensor is normalized by \(d_E^{-1/2}\), and the scalar Gaussian then has exactly the energy in (18).

## Gibbs estimate check

The original Yukawa norm bound yields the pointwise operator estimate

\[
|F|\le M/2+32d/m^2.
\]

It applies on the full fermion and external tensor product. The resulting oscillator comparison gives compact resolvent and the upper heat bound in (20). The external factor there comes from ambient enlargement only. Spectral Jensen in one normalized physical trial gives the lower bound without that factor. Since \(\log\dim E\le q\log d\), both bounds are uniform on the needed compact temperature intervals, including the half-temperature arguments.

The convexity direction in (21) is correct. Nearby-temperature finiteness after the scalar shift justifies differentiation and the energy expectation. From \(H_E+\mathcal B_n\ge T+V+M/2\) and positivity of \(T,V,M\), one obtains

\[
T+V+M+|F|\le3(T+V+M/2)+\mathcal B_n
\le3H_E+4\mathcal B_n
\]

as forms. Thus (22) controls every requested positive mean for the actual interacting Gibbs state, with the signed original \(F\) retained in its Hamiltonian.

The two additional quantitative corollaries also follow without a new input. For arbitrary occurrence degree \(q\), the trial and secant bounds give \(C_{m,I}(n^2+qs_n+q^2s_n^2/n)\), since \(\log d\le Cs_n\) uniformly for \(n\ge2\). Under the asserted second-moment law, Cauchy–Schwarz gives \(\sum_Ep_Eq_E\le\sqrt K\,n\). Averaging the nonnegative positive-form means then uses \(ns_n^2=O(n^2)\) and yields the stated \(C_{K,m,I}n^2\) bound. The qualifications concerning actual sector Gibbs states and assigned occurrence degrees are necessary and present.

The final application was checked against the complete [screening-control source](../work/screening-control.md), especially (10)–(13). Corner charges lie in the root lattice, so their positive and negative component partitions have the same integral size \(\ell(\lambda)\). The Cartan component construction places the charge, and hence its conjugate, in \((1\oplus\mathrm{ad})^{\otimes\ell(\lambda)}\). Decomposing that direct sum supplies some occurrence degree \(q_\lambda\le\ell(\lambda)\); it need not preserve all multiplicities. For fixed deleted \(k\) and \(n\ge k\), \(N=n+k\le2n\), so the proved second length moment gives \(\sum_\lambda p_\lambda q_\lambda^2=O_{k,m,I}(n^2)\). The preceding averaged Gibbs estimate applies without a charge cutoff. The canonical rank-\(n\) reference states retain the original \(m,\beta\), while their weights come from the rank-\(N\) state. The source correctly distinguishes their energy from that of the actual conditional corner states.

## Localization and scope check

The complete [full-inertia Hardy source](full-inertia-logdet-hardy27.md) and [adjoint spectral-localization source](adjoint-gibbs-spectral-localization27.md) were reread. Their coefficient-space and physical kinetic normalizations match (23). On the bad event, at least \(k+1\) inverse eigenvalues contribute at least \(1/(2g)\), giving exactly the displayed probability bound. The invariant scalar cutoff has IMS allowance at most \(4\pi^2/(ng)\) times that probability, including spectral crossings in the weak-gradient sense.

The cutoff maps into the actual good and bad Dirichlet form domains. Binary entropy localization and the inequality \(Z_{\rm bad}\le Z_E^{\rm full}\) use the same multiplicity trace, so the complementary logarithm cancels. Choosing \(g=a(k+1)/n^2\) with \(a\le c_H/(4C_T)\) leaves good weight at least one half and gives \(O(1+n/(k+1))\), with no carrier-dimension factor. This proves (24) for the stated family.

The final scope is accurate. Gibbs energy control does not establish a second oscillator-number moment for a transported state, control the interaction change under the creation polar map, or replace a conditional corner state by a charged Gibbs state. The source makes no unsupported singlet comparison, rank limit, mass-removal, or thermal coefficient claim.
