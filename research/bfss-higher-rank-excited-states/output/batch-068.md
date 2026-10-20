# Research batch 068

Date: 2026-10-20.

The assertion that positive point spectrum is unbounded at every fixed rank \(N\ge3\) remains unresolved. This batch continues from [batch 067](batch-067.md). It supplies actual full-observation trace data, a new polynomial Clifford observation, sharper physical return estimates, and new classical and quantum transport results. The new deductions await independent review. The classical and numerical conclusions below are not positive quantum eigenstates.

## Complete physical Hermite trace

The finite Gaussian absence criterion requires an exhaustive physical observation, rather than a selected fermion seed. Its size can now be calculated without constructing its columns. With \(R=\operatorname{Ad}_u\), normalized Haar measure, and bosonic oscillator number \(\mathcal N_\omega\),

$$
a_{n,k}
=\dim\bigl[\ker(\mathcal N_\omega-k)\otimes F_n\bigr]^{SU(n)},
\qquad
\sum_{k\ge0}a_{n,k}t^k
=\int_{SU(n)}
\frac{\det(1+R)^8}{\det(1-tR)^9}\,du.
$$

The fermion character follows from the gauge representation
\(F_n\simeq\bigwedge^\bullet(\mathbb C^8\otimes\mathfrak{su}(n)_\mathbb C)\).
Its supercharacter \(\det(1-R)^8\) vanishes because the adjoint representation has a fixed Cartan subspace. Every complete physical Hermite shell therefore has equal total even and odd dimensions; this does not identify its ordinary Spin(9) decompositions.

At rank three, an exact \(A_2\) Laurent-polynomial constant-term calculation gives

$$
D_{3,0}=342\,992\,521\,134\,080,
\qquad
D_{3,12}=3\,904\,932\,061\,203\,130\,881\,063\,649\,280.
$$

All shell dimensions and full first Hamiltonian trace moments through degree twelve are saved. Thus even the smallest full observation is too large for explicit column matrices on the available machine. Scalar group traces avoid that allocation.

For the complete degree-zero observation \(S_0\), with \(D_0=D_{3,0}\), the newly evaluated full moments are

$$
\begin{aligned}
D_0^{-1}\operatorname{Tr}(S_0^*HS_0)
&=18\omega+216\omega^{-2},\\
D_0^{-1}\operatorname{Tr}(S_0^*H^2S_0)
&=333\omega^2+\frac{39024}{5\omega}
+52326\omega^{-4}.
\end{aligned}
$$

The full singlet Yukawa-square contribution is \(2304/(5\omega)\), different from \(288/\omega\) for the earlier extremal seed. A spinor-rotation invariant singlet trace and a direct character contraction give the same result. The leakage outside the observation is explicitly positive:

$$
D_0^{-1}\operatorname{Tr}(S_0^*H^2S_0)
-\bigl(18\omega+216\omega^{-2}\bigr)^2
=9\omega^2+\frac{144}{5\omega}+5670\omega^{-4}.
$$

It would be lost by taking powers of the compressed Hamiltonian.

For every fixed higher moment, gauge averaging of
\(\operatorname{Tr}(U_u t^{\mathcal N_\omega}H^j)\), followed by ordered bosonic and fermionic Wick contraction, gives a finite coefficient algorithm. All intermediate Hamiltonian images are retained. Apparent poles in normalized fermion contractions cancel against the full character before integration. The method is not proved efficient at arbitrary order, and the higher moments have not been evaluated.

The capture fraction remains the essential independent input: a numerical eigenstate moment bound must first choose \(L,\omega,\kappa\) with
\(P_E\Pi_L^\omega P_E\ge\kappa P_E\) on the entire candidate eigenspace. For a normalized scalar trace, already \(256/D_0\approx7.46372\times10^{-13}\). This is a precision scale, not a lower bound for the required moment order and not an impossibility result.

Source: [physical Hermite character trace](../work/physical-hermite-character-trace.md), [program](../work/physical_hermite_trace.py), and [exact result](../work/physical-hermite-trace.json). The only external mathematical convention used here is the normalized Weyl integration formula cited in the source note.

## Polynomial Clifford observation

The active sixteen-charge factor of every positive physical supermultiplet has
\(F=44\oplus84\oplus128\). A new exact finite Clifford calculation constructs an invariant \(\Omega\) with 702 degree-eight blades, coefficient denominator four, and

$$
\Omega|_{44}=21,\qquad
\Omega|_{84}=-11,\qquad
\Omega|_{128}=0,
$$

$$
\Omega^2=10\Omega+\frac{231}{2}(1+\Gamma_*),
\qquad
\sum_{i,j,k,l}L_{ij}L_{jk}L_{kl}L_{li}
=\frac{1863}{2}+\frac{45}{2}\Omega.
$$

Replacing each normalized charge by the actual physical charge gives the polynomial
\(\Omega_D=H^4\Omega\). Consequently

$$
Q_t=\Omega_D+tH^4
$$

raises the degree of a Gaussian source by at most sixteen. This improves the source-degree cost of the complete sixteen-charge vacuum numerator, whose bound is thirty-two.

For a complete observation \(\Pi=SS^*\) with certified capture fraction \(\kappa\), let
\(\nu_t(B)=\operatorname{Tr}(S^*Q_t\mathbf1_B(H)Q_tS)\).
At a positive point energy \(E\), with \(r_E=\dim P_E/256\),

$$
\kappa E^8w(t)r_E
\le\nu_t(\{E\})\le E^8w(t)r_E,
\qquad
w(t)=29568+256t^2>0.
$$

Thus each insertion still detects every complete parent multiplet even when it kills one active block. The two regularized Hankel matrices of its full moments give a finite absence test

$$
\inf_{E\in I}\kappa w(t)E^8\mathfrak P_{m,t}(E)>2.
$$

For \(t=0,11,-21\), the observed active ranks are respectively \(128,172,212\); a matrix rank test must use those ranks, not 256. This is a complete-multiplet trace assertion, not a claim that the insertion captures every vector individually.

The whole insertion family needs only the two additional mixed sequences

$$
A_j=\operatorname{Tr}(S^*H^j\Omega_D^2S),
\qquad
B_j=\operatorname{Tr}(S^*H^{j+4}\Omega_DS),
$$

because \(\mathfrak m_j(t)=A_j+2tB_j+t^2m_{j+8}\).
The minimal polynomial alternatively expresses \(A_j\) through \(B_j\), \(m_{j+8}\), and the sixteen-charge chirality insertion. Active chirality is not physical fermion parity; the parity equality above does not remove that insertion.

The observation separates three positive active spectral measures. Ordinary Spin(9) invariance alone does not force their continuum weights to agree. By contrast, summing every annihilator polarization into one scalar trace merely reweights the original measure by \(E^{16}\). Arbitrary seed Clifford generation still misses commuting multiplicity directions. The exhaustive capture bound is not bypassed.

The new finite algebra is evaluated exactly. The full physical mixed moments, capture constant, and any successful band inequality remain unevaluated.

Source: [polynomial Clifford observation](../work/polynomial-clifford-observation.md), [program](../work/active_clifford_invariant.py), and [all coefficients and gamma matrices](../work/active-clifford-invariant.json).

## Binary physical radiation

Four new reductions preserve the unchanged completed source and every physical return.

First, the compact response of the actual terminal error \(e_0=O(h^5)\) has a direct integrated estimate. The identity between the external and physical channel transforms gives

$$
q_h(E)=C_h^*R_H^+(E)e_0,
\qquad
\int_{I_*}\|q_h(E)\|^2\,dE\le Ch^{10}.
$$

The radiating pole contributions cancel in this product. On the open set away from the full physical child thresholds, its continuous representative has an exceptional set

$$
\mathcal B_h=\{E:\|q_h(E)\|>h^{9/2}\},
\qquad
|\mathcal B_h|\le Ch.
$$

Outside it the original channel error is \(O(h^{9/2})=o(h^{13/3})\). Every original window of width \(\delta_h=h^a\), \(1/2<a<1\), has relative exceptional measure \(O(h^{1-a})\). This does not yet place its positive radiation observation outside that set: positive mass may concentrate inside a small set.

Second, the positive observation survives deletion of explicitly sized neighborhoods of every full physical rank-two threshold. If \(M_h\) counts those thresholds in the fixed buffer, set

$$
r_h=\varepsilon_0\frac{h^5\delta_h^2}{1+M_h}.
$$

The completed detector has a bounded clock graph and density \(O(h^{-1})\); the resulting excision loss is smaller than the unchanged \(ch^2\delta_h\) source-detector pairing. There remains an open set with original channel amplitude at least \(ch^{9/4}\), integrated channel mass at least \(ch^{9/2}\delta_h\), and positive integrated cap current at that same scale. Continuity with the actual source-clock constant then yields an interval

$$
|J_{c,h}|
\ge c\min\left\{r_h,\,
\frac{h^{13/2}}{(\mathfrak C_{h,c}^{\rm src})^2}\right\},
\qquad
\|a_h(E)\|\ge ch^{9/4}\quad(E\in J_{c,h}).
$$

Its width is quantitative but depends on unevaluated constants. A separate oscillator comparison bounds the admitted-child spectral count by \(Ch^{-27}\); it does not replace the full threshold count \(M_h\). Prescribed-center membership and the required growing-energy clock budget remain open.

Third, for the optical matrix \(M=A-iT^*T\), the radiating reduced response \(TM^\dagger T^*\) is a contraction and its associated scattering matrix is unitary. High-boundary elimination retains an exact unitary factor; its nontrivial high contribution cannot be dropped. For the actual original error forcing, the common-kernel pairing is

$$
\langle n,b_{e_0}(E)\rangle
=-\chi(E)\langle\Psi_E n,J_0f_h\rangle.
$$

The physical normalization bounds it by \(O(h^5)\|\Psi_E n\|\), without proving that it vanishes.

Fourth, an exact rearrangement of the complete coherent source gives an \(O(h^{9/2})\) remainder without a LAP constant. Its on-shell Wronskian row has norm at most \(1/\pi\). The off-shell principal-value difference quotient and source components outside the channel range remain. An on-shell bound alone does not control that full coherent compact response.

Sources: [exceptional set](../work/binary-compact-return-exceptional-set.md), [quantitative interval](../work/binary-quantitative-radiation-interval.md), [optical forcing](../work/binary-optical-forcing-reduction.md), and [coherent Ward identity](../work/binary-coherent-response-ward.md).

## Planar exterior attachment

The exact six-configuration, twelve-phase-variable fixed subsystem now has a complete cubic matching jet for its planar-c escape graph. It retains the actual reciprocal perpendicular force, spin-one motion and cubic-shape feedback.

In its mass coordinates the axial equation is

$$
\ddot A=K_A(t)A-\frac{24\sqrt3\mu}{5}Ph^2,
\qquad
K_A=18\mu r^2+\frac{18\mu}{5}h^2
-\kappa(A^2+P^2)-\frac43b^2.
$$

Keeping planar shear but deleting the cubic shape would miss the force producing the matching bend. Near the rescaled planar ray, varying blowup time removes the radial unstable direction. The remaining axial graph has a nondegenerate scalar defining equation

$$
\mathscr R_{\rm axial}
=U_a-g_{a,2}(Y)-g_{a,3}(Y)
=O(|Y|^4).
$$

The note gives every coefficient, including the positive signed cubic bend on its specified cone. The quadratic radial phase correction must be included before evaluating this residual.

A new fixed-seed family is initialized by an exact algebraic \(H=0\) prescription; all moments \(J=0\) hold by the subsystem symmetry. Its selected reference cone value is positive, with Rayleigh quotient approximately \(4.82458\). At the recorded coefficient values and literal phase input \(\theta=2.869537950285809\), one continuous DOP853 flight reaches all six configuration sections:

| \(|q|\) | Stable-coordinate size \(|Y|\) | Cubic fraction \(|c|/|q|\) |
| ---: | ---: | ---: |
| 10 | \(0.319132213\) | \(0.991041087\) |
| 20 | \(0.107202823\) | \(0.998924379\) |
| 40 | \(0.038791179\) | \(0.999823171\) |
| 80 | \(0.016289692\) | \(0.999965932\) |
| 160 | \(0.007062778\) | \(0.999993847\) |
| 320 | \(0.002929124\) | \(0.999998955\) |

Two fixed phases differing by \(\pm10^{-8}\) give axial residuals approximately \(+0.00209774125\) and \(-0.00209771049\) at the last section. These are reproducible numerical evidence, not an intermediate-value proof. Tolerance changes shift the apparent phase root, so the recorded long decimal is not a certified root.

The remaining finite obligations are explicit: enclose the whole parameterized flight and its common transverse exit, quantify the local graph radius and remainder including radial correction, and prove signs for the exact defining function. Separately, the launch has not been shown to satisfy the much narrower c-width condition of the earlier guaranteed outgoing branch. A positive cone value does not supply that condition. Even a successful attachment here would be one scalar orbit in a special invariant subsystem, not a global quantum exterior map or an open escape basin.

Sources: [exact matching jet](../work/spectator-planar-shear-matching.md), [candidate and obligations](../work/spectator-planar-attachment-candidate.md), [model](../work/spectator-planar-attachment-model.py), [tail helper](../work/spectator-planar-shear-tail.py), [probe](../work/spectator-planar-attachment-probe.py), [single flight](../work/spectator-planar-attachment-candidate.json), [finite-section continuation](../work/spectator-planar-attachment-continuation.json), and [endpoint bracket](../work/spectator-planar-attachment-bracket.json).

## Complete rest source and quantum calculus

The local return now has an exactly unitary three-port completion. A naive two-port construction with nonprojective localization would not be unitary. Eliminating its internal return yields a complete scattering operator, while the physically relevant input satisfies a separate completion-port consistency equation. The two physical rows obey

$$
T^*T+Q^*Q=1.
$$

The optical identity improves both exterior-to-interior and interior-to-exterior factors to \(O(\sqrt L)\), with \(L\asymp\log(1/h)\). Thus an actual external residual has gain \(\sqrt L/h\), while the internal source still has gain \(L/h\). Independent rest input remains on the right side.

The same complete scattering interface varies by

$$
\|S_{\lambda_2}-S_{\lambda_1}\|
\le CL|\lambda_2-\lambda_1|/h.
$$

Across the target \(O(h^{4/3})\) energy window this is \(O(h^{1/3}L)=o(1)\). An artificial feedback phase also has a positive \(O(L)\) dwell form, absorption identity and local sum rule, but those are not physical-energy resonance results.

A future actual exterior return \(\mathcal W_\lambda\) must be inserted into the full matching row

$$
\mathcal G_\lambda
=\begin{pmatrix}Q_\lambda\\1-\mathcal W_\lambda T_\lambda\end{pmatrix}.
$$

If its lower bound is \(\alpha_h\), the explicit residual budget requires
\(h^{1/3}L/\alpha_h=O(1)\), together with separate control of the exterior source. Neither the map nor its lower bound has been constructed.

There is now a full classical rest balance over a compact near-circular occupied base. The exact spin-three trace is

$$
\operatorname{tr}D_\gamma F_\gamma
=-\frac{504\mu^2}{5}\operatorname{tr}S^2
-\frac{8\mu}{5}|a|^2
+\frac{72\mu^2}{5}|\gamma|^2.
$$

The full perpendicular coupling has zero trace. The accepted coefficient intervals imply uniform incoming and outgoing annular caps, including nonaligned spin-one axes. Their local section maps retain all forty-four transverse canonical pairs. They need not land on the previously chosen common section.

The unweighted, frozen-base normal fluxes satisfy
\(F_\pm\asymp r^{74}\) and \(|F_+-F_-|\le Cr^{76}\).
These are phase-volume statements, not lower bounds for arbitrary state mass. The exact transported-density identity retains incoming flux, bulk forcing, selected-cutoff current and occupied drift; only the last is bounded by \(Cr^2\) times interior mass.

The bounded nonlinear asinh functional calculus is also completed at its stated shifted scope. For the actual scalar cone observable \(Q\), perpendicular oscillator \(H_b\), and \(g=(Q^2+M^2h^2)^{-1/4}\),

$$
\frac{i}{h}[P,\operatorname{arsinh}(Q/(Mh))]
=g\frac{i}{h}[P,Q]g+\mathcal R,
\qquad
|\mathcal R|\le CM^{-2}gH_bg
$$

as forms. The proof uses a weighted divided-difference kernel and the actual second commutator, retaining the full quartic and Clifford terms. It yields a bounded-observable shifted estimate at scale \(h/L\), stronger than the earlier normalized uncertainty scale \(h^2/R_h^2\).

The signed cone drift, transformed cutoff current and weighted defect
\(\|H_b^{1/2}\Gamma g v\|^2\) remain. At the critical functional-calculus scale \(Mh\), \(g(Q)\) cannot be treated as giving rapidly vanishing tails across fixed collars. Hence this result does not furnish unrestricted all-rest exclusion.

Sources: [complete flux scattering](../work/spectator-exterior-flux-scattering.md), [feedback phase](../work/spectator-exterior-feedback-phase.md), [physical energy window](../work/spectator-exterior-scattering-energy-window.md), [full rest flux balance](../work/spectator-full-rest-flux-balance.md), and [weighted asinh calculus](../work/spectator-weighted-asinh-functional-calculus.md).

## Actual critical return

The new local critical-window theorem separates its large speed-to-clock derivative \(O(\kappa_n^{-1})\) from bounded action-to-clock and direction-to-clock columns. Two auxiliary periodic corrections are undone at the endpoints; the original child phase is retained. The scalar and transverse map converges in full \(C^1\) to the adapted Weber transfer.

On the incoming shrinking tail, the exact frozen transfer has

$$
T=1+O(M^{-3})+o_n(1),
\qquad
\partial_{\log\lambda}T=O(M^{-1})+o_n(1).
$$

Its raw speed derivative still contains the large \(h^2/v\) phase shear. This is displayed explicitly rather than absorbed into a purported uniformly differentiable near-identity map.

An exact mixed completion now gives a canonical chart on the actual intrinsic fixed-energy section:

$$
\omega_{\rm section}
=v^2(d\iota\wedge d\theta+dk\wedge dB),
\qquad v\asymp\kappa_n^2.
$$

Here the action is the canonical metric action, with its factor-two normalization, and \(B\) differs from the original child angle by a controlled correction. Short actual section transport supplies exact canonicality at the moving intrinsic section. The physical-speed energy identity cancels the radial connection and gives
\(c_\iota=O(d+P(n)v^2)\), \(c_\theta,c_B=O(P(n)v^2)\).

The actual incoming-tail proof uses the symplectic inverse of the backward tail map. At the outer interface \(h=\kappa_n^{3/4}\), incoming action and folded-child-action variations have distinct bounds
\(1+E_n/h^3\) and \(1+E_n/h^2\), where \(E_n=P(n)e^{-\gamma n}\), \(3\pi/4<\gamma<\pi\).
Keeping that distinction makes all dangerous inverse terms small:

$$
\begin{aligned}
v\,\delta\theta_m
&=(1+O(M^{-3})+o_n(1))v\,\delta\theta_h+o_n(1)N,\\
v\,\delta B_m
&=v\,\delta B_h+(O(M^{-1})+o_n(1))v\,\delta\theta_h+o_n(1)N,\\
v\,\delta\iota_m
&=(O(M^{-3})+o_n(1))v\,\delta\theta_h+o_n(1)N,\\
v\,\delta c_m&=o_n(1)N.
\end{aligned}
$$

These homogeneous estimates apply to small source-child columns as well. They do not bound the ordinary target action derivative. Undoing the canonical chart and differentiating both actual gain centers preserves a positive transverse coefficient \(1+O(M^{-1})+o_n(1)\); physical action has the larger allowed \(O(M^{-1})\) micromotion.

The actual prefix through the local window, outgoing tail, bridges and bulk supplies the positive leading twist. With the transported centered gain \(\Gamma\), \(a=j\Gamma\), and \(r=\sqrt{1-a}\), its relative-phase derivative is

$$
\partial_z\mathcal F_n
=\frac{\sqrt3L_n^2}{c}
\frac{2j\,\partial_z\Gamma}{3(1+r)^3}>0.
$$

The return assembly now verifies every actual weighted strip-cone condition. It chooses the cone constants, then one sufficiently large finite \(M\), then a fixed positive strip width, and finally a starting index \(N\). A nested sequence of closed phase intervals at that same starting section produces one nonzero actual infinite survivor:

$$
s_n\asymp\mathcal S_n,\qquad
J_n\asymp\mathcal S_n^2,\qquad
e_n\longrightarrow+\infty.
$$

The full state is matched at every crossing; the starting index is fixed before taking the intersection, so the construction does not collapse to zero transverse action by sending \(N\) to infinity. Radial speed stays positive, and the crossing times have no finite accumulation. This closes the previously conditional classical survivor construction. Its section measure can still be zero, consistently with the earlier volume result. The theorem concerns the exact classical symmetric-child subsystem and does not construct a quantum wavefunction or a BFSS eigenstate.

Sources: [full local variation](../work/anisotropic-critical-window-variation.md), [frozen incoming tail](../work/anisotropic-critical-frozen-incoming-tail.md), [canonical section](../work/anisotropic-critical-canonical-section.md), [actual incoming variation](../work/anisotropic-critical-incoming-tail-variation.md), and [return assembly](../work/anisotropic-critical-return-assembly.md).

## Complete child current

The complete SU(3) child critical LAP now controls actual charge and spectator momentum graph norms on both sides. It retains the full continuous child, the finite ground-and-point subtraction, and arbitrary nonnegative spectator energy at bounded total energy.

For a child-low-energy filter \(F_\delta\), fixed outer kinetic localization, and a deep cutoff
\(\chi_{R,\epsilon}=\theta_R\chi(\rho/(\epsilon r))\), the full sandwiched current includes both symmetrized child-charge and outer-momentum terms. With \(L=\epsilon R\), its exact factorization against \((\rho+L)^{-1}\) gives a return bound

$$
\|C_{\delta,R,\epsilon}(K-z)^{-1}C_{\delta,R,\epsilon}^*\|
\le C\bigl(\delta+\epsilon^2+(\epsilon R)^{-2}\bigr),
\qquad
\epsilon R\sqrt\delta\ge1.
$$

The order is to choose \(\delta,\epsilon\) first and then \(R\). The derivative loss is controlled through the actual low-energy charge filter, not by multiplying the old deep-volume smallness by an unchecked cutoff derivative.

Without that low-energy compression, the graph theorem gives bounded child current and an \(O(\epsilon)\) outer current. It includes the full matrix of charge and momentum resolvent sandwiches; it does not rely on a false complex-resolvent Cauchy–Schwarz argument.

For the common complete scalar square partition,
\(\sum_j[K,\chi_j^2]=0\) exactly. A covariant charge realization preserves this cancellation on the coherent range. A finite child point projection introduces explicit leakage and a nontrivial compressed Gram; the source and current cross terms retain their own decay powers. These statements do not commute \(F_\delta\) through \(Q_d\), the regular penalty or a different child propagator.

Sources: [low-energy current return](../work/complete-child-low-energy-current-return.md), [charge graph resolvent](../work/complete-child-charge-graph-resolvent.md), and [signed partition current](../work/complete-child-signed-partition-current.md).

## Rank-four propagated response

Six new modules advance the actual global rank-four Schur comparison while preserving its source metric and every cross Gram.

For a homogeneous scalar physical cutoff, its retained compression differs from its slow value by a correction with Hilbert weight gain three and form gain two. Extracting that correction through the original source improves the relevant gain to \(5/2\). Fixed fast gates are outside this homogeneous claim, and aperture dependence remains.

For one actual global reference response, the difference between its fast dressing and the coherent physical range is exactly a fast-resolved source. The full positive source metric is retained. After a strictly positive opening-weight improvement, the slow connection acting on that correction is compact in the required dual space. At the critical endpoint alone, the resulting weight is still insufficient. An independently propagated child response is not automatically the same global response.

The actual regular child response
\((H_3+T_y+C_3C_3^*-z)^{-1}\), including its persistent finite inner border, now has a bounded two-sided scalar-radius current between inner weighted source spaces with unweighted outer coordinate. A reflected identity expresses it through extracted source rows and cutoff discrepancies, retaining fine-border cross terms. No spectral-parameter derivative is required.

The full parent identity cancels the local linear current but retains the quadratic propagated return
\(-\mathcal R_\chi^\sharp G_A\mathcal R_\chi\).
A separate reflected half-IMS identity makes this remainder explicit; its coefficient is one half, and all penalty commutators survive. Oblique transport is performed algebraically without differentiating \(Q_d\). Local shared-row extraction does not yet control the complete propagated cross-row Gram.

The massive extraction formula gives positive inner-child weight,

$$
D_m^{1/2}I_3^*G=P^\sharp-F^\sharp G.
$$

Substitution into the actual conic current leaves the complete-row term
\(\Gamma Q_dG(B_3c-\sqrt\gamma Ff)\), together with real cut and dressing corrections. The finite border tensored with \(L_y^2\) is retained; inner localization gives no total outer weight.

An explicit free translated-packet example explains why a generic one-sided bound cannot fill that gap: on moving conic collars, weighted source-to-current norms scale as \(R^{s+t-1/2}\). At the critical input weight they are unbounded for the needed target weights. This is a barrier to that inference, not a claim that the actual BFSS source has such radiation.

The global total-weight boundary estimate for the selected retained operator, and conversion of its negatively weighted physical kernel into \(L^2\), remain open. The new child-low-energy smallness applies only with its exact spectral factors in place.

Sources: [retained current transport](../work/su4-retained-current-transport.md), [coherent regular response](../work/su4-coherent-regular-response.md), [two-sided child current](../work/su4-regular-child-two-sided-current.md), [reflected subtraction](../work/su4-reflected-current-subtraction.md), [extracted conic current](../work/su4-extracted-conic-current.md), and [radiation weight barrier](../work/su4-conic-radiation-weight-barrier.md).

## Computation and continuation

All new research writes stay in this unit. The AI forum was not used and there was no partner unit. The complete entry was reread on recovery. Previously checked calculations were used at their established scope, without rerunning unchanged certificates or commissioning an independent audit.

The new evaluated work consists of the exact physical character/count and trace calculation, the exact active Clifford calculation, the exact planar matching-jet algebra, and the new planar connecting-flight exploration and recorded candidate. The last is explicitly unvalidated. The positive selected-cone evaluation uses the accepted coefficient array at a new input; it is not a repeat of its certificate. A small nonreal matrix calculation checked the newly derived reflected-current signs; it is not a physical spectral computation.

All 39 changed artifacts passed scoped source checks: 29 Markdown documents, five Python sources and five JSON records. Checks covered new source text, local links and anchors, equation tags and delimiters, display braces, whitespace, Python parsing and JSON parsing. The status check covered its added text. The new numerical probe also rejects a flight that fails to reach its requested section. No numerical result was rerun for the final formatting pass. Final summary edits are checked separately with the other 37 artifact hashes held fixed. All delegated work has finished.

The report and status distinguish numerical evidence, conditional finite tests and proved analytical reductions. The next physical spectral step is still a quantified full-frame capture bound with usable mixed moments, a complete stationary radiation injectivity result, or a global retained boundary estimate. The rest-return route additionally needs its actual exterior map and matching lower bound. None of the new local or finite-dimensional results alone decides the all-rank positive-point-spectrum assertion.
