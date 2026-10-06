# Complete block axial interaction review

## Verdict

All twenty-four numbered equations in the [complete-block axial interaction estimate](live-block-axial-interaction18.md) pass independent review. The bosonic allowance has optimal constant one, the full fast-coordinate Yukawa term is controlled, and the interacting slow Hamiltonian retains coefficient one. Equation (24) is valid conditional on the stated physical isometry and closed-domain inclusion; this interaction note does not independently establish either geometric input. No correction is required.

The complete [entry](../ENTRY.md), [physical problem](../input/problem.md), [axial extension instruction](live-axial-subfamily-root18.md), interaction source, [cross fermion source](live-block-cross-fermion18.md), its [independent review](live-block-cross-fermion-review18.md), [fixed-fiber trace proof](live-block-axial-gt-check18.md), and [physical domain check](live-block-axial-domain-check18.md) were read. The quartic calculation was independently derived before the source was written. A second checker independently verified its constant and then equations (12)–(24).

## Equation audit

| Equation | Verification |
| --- | --- |
| (1)–(3) | The real color dimensions sum to \(N^2-1\). The two caps concern only the eight transverse matrices. The physical quartic normalization gives exactly \(N/2\) for each unordered commutator square. |
| (4)–(6) | The quartic scalar cost is \(N^2L^2\tau^2\). Adding the actual cross vacuum defect and the complete fast-coordinate Yukawa norm gives (5). Substitution \(\tau=c/\sqrt r\) gives the stated uniform normalized decay. |
| (7)–(9) | Complete-block algebra closure gives the exact orthogonal square decomposition. The mixed trace identity and the row-cap contraction give the sharp scalar constant one. Every cross triangle term remains inside the complete nonnegative cross square. |
| (10)–(11) | The two-block Pauli example satisfies both caps and tracelessness. Its linear cross commutator vanishes, and the potential deficit is exactly the displayed quadratic term plus \(N^2\tau^4/2\). |
| (12)–(14) | The fixed Clifford factorization follows from invariance of the two color spaces under the block background. Ordered rectangular blocks make \(\operatorname{sign}D_1\) commute with every transverse adjoint. The anticommutator gives the full gap \(r\) without transverse smallness. |
| (15)–(17) | The physical fermion vacuum factor is \(-1/4\). The trace remainder has coefficient \(1/8\), and the spin trace gives coefficient two in its color expression. The two color bounds yield exactly \(\min\{8d_F,4N^2\}L^2/r\). |
| (18)–(19) | The physical oscillator frequencies are the eigenvalues of \(e\). There are \(8d_F\) real bosonic and \(8d_F\) complex fermionic modes. Their zero-point difference is precisely \(-\Delta_F\), giving the lower bound and the complete heat factor. Dirichlet restriction preserves both inequalities. |
| (20)–(21) | The full adjoint column has norm at most \(2\tau\); the eight gamma matrices give \(4\sqrt2\tau\). Multiplication by the one-particle dimension \(16d\) and vacuum factor \(1/4\) gives \(16\sqrt2d\tau\). This includes all slow-fast and cross-cross coefficients. |
| (22)–(23) | Orthogonality splits the mass and flat kinetic energy. Only the nonnegative fast mass and complete nonnegative quartic squares are dropped. Every coefficient of the full slow operator remains one. |
| (24) | After the stated closed-domain inclusion, min–max and the fixed-fiber positive-sandwich trace theorem give exactly the displayed heat bound. The relative-center fermions are already included in the slow trace. |

## Quartic constant

With \(A=\sum_\mu B_\mu Y_\mu\), cyclicity gives

\[
\sum_{\mu<\nu}\operatorname{ReTr}([B_\mu,B_\nu]^*[Y_\mu,Y_\nu])
=\|A\|_{\rm HS}^2-
\sum_{\mu,\nu}\operatorname{ReTr}((B_\mu Y_\nu)^*(B_\nu Y_\mu)).
\]

The index swap is an isometry on the family \((B_\mu Y_\nu)_{\mu,\nu}\). Cauchy–Schwarz therefore bounds the second term above by

\[
\sum_{\mu,\nu}\|B_\mu Y_\nu\|_{\rm HS}^2
\le L^2\sum_\nu\operatorname{Tr}Y_\nu^2
\le NL^2\tau^2.
\]

The potential multiplies this mixed pairing by \(N\), proving (4). Complete-block orthogonality is essential: \(P_F[Y_\mu,Y_\nu]\) is retained together with the linear cross term in one square, even for three or more blocks. This is an absolute scalar allowance under the caps, with no fractional loss of slow curvature.

For (10), the only transverse commutator satisfies \(Q_{23}=-(\tau^2/L^2)C_{23}\) and \(\|C_{23}\|_{\rm HS}^2=NL^4\). Thus its potential difference is \(N^2((L^2-\tau^2)^2-L^4)/2\), exactly (11). The ratio of the negative deficit to \(N^2L^2\tau^2\) approaches one as \(\tau/L\to0\), proving uniform optimality.

## Physical interface

The full remainder \(F_N(Y)\) is scalar-bounded before the product trace theorem is used. The retained \(h_{\rm ax}(B)\) consequently acts only on the fixed fast coefficient space, while the entire slow matrix Yukawa term remains in \(H_{S,m}\). No moving fermion polarization is differentiated, and no slow trace is replaced by separately singlet child traces.

At fixed rank and \(m>0\), the slow Yukawa norm grows at most linearly in \(|B|\), so the positive mass supplies a separate lower bound and finite slow heat trace. Together with \(h_{\rm ax}(B)\ge-E_F\), this permits scalar shifts making both comparator forms nonnegative. Applying the core comparison to differences of physical core states then proves a Cauchy estimate in the sum-form norm, provided the stated physical isometry and initial core inclusion hold. Equations (6)–(13) of the linked domain check verify this inclusion separately, using the physical compact core and the positive regulator; its coarse closure constant is not added to the heat allowance. The closed physical image must be included before residual equivariance is removed. The interaction source states this order, explicitly assumes \(m>0\) and \(\beta>0\), and makes (24) conditional on that physical input.

The positive-sandwich argument retains the actual slow matrix heat diagonal and uses the uniform full fast trace in (19). It requires neither positivity of individual matrix-kernel entries nor a fast vacuum projection. The resulting allowance is local to the separated complete-block family; it supplies no arbitrary-graph extension, global cover, regulator interchange, or low-temperature asymptotic.

Only this standalone review was created. The interaction source and prior committed files were not changed.
