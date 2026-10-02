# Tensor color amplification review

All twenty-eight equations of [Tensor color amplification](tensor-color-amplification.md) pass this independent audit. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and final source were read. The [Gibbs moment argument](interacting-rank-control.md#gibbs-moment) was separately checked for the claim that an actual fixed-positive-mass Gibbs state meets the source hypotheses.

The result concerns a complete ambient product state. It proves exact entropy amplification, exact preservation of an extensive occupation window in the auxiliary-vacuum variant, and an explicit change in the interacting energy. The examples of both error signs are physical source singlets; the target singlet constraint remains unresolved. No statement about the actual Gibbs error sign or the existence of the planar limit follows.

## State and domain

In source (1), the two families are orthogonal, have unit Hilbert–Schmidt norm, and contain

\[
k^2(n^2-1)+(k^2-1)=k^2n^2-1
\]

elements. Thus every target traceless color is included. The auxiliary bosonic and fermionic counts follow by multiplying this identity by \(9\) and \(16\).

For an invariant input, the mean in source (2) is a fixed vector in the nontrivial adjoint representation and therefore vanishes. An invariant bilinear form on the real adjoint representation is a scalar multiple of its trace form; spatial invariance then gives the factor \(\delta_{IJ}\). A normalized density matrix on the bosonic \(L^2\) space cannot have zero total radius expectation, since that would require support at the measure-zero origin. Consequently \(c>0\).

The bosonic map is a unitary dilation on each of the \(k^2\) full source coordinate spaces. It introduces no delta-function restriction. The graded tensor convention in the source ensures that distinct fermion factors anticommute. Because each factor is even, the ordinary density-matrix tensor product represents the corresponding even CAR product state and has additive entropy. Both auxiliary states are pure, proving source (4).

The auxiliary exterior vacuum can be constructed using eight complex annihilators per color,

\[
b_j^r=\frac{\psi_{2j-1}^r+i\psi_{2j}^r}{\sqrt2}.
\]

The auxiliary color group acts by a real orthogonal matrix on the index \(r\), without mixing creation and annihilation operators. Its exterior vacuum is therefore even and color invariant. No spatial invariance of this chosen vacuum is required. Its two-fermion covariance is proportional to \(\delta_{rs}\), as used in the Yukawa calculation.

The assumed finite kinetic expectation and fourth bosonic moment imply finite target form energy: the target kinetic term is a finite sum of dilated source kinetic terms and Gaussian terms, the quartic potential is bounded by a rank-dependent constant times the fourth radius moment, and the finite-dimensional Yukawa matrix is at most linear in the radius. At positive mass this linear term is infinitesimally form bounded relative to the quadratic regulator. The ambient form realization is consequently well defined on these states. Source (6) expressly uses this ambient expectation, rather than treating a nonsinglet state as a vector in the prescribed singlet Hilbert space.

The actual regulated singlet Gibbs state has the required symmetries because the Hamiltonian and singlet projector commute with fermion parity, gauge transformations, and spatial rotations. Finite heat and energy traces give finite entropy. The positive-mass form estimate controls the kinetic and first radius expectations.

For the fourth moment, the local argument cited above uses \(f_R=r^2/(1+r^2/R^2)\). Its integration-by-parts estimate and the pointwise bound \(\|F_n(x)\|\le C_n r\) give

\[
\frac{nm^2}{4}\langle f_Rr^2\rangle
\le
\sqrt{\langle H_{n,m}^2\rangle}
\sqrt{\langle f_Rr^2\rangle}
+C_{n,m}.
\]

The second energy moment is finite by the heat trace at a smaller inverse temperature. The right-hand constant is independent of \(R\), so this quadratic inequality bounds \(\langle f_Rr^2\rangle\) uniformly. Monotone convergence proves the fourth moment. This argument does not square a quadratic-form inequality and does not assume a mass-uniform constant. It supports the source's actual-Gibbs assertion.

## Color and energy

An independent tensor-algebra check starts with

\[
[t_a\otimes s_\mu,t_b\otimes s_\nu]
=\frac12[t_a,t_b]\otimes\{s_\mu,s_\nu\}
+\frac12\{t_a,t_b\}\otimes[s_\mu,s_\nu].
\]

With the prescribed trace normalization, the structure constants in the complete basis are

\[
F_{a\mu,b\nu,c\rho}
=\frac12\left(f^n_{abc}d^k_{\mu\nu\rho}
+d^n_{abc}f^k_{\mu\nu\rho}\right),
\qquad
F_{a\mu,b\nu,0r}
=\frac{\delta_{ab}}{\sqrt n}f^k_{\mu\nu r}.
\]

The second term records an interaction with the auxiliary color sector; that sector is not closed away by the product ansatz.

For a copy coordinate scaled by \(a\), the target kinetic coefficient relative to its source coefficient is \(1/(ka^2)\), and the regulator coefficient is \(ka^2\). Both equal one exactly when \(a^2=1/k\). For an auxiliary coordinate of variance \(\delta/k\),

\[
\langle p^2\rangle=\frac{k}{4\delta},\qquad
\left\langle\frac{p^2}{2kn}\right\rangle=\frac1{8n\delta},
\qquad
\left\langle\frac{knm^2x^2}{2}\right\rangle
=\frac{nm^2\delta}{2}.
\]

These verify the quadratic terms of source (6) and (21), including their auxiliary multiplicity. At \(\delta=c\), the auxiliary frequency is \(1/(2nc)\).

For the Yukawa term, two fermions in different factors leave an odd expectation in at least one even factor. Two fermions in one factor with the boson elsewhere leave a zero bosonic mean. The remaining same-copy contraction is precisely source (7), and its boson contributes \(k^{-1/2}\). Terms with an auxiliary boson have zero expectation, and the auxiliary fermion covariance cannot contract a color-antisymmetric structure constant. Therefore the complete Yukawa expectation is

\[
\langle F_M\rangle
=\frac{\mathcal C_k}{\sqrt k}\langle F_n\rangle.
\]

The full source fermion sector and every auxiliary fermion have been retained in this calculation.

For the quartic normalization, one unordered spatial pair has coefficient \(n/2\) and Gaussian commutator expectation \(2n(n^2-1)c^2\). There are \(36\) unordered pairs, giving

\[
V_{\rm G}(n,c)=36n^2(n^2-1)c^2,
\]

as in source (5).

All target coordinates in the \(\delta=c\) construction have covariance \(c/k\). A fourth moment differs from that of the matching Gaussian only when all four coordinates belong to one source copy. The \(3+1\), \(2+1+1\), and \(1+1+1+1\) partitions vanish through a singleton mean, while the \(2+2\) partition is fixed by the covariance. Auxiliary fourth cumulants vanish. Source (8) then gives the same-copy coefficient

\[
\frac{M}{n}\,k^{-2}\operatorname{Tr}s_\mu^4
=\frac1k\operatorname{Tr}s_\mu^4.
\]

This proves source (9) with the full target Gaussian term \(V_{\rm G}(kn,c/k)\). It also proves the complete energy formula (6).

The completeness identities in source (10) yield the three contractions in source (11). In particular, the mixed one is

\[
S_{\mathcal A\mathcal B}
=\frac{d}{n}
\sum_{\mu,r>0}\|[s_\mu,s_r]\|_{\rm HS}^2
=\frac{2kd}{n}(k^2-1).
\]

Since the full target adjoint Casimir is \(2kn\),

\[
S_{\mathcal A\mathcal A}
=2kn(k^2d)-S_{\mathcal A\mathcal B}
=\frac{2kd}{n}(k^2d+1).
\]

The auxiliary contraction is \(2k(k^2-1)/n\). Counting the mixed contraction twice gives \(2kn(k^2n^2-1)\), the required full-color result.

For general \(\delta\), the three Gaussian contributions have respective coefficients

\[
36c^2d(k^2d+1),\qquad
72d(k^2-1)c\delta,\qquad
36(k^2-1)\delta^2.
\]

The same-copy fourth-cumulant correction is unchanged. This independently proves source (22); setting \(\delta=c\) gives (9).

Explicit orthonormal-matrix contractions were also evaluated at \((n,k)=(2,2),(2,3),(3,2),(3,3)\). All three contractions in (11), and both completeness sums underlying the quartic calculation, agreed with the analytic formulas.

## Attenuation and doubling

For the eigenvalues of a unit Hilbert–Schmidt norm Hermitian matrix, Cauchy–Schwarz gives \(\operatorname{Tr}s_\mu^4\ge1/k\), while the \(\ell^p\) norm inequalities give \(\operatorname{Tr}s_\mu^4\le1\) and \(|\operatorname{Tr}s_\mu^3|\le1\). Summing over \(k^2\) basis matrices proves source (12), hence (13)–(14). These are coefficient bounds; they do not supply a nonzero error for every particular input or prevent cancellation.

For normalized Pauli matrices, each fourth trace is \(1/2\). Only the identity has nonzero cubic trace, equal to \(1/\sqrt2\). Thus \(\mathcal Q_2=2\) and \(\mathcal C_2=1/\sqrt2\). Direct substitution gives

\[
V_{\rm G}(2n,c/2)-V_{\rm G}(n,c)
=108n^4c^2.
\]

This verifies source (15), and subtraction of four source energies gives (16). Under the hypotheses of (17), the auxiliary quadratic contribution is \(O(1)\), because \(nc\) converges to a positive finite value and \(m\) is fixed. Dividing by \(n^2\) proves (17) with exactly the stated coefficients.

## Intrinsic embedding

For \(X=sA\otimes I_k\), the induced bosonic metric is

\[
\operatorname{Tr}_{kn}(dX)^2=ks^2\operatorname{Tr}_n(dA)^2.
\]

Combining its inverse with the target kinetic coefficient \(1/(2kn)\) gives the factor \(1/(k^2s^2)\) in source (18). The matrix trace and rank-dependent quartic coefficient give \(k^2s^4\); the regulator gives \(k^2s^2\).

For the retained normalized tensor-identity fermion, write \(\psi=\chi\otimes I_k/\sqrt k\). Its two normalization factors cancel the color trace \(k\), leaving the Yukawa coefficient \(s\). Setting \(s=k^{-2/3}\) then gives the common kinetic, quartic, and Yukawa factor \(k^{-2/3}\), while

\[
k^2s^2m^2=k^{-2/3}(mk^{2/3})^2.
\]

This verifies (19), including the effective mass. These are intrinsic metric identities; a proper lower-dimensional linear subspace has zero ambient Lebesgue measure and does not support a nonzero ambient \(L^2\) trial vector.

If all fermions are retained, \([sA\otimes I_k,t_a\otimes s_\mu]=s[A,t_a]\otimes s_\mu\), and \(\operatorname{Tr}s_\mu s_\nu=\delta_{\mu\nu}\) makes the Yukawa term diagonal in \(\mu\). The auxiliary \(I_n\otimes\mathfrak{su}(k)\) commutes with the background. This proves source (20) and its interpretation as \(k^2\) fermion copies sharing one bosonic coordinate.

## Occupation window

Let \(J\) be the Hilbert-space isometry consisting of the \(k^2\) source dilations and the fixed auxiliary vacua. Under the dilation, the target frequency-one oscillator decomposes into the \(k^2\) source oscillators and the auxiliary oscillator:

\[
Q_M=\sum_\mu Q_n^{(\mu)}+Q_{\rm aux}.
\]

At \(\delta=1/(2n)\), each auxiliary coordinate has variance \(1/(2kn)=1/(2M)\). Thus its auxiliary state is the exact frequency-one ground state, including its zero-point subtraction, and

\[
Q_MJ=J\sum_\mu Q_n^{(\mu)}.
\]

This operator intertwining is stronger than equality of expectations. The \(k^2\) commuting source occupations are each at most \(Kn^2\) on the specified product support, so their sum is at most \(Kk^2n^2=KM^2\). This proves the exact support statement (23) and leaves both the entropy formula and interaction coefficients unchanged.

## Physical input and cutoff

The pure fermion exterior vacuum already proves that the finite-dimensional fermion singlet projector \(\Pi_n^F\) is nonzero. Gauge transformations commute with spatial rotations and parity, so this projector commutes with both. Its normalized projector density is an even, spatially invariant physical singlet state.

The anisotropic Gaussian bosonic wavefunction depends only on the nine invariant quantities \(\operatorname{Tr}X_I^2\), so it is itself a gauge singlet. Spatial averaging produces the covariance \(c=\bar\sigma/n\), preserves the scalar quartic expectation, and leaves the bosonic mean zero. The independent constant fermion state then gives exactly zero Yukawa expectation. For each unordered spatial pair, the quartic expectation is \(d\sigma_I\sigma_J\). This proves (24).

The algebra determining the positive error is

\[
36\bar\sigma^2-\sum_{I<J}\sigma_I\sigma_J
=\frac12\sum_I(\sigma_I-\bar\sigma)^2.
\]

Together with (17), it gives the factor \(3/2\) in (25). For the isotropic mixture, covariance averages linearly but the quartic averages \(\sigma^2\), so (17) gives

\[
108\bigl((\mathbb E\sigma)^2-\mathbb E\sigma^2\bigr)
=-108\operatorname{Var}(\sigma),
\]

as in (26). Both source families have finite entropy: the bosonic oscillator energy is finite, and the Gibbs entropy bound for the unrestricted finite-dimensional oscillator controls the spatial average; the fermion factor is finite dimensional.

For the squeezed Gaussian, put \(z=\tau_\sigma^2\). Its nonzero oscillator probabilities are

\[
p_{2j}=\sqrt{1-z}\binom{2j}{j}\left(\frac z4\right)^j.
\]

Summing the binomial generating series proves (27), and differentiation gives

\[
\langle Q\rangle=\frac{z}{1-z}
=\frac{(2\sigma-1)^2}{8\sigma}.
\]

For the anisotropic state, define

\[
\Lambda(\theta)=
\sum_{I=1}^9
\frac12\log\frac{1-\tau_{\sigma_I}^2}
{1-\tau_{\sigma_I}^2e^{2\theta}}.
\]

Then \(\langle e^{\theta Q_n}\rangle=e^{d\Lambda(\theta)}\), \(\Lambda(0)=0\), and \(\Lambda'(0)=\sum_Iq(\sigma_I)\). If \(K\) exceeds this last quantity, a sufficiently small fixed positive \(\theta\) has \(\Lambda(\theta)<K\theta\), proving an \(e^{-c_0n^2}\) occupation tail. Differentiating the generating function, or slightly decreasing its exponential margin, controls every fixed polynomially weighted tail. The finite mixture is handled componentwise. The spatial average has the same occupation distribution because \(Q_n\) commutes with spatial rotations.

The cutoff argument also controls the unbounded Hamiltonian moments. Write \(D=9d\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
L=T_n+\frac n2R^2=Q_n+\frac D2.
\]

Integration by parts on Schwartz functions gives

\[
\frac{n^2}{4}\|R^2\psi\|^2
\le \|L\psi\|^2+\frac D2\|\psi\|^2
\le C\|(Q_n+D+1)\psi\|^2.
\]

This proves the radial estimate stated in the source with a dimension-independent constant. For the tail vector \(\chi=\mathbf1_{\{Q_n>Kn^2\}}\psi\), the right-hand side is exponentially small times a polynomial in \(n\). The elementary commutator estimate gives \(0\le V_n\le nR^4\), so the pure tail quartic form is negligible. The cross term is bounded by Cauchy–Schwarz, using either the positive quartic form or \(\|V_n\psi\|\le n\|R^4\psi\|\); the Gaussian eighth moment grows only polynomially in \(n\). The kinetic and radius terms obey the corresponding quadratic oscillator bounds. Normalization changes every required expectation by the same negligible order.

The cutoff commutes with gauge transformations, spatial rotations, and bosonic parity. Projecting each Gaussian vector, normalizing it, and then performing the average or mixture therefore gives exact physical source singlets with zero Yukawa expectation and the same leading moments. The auxiliary-vacuum construction preserves the target window by (23). At \(k=2\), changing \(\delta=c\) to \(1/(2n)\) changes the mixed quartic by \(O(dc\,|\delta-c|)=O(1)\), the auxiliary quartic by \(O(n^{-2})\), and the auxiliary quadratic expectation by \(O(1)\). These estimates use the positive finite limits of \(nc\). Hence the strictly signed limits survive, proving (28) and the accompanying fixed-window claim.

## Singlet scope

The complete product state is invariant under the diagonal embedded \(SU(n)\). This does not imply trivial total \(SU(kn)\) charge. Haar conjugation averaging preserves energy and yields a commuting density matrix, but it need not remove charged irreducible sectors or preserve the original entropy exactly. Projection onto the trivial representation is a different operation and requires its own normalization, energy, and entropy analysis.

The source therefore correctly stops before a target singlet variational comparison. Its signed examples exclude a universal subplanar error or a universal favorable sign for this product construction on all admissible source inputs. They do not assign either sign to the actual Gibbs input, exclude correlated constructions, or resolve any of the prescribed thermal limits.
