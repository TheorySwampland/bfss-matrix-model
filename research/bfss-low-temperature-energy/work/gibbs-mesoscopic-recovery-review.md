# Gibbs mesoscopic recovery review

The complete [Gibbs mesoscopic recovery source](gibbs-mesoscopic-recovery.md), equations (1)–(23), passes this independent review. The construction retains every charge of the actual radially localized Gibbs corner and produces one finite-energy density matrix in the full output singlet space. For \(q=\lceil\sqrt n\rceil\) and \(k=o(n^{1/4})\), its energy allowance is \(Cn^2\theta_N\), its entropy loss is \(Ckn\), and its pressure comparison has error \(C\theta_N\), where \(\theta_N=((1+k)^4/n)^{1/14}\). The constants have the stated fixed-positive-mass and compact-temperature scope. No rank-sequence limit is established.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [deleted-corner shape theorem](deleted-corner-charge-shape.md) and its [review](deleted-corner-charge-shape-review.md), [moment recovery theorem](moment-screen-recovery.md), and [growing rank recovery](growing-rank-recovery.md) were read. The actual-input accounting was checked against the complete [interacting rank control](interacting-rank-control.md), [screening control](screening-control.md), [adaptive partial screen](radial-screen-control.md) and its [review](radial-screen-review.md), and the radial-localization source and [review](radial-core-review.md). The four complete cutoff, corner, orbit, and multiplication source/review pairs were already read in the [preceding assembly review](mesoscopic-normal-recovery-review.md); their unspecialized formulas were checked again in the moment application. The ambient positivity and heat-trace bounds were checked against [Operator audit](operator-audit.md#positivity) and [Pressure limit](pressure-limit.md#bound-at-fixed-mass).

## Equation audit

| Source equation | Result and check |
| --- | --- |
| (1)–(3) | Pass. The input is the actual complete singlet Gibbs state. The corner form is ambient, and the shape, geometric rank, and parameter conditions are stated separately. In particular \(4q\ge9k\) and \(9q\le n\) imply the valid shape index range \(9k<n\). |
| (4) | Pass. Radial localization, deletion, and moment recovery give the energy and entropy bounds on the same output state. Their linear combination gives the stated dimensionless functional bound. |
| (5)–(7) | Pass. The explicit rank choice satisfies every condition eventually. The pressure normalization is justified also when the finite-rank pressures are negative. The energy statement concerns the trial state. |
| (8)–(10) | Pass. The actual Gibbs IMS state retains full singlet support; its energy, functional, and separate entropy estimates follow from the supported IMS error and positive oscillator occupation. No unbounded-energy continuity argument is used. |
| (11)–(12) | Pass. The Haar deletion identities apply to the localized invariant state, and the boundary oscillator entropy gives all stated corner bounds with constants uniform in the deleted rank. |
| (13)–(16) | Pass. The continuous relative-center constraint fixes the correct zero-sum weights. Sectorwise degree bounds, followed by commuting charge compression under the radial cutoff, give precisely the three moment scales and the finite charge-entropy bound. |
| (17) | Pass. The full oscillator energy retains its unbounded degree term. The corner Gram error and full orbit action require no moment beyond the displayed first Casimir and second degree moments. |
| (18) | Pass. The original Yukawa norm is bounded on the common radial support. Conditional positive corner energies are averaged before the uniform input energy bound is used. |
| (19)–(20) | Pass. The geometric coefficient has order \(z^{-2/7}\), and both the moment kinetic allowance and the multiplication allowance have order \(z^{1/7}\) after normalization. |
| (21) | Pass. Charge pairing, finite spatial localization, and countable concavity lose at most \(H(p_\lambda)+\mathbb E\log d_\lambda+\log J\). Output charge images need not be orthogonal. |
| (22) | Pass. The bounds include integer rounding in \(q=\lceil\sqrt n\rceil\), and give the claimed \(1/14\) exponent and \(k=o(n^{1/4})\) range. |
| (23) | Pass as an independent conditioning lemma. The exact two-block functional identity gives the displayed ambient-trace bound. It is not used in the all-charge theorem. |

## Actual radial state

Let \(u\) be the exterior probability, \(p=1-u\), and \(w\) the Gibbs expectation of the nonnegative IMS multiplication error. The radial source supplies \(u\le e^{-\gamma_0N^2}\) and \(w\le CN^{-2}e^{-\gamma_0N^2}\), with one radius coefficient fixed throughout the compact temperature interval. Both conditional states are actual full singlets in their Dirichlet form domains.

The exact energy IMS identity and nonnegativity of the exterior form give

\[
E(\tau_N)\le\frac{E(\rho_N)+w}{p}.
\]

The existing Gibbs bound \(E(\rho_N)\le CN^2\) therefore makes its one-sided excess exponentially small. For the dimensionless functional, entropy localization and the exterior Gibbs variational bound give

\[
\mathcal F_{N,\beta}(\tau_N)
\ge\log Z^s_{N,m}(\beta)-\frac{h(u)+\beta w}{p}.
\]

The separate entropy comparison in source (10) is also valid. The frequency-one number operator has the same kinetic coefficient as \(H_{N,m}\), so it has the same IMS error. Its nonnegativity yields

\[
u\langle Q_N\rangle_{\tau_{N,\mathrm o}}
\le\langle Q_N\rangle_{\rho_N}+w.
\]

The oscillator maximum-entropy bound then controls the exterior entropy, including all \(8(N^2-1)\) complex fermions. Solving the binary entropy-localization inequality gives exactly the second line of (10). The loss is bounded by \(CN^2u\log(e/u)\). Since this function is increasing in \(u\) on the relevant interval, the bound on \(u\) gives \(CN^2(1+\gamma_0N^2)e^{-\gamma_0N^2}\); decreasing the positive exponent proves the last line. This argument needs no control of an unbounded observable by trace-norm distance.

## Deletion and charge transfer

The localized state is fully gauge invariant, so the exact Haar corner coefficients remain applicable even though it is not a Gibbs state. Its radial support gives \(\langle R^4\rangle\le4K^2N^2\). The corner quartic excess is therefore at most \(2K^2kN\). The complete fermion norm bound gives \(|\langle F_N\rangle|\le8\sqrt K\,N^2\) on this support, so the Yukawa coefficient error is at most \(32\sqrt K\,kN\). The kinetic and mass coefficients do not increase their positive terms. This independently verifies the energy part of (11).

Color isotropy gives the boundary mean occupation as \((N^2-n^2)/(N^2-1)\) times the full mean occupation. The latter remains \(O(N^2)\) after radial localization by the positive-occupation IMS identity. Thus the boundary entropy is \(O(kN)\), and subadditivity gives the corner entropy comparison. Since \(n\ge N/2\), these scales may be written with \(kn\), as in the final theorem. The same bounded rank ratio supplies the rank-\(n\) corner oscillator bound.

The shape theorem is applied with its necessary continuous relative \(U(1)\) constraint. Discrete center neutrality alone would not justify subtracting a determinant weight while preserving the two tails. Here the physical singlet is neutral under the actual relative generator, so the boundary weights have exactly zero total \(U(n)\) weight and match the corner weights without a determinant shift.

For \(q\ge\lceil9k/4\rceil\), clipping at \(8q\) leaves at most \(9k\le4q\) rows in each signed bosonic partition and width at most \(8q\) in each fermionic partition. The selected conjugate carrier consequently exists for every actual charge. Its bosonic degree is \(L_q(\lambda)\), with no Casimir cutoff.

The degree and occupation operators have common representation/occupation sectors on the embedded-\(U(n)\)-invariant space. There,

\[
0\le L_q\le Q_{AB}\le Q_B,
\qquad L_q^2\le Q_{AB}^2\le Q_B^2.
\]

The square inequality uses commuting sector eigenvalues. It may be evaluated on the smaller full-singlet space even though the boundary number operator need not preserve that smaller space. The established actual Gibbs moments give the first and second degree moments.

The radial multiplier need not commute with \(Q_B\), and the application does not assert that it does. It commutes with the corner-only group action because the total radius splits as \(R_A^2+R_B^2\). Thus it commutes with the corner charge projectors and the positive observables \(C_2,L_q,L_q^2\). The bound \(0\le\chi_{\mathrm c}^2\le1\) transfers each of their original Gibbs moments with at most the factor \(p^{-1}\). Since \(p\) is eventually bounded below, this proves the three uniform bounds in (15). The remaining inequality

\[
H(p_\lambda)+\sum_\lambda p_\lambda\log d_\lambda
\le S(\tau_B)
\]

is the exact full-singlet charge-entropy inequality, applied after radial localization. It bounds the complete charge distribution without truncation.

## One state in every charge

The moment theorem uses one Gaussian frequency \(\omega_\lambda\asymp a^{-2}(1+L_q(\lambda)/n)\) on the complete real normal space for each fixed charge. This frequency is constant in the corner coordinate. Every skew normal-connection generator therefore annihilates that branch's Gaussian, including when it mixes cross, spectator, and relative normal directions. Different charges have different frequencies only as different classical branches of the construction.

At every finite degree, the full occupation-band tail estimate gives the same Gram lower bound \(1-e^{-2n}\), because \(\omega_\lambda\) is chosen before estimating the polynomial tail. The estimate is vectorwise and introduces no charge-count or carrier-dimension factor. Each flavor branch has its own finite-dimensional Gram inverse. There is no inverse Gram on an infinite direct sum of different Gaussian spaces.

The conservative rectangular and spectator gap bounds and the full cutoff radius are common to all charges. Their upper radius scale is the one required by the deterministic multiplication estimate, and their strict tube inclusion is the one required by the geometric isometry. Each branch is residual-equivariant before flavor averaging and hence maps into the full output singlet Hilbert space.

The original corner fermion factor remains external to the Gram and normal map. Pointwise isometry consequently intertwines every original corner multiplication operator, including the even corner Yukawa operator. This remains true for correlations between the corner charge, its original fermions, and the screen. The orbit estimate uses the full physical fermion representation, with bounds independent of \(L_q(\lambda)\), and retains the complete projected normal drift. No fermion sector has been omitted to obtain the degree-moment estimate.

## Averaged kinetic and multiplication cost

The full normal oscillator has ground energy proportional to \(nq\), but its excitation degree cannot be dropped when charges are unbounded. For degree \(L\), the normalized vertical bound is proportional to

\[
\frac1{a^2}(1+L/n)(nq+L).
\]

Using \(a^2\asymp\kappa^2\Lambda^2q/n\), expanding, and averaging gives

\[
\frac{C}{\kappa^2\Lambda^2}
\left[n^2+(n+n/q)\overline L+
\frac{\overline{L^2}}q\right].
\]

Division by \(n^2\) is exactly the first line of (17). The first Casimir moment controls the leading physical corner allowance:

\[
\frac1{2M}\frac{Cn\overline C}{qc}
\le\frac{Cn\overline C}{\Lambda^2q^2}.
\]

The unaveraged polynomial derivative bound is proportional to \((n/c)L^2\). Its Gram correction after the physical kinetic factor is at most \(Cne^{-4n}\overline{L^2}/(\Lambda^2q)\). Relative to \(n^2/\Lambda^2\), this is

\[
(ne^{-4n})\frac{\overline{L^2}}{n^2q},
\]

and the first factor is uniformly bounded. The remaining Gram and cutoff terms are absorbed by the constant part of the moment parameter. This verifies the second line of (17), including arbitrarily large individual charges.

The bosonic orbit allowance is the average of \(L(L+M-1)/(Mh)\). It gives precisely the first and second degree terms of the third line. The full fermion orbit estimate and geometric inverse-inertia traces contribute only its constant allowance. These checks require \(\overline C\), \(\overline L\), and \(\overline{L^2}\), and no higher charge moment.

The original corner positive terms must be averaged separately from these geometric errors. On the radial support, source (18) follows from

\[
\|F_n(A)\|\le24\sqrt{4K}\,n^2.
\]

The charge and invariant spatial-localization averages of the positive multiplication terms return exactly to their original expectations. The kinetic average differs only by the already accounted IMS error. Therefore the original uniform energy bound is invoked after averaging, not on a normalized conditional state. This is sufficient even if its conditional energy grows without bound along the charge list. The deterministic interaction estimate depends on support and exact marginal preservation, and is independent of the Gaussian frequency and degree.

Combining the actual moments gives

\[
\mathcal B\le C_{m,I}
\left(1+k+\frac{kn}{q^2}+\frac{k^2}{q}\right).
\]

Thus every coefficient in the moment theorem is uniform in the individual charges and their probabilities. No constant depending on a largest retained charge has entered.

## Countable mixture and entropy

Each nonzero normalized input charge block has finite entropy and finite positive corner forms: the input invariant decomposition has finite total entropy, and its positive form expectations are finite. Its charge carrier is finite dimensional and has finite degree. The reviewed weak derivative, zero-trace cutoff, and geometric half-density arguments therefore put every charge/spatial/flavor output branch in the actual physical form domain.

The final state is a countable sum of positive trace-class operators of traces \(p_\lambda\). These sum to one, so the series converges in trace norm. All energy estimates can first be applied to finite charge subsets with their original, unnormalized weights. Their right sides involve partial sums of positive input forms and moments, bounded by the corresponding full sums. This avoids introducing the energy of a normalized truncation as a new uniform hypothesis.

Every output branch lies in the closed physical singlet subspace. Since its Hamiltonian is nonnegative, positive spectral truncation and monotone convergence identify the mixture's form energy with the sum of the branch form energies. That sum is finite by the preceding averaged bounds. The positive-mass oscillator comparison then gives finite output entropy. In particular energy and entropy finiteness are established without assuming the entropy inequality to be proved.

The exact input entropy is

\[
S(\tau_A)=H(p_\lambda)+\sum_\lambda p_\lambda
\bigl(\log d_\lambda+S(\omega_\lambda)\bigr).
\]

Pairing within one charge leaves entropy \(S(\omega_\lambda)\). Spatial localization costs at most \(\log J\) on its average, and all subsequent branch maps are isometries followed by mixtures. Finite entropy concavity followed by grouping the remaining charge tail into one normalized state gives countable concavity. Discarding the nonnegative tail entropy and increasing the finite set yields

\[
S(\sigma)\ge\sum_\lambda p_\lambda S(\omega_\lambda)-\log J.
\]

This proves (21). Because distinct output charges can overlap, the classical input term \(H(p_\lambda)\) is correctly counted as a possible loss. The sum of that loss and the representation entropy is at most the original boundary entropy \(Ckn\). No entropy preservation across different Gaussian frequencies or orthogonal output-charge decomposition is assumed.

## Parameter and rank comparison

Let \(B=B_{n,k,q}\) and \(z=(q/n)B^2\). In the stated range, \(B\ge1\) and \(0<z\le1\), so the parameters in (19) satisfy every construction condition and \(\Lambda\ge1\). Writing \(t=z^{1/7}/4\), the original corner coefficient is \((1+t)^2/(1-t)^2\), whose excess is \(4t/(1-t)^2=O(z^{1/7})\). The geometric allowance satisfies \(\mathcal C\le Cz^{-2/7}\). Therefore

\[
\frac{\mathcal B\mathcal C}{\Lambda^2}
\le C_{m,I}z^{1/7},
\qquad
\Lambda^4\frac qn=B^2z^{-6/7}\frac qn=z^{1/7}.
\]

This verifies the energy estimate before the actual-input preprocessing errors are added. Entropy and energy are bounded on the same output state, so their linear combination gives the functional estimate in (4).

For \(q=\lceil\sqrt n\rceil\), rounding gives \(\sqrt n\le q\le2\sqrt n\). If \(k=o(n^{1/4})\), then \(k\le q\) eventually, and

\[
B\le1+3k\le3(1+k),\qquad
z\le18(1+k)^2n^{-1/2}.
\]

Consequently \(z^{1/7}\le18^{1/7}\theta_N\to0\). Also \(q\gg k\), so the output rank is larger than the input rank. The representation condition and \(9q\le n\) both hold eventually. The boundary energy term, finite localization logarithm, and radial exponential term have the stated absorptions into \(n^2\theta_N\) or \(kn\).

The full-singlet Gibbs variational principle gives the partition-function inequality at the same \(m,\beta\). Finally,

\[
\frac{N^2}{M_N^2}p_{N,m}-p_{N,m}
=\left(\frac{N^2}{M_N^2}-1\right)p_{N,m}
\]

has absolute value at most \(C_{m,I}(q+k)/n\), by the fixed-mass pressure bound. This is absorbed by \(C_{m,I}\theta_N\), proving (7) for either sign of the pressure.

## Auxiliary conditioning and scope

For the independent equation (23), invariance and spectral commutation give the exact identity

\[
\mathcal F(\rho_A)
=h(\delta)+(1-\delta)\mathcal F(\rho_{\le})
+\delta\mathcal F(\rho_{>}).
\]

The discarded state's functional is at most the ambient logarithmic partition function. Solving this identity proves (23), with the binary entropy retained. The zero-discarded-weight case is the identity. Finite energy at positive mass supplies the needed finite entropies through the oscillator comparison. This lemma is useful independently, but the main construction never invokes it and discards no charge.

The proved output is a variational state, so its energy upper bound is not an inequality between the input and output Gibbs energies. The rank comparison is one-sided and spans a vanishing relative rank increment. Neither an accumulated error bound over many steps nor a reverse comparison is supplied. The source correctly leaves pressure uniqueness, the full Gibbs-energy limit, mass removal, and the low-temperature law outside the conclusion.
