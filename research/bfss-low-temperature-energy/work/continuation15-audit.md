# Continuation 15 audit

This independent audit covers commit 125d396 and the subsequent committed batches explicitly listed in the addenda below. The initial batch contains the complete growing-rank recovery and deleted-corner charge-shape source–review pairs, and the exact corresponding additions to [status](../output/status.md) and the [research journal](journal.md#continuation-15--actual-gibbs-recovery-and-global-comparison). All four initial files were read in full, including every numbered equation and the unnumbered representation, entropy, covariance, and domain arguments. The committed files were checked against the copies read. Each batch included below passes; unfinished concurrent drafts are not included in this verdict.

The complete [entry](../ENTRY.md) and prescribed [problem](../input/problem.md) were reread for this continuation. The coordinating reviewer independently rederived the rank dependence and representation argument rather than inferring validity from the earlier mesoscopic conclusion or the existing review verdicts. This audit concerns the new mathematical claims and their canonical scope. It does not claim a new review of every older result linked from the status document.

## Coverage

| Committed result | Complete source and review | Equation coverage | Verdict |
| --- | --- | --- | --- |
| Growing recovery | [Source](growing-rank-recovery.md), [review](growing-rank-recovery-review.md) | (1)–(23), including all rank dependence, common-state construction, entropy, and form-domain statements | Pass |
| Deleted charge shape | [Source](deleted-corner-charge-shape.md), [review](deleted-corner-charge-shape-review.md) | (1)–(19), including every tensor constituent, the continuous center constraint, and radial transfer | Pass |
| Canonical record | Exact 125d396 diff of [status](../output/status.md) and [journal](journal.md) | New result paragraphs, completion-table replacement, future-direction replacement, and the complete new journal section | Pass |

The required geometric and analytic inputs had already received a complete independent read in the preceding mesoscopic audit: the full [cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit kinetic](mesoscopic-orbit-kinetic.md), and [potential](mesoscopic-screen-potential.md) source–review pairs; the [normal frame](normal-screen-frame.md), [flavor moment](normal-screen.md), [fixed spectator tube](fixed-spectator-tube.md), [reach](fixed-spectator-reach.md), [volume control](spectator-volume-control.md), [horizontal Jacobian](spectator-horizontal-jacobian.md), and [translated gap](translated-expander-gap.md) sources; and the clipping and entropy arguments in [Adaptive partial screen](radial-screen-control.md). The present check returned to their unspecialized occupation and gap estimates. The actual boundary moments were checked against the complete [screening source](screening-control.md), and the charge, entropy, and radial-input conventions against the corresponding [interacting-rank](interacting-rank-control.md) and [radial-core](radial-core-reduction.md) arguments.

## Growing recovery

The ambient input corner form and physical output singlet form are distinguished correctly. The radial and charge projections commute, and the original corner fermion space remains an external identity factor throughout the normal map. The input assumptions are unchanged: radial support, finite entropy and form expectation, energy at most \(E_0n^2\), and hard Casimir cutoff \(32nq^2\).

The new proof retains

\[
R=1+q^2/n,
\qquad
z=(q/n)R^2,
\]

rather than allowing an unspecified old constant to grow with rank. The full dimension and degree satisfy

\[
D/2+64q^2=8nq+68q^2+\tfrac12\le16nq
\]

under \(9q\le n\). The frequency is \(O(R/a^2)\). Substitution into the whole-band Gaussian tail before Gram normalization gives the same \(e^{-2n}\) tail at arbitrary finite degree. No sum over representation dimensions or charge labels enters this operator estimate.

The conservative choices

\[
c=c_0\Lambda^2q/n,
\qquad g=g_0\Lambda^2,
\qquad h=c,
\qquad a=\kappa\sqrt h/24
\]

have two necessary roles. They keep the radius and frequency independent of the corner coordinate within each branch, and they give the upper radius scale required by the potential estimate. Since \(\kappa<1/2\), the closed cutoff support is strictly inside the actual injective cone. A larger actual gap does not change the chosen state. The regular spectator assumption remains separate from the rectangular gap, including its vacuous interpretation at \(q=1\).

The vertical estimate is \(CRn^2/(\kappa^2\Lambda^2)\). For the corner derivative, the positive and negative partitions have at most \(4q\) rows, so

\[
c_n(\alpha)\ge(n+1-8q)|\alpha|\ge(n/9)|\alpha|.
\]

The flavor argument therefore applies throughout \(9q\le n\), including coherent vectors in the entire retained direct sum. The common Gram may mix its charges. The proof correctly writes its inverse square root as the identity plus a small error before averaging, and treats its derivative by the noncommuting resolvent formula.

The physical scalar Gram errors are bounded by

\[
\frac{C}{\Lambda^2}
\left[(nq^3+n)e^{-4n}+q^{-1}e^{-2n}\right]
\le\frac{Cn^2}{\Lambda^2}.
\]

This absorption uses only \(q\le n\). The full orbit estimate must retain the quadratic occupation term: it gives

\[
\frac{C}{\Lambda^2}
\left(n^2+nq+q^3+q^{-1}\right)
\le\frac{CRn^2}{\Lambda^2}.
\]

The fermion bound still acts on the complete physical Fock space. The normal drift includes every cross, spectator, and relative coordinate; the isotropic common Gaussian is annihilated by that skew rotation at any fixed frequency. The inverse-inertia trace, localization error, and both geometric half-density estimates have no additional occupation dependence. Their multipliers have the stated placement in the full kinetic form.

The complete multiplication estimate uses deterministic support and the exact original corner marginal. Its constants therefore acquire no frequency factor. Localized positive corner expectations are averaged before the input energy bound is used. The original Yukawa term has coefficient one, including under the graded fermion factorization. The exact residual equivariance is \(U(n)\times U(1)\); spectator \(SU(q)\) directions are already physical orbit coordinates. The resulting branch maps are genuine full-singlet isometries, with zero-trace and Dirichlet approximation sufficient for the physical form-domain extension.

For \(t=z^{1/7}/4\), the displayed parameters give

\[
k-1=\frac{4t}{(1-t)^2}=O(z^{1/7}),
\qquad
\frac{R\mathcal C}{\Lambda^2}=O(z^{1/7}),
\qquad
\Lambda^4q/n=z^{1/7}.
\]

The degree and mixed-tensor dimension bound gives entropy loss at most \(64q^2\log n+\log(256n/q)\). Finally,

\[
z=q/n+2q^3/n^2+q^5/n^3\longrightarrow0
\quad\Longleftrightarrow\quad q=o(n^{3/5}).
\]

Both energy allowance and entropy loss are subquadratic on that range. This is a sufficient range of the estimates, with no endpoint impossibility assertion.

## Deleted charge shape

The deleted color complement has two rectangular summands and \(k^2\) neutral directions. Quantization gives \(9k\) fundamental and \(9k\) antifundamental bosonic flavors, and \(8k\) flavors of each fermionic orientation. The number operators use the established mass-\(N\), frequency-one convention when compared with actual Gibbs moments.

The all-constituent tensor argument passes. Polynomial tensor containment follows by successive one-box Pieri multiplication. A determinant twist makes the relevant rational weights polynomial; tensor reciprocity supplies the reverse inequality. Consequently, if the coordinates of the fermionic highest weight lie in \([-f,f]\), every constituent of its tensor product with \(V_\eta\) obeys

\[
\eta_i-f\le\lambda_i\le\eta_i+f.
\]

The proof does not select the Cartan component of the original boundary state. For the bosonic factors \(V_\alpha\otimes V_\beta^*\), reciprocity gives \(\eta_i\le\alpha_i\) and \(-\eta_{n+1-i}\le\beta_i\). Their row lengths are at most \(9k\), and the highest weight has \(\ell^1\) norm at most the actual cross-boson occupation. Combining these statements gives both shape tails and the clipped-degree inequality. The review's separate exterior/Pieri derivation of the coordinate box was also checked.

The continuous relative-center argument is essential. The generator

\[
T_{\rm rel}=\operatorname{diag}\bigl((k/N)I_n,-(n/N)I_k\bigr)
\]

acts trivially on the corner and deleted diagonal modes and with charges \(+1,-1\) on the cross modes. The ordinary exterior realization of the eight complex adjoint fermions has invariant vacuum and no scalar normal-ordering charge. Full singlet support therefore enforces exact zero boundary \(U(n)\) weight. The matching corner highest weight requires no determinant shift. The source's symmetric-power counterexample correctly shows why discrete-center neutrality alone would not justify subtracting an arbitrary weight's mean.

For \(q\ge\lceil9k/4\rceil\), clipping at \(8q\) leaves at most \(4q\) rows in each bosonic partition and width at most \(8q\) in each fermionic partition. The existing cross species realize the chosen conjugate carrier. Equal total fundamental and antifundamental degrees give the required relative charge zero even when the bosonic and fermionic parts separately have nonzero charge. Disjoint bosonic flavor supports and the mixed Cartan kernel give the harmonic polynomial of degree \(L_q\).

The comparison

\[
0\le L_q\le Q_{AB}\le Q_B
\]

is sectorwise on the embedded-\(U(n)\)-invariant space and hence applies to full \(SU(N)\) singlets. These commuting operators may be squared there; no noncommuting operator-monotonicity step is used. The boundary number operators need not preserve full singlets. Finite total-occupation cutoffs do preserve them and justify the unbounded quadratic-form passage. The established Gibbs first and second boundary moments therefore give \(O_{m,I}(kN)\) and \(O_{m,I}(k^2N^2)\) for the selected degree.

The radial IMS multiplier commutes with the corner-only group action because the radius splits as \(R_A^2+R_B^2\). It consequently commutes with the charge projectors and the positive spectral powers of \(L_q\). Positivity then bounds the localized moments by the original ones divided by the retained probability. This argument neither commutes the cutoff with \(Q_B\) nor replaces the localized Gibbs state by the distinct Dirichlet Gibbs state.

## Canonical scope

The exact status and journal additions at 125d396 agree with the proofs. They retain the hard charge cutoff for the growing-rank theorem, state its explicit parameter and entropy loss, and distinguish a sufficient range from an obstruction at its endpoint. The separate shape result is described as representation support and degree-moment control, with its continuous-center hypothesis and all-constituent scope retained. It is not promoted by itself to an energy recovery theorem.

At the initial integration point, the completion table still records the absence of full-sequence rank uniqueness, the mass-removal limit, the low-temperature power and exact coefficient, and a strict counterexample to the original prescription. The new forward program does not change the coupling, regulator, full-singlet trace, or order of limits. The moment-dependent and actual-Gibbs recovery drafts were excluded from that initial verdict; their later committed versions are audited separately below.

This batch is analytical. No new numerical script is needed to justify these conclusions, and no unchanged script was rerun. The review made no changes to either mathematical source or the canonical record. This audit file is confined to the authorized research unit.

## Moment and Gibbs addendum

Commit 04afb06 passes a complete independent read of all four source–review files and its exact status and journal diff. Both sources were independently rederived before integration, then read again with the finished reviews; the working copies read agree with the committed versions. This is a whole-proof verdict, including all unnumbered domain and entropy passages.

| Committed result | Complete source and review | Equation coverage | Verdict |
| --- | --- | --- | --- |
| Moment recovery | [Source](moment-screen-recovery.md), [review](moment-screen-recovery-review.md) | (1)–(23), all-degree estimates, charge-specific normalization, countable form-domain construction, entropy, and parameters | Pass |
| Actual Gibbs recovery | [Source](gibbs-mesoscopic-recovery.md), [review](gibbs-mesoscopic-recovery-review.md) | (1)–(23), actual radial preprocessing, Haar deletion, all-charge moment transfer, physical recovery, rank range, and pressure | Pass |
| Canonical record | Exact 04afb06 diff of [status](../output/status.md) and [journal](journal.md#moment-recovery-and-actual-gibbs-state) | Complete added statements, superseded conditioning qualifications, completion-table update, and future direction | Pass |

### Uniform moment estimate

The selected carrier exists for every weight satisfying the two stated shape tails. Its positive and negative bosonic partitions have at most \(4q\) rows, and its fermionic partitions have width at most \(8q\). Its harmonic degree is exactly \(L_\lambda\); neutrality is the total bosonic plus fermionic relative charge. The construction uses all physical cross species and leaves the original corner fermions as an external identity factor.

The scalar frequency

\[
\omega_\lambda
=\frac{32}{a^2}
\left(\frac{L_\lambda}{n}\log3+2\log9+4\right)
\]

compensates for the arbitrary finite degree in the whole-band Gaussian tail before normalization. The resulting \(G_{\lambda,u}\ge(1-e^{-2n})I\) is uniform over the complete carrier, without a dimension or charge-count factor. The inverse is taken separately for each finite-dimensional charge and flavor branch. The frequency is constant in the corner position, and the same precision is used on the entire normal space. Thus every skew normal connection annihilates the Gaussian, including rotations mixing cross, spectator, and relative coordinates.

The degree in the oscillator energy is retained. Substituting \(a^2\asymp\kappa^2\Lambda^2q/n\) into the all-degree bound gives

\[
\frac{C}{\kappa^2\Lambda^2}
\left[n^2+(n+n/q)L_\lambda+\frac{L_\lambda^2}{q}\right].
\]

The flavor estimate uses the row bound and \(9q\le n\), with no upper bound on degree. Its physical leading term is \(CnC_\lambda/(\Lambda^2q^2)\). Splitting the Gram inverse square root into the identity and its small correction preserves this leading average. The noncommuting resolvent derivative and the full quadratic worst derivative give

\[
\overline{\mathcal E}_{\rm G}
\le\frac C{\Lambda^2}
\left[
\left(\frac{n\overline{L^2}}q+n\right)e^{-4n}
+q^{-1}e^{-2n}
\right].
\]

The degree-dependent part, relative to the second-degree term in \(\mathfrak Bn^2/\Lambda^2\), has factor \(ne^{-4n}\), which is uniformly bounded. No supremum over infinitely many degrees is substituted for this moment. The unspecialized full angular action contributes \(C(\overline{L^2}+n\overline L)/(\Lambda^2q)\); the complete fermion action and both geometric densities introduce no higher moment.

All these terms fit

\[
\mathfrak B
=1+\frac{\overline L}{n}
+\frac{\overline C}{nq^2}
+\frac{\overline{L^2}}{n^2q}.
\]

The localized charge moments average exactly to the original ones because every localization cutoff is invariant under the corner group. The original positive corner forms are also averaged before their global bound is used. The multiplication comparison is independent of frequency because it uses the common deterministic support and exact original marginal. In particular, it keeps the original Yukawa term with coefficient one even for correlated charge and fermion states.

### Countable physical state

Every charge carrier and every frequency are finite within an individual branch. The conservative gaps, common cutoff radius, strict tube inclusion, exact residual equivariance, zero trace, and reviewed half-density estimates put that branch in the actual full-singlet Hamiltonian form domain. The positive trace-class series of branch outputs converges because its weights sum to one.

Finite charge sums with their original weights have summable positive kinetic, quartic, and scalar mass expectations. The separate deterministic quartic and mass inequalities establish the latter two claims; a signed Yukawa inequality is not used as a positive multiplication estimate. At fixed construction parameters the common position support is compact, so the full Yukawa multiplication is bounded uniformly in the charge labels. Positive-form summation therefore gives finite total physical energy. The closed singlet subspace contains the mixture, and finite oscillator expectation gives finite output entropy.

The exact input entropy contains three nonnegative terms: charge Shannon entropy, representation entropy, and averaged multiplicity entropy. Within a charge, pairing removes the representation term and spatial localization loses at most \(\log J\). Distinct charge outputs may overlap. Applying finite concavity with the remaining labels grouped into one normalized state, discarding that state's nonnegative entropy, and increasing the finite set gives countable concavity. Thus the possible loss is exactly bounded by

\[
H(p_\lambda)+\sum_\lambda p_\lambda\log d_\lambda+\log(256n/q).
\]

There is no assertion of entropy continuity under trace-norm convergence or of a common coherent isometry across different frequencies. The explicit choice \(t=z_b^{1/7}/4\), \(\Lambda^2=bz_b^{-3/7}\), \(z_b=(q/n)b^2\), gives coefficient loss \(O(z_b^{1/7})\), moment kinetic allowance \(O(n^2z_b^{1/7})\), and \(\Lambda^4q/n=z_b^{1/7}\), with all constants in their stated scope.

### Actual Gibbs input

The preprocessing uses the actual full-singlet Gibbs density, followed by the radial IMS multiplier. Its retained probability is exponentially close to one. The energy estimate follows from the nonnegative exterior energy and the exact IMS identity. The independent entropy estimate uses the positive frequency-one occupation, which has the same IMS error, to bound the exterior entropy. Its initial remainder \(CN^2u\log(e/u)\) is exponentially small after decreasing the exponent. This does not replace the actual localized density by a Dirichlet Gibbs density.

Haar deletion then gives energy and entropy errors \(O(kN)\) and a corner supported in \(R_A^2<4Kn\). The relative continuous center fixes exactly zero-sum boundary weights. The degree inequality and its square hold sectorwise on the embedded-\(U(n)\)-invariant space, hence on the full-singlet input. They are not asserted on an arbitrary tensor-product state.

The radial cutoff need not commute with the boundary occupation. It does commute with the corner-only group action and therefore with \(C_\lambda,L_q,L_q^2\). Positive compression transfers their actual Gibbs moments, giving

\[
\overline C=O(kn^2),\qquad
\overline L=O(kn),\qquad
\overline{L^2}=O(k^2n^2).
\]

The full-singlet charge entropy inequality bounds \(H(p_\lambda)+\mathbb E\log d_\lambda\) by the actual localized boundary entropy \(O(kn)\). These facts verify all moment, shape, entropy, radial, and energy assumptions without discarding a charge.

For \(q=\lceil\sqrt n\rceil\), integer rounding gives \(B_{n,k,q}\le3(1+k)\) and \(z_{n,k,q}\le18(1+k)^2n^{-1/2}\). If \(k=o(n^{1/4})\), the geometric and shape conditions hold eventually, the output rank exceeds the input rank, and

\[
\theta_N=\left(\frac{(1+k)^4}{n}\right)^{1/14}\longrightarrow0.
\]

The energy and entropy estimates concern the same physical output state. The Gibbs variational principle supplies its partition-function comparison. Dividing by the output rank squared and using the two-sided fixed-mass pressure bound controls the normalization error for either sign of the pressure. The independent hard-conditioning identity (23), including its binary entropy, also passes; it is not used in the all-charge theorem.

### Canonical scope

The exact 04afb06 canonical diff states the actual Gibbs result with fixed positive mass, compact positive inverse temperature, \(k=o(n^{1/4})\), the rounded \(q\), and the \(1/14\) rate. It identifies the energy bound as a trial-state estimate and the pressure bound as a one-sided comparison to a slightly larger rank. It correctly removes the obsolete claim that charge conditioning remains necessary in this range, while preserving the input qualifications of the earlier hard-cutoff theorem.

The moment theorem remains conditional on its explicit shape, radial, form, and entropy hypotheses; the actual Gibbs application verifies them separately. The journal explains the charge-dependent Gaussian, all-degree cost, noncommuting Gram estimate, countable mixture, and exact entropy loss without promoting those intermediate steps to a global rank theorem. The completion table and next direction still leave full-sequence rank uniqueness, the Gibbs-energy limit, mass removal, and the specified low-temperature law unresolved. Neither repeated local error accumulation nor a comparison of two Gibbs energy expectations is claimed. No source or canonical edit was required by this audit.

## Global comparison addendum

Commit f327b7c passes the complete independent read of all six source–review files and the exact status and journal diff. The committed copies agree with those read. Every numbered equation and the unnumbered conditional rank-envelope criterion were checked, together with the entropy, physical-domain, and gauge qualifications.

| Committed result | Complete source and review | Equation coverage | Verdict |
| --- | --- | --- | --- |
| Corner flow | [Source](corner-coupling-flow.md), [review](corner-coupling-flow-review.md) | (1)–(19), exact Haar dilation, closed family, virial identity, all Gaussian moments, and inverse instability | Pass |
| Degree comparison | [Source](degree-weighted-rank-comparison.md), [review](degree-weighted-rank-comparison-review.md) | (1)–(22), mixed boson/CAR entropy, countable charge sum, pressure normalization, envelope criterion, and charge test | Pass |
| Tensor amplification | [Source](tensor-color-amplification.md), [review](tensor-color-amplification-review.md) | (1)–(28), complete color and fermion factors, all interactions, exact occupation support, and both signed examples | Pass |
| Canonical record | Exact f327b7c diff of [status](../output/status.md) and [journal](journal.md#global-color-comparison) | Entire new global comparison and physical examples, updated future direction, and retained limitations | Pass |

### Exact interaction flow

The bosonic dilation multiplies the undilated kinetic, mass, Yukawa, and quartic terms by \(\theta,\theta^{-1},\theta^{-1/2},\theta^{-2}\), respectively. Combined with the exact Haar coefficients, this gives precisely the source's energy formula. The dilation preserves the corner marginal's entropy and charges; no preservation of the full input entropy by partial trace is assumed.

The wedge-bracket projection has \(L_rL_r^*=rI\), so its complement gives the nonnegative

\[
W_r=\frac{r^2G_r-4V_r}{2(r^2-4)}.
\]

The embedded corner bracket kernel lies in the full kernel. Real irreducibility makes the invariant self-adjoint projection average scalar there, including the complex-type case; its trace fixes the dimension ratio. This proves the exact \(W\) and \(V\) transformations. The closed family requires \(N>n\ge3\); the physical defect and test remain valid for \(N>n\ge2\), where only \(W_N\) occurs. No rank-two \(W_2\) is implicitly defined.

The resulting coefficient flow is \(\Phi_\theta(v,\xi,u)=(\theta v,\sqrt\theta\,\xi,u+(1-\theta)v)\), in the adjoint observable direction. Its semigroup law, \(v+u\) invariant, and \(\xi^2/v\) invariant when \(v>0\) follow directly. At nonnegative \(v,u\), fixed positive mass controls the linear Yukawa form. The inverse physical endpoint uniquely requires negative \(u\).

The actual Gibbs virial identity follows by stationarity of the finite-energy unitary dilation family. Its derivation requires no domain assertion for an unbounded dilation commutator. Substitution leaves \(W\) in the physical energy defect with the stated coefficients.

Every moment of the nonlinear Gaussian singlet was rederived. Traceless completeness gives the fourth moment and cubic-square moment; radial Gaussian integration gives the two remaining homogeneous moments. They imply

\[
\mathbb E\,g(A,\mathcal P(A))
=\frac{(N^2-1)(N^2-4)}{N^2}.
\]

The independent-noise pair identities make every noise contribution to \(W-V\) vanish conditionally, including pairs involving \(\mathcal P(A)\). The commuting pair remains and gives exactly \(\langle W-V\rangle=N^2-1\). The differential of the polynomial shear gives the source's kinetic formula, and the mass and quartic pair counts give all of its remaining input energies.

The wavefunction is Schwartz under the invertible polynomial shear, is gauge invariant, and uses the complete fermion exterior vacuum with zero Yukawa expectation. Invariant compact cutoffs put it in the prescribed closure. Its compression defect is \((1-\theta)(n^2-1)\) with uniformly bounded energy density at fixed width. For negative \(u\), first fixing a sufficiently narrow smooth member and then applying a large common dilation proves actual singlet unboundedness below. Neither argument assigns a sign to the actual Gibbs defect or proves a pressure counterexample.

### Color entropy and pressure

Adjoint isotropy gives the exact occupation ratio for any real color subspace; bosonic maximum entropy and the full fermion dimension give \(S(\rho_L)\le\Lambda\dim L\). Every entropy used is finite.

The off-diagonal exact cover has fraction \(\gamma=n(n-1)/(N(N-1))\). Conditional chain rule and strong subadditivity have the correct direction even when some conditional entropies are negative, because each factor is counted exactly the same number of times. Each use of mixed boson/CAR strong subadditivity admits its own ordering of the three disjoint regions. Their relevant unions are contiguous, and evenness identifies their ordinary tensor marginals with the physical CAR restrictions. This avoids assuming one ordering works for every corner. The reviewer directly checked the commuting-square proof in §1 and the even-state triangle statement in Theorem 6 of [Moriya's primary paper](https://arxiv.org/pdf/math-ph/0405042).

The auxiliary identity color is pure and has the matching oscillator mass. Rotating it with the Cartan modes preserves total entropy and yields the trace-direction occupation \((1-x)\langle Q_N\rangle/d\). The diagonal exact cover then supplies the source's Cartan comparison. Its negative remainder has a nonnegative coefficient, and the two rational coefficient identities convert \(\gamma^{-1}\) to \(\alpha^{-1}\) with allowance \(\Lambda(1+Nk/n)\). The auxiliary factor is absent from the theorem's physical state and Hamiltonian.

The charged entropy identity keeps

\[
\chi_A=H(p_\lambda)+2\mathbb E\log d_\lambda.
\]

The charged multiplicity variational inequality retains its representation-dimension denominator. For the countable sum, the finite ambient heat trace bounds the positive part of each logarithm, while the sector energy and carrier entropy bound its negative part. Finite dilated energy and finite input entropy therefore justify the sum before rearrangement. The energy-defect sign in the pressure substitution is positive, as stated.

The remainder obeys \(\Lambda(1+Nk/n)/(N^2-1)\le\Lambda/n\) uniformly over all \(N\ge n\ge2\). If the stated supremum of the positive combined defect tends to zero, the tail supremum inequality along a lower-limit subsequence forces equality of upper and lower pressure limits. The \(N^2\) and \(N^2-1\) normalizations differ uniformly by \(O(n^{-2})\) on that tail. This is a valid sufficient conditional criterion; no estimate establishing its hypothesis is included.

The fermionic three-form test also passes directly. The total squared structure constant is \(2N(N^2-1)\), and the internal and mixed contractions give precisely the three probabilities in the source. The adjoint multiplicity is pure, while the two trivial-charge vectors have distinct boundary occupation and hence no cross term. At \(N=4,n=3\), the charged multiplicity entropy is \(\frac15\log(27/256)<0\) although the full physical state is pure. This refutes the proposed bare entropy replacement, with no claim about an extensive defect or an interacting Gibbs state.

### Complete tensor product

The complete color count is \(k^2(n^2-1)+(k^2-1)=(kn)^2-1\). The construction uses a unitary dilation in every source bosonic coordinate, canonically normalized fermions in every copy, and the graded product of even states. The auxiliary bosonic and fermionic factors are pure. Hence entropy is exactly multiplied by \(k^2\), while all target modes remain present.

Matching the kinetic and scalar mass coefficients forces the coordinate scale \(k^{-1/2}\). Parity and centered means leave only same-copy Yukawa expectations, whose tensor trace supplies \(\mathcal C_k/\sqrt k\). Fourth moments differing from the matching Gaussian likewise require all four variables in one copy, and their coefficient is \(\mathcal Q_k/k\). All three complete commutator contractions, including the auxiliary colors and the twice-counted mixed term, reproduce the full target Casimir. Thus no omitted color interaction is hidden in the Gaussian correction.

The elementary eigenvalue bounds yield the relative attenuation \(\mathcal Q_k/k^3\le1/k\) and \(|\mathcal C_k|/k^{5/2}\le1/\sqrt k\). The normalized Pauli basis gives exactly the displayed doubling formula. The separate tensor-identity embedding has its stated induced metric and effective mass; it is a lower-dimensional intrinsic identity rather than an ambient trial vector.

At auxiliary variance \(1/(2n)\), the target number operator intertwines the sum of the \(k^2\) source occupations on the product image. This is an operator identity and proves exact support in \(Q_{kn}\le K(kn)^2\). It does not restore the interacting coefficients.

The two physical source examples satisfy every symmetry and form assumption. Spatial averaging of anisotropic Gaussian singlets gives the positive error \(\frac32\sum_I(\sigma_I-\bar\sigma)^2\); mixing two isotropic Gaussian singlets gives the negative error \(-108\operatorname{Var}\sigma\). Their complete fermion singlet projector commutes with spatial rotations and parity, and their independent bosonic means make the Yukawa expectation zero.

The squeezed-vacuum generating function and its mean occupation are correct. A fixed threshold strictly above that mean gives exponentially small occupation tails, including polynomial weights. The oscillator radial inequality controls the quartic form on the discarded tail and its cross term. Projection, normalization, and spatial averaging therefore preserve both leading signs inside a fixed window. Changing only the doubling auxiliary variance changes these examples' energy by \(O(1)\), so their order-\(n^2\) limits survive in the exact target window.

### Canonical scope

The exact f327b7c canonical additions preserve the combined signed defect, representation denominator, explicit charge entropy, and uniform tail condition. They identify the flow as an observable comparison and distinguish its negative-coupling instability from a counterexample to the original regulated theory. The tensor examples are physical source states with an ambient target; Haar averaging does not supply target singlet support.

The canonical future direction now asks for an actual-Gibbs bound or compensation of the combined defect. It does not claim that the entropy comparison, the exact flow, or either signed example supplies that missing estimate. Full pressure uniqueness, the further Gibbs-energy convergence step, mass removal, and the prescribed low-temperature law remain unresolved. No mathematical source or canonical change was required by this audit.

## Heat comparison addendum

Commit 3e4cf11 passes a complete independent read of its six source–review files and exact status and journal diff. Every source equation and all domain, closure, representation, and scope passages were read and rederived. The committed files agree with the copies reviewed.

| Committed result | Complete source and review | Equation coverage | Verdict |
| --- | --- | --- | --- |
| Scalar reduction | [Source](scalar-fermion-heat-reduction.md), [review](scalar-fermion-heat-reduction-review.md) | (1)–(32), exact gauge trace, purification stability, relaxed frequency potential, massless forms, external charge, and full-gap domain | Pass |
| Spectral filter | [Source](spectral-filter-heat.md), [review](spectral-filter-heat-review.md) | (1)–(25), arbitrary root set, complete oscillators and fermions, infinite fiber, collision core, IMS, and label sum | Pass |
| External charge | [Source](two-block-external-charge-heat.md), [review](two-block-external-charge-heat-review.md) | (1)–(28), orbital Schur complement, all scalar constants, exact branching, heat domain, and ambient dilation | Pass |
| Canonical record | Exact 3e4cf11 diff of [status](../output/status.md) and [journal](journal.md#stable-scalar-trace-and-enlarged-local-bound) | All new upper comparisons, updated older qualifications, completion table, and future direction | Pass |

The complete [bosonic heat proof](bosonic-heat-bound.md), [bounded transverse spectral proof](bridge-trace-control.md), [covariant kinetic proof](two-block-covariant-kinetic.md), [canonical connection proof](two-block-canonical-connection.md), and [Gauss heat proof](two-block-gauss-heat.md) were read for this audit. The [ambient positivity calculation](operator-audit.md#positivity), [complete fermion Casimir bound](gram-entropy.md#color-casimir-bound), and [Yukawa annihilator application](cluster-trace-upper.md#cross-coordinate-yukawa-estimate) were checked directly. A separate independent domain reviewer read the complete scalar and filter pairs and their supporting geometry, positivity, and heat arguments; that challenge also passed.

### Exact scalar potential

On bounded invariant domains, Schatten Hölder applies to the time-ordered full fermion product with its endpoint gauge unitary included. Its exponents \(\beta/\tau_j\) and the unitary's exponent \(\infty\) have the required reciprocal sum. The resulting scalar path weight is positive, and its Haar average is exactly the scalar bosonic singlet trace. Neither commuting fermion factors nor positive gauge-twisted fermion weights are assumed.

All \(16d\) Majoranas are retained. Their \(8d\) spectral pairs give the exact factor \(\prod_k2\cosh(\beta\nu_k/2)\), including the value \(2^{8d}\) at the origin. The Clifford-square curvature has zero spin trace. Scalar concavity of \(f_\beta(s)=\log(2\cosh(\beta\sqrt s/2))\), together with the trace tangent inequality, therefore proves the inertia relaxation. Operator concavity is unnecessary, and zero frequencies are allowed.

The purification estimate is independent of a fermion gap. Matrix divided differences for \(W_s=\rho_s^{1/2}\) give

\[
\|\partial_BW_s\|_{\rm HS}^2
\le\frac{s^2}{4}\operatorname{Var}_{\rho_s}(B).
\]

The all-state Casimir bound \(\sum_\mu B_\mu^2\le240Nd\) consequently gives the complete kinetic cost \(30s^2d\). The columns \(fW_se_j\) are valid nonsinglet compact-core vectors. Ambient supersymmetric positivity applies to them, while \(\operatorname{Tr}W_s^2=1\) and \(\operatorname{Tr}(W_s\partial W_s)=0\) make their scalar kinetic coefficient exact and cancel the cross term.

The finite-fermion entropy then proves

\[
T+V+\epsilon_F
\ge-d(30s^2+8\log2/s)
\quad(s>0).
\]

Optimizing this valid family of lower bounds gives

\[
T+V+\epsilon_F\ge-C_*d,
\qquad
C_*=90(2\log2/15)^{2/3},
\]

using \(s_*=(2\log2/15)^{1/3}\). The exact soft scalar potential increases with \(\beta\), giving the same constant for \(\beta\ge s_*\) and the source's explicit bound below that threshold. Locally bounded potentials and these compact-core inequalities supply the massless Friedrichs realizations. This is stability of the exact potentials; it proves no heat-counting statement at zero mass and does not extend to the lower inertia relaxation.

At positive mass, the linear bound \(4\operatorname{Tr}\sqrt S\le\sqrt{32Nd}|X|\) gives the oscillator comparison with cost \(32d/m^2\). This justifies every scalar heat trace and the invariant-ball exhaustion in the exact reduction. The remaining exponential inequalities use min–max, rather than operator monotonicity of the exponential.

The frozen commuting check has sixteen real transverse oscillators per positive root. Retaining both its transverse quartic Hessian and bosonic angular kinetic term gives \(GK=R_{ab}^2I\), hence the stated \(\coth(\beta R_{ab}/2)^{16}\) factor. The source correctly excludes the varying scalar potential and nonlinear metric from this frozen check.

An external character contributes at most \(\dim R\) before the scalar Haar integral. This bounds a multiplicity trace; its full isotypic counterpart has a second representation dimension. Under the full joint gap \(S\ge r^2I\), the exact quartic identity gives \(V\ge Nr^2|X|^2/4\). Square completion with half of \(V\) costs \(64d/r^2\), and dilation of \(T+V/2\) gives the factor \(2^{-1/3}\) in the bosonic heat theorem. All factors in the uniform gapped-domain bound follow, including \(2^{8d}\) and the exponent \(27(N^2+N-2)/4\). Bounded invariant exhaustion proves trace class at \(m=0\) on that domain. The full scalar infrared estimate remains the explicit unproved hypothesis (32).

### Spectral filter domain

The even complex functional calculus of \(\operatorname{ad}_{X_1}\) preserves Hermitian tuples and is smooth at collisions. On the regular ordered chart, any chosen root subset defines fixed orthogonal transverse spaces preserved by the residual torus; no Lie-algebra closure is required.

The normalized Vandermonde transformation retains the exact physical measure. The complete angular square is nonnegative, and the full longitudinal fermion lower endpoint cancels the transverse zero point before any fast fraction is spent. The bounded part costs at most \(4\sqrt2N^2L\). For the unrestricted selected roots, the eight-direction Casimir sum is \(640Nd/3\); ordinary-annihilator square completion costs \(320d/(3\varepsilon s^2)\) and spends only \(\varepsilon N_Z\), with no zero-point loss.

The bounded-domain Mehler factor is at most one in every real coordinate, including frequency zero. Its radius allowance is exactly \(\exp(N^2L^2/\beta)\). The unbounded selected fiber contributes the complete \((1-e^{-(1-\varepsilon)\beta s})^{-16|S|}\) excitation factor. Fixed Dirichlet–Hermite projections commute with the base derivative and form a core after compact base exhaustion; finite-bundle Hölder and positive trace lower semicontinuity justify the infinite fiber. The selected-gap bound is used before enlarging the scalar base.

Antisymmetric extension and removal of the scalar center coordinate give the exact chamber oscillator trace. There is no extra permutation factorial or orbit-volume factor. The complete fermion dimension is retained separately.

Collision removal has volume \(O(\eta^3)\) and squared cutoff-gradient cost \(O(\eta^{-2})\) on a fixed compact physical core, so its extra kinetic cost tends to zero. The constants need not be rank uniform for this domain statement. The rootwise sine/cosine multipliers are global invariant Lipschitz functions, and orthogonality of each factor to its derivative removes cross terms even when gap gradients overlap:

\[
\sum_S|\nabla\chi_S|^2
=\frac2{r^2}\sum_{a<b}\theta'((\lambda_b-\lambda_a)/r)^2.
\]

Unselected directions have filter value one, proving the bounded complementary radius. The enlarged selected-gap domain \(s=r/2\), together with the compact radius margin, puts every localized core vector in its actual Dirichlet domain. Physical min–max gives the direct-sum heat bound. The enlarged gap produces the factor \(1280/(3\varepsilon r^2)\), and the full root-set sum is \((1+h^{16})^{N(N-1)/2}\). This label cost is order \(N^2\); only the normalized IMS error vanishes.

The remaining longitudinal oscillator factor has \(N-1\) coordinates and vanishes in pressure density at each fixed positive mass. The conclusion is therefore the stated ordered rank-first, mass-second local upper envelope. It permits arbitrary high-frequency transverse amplitude and dense spectral bridges, but does not control an unbounded low-frequency transverse radius or supply a global cover.

### External multiplicity bound

For the two-block shape matrix, minimizing over every orbital covector gives exactly

\[
\inf_v\langle(u,v),(1-S_Y)^{-2}(u,v)\rangle
=\langle u,(1+BB^*)^{-1}u\rangle.
\]

The narrow physical cone gives \(\|B\|^2\le36/r^3\), hence the retained coefficient \(c=1-36/r^3\). This Hilbert-space-valued inequality does not estimate any external generator. Choosing the gauge section to depend only on the coset makes block derivatives act trivially on the external factor, so the inherited Kato internal connection remains valid.

The complete real Jacobian drift is included before applying that coefficient. Its horizontal cost is at most \(3cd/r^2\), and the vertical cost is \(11d/r^2\). Together with the frozen comparison this gives \(494d/r^2\). The kinetic reduction is repaired coherently: its quartic remainder is nonnegative and its Yukawa remainder costs less than \(45d/r^2\), since \(M\le r/58\). The canonical comparison adds \(292d/r^2\), and the two dressings add \(143d/r^2\) and \(55000d/r^2\). Their sum is \(55974d/r^2<56000d/r^2\), while both reference excitation coefficients exceed the displayed lower bounds.

The actual injective transformed domain is retained until the form comparison is established. Zero extension then enlarges only the comparison domain. The residual projected heat proof uses the diagonal of a projected positive operator, without pointwise positivity of gauge-twisted kernels. Moving Hermite restrictions keep the exact connection square, including its nonnegative off-compression part, for the Galerkin limit. The reduced finite-bundle estimate uses the unitary compressed connection. The center oscillator frequency is \(m\sqrt c\), and the relative-center fermion multiplicity remains \(256\).

The exact branching weight contains no inserted representation dimension. At degree zero it is \(\dim\operatorname{Hom}_H(V_R|_H,V_\lambda)\), so a charged internal carrier can occur in the fast vacuum. Nontrivial external relative charge can also allow odd fast degrees. Under the stated internal envelopes, the dimension identity

\[
\sum_{\lambda\in\widehat H_0}
d_\lambda\dim\operatorname{Inv}_H(V_\lambda\otimes W)
\le\dim W
\]

supplies exactly one factor \(\dim R\), followed by the complete fast factor \(\coth(s/2)^{16n_1n_2}\). The result closes on dimension-normalized multiplicity envelopes, not on an assumed product of physical singlet traces.

Finally, scaling each of the four Hamiltonian terms with \(\gamma=(n/K)^{1/3}\) proves \(H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma}\). The physical assumptions become \(r\ge256\gamma\) and \(a_Y<\gamma^{3/2}/\sqrt r\), with \(c_\gamma=1-36\gamma^3/r^3\). Applying the original theorem at \(\beta\gamma,m/\gamma\) gives every factor in (28), including the \(\gamma^3\) scalar cost, unchanged fast argument, center frequency, and internal inverse temperature \(\beta/8\) with ambient coefficient \(K\).

### Canonical scope

The exact 3e4cf11 canonical diff preserves the distinction between exact scalar stability, gapped-domain trace control, and the unproved global scalar heat bound. Its spectral-filter conclusion retains the order of limits, full fermion space, extensive root labels, and uncovered low-frequency sector. The older positive-pressure complement is correctly identified as the bounded-cylinder complement, rather than a newly proved statement about the filter complement.

The external-charge summary retains the selected injective branch, narrowed cone, internal-envelope hypothesis, multiplicity normalization, and scaled ambient radius. The completion table and future direction distinguish these local results from global coverage, repeated inverse-temperature losses, and full thermal limits. No derivative of a \(\beta\)-dependent scalar upper comparison is identified with the original Gibbs energy.

This completes independent whole-proof coverage of the ten committed source–review pairs in the four mathematical batches: 242 numbered source equations, all accompanying arguments, and every corresponding canonical diff. Every batch passes within its stated scope. No source or canonical edit was required by this reviewer, and no unchanged numerical script was rerun. The original complete BFSS objective remains unresolved.

## Final completion audit

The complete current journal section “Continuation outcome and completion audit,” the status completion table, and the entire status future-direction section were read after the four mathematical commits. They pass. The actual Git change from 90d5813 to 3e4cf11 independently confirms four substantive commits, ten new proof files, ten corresponding review files, and 242 numbered source equations. All changed paths in those commits lie within this research unit. This separate audit is additional to those twenty files.

The outcome accurately identifies progress in actual all-charge Gibbs recovery, the conditional global rank comparison, exact scalar stability, and the specified local heat bounds. It keeps the common low-temperature interval, full fixed-mass Gibbs-energy sequence, mass-removal energy limit, \(14/5\) law and exact coefficient, and any strict negation of the complete prescription unresolved. The local forward pressure relation is not promoted to full rank uniqueness; scalar stability is not promoted to global heat counting; construction-specific failures are not promoted to a BFSS counterexample.

The proposed next directions retain the original Hamiltonian, coupling, full singlet trace, positive regulator, no-subtraction convention, and ordered limits. They ask for the missing actual-Gibbs combined-defect estimate and low-inertia state counting, with global coverage, localization, and inverse-temperature costs still explicit. The current outcome does not claim completion, pause, or blockage of the original research objective. No further mathematical batch is included in this audit.
