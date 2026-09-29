# Conditional rank review

This is an independent audit of the complete [conditional rank recovery note](conditional-rank-recovery.md), equations (1)–(26), read on 2026-09-29. The [entry](../ENTRY.md) was read in full. The audit checks the stated fixed-positive-mass problem and ordinary complete singlet trace; it does not introduce another regulator or a different thermal sector.

**Verdict: the displayed comparisons and their stated scope pass.** Equations (1)–(6) and (17)–(26) were rederived for this audit. A separate reviewer independently checked equations (7)–(16), including the opening and closing scope statements; another reviewer independently checked equations (24)–(26). The two filtering clarifications requested during review have been incorporated in the source: corner entropy finiteness uses Araki–Lieb, and \(k=0\) has an identity recovery rather than the nontrivial threshold construction. The source also states \(R>0\) and \(\tau>0\) in the reduced-sector argument.

All constants below may depend on fixed \(m>0\), a compact positive inverse-temperature interval, and the fixed boundary oscillator coefficient \(s>0\), but not on the ranks. The nontrivial comparison assumes \(n=N-k\ge N/2\), \(n\ge2\), and \(k\ge1\). No estimate uniform as \(m\downarrow0\) is claimed.

## Form domain

The compression in source equation (1) is a closed form restriction, not multiplication of unbounded operators on an unspecified common operator domain. The ambient operator

\[
L_s=H_{n,m}\otimes1+sQ_B
\]

is nonnegative, has compact resolvent, and has finite heat trace. Here the ambient positivity of \(H_{n,m}\) is justified by the spin-traced supercharge identity in [operator-audit.md](operator-audit.md#positivity), which does not require a Gauss constraint. The boundary oscillator includes all its finite-dimensional fermion modes. The intersection of the form domain with the closed full-singlet subspace is dense there because it contains invariant compact smooth vectors. Restricting a closed nonnegative form to this subspace gives a closed form, and min–max bounds its eigenvalues below by the corresponding ambient eigenvalues. Compactness and finite heat trace therefore survive the restriction.

The exact averaged expression in source equation (3) is valid at the level of these closed forms. One can justify its domain statement without assuming that \(H\) and \(K_s\) have the same form domain:

* The oscillator lower bound for \(H_{n,m}\), together with \(sQ_B\), controls the full first Sobolev norm and the quadratic radius moment. The linear fermion term is then form integrable. Finiteness of the original form consequently also gives integrability of its nonnegative corner quartic term.
* For an invariant vector, Tonelli's theorem applies to the Haar average of that nonnegative corner quartic. The polynomial identity already proved in [interacting-rank-control.md](interacting-rank-control.md) identifies this average with \(c_VV+(nb_H/4)G\). In particular, \(c_V>0\) gives the original full quartic form domain, while the additional \(G\) term may impose a stronger condition.
* Kinetic and quadratic terms follow from adjoint isotropy on the Sobolev form domain. The fermionic coefficient identity follows by integrability and the same invariant tensor calculation as on compact smooth vectors. Polarization gives the corresponding matrix elements.
* Radial compact cutoffs preserve invariance and converge in this form norm. Subsequent convolution with radial smooth mollifiers also preserves the combined bosonic and fermionic gauge covariance. On compact support all polynomial coefficients are bounded, so these approximations provide an invariant compact smooth form core.

Thus equation (3) extends from the polynomial core to the stated restriction. Dropping its nonnegative \(G\) or \(Q_N\) terms requires only a lower form comparison. It does not identify the form domains of \(H\) and \(K_s\).

## Coefficient and pressure

The exact Haar compression is

\[
K_s=c_TT+c_VV+c(F+M)+\frac{nb_H}{4}G+s\frac bdQ_N.
\]

The occupation constant is correct: averaging \(Q_B=T_B+(N/2)r_B^2-9b/2\) gives \((b/d)Q_N\), including its vacuum subtraction.

For \(k>0\), the useful factorization is

\[
c_V=\left(\frac nN\right)^3\frac{d_n}{d}
\left(1-\frac{2k}{n(N^2-4)}\right).
\]

In the stated rank range,

\[
\frac{d_n}{d}\ge\frac15,\qquad
\frac nN\ge\frac12,\qquad
\frac{2k}{n(N^2-4)}\le\frac15.
\]

They give \(c_V\ge1/50\), so the source's weaker \(1/64\) is valid. Also \(c_T\ge c\ge c_V\), all three coefficients are at most one, and

\[
1-c_V\le
\left[1-\left(\frac nN\right)^3\right]
+\left(1-\frac{d_n}{d}\right)
+\frac{nb_H}{N^2}
\le\frac{7k}{N}.
\]

Completing the square with the pointwise Yukawa bound gives \(M+F\ge-16d/m^2\). Therefore

\[
K_s-c_VH
\ge-(c-c_V)\frac{16d}{m^2}
\ge-\frac{112}{m^2}kN.
\]

This checks the constant in source equation (5).

The established Gibbs bounds give finite \(K_s\) energy and

\[
\left|\langle K_s-H\rangle_{\rho_N}\right|=O(kN).
\]

In particular, \(\langle T+V+M\rangle=O(N^2)\) follows from \(H\ge T+V+M/2-32d/m^2\); the additional quartic is bounded by \(r^4\). Every coefficient difference is \(O(k/N)\), \(nb_H\le2k/N\), and \(b/d=O(k/N)\). The notation for these expectations can be understood as form energy; no operator-domain assertion for every Gibbs eigenvector is needed.

Gibbs variationality gives the lower pressure comparison. For the upper comparison, min–max applied to the lower form bound gives

\[
Z_K(\beta)\le e^{112\beta kN/m^2}Z_N(\beta c_V).
\]

The established Gibbs energy bound on the fixed enlarged interval from \(\beta/64\) to \(\beta\) bounds the logarithmic ratio by \(O(kN)\). Both relative entropies and energy expectations in source equation (2) are finite: the reference heat operator is faithful on the singlet space, and \(\rho_N\) has finite entropy and finite \(K_s\) form energy. Its Gibbs relative-entropy identity therefore proves the stated \(O(kN)\) estimate.

## Boundary filter

The separate filtering review covers exactly source equations (7)–(16). Its checks were:

* The canonical boundary reference retains all fermions. Its relative entropy from the actual Gibbs state is finite and bounded by \(O(kN)\). Corner entropy finiteness follows from the finite global and boundary entropies by Araki–Lieb; it also follows directly from the corner oscillator moment.
* Full-singlet projection must include a failure flag. With that convention, data processing gives the stated subnormalized relative entropy and the projection success bound.
* Countable energy dephasing is valid in trace norm. It requires no finite-energy hypothesis for the intermediate projected reference, and it produces an operator commuting with \(H\) and \(\rho_N\).
* Binary data processing gives \(D\ge p\log t-1/e\). The threshold in the source therefore implies \(p\le\delta\). The commuting spectral calculus makes the displayed filter a bounded contraction, with no null-space ambiguity on the retained support.
* The filtered subnormalized state is exactly \(R\rho_N/t\). Consequently the total success probability already includes the preceding projection and dephasing; no second projection-probability factor is needed.
* The normalized output is a restricted Gibbs state. Its variational value is exactly \(\log Z_R\), and the \(H^2\) bound gives the separate \(O(\sqrt\delta N^2)\) entropy and energy errors. For \(1\le k=o(N)\), the proposed \(\delta=(k/N)^{2/3}\) also controls the normalized logarithmic success cost. For \(k=0\), the identity procedure is available.

This review confirms an operation on the original full rank-\(N\) space. The filter uses the full interacting energy and state, and is neither boundary-local nor a rank-\(n\) singlet recovery. The source states these limitations explicitly.

## Conditional entropy

Let \(C\) denote the entropy increase under charge pinching. Finiteness of the boundary entropy implies

\[
H(p)+\sum_\lambda p_\lambda\log d_\lambda\le S(\rho_B)<\infty.
\]

Thus countable charge pinching is justified by finite partitions followed by the limit, with \(0\le C\le H(p)\). The conditional multiplicity entropies are integrable, and

\[
S(\rho_N)-S(\rho_B)
=\sum_\lambda p_\lambda[S(\sigma_\lambda)-\log d_\lambda]
-C-I_{\rm mult}.
\]

Equivalently,

\[
C+I_{\rm mult}
=I(A:B)_{\rho_N}-H(p)-2\sum_\lambda p_\lambda\log d_\lambda
\le2S(\rho_B).
\]

Substitution of the multiplicity Gibbs identities gives source equation (17), with precisely the displayed signs of \(\Delta E\) and \(R_A\). The absolute energy difference is \(O(kN)\) by the same coefficient calculation used above, giving equation (18).

There is no hidden subtraction of infinite quantities here. For a charge with \(p_\lambda>0\), the conditional energy \(E_{A,\lambda}\) is finite almost surely and has a finite \(p\)-average. Positivity and the sector Gibbs variational principle give

\[
-\beta E_{A,\lambda}
\le\log Z_{A,\lambda}^{\rm mult}
\le\log Z_A^{\rm ambient}.
\]

Consequently the logarithmic sector traces are absolutely integrable against \(p\), and \(R_A<\infty\). The same argument applies to the boundary sectors. The charge entropy and the conditional multiplicity entropies are already finite, so the decomposition used in equation (22) is finite term by term.

## Positive trace comparison

The embedded subgroup acts on both tensor factors. Its projector \(P_H\) commutes with \(L_s\), whereas \(P_N\) need not. On its singlet space, each paired representation contributes one invariant carrier vector, so

\[
Z_H=\sum_\lambda Z_{A,\lambda}^{\rm mult}Z_{B,\bar\lambda}^{\rm mult}
\]

has no extra representation-dimension factor.

For an eigenvector of \(K_s\), its ambient \(L_s\) spectral measure has finite first moment equal to its compressed form energy. Scalar Jensen therefore applies even when that vector is only known to lie in the \(L_s\) form domain. Summing over the compressed eigenbasis gives \(Z_K\le Z_J\). Positivity of the heat operator and \(P_N\le P_H\) gives \(Z_J\le Z_H\). All three traces are strictly positive and finite.

Relative entropy to the subgroup-singlet Gibbs state of \(L_s\) decomposes as

\[
C+I_{\rm mult}+R_A+R_B+D(p\|q)
=\beta\langle L_s-H\rangle_{\rho_N}+\log Z_H-\log Z_N.
\]

Every actual occupied charge has \(q_\lambda>0\). The finite energy and entropy bounds above justify this identity and its countable charge sum. Combining it with the pressure comparison gives equation (23). Neither trace Jensen nor data processing removes the nonnegative compression and projection gaps \(\mathcal J,\mathcal G\).

## Reduced sector

Equations (24)–(26) also passed a separate readback audit. The uniform upper bound \(a_\lambda\le B_{m,I}n^2\) follows from the fixed-mass ambient upper pressure bound and singlet lower pressure bound. Markov's inequality for the actual corner Casimir then gives (24). Division of the weighted rank comparison by \(N^2\), with \(n^2\le N^2\), gives (25). For \(1\le k=o(N)\), \(R=N^3\sqrt{k/N}\) has \(R=o(N^3)\) and the stated \(O(\sqrt{k/N})\) error.

The ambient soft Gauss trace has the exact decomposition

\[
Z_{n,\tau}=\sum_\lambda d_\lambda Z_{n,m,\lambda}^{\rm mult}e^{-\tau C_2(\lambda)}.
\]

Bounding any one summand yields the source's \(-2\log d_\lambda\) term, and averaging gives (26). After division by \(N^2\), the extra penalty is \(O(\tau k)\), as stated.

For completeness, the smallest nonzero center-neutral Casimir in this normalization is \(2n\). A nonzero dominant root-lattice weight has ordered integer components \(l_i\) of zero sum. Every proper partial sum \(s_j=\sum_{i\le j}l_i\) is a positive integer. Hence

\[
C_2=\sum_i l_i^2+2\sum_{j=1}^{n-1}s_j\ge2+2(n-1)=2n,
\]

with equality for the adjoint. The crude ambient/singlet ratio therefore bounds the soft-trace ratio only by \(1+\exp(Bn^2-2n\tau)\). It does not establish recovery at the prospective scale \(\tau=\eta_n/n\). The source correctly presents that scale as a missing estimate.

## Scope

The audited result concerns actual Gibbs correlations, a closed-form compression retaining the full rank-\(N\) Gauss constraint, and a global filter back into that same rank. It does not produce a lower-rank physical neutralizer, prove small positive charged excess at low Casimir, or bound the compression and projection gaps by a vanishing pressure density. The source also correctly keeps the subsequent rank-envelope problem separate: closing a charged-sector comparison or obtaining adjacent \(O(1/N)\) normalized increments alone would not prove full-sequence convergence.

No existing research source was changed in this audit.
