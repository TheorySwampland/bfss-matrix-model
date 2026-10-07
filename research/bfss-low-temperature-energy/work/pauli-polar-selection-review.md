# Pauli polar selection review

Lacia checked the new Pauli-map symmetry, relative-entropy obstruction, auxiliary-fermion extension, and exact-shell cost estimate proposed in [the interaction-cost note](pauli-polar-selection.md). The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read earlier in this focused review thread. The established [physical map](nonlocal-singlet-projection.md), [extensive image theorem](polar-image.md), and [scalar heat and physical trial bounds](correlated-color-amplification.md) are dependencies, not new claims re-proved here.

## Gauge action and compression

For \(k=2\), use \(s_0=I_2/\sqrt2\) and \(s_i=\sigma_i/\sqrt2\). Each \(g_i=I_n\otimes i\sigma_i\) belongs to \(SU(2n)\), because \(\det(i\sigma_i)=1\). Its adjoint action fixes color channels \(0,i\) and reverses the other two channels \(j,k\). The auxiliary bosonic Gaussian is invariant under this rotation. In the common exterior representation, the auxiliary vacuum is exactly fixed, with phase \(+1\). There is no unaccounted spin-lift phase: the gauge action is exterior second quantization of the complex adjoint action, and its vacuum is fixed.

Writing \(R_\mu=(-1)^{Q_B^\mu+N_F^\mu}\), the exact intertwining is

\[
\mathcal G(g_i)W=WS_i,
\qquad S_i=R_jR_k,
\qquad TS_i=T,
\qquad S_iA=A=AS_i.
\]

Here \(T=P_{2n}^sW\) and \(A=\mathbf1_{(0,1]}(T^*T)\). The last identity follows because the minus eigenspace of each \(S_i\) lies in \(\ker T\). The three \(S_i\) commute; their product is the identity. This does not impose \(R_1=R_2=R_3=+1\) individually: the common minus parity is also allowed.

Bosonic parity changes the sign of \(F_n^\mu\), while fermion parity leaves its two-fermion part invariant. For each \(\mu=1,2,3\), some \(S_i\) therefore reverses \(F_n^\mu\). Consequently

\[
AF_n^\mu A=0\quad(\mu=1,2,3),
\qquad
A\Bigl(\sum_{\mu=0}^3H_{n,m}^{(\mu)}\Bigr)A
=A\Bigl(H_{n,m}^{(0)}+\sum_{\mu=1}^3 B_{n,m}^{(\mu)}\Bigr)A,
\]

where \(B_{n,m}=T_n+V_n+\mathsf M_{n,m}\), acting on the same complete physical boson/fermion singlet Hilbert space. The copy-zero term is the full Hamiltonian. It must not be confused with notation for its quadratic part.

These are form statements on their common finite-energy domain. They do not assert that \(A\) preserves the full quartic form domain. For fixed positive \(m\) and finite rank, \(F_n\) is matrix-valued linear multiplication and satisfies \(|F_n|\le\eta\mathsf M_{n,m}+C_{n,m,\eta}\). Thus finite regulated source energy entails finite positive bosonic energy pieces and finite \(|F_n|\) expectation. The symmetry argument applies to every such state supported in \(A\). Finite oscillator cutoffs give a direct finite-dimensional domain justification.

There is also a checked exact commutator decomposition. Write \(H_\Sigma=\sum_{\mu=0}^3H_{n,m}^{(\mu)}\), \(K=H_{n,m}^{(0)}+\sum_{\mu=1}^3 B_{n,m}^{(\mu)}\), and \(\Pi=(I+S_1+S_2+S_3)/4\). For \(\psi=A\psi\) of finite oscillator support, \(K\psi\) belongs to the trivial character sector. The vectors \(F_n^1\psi,F_n^2\psi,F_n^3\psi\) have respective characters \((+,-,-),(-,+,-),(-,-,+)\) under \((S_1,S_2,S_3)\), and so are mutually orthogonal and orthogonal to the trivial sector. With convention \([A,H]=AH-HA\),

\[
\begin{aligned}
[A,H_\Sigma]\psi
&=-(\Pi-A)K\psi-\sum_{\mu=1}^3F_n^\mu\psi,\\
\|[A,H_\Sigma]\psi\|^2
&=\|(\Pi-A)K\psi\|^2+\sum_{\mu=1}^3\|F_n^\mu\psi\|^2.
\end{aligned}
\]

The projection \(A\) preserves each finite oscillator space. Each polynomial Hamiltonian term sends such a space into another finite oscillator space, so both sides are defined on this core without assuming general quartic-domain preservation. On the same core,

\[
[A,H_\Sigma]=[A,\mathcal I_\Sigma],
\qquad
\mathcal I_\Sigma=\sum_{\mu=0}^3(V_n^\mu+F_n^\mu),
\]

because \(A\) commutes with the source quadratic sum. These identities rule out cancellation between the three nonidentity-copy Yukawa components in this commutator. They do not give a uniform lower bound on their squared norms.

The draft's additional raw/polar Yukawa identity also passes. The established local-singlet compression specializes to \(W^*F_MW=F_n^0/2\). It remains valid with the full auxiliary fermion space: mixed terms with one field in a source copy vanish by singlet compression; the possible two-source-field/one-auxiliary-field term has color coefficient \(\operatorname{Tr}(s_\mu[s_\mu,s_r])=0\); and the pure auxiliary Yukawa term has zero expectation in its bosonic vacuum. This verification does not assume fermion parity of an arbitrary source state.

With \(\mathcal R_F=(I-WW^*)F_MW\), target gauge invariance gives

\[
\begin{aligned}
T^*F_MT
&=W^*P_M^sF_MW\\
&=\frac12GF_n^0+W^*P_M^s\mathcal R_F\\
&=\frac14\{G,F_n^0\}
+\frac12\bigl(W^*P_M^s\mathcal R_F+\mathcal R_F^*P_M^sW\bigr).
\end{aligned}
\]

The final line is the average of the previous line and its adjoint. These identities hold between finite oscillator windows; compressing all matrices to a common window is consistent because \(W,P_M^s,G\) preserve oscillator number. On the positive support in such a window, the polar pullback is exactly \(G^{-1/2}(T^*F_MT)G^{-1/2}\). No bound on the inverse Gram factors or on \(\mathcal R_F\) follows. In particular, the raw coefficient \(1/2\) is not a scalar formula for the polar Yukawa interaction.

## Entropy bound

Let \(\rho=\rho_{n,m,\beta}^{\otimes4}\), let \(Z_n\) denote the physical BFSS partition function, and let \(Z_{B,n}\) denote the partition function of \(B_{n,m}\) on the same physical Hilbert space. Define

\[
H_{\rm cmp}=H_{n,m}^{(0)}+\sum_{\mu=1}^3B_{n,m}^{(\mu)},
\qquad
\tau_{\rm cmp}=\frac{e^{-\beta H_{\rm cmp}}}{Z_n Z_{B,n}^3}.
\]

For every finite-energy state \(\sigma=A\sigma A\), the checked compression gives the exact identity

\[
D(\sigma\Vert\rho)
=D(\sigma\Vert\tau_{\rm cmp})
+3(\log Z_n-\log Z_{B,n}).
\]

Finite energy implies finite entropy through the fixed-rank heat trace bound, so this identity has its ordinary finite meaning. The established scalar heat estimate and physical trial bound give, for \(\beta\ge s_0\) and \(0<m\le e^{-1}\),

\[
\log Z_{B,n}\le8(n^2-1)\log2-\beta c_bn^2,
\qquad
\log Z_n\ge-\beta\varepsilon(m)n^2,
\qquad
\varepsilon(m)=96m^{2/5}\log(1/m).
\]

Therefore the proposed estimate passes:

\[
D(\sigma\Vert\rho)
\ge3(\log Z_n-\log Z_{B,n})
\ge3n^2\bigl[\beta(c_b-\varepsilon(m))-8\log2\bigr].
\]

The intermediate, slightly stronger bound replaces the last entropy term by \(-24(n^2-1)\log2\). In particular, this applies to the actual normalized selection with \(B=A\mathbf1_{[0,L]}(Q_\Sigma)\): its range lies in \(A\), its energy is finite, and its normalizing trace is positive. No commutation of the selection with the source Gibbs operator is used.

There is an exact additional \(\log4\) term. Put \(R=(-1)^{Q_B+N_F}\) on one source copy and \(\gamma_B=e^{-\beta B_{n,m}}/Z_{B,n}\). On its complete physical Hilbert space,

\[
\operatorname{Tr}(\gamma_BR)=0.
\]

Indeed, write the singlet trace as a Haar integral. Its fermionic factor is

\[
\operatorname{Tr}_{\mathcal F_n}\bigl[(-1)^{N_F}\Gamma(\operatorname{Ad}_g)\bigr]
=\det(1-\operatorname{Ad}_g)^8=0
\quad\text{for every }g\in SU(n).
\]

Every \(g\) fixes a conjugate Cartan subalgebra under its adjoint action. The twisted bosonic trace is bounded in absolute value by the scalar bosonic heat trace, so the Haar integral and factorization are justified. The bosonic parity insertion does not affect the zero fermionic factor.

Consequently the group-average projection and conditional comparator obey

\[
\Pi=\frac{I+S_1+S_2+S_3}{4},
\qquad A\le\Pi,
\qquad [\tau_{\rm cmp},\Pi]=0,
\qquad \operatorname{Tr}(\tau_{\rm cmp}\Pi)=\frac14,
\qquad \tau_\Pi=4\Pi\tau_{\rm cmp}\Pi.
\]

On \(\operatorname{Ran}\Pi\), \(\log\tau_\Pi=\log\tau_{\rm cmp}+\log4\). The sharpened exact identity is therefore

\[
\boxed{
D(\sigma\Vert\rho)
=D(\sigma\Vert\tau_\Pi)
+3(\log Z_n-\log Z_{B,n})+\log4.
}
\]

Thus every preceding relative-entropy lower bound improves by \(\log4\). For the actual source Gibbs state, put \(r=\operatorname{Tr}(\rho_{n,m,\beta}R)\in[-1,1]\). Direct product factorization gives \(\operatorname{Tr}(\rho\Pi)=(1+3r^2)/4\ge1/4\), without requiring that \(\rho_{n,m,\beta}\) commute with \(R\). Constant survival under this coarse projection is consistent with extensive selection relative entropy.

## Auxiliary fermion completion

Enlarge the source by the full auxiliary exterior space \(\mathcal F_{\rm aux}\), of dimension \(d_{\rm aux}=2^{24}\), while keeping its bosonic vacuum. The source symmetry becomes

\[
\widetilde S_i=R_jR_k\otimes\Gamma_{\rm aux}(\operatorname{Ad}_{i\sigma_i}),
\]

where the final factor reverses the two corresponding auxiliary color channels. The same intertwining holds, and \(F_n^\mu\otimes I\) remains odd under a suitable \(\widetilde S_i\) for each \(\mu>0\). Hence the vanishing compression survives.

Use reference state \(\widetilde\rho=\rho\otimes I_{\rm aux}/d_{\rm aux}\) and comparator \(\widetilde\tau_{\rm cmp}=\tau_{\rm cmp}\otimes I_{\rm aux}/d_{\rm aux}\). Their normalizing partition functions are \(d_{\rm aux}Z_n^4\) and \(d_{\rm aux}Z_nZ_{B,n}^3\), respectively. The auxiliary dimensions cancel exactly in the difference of logarithms, yielding the same relative-entropy identity and lower bound. Auxiliary entanglement does not invalidate the argument.

The sharpened \(\log4\) term survives as well. The normalized auxiliary character of each nonidentity symmetry is zero, since

\[
\operatorname{Tr}_{\mathcal F_{\rm aux}}\Gamma_{\rm aux}(\operatorname{Ad}_{i\sigma_i})
=\det\bigl(1+\operatorname{diag}(1,-1,-1)\bigr)^8=0.
\]

The enlarged group-average projection therefore again has comparator weight \(1/4\), commutes with the comparator, and gives the same conditional-comparator identity with \(+\log4\).

## Exact shell cost

Let \(M=2n\), select a nonzero state supported in \(A\mathbf1_{\{2s\}}(Q_\Sigma)\), and write its physical image as \(\Sigma=U\sigma U^*\). The exact oscillator intertwining places \(\Sigma\) in target occupation \(2s\). Since the Yukawa multiplication operator changes bosonic occupation only by \(\pm1\),

\[
\operatorname{Tr}(\Sigma F_M)=0.
\]

The established image theorem gives \(\operatorname{rank}(A\mathbf1_{\{2s\}}(Q_\Sigma))\ge h_n\), with \(\log h_n\ge\kappa n^2-O(n\log n)\). Taking \(s\sim cM^2/2\) therefore gives nonzero exact shells of exponential rank at extensive occupation. This is a dimension statement, not a lower bound on the entropy or Gibbs mass of the selected state.

For the original vacuum-auxiliary map, let

\[
\mathcal C=D(\sigma\Vert\rho)+\beta\operatorname{Tr}(\sigma\Delta\mathcal I).
\]

The exact transport identity, combined with \(\operatorname{Tr}(\Sigma F_M)=0\), yields

\[
\mathcal C
=4\log Z_n-\bigl[S(\Sigma)-\beta\operatorname{Tr}(\Sigma B_{M,m})\bigr]
-\beta\frac{27m}{2}
\ge4\log Z_n-\log Z_{B,M}-\beta\frac{27m}{2}.
\]

Thus the sharper finite-rank bound and the proposed weaker form are

\[
\begin{aligned}
\frac{\mathcal C}{M^2}
&\ge\beta\left(c_b-\varepsilon(m)-\frac{27m}{8n^2}\right)
-8\left(1-\frac1{M^2}\right)\log2\\
&\ge\beta\left(c_b-\varepsilon(m)-\frac{9m}{2n^2}\right)-8\log2.
\end{aligned}
\]

Both pass for \(\beta\ge s_0\), \(0<m\le e^{-1}\). Small enough \(m\) and large enough \(\beta\) make the lower bound positive uniformly in \(n\ge2\). For example, requiring \(\varepsilon(m)+9m/8\le c_b/2\) and \(\beta\ge32\log2/c_b\) gives a positive uniform bound from the weaker inequality.

The draft's stronger illustrative condition also passes: if \(\varepsilon(m)+9m/8\le c_b/4\) and \(\beta\ge32\log2/c_b\), then \(27m/(8n^2)\le27m/32<9m/8\) for \(n\ge2\). The energy bracket is at least \(3c_b/4\), and the entropy penalty is at most \(\beta c_b/4\). Therefore \(\mathcal C(\sigma_s)\ge\beta c_bM^2/2\), uniformly in \(n,s\), within the stated mass range.

The general relative-entropy estimate does not bound \(\mathcal C\): transported quartic and Yukawa expectations may compensate it. The exact-shell argument applies because it removes target Yukawa coherence. A cutoff \(Q_\Sigma\le L\) retains coherence between adjacent shells, so neither that argument nor the auxiliary extension excludes pressure recovery for the canonical cutoff family. No full-sequence limit or coefficient in the prescribed problem follows from this theorem.

## Actual coarse thermal addendum

Lacia checked the authorized four-display addendum (19)–(22) within this same focused review. Its scope is the coarse group-average projection \(\Pi\), not the initial polar support \(A\). The inherited complete-current estimate is used as supplied: summing the nine bounds \(\sum_aJ_{Ia}^2\le64n(n^2-1)I\) from [physical supercharge transfer, equation (12)](physical-supercharge-transfer.md#thermal-sign) gives \(\sum_{I,a}J_{Ia}^2\le576n(n^2-1)I\).

On one source copy, \(RFR=-F\) and \([B,R]=0\) give the checked signs

\[
[H,FR]=[B,F]R+2F^2R,
\qquad
[B,F]=[T,F]=-\frac{i}{n}\sum_{I,a}J_{Ia}P_I^a.
\]

Although \(FR\) is unbounded and anti-Hermitian, the stated cutoff argument justifies its thermal commutator. At fixed rank and positive mass, the linear multiplier \(F\) is relatively \(B\)-bounded with relative bound zero, so \(D(H)=D(B)=D(B-F)\). Parity preserves this domain. Smooth compactly supported matrix multiplication preserves it as well, because its commutator with \(B\) has bounded derivative coefficients multiplying at most one momentum. Thus \(\chi_LFR\) maps \(D(H)\) into itself, and the eigenstate commutator identity is valid before summing thermal expectations.

In the cutoff error \([T,\chi_L]FR\), use \(P_IF=FP_I-iJ_I\). The only first-order coefficient is \((\nabla\chi_L)F\), uniformly bounded at fixed rank and supported in the annulus \(L\le R_{\rm rad}\le2L\). Its thermal expectation with momentum tends to zero by Cauchy–Schwarz, bounded total kinetic mean, and vanishing annulus probability. The remaining coefficients \((\Delta\chi_L)F\) and \((\nabla\chi_L)\cdot J\) are \(O_n(L^{-1})\). The principal first-order term converges by the same kinetic Cauchy–Schwarz bound, while the \(F^2\) term converges by its finite radius-square bound. This argument needs no fourth radial moment, rank-uniform cutoff rate, or cyclicity rule for an unbounded trace.

Consequently, with \(w=\langle F^2R\rangle\), thermal stationarity and \(\sum P^2=2nT\) yield

\[
\begin{aligned}
w&=-\frac12\langle[B,F]R\rangle,\\
|w|&\le\frac1{2n}
\sqrt{576n(n^2-1)\,2n\langle T\rangle}
=12\sqrt{2(n^2-1)\langle T\rangle}
=O_{m,\beta}(n^2).
\end{aligned}
\]

Parity preserves \(\sum P^2\), which is why no additional parity-twisted kinetic estimate enters this Cauchy–Schwarz step. The constants in (19)–(20) pass.

For the actual coarse conditional state \(\sigma_\Pi=\Pi\rho\Pi/\operatorname{Tr}(\rho\Pi)\), \(F_\mu^2\) commutes with \(\Pi\). Product factorization gives, for \(\mu=1,2,3\),

\[
\operatorname{Tr}(\sigma_\Pi F_\mu^2)
=\frac{(1+r^2)v+2rw}{1+3r^2},
\qquad r=\langle R\rangle,\quad v=\langle F^2\rangle.
\]

The identity term and the symmetry omitting copy \(\mu\) contribute \(v\) and \(r^2v\); the other two symmetries each contribute \(rw\). Since \((1+r^2)/(1+3r^2)\ge1/2\) and \(2|r|/(1+3r^2)\le1/\sqrt3\), the displayed lower bound is correct. On \(\operatorname{Ran}\Pi\), the commutator has only the three orthogonal Yukawa terms, and therefore

\[
\operatorname{Tr}\bigl(\sigma_\Pi[\Pi,H_\Sigma]^*[\Pi,H_\Sigma]\bigr)
\ge\frac32v-\sqrt3|w|
\ge\frac{3c_b^2}{8}n^4-O_{m,\beta}(n^2).
\]

The last step uses precisely the inherited region where \(-\langle F\rangle\ge c_bn^2/2\). Its square gives \(v\ge c_b^2n^4/4\). The commutator is a linear multiplier followed by bounded parity operators; its squared form is controlled by the finite radius-square moment. This supplies the stated extension from finite oscillator vectors to the coarse conditioned Gibbs state, without requiring that state to have finite Hamiltonian-square expectation.

For the full auxiliary maximally mixed reference, all nonidentity auxiliary characters vanish. Both the coarse projection normalization and the \(F_\mu^2\) numerator therefore retain only their identity term: they equal \(1/4\) and \(v/4\), respectively. Each conditional second moment is exactly \(v\), and the orthogonal-character decomposition gives exactly

\[
\operatorname{Tr}\bigl(\widetilde\sigma_\Pi
[\widetilde\Pi,H_\Sigma\otimes I]^*
[\widetilde\Pi,H_\Sigma\otimes I]\bigr)
=3v\ge\frac{3c_b^2}{4}n^4.
\]

Thus (21)–(22), including their factors and their coarse-only scope, pass. They do not provide a lower bound on \(A\)-selected second moments or on the complete polar cost.

## Final manuscript check

Lacia read the complete original draft on 2026-10-07, including all eighteen numbered displays, and subsequently read the complete authorized addendum (19)–(22) in the same review. The transcription and coverage check is:

| Draft display | Reviewed content | Result |
| --- | --- | --- |
| (1)–(4) | Actual map, target gauge phase, four-element symmetry group, and form compression | Pass |
| (5)–(7) | Full physical Gibbs comparator, zero supercharacter, weight \(1/4\), and exact reference replacement | Pass |
| (8)–(11) | Inherited heat/trial bounds, factors in the extensive entropy bound, canonical selection, and coarse survival probability | Pass |
| (12) | Full auxiliary fermion dimension, character, and cancellation of comparator dimensions | Pass |
| (13) | Commutator sign, orthogonal character sectors, and finite-core domain | Pass |
| (14) | Raw Yukawa compression, residual decomposition, symmetrization, and finite-window polar pullback | Pass |
| (15)–(18) | Complete-cost scope, nonzero extensive shell, exact auxiliary energy, and uniform illustrative lower bound | Pass |
| (19)–(20) | Thermal commutator signs, radial-cutoff domain passage, complete-current constant, and \(O(n^2)\) bound | Pass |
| (21)–(22) | Actual coarse conditional moments, commutator-square form, \(n^4\) lower bound, and full auxiliary exact \(3v\) | Pass |

The amended review was read back after the addendum was incorporated. No further correction to these twenty-two displays is required. This final check covers the stated theorem and its explicit qualifications; it does not establish residual smallness, a general combined-cost sign, control of the finer \(A\)-selected moments, or any prescribed planar or low-temperature limit.

The final auxiliary-boson scope paragraph also passes. Its four normalized number-two states are orthogonal and have characters \((+,+,+),(+,-,-),(-,+,-),(-,-,+)\), so their normalized equal superposition has zero matrix coefficient for each nonidentity rotation. The discrete subgroup Gram is consequently \(I/4\), including when auxiliary fermions are retained, and the additional quadratic energy relative to the auxiliary vacuum is exactly \(2m\). The paragraph correctly leaves the full \(SU(M)\) Gram and interaction uncontrolled and places this different bosonic reference outside the fixed-vacuum theorem. Scope check: PASS. This same focused review is now frozen.

## Provenance

This canonical review and [canonical theorem](pauli-polar-selection.md) were promoted on 2026-10-07 from the following frozen source pair. All mathematical displays and proof arguments were preserved; the title, local links, canonical introduction, and this provenance record are the only promotion changes.

| Source | SHA-256 |
| --- | --- |
| [Complete derivation](../msg/polar-interaction-cost19.md) | `1d34ac1c70c3f743e2db8daad31ee97afa29f153eb40dc9692163983eb135b62` |
| [Focused review](../msg/polar-interaction-cost-review19.md) | `f3aab7da28f8c2a7f34087c5cf74d7ee54abcc8cce1e2b1545393f20326cdc11` |

The single focused reviewer read the full original derivation, checking equations (1)–(18), then checked the authorized actual-Gibbs addendum (19)–(22) and the final auxiliary bosonic scope paragraph in the same review. The lead investigator also read the original eighteen-display derivation and its complete initial focused review before promotion; the subsequent addendum is separately identified above.

The theorem fixes the auxiliary bosonic vacuum, including when the full auxiliary fermion space is retained. Its coarse-projection moment estimate does not control the finer polar initial support. The number-two auxiliary bosonic reference removes this discrete obstruction at the stated quadratic cost but supplies no bound for the full gauge Gram operator or transported interaction. No planar pressure, energy limit, mass removal, or low-temperature coefficient is asserted.
