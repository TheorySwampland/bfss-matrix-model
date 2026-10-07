# Gaussian inertia count review

**Verdict: pass.** Lacia read every paragraph and all 22 numbered displays of [the complete source](gaussian-inertia-count39.md), checked its normalization, constants, physical domain, and scope, and found no mathematical correction. The source has 327 lines. Its final provenance-only paragraph was read after the complete mathematical audit.

The frozen source SHA-256 is 93d9d83508b5989290a1678316edf67fe7aac6c9867cb1cca27ac09dd91a88dc.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread for this continuation. This collaborator independently checked the proposed resolvent mechanism and bridge calculation during shared development, then audited the entire written source. The complete [Gaussian gap source](uniform-gaussian-inertia-gap32.md), [kinetic bridge source](gaussian-bridge-gibbs-localization33.md), and [moment obstruction](low-inertia-moment-obstruction38.md) were also read. Their operative covariance, uniform-background, coefficient-space, and scope assertions were checked, and the original [actual Gibbs moment, (22)](growing-charge-gibbs-energy30.md) was rechecked. The Gaussian gap theorem remains an established input; this review does not claim its independent rediscovery.

## Statement and normalization

Displays (1)–(2) distinguish the traceless eigenvalue index from the scalar mode included in the later matrix-space trace. The real Hermitian orthonormal eigenbasis also forms a complex orthonormal basis of the full matrix space, so its dimension is \(N^2\), with no extra real-dimension factor. Scalar components of \(A_I\) do not affect the commutators.

The constants \(c_*\), \(p_N\), \(J_*\), and \(a_*\) agree with the proof. In particular, \(J_*=\lceil256\exp(1)\rceil\) is an absolute count threshold, independent of the inertia scale \(e_N\). The range of (4) is correctly empty when \(N^2-1<J_*\), while the positive-part estimate (3) remains meaningful for every allowed eigenvalue index.

The Gaussian perturbation is the original nine-tuple with covariance \(\gamma/N\) in each real traceless coordinate. Display (5) uses the original kinetic coefficient \(1/(2N)\) and only a finite kinetic mean. No coefficient-space dimension, carrier normalization, or Gaussian replacement of the physical density is inserted.

## Probability mixture

The trace and identity convention in (6) give exactly \(1\le Z_v\le N^2\). The identity vector contributes weight one to \(Z_v\) and \(I_N/N\) to \(S_v\).

For (7), the characteristic function of a standard real Gaussian is \(\mathbb E e^{iug}=e^{-u^2/2}\). The exponent \(\sqrt{2s}\) therefore produces \(e^{-s(a_i-a_j)^2}\) on each matrix entry, giving precisely the stated one-generator heat channel. Products of independent conjugation mixtures are again probability mixtures. The finite-dimensional Trotter limit remains in the compact convex hull of conjugation operators.

The Gamma weight in (8) has total mass one for every \(v>0\). Its integral consequently remains a probability mixture of unitary conjugations. Existence of a representing probability law for the final channel is sufficient; no differentiated or background-independent choice of that law is used.

The full-basis completeness identity gives

\[
\sum_aK_v(b_a)b_a
=\mathbb E\!\left[U\sum_ab_aU^*b_a\right]
=\mathbb E[U\,\overline{\operatorname{Tr}U}].
\]

The superoperator trace of conjugation by \(U\) is \(|\operatorname{Tr}U|^2\). Positivity of \(S_v\) follows separately from its weighted-square definition. These facts prove (9) with unnormalized traces and no factor of \(N\). As a normalization check, at \(A=0\), one has \(Z_v=N^2\) and \(S_v=NI_N\), saturating the asserted bound.

## Resolvent derivative

The energy identity (10) follows from the commutator Dirichlet form and

\[
(1+t\lambda)^{-p}-(1+t\lambda)^{-p-1}
=t\lambda(1+t\lambda)^{-p-1}.
\]

The scalar eigenvector contributes zero to \(Q_w\) and \(E_w\). The two product terms in the squared-commutator estimate give the coefficient four in (11), for arbitrary complex test matrices. Thus \(Q_w\) is positive and bounded by \(4\sqrt{Z_{p+1}}\) on matrix Hilbert–Schmidt space.

Differentiating the trace of the smooth resolvent power gives the gradient in (12). The two occurrences of \(A_I\) in the inertia operator produce the factor two. No derivative of a selected eigenbasis or spectral projection is required, so eigenvalue collisions introduce no exceptional locus. The gradient is traceless Hermitian, as required by the original ambient coordinates.

Combining the operator bound with positivity gives \(\sum_I\|Q_wA_I\|^2\le4\sqrt{Z_{p+1}}E_w\). The fourth-root derivative therefore has exactly the factor in (13):

\[
|\nabla Z_p^{1/4}|^2
\le p^2t\sqrt{Z_{p+1}/Z_p}\,(1-Z_{p+1}/Z_p)
\le p^2t.
\]

Since \(1\le Z_{p+1}\le Z_p\), the displayed expression is well defined everywhere. Integration along a straight segment proves the global Lipschitz estimate with constant \(p\sqrt t\), independent of rank and background norm.

## Gaussian count

The established Gaussian gap theorem applies conditionally on every deterministic \(X\). On its good event, each traceless resolvent summand is at most \(2^{-p_N}\). On the exceptional event, the fourth root is at most \(\sqrt N\). The choice of \(p_N\) gives \(N^2 2^{-p_N}\le1/(16N^2)\), so (14) bounds the mean strictly below two for all \(N\ge2\).

The stated Gaussian logarithmic Sobolev normalization yields the Herbst variance proxy \(\sigma^2L^2\), with concentration exponent \(r^2/(2\sigma^2L^2)\). Substituting \(\sigma^2=\gamma/N\) and \(L^2=p_N^2/(c_*\gamma)\) gives exactly the coefficient in (3). The function is globally smooth and Lipschitz; no conditioning of this concentration inequality on the gap event occurs.

On the closed event \(\lambda_j\le c_*\gamma/p_N\), at least \(j\) traceless summands have weight at least \((1+1/p_N)^{-p_N}\ge\exp(-1)\). Including the scalar summand gives (15). If the resulting fourth-root threshold is at most two, (3) is simply the trivial probability bound one. Above two, the mean estimate and concentration prove its positive-part expression.

For \(j\ge J_*\), that threshold is at least four. Subtracting two leaves at least half the threshold, and squaring gives the constant \(a_*=c_*/(8\sqrt{\exp(1)})\) in (4). The original exceptional probability has already paid for the global mean estimate. Adding it back would unnecessarily weaken the growing-count bound and is not part of this proof.

## Physical bridge

In (16), \(\tau=2p_Ne_N/(c_*N)\) gives the bridge covariance parameter \(\gamma=\tau/2\) and exactly the threshold \(c_*\gamma/p_N=e_N/N\). The Gaussian midpoint remains an arbitrary deterministic traceless tuple, so the estimate is uniform over both free-kernel endpoints. The closed bad set is Borel and is covered by the preceding non-strict Gaussian estimate.

The scalar kernel bound in (17) gives the Schur norm bound because the free heat kernel has total mass one in each variable. The equality \(\|JK_\tau\|^2=\|K_\tau JK_\tau\|\) uses \(J^2=J\). The low-kinetic projection estimate then follows from the bounded inverse free semigroup on \([0,\Lambda]\). None of these steps interprets pointwise kernel domination as an operator-order inequality.

Tensoring these scalar operators with the complete coefficient identity preserves their norms. The cutoff, free semigroup, and kinetic spectral projection commute with the combined gauge action. Their restrictions therefore act on the original physical multiplicity space without a fermion or carrier factor.

The Hilbert–Schmidt triangle inequality in (18) remains valid for a density that does not commute with any of the projections. The complement satisfies \(\operatorname{Tr}\rho(1-P_\Lambda)\le\operatorname{Tr}\rho T/\Lambda\). Squaring with the two-term bound gives the displayed factors two.

For the choice (19), \(2\tau\Lambda=a_*N\sqrt j/(2p_N^2)\). The other term is exactly

\[
\frac{2\operatorname{Tr}\rho T}{\Lambda}
=\frac{16e_Np_N^3}{a_*c_*\sqrt j}
\frac{\operatorname{Tr}\rho T}{N^2},
\]

which proves (5). The argument uses only bounded multiplication and spectral projections, together with the finite kinetic mean. It never estimates the interacting energy of a sharply projected bad-set state. No ordinary Dirichlet boundary assertion is needed or claimed.

## Actual state and scope

The actual Gibbs specialization (20) retains the prescribed positive mass, quartic term, complete signed Yukawa operator, full fermion space, external carrier, and unrestricted charged multiplicity trace. The original growing-charge moment theorem supplies the uniform \(O(N^2)\) kinetic mean for precisely this representation budget. Substitution gives (21), with the stated temperature and representation uniformity.

Condition (22) makes \(e_Np_N^3/\sqrt{j_N}\) tend to zero. The exponential term also tends to zero, since \(N/p_N^2\to\infty\) and \(j_N\ge J_*\). Having at least \(j_N\) traceless inertia eigenvalues at most the threshold is exactly the event \(\lambda_{j_N}\le e_N/N\), including equality. The same deduction applies to any family with the stated kinetic-mean bound.

The final scope is correct. The proved scale is \(j_N\gg e_N^2(\log N)^6\); the sharper fixed-threshold Gaussian estimate and the scale \(j_N\gg e_N^2\) remain unproved. The fixed-index obstruction concerns different quantifiers and is consistent with this result. Neither actual fixed-index suppression nor a charged-to-singlet comparison follows here. No geometric cover, conditional Gibbs replacement, interacting-kernel positivity, prescribed rank or mass limit, or low-temperature conclusion is asserted. No outstanding correction remains within the stated theorem.
