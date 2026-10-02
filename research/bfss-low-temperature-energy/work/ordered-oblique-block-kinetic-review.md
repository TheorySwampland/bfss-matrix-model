# Ordered oblique block kinetic review

This independent review covers the complete [ordered oblique block kinetic source](ordered-oblique-block-kinetic.md), equations (1)–(29), including the final positive-regulator paragraph and the explicit qualification before equation (29). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The inverse metric, harmonic slice density, frozen external-charge square completion, and live annihilation-divergence identity were independently reconstructed.

All twenty-nine equations pass in the final source. The coordinate and kinetic statements are exact for the actual ordered region. The complete fast zero-point cancellation is proved for the explicitly defined commuting coefficient-frozen operator. The source does not identify that frozen operator with the live broad-block Hamiltonian.

## Slice and metric audit

The ordered spectral subspace of \(X_1\) is unique because its upper and lower spectra lie on opposite sides of the fixed open gap. Internal collisions within either spectral group do not affect its spectral projection. A choice of orthonormal frames for the two spectral subspaces determines an element of \(SU(N)\) up to \(S(U(p)\times U(q))\), and the corresponding block compressions recover \(B\) and \(Y\) uniquely. This proves the associated-bundle statement, including a smooth local inverse. The coordinates do not require a small cross amplitude, since \(Y_1=0\) exactly.

At a body-frame point, \([K,B_I]\) is cross-block Hermitian and \([K,Y_j]\) is block-diagonal Hermitian. Their traces vanish. Thus the tangent decomposition is orthogonal between its block and cross parts:
\[
\|\dot X\|^2
=\|H+C_YK\|^2+\|Z+DK\|^2+\|L_1K\|^2.
\]
The displayed maps use the same full real Hilbert–Schmidt normalization on both sides. In rectangular complex notation, both the source and target squared norms acquire the same factor \(2\), so the singular values and inverse metric do not acquire an additional factor.

Set \(u=H+C_YK\), \(v=Z+DK\), and \(w=L_1K\). A covector \((\xi,\zeta,\ell)\) then pairs as
\[
\langle\xi,u\rangle+\langle\zeta,v\rangle
+\left\langle L_1^{-*}
(\ell-C_Y^*\xi-D^*\zeta),w\right\rangle.
\]
Since \(A=L_1^*L_1\), its squared Euclidean dual norm is exactly source equation (5). The ordered gap gives \(A\ge r^2I\). This proof is a Hilbert-space norm identity and imposes no commutativity on external coefficient operators.

Changing the coset section introduces the residual \(H\) connection into its block and cross differentials. The body-frame identity remains equivariant. It may be evaluated in a horizontal section at any selected coset point and then transported by the invariant action, so there is no unaccounted metric term from the choice of section.

## Density audit

The triangular tangent map has determinant \(|\det_{\mathbb R}L_1|\). In the joint eigenbases of the two blocks of \(B_1\), each rectangular complex entry has two real directions with singular value \(\lambda_\alpha-\mu_\beta>r\). Consequently
\[
J=\prod_{\alpha,\beta}(\lambda_\alpha-\mu_\beta)^2
=\mathfrak p^2,\qquad
\mathfrak p=\det_{\mathbb C}(B_1^+\,\cdot-\,\cdot\,B_1^-)>0.
\]
The determinant is a polynomial in the real entries of the two Hermitian blocks. It is independent of the cross coordinates and of all other background matrices.

On the set of distinct internal eigenvalues, the flat Hermitian block Laplacian has the radial coefficient \(2\) in source equation (9). To check its normalization directly, each internal eigenvalue pair contributes two real Hilbert–Schmidt orthonormal off-diagonal directions. With \(v_+,v_-\) the internal Vandermonde polynomials,
\[
\Delta_{\rm block}f
=(v_+v_-)^{-1}\Delta_{\rm diag}(v_+v_-f).
\]
Every Vandermonde is harmonic: its Laplacian is alternating of degree two below the least possible degree of a nonzero alternating polynomial. Since \(v_+v_-\mathfrak p\) is the full Vandermonde and \(v_+,v_-\) use disjoint variables, this proves \(\Delta_{\rm block}\mathfrak p=0\).

The distinct-eigenvalue calculation suffices because both the determinant and its matrix-entry Laplacian are polynomials. The identity therefore extends across every internal eigenvalue collision. In addition, simultaneous scalar translation of both blocks leaves every cross difference unchanged. The derivative of \(\mathfrak p\) in the normalized total-trace direction is zero. Removing that direction leaves exactly the Laplacian on the stated block-traceless-total space, so
\[
\Delta_{\mathfrak b}\mathfrak p=0
\]
has precisely the required normalization.

## Actual kinetic and domain audit

After the external multiplicity constraint and the co-moving fermion transformation, the body orbital covector is a vector of finite Hermitian matrices on the external representation tensored with the complete fermion space. It need not preserve an internal or cross fermion factor. No norm estimate for those matrices is needed.

The residual \(H\) action remains on the reduced section and its coordinates. The orbital matrices transform covariantly with their cross index, so the contracted kinetic form is well defined. The bosonic derivatives produced by the moving block and cross coordinates are already the explicit \(C_Y^*P_B+D^*P_Y\) terms in equation (11); they have not been discarded when the orbital covector is represented by finite matrices.

The scalar density change \(f=\mathfrak p\psi\) commutes with the angular expression. The polynomial depends only on \(B_1\), while \(C_Y\) has zero first component. Thus
\[
C_Y^*\nabla_B\mathfrak p=0,\qquad
P_Y\mathfrak p=0,
\]
and the finite orbital matrices commute with multiplication by \(\mathfrak p\). Integration by parts gives
\[
\int\mathfrak p^2
\left|\nabla_B(\mathfrak p^{-1}f)\right|^2
=\int|\nabla_Bf|^2
+\int\frac{\Delta_B\mathfrak p}{\mathfrak p}|f|^2.
\]
The last term vanishes by harmonicity. This proves equation (14) as an exact flat-measure form identity, including all scalar density terms.

Multiplication by the smooth positive \(\mathfrak p\) is unitary from the weighted reduced space to the flat space and maps compact smooth equivariant cores bijectively. The equality consequently extends to their Dirichlet Friedrichs closures on arbitrary invariant open subdomains. No regular boundary or amplitude bound is required for this passage.

All multiplication potentials remain the original \(V(B+Y)\) and \(F(B+Y)\). Since the block and cross parts are Hilbert–Schmidt orthogonal,
\[
|B+Y|^2=|B|^2+|Y|^2.
\]
The positive regulator is therefore exactly \(Nm^2(|B|^2+|Y|^2)/2\), and scalar density conjugation leaves it unchanged. This check includes broad block amplitudes.

## Momentum and frozen oscillator audit

Woodbury inversion gives
\[
G_{\rm f}^{-1}=I-DS^{-1}D^*,\qquad
G_{\rm f}^{-1}DA^{-1}=DS^{-1},
\qquad S=A+D^*D.
\]
Substitution into the ordinary complete-square identity proves equation (17) pointwise. The object \(\Xi[f]=\boldsymbol\ell f-C_Y^*P_Bf\) may contain derivatives and noncommuting matrices, since the identity only uses its value as a Hilbert-space-valued orbital covector. No derivative is moved through a coefficient during this completion. The separate coefficient of \(\|P_Bf\|^2\) stays exactly one, but internal derivatives remain inside the two other squares.

For a fixed commuting block background, each complex cross root has a difference vector \(\mu=(\mu_1,v)\), with \(\mu_1>r\). In either real orientation, the quadratic potential and inverse kinetic matrices are
\[
K_\mu=|\mu|^2I_8-vv^{\mathsf T},\qquad
G_\mu=I_8+\frac{vv^{\mathsf T}}{\mu_1^2}.
\]
On the seven-dimensional complement of \(v\), their eigenvalues are \(|\mu|^2\) and \(1\). Along \(v\), their eigenvalues are \(\mu_1^2\) and \(|\mu|^2/\mu_1^2\). Thus their product is \(|\mu|^2I_8\). If \(v=0\), the same identity holds immediately.

Dropping the positive angular square instead sets the inverse kinetic matrix to \(I_8\), leaving one frequency \(|\mu_1|\) rather than \(|\mu|\). Per complex root, the bosonic zero point would then be \(7|\mu|+|\mu_1|\), while the fermionic vacuum energy remains \(-8|\mu|\). This confirms why the retained angular kinetic term matters even for commuting backgrounds.

In the frozen model, the coefficients and the finite matrices in the shift
\[
\Pi=P_Y-DS^{-1}\boldsymbol\ell
\]
are independent of \(Y\), so \([\Pi_i,Y_j]=-i\delta_{ij}I\). Their components need not commute. For any constant positive \(G_{\rm f},K\), the ordering used in the source is correct:
\[
\Omega=(G_{\rm f}^{1/2}KG_{\rm f}^{1/2})^{1/2},\qquad
M=N\Omega G_{\rm f}^{-1/2}Y.
\]
Indeed,
\[
M^*M=N^2Y^*KY,
\qquad
\operatorname{Tr}_{\mathbb R}
(G_{\rm f}^{1/2}\Omega G_{\rm f}^{-1/2})
=\operatorname{Tr}_{\mathbb R}\Omega.
\]
The component annihilation-square expansion therefore gives equation (21), without any \([\Pi_i,\Pi_j]\) term or an external Casimir estimate.

Each complex cross root has sixteen real bosonic coordinates, all with frequency \(|\mu|\). Its bosonic zero point is \(8|\mu|\). The one-particle cross fermion operator has eigenvalues \(\pm|\mu|\), each eightfold, giving ground energy \(-8|\mu|\). Hence \(F_{\rm exc}=F_{\rm cross}+E_{\rm B}\ge0\) on the complete fermion space, including any additional internal fermion factor.

Combining these facts gives the all-state frozen identity (24). Its three right-hand terms are positive separately. No commutation between those terms is needed, even if the orbital matrices mix the internal and cross fermion subspaces. The identity concerns the specified coefficient-frozen quadratic model with \(C_Y=0\); it is not a replacement for the actual kinetic form.

## Live divergence audit

For \(L_j=V_j\cdot(-i\nabla)+\mathscr A_j\), with real \(V_j\), Hermitian finite \(\mathscr A_j\), and real scalar \(M_j\), the flat-measure adjoint is
\[
L_j^*=L_j-i\operatorname{div}V_j.
\]
Since the finite matrix commutes with \(M_j\),
\[
iM_jL_j-iL_j^*M_j
=-\operatorname{div}(V_jM_j).
\]
This proves the sign and complete divergence in equation (26). The internal first-order operators cancel from the annihilation cross term; keeping only an unsymmetrized commutator would omit the adjoint contribution.

For equation (27), the cross derivative coefficient is \(V_Y=G_{\rm f}^{1/2}\), and its divergence against \(M=N\Omega G_{\rm f}^{-1/2}Y\) is \(N\operatorname{Tr}_{\mathbb R}\Omega\). The internal coefficient is
\[
V_B=G_{\rm f}^{1/2}DS^{-1}C_Y^*.
\]
Its contribution to the energy is consequently
\[
\frac1{2N}\operatorname{div}_B(V_B^*M)
=\frac12\operatorname{div}_B
\left(C_YS^{-1}D^*G_{\rm f}^{1/2}
\Omega G_{\rm f}^{-1/2}Y\right),
\]
with exactly the ordering and factor in equation (28). The coefficient inside this internal divergence is quadratic in \(Y\), because \(C_Y\) is linear in \(Y\); the derivative acts only on \(B\).

One qualification was added during review. Equation (27) permits an arbitrary smooth positive \(K(B)\), so a commuting background alone does not imply equation (29). For example, replacing the actual frozen quadratic matrix by four times itself doubles \(\Omega\) and the left side of (29). The final source now explicitly assumes that the chosen \(K\) agrees at that commuting background with the actual frozen quadratic matrix of (19). Under precisely that condition, \(\Omega=I_8\otimes S^{1/2}\) in the root decomposition, it commutes with \(G_{\rm f}\), and equation (29) follows.

This is only a pointwise simplification on the commuting locus. It may not be differentiated in arbitrary internal matrix directions unless the relevant identity also holds for the chosen extension on an open neighborhood. The final source states that restriction explicitly. No amplitude-independent estimate of the resulting live term is proved by the frozen identity.

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The ordered open slice has \(Y_1=0\), total-traceless block coordinates, and no cross-amplitude restriction. |
| (2) | Pass | The unique ordered spectral subspace gives a smooth associated-bundle parametrization, including internal collisions. |
| (3) | Pass | The commutator maps have the stated real block and cross ranges, and \(S=A+D^*D\). |
| (4) | Pass | Orthogonality of block and cross parts gives the exact tangent metric. |
| (5) | Pass | The triangular inverse gives the exact dual norm for arbitrary Hilbert-space-valued covectors. |
| (6) | Pass | The positive complex determinant is the polynomial product of cross gaps. |
| (7) | Pass | The two real directions per complex entry give \(J=\mathfrak p^2\). |
| (8) | Pass | The determinant is harmonic for the actual total-trace-removed block Laplacian. |
| (9) | Pass | The Hermitian radial Laplacian has coefficient \(2\) in the full Hilbert–Schmidt normalization. |
| (10) | Pass | Harmonicity of each Vandermonde gives the radial conjugation identity. |
| (11) | Pass | External reduction gives finite orbital matrices, with all actual block and cross derivatives retained. |
| (12) | Pass | The density depends only on \(B_1\), where \(C_Y\) vanishes. |
| (13) | Pass | Integration by parts has the stated sign and a zero harmonic scalar term. |
| (14) | Pass | This is the actual flat-measure kinetic form, and the compact-core equality passes to Dirichlet closure. |
| (15) | Pass | The positive cross metric and derivative-containing orbital combination have the stated definitions. |
| (16) | Pass | Both Woodbury identities are valid without commuting \(A,D^*D\). |
| (17) | Pass | The pointwise complete-square identity retains the exact separate block kinetic coefficient. |
| (18) | Pass | Simultaneous diagonalization gives the physical root separation vectors and \(\mu_1>r\). |
| (19) | Pass | The transverse and longitudinal eigenvalues give \(G_\mu K_\mu=|\mu|^2I_8\). |
| (20) | Pass | The ordered factor \(\Omega G_{\rm f}^{-1/2}\) reproduces the actual quadratic potential. |
| (21) | Pass | Only position commutators enter the annihilation-square identity; noncommuting external generators cause no extra term. |
| (22) | Pass | Sixteen real bosonic modes per complex root give zero point \(8|\mu|\). |
| (23) | Pass | The complete cross fermion spectrum has the opposite vacuum energy and a positive excitation operator. |
| (24) | Pass | Three positive terms prove the frozen all-state cancellation, with arbitrary external charge. |
| (25) | Pass | The live shifted derivative retains the \(Y\)-linear internal differential term. |
| (26) | Pass | Exact adjoints convert the annihilation cross term to the stated scalar divergence. |
| (27) | Pass | The cross and internal vector-field coefficients have the correct matrix ordering. |
| (28) | Pass | The remaining energy term is the displayed internal divergence with coefficient \(1/2\). |
| (29) | Pass | The final explicit agreement condition on \(K\) makes the pointwise commuting simplification valid. |

The source and review passed checks for control bytes, trailing whitespace, balanced math delimiters, unique equation tags, local links, and anchors. The final review includes the positive-regulator paragraph and the corrected qualification before equation (29).

## Scope

The source proves exact broad-block coordinates, density removal, and kinetic identities for the actual ordered region, including arbitrary invariant open Dirichlet subdomains and arbitrary finite external representations. The original positive mass, full quartic potential, and full Yukawa multiplication operator remain.

Its zero-point theorem concerns the commuting coefficient-frozen fast model. The live internal divergence, noncommuting quadratic curvature, nonlinear normal terms, and remaining Yukawa coupling still require estimates before a broad-block heat comparison or a near-unit canonical internal Hamiltonian bound can follow. The source makes no such claim and draws no global thermal conclusion.
