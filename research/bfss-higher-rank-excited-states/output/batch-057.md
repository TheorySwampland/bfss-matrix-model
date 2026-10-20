# Batch 057

Date: 2026-10-20. The unit entry was reread in full. The AI forum is closed and there is no partner unit. **The assertion remains unresolved:** this batch neither establishes an unbounded sequence of positive physical eigenvalues nor proves bounded positive point spectrum at any required rank. The new deductions await independent review.

## Nonthreshold penalty scale

For the compact-resolvent form

$$
\mathfrak a_{\delta,e}[u]
=\|(H-e)u\|^2+\delta\|\rho u\|^2,
\qquad \rho=\langle X\rangle,
$$

fix a positive energy outside the cluster threshold set, and let $d$ be its actual parent multiplicity. At ranks three and four, every fixed $k\ge1$ now satisfies

$$
c_e\sqrt\delta\le\lambda_{d+k}(\delta,e)
\le C_{e,k}\sqrt\delta.
$$

The lower bound comes directly from the actual strict reduced current. Its controlled position growth and the virial identity imply
$\|(H-e)u\|\|\rho u\|\ge c_e$ on the reduced space. Optimizing the two terms in the penalty gives the square-root scale.

For the upper bound, actual physical singleton packets have form residual $O(R^{-1})$ and radius $O(R)$. Applying $(1+e)(H+1)^{-1}$ converts them into operator-domain packets with the same residual order. The bounded commutator of a physical supercharge with $\rho$ preserves their position moment. Disjoint input shells and a near-identity Gram matrix give any fixed finite trial dimension, even though the smoothed outputs have tails. Choosing $R=\delta^{-1/4}$ proves the upper bound. This construction works at every fixed rank on the unrestricted physical space and needs no positive child state.

At rank three the known parent moments additionally give

$$
\lambda_j(\delta,e)=\delta\mu_j+O_e(\delta^{3/2}),
\quad j\le d,\qquad
\|\Pi_\delta-P_e\|=O_e(\sqrt\delta),
$$

where $\mu_j$ are the eigenvalues of $P_e\rho^2P_e$. That parent expansion is not asserted at rank four.

At an actual positive child threshold $\tau$, radial traveling packets through the accepted dressed column give the uniform upper crossover

$$
\lambda_m(\delta,\tau+\kappa)
\le C_{\tau,m,\kappa_0}
\bigl(\delta^{2/3}+\sqrt{\kappa\delta}\bigr),
\qquad 0\le\kappa\le\kappa_0.
$$

This is an upper crossover, without a matching lower bound uniform in $\kappa$. The positive-child dressing cannot simply be substituted at $\tau=0$. Neither the unknown parent multiplicity nor a numerical lower certificate is evaluated.

Derivation: [nonthreshold penalty scale](../work/point-penalty-nonthreshold-scale.md).

## Complete finite gap passage

The exact symmetric-child equations now admit traversal of one entire frozen Lamé gap and stable intervals on both sides. For every sufficiently small $\sigma>0$, there is a nonzero exact fixed-energy trajectory with

$$
s_L=2\sigma,\qquad s_R=\sigma,\qquad
0<J_L\le C\sigma^2,\qquad
0<J_R\le Ce^{-c/\sigma}J_L.
$$

The child phase can be prescribed at the interior shooting section. A fixed central hyperbolic interval supplies attenuation exponential in $1/\sigma$. Its exponent exceeds the crude growth cost across sufficiently thin, fixed edge strips. On the stable intervals, a positive Floquet metric evaluated at the actual evolving child gives bounded action distortion. A two-parameter rectangle argument selects both endpoint speeds exactly.

The theorem retains radial and child feedback throughout. Its half-speed loss is measured across the whole corridor, not localized to the gap. The constants depend on the selected gap. A finite symplectic transfer matrix along each realized orbit records the contracting direction; it is not the derivative of the nonlinear return map.

The outgoing action and phase still need to match the next gap's selected incoming set. Separate existence at each gap does not provide this compatibility or uniform control at growing gap index. Neither an infinite logarithmic escape orbit nor its exclusion follows.

Derivation: [actual band-edge transfer](../work/anisotropic-band-edge-transfer.md).

## Confined scalar family

The equal-energy zero-charge $sa$ family has an exhaustive scalar classification. Each central-quartic factor moves in a fixed plane or line. An oriented shear plane has a physical rotation-moment norm $\chi\in[0,2]$ per unit planar angular momentum. With angular momenta normalized by their circular maximum at the common energy,

$$
\lambda_a=\rho\chi\lambda_s,\qquad
\rho=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.
$$

This includes radial pairs, nonradial commuting shear with a radial spin-one factor, and noncommuting shear whose charge is canceled by the oriented spin-one plane. The invariant $\chi$ does not determine the entire shear polarization.

At the old reflection-preserving circular polarization, $\chi=1/\rho$, there is an exact homologous family of eccentric rosettes. For radial asymmetry at most $10^{-4}$, the old rational cone certificate retains a positive margin under the actual radial and angular modulation. It gives a physical transverse growing cone with rate at least $2609/12800$ in normalized shear time, uniformly over phases and positive energies. No new interval validation is needed.

The previously omitted commuting-shear circle was also tested in the full fourteen-dimensional spin-three system and a full ten-dimensional perpendicular copy. New finite-time growth in both blocks is recorded with its script and output. These diagnostics are not asymptotic exponents or interval certificates. A separate new fixed-line scalar probe is inconclusive. Larger eccentricities, arbitrary polarization and the complete quantum normal spectrum remain open.

Derivation and computation: [confined family classification](../work/spectator-confined-family-classification.md).

## Nonlinear axial alternative

The axial family lies in an exact three-coordinate fixed-axis scalar factor. The complementary 42 configuration coordinates enter only at quadratic or higher order. Within the factor, exponential transport in the selected pair removes every unequal hyperbolic monomial through any fixed finite degree, without solving the unknown spectator cocycle.

For each fixed $N\ge3$, this gives factor radius
$\rho_N=\epsilon_Nh^{1/(2N)}$ and a full-operator minimal-domain estimate of the form

$$
\frac{ch}{\log(1/h)}\|\chi_{F,N}u\|^2
\le C_N\|P_{h,\varepsilon}u\|\|u\|
+C_Nh\|\Gamma_{F,N}u\|^2
+C_N\left(\frac{\sqrt h}{\log(1/h)}
+\frac h{\rho_N}+h^2\right)\mathfrak W(u)\|u\|
+o_N(h/\log(1/h))\|u\|^2,
$$

where $\mathfrak W(u)=\||W|^2u\|+\||W|^3u\|$. There is no spectator momentum assumption in this fixed-coordinate statement. Positive factor mass, negligible factor collar and $\mathfrak W(u)\le d_N\sqrt h\|u\|$ with sufficiently small $d_N$ imply the logarithmic residual floor.

A new exact contraction gives a mixed coefficient $36\mu/(5\sqrt2)$ coupling the selected pair to an unclassified magnetic-weight-one cubic spectator. Its derivative does not carry the extra small factor that would improve this moment threshold.

The fixed-axis result does not yet enlarge the physical rotation-saturated tube. A normalized average over axes is bounded and detects the desired mass, but axes near any point on the torus also contribute an artificial cutoff collar of order one. Its $O(h)$ commutator cost exceeds the desired $h/\log(1/h)$ positive term. A shared orientation construction or an actual cancellation is still needed. The existing saturated $h^{1/4}$ theorem remains the established result.

Derivation: [nonlinear axial extension](../work/spectator-hyperbolic-nonlinear-extension.md).

## Fixed-rank geometric flow

The simultaneous fixed-map support compatibility was already completed in batch 045, including the rank-five $4+1$ slow blend with a noncommuting terminal block. Its later listing as an unresolved obligation was stale. The status now points to the existing construction and distinguishes the genuinely new flow result.

For every fixed finite rank, the actual balanced vector field has a complete flow preserving the full ungauged joint charge graph, and the Hamiltonian has resolvent $C^2$ regularity under its generator. The proof extends the Euler derivative estimates and retains an exact acceleration gauge identity on the ungauged graph.

Exact Gaussian Euler cancellation then makes the difference between the parent generator applied to a cut embedding and the embedded product generator bounded from the full channel form graph into the physical Hilbert space. The comparison composes through the rank-four energy filter in the rank-five $4+1$ channel, including the nested $211$ child and all unrestricted free center variables.

This establishes the actual flow and generator comparison. It does not supply the positive rank-five current, complete-band child product estimate, or higher-rank parent moments.

Derivation: [refinement flow compatibility](../work/su5-refinement-flow-compatibility.md).

## Inherited threshold reference

An actual bounded positive recursive penalty is now defined on the physical SU(4) space. It shifts the entire finite positive SU(2) point band below a fixed ceiling, retaining its full multiplicity. The ground projection is left intact because its free centers already supply the required positive-total-energy current.

The complete reference models are

$$
h_3+T_9,\qquad
h_2\widehat\otimes1+1\widehat\otimes h_2+T_9,
\qquad h_2+T_{18},\qquad T_{27},
$$

where $h_2$ and $h_3$ are the actual modified children. A common squared physical partition gives the corresponding parent penalty. On refinement collars, the nested and direct descriptions carry exactly the same surviving compact-pair penalty. The comparison has form-graph tail $O(R^{-3/2})$; differentiating the actual coefficient formulas gives a sufficient first-current tail $O(R^{-1/2})$. Deep child operators and complete opposite continua remain present.

A new full compact-current averaging argument avoids requiring auxiliary eigenvectors in the generator domain. For compact $K$,

$$
\frac1T\int_0^T e^{ith}Ke^{-ith}\,dt
\longrightarrow \sum_\lambda P_\lambda KP_\lambda
$$

in operator norm. The virial identity identifies its diagonal point blocks, and a finite triangular correction supplies a current bounded below by $2h(1-P_{\rm pp})$ up to an arbitrarily small error. This gives strict positivity on every complete reference product after the actual child reference is fixed.

The physical reference LAP is still open. The $31$ perturbation need not commute with its original child Hamiltonian, so a separated spectral-support identity from the simpler rank-three reference cannot be reused. The next step is a common current filtered by the physical reference itself, with compatible child reference factors, domain control and Dini regularity for all persistent terms. The model positivity and compact interface comparison do not by themselves supply that realization.

Derivation: [inherited reference](../work/su4-inherited-threshold-reference.md) and [physical penalty comparison](../work/su4-inherited-penalty-comparison.md).

## Optical-first threshold kernel

A conditional kernel theorem now uses the actual five-half-power binary source without requiring a stronger normal jet. It first improves an opening coordinate from weight $-9/8$ to $-3/8$, while its kinetic source has weight $7/4$. Cutoff integration by parts then gives finite kinetic energy and a real extended kinetic pairing before the coordinate is in $L^2$.

The exact reflected Gram identity makes the complete bordered optical pairing legitimate at that stage. The regular source has weight $17/8$. If the same physical reference has a boundary bound at weight $3/4$ and the stated source-specific radiation-free division property, optical vanishing puts its response in the unweighted charge domain. The reflected opening equation then has source weight $17/8>2$, which completes the $L^2$ reconstruction.

The resulting return kernel is isomorphic to the true physical eigenspace. The converse needs no preliminary parent position moment. Finite reference columns need only the displayed finite weight; they are not assigned arbitrary decay.

The regular reference, its subunit-weight boundary estimate and its source-division property remain physical SU(4) requirements. A free threshold example has a real optical pairing and source weight arbitrarily close to two, yet a non-square-integrable inverse. Thus the complete product estimate with weight above one and optical vanishing do not imply the missing division theorem. Threshold parent point removal also remains separate.

Derivation: [optical-first kernel](../work/threshold-optical-first-kernel.md).

## Captured binary cap

The actual outgoing cap now has a nonzero incoming observation after an exact projection onto a growing family of completed captured packets. The family is prepared in a fixed outgoing phase box, independently of the cap vector. A spectral threshold of its exact Gram operator gives a uniform lower norm bound without differentiating the sharp projection or paying for its growing rank.

The backward estimate is uniform over that family. Only the two actual second-order departures from the occupied long-pair group contribute at leading order. Each has a transverse crossing even when their event times coincide. A positive-current source trace retains the complete emitted field and gives $O(h^{3/2})$. Pairing it with the unchanged $O(h^3)$ incoming preparation discrepancy yields the required uniform complementary observation.

For the resulting channel-packet projection $\mathsf P_h$,

$$
\|\mathsf P_h(\gamma_h-\beta_h)\|\le Ch^5,
\qquad
\|\mathsf P_h\beta_h\|\ge ch^{14/3}.
$$

The exact bounded optical identity therefore gives

$$
\operatorname{Im}[g_h,\mathfrak A_h\mathsf P_h\beta_h]
\ge(1-Ch^{1/3})h^{-1}\|\mathsf P_h\beta_h\|^2
\ge ch^{25/3}.
$$

This component is also identified with the finite-time physical cap projected onto the local prepared family, with error $O(h^{11/2})$ in channel norm. It is a component of the original cap, not a replacement by the incoming adjoint source.

The full product still contains the signed pairing of the uncaptured components. The proof does not show that it is small or nonnegative. Moreover, $\mathsf P_h$ generally mixes energies, so this is an energy-integrated graph-dual observation. It does not determine the original product at a prescribed energy or prove radiation injectivity on the full exact matching kernel.

Derivation: [cap-specific transfer](../work/binary-cap-specific-transfer.md).

## Continuation

The original goal still requires an unbounded sequence of exact positive physical eigenstates at every fixed rank, or a boundedness theorem for the entire positive point spectrum at one required rank. The new penalty laws distinguish continuum scales from possible parent branches, but neither calculate a nonzero parent multiplicity nor supply an absence certificate.

The main analytical opportunities are now more specific. The higher-rank reference route has compatible recursive penalties and strict product currents; it needs the common physical realization with noncommuting reference factors and the resulting coupled return. The normal-operator route has a wider fixed-axis alternative and a complete scalar charge classification; it needs a shared quantum construction or the full transverse transport of the remaining polarizations. The classical route has actual complete finite-gap passages; it needs a connection between successive admissible phase and action sets with growing-gap control.

The binary route now needs a bound on the uncaptured signed interference that preserves the captured positive contribution, followed by the still stronger prescribed-energy and complete-kernel requirements. The exact radiation map on the complete physical matching kernel remains a central target. A packet-integrated observation, a local hyperbolic obstruction, a finite classical passage and a small auxiliary eigenvalue each concern a different limit. None is substituted for a positive normalizable eigenstate or a proof of its absence.

## Record and validation

The nine new research notes, two new probe scripts with their completed outputs, this report and the updated status form the checkpoint. The new computations are finite-time diagnostics with reproducible source and explicit limitations. No unchanged coefficient calculation, earlier trajectory or accepted interval certificate was rerun.

All fifteen changed artifacts passed the scoped publication checks: eleven Markdown documents, two Python sources and two saved outputs. The checks cover local links and anchors, mathematical delimiters and equation structure, whitespace and text integrity, and Python syntax. One trailing-space correction and the final summary edits were checked separately while the other artifact hashes were held fixed. The staged diff whitespace check also passed. These checks do not replace independent mathematical review. The original assertion remains unresolved and the exploration goal remains active.
