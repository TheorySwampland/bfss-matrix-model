# Commutator potential instrument task

## Objective

Investigate a new physical scalar measurement of the complete positive commutator potential \(V_N\). Its purpose is to control finite \(O(N^{-1})\) potential-source changes with a summable normalized allowance, complementing the completed Gram and Yukawa source results. Read the [entry](../ENTRY.md) and [problem](../input/problem.md) in full, and the current [joint instrument](../work/joint-pinned-rank-comparison.md), [weak-Gram assembly](weak-gram-joint-response18.md), and [Yukawa instrument](../work/pinned-yukawa-instrument.md). Use the exact prescribed Hamiltonian, physical singlet space, actual complete measurement law, and all fermions.

This new task is separate from the concurrently promoted weak-Gram theorem and the [label-dependent Gram task](label-gram-source-task18.md). Only new files in this unit and temporary calculations may be written. The root owns existing sources, status, journal, and commit. Use `uv run` for Python; do not read AGENTS2. Arrange one independent derivation/check of any important claimed gain.

## Force moment candidate

Write \(H=H_{N,m}=T+V+F+M\), with

\[
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad M=\frac{Nm^2}{2}R^2,
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{1}
\]

Check the polynomial gradient and the deliberately loose pointwise estimate

\[
\nabla_I V=N\sum_J[X_J,[X_J,X_I]],
\qquad
\|\nabla V\|^2\le16N R^2 V.
\tag{2}
\]

The ordering of the two inner matrices gives the positive double-adjoint gradient; verify its normalization directly. Its norm bound is the proposed input. The bound follows if the derivative normalization is as stated, from \(\|\operatorname{ad}_{X_J}\|\le2\|X_J\|_{\rm op}\) and Cauchy–Schwarz over \(J\). It is much better for Gibbs averaging than bounding the force by a pure sixth radius power.

The known physical lower bounds are \(H\ge M\) and \(H\ge T+V+M/2-C_N\), \(C_N=32(N^2-1)/m^2\). For a physical eigenvector of energy \(E\), a bounded radial cutoff of the multiplier \(R\) should give the IMS identity

\[
q_H[R\psi]=E\langle R^2\rangle_\psi+\frac1{2N},
\qquad
\langle R^2V\rangle_\rho
\le\frac{2\langle H^2\rangle_\rho}{Nm^2}
+C_N\langle R^2\rangle_\rho+\frac1{2N}.
\tag{3}
\]

Prove this by bounded Lipschitz cutoffs before taking monotone limits; do not assume the mixed force moment to establish it. The energy moment \(\langle H^2\rangle=O_{m,I}(N^4)\) should follow from already established fixed-mass heat bounds: if \(A=\log Z(\beta/2)-\log Z(\beta)=O(N^2)\), the thermal spectral tail yields

\[
\langle H^2\rangle\le\frac4{\beta^2}(A^2+2A+2).
\tag{4}
\]

Check the required larger temperature band and exact prior sources. Equations (2)–(4) would give \(\langle\|\nabla V\|^2\rangle=O(N^4)\) using no improved single-trace radius moment.

## Complete scalar instrument

Take raw Gaussian width \(w_N=N^{5/4}\) for the actual observable \(V\), integrate all bins of raw width \(w_N\), and retain every outcome. The scalar channel commutes with the existing Gram and Yukawa channels pointwise and preserves all multiplication moments, including the actual scalar force-square expectation. Its exact kinetic work is expected to be

\[
W_V=\frac{\langle\|\nabla V\|^2\rangle_\rho}{8Nw_N^2}=O(\sqrt N).
\tag{5}
\]

Verify that the three commuting channels give additive total work on the original Gibbs input, including the nonzero matrix connection of the Yukawa instrument. Do not estimate the force on an altered state unnecessarily: it is a scalar multiplier and is preserved by the other channels.

Let the added bin label be \(s\in\mathbb Z\), raw center \(v_s=sw_N\), and positive reference pin

\[
U_{V,s}=\frac{\kappa_V}{w_N^2}(V-v_s)^2,
\qquad \kappa_V>0.
\tag{6}
\]

The actual mean pin should be at most \(5\kappa_V/2\), by the same Gaussian-bin estimate as the scalar Yukawa pointer. The actual mean bias should be at most \(w_N/2\). A finite first moment of \(|s|\), obtained from \(V\ge0\) and \(\langle V\rangle=O(N^2)\), suffices for logarithmic label entropy using a two-sided geometric comparison. Do not assume a uniform \(V^2\) Gibbs moment merely to use a second-moment entropy bound. Determine carefully which branch moments and countable derivatives actually need more than this first label moment.

The new positive reference form will generally have domain \(\mathcal Q(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2)\), since the potential pin is degree eight. Prove the closed domain, actual branch trial integrability, faithful finite heat traces, and the commuting joint lattice estimate explicitly. Do not silently import the old common-domain statement without its new term.

## Potential source

For a genuine source \(hV\), with \(|h|\le b/N\), completion gives the shifted center \(v_s-hw_N^2/(2\kappa_V)\) and scalar \(hv_s-h^2w_N^2/(4\kappa_V)\). The actual translated-pin mean has a term \(O(h^2w_N^2)=O(\sqrt N)\). The direct first-derivative method should yield, in either orientation,

\[
D\le2\beta |\Delta h|w_N\sqrt{P/\kappa_V}
+\frac{\beta(\Delta h)^2w_N^2}{4\kappa_V},
\tag{7}
\]

where \(P=O(\sqrt N)\) is the chosen true reference's own complete pin-moment bound. This gives \(O(\sqrt N)\) for steps \(O(N^{-1})\). Countable first derivatives may need only the first raw-center moment and the centered pin moment; a second derivative is not required for (7). Preserve the exact source scalar and the physical first-order heat change.

The new physical channel changes the joint branch ensemble. Re-establish any charge support and entropy interface actually claimed; do not import old branch probabilities. Global gauge invariance of this scalar channel does not imply invariance under a corner-only rotation: the full potential contains mixed corner/boundary terms. Do not assert preservation of the corner representation projectors. The actual deleted-boundary support argument may still supply a fresh rank interface using the new ensemble bounds. It is acceptable for the first result to prove only the full physical record and potential-source theorem, with the new rank interface clearly left to subsequent work.

## Deliverable

Give a complete proof or a precise failed step in new messages, with explicit constants or sufficient uniform rank exponents and independently checked domains. The hoped-for gain is a sublinear-work measurement and summable reference response for the original commutator-potential coefficient. It does not by itself prove full reference factorization, the main rank inequality, a thermal limit, or the low-temperature law. Send a frozen ready-to-read file set to the root; do not commit.
