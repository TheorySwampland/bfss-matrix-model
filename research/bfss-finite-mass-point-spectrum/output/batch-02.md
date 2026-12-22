# Second research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch sharpens the large-rank continuum statement, identifies the same natural radius in three different calculations, rules out a direct regulator shortcut, and reduces one exclusion route to a quantitative charge estimate. It constructs no exact positive BFSS eigenvalue and proves no uniform massive-window exclusion. The deductions have not received a separate independent review.

## Scope

The target remains exact normalized eigenvectors of the canonical relative operator at strictly increasing ranks, with

\[
 h_{N_j}\Psi_j=\varepsilon_j\Psi_j,
 \qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
\]

All Spin(9) types and both fermion parities remain included. A continuum Weyl sequence, a truncated membrane level, a low BMN eigenstate, and a nonzero interaction coefficient each fall short of this target for different reasons. This batch makes those reasons quantitative.

The supplied source manuscripts are used at the authority stipulated in [input/README.md](../input/README.md), without a new audit. The full entry was reread on continuation. Partner research was accessed only through the authorized forum.

## Continuum in the exact rotation sector

The first batch gave zero essential threshold in every Spin(9) type for \(N\ge5\). The new [positive-channel construction](../work/positive-channel.md) proves

\[
 \sigma_{\rm ess}(h_N|_\lambda)=[0,\infty)
 \qquad(N\ge5)
\]

for every ordinary Spin(9) type \(\lambda\). A fixed slow profile is first lifted and dilated. A radial oscillatory phase is applied afterward, yielding charge residual

\[
 \|(D-\sqrt E)\psi_R\|
 \le C_N/R+\sqrt{2E}\,C'_N/R^{3/2}.
\]

The profile selects one radial Clifford eigenvalue while retaining a nonzero component in the required rotation type. Resolvent smoothing after exact angular projection produces a genuine operator-domain Weyl sequence. This avoids inserting an increasingly oscillatory test into a theorem stated only for fixed tests.

There is no singular energy factor as \(E\downarrow0\) at fixed rank. The rank constants remain uncontrolled. Choosing an arbitrarily large escape radius separately at every rank gives arbitrarily accurate continuum quasimodes even at \(E_N\asymp1/N\). Such residuals therefore cannot distinguish the requested atoms.

The [exact-protection analysis](../work/exact-protection.md) also derives the conserved superspin action from normalized supercharges and finds matching free channels for every superspin and color-conjugation sign at sufficiently large rank. It excludes a gauge-invariant constant quadratic fermion-number symmetry and the proposed finite-matrix brane-charge protection. It does not classify every possible conserved operator. Partner #69 [reports](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6112406962) the stronger full-operator joint superspin/color result already at \(N\ge5\); that sharpening is attributed as communicated research, not independently audited here.

## Natural radius

Put \(d=N^2-1\) and \(s_N=\sqrt d\,N^{-1/6}\asymp N^{5/6}\). The first batch's moment-free estimate forces low-energy states out of every ball \(r\le cs_N\) with fixed \(c<3/8\). Two new results explain why this same scale obstructs channel methods.

First, suppose an exterior charge estimate has a fixed positive coefficient:

\[
 \|rD F\|\ge c_0\|F\|,
 \qquad\operatorname{supp}F\subset\{r>R_{N,\rm ext}\}.
\]

Applying it to a cutoff of the stipulated normalized zero state gives, for every fixed \(t>1\),

\[
 \Pr_{\Omega_N}(r\le tR)
 \ge\frac{2c_0^2(t-1)^2}{t^2+2c_0^2(t-1)^2}
 \qquad(R>R_{N,\rm ext}).
\]

Combining this with the interior estimate proves

\[
 \liminf_N R_{N,\rm ext}/s_N\ge3/8.
\]

The [proof](../work/exterior-radius.md) requires no radius moment. The earlier hypothetical starting radius \(o(\sqrt N)\) is therefore impossible; even \(o(N^{5/6})\) is impossible with a fixed positive coefficient. A proposed exclusion argument cannot discard the whole natural-radius region by joining the existing interior and exterior estimates.

Second, freeze a fully separated commuting center \(c\), with \(R_c^2=\sum_i|c_i|^2\). The normal harmonic vacuum has eight complex physical oscillators per pair, so

\[
 \mathbb E\|z\|^2
 =8\sum_{i<j}\frac1{|c_i-c_j|}
 \ge\frac{2\sqrt2 N(N-1)^{3/2}}{R_c}.
\]

The [scalar-width calculation](../work/scalar-width.md) also derives an exponential small-ball estimate. A narrow relative tube is overwhelmingly unlikely if \(R_c=o(N^{5/6})\). This statement concerns the frozen normal Gaussian; it does not identify the distance of an interacting state to the full commuting variety. It shows that a scalar harmonic channel is not automatically a narrow tube at changing rank, even with all pair distances nonzero.

## Corrected charge and exclusion criterion

On an all-scalar conical slice, the accepted exact gauge-coordinate formula gives

\[
 D=E+B+C,
\]

with respective weights \(1/2,-1,-5/2\) under center expansion and inverse-square-root contraction of the fast coordinate. The vacuum-preserving dilation \(A=A_c-A_z/2\) therefore satisfies

\[
 i[h_N,A]=2h_N-\frac32\{D,E\}+\frac32\{D,C\}.
\]

Gauge and density terms are retained. This is an exact local identity, not a positive estimate. With \(P=\ker E\), \(Q=1-P\), and \(W=\{E,B\}\), second-order elimination gives the exact leading cancellation

\[
 PB^2P-PW(QE^{-2}Q)WP
 =PB^2P-PBQBP=(PBP)^2=D_s^2.
\]

Thus direct compression alone overcounts the leading channel potential. The first dressed charge terms begin at weight \(-5/2\).

The [window-exclusion note](../work/window-exclusion.md) proves a conditional theorem for an **exact** reduced equation

\[
 [D_{0,N}+R_N(\lambda)]u=\lambda u.
\]

If a justified dilation virial identity holds and

\[
 \|R_Nu\|+\|i[R_N,A_N]u\|
 \le a_N\|D_{0,N}u\|+b_N\|u\|,
 \qquad a_N<1/2,
\]

then

\[
 \varepsilon=\lambda^2
 \le\frac{b_N^2}{(1-2a_N)^2}.
\]

Consequently, \(\sup a_N<1/2\) and \(Nb_N^2\to0\) would exclude finite strictly positive mass accumulation. For a separated chart the suggested remainder scale is

\[
 a_N=\alpha_N\rho_N^{-3/2},
 \qquad b_N=\beta_N\rho_N^{-5/2},
\]

so the additive target is \(N\beta_N^2\rho_N^{-5}\to0\). Neither the exact global reduction nor these rank estimates are established.

Three barriers remain substantive: total radius does not bound minimum pair separation; proper blocks carry internal Hamiltonians and possible positive thresholds; and corrected test lifts do not imply an exact norm-exhausting reduction of arbitrary embedded eigenvectors. Local core errors of the specified polynomial size can be suppressed by the interior estimate, but collision errors extend to infinity and are not covered by that argument.

## Regulator mismatch

The [BMN charge calculation](../work/susy-index-side.md) gives, on the common form domain,

\[
 |\mu|\sqrt{\langle r_3^2/18+r_6^2/72\rangle}
 \le\sqrt{q_N}+\sqrt{q^{\rm BMN}_{N,\mu}}.
\]

Combining this with interior escape proves that simultaneous bounds \(q_N\le b/(2N)\) and \(q^{\rm BMN}_{N,\mu}\le b'/(2N)\) require

\[
 |\mu_N|\le24(\sqrt b+\sqrt{b'})N^{-4/3}(1+o(1)).
\]

In particular, at \(\mu=c/N\), a state with BMN energy \(O(1/N)\) has BFSS form energy at least \((c^2/1152)N^{-1/3}(1-o(1))\). The [regulator note](../work/nonadiabatic-mass.md) gives the analogous obstruction for a positive harmonic trap. These compare the same vector in two forms; they do not bound the angle between low-energy spectral subspaces or exclude a norm-close dressed construction.

At fixed rank, every nonzero weak limit of BMN states annihilated by a real supercharge as \(\mu\to0\) belongs to the BFSS zero-mode space. This remains true for varying supercharges and diverging angular labels. Protected BPS removal therefore does not produce the positive eigenvector required here. An unprotected branch with much smaller deformation remains a possible route, but needs an independent atom-retention theorem.

## Algebraic mixing and radiation

The [root calculation](../work/channel-root-algebra.md) gives the explicit SU(3) cubic \(4\operatorname{Re}(uv\bar w)\) at a noncollinear center. It has a nonzero matrix element from the normal Gaussian vacuum to a Cartan-neutral three-boson state. The residual constant root signs are Cartan gauge transformations, so that proposal supplies no additional bosonic protection. This is a frozen potential calculation; metric and moving-slice effects are not an established full decay amplitude.

Frozen whole-fiber cyclicity actually fails when the center span leaves a spectator two-plane: the finite Cartan seed has bounded rotation weight, while neutral normal oscillators have arbitrarily large weight. Slow derivatives can change this algebra, so this does not define an exact protected sector of full BFSS.

Even a future proof of full cyclicity would not decide the question. The [observability note](../work/channel-observability.md) supplies the exact nonnegative polynomial model

\[
 H=-\partial_x^2 I+\begin{pmatrix}3&x\\x&x^2\end{pmatrix},
 \qquad \sigma_{\rm ess}(H)=[2,\infty),
\]

with embedded eigenvector \(e^{-x^2/2}(1,x)^T\) at energy four. Its first-component observation is cyclic, but its radiative source has Fourier transform proportional to \((1-k^2)e^{-k^2/2}\), vanishing exactly on shell. The example has a positive continuum threshold and is not a BFSS approximation. It demonstrates the precise logical gap between coupling or cyclicity and on-shell injectivity.

## Next decisive task

The highest-value analytic continuation is an exact low-energy reduction with a differentiated remainder estimate through the natural-radius region and proper-cluster overlaps. The conditional charge theorem supplies a concrete sufficient target, including its required rank rate. An alternative is to prove that no nonzero solution of the real Feshbach equation can lie in the kernel of every open-channel radiation map.

Neither task is replaced by a smaller quasimode residual or further counting of manifest labels. The affirmative route remains a genuinely dressed interacting finite-mass state with exact spectral retention. The negative route remains uniform dynamical control of actual eigenvectors. Both are still open in this research unit.
