# Ordered oblique block kinetic form

An ordered spectral gap in one matrix gives exact two-block coordinates with no internal amplitude restriction. On the slice with vanishing cross block in that matrix, the Euclidean kinetic form is a flat block term, a flat cross term, and one positive angular square. The slice density is the square of a harmonic invariant polynomial, so its unitary removal adds no scalar potential. At a commuting background, the coefficient-frozen fast operator retains its complete oscillator zero-point cancellation uniformly for every finite external gauge representation.

The last statement concerns a frozen operator. The actual angular square also contains a term linear in the cross coordinate and first order in the block coordinate. The final section identifies its exact annihilation-divergence expression without asserting a uniform bound for it.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian and real Hilbert--Schmidt normalization. Related inputs are the [ordered-gap inertia inverse](ordered-gap-inertia-inverse.md), [normal quadratic calculation](block-normal-quadratic.md), [external-charge convention](two-block-external-charge-heat.md), and [near-unit local heat comparison](near-unit-two-block-heat.md). No hypothesis from a scalar-center amplitude cone is imposed below.

The [independent review](ordered-oblique-block-kinetic-review.md) checks every numbered equation and the actual Dirichlet form domain.

## Ordered slice

Write \(N=p+q\), with \(p,q\ge1\), and let
\(H=S(U(p)\times U(q))\). Fix \(a\in\mathbb R\) and \(r>0\). Let \(\mathfrak b\) be the real space of block-diagonal Hermitian \(N\times N\) matrices with total trace zero, and let \(\mathfrak m_{\rm H}\) and \(\mathfrak m_{\rm A}\) be the real cross-block Hermitian and anti-Hermitian spaces. Every one of these spaces uses the full Hilbert--Schmidt norm.

The slice consists of

\[
X_1=B_1,\qquad X_j=B_j+Y_j\quad(2\le j\le9),
\qquad B_I\in\mathfrak b,\quad Y_j\in\mathfrak m_{\rm H},
\]
\[
B_1^+>(a+r/2)I_p,\qquad
B_1^-<(a-r/2)I_q.
\tag{1}
\]

Here \(B_I=B_I^+\oplus B_I^-\), and \(Y_1=0\) by definition. Internal eigenvalue collisions are allowed. All \(B_I\) and \(Y_j\), apart from the displayed ordering, can have arbitrary amplitude.

Let \(\mathscr S_{a,r}\) be this open slice. The map

\[
\Phi:G\times_H\mathscr S_{a,r}\longrightarrow
\mathscr U_{a,r},\qquad
[g;B,Y]\longmapsto g(B+Y)g^{-1},
\qquad G=SU(N),
\tag{2}
\]

is a smooth parametrization of the invariant open region where \(X_1\) has exactly \(p\) eigenvalues above \(a+r/2\), exactly \(q\) below \(a-r/2\), and none between. It is one-to-one on the associated bundle. Indeed, the upper spectral subspace of \(X_1\) is uniquely determined and varies smoothly; choosing an orthonormal frame for it and its orthogonal complement determines \(g\) up to \(H\), after which block compression determines every \(B_I\) and \(Y_j\). This also supplies the local smooth inverse. No smallness condition on \(Y\) is needed for this oblique coordinate statement.

We work either on this region or on any invariant open Dirichlet subdomain. All differential identities are first statements on its compact smooth core in these coordinates.

## Exact metric

At a body-frame point define maps on \(\mathfrak m_{\rm A}\) by

\[
L_IK=[K,B_I],\qquad
D K=(L_2K,\ldots,L_9K),\qquad
(C_YK)_1=0,\quad (C_YK)_j=[K,Y_j]\quad(j\ge2),
\]
\[
A=L_1^*L_1,\qquad
S=A+D^*D=\sum_{I=1}^9L_I^*L_I.
\tag{3}
\]

The range of \(D\) is the eightfold real cross space, and the range of \(C_Y\) is the block-coordinate space \(\mathfrak b^9\). Commutators of two cross matrices are block diagonal, which is why the latter range is correct.

For tangent variations \(H=(H_I)\in\mathfrak b^9\), \(Z=(Z_j)_{j=2}^9\), and \(K\in\mathfrak m_{\rm A}\), differentiation of (2) gives the exact metric

\[
\|\dot X\|^2
=\|H+C_YK\|^2+\|Z+DK\|^2+\|L_1K\|^2.
\tag{4}
\]

At a general coset section the block and cross differentials include the section's residual \(H\) connection. Formula (4), written in the body frame, is unchanged. The coordinate derivatives at fixed coset coordinate act on \(B,Y\); residual equivariance patches the formula between sections.

The ordered condition makes \(L_1\) invertible, with \(A\ge r^2I\). In the real Hilbert--Schmidt coframe dual to \((H,Z,K)\), denote the block, cross, and orbital covectors by \((\xi,\zeta,\ell)\). Inverting the triangular map in (4) gives

\[
\boxed{
\|\dot X^*(\xi,\zeta,\ell)\|^2
=\|\xi\|^2+\|\zeta\|^2
+\bigl\|A^{-1/2}(\ell-C_Y^*\xi-D^*\zeta)\bigr\|^2.
}
\tag{5}
\]

For example, let \(u=H+C_YK\), \(v=Z+DK\), and \(w=L_1K\). The covector becomes
\(\langle\xi,u\rangle+\langle\zeta,v\rangle+
\langle L_1^{-*}(\ell-C_Y^*\xi-D^*\zeta),w\rangle\),
which proves (5). The identity holds for Hilbert-space-valued covectors, with no commutativity assumption on their coefficient operators.

## Density and harmonic determinant

Let \(\lambda_1,\ldots,\lambda_p\) and \(\mu_1,\ldots,\mu_q\) be the eigenvalues of \(B_1^+\) and \(B_1^-\). Define the positive invariant polynomial

\[
\mathfrak p(B_1)
=\det_{\mathbb C}(B_1^+\,\cdot-\,\cdot\,B_1^-)
=\prod_{\alpha=1}^p\prod_{\beta=1}^q
(\lambda_\alpha-\mu_\beta)>0.
\tag{6}
\]

The determinant in (6) acts on complex rectangular \(p\times q\) matrices. It is a polynomial in the real matrix entries and remains smooth at internal eigenvalue collisions.

The triangular metric map in (4) shows that the Euclidean volume density is

\[
J(B_1)=|\det_{\mathbb R}L_1|
=\mathfrak p(B_1)^2,\qquad
dX=J(B_1)\,dB\,dY\,d\nu_{G/H}.
\tag{7}
\]

The fixed normalization of the invariant coset measure is absorbed in the coordinate isometry. Each complex cross entry has two real directions; \(L_1\) multiplies both by the same cross eigenvalue difference up to a common sign. This proves the square in (7), in the full real normalization. In particular \(J\) is independent of \(Y\) and of \(B_j\) for \(j\ge2\).

The key identity is

\[
\boxed{\Delta_{\mathfrak b}\mathfrak p(B_1)=0.}
\tag{8}
\]

To prove it, first assume the eigenvalues within each block are distinct. For a separately symmetric smooth function of those eigenvalues, the flat Hermitian matrix Laplacian is

\[
\Delta_{\rm block}f
=\sum_\alpha\partial_{\lambda_\alpha}^2f
+2\sum_{\alpha<\alpha'}
\frac{\partial_{\lambda_\alpha}f-\partial_{\lambda_{\alpha'}}f}
{\lambda_\alpha-\lambda_{\alpha'}}
+\sum_\beta\partial_{\mu_\beta}^2f
+2\sum_{\beta<\beta'}
\frac{\partial_{\mu_\beta}f-\partial_{\mu_{\beta'}}f}
{\mu_\beta-\mu_{\beta'}}.
\tag{9}
\]

The coefficient \(2\) follows by summing the two Hilbert--Schmidt orthonormal off-diagonal Hermitian directions for each internal eigenvalue pair. Put
\(v_+=\prod_{\alpha<\alpha'}(\lambda_\alpha-\lambda_{\alpha'})\),
\(v_-=\prod_{\beta<\beta'}(\mu_\beta-\mu_{\beta'})\), and let
\(\Delta_{\rm diag}\) be the sum of all eigenvalue second derivatives. Every Vandermonde polynomial is harmonic: its Laplacian is alternating of degree two below the minimum degree of a nonzero alternating polynomial. Therefore

\[
\Delta_{\rm diag}v_+=\Delta_{\rm diag}v_-=0,\qquad
\Delta_{\rm block}f
=(v_+v_-)^{-1}\Delta_{\rm diag}(v_+v_-f).
\tag{10}
\]

But \(v_+v_-\mathfrak p\) is the full \(N\)-variable Vandermonde, so (10) proves (8) on the distinct-eigenvalue set. Both \(\mathfrak p\) and its matrix-entry Laplacian are invariant polynomials; hence the identity extends across every internal collision by polynomial continuity. Finally \(\mathfrak p\) is invariant under a common scalar shift of both blocks. Its derivative in the removed total-trace direction is zero, so the full block-Hermitian Laplacian and the Laplacian on \(\mathfrak b\) agree on it. This establishes exactly the trace-removed identity (8).

## Physical kinetic form

Let \(R\) be a finite-dimensional unitary representation of \(SU(N)\), and reduce the canonical ambient kinetic form on
\((V_R^*\otimes L^2\otimes\mathcal F_N)^{SU(N)}\).
Use the co-moving fermion frame. The orbital covector on a reduced section is then a vector of finite Hermitian generators \(\boldsymbol\ell=(\ell_t)\), from the external and complete fermion representations, with the sign fixed by the convention for the body orbital derivative. The identity below is independent of that common sign convention. The reduced section still satisfies the full residual \(H\) equivariance condition.

Write \(P_B=-i\partial_B\) and \(P_Y=-i\partial_Y\) in fixed real orthonormal body coordinates. Before removing the density, (5) gives

\[
q_T[\psi]
=\frac1{2N}\int J\left(
\|P_B\psi\|^2+\|P_Y\psi\|^2
+\left\|A^{-1/2}
\left(\boldsymbol\ell\psi-C_Y^*P_B\psi-D^*P_Y\psi\right)\right\|^2
\right)\,dB\,dY.
\tag{11}
\]

Both kinetic derivatives act on the entire reduced section. No external generator is bounded or discarded.

Set \(f=\mathfrak p\psi\). The angular expression commutes with this scalar change of density:

\[
P_Y\mathfrak p=0,\qquad
\boldsymbol\ell\,\mathfrak p=\mathfrak p\,\boldsymbol\ell,\qquad
C_Y^*\nabla_B\mathfrak p=0.
\tag{12}
\]

The last identity holds because \(\mathfrak p\) depends only on \(B_1\), whereas the first component of \(C_Y\) vanishes. The block square has the exact integration-by-parts identity

\[
\int\mathfrak p^2
\left|\nabla_B(\mathfrak p^{-1}f)\right|^2
=\int|\nabla_Bf|^2
+\int\frac{\Delta_B\mathfrak p}{\mathfrak p}|f|^2
=\int|\nabla_Bf|^2.
\tag{13}
\]

Consequently the complete actual kinetic form in flat reduced measure is

\[
\boxed{
q_T[\mathfrak p^{-1}f]
=\frac1{2N}\int\left(
\|P_Bf\|^2+\|P_Yf\|^2
+\left\|A^{-1/2}
\left(\boldsymbol\ell f-C_Y^*P_Bf-D^*P_Yf\right)\right\|^2
\right)\,dB\,dY.
}
\tag{14}
\]

This is an equality of compact-core forms, including the lower-order density terms. It is not merely an identity of principal symbols. Since \(\mathfrak p\) is smooth and positive on the ordered region, multiplication by it is a unitary map from the weighted reduced space to the flat one and maps compact smooth cores bijectively. Equation (14) therefore extends to their corresponding Dirichlet form closures. Arbitrary invariant open Dirichlet subdomains are allowed; regularity of their boundary is not required.

The full potential and Yukawa multiplication operators remain \(V(B+Y)\) and \(F(B+Y)\). Block-cross orthogonality gives \(|B+Y|^2=|B|^2+|Y|^2\), so the original positive regulator remains \(Nm^2(|B|^2+|Y|^2)/2\), unchanged by the scalar density transformation even for broad blocks. No internal BFSS term has been replaced by an amplitude bound in (14).

## Exact momentum completion

Define the positive cross metric and the orbital combination

\[
G_{\rm f}=I+D A^{-1}D^*,\qquad
\Xi[f]=\boldsymbol\ell f-C_Y^*P_Bf.
\tag{15}
\]

Woodbury inversion gives

\[
G_{\rm f}^{-1}=I-DS^{-1}D^*,\qquad
G_{\rm f}^{-1}D A^{-1}=DS^{-1}.
\tag{16}
\]

At each point, completion of the cross covector square in (14) is exact:

\[
\boxed{
\|P_Yf\|^2+\|A^{-1/2}(\Xi[f]-D^*P_Yf)\|^2
=\left\|G_{\rm f}^{1/2}
\left(P_Yf-DS^{-1}\Xi[f]\right)\right\|^2
+\|S^{-1/2}\Xi[f]\|^2.
}
\tag{17}
\]

The objects \(\Xi[f]\) can contain internal derivatives and noncommuting finite generators. This causes no problem for the pointwise Hilbert-space square identity. Formula (17) retains the separate exact coefficient of \(\|P_Bf\|^2\); it does not remove the internal derivatives contained in its other two terms.

## Commuting frozen fast operator

Now fix a block background \(B\) such that the nine matrices within each block commute. Simultaneously diagonalize them within the two blocks, and let

\[
\mu_{\alpha\beta}
=b_\alpha^+-b_\beta^-\in\mathbb R^9,\qquad
\mu_{\alpha\beta,1}>r,\qquad
\omega_{\alpha\beta}=|\mu_{\alpha\beta}|.
\tag{18}
\]

In the coefficient-frozen fast model set \(C_Y=0\), keep \(B\) fixed, and let \(Y\) vary in its full eightfold cross space. This is the fast kinetic form at the base \(Y=0\), with the block derivative coupling frozen out. For either real orientation of one cross root, put \(v=(\mu_2,\ldots,\mu_9)\). Its kinetic and quadratic potential matrices are

\[
G_\mu=I_8+\frac{vv^{\mathsf T}}{\mu_1^2},\qquad
K_\mu=|\mu|^2I_8-vv^{\mathsf T},\qquad
G_\mu K_\mu=|\mu|^2I_8.
\tag{19}
\]

The potential is
\(\mu_1^2|Y|^2+\sum_{2\le i<j\le9}|\mu_iY_j-\mu_jY_i|^2\)
in each real orientation. Thus (19) keeps all eight frequencies equal to \(|\mu|\), even when \(|v|/|\mu_1|\) is arbitrarily large. Dropping the angular square instead leaves seven frequencies \(|\mu|\) and one \(|\mu_1|\), which loses the required cancellation.

In the full real cross space let \(K\) be the direct sum of the matrices \(K_\mu\), and put

\[
\Omega=(G_{\rm f}^{1/2}KG_{\rm f}^{1/2})^{1/2},\qquad
\Pi=P_Y-DS^{-1}\boldsymbol\ell,\qquad
\mathcal B=G_{\rm f}^{1/2}\Pi
-iN\Omega G_{\rm f}^{-1/2}Y.
\tag{20}
\]

All matrices depending on \(B\) in this formula are constant in the frozen cross coordinates and scalar on the external and fermion coefficient spaces. The vector \(DS^{-1}\boldsymbol\ell\) consists of Hermitian matrices on those coefficient spaces. Its components need not commute. Nevertheless

\[
[\Pi_i,Y_j]=-i\delta_{ij}I,\qquad
\frac{\|\Pi f\|_{G_{\rm f}}^2+N^2\|K^{1/2}Yf\|^2}{2N}
=\frac1{2N}\|\mathcal Bf\|^2
+\frac12\operatorname{Tr}_{\mathbb R}\Omega\,\|f\|^2.
\tag{21}
\]

Only the displayed position commutators enter the sum of the component annihilation squares. No identity for \([\Pi_i,\Pi_j]\) is used. The zero point is

\[
E_{\rm B}(B)=\frac12\operatorname{Tr}_{\mathbb R}\Omega
=8\sum_{\alpha=1}^p\sum_{\beta=1}^q\omega_{\alpha\beta}.
\tag{22}
\]

On the complex rectangular cross color space, the one-particle fermion matrix is
\(\sum_I\Gamma^I\otimes(B_I^+\,\cdot-\,\cdot\,B_I^-)\).
For each root its eigenvalues are \(+\omega\) and \(-\omega\), each with multiplicity eight. The complete cross Fock operator thus has ground energy \(-E_{\rm B}\), and

\[
F_{\rm exc}(B):=F_{\rm cross}(B)+E_{\rm B}(B)\ge0.
\tag{23}
\]

Combining (17) with \(C_Y=0\), (21), and (23) gives the frozen all-state identity

\[
\boxed{
H_{\rm fast}^{\rm frozen}(B,\boldsymbol\ell)
=\frac1{2N}\mathcal B^*\mathcal B
+\frac1{2N}\boldsymbol\ell^*S^{-1}\boldsymbol\ell
+F_{\rm exc}(B)\ge0.
}
\tag{24}
\]

Here the left side includes the frozen quadratic bosonic kinetic and potential and the complete cross fermion operator. The auxiliary external representation and the internal fermion factor may be present throughout. Their orbital generators can mix fermion subspaces: (21) holds on the entire coefficient space, and (23) is an operator inequality there. No commutation between \(\mathcal B\), \(\boldsymbol\ell\), and \(F_{\rm exc}\), and no external Casimir bound, is required for (24).

## Live moving term

Equation (24) does not imply a lower bound for the actual operator obtained by keeping \(C_Y^*P_B\). In (17) the live shifted cross derivative is

\[
\Pi_{\rm live}
=P_Y-DS^{-1}\boldsymbol\ell
+DS^{-1}C_Y^*P_B.
\tag{25}
\]

It differentiates \(B\)-dependent oscillator coefficients. It cannot be replaced by the frozen \(\Pi\) on the grounds that the remaining square in (17) is nonnegative.

There is an exact way to display the missing term. For real smooth coefficient vector fields \(V_j=(V_j^\mu)\), Hermitian finite coefficient matrices \(\mathscr A_j\), and real scalar multipliers \(M_j\), set
\(L_j=\sum_\mu V_j^\mu(-i\partial_\mu)+\mathscr A_j\).
On a compact flat-measure core,

\[
\sum_j\|(L_j-iM_j)f\|^2
=\sum_j\left(\|L_jf\|^2+\|M_jf\|^2\right)
-\int\sum_j\operatorname{div}(V_jM_j)|f|^2.
\tag{26}
\]

Indeed \(L_j^*=L_j-i\operatorname{div}V_j\), and
\(iM_jL_j-iL_j^*M_j=-\operatorname{div}(V_jM_j)\).
The finite coefficient matrix commutes with the scalar \(M_j\), so it adds no term. This calculation retains adjoints; an unsymmetrized formal commutator would miss part of the divergence.

For any smooth positive real cross quadratic matrix \(K(B)\) on a parameter patch, define \(\Omega(B)\) by the first expression in (20). Use

\[
L=G_{\rm f}^{1/2}\Pi_{\rm live},\qquad
M=N\Omega G_{\rm f}^{-1/2}Y,\qquad
V_B=G_{\rm f}^{1/2}DS^{-1}C_Y^*.
\tag{27}
\]

The \(Y\)-divergence in (26) is \(N\operatorname{Tr}_{\mathbb R}\Omega\). The remaining scalar multiplication term in the oscillator energy is exactly

\[
\boxed{
\mathcal V_{\rm move}(B,Y)
=\frac1{2N}\operatorname{div}_B(V_B^*M)
=\frac12\operatorname{div}_B
\left(C_YS^{-1}D^*G_{\rm f}^{1/2}
\Omega G_{\rm f}^{-1/2}Y\right).
}
\tag{28}
\]

It is quadratic in \(Y\). Thus the first-order internal operators in the annihilation cross term cancel into a divergence, rather than leaving an external-generator error.

If the chosen \(K(B)\) agrees at a commuting background with the actual frozen quadratic matrix in (19), then \(\Omega=I_8\otimes S^{1/2}\) in the root decomposition, and the coefficient inside the last divergence has the pointwise simplification

\[
C_YS^{-1}D^*G_{\rm f}^{1/2}\Omega G_{\rm f}^{-1/2}Y
=C_YS^{-1/2}D^*Y.
\tag{29}
\]

One must not differentiate (29) in arbitrary internal matrix directions unless the equality has been established on an open neighborhood with the chosen noncommuting extension of \(K\). The commuting locus is not such a neighborhood. Its off-locus derivatives, the actual noncommuting quadratic curvature, and the remaining nonlinear and Yukawa terms are not estimated here.

## Scope

The exact coordinate and kinetic results (1)–(17) hold for broad ordered blocks and arbitrary cross amplitude. They include internal collisions and the full external representation. Equations (18)–(24) prove positivity and complete fast zero-point cancellation for the commuting coefficient-frozen model. Equations (25)–(29) locate an explicit live multiplication term whose uniform control is still required.

No Schatten-endpoint estimate for the moving normal projection is inferred from the [ordered-gap inertia inverse](ordered-gap-inertia-inverse.md#physical-scope). In particular, an inverse bound alone does not replace the amplitude-dependent normal-frame estimates of the earlier heat theorem. This note supplies no broad-block heat factorization, no comparison retaining a complete canonical internal BFSS operator on the live domain, and no global thermal conclusion.
