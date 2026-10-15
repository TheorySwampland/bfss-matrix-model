# Fixed-rank spectral assembly and physical source response

Date: 2026-10-16. Research unit: [higher-rank normalizable excited states](../ENTRY.md). The entry was reread in full before this batch. The goal remains active. **The assertion that the positive point spectrum is unbounded at every fixed $N\ge3$ remains unresolved.** No new-rank positive eigenvalue is established. The deductions below await independent mathematical review.

## Fixed-rank spectrum

The completed global balanced deformation now has its actual Fredholm essential spectrum at every fixed finite rank. For a sufficiently small rank-dependent positive angle, put $a=e^{-2i\theta}$. Then

$$
\sigma_{\mathrm{ess,F}}(H_N(i\theta))
=\bigcup_{\mathcal P=(n_1,\ldots,n_k)\ {m proper}}
\left(\sum_{j=1}^k\sigma(H_{n_j}^{\rm phys}(i\theta))+a[0,\infty)\right).
\tag{1}
$$

Each child factor is its complete physical operator. The finite center Clifford module and graded equal-child exchange remain. The finite sums are closed. The formula retains child continua, nonreal spectral points and permitted accumulation; it does not replace them by discrete child energies.

The proof closes several previously separate obligations. The full channel Hilbert inverse extends to its actual form antidual. A generic disjoint patch in center Fourier space proves that finite graded exchange preserves the entire unrestricted model spectrum. The child tensor-sum strengthening uses the bounded holomorphic-semigroup theorem with the actual form realization identified. The global construction applies product comparisons only on padded low-potential slow bases and uses an actual inverse on coercive pieces. It assembles differential blocks before forming their nonlocal Schur complement, extends that local complement by nested slow cutoffs, and constructs both form regularizers. An explicit shifted inverse transfers them to the operator graph domain. Right or adjoint internal spectral vectors give escaping physical channel packets and the reverse inclusion, including residual spectrum of nonnormal children.

Off (1), the index is zero and the resolvent is meromorphic with finite-rank principal parts. The ray geometry connects this complement to the left resolvent half-plane. For $E>0$ outside the closed channel set, Gaussian-test continuation gives

$$
E\in\sigma_{\rm pp}(H_N)
\quad\Longleftrightarrow\quad
E\text{ is a pole of }(H_N(i\theta)-z)^{-1}.
\tag{2}
$$

Such poles are simple and semisimple. The physical and distorted eigenspaces have equal finite dimension $256m_E$, with parity dimensions $128m_E$, and their finite transfer intertwines all sixteen actual charges. This uses upper-half-plane connectivity and the common charge domain; an unproved all-rank unshifted spectral wedge is unnecessary.

The unrestricted equality does not prove equality in a specified ordinary or superspin sector. It also gives no Riesz-space theorem on the channel set and no local finiteness of its positive-real intersection. Those remain distinct representation and threshold questions.

Derivation: [global essential spectrum and real pole](../work/fixed-rank-distorted-essential-spectrum.md), [channel spectrum](../work/fixed-rank-channel-spectrum.md), [channel form inverse](../work/fixed-partition-channel-resolvent.md), and [cutoff parametrix](../work/fixed-rank-cutoff-parametrix.md).

## Threshold response

The actual compact-source exterior response is now continuously differentiable through a positive child threshold on each physical side. It includes the physical fast complement, exact normal-form congruence, noncompact transformed source tails and every lower open channel. On a fixed finite child/angular window and fixed exterior collar,

$$
\sup_{E\in J}\|\mathcal B(E\pm i\eta)-\mathcal B^\pm(E)\|
\le C_J\eta.
\tag{3}
$$

Write the exact smoothly eliminated equation as $F_z=K_0-z+V_z$, with inverse $G_z$ and free inverse $R_z$. The four-weight effective interaction turns an actual solution $u_z=G_zS(z)$ into the better source $j_z=S(z)-V_zu_z$. For an old admissible weight $1<s_0<5/4$, this corrected source belongs to $Y_q$ with $q=4-s_0>11/4$. The actual finite-channel Dirichlet kernel has $R_z':Y_q\to X_{-q}$ continuously through the opening for $q>2$. An exact two-energy resolvent identity therefore gives

$$
\begin{aligned}
\mathcal B'(z)={}&\mathcal E'(z)
+S'(\bar z)^*u_z+u_{\bar z}^*S'(z)\\
&+j_{\bar z}^*R_z'j_z-u_{\bar z}^*V_z'u_z.
\end{aligned}
\tag{4}
$$

This keeps both reflected source derivatives and the energy dependence of the interaction. No product of two unweighted lower-open fields is declared integrable. The note gives $C_J$ explicitly through the fixed inverse, source, free derivative and interaction derivative norms.

A separate exact two-space inverse identity extends the actual integral-equation inverse to all $1<s<2$, with physical-side modulus $|z-w|^{s-1}$. It starts from the existing smaller-weight inverse and needs no new smallness of the four-weight norm. The stronger weighted bound agrees with the existing physical inverse on their common sources.

The constants in (3) depend on the finite energy and channel window, inner collar and complementary gap. There is no growing-parent-energy uniformity. The two physical boundary values may differ because lower channels are open. A later core matching inverse can still have a genuine pole. Neither (3) nor (4) continues the response through the cut.

Derivation: [compact response derivative](../work/positive-threshold-compact-response-c1.md), [weighted bootstrap](../work/positive-threshold-weighted-bootstrap.md), and [free radial regularity](../work/free-radial-energy-regularity.md).

## Forced normal response

The actual centered physical limits satisfy more than the minimal normal resolvent identities. For $z=x+i\eta$, $\eta>0$, every subsequential generalized resolvent $G(z)$ obeys

$$
\operatorname{Im}G(z)-\eta G(z)^*G(z)\ge0.
\tag{5}
$$

Its Cayley contraction decomposes into the known minimal isometry and a contraction $C_{\rm phys}(z)$ between the two deficiency spaces. This defines the physical boundary parameter without selecting a normal extension in advance.

For the constructed outgoing maximal-domain packet $u$, with Green form $\mathcal B(u,u)=-i\mathfrak f$, set $f=(S^*-z)u$. Then every actual limit satisfies

$$
\operatorname{Im}\mathcal B(u,G(z)f)
=-\frac{\mathfrak f}{2}
-\bigl(\operatorname{Im}\langle f,G(z)f\rangle-\eta\|G(z)f\|^2\bigr)
-\eta\|u-G(z)f\|^2
\le-\frac{\mathfrak f}{2}.
\tag{6}
$$

A sufficiently large fixed compact truncation $f_*$ retains a strict bound. Two bounded compact probe columns recover this boundary pairing from actual BFSS resolvent entries with error $O(L^{-1/2})$ after the fixed-$L$ physical limit. Their equivalent annular commutator source has norm of order $\sqrt L$. Consequently every normal response limit obeys

$$
\|\mathbf1_{\{L<r<2L\}\cap\mathrm{tube}}G(z)f_*\|
\ge cL^{-1/2}
\tag{7}
$$

for all sufficiently large $L$.

This transfers to every actual leading occupation/superspin/carrier quotient whose selection $A_0$ is nonzero on the fixed high-angular seed. The quotient adjoint identity and commuting weight $A_0^*A_0$ transfer the outgoing and incoming Green fluxes. The actual fourth transverse jet has selected Gram $c_J\|A_0\phi\|^2>0$, so the same unselected packet works across the allowed finite selections. Both quotient deficiency indices are infinite, and new selected compact sources inherit the forced-response bound. This does not evaluate the old column $A_0\phi$ itself.

Nonzero boundary response does not force nonzero net escaping norm: the unknown reflected component can balance it. The contraction defect could still vanish. Moreover normal radius $L$ corresponds to physical position $O(h^{1/3}L)$ and outgoing momentum $O(h^{2/3}L^2)$. Reaching a fixed physical excursion requires $L\asymp h^{-1/3}$, beyond the present fixed-profile transfer. Spreading a radial cutoff cannot eliminate its graph cost: the exact capacity inequality gives $\|[K,\chi]u\|\gtrsim\sqrt L$ at the starting scale, even with an arbitrarily wide transition.

Derivation: [forced physical response](../work/quartic-forced-physical-response.md), [boundary detector and cutoff cost](../work/quartic-physical-boundary-detector.md), and [selected escape flux](../work/selected-quartic-escape-flux.md).

## Moment obstruction

For at least one of the two explicit conjugation-real compact sources from batch 045, two same-Hilbert self-adjoint extensions preserve conjugation and give identical moments at every order, but their source resolvent pairings differ by

$$
\frac{\|P_{\mathcal N_+}\phi\|\,\|P_{\mathcal N_-}\phi\|}{\eta}
\ge\frac{q_R^2}{2\eta\|f_R\|^2}>0.
\tag{8}
$$

The extensions differ in one Cayley boundary direction. Compact-core invariance makes every power of either extension agree with the same differential expression on the source, proving equality of all moments. Thus this actual scalar Hamburger sequence is indeterminate, rather than merely lacking a determinacy proof.

Every selected quotient covered above also has such a newly constructed compact source. Among three linear combinations of its outgoing and incoming compact sources, one has both deficiency projections nonzero. The same Cayley construction applies, without assuming an antiunitary on that quotient. This strengthens the obstruction to deriving physical selection from complete local moment data. It proves neither multiple physical BFSS limits nor indeterminacy for the original fixed frame column.

Derivation: [compact moment indeterminacy](../work/quartic-compact-moment-indeterminacy.md).

## Interacting high-child estimate

For the actual positive compressed background $B_E$, compact completed-frame source $F_E$, and real covariant extraction $\mathcal C_E$ onto the complete admitted high-child mesh and exact channel superspin,

$$
\|\mathcal C_E(B_E-(x+i\eta))^{-1}F_E\|
\le C\eta^{-1}e^{-c\eta\sqrt E}\|F_E\|,
\qquad c_0E\le x\le C_0E,\quad 0<\eta\le E.
\tag{9}
$$

The proof extends the compressed background by its core block. Its difference from the physical Hamiltonian is a bounded finite-rank kernel supported in the core times itself. Finite wave propagation from that core therefore holds, and the cosine-wave resolvent formula gives exponential spatial decay at positive height. Splitting at physical radius of order $E$ and applying the genuine high-child inner barrier gives (9). Every intervening lower-channel and fast-complement excursion is included in the actual inverse.

The exact positive decomposition of $\operatorname{Im}\Sigma_E$ into the extracted high-child contribution and its full complement gives a corresponding high-child bound $C\eta^{-1}e^{-c\eta\sqrt E}\|F_E\|^2$. The complementary positive term remains.

At physical height $\eta\asymp1$, the exponent is $-cE^{1/2}=-ch^{-2/3}$. At mesh resolution $\eta\lesssim E^{-1/2}$, or normalized height at most order $h^2$, the suppression is lost. This is an actual interacting estimate above that scale, without an outgoing or real-boundary conclusion.

Derivation: [interacting high-child response](../work/high-child-interacting-response.md).

## Tetrahedral region

Three supported estimates widen the treatment of the negative kinetic plane's critical cone while retaining all 45 variables and the full Clifford fiber.

* The covariant tube of width $\varepsilon r^{1/4}$ has residual gap $c/(\varepsilon R^{-1/4}+R^{-1})$. Exact inherited covariance handles orbit derivatives; all physical momenta remain allowed.
* On a distance shell $d\asymp D$, the positive-kinetic transverse width may reach $X\lesssim\sqrt{RD}$. The full graph estimate gives gap $\gtrsim RD/(D+X)$.
* One normalized distance multiplier covers $Mr^{-1/2}\le d\le\delta r$ with $|(s,b)|\le\eta d$ without an internal shell partition. It controls $(rd)^{-1/2}Du$ and $(rd)^{1/2}u$, giving gap at least order $R^{1/4}$, or $R^{5/8}$ when $d\ge\varepsilon r^{1/4}$.

All three retain exact collar derivative costs. They do not turn small collar mass into small derivative flux and do not establish a global approximate-spectrum exclusion.

Derivation: [widening multiplier](../work/tetrahedral-widening-multiplier.md), [distance-shell cone](../work/tetrahedral-intermediate-cone.md), and [intermediate range](../work/tetrahedral-intermediate-range.md).

## Homogeneous handoff

The local stationary observation now has an exact global continuation target. A two-boundary collar retains all Dirichlet poles, high-boundary lifts, both conormals and the complete inner closed trace. Purely outgoing homogeneous compatibility has zero radiation by the actual Green identity. Nonzero homogeneous scattering requires a genuine incoming port.

In the established SU(3) high-row setting, the existing exterior solutions construct that port and the actual global scattering columns, including at a finite core matching zero. At a fixed nonthreshold energy, every admissible homogeneous global field is a finite combination of incoming scattering columns and eigenfields. Their complete inner traces have a positive finite Gram and define an actual projector $\Pi_{\rm gl,\Gamma}$. For the particular batch-045 local trace $s_h$, the exact compatibility target is

$$
(I-\Pi_{\rm gl,\Gamma})s_h=0.
\tag{10}
$$

When (10) holds, its finite coordinates give both the incoming amplitude and the eigenfield component. Merely reproducing the measured incoming coefficient is a weaker finite range test; it need not reproduce the local field or its higher-pair observation.

The closed-current identity also gives an explicit sharp principal-angle obstruction for a prepared contact cap extended by zero to every other face. If its current coercivity is $c>0$, its principal cosine against the conservative closed-trace space is at most $\sqrt{(1+\sqrt{1-c^2})/2}<1$. This is a zero-extension obstruction, not a cap-only reachability theorem. The actual local field has an order-one completion on the other faces. The radiation-dependent version retains the conservative pseudoinverse and high lift, so it cannot be used without controlling that completion.

Derivation: [homogeneous return current](../work/homogeneous-contact-return-current.md), [prepared angle](../work/stationary-core-prepared-angle.md), and [global Cauchy handoff](../work/stationary-global-cauchy-handoff.md).

The remaining branch freedom now has an actual homogeneous obstruction. At each fixed nonthreshold $h$, bounded-core Poisson fields satisfying every pole row and having zero original coefficient form an infinite-dimensional space. Quotienting their closed traces by the finite span of the published preparation and the actual global germ space supplies independent columns with positive normalized quotient Gram. Adding $\varepsilon_h$ times those columns gives a new exact preparation with the same original coefficient and defect Gram at least $\varepsilon_h^2I$. Its globally admissible reach is exactly zero. Choosing $\varepsilon_h>0$ smaller than all prescribed local norm costs makes the change $O(h^\infty)$ in every fixed local graph and full Cauchy norm, preserving the complete local asymptotic expansion and the nonzero $h^{13/3}$ observation. This does not evaluate the original preparation's defect matrix. It proves that local data to every algebraic order cannot determine that exact global range condition. See [homogeneous preparation global defect](../work/homogeneous-preparation-global-defect.md).

The proposed binary target also has concrete spectral and differential limits. Exact child-energy capture gives an open spectral-window mass at least $1-L/(E-\delta)$ for a normalized candidate of mean child energy at most $L<E-\delta$. The actual radiation row retains the complete patch, remaining-cut and outgoing-conormal-defect terms. Existing $O(h^5)$ packet comparison is smaller than the local signal but supplies no prescribed-energy disintegration estimate. Separately, an admitted physical binary child type $(15/2,13/2,13/2,1/2)$ is invisible to every child occupation at most four, and radial differentiation creates an unbounded oscillator hierarchy. This blocks a finite-module shortcut; it does not construct an invisible field for the full finite-separation BFSS equation. See [global channel row](../work/stationary-higher-pair-global-channel-row.md) and [differential closure obstruction](../work/higher-pair-differential-closure-obstruction.md).

## Next decision

The decisive missing information is still the actual homogeneous core matching or source density at a real conservative center. The current results narrow what would resolve it.

* The fixed-window $C^1$ exterior theorem needs energy-dependent constants useful at the shrinking heights required by the compact frame. The interacting high-child estimate already includes all lower-channel feeding but stops above the mesh scale.
* The selected normal construction now supplies nonzero physical boundary response. Determining its reflected component or reaching the moving physical matching scale would add information that all compact moments cannot supply.
* The local stationary coefficient is already nonzero and accurately reconstructed. The homogeneous $O(h^\infty)$ branch construction now proves that even every local algebraic order leaves (10) undetermined. The next useful target is the actual finite global range datum or its incoming-channel component for the specified realization.
* The fixed-rank spectral framework is complete at the unrestricted level. Sector-specific admission and real threshold geometry should be pursued only where they bear on one of these point-spectrum questions.

## Publication record

All research writes are confined to this unit and temporary locations. The supplied source authority remains unchanged. The partner's local work was not used. No old numerical certificate or classical trajectory was rerun. This batch adds analytic derivations; routine source checks do not constitute independent mathematical review.

All twenty-three changed Markdown artifacts passed the publication check for local links and anchors, equation tags, display delimiters, math environments, control characters, final newlines and whitespace. No new numerical script or output artifact was added. Every delegated branch and its descendants finished before publication. The assertion remains unresolved and the exploration goal remains active.
