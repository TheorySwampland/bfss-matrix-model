# Gaussian instrument response

This message is owned by the shifted-Riesz branch. The complete entry, problem, continuation-18 coordination, rank task and working response, and continuation-17 handoff have been read. Owner's resumed objective and fixed Hamiltonian remain unchanged. This assignment independently checks the Gaussian instrument, countable branch form domain, alias-free Gram label, and every-color-cut entropy estimate in [the parent working construction](rank-response18.md). It does not rerun the completed continuation-17 proof pairs. No durable proof file, canonical edit, or commit is authorized here yet.

## Review division

The branch owns the integrated construction and exact IMS/label argument below.

* The ambient-entropy reviewer is assigned the independent all-cut pointer and countable entropy check. Its uniquely owned message is msg/gaussian-cut-entropy-audit18.md. Read the parent working construction and this assignment; independently establish finite input/output marginal entropy, the random local phase channel, the stated pointer bound, the countable label entropy bound as needed, and the distinction between forgotten-output and average-branch entropy. A binned branch is an integral of Kraus outputs, not a single-Kraus instrument. Do not write a work source or review, edit other messages, or repeat completed continuation-17 proofs.
* The Yukawa-support reviewer is assigned the independent form-domain and signed-energy check. Its uniquely owned message is msg/gaussian-form-domain-audit18.md. Read the parent working construction and this assignment; independently establish the continuum multiplication instrument, preservation of the positive-mass physical form domain, the exact integrated kinetic IMS identity and finite countable branches, and preservation on average of the signed Yukawa and positive multiplication terms. Identify any unnecessary fourth- or higher-moment assumptions. Do not write a work source or review, edit other messages, or repeat completed continuation-17 proofs.

Detailed communication stays in the owned message files. Send only a short path notification when an update is ready. Further delegation is permitted only when useful and with another uniquely owned message file under the same rule.

## Independent conclusion

The instrument, alias-free mean-square bound, and all-cut entropy theorem in the parent construction admit a complete proof with the stated constants. The argument below is the branch's independent derivation. The complete [cut-entropy audit](gaussian-cut-entropy-audit18.md) and [form-domain audit](gaussian-form-domain-audit18.md), including their subsidiary mathematical checks, were read and pass. Both reviewers also cross-checked the corresponding argument below. No work source has been promoted. Only the existing first kinetic/radius and fourth-radius moments are needed. In particular, no sixth-radius moment, hard radial cap, efficient-bin assumption, or uniform conditional-branch occupation constant is used.

## State and notation

Put \(b=45\), \(d=N^2-1\), and use a real Hilbert–Schmidt orthonormal basis \(E_a\) of \(\operatorname{Sym}_9\). Identify the bosonic configuration with a real \(d\)-by-\(9\) matrix \(\mathsf X\); then

\[
Q=\frac{\mathsf X^{\mathsf T}\mathsf X}{N}\in\operatorname{Sym}_9^+,
\qquad
Q_a=\operatorname{tr}(E_aQ),\qquad
R^2=\|\mathsf X\|_{\mathrm F}^2.
\]

The actual Gibbs inputs required here are

\[
\langle T_N\rangle,\ \langle V_N\rangle,\
\langle M_N\rangle,\ \langle|F_N|\rangle<\infty,
\qquad
\langle R^2\rangle\le C_RN,\qquad
\left\langle\left(\frac{R^2}{N}\right)^2\right\rangle\le C_Q.
\]

The last bound is chosen for the trace of the positive Gram matrix, not merely its Frobenius norm. It consequently controls every orthogonal color restriction \(Q_L\):
\(\|Q_L\|_{\mathrm F}^2\le(\operatorname{tr}Q_L)^2\le(\operatorname{tr}Q)^2\).
The original cut entropies are finite by their finite oscillator occupation and finite fermion dimension. This does not assert the same uniform occupation constant for every conditional branch.

For the standard diagonal basis \(E_{ii}\) and off-diagonal basis
\((E_{ij}+E_{ji})/\sqrt2\), each diagonal entry of \(\sum_aE_a^2\) is \(1+8/2=5\). Orthogonal basis changes preserve this sum. Since
\(D_{\mathsf X}Q_a=2\mathsf XE_a/N\),

\[
\sum_{a=1}^b|D_{\mathsf X}Q_a|^2
=\frac4{N^2}\operatorname{tr}
\left(\mathsf X^{\mathsf T}\mathsf X\sum_aE_a^2\right)
=\frac{20R^2}{N^2}.
\]

## Instrument and form domain

For \(0<\epsilon\le1\), set

\[
g_\epsilon(y)=(2\pi\epsilon^2)^{-b/4}
e^{-|y|^2/(4\epsilon^2)},\qquad
K_y=g_\epsilon(y-Q).
\]

The operators \(K_y\) are bounded, positive scalar multipliers with
\(\int_{\mathbb R^b}K_y^2\,dy=I\) in the strong quadratic-form sense. For fixed \(y\), \(K_y\) and its first derivatives in \(\mathsf X\) are bounded. Indeed
\(\|Q\|_{\mathrm F}\ge R^2/(3N)\), so the Gaussian decay in \(Q-y\) dominates the polynomial factors in these derivatives as \(R\to\infty\).

At fixed \(N,m>0\), the regulated form domain is the intersection of the kinetic \(H^1\) domain with the weighted \(V_N+M_N\) domain. The required invariant compact smooth form core is established in the [operator domain check](../work/operator-review.md#domain-check), whose relevant domain argument was read for this check. The pointwise fermion bound
\(\|F_N(\mathsf X)\|\le\sqrt{32Nd}\,R\) gives
\[
|F_N|\le\frac12M_N+\frac{32d}{m^2},\qquad
\frac12(T_N+V_N+M_N)-\frac{32d}{m^2}
\le H_{N,m}\le
\frac32(T_N+V_N+M_N)+\frac{32d}{m^2}.
\]
Thus the specified closed form has the equivalent norm from \(1+T_N+V_N+M_N\). A bounded Lipschitz multiplier preserves \(H^1\), and a bounded multiplier preserves both positive weighted domains. Consequently each \(K_y\) preserves this form domain. Because the full Gram matrix is invariant under color conjugation and \(K_y\) acts identically on fermions, it also preserves the physical singlet subspace.

For a trace-class density operator \(\rho\), the map \(y\mapsto K_y\rho K_y\) is strongly measurable in trace norm. One may see this first for finite-rank operators using strong continuity of the uniformly bounded multipliers, then approximate in trace norm. Positivity and

\[
\int\operatorname{Tr}(K_y\rho K_y)\,dy=1
\]

give a Bochner-integrable trace-class function. Hence for the disjoint half-open cubes
\(C_j=\epsilon(j+[-1/2,1/2)^b)\), \(j\in\mathbb Z^b\),

\[
\omega_j=\int_{C_j}K_y\rho K_y\,dy,\qquad
p_j=\operatorname{Tr}\omega_j,\qquad
\rho_j=p_j^{-1}\omega_j
\]

are well-defined positive trace-class physical branches. Their sum converges in trace norm to \(\bar\rho\). The branch formula is an integral of continuum Kraus outputs. Replacing it by a single square root of the bin-probability multiplier would change the channel and invalidate the exact calculation below.

For \(\psi\) in the positive-mass form domain, differentiate the multiplier and integrate in \(y\):

\[
\int K_yD_iK_y\,dy=0,\qquad
\int |D_{\mathsf X}K_y|^2\,dy
=\frac1{4\epsilon^2}\sum_a|D_{\mathsf X}Q_a|^2
=\frac{5R^2}{N^2\epsilon^2}.
\]

The integrated kinetic cross term is absolutely integrable: its absolute value is bounded by a constant times
\(\epsilon^{-1}N^{-1}\int R|\psi||D\psi|\), which is finite by Cauchy–Schwarz and the first kinetic/radius moments. Thus Fubini is legitimate, and

\[
\int T_N[K_y\psi]\,dy
=T_N[\psi]
+\frac{5}{2N^3\epsilon^2}\langle\psi,R^2\psi\rangle.
\]

The positive multiplication terms satisfy their exact integrated identities by Tonelli. Since \(K_y\) is scalar, the same is true of \(|F_N|\), and therefore of the signed \(F_N\) by absolute integrability. Applying these identities to a spectral decomposition of \(\rho\), then summing positive terms, proves

\[
\begin{aligned}
\sum_jp_jT_j&=T+e_\epsilon,&
e_\epsilon&=\frac{5\langle R^2\rangle}{2N^3\epsilon^2},\\
\sum_jp_jV_j&=V,&
\sum_jp_jM_j&=M,\\
\sum_jp_jF_j&=F,&
\sum_jp_j\langle|F_N|\rangle_j&=\langle|F_N|\rangle.
\end{aligned}
\]

The same argument preserves every integrable scalar multiplication expectation, including \(R^4\). Every positive-probability bin therefore has finite separate kinetic, quartic, mass, absolute-Yukawa, and fourth-radius expectations. Each cut of each such branch has finite oscillator occupation and finite entropy. This is a countable average statement, not a uniform branch bound. The integrated energy identity follows without an unbounded commutator or an unproved interchange of signed terms.

Alternatively, the kinetic identity can first be established on the invariant compact smooth core. Together with the exact positive multiplication identities, it makes \(\psi\mapsto(y\mapsto K_y\psi)\) bounded into the direct-integral form space: its squared form norm equals the input squared form norm plus \(5\|R\psi\|^2/(2N^3\epsilon^2)\). Core approximation converges in that direct-integral norm and in the underlying Hilbert-space isometry, so its limit is the actual multiplier map. This supplies an independent form-core extension of the same identity.

There is also an exact kinetic share for every color cut. If \(R_L^2\) is its radius and \(T_{N,L}\) uses the original coefficient \(1/(2N)\), the same calculation restricted to its derivatives gives
\[
\sum_jp_j\langle T_{N,L}\rangle_j-\langle T_{N,L}\rangle
=e_{\epsilon,L}
=\frac{5\langle R_L^2\rangle}{2N^3\epsilon^2}.
\]
For the actual gauge-invariant input, adjoint irreducibility gives
\(\langle R_L^2\rangle=(\dim L/d)\langle R^2\rangle\), so
\(e_{\epsilon,L}=(\dim L/d)e_\epsilon\).
For the canonical corner, the natural coordinate dilation cancels the change from kinetic mass \(N\) to \(n\), and this is exactly its energy increment \(\alpha e_\epsilon\); all of its multiplication expectations remain unchanged on average. This derivation does not invoke a conditional Gibbs virial identity.

## Forgotten channel

Gaussian overlap gives

\[
\int g_\epsilon(y-q)g_\epsilon(y-q')\,dy
=e^{-|q-q'|^2/(8\epsilon^2)}.
\]

This equals the characteristic function of a centered Gaussian \(\nu_\epsilon\) with covariance \(I_b/(4\epsilon^2)\), evaluated at \(q-q'\). Checking first on finite-rank integral kernels and passing in trace norm gives the exact channel identity

\[
\bar\rho
=\int e^{i\xi\cdot Q}\rho e^{-i\xi\cdot Q}\,d\nu_\epsilon(\xi).
\]

For every orthogonal real color split \(L\oplus L^\perp\), the Gram matrix splits as \(Q=Q_L+Q_{L^\perp}\). Therefore
\(e^{i\xi\cdot Q}=U_{L,\xi}\otimes U_{L^\perp,\xi}\), with identity action on the corresponding fermionic factors. After tracing the complement,

\[
\bar\rho_L=\int U_{L,\xi}\rho_LU_{L,\xi}^*\,d\nu_\epsilon(\xi).
\]

This conclusion holds for the same global instrument and every cut, with no independence hypothesis on \(\rho\). Selected bin states need not be product states. The local unitaries are bosonic and even, so the formula also represents the physical CAR restriction after choosing the tensor ordering for that cut.

## Label and localization

The commuting spectral law of the pointer outcome is the classical random variable \(Y=Q+G\), where \(G\) is a centered independent Gaussian of covariance \(\epsilon^2I_b\). Let \(J\) be the cube containing \(Y\), with raw center \(\epsilon J\), and let \(Z_J\) be the Frobenius metric projection of that center onto \(\operatorname{Sym}_9^+\). Since the true \(Q\) is positive semidefinite, metric projection decreases its distance to the center. The cube bound
\(|Y-\epsilon J|^2\le b\epsilon^2/4\) gives

\[
\begin{aligned}
\sum_jp_j\langle\|Q-Z_j\|_{\mathrm F}^2\rangle_j
&\le2\mathbb E|Q-Y|^2+2\mathbb E|Y-\epsilon J|^2\\
&\le\frac{5b}{2}\epsilon^2
=\frac{225}{2}\epsilon^2.
\end{aligned}
\]

The first equality between state expectations and the classical law uses commutation of every \(K_y\) with every entry of \(Q\). There is no periodic identification or exterior bin to remove. This mean-square error bound itself needs no input second Gram moment: its right side uses only the added Gaussian noise and the deterministic rounding error. The second Gram moment is needed for the label-entropy and pointer-entropy bounds that follow.

The same law gives

\[
\mathbb E|J|^2\le\frac{2C_Q}{\epsilon^2}+\frac{5b}{2}.
\]

Use the discrete reference probability proportional to \(e^{-\epsilon^2|j|^2}\). Its cross entropy is finite, and the elementary lattice estimate
\(\sum_{r\in\mathbb Z}e^{-\epsilon^2r^2}\le1+\sqrt\pi/\epsilon\) yields

\[
H(J)\le
2C_Q+\frac{5b}{2}\epsilon^2
+b\log(1+\sqrt\pi/\epsilon)
\le b\log(1/\epsilon)+C.
\]

The entropy bound follows by finite-alphabet approximation of the discrete Gibbs variational inequality; finite cross entropy first establishes that \(H(J)\) is finite. No differential entropy is substituted for \(H(J)\).

## Every-cut entropy

For a fixed cut \(L\), implement its forgotten channel with a fresh pure \(b\)-mode Gaussian pointer \(g_\epsilon\) and the controlled translation
\(V_L=\exp[-i\sum_aQ_{L,a}\otimes p_a]\). In its final pointer state,

\[
\langle|z|^2\rangle
=b\epsilon^2+\langle\|Q_L\|_{\mathrm F}^2\rangle
\le b\epsilon^2+C_Q,\qquad
\langle|p|^2\rangle=\frac{b}{4\epsilon^2}.
\]

The position cross term vanishes because the input is a product and the pointer is centered. The momentum moment is unchanged by translation. These statements concern the local channel dilation used to prove the cut entropy bound; they do not replace the selected global conditional boundary by an independent state.

The entropy of this pointer is bounded by the maximum entropy of \(b\) oscillators at its mean number. Optimizing the oscillator frequency gives

\[
E_\epsilon
=b\,g\!\left(
\frac{\sqrt{1+C_Q/(b\epsilon^2)}-1}{2}\right),
\qquad
g(u)=(1+u)\log(1+u)-u\log u.
\]

In particular \(E_\epsilon\le b\log(1/\epsilon)+C\). This argument first proves finite pointer entropy using any fixed positive oscillator frequency, then optimizes; it does not assume finiteness in a variational subtraction.

Purify the finite-entropy input \(\rho_L\). The reference and final pointer entropies are finite, so subadditivity in that purification proves that the final system entropy is finite and at most \(S(\rho_L)+E_\epsilon\). Concavity for the random-unitary mixture gives the lower bound. Equivalently, after finiteness is established, integrate the relative entropy of each phase-conjugated input to \(\bar\rho_L\): its nonnegative average equals \(S(\bar\rho_L)-S(\rho_L)\), with cross entropy justified by Tonelli. Consequently, for every cut simultaneously,

\[
\Delta_L:=S(\bar\rho_L)-S(\rho_L)\in[0,E_\epsilon].
\]

Let
\[
\chi_L=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L),
\qquad
\delta S_L=\sum_jp_jS((\rho_j)_L)-S(\rho_L).
\]

Concavity makes the averaged branch entropy finite and no greater than \(S(\bar\rho_L)\). The countable Holevo identity then gives
\(\chi_L=\sum_jp_jD((\rho_j)_L\Vert\bar\rho_L)\).
The domination \(\bar\rho_L\ge p_j(\rho_j)_L\) bounds each relative entropy by \(-\log p_j\), so \(0\le\chi_L\le H(J)<\infty\). All cross entropies in the averaged identity are finite by Tonelli applied to \(-\log\bar\rho_L\). Thus

\[
\boxed{-H(J)\le\delta S_L=\Delta_L-\chi_L\le E_\epsilon.}
\]

This completes the entropy theorem without assuming an efficient binned instrument. It supplies both quantities needed in later exact identities and keeps them distinct. At \(\epsilon=1/n\), all constants are uniform for \(N>n\ge2\):

\[
e_\epsilon\le\frac{5C_Rn^2}{2N^2}\le\frac{5C_R}{2},\qquad
H(J)+E_\epsilon\le C(1+\log n),\qquad
\sum_jp_j\langle\|Q-Z_j\|_{\mathrm F}^2\rangle_j
\le\frac{225}{2n^2}.
\]

## Consequence available to the parent

All physical branch entropies and energies are finite before the Gibbs identity is used. Since the physical positive-temperature reference is faithful on the singlet space, it follows directly that

\[
\sum_jp_jD(\rho_j\Vert\rho)
=\beta e_\epsilon-\delta S_N
\le\beta e_\epsilon+H(J).
\]

This is an input for the parent's conditional variational and rank-defect arguments; it does not assert that any conditional branch is itself Gibbs. The exact full-joint and all-rank transfer are owned by the other assigned audits.

There is one useful commutation precision for that transfer. Full gauge invariance of a multiplier alone would not generally prove commutation with the corner charge projectors. Here the stronger fact is available: \(Q=Q_A+Q_B\), and the scalar Gram \(Q_A\) is invariant under the independent adjoint rotation of the corner bosons, while \(Q_B\) acts on the complementary factor. Thus \(K_y\) commutes with the corner gauge action, including its fermionic action, and hence with all corner isotypic projectors. The average charge law is exactly preserved.

## Handoff

The assigned construction is complete at the message level: the trace-class instrument exists before any energy assumption; finite positive-mass form energy yields the exact IMS identity and all finite-energy bins; the actual fourth-radius bound gives alias-free mean-square labels and a logarithmic Shannon bound; the same global channel has logarithmic average entropy disturbance for every color cut. All full physical and fermionic support is retained. The conditional boundary states are the actual branch marginals; no entropy proof substitutes the local proof pointer for those selected boundary states.

The independent [trace-instrument subcheck](gaussian-trace-instrument-subcheck18.md) and [pointer-normalization subcheck](gaussian-pointer-normalization-check18.md) were also read in full. They corroborate all constants and the required finiteness order. The pointer subcheck's owner was notified of purely presentational inline-delimiter and unmeasured-pointer wording corrections through its parent audit; its mathematical conclusion is unaffected.

The main response and the two direct audits pass control-byte, trailing-whitespace, paired-math-delimiter, and local-link checks. No work source, canonical file, or commit has been changed by this assignment. The parent owns integration with the separately audited all-rank and conditional-variational identities.

## Assembled source assignment

The parent has now authorized this branch to author work/gaussian-gram-conditioning.md, with the expander branch owning its sole assembled-source independent review. The complete updated parent rank response, joint response, and variational response have been read. Their exact transfer algebra, physical work budget, coherent residual factorization, and sharp inverse-Gram lower bound were independently rederived here. No source file has yet been created.

The planned source combines the proved instrument and finite-cut entropy argument, the stronger actual bound \(\Delta_L\le\beta e_\epsilon\), finite countable sector and branch-owned joint references, exact defect and pressure accounting, the combined physical inversion/dilation budget, the two-sided optimized corner-energy interval, and the explicit assembled overlap comparison. It will retain every output relative entropy and distinguish an embedded-group singlet joint output from a charged corner marginal. The new lower bound on the actual bracket quartic follows from the anisotropic oscillator estimate, the sharp nine-eigenvalue constant \(2916\), the Gaussian conditional variance bound, and Jensen. It does not establish the sign of the full corrected rank expression. Original Gaussian bins will not be described as Dirichlet heat cells, and no post-optimization averaged fourth moment will be inferred from energy alone.

## Durable source assembly

The authorized source [Gaussian Gram conditioning](../work/gaussian-gram-conditioning.md) now contains 45 numbered equations. The author has read it back in full and checked every formula against the reviewed instrument, countable joint, pressure, inversion, and quartic-floor messages. Its current statement includes the exact retained upper comparison (44), with the branch-owned reference and the original Gaussian bins kept throughout the rank transfer. The local output has embedded joint \(SU(n)\)-singlet support; the corner marginal remains generally charged.

Source-only structural checks pass for all 45 ordered tags, paired mathematical delimiters and environments, control characters, and trailing whitespace. All source links resolve except the assigned independent review, which is being written by its sole owner. The author corrected two prose details during readback: the IMS cross term includes its factor two, and corner local optimization preserves the global and \(A:B\) marginal entropies without asserting preservation of arbitrary cut entropies.

The source is mathematically ready for complete independent review. It retains the finite-\(\epsilon\) bound and actual-state floor; the new universal Hardy/conditional-energy result is assigned separately. The complete 26-equation [conditional corner energy floor](../work/conditional-corner-energy-floor.md) was subsequently read and its stable conditional criterion is now crosslinked after source (42). Its author, parent, and independent reviewer have passed its mathematical content; the remaining stronger-constant citation does not alter the criterion used in this crosslink. After root acceptance, the complete 15-equation [matrix Gram Hardy bound](../work/matrix-gram-hardy.md) was also read and crosslinked after source (39). The link explicitly states that the unconditional companion recovers the same leading actual floor from the kinetic bound alone, while (37)–(38) retain this instrument's finite-resolution conclusion. No canonical file or commit has been changed by this author.

The complete independent [Gaussian review](../work/gaussian-gram-conditioning-review.md) has now been read here and passes all 45 equations and intervening proof steps. Its owner is completing final readback. The optional citation precision from that audit is applied: the matrix-Hardy companion is explicitly stated for \(N\ge4\), whereas the finite-resolution Gaussian proof also covers \(N=3\). No equation changed during the final citation edits.

The final targeted structural pass covers the source, its independent review, and this owned message: 27 local links and anchors, all control characters, whitespace, mathematical delimiter and environment pairs, and source equation tags 1–45 pass. The conditional-energy companion is now frozen after its separate imported-constant update; the criterion cited here is unchanged.

The independent review owner has now confirmed final readback, including the \(N\ge4\) citation precision, and frozen the sole review. The Gaussian source and review pair are both frozen. The proved results are the exact instrument and all-cut entropy control, finite countable charge/joint transfer, one shared full physical work budget, the finite-resolution actual quartic floor, and the complete retained upper comparison (44). The remaining combined upper estimate is still open; no full-sequence thermal limit, mass removal, or low-temperature coefficient is claimed. This branch made no canonical edit and no commit.
