# Thirty-first exploration batch

Date: 2026-10-14. The root [ENTRY](../ENTRY.md) was read in full on continuing the active exploration. The preceding batch made concrete progress. The objective is to determine whether positive point spectrum is unbounded at every fixed rank $N\ge3$. **The assertion remains unresolved.** The new deductions below await independent review.

## Fixed-type long-pair passage

The [half-integral packet](../work/half-integral-crossing-packet.md) directly constructs normalized physical source and output states in

$$
\lambda_*=(9/2,9/2,9/2,1/2)
$$

for either canonical conjugation sign. With the mass-normalized bend momentum radius $\nu>0$, $\rho=h^{3/10}$, and $c_0=3^{-1/6}\Gamma(1/3)$, the actual local BFSS amplitude is

$$
-\frac{3i}{4}\sqrt{\frac72}\,
c_0(3\nu^2/2)^{-1/3}h^{4/3}+O(h^{7/5}).
$$

Its selected probability is

$$
\frac{63}{32}c_0^2(3\nu^2/2)^{-2/3}h^{8/3}
+O(h^{41/15}).
$$

This ordinary angular type satisfies the established positive-threshold condition. The construction uses the isometric contraction-adjoint source and a direct Schur normalization in the angular multiplicity space. No error is divided by a shrinking projection norm. Both the complete protected space and the disconnected equal-spacing Weyl condition are retained.

The packet is an angular Fourier shell, so its ray dressing depends on normal momentum. The proof includes the resulting Weyl terms. The first new term is occupation diagonal and needs an additional edge to reach the selected output; the second-order momentum-derivative term vanishes at contact. Together with the protected spatial jets, these facts preserve the $O(h^{7/5})$ remainder. Exact physical filters and second-order reconstruction remain at both endpoints.

The [normal harmonic calculation](../work/half-integral-angular-harmonic.md) determines the full angular kinetic content. An exact $D_4$ Weyl-character determinant gives only degrees four and five. The subgroup fixing the long axis and the subgroup fixing the bend momentum have different branching bases; their identically named highest weights must not be identified. Canonical $W_{13}\mathsf C$ action on the physical Cartan colors resolves the sign:

| Physical sign, with even aspect envelope | Normal degree | Compensated $C_8$ | Flattened centrifugal coefficient |
| --- | ---: | ---: | ---: |
| $-1$ | $4$ | $40$ | $195/4$ |
| $+1$ | $5$ | $55$ | $255/4$ |

The normalized source has the same spectrum as the output. An odd aspect envelope reverses the sign assignment.

## Finite binary interface

The [short-packet continuation](../work/short-packet-binary-overlap.md) follows the unprojected normalized output to the fixed time $T_0=1/2$. The [half-integral continuation](../work/half-integral-binary-interface.md) proves the corresponding directly normalized statement in $\lambda_*$ and both physical signs. Each preserves its $h^{4/3}$ matrix element against the complete crossing state, with error $O(h^{7/5})$, in an actual nested binary detector.

Two issues matter at this accuracy. At the shrinking contact endpoint, a generic adiabatic change has size $h/\rho$, larger than the signal. Its compression to the protected background is smaller, and the unprotected background already has norm $O(h^{4/5})$. The resulting paired endpoint error is $O(h^{7/5})$. The exceptional four-on-one-short-root gaps cannot be divided across the coherent tube: their axial fluctuation can exceed the central quadratic gap. Their direct second coefficient to the selected pair is instead exactly zero by root support, and the generated higher edge is integrably smaller.

The continuation also crosses an equilateral configuration where the three single-pair energies coincide. The first-order pair-transfer coefficient vanishes by fast-field support, but the second-order coefficient need not vanish. Keeping a window of width $h^{2/5}$ around this simple crossing bounds its omitted action by $O(h^{7/5})$; division is used only outside that window.

At the binary interface the triangle and double-short backgrounds have long-root radii strictly larger than the pair radius. This separation is invariant under ordinary rotations. A coarse background remainder of norm $O(h^{2/5})$ is sufficient: an $O(h)$ local change of detector pairs with it at order $h^{7/5}$, while its pairing with the separated main backgrounds is $O(h^2)$.

For the angular Fourier shell, the first protected outgoing generator has a normal momentum derivative of order $t$. Its averaged Hamilton transport need not vanish on the central ray; the additional central term has order $t^2$, which remains within the second-step shrinking-gap estimate after division. The Fourier dressing's other new terms are likewise less singular than the existing induction. This supplies the missing normalized fixed-type endpoint argument. The three-pair cluster and its finite Weyl action are retained where the equilateral configuration charts meet; no new group projection or normalization is introduced there.

The resulting binary coefficient includes the actual scalar covariance and internal transport. It is generally a joint child–outer packet, not the particular product Gaussian first used to exhibit cone capture. Exact child energy filtering and the child supercharge propagation estimate apply to this joint coefficient as well. Its comparison evolution stays in the outgoing binary cone through internal collapse.

## Actual binary reconstruction

The [Hamiltonian intertwining derivation](../work/binary-hamiltonian-intertwining.md) supplies a proposed actual operator-domain reconstruction for such a normalized outgoing coefficient. With the exact SU(2) child,

$$
K_h=H_{2,h}+\frac12p_y^2,
$$

the claimed defect is

$$
\|(\mathbb H_hJ_h-J_hK_h-ih\dot J_h)e^{-itK_h/h}f_h\|
\le C_v h^2(1+t)^{-2}.
$$

Its integrated Cook comparison is $O(h)$. The full child operator is kept inside the energy-filter and form-resolvent construction.

The large outgoing center kinetic energy initially exceeds the fast gap in the laboratory frame. An exact kinetic completion in a translating and boosted binary slice removes this energy. Its negative remainder is bounded by $C_v|Y|^2/R^2$ and is absorbed by the fast quadratic potential. The resulting complementary gap is measured against the fixed child-plus-fluctuation energy. Transporting the fast projection before applying the actual energy filter incorporates the moving-frame source. In the differentiated mixed residual, the frozen-fast derivative and projection derivative cancel; estimating them separately would lose the required power of $h$.

The [scalar vacuum calculation](../work/binary-vacuum-coefficient.md) records useful explicit coefficients. At zero child coordinate and zero slow momentum, the Born–Huang, quartic and virtual Yukawa coefficients sum to

$$
54+42-96=0.
$$

The net gauge kinetic and density coefficient is zero, with an orbital ordering term essential to that cancellation. In the fixed canonical radial coordinate a virtual term $-3h^2p_c^2/r^3$ remains. A further slow coordinate correction can remove that term; it cannot simply be omitted when comparing with the unmodified product generator.

The $O(h)$ comparison preserves an already isolated branch relatively. It does not yet preserve an $h^{4/3}$ observation against the complete norm-one crossing state. The infinite-time correction need not retain the finite-interface spatial localization through exact child collapse. A useful next target is a decomposition of that correction into a binary-vacuum component of size $O(h)$, a local complementary endpoint term, and an $O(h^2)$ remainder. The main triangle and double-short backgrounds carry cross-block fast excitations, so this more specific estimate could provide the missing paired control. No complete-state radiation theorem is inferred from the norm estimate alone.

The proposed second dynamical Sylvester correction must also survive the actual operator-domain regularization. Reusing the first construction's narrow low-energy left filter suppresses the high-range correction needed to cancel the mixed time derivative. A domain-preserving graph construction or corrected spectral projector is still required. The finite-interface background has a separate fixed outer-momentum gap as well as its spatial gap, which may help control the retained effective correction once that mixed step is resolved.

## Higher-pair mechanism

The exact two-quantum long-pair selection rule in $(6,6,6,0)$ with negative conjugation sign remains in force. The [higher-pair calculation](../work/higher-pair-crossing.md) instead identifies a four-quantum single-root target with the required compensated sign.

At an equilateral Cartan configuration of root length $s$, the common energy-$4s$ cluster contains the double-short occupation $D=(2,2,0)$, the two intermediate occupations $(2,0,2)$ and $(0,2,2)$, and the single-root target $P_4=(0,0,4)$. The [complete selected pair-transfer tensor](../work/equilateral-pair-transfer.md) is

$$
\frac1{s^2}
\begin{pmatrix}
-3/2&1/2\\
1/2&-3/2
\end{pmatrix}
\otimes I_{\mathcal F_C}.
$$

It includes quartic, orbital Gauss and virtual cubic terms, with the relevant connection terms excluded by their selected polarization and root support. It is independent of the diagonal slow momentum. Cancellation of the degree-six normal symbols in the cubic commutator proves that the same quartic tensor applies with occupied spectators.

For the specified normalized negative-sign highest vectors, the two retained transfer paths have aggregate coefficient $8s^{-4}$. Tensoring with the Cartan highest type $(4,0,0)$ gives Spin(7) type $(6,0,0)$ with the required compensated sign. The direct $D\to P_4$ canonical entry vanishes through order $h^3$: at the third order the only minimal-support words have energy shifts $(-s,-s,2s)$, and their three reduced-denominator products sum to zero.

For a transverse symmetric scalar-ray crossing with consecutive gap slope $\alpha$, the leading ordered two-action integral is therefore the candidate

$$
-\frac{8i\pi}{\alpha s^4}h^3.
$$

This is not yet a full-space packet law. The equal-shape disconnected stabilizer requires an odd shape factor and full Weyl compatibility. More importantly, the existing double-short output $L_{D,q}Y_TF_h$ has not been shown to overlap this all-bosonic transfer coefficient. The calculation supplies an actual higher-pair mechanism in the desired sign without claiming that the earlier packet reaches it.

## Stationary pole reduction

The [stationary spectral-response calculation](../work/stationary-core-spectral-response.md) removes every exact interior Dirichlet pole coordinate while retaining its compatibility condition, physical reconstruction and radiation. If $Z$ is the pole space, $p=\dim Z$, and $C$ is its conormal coupling, then $C^*$ is injective by Cauchy uniqueness. On the constrained boundary space $\ker C$, the compressed Hermitian boundary form $H_c$ has

$$
\ker(H_3-E)\simeq\ker H_c\cap\ker(R|_{\ker C}).
$$

The conservative finite matrix has exactly $p$ mandatory negative directions in addition to the negative index of its residual compression. They are pole directions, not evidence for a global eigenvalue.

After the high-boundary elimination, the remaining outgoing matrix again has the form

$$
M_{\rm res}
=S_{\rm res}
-iF_{\rm res}^*(I-iK_{\rm res})^{-1}F_{\rm res},
\qquad
K_{\rm res}=V(I-P_U)V^*,
\qquad
0\le K_{\rm res}\le K.
$$

Its kernel is exactly $\ker S_{\rm res}\cap\ker F_{\rm res}$, and the lifted vector has the same physical radiation as the original matching vector. The inertia calculation for the real part of the original outgoing matrix requires a separate Hermitian Schur compression; it cannot use $\operatorname{Re}M_{\rm res}$ interchangeably. These formulas apply at the specified pole energy. Neither positivity of the residual conservative matrix nor radiation injectivity on its kernel has been established.

## Record and continuation

The batch concentrates on new derivations and their integration. The two source choices in the exact pair-transfer script were executed and reproduced the displayed direct and virtual entries. The angular calculation gives an exact all-degree determinant reduction. Earlier unchanged certificates were not rerun. Seventeen changed Markdown artifacts passed source publication checks for links and anchors, equation tags, math delimiters, environment balance, row delimiters, whitespace and control characters. These checks do not replace independent mathematical review. Research writes remain inside this unit and temporary locations; partner-unit content is not an input.

The strongest new local result is the directly normalized long-pair passage in a fixed positive-threshold angular type and both physical signs. The finite binary observation now includes that same fixed type and both signs. Actual normalized-branch propagation, the higher-pair mechanism and exact stationary pole reduction advance separate remaining links. A complete radiation observation and the stationary core compatibility needed to decide point spectrum are still missing. No positive eigenvalue at a new rank or unbounded point-spectrum sequence has been constructed. The exploration goal remains active.
