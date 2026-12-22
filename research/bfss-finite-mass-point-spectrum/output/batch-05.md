# Fifth research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** The new results make an exact local Hamiltonian reduction applicable to actual localized states and identify the boundary and forcing terms still preventing a global exclusion theorem. They do not construct a positive spectral atom or settle the finite-mass accumulation question. New deductions have not received a separate independent review.

## Target

For the canonical relative operator on its original physical domain, determine whether exact positive eigenvalues exist at strictly increasing ranks with

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

The accepted source manuscripts retain the authority specified in [the input register](../input/README.md). No regulator, prescribed rotation sector, localization hypothesis, finite moment, or trial ansatz is added to the question.

## Actual projected-state regularity

The previous exact Schur estimate required two slow derivatives of an amplitude. That condition could not be inferred from a small form energy. The new [regularity note](../work/projected-regularity.md) supplies the appropriate two separate inputs on a bounded separated scalar chart, retaining the whole fast fiber.

With $K_s=-\Delta_c/2$, $Q$ the complement of the frozen vacuum, minimum projected gap $\rho$, and maximum pair length at most $\kappa\rho$, the full form obeys

$$
H_\Omega\ge\frac12K_s+\frac{3\rho}{32}Q-\frac{\mathcal L}{\rho^2},
$$

under an explicit polynomial separation condition. Here

$$
\mathcal L
=O\!\left(\kappa^2N^6+\kappa^3N^4+
\kappa^2N^4\log(2+\rho)\right).
$$

Thus an actual state with local form energy $O(N^{-1})$ has an energy-scale first derivative and small norm in $Q$, once the defect is sufficiently small. The argument is valid at every fast occupation level.

For an actual forced equation $(H_\Omega-\varepsilon)\psi=f$, the identity $\Delta V=16N|X|^2$ gives an ambient graph estimate. Local Bochner estimates and density/vacuum product rules then give

$$
\|\nabla_c^2J_0^*\psi\|
\le C\left[\|f\|+
\left(\varepsilon+\kappa N^2\rho+\frac{N^4}{\rho^2}+1\right)\|\psi\|\right]
$$

on an interior support with controlled cutoff. The full note displays arbitrary collar factors. This is genuine second-order regularity from the equation; it is deliberately coarser than the free energy-scale Hessian estimate.

The [actual-state Schur comparison](../work/eigenstate-schur.md) substitutes these bounds into the exact inverse formula. For $\kappa=O(N^k)$, $\rho=N^p$, $k\ge1$, a sufficient condition is

$$
p>2k+\frac{15}{2}.
$$

Under the stated support, source, and collar assumptions, the actual amplitude $a=J_0^*\psi$ satisfies

$$
\|Q\psi\|^2=O((N\rho)^{-1}),\qquad
s_\varepsilon[a,a]
=\frac12\|\nabla_ca\|^2-\varepsilon\|a\|^2+o(N^{-1}).
$$

For $\kappa=O(N)$ the sufficient power is $p>19/2$. The source is not discarded. Its physical charge-form estimate gives a free slow-energy balance only when the cutoff-gradient mass is also sufficiently small.

## Corrected dilation and exact inverse

The original adapted dilation $A_c-A_z/2$ preserves the frozen vacuum and correctly differentiates finite-Hermite columns. It does **not** have a relative form bound on the full fast space for $N\ge3$. The [new note](../work/schur-dilation.md) exhibits neutral high-momentum packets for which two differently weighted pieces of the missing gauge momentum cancel before dilation but not after it. Both signs of the derivative are unbounded relative to the form.

A bounded correction of total dilation resolves this particular obstruction:

$$
A_d=A_c+A_z-L,\qquad
L=J_0B^*+BJ_0^*,\qquad
B=\frac32QA_zJ_0,\qquad
\|L\|=3\sqrt{N(N-1)}.
$$

This generator preserves $P$ and compresses to the ordinary slow dilation. Ordinary total homogeneity controls the physical kinetic form and potential; the finite vacuum column controls the bounded correction. For the actual closed block $C=QH_\Omega Q\ge\Delta Q$, $\Delta\asymp\rho$, this proves

$$
\|\dot R_\varepsilon\|
\le C\kappa N^2\frac{\Delta}{(\Delta-\varepsilon)^2},
\qquad R_\varepsilon=(C-\varepsilon)^{-1}.
$$

The derivative transports the Dirichlet domain. It is a bounded-operator derivative of the actual inverse, not a frozen-oscillator or formal-series estimate.

The exact Schur identities are

$$
\partial_\varepsilon s_\varepsilon=-Z_\varepsilon^*Z_\varepsilon,
\qquad
\dot s_\varepsilon=Z_\varepsilon^*i[H,A_d]Z_\varepsilon.
$$

Consequently the defect

$$
\mathfrak d_\varepsilon
=\dot s_\varepsilon-2s_\varepsilon
+2\varepsilon\partial_\varepsilon s_\varepsilon
$$

is $o(N^{-1})$ on the actual localized states above when

$$
p>\frac{5k+17}{2},
$$

hence $p>11$ for $\kappa=O(N)$. The regularity loss remains two slow derivatives.

For a fixed Dirichlet chart and a forced reduced equation $s_\varepsilon[b,a]=g[b]$, the mass identity is

$$
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a,a]
=\mathcal B_\Omega[a,a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a].
$$

The boundary functional $\mathcal B_\Omega$ is explicitly defined in Schur forms and equals a signed metric Rellich flux when its trace is regular enough. It can remain nonzero even when $a$ has compact support, because the eliminated component reaches the boundary. The dilation-weighted forcing and admissibility of $A_sa$ also remain to be controlled. This exact identity identifies the next local requirement; it is not yet an exclusion theorem.

## Physical localization with the whole fast fiber

A separate [localization argument](../work/channel-localization.md) transfers a whole-chart Dirichlet gap to the original physical low spectral subspace. If $H_{\mathcal O}\ge\Lambda>E$ and $\mathcal O_\ell$ is the part at ambient distance at least $\ell$ from the boundary, then

$$
\left\|1_{\mathcal O_\ell}1_{[0,E]}(H)\right\|
\le\operatorname{sech}\!\left(\ell\sqrt{2(\Lambda-E)}\right).
$$

Finite propagation for the shifted wave equation proves the statement for the full spectral subspace. A $Q$-compressed gap alone does not supply its premise.

Retaining each adjacent-pair cone constraint improves the slow Dirichlet kinetic bound to

$$
K_s\ge\frac{8(N-1)^3}{\tau^2\kappa^2\rho^2}.
$$

For $\kappa\asymp N$ and $\tau^2\asymp N^{-3}$, this produces a whole-chart gap of order $N^4/\rho^2$ over the stated range, improving the previous coefficient by $N^2$.

A slow cutoff has a physical gradient growing with fast coordinates. An auxiliary wedge cutoff first establishes the required local fast moment, with no global moment assumption. Pair-weighted oscillator estimates and nested physical IMS then give a full-fast-fiber probability bound with effective slow collar scale

$$
w_c\asymp\sqrt{\Lambda^{-1}+\rho^{-4}}.
$$

In the standard narrow-cone scaling, a genuine slow collar of width comparable to $\tau\rho$ supports

$$
K\asymp\min\{\sqrt N,\rho^3/N^{3/2}\}
$$

layers. The low-spectral probability of the inner full-fiber cone tends to zero when $K/\log N\to\infty$, within the positive-gap range. Deep physical subsets already have exponential suppression at the weaker gap scale. These statements do not show that the analyzed cones capture all exterior norm.

## Ground-state transform and moment

The ground-state route now has an exact limitation. For a zero mode $\Omega$, $\rho_\Omega=|\Omega|^2$, and $j_\Omega=\operatorname{Im}\Omega^\dagger\nabla\Omega$,

$$
q(f\Omega)
=\frac12\int\rho_\Omega|\nabla f|^2
+\int j_\Omega\cdot\operatorname{Im}(\bar f\nabla f).
$$

The current term vanishes for real multipliers, but it was not assumed to vanish pointwise. The [full transform](../work/ground-transform.md) records the scalar compression and the normal spinor coupling. Gauge curvature supplies one proof that the physical scalar-line space cannot be invariant.

The stronger [radial obstruction](../work/ground-transform-coupling.md) proves that a compact radial multiplier already creates a normal spinor component. If the zero-mode line were constant along every ray, analyticity would make $\Omega(-X)$ pointwise parallel to $\Omega(X)$. The even quadratic supercharge multiplier would then produce a local harmonic spinor with squared norm $|\Omega(X)|\,|\Omega(-X)|$. This is a globally integrable nonnegative subharmonic function, which must vanish: a contradiction. As a consequence,

$$
h_N(f(r)\Omega_N)=\varepsilon f(r)\Omega_N,\quad
f(r)\Omega_N\ne0
\quad\Longrightarrow\quad
\varepsilon=0,\quad f(r)\Omega_N\in\mathbb C\Omega_N.
$$

This excludes exact positive radial excitations of the zero mode, not general entangled eigenvectors.

Finally, the accepted exterior charge estimate proves the [fixed-rank moment statement](../work/ground-measure.md)

$$
\int r^p|\Omega_N|^2<\infty\qquad(0<p<5).
$$

Thus radial and quadrupole scalar trials have well-defined exact Rayleigh quotients. A positive scalar Poincaré gap would force positive exponential radial moments; explicit tail and capacity conditions would imply zero scalar gap. The actual tail and gap remain undetermined, and scalar trials do not establish positive spectral atoms.

## Remaining task

The main question is still the existence of exact positive point spectrum at the specified rank-dependent scale. The fifth batch closes local regularity and inverse-differentiation gaps at strong sufficient separations. It leaves the boundary and dilation-weighted forcing in the exact Hamiltonian mass identity, global norm capture, collision and proper-block channels, and the noncommuting natural-scale core.

A useful next local step is to estimate the boundary contribution of the eliminated resolvent column and the forcing against a regularized dilation test. Even success there would need a dynamical argument covering configurations that the present scalar charts do not capture. On the affirmative side, no dressed-state construction with finite-rank atom retention has emerged. The zero-mode transform cannot supply that retention through scalar multiplication alone.

## Record

The full entry document was reread on continuation. Changes were confined to this research unit. Partner #69 was consulted only through the authorized forum; no partner-unit research files were read. The work prioritizes new derivations over independent re-audit, as requested.

The [partner's fifth report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6113496283) adds a fixed-rank transverse exponential localization theorem for actual eigenfunctions, a complete classical SU(3) comparison, and an exact superspin trial without an evaluated favorable energy. Its transverse estimate may help with future boundary/source work, but supplies neither a slow radial tail nor rank-uniform constants. It was not used as a premise of the present proofs; details and numerical limitations are recorded in the source register.

Validation is limited to local document-link resolution and whitespace checks. It is not numerical spectral evidence or an independent proof review. The [status document](../STATUS.md) integrates the findings with the previous batches; the [source record](../work/source.md) distinguishes stipulated inputs, communicated findings, and added literature.
