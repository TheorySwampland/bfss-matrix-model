# Gaussian joint response

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [continuation coordination](continuation18.md), [rank task](rank-task18.md), [working rank derivation](rank-response18.md), and [previous handoff](../work/continuation17-handoff.md) were read. This message owns the independent audit of the sector, full joint, and complete rank transfers. It does not repeat the completed overlap proof. No durable proof note, canonical file, or commit is changed.

The transfer formulas in the working derivation pass the algebraic audit, subject to the countable finiteness arguments below. There is a stronger positive conclusion: both the sector and the full joint relative entropy can decrease on average by at most \(\beta(1-\alpha)e_\epsilon\). This improves their individual logarithmic lower-transfer losses to a bounded loss at \(\epsilon=1/n\). It does not yet give a vanishing upper bound for the original combined rank defect.

## Notation and finite input

Use \(d=N^2-1\), \(d_n=n^2-1\), \(\alpha=d_n/d\), \(\gamma=n(n-1)/[N(N-1)]\), and \(x=n/N\). Write \(\rho=\rho_{N,m,\beta}\), \(\bar\rho=\sum_jp_j\rho_j\), and \(e=e_\epsilon\). A subscript \(L\) denotes the physical restriction to a real color subspace, with every bosonic and fermionic species retained. Entropies involving \(A\) may be evaluated before or after its fixed bosonic dilation; that dilation is unitary on the cut.

Distinguish three finite quantities:

\[
\Delta_L=S(\bar\rho_L)-S(\rho_L),\qquad
\chi_L=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L),\qquad
\delta_L=\Delta_L-\chi_L.
\tag{1}
\]

Here \(\chi_L=I(J:L)\) is the Holevo information of the countable bin record. The exact transfer formulas use \(\delta_L\), the averaged branch entropy change, rather than \(\Delta_L\).

The actual Gibbs input has finite oscillator occupation on every cut. The Gaussian instrument gives finite mean kinetic energy \(T+e\), while every nonnegative multiplication moment needed for the existing Haar formulas is preserved in mean. Tonelli therefore makes each occupied branch finite for \(T,V,M,|F|,R^4\). The fixed-rank coercive oscillator comparison gives finite entropy on each cut and on each branch. Alternatively, the pointer and finite-label bounds directly give

\[
0\le\Delta_L\le E_\epsilon,\qquad
0\le\chi_L\le H(J),\qquad
-H(J)\le\delta_L\le E_\epsilon.
\tag{2}
\]

The corresponding averaged entropies are finite, not merely the individual branch entropies. Indeed \(S(\bar\rho_L)<\infty\) and entropy concavity bound their nonnegative weighted sum. No subtraction of infinite entropies is used.

## Improved entropy gain for the actual Gibbs input

The forgotten Gaussian channel is the same mixture of product unitaries across every cut:

\[
\bar\rho=\int U_\xi\rho U_\xi^*\,d\nu_\epsilon(\xi),
\qquad
U_\xi=U_{\xi,L}\otimes U_{\xi,L^\perp}.
\]

Its phase ensemble has Holevo information \(\Delta_N\) globally and \(\Delta_L\) on \(L\), because each ensemble element has the original entropy on that system. These identities are finite: Tonelli for the nonnegative operator \(-\log\bar\rho_L\) gives the integrated cross entropy \(S(\bar\rho_L)<\infty\), and every unitary component has entropy \(S(\rho_L)<\infty\). Integrating relative-entropy monotonicity under restriction therefore gives \(\Delta_L\le\Delta_N\). This argument uses Holevo information of a probability ensemble, not differential entropy of \(\xi\).

Every \(U_\xi\) is a full gauge invariant unitary. Thus \(\bar\rho\) is physical, and its exact energy increase \(e\) gives

\[
D(\bar\rho\Vert\rho)=\beta e-\Delta_N.
\]

Consequently the useful actual-state improvement is

\[
\boxed{\quad
0\le\Delta_L\le\Delta_N\le\beta e,\qquad
-H(J)\le\delta_L\le B_\epsilon,\qquad
B_\epsilon:=\min\{E_\epsilon,\beta e\}.
\quad}
\tag{3}
\]

At \(\epsilon=1/n\) and \(N>n\), \(e\le Cn^2/N^2\le C\). Hence every forgotten marginal entropy gain is uniformly bounded, although the bin entropy remains logarithmic. This includes \(L=A,B,D,D_A\).

## Charge and partition logarithm

Let \(r_\lambda\) be the original corner charge law and \(r_{\lambda|j}\) its law in branch \(j\). The full Gram matrix is invariant under orthogonal rotations of all color coordinates; its corner contribution is invariant under the corner gauge action. Therefore every \(K_y\) commutes with the corner charge projector. Completeness yields

\[
\sum_jp_jr_{\lambda|j}=r_\lambda,\qquad
\delta H_{\rm ch}
:=
\sum_jp_jH(r_{\cdot|j})-H(r)
=-I(J:\lambda).
\tag{4}
\]

In particular \(I(J:\lambda)\le H(J)\), and the original carrier average
\(L_A=\sum_\lambda r_\lambda\log d_\lambda\) is preserved in mean.

The same preservation is valid for sector partition logarithms and \(a_\lambda\), with absolute convergence. The completed actual-corner result gives

\[
\sum_\lambda r_\lambda
\bigl(
|a_\lambda|+
|\log Z_\lambda^{\rm mult}|+
\log d_\lambda
\bigr)<\infty.
\tag{5}
\]

Applying Tonelli to the nonnegative absolute values and using (4) proves the corresponding doubly indexed integrability. Thus changing the order of the bin and charge sums is legitimate, and every occupied bin has a finite conditional sum. Charge entropy is also integrable: concavity gives
\(\sum_jp_jH(r_{\cdot|j})\le H(r)<\infty\).

The original Gibbs occupation allowance is not valid branch by branch. Any use of the general overlap theorem must retain the branch's actual Cartan entropy \(h_j\). Equation (3) gives only after averaging
\[
\sum_jp_jh_j\le h+B_\epsilon,\qquad h=S(\rho_{D_A}).
\]

## Exact energy and sector transfer

Every branch is a full physical singlet, so the already proved Haar compression identity applies separately:

\[
E_{A,j}
=\alpha\left(
E_{N,j}+(1-x)\langle\mathcal D_{N,x}\rangle_j
\right),\qquad
\mathcal D_{N,x}=W_N-V_N-\frac{F_N}{1+\sqrt x}.
\tag{6}
\]

The compression defect is a multiplication observable. Its absolute expectation is integrable and its mean is unchanged by the instrument. Hence
\(\sum_jp_jE_{A,j}-E_A=\alpha e\).
This uses no conditional Gibbs virial identity.

Let \(\sigma_{\lambda|j}\) be the conditional corner multiplicity state after the fixed corner dilation. The finite direct-sum formula is

\[
R_{{\rm sec},j}
=\beta E_{A,j}
-S_{A,j}
+H(r_{\cdot|j})
+L_{A,j}
+\sum_\lambda r_{\lambda|j}\log Z_\lambda^{\rm mult}.
\]

All terms have finite weighted sums by (1), (4), (5), and the finite energy identity. Summing gives exactly

\[
\boxed{\quad
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
=\beta\alpha e-\delta_A-I(J:\lambda).
\quad}
\tag{7}
\]

There is a positive decomposition stronger than the absolute bound in the working derivation. Measurement of the corner charge is a channel from \(A\), so

\[
C_A:=\chi_A-I(J:\lambda)\ge0.
\]

More explicitly, \(C_A\) is the charge-averaged Holevo information of \(J\) in the corner multiplicity states conditioned on that charge. Substituting \(\delta_A=\Delta_A-\chi_A\) into (7) and using (3) yields

\[
\boxed{\quad
\sum_jp_jR_{{\rm sec},j}-R_{\rm sec}
+\beta(1-\alpha)e
=D(\bar\rho\Vert\rho)+(\Delta_N-\Delta_A)+C_A
\ge0.
\quad}
\tag{8}
\]

The average sector relative entropy therefore loses at most
\(\beta(1-\alpha)e\), with no \(H(J)\) loss in this direction. This is a new directional statement; the reverse difference may still be logarithmic.

## Full joint reference

Extend the fixed corner dilation to the identity on \(B\), and denote the resulting branch by \(\widetilde\rho_j\). Its embedded-group singlet support permits charge pinching

\[
\mathcal P_{\rm ch}(\widetilde\rho_j)
=\bigoplus_\lambda
r_{\lambda|j}|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\eta_{\lambda|j}.
\]

Define \(\eta_{B,\lambda|j}\) by taking the boundary multiplicity marginal of this particular branch. The required reference is

\[
\mathcal T_j
=\bigoplus_\lambda
r_{\lambda|j}|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\eta_{B,\lambda|j},
\qquad
R_{{\rm joint},j}
=D(\widetilde\rho_j\Vert\mathcal T_j).
\tag{9}
\]

These boundary states and charge probabilities generally depend on \(j\). Using the original unconditioned boundary factors instead would produce extra boundary relative entropies; it is not the identity audited here.

The actual branch is supported on the direct sum of its charge-block supports. On each occupied charge, positivity puts its support inside the support of the boundary marginal, while \(\Gamma_\lambda\) is faithful on the corner multiplicity sector. Thus charge coherence does not violate support inclusion in (9), even when a boundary marginal is nonfaithful.

For each branch, the nonnegative direct-sum terms in its boundary entropy give
\[
\sum_\lambda r_{\lambda|j}S(\eta_{B,\lambda|j})<\infty.
\]
The averaged version is bounded by the finite mean boundary entropy. Together with (5), finite corner energy, and the charge-coherence bound by \(H(r_{\cdot|j})\), this proves the finite joint identity

\[
\begin{aligned}
R_{{\rm joint},j}
&=R_{{\rm sec},j}+I(A:B)_j-H(r_{\cdot|j})-2L_{A,j}\\
&=\beta E_{A,j}+S_{B,j}-S_{N,j}
-L_{A,j}
+\sum_\lambda r_{\lambda|j}\log Z_\lambda^{\rm mult}.
\end{aligned}
\tag{10}
\]

In particular the averaged joint relative entropy is finite, and summation gives

\[
\boxed{\quad
\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
=\beta\alpha e+\delta_B-\delta_N.
\quad}
\tag{11}
\]

The countable classical–quantum state recording \(j\) obeys
\(\chi_N-\chi_B=I(J:A\mid B)\ge0\).
This is finite because both Holevo quantities are bounded by \(H(J)\). Therefore the stronger positive identity in the working derivation is correct:

\[
\boxed{\quad
\sum_jp_jR_{{\rm joint},j}-R_{\rm joint}
+\beta(1-\alpha)e
=D(\bar\rho\Vert\rho)+\Delta_B+I(J:A\mid B)
\ge0.
\quad}
\tag{12}
\]

Equations (8) and (12) combine for every \(0\le\vartheta\le1\). With
\(R_\vartheta=(1-\vartheta)R_{\rm sec}+\vartheta R_{\rm joint}\),

\[
\begin{aligned}
\sum_jp_jR_{\vartheta,j}-R_\vartheta
+\beta(1-\alpha)e
={}&D(\bar\rho\Vert\rho)
+(1-\vartheta)(\Delta_N-\Delta_A+C_A)\\
&+\vartheta\bigl(\Delta_B+I(J:A\mid B)\bigr)
\ge0.
\end{aligned}
\tag{13}
\]

Thus the weighted remainders occurring in overlap compensation also have a bounded lower-transfer loss. All branch references in this statement remain their own actual boundary references.

## Original combined defect

For any of the physical states under consideration, keep exactly the completed definition

\[
\mathcal K[\sigma]
=\frac{\langle a_\lambda\rangle_\sigma+2L_A[\sigma]
-R_{\rm sec}[\sigma]}{d_n}
+\frac{\beta(1-x)}d\langle\mathcal D_{N,x}\rangle_\sigma
-\frac{J[\sigma]}{\gamma d}.
\tag{14}
\]

The entropy expression for the two overlap gaps is
\(J=S_A-S_{D_A}-\gamma S_N+\gamma S_D\).
Consequently

\[
|\delta J|\le(1+\gamma)\bigl(H(J_{\rm bin})+B_\epsilon\bigr).
\]

Here \(J_{\rm bin}\) is the classical bin record, distinguished from the overlap quantity \(J\). For the sector change, (7) gives
\[
|\delta R_{\rm sec}|
\le\beta\alpha e+H(J_{\rm bin})+B_\epsilon.
\]
The charge and multiplication terms in (14) are preserved in mean. It follows that

\[
\begin{aligned}
\left|\sum_jp_j\mathcal K[\rho_j]-\mathcal K[\rho]\right|
&\le\frac{\beta e}{d}
+\bigl(H(J_{\rm bin})+B_\epsilon\bigr)
\left(\frac1{d_n}+\frac{1+\gamma}{\gamma d}\right)\\
&\le C\frac{1+\log n}{n^2},
\qquad \epsilon=1/n,\quad N>n\ge2.
\end{aligned}
\tag{15}
\]

The all-rank denominator is exact:
\(\gamma d=n(n-1)(N+1)/N\ge n(n-1)\).
There is no comparable-rank assumption hidden in (15).

## Exact pressure accounting

Define the state-dependent entropy correction

\[
e_{N,n}[\sigma]
=\frac{H_{\rm ch}[\sigma]}{d_n}
+\left(\frac1{\gamma d}-\frac1{d_n}\right)S_A[\sigma]
-\frac{S_{D_A}[\sigma]}{\gamma d}
+\frac{S_D[\sigma]}d.
\tag{16}
\]

This \(e_{N,n}\) is an entropy correction and is distinct from the Gaussian energy \(e=e_\epsilon\). Expanding \(R_{\rm sec}\), using the exact compression energy (6), and cancelling the partition and carrier terms proves for every physical \(\sigma\) with the finite moments, cut entropies, and charge sums stipulated above

\[
\boxed{\quad
\mathcal K[\sigma]+e_{N,n}[\sigma]
=\frac{S(\sigma)-\beta E_N(\sigma)}d-\Pi_n
=\Pi_N-\Pi_n-\frac{D(\sigma\Vert\rho)}d.
\quad}
\tag{17}
\]

Its average is exactly the pressure accounting asserted in the working derivation. In particular

\[
\begin{aligned}
\Pi_N-\Pi_n
&=\sum_jp_j\bigl(\mathcal K[\rho_j]+e_{N,n}[\rho_j]\bigr)
+\frac1d\sum_jp_jD(\rho_j\Vert\rho),\\
\sum_jp_jD(\rho_j\Vert\rho)
&=\beta e-\delta_N.
\end{aligned}
\tag{18}
\]

The second term is nonnegative and at most \((\beta e+H(J_{\rm bin}))/d\). The branches are not lower- or full-rank Gibbs states; their precise variational deficit remains present.

## Useful sign and remaining question

Equations (3), (8), and (13) are useful improvements beyond a two-sided logarithmic error estimate. The forgotten entropy gains on all cuts are bounded by the physical energy injection, and both retained relative entropies are almost nondecreasing in the averaged conditional ensemble. Their normalized possible loss is only
\[
\frac{\beta(1-\alpha)e}{d_n}
=O_{m,I}(N^{-2}),
\quad(\epsilon=1/n,\ N>n).
\]

This is in particular uniformly \(O(n^{-2})\). The direction for a negative coefficient must be kept explicit:
\[
-\sum_jp_jR_{\vartheta,j}
\le -R_\vartheta+\beta(1-\alpha)e.
\]
It bounds the averaged negative penalty from above using the original one. Reversing that comparison still needs the upper-transfer estimate and may cost \(O(1+\log n)\). Thus these positive identities preserve the leading penalty under conditioning; they do not by themselves bound the original complete pressure defect by a smaller conditional value.

Moreover, the full overlap-compensation numerator contains \(-\vartheta H_{\rm ch}\) as well. Its corresponding penalty satisfies only
\[
\delta(R_\vartheta+\vartheta H_{\rm ch})
\ge-\beta(1-\alpha)e-\vartheta I(J:\lambda).
\]
The logarithmic label contribution has not disappeared. The accompanying changed overlap gap also has no proved sign. No extensive lower bound on the original retained relative entropies or the charged-corner extracted work follows from these transfer identities.

Equation (17) also proves that the complete corrected defect decreases on average by the nonnegative global relative entropy divided by \(d\). That is exact Gibbs variational accounting; its gain is at most \(O((1+\log n)/N^2)\). Counting it again as an independent leading compensation would be incorrect.

The quantitative task still open is an upper bound on the conditional average of the full carrier, charged heat, original interaction, and retained relative-entropy expression. The physical conditional virial and Yukawa sign bounds constrain some of its moments, but do not by themselves determine the sign of \(W_N-V_N-F_N/(1+\sqrt x)\). No full-sequence pressure, energy, mass-removal, or low-temperature conclusion follows from this audit.

The accounting applies to the original Gaussian bins. Physical energy and entropy remain finite after the separately optimized full-rank branch dilation, which is enough for its Gibbs work inequality. Applying the radial-fourth-moment-dependent rank comparison to that optimized countable remixture would additionally require integrability of the post-dilation radial fourth moment. It is not implied here by finite physical energy alone.

## Independent check

The complete [countable joint audit](gaussian-joint-countable18.md) and [pressure audit](gaussian-pressure-audit18.md) were read. Both pass all requested transfer formulas and the new actual-Gibbs strengthening (3), (8), and (13). The countable audit supplies an explicit positive cross-entropy proof before any signed subtraction; the pressure audit supplies the exact change of the entire overlap-compensated upper bound and identifies its remaining charge-information and overlap terms. Their stated direction and moment guards are retained above.

Targeted structural validation passes for these three owned messages: 18, 29, and 32 numbered equations respectively, 26 local links, paired math delimiters and environments, unique tags, control characters, and trailing whitespace. The path-specific diff check also passes. This is a check of the three new messages, not a claim of whole-unit validation.

## Durable review handoff

The parent has now assigned this branch sole ownership of the eventual Gaussian conditioning review after the source author assembles the complete source. The complete current [instrument response](gaussian-instrument-response18.md), [variational response](gaussian-variational-response18.md), and new inverse-Gram section of [rank response](rank-response18.md#actual-bracket-quartic-lower-bound) were read for that integration. Their shared inversion/dilation budget, oscillator inverse-Gram inequality, pair-eigenvalue constant \(2916\), conditional variance subtraction \(225\epsilon^2/4\), and uniform positive planar lower bound on \(W_N\) pass this branch's direct algebraic check. The assembled source still needs its one complete independent read and proof audit before the durable review is written. No source, canonical file, or commit is edited here.

## Assembled corner bound

The new [assembled conditional corner comparison](rank-response18.md#assembled-conditional-corner-comparison) passes this branch's independent sign and factor check. In one original Gaussian branch, the valid general overlap estimate has the right side
\[
\frac{\langle a_\lambda\rangle_j+2(1-\vartheta)L_j
-R_{\vartheta,j}-\vartheta H_j+2\vartheta h_j}{d_n}
+\frac{\beta k_j}{d}
-\frac{1-\phi}{\gamma d}J_{C,j}.
\]
The additional corner operation is a single unitary, chosen separately in each branch, consisting of its optimized scalar dilation and optionally bosonic inversion. It commutes with the corner action and preserves that branch's full charge law, invariant carrier, and actual conditional boundary state. Its global and corner entropies are unchanged. Hence both relative entropies decrease by exactly \(\beta\alpha G_j\), and so does their fixed convex combination. Since \(\alpha/d_n=1/d\), the energy contribution becomes precisely \(\beta(k_j-G_j)/d\), with no extra \(\alpha\), \(\vartheta\), or bin entropy factor.

All carrier, charge, Cartan, and overlap terms in that inequality remain evaluated on the original physical branch. Only the displayed output relative entropy refers to the local corner output. That output is not used in the rank-\(N\) Gibbs variational principle and need not be a full rank-\(N\) singlet. Averaging the inequality and using the absolute original-\(\mathcal K\) transfer (15) proves the proposed bound.

Countable output finiteness does not require a post-dilation fourth-radius estimate. If \(\underline e_n\) is the common lower bound of the ambient rank-\(n\) Hamiltonian, then
\[
0\le\alpha G_j=E_{A,j}-E_{A,j}^{\rm out}
\le E_{A,j}-\underline e_n.
\]
The upper bound is integrable over the original bins. Thus the output corner energies are integrable, and the coercive oscillator comparison gives the required finite entropies. More directly, the exact branch identities give
\[
0\le R_{\vartheta,j}^{\rm out}
=R_{\vartheta,j}-\beta\alpha G_j
\le R_{\vartheta,j},
\]
so their average is finite by the previously proved original-branch summability. The conditional boundary reference is fixed only during this local step, not across different original Gaussian bins.

For the durable source, the conditioning allowance can simply be defined as the explicit nonnegative bound in (15). If it is denoted \(\epsilon_{\rm cond}\), the text must mean a chosen adequate allowance, rather than claiming the inequality for every number in the interval from zero to that bound. The parent text already states that it may be taken equal to the displayed bound.

This assembly is a genuine all-rank upper comparison for the original defect, with the residual energy controlled by the new two-sided interval. It still contains the unbounded-in-sign conditional carrier/heat/output-relative-entropy combination. The positive lower bound on \(W_N\) does not change that limitation.

The [independent integration check](gaussian-pressure-audit18.md#assembled-conditional-comparison-audit) was read and agrees with the proof. It identifies one required support-wording precision in the parent assembly: embedded \(SU(n)\)-singlet support belongs to the jointly transformed state on \(A\otimes B\), while its corner marginal remains generally charged and is only \(SU(n)\)-invariant. Replace “the corner output has embedded corner-singlet support” by “the joint output after the corner operation has embedded \(SU(n)\)-singlet support.” This does not alter any displayed identity.

## Assembled source readback

The complete 45-equation Gaussian source has now been read independently. Every formula and its countable/domain use passes; the author's two subsequent prose precisions were read and confirmed. The sole durable review has been written and is undergoing its own full readback. Its new virial constants \(19,38,40\) also passed the additional [independent coefficient check](gaussian-pressure-audit18.md#conditional-virial-constant-check).

The new companion citations were checked for scope. The conditional corner energy result imposes its explicit energy/kinetic relation and does not sign the complete pressure defect. The matrix Gram Hardy product inequality is stated for \(N\ge4\); specifying this rank condition in the optional citation after source (39) would make its distinction from the present Gaussian proof, valid for \(N>n\ge2\), completely explicit. Neither companion result is needed to justify the present 45 equations.

## Final review freeze

The complete [durable review](../work/gaussian-gram-conditioning-review.md) has now passed its own full readback. The source author's explicit \(N\ge4\) precision in the optional Hardy citation was read and passes. The source and review also pass balanced-environment and path-specific diff checks, and the source's tags are exactly (1) through (45). The parent reports a passing whole-unit structural validation of 424 Markdown files, 3580 local links, and 363 anchors. No mathematical or scope correction remains in this review; it is now frozen. The complete retained pressure remainder is still uncontrolled, as stated in its verdict.
