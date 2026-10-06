# Independent review of the label-dependent Gram source check

The complete [independent calculation](label-gram-source-independent-check18.md) was read and independently checked, including every numbered equation (1)–(23), the additional equation (14a), and the surrounding claims about domains, countable sums, physical support, and scope. No unresolved mathematical issue was found in the reviewed version. The reviewed source has SHA-256:

    a7ee94ac746eeff5a13fdb783987bd2bc4b9f14863f1b3876629d81b962a71ee

The [task](label-gram-source-task18.md), full [weak-Gram response](weak-gram-joint-response18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The Frobenius coordinate convention, complete pointer bounds, preservation statements, physical positivity, and entropy sign were also checked against the corresponding parts of the [joint comparison](../work/joint-pinned-rank-comparison.md), [Gram conditioning](../work/gaussian-gram-conditioning.md), and [Yukawa instrument](../work/pinned-yukawa-instrument.md). The previously established separation bounds and thermal moment estimates remain inputs to this review; their original proofs were not re-proved here. A separate read-only check also verified the signs and factors in (19)–(23).

## Equation audit

* **(1)–(3):** The trace and traceless eigenvalues of the self-adjoint map are \(8\) and \(-1\). The quadratic identity gives \(\langle\mathsf LC,C\rangle=2w(C)\) and \(|w(C)|\le4\|C\|^2\). Completing the Gram square gives exactly \(s_j(h)=hNw(C_j)-h^2D_j/(4g)\). Both scalar terms are retained.

* **(4)–(6):** Since \(\|T_h-I\|\le4b/(\kappa_0\sqrt N)\), the displayed tail gives the stated singular-value bounds. Applying \(T_h\) to \(T_h^{-1}q-j/N\) gives the exponent with strength \(g/4\), with no determinant factor. The product lattice estimate therefore has exactly the displayed factor \(4\pi\) and logarithmic coefficient \(45/4\). The original physical pin supports Golden–Thompson; the positive separated addition is removed by trace monotonicity from form order before applying that bound.

* **(7)–(9):** The complete pointer moments and preservation of the commuting observables justify the actual-law bounds. \(F^2\le32N(N^2-1)R^2I\) gives the stated bound for \(Y^2\). The triangle-square inequality yields \(J_N\) and \(J_{F,N}\), while \(D_j\le64\|C_j\|^2\). The cross term in the translated Gram square is exactly \(hN\langle\mathsf LC_j,Q-C_j\rangle\), and its actual mean is bounded by \(|h|\sqrt{225\overline D/2}\).

* **(10)–(11):** The inherited full separation bound has the stated coefficient. The genuine positive-pin heat law is normalized independently of the source scalar. Expanding the two relative entropies cancels the weighted individual heat logarithms and produces precisely \(-H(p)-\delta S\). The complete-instrument inequality \(H(p)+\delta S\ge0\) has the required sign. The branch trial and finite moment means justify the countable identity before subtraction.

* **(12)–(13):** The auxiliary factor multiplies the complete positive addition \(U+V^\diamond\) at fixed translated centers. Convexity contributes the factor \(2/\beta\). The half-strength heat sum and actual trial give the stated entropy cancellation, so there is no extra label-entropy cost. The constants \(C_U,C_B^\diamond,C_P^\diamond\) and their \(O(\sqrt N)\) bounds are valid.

* **(14), (14a):** The pressure includes the full source scalar. The pointwise square inequality controls \(G_j^2\) by a label-dependent constant times \(A_\xi^\diamond(0)+1\). It gives relative operator bound zero for \(G_j\), hence the common-domain affine operator family and the per-label trace derivative. These label-dependent constants are used only at a fixed label.

* **(15)–(18):** Smaller-temperature convexity and the actual branch trial give exactly the displayed \(M_\xi^\diamond\), including \(4U_\xi^0\), \(2v_\xi^\diamond\), and \((b')^2D_j/g\). The stronger absolute-insertion estimate in (17) follows from the pointwise commuting-Gram bound. Weighted Cauchy–Schwarz requires only the separate means of \(D_j\) and \(M_\xi^\diamond\). The uniform function and derivative dominators yield a \(C^1\) countable pressure and the stated derivative.

* **(19)–(21):** The chosen-family moment in (12), followed by weighted Cauchy–Schwarz, gives the finite first-moment bound for \(e(t)\). The deterministic part of \(\Delta hG_j\) decreases along the segment by \(t(\Delta h)^2D_j/(2g)\), giving the positive integrated scalar \(\beta(\Delta h)^2\overline D/(4g)\). The Bregman expression has the correct orientation for \(D(\mathcal P_{h_0}^\diamond\Vert\mathcal P_{h_1}^\diamond)\). The reversed segment has the same estimate.

* **(22)–(23):** Polarization of \(w\) gives \(G_j=N[w(Q)-w(Q-C_j)]\). Preservation of \(w(Q)\) and the complete pointer moment give exactly \(4N\cdot225/(2N^2)=450/N\). Subtracting the actual branch Gibbs identities retains the first-order pressure term. Since both endpoint conditional divergences lie in the same interval \([0,C_{b,N}^\diamond]\), their difference is bounded by one common budget, as written.

## Countable-domain check

For each occupied label, the positive physical operator \(A_\xi^\diamond(h)=H+U_\xi(h)+V^\diamond\) has finite heat trace at the smaller inverse temperature. Equation (14a) implies that \(G_j[A_\xi^\diamond(0)+1]^{-1/2}\) is bounded. Thus \(G_j\) is infinitesimally operator bounded relative to \(A_\xi^\diamond(0)\), and the affine Hamiltonians are analytic on its operator domain. The heat trace at smaller inverse temperature supplies trace-class control for the per-label Duhamel derivative. This explicit argument addresses the analytical requirement beyond equality of form domains alone.

Although the fixed-label constant in (14a) can involve \(\|C_j\|^4\), it is never summed. The only averaged insertion bound is (17), using

\[
\sum_\xi p_\xi\sqrt{D_jM_\xi^\diamond}
\le\sqrt{\left(\sum_\xi p_\xi D_j\right)
\left(\sum_\xi p_\xi M_\xi^\diamond\right)}.
\]

This proves the needed absolute integrability without a fourth label moment or a mixed \(D_jM_\xi^\diamond\) moment. The larger interval \([-b',b']\) is needed only for individual-label heat differentiation and its dominator; no deformed-lattice sum is used there. Consequently it does not require strengthening the rank threshold from \(b\) to \(b'\). The proof claims no countable second derivative.

The full separated form is always retained in the reference state actually selected. Positivity and variational estimates are applied on the full singlet space. No ambient Gibbs compression, product-state replacement, change of actual label probabilities, or postselection enters the argument.

## Conclusion and scope

The reviewed calculation proves an \(O(\sqrt N)\) complete reference record and finite source divergence for either genuine family, together with the actual-input pressure identity containing the bracket-Gram first-order term. The rank-normalized allowances are summable for fixed deletion on the stated rank tail. The source scalar, the complete positive separation form, and the first-order pressure contribution remain explicit.

The proof does not control the remaining commutator-potential term or the complete leading rank expression. It also does not address the optional exact quartic tilt, normalize unrestricted source-inclusive heat traces over the label set, or prove the pressure limit, energy limit, mass removal, or low-temperature coefficient.

This review creates only this new review file. It does not modify the reviewed derivation, an existing canonical source, status, journal, or commit.
