# Ninety-third research batch

Physics Atlas #70 remains unresolved. This batch strengthens the actual thermal gauge estimate, supplies spatial lower bounds for two specified heat comparisons, replaces the point source by a bounded spin input, and derives quantitative core and binary capacity identities. None constructs an exact positive spectral atom or excludes every increasing-rank finite-mass sequence. The entry and original problem were reread in full; the published batch-92 state was inspected and the own-unit worktree was clean at continuation. New mathematical conclusions await independent review.

## A stronger joint thermal gauge estimate

The [invariant-moment theorem](../work/core-thermal-invariant-moment.md) uses positivity of the invariant tensor projection rather than a group concentration constant. For every positive color matrix $M$,

$$
\int[\operatorname{Tr}(M\operatorname{Ad}_g)]^k\,dg
=\operatorname{Tr}(M^{\otimes k}\Pi_k)\ge0,
\qquad
\int[\operatorname{Tr}(M\operatorname{Ad}_g)]^k\,dg
\le\frac{\operatorname{rank}\Pi_k}{d}\operatorname{Tr}M^k,
\quad d=N^2-1.
$$

Traceless projection of permutation contractions gives $\operatorname{rank}\Pi_k\le {!k}$. The exact exponential generator is still the actual unitary integral $J_N$ from batch 92, so the moment comparison remains usable beyond the subcritical derangement-series interval.

For the full Gaussian thermal density put $M=\operatorname{Tr}_{\rm spin}(I+K^2)$, with $0\preceq M\preceq16I$. Spectral clipping is permitted by the positive quadratic form $I-(\operatorname{Ad}_g+\operatorname{Ad}_g^T)/2$. Combining it with the displacement inside one Haar integral gives, for every $p>0$ and $b\ge0$,

$$
\boxed{
\int e^{-b(N^2-|\operatorname{Tr}g|^2)}
|\operatorname{Tr}(\rho_KU_g)|^p\,dg
\le
\inf_{0\le\lambda\le2p}
\exp\!\left[\operatorname{Tr}(\lambda I-pM/8)_+\right]
J_N(b+\lambda).
}
$$

The complete lower spectral tail of $M$ remains. This is optimal within the stated clipping and scalar-moment comparison family, not a claim of optimality for the exact Haar integral. A second option retains the average of the scalar moment generator over every eigenvalue.

The simple consequence

$$
\int|\operatorname{Tr}(\rho_KU_g)|^p\,dg
\le(1+r_8)e^{-r_8},
\qquad
r_8=\frac18\operatorname{Tr}\min(M,8I)
\ge\frac1{16}\operatorname{Tr}(I+K^2),
\quad p\ge1,
$$

improves the previous total-mixedness exponent by a factor of eight at leading order. The actual frequency second moment gives a stronger radius version through an explicit convex envelope:

$$
r_8\ge d\,h_{1/2}(2t^2|y|^2).
$$

The function $h_{1/2}$ is the lower convex envelope of $\min(2\operatorname{sech}^2\sqrt z,1)$ and is specified by a unique tangent equation. It equals $2\operatorname{sech}^2\sqrt z$ after the tangent point. There is no maximum-matrix-norm premise and no change of Yukawa time.

The resulting physical heat estimate retains the original quartic phase, harmonic compensation and spatial integral. Proper full-color compressions enter by ordinary form restriction before the uncompressed Gaussian formula is used. The same estimate gives explicit thermal low-Casimir suppression. On the actual balanced Pauli tuple, the exact spectrum of $M$ gives

$$
\int|\operatorname{Tr}(\rho_KU_g)|\,dg
\le e^{vm^2}J_N(2-v),
\qquad
N=2m,\quad
v=\tanh^2\!\left(2t|y|\frac{\sqrt d}{N}\right).
$$

Its leading deficit tends to $3/4$ as $v\to1$; a distinct $L^2$ optimization has limiting deficit $0.4534334\ldots$ for the norm. These retain the actual zero-frequency thermal modes.

## What the retained determinant adds

The [determinant refinement](../work/core-thermal-determinant-refinement.md) compresses the full determinant to adjoint dimension while retaining the anisotropic color matrix:

$$
|\operatorname{Tr}(\rho_KU_g)|
\le
\det_d\!\left[I-\frac1{64}
(I-\operatorname{Ad}_g)^TM(I-\operatorname{Ad}_g)\right]^4.
$$

A log-determinant tangent and the positive moments give an additional extensive quadratic gain under an explicit mixedness cap. For a scalar commuting covariance, a direct Schur expansion determines the exact weak-mixedness rate. These results go beyond a mean logarithmic correction, which alone would have the wrong Jensen direction for a Haar upper bound.

There is also a precise limit on uniform Gaussian bounds. At full mixedness, restricting the actual Haar integral to a uniform eigenangle arc gives

$$
\int|\operatorname{Tr}(\rho_0U_g)|\,dg
\ge
\frac1{4^NN!}
\exp\!\left[-\left(8\log2-\frac{133\zeta(3)}{4\pi^2}\right)N(N-1)\right].
$$

Thus a universal estimate $e^{-c\operatorname{Tr}(I+K^2)+o(N^2)}$ must have

$$
c\le\frac{\log2}{2}-\frac{133\zeta(3)}{64\pi^2}
=0.09347079\ldots.
$$

This rules out the coefficient $1/8$ for arbitrary Gaussian covariances. It does not prove that $1/16$ is optimal, and it does not exclude a stronger estimate using additional BFSS thermal geometry. The note also gives an explicit counterexample to scalarizing the color determinant envelope and separates an abstract moment obstruction from actual Haar examples.

## A limit of the minimum-inertia comparison

The [minimum-inertia phase theorem](../work/core-minimum-inertia-phase-floor.md) tests the new clipped and spectrum-retaining moment estimates inside the full spatial phase. Every scalar majorant in the stated family, including pointwise parameter optimization and Haar-Hölder combinations, is at least $J_N(b_y+2)$. Near an anisotropic Pauli anchor, the true commutant exposes soft inertia directions that are controlled by the perturbation radius rather than the large anchor radius.

A Gaussian perturbation calculation pays the complete ambient volume and gives the exact quartic mean $1+(8/9)x^2\eta^2+(4/9)\eta^4$. The actual full fermion factor and harmonic compensation remain in the argument. On one explicit gauge-invariant scalar patch $D_{N,x}$ at every fixed $x\ge100$, the resulting comparison obeys

$$
\forall t>0,\ \forall\ell\ge0:\qquad
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1{N^2-1}\log\mathcal C_N(t,\ell;D_{N,x})
\ge\frac1{10}.
$$

The time and oscillator parameter are fixed before the rank limit; rank-dependent choices are not covered. The patch lies in the scalar/high-color allowed region, but its occupation by the actual source is not proved. This is a floor for the value of the specified upper comparison. It leaves the exact gauge integral, the full inertia spectrum, other selected domains and the true compressed heat open. It identifies why using the least inertia in every gauge direction can lose too much information.

## A spatial contribution to the coherent comparison

The [coherent spatial theorem](../work/core-coherent-spatial-phase-lower.md) extends the actual Pauli ground contribution from its orbit to a full-dimensional neighborhood. It keeps the positive coherent expansion, original noncommuting matrix exponential, quartic potential, orbital displacement and spatial volume together.

Its transfer tool is a center-value bound for Hilbert-valued polynomials on any centrally symmetric star body $K\subset\mathbb R^n$:

$$
\int_K\|P(z)\|^2\,dz
\ge
\binom{n/2+\lfloor D/2\rfloor}{\lfloor D/2\rfloor}^{-2}
\operatorname{Vol}(K)\|P(0)\|^2,
\qquad \deg P\le D.
$$

Truncating the positive coherent sum and approximating the actual exponential makes this applicable with degree proportional to $d$. An operator-norm-capped perturbation body has at least half the Euclidean ball volume and controls the original quartic increment. The resulting loss is $e^{O(d)}$ at fixed parameters, with no Fock-dimension loss.

For the actual uncompressed Golden--Thompson comparison $\mathcal C_N$, a fixed Pauli neighborhood yields

$$
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1d\log\mathcal C_N(t,\ell;\Omega_N)
\ge
\gamma t-\frac{27}{2}\log t-O_\ell(1),
\qquad \gamma>6.89,
$$

at large $t$ and fixed oscillator parameter $\ell$. Rank is taken to infinity first. A positive linear rate also holds for $\ell=o(t)$. The domain must contain the specified neighborhood. This is a lower bound for the right side of an upper comparison, not a lower bound for the physical heat trace; no arbitrary color compression or source-capture conclusion follows.

Oscillator parameters comparable to $t$ are not excluded by this Pauli argument. A separate conditional all-parameter criterion asks for an actual ground seed with a uniform exponential invariant weight and $2(G-U_0)>81/(4x^2)$. The Pauli family fails that last criterion, so the conditional theorem does not close the remaining oscillator regime.

## A finite-core zero-resolvent certificate

The [core certificate](../work/core-zero-resolvent-certificate.md) replaces the unresolved boundary error in the compact Birman--Schwinger route by a power-controlled approximation. Let $R$ be a certified intrinsic exterior onset, $V=\beta R^{-2}\zeta_R^2$, and $\mathcal K_R=\sqrt V(H+V)^{-1}\sqrt V$, defined first through the actual energy space. For the genuine physical Dirichlet operator on the ball of radius $2L$,

$$
\boxed{
0\preceq\mathcal K_R-\mathcal K^D_{R,L}
\preceq2^{14}(R/L)^4I,
\qquad L\ge4R.
}
$$

The error has no additional rank factor. Its proof uses the accepted exterior coefficient $81/32$, a compact-source weighted moment and the exact energy-projection identity. The entire global zero kernel remains the eigenvalue-one channel.

If $d_0=\dim\ker H$ and $g_R$ is the next compact spectral gap, the finite-core level gives the explicit certificate

$$
g_R\ge
\frac{\lambda_{d_0+1}(H^D_{2L})}
{\lambda_{d_0+1}(H^D_{2L})+\beta/R^2}
-2^{14}(R/L)^4,
\qquad
\beta=\frac{81}{32}+\frac{\pi^2}{8}.
$$

An alternative uses the exact whole-zero image compression and supplies a two-sided gap interval. Together with the preceding bridge, a positive quantitative gap controls the actual reduced Hardy constant by $CR^2/g_R$. The exterior onset and finite-core level still require useful rank bounds. No all-time trace-capacity integrability follows merely from this operator-norm certificate.

## A bounded spin source for the point response

The [point-source theorem](../work/point-bounded-spin-source.md) eliminates the cubic-position moment from the actual resonant source budget. Exact total-rotation averaging, including every Spin(9) multiplicity, evaluates the whole-atom term as $-3\Psi/5$. The rank-two fermion contraction $\mathcal B_2$ then gives

$$
\mathcal Y=(\sqrt H-q)^2\mathscr P(r^2/2)\Psi
=\mathscr P(2I-\mathcal B_2/4)\Psi,
\qquad
\|\mathcal B_2\|\le18d,
\qquad
\|\mathcal Y\|^2\le\frac{81}{4}d^2-4.
$$

Here $\mathscr P$ is the complete sixteen-charge resonant projection, and the entire energy atom is retained in deriving its cancellation. The cubic and fermion responses are exactly proportional to this same $\mathcal Y$ plus their explicitly evaluated atom terms.

Consequently the actual filtered source satisfies

$$
\boxed{
\|X_{q,\delta}\|
\le\frac32(1+\sqrt{1+2\delta})(N^2-1).
}
$$

There is no upper position or potential moment in this estimate. A bounded functional-calculus representation also gives a localized commutator bound and an explicit absolute Gram-error budget. The result is an upper norm bound; it gives neither decay of the resonant response nor a positive lower captured fraction. Increasing the transport floor can still leave that response inside the core.

## Binary capacity under boundary motion

The [capacity shape-flow theorem](../work/binary-capacity-shape-flow.md) differentiates the actual constrained global zero capacity in a fixed basis of the whole kernel:

$$
\mathsf A_R'=-\frac12\mathsf N_R^*\mathsf N_R,
\qquad
(\mathsf A_R^{-1})'
=2\mathsf K_R\mathsf W_R^{-1}\mathsf K_R
+\frac12\mathsf E_R^*\mathsf E_R.
$$

The first term is the radial resistance. The second is the flux orthogonal to the actual zero-trace range. Its integral is nonzero positive semidefinite on every radius interval when the whole kernel is nonzero; in the one-dimensional kernel case it is strictly positive as a scalar. The proof uses the actual nonconstant quartic multiplication operator: a fixed finite angular trace space would have to be invariant under that multiplication, which is impossible.

For the one-dimensional invisible branch, the observed capacity ratio obeys a paid Riccati identity,

$$
\theta_R'
=2k\sqrt R\,\theta_R(k\theta_R-1)
+\nu_R\theta_R+O(R^{-1/4}),
\qquad \nu_R\ge0.
$$

Sustained leading cancellation would force $\theta_R\to1/k$ and hence

$$
\int_R^{R+L/\sqrt R}\nu_s\,ds\longrightarrow0
\quad\text{for every fixed }L>0.
$$

A future eventual lower bound $\nu_R\ge2k\delta\sqrt R$ would instead give the required strict coefficient $\limsup\theta_R\le(1-\delta)/k$. No such quantitative lower bound is proved. The transverse direction defining $\nu_R$ is the actual datum complement, whereas $\mathsf E_R$ uses the true-trace complement; these cannot be identified. Thus qualitative nonzero resistance does not close the binary matching problem.

## Remaining target

The strongest gauge estimate must still control the complete spatial phase on the actual source cover. The new spatial lower bounds identify concrete limitations of specified comparisons and oscillator regimes, while leaving other geometry, chronology, compression and source depletion available.

The rank route now has a finite-core spectral target with an explicit boundary remainder, but still needs quantitative exterior onset and core-level growth. The point route has a bounded source with known rank cost, but still needs its near-energy off-atom size and outside-core occupation. The binary route has an exact flow and a necessary leakage condition for cancellation, but still needs a strict asymptotic leakage coefficient.

The original target remains exact positive point spectrum at increasing rank and finite nonzero mass. All Spin(9) sectors, both fermion parities and the prescribed canonical domain remain in scope.

## Provenance

The root and four route leads developed seven derivation notes with focused helpers. The only new primary-source input is the all-rank permutation spanning statement in [Collins--Śniady, arXiv:math-ph/0402073v1, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073v1), read at the source. Its traceless derangement consequence and the new physical estimates are derived in the linked notes. The preceding Gaussian trace and Haar-rate formulas retain their batch-92 provenance.

Root read the completed derivation notes for synthesis; only affected earlier interfaces receive forward notices. The Markdown style skill remains applied. No AGENTS file was changed, AGENTS2.md was not read, and no other research unit or forum was consulted. Focused algebra and document checks are not independent mathematical certification or numerical spectral certificates.

## Documentation check

Scoped checks passed for eight complete new Markdown files and additions to eight existing files: 64 local links to 23 targets, fourteen explicit heading anchors, 218 display pairs and 200 unique ordered equation tags. Raw UTF-8 bytes, control bytes and final newlines were checked before joining only new prose. Scoped whitespace, math delimiters and braces, nested environments, paired delimiter commands, tables and command escapes passed. A missing addition sign, a command escape and an anchor were corrected; the final raw-byte pass also removed a carriage return introduced by a formula edit. Every route lead and helper completed. These checks establish document integrity, not independent mathematical certification; unchanged proofs were not broadly re-audited.

## Publication

Research commit [e3bd875](https://github.com/TheorySwampland/bfss-matrix-model/commit/e3bd875f59ca4dd463218237a172b4a93e707660) contains exactly sixteen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. Every route lead and helper completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
