# Twenty-third exploration batch

Date: 2026-10-13. The root [ENTRY.md](../ENTRY.md) was read in full on continuing the active exploration. The objective remains unbounded positive point spectrum at every fixed rank $N\ge3$. **The assertion remains unresolved.** This batch constructs no new-rank positive eigenvalue and gives no counterexample. The deductions below await independent review.

## Global regular occupation

The [intrinsic occupation construction](../work/regular-occupation-chart-gluing.md) extends the preceding fixed-chart result to one globally defined operator on a compact regular commuting tube. It uses the normal bundle of the full commuting manifold, the complete neutral supersymmetric occupation and the Cartan Clifford factor. A cutoff followed by an exact Gram normalization turns the ideal oscillator band into an isometric retained band that respects the actual Dirichlet boundary. Normal-frame transitions intertwine this construction exactly.

For $h=L^{-3/2}$, occupation cutoff $M$ and $\eta=h\sqrt{M+1}$, the actual retained form differs from its covariant oscillator form by relative $O(\eta)$. Arbitrary-vector coercivity gives a complementary gap above scaled energy $\Lambda=E/L$ when $M\ge A(1+\Lambda)$. Actual form elimination gives a Schur correction $O(\eta^2)$. The proof uses the exact tubular metric and mixed form estimates; it does not assume that nonlinear transitions between old sharp spectral-slice cutoffs are small.

An invariant regular-shell localization has noncommuting squared mass at most $C(L^{-3}+E/L^4)$. The construction works at each fixed rank, with constants depending on rank and minimum color separation. It closes gluing across regular chart boundaries. It supplies no uniform collision limit or core comparison at $L\asymp E^{1/4}$.

For fixed $M$, the [subprincipal refinement](../work/regular-band-subprincipal.md) resolves the entire first-order matrix, including the metric, cubic potential, Yukawa operator and Berry connection, with a relative $O_M(h^2)$ remainder. The apparent first-order density form vanishes by vertical integration by parts. A stronger coefficient-level differential bound and a common elliptic Dirichlet domain give an energy-localized propagator comparison of order $h$ between the exact compressed operator and its Taylor generator. This is small enough to preserve a separately justified $h^{2/3}$ transition amplitude. 

The [energy-filtered dressing](../work/regular-band-dressed-dynamics.md) then closes the actual full-tube-to-band comparison on a fixed energy window below the complementary gap. Its proof uses the full low-energy spectral equation to obtain complementary leakage $O(h)$ in the energy norm. Combining this with the $O(h)$ mixed form makes the filtered intertwining defect an actual bounded $O(h^2)$ operator. Duhamel gives an $O(h)$ comparison of full tubular Dirichlet evolution with the complete Taylor generator. Reverse extraction gives the same approximation for arbitrary actual low-energy tube states, not only prepared band data. The crossing packet theorem and removal of the artificial tube boundary remain distinct tasks.

## Complete resonant block

The [resonant-channel classification](../work/resonant-triangle-channel.md) determines every neutral oscillator occupation at the collinear triangle energy. With positive short lengths $a,b$ and long length $s=a+b$, the triangle, the long pair and the double short pair are always resonant. Their edge occupations are respectively $(1,1,1)$, $(0,0,2)$ and $(2,2,0)$. Additional occupation concentrated on one short edge occurs exactly when one short-length ratio is an integer.

Including all bosonic and fermionic decorations, the generic resonant fast dimension is $73984$, before the $2^{16}$ Cartan Clifford factor. At equal spacing it is $106752$. These are local neutral fiber dimensions, not counts in a fixed parent angular sector or counts of radiation channels. The quadratic contact is therefore at least a three-band problem. At the symmetric numerical orbit event, the two extra four-quantum bands have simple contact with that cluster.

An ideal classical switch to the long-pair graph has an exact escaping spectator coordinate and a bounded internal linear-potential motion. Its scalar quantum Hamiltonian separates into a confining factor and a free factor and has no point spectrum. This is an escape geometry within the graph model. The trajectory reaches an internal color collision, where the actual BFSS channel must use the interacting SU(2) Hamiltonian; the scalar calculation does not settle that connection.

## Actual coupling coefficient

The [triangle–pair calculation](../work/triangle-pair-transition.md) resolves actual order-$h$ coefficients. At exact collinearity every resonant cross-occupation coefficient vanishes: the cubic bosonic multiplier and first gauge kinetic correction vanish, the three-root Yukawa term is forbidden by chirality, and the resonant Berry connection preserves root occupation. This holds for every fast-energy eigenspace, including accidental frequency coincidences and the full Clifford decoration.

The within-occupation Cartan–root Yukawa operator remains nonzero. It converts bosonic creators into fast fermions and acts on the Cartan Clifford module. Consequently pure bosonic triangles do not form an invariant block.

For a bend $z\eta$, the full potential-plus-kinetic tensor coupling two short bosons to a new long boson is

$$
\frac{hz}{\sqrt{2ab(a+b)}}
\left[-\delta_{ij}\eta_k+
\frac{a+b}{a}\eta_i\delta_{jk}+
\frac{a+b}{b}\eta_j\delta_{ik}\right].
$$

The same tensor reaches the double-short-pair band. On both purely bosonic triangle orientations, the two bosonic output maps have a $50$-dimensional common fast kernel. A computed Yukawa derivative to mixed boson/fermion output removes this kernel completely for $a\ne b$. At $a=b$ and one specified bend direction, one fast bosonic direction remains, tensored with the Cartan Clifford module. The internal Yukawa operator moves it out of the pure bosonic source space. None of these restricted kernel calculations establishes injectivity on the full decorated resonant block.

## Controlled crossing model

The [quadratic crossing theorem](../work/quadratic-band-crossing-transport.md) proves the finite-dimensional transport law directly, with nonabelian within-band transport retained. For a principal gap $\kappa t^2+O(t^3)$, a nonzero constant cross-band coefficient gives amplitude $h^{1/3}$ with error $O(h^{1/2})$. If every cross-band coefficient vanishes at the contact and has a nonzero first derivative, the amplitude is $h^{2/3}$ with error $O(h^{4/5})$. Explicit Gamma-function constants and their phases are derived. Simultaneous simple crossings with linearly vanishing couplings contribute only $O(h)$.

At $L=E$, the second law would give a selected-polarization amplitude of order $E^{-1}$ and probability of order $E^{-2}$. Its contact layer has physical duration of order one. For the chosen numerical orbit entry the amplitude coefficient is approximately $1.44826743$. These remain conditional BFSS predictions: a matrix symbol evaluated along a scalar orbit is not yet an actual wave-packet transition theorem. Successive passages may interfere, and a local coefficient is not a radiation width.

## Record and continuation

The [symbolic probe](../work/triangle-pair-transition.py) reproduces the potential-plus-kinetic tensor, a smaller momentum-dependent contact term and the exact polarization Gram identity. It reports successful exact symbolic identities. The other results are analytic deductions with their hypotheses and unresolved transfers stated in the linked notes.

Publication checks passed for ten changed Markdown files and the Python probe: local link targets, equation-tag uniqueness, display delimiters, whitespace, control characters and Python syntax. The probe's exact symbolic run also passed. These are source and algebraic consistency checks, not an independent mathematical audit. All delegated work has been incorporated. Research writes remain inside this unit and temporary locations; concurrent partner work is excluded.

The immediate continuation is a matrix crossing construction for actual packets, using the completed dressed regular-tube comparison and controlling artificial-boundary effects, followed by an inner collision connection. The final spectral criterion remains $\ker A_E\cap\ker T_E$. Neither nonzero local conversion nor the scalar escaping branch proves this joint kernel trivial or nontrivial. The original research goal remains active.
