# Two-block canonical connection review

The complete [canonical connection source](two-block-canonical-connection.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The audit checked the inputs in [block normal geometry](block-normal-geometry.md), [block normal quadratic comparison](block-normal-quadratic.md), [two-block covariant kinetic control](two-block-covariant-kinetic.md), its [review](two-block-covariant-review.md), and the internal fermion estimate in [coherent block stability](coherent-block-stability.md).

**Verdict: passed after clarifying the uniform cone coefficient in the angular form bound.** All twenty numbered equations in the final source pass. The theorem is an actual local singlet form comparison retaining a coherent canonical internal Hamiltonian, with scalar allowance \(802d/\rho^2\). Its uniform patch consequence (20) also passes. A center heat comparison, global branch selection, and a complete localization cover are not proved by this result.

The projector curvature, radial connection, operator-norm transport, angular completion, and Clifford contractions were independently derived before the source was written. A separate calculation checked the block Casimir contraction and the radial integral factor. The present review additionally checks the complete written chain, frequency hypotheses, coherent supercharge comparison, constants, and domain.

## Normalization and parameter

The real cross-color and normal-coordinate conventions agree. A rectangular complex matrix represents a full off-block Hermitian or anti-Hermitian matrix with Hilbert–Schmidt norm multiplied by \(\sqrt2\). Applying this conversion on both sides preserves the singular values of \(L_X\), its adjoint relation, and all displayed operator bounds. There are \(q=2n_1n_2\) real cross-color directions and \(n_{\rm f}=8q\) real normal coordinates. The oscillator trace in the source is a real trace.

The amplitude \(a\) is a domain cap at fixed center. Thus \(\rho=r_0-6a\), \(\varepsilon=2(1+2\sqrt2)/\rho^3\), and \(\theta=1/2-\varepsilon\) commute with internal derivatives. Their permitted center dependence does not alter the fiberwise internal comparisons. Using the amplitude of an individual internal configuration in these coefficients would require a different differential argument; the source explicitly excludes that interpretation.

The canonical internal Hamiltonians use the ambient kinetic coefficient \(1/(2N)\) and ambient quartic coefficient \(N/2\) in the unordered-commutator convention. No replacement of \(N\) by an individual block rank occurs.

## Radial frame

On cross-color matrices, \(L_C^*L_C=r_0^2I\). In the operator-tuple norm, \(\|L_A\|\) and \(\|L_A^*\|\) are at most \(2A_2\). Consequently the perturbation of \(S_t=L_t^*L_t\) is bounded by \((2t\delta+t^2\delta^2)r_0^2\). The Neumann estimate (4) is valid as an operator-norm-space estimate, not just a Hilbert–Schmidt estimate.

The identity

\[
1+\frac{(1+t\delta)^2}{g_t}=\frac2{g_t}
\]

gives the stated projector bound. Differentiating the projector yields

\[
[\dot P_t,P_t]
=P_tL_AS_t^{-1}L_t^*-L_tS_t^{-1}L_A^*P_t.
\]

Bounding this exact expression avoids introducing an extra projector factor through a generic commutator estimate. Its integral is

\[
\int_0^1\frac{4\delta(1+t\delta)}{g_t^2}\,dt
=2(g_1^{-1}-1)<\frac12.
\]

The same bound applies to each relative propagator \(U_tU_s^{-1}\), in either direction along the radial segment. Thus the physical endpoint operator cone controls the transported normal vector without a rank factor. The argument concerns the normal compression of the connection. The full ambient derivative additionally contains tangent-normal components, which are not silently bounded by the normal-connection estimate.

The radial-gauge formula has first curvature slot \(A\) and scalar weight \(t\). Replacing that slot by \(tA\) would incorrectly insert an additional factor of \(t\). The source uses the correct expression. Residual block equivariance follows from the block-scalar center and covariance of the projector and Kato equation.

## Connection bound

For the first term of the normal curvature, Hilbert–Schmidt estimates give

\[
\|E_AE_H^*Y\|\le4A_2Y_2\rho^{-2}\|H\|.
\]

For the second term, the Neumann estimate acts on \(L_A^*Y\) in operator norm before applying \(L_H\). This gives the second bound in (8), without a largest-frequency ratio. The numerical combination is strictly below \(10A_2Y_2\|H\|/r_0^2\).

Relative radial transport costs at most two in \(Y_2\). Integration of the weight \(t\) costs one half. Since \(A_2\le3a\) and the physical endpoint has \(Y_2\le3a_Y\), the resulting full row bound is exactly the conservative constant \(90aa_Y/r_0^2\). It bounds the norm of the derivative functional on the entire internal tangent space; no further tangent-dimension factor is needed.

The block Casimir identities yield the two curvature row bounds \(36Na^2/\rho^4\) and \(324Na^2/\rho^4\). Minkowski gives \(576Na^2/\rho^4\), and the radial integral gives its quarter, \(144Na^2/\rho^4\), in (10). Restricting to block-traceless internal coordinates preserves these inequalities.

The initial written angular estimate used the pointwise quantity \(v(Y)^2\) as a coefficient of \(N_{\rm b}\). That product would not itself specify a symmetric quadratic form. The source now retains (9) pointwise and introduces the constant

\[
v_*=\frac{90a\rho}{32r_0^2}.
\]

Every subsequent oscillator form bound uses \(v_*^2\), as required. This clarification changes no final constant.

## Actual excitation frequency

The frequency argument uses the full compressed physical Hessian, including its background-curvature term. Each rectangular commutator obeys \(\|[D_I,D_J]\|\le4a^2\). The source's bound \(\|2\mathscr C\|\le128a^2\) is conservative. Together with the intertwiner interval \([r_0-6a,r_0+6a]\), it proves

\[
\rho^2/2\le\Omega^2\le2\rho^2.
\]

Compression to the actual normal space preserves these bounds. Therefore \(r_{\rm f}\ge\rho/\sqrt2\) and \(w/r_{\rm f}\le2\), with no omitted complex-to-real factor.

The additional cross-fermion statement also passes. The ordered Clifford square contains one term for each of the thirty-six unordered spatial pairs, so its curvature norm is at most \(144a^2<\rho^2/2\). Every one-particle eigenvalue consequently has absolute value at least \(\rho/\sqrt2\). Filling its negative modes gives the stated lower bound for every positive cross-fermion excitation frequency. No fermion vacuum projection is imposed on the comparison theorem.

## Angular completion and Clifford term

At fixed background, \(M_i^*=-M_i\) on the compact fiber core and \(q_i\) is real multiplication. Therefore

\[
B_i^*B_i=M_i^*M_i-[M_i,q_i]+q_i^2
\]

is exact. The summed commutator is bounded by \(2Nwk|y|^2\), using \(-\sum_i\omega_i^2\le kI\); it does not require \(\Omega\) to commute with the connection matrices. The operator row estimate gives \(\sum_i\|B_i u\|^2\le v_*^2\sum_j\|b_ju\|^2\).

The ordinary oscillator identity gives

\[
|y|^2\le\frac{2N_{\rm b}}{Nr_{\rm f}^2}
+\frac{\operatorname{Tr}\Omega^{-1}}N.
\]

These facts verify both coefficients in (13). In particular, dropping the favorable \(-q_i^2\) after the exact completion does not introduce an unweighted fast vacuum energy.

The previously audited fundamental-color Clifford bound is compatible with radial transport. The internal Clifford coefficients are fixed and commute with the normal maps. Contracting the two curvature terms costs a factor two, and the radial integral costs one half, producing \(36\sqrt N a/\rho^2\) in (14).

The expression for \(Z_\omega\) is a difference of two positive operators. Its norm is bounded by the maximum of their individual norm bounds, giving \(41472Na^2/\rho^4\); adding those bounds is unnecessary. Matrix-valued Cauchy–Schwarz for the angular form gives the factors \(1296\) and \(648\), and hence the scalar coefficient \(792\) in (16). This estimate acts on the complete internal Clifford space and every fast oscillator state.

Using \(a/\rho\le1/58\) proves (17). The inequality \(v_*^2<1/512\) has a small but strictly positive margin and was checked without decimal rounding.

## Coherent Hamiltonian and constant

The difference between the complete covariant and canonical internal supercharges is exactly the connection-only operator. Their common superpotential is unchanged, and no moving internal fermion frame is introduced. The Hilbert-space inequality

\[
\|x+z\|^2\ge\tfrac12\|x\|^2-\|z\|^2
\]

therefore proves (18). The canonical averaged supercharge identity holds on charged internal sectors as well as singlets. The two-sided covariant curvature allowance from the source is applicable because the actual frequency bounds were established above.

Combining that allowance with (17) gives \(292d/\rho^2\) and the rounded oscillator coefficient \(1/512+52/\rho^3\). Adding the nonnegative internal mass preserves a coherent factor \(1/2\) of the entire canonical internal Hamiltonian.

For \(\rho\ge8\), more than one quarter of \(N_{\rm b}\) remains after this loss. The remaining internal-quartic defect is repaired by the exact coefficient identity in the source and \(\|F_{\rm int}\|\le72d_{\rm int}a\). Its scalar cost is strictly below \(10d/\rho^2\). The final allowance is consequently

\[
500+292+10=802.
\]

An independent calculation checked eleven numerical inequalities used in the proof, including the Hessian interval, the radial row constant, the oscillator rounding, the retained coefficients, and the quartic repair. All passed; rational inequalities were checked with exact fractions.

## Domain and uniform consequence

At each center the radial trivialization is defined on the entire internal amplitude cone, so its construction does not require the actual Dirichlet domain to be star-shaped. It preserves flat fast measure and is independent of internal fermion coordinates. At fixed reference fast coordinate the canonical internal derivatives are therefore actual flat derivatives.

The transformed physical fast domain may depend on the internal coordinate. Compact-core comparison does not require replacing it by a product. Zero extension supports the nonnegative canonical internal form on such a domain; any later heat-domain enlargement requires its own argument. On relatively compact internal and center patches with uniform gap, the nonnegative comparison forms and oscillator controls justify the stated local Friedrichs-form closure.

For the uniform patch corollary, \(\rho(C)\ge r=R-6M\) and \(\theta(C)\ge1/4\). The coefficient depends only on the center and commutes with internal derivatives. Nonnegativity of the canonical internal Hamiltonian therefore permits weakening its coefficient to \(1/4\), proving (20). The actual fast operators and the covariant center kinetic term remain present.

The source does not claim a scalar center heat kernel, a product heat trace, an unbounded-base closure theorem, a global injective cover, or any of the prescribed rank-first thermal limits. These restrictions are consistent with what the proof establishes.
