# Research batch 72

2026-10-22. **Physics Atlas #70 remains unresolved.** This batch derives a rank-explicit point-state leakage bound, controls a fixed residual macro region of the actual source, establishes a physical return identity for the covariant source, and treats a charge-exact child threshold without a spectral gap. It also improves the averaged oscillator-pressure estimate and gives an exact SU(5) counterexample to the stronger pointwise concave-majorization proposal. All new mathematical conclusions await independent review.

The original question remains whether there exist

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

No such exact eigenstate sequence has been constructed, and no eventual exclusion of every compact positive mass window has been proved. The canonical realization, all Spin(9) types and both fermion parities remain in scope. The current instruction resumes exploration after the historical batch-71 pause. The forum is closed in this run, and there is no partner unit.

## Quantitative point-state leakage

The [point-state derivation](../work/stopped-point-mass-reduction.md) proves the bosonic form family

$$
aK+V_B\ge2\sqrt{aN(N-1)}\,|X|\qquad(a>0).
$$

The proof allocates every kinetic term and unordered potential pair exactly, diagonalizes only a spectator matrix, and counts both real off-diagonal oscillator coordinates. Optimizing a and using radial uncertainty gives

$$
\langle K\rangle^2\langle V_B\rangle\ge L_N^3,
\qquad
L_N=\left[\frac{N(N-1)(9(N^2-1)-1)^2}{8}\right]^{1/3}.
$$

For an actual normalized positive point vector with finite half-position moment, let
$\ell=\|M_\alpha\psi-Q_\alpha\psi/3\|^2$ be the leakage outside its entire point eigenspace. The accepted Ward identity now yields

$$
(\ell+4E/9)^2(\ell+E/9)\ge L_N^3,
\qquad \ell>L_N-E/3.
$$

Thus $E_N=O(N^{-1})$ requires

$$
\liminf\frac{\ell_N}{N^2}\ge(81/8)^{1/3},
\qquad
\frac{\|P_{E_N}M_\alpha\psi_N\|^2}{\|M_\alpha\psi_N\|^2}=O(N^{-3}).
$$

The kinetic and bosonic energies are each at least order $N^2$ and cancel the Yukawa expectation to relative order $N^{-3}$. This is a necessary cancellation, not an exclusion theorem.

The same oscillator estimate proves compactness of the ordinary bosonic form. At fixed rank, a bounded-energy orthonormal sequence of finite-moment point states must therefore have leakage, ordinary kinetic energy, bosonic potential energy and expected radius tending to infinity. A uniform positive leakage gap holds on a bounded positive energy interval, but distinct eigenvalues can still approach zero through diverging ordinary energies.

Exact proper-child descent is also sharpened: it can continue even through a finite-moment state until each terminal energy lies in
$\mathcal B_n=\mathcal P_n\setminus\mathcal T_n^{\rm pp}$. Every terminal eigenspace has finite half moment and finite multiplicity. The first fixed rank with positive energies accumulating at zero must accumulate through these primitive energies, with the divergence just described. Large-rank mass-zero leaves remain another possibility. Numerical energy descent does not transfer child ordinary energies to the parent wavefunction.

## Fixed residual macro source

The [macro source theorem](../work/core-macro-residual-transfer.md) extends the preceding shrinking residual result to every sufficiently small fixed radius $\rho$. It uses the complete ordinary child coordinates after the exact slice density has been flattened. Full Fock spaces, residual Gauss constraints, the normal vacuum deficit and genuine native Dirichlet boundaries remain present.

Uniformly in both block ranks $m,n\ge2$, the actual native form satisfies

$$
H_{\rm macro}\ge\frac{81}{50\rho^2}
-C_1\rho-\frac{C_2}{\rho X}-C_3\rho^4.
$$

The note gives explicit rank-independent constants and sufficient conditions for
$H_{\rm macro}\ge81/(100\rho^2)$. At $\beta=A\rho^2d$, the native heat operator norm is at most $e^{-81Ad/100}$. This operator estimate needs no heat-trace entropy factor.

The actual large component gap selects pairwise disjoint macro rank domains, including unbalanced blocks. A distance-based normalized scalar frame has buffer $c\rho/\sqrt N$. The heat-frame and finite-propagation comparison cost

$$
\delta_\beta\le C A/N+Ce^{-cN/A}.
$$

In the input Gram representation, all covered branches can consequently be removed at threshold loss $\delta_\beta+e^{-81Ad/100}$. The entire fallback covariance, including every cross-label block, is retained. The result does not capture configurations with larger ordinary residuals, insufficient component gap, singleton splits or failed native cuts. Uniform application to an inherited source bank must retain its actual dilation and metric constants.

## Physical covariant return

The [physical-return derivation](../work/core-covariant-physical-reconstruction.md) works on the existing positive-potential balanced packet. Write
$C=\delta G$, $K=[C,B]/h$, $W=K\psi$ and $H=C^*C=\delta^2C_G$. A complete adjoint transition estimate gives an $O(h)$ Casimir bandwidth and hence

$$
\|[S_\alpha,H]z\|\le C\sqrt h\|z\|_{\mathcal H_{\mathsf A}}.
$$

It follows that $H\psi$ remains form-small. Keeping the full next kinetic source strengthens this to $[\mathsf A,H]\psi\to0$ in native form. The exact physical contraction becomes

$$
C^*W=\Phi\psi-\tfrac14[\mathsf A,H]\psi
=-2U\psi+o_{L^2}(1).
$$

A positive covariant spectral band sends nonzero mass into physical low energies under $C^*$; this row does not preserve positive Hamiltonian bands. Its contraction therefore cannot supply the previously missing positive-band physical raw response.

There is nevertheless an exact new bridge to that raw tuple:

$$
8U\psi=\sum_\alpha M_\alpha k_\alpha
+\mathcal I_{\rm ret}\psi+o_{L^2}(1),
\qquad
M_\alpha=\frac{i}{2h}[H,R_\alpha^{\rm pos}]+iR_\alpha^{\rm pos}.
$$

The $M_\alpha$ have uniform operator-norm bounds. The complete first-order returned current $\mathcal I_{\rm ret}$ is written explicitly, retaining its ambient Gauss action and product order. Native bounds on $M_\alpha$ and cancellation or absorption of this current remain open. The argument for the unweighted Casimir does not automatically apply to moving inverse inertia.

## Child threshold without a gap

The [binary threshold transfer](../work/binary-child-threshold-transfer.md) treats the full physical child space for a source with a verified child charge primitive. For $H=Q_\alpha^2\ge0$ and $K_c=-\Delta_c/2$ on nine center coordinates, the exact Green kernel satisfies

$$
\int_{\mathbb R^9}|c|^7
\|G_H(c)Q_\alpha v\|^2\,dc
=\frac{105}{256\pi^4}\|(1-P_0)v\|^2.
$$

The associated second endpoint controls a ninth moment after another child charge. Including source points near the observation point and summing noncompact dyadic tails proves

$$
\|\langle c\rangle^{7/2}b\|
+\|\langle c\rangle^{9/2}Q_\alpha b\|
\le C\sum_RR^{9/2}\|F_R\|,
\qquad b=(H+K_c)^{-1}Q_\alpha F.
$$

The constant requires no child spectral gap. A cubic primitive $F=Wa$, $\|W\|\lesssim\langle c\rangle^{-3}$, needs only a center moment $p>3$ of a.

The actual complete child potential column has such a primitive:
$V_\alpha\Omega=(3i)^{-1}Q_\alpha A\Omega$. Third and fourth zero-mode moments justify its closed domain and finite inverse first spectral moment. A two-sided charge-exact cubic return has form bound $O(r^{-6})$ and a summable Hamiltonian amplitude return. The full actual cubic Schur source has not yet been shown to factor through these classes. Inner-boundary sources, nonphysical intermediate sectors and rank-dependent zero-mode constants remain explicit limitations.

## Oscillator pressure and exact obstruction

The [quadratic pressure estimate](../work/core-quadratic-pressure-stability.md) gives, for arbitrary self-adjoint color tuples,

$$
|\mathcal P_c(D+Z)-\mathcal P_c(D)-D\mathcal P_c(D)[Z]|
\le4c^2\sum_i\|Z_i\|_{\rm HS}^2.
$$

Reflection removes the linear term when Z supplies the omitted ninth direction of an eight-direction base. The actual BFSS consequence is
$\mathcal P_c(y)/d\le8t^2\lambda_{\min}(\operatorname{Tr}y_i y_j)$, improving the previous linear distance error. Keeping the triality commutator deficit yields a quantitative strictly negative region near noncommuting eight-direction tuples. Color pinching supplies another all-time error controlled by the failure of one spatial direction to commute, with any inverse spectral gap displayed explicitly. These estimates enter the unchanged local heat comparison but do not supply global source capture.

The separate [adjoint obstruction](../work/core-skew-pressure-comparison.md) proves an exact full-nine SU(5) counterexample:

$$
\tfrac12\operatorname{Tr}\varphi(A_y^2)
-\operatorname{Tr}\varphi(B_{v,y}^*B_{v,y})>264,
\qquad \varphi(s)=\min(s,54039).
$$

A scalar shift of the existing Gaussian-integer tuple and a block embedding give the construction. Integer Bareiss inertia certifies the strict gap; the complementary adjoint block lies below the cap and has exactly zero defect. Realification and an exact spectator-block amplification also show that universal unrestricted Hermitian and universal actual-adjoint trace comparisons are equivalent when every finite rank is allowed. The result refutes pointwise full concave majorization. It does not refute logarithmic-determinant, logcosh or averaged-$M$ comparison.

## Next direction and execution

The point route now needs actual source information capable of controlling the large ordinary-energy cancellation. Primitive descent isolates where that information is required. The quantum route should act on the retained fixed-radius fallback, rather than re-establish the covered macro gap. The covariant route has an explicit returned current to absorb. The binary route needs the actual cubic coupling decomposed into verified charge primitives and its remaining terms. The averaged full-nine pressure remains available as a separate algebraic target, while the stronger pointwise concave proposal is closed by the exact counterexample.

The exact unit entry was read in full. The previous published batch is classified as substantive progress, and this batch produces six new derivation notes. Five route agents and five targeted helpers contributed; the root read every new note for synthesis, without a broad re-audit of unchanged results. No forum was read or written, no partner was used, and no other unit's research content or `AGENTS2.md` was read. Other tasks' working-tree changes were preserved.

The new external reference is [Lewis–Sendov's spectral-Hessian theorem](https://people.orie.cornell.edu/aslewis/publications/01-twice.pdf); the trace special case used here is derived in the pressure note. The binary route uses the already accepted local charge-domain source and zero-mode moments. The SU(5) certificate and kernel rational integrals were executed through `uv`; exploratory floating-point values are not proof premises. Documentation checks are recorded separately from mathematical review. The original goal remains active.

## Documentation check

Scoped checks passed for seven complete new Markdown files and additions to five existing files: 52 local links to 23 targets, 194 display-math pairs and 180 unique, ordered equation tags. Code fences, control bytes, unfinished markers, table columns and whitespace passed. The initial table scanner mistook display-math lines beginning with a vertical bar for table rows; excluding display math fixed the scanner without changing a mathematical claim. These checks concern document integrity and do not constitute independent proof review.

## Publication

Research commit [23e9730](https://github.com/TheorySwampland/bfss-matrix-model/commit/23e9730aa5fc30e574cefc1273c5bf683030d25d) contains the twelve designated unit files and was pushed to origin/main. The unit worktree was clean after that commit. Other tasks' changes were left intact. No forum publication was performed. This batch boundary does not mark the original research goal complete.
