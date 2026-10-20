# Research batch 065

Date: 2026-10-20.

The assertion that the positive point spectrum is unbounded at every fixed rank \(N\ge3\) remains unresolved. This batch continues from [batch 064](batch-064.md). The new deductions below await independent review.

## Ordinary-type finite certificate

The finite-time point-exclusion observation now splits into ordinary Spin(9) multiplicity blocks. The ordinary rotation projector preserves every centered spatial ball, so the actual finite-wave comparison survives the projection. For a source multiplicity dimension \(D_\lambda\), the compact-domain error has \(D_\lambda\) in place of the full physical dimension, and its positive correlation satisfies

$$
\kappa^2n_\lambda(I)\le w_{\lambda,T}\le U_\lambda .
$$

Here \(n_\lambda\) counts ordinary copies, without their representation dimension. A certified upper enclosure gives \(n_\lambda\le\lfloor U_\lambda/\kappa^2\rfloor\). The actual supported-domain operator need not preserve supersymmetry; only the infinite-volume exact eigenspaces are assigned complete Clifford multiplets.

For exact superspin \(\sigma\), set \(\sigma^+=\sigma+(2,0,0,0)\). Only finitely many \(\sigma\) can occur below the chosen ceiling: \(\sigma^+\) must belong to the finite source representation. The exact ordinary-to-superspin count transfer is triangular:

$$
n_{\sigma^+}(I)
=m_\sigma(I)
+\sum_{\tau_1>\sigma_1}c_{\sigma^+,\tau}m_\tau(I).
$$

The diagonal coefficient is one because the first-coordinate maximal face of \(44\) is the single weight \(2e_1\); \(84\) and \(128\) have strictly smaller first-coordinate maxima. Thus exact counts on these ordinary rows determine all superspin counts by descending substitution. Upper counts give nonnegative integer constraints, and exclude all supermultiplets precisely when every candidate column violates at least one row bound. In particular, \(U_{\sigma^+}<\kappa^2\) for every candidate suffices.

The source kinetic cutoff itself gives an explicit finite label ceiling, without applying an exact superspin projector to a compactly supported vector. The unseparated observation also improves to the absence condition \(\mathcal W_T<256\kappa^2\), since any actual positive eigenspace has dimension at least 256.

No numerical observation, detection-time bound, or excluded high-energy family is supplied.

Derivation: [ordinary-type point certificate](../work/ordinary-type-point-certificate.md).

## Actual Gaussian residual and angular leakage

The physical SU(3) seed of ordinary type \((8,8,8,0)\), together with its Yukawa image, now has an exact full residual matrix. New fourth moments are

$$
\langle V^2\rangle=\frac{52326}{\omega^4},
\qquad
\langle B^4\rangle=\frac{254880}{\omega^2}.
$$

Finite Clifford-blade arithmetic evaluates the fermionic contractions without expanding the full Fock fiber. The residual uses \(\langle Hv_i,Hv_j\rangle\), including all components outside the two-state span.

The explicit rational trial \((1-B/19)f_{7/2}\), after normalization, has residual-moment product approximately \(103.39372831\). A new exploratory optimization improves it to approximately \(103.36242242\); this is not a certified global minimum or an existence witness. Every common-width trial in the family has product at least \(162/\sqrt{35}\), so varying its width and coefficients cannot give a subcritical sequence.

More strongly, the complete two-angular-channel space with arbitrary radial profiles contains no true eigenvector at any energy. Its exact leakage is

$$
\|(1-\Pi_{\rm ang})Hu\|^2
=\int_0^\infty
\left[
\frac{15}{71188}r^8(|R_0|^2+|R_1|^2)
+\frac{589}{37}r^2|R_1|^2
\right]r^{71}\,dr .
$$

The potential and Yukawa leakage components are mutually orthogonal, and both coefficients are strictly positive. This excludes the entire radial ansatz, including its full rotational orbit, as an exact embedded-eigenstate construction. States in additional angular channels remain possible.

A separate physical polynomial construction produces 256 charge-generated columns whose full Gram and residual matrices reduce to four scalar Hamiltonian moments. A successful interval residual certificate for one even column would force all 256 projected columns to be nonzero and orthogonal. The finite trial span itself is not normalized-Clifford invariant. The required higher BFSS moments and independent background constant remain unevaluated.

Derivation and new calculation: [Gaussian residual moment](../work/gaussian-residual-moment.md), [program](../work/gaussian_residual_moment.py), [result](../work/gaussian-residual-moment.json), and [polynomial multiplet](../work/point-penalty-polynomial-multiplet.md).

## Finite damping reference

An explicit finite family of compact physical kinetic modes now removes the core term from a threshold reference estimate without locating parent atoms. Starting from an independently quantified exterior estimate

$$
U\le C_{\rm ext}\bigl(F_0+\|\chi u\|\bigr),
$$

the local BFSS coefficient bound gives \(\|\nabla(\chi u)\|\le LU+F_0\). A kinetic cutoff with \(C_{\rm ext}L/\sqrt\Lambda<1\) yields

$$
U\le aF_0+b\|B^*u\|,
$$

with explicitly selected compact columns \(B\). Adding \(-i\kappa BB^*\) to the shifted reference and taking its imaginary part gives a numerical weighted inverse bound. The chosen coefficient \(\kappa=b/(aC_B)\) minimizes this bound.

The perturbation is removed through an exact bounded return identity. Its reflected source algebra must use the adjoint dissipative reference, and form-source bounds still require the stated negative-energy coercive step. The original physical Hamiltonian remains self-adjoint.

The remaining unrestricted numerical input is an exterior constant controlled by actual child continuous-source concentration, together with complete threshold eigenspace and gap data. A high ordinary sector replaces this continuous-child step with discrete child spectral computation. No return matrix or physical absence certificate is evaluated.

Derivation: [finite damping reference construction](../work/finite-damping-reference-construction.md).

## Relative charge-current reduction

The actual homogeneous first current now gives Lipschitz spectral-multiplier orbits on the energy space and its dual. The filtered Hamiltonian current has the exact form

$$
N=2Hg(H)^2+q_1\mathfrak r_g+\mathfrak r_gq_1 .
$$

Its relative Dini condition therefore reduces to the corresponding modulus for the charge remainder \(\mathfrak r_g\). No conversion of each extracted charge pair into a model Hamiltonian current is needed.

A separated model-energy insertion is also proved at every fixed rank. The high-model-energy part of an actual extraction has an internal-node tail \(O(R^{-1})\) in the complete charge graph, uniformly after tensoring unrestricted nonnegative spectators. Ordinary shape sources use the exact Hamiltonian anticommutator and transfer derivatives of the row mismatch to test vectors.

On an exact product, an internally localized charge primitive has a polynomial relative commutator bound with all complete spectators retained. A power-tail approximation consequently gives a positive relative Hölder exponent. The generator filter must equal one on the current filter support; a two-level product example shows that using the same nonconstant filter can destroy relative norm continuity.

The actual unfiltered charge remainder now has a finite tree expansion into primitive internal currents with all intermediate charge and ground-projection factors retained. A compact ground-annihilating cutoff approximates each primitive in the homogeneous norm with a positive power rate. Lifting these approximations through the exact tree preserves that rate and leaves every spectator identity untouched. This avoids truncating a persistent child current in the total parent radius.

Actual upper-band ordinary derivatives now satisfy \(\|\nabla^k\eta_Rf(H)\|\le C R^{k/2}\), \(k=1,2,3\). Spectator ground leakage is \(O(R^{-1})\), including one homogeneous endpoint; a second endpoint is controlled when the spectator charge remains on its ground side. For normalized overlap \(U\) and leakage \(D\), the exact identity

$$
U^*dU-d=U^*[d,U]-D^*D\,d
$$

makes the principal coefficient defect quadratic but leaves a linear connection. The remaining physical step is to bound \(Dd\theta W_L\) and \(U^*[d,U]\theta W_L\) polynomially in the primitive cutoff, uniformly in the outer annulus, with every intermediate ground term retained. A pure phase already shows why normalization cannot bound this connection. The proved product statement and ordinary bounded transport do not supply these image bounds, so no zero-uniform LAP follows.

Derivation: [charge regularity reduction](../work/fixed-rank-charge-regularity-reduction.md), [primitive product orbit](../work/fixed-rank-primitive-product-orbit.md), [primitive current tree](../work/fixed-rank-primitive-current-tree.md), and [primitive image transport](../work/fixed-rank-primitive-image-transport.md).

## Coupled interface Fredholm family

The actual rank-four complete-child coupled principal now retains its full angular connection and massive feedback. Writing \(D=\nabla\theta\cdot\nabla+\Delta\theta/2\), its exact massive Schur term factors as

$$
v-DR_m(z)D^*=wC(z)w,
\qquad
C(z)=w^{-2}v-(w^{-1}D)R_m(z)(w^{-1}D)^* .
$$

The bounded coefficient \(C(z)\) permits the source equation \(1+B(z)C(z)\). The actual Born comparison with the solved free matrix makes this equation Fredholm of index zero through the fine opening, for the original fixed narrow angle. A fixed full-radius core changes only the compact norm-continuous correction.

Optical cancellation gives a common finite selected kernel on the two physical boundary sides. A symmetric linearization and smooth compact source tests supply an exact reflected finite border. It has compact physical columns and zero finite diagonal, and is not identified with a physical eigenprojection.

The bordered inverse maps one-weight coarse form sources and unweighted massive sources into the critical coarse response and the unweighted massive form domain. Its massive compression is bounded; where the finite obstruction vanishes, it differs compactly and norm continuously from the solved comparator. At the exact fine opening, a matrix Hardy estimate also preserves a small positive source weight.

The original transformed source discrepancy, including its unmatched order-two amplitude, is now compact in this mixed coarse/massive space. Its adjoint gives a positive source weight below \(1/2\), and the exact cross-Gram source matrix has an explicit bounded inverse for its noncompact principal part. Every finite border and the genuine full-fast source metric remain present. A stronger aggregate amplitude cancellation is restricted to the original complete physical fine atlas.

An actual asymmetric pole-subtracted SU(3) inverse is also proved: source exponent \(\sigma>2-a\) allows output exponent \(1/2<a<1\), including positive child thresholds and the charge-form realization. It improves the actual Born difference by any source weight \(0<\varepsilon<1/4\). The opening kernel then has \(\varepsilon\) extra source weight and its coarse response improves from weight \(-1\) to \(-1+\varepsilon'\).

These gains pass the weight-one endpoint needed by a prospective optical-first argument. The complete reflected coherent return, with every original amplitude slot treated exactly, is still needed to identify the selected kernel with an \(L^2\) physical eigenvector. Compactness and optical zero alone are not used for that identification.

Derivation: [coupled interface Fredholm family](../work/su4-coupled-interface-fredholm.md), [mixed source discrepancy](../work/su4-mixed-source-discrepancy.md), [asymmetric child inverse](../work/su3-asymmetric-threshold-resolvent.md), and [conic kernel weight](../work/su4-conic-kernel-weight.md).

## Complete binary observation and exterior response

Four independent physical triangle inputs now include both short- and long-fermion placements in each Cartan color. New exact full-static contractions give the observation block

$$
s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
0&0\\
2&4/3\\
-2\sqrt5/3&0
\end{pmatrix}
$$

per color. The first and third rows are invertible. Four new selective Clifford/Fock scripts and their successful run records preserve every Cartan generator and mixed Gauss term.

The complete geometric contribution changes the third and fourth entries of the first column to \(2+g\) and \(-2\sqrt5/3-\sqrt5g\), where \(g\) is one unevaluated scalar. The harmonic detector annihilating every neutral vector fermion pair gives equal coefficients on both inputs. Consequently the known geometry-independent observation has the exact two-dimensional kernel spanned by \(RC-CL\) and \(RE-EL\). The remaining normalized difference is observed with coefficient \((2+3g)s^{-7/2}/\sqrt3\). The displayed full block has rank four precisely when \(g\ne-2/3\); this is not yet a full matching-kernel statement.

A fifth new contraction evaluates the six fixed-variable transverse center derivatives entering the remaining geometry. They are nonzero and satisfy the exact relation \(\partial_cV=ir\,\partial_\xi H_{\rm mixed}\) on the selected cubic transition. This rules out a planarity shortcut for that derivative, while the long-pair connection, frame derivatives, direct quintic, geometric bracket and slow-Moyal combination still have to be assembled to determine \(g\).

The restored actual ordinary sector also supplies a complete-window child bound uniform in the scaled energy ceiling, time, multiplicity and level spacing. Every fixed position moment, one momentum and one child charge are bounded. An operator-norm Agmon argument strengthens the distant child cutoff to \(Ce^{-cR^{3/2}/h}\).

These bounds remove the growing-window loss from the actual exterior Schur problem. On a sufficiently large fixed scaled exterior,

$$
\|V_{h,z}\|_{X_{h,q}\to Y_{h,q+5/2}}
+\|\partial_z^jV_{h,z}\|_{X_{h,q}\to Y_{h,q+5/2}}
\le C_jh^2
$$

for each prescribed derivative order. The proof retains the thin first Dirichlet boundary layer, full high-child complement and global nonlocal complementary inverse. The all-threshold free inverse costs \(h^{-2}\); its product with the interaction has norm \(O(R_0^{-1/2})\). This gives a quantitative full physical Dirichlet exterior inverse, including the independently forced complementary source. It does not control the core matching inverse or impose a positive normal root on the full response.

A separate exact future Cook identity gives the unchanged original source and its completed bright detector the positive-time correlation bound

$$
|\langle e^{-itH_h/h}\xi_h,s_h\rangle|
\le Ch^5/(1+t).
$$

The positive long-time half of a fixed-\(Ch\) filter is therefore \(O(h^5)\), and the corresponding one-sided resolvent tail is \(O(h^4[1+\log_+(h/\eta)])\). The negative-time half and the finite middle interval remain. Finite exact time shifts of this detector only multiply its spectral row by one scalar exponential polynomial; they do not separate different source histories at one energy.

Thus prescribed-energy radiation still needs the actual core-return estimate. The new exterior inverse, one-sided decay and static rank calculation address distinct parts of that problem.

For a completed terminal birth, the actual squared core norm is integrable with bound \(Ch^2R_t^{-1}\mathfrak n_t(b)^2\). The prepared-state difference remains independent of this estimate. An exact mixed Heisenberg position identity isolates the additional bound needed for the proposed weighted backward Cook argument; its physical side is still unproved.

Derivation: [four-column radiation](../work/binary-four-column-radiation.md), [static coefficient and run record](../work/late-triangle-four-source-static-block.md), [fixed-variable geometric derivative](../work/late-triangle-geometric-derivative.md), [uniform child moment](../work/binary-uniform-child-moment.md), [scaled exterior interaction](../work/binary-scaled-exterior-interaction.md), [one-sided channel response](../work/binary-one-sided-channel-response.md), and [terminal backroll gap](../work/binary-terminal-backroll-gap.md).

## Actual repeated thin return

The exact tetrahedral spin-three pair now has a positive Floquet action evaluated at the actual occupied radial state. Its derivative satisfies \(|\dot I|\le CI^2\), so initial size \(r\) remains comparable to \(r\) for time \(cr^{-2}\). Positive spin-three crossings have uniformly bounded time gaps and speed comparable to \(r\). Full-system trajectories with nonzero perpendicular data can shadow these flights for logarithmic times, with a sufficient initial width \(O(re^{-LT})\); this is a shrinking family.

A separate finite-time construction gives a smooth perpendicular quadratic form of inertia \((18+,42-)\). Along the actual full scalar flow in the certified normal and occupied neighborhood,

$$
\dot q\ge2\sigma\Omega q+\frac3{16}|\zeta|^2 .
$$

Its positive cone is strictly forward invariant. An occupied invariant cutoff controls energy and polarization drift for time \(cr^{-2}\), without requiring phase synchronization with one occupied orbit. A nonzero selected outgoing component must leave the normal tube within a time bounded by \(C\log(r/|\zeta_0|)\).

Along the actual tetrahedral reference, the perpendicular block of each Poincaré derivative equals its variational transfer. The product through many crossings preserves the positive cone and expands it exponentially. Thus selected outgoing directions cannot turn into selected incoming directions while the entire intervening path stays in the certified neighborhood. The central repeated-return family lies at \(\zeta=0\) and is compatible with this conclusion.

No conclusion is drawn about paths that leave the neighborhood and later return from the full exterior.

Derivation: [thin channel action](../work/spectator-thin-channel-action.md) and [selected return cone](../work/spectator-selected-return-cone.md).

## Quantum logarithmic return loss

The actual full-fiber first positive spin-three return now has one compatible section observable constructed from its Dirichlet-to-Neumann flux metric. The weighted Green identity transfers the interior logarithmic commutator to that same observable at both endpoints. Smooth complementary cutoffs give an exact linear loss in squared flux norm.

For the retained branch \(M=EUE\), with \(r=\epsilon h^{1/6}\) and \(L\asymp\log(1/h)\),

$$
\sum_{j<N}\|M^ja\|^2\le CL\|a\|^2,
\qquad
\|M^{\lceil CL\rceil}\|\le\frac34,
\qquad
\|(I-M)^{-1}\|\le CL .
$$

Only the one-step actual propagation calculus is iterated. The full quartic phase and Clifford fiber remain present. The theorem assumes every input-retained flight lies in the enlarged positivity tube, not merely that its endpoints survive.

The defect records normal, crossing-velocity, occupied, and return-branch cutoffs separately. For actual stationary data, the matching equation is

$$
a=Ma+G_{\rm ret}P_{h,\zeta}u+d_{\rm other}.
$$

Discarded input feeding retained output remains in \(d_{\rm other}\). The resulting \(h/L\) residual alternative applies to the retained Poisson component only when this incoming term is independently controlled. It is not a global normal-spectrum exclusion.

A separate face calculation identifies the directed selected outgoing/incoming flux with its actual nonnegative logarithmic weights. The commuting complementary boundary is bounded by

$$
\frac{Ch}{L}
\left\langle\Gamma_{\rm rest}u,
\log(1+N_{\rm sel})\Gamma_{\rm rest}u\right\rangle .
$$

The full operator errors remain explicit. Under additional small selected-face hypotheses and bounded selected occupation, this strengthens the complementary collar-mass alternative. It does not bound \(d_{\rm other}\) for an arbitrary full state.

Derivation: [logarithmic return leakage](../work/spectator-logarithmic-return-leakage.md), [return flux balance](../work/spectator-return-flux-balance.md), and [selected boundary flux](../work/spectator-selected-boundary-flux.md).

## Critical strip and survivor volume

The high-gap classical construction now retains a narrow positive-width interval of Weber gains. Around normalized speed \(c=1/8\) and action \(j=e^{4\pi}-1\), every initial point in the chosen strip, for every original child phase, completes the actual gap and stable flight and returns its scalar coordinates strictly inside the next fixed box. Its outgoing transverse phase is not yet known to enter the next strip.

A one-phase cone criterion would close this last step. It requires a positive weighted derivative of the centered actual transverse return, together with controlled scalar and child-angle derivatives, including hitting-time and source/target-center derivatives. Under that explicit hypothesis, nested compact intervals at one fixed starting section give an actual nonzero infinite survivor. The required derivative estimate remains unproved.

Exact symplectic section volume gives an independent restriction. A critical box has volume comparable to \(\mathcal S_n^4\); since \(\mathcal S_{n+1}/\mathcal S_n\to e^{-2\pi}\), the relative volume surviving through \(N\) further boxes is at most \(Ce^{-8\pi N}\). The normalized return determinant grows like \(e^{8\pi}\), but this does not identify the needed angular derivative.

More generally, the terminal energy envelope proves that every bounded-child escaping-end set has zero Liouville section measure, including nonsymmetric child motion. Its distant target volume is \(O(e^{-4cR}/R^5)\). A zero-measure survivor can still be nonempty; neither this volume theorem nor scalar-strip invariance settles infinite escape.

Derivation: [critical gain strip](../work/anisotropic-critical-strip-covering.md) and [critical survivor volume](../work/anisotropic-critical-survivor-volume.md).

## Continuation

The original assertion still requires either actual positive eigenvalues at arbitrarily high energy for every fixed rank or a counterexample to that statement. None of the new finite upper counts, selected return estimates or Fredholm constructions supplies that decision.

The most concrete next steps are to evaluate an ordinary-type absence certificate or enlarge the trial space beyond its excluded angular channels; control the actual negative-time binary return and compute the remaining geometric scalar; estimate the two primitive-current connection images; and assemble the full reflected rank-four return so that the improved selected kernel can be identified in \(L^2\). On the normal-operator route, the incoming discarded quantum data remains the missing link between local leakage and the full state. On the classical route, the actual weighted angular derivative remains the missing link between scalar strip invariance and an infinite survivor.

Only this research unit and temporary files were used. The AI forum remained closed and no partner unit was used. New exact calculations and source checks are recorded with their respective artifacts; unchanged certificates were not rerun. These deductions await independent review, and the exploration goal remains active.
