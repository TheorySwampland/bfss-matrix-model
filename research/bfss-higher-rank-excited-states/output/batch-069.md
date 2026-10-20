# Research batch 069

Date: 2026-10-20. The unit [ENTRY](../ENTRY.md) was read in full on resuming and after each interruption. The AI forum remains closed and there is no partner unit. The objective is still the exact positive-point-spectrum assertion for every fixed rank \(N\ge3\). **The assertion remains unresolved.** No new-rank positive eigenvalue is established here.

This batch continues from [batch 068](batch-068.md). It completes the ordinary physical fermion decomposition, makes a complete-child source constant explicit, joins positive binary radiation to small original comparison error, and studies the actual classical survivor's normal instability and scalar quantum lifetime. The threshold work transfers a small low-energy current through the actual oblique child response. A rigorously enclosed finite flight now connects the selected twelve-dimensional classical phase family to a planar escape tail.

## Physical observation

The ordinary Spin(9) decomposition and the actual Yukawa-square insertion provide separate finite algebraic inputs. Both retain the SU(3) gauge projection; neither replaces the exhaustive eigenstate capture condition by a selected seed.

The [complete ordinary decomposition](../work/su3-ordinary-spin9-face.md) now resolves the full degree-zero physical fermion observation into 1,329 distinct ordinary types, containing 99,216,366 irreducible copies and total dimension \(342\,992\,521\,134\,080\). Both fermion parities are included, each with half the total dimension. The scalar, vector and spinor multiplicities are respectively 1,454, 7,052 and 11,654. These are observation multiplicities, not eigenstate counts.

The [exact algorithm](../work/su3-ordinary-spin9-face.py) uses the \(J_{12}\) polarization, skew Cauchy decomposition, SU(3) constant-term projection and Spin(9) Weyl extraction. Determinant removal and Schur duality keep the largest character computation manageable. The complete \(q=0,\ldots,32\) calculation took about 39 minutes 57 seconds; its [14.8 MB result](../work/su3-ordinary-spin9-face.json) retains every face and ordinary row. No ordinary dimension remains outside the decomposition.

The new [Yukawa trace](../work/su3-ordinary-yukawa-trace.md) uses

$$
Y=\sum_{i,a}(B_i^a)^2,\qquad
\mathcal F_3^{SU(3)}
=\bigoplus_\lambda V_\lambda\otimes M_\lambda,\qquad
y_\lambda=\operatorname{Tr}_{M_\lambda}Y_\lambda.
\tag{1}
$$

An exact torus Wick formula combines the pair creation, number variance and Cartan mean-square terms. The actual SU(3) structure constants remain in the formula, including gauge singlets built from \(f\) and \(d\) tensors that are absent from the smaller SO(8)-invariant seed space. Haar projection and ordinary Weyl extraction evaluate all 43 nonzero rows with first weight \(16-q/2\), \(0\le q\le6\).

For example, the new odd rows are

| Doubled highest weight | Multiplicity | Multiplicity trace \(y_\lambda\) |
| --- | ---: | ---: |
| \((29,1,1,1)\) | 2 | 1056 |
| \((29,3,1,1)\) | 1 | 504 |
| \((29,3,3,3)\) | 1 | 456 |

The first row has mean 528; scalar action on its two-dimensional multiplicity space is not asserted. Earlier extremal values 384 and 480 serve only as algebraic normalization checks.

For the full scalar Gaussian isotypic observation, the normalized moments are

$$
\begin{aligned}
\overline m_{1,\lambda}
&=18\omega+\frac{216}{\omega^2},\\
\overline m_{2,\lambda}
&=333\omega^2+
\frac{7344+y_\lambda/(2m_\lambda)}{\omega}
+\frac{52326}{\omega^4}.
\end{aligned}
\tag{2}
$$

These are full Hamiltonian image norms, including leakage outside the finite observation. The [program](../work/su3-ordinary-yukawa-trace.py) and [exact result](../work/su3-ordinary-yukawa-trace.json) record 208 ordinary copies in the displayed range, of total isotypic dimension \(6\,246\,904\,774\). The new insertion calculation took about 4.16 seconds. Higher inserted rows and higher moments remain finite computational tasks; their availability does not supply capture.

## Quantitative capture

The [complete-child free division](../work/complete-child-free-division.md) makes the uniform nine-dimensional estimate numerical:

$$
(T_y-e)u=f,\quad u\in L^2
\quad\Longrightarrow\quad
\|u\|\le4\||y|^2f\|,
\qquad e\in\mathbb R.
\tag{3}
$$

The on-shell condition comes from \(u\in L^2\). The bound includes zero and negative relative energies. Applying the complete child spectral theorem retains its continuous spectrum and gives explicit charge-form source constants 9 and 6. For energy ceiling \(M\), the resulting model source constant is

$$
C(M)=(4M+5)(9+6\sqrt M),\qquad C(1)=135.
\tag{4}
$$

This is a complete product-channel estimate. The physical covariant mixture, lateral interface terms and global source assembly are still needed before it becomes a BFSS capture constant.

The [first-moment Hermite conversion](../work/first-moment-hermite-capture.md) reduces that analytic target. If a normalized physical eigenstate with energy at most \(M\) satisfies \(\langle r\rangle\le B\), a Mehler-kernel form estimate gives an explicit complete Hermite cutoff. At rank three, capture at least \(\kappa\) follows from

$$
L+37\ge
\frac{\left[
2^{3/4}B^{1/2}(M+16\sqrt3 B)^{1/4}
+\frac{2\sqrt2}{3\sqrt\pi}72^{1/4}
\right]^2}{(1-\kappa)^2}.
\tag{5}
$$

Only the first half-order moment step needs numerical constants. A bound for \(\|r\psi\|\) and a second weighted bootstrap are unnecessary for this conversion. The missing quantity is still a certified physical \(B\).

The [capture obstruction](../work/finite-observation-capture-obstruction.md) records why finite observation, bounded commutators and an adaptive global coercivity test cannot supply that missing input on their own. Actual fully split Weyl sequences escape any finite observation. An abstract supersymmetric high-superspin example also separates finite spectral data from exhaustive eigenstate capture; it is not a BFSS counterexample.

## Binary common observation

The [finite-order recursion](../work/binary-finite-order-source-recursion.md) extends the same source and detector germ through order nine, retaining every earlier jet, all histories, higher initial reconstruction and actual collars. The [physical filter bridge](../work/binary-physical-filter-bridge.md) supplies the extra two powers for the first new physical detector term. Its proof keeps the exact drift–Kato cancellation, the mixed divided differences and the actual Sylvester contour.

For the unchanged original fifth-order error and compact product, the resulting [accuracy statement](../work/binary-original-error-accuracy.md) has the form

$$
e_{5,h}=W_hb_h+R_h,\qquad
\|b_h\|_{\mathrm{clock}}\le Ch^5,\qquad
\|R_h\|_{D(\rho)}\le Ch^8,
\tag{6}
$$

and hence

$$
q_{5,h}=g_h-\Gamma_W^\Pi R_h,\qquad
\|g_h\|_\infty\le Ch^{9/2}.
\tag{7}
$$

At a sufficiently large fixed multiple of \(h^{9/2}\), the original exceptional set has measure \(O(h^7)\). This statement does not improve the earlier unit-level threshold. Removing the new exceptional set costs only \(O(h^3)\) of the unchanged source cross observation, smaller than its \(h^2\delta_h\) lower bound when \(\delta_h=h^a\), \(1/2<a<1\).

The [common open-set result](../work/binary-refined-observer-overlap.md) now retains, in every original mesoscopic energy window,

$$
\begin{aligned}
|O_h|&\ge c h^5\delta_h^2,\\
\|a_h(E)\|&\ge c h^{9/4}\quad(E\in O_h),\\
\text{original comparison error}&\le C h^{9/2},\\
\text{original weighted cap current}
&\ge c h^{9/2}\delta_h.
\end{aligned}
\tag{8}
$$

Full physical child thresholds are excised with their actual count. The open set need not contain a prescribed center, and no lower bound for one of its connected-component widths is claimed. The source, complete cap, normalization and wave operator remain the original ones.

The separate [coherent PV analysis](../work/binary-coherent-pv-regularity.md) controls the actual compact physical column:

$$
\|C_h(E)\|\le Ch^{1/2},\qquad
[C_h]_{C^\alpha}
\le C_\alpha\bigl(h^{1/2-2\alpha}
+h^{1/2}L_{\Pi,\alpha}(h)\bigr),
\quad \tfrac12<\alpha<1.
\tag{9}
$$

It proves a complete optical diagonal identity for the full physical measure, a convergent right spectral integral, and a \(B^{\alpha-1/2}_{2,\infty}\) estimate for the off-diagonal PV term. The complete causal source quotient is pointwise \(O(h^{9/2})\). Its source-parameter regularity does not become regularity in the independent physical spectral variable.

A cutoff of the full exterior column also gives, without a numerical physical LAP constant,

$$
\|\mathbf1_{|H_h-E|\le\delta}C_h(E)\|
\le C_\epsilon h^\epsilon\delta^{1/2-\epsilon},
\qquad 0<\delta\le ch,
\tag{10}
$$

and therefore

$$
\|C_h(E)^*R_H(E+i\eta)e_{0,h}\|
\le C_\epsilon h^{5+\epsilon}\eta^{-1/2-\epsilon}.
\tag{11}
$$

At \(\eta=h^{4/3-\kappa}\), \(0<\kappa<1/3\), a suitable \(\epsilon>0\) makes this \(o(h^{13/3})\). The real-axis diagonal Hilbert transform remains, as do prescribed-center accuracy and coverage of the complete matching kernel. Under an additional uniform clock-operator budget, the refined remainder relaxes the sufficient budget to \(o(h^{-19/3})\); that budget has not been proved.

## Classical survivor and scalar propagation

The actual infinite survivor from batch 068 is used as an input. Its [section linearization](../work/anisotropic-survivor-section-linearization.md) has largest and smallest singular scales

$$
\exp(\pi n^2+O(n)),\qquad
\exp(-\pi n^2+O(n)).
\tag{12}
$$

The normalization retains its exact conformally symplectic factor. Physical flight times grow like \(\mathcal S_n^{-1}\), so these section exponents are zero per unit physical time.

The [normal calculation](../work/anisotropic-survivor-normal-hyperbolicity.md) treats the actual Gauss-compatible antisymmetric child variation in the four-coordinate ansatz. Its scalar equation is \(\xi''=(4w^2-2u^2)\xi\). Exact limiting Floquet transport and the integrable time correction give

$$
\lambda_*=
\frac{a_H}{K}
\operatorname{arcosh}
\left(\sqrt2\cosh\frac{\pi\sqrt7}{4}\right)
\simeq1.31192544\,a_H.
\tag{13}
$$

The eight-dimensional tangent exponent spectrum in this ansatz is
\((\lambda_*,0^{\times6},-\lambda_*)\). The six zero exponents of the continuous symmetric flow follow from a separate balanced-generator argument; they do not require the unproved prefix estimate discussed in the section-only note. No conclusion about all transverse BFSS directions is asserted.

The [Gaussian budget](../work/anisotropic-survivor-gaussian-budget.md) keeps physical and normalized symplectic covariance distinct. The section aperture and total return derivative constrain localized Gaussian states, but the physical normal exponential is stronger: its localization horizon is logarithmic in \(1/\hbar\).

The [actual scalar propagation](../work/anisotropic-survivor-quantum-propagation.md) proves a sufficient horizon

$$
T=c\log(1/\hbar),\qquad
c<\frac1{4\lambda_*},
\qquad
e(T)=\frac{L_*}{2\pi}\log\log(1/\hbar)+O(1).
\tag{14}
$$

Exchange symmetry makes the potentially dangerous cubic normal terms quadratic in the antisymmetric variable. The resulting Duhamel bound improves the preliminary \(1/(6\lambda_*)\) coefficient to the displayed \(1/(4\lambda_*)\).

At fixed \(\hbar>0\), the same scalar operator satisfies

$$
\widehat H_\hbar\ge\frac{\sqrt3}{2}\hbar|e|.
\tag{15}
$$

Its finite-energy radial distributions are therefore uniformly tight for all time. This resolves the apparent tension between a classical escaping orbit and finite-\(\hbar\) scalar confinement: the exhibited quantum escape radius grows only in the semiclassical limit. The scalar operator omits the BFSS Yukawa cancellation, and its quantization is not an invariant BFSS quantum sector.

## Full normal matching

The [annular branch](../work/spectator-annular-partial-return.md) gives actual regular \(H=J=0\) data with all 44 normal pairs retained, staying in \(r<\rho<5r/3\). Its [Poisson matching](../work/spectator-annular-poisson-matching.md) retains the physical quartic and Clifford terms, the source bound \(C/h\), and exact flux normalization.

The section order is

$$
\Sigma_+\longrightarrow D_{\rm out}
\longrightarrow D_{\rm in}
\longrightarrow\Sigma_-
\longrightarrow\Sigma_+.
\tag{16}
$$

Thus the annular transfer is inside the original common return on its precisely matched caps. It is a lossless local branch with norm at least \(1-o(1)\), but cannot also be counted as independent global feedback. It does not produce a common invariant open return domain.

The [annular current balance](../work/spectator-annular-current-balance.md) converts the unsplit current to an anti-Wick form once, then splits incoming, outgoing and glancing pieces at width \(\delta\asymp h/r^2\). This avoids inverse glancing-width losses and retains selected, occupied and independent rest inputs. The original residual \(o(h^{4/3})\) supplies only \(o(h^{1/3})\) at current level. It does not automatically supply the smaller current budget needed for an \(o(h^{1/3}L)\) amplitude estimate.

The [asinh return analysis](../work/spectator-asinh-return-current.md) tests the actual signed drift on admitted negative packets. It remains order one after the weight transformation, while the relevant weighted collars can be negligible by a packet-specific coarse spectral gap. Transporting the cutoff does not remove its accumulated endpoint mismatch. The previous shifted asinh estimate remains valid at its stated scope; an all-rest positive gap does not follow.

The unresolved global objects are still the complete exterior map and a matching lower bound \(\alpha_h\) meeting the energy-window budget. Independent rest input, signed drift and physical source terms remain part of that problem.

## Planar connection

The [local tail graph](../work/spectator-planar-tail-graph-bound.md) provides explicit bounds for the actual twelve-dimensional planar-c blowup system. In an adapted stable/unstable norm, the quadratic and cubic nonlinearities have bounds 10 and 17. A Lyapunov–Perron contraction on radius \(0.02\), for stable data of norm at most \(0.016\), gives contraction factor below \(0.378\), radial graph magnitude below \(0.000405\), and axial graph magnitude below \(0.000385\).

The exact remaining-time phase is handled separately. At a common finite section, stable norm at most \(0.015\), radial residual at most \(10^{-4}\), and axial residual at most \(0.003\) give a unique small radial phase correction. Opposite axial endpoint residuals of magnitude at least \(0.002\) then retain a strict corrected sign margin above \(0.0016\). The reference remaining time must be continuous along the shooting family. The [graph bound program](../work/spectator-planar-tail-graph-bound.py) and [polynomial bound program](../work/spectator-planar-tail-polynomial-bound.py) record the explicit constants.

The physical averaging coefficients also acquire much narrower strict enclosures. The new [coefficient refinement](../work/spectator-coefficient-refinement.md) uses
\(\tfrac12\arccos(\sin^2u)=\arcsin(\cos u/\sqrt2)\)
to remove an endpoint branch difficulty, followed by 200-bit Arb integration. Its certified intervals are

$$
\begin{aligned}
\mu&\in
[0.4569465810444636253749666225476833366117,\,
  0.4569465810444636253749666225476833366118],\\
\kappa&\in
[0.7266024339384262184495617900782021717100,\,
  0.7266024339384262184495617900782021717101].
\end{aligned}
\tag{17}
$$

The [program](../work/spectator-coefficient-refinement.py) and [interval result](../work/spectator-coefficient-refinement.json) archive this new computation. These intervals are contained in the parameter box used for the finite-flight validation.

The [finite-flight theorem](../work/spectator-planar-finite-flight.md) now completes that connection. A CAPD 6.1.0 computation with 160-bit MPFR intervals and Taylor order 22 propagates the entire initial phase interval

$$
\theta\in
[2.869537940285809,\;2.869537960285809]
\quad\text{to the common time }t_*=54.1323.
\tag{18}
$$

The zero-energy initial momentum is recomputed from the exact parameterized Hamiltonian, and the charge is zero throughout. The 3,474-step whole-family enclosure retains the original parameter labels. At reference remaining time \(u_0=0.00380280115\), exact rational recombination gives stable norm below \(0.005\), radial residual below \(10^{-4}\), and axial residual below \(0.0054\). The companion tail argument proves a unique continuous radial phase correction for this entire family.

An affine restriction of the whole-family interval enclosure was too wide to establish endpoint signs. That failed check is preserved. Two separate validated fixed-phase runs, using the rigorous \(10^{-40}\) coefficient intervals, instead completed in 3,444 and 3,422 steps. Their outward-rounded bounds include

| Phase | Axial residual \(U_a\) | Radial residual \(U_r\) | Stable norm upper bound |
| --- | --- | --- | ---: |
| Left endpoint | \((0.0020661214826,\;0.0020661214829)\) | \((0.00001863249945,\;0.00001863249946)\) | \(0.001871779665\) |
| Right endpoint | \((-0.0020673552350,\;-0.0020673552347)\) | \((-0.00002126433930,\;-0.00002126433929)\) | \(0.001871779737\) |

The [rational checker](../work/spectator-planar-flight-check.py) and [result](../work/spectator-planar-flight-check.json) retain all thirteen successful conditions. After the radial correction, the exact axial graph residual has opposite strict signs. Continuity and the intermediate value theorem therefore give a phase in (18) whose actual twelve-dimensional \(H=J=0\) trajectory lies on the planar stable graph and reaches finite-time escape.

This proves one connecting orbit for the classical planar reduction with the true averaging coefficients. The original extremely narrow sufficient c-width condition, an open escape basin, the global quantum exterior map and a BFSS eigenstate remain unproved.

## Actual low-energy child return

The [penalty overlap](../work/positive-threshold-low-energy-penalty-overlap.md) proves actual low-energy source bounds with all high opening momenta retained:

$$
\|F_\delta C_3\|=O(\sqrt\delta),\qquad
\|F_\delta C_3C_3^*F_\delta\|=O(\delta).
\tag{19}
$$

The complete spectral order, persistent finite border, original dressing and parameter derivatives remain. The source has the needed weights \(1<s<3/2\), and the lifted ground column has all weights below \(5/2\).

The [penalized zero resolvent](../work/su3-penalty-zero-resolvent.md) proves the critical zero-energy bound for the actual \(h_3=H_3+C_3C_3^*\), removing only its true zero kernel. Its exact ground Schur complement retains the energy-dependent finite term and a positive Birman–Schwinger factor. Every positive \(h_3\) point branch and the continuum remain in the complete resolvent.

The [oblique return](../work/actual-regular-low-current-oblique-return.md) then treats the original \(Q_d\) through its exact graph identity. With \(L=\epsilon R\),

$$
\|C_\delta Q_dG_3Q_d^\#C_\delta^*\|
\le C(\epsilon^2+L^{-2}),
\quad
\delta\le\epsilon^4,\quad L\sqrt\delta\ge1.
\tag{20}
$$

The proof retains point leakage \(C_\delta Q_d\Pi=-B_\delta T\Pi\), uses the true dressed source overlap, and controls the full mixed quadratic parent term. It does not assume that \(Q_d\) is bounded on all of \(L^2\), commute the low filter through it, or create an extra total-radius weight. The remaining rank-four assembly must use this current-coordinate estimate in its actual global source metric.

## Rank-four frame assembly

The [binary cross extraction](../work/su4-binary-cross-extraction.md) resolves the complete \(22\)-spectator defect against the actual supported local \(31\) dressing:

$$
A_{22,\mathrm{def}}^*D_{31}^{\rm sep}
=A_{22,\mathrm{def}}^*D_{31}^{\rm sep}Q_d=0
\quad\text{outside the fixed core}.
\tag{21}
$$

The original padded physical binary neighborhoods are disjoint. The complete spectator projection and every source operation remain to the right of \(I_{22}\), so they preserve its physical output support. A previously wider admissible \(31\) dressing differs by a separated genuine-fast tail with every prescribed outer power; its exact source companion is retained. This is a local comparison result. The globally reconstructed Feshbach column and the propagated physical cross return do not become zero.

The [whole-band extraction](../work/su4-whole-band-frame-extraction.md) jointly normalizes the entire finite positive child band. It keeps the literal frame matrix

$$
q_b^*\Gamma_aQ_d
=\bigl(C_3^*G_{ba}-\delta_{ba}C_3^*\bigr)Q_d.
\tag{22}
$$

An individual diagonal Gram is not one. Even in the common-profile case, \(ww^*-1\) has a nonzero principal part on orthogonal frame directions. Joint band normalization removes the error of treating independently cut eigenvalue columns as orthogonal, while preserving every positive matching eigenvalue.

On strict deep source pieces, the original partition evaluated at the common scalar center gives an actual source coisometry \(W\), with

$$
A_{\rm deep}=A_0W+E,\qquad
WW^*=1,\qquad
E:X_b\longrightarrow L^2_{b+2}.
\tag{23}
$$

Gauge invariance forces the first differential of the partition to vanish on the child internal and fast normal variables. Its second derivative is \(O(\langle y\rangle^{-2})\), and the whole finite positive band's moments control the quadratic remainder. The potential gate and fixed fast cut are flat on the restricted kernel; their discarded source tails are rapid. This proves the two-power error without differentiating the source input.

For \(1/2<t<1\), \(E:X_{-1}\to Y_t\) is compact. The exact active/inactive source return retains \(B=A_0+EW^*\), the inactive error, both linear mixed returns and the quadratic error return. The original reference, positive penalty, fast metric and neck copies remain. Compactness of the inactive input does not control the reflected mixed return on a negatively weighted active input, and the bounded source change does not assert a transformed kinetic formula.

The [positive reference derivative](../work/su3-positive-reference-derivative-resolvent.md) adds an actual third geometric charge commutator and the corresponding weak third penalty commutator. Smoothing the bounded strict-current correction, and applying the higher resolvent theorem to a bounded spectral function of the actual Hamiltonian, avoids an unproved unfiltered mixed operator-domain estimate. Three physical weights control two geometric derivatives; interpolation yields

$$
(h_3-z)^{-2}:
\mathcal Y_{5/2}\longrightarrow
\mathcal D_{-(5/2-\epsilon)},
\qquad 0<\epsilon<1/4.
\tag{24}
$$

This holds with norm boundary values on one fixed already established atom-free strict positive chart. It controls a first spectator-moment commutator when the shifted child energies stay inside that chart. It does not supply uniform coverage of all shifted energies, zero energy, the full propagated \(\Gamma\) term, or the final physical \(L^2\) kernel identification.

## Continuation

The finite observation route now has explicit complete-child source constants and an explicit conversion from the first physical radial moment to capture. Quantifying that physical moment is the most direct missing analytic input. Ordinary rows and inserted full moments should be developed to support this exhaustive criterion, with repeated multiplicity spaces and all leakage retained. Increasing a selected trial space does not replace capture.

The binary common-open-set result closes the former mismatch between positive radiation and small comparison error. Its remaining uses depend on prescribed-energy or complete-kernel coverage. The exact real-axis spectral diagonal, rather than the already controlled source-parameter quotient, is the direct coherent-response target.

The full normal problem still requires a global matching row with independent rest input and an adequate source budget. The local annular branch is part of the existing common return. The validated planar connection closes its concrete finite shooting problem, while an open connecting family and quantum matching remain separate. The scalar survivor's quantum propagation describes a different reduced model and a logarithmic semiclassical horizon.

For rank four, the new low-current bound and strict-chart derivative are usable local inputs. Their global composition must retain frame principal terms, active/inactive mixed returns, necks, shifted spectral pieces and total weights. Physical kernel regularity remains the final analytic step after that composition.

## Record

The new ordinary character computations, Yukawa insertion, coefficient enclosure, launch-box evaluation, local tail bounds and finite-flight work are recorded with their source and data. Preliminary character ranges and the deliberately interrupted large-character attempt are computational preparation for the same new decomposition. The earlier unchanged coefficient, flight and branching certificates were not rerun.

The new phase-center preparation is retained in its [program](../work/temp/spectator-planar-phase-center.py) and [local result](../work/temp/spectator-planar-phase-center-local.json). It differentiates the actual finite twelve-dimensional flight, including its zero-energy initialization, section event time and radial phase correction. It gives a local numerical parameter sensitivity; no rectangle continuation was executed. The [portable exact CAPD generator](../work/spectator-capd-generate-069.py), [original executed generator](../work/temp/spectator-capd-generate-069-original.py), [parameter field](../work/spectator-capd-parameter-model-069.hpp), and [parameter-flight source](../work/spectator-capd-parameter-flight-069.cpp) retain the exact rational and algebraic coefficients. The [launch evaluation](../work/spectator-planar-launch-cone.py) and [result](../work/spectator-planar-launch-cone.json) test the new parameter box against the accepted finite cone array, without revalidating that earlier array or the separate sufficient c-width condition.

The root read the new research derivations and implementation sources for integration, without rerunning their numerical calculations or commissioning an additional mathematical review. The new deductions remain subject to independent review. All research writes stay within this unit and temporary locations; no other unit's research, AI forum or partner input is used.

All 64 changed artifacts passed scoped source checks: 29 Markdown documents, 11 Python sources, seven JSON records, twelve raw text logs, three C++ sources and two generated headers. Checks covered new or added text, local links and anchors, equation tags and display delimiters, Python syntax, and JSON parsing. Raw calculation and dependency logs are preserved byte for byte, including their original whitespace. The three validated finite flights and the complete character calculation have finished. Final summary additions are checked separately while the other 62 artifact hashes remain fixed. Preparations for the next batch continue separately; the original assertion and exploration goal remain unresolved and active.
