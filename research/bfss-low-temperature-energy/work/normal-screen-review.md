# Normal screen review

The source [normal-screen.md](normal-screen.md), equations (1)–(33), passes this independent audit. The result consists of a connection estimate for the original finite-degree oscillator carrier, a quartic estimate under arbitrary one-particle contractions, and a separate static adaptive-oscillator construction. The adaptive derivative, normal-tube support, and full interacting comparison remain unproved. This review does not combine the fixed-degree derivative estimate with the squeezed-state energy estimate.

The complete [entry](../ENTRY.md), the source, and [normal-screen-frame.md](normal-screen-frame.md) were read. The frame has its own [independent review](normal-screen-frame-review.md). A second reviewer, `character_obstruction_check`, independently derived the flavor-average inequality, its mean-color coefficient bound, and the normal-to-orbit derivative contribution. The present review additionally checks the common coordinate rotation, arbitrary-contraction comparison, Gaussian-polar argument, and static compressed oscillator.

## Flavor average

The Casimir in source (1) is the full \(U(n)\) Casimir, including the scalar generator. Replacing it by the \(SU(n)\) Casimir alone would omit \(\ell^2/n\). The denominator in (3) requires \(r\ge2\), as stated and as satisfied by \(r=8q\).

For the traceless flavor expansion \(K_j^0=\sum_{v>0}C_{jv}\otimes f_v\), partial trace gives the exact identity

\[
\sum_{j,v>0}C_{jv}^2
=\operatorname{Tr}_{\mathrm F}\sum_jK_j^2-r\sum_jA_j^2
\le ra1.
\]

The adjoint representation of \(U(r)\) on traceless Hermitian flavor matrices gives precisely \((S_{\mathrm F}-1/r)/(r^2-1)\) in the two-particle average. On a symmetric pair, its flavor swap equals the color swap. The coefficient identity in source (8) has no missing transpose: for Hermitian color basis elements,

\[
\operatorname{Tr}\!\left[(t_u\otimes t_v)(C\otimes C)S_{\mathrm C}\right]
=\operatorname{Tr}(t_uCt_vC).
\]

Consequently the real symmetric coefficient matrix is that of \(\Psi(X)=\sum CXC\). Since \(\Psi(1)\le ra1\) and \(\Psi\) is self-adjoint for the Hilbert–Schmidt inner product, its Hilbert–Schmidt operator norm is at most \(ra\). Diagonalizing this coefficient matrix bounds the normal-ordered swapped pair term by \(ra(c_\alpha+n\ell)\). The negative unswapped term is bounded by \(a\ell\), because

\[
\mathcal P\!\left(\sum C\otimes C\right)
=\sum d\Gamma(C)^2-d\Gamma\!\left(\sum C^2\right)
\ge-ra\ell.
\]

These checks reproduce source (3), including its signs and its denominator. They are operator inequalities on the fixed Schur sector; no independence from the corner state or any fermionic spectator is needed.

## Connection derivative

The structural mean-color bound in source (15) follows from a directional estimate, without summing the Hilbert–Schmidt norm over all corner directions. The frame gives

\[
\|iV^*DV[H]\|_{\mathrm{HS}}
\le12\pi\sqrt{q/c}\,\|H\|_{\mathrm{HS}}.
\]

Normalized flavor partial trace has Hilbert–Schmidt norm \(r^{-1/2}\). The resulting real linear map from corner variations to Hermitian color matrices therefore has squared operator norm at most \(144\pi^2q/(rc)\). Its coefficient frame has exactly the Gram bound required in source (2). In particular, this step introduces no factor counting the \(O(n^2)\) corner directions.

Differentiating an isometry has an extrinsic contribution. With \(K_j=iV^*D_jV\) and \(B_j=(1-VV^*)D_jV\), the exact degree-sector decomposition is

\[
\sum_j\|D_j\Gamma_{\mathrm s}(V)\psi\|^2
=\left\langle\sum_jd\Gamma(K_j)^2
+d\Gamma\!\left(\sum_jB_j^*B_j\right)\right\rangle.
\]

The two terms belong to orthogonal sectors with zero or one particle in the complementary one-particle space. The summed frame derivative controls the second term by \(a\ell\). Source (16) includes this contribution; its \(2a\ell\) is a valid upper bound. No second occupation moment is used.

The one common coordinate rotation \(g\in U(8q)\) acts on the two oscillator orientations by \(g\) and \(\overline g\). Each marginal has the required Haar average. The squared triangle inequality for the two derivatives requires neither independent rotations nor a product state. Thus the common rotation is compatible with source (19). Its stated rank restriction and \(c_\alpha\ge n\ell/2\) reduce the derivative cost to \(C C_\lambda/(qc)\) after the kinetic coefficient. The physical cross-fermion factor is unchanged.

## Quartic and contraction

For an isometry, compression of the output color generators gives \(\sum_uK_u^2\le n1\) and mean-color Gram bound \(s/r\). Source (21) correctly includes the output one-particle term \(n\ell\), separately from the distinct-particle pullback. Its use of the flavor-average lemma is therefore valid even though the isometry need not preserve the color Casimir.

The universal oscillator estimate (23) does not require the original carrier's annihilation identities. Expanding \(2MZZ^*\) into its five displayed terms and using the squared Hilbert-space triangle inequality reduces the pair terms to \(\sum\|P_{ij}\psi\|^2\) and \(\sum\|P_{ij}^\dagger\psi\|^2\). Their exact difference is \(n\langle Q\rangle+n^2s\). Operator Cauchy–Schwarz for the two commuting flavor-current families bounds the annihilation term by half their Casimir sum. The identity \(\mathcal C_s=\mathcal C_n+(s-n)Q\) then proves (23). This verifies (24)–(26) without assumptions on correlations between orientations.

The contraction refinement (27)–(28) preserves the \(O(qn)\) vacuum term. Put \(R=(1-TT^*)^{1/2}\). The two auxiliary annihilator families are canonical, and their coordinate is exactly

\[
\widehat Z=TY+R\frac{c+d^\dagger}{\sqrt{2M}}.
\]

The input coordinate family and the auxiliary coordinate family each commute with their adjoints. They act on separate tensor factors. In the auxiliary vacuum, the second family therefore supplies an independent centered complex Gaussian position variable. Conditional Jensen for the convex function \(Z\mapsto\|Z\|_4^4\) proves (28), including when the input is entangled with other systems.

For clarity, the canonical output Casimir has one-particle contribution

\[
n\langle\widehat Q\rangle
=n\langle d\Gamma(T^*T)\rangle\le n\ell.
\]

Its distinct-particle normal-ordered expectation pulls back through \(K_u=T^*(t_u\otimes1_s)T\). Every other normal-ordered auxiliary term has zero vacuum expectation. These matrices still satisfy \(\sum K_u^2\le n1\) and the Gram bound \(s/r\). Hence the same (21) and (23) apply to the canonical output before Jensen. The passive dilation is only a proof device, not an enlargement of the actual trial-state space. Rescaling proves the stated \(\|T\|_{\mathrm{op}}^4\) extension.

The arguments begin on finite occupation sectors. The passive comparison stays within a finite total occupation sector, and the inequalities extend to mixtures with finite right-hand sides. Thus no unproved high-moment or domain assumption is hidden in this comparison.

## Gaussian and static oscillator

The independent Gaussian-polar inequality (29) also passes. For normalized square complex Ginibre matrices, the averaged singular-value moments are exactly \(\mathbb ES^2=1\) and \(\mathbb ES^4=2\). Interpolation gives \(\mathbb ES\ge1/\sqrt2\), and conditional Jensen accounts for the factor four. Proper-complex Gaussian Wick contraction gives the sum of the two squared partial-trace norms. Their Hilbert–Schmidt bounds contribute \(n+s\), while the covariance bound contributes \(\|T\|_{\mathrm{op}}^4/r\). As the source notes, this inequality alone would multiply the vacuum cost by \(n/q\); the contraction proof above avoids that loss.

For the static construction, \(F_A=V_A^*W_A^2V_A\ge\omega_0^21\), and the radial core gives \(\operatorname{Tr}F_A=O(nq)\). Since the normal complex dimension is \(8nq\), Cauchy–Schwarz gives \(\operatorname{Tr}\sqrt{F_A}=O(nq)\). The coordinate dilation is an exact Hilbert-space isometry with its determinant normalization. Its inverse coordinate map is \(T_A=V_AF_A^{-1/4}\), so its image remains in the normal fiber.

For an arbitrary conditional color state, Cauchy–Schwarz in the color-generator family gives \(\|R_\alpha\|_{\mathrm{HS}}^2\le c_\alpha\). The common flavor average yields \(R_\alpha\otimes1_r/r\). Therefore the excitation energy is at most

\[
\sqrt{\operatorname{Tr}F_A/r}\,\sqrt{c_\alpha},
\]

and summing the two orientations proves (32). Finally \(\|T_A\|_{\mathrm{op}}\le\omega_0^{-1/2}\); the contraction result proves (33), with the vacuum still of order \(qn\). No corner Schatten-four estimate is required.

## Scope

All audited bounds preserve conditional color correlations and retain the complete cross-fermion space. The common flavor average commutes with the retained color action and preserves total occupation. Its entropy assertion is the usual concavity statement for a mixture of unitary rotations, whenever the entropy is defined.

The source correctly leaves three issues open: derivatives of the adaptive dilation, the frame derivative on the squeezed state, and the normal-tube support and measure estimates needed for an actual global trial state. The dilation changes the reference oscillator occupation and Schur decomposition, so source (19) cannot be applied to it using the original \(C_\lambda\). Equations (32)–(33) are static fiber estimates, not a full-Hamiltonian or rank-convergence theorem. With these boundaries, the source is ready to freeze.
