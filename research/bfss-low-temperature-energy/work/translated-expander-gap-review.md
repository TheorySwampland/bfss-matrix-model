# Translated expander gap review

Lacia independently checked all twenty-one equations of [Translated expander gap](translated-expander-gap.md), together with its input rectangular commutator estimate in [Gibbs expander separation](gibbs-expander-separation.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The deterministic gap theorem, its localization corollary, and the physical center compensation pass. No mathematical correction is required.

The result supplies a finite family of uniformly bounded spectator translations and a gauge-invariant localization with controlled energy, entropy, and averaged charge. It does not establish a full enlarged-group singlet embedding or the conditional recovery cost discussed at the end of the source.

## Translation and cap

The adjoint expander inequality extends from Hermitian to complex matrices by writing a matrix as \(H+iK\). The mixed real Hilbert–Schmidt term vanishes because the inner product of two Hermitian matrices, or of two anti-Hermitian matrices, is real. Scalar and traceless matrix spaces remain orthogonal under the tuple map \(([B_I,T]+\delta_I T)_I\). Therefore the scalar gap is exactly \(|\delta|^2\), while the traceless gap is at least \((\sqrt g-|\delta|)^2\). The source's bound \(|\delta|\le\sqrt g/8\) makes the scalar gap the smaller one.

The translation grid satisfies

\[
32n/q\le J\le256n/q,\qquad
|b_j|\le\sqrt g/16,\qquad
\max_j\sum_{k\ne j}|b_j-b_k|^{-2}
\le4992J/g.
\tag{1}
\]

For the last constant, \(h^{-2}=192s^2/g\), the lattice shell contains at most \(26\ell^2\) points, and summing at most \(s\) shells gives \(26\cdot192s^3/g\). The upper estimate for \(J\) uses \(s\le2(32n/q)^{1/3}\). Both estimates have slack.

For a normalized approximate intertwiner \(Z\), the rectangular commutator calculation yields

\[
\left\||Z|-q^{-1/2}1\right\|_{\rm HS}^2\le4e/g.
\tag{2}
\]

This uses positivity of \(|Z|\); the identity \(2(1-\sqrt{1-v})\le2v\) is valid for the entire possible interval \(0\le v\le1\). Capping singular values at \(2/\sqrt q\) loses squared Hilbert–Schmidt norm at most \(16e/g\). The elementary scalar estimate is

\[
x^2-4t^2\le4(x-t)^2\quad(x\ge2t),
\tag{3}
\]

whose difference is \(3x^2-8xt+8t^2>0\).

The cap also decreases the intertwiner defect. For the selfadjoint block matrix with off-diagonal block \(Z\), functional calculus with the odd one-Lipschitz saturation function replaces \(Z\) by its capped version \(W\). In an eigenbasis of that block matrix, each commutator entry is multiplied by a divided difference of magnitude at most one. This is an exact Hilbert–Schmidt commutator contraction and requires no operator-Lipschitz assertion. Both block commutator norms have the same factor two, so the resulting rectangular defect has no additional constant.

## Frame estimate

The overlap identity has the correct sign:

\[
[B_I,W_j^*W_k]+(b_{j,I}-b_{k,I})W_j^*W_k
=W_j^*E_{k,I}-E_{j,I}^*W_k.
\tag{4}
\]

The two terms on its right each have tuple norm at most \(2\sqrt{e/q}\). The translated adjoint gap consequently gives

\[
\|W_j^*W_k\|_{\rm HS}^2
\le\frac{16e}{q|b_j-b_k|^2}.
\tag{5}
\]

With \(e\le g/32\), every capped intertwiner has squared norm at least \(1/2\). The positive frame operator on \(\mathbb C^n\) therefore has trace at least \(J/2\). Its diagonal squared-trace contribution is at most \(4J/q\); its off-diagonal contribution is bounded by (1) and (5). This verifies

\[
\frac{J^2}{4n}
\le\frac{4J}{q}+\frac{79872eJ^2}{gq},
\qquad
e\ge\frac{gq}{638976n}.
\tag{6}
\]

The first term is at most \(J^2/(8n)\) because \(J\ge32n/q\). The stated threshold \(2^{-20}gq/n\) is strictly smaller than the final lower bound and is at most \(g/32\). Finite-dimensional minimizers therefore give the contradiction used in the theorem. The reasoning also covers \(q=1\), where the traceless expander condition is vacuous but the separated scalar translations still provide the frame obstruction.

Scaling the entire spectator tuple and every translation by \(\Lambda\), then applying the result to \(A/\Lambda\), proves the claimed squared-gap scaling exactly.

## Localization and domain

The least singular value \(\sigma_j(A)\) is one-Lipschitz in the tuple Hilbert–Schmidt norm. Conjugating \(A\) by \(U\in SU(n)\) sends a test matrix \(Z\) to \(UZ\), so it leaves \(\sigma_j\) unchanged. For the capped positive parts \(u_j\), their squared sum is everywhere at least \(r^2/4\). Weak differentiation of the normalized vector \(u/|u|\) gives

\[
\sum_j|\nabla\chi_j|^2
\le\frac{\sum_j|\nabla u_j|^2}{\sum_j u_j^2}
\le\frac{4J}{r^2}.
\tag{7}
\]

The real tuple metric agrees with the kinetic normalization in the source. Thus coefficient \(1/(2M)\) gives the IMS error \(2J/(Mr^2)\), and substitution of \(J\le256n/q\) and \(r^2=2^{-20}g\Lambda^2q/n\) gives precisely \(2^{29}n^2/(Mg\Lambda^2q^2)\).

There is no regular-value assumption at the boundary \(\sigma_j=r/2\). To verify the Dirichlet range, first take a compactly supported smooth form vector \(v\). Approximate \(\chi_jv\) by cutting away the strip \(0<\sigma_j-r/2<\varepsilon\). On this strip \(\chi_j\le2(\sigma_j-r/2)/r\); the extra derivative is consequently bounded independently of \(\varepsilon\) and tends to zero in \(L^2\) by dominated convergence. The resulting functions have compact support in the open set \(\{\sigma_j>r/2\}\), where ordinary smoothing applies. Approximation in the global form domain then proves the statement for arbitrary form vectors. Finite matrix-valued multiplication potentials cause no extra boundary term. This proves the needed Dirichlet statement even when the threshold is a singular value of \(\sigma_j\).

For a density matrix, the map \(v\mapsto\bigoplus_j\chi_jv\) is an isometry. Pinching only its finite label gives the entropy inequality

\[
S(\rho)\le H(p)+\sum_jp_jS(\rho_j).
\tag{8}
\]

Finite initial entropy already makes every positive-weight branch entropy finite: purify \(\rho\), apply the single operator \(\chi_j\) to each branch, and use concavity of the reference-system entropy. Its conditional states have the same spectra as \(\rho_j\) and average to the original reference state, giving \(\sum_jp_jS(\rho_j)\le S(\rho)\). Thus the source's positive-mass oscillator argument is sufficient but not necessary for this finiteness statement. All potential terms commute with the cutoffs, so the complete Yukawa operator remains included in the IMS identity.

Gauge-invariant multiplication strongly commutes with the corner group action, hence with its Casimir spectral projections. Consequently the averaged identity

\[
\sum_jp_j\operatorname{Tr}\bigl(b(C_2)\rho_j\bigr)
=\operatorname{Tr}\bigl(b(C_2)\rho\bigr)
\tag{9}
\]

holds for every nonnegative Borel function \(b\), including infinite values by monotone convergence. The source correctly distinguishes this exact averaged identity from an unsupported bound on every individually normalized branch.

The separate tube-heat review agent independently checked the localization equations, the cutoff-truncation proof of the Dirichlet range, entropy finiteness, and the unbounded nonnegative Casimir identity. That audit found no defect and did not assume that the input density commutes with the Casimir.

## Physical scope

The compensating center shifts \(-qv_j/M\) and \(nv_j/M\) preserve the total trace and give exactly the translated cross operator. Their squared radius is \(nq|v_j|^2/M\), and multiplying by the physical regulator coefficient \(Mm^2/2\) gives \(m^2nq|v_j|^2/2\). Scalar shifts leave every internal commutator unchanged.

The bounded-expander input therefore has classical spectator quartic cost \(O(Mq\Lambda^4)\) and spectator plus relative-center mass cost \(O(m^2Mq\Lambda^2)\). These bounds do not include quantum localization, rotor kinetic energy, cross interaction, or full-group induction. The final proposed balance at \(\Lambda=(n/q)^{1/6}\) is explicitly conditional on an additional recovery estimate and is not used as a proved conclusion. The theorem supplies no normal chart, potential-Hessian estimate, rank-pressure comparison, or target thermal limit.
