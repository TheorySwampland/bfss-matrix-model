# Radial charge transfer review

Lacia read every paragraph and all 28 numbered displays of the completed [source](radial-charge-transfer29.md), including its domain, closure, heat, and scope statements. The final provenance-only introduction was then read back. The accepted source has SHA256 `613df84e9f51eb7d5e244bbe09e9d6d4ae0f298488cc757c651d30f97817cfd7`.

**Verdict: accepted.** No mathematical correction is required. The source proves its conditional local transfer and same-temperature charged-multiplicity heat bound, with complete original-Hamiltonian cost \(O(n^{7/4}\sqrt{\log n})\). This is the sole full-source audit. The reviewer previously derived the tensor-frame extension and checked its constants during development; the complete audit is verification after shared development, not blind independent discovery.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The audit also checked the relevant two-block shape and exact kinetic formulas, the full trace-gradient contraction and moving-frame argument, the complete gap-independent word-frame source and its review, and the cited original-singlet energy estimate. No source, canonical result, status file, or journal was modified by the reviewer.

## Domain and geometry

Equations (1)–(3) specify a chosen invariant embedded branch with all block-diagonal directions tangent. The real cross orbit has dimension \(2q\), leaving normal dimension \(16q\). The strong gap includes the child adjoint directions and leaves only the relative \(U(1)\) generator in the infinitesimal stabilizer. Injectivity on the larger tube is an explicit hypothesis. It is not inferred from the inertia or shape bound, and no cover of the actual thermal configuration space is asserted.

For two blocks, both diagonal blocks of the shape operator vanish. The mixed block is \(-O_Y\Gamma^{-1/2}\); the elementary commutator bound gives its operator norm in (4). Counting both mixed positions and applying the full trace-orthonormal color Casimir gives

\[
\operatorname{Tr}S_Z^2
\le\frac2g\sum_{K\text{ cross}}\|[K,Z]\|^2
\le\frac{4n}{g}|Z|^2.
\]

Thus minimality, the determinant formula, and the two-sided vertical potential bound in (5) have the stated normalization. In particular, \(\Delta_Y\ell\) is nonpositive. Its absolute value is \(O_g(n^2)\), as is the squared gradient on the stated tube; the original kinetic coefficient makes \(|V_J|=O_g(n)\).

The cap-free adaptation in (6)–(7) is valid. The trace-gradient estimate applies to the real cross-generator space without a fixed-spectator assumption. The bound is on one complete derivative functional; no extra block-coordinate dimension is introduced. The two free derivative constants are \(24+12=36\) and \(24\cdot2|Y|/\sqrt g=48|Y|/\sqrt g\).

For \(\xi=H+O_BK\), the shape formula gives

\[
-S_Y\xi=O_YK+O_B\Gamma^{-1}O_Y^*H.
\]

Subtracting \([K,Y]=O_YK\) after returning to the moving block frame leaves exactly the normal-parallel derivative in (7). The orbital scalar drift therefore vanishes. More explicitly,

\[
|\nabla^h\ell|
\le\left(36+96\frac{|Y|^2}{g}\right)\sqrt{n\mathcal R}
=O_g(n).
\]

This confirms the required uniform horizontal bound without any matrix-norm cap. Equation (8) retains the induced base measure and its orbit-volume factor; only the fiber Jacobian is flattened.

## Radial form

The factor in (9) is the exact radial half-density for \(r'=r+a\). It gives an isometry in the flattened measure and hence in the original ambient measure after the two Jacobian factors are restored. The fixed Cartesian fermion and carrier frame retains all components.

The coefficient in (10) is \(k(k-1)=(D-1)(D-3)/4\), which is positive. Translation preserves the radial derivative and decreases both inverse-square terms. A metric-compatible normal connection acts by orthogonal fiber rotations, so it commutes with the radial translation and half-density. The direct identity

\[
A_{Y+a\omega}^{-1}A_Y
=I+aA_{Y+a\omega}^{-1}S_\omega
\]

gives a relative metric loss \(1+O_g(a)\). Comparing each metric separately with a fixed ellipticity bound would not suffice, but the source does not make that replacement.

The difference of the two horizontal drifts has squared norm \(O_g(n^2)\). Young's inequality therefore costs \(O_g((1+\eta^{-1})n)\). The source horizontal square is bounded by \(T+C_gn\), using the lower bound on \(V_J\); the target upper bound on \(V_J\) completes (12). This is a comparison of the entire physical kinetic form, including angular and normal-connection terms.

The omitted zero section has normal codimension \(D>2\), so its compact-core cutoff cost tends to zero. Core functions supported away from it translate into compactly supported functions with zero trace at the inner annulus boundary. The kinetic estimate extends the map to the Dirichlet closure. Compact-base exhaustion is legitimate because all estimates are uniform; the retained base measure is not replaced by a flat density.

## Inertia and interaction

Normality gives \(L_B^*L_Yt=0\), hence \(\mathcal I_{B+Y}t=\mathcal I_Yt\). The off-diagonal block has norm at most \(2\kappa_t|Y|^2\), while the strong block is bounded below by \((\sqrt g-2|Y|)^2\). Spending half of the weak diagonal subtracts at most \(8|Y|^2\) from the strong block. The stated radius bound then proves (13), including the strict post-translation gap. No identification of \(t\) with the actual lowest eigenvector is needed.

All three estimates in (14) use the original interactions. For the quartic term, the ordered commutator increment has norm at most \(4aR_X+2a^2\). Applying Young's inequality with coefficient \(3a\), and using

\[
(4aR_X+2a^2)^2\le30a^2R_X^2+9a^4,
\]

gives exactly the displayed constants \(3,10,3\). The scalar mass identity uses \(B\perp Y\); its upper bound follows from \(a\le1\). The Yukawa estimate is on the complete Fock space and keeps the signed interaction. The radial isometry changes multiplication expectations by evaluating them at the displaced position, with no additional density error.

The ambient coercivity bound controls \(T\), the positive quartic term, and \(nR_X^2\). It yields (15) for every source form-domain vector, with the external carrier still present. No source Gibbs moment is assumed. Taking \(\eta=a\) gives the stated relative and scalar orders.

## Frame and shell

Equations (16)–(20) correctly extend the sampled frame to the complete carrier. The list is fixed on each capped gap region before differentiation. The exact polar identity gives normal row at most \(3n\gamma\le18nL/R^2\). Its actual Berry residual is

\[
E_\alpha=S^{-1/2}T_\alpha^*S^{-1/2}
+S^{1/2}D(S^{-1/2})[T_\alpha+T_\alpha^*].
\]

The resolvent bound gives the factor \((3+\sqrt{54})nb_F\). The explicitly displayed square is bounded by \(n^{-10}L/R^2\) using exactly the four parameter inequalities listed after (18). There is no unrecorded inverse-gap factor or derivative of \(C_\alpha\).

Normal insertions in distinct tensor slots are orthogonal, also for arbitrary entangled inputs. The total Lie connection is controlled by the representation's Casimir; only the small residual incurs the quadratic tensor-degree factor. This proves the complete operator row in (19). The adjoint-degree Casimir bound follows from dominant order below \(s\theta\). The inclusion in (20) has highest weight \((n-1,-1,\ldots,-1)=n\omega_1\) and the stated Casimir. Tensoring with the full fermion fiber introduces no dimension factor.

The fixed threshold \(h=a^2/4\) lies strictly below the inertia on the transported image. In (21), \(|\nabla s_X|^2\le C/n\). The chosen caps have a strict margin over each cutoff support, permitting smooth zero extension of each component. For every component, the mixed cutoff/frame derivative cancels as an operator because

\[
W_{E,j}^*\partial_\alpha W_{E,j}
+(\partial_\alpha W_{E,j})^*W_{E,j}=0.
\]

Thus (22) is a genuine countable isometry with the uniform derivative row. The logarithmic label count grows only as \(n(L_n+j)\).

The energies in (23) are nonnegative and tend to infinity. Their heat sum is at most \(\tfrac12\sum_{j\ge0}(j+2)^{-2}<1\) at every required inverse temperature. Their expectation is controlled by \(nL_n+R_X^2\), since only indices near \(s_X\) occur and \(n\log(1+R_X^2/n)\le R_X^2\). The displacement changes \(R_X^2\) by a uniformly bounded amount. Source coercivity then gives the stated lower-order ancillary form cost. No shell entropy is omitted.

## Complete comparison and scope

With \(\varepsilon=a\sqrt{L_n}\), the frame row before Young absorption is \(O(n^{3/2}L_n)\), and its amplified cost is \(O(n^{7/4}\sqrt{L_n})\). Radial geometry, the original interactions, coercivity shifts, and auxiliary energy all fit (24). The source Hamiltonian may be treated through its lower-bounded ambient form throughout; no positivity of a charged Gibbs energy is required. The uniform form estimates, capacity argument, and locally finite shell construction justify extension to the full source Hamiltonian form domain and zero extension to the original ambient target.

The map is an isometry, so (25) preserves the nonzero spectrum of every density operator and its entropy, including infinite entropy. The target auxiliary energy, rather than an implicit entropy bound, supplies the trace comparison.

The eigenvalue direction in (26) is correct: target eigenvalues are at most \((1+\alpha_n)\) times the indexed source eigenvalues plus \(A_n\). The inverse temperature must therefore change to \(u=\beta/(1+\alpha_n)\). For large ranks, \(u\ge\beta_-/2\), so the auxiliary heat estimate applies. Integrating the established original-singlet energy bound gives (27) with its displayed sign and restores the same temperature in (28).

The numerator is the invariant external-carrier realization of a multiplicity trace, with neither division by \(\dim E\) nor an additional carrier factor. The denominator remains the original same-rank, same-mass, same-temperature full-singlet trace. The cap has been removed, but the specified tube, strong base gap, and growing-degree hypothesis remain. Actual Gibbs localization, tube coverage and overlap, further weak child directions, unrestricted charge tails, and all prescribed large-rank, regulator, and low-temperature limits remain open exactly as stated in the source.
