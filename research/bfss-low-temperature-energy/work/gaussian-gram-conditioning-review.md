# Gaussian Gram conditioning review

All forty-five numbered equations and the intervening domain, support, countable-sum, and optimization arguments in [Gaussian Gram conditioning](gaussian-gram-conditioning.md) pass this independent complete-source audit. The construction preserves the full physical Gaussian branches, gives the claimed all-rank transfer, and keeps each selected boundary reference in the joint comparison. The actual quartic lower bound and the assembled upper comparison have the stated signs and constants. No vanishing upper bound for the final combined remainder follows from these results.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and assembled source were read. The new [instrument derivation](../msg/gaussian-instrument-response18.md), [countable joint audit](../msg/gaussian-joint-countable18.md), [pressure audit](../msg/gaussian-pressure-audit18.md), and [conditional variational derivation](../msg/gaussian-variational-response18.md) were also read. Completed corner and overlap results are used as inputs, without repeating their proofs. Physical massless positivity is the established [operator result](operator-audit.md#positivity).

The source's readback precisions are retained: the integrated kinetic cross term includes its expansion factor two, and local corner optimization preserves the global and \(A:B\) marginal entropies without asserting preservation of every possible color-cut entropy. The separate conditional-energy companion is cited for its own criterion; that criterion is not needed in the proof audited here.

| Source equation | Independent check |
| --- | --- |
| (1)–(3) | Original normalization, ordered Gram sum, fixed-mass moment input, and form-domain control |
| (4)–(8) | Continuum Kraus instrument, exact IMS cost, every countable bin, positive-cone labels, and finite Shannon entropy |
| (9)–(13) | Product phase channel, finite pointer entropy, actual-Gibbs entropy sharpening, and distinct branch-average entropy |
| (14)–(18) | Exact corner energy, charge commutation, absolute partition-log sums, sector transfer, and its positive form |
| (19)–(24) | Branch-specific boundary reference, coherent support, finite cross entropy, full joint transfer, and weighted direction |
| (25)–(29) | Arbitrary-state pressure identity, exact conditioning cost, and uniformity over every \(N>n\) |
| (30)–(32) | Physical inversion and dilation, one shared budget, and the constants \(19,38,40\) |
| (33)–(39) | Anisotropic oscillator bound, inverse conditional mean, sharp eigenvalue constant, variance error, and actual planar floor |
| (40)–(45) | Both corner optimization conventions, residual interval, output-relative-entropy identity, and the retained upper comparison |

## Normalization and form domain

The source consistently uses \(T_N=(2N)^{-1}\sum P_I^2\) and the ordered quartic sum. Its scalar Gram convention gives \(G=2N^2w(Q)\), so
\[
W_N=\frac{N^4}{N^2-4}w(Q)-\frac2{N^2-4}V_N.
\]
The denominator causes no rank-two exception in this note: \(N>n\ge2\) implies \(N\ge3\). Only the original rank-\(N\) observable \(W_N\) is used when the corner has rank two.

The source's \(C_Q\) bounds \(\langle\|Q\|_{\mathrm F}^2\rangle\). This suffices both for the fourth radial moment, since \((\operatorname{tr}Q)^2\le9\operatorname{tr}Q^2\), and for every restricted Gram matrix: \(0\le Q_L\le Q\) implies \(\operatorname{tr}Q_L^2\le\operatorname{tr}Q^2\). No commuting-eigenvector assumption is needed for the latter inequality; \(\operatorname{tr}[(Q-Q_L)(Q+Q_L)]\ge0\) proves it.

The pointwise bound \(|F_N|\le M_N/2+32d/m^2\) makes the positive-mass form norm equivalent, after adding a constant, to the separate kinetic, quartic, and mass form norm. At fixed pointer value, \(K_y\) is bounded with bounded first derivatives because its Gaussian decay in \(Q\) dominates their polynomial growth. It therefore preserves the stated domain and its physical subspace. These are bounded multiplier statements on the specified form domain, not formal manipulations with an unbounded commutator.

## Continuum instrument and label

For a positive trace-class input, \(y\mapsto K_y\rho K_y\) is trace-norm measurable. Strong continuity and finite-rank approximation establish this before any energy assumption. Positivity and the identity \(\int K_y^2\,dy=I\) make its trace norm integrable. Thus the binned states and their trace-norm sum exist, and every bin is the actual integral in source (4).

In a Frobenius orthonormal basis of \(\operatorname{Sym}_9\), \(\sum_aE_a^2=5I\). Differentiating the nine-by-nine Gram matrix gives
\[
\sum_a|\nabla Q_a|^2=\frac{20R^2}{N^2},
\qquad
\int|\nabla K_y|^2\,dy=\frac1{4\epsilon^2}\sum_a|\nabla Q_a|^2.
\]
The factor \(1/(2N)\) in the kinetic energy then gives exactly
\[
e_\epsilon=\frac{5\langle R^2\rangle}{2N^3\epsilon^2}.
\]
The cross term integrates to zero. Its absolute integral is controlled by the first radius and kinetic moments, with the coefficient \(2\sqrt5/(N\epsilon)\) after including the expansion factor two. The positive identity extends by form-core approximation or by direct-integral form convergence. Tonelli handles the positive multiplication terms, and absolute Yukawa integrability handles its signed expectation. No sixth radial moment is required.

For the spectral outcome \(Y=Q+\epsilon G_{45}\), the projected bin center has distance to the positive \(Q\) no greater than its raw center. The estimate
\[
2\,\mathbb E|Q-Y|^2+2\,\mathbb E|Y-\epsilon J|^2
\le2\cdot45\epsilon^2+2\cdot\frac{45}{4}\epsilon^2
\]
is exactly \(225\epsilon^2/2\). The label second-moment bound is also correct. Comparing its countable law to the normalized lattice Gaussian yields source (8), with finite cross entropy establishing finite Shannon entropy before it is used. There is no identification with differential entropy and no discarded exterior outcome.

## Entropy on every cut

The Gaussian overlap kernel is \(\exp(-|q-q'|^2/(8\epsilon^2))\). Its Fourier probability is a centered Gaussian with covariance \(I/(4\epsilon^2)\), giving source (9) with the stated factor. Additivity \(Q=Q_L+Q_{L^\perp}\) makes each phase a product unitary across every particular color cut. This applies to the same global channel; it is not a product-state assertion about any selected bin.

The local pure pointer has total moments at most \(45\epsilon^2+C_Q\) and exactly \(45/(4\epsilon^2)\). Optimizing a common oscillator frequency gives source (10). A purification of the original finite-entropy marginal first establishes finite output entropy. It is then legitimate to express the phase-ensemble Holevo quantity as an entropy difference. Relative-entropy monotonicity gives
\[
0\le\Delta_L\le\Delta_N.
\]
The forgotten global state is physical and has energy increment \(e_\epsilon\), so its finite Gibbs identity is \(D(\bar\rho\Vert\rho)=\beta e_\epsilon-\Delta_N\). This proves the stronger bound \(\Delta_L\le\beta e_\epsilon\).

The countable bin Holevo quantity \(\chi_L\) is distinct from that phase information. Domination \(\bar\rho_L\ge p_j(\rho_j)_L\) gives \(\chi_L\le H_J\). Tonelli for \(-\log\bar\rho_L\ge0\) proves the finite cross-entropy identity; entropy concavity proves summability of all branch entropies. Hence
\[
\delta S_L=\Delta_L-\chi_L\in[-H_J,b_\epsilon].
\]
In particular integrated, generally inefficient bins are never treated as a finite efficient instrument. The source also correctly keeps the physical CAR restriction: each needed cut can use its own compatible tensor ordering, because the local phase is bosonic and the state is even.

## Countable sector transfer

Full gauge invariance of a general multiplier would not alone prove the corner charge commutation. The source uses the stronger available fact: \(Q_A\) is invariant under the independent corner adjoint action and \(Q_B\) acts on the complementary factor. Therefore every \(K_y\) commutes with the corner isotypic projections. The charge law is preserved on average, while its average Shannon entropy changes by \(-I(J:\lambda)\).

The exact corner energy increment is \(\alpha e_\epsilon\). Applying the existing Haar identity to each original physical branch proves this from the unchanged average multiplication defect. Finite fourth radial moment justifies that identity before summation; no conditional virial relation is inserted.

The negative part of \(\log Z_\lambda\) needs its own control. The sector Gibbs inequality supplies \(-\beta E_\lambda\le\log Z_\lambda\), while the ambient heat trace controls its positive part. Finite mean absolute sector energy therefore proves the absolute logarithm sum in source (16). Mean charge preservation then gives absolute integrability of the doubly indexed bin and charge sums. The same argument applies to \(a_\lambda\) and the carrier logarithm.

A common ambient lower bound controls all positive shifted sector energies. Finite averaged corner entropy controls the multiplicity entropy sums. With these finiteness statements established, the direct-sum expansion gives exactly
\[
\delta R_{\rm sec}
=\beta\alpha e_\epsilon-\delta S_A-I(J:\lambda).
\]
Measuring the charge is a channel from the corner, so \(C_A=\chi_A-I(J:\lambda)\ge0\). The positive regrouping (18) follows. This proof neither requires a uniform estimate on each rare branch nor exchanges conditionally convergent partition-logarithm series.

## Full joint reference

The reference in source (20) uses each bin's own \(r_{\lambda|j}\) and \(\tau_{j\lambda}\). These references vary between bins. They are not identified with the original selected boundary state or with one common reference for a convexity argument.

Positivity gives support inclusion in the conditional boundary support on each occupied charge. The same conclusion for the coherent full density follows by testing the complementary projection: a positive density with zero expectation there has no support there. Since the corner Gibbs factor is faithful, \(\operatorname{supp}\mu_j\subset\operatorname{supp}\mathcal T_j\), including when the boundary factor is nonfaithful.

The three contributions to the reference cross entropy are nonnegative: the charge surprisal, \(-\log\Gamma_\lambda\), and \(-\log\tau_{j\lambda}\). The last one's expectation is the actual branch boundary entropy. Together with the absolute energy and partition-log sums already established, this makes the cross entropy finite and summable before the global entropy is subtracted. Thus
\[
R_{{\rm joint},j}
=\beta E_{A,j}+S_{B,j}-S_{N,j}
-L_j+\sum_\lambda r_{\lambda|j}\log Z_\lambda
\]
is an equality of finite terms. Charge coherence is retained in \(S_{N,j}\).

The exact transfer is consequently
\[
\delta R_{\rm joint}
=\beta\alpha e_\epsilon+\delta S_B-\delta S_N.
\]
The boundary modular operators are not asserted to cancel as fixed operators; their expectation changes through the displayed boundary entropy. In the finite-entropy countable classical–quantum state, \(\chi_N-\chi_B=I(J:A\mid B)\ge0\). This proves (23) and its convex combination (24), with one energy allowance because the two weights sum to one.

The direction is correctly limited. The possible normalized decrease of either remainder is \(O(N^{-2})\), hence uniformly \(O(n^{-2})\), at \(\epsilon=1/n\). The reverse transfer can still carry the logarithmic bin information. Including the additional charge penalty also includes \(-\theta I(J:\lambda)\). These identities do not assign the same favorable sign to the entire pressure expression.

## Exact pressure accounting

For a physical state with the finite moments stipulated in source (25), direct-sum entropy gives
\[
\langle a_\lambda\rangle+2L_A-R_{\rm sec}
=S_A-H_{\rm ch}-\beta E_A-\log Z_n^s.
\]
Substitute \(E_A=\alpha(E+k)\) and \(\mathcal J=S_A-h-\gamma S_N+\gamma S_D\). The interaction, carrier, and partition terms cancel exactly to give source (26):
\[
\mathcal K+e_{N,n}
=\frac{S_N-\beta E}{d}-\Pi_n.
\]
The relative entropy to the actual full Gibbs reference therefore appears with a positive sign on the pressure side. This identity holds for the original branches without falsely declaring them Gibbs.

Average preservation of the charge-linear and multiplication terms gives the exact first line of (27). Since \(\delta H_{\rm ch}\in[-H_J,0]\), the first entropy numerator costs at most \(H_J+b_\epsilon\). The overlap change is the sum of two differences, with coefficients \(1\) and \(\gamma\); each difference costs the same interval length \(H_J+b_\epsilon\). There is no extra factor of two. The identities
\[
\gamma d=\frac{n(n-1)(N+1)}N,
\qquad
\frac1{d_n}\le\frac4{3n^2}
\]
prove uniformity even when \(N/n\) is unbounded.

The finite averaged global relative entropy is \(\mathfrak D=\beta e_\epsilon-\delta S_N\). Source (29) consequently records the exact conditioning cost, rather than claiming a new leading pressure gain. The entropy correction transfers in mean; the original Gibbs occupation constant is not applied to every rare bin.

## Shared physical work

Bosonic inversion with unchanged fermions is a physical unitary and flips precisely the signed Yukawa expectation. Subsequent scalar dilation has energy \(q_j^-\). Positive kinetic and mass expectations imply strict convexity, endpoint divergence, and a unique finite minimizer. The full physical Gibbs relative entropy drops by \(\beta[2(F_j)_++I_j^-]\). Summing its finite nonnegative identity proves the one budget in (31). The inversion and dilation allowances must not be counted separately.

The virial estimate in (32) also passes with its sharper constants. Physical massless positivity after inversion gives \(|F_j|\le T_j+V_j\). Thus, with \(P_j=T_j+V_j+M_j>0\),
\[
-3P_j\le g_j^-\le4P_j.
\]
The trial scale lies in \([15/19,22/19]\), a subset of \([3/4,5/4]\). On the latter interval,
\[
6(3/4)^{-4}=\frac{512}{27}<19,\qquad
12(5/4)^2=\frac{75}{4}<19,
\]
so \((q_j^-)''\le19P_j\). Taylor's theorem gives \(I_j^-\ge(g_j^-)^2/(38P_j)\).

For the remaining constant, put
\[
A=\sum_jp_jI_j^-,\qquad
U=2\sum_jp_j(F_j)_+,\qquad
\overline P=\sum_jp_jP_j=T+V+M+e_\epsilon.
\]
Then \(A+U\le B_\epsilon\), \(U\le2\overline P\), and weighted Cauchy–Schwarz gives
\[
\begin{aligned}
\sum_jp_j|g_j|
&\le\sqrt{38\,\overline P\,A}+U\\
&\le\sqrt{\overline P}\bigl(\sqrt{38A}+\sqrt{2U}\bigr)
\le\sqrt{40\,\overline P\,B_\epsilon}.
\end{aligned}
\]
This proves exactly the stated coefficient \(40\), using the shared budget once. Every step is valid for finite partial sums and passes to the countable sum by monotone convergence. Finite physical energy and entropy of the remixed full optimized output follow, but no post-dilation fourth radial moment is inferred from them.

## Sharp actual quartic floor

The oscillator in (33) has nine flavor frequencies \(\sqrt{A_0}\) for each of the \(d\) real colors, with kinetic mass \(N\). Its floor is therefore \(d\,\operatorname{tr}\sqrt{A_0}/2\). Taking the stated matrix in each branch yields the coefficient \(d^2/(8N^2)\) in (34).

The inverse is of the conditional expectation \(\bar Q_j\), not the pointwise Gram matrix. A pointwise Gram matrix may be singular, including necessarily at \(N=3\), without invalidating this step. A null direction of \(\bar Q_j\) would force every occupied wavefunction to be supported on a proper linear subspace, which has zero Lebesgue measure. Normalizability excludes it.

For the 36 unordered eigenvalue pairs,
\[
w(Z)\sum_{i<k}\frac1{z_iz_k}\ge36^2,
\qquad
\sum_{i<k}\frac1{z_iz_k}
\le\frac49\left(\sum_i\frac1{z_i}\right)^2.
\]
Combining them gives \(2916\), with equality for a scalar matrix. Squaring the coefficient in (34) then gives \(729d^4/(16N^4T_j^2)\), as in (35).

The quadratic expansion of \(w\) at its conditional mean has no linear remainder in expectation. Its negative part is bounded below by minus one half the Frobenius squared fluctuation. The conditional mean minimizes squared error, so (7) bounds that averaged fluctuation by \(225\epsilon^2/2\). Jensen for \(T_j^{-2}\), with \(\sum_jp_jT_j=T+e_\epsilon\), proves (37), including the subtraction \(225\epsilon^2/4\).

Source (38) retains the finite-rank subtraction involving \(V\). At \(\epsilon=1/n\), its normalized contribution and the variance error vanish uniformly over \(N>n\), while \(e_\epsilon/N^2\) vanishes uniformly. The actual upper bound on \(T/N^2\) therefore gives exactly (39). This remains a fixed-mass statement. The Gaussian sharpness check has coordinate variance \(1/(2N\omega)\), hence \(T/N^2\to9\omega/4\) and \(w(Q)\to9/\omega^2\); the \(V\) correction in \(W/N^2\) vanishes. It checks the kinetic/Gram coefficient without identifying a Gaussian with the interacting Gibbs state.

## Conditional corner assembly

The exact corner energy polynomial (40) follows from the unchanged Haar coefficients. Optional corner inversion extracts \(2\sqrt x(F_j)_+\) per \(\alpha\), which is correctly distinguished from the full-rank \(2(F_j)_+\). The joint state after this local operation remains an embedded-\(SU(n)\) singlet; its corner marginal can carry charge.

Set \(a=x^{1/3}\). Substitution \(s=x^{-1/6}t\) gives exactly
\[
q_{x,j}(s)
=a q_j(t)+(a^{-1}-a)M_jt^2+(1-x)a^{-2}W_jt^4.
\]
Both extra terms are nonnegative. The full physical minimum differs from \(E_j\) by at most its shared physical work. This gives the lower half of (42). Testing \(t=1\) gives the upper half; in the inversion convention, using the unflipped trial is still allowed, and the parity-selected trial only improves it. The source correctly notes that this explicit interval can deteriorate as \(x\downarrow0\), even though the separate conditioning error is uniform in that limit.

For each local corner output, an ambient rank-\(n\) lower bound gives
\[
0\le\alpha G_j
=E_{A,j}-E_{A,j}^{\rm out}
\le E_{A,j}-\underline e_n.
\]
The right side is summable. Output energies, the unchanged charge-logarithm sums, and unchanged cut entropies therefore establish finiteness before either relative-entropy identity is subtracted. The equivariant unitary acts identically on each carrier, preserves the branch's actual conditional boundary marginal, and keeps the reference \(\mathcal T_j\) fixed within that bin. Hence
\[
R_{{\rm sec},j}-R_{{\rm sec},j}^{\rm out}
=R_{{\rm joint},j}-R_{{\rm joint},j}^{\rm out}
=\beta\alpha G_j.
\]
The fixed weights sum to one, proving (43). In particular the output remainders are nonnegative and summable.

Apply the completed general overlap inequality to the original physical branch, with its actual \(h_j\). Replacing its input weighted remainder using (43) gives
\[
-\frac{R_{\theta,j}}{d_n}+\frac{\beta k_j}{d}
=-\frac{R_{\theta,j}^{\rm out}}{d_n}
+\frac{\beta(k_j-G_j)}d.
\]
The identity \(\alpha/d_n=1/d\) is essential. There is no additional \(\alpha\), \(\theta\), or entropy factor on the work. Average the original charge-linear terms and then use (27) to transfer back to \(\mathcal K[\rho]\). This is exactly (44), with its explicit nonnegative allowance. Every overlap, charge, and Cartan term remains on the original branch. The only output quantity is its marked relative entropy, so the work is spent once.

Finally \(\sum_jp_jh_j\le h+b_\epsilon\le\Lambda(n-1)+b_\epsilon\), proving (45). No uniform rare-branch occupation bound or rank-\(N\) Gibbs comparison for a charged local output is used.

## Verdict

The assembled proof passes with all its parameters and support distinctions retained. Its conditioning theorem, shared physical work budget, actual quartic floor, and retained corner upper bound are new quantitative conclusions. The remaining charged heat, carrier, output-relative-entropy, overlap, and residual-energy combination in (44) has no proved vanishing upper bound. Neither the positive quartic floor nor the bounded loss of a negative relative-entropy penalty determines that complete sign. Full-sequence thermal limits, mass removal, and the prescribed low-temperature coefficient remain unproved.
