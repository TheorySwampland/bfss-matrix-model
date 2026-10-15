# Batch 045: Recursive deformation and normal boundary flux

Date: 2026-10-16. Classification: **progress**. Owner resumed the exploration after the preceding requested pause. The root [ENTRY](../ENTRY.md) was reread in full. The assertion that exact positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. No new positive BFSS eigenvalue is constructed. The new mathematical deductions below await independent review.

## Fixed-rank deformation

The [balanced deformation induction](../work/fixed-rank-balanced-deformation-induction.md) closes the recursive construction at every fixed finite rank. It retains exactly the previously constructed SU(2), SU(3), and SU(4) coordinate maps. Every new map has bounded smooth corrections to ordinary dilation, exact restrictions to sufficiently narrow separated noncommuting block bases, and all finite normal-error and gauge-alignment jets. Its actual half-density pullback has a common closed sectorial form on the complete ungauged joint-charge domain, with bounded holomorphic individual charges and estimates uniform over arbitrary spectators.

The essential construction distinction is between widths used to build a cover and test-collar widths chosen after that cover is frozen. This avoids shrinking old supports and losing coverage. Exact coarsening of continued flags, intermediate-node radius bounds, and strict low-potential margins put the same previously blended child maps on their proven recursive plateaus. Every active branch then has the same base value, so derivatives of partition weights cancel. An ambient blend of unaligned direct normal products can be aligned once afterward; its nonlinear gauge error has the required inverse-radius bound.

The companion proofs are [simultaneous support](../work/simultaneous-cluster-support.md), [same-map SU(4) restriction](../work/su4-block-restriction.md), and [recursive jet calculus](../work/recursive-deformation-jet.md).

The forward [fixed-partition reduction](../work/fixed-rank-complement-schur.md), with its [fast vacuum](../work/fixed-partition-fast-vacuum.md) and [real vacuum reduction](../work/fixed-rank-vacuum-reduction.md), supplies a fixed real covariant fast projection preserving the full physical form domain. Its actual complex complement has a uniform energy-space inverse and Hilbert norm $O(R^{-1})$. Every child, its noncommuting curvature, all triangle terms, the complete orbit covector, and arbitrary spectators remain. The retained model is the full physical child tensor plus free center motion, with ordinary graded exchange of equal children. The direct product chart has a decaying Schur-form error $O(R^{-\beta_\theta})$ on its entire narrow relative cone. Transfer to the actual global map gives the same comparison on its padded low-potential base collars.

That last qualification is necessary. The [rank-five obstruction](../work/global-product-schur-obstruction.md) uses a $3+2$ configuration where one child's potential activates the parent coercive blend while the other fixed child retains a nontrivial balanced differential. Arbitrarily high physical momentum in the latter detects an order-one relative principal-form mismatch. This disproves a whole-cone retained-block comparison for the global blend; it does not assert that every exact Schur cancellation is impossible. The existing SU(4) claims already separate local product maps, low-potential global transfer, and coercive inverses, so no earlier theorem is retracted. A general-rank tensor-model inverse, localized parametrix, and essential-spectrum formula remain to be proved.

## Actual normal boundary

The [maximal-domain construction](../work/quartic-escape-maximal-domain.md) determines the deficiency indices of the **full inherited** quartic normal minimum in ordinary type $(10,10,10,0)$, negative canonical-conjugation sign and either half-return character:

$$
n_+(S)=n_-(S)=\infty.
$$

The actual Cartan escape cone has a twelve-dimensional compact unit orbit. Its 25 massive normal coordinates are scaled by $r^{-1/2}$, while all seven Hessian-flat spin-three coordinates remain at fixed compact scale. The full Clifford matrix is retained. A bounded quadratic evolution in $\log r$ controls the massive directions, including the negative kinetic block. A linear forcing of size $r^{1/2}c^2w$ must be incorporated into that transport; leaving it as a residual would produce a logarithmically divergent squared norm. Its scaled forcing is integrable, and its exact Weyl displacement preserves the necessary uniform seminorms.

The [equivariant tube](../work/quartic-escape-equivariant-tube.md) supplies nonzero initial data in the required sector: the actual high-angular polynomial has a nonzero transverse jet of degree four along the rank-two escape cone. The outgoing profile uses phase $2r^3/(3\sqrt{21})$ and radial slice norm proportional to $r^{-2}$. Thus both $u$ and $Ku$ are square integrable, with tails $O(R^{-1/2})$, and the exact boundary form is

$$
\langle u_v,S^*u_w\rangle-\langle S^*u_v,u_w\rangle
=-\frac{i}{\sqrt{21}}\langle v,w\rangle.
$$

Arbitrarily many independent compact spin-three profiles give a negative definite boundary space; the established antiunitary supplies the opposite deficiency sign. This proves failure of essential self-adjointness for the stated normal minimum. It does not question the specified self-adjoint BFSS Hamiltonian or select its limiting normal boundary condition.

The [compact-source consequence](../work/quartic-compact-source-defect.md) is quantitative. If the outgoing flux is $-i\mathfrak f$, then

$$
\|P_{\mathcal N_-}(S^*-i\eta)u\|^2
-\|P_{\mathcal N_+}(S^*+i\eta)u\|^2
=2\eta\mathfrak f.
$$

Truncating the differential source, rather than the outgoing packet in graph norm, gives a compact smooth source with a positive deficiency projection. The two explicit antiunitary-real parts contain a normalized source with both projections nonzero. Its graph-dense compact-trial Cayley disk has a strictly positive limiting radius. This excludes an essential-self-adjointness argument for uniqueness and shows a concrete limit of the local compact-trial certificate. It does not prove multiple actual BFSS limits, evaluate the old fixed source, or automatically apply to every selected carrier quotient. Physical matching can still select one generalized resolvent.

## Negative kinetic plane

The new [active spin-one calculation](../work/active-spin-one-quartic.md) retains the full periodic Green response and removed-charge correction. In mass-one coordinates it gives

$$
V_a=-\frac4{75}|a|^4,\qquad
V_{c^2a^2}=\frac4{35}
\left(3a^{\mathsf T}Q_ca-2\|c\|^2|a|^2\right)
\le-\frac4{175}\|c\|^2|a|^2.
$$

The mixed quadratic source itself vanishes; the coefficient comes from the direct quartic and the two pure-source Green cross terms. Time reflection excludes the odd mixed powers. The complete scalar plane $s=b=0$ is invariant, and its exact potential is

$$
p(c,a)=\frac92\|Q_{c,0}\|^2+V_{c^2a^2}-\frac4{75}|a|^4.
$$

Its radial $a$ derivative is strictly negative whenever $a\ne0$. Hence every nonzero critical point has $a=0$ and isotropic $Q_c$.

The [isotropic harmonic-cubic classification](../work/isotropic-harmonic-cubic.md) proves globally that every such real tensor is a rotated and rescaled $xyz$. One proof identifies the orthogonal complement of its slice image with a commuting Cartan plane; a second factors the cubic in a frame through its positive spherical maximum. There is exactly one nonzero cone orbit, with link $\mathrm{SO}(3)/T$. If $d$ denotes distance to this tetrahedral cone, then

$$
\frac2{75}\|c\|^2d^2\le\|Q_{c,0}\|^2\le4\|c\|^2d^2.
$$

The complete negative-plane critical cone has a nondegenerate normal Hessian with three positive and three negative directions. Compactness and homogeneity yield $|\nabla p(z)|\asymp |z|^2\operatorname{dist}(z,\mathcal Z)$ globally.

The root [negative-plane multiplier](../work/negative-kinetic-plane-gap.md) applies the energy-localized argument to $-K$. It proves full 45-variable graph gaps near both nonzero potential signs and every regular zero, with arbitrary momenta and the complete Clifford module. On the negative-potential cone, for $r=|(c,a)|$, $|(s,b)|\le\delta r$ and support at $r\ge R$,

$$
\|r^{-1}Du\|+\|ru\|
\le C(\delta+R^{-3})\|(K-\lambda)u\|.
$$

The critical tetrahedral cone and localization collars require separate estimates. The companion [positive-plane connection](../work/positive-plane-critical-zero.md) records that its corresponding critical set was already fully classified as the perpendicular tripod cone in batch 041; that established result was not recomputed.

## Comparable center

The [multicenter gap](../work/comparable-multicenter-gap.md) removes the individual full-orbit tube reach condition from the preceding orientation-uniform estimate. A [common slice](../work/comparable-common-slice.md) uses one globally injective tube around the perpendicular tripod orbit and attaches the entire other-mode fiber. A [finite cluster](../work/comparable-finite-cluster.md) handles all symmetry images, including centers whose finite isotropy grows. Strictly supported center clusters can be separated at zero cutoff cost; general tails retain their explicit derivative cost.

The resulting physical lower bound is $cR/\log(e+CM^2)$ for the stated four derivative or canonical-moment bounds and $M\le\epsilon R^{3/4}$. All 45 directions and inherited covariance remain. This resolves the geometric radius collapse, not unrestricted phase-space tails or the global real approximate-point spectrum.

## Exact superspin ray

The [even-charge projector](../work/even-charge-holomorphic-projector.md) gives a bounded holomorphic realization of each exact superspin selectable from the compact high-angular core. It forms globally bounded shifted charge pairs first and uses integer inverse powers only on a strictly positive finite ordinary envelope. Intermediate charge images are never assumed to remain in that envelope. Real-axis identities and holomorphic uniqueness give the actual reducing projection.

The [ray theorem](../work/distorted-superspin-threshold-ray.md) transfers this projector through the complete binary embedding. Real first-order charge defects decay in the full child form norm; bounded holomorphy gives decay at the chosen complex angle. Exact charge-resolvent identities transfer all even words and the Haar projection. The actual deformed child eigenspace has the admitted Clifford/rotation multiplicity, so every batch-044 threshold produces an essential ray in the same selected superspin and conjugation block.

The deformation can be the identity near the compact core on a uniform angle disk. Compact resolvent comparison and the exact Gaussian-test pole identity keep zero out of the ordinary-envelope spectrum without requiring a semiclassically shrinking angle. The compact frame and its coupling are fixed by both the deformed projector and its adjoint. Consequently, at $E=h^{-4/3}$,

$$
r_h=O(h^2),\qquad
\|(B_{h,\theta}-z)^{-1}\|\gtrsim h^{-2}
$$

in the stated circular and outgoing-wedge setting. A circular operator-norm majorant therefore requires an actual coupling $O(h^2)$.

The new [completed leakage floor](../work/completed-core-leakage-floor.md) proves that this actual frame instead has $\delta_h\asymp h^{4/3}$. Its leading selection operator $A_0$ and adjoint preserve the compact normal domain. Quotient symmetry implies that $W=A_0^*A_0$ commutes with the full normal expression on that domain. A zero selected variance would then produce a nonzero compactly supported normal eigenfunction, forbidden by the established fixed-support estimate; the same estimate gives a quantitative positive variance floor. The exact compressed Hamiltonian is $J_h^*P_hJ_h=a_h^2I+\Delta_h\Pi_E$, so an odd column's variance lies outside the entire completed frame. It cannot be absorbed into another core column. This yields the stated coupling lower bound and a circular norm-majorant ratio at least $ch^{-4/3}\to\infty$.

Source-specific pairings remain a possible alternative to that failed norm argument. The projector algebra extends to any fixed rank once its positive ordinary-envelope gap is supplied; the general-rank deformation theorem alone does not supply that gap or a channel spectral theorem.

## Physical threshold tail

The [filtered-tail estimate](../work/positive-threshold-filtered-tail.md) and [smooth energy elimination](../work/positive-threshold-smooth-energy-elimination.md) convert the finite physical-derivative four-power remainder into a global four-weight effective interaction after an exact smooth free-energy filter. The eliminated high-energy component gains $5/2$ weights; using that gain again in the interaction yields a five-weight quadratic correction. The filter is not a projection, and the argument uses its exact complementary inverse identities.

For the actual normalized interaction $W_z$, define $W_{z,L}=\chi_LW_z\chi_L$. The [tail-truncation theorem](../work/positive-threshold-tail-truncation.md) proves

$$
\|S(\bar z)^*(G_z-G_{z,L})S(z)\|
\le C_sL^{2s-4},\qquad 1<s<5/4,
$$

uniformly on the physical energy set through the positive threshold and all retained lower open channels. The high component is estimated through its actual equation, not assumed absent. The conjugate bra is retained in the inverse identity. A compact physical source can acquire a tail during complementary elimination; the theorem keeps that source and its normal-form transform, and adds back the unchanged complementary response.

This gives every tail-radius rate $L^{-2+\epsilon}$ in the stated range, without an endpoint rate or threshold continuation. The [next charge jet](../work/positive-threshold-next-charge-jet.md) excludes a four-fermion coefficient at normalized order $r^{-4}$, leaving its bosonic and two-fermion coefficient unevaluated. Neither result determines a meromorphic threshold germ.

## Contact source

The [contact source-control theorem](../work/contact-core-source-control.md) constructs actual finite forcing columns from the adjoint high lift. If $V_-$ denotes its interior field columns and $\chi$ is an invariant contact-volume bump, then

$$
G_\chi=V_-^*\chi V_->0,\qquad
\mathcal F_\chi=\chi V_-G_\chi^{-1},\qquad
e_{\mathcal F_\chi c}=c.
$$

A two-step unique-continuation argument proves positivity even at an interior pole: it first removes the pole inhomogeneity and then the field. The finite source row is therefore exactly controllable, but its conditioning is not uniform in energy and the manufactured columns need not have the earlier prepared local Cauchy data.

Complete compact-cutoff sources have a much smaller image: $e_{Pw}=M(0,P_Zw)$ has rank exactly $\dim Z$, and its conservative-kernel compression is zero. Disjoint contact sources can have an exactly cancelling finite row while retaining a high particular field. Thus source controllability does not remove the full-cutoff radiation cancellation.

## Original stationary observation

The [complete local observation](../work/stationary-original-higher-pair-observation.md) now starts with the original dark $T111$ coefficient family in ordinary type $(6,6,6,0)$ and negative conjugation sign. For one selected exact realization preserving its full reference coefficient, the physical $P004$ detector gives

$$
\langle v_h,\mathcal C_+u_h\rangle_{\rm fl}
=h^{13/3}d_h+O(h^{35/8}),\qquad d_h\ge d>0.
$$

The source includes all occupations and both reflected shape lobes. The speed and nonzero lobe widths are fixed before $h\to0$. This extends the preceding isolated preparation at the level of the original coefficient family; it does not identify every nonunique old exact correction or claim exact preservation of an arbitrary old full Cauchy pair.

The [full contact contraction](../work/stationary-full-contact-higher-pair-coefficient.md) evaluates the previously omitted same-phase components. The selected contribution $48$, the Cartan-zero source after two internal insertions, and the complete Cartan-one source after one insertion sum to

$$
48-8(6-2\sqrt6)+24(\sqrt6-2)=40\sqrt6-48>0.
$$

All have the same inverse-speed order. Their physical normalization, actual internal transport, and the one-product half limit on each force-separated lobe remain. The new finite algebra script records the exact full coefficient. The complete contact expansion has norm error $O(h^{11/8})$ before Cartan projection; the [matched continuation](../work/stationary-matched-contact-continuation.md) to a fixed handoff preserves that order for the whole source column.

The [backward detector](../work/stationary-full-backward-detector.md) and [competing-history geometry](../work/stationary-competing-history-geometry.md) control the other canonical relations. A reverse $P004$ ray does cross collinearity, so its whole degenerate contact ladder is retained. Its common incoming covector is separated from the original source, which removes that group without treating its internal mixing as small. The remaining source and history errors are $O(h^{9/2})$ or smaller. The dominant contact error becomes $h^3h^{11/8}=h^{35/8}$, leaving a margin of $1/24$ over the leading exponent.

The [connected realization](../work/stationary-connected-source-realization.md) supplies one actual inverse across the whole corridor, using a common escape for every retained occupation. A fifth-order forward jet has residual $O(h^6)$ and an exact Cauchy correction $O(h^{9/2})$. Exact normalization preserves the original coefficient extractor. Its remaining full-pair defect is $O(h^3)$ on the original source phase plus an unrestricted $O(h^{9/2})$ remainder; the complete backward detector pairs it only at $O(h^{9/2})$. Both physical Cauchy rows and every virtual fast component are retained.

This is still a local stationary theorem. Core-compatible homogeneous reachability, a positive global radiation Gram, and an eigenvalue or absence conclusion remain open. The complete compact cutoff of this exact field continues to have zero total radiation.

## Record and remaining direction

The new [spin-one symbolic script](../work/active-spin-one-quartic.py), executed with `uv`, and its [output](../work/active-spin-one-quartic.txt) record the full pure and mixed tensor contractions. The new [stationary coefficient script](../work/stationary_full_contact_higher_pair_coefficient.py) and its [output](../work/stationary_full_contact_higher_pair_coefficient_output.txt) record the complete integer and Clifford contraction. Unchanged coefficient certificates and old trajectories were not rerun. The global cubic classification and normal flux construction are analytic. No forum message was sent. Publication checks apply only to the changed research-unit artifacts and do not replace mathematical review.

The batch contains 38 changed artifacts: 34 Markdown files, two Python sources, and their two saved outputs. Local links and anchors, equation tags and display delimiters, mathematical environments, control characters, final newlines and whitespace passed the source checks. Both new Python sources passed AST parsing. Publication uses the exact checked paths in this research unit and preserves other parallel work.

The central task remains exact real-energy core matching: either construct a nonzero joint conservative/radiation kernel at unbounded energies, or prove enough absence at one fixed rank to refute the assertion. The new normal boundary result makes physical generalized-resolvent selection essential. Quantitative source response at real conservative centers, homogeneous core reach and global transmission of the local stationary family, threshold continuation, and general-rank channel Fredholm control remain distinct obligations. The exploration goal remains active.
