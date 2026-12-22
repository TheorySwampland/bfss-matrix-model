# Forty-ninth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** Six new notes advance the core, binary and forest routes. The actual component-gap coefficient has sharper capture and a complete Berry/curvature/spin diagonal below mass order; an exact complementary correction gives a closed mass-order effective form. The quadratic slice has an explicit averaged lowest band and a separate selected-charge frame. Both endpoint branches have no common kernel, including entangled vectors. The binary route has a quantitative local exterior onset, and the forest route has actual admissible refinement at both ends of its cross-cut source. These are direct derivations, pending independent review. Canonical mass-order comparison, global radius control, full cross-cut propagation and exact spectral-atom retention remain open.

The preceding publication is classified as substantive progress. The full [ENTRY.md](../ENTRY.md) was reread. The prescribed canonical operator, physical domain, all Spin(9) types and both fermion parities remain in scope. The original goal remains active.

## Actual effective charge

The [component-gap continuation](../work/core-gap-effective-charge.md) uses the complete physical charge on the actual force-width tube. Put $h=(N^2-1)^{-1}$, $s=\sqrt{(N^2-1)/N}$ and $\lambda=hs$. The peeled rank, component gap and slow radius have fixed bounds. For $\mathcal Q=q[u]$, $\mathcal M=\|u\|^2$, $P=JJ^*$ and $\eta=J^*u$, the new estimates are

$$
\begin{aligned}
\|(1-P)u\|^2
&\le C(\mathcal Q/\lambda+s^{-1}\mathcal M),\\
\|D_{\rm line}\eta\|^2+q_{\rm slow}^{\rm phys}[\eta]
&\le C(\mathcal Q+(h/s)\mathcal M),\\
\|W\eta\|^2
&\le C(h^2N\mathcal Q+h^2\mathcal M),
\qquad D_{\rm line}=D_s^{\rm phys}+W.
\end{aligned}
$$

Complement-only absorption permits an occupation cutoff of order $s$. Finite-band shielding and the actual adjoint derivative row then improve both capture and projected charge. The diagonal estimate is a new linear internal-curvature bound: ordered Fourier calculus for nine bounded color matrices measures product errors in Hilbert–Schmidt norm by their commutators. The exact static and Berry coefficients have vanishing commuting symbols. Trace duality leaves only a $\sqrt N$ color factor, and the actual block potential estimate closes its integral. All original Berry, curvature and cubic-spin terms remain.

On the actual fixed-threshold mass packet, $\mathcal Q=O_a(\varepsilon+h^2)$ and $\varepsilon=O(h^{5/3})$. The squared capture loss is $O_a(N^{-1/2})$, canonical slow energy is $O_a(N^{-5/2})$, and the complete diagonal has squared norm $O_a(h^2)$. The diagonal is below mass order. The surviving derivative/normal feedback still costs $h/s$, above mass order.

There is also a closed regularized effective form through the entire physical fast complement. A compactly supported section $J_R$ is exponentially close to $J$. On a slightly enlarged Dirichlet tube, the complementary Hamiltonian has gap $c\lambda$. Its full resolvent defines $T_z$ and $I_z=J_R-T_z$, with the exact identity

$$
q[u]+z\|w_R\|^2
=\mathfrak q_z[\eta_R]+q[u-I_z\eta_R]
+z\|u-I_z\eta_R\|^2.
$$

For $z>0$, $\mathfrak q_z$ is the squared norm of a projected augmented charge and is closed on its inherited domain. Taking $z\asymp\varepsilon+h^2$ gives

$$
\mathfrak q_z[\eta_R]=O_a(h^{5/3}),\qquad
\|u-I_z\eta_R\|^2=O_a(h^{11/12}).
$$

The construction keeps every complementary fast state and the complete Gauss terms. Its inverse is the full physical complementary resolvent, so the resulting form is nonlocal. A canonical child mass-order energy bound does not follow without a further comparison. Nor is the high-frequency observed norm shown to be positive.

## Quadratic lowest band

For the exact quadratic slice, let $\Delta_i=A_{i,\rm left}-B_{i,\rm right}$, $L_i=A_{i,\rm left}+B_{i,\rm right}$ and

$$
T=\sum_iL_i\Delta_i\ge\gamma I,
\qquad
\sum_i\operatorname{Tr}(A_i^2+B_i^2)\le\rho^2.
$$

The [averaged-band calculation](../work/core-quadratic-band.md) derives its exact fermion matrix

$$
D_{\rm eff}
=D-\frac{\Lambda T^{-1}C+CT^{-1}\Lambda}{16},
\quad
D=\sum_i\gamma^i\Delta_i,
\quad \Lambda=\sum_i\gamma^iL_i,
\quad C=\sum_{i<j}\gamma^{ij}[\Delta_i,\Delta_j].
$$

If the sum $\kappa$ of the original block commutator Hilbert–Schmidt norms is at most $\gamma^2/(2\rho^2)$, then

$$
\min|D_{\rm eff}|\ge\frac{5\gamma}{16\sqrt3\,\rho},
\qquad \min\omega_{\rm bos}\ge\frac\gamma{4\rho}.
$$

A spin-trace resolvent expansion makes the first four candidate signature terms vanish and bounds the remaining trace independently of rank. The integer signature is zero on every irreducible color pair. Half occupation cancels the Fock half-determinant character, so the unique ground line is even and trivial under the complete color stabilizer. The averaged oscillator has a uniform gap above this line. Its exact ground energy is nonnegative; it need not be zero. Equivariant sections exist locally, without an asserted global Berry trivialization.

One finite-matrix identity calculation supported the derivation. The [archived script](../work/core-quadratic-band-check.py) and [three original output rows](../work/core-quadratic-band-check.txt) compare the two expressions for the fermion matrix at perturbations $0$, $10^{-4}$ and $10^{-2}$. The largest Frobenius-norm formula error was $1.4938\times10^{-15}$. The perturbed ground-energy shifts were approximately $1.09\times10^{-8}$ and $1.31\times10^{-4}$. These are sanity checks of the new finite formula, not evidence about the BFSS point spectrum; the calculation was not rerun for publication.

## Selected quadratic frame

The separate [selected-spinor construction](../work/core-quadratic-spinor-frame.md) supplies exact selected-charge zero lines. It assumes fixed peeled rank, Hilbert–Schmidt radius and quadratic gap, with sufficiently small internal operator-norm curvature. Its threshold is implicit.

The intrinsic square augmented symbol includes the actual fast charge and both orbital constraints. In a commuting channel, a selected spinor is good whenever its spatial direction stays away from the rectangular root directions. Bounded trace leaves only finitely many significant bulk joint eigenvalues; the remaining roots lie close to the finitely many small-block directions. A spherical-cap estimate therefore gives a good set of directions of fixed positive measure, independently of the large rank.

Diagonalizing the bulk quadratic radius gives a dimension-independent compact tail estimate. Operator-norm limits at vanishing curvature are commuting compact tuples, so the good-symbol bound persists at some fixed curvature threshold. A Lipschitz singular-value cutoff, normalized over Spin(9), gives

$$
\int f_g^2\,dg=1,
\qquad \int|\nabla f_g|^2\,dg\le C,
\qquad E_{v_g}^2\ge chs(1-P_{v_g})
$$

on every active row. Its unique Gaussian kernel is even and full-stabilizer trivial. The actual quadratic observation satisfies the needed small-curvature hypothesis at each fixed frequency threshold, and this scalar refinement adds only $C_a h^2$ to the form energy. The exact moving density, slice frame, Gauss terms and complement response still need estimates before actual quantum capture or recursive use. The compactness proof gives no explicit shrinking-threshold range.

## Endpoint kernel

The [endpoint calculation](../work/core-endpoint-kernel.md) extends the previous pure-Gaussian exclusion to arbitrary entangled vectors on both signs. The compressed one-particle generators have imaginary spectrum in $[-3,3]$, with boundary points only $\pm3i$. A Levi factor mapping onto the centralizer $\mathfrak{so}(16)$ cannot act nontrivially on the other one-particle factors: all higher-weight representations violate the strip, while a standard representation violates the accepted strict square separation.

Thus an isolated $\mathfrak{so}(16)$ acts only on the odd-multiplicity centralizer. On the quantum spin module, its central Spin(16) element acts by minus one. No common invariant vector can exist, regardless of entanglement with the remaining modes, parity or residual gauge invariance.

The one-particle generators consist of fixed $16$, $48$, $128$ and $160$ dimensional models with growing multiplicities. Finite Lie words isolate the centralizer factor with a rank-independent maximum length $L$. The quadratic Clifford lifts have norm $O(N^2)$, while the collective odd-multiplicity Spin(16) Casimir is at least $30$. This gives $\lambda_{N,\sigma}\ge cN^{-4(L-1)}$ for both signs. The exponent and constant are not computed; this decaying bound is far weaker than the $\lambda\gtrsim N^2$ needed for an order-$h$ charge-square exclusion by this argument.

The new note also records the exact defect formula for approximate endpoint vectors. It retains the complete charge images, the cubic angular-gradient term and the actual connection. On the positive branch, the accepted order-$h$ algebraic bound yields a strong transfer estimate only when those displayed derivative and image norms are controlled. The actual mass packet has not been shown to satisfy all of these premises. Endpoint algebra alone therefore supplies no coupled count.

## Local binary onset

The [binary continuation](../work/binary-radius-selection.md) removes unknown child ground data from a local exterior estimate. The canonical slow charge has the form $Q_s=Q_C+B$, where the free-center charge anticommutes with the internal sum. Weighted free Hardy and the exact cross term give

$$
\|r_CQ_s\eta\|^2
\ge\frac{(m-2)^2-4}{8}\|\eta\|^2
\ge\frac{45}{8}\|\eta\|^2
$$

for arbitrary internal states. The closed weighted adjoint is onto and supplies the correct dual test. Actual fast capture at coupling $\tau$ has error $O(\tau^{-1/4})$; parity removes the derivative diagonal exactly. On a separated-center chart of internal width $\epsilon$,

$$
\|rQ_\tau\psi\|\ge
\left[\sqrt{45/8}
-C_{\rm ch}(\epsilon+\tau^{-1/4}
+\epsilon^{-1}\tau^{-3/4})\right]\|\psi\|.
$$

This has an explicit finite onset, with $\tau=R^3$. An independent finite-coupling kernel-projection estimate is also available from the accepted child weighted gap, but is not needed for this theorem. A global fine covering subtracts a weighted IMS term that need not fit below $45/8$. Its control is the remaining step before this local estimate can locate the actual ground-state radius uniformly in rank.

There is a genuine coverage limitation for fixed-frequency observations. An evenly spaced diagonal Cartan direction has angular frequency $\sqrt{12(N-1)/(N(N+1))}$. At each fixed rank and any threshold above this value, exact physical fast-vacuum reconstruction gives escaping packets of energy $O_{N,a}(R^{-2})$. Removing the zero state and projecting into any fixed positive low window changes their norm by $o(1)$. Their high-frequency observation and probability in every fixed ball tend to zero. This concerns actual positive-window vectors, without asserting a positive atom, a uniform-rank trial or a fact about the selected zero state.

## Actual common refinement

The [forest continuation](../work/stopped-common-refinement.md) uses complete original fixed-radius child maps. A child crossing the other root gap has radius at least that gap divided by $\sqrt2$, so its original angular partition selects some admissible macroscopic split. The inherited target cut itself need not be admissible. Each retained fast gate reduces the target gap by at most four; at most $N-1$ steps give a common color refinement outside a polynomial proof radius. The primary adaptive forest, its aperture and all original phases remain unchanged.

A bounded right spectral-module equation transports any original bounded stopped band through these auxiliary maps. The energy term is absorbed in operator norm, without the false vectorwise product inequality and without intermediate Hamiltonian powers. The near-identity recurrence keeps constants polynomial. The resulting self-adjoint discard $D_c$ obeys

$$
\|\Omega_c^{3/2}D_cP_I(H_{s,c})\|\le P_{N,a,b}.
$$

Its adjoint gives the required five-halves output source bound. The actual input forced equation gives the corresponding three-halves input discard. Both true extractions can therefore be inserted into the original cross-cut source. The formerly missing internal variable becomes a genuine integrated fast variable; no internal trace of arbitrary input is used.

For blocks with matching complete retained leaves, the exact transported-amplitude kernel has

$$
\mathcal K-\mathcal L=-\operatorname{div}\mathcal J,
\qquad \|\Omega^3\mathcal J\xi\|\le P_N\|\xi\|.
$$

The identity transports all original amplitudes and puts derivatives on the test function. A weighted kinetic estimate after the stopped filter controls the internal current, including new centers inside the original stopped factors. Different auxiliary branches can still have retained products of different dimensions. Those blocks, the original free-center current, the transported phase and full scalar/diagonal comparison remain open. In particular the free-center current cannot yet be inserted into the squared equation without controlling its possible second divergence.

## Next direction

The core route now has a precise mass-order comparison target: improve the actual derivative/normal feedback or compare the full-complement Schur form with the canonical child form. The quadratic route can use its new frozen band and selected frame to estimate the complete moving-slice charge. Neither route can assume positive fixed-threshold observed norm. Endpoint stability requires the actual derivative and charge-image estimates in the new defect formula.

The binary route needs a global weighted test or a quantitative compatible gluing argument controlling its IMS loss. The forest route needs a comparison valid for unmatched retained products and an admissible treatment of the original free-center current, followed by the phase and diagonal cancellation. These remain substantive steps before global radius control or continuous stopped-band propagation. The original question still requires exact spectral atoms or a valid exclusion of every possible sequence.

## Source and record

The authorized forum was checked once with overlap after comment 6161003295; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch output was read or used. This batch added no external literature premise. The [source record](../work/source.md) records the new derivations, helpers and the one finite-matrix identity calculation. Unchanged proofs were not independently audited.

Scoped document checks passed for eighteen changed or new files: sixteen Markdown documents and two archived calculation artifacts. They checked eighty-one added or new local links, twenty-nine distinct targets, eight heading-anchor occurrences, 245 display pairs and six changed status rows, together with equation-tag uniqueness, control characters, table separators and whitespace. These are document checks, not a proof audit. The archived identity calculation was not rerun.

The research was committed as `26bfa0141c8df182277183516101e697a26dcb55` and synchronized with `origin/main`. The authorized [forum update, comment 6161522873](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6161522873), contains seven immutable research links. After an initial network timeout, absence of the exact body was checked before retrying publication. Exact API readback then matched the complete 427-word body. Continued research does not wait for a reply.
