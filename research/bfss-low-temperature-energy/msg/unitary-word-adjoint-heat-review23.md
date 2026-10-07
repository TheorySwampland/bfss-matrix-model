# Unitary word adjoint heat review

Lacia independently read the entire final [source](unitary-word-adjoint-heat23.md), including all seventeen numbered displays and every surrounding paragraph. The full [entry](../ENTRY.md) and [problem](../input/problem.md) were already read in this research assignment. This review treats the previously established ambient confinement inequality and original-singlet energy bound as inputs, as the source explicitly does. It checks the new mixing, frame, derivative, physical-space, domain, and normalized heat arguments in full. No additional reviewer was spawned, and no source, canonical file, status, journal, or commit was changed.

**Verdict.** All seventeen displays pass, with no correction required. The result is an actual local adjoint multiplicity heat upper bound with the prescribed full same-rank singlet denominator. The stated \(O(N\log N)\) and \(O(N^{3/2}\log N)\) costs are correct in their respective cap regimes. The source does not establish Gibbs localization or an unrestricted charged comparison, and its scope statements preserve that distinction.

## Domain and mixing

Equations (1)–(3) use a genuine operator-norm cap. Each \(\operatorname{ad}_{X_I}\) is self-adjoint on complex Hilbert–Schmidt space and has norm at most \(2\|X_I\|_{\rm op}\), so \(0\le\mathcal I_X\le36R^2I\). Thus nonempty \(\Omega\) implies \(g<36R^2\), making the displayed \(\delta\) strictly between zero and one. The inertia inequality is gauge invariant, continuous, and open; the cap also gives \(\sum_I\operatorname{Tr}X_I^2<9NR^2\). Complexification of the real Hermitian inertia estimate is legitimate. No Hilbert–Schmidt cap is silently substituted for the operator cap.

The invariant external-adjoint realization in (2) is the multiplicity space: the complex adjoint is irreducible and self-dual, and \(\operatorname{Inv}(V_\lambda\otimes V_{\rm adj})\) has dimension one for \(\lambda=\mathrm{adj}\) and zero otherwise. Consequently its trace omits the isotypic factor \(d=N^2-1\).

In (4)–(5), the nine paired adjoint actions have total weight one half. Laziness therefore makes \(\Phi_X\) positive as a Hilbert–Schmidt operator, with spectrum in \([0,1]\). The identity

\[
I-\Phi_X=\frac1{36}\sum_I
(2I-\operatorname{Ad}_{U_I}-\operatorname{Ad}_{U_I^*})
\]

gives the exact commutator-square coefficient. For \(|t|\le2\), \(2|\sin(t/2)|\ge\sin(1)|t|\); the cap puts every eigenvalue difference divided by \(R\) in this interval. This proves the stated gap \(\delta=\sin^2(1)g/(36R^2)\), without a rank loss. Unitality and trace preservation make the scalar and traceless subspaces fixed reducing spaces, and give \(\Phi_X^L-P_0=E_X^L\).

## Frame and derivative

Equations (6)–(7) consistently use unnormalized vectorization, so \(\|U_w\|_{\rm HS}^2=N\), the completely depolarizing Choi matrix is \(I/N\), and \(S_X\) is the Choi matrix of the word channel. The reshuffling estimate loses at most \(N\), since the superoperator acts on an \(N^2\)-dimensional space. The choice of \(L\) gives

\[
r^{L-1}\le(4N^4)^{-1},\qquad
Nr^L\le(4N^3)^{-1}.
\]

Both the spectral enclosure for \(S_X\) and the exact Parseval identity follow. Neither uses a chosen eigenvector frame.

For (8), a word derivative has at most \(L\) insertions. Cauchy–Schwarz over insertions, Duhamel's formula, and Hilbert–Schmidt Bessel inequality give \(L^2/R^2\). At any one insertion only its letter's spatial index contributes, so summing all \(9d\) coordinates introduces no extra factor nine. Tensoring with the fermion or another auxiliary fiber leaves this Bessel estimate unchanged.

In (9), each coordinate differentiates two adjoint actions, each of norm at most \(2/R\), with coefficient \(1/36\). This gives \(1/(9R)\) and the summed bound \(d/(9R^2)\). Every differentiated channel kills the scalar matrix and has traceless output. Thus all \(L-1\) undifferentiated factors in the product derivative contract by \(r\), including terms at the ends. Choi reshuffling again contributes \(N\), producing exactly \(N^2dL^2r^{2L-2}/(9R^2)\) after squared summation.

The resolvent integral in (10) has norm integral \(\tfrac12\lambda_{\min}(S)^{-3/2}\), hence the constant \(\sqrt2N^{3/2}\). Combining this with \(\|B^*\|^2\le3/(2N)\) yields the normalization contribution

\[
\frac{N^4dL^2r^{2L-2}}{3R^2}
\le\frac{dL^2}{48N^4R^2}.
\]

The other derivative piece is at most \(2NL^2/R^2\). Applying the two-term squared-norm inequality gives \(4N+d/(24N^4)\), then the convenient \(8N\) bound in (11). All coordinate sums and both Choi losses are present; no power of \(N\) is missing. The shorter mixing length used in this complete source is sufficient for these exact constants. The parameters \(R,g,L\) are fixed during differentiation.

## Physical space and form

Under simultaneous conjugation, \(U_w\) and \(S^{-1/2}\Psi\) both transform on their matrix factors by \(\operatorname{Ad}_V\). Their Hilbert–Schmidt contraction in (12) cancels that external action, leaving precisely the original fermion covariance. Every word component is therefore an ordinary physical singlet. The full-matrix Parseval identity can be restricted to traceless source inputs without requiring \(S^{-1/2}\) itself to preserve tracelessness.

The frame acts on the external matrix factor and commutes pointwise with the full fermion operator. Together with \(W^*W=I\), this preserves all multiplication expectations, including the signed Yukawa term. There is no projection to a fermion vacuum or replacement of the interacting potential.

At fixed rank, the bounded region has bounded polynomial matrix potentials, so the Dirichlet form domain is the stated invariant part of \(H_0^1(\Omega)\) with finite fibers. The smooth frame maps compact smooth source vectors into compact smooth target vectors. The uniform derivative bound (11) and \(\|W\|=1\) make this map continuous in the \(H^1\) norm. Haar averaging preserves compact support inside the invariant open set and supplies equivariant approximants. Thus the extension to the full Dirichlet form domain is valid on arbitrary open \(\Omega\), with no boundary regularity or frame extension across the boundary. Zero extension and Rellich compactness give compact resolvent.

The product-rule estimate in (13) divides the derivative bound by the original kinetic coefficient \(2N\), giving exactly \(4(1+\varepsilon^{-1})L^2/R^2\). The ambient inequality \(T\le H_{N,m}+32d/m^2\) survives tensoring and Dirichlet restriction, so the last form bound and its scalar \(a\) follow. The argument does not assume a charged Gibbs kinetic bound, and uses the full Cartesian derivatives of equivariant vectors, retaining their angular connection costs.

## Heat normalization and rate

The min–max direction in (14) is correct. For the target direct sum of \(K\) singlet copies,

\[
\lambda_j^{\rm target}
\le(1+\varepsilon)\lambda_j^{\rm source}+a.
\]

With \(\vartheta=\beta/(1+\varepsilon)\), this implies \(e^{-\beta\lambda_j^{\rm source}}\le e^{\vartheta a}e^{-\vartheta\lambda_j^{\rm target}}\). Summing gives the factor \(K\), and Dirichlet min–max then enlarges the singlet trace to the full original trace. This is a spectral comparison; no operator-monotonicity assertion for exponentials is used. The external invariant source trace introduces no additional \(d\).

For \(0<\varepsilon\le1\), the shifted inverse temperature remains in \([\beta_-/2,\beta_+]\). Integrating the established full-singlet energy bound gives

\[
\log Z_s(\vartheta)-\log Z_s(\beta)
\le\mathcal E_{m,I}N^2\vartheta\varepsilon.
\]

This reproduces every term and factor in (15), with the prescribed mass, rank, and original temperature in the denominator.

For fixed \(R,g\), \(L=O(\log N)\) and \(\varepsilon=L/(RN)\to0\). Substitution in (15) yields the displayed \(NL/R\), \(L^2/R^2\), and \(L\log19\) terms, proving (16). If \(R^2=K_0N\), then \(L=O(N\log N)\), \(\varepsilon=O(\log N/\sqrt N)\), and the largest term is \(NL/R=O(N^{3/2}\log N)\); the other terms are \(O(N\log^2N)\) and \(O(N\log N)\). This proves (17). The radial domain stated afterward is a subset of that operator-cap domain, so its adjoint heat bound follows by ordinary Dirichlet monotonicity.

The empty-domain convention and \(\log0=-\infty\) are consistent throughout. The final assertions correctly remain local: the argument supplies no heat concentration in \(\Omega\), no small-inertia-complement estimate, no unrestricted adjoint comparison, and no higher-representation or mass-uniform theorem. The source and this completed review are frozen for handoff.
