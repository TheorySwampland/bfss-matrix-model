# Native screen Ward identity

The native determinant screen has an exact simultaneous-color Ward identity after its full operator Gram normalization. This identity preserves the flavor average, the fermion representation, and arbitrary external correlations. Its normalized connection and remaining positive derivative form can also be written exactly. Covariance alone does not bound either term by the desired \(nq/a^2\) scale.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Native screen energy](native-screen-energy.md), and [Adaptive partial screen](radial-screen-control.md) were read. The notation below distinguishes the input carrier, the fixed reference coordinates, and the physical normal frame. No old source or canonical result is changed.

Equations (1)–(22), their local regularity statement, and the full scope distinction pass the [independent review](native-screen-ward-review.md).

## Native operator

Use the actual dimensions \(r=8q\), \(s=9q\), \(9q\le n\), and \(p=2s\). Let \(A\) range over an open positive-gap corner region, and let
\[
V(A):M_{n,r}\longrightarrow M_{n,s},
\qquad V(A)^*V(A)=I
\tag{1}
\]
be the smooth normal frame. For \(U\in SU(n)\), write \(A^U=(UA_IU^*)_I\). Its covariance is
\[
V(A^U)(UY)=U\,V(A)Y.
\tag{2}
\]
Fix \(a>0\) and use precisely the native real weight
\[
w_A(Y)=
\det\!\left(I_s-(V(A)Y)^*V(A)Y/a^2\right)^{p/2}
\mathbf1_{\{\|V(A)Y\|_{\mathrm{op}}<a\}}.
\tag{3}
\]
In particular, (2) and left-unitary invariance of the determinant give \(w_{A^U}(UY)=w_A(Y)\).

Let \(E\) be the prescribed finite carrier, with unitary color representation \(\rho_E\), and retain its complete fermion target \(\mathcal F\), with color representation \(\rho_{\mathcal F}\). Let \(P_g(Y):E\to\mathcal F\) be the right-flavor-rotated polynomial evaluation map, \(g\in U(r)\). Right flavor rotations commute with left color, so the common intertwining identity is
\[
P_g(UY)=\rho_{\mathcal F}(U)P_g(Y)\rho_E(U)^*.
\tag{4}
\]
Use normalized Haar measure in \(g\), complex Lebesgue measure in \(Y\), and the fixed Hilbert space
\[
\mathscr H=L^2\!\left(U(r)\times M_{n,r},\,dg\,dY;\mathcal F\right).
\]
The stacked native operator, its Gram, and its normalized isometry are
\[
\begin{aligned}
(\mathsf B(A)e)_g(Y)&=w_A(Y)P_g(Y)e,\\
\mathsf G(A)&=\mathsf B(A)^*\mathsf B(A),\\
\mathsf H(A)&=\mathsf G(A)^{1/2},\\
\mathsf J(A)&=\mathsf B(A)\mathsf H(A)^{-1},
\qquad \mathsf J(A)^*\mathsf J(A)=I_E.
\end{aligned}
\tag{5}
\]
This \(\mathsf G\) is the full operator Gram from native source equation (14); it is not replaced by a scalar or a product of separate Schur Grams.

The carrier evaluation is injective as a polynomial map. The weight is strictly positive on a Hilbert–Schmidt ball about zero. A nonzero polynomial cannot vanish almost everywhere on such a ball, so \(\mathsf G(A)>0\) at every base point. All coordinates in the support satisfy \(\|Y\|_{\mathrm{HS}}\le a\sqrt s\). At the actual exponent \(p/2=s\ge9\), the weight and its first base derivative vanish at the moving boundary. Polynomial domination on this common compact support justifies continuous first base differentiation of (5), locally in \(A\). The Gram inverse and square root are consequently continuously differentiable wherever the finite-dimensional Gram is positive. For the finite-dimensional Gram functions \(\mathsf G,\mathsf H\) and their inverses, color-orbit derivatives of all orders follow directly from their finite-dimensional conjugation laws below. No all-orders differentiability of \(\mathsf B\) or \(\mathsf J\) as target-Hilbert-space-valued maps is asserted; the calculations use their continuous first derivatives. These statements give existence and local regularity, not a uniform lower Gram bound.

## Finite covariance

On the target define the fixed-coordinate unitary representation
\[
(\mathcal U(U)f)_g(Y)
=\rho_{\mathcal F}(U)f_g(U^*Y).
\]
Equations (2)–(4) imply the exact identities
\[
\begin{aligned}
\mathsf B(A^U)&=\mathcal U(U)\mathsf B(A)\rho_E(U)^*,\\
\mathsf G(A^U)&=\rho_E(U)\mathsf G(A)\rho_E(U)^*,\\
\mathsf H(A^U)&=\rho_E(U)\mathsf H(A)\rho_E(U)^*,\\
\mathsf J(A^U)&=\mathcal U(U)\mathsf J(A)\rho_E(U)^*.
\end{aligned}
\tag{6}
\]
For example, the first line follows by evaluating its right side at \((g,Y)\), using the intertwining identity for \(P_g(U^*Y)\), and then using the weight covariance. The Gram and inverse-square-root transformations then follow by adjoints and finite-dimensional spectral calculus. The flavor variable is retained throughout and need not be changed in these formulas.

## Differential Ward identity

Let \(t\in\mathfrak{su}(n)\) be anti-Hermitian. Define the real corner vector field, reference-coordinate vector field, and representation generators by
\[
X_t(A)=([t,A_I])_I,\qquad
\mathscr L_t f(Y)=D_Yf[tY],\qquad
\tau_E(t)=d\rho_E(t),\qquad
\tau_{\mathcal F}(t)=d\rho_{\mathcal F}(t).
\tag{7}
\]
Both representation generators are anti-Hermitian. The derivative of \(\mathcal U(e^{ut})\) is
\(\mathcal S_t=\tau_{\mathcal F}(t)-\mathscr L_t\).
Differentiating (6) gives
\[
\begin{aligned}
D_{X_t}\mathsf B&=\mathcal S_t\mathsf B-\mathsf B\tau_E(t),\\
D_{X_t}\mathsf G&=[\tau_E(t),\mathsf G],\\
D_{X_t}\mathsf H&=[\tau_E(t),\mathsf H],\\
D_{X_t}\mathsf J&=\mathcal S_t\mathsf J-\mathsf J\tau_E(t).
\end{aligned}
\tag{8}
\]
In particular the normalized component map obeys
\[
\boxed{\quad
(D_{X_t}+\mathscr L_t)\mathsf J_g
=\tau_{\mathcal F}(t)\mathsf J_g-\mathsf J_g\tau_E(t).
\quad}
\tag{9}
\]
For every differentiable coefficient section \(\xi(A)\in E\),
\[
\boxed{\quad
(D_{X_t}+\mathscr L_t)(\mathsf J_g\xi)
=\tau_{\mathcal F}(t)\mathsf J_g\xi
+\mathsf J_g(D_{X_t}\xi-\tau_E(t)\xi).
\quad}
\tag{10}
\]
The formulas tensor with the identity on any external Hilbert space. Thus they hold for entangled corner fermions, multiplicity spaces, purifications, and density matrices through their quadratic forms. No product-state assumption occurs.

If an external corner fermion generator \(\tau_{\mathrm c}(t)\) is retained and the coefficient section obeys the input singlet equation \(D_{X_t}\xi=(\tau_E(t)+\tau_{\mathrm c}(t))\xi\), then (10) becomes the output singlet equation
\((D_{X_t}+\mathscr L_t)(\mathsf J_g\xi)
=(\tau_{\mathcal F}(t)+\tau_{\mathrm c}(t))\mathsf J_g\xi\).
This verifies simultaneous covariance. It is not an estimate of either kinetic energy.

## Gram connection

For a general real base variation \(v\), only the real weight in \(\mathsf B\) depends on \(A\). Hence
\[
\mathsf B^*D_v\mathsf B
=\int w_A(D_vw_A)P_g^*P_g\,dY\,dg
=\frac12D_v\mathsf G.
\tag{11}
\]
This is a self-adjoint operator identity, including all matrix entries and correlations. Define the induced connection
\(\alpha_v=\mathsf J^*D_v\mathsf J\).
Differentiating (5), using (11), and using
\(D_v\mathsf G=\mathsf H(D_v\mathsf H)+(D_v\mathsf H)\mathsf H\), gives
\[
\begin{aligned}
\alpha_v
&=\frac12\mathsf H^{-1}(D_v\mathsf G)\mathsf H^{-1}
+\mathsf H D_v\mathsf H^{-1}\\
&=\boxed{\frac12[\mathsf H^{-1},D_v\mathsf H]}.
\end{aligned}
\tag{12}
\]
The result is anti-Hermitian, as required by differentiating \(\mathsf J^*\mathsf J=I\). It generally does not vanish.

Along a color orbit, (8) makes (12) entirely explicit:
\[
\boxed{\quad
\alpha_{X_t}
=\frac12\left(
\mathsf H^{-1}\tau_E(t)\mathsf H+
\mathsf H\tau_E(t)\mathsf H^{-1}
-2\tau_E(t)\right).
\quad}
\tag{13}
\]
Equivalently,
\[
\mathsf J^*\mathcal S_t\mathsf J
=\frac12\left(
\mathsf H^{-1}\tau_E(t)\mathsf H+
\mathsf H\tau_E(t)\mathsf H^{-1}\right).
\tag{14}
\]
Thus the compressed target generator is not generally the original unitary carrier generator.

In an eigenbasis \(\mathsf H=\operatorname{diag}(h_i)\), \(h_i>0\), equation (13) reads
\[
(\alpha_{X_t})_{ij}
=\frac{(h_i-h_j)^2}{2h_ih_j}\,
(\tau_E(t))_{ij}.
\tag{15}
\]
This coefficient is exact. A charge bound on \(\tau_E\), without information about the native Gram or the relevant correlations, does not control it. For example the abstract choice \(\mathsf H=\operatorname{diag}(\varepsilon,1)\) and a fixed nonzero off-diagonal anti-Hermitian generator makes the coefficient grow as \(1/(2\varepsilon)\). This algebraic observation does not assert that a specific native carrier realizes that Gram; it identifies information which covariance alone does not supply.

## Remaining derivative form

Let \(\Pi=\mathsf J\mathsf J^*\) be the target range projection, and define
\[
\beta_v=(I-\Pi)D_v\mathsf J,\qquad
\mathsf M_v=(D_v\mathsf B)^*D_v\mathsf B
=\int(D_vw_A)^2P_g^*P_g\,dY\,dg.
\]
The derivative of \(\mathsf H^{-1}\) is killed by \(I-\Pi\). Using (11) therefore yields
\[
\boxed{\quad
\beta_v^*\beta_v
=\mathsf H^{-1}
\left[
\mathsf M_v-\frac14(D_v\mathsf G)\mathsf G^{-1}(D_v\mathsf G)
\right]\mathsf H^{-1}\ge0.
\quad}
\tag{16}
\]
Positivity follows directly from the range projection, rather than from a commuting-matrix estimate. On a color orbit, it also equals
\(\mathsf J^*\mathcal S_t^*(I-\Pi)\mathcal S_t\mathsf J\).

For every coefficient section, the range and its orthogonal complement give the exact decomposition
\[
\boxed{\quad
\|D_v(\mathsf J\xi)\|_{\mathscr H}^2
=\|D_v\xi+\alpha_v\xi\|_E^2
+\|\beta_v\xi\|_{\mathscr H}^2.
\quad}
\tag{17}
\]
All three terms retain the actual operator Gram. In particular, replacing \(\mathsf J\) by a pointwise scalar normalization would change the connection and the positive remainder.

For orthonormal real corner coordinate directions \(v_j\), multiply (17) by \(1/(2M)\), sum, and integrate in \(A\). On smooth compactly supported coefficient sections, the elementary quadratic inequality gives
\[
\begin{aligned}
T_A(\mathsf J\xi)
\le{}&(1+\eta)T_A(\xi)\\
&+\frac1{2M}\int
\sum_j\left[
(1+\eta^{-1})\|\alpha_{v_j}\xi\|^2+
\|\beta_{v_j}\xi\|^2
\right]\,dA,
\qquad \eta>0.
\end{aligned}
\tag{18}
\]
The same estimate holds with an external tensor factor and extends whenever the displayed forms are finite. A bound of order \(C(1+\eta^{-1})nq/a^2\) would follow from an appropriate bound on the last line. Equations (8)–(16) are identities and do not furnish that bound.

For tangent directions to a color orbit, the Euclidean corner metric must also be retained. If \(t_a\) is a real trace-orthonormal Lie algebra basis, let
\(\Gamma_{ab}(A)=\langle X_{t_a}(A),X_{t_b}(A)\rangle_{\mathrm{HS}}\).
The tangent kinetic form uses \(\Gamma^+\), its Moore--Penrose inverse:
\[
\|\nabla_{\mathrm{tan}}\zeta\|^2
=\sum_{a,b}\Gamma^+_{ab}\,
\operatorname{Re}\langle D_{X_{t_a}}\zeta,D_{X_{t_b}}\zeta\rangle.
\tag{19}
\]
This follows by the finite-dimensional least-squares formula for the spanning vector fields. At a stabilizer, zero vector fields have zero directional derivative. An unweighted sum of color Casimirs cannot be substituted for (19) without an additional orbit-metric estimate.

## Polynomial-gradient distinction

The derivative isolated by native source equations (14)–(16) is the full Euclidean derivative of \(P_g\) in the reference variable. Differentiating (4) only gives its color-angular part:
\[
\mathscr L_tP_g
=\tau_{\mathcal F}(t)P_g-P_g\tau_E(t),
\]
\[
\boxed{\quad
w_A(\mathscr L_tP_g)\mathsf H^{-1}\xi
=\tau_{\mathcal F}(t)\mathsf J_g\xi
-\mathsf J_g\mathsf H\tau_E(t)\mathsf H^{-1}\xi.
\quad}
\tag{20}
\]
The conjugated carrier generator on the right need not be anti-Hermitian in the original carrier norm. The derivative of the full normalized wavefunction also contains the weight derivative; (9) includes it exactly.

The distinction has a simple metric expression. For a trace-orthonormal anti-Hermitian color basis, the map \(t\mapsto tY\) has operator norm at most \(\|Y\|_{\mathrm{op}}\) from its real Hilbert–Schmidt domain to the reference coordinate space. Thus, pointwise,
\[
\sum_a(\mathscr L_{t_a}P_g)^*(\mathscr L_{t_a}P_g)
\le\|Y\|_{\mathrm{op}}^2
\sum_j(\partial_{Y_j}P_g)^*(\partial_{Y_j}P_g)
\le s a^2
\sum_j(\partial_{Y_j}P_g)^*(\partial_{Y_j}P_g)
\quad\text{on the native support}.
\tag{21}
\]
Here \(Y_j\) are orthonormal real coordinate directions, and the inequalities are operator inequalities on \(E\), as is seen by applying them to any carrier vector. The last inequality uses only \(\|Y\|_{\mathrm{HS}}=\|V(A)Y\|_{\mathrm{HS}}\le a\sqrt s\). Its direction is not an upper bound on the full gradient in terms of the color generators. The color fields also omit variations changing \(Y^*Y\).

Even in the auxiliary case of a scalar fermion target and an irreducible bosonic carrier, retaining the Gram is essential. If \(\sum_a-\tau_E(t_a)^2=C_EI\), the color-angular weighted form and orbit Laplacian satisfy the exact identity
\[
\begin{aligned}
\mathsf C_{\mathrm{pol}}
&:=\sum_a\int w_A^2(\mathscr L_{t_a}P_g)^*
(\mathscr L_{t_a}P_g)\,dY\,dg\\
&=\sum_a\tau_E(t_a)^*\mathsf G\tau_E(t_a)
=C_E\mathsf G+\frac12\sum_aD_{X_{t_a}}^2\mathsf G.
\end{aligned}
\tag{22}
\]
The last equality follows by twice differentiating (8) and expanding the double commutator. For the actual nontrivial fermion target, (20) must instead be used with every fermion term retained. Equation (22) is not asserted for that target after discarding those terms.

The identities do preserve the full joint color covariance and allow integrations by parts when their actual domains and all resulting Gram derivatives are controlled. They do not justify transferring the complete weighted polynomial-gradient energy to the input corner kinetic form with coefficient \(1+\eta\) and remainder \(C\eta^{-1}nq/a^2\). Equation (18), together with (16), records the derivative form that such an argument must estimate or cancel in the actual correlated input.

## Coordinate scope

All target derivatives above use fixed reference coordinates \(Y\), fixed Lebesgue measure, and the direct-integral flavor label. In those coordinates \(\mathsf B=w_AP_g\) depends on \(A\) only through a real weight; this is exactly the hypothesis behind (11). A later pullback to physical normal coordinates \(Z=V(A)Y\) introduces the derivative of \(V\) and its normal connection. A tube half-density introduces its own base derivatives as well. Those terms are not contained in \(\mathsf M_v\) or in (18), and (11) must not be applied to a modified map which already includes an additional \(A\)-dependent unitary or density factor.

The result is an exact Gram-normalized Ward calculation and derivative decomposition. It neither proves the missing native charged energy bound nor supplies the complete physical screen, entropy comparison, or any prescribed BFSS limit.
