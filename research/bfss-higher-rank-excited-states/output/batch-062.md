# Batch 062

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The original assertion remains unresolved:** no positive parent eigenstate is constructed, and unbounded positive point spectrum at every fixed rank is not decided. The new deductions await independent review.

## Polynomial spectral bound

The inherited-threshold moment construction now has polynomial dependence on the energy ceiling. For each fixed rank \(n\) and \(s_*<5/2\), there are finite constants and an exponent \(k_{n,s_*}\) such that

$$
\|\langle X\rangle^s\psi\|^2
\le C_{n,s_*}(1+E)^{k_{n,s_*}}\|\psi\|^2,
\qquad H_n\psi=E\psi,\quad E\ge0,\quad 0\le s\le s_*.
$$

This includes the complete angular sum, zero, and all inherited thresholds. The exponent is not optimized or numerically evaluated.

The source proof uses a finite geometric construction independent of energy. Its inverses act only on growing fast complements; its other energy parameters are finite powers of \(1+E\) and the charge eigenvalue \(\pm\sqrt E\). Moving the exterior onset to a fixed polynomial radius absorbs the exponential factor from transverse localization on the actual exceptional collars. No child level spacing, limiting absorption constant, or continuous-spectrum averaging time enters this argument.

Choose \(k_n\ge4\) so that the squared exponent-two moment is bounded by \(C_n(1+E)^{k_n}\), and let \(d_n=9(n^2-1)\). Two consequences are

$$
\lambda_1\le D_n+C_n(1+E)^{3k_n/8},
\qquad
\dim\mathcal H_{\rm p}(H_n;[0,M])
\le C_n(1+M)^{3d_nk_n/8}.
$$

The first applies to every ordinary rotation type, including low third rows, and transfers to exact positive superspin with a fixed Clifford shift. The second counts total physical point multiplicity, including zero. It follows from the trace of a spatial-and-Fourier cutoff: each individual eigenvector places a fixed fraction of its norm in that finite phase volume. It does not assume that a mixed-energy linear combination satisfies an eigenvector moment estimate.

Complete point-band projections consequently have polynomial bounds from spatial weight \(-s\) to \(+s\) for \(s<5/2\), and polynomial fractional-flow bounds using the theorem below. These are upper bounds only; they allow either finite or unbounded point spectrum. The previous \(3/2\) angular exponent remains sharper in its SU(3) high-third-row region.

Derivation: [polynomial energy bound](../work/fixed-rank-polynomial-energy-bound.md).

## Threshold flow and current

Every bounded-energy physical eigenvector, including zero and inherited-threshold atoms, now satisfies

$$
\rho^bG_n\psi\in\mathcal Q_n\quad(b<1),\qquad
\rho^c\nabla(G_n\psi)\in L^2\quad(c<1/2),\qquad
\psi\in D(\langle G_n\rangle^{1+\delta})\quad(\delta<2/3).
$$

Here \(G_n\) is the actual complete geometric-flow generator and \(\mathcal Q_n\) is the full charge domain. The exact source identity is
\(Q_\alpha G_n\psi=G_nQ_\alpha\psi+iC_\alpha\psi\), with \(C_\alpha=i[G_n,Q_\alpha]\).
Weighted charge product rules, the moment theorem, and a spatial truncation argument establish these domains without assuming a threshold resolvent estimate.

For a complete point projection \(P\), including its threshold atoms, \(P\in C^{1,\delta}(G_n)\). Therefore the actual filtered current admits the self-adjoint compression

$$
A_\pi=(1-P)A(1-P),\qquad
i[H_n,A_\pi]=(1-P)i[H_n,A](1-P),
$$

on the original current domain. Its finite-rank correction has the geometric Hölder regularity required for physical lifting. The localized current also retains Dini regularity under its actual compressed flow.

A canonical negative part of the reduced lower-bound defect supplies a compact Hölder remainder even when the initially given compact error has no known regularity. Averaging only that canonical remainder improves the continuous lower bound by an arbitrarily small error while continuing to annihilate \(P\) exactly. Every child continuum remains.

The speed function can still vanish at a cluster threshold. Exact pole subtraction and current regularity therefore do not prove a strict threshold estimate or a threshold LAP.

Derivation: [threshold flow regularity](../work/fixed-rank-threshold-flow-regularity.md) and [threshold current reduction](../work/fixed-rank-threshold-current-reduction.md).

## Fixed-type penalty ladder

Near a fixed positive SU(2) child threshold \(\tau\), fix one ordinary Spin(9) type \(\lambda\). Let \(D_\lambda\) be the finite dimension of its actual angular opening, including all magnetic components and the full child and center Clifford fiber. The complete physical and reduced penalties now obey

$$
\frac{\lambda_j^\lambda(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}},
\quad
\frac{\lambda_j^{Q,\lambda}(\delta,\tau+\kappa)}
{\sqrt{2\kappa\delta}}
\ \longrightarrow\
2\left\lfloor\frac{j-1}{D_\lambda}\right\rfloor+1,
\qquad
\kappa\downarrow0,\quad\delta/\kappa^3\to0,
$$

for every fixed \(j\), when \(D_\lambda>0\). If the opening has no component of that type, every fixed existing level diverges after this normalization.

The physical recovery uses fixed-angular radial shell profiles and corrects their complete finite-column source by the true reduced resolvent at imaginary part \(1/R\). A charge-commutator estimate controls the correction's positive spatial moment. It is negligible along every admitted joint rate, so no extra relation between detuning and penalty is needed.

For the lower bound, the exact extracted equation is tested against finite-angular shell columns. Their weighted Bessel estimate makes the physical source negligible at the residual scale. A separate tail test prevents escape in the rescaled radial momentum, yielding strong compactness. The limiting operator is \(-\partial_t^2+t^2\), with levels \(1,3,5,\ldots\), each repeated \(D_\lambda\) times.

This resolves the infinite leading degeneracy of the full-angular limit. It does not give an exact superspin restriction or identify smaller angular and scattering corrections. The unknown parent space is retained; its detuning cost leaves every fixed bottom level in this regime, without establishing its existence or absence.

Derivation: [fixed-type ladder](../work/point-penalty-fixed-type-ladder.md).

## Fast-return source division

The actual rank-four reference after removal of the far genuine-fast and mismatch return now has radiation-free source division for every source weight \(a>1\). If \(K_A=H_4+AA^*\) is that reduced reference and its selected boundary response has zero optical pairing, then

$$
\operatorname{Im}\langle\Phi,(K_A-\lambda-i0)^{-1}\Phi\rangle=0,
\quad \Phi\in\mathcal Y_a,\ a>1
\quad\Longrightarrow\quad
(K_A-\lambda-i0)^{-1}\Phi
=(K_A-\lambda+i0)^{-1}\Phi\in\mathcal D_0.
$$

Fractional current regularity lowers the original reference's sufficient source weight from two to every value above one. The exact filtered coefficient equation then gains the weight needed after fast elimination. The proof uses only the established one-weight filtered fast estimate and the half-weight positive-resolvent endpoint, with all source cross terms retained. An exact optical identity transfers zero radiation to the improved source.

This closes the reference-side source obligation left by batch 061. It supplies no uniform bound into the unweighted form domain and does not itself complete the original parent return.

Derivation: [fast-return radiation-free division](../work/su4-fast-return-radiation-free-division.md).

## Deep child return and interface

The deep-\(31\) comparison now has an exact source identity on the complete child graph. Write \(L_0=H_3+T_y\), \(C=\mathcal J_3\otimes1\), \(Aq=IC\), \(R_0=(L_0-z)^{-1}\), and \(M_A=1-A^*R_AA\). The available exterior dressing is asymmetric:

$$
(H_4-z)D=I(L_0-z)+F,
\qquad F=F_{\rm fast}+J_0[L_0,\chi].
$$

Keeping every dressed cross-Gram entry gives

$$
M_A\bigl(q+A^*DR_0C\bigr)
=q+A^*R_AF R_0C,
\qquad
R_AA\bigl(q+A^*DR_0C\bigr)
=DR_0C-R_AF R_0C.
$$

The complete child inverse is applied before the outer dressing, so no inner asymptotic map is differentiated. If the actual base column has mismatch \(\Delta\), the row identity retains the undifferentiated term \(-A^*R_A\Delta\); its apparent child Hamiltonian factor cancels algebraically.

The actual fast source has gain \(5/2\) on the full child form graph. With the physical child-energy and outer-kinetic filters placed before it, its local form is compact for \(1<s<5/4\). Its quadratic reference-return term is also compact and norm continuous. These statements use the cone after the spectral smoothing and retain the entire child continuum and finite probe.

On a comparable refinement collar, the actual dressed child cutoff commutator now has Hilbert gain three and first-form-graph gain \(5/2\). The exact asymmetric incidence identity combines both squared-partition derivative families, cancels their common current, and leaves a genuine \(5/2\)-gain source. No second child graph or derivative of the section difference is assumed.

The normalized coherent Gram has gain three after fixed fine-energy filtering. Exact isometry cancels the symmetric linear section difference, while the actual center-displacement kernel supplies an additional inverse radius in its multiplier commutator. Original physical scalar amplitudes have the same conclusion only when their exact squared-partition identity holds. Otherwise their explicit undifferentiated discrepancy \(\Delta\) remains in the return; local normalization does not remove it.

Separate complete coarse and fine inverses still leave a coupled principal. With complete source columns \(C_3,C_f\), scalar source weights \(w_3^2+w_f^2=1\), and

$$
\mathcal Ku=\binom{-C_3w_fu}{C_fw_3u},
\qquad
L_{\rm int}=\operatorname{diag}(H_3+T_y,L_f)+\mathcal K\mathcal K^*,
$$

the orthogonal interface return has the exact inverse

$$
S_Z^{-1}
=1-\mathcal K^*(L_{\rm int}-z)^{-1}\mathcal K.
$$

Its off-diagonal coupling \(-C_3w_fw_3C_f^*\) is a genuine noncompact principal term whenever the admitted positive child leaf is nonzero. The selected boundary realization of this coupled operator, with the required source spaces and full Gram, remains open. Thus the local cutoff-source obstruction is closed at its stated scope, while the original parent threshold inverse is still not established.

Derivation: [deep child return source](../work/su4-deep-child-return-source.md), [comparable interface source](../work/su4-comparable-interface-source.md), and [filtered coherent Gram](../work/su4-filtered-coherent-gram.md).

## Energy-resolved binary radiation

The unchanged original source now has a quantified distribution of actual global radiation in energy. For every fixed \(0<\varepsilon<1/2\), put
\(I_h=[E_0-h^{1/2-\varepsilon},E_0+h^{1/2-\varepsilon}]\), where \(E_0=\nu^2/2+4a_0\). There is a measurable positive-current set \(G_h\subset I_h\) carrying at least \(1-C_{\varepsilon,v}h\) of both the original source's channel spectral mass and the source-exhaustive cap mass.

On a positive-measure subset \(D_h\subset G_h\),

$$
\|(\mathscr F_{\rm ch}s_h)(E)\|\ge c h^{9/4+\varepsilon/2},
\qquad
\|\widehat\beta_h(E)\|\ge c h^{11/4+\varepsilon/2},
\qquad
j_h(E)\ge c h^{9/2+\varepsilon}
$$

almost everywhere. The set retains a fixed positive fraction of both masses. No lower bound on its Lebesgue measure or inclusion of a prescribed energy is asserted.

This follows from the actual source's Gaussian energy moments, the ordered source map's energy-module identity, and the full cap comparison. The current is the genuine density
\(j_h=h^{-1}\operatorname{Re}\langle\gamma_h,\widehat\beta_h\rangle\); a scalar energy test changes only the observation.

A separate local theorem gives an outgoing coefficient at least \(c_{L,v}h^{9/4}\) for every \(|E-E_0|\le L\nu\sqrt h\), for the actual finite-time stationary reconstruction including its smooth local correction. The original conditional energy profile retains the tangential energy operator. Finite-time output-energy derivative estimates make the complete error \(O(h^{7/3})\) pointwise. The late-crossing map on the transported bright line also has a left parametrix of size \(h^{-5/2}\) for its compatible scalar envelopes.

The local theorem and the global theorem have different objects. The exact global channel comparison currently has only an integrated energy error. A global output-energy graph estimate or decomposable terminal comparison is still needed for prescribed-energy positivity, and neither theorem controls the complete physical matching kernel.

Derivation: [energy-resolved radiation](../work/binary-energy-resolved-radiation.md).

## Occupied geometry and quantum tube

The certificate for eighteen perpendicular hyperbolic pairs now extends analytically to an open sixteen-dimensional occupied symplectic region. It allows independent factor energies with \(|H_a/H_s-1|<10^{-6}\), normalized spin angular momentum \(\lambda_a<5\cdot10^{-4}\), and an unrestricted spin plane, alongside the previous small shear eccentricity and polarization distance. The retained Lyapunov loss is at most \(0.0645256<1/12\). The selected bundles are smooth in actual occupied variables, including the circular and radial loci.

The physical characteristic subset
\(\mathcal Z=\{J=0,H_s-H_a=0,H_s>0\}\)
is a smooth twelve-dimensional coisotropic manifold of symplectic rank eight. Its kernel consists of three physical rotation directions and the Hamilton flow. A band of dilates of one isotropic leaf has only rank two; independent energy and angular-momentum variation at fixed polarization gives rank four. These distinctions prevent counting collapsed phases or declaring the dilation band symplectic.

On a fixed compact parameter region in the open occupied set, the actual full-Clifford minimal-domain operator satisfies

$$
\frac{ch}{L_r}\|\chi_ru\|^2
\le C\|P_{h,\zeta}u\|\,\|u\|
+Ch\|\Gamma_ru\|^2
+C\left(hr^2+\frac{h^2}{r}+\frac{h^3}{r^3}
+h^2+\frac{h^{3/2}}{L_r}\right)\|u\|^2
+O(h^N)\|u\|^2,
$$

where \(L_r=\log(K_0^2r^2/h)\) and
\(h^{1/2-\nu}\le r\le\epsilon_0h^{1/6}\).
The leading collar \(\Gamma_r\) lies exclusively in the seventy-four genuine normal phase variables \((b,p_b,c,p_c)\). The fixed occupied-energy, angular-momentum and polarization transition costs only \(hr^2+h^2\), regardless of its mass.

Separate normal parities remove cubic terms over the symplectic occupied base. A radial logarithmic observable commutes exactly with the occupied and complementary quadratic operators. Phase-dependent frame overlaps are quantized by quadratic rotations and complementary shears that also commute with it; their remaining quartic error is absorbed at radius \(h^{1/6}\). Thus nearby occupied trapped families no longer supply the leading collar alternative. A target-residual sequence with positive inner mass must carry genuine normal-collar squared mass at least \(c/L_r\).

There are also exact nonlinear eighteen-dimensional stable and unstable fibers inside the invariant scalar restriction \(c=p_c=0\). They preserve the occupied asymptotic phase's full charge and energy, and their pulled-back symplectic form equals the base form. Over \(\mathcal Z\), the images have dimension thirty and rank eight. This restriction is not a quantum reducing subspace. A symmetry-compatible quartic countermodel shows that the accepted fast/middle rates alone do not imply a smooth invariant graph retaining every middle direction.

An actual constrained quadratic calculation gives both signs of the occupied-energy flux. The tube result is therefore still local to a fixed occupied band; it supplies neither monotone exterior escape nor an unrestricted energy sum. Spin-three dynamics and genuine normal return remain unresolved.

An independent, narrower construction averages the fixed-energy bounded logarithmic observables before estimating the residual. Bounded energy overlap removes the artificial dilation-family collar with an \(hr\) cost. This theorem needs only the ordinary tubular geometry of a fixed-stratum energy union, and does not declare that union symplectic.

Derivation: [open occupied region](../work/spectator-open-occupied-region.md), [characteristic geometry](../work/spectator-occupied-characteristic-geometry.md), [occupied-region quantum tube](../work/spectator-occupied-region-quantum-tube.md), [fast asymptotic fiber](../work/spectator-fast-asymptotic-fiber.md), and [energy-family averaging](../work/spectator-energy-family-averaging.md).

## Finite classical pulse excursion

Every sufficiently slow selected growing–decaying pulse across the first two Lamé gaps, with incoming speed \(v\) and loss \(0<\Delta\le v/2\), now has a finite-time radial turn on that outward leg. Its maximum separation obeys

$$
c\frac v\Delta e^{c/v}
\le e_{\rm turn}\le
C\frac v\Delta e^{C/v}.
$$

In particular, the constructed half-speed pulses have exponentially long but finite excursions. Their later motion after turning is not classified.

The proof has two new components. An exponentially weighted Fourier–Schur estimate gives \(g_n<24e^{-2n}\) for every \(n\ge5\), hence the entire later gap area is less than one fifth of the second gap's area. A corrected action \(\mathcal I_R\asymp A/(\sqrt3e)\) and an exact corrected radial speed then control the coupled dynamics across arbitrarily many gaps, without uniformly conditioned Floquet frames.

For a general outward state starting at radius \(R\), speed \(v\), and action \(I_0\), the new slab restriction is

$$
I_0\le C_H\left(\frac{v^2}{R}
+\frac{ve^{-cR}}{R^2}\right)
$$

if it reaches \(2R\). If \(I_0\ge C_*ve^{-cR}/R^2\), the action persists and forces a finite turn within distance \(C_H(v^2/I_0+v/R)\). The pulse proof additionally follows its smaller action to a logarithmic radius where radial-plus-transverse energy freezes, then bounds the remaining loss and turn.

This excludes the selected nonzero pulse family as an infinite-escape mechanism. It does not exclude every other outward state or prove global boundedness. The zero-loss endpoint is the exact free channel.

Derivation: [secular return](../work/anisotropic-secular-return.md).

## Continuation

The growing-energy point-count bound does not decide whether the point spectrum is empty, finite or unbounded. The decisive remaining alternatives are still injectivity of the physical radiation map on the exact matching kernel, or a nonzero vector in the joint kernel with exact reconstruction. The local bright-line inverse and global positive energy set cover specified source data, not that whole kernel.

The most concrete continuation is to complete the coupled SU(4) interface return while preserving its actual Gram and full child continua; obtain a global energy-resolved binary comparison; and control genuine normal return beyond the new occupied-region tube. The classical pulse result removes one proposed escaping family and redirects that branch toward other action regimes and post-turn dynamics. The penalty ladder supplies a sharper continuum diagnostic, while parent detection still requires a fixed-energy certificate.

## Record

All seventeen changed Markdown artifacts passed the scoped source check with no errors: local links and anchors, equation tags, display delimiters, math environments, whitespace and file integrity. The tracked diff check also passed. Final summary edits are checked separately with all other artifact hashes held fixed.

This batch contains new derivations and their status integration. The classical infinite-tail rational comparisons are recorded in their derivation. No unchanged coefficient certificate or archived trajectory computation was rerun. All delegated research for this batch has finished. These checks are not an independent mathematical review. The original assertion remains unresolved, and the exploration goal remains active. The AI forum was not used and there was no partner unit.
