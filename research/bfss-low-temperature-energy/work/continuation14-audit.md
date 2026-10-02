# Continuation 14 audit

This independent audit covers the mathematical additions to [status](../output/status.md) and the six corresponding sections of [Continuation 14](journal.md#continuation-14--adaptive-normal-state-and-multiblock-correction) through commit 87c7957. The six batches are 09783d1, dc39de3, 801c81a, e3a3076, 7c71edb, and 87c7957. Their mathematical conclusions are supported by the complete source and review coverage below. One journal attribution was corrected and the changed canonical text was read back. Separate addenda extend the coverage to ffe32a3, 8cfb625, 48540fe, 06fa622, 553000a, b3003b6, 35fe533, ec62f90, 870773b, 46a72f8, 59f6750, 4045f0e, and dd60565; they do not silently extend the original six-batch audit.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The coordinating reviewer checked every canonical addition in the six-commit diff, the full current Continuation 14 journal text through the charged-derivative section, and the status completion table. Four independent review assignments read the complete mathematical batches indicated below; the coordinating reviewer independently rederived the fixed-rank obstruction and its entire finite certificate. This is an audit of the new claims and their combination, not a new review of every older theorem linked by the status document.

## Coverage

| Batch | Complete source and review coverage | Result |
| --- | --- | --- |
| Rectangular Riesz | [Source](ab-riesz-control.md), [review](ab-riesz-review.md) | The amplitude-independent column Schatten estimates, constants, and stated endpoints agree with the canonical record. |
| Adaptive vacuum | [Source](adaptive-normal-vacuum.md), [review](adaptive-normal-vacuum-review.md) | The actual normal connection is retained; the physical radial-core estimate is a vacuum estimate. |
| Fixed-rank derivative obstruction | [Source](adaptive-normal-derivative-obstruction.md), [review](adaptive-normal-derivative-obstruction-review.md), [exact certificate](check-adaptive-normal-derivative.py) | The source lower bound and the review's exact asymptotic coefficient are correct. |
| Quadratic squeeze generator | [Source](adaptive-quadratic-generator.md), [review](adaptive-quadratic-generator-review.md) | The bound acts on the original Schur carrier under separately stated single-particle and mean-color hypotheses. |
| Gaussian cutoff obstruction | [Source](normal-screen-cutoff-obstruction.md), [review](normal-screen-cutoff-obstruction-review.md) | The actual frame, clipped charge, Gamma law, and permitted Casimir sequence support the stated obstruction. |
| Conditional operator Gram | [Source](normal-cutoff-gram.md), [review](normal-cutoff-gram-review.md) | The operator lower bound, normalized channel, entropy allowance, and Gram derivative bound retain their hypotheses. |
| Physical multiblock correction | [Physical source](physical-multiblock-dressing.md), [physical review](physical-multiblock-dressing-review.md), [rotation source](multiblock-rotation-bound.md), [rotation review](multiblock-rotation-bound-review.md), [triangle audit](multiblock-triangle-audit.md), [exact certificate](check-multiblock-triangle.py) | The full physical Gaussian comparison and fixed-parameter remainder are supported; one explanatory journal sentence overattributes the first resolvent. |
| Compact reference carrier | [Source](compact-screen-source.md), [review](compact-screen-source-review.md), later cross-reference in the [Gram source](normal-cutoff-gram.md) | The exact reference-space isometry and kinetic estimate are supported; no actual normal transport theorem is inferred. |
| Charged radial-core obstruction | [Source](adaptive-charged-derivative-obstruction.md), [review](adaptive-charged-derivative-review.md) | The prescribed squeeze fails the stated uniform derivative error bound; the absent spectator adjoint gap and pointwise scope remain explicit. |

The Riesz and compact-source review assignment also read the entire conditional Gram source and checked the original clipping and Casimir conventions. The cutoff assignment checked the required underlying carrier conventions. The multiblock assignment read and executed the full symbolic triangle checker and obtained a second independent check of the fixed-block-count scope. Thus the source coverage is complete for the six batches rather than a check confined to titles, summaries, or equation labels.

## Canonical correction

At e3a3076 and 87c7957, the first paragraph of the direct physical multiblock journal section says that both pointwise rotations use the full boson-plus-fermion first resolvent. That attribution is too broad. The cross rotation \(S\) uses the complete first resolvent, whereas the transverse internal rotation \(T\) is defined by the fermion commutator in physical-source equation (9), with denominator \(4r_{ab}^2\). Both rotations preserve the scalar density because both are pointwise unitary.

The accurate sentence is: “The cross rotation uses the full boson-plus-fermion first resolvent; both pointwise rotations preserve the scalar density.” The root applied this correction and the coordinating reviewer read back the corrected paragraph. No estimate or cancellation changes. The status paragraph now also repeats the conditions \(w>0\) and \(R\ge R_0(w)\), making that paragraph self-contained.

The status opening date was refreshed to 2026-10-02. The six-batch canonical audit passes after the verified wording correction.

## Adaptive claim

The vacuum source controls the weighted intrinsic derivative by \(\operatorname{Tr}p^{-1}\) and the extrinsic normal-space derivative by \(\operatorname{Tr}p\). Its constants satisfy \(972/16<64\) and \(486/16<32\), giving the recorded \(O(nq+n^2/\Lambda^2)\) physical cost on the radial core. The complex Gaussian derivative coefficient is \(1/4\); changing a constant mass convention in the normalized Gaussian does not change that metric.

The fixed-rank obstruction is compatible with this result because its corner radial trace is \(6R^2+4\). Its complete derivative consists of the displayed \((v,w)\) pair and one additional orthogonal pair. The former has derivative matrix element \(-3R^2/4\) and metric asymptotic \((3\sqrt{30}/400)R\); the latter contributes \(R^{-3}/8+o(R^{-3})\). The exact certificate checks that the derivative vanishes on the remaining orthogonal complement. Neither this calculation nor the vacuum estimate controls charged excitations.

For the original fixed Schur carrier, the quadratic-generator estimate retains its exact vacuum term and all number-preserving, pair-creation, and pair-annihilation terms:

\[
D+4a\ell+4(b+a/r)(C+n\ell),
\qquad
D+14(b+a/r)C
\quad\text{under the stated row bound}.
\]

Here \(C\) is the sum of the two original \(U(n)\) color Casimirs. The actual adaptive squeeze has not been shown to satisfy useful bounds for the required \(a,b\). The canonical text correctly avoids applying this conditional algebraic result to that squeeze without the missing estimates.

The charged counterexample explicitly tests the prescribed Kato frame and positive-fourth-root squeeze. It has \(\sum_I\operatorname{Tr}A_I^2=7n\), \(G\ge1\), and \(C_\lambda/n^3\to2\zeta^4\), yet its flavor-averaged pointwise physical derivative cost divided by \(n^2\) grows at least as a positive multiple of \(\sqrt n\). The actual connection contributes as an unamplified subtraction, and the chosen state belongs to the original clipped boson-fermion Cartan component. This is stronger than the fixed-rank amplitude example but takes \(B=0\). The canonical record correctly preserves the missing spectator adjoint gap, the possibility of compensating input derivatives or different frame choices, and the absence of an integrated physical energy or thermal conclusion.

## Support and transport claim

The Riesz proof gives a shifted norm strictly below two, removes the shift with factor \(\sqrt{1+128b^2/c}\) at \(p=4,4/3\), and then uses rectangular column duality to control the normal projection. The statement is about the pointwise projection in the column Schatten norm. It does not control the entire Kato propagator, a matrix operator-norm support ball, or the derivative of a squeezed state.

At the actual \(A=0\) expander base, the specified Gaussian carrier has the correct scalar adaptive precision and a color-row-preserving Kato frame. The allowed high-weight sequence gives the stated uniformly small cutoff Gram norm even after flavor averaging. The stronger frequency requirement concerns this uncut Gaussian construction. The separate universal compact-support angular lower bound remains compatible with a small interface cost, so it cannot be used to rule out a rebuilt carrier. No lower bound for the actual Gibbs probability of the exceptional representations or configurations has been obtained.

The conditional Gram result starts from support of the entire source, not from one-state moment control. It proves an operator inequality and normalizes every Kraus map with the same positive Gram inverse square root. The residual intertwining is required separately for each Kraus map; averaged covariance alone would not prove singlet support. Its entropy loss is at most \(-\log(1-\varepsilon)\), and the two bad-set factors in the inverse-square-root derivative bound are justified. The source derivative remains outside that calculation, and the other kinetic factor still acts on the Gram-modified input.

The compact matrix-ball construction supplies the required kind of charged source in the eight-direction reference space. Its Gram normalization is scalar on each full Schur factor, its positive and negative variables are independent, and its boundary behavior places it in the required flat form domain. The two integration-by-parts identities give the recorded linear-Casimir kinetic estimate. This establishes neither useful support after actual normal transport nor the complete derivative of the new determinant weight.

The generic Haar estimate still requires \(b^2t^2\lesssim\kappa^2\Lambda^2\zeta^2\). Coupled to the usual compact-source localization cost, this sufficient estimate has an incompatible small-\(\zeta\) scale. The canonical record treats it as a limitation of that estimate and construction, not as a universal obstruction to physical recovery.

## Multiblock claim

The physical construction uses one actual spectral chart, all nine slow Gaussian coordinates, every relative center, and all invariant slow fermion labels. It retains both flat and orbital kinetic energy and the full potential. The triangle terms, with common factor \(n_an_bn_c/N\), sum to

\[
\frac{28}{\alpha\beta}
-\frac{32}{\alpha\beta}
+\left(\frac4{\alpha\beta}-\frac8{\gamma^2}\right)
+\frac8{\gamma^2}=0,
\qquad \gamma=\alpha+\beta.
\]

The nonzero sea-active Yukawa coefficients have full excitation denominator \(2\gamma\). This triangle calculation, its finite certificate, and the separate rotation-column lemma agree. The physical proof also retains the entire conditional orbital covariance rather than replacing it by a diagonal approximation.

The final remainder is
\(CK^2N^2(1+w^2+w^{-4})R^{-3}+o_{K,R,w}(N^2)\), and the regulator adds the stated \(m^2(K^2R^2+w^{-1}+R^{-1})\) normalized allowance. The small remainder is uniform in positive block ranks after fixing \(K,R,w\). The explicit \(K^2\) in the displayed term does not make the unquantified small remainder uniform when \(K=K(N)\) grows.

The optimal equal-fraction Gaussian internal energy remains \(27K^{-4/3}/4\), while the retained entropy remains proportional to \(K^{-1}\). Accordingly the canonical record does not infer an improved entropy exponent, an improved vacuum envelope, a theorem for arbitrary correlated slow bosonic states, or a thermal limit.

## Completion and boundary

These batches constitute research progress: they prove an actual vacuum derivative estimate, provide conditional charged-generator and support tools, construct a new compact reference carrier, establish a direct physical Gaussian multiblock comparison, and identify concrete failures of stronger proposed recovery bounds. They do not establish the full-sequence fixed-mass rank limit, the subsequent finite massless limit, the \(14/5\) law, or its prescribed coefficient. None is a strict counterexample to the entire problem. The completion table correctly keeps every full target requirement open.

The six-batch audit does not cover later sources or canonical additions except through the explicit addenda below. Any subsequent mathematical additions need their own complete review before this document may be used to support them. Structural document checks and exact finite certificates do not substitute for the analytic scope distinctions above.

## Native-frame addendum

The coordinating reviewer and a separate review assignment each read all fifteen equations of [native-normal-frame-obstruction.md](native-normal-frame-obstruction.md), the complete [independent review](native-normal-frame-obstruction-review.md), and both canonical additions in ffe32a3. The coordinate placement, mixed holomorphic-antiholomorphic highest weight, physical fermion clipping, form domain, row-phase kinetic inequality, and rank powers were rederived.

The counterexample constructs a particular complex Hilbert–Schmidt coordinate isometry that sends the active variables of the two determinant powers into separate output rows. Native determinant weighting preserves their coordinate phase charges \(dk\) and \(-dk\). Since both row vector fields have length at most the support radius \(a\), their orthogonal contributions give kinetic quotient at least \(d^2k^2/(2Ma^2)\). The exact Gram normalization cannot evade this test because its desired uniform operator bound is equivalent, by positive congruence, to the unnormalized relative bound \(K\le BG\).

For \(n=u^{10}\), \(q=u^8\), \(d=u^4\), and \(k=u^{11}\), the original clipped label has \(C_\lambda\le12nq^2<32nq^2\). The kinetic lower bound is \(u^{20}/(4a^2)\), while even the relaxed comparison \(a^{-2}(nq+C_\lambda/q)\) is at most \(13u^{18}/a^2\). The divergent ratio is correct and persists for a rank-dependent \(a\).

The construction concerns arbitrary Hilbert–Schmidt isometries as a class, through this particular counterexample; it does not assert that every frame has the same concentration. The constructed coordinate image has not been realized as an actual Sylvester normal kernel. Its row-phase eigenvector argument concerns the fixed unrotated carrier, and it need not persist under a common flavor rotation. Both canonical additions expressly preserve these limits, leave the flavor-averaged native Gram channel open, and make no claim about actual Gibbs weights or the prescribed thermal limits.

The two reviewers independently requested an existential wording correction in the status paragraph. Commit 8cfb625 changes the phrase to “存在一个坐标标架把”; the changed paragraph was read back. This resolves the only quantifier ambiguity identified in the native-frame canonical summary.

## Expander addendum

The coordinating reviewer and a separate review assignment each read the complete [expander derivative source](adaptive-expander-derivative-obstruction.md), all nineteen equations, the complete [review](adaptive-expander-derivative-review.md), the entire [finite matrix check](check-adaptive-expander-derivative.py), and the relevant canonical additions in 8cfb625. The coordinating reviewer also checked all corrections carried by that commit. The analytic reduction and asymptotic were independently rederived. This extends the preceding \(B=0\) obstruction to an example with the additional spectator adjoint gap.

The primary expander input was checked directly on pages 1–2 of [Hastings's original paper](https://arxiv.org/pdf/0706.0556). Its Hermitian construction uses two independent Haar unitaries and their adjoints when \(D=4\); the absolute nontrivial spectral radius tends in probability to \(\sqrt3/2\). Thus any fixed \(\rho\in(\sqrt3/2,1)\) provides a suitable pair at every sufficiently large spectator rank. This rankwise existence inference does not require one probability-one event covering all ranks.

The Hermitian real and imaginary parts have exact square sum \(dI\). Their commutator quadratic form is \(4\varepsilon^2\langle X,(1-\Phi)X\rangle\), giving adjoint gap \(2d(1-\rho)\). The source's compensating scalar centers make the full block matrix traceless while preserving the rectangular cross map \(A_IZ-ZB_I\). The internal adaptive precision continues to use the declared traceless corner variable \(A\). Direct expansion verifies the total physical radius
\(7n+qd-(q^2/M)\sum_I\tau_I^2\le7n+qd\).

The disjoint spatial supports of corner and spectator eliminate the mixed term in \(G\), so the cross gap is at least \(1+d\). The orbit-column reduction gives an exact scalar \(2\times2\) high-frequency block and a paired low eigenvalue three, even for noncommuting spectators. The factor \(F_h-3I\) cancels in the fourth-root divided difference. Its resulting skew part has a positive coefficient determined by \(C_d^{1/4}\), and the complete normalized flavor difference satisfies \(\mu_d(R)/\sqrt R\to\gamma_d>0\). The first orbit-column remainder is lower order, so it cannot cancel this term.

The original clipped carrier and its actual normal connection are retained. The frame connection appears as the unamplified term \(-\alpha\), while the averaged passive expectation is proportional to \(\ell\mu_d(R)\). Jensen and Cauchy yield the recorded lower bound. With \(q=\zeta n\), \(R=\sqrt n\), and \(\ell=\lfloor\zeta^2n^{3/2}\rfloor\), the retained radius is \(7n\), the charge satisfies \(C_\lambda/n^3\to2\zeta^4\), and the physical derivative divided by \(n^2\sqrt n\) has lower limit at least \(\gamma_d^2\zeta^4/[2(1+\zeta)]\).

The maintained finite script was inspected and executed by the coordinating reviewer. All twelve noncommuting spectator cases passed, with maximum exact-formula discrepancy \(7.272\cdot10^{-15}\) and positive sampled adjoint gaps. This is a numerical check of the finite block formula and tensor conventions; the analytic argument and primary theorem establish the rank-independent gaps and asymptotic.

The updated canonical text correctly restricts the obstruction to the specified uncut Kato-frame and positive-quarter-power isometry, pointwise in the base. It does not exclude covariance-preserving input unitaries, compensating input-section derivatives, support-modified carriers, or actual-state estimates. It supplies neither an integrated full-Hamiltonian lower bound nor a BFSS thermal counterexample. The preceding vacuum derivative theorem remains compatible with this excited-state obstruction.

## Finite-frame addendum

The coordinating reviewer and a separate review assignment each read the complete [tree source](tree-normal-frame-obstruction.md), all twenty-one equations, its complete [review](tree-normal-frame-review.md), the complete [finite approximation source](expander-free-approximation.md), all twenty-two equations, its complete [review](expander-free-review.md), and both canonical additions in 48540fe. The four source and review files were checked against that commit and had no later changes at the time of audit. Both independent checks passed without requesting a correction.

The exact Kato endpoint is \(VY=((1-LG^{-1}L^*)Y,-iG^{-1/2}L^*Y)\). On the infinite model, the entire Hilbert–Schmidt space decomposes into regular-tree orbit summands, so the gap \(6-2\sqrt5\) is a full Hilbert-space gap. The finite-rank edge input has both matrix row and column norms at most \(\sqrt3\). Its divergence has the required signs: six at the root, four on the interior shell, and minus one at the boundary. The Green function gives unweighted boundary occupation \(1/4\), and the rate-six Poisson walk gives the lower bound

\[
\|(VY)_9\|_{\rm op}
\ge\frac2{\sqrt{3\pi}}\sqrt R-\frac9{4\sqrt\pi}.
\]

The positive part outside the selected time interval is discarded without assuming that the entire heat integrand is positive. The scalar infinite adaptive precision makes the adaptive map a fixed multiple of \(V\); no infinite-dimensional Gaussian measure or trace is used.

The finite bridge supplies the additional facts that an infinite-model argument alone cannot prove. Its adaptive Haar-query construction establishes the fixed-radius near-orthonormal word orbit by conditional sphere tails and a stopped recurrence. This event can be intersected with the vanishing-trace event and the paired \(D=6\) expander event, without assuming independence. The primary [Hastings theorem](https://arxiv.org/pdf/0706.0556), including its page-ten probability estimate following equation (44), permits the threshold \(4/5>\sqrt5/3\). The resulting centered spectator has adjoint gap \(6/5\).

The low-dimensional corner word block is padded by trace-balancing scalar entries and a seventh-coordinate mass. This gives individually traceless finite corner and spectator tuples and a full rectangular gap

\[
G_\ell\ge\min\{3/10,K_0/4\}I
\]

for every fixed prescribed \(K_0>0\), while \(\sum_I\operatorname{Tr}A_I^2\le K_0n_\ell\). The low-row gap uses the absolute-value commutator inequality and the rank bound \(k/q\le1/2\); the padding rows are separately controlled by the seventh coordinate. The estimate therefore holds on the entire rectangular space rather than only on the embedded tree witness. All corner and spectator operator norms remain bounded.

The rank construction has \(n_\ell\ge q_\ell\), with \(q_\ell/n_\ell\to\zeta\) for every fixed real \(0<\zeta\le1\). For rational \(\zeta\), selecting dimensions along the appropriate multiples keeps that ratio exactly equal to \(\zeta\). Arbitrarily small fixed \(K_0\) is allowed because the nontrivial word block occupies a vanishing fraction of corner rows.

The finite boundary does not have scalar adaptive covariance. The source instead transfers the entire compressed operator \(F_\ell^{\rm ad}=V_\ell^*\mathcal P_\ell V_\ell\) on a common positive spectral interval, and then applies uniform polynomial approximation to its inverse fourth root. This proves convergence of the actual finite map \(V_\ell(F_\ell^{\rm ad})^{-1/4}\), in addition to the frame. It is not a replacement of the finite compression by the limiting scalar.

The two-sided isometric matrix embedding preserves both vertical column and horizontal row norms for each fixed supported input. Its Hilbert–Schmidt output error controls both endpoint errors. Fixing each tree witness before choosing a sufficiently large finite rank therefore transfers its diverging ninth component, for both the frame and the full adaptive map. The combined corollary is unconditional because the independently established tree source supplies exactly the witness required by the bridge.

The canonical record correctly states a deterministic endpoint obstruction for these specified maps. It does not claim a fourth-moment obstruction, failure of every possible normal frame, failure after flavor averaging, or positive Gibbs mass of the bad inputs. The basic finite corner is reducible. An additional macroscopic-irreducibility result is not part of this addendum, and none of the prescribed thermal limits is settled here.

## Native-energy addendum

The coordinating reviewer and a separate review assignment each read [native-screen-energy.md](native-screen-energy.md), all sixteen equations, its complete [review](native-screen-energy-review.md), [flavor-native-charge-cost.md](flavor-native-charge-cost.md), all thirteen equations, its complete [review](flavor-native-charge-cost-review.md), and both canonical additions in 06fa622. The four proofs and reviews passed the independent mathematical audit.

The negative log determinant has positive ambient Hessian. Tracing it over an isometric subspace is bounded by its full matrix Laplacian. Its radial identity and the determinant-weighted divergence give the exact first moment; radial Cauchy bounds the remaining squared resolvent moment by the kinetic energy itself. Absorption requires \(p>s\). With the real-gradient coefficient \(1/(4M)\), the actual substitution \(r=8q\), \(s=9q\), \(p=18q\) gives

\[
T_{\rm cross}\le
\frac{4n^2q+117nq^2}{Ma^2}
\le\frac{17nq}{a^2}
\qquad(9q\le n,\ M=n+q).
\]

The domain and boundary argument justify the integrations on the actual normal subspace. Tensoring the spectator normal and relative scalar factors, with a fixed division of the radius, gives a normalized full normal vacuum of real dimension \(16nq+8(q^2-1)+9\) and vertical cost \(Cnq/a^2\). This is a fixed-base construction. It has not controlled the moving scalar normalization, corner derivative, orbit connection, or tube Jacobian.

Both reviewers requested that the canonical statement repeat \(9q\le n\) next to its explicit constant seventeen. Commit b3003b6 adds that hypothesis in both canonical occurrences; the coordinating reviewer read both changes back. That is the range used by the displayed source inequality, and the clarification resolves the quantitative scope issue.

For a homogeneous harmonic carrier, the polynomial-gradient cross term cancels exactly in the full weighted kinetic integral. The Laplacian identity nevertheless leaves a weighted polynomial derivative form \(\mathsf D\) in the remaining moment equation. The source preserves this form and its exact flavor-averaged Gram \(\mathsf G\), with the correct \(a^{-2}\) scaling. Its sufficient estimate
\(\mathsf D\le C(n^2q+nC_\lambda/q)a^{-2}\mathsf G\)
is not proved. On \(C_\lambda\le32nq^2\), its right-side coefficient is between \(n^2q\) and \(33n^2q\); consequently the missing estimate is equivalently \(\mathsf D\le Cn^2qa^{-2}\mathsf G\), up to an absolute constant. The Casimir restriction does not by itself establish this weighted operator comparison.

The companion flavor example packs entire input color-row spaces into two output columns, so every common \(U(8q)\) rotation preserves their phase charges. Testing the common averaged Gram normalization on the correctly transformed input vector retains the lower bound \(d^2k^2/(2Ma^2)\). This is a test-vector bound, not a claimed operator lower bound for every input.

For unrestricted labels, taking \(k\) large at fixed dimensions and then choosing a permitted dimension sequence forces a charge scale comparable to \(C_\lambda/q\); the reference coefficient \(C_\lambda/n\) is not uniformly sufficient for arbitrary frames. The explicit hard-cutoff sequence, however, gives only a lower bound of the permitted vacuum order \(nq/a^2\). Under the actual cutoff both complete candidate targets lie between \(nq/a^2\) and \(33nq/a^2\). Thus that sequence neither disproves the missing charged gradient estimate nor proves an upper bound for it. The coordinate frame has not been realized as an actual Sylvester normal space.

## Macroscopic addendum

The coordinating reviewer and a separate review assignment each read all fifteen equations of [macroscopic-frame-obstruction.md](macroscopic-frame-obstruction.md), its complete [review](macroscopic-frame-review.md), the status and journal additions in 553000a, and the actual event in the [Gibbs irreducibility statement](gibbs-block-irreducibility.md#statement). The separate assignment additionally read the complete Gibbs source and obtained another independent scope check. The construction and scope checks pass without a requested correction.

The extra centered bulk expander has amplitude squared \(K_0/12\), while the seventh-coordinate mass has squared amplitude \(K_0/2\). Their combined radial contribution is at most \(3K_0n/4+o(n)\). Trace-balancing scalars introduce no cross term with the centered bulk matrices. The seventh-coordinate padding retains its nonzero lower eigenvalue also at odd padding dimension, so the full rectangular gap remains \(\min(3/10,K_0/4)\); no commutativity with the new bulk expander is needed.

For a rank-\(s\) projection with low compression \(R\) and bulk compression \(Q\), the exact projection identities give
\(\operatorname{Tr}Q^2=s-2\operatorname{Tr}R+\operatorname{Tr}R^2\).
With low rank \(k=o(n)\), this yields
\(\operatorname{Var}_{n-k}(Q)\ge s-2k-s^2/(n-k)\).
It is at least \(s/3\) uniformly for \(\eta n\le s\le n/2\) at sufficiently large rank. Complement symmetry then establishes the full interval \([\eta n,(1-\eta)n]\), with leakage lower bound \(K_0\eta n/30\). The separate interval \(q/2\le s\le q\) has bound \(K_0q/60\) only under its additional hypothesis \(n\ge2q\). The source does not confuse that statement with the full fixed-\(\eta\) result, which also allows \(q=n\).

The low-row rectangular subspace reduces every old and new coefficient and every coordinate inclusion. Thus the entire imaginary-coordinate projection path, Kato evolution, and frame endpoint agree on it before and after bulk modification. The adaptive multiplication operator has the same restricted low block, so the complete compressed operator and its negative fourth root also agree there exactly at each finite rank. This preserves both row and column endpoint witnesses, rather than only a limiting scalar covariance.

The Gibbs comparison is set monotonicity. Enlarging the radial threshold and decreasing the leakage threshold shrink the theorem's bad event and retain its probability upper bound. Choosing the new leakage threshold strictly below the constructed deterministic lower bound places the examples in a compatible legitimate good event. This does not show membership for every previously fixed stronger threshold, and it gives no Gibbs probability lower bound for the examples or their neighborhoods. The result therefore excludes a pointwise endpoint estimate on that deterministic class; a Gibbs-weighted estimate and the full thermal target remain open.

## Harmonic-connection addendum

The coordinating reviewer read the complete [harmonic generator source](harmonic-adaptive-generator.md), all twenty-two equations, its complete [review](harmonic-adaptive-generator-review.md), the complete [dilation connection source](dilation-connection-obstruction.md), all twenty-nine equations, its complete [review](dilation-connection-obstruction-review.md), and both canonical additions in b3003b6. Separate assignments audited each complete batch; the harmonic assignment obtained a further independent generator and original-carrier check. All checks pass without a new canonical correction.

The common flavor action preserves every color-pair annihilator and hence their joint kernel. The mean Hermitian pair annihilator vanishes on that kernel; its creator remains and contributes the exact vacuum trace and a one-body term through the commutator. The traceless contraction is controlled by the completely positive color map and its transposed coefficient matrix, with Hilbert–Schmidt operator norm at most \(ra\). This argument is a compressed form estimate and permits all external correlations.

The mean skew number term is the generator of the mixed color representation. Its real directional Gram bound therefore costs \(b_Kc_\mu\). On the original clipped Cartan component, \(c_\mu=c_\alpha+c_\beta=C\le C_\lambda\); this is not an identification of the bosonic Casimir with the total coupled Casimir. The mutually orthogonal number, creation, and annihilation output degrees yield the stated sum without an additional triangle factor. Under \(2\le r\le n/4\) and the partition row assumptions, the non-mean coefficient is at most

\[
\left(\frac32+\frac{28}3+\frac13\right)\frac arC
=\frac{67}6\frac arC
<12\frac arC.
\]

The resulting clipped estimate is \(D+(b_K+12a/r)C_\lambda\), with the exact vacuum term \(D\) retained. An arbitrary anti-Hermitian color first jet can cancel the mean skew coefficient at one point. The normalized partial-trace Schwarz inequality bounds the correction's square sums, so the corrected full square sums are at most \(4a\), while \(S\) and \(D\) are unchanged. This gives \(D+48aC/r\) at that point. It neither supplies a global equivariant gauge nor lowers the energy of a fixed physical section whose input is transformed inversely.

The coordinate generator is an anti-representation. Direct pullback differentiation gives \(J=dB\,B^{-1}-B\alpha B^{-1}\), retaining the ordinary input derivative. Under the covariance-preserving factor \(B\mapsto OB\), its skew part transforms as \(K\mapsto dO\,O^*+OKO^*\). The correct curvature convention is

\[
R_K=dK-K\wedge K
=S\wedge S-\frac12
\left(BF_\alpha B^{-1}+B^{-1}F_\alpha B\right).
\]

The actual scalar-precision normal example has \(q=1\), even \(n\), and \(F_{\alpha,xy}=a^{-2}(E_{12}-E_{21})\otimes I_n\). The factors from \(T^2=I_n/n\) and \(G^{-1}=nI_n/a^2\) cancel, so there is no extra rank factor. It has \(K=-\alpha\) and nonzero \(R_K\), which obstruct any smooth unitary elimination of the full connection in a neighborhood. Its spatially traceless curvature does not by itself obstruct elimination of the flavor mean.

The separate constant-normal example has an actual constant Kato frame, with \(A_9=A\), \(q=1\), and \(B=f(A)\otimes I_r\). At a simple-spectrum point, equivariance forces \(O=\bigoplus_iO_i\). Exact elimination of the flavor mean on every color orbit tangent would require

\[
\frac1r\operatorname{Tr}(O_iO_j^*)
=\frac{2b_ib_j}{b_i^2+b_j^2}.
\]

The left matrix has rank at most \(r^2\); the right matrix is the Gram of linearly independent exponentials and has rank \(n\). This proves the exact obstruction for \(n>r^2\), including actual \(r=8\), \(n>64\), without the evenness restriction of the first example. The normalized real root direction has two off-diagonal entries, exactly cancelling its coefficient \(1/2\), so the residual lower bound has the denominator \(n(n-1)D_A^2\) stated in the source.

Both canonical paragraphs preserve the distinction between full connection and flavor mean, the equivariance and rank hypotheses, and the absence of a useful rank-uniform residual estimate. The condition \(n>r^2\) does not address the screen regime \(r=8q\) with \(q\) proportional to \(n\). Input derivatives can still compensate these coordinate coefficients. The harmonic improvement and exact gauge obstructions therefore remain consistent with the prescribed-frame derivative counterexamples, and prove no complete supported physical recovery or thermal limit.

## Cayley addendum

The coordinating reviewer read the complete [Cayley source](cayley-adaptive-gauge.md), all thirty-two equations, the complete [review](cayley-adaptive-gauge-review.md), all 330 lines of the [matrix checker](check-cayley-adaptive-gauge.py), and the exact status and journal additions in 35fe533. The scalar phase identity, both actual invariant blocks, complete flavor trace, harmonic input application, rescaled obstruction and kinetic normalization were independently rederived. Two separate complete audits concur; one also obtained a further independent mathematical check.

The spectral map \(O_y(B)=i(B-iy)(B+iy)^{-1}\) is smooth, unitary and equivariant on the entire positive cone. It commutes with \(B\), so the modified coordinate dilation preserves the Gaussian vacuum exactly and every oscillator expectation. Its transformed coordinate map has the same norm; the previously proved arbitrary-contraction estimate therefore preserves the quartic upper bound, without asserting equality of the quartic expectation.

The derivative of this unitary is included. Coordinate composition has the reversed matrix order, and the actual coefficient is \(M_{\widetilde B}=(\nabla\widetilde B)\widetilde B^{-1}-\alpha\). For the original two obstruction families, the fixed choice \(y=3^{1/4}\) converts the high-low passive coefficient to a real antisymmetric block. Its complete flavor trace vanishes. In the expander case this uses the actual disjoint spatial supports of the isometries: it does not assume the spectator entries are real or commuting. The remaining first orbit column has spectral-orbit coefficient \(O_d(R^{-2})\), full logarithmic coefficient \(O_d(R^{-3/2})\), and the extra diagonal-trace factor \(O_d(R^{-1})\), giving mean \(O_d(R^{-5/2})\).

The unamplified Kato connection has operator norm \(O_d(1)\) and Hilbert–Schmidt norm \(O_d(\sqrt q)\). Normalized partial trace over \(r=8q\) therefore contributes only a bounded mean-color coefficient. The resulting bounds for the specified unit direction are \(a\le C_dR\), \(b_K\le C_d\), and the exact vacuum trace \(D\le C_dqR\). The harmonic theorem applies on the original clipped carrier, allowing arbitrary external correlations and giving

\[
\mathbb E_{\rm flavor}
\|\nabla_{H_0}(U_{\widetilde B}\psi)\|^2
\le C_d\left[qR+\left(1+\frac Rq\right)C_\lambda\right]\|\psi\|^2.
\]

The input is fixed in the declared frame during this derivative. A varying input retains its own product-rule term. With \(q=\zeta n\), \(R=\sqrt n\), and \(C_\lambda/n^3\to2\zeta^4\), division by the actual kinetic normalization \(2Mn^2\) gives a finite limit superior \(C_d\zeta^4\). Thus the modified map repairs the original growth in that direction; it does not estimate the sum over all corner directions.

Rescaling both small corner edges by \(\sigma\) changes the low fourth root to \(z_\sigma=(1+2\sigma^2)^{1/4}\) and changes the actual spectral-orbit coefficient by its displayed factor \(\sigma\). The real high matrix has strictly positive limiting determinant \(4d/(d+2\sigma^2)\). The exact scalar identity multiplies the original imaginary symmetric coefficient by \(\eta_y(x)\eta_y(z_\sigma)\), where \(\eta_y(t)=(t^2-y^2)/(t^2+y^2)\). Since both high roots diverge, their \(\eta_y\) tend to one. The remaining coefficient is therefore

\[
\mu_{d,\sigma,y}(R)
=\gamma_{d,\sigma}\eta_y(z_\sigma)\sqrt R+o(\sqrt R),
\qquad \gamma_{d,\sigma}>0.
\]

The full flavor calculation supplies the factor \(2\sqrt2\sigma/\sqrt{d+2\sigma^2}\), followed by division by eight. The negative off-diagonal entry of the limiting fourth root proves the positive sign of \(\gamma_{d,\sigma}\). On the same original condensate, fixed bidegree removes the pair expectation and the bounded connection changes the mean by at most \(2\ell\|\alpha\|\). Jensen and Cauchy give exactly the source lower constant \(\gamma_{d,\sigma}^2\eta_y(z_\sigma)^2\zeta^4/[2(1+\zeta)]\) after division by \(n^2\sqrt n\).

Every fixed \(y\) misses at least one of \(\sigma=1,2\). These two families have common cross gap at least \(1+d\), the same positive spectator adjoint gap, and retained corner radius squared at most \(9n\). The last qualification is important: the full physical squared radius also includes \(qd-(q^2/M)\sum_I\tau_I^2\). The coordinating reviewer and an independent reviewer requested that the journal explicitly say “retained corner radius squared at most \(9n\)” in place of the unqualified radius phrase. The coordinating author applied that change and added the full physical bound \(9n+qd\); the changed paragraph was read back, including its committed form in ec62f90. This resolves the precision issue. The status already states only shared radial constants and needs no change on this point.

The checker was inspected in full. It constructs the actual orbit column and exact frame, differentiates the entire compressed matrix, uses a continuous quarter-root divided difference and the differentiated Cayley factor, and compares the full color mean with an independent block expression. It includes the incidental \(R=\sigma\) eigenvalue coincidence without unstable division. The reported thirty cases cover both \(\sigma\) values, zero and complex noncommuting spectators, and three amplitudes. Their existing author and reviewer executions passed, with maximum full-mean discrepancy \(3.959\cdot10^{-15}\). No unchanged rerun was needed for this audit. These finite checks concern the covariant coefficient \(J\); the Kato connection, Fock estimate, rankwise expander existence and full tube geometry are separate analytic inputs.

With the radius clarification, both canonical additions correctly distinguish the matched-direction repair from failure of the fixed scalar parameter class. They do not rule out adaptive parameters, another spectral phase, flavor mixing, or compensating input derivatives, and do not claim a full-direction derivative theorem, tube support, physical recovery or thermal conclusion.

## Ward addendum

The coordinating reviewer and a separate independent assignment each read the complete [native Ward source](native-screen-ward.md), all twenty-two equations, its complete [review](native-screen-ward-review.md), the complete [covariant native obstruction](covariant-native-obstruction.md), all eighteen equations, its complete [review](covariant-native-review.md), and both canonical additions in ec62f90. The subsequent journal paragraph join has no semantic change. The source files and reviews were unchanged from the audited commit at the start of this check; the later regularity clarification described below was read back by both reviewers.

The native map retains the common flavor variable, fermion target and full operator Gram. On fixed reference coordinates, the only base dependence is in a real determinant weight. Its positive interior and polynomial injectivity imply strictly positive Gram at each base point. The common bounded coordinate support and boundary vanishing at the stated finite power justify continuous first differentiation, without a uniform Gram lower bound. The separate reviewer requested that the sentence asserting derivatives of all orders along color orbits explicitly refer to the finite-dimensional Gram functions and their inverses; finite covariance alone does not imply such smoothness for the Hilbert-space maps with a finite-power moving cutoff. The source and its review now state this restriction and assert only the continuous first derivatives needed for \(\mathsf B,\mathsf J\). Both changes were read back, including their committed form in 870773b, and the issue is resolved; all formulas and canonical scope statements pass.

Differentiating finite covariance gives the target generator \(\mathcal S_t=\tau_{\mathcal F}(t)-\mathscr L_t\), with the minus sign from coordinate pullback. The input singlet equation therefore becomes the exact output singlet equation, including every fermion generator. Reality of the weight gives the ordered operator identity \(\mathsf B^*d\mathsf B=\tfrac12d\mathsf G\). With \(\mathsf H=\mathsf G^{1/2}\), direct differentiation proves

\[
\alpha=\frac12[\mathsf H^{-1},d\mathsf H],
\qquad
\beta^*\beta
=\mathsf H^{-1}
\left[(d\mathsf B)^*d\mathsf B
-\frac14(d\mathsf G)\mathsf G^{-1}(d\mathsf G)\right]
\mathsf H^{-1}\ge0.
\]

The first expression is anti-Hermitian; the second is positive because it is the square of an orthogonally projected derivative. No factor commutation was used. Range and orthogonal components give the exact derivative decomposition with the original input derivative retained. Along a color orbit, Gram conjugation gives the contrast coefficient \((h_i-h_j)^2/(2h_ih_j)\). It need not be bounded by the input charge alone.

Color tangent energy uses the pseudoinverse of the actual orbit inertia. The polynomial color derivatives are bounded by the full Euclidean gradient times \(\|Y\|_{\rm op}^2\), in that direction only, and omit variations of \(Y^*Y\). In the expressly auxiliary scalar-fermion case, the double commutator gives \(C_E\mathsf G+\tfrac12\sum_tD_{X_t}^2\mathsf G\); the full fermionic formula retains its extra terms. None of these identities estimates the desired native polynomial gradient from an unweighted Casimir.

For the companion generic example, \(n=u^{10}\), \(q=u^8\), \(d=u^4\), and \(k=u^{11}\) obey all coordinate capacities and the hard charge cutoff. Every component of the irreducible carrier has the same polynomial degree \(L_{\rm pol}=2dk\). In complex dimension \(D=8nq\), the exact matrix scaling is \(\mathsf G_{0,a}=a^{2D+2L_{\rm pol}}\mathsf G_{0,1}\). Thus the unit vector \(\mathsf G_{0,1}^{1/2}v/\|\mathsf G_{0,1}^{1/2}v\|\) is independent of \(a\), and its Gram-normalized output is exactly the bad normalized polynomial. The two output row phases give vertical cost at least \(u^{20}/(4a^2)\), while \(nq+C_\lambda/q\le13u^{18}\).

A principal corner tuple exists strictly inside every fixed positive radial core. Passing to \(PU(n)\) removes its scalar stabilizer. The orbit-normal map is an injective local diffeomorphism on a sufficiently small normal ball, by the inverse function theorem and compactness; it therefore supplies a genuine open product tube. Its exact volume is \(j(s)\,dg\,ds\). The generic seed frame is constant on the whole slice and extended by color conjugation. Balanced bosonic and fermionic charges ensure that both the frame and output descend independently of the chosen central lift.

The section \(\chi(s)\rho(g)x_0\) is an exact normalized singlet. Schur orthogonality gives one orthonormal contragredient corner copy and its precise invariant marginal; this is a correlated input, not an independent color average. Gram covariance cancels the opposite carrier rotations pointwise, leaving \(\chi(s)\mathcal U_g\mathcal J_{0,a}x_0\). Unitarity of the actual coordinate rotation then preserves the same vertical quotient under integration with the complete volume density.

For each fixed rank the input is smooth and compactly supported, so its corner kinetic \(K_u\) is finite and independent of \(a\). The proof does not bound it uniformly in rank. Given a proposed constant \(C\) and fixed \(\eta>0\), one first chooses \(u^2>52C\), fixes this input, and only then takes

\[
a^2<
\frac{u^{20}/4-C(nq+C_\lambda/q)}
{(1+\eta)K_u+1}.
\]

This order proves failure of a constant uniform in rank and all positive admissible radii. It does not prove failure at a prescribed radius independent of \(K_u\). Both canonical additions preserve this distinction, the absence of a right flavor average, the absence of an actual Sylvester realization, and the lack of an \(O(n^2)\) input kinetic or Gibbs assertion. The exact Ward identity is confined to the fixed-reference real-weight map; moving physical-frame and tube-density derivatives remain additional terms.

## Native-vacuum derivative addendum

The coordinating reviewer read all eighteen equations of [native-screen-inverse-moment.md](native-screen-inverse-moment.md), its complete [review](native-screen-inverse-moment-review.md), all eighteen equations and the unnumbered vertical refinement of [native-screen-corner-derivative.md](native-screen-corner-derivative.md), its complete [review](native-screen-corner-derivative-review.md), and every canonical change in 870773b, including the completion table. The four final files agree with those read before the commit. The mathematical derivations and constants pass, with the spectator hypothesis clarification for the completion described below.

The primary marginal theorem was checked directly in [Prékopa's original paper](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf), Theorem 6 on printed page 342. It applies to the real orthogonal decomposition into the complex section and its complement. The zero-extended determinant density is even and log-concave; at \(p>2\), its first two derivatives glue to zero at every boundary stratum. The section marginal is therefore even and log-concave, with a twice differentiable maximum at zero. Translating the integration variable removes the component of each ambient direction along the section. Differentiating the remaining marginal gives the full ambient score inequality

\[
p\,\mathbb E_W[\nabla u\otimes\nabla u]
\preceq\mathbb E_W\operatorname{Hess}u.
\]

Both differentiated terms are individually integrable, using adjugate polynomials and the factor \(g^{p-2}\), so no divergent cancellation is involved. The theorem controls transverse ambient score components as well as the section score. Its trace, the exact Euler identity \(p\mathbb ET=d\), and \(T^2\le s(U-T)\) give

\[
\mathbb EU\le\frac{ns+nd/p}{p-s}
=n+\frac{4n^2}{81q}
\le\frac{13n^2}{81q}
\quad(s=9q,\ d=8nq,\ p=18q,\ 9q\le n).
\]

The equality of coefficients and the condition \(p>s\) are retained. Radius rescaling changes the ambient squared gradient by \(a^{-2}\) and leaves this dimensionless inverse moment unchanged.

The alternative argument in the corner review also passes. The boundary inequality was checked directly in [Kolesnikov–Milman](https://arxiv.org/pdf/1310.2526), Theorem 1.2(1) at \(N=\infty\) and Remark 1.3. Symmetric smooth convex sublevels supply the permitted exhaustion. The ambient directional score is odd, and the matrix \(H^{1/2}V(V^*HV)^{-1}V^*H^{1/2}\) is an orthogonal projection. Applying the inequality and passing through the integrable determinant-weighted expressions gives the same ambient estimate, without assuming the inverse moment in advance.

For the actual cross normal bundle, differentiating \(L^*V=0\) and transporting its coordinate by \(-\alpha_HY\) gives the exact shape derivative \(\nabla_HZ=-LG^{-1}D_H^*Z\). With \(X=G^{-1}L^*\nabla_Zu\), real traceless Hermitian completeness bounds the sum over each corner basis by \(\|Z_IX^*\|_{\rm HS}^2\). Summing nine block operator-norm bounds yields \(\sum_jf_j^2\le36U/c\), without an additional corner-rank factor.

The divergence-free intrinsic coordinate rotation contributes no scalar-normalization derivative. Differentiating the scalar Gram consequently gives the exact centered derivative \(\nabla_H^{\rm N}\varphi=-(p/2)(f_H-\mathbb Ef_H)\varphi\). The sum of variances is at most

\[
\frac{9p^2}{c}\mathbb EU
\le\frac{144n^2q+2916nq^2}{c}
\le\frac{468n^2q}{c}.
\]

Division by the actual corner coefficient denominator \(2M\) gives \(234nq/c\). The same inverse moment, with the cross-coordinate coefficient \(1/(4M)\), gives \(T_{\rm cross}\le(4n^2q+81nq^2)/(Ma^2)\le13nq/a^2\) on the identical normalized vacuum. These estimates use no corner amplitude bound and no lower scalar-Gram estimate. The corner bound is independent of a fixed radius; a base-dependent radius would contribute another derivative.

The normalized scalar vacuum and its covariant derivative are real, so their full inner product vanishes, including its imaginary part. The tensor product with any separate metric-bundle section therefore has the exact sum of input and vacuum kinetic forms, with input coefficient one. This is a statement about the induced bundle connection before applying a tube metric or density.

For full normal completion, the fixed diagonal spectator and relative-center spaces have no corner variation or mixing with the cross block. Tensoring the fixed supported factors and reducing the cross radius by three retain the corner constant and give total vertical cost \(Cnq/a^2\). The precise spectator dimension \(8(q^2-1)\), however, uses the irreducibility assumption of the referenced regular fixed-spectator chart: the joint commutant of \(B\) must be scalar. The coordinating reviewer requested that the completion paragraph and its review state this assumption explicitly. Both now do so, and the review derives the spectator orbit-map rank \(q^2-1\) and complementary normal dimension. The corrected complete sections and their committed form in 46a72f8 were read back, as were the corresponding status and journal clarifications. This resolves the source hypothesis issue while preserving the cross result through the product identity under its cross gap alone; for example, \(B=0\) with \(q>1\) instead has spectator normal dimension \(9(q^2-1)\).

The canonical completion table now correctly records one compatible compact scalar vacuum with both vertical and covariant corner derivative bounds. It still marks the rank limit and full target incomplete. The charged polynomial-gradient comparison, charged operator-Gram derivative, orbit extension, tube metric and density, and complete interacting recovery are not established by these scalar estimates. Multiplication by a general charged polynomial does not preserve the log-concavity used in the proof.

## Color-CP addendum

The coordinating reviewer and a separate independent assignment each read all thirty-one equations of [harmonic-cp-generator.md](harmonic-cp-generator.md), the complete 227-line [review](harmonic-cp-generator-review.md), all 171 lines of the [exact checker](check-harmonic-cp-generator.py), and every source and canonical change in 46a72f8. This includes the preceding native completion correction. The CP identities, constants, block norms and canonical scope pass both independent rederivations without a requested correction.

The flavor expansion gives the exact Hermitian Kraus maps \(\Psi_S,\Psi_K\). Their matrices on Hermitian color space are real symmetric and have the same operator norm as their complex Hilbert–Schmidt action. The conjugate orientation places the color transpose in \(\mathsf T_b\), so no positivity of a partial transpose is assumed. Color completeness gives the precise one-body contraction \(E_X=\sum_\xi\operatorname{Tr}(C_\xi^X)C_\xi^X\).

The single-orientation passive covariance has the normal-ordering correction \(rB_K-E_K\). The positive–negative Haar contraction contains a rightmost harmonic annihilator in its first term; compression kills that term and retains \(-r^{-1}\sum_\xi\mathsf T_a(C_\xi)\mathsf T_b(C_\xi)/\Delta\). Combining the two passive orientations therefore yields the exact negative square

\[
-\frac1{r\Delta}\sum_\xi
\left[\mathsf T_a(C_\xi)-\mathsf T_b(C_\xi)\right]^2,
\qquad \Delta=r^2-1.
\]

The pair contraction supplies \(2\mathcal Q_S^{ab}/\Delta\), the exact vacuum trace \(D\), and the exact one-body matrix \(T_S\). The three output bidegrees are orthogonal. Their sum proves the source's compressed identity with \(R=T_S+(rB_K-E_K)/\Delta\), without a triangle factor between passive orientations.

Real diagonalization and Cauchy on vectors of generators bound the two passive quadratic forms by \(\lambda_K(c_\alpha+c_\beta)\), and the pair form by \(\lambda_S\sqrt{c_\alpha c_\beta}\). They permit all external correlations. Replacing only the Hermitian one-body matrix by its positive part is order preserving under second quantization; its degree and Casimir–Hilbert–Schmidt bounds can be minimized separately in the two sectors. Dropping the negative square thus gives exactly

\[
D+\mathcal M_K+
\frac{\lambda_KC+2\lambda_S\sqrt{c_\alpha c_\beta}}{r^2-1}
+\mathfrak h_{\alpha,\beta}(R).
\]

The mean passive form \(\mathcal M_K\) remains separate. Under the additional row/column hypothesis, \(-n\lambda_KI\le E_K\le n\lambda_KI\) and \(T_S+T_K\le aI\) give the stated coarse matrix bound. With the partition row range, \(n\ell\le2C\) yields the coefficient \(\lambda_S+3\lambda_K\) and the factor \(4/3\) on \(a\ell\). The exact normalization \(\kappa_X=\lambda_X/r\), and the estimate \(\|T_S\|_{\rm HS}^2\le aD/r\), preserve the stated powers and constants.

For common off-diagonal color support, the matrix-space diagonal blocks exchange a rectangular completely positive map and its Hilbert–Schmidt adjoint. Schatten interpolation gives norm at most \(\sqrt{b_Pb_Q}\). The separate off-diagonal matrix blocks exchange \(Z\mapsto\sum_\xi A_\xi ZA_\xi\) and its adjoint; two correctly dimensioned Hilbert–Schmidt pairings bound this map by both \(b_P\) and \(b_Q\). Their minimum is at most the geometric mean, proving the full superoperator bound. The same support gives \(E=0\) and the stated exact block form and Hilbert–Schmidt estimate for \(B\). Addition of bounds is correctly restricted to disjoint Kraus subfamilies; splitting individual Kraus matrices would introduce cross terms.

The exact checker constructs the whole twelve-dimensional harmonic kernel in the sixteen-dimensional bidegree-\((1,1)\) space. Its two nonreal Hermitian coefficients test the color transpose and linear contraction. It verifies both compressed passive and pair-annihilation identities entrywise, and verifies that their unrestricted versions fail. Its independent three-color example has CP norm \(\sqrt2\), direct square norm \(2\), and \(\|B\|_{\rm HS}^2=6\), saturating the new geometric-mean bound. The author and reviewer already executed the unchanged script successfully; its complete code was inspected here without a redundant rerun. These finite identities check conventions and do not substitute for the arbitrary-rank proof.

The canonical record correctly presents an algebraic improvement for the original harmonic carrier. It does not assign harmonicity to the squeezed output, derive actual BFSS matrix norms from harmonicity alone, remove the mean passive form, or prove a global connection or physical recovery estimate. The correction of the native completion hypothesis is limited to that completion and does not strengthen the assumptions of the cross-normal bounds.

## Summed-family addendum

The coordinating reviewer and a separate independent assignment each read the complete [summed-family source](summed-cayley-family.md), all twenty-three equations, its complete [review](summed-cayley-family-review.md), the complete [local-gauge source](summed-cayley-local-gauge.md), all twenty-three equations, its complete [review](summed-cayley-local-gauge-review.md), both complete matrix checkers, and the exact canonical additions in 59f6750. The [summed checker](check-summed-cayley-gauge.py) has 279 lines and the [local checker](check-summed-cayley-local-gauge.py) has 162 lines. All six files remain identical to that commit at the time of audit. Both rederivations pass without a requested correction.

The exact Kato frame sends the three orbit vectors \(u_i\) to their ninth-coordinate colors and fixes their partners \(v_i\). This gives the displayed eight possible compressed spectral values, with low values in \([2,4]\) and high values comparable to \(R^2\), independently of multiplicity. Direct contraction gives the three columns of \(T=V^*PLG^{-1}\): two bounded low columns and the high coefficient \(-3R^2/(2\sqrt2)\). The extrinsic compression derivative and the intrinsic precision derivative are both retained.

The scalar Cayley Fréchet multiplier has bounds \(O(1)\), \(O(R^{-3/2})\), and \(O(R^{-2})\) on the low–low, mixed, and high–high blocks. Summing over at most eight spectral values avoids any dimension-dependent multiplier assertion and gives coefficient norm \(O(\sqrt R)\) for each unit corner direction. Support is preserved by the base factors and their functional calculus.

The full Hermitian derivative basis splits into a fixed number of exceptional-color directions, exceptional-to-bulk roots, and bulk directions. Same-sign bulk directions give a scalar-flavor coefficient, while opposite-sign directions give zero covariant coefficient. Thus the bulk contributes no traceless-flavor Kraus map. The root directions have Kraus square bounds \(CrnR\) on the four exceptional colors and \(CrR\) on the bulk. The off-diagonal CP lemma gives

\[
\lambda_S+\lambda_H\le CrR\sqrt n.
\]

The actual one-body matrices satisfy \(\|T_S\|_{\rm HS}\le C(nR+n^{3/2})\), \(D=r\operatorname{Tr}T_S\le Cr(nR+n^2)\), and \(\|(rB_H-E_H)/(r^2-1)\|_{\rm HS}\le CnR\). The last estimate uses zero color trace for every root Kraus matrix and fixed four-color support for the exceptional linear contraction. These bounds are for the covariant logarithmic coefficient before separating the actual connection.

For the gauge construction, the orbit stabilizer is constant for \(R>1\). The shared eigenvalue of colors one and four creates no extra stabilizer because the second corner matrix distinguishes them. The source's disjoint commutator entries and chain diagonal inequality give \(\|X\|_{\rm HS}\le\|[X,A]\|_{\rm HS}\) on the stabilizer complement. The physical high-to-low color block has the stronger bound \(C\|[X,A]\|_{\rm HS}/R\). The radial velocity has squared norm six and is orthogonal to the orbit tangent.

The essential spectral statement concerns the physical image under \(V\): all high spectral vectors lie in physical colors \(1,3,4\), whereas low spectral vectors leak into those colors by at most \(R^{-1}\). Equivariance gives the exact orbit coefficient

\[
M_C([X,A])
=X_{\rm in}-C(V^*X_{\rm amb}V)C^{-1}.
\]

The high-to-low color gap and the leakage bound compensate the \(O(\sqrt R)\) dilation ratio. The full coefficient has Hilbert–Schmidt norm at most \(C\sqrt q\|[X,A]\|_{\rm HS}\). Normalized flavor trace removes the factor \(\sqrt q\), giving the required uniform directional mean bound in the actual orbit metric.

Radially, the moving real eigenbasis has \(\alpha=-W_R\). Substitution into the actual pullback cancels the conjugated moving-basis terms exactly, leaving \(W_R\) and the diagonal logarithmic eigenvalue derivatives. The first term has zero flavor trace; the Cayley phase derivatives are \(O(R^{-3/2})\) for high roots and \(O(R^{-3})\) for the two varying low roots. Only a fixed number of spatial-color modes varies. Hence the normalized radial mean is \(O(R^{-3/2})\), independently of both ranks.

The family is an embedded orbit-radial submanifold; its invariant squared radius recovers \(R\). An equivariant normal tube with a smooth positive radius, allowed to depend on rank and \(R\), permits a single exponential extension. The normal cutoff vanishes before the tube boundary, the radial cutoff removes the lower endpoint, and the radius cap prevents accumulation from \(R\to\infty\) at a finite point. These facts justify smooth extension by the identity on the whole gapped domain. Equivariance of the original mean one-form ensures compatibility with the nontrivial stabilizer. The resulting map satisfies

\[
u(x)=I,\qquad
du_x(H)=-m_C(P_{\rm N}H),\qquad
m_{\widehat C}(H)=m_C(P_{\rm T}H)
\]

at every designated family point. It therefore cancels only the normal mean and retains the independently bounded orbit and radial terms. This is one smooth map, rather than independently selected jets, and imposes no vanishing-curvature condition.

At those points the correction changes only the mean-color skew coefficient. The actual normal connection's mean-zero part has summed square bound \(Cn\); the earlier harmonic theorem costs \(CnC_{\rm b}/r\) for this part. The pair and traceless passive CP estimates, the bounded remaining mean, and the exact one-body matrices consequently give

\[
C\left[
r(n^2+nR)+
\left(1+\frac{n+R\sqrt n}{r}\right)C_\lambda+
(nR+n^{3/2})\sqrt{C_\lambda}
\right].
\]

At \(R=\sqrt n\), \(r=8q\le n/4\), and \(C_\lambda\le32nq^2\), the three terms divided by the physical factor \(2(n+q)n^2\) are each \(O(q/n)\). Bounding the traceless corner sum by the full Hermitian sum is legitimate because the same gauge is defined on the larger base. External correlations and mixtures remain permitted on the stated original carrier.

Both scripts were inspected completely. The summed diagnostic independently computes the full compression derivative and verifies the flavor CP and linear contractions against an explicit Hermitian flavor basis. Its reported runs sum all \(9n^2\) directions at \(n=6,10\), \(q=1\), and three amplitudes; these small matrix tests do not require the carrier's eventual row restriction. The local diagnostic differentiates the actual frame radially, includes its connection, checks physical spectral support, and tests forty orbit generators across eight rank-amplitude cases. The author and reviewer executions passed; no unchanged rerun was needed. Neither script implements the abstract normal-tube extension or proves an integrated physical-energy estimate.

The canonical statements accurately claim a sum over every corner direction at the explicit zero-spectator family points and their color orbits. Gaussian covariance is preserved globally; the static Cayley map itself is unchanged on the family. The smooth extension does not supply a rank-uniform neighborhood width or a derivative bound away from the family. The physical leakage property fails for the earlier expander example. Thus there is no inferred positive-gap spectator extension, support cutoff, whole-core estimate, Gibbs weight or complete recovery theorem.

## Native charged addendum

The coordinating reviewer and a separate independent assignment each read the complete [radial source](native-radial-absorption.md), all fifteen equations and its complete [review](native-radial-absorption-review.md), the complete [mixed-carrier source](native-mixed-screen.md), all twenty-four equations and its complete [review](native-mixed-screen-review.md), and every canonical addition in 4045f0e. This includes the unnumbered short proof and exact-norm refinement. All four files remain identical to that commit at the time of audit. Both rederivations pass without a correction to this batch.

For the radial result, harmonic integration by parts gives exactly \(\mathcal E_P=(p^2/4)\mathbb E_P|\nabla u|^2\), with the fermion components summed. The field \(Y/\rho^2\) has divergence \((2D_0-2)/\rho^2\); the homogeneous polynomial density supplies \(2L/\rho^2\). Cauchy therefore gives

\[
\mathbb E_P\rho^{-2}\le
\frac{\mathcal E_P}{(D_0+L-1)^2}.
\]

The origin flux vanishes for \(D_0+L>1\). The integer determinant amplitude has zero boundary trace, and its density and first derivative vanish at the outer boundary. These facts justify the integration on the actual native section. The angular derivative in the orthogonal split is the derivative on the whole Euclidean sphere, including changes of the column space.

At \(D_0=8nq\ge72q^2\) and \(L\le64q^2\), one has \(L\le D_0-1\), including \(q=1\) and \(L=0\). Thus the radial half-gradient form is at most \(\mathcal E_P/8\). Applying the unnormalized inequality to every evaluation vector before flavor averaging proves an operator inequality. Inserting it into the native kinetic reduction and absorbing \(\mathsf E/4\) gives \(\mathsf E\le(8/3)(\mathsf D_{\rm ang}+Q_a\mathsf G)\), with the stated physical coefficient.

The second radial calculation retains the polynomial density in both divergences. With \(N=D_0+L\), it gives \(p\mathbb ET=N\) and

\[
\mathbb EU=p\mathbb ET^2-N\mathbb ET
=p\,\operatorname{Var}(T).
\]

Since \(U\le T^2+T\), absorption yields \(\mathbb EU\le N(N+p)/[p(p-1)]\). Projection of the full ambient determinant gradient gives \(|\nabla_Yu|^2\le4U/a^2\), without invariance assumptions on the section. The adjugate denominators cancel against \(g^p\): the quadratic insertions have the integrable factor \(g^{p-2}\), while the new vector density has zero trace through \(g^{p-1}\), including \(p=2\). Consequently

\[
\mathsf K\le
\frac{pN(N+p)}{4M(p-1)a^2}\mathsf G
\le\frac{81nq^2}{a^2}\mathsf G.
\]

The last constant follows from \(N\le16nq\), \(N+p\le18nq\), \(p/(p-1)\le9/8\), and \(M\ge n\). This proof applies to each flavor branch separately and survives exact Gram congruence and external tensor factors. The common homogeneous degree is essential to these Euler coefficients; different-degree cross terms are not covered.

The mixed result uses trace-free tensors at both the color and flavor ends. Their two contraction kernels imply harmonicity, and the coefficient map is a nonzero intertwiner from an irreducible product-group representation. Its image therefore has scalar norm and gradient forms. For its highest coefficient, the positive and negative factors depend on disjoint flavor variables. Replacing only that coefficient's antiholomorphic factor by its holomorphic counterpart preserves both its pointwise squared modulus and its full real-gradient norm.

The holomorphic divergence identity has coefficient \(p+r\): differentiating the determinant gives \(p\), and summing the derivative of \(I-Y^*Y\) gives \(r\). Integration gives the exact ordinary derivative form as \((p+r)L\) plus the squared color-generator form. Color invariance identifies the latter with the Casimir. The tensor-generator inequality bounds its spectrum by \(2[c_n(\alpha)+c_n(\beta)]\), which remains a spectral bound for the matrix-ball invariant inner product. Schur's lemma extends the highest-coefficient bound to the entire mixed carrier, its selected flavor multiplicity, and its unchanged fermion coupling. No replacement of a general mixed vector by a holomorphic one is used.

The independent norm refinement is also supported. The Gram-map density for an \(m\times r\) complex matrix is proportional to \(\det(H)^{m-r}\): domain and Hermitian-coordinate measures scale by \(|\det C|^{2m}\) and \(|\det C|^{2r}\). The Stiefel coarea factor is constant on its invariant level, giving the required Haar block law at \(t=n+r+p\). Padding both mixed trace-free tensors preserves all contractions. Haar Schur orthogonality and the two independent Wick permutation sums then give the scalar ratio

\[
k_{\alpha\beta}(t)=
\frac1{h_\alpha h_\beta\dim_t(\alpha,\beta)}.
\]

The Weyl cross factor \(u(u+\alpha_i+\beta_j)/[(u+\alpha_i)(u+\beta_j)]\) decreases with either row length. Keeping disappearing rows as zero rows justifies the box-removal ratio \(k_{\alpha'\beta}/k_{\alpha\beta}\le t+c\). Each derivative preserves the remaining mixed traces; simultaneous permutation symmetry matches the row and column removal shapes. The branches are orthogonal in both norms. Formal Fischer adjoints give total removal weight \(A\), and normal ordering of the holomorphic Casimir gives the content-weighted sum \(\kappa_\alpha=c_n(\alpha)-nA\). The negative sector gives the identical statement for \(\beta\). Thus the refined derivative bound is \([c_n(\mu)+(p+r)L]/a^2\), improving the short proof by one color Casimir.

The full-ball kinetic identities use the same real-gradient convention. With \(S=\operatorname{Tr}R\) and \(J=\operatorname{Tr}(R^2-R)\), harmonicity gives \(\mathcal E=p^2\mathbb EJ\), while the determinant Laplacian gives \(\mathcal E=D+p[(n-r)\mathbb ES+\mathbb ES^2]\). The inequality \(S^2\le r(J+S)\) leaves the absorbable term \((r/p)\mathcal E\). Together with the radial mean, this proves the displayed kinetic bound for \(p>r\). The integer hypothesis gives \(p\ge2\), zero Sobolev trace and integrable inverse-square terms, including the endpoint \(r=1,p=2\).

At \(A=0\), the cross gap makes the spectator row map surjective. An isometry \(v_B\) onto its kernel gives the actual full cross-normal frame \(Yv_B^*\), with \(ZZ^*=YY^*\). Both operator norm and determinant weight are therefore preserved exactly. The disjoint \(4q\)-flavor choices place the original mixed bosonic carrier in the required fixed-multiplicity space; coupling the existing fermion representation preserves all inequalities. At \(r=8q\), \(p=18q\), \(9q\le n\), the conservative constants are

\[
\mathsf D\le8C_\lambda a^{-2}\mathsf G,\qquad
T_{\rm cross}\le a^{-2}
\left(11nq+5C_\lambda/n\right).
\]

The exact intermediate kinetic constants are \(54/5\) and \(22/5\); the refined derivative proof improves the displayed charge constants to \(7\) and \(4\). All stated constants and the canonical scope are correct.

The canonical record distinguishes the arbitrary-frame bound, which still loses one factor \(q\), from the sharper result at the actual scalar-corner fiber. The latter has a scalar Gram and the original mixed boson–fermion carrier, but gives no positive-measure corner neighborhood, moving Gram, orbit kinetic estimate or interacting physical recovery. The general charged angular estimate remains open.

The separate reviewer also noticed that the older [native vacuum source](native-screen-energy.md#actual-normal-vacuum) still stated the full-normal dimension without explicitly repeating the regular-spectator hypothesis. The root added scalar joint commutant, equivalently positive adjoint gap on traceless spectator matrices, to that completion paragraph and its [review](native-screen-energy-review.md). Both complete changed paragraphs were read back. They correctly identify the hypothesis as vacuous for \(q=1\) and unnecessary for the cross estimate. This resolves the remaining inherited consistency issue without changing the cross theorem.

## Mesoscopic recovery addendum

The coordinating reviewer and a separate independent assignment each read all ten files in the frozen mesoscopic batch dd60565, including all 103 numbered equations, the unnumbered arguments, and the full reviews. A further geometry and form-domain review agrees. Both complete rederivations pass without a requested source correction:

| Component | Complete source and review |
| --- | --- |
| Full normal cutoff, twenty-five equations | [Source](mesoscopic-screen-cutoff.md), [review](mesoscopic-screen-cutoff-review.md) |
| Corner derivative, eighteen equations | [Source](mesoscopic-corner-derivative.md), [review](mesoscopic-corner-derivative-review.md) |
| Orbit and geometric kinetic form, twenty-six equations | [Source](mesoscopic-orbit-kinetic.md), [review](mesoscopic-orbit-kinetic-review.md) |
| Complete multiplication operator, seventeen equations | [Source](mesoscopic-screen-potential.md), [review](mesoscopic-screen-potential-review.md) |
| Physical recovery assembly, seventeen equations | [Source](mesoscopic-normal-recovery.md), [review](mesoscopic-normal-recovery-review.md) |

The complete invoked [translation localization](translated-expander-gap.md), [normal frame](normal-screen-frame.md), [flavor moment](normal-screen.md), [fixed-spectator tube](fixed-spectator-tube.md), [improved reach](fixed-spectator-reach.md), [volume control](spectator-volume-control.md), [horizontal Jacobian](spectator-horizontal-jacobian.md), and [carrier and entropy source](radial-screen-control.md) were also read. The bounded spectator construction was checked at its point of use. This audit introduces no further route or estimate.

The cutoff proof is uniform over the whole occupation band, including coherent sums of degrees. For the cross Gaussian, the two complex sphere nets give the vacuum exponent \(2(n+s)\log9-M\omega a^2/8\). The charged tail follows from Cauchy–Schwarz and the Hilbert-valued polynomial inequality \(\|P\|_4\le3^{L_*/2}\|P\|_2\). Its scalar hypercontractive input and tensorization were checked directly in Corollaries 4.1–4.2 of [Gross's original paper](https://studylib.net/doc/27852139/gross-1975); positivity and Jensen justify the Hilbert-valued extension. The chosen frequency makes the resulting tail at most \(e^{-2n}\) for every vector, without summing over carrier, charge or fermion dimensions.

For the full physical normal Gaussian, the real covariance is \((2M\omega_{\rm f})^{-1}I\). A Hermitian sphere net and nine-species union give the tail \(18\exp(2M\log9-M\omega_{\rm f}a^2/16)\). Its charged square-root bound, including the factor \(\sqrt{18}\), is again at most \(e^{-2n}\) at the displayed common frequency. The physical cross contribution \(2\|Y\|_{\rm HS}^2\) makes this one precision compatible with the earlier complex cross Gaussian.

The multiplication form identity is used with the spectral norm of the whole oscillator band. It does not replace a coherent band vector by a single eigenvector or commute the cutoff through the occupation operator. The weak cutoff gradient has norm at most \(3/a\) and is supported on the bad shell. Thus the entire screen Gram satisfies \((1-e^{-2n})I\le G\le I\), and its matrix inverse produces an exact isometry with vertical cost

\[
C\,\frac{nq}{a^2}\left(1+\frac{q^2}{n}\right).
\]

The normal dimension is \(16nq+8(q^2-1)+9\); both cross and spectator gaps are explicitly required. At \(q=1\), the spectator traceless space and its gap condition are absent. The full cutoff domain is bounded, convex and has zero boundary trace, giving the required \(H_0^1\) image. An arbitrary real skew normal-coordinate generator annihilates the one common Gaussian exactly.

For the corner derivative, the original frame's column estimate and directional Hilbert–Schmidt estimate give the two inputs to the general flavor inequality. Keeping its number and color Casimirs as operators gives a bound on the entire selected direct sum. The partitions have at most \(4q\) rows, so \(c_n(\alpha)\ge(n/9)|\alpha|\) throughout \(9q\le n\); the stronger rank restriction of the old corollary is unnecessary. With both conjugate orientations, the uncut intrinsic derivative therefore has averaged bound \(CnC_E/(qc)\) and pointwise bound \(C(n/c)L_*^2I\).

The two cutoff derivatives are correctly distinguished. In fixed reference coordinates, only the pulled-back cutoff enters \(dG_g\); its squared derivative sum is at most \(B_0=162C_0nq/c\) on the transition shell. Normal parallel transport instead gives the dimension-free horizontal bound \(B_h=9\kappa^2/a^2\). The latter follows by composing one norm differential with the shape operator, rather than summing a separate worst bound over tangent directions.

Writing \(W=\mathbf1_{\rm bad}\chi J_g\) and \(Z_j=(\partial_j\chi)J_g\), the two band-tail bounds give \(W^*W\le\varepsilon I\) and \(\sum_jZ_j^*Z_j\le B_0\varepsilon I\). Reality of the cutoff makes \(2W^*Z_j=\partial_jG_g\) self-adjoint. Hence

\[
\sum_j(\partial_jG_g)^2\le4B_0\varepsilon^2I,\qquad
\sum_j(\partial_jG_g^{-1/2})^*
(\partial_jG_g^{-1/2})
\le B_0\varepsilon^2s_0^{-3}I.
\]

The second estimate uses the column norm and the inverse-square-root resolvent integral; it is valid for noncommuting derivatives. In the leading connection term, splitting \(G_g^{-1/2}=I+(G_g^{-1/2}-I)\) retains the favorable flavor average and bounds only the exponentially small distortion by the worst occupation estimate. This avoids passing a flavor-dependent Gram matrix through Haar integration. The product rule and Young inequality preserve the input corner kinetic coefficient \(1+\eta\) on precisely the normalized compact state used by the other estimates.

The actual orbit derivative is

\[
\mathcal D_{O_DK}u
=\rho_{F*}(K)u-d_Yu[P_N[K,Y]].
\]

The Weingarten identity fixes both this drift and the negative sign of the cutoff derivative \(-d\chi_Y(S_YO_DK)\). The drift includes all normal coordinates. Its real skew generator is number preserving because the precision is common. Compression into normal oscillator Fock space decreases the squared angular norm, while the ambient degree-\(\ell\) highest weights have positive and negative masses at most \(\ell\). Their Casimir is at most \(2\ell(\ell+M-1)\), proving the full bosonic angular bound with inverse gap \(h^{-1}\).

The fermion estimate acts on the complete exterior space \(\Lambda(\mathbb C^8\otimes\mathfrak{sl}_M)\). Adding trace modes in their vacuum is an invariant comparison embedding. In the enlarged space the generator splits into left minus transposed right actions, each with \(r=8M\) flavors. Interlacing at one color gives the exact row Casimir difference \(C_M(\lambda)-C_{M-1}(\mu)-k^2\), bounded by \(2r(r+M)\). Summing over the \(q\) spectator colors and using the two-term squared-norm inequality proves \(576qM^2\) for all cross generators. The spectator polynomial Casimir gives \(288qM^2\). The left and right comparison actions need not separately preserve the trace vacuum; their inequalities hold before restriction. No physical fermion mode or occupation is discarded.

Every orbit estimate uses the actual branch state \(\chi S_gG_g^{-1/2}v\). The fermion term uses its exact output norm; only the uncut polynomial and cutoff terms pay \(s_0^{-1}\). The selected orbit curve keeps the block representative \(A\) fixed, so no additional orbit derivative of its branch Gram is missing. The physical coefficient \(1/(2M)\), the separate \(c\) and \(g\) inertia blocks, and \(L\le64q^2\) give orbit allowance \(C_{A_0}n^2/\Lambda^2\).

The geometric assembly uses the exact globally injective tube and both half-density factors. Vertical Jacobian flattening adds \(72\mathcal R\) before any horizontal multiplier. Horizontal flattening multiplies the complete bare horizontal form by \(p_{\kappa,\delta}=(1+\delta)/(1-\kappa)^2\) and adds \(288(1+\delta^{-1})(1-\kappa)^{-2}\mathcal R\). The metric-compatible base-density identity contributes \(5R_{AB}\) inside that multiplier. This reproduces every placement in the orbit source's assembled form and leaves the input kinetic coefficient \(p_{\kappa,\delta}(1+\eta)n/M\), safely enlarged to the coefficient in recovery.

The deterministic multiplication estimate is independent of Gaussian moments and Gram perturbations. The ordered quartic expansion has orthogonal diagonal and cross commutator blocks. Its diagonal interference costs at most \(10M(U_{A'}+U_C)\), and its cross square costs \(4M(U_{A'}+U_C)\), within the displayed allowance \(16M(U_{A'}+U_C)\). Separate block support gives the mixed terms \(144Ma^2R_A^2+2592Mqa^2b^2\), spectator quartic \(72Mqb^4\), and cross quartic \(162Mqa^4\). Trace compensation leaves the original corner quartic exactly multiplied by \(M/n\). The radius decomposition similarly proves the stated mass bound with that exact corner rank factor.

For the full Yukawa operator, the Majorana norm is one quarter of the one-body trace norm. Its cross block from \(\operatorname{diag}(A,0)\) has real dimension \(32nq\) and squared Hilbert–Schmidt norm \(32qR_A^2\), giving \(8q\sqrt n\,R_A\). The remaining diagonal and cross tuples have per-species trace norms at most \(2qb\) and \(2qa\). The complete norm bound \(8M\sum_I\|W_I\|_1\) therefore gives \(144Mq(a+b)\). This is a whole-space operator estimate, without a parity or vanishing-expectation assumption.

The screen Gram acts only on the screen bosons and cross fermions. The original corner fermion factor is external and receives the identity map. Consequently the pointwise isometry exactly intertwines every corner multiplication observable, including the even corner Yukawa operator, despite screen charge mixing and arbitrary correlations. It preserves the diagonal position/fermion marginal; no preservation of the full off-diagonal corner kernel or kinetic form is assumed. The tube half-densities and simultaneous coordinate–fermion orbit lift preserve multiplication expectations as well.

The translation localization retains radial and charge support, averages every multiplication observable exactly, and has rank-\(n\) IMS cost \(Cn/(\Lambda^2q^2)\). The chosen conservative bounds

\[
c=c_0\Lambda^2q/n,\qquad
g=g_0\Lambda^2,\qquad
0<c_0\le g_0,\qquad h=c
\]

are fixed numerical lower bounds, rather than uncontrolled actual least eigenvalues. Thus \(a=\kappa\sqrt h/24\) is strictly inside the injective cone and also has the upper scale needed for the deterministic potential estimate. At \(q=1\), a positive numerical spectator-gap parameter can be used in its vacuous inequality. Finitely many smaller nontrivial spectator ranks can be fixed individually without losing rank-independent family constants.

The Schur pairing preserves the entire corner marginal and loses exactly \(\log d_\lambda\) in each charge. Subsequent maps are separately residual-equivariant isometries, followed by flavor and translation mixtures. Relative phase neutrality is included, so the associated-bundle realization produces full \(SU(M)\) singlets in every branch. Mixture labels are channel variables, not added physical coordinates. Localization loses at most \(\log J\), and its average charge probabilities remain the original \(p_\lambda\).

No separately normalized localization branch is assumed to satisfy the original energy bound. All branch estimates are averaged first. The original radial support bounds the corner Yukawa norm by \(24\sqrt K\,n^2\), so the input energy controls \(T_n+V_n+\mathsf M_{n,m}\). The deterministic multiplication remainder is then \(C\Lambda^4nq\), while all vertical, corner, orbit, Jacobian and IMS allowances are bounded by \(C_{A_0}\mathcal C_{\kappa,\delta,\eta}n^2/\Lambda^2\) on the same state. The input \(H_{n,m}\) is explicitly the ambient corner form; the output uses its prescribed singlet restriction.

The weak derivative estimates, zero normal boundary trace, localized Dirichlet approximation and uniform inverse-gap bounds extend the construction from smooth sections to the actual input form domain. Finite energy with positive mass bounds the output oscillator occupation and hence entropy. The entropy operations and energy estimates therefore concern genuine finite-energy density matrices.

Finally, center neutrality gives integral zero-sum charges and \(n\ell_\lambda\le C_\lambda\), while the mixed tensor realization gives \(d_\lambda\le n^{2\ell_\lambda}\). The hard cutoff and \(q^2\le A_0n\) imply entropy loss \(O_{A_0}(n\log n)\). With

\[
\Lambda=n^{1/16},\qquad
\kappa=\delta=\eta=\tfrac14n^{-1/32},
\]

one has \(k-1=O(n^{-1/32})\), \(\mathcal C/\Lambda^2=O(n^{-1/16})\), and \(\Lambda^4q/n=O_{A_0}(n^{-1/4})\). The full energy error is consequently \(O(n^{2-1/32})\), with all constants depending only on the fixed stated parameters and spectator family. This is a physical mesoscopic recovery theorem under its radial, charge and energy hypotheses. It supplies neither recovery at fixed positive \(q/n\), automatically conditioned Gibbs input, a rank-sequence limit, mass removal, nor the requested low-temperature coefficient.

Both reviewers read the complete canonical diff in dd60565 and verified that all ten source and review files remained identical to the commit. The near-front theorem, amended completion table, detailed journal record and future scope accurately retain the input hypotheses, ambient input form, physical singlet output, identical normalized state, conservative gap and radius, and energy and entropy rates. The old native full-normal hypothesis correction is included in that commit. The separate adaptive, native and explicit-family results retain their narrower scopes.

The final Continuation 14 outcome and the current status completion and future-direction passages were read in full by both reviewers. The complete entry and prescribed problem were reread for this final comparison. The actual Git range 2c29d1f through dd60565 contains nineteen substantive commits and seventy-six added files: thirty-four proof notes, thirty-five review or mathematical-audit notes, and seven Python checkers. This standalone audit is excluded from those counts. The outcome correctly identifies progress, preserves the fixed coupling, full singlet trace, positive scalar regulator, absence of subtraction and ordered limits, and leaves full-rank convergence, mass removal, the \(14/5\) law and exact coefficient unproved. No scoped obstruction is promoted to a counterexample to the prescribed target. No unresolved mathematical or canonical issue remains in the audited nineteen batches. The final audit and validation paragraphs were separately read back after insertion: their record of corrections and successful checks matches the reviewed work and the actual validation of 288 Markdown files, 2406 local links and 240 anchors, together with the successful Git whitespace check. This audit is complete and frozen.
