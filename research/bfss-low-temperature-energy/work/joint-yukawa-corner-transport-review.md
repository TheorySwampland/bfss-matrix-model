# Joint Yukawa corner transport review

The complete [source](joint-yukawa-corner-transport.md), all sixteen numbered equations, and every supporting paragraph pass this review. The result has two distinct scales: the retained canonical corner pin costs \(O_k(1)\), giving a summable \(O_k(N^{-2})\) upper allowance for the complete charged expression, while the currently proved full separated-reference record costs \(O_k(N)\). The latter's normalized \(O_k(N^{-1})\) allowance is not summable. Neither estimate identifies a true full-reference marginal with a canonical lower-rank Gibbs state.

The [entry](../ENTRY.md), [problem](../input/problem.md), complete [promotion instruction and root read](../msg/joint-yukawa-root-read18.md), and actual promoted source were read. The supporting [twirl derivation](../msg/joint-yukawa-twirl18.md), [independent separation check](../msg/joint-yukawa-separation-check18.md), and [reference accounting](../msg/joint-yukawa-reference18.md) were read in full, including all 25, 19, and 27 equations respectively. The [normalization check](../msg/joint-pin-corner-normalization18.md), completed [scalar transport](corner-gram-pin-transport.md), [physical scalar separation](physical-separated-pin.md), and [joint rank comparison](joint-pinned-rank-comparison.md) were also checked at their relevant interfaces. The promoted source's final definitions of \(F_B\), fixed \(\theta\), the source record \(\mathcal P_z\), and the source-inclusive \(\Psi\) were read from the actual file. No mathematical correction was required.

## Equation audit

The equation numbers in this table refer to the source.

| Equation | Check | Result |
| --- | --- | --- |
| (1) | The trace-orthonormal Casimir is \(2N\), the gamma trace is sixteen, and the Majorana CAR has unit anticommutator. Their contraction gives \(\|M\|_{\rm HS}^2=32NR^2\). All rank ratios are consistent with the undilated variables. | Pass |
| (2) | Lie closure makes the corner one-particle matrix the \(AA\) compression. The alternating structure-tensor norms \(2nd_n\) and \(2Nd\) give \(a=\alpha x\); radius isotropy gives the displayed Hilbert–Schmidt mean. | Pass |
| (3) | Canonical skew blocks give eigenvalues \(\pm s_j/2\). Thus the norm is \(\|B\|_1/4\); Cauchy–Schwarz yields the rank factor \(1/16\). | Pass |
| (4) | The mixed remainder has a zero \(AA\) block and rank at most \(32b\). The mean squared Hilbert–Schmidt remainder is \(32N(1-a)R^2\). The exact variance identity retains the favorable \(-(1-a)^2F^2\) term. | Pass |
| (5) | Only the linear compression equals \(aF\). The squared deviation equals the squared norm of the nonsinglet component of \(F_Av\), so its positive contribution survives physical restriction. | Pass |
| (6) | The Clifford square has scalar coefficient \(\|B\|_{\rm HS}^2/8\) and grade-four pairing signs \(+,-,+\) inside the factor \(-2\). The variance contraction gives scalar \(4Na(1-a)R^2\). | Pass |
| (7) | Degree four gives bandwidth at most \(4\|M\|\). Its square is bounded by \(288R^2\), and the dephasing time gives \(36R^2/N^2\). Multiplication by the variance bound gives \(2304b\); the original fourth-radius moment makes the difference integrable. | Pass |
| (8) | The actual bound uses only preserved \(R^2\), while the sharper identity is explicitly evaluated in the original Gibbs state. For fixed \(k\), \(N^2a(1-a)\asymp_k N\). The unproved grade-four moment is correctly stated as a separate sufficient premise. | Pass |
| (9) | Expanding both noncommuting Yukawa squares reproduces the original square plus the positive deviation square. The raw center is \(N^2c_r\), and the coefficient is \(\kappa_F/N^2\). The remainder keeps all mixed terms. | Pass |
| (10) | The frozen scalar physical theorem gives coefficients fifteen and thirteen, including \((N,n)=(3,2)\). Scalar moment preservation applies to the actual joint channel. The single-trace premise is separate from the fermionic one. | Pass |
| (11) | The genuine restricted form has finite positive heat trace and finite actual energy mean. The new heat law gives the displayed exact record; using the old law instead gives the distinct per-label heat correction stated in the prose. | Pass |
| (12) | Natural dilation gives \(F_n=x^{-1/2}F_A\), \(Q_n=x^{-2}Q_A\). Both pin strengths are divided by \(c_G\), while the normalized Yukawa center is \(c_G\sqrt x\,c_r\). The bounds \(3/4\le c_G\le1\) hold for every allowed pair. | Pass |
| (13) | Physical Haar averaging kills the centered Gram cross term and the Yukawa anticommutator. The full separation costs acquire factors \(1-\alpha\) and \(1-a\) in the retained corner pin. Its complete actual mean is \(O_k(1)\). | Pass |
| (14) | The complete expression retains charged heat, carrier, charge entropy, and the fixed convex combination of sector and joint relative entropy. Actual probabilities, paired carriers, boundary states, and charge coherence remain those of the joint branches. | Pass |
| (15) | Both relative entropies change by the same pin-energy and charged heat-log expression. Changing the heat coefficient simultaneously cancels all charged ratios, leaving the nonpositive singlet heat ratio with the displayed sign. Only an upper allowance is claimed. | Pass |
| (16) | Completing both squares gives the full binwise scalar. With the fixed actual label law, the recorded divergence is the source-inclusive heat Bregman remainder. Its first-order derivative remains explicit. | Pass |

## Variance and channel verification

For a real skew matrix with nonzero block frequencies \(s_1,\ldots,s_r\), let \(\mathcal L(B)=(i/2)\psi^{\mathsf T}B\psi\). The normalization underlying source (3) and (6) is
\[
\|\mathcal L(B)\|=\frac12\sum_{j=1}^r|s_j|
=\frac14\|B\|_1,\qquad
\mathcal L(B)^2\le\frac{2r}{16}\|B\|_{\rm HS}^2I,\qquad
\operatorname{tr}_{\rm Cl}\mathcal L(B)^2=\frac18\|B\|_{\rm HS}^2.
\tag{1}
\]
The fermionic trace here is normalized on the complete Clifford space. The disjoint-pair part of the square has coefficient \(-2\) times the alternating sum of its three pairings; pairs sharing one index cancel. Thus the grade-four remainder is an explicitly specified observable, but it is not automatically a connected thermal cumulant.

The two independent variance derivations agree on
\[
\mathbb E_U\|\delta M_U\|_{\rm HS}^2
=32Na(1-a)R^2,\qquad
\operatorname{rank}M_R\le16\min\{d,2b\},\qquad
\mathbb E_U\|M_R\|_{\rm HS}^2=32N(1-a)R^2.
\tag{2}
\]
The sharper rank bound implies the slightly weaker \(32b\) version used by the source. The full twirl derivation also supplies the finite sixth-projector moment: on each Schur–Weyl isotypic component its coefficient is \(s_\lambda(1^n)/s_\lambda(1^N)\), with positive denominators for \(\ell(\lambda)\le N\). Its contraction against two alternating three-cycle traces has the outer minus sign from \((-i)^2\). The review checked this complete finite contraction, not just its scalar trace.

At each fixed bosonic configuration all Clifford operators are finite matrices. Quadratic conjugation preserves exterior degree, so two applications of the established Bernstein derivative estimate and the contractive dephasing semigroup give
\[
\|[F,[F,\mathcal V_A]]\|
\le288R^2\|\mathcal V_A\|,\qquad
\|\Phi_\tau^*(\mathcal V_A)-\mathcal V_A\|
\le\frac{2304b(1-a)}N R^4,\qquad
\tau=\frac1{8N^2}.
\tag{3}
\]
After multiplication by \(\kappa_F/[N^2a(1-a)]\), this is source (7). Its integral is finite before subtraction because the input has \(\langle R^4\rangle_\rho=O(N^2)\). The scalar Gram channel fixes every matrix-valued multiplier, while the Yukawa channel generally changes \(\mathcal V_A\). The estimate uses that change, not a preservation assertion. The favorable \(F^2\) term in source (4) can be retained because its spectral mean is preserved, but no stronger cancellation estimate for it is assumed.

## Physical form and countable record

The Hamiltonian form sums, rather than the bare pin multipliers separately, have the common full-singlet domain
\[
\mathcal D_N=\mathcal Q_{\rm phys}(H)\cap\mathcal Q(R^4),\qquad
F^2\le32NdR^2I,\qquad
F_A^2\le32nd_nR^2I,\qquad
H\ge\frac{Nm^2}{2}R^2.
\tag{4}
\]
The Gram pin controls a positive multiple of \(R^4\) up to a label-dependent constant because \(\|Q\|_{\rm F}^2\ge R^4/(9N^2)\). Conversely every separated Gram term is bounded by a fixed-label constant times \(R^4+1\). The Yukawa squares, including the mixed remainder, are bounded by a fixed-rank and fixed-label multiple of \(R^2+1\). The original and separated form norms are therefore equivalent to the closed sum norm on \(\mathcal D_N\); compactly supported smooth physical vectors form a dense core.

These forms are restricted to the full singlet space after taking the ambient squares. In particular \(\langle v,(F_A-aF)^2v\rangle=\|(1-\Pi)F_Av\|^2\) for physical \(v\). Compact form embedding and min–max give \(0<Z_\xi^{\rm sep}\le Z_\xi^{\rm pin}\le Z\), including at a smaller inverse temperature. This proves faithful finite Gibbs states and finite Gibbs energy and pin moments. No order-monotonicity assertion for operator exponentials, projected ambient Gibbs formula, or boundary tensor factorization is used.

Let \(B=\mathcal B_G+\mathcal B_F\). The actual branches have finite entropy and positive form moments, with finite averages, and
\[
\sum_\xi p_\xi\langle H_\xi^{\rm sep}\rangle_\xi
=\langle H\rangle_\rho+W+\overline U_G+\overline U_F+B<\infty,\qquad
-\beta\langle H_\xi^{\rm sep}\rangle_\xi
\le\log Z_\xi^{\rm sep}\le\log Z.
\tag{5}
\]
Thus the separated heat logarithms are absolutely summable under the actual law. The original pin logarithms, label entropy, and branch entropy means are already finite. All classical and quantum terms of source (11) are finite before its exact subtraction. In particular the old-label version is
\[
D(p\Vert r^{\rm pin})+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep})
=\mathfrak D_{\rm pin}+\beta B+
\sum_\xi p_\xi\log\frac{Z_\xi^{\rm sep}}{Z_\xi^{\rm pin}}
\le C_{\rm joint}+\beta B.
\tag{6}
\]
Its reference blocks are \(r_\xi^{\rm pin}\Gamma_\xi^{\rm sep}\), while source (11) uses \(r_\xi^{\rm sep}\Gamma_\xi^{\rm sep}\). Data processing applies to either genuine record and its corresponding output; it does not replace that output by a canonical corner state.

## Canonical corner and heat cancellation

For each original physical branch, the centered Haar deviations \(Q_A-\alpha Q\) and \(F_A-aF\) have zero linear twirl. In the second square the cross term is an anticommutator with the invariant \(F-N^2c_r\). Its Haar average is zero without a commutativity assumption. Consequently
\[
\overline U_A
=\alpha\overline U_G+(1-\alpha)\mathcal B_G
+a\overline U_F+(1-a)\mathcal B_F,\qquad
\overline U_A=O_{m,I,k,\kappa_G,\kappa_F}(1).
\tag{7}
\]
Both variance allowances are \(O_k(N)\), but \(1-\alpha\) and \(1-a\) are \(O_k(N^{-1})\). The original actual pin costs are uniformly bounded. The fixed-\(k\) asymptotic statement has only a finite exceptional prefix of ranks, all with finite constants.

The normalization check can be made directly at the level of the raw Yukawa square:
\[
\frac{\kappa_F}{N^2a}(F_A-aN^2c_r)^2
=\frac{\kappa_Fx^2}{\alpha}n^2
\left(\frac{F_n}{n^2}-\frac{\alpha}{x^{3/2}}c_r\right)^2,\qquad
\frac{x^2}{\alpha}=\frac1{c_G},\qquad
\frac{\alpha}{x^{3/2}}=c_G\sqrt x.
\tag{8}
\]
The Gram square has the same strength factor and center \(c_GC_j\). No undilated coefficient is imported as a normalized lower-rank center.

Each rank-\(n\) canonical pin is \(SU(n)\)-invariant and defines closed forms on the charge-sector restrictions of \(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\). The ambient bound \(H_{n,m}\ge T_n+V_n+M_n/2-C_n\), \(C_n=32d_n/m^2\), gives \(F_n^2\le(128d_n/m^2)(H_{n,m}+C_n)\). Its heat states are faithful. The actual new charge probabilities are kept throughout.

For their logarithms, the actual sector trial has energy bounded below by \(-C_n\) and finite mean \(\overline E_A+\overline U_A\). The ambient heat trace bounds the positive logarithmic tail, and the trial bounds the negative tail. For the singlet logarithm, an invariant mass-\(n\), frequency-\(\omega\) Gaussian with the full invariant fermion vacuum has \(\langle T_n+M_n\rangle=9d_n(\omega+m^2/\omega)/4\), \(\langle V_n\rangle=9d_n/\omega^2\), and \(\langle F_n\rangle=0\). Its radial and Clifford-square bounds prove
\[
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z^A_{\lambda,\xi}|<\infty,\qquad
-\log Z^A_{s,\xi}\le Cn^2(1+\|C_j\|^2+c_r^2),\qquad
\sum_\xi p_\xi|\log Z^A_{s,\xi}|<\infty.
\tag{9}
\]
The center second moments are those of the complete actual instrument. No uniform estimate on rare individual bins or preservation of the original charge law is needed.

The joint comparison keeps the actual boundary multiplicity states and paired carriers. Their support, together with faithful corner Gibbs factors, contains the support of the actual full branch, including its possible charge coherence. Actual cut, carrier, charge, and multiplicity entropy means are finite. These facts and (9) make the sector and joint cross entropies separately finite. Subtracting their Gibbs identities gives
\[
\begin{gathered}
R^A_{\bullet,\xi}-R_{\bullet,\xi}
=\beta\langle U_\xi^A\rangle_{\mu_{A,\xi}}
+\sum_\lambda s_{\xi\lambda}\log\frac{Z^A_{\lambda,\xi}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\},\\
\mathcal C_{\theta,\xi}
=\mathcal C^A_{\theta,\xi}
+\beta\langle U_\xi^A\rangle_{\mu_{A,\xi}}
+\log\frac{Z^A_{s,\xi}}{Z_n^s}.
\end{gathered}
\tag{10}
\]
The identical shifts and weights summing to one cancel every charged multiplicity heat ratio. The remaining singlet ratio is nonpositive by min–max. No \(O_k(1)\) bound on its absolute size is proved; dropping it gives only the claimed one-sided normalized allowance. The reference accounting also checks that changing the canonical corner factor shifts both original true-pin modular expressions by the same quantity, leaving their recorded remainder \(\mathfrak E_\theta\), actual label and charge terms, and true pinned boundary logarithm unchanged. This preserves the single recorded budget of the frozen rank theorem.

## Supporting review and scope

The complete supporting twirl derivation passes the coefficient, covariance tensor, Clifford square, finite sixth-projector contraction, low-rank remainder, actual cost, and finite-channel checks. The complete nineteen-equation independent derivation agrees with those calculations and additionally records the alternative corner-rank variance bound; it is not used to infer an unproved improvement. The complete twenty-seven-equation reference accounting passes the common-domain, both-label-law record, same-rank heat sandwich, canonical normalization, new charged-log, singlet-trial, and complete modular cancellation checks. That reference note has its own full author readback and independent full reads by the transport author, a physical-domain reviewer, and the root. The root also read all four complete message records before authorizing promotion.

The two moment premises stay distinct and unproved. The fermionic one is a one-sided original-Gibbs bound on the explicit grade-four contraction, of size \(N^{2-\delta_F}\) for some \(\delta_F>0\). The scalar one concerns \(\langle\operatorname{Tr}(\sum_I X_I^2)^2\rangle_\rho\), with size \(N^{2-\delta_G}\). Either premise gives the corresponding cost \(O_k(1+N^{1-\delta})\); full joint separation requires both costs to have a summable normalized allowance. An \(O(N)\) upper bound supplies no matching lower bound for Gibbs states, and an arbitrary physical example cannot settle either Gibbs premise. The separate rank-one covariance task is not an input to this result.

On the source band, translating the centers leaves both separation additions unchanged. The actual source-band pin bound and center second moments preserve all preceding construction and finiteness arguments, with the appropriate source-band constants. The original source scalar remains part of the fixed-law log heat function, and source (16) retains its first-order derivative. The second-order divergence, favorable singlet heat correction, and local energy extraction supply no proved cancellation of the remaining leading comparison.

The mixed remainder is not a boundary-only operator; the original interaction and full physical constraint persist. The true boundary modular, charged carrier, interaction, and overlap terms remain uncontrolled as a complete leading expression. The result therefore establishes the stated partial transport and summable canonical replacement, not the full pressure or energy limit, mass removal, or the low-temperature coefficient.

The actual source and this review were checked for consecutive equation tags, balanced mathematical delimiters and environments, valid local links, control characters, and trailing whitespace. Only this new review was authored in this review task; no prior source, status, journal, or commit was changed.
