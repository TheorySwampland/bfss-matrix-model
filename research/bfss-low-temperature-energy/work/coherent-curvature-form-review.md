# Coherent curvature form review

The complete [coherent curvature source](coherent-curvature-form.md), equations (1)–(34), passes independent review. Its deformed supercharge identity controls the signed curvature by the complete canonical child energy. Its fermion completion is an operator inequality on the full fermion space, and the stated row and column cap makes both remainders extensive. The final comparison retains the exact live angular square. This is a local compact-core form theorem; it does not establish fast zero-point cancellation, a local heat bound, or global coverage by the cap.

The review checked the normalization against the [operator audit](operator-audit.md#positivity), the exact potential and one-particle decomposition against [ordered scalar block energy](ordered-scalar-block-energy.md), the physical kinetic identity against [ordered oblique block kinetic form](ordered-oblique-block-kinetic.md#physical-kinetic-form), and the deterministic cap constants against [cross operator cap](cross-operator-cap.md#quartic-estimate).

## Variable and fermion space

Source equations (1)–(5) use the full block-diagonal traceless color algebra, including its one-dimensional relative center. Its real dimension is \(p^2+q^2-1\), while the cross color dimension is \(2pq\). The sixteen Majoranas per color therefore give slow and fast fermion dimensions \(2^{8(p^2+q^2-1)}\) and \(2^{16pq}\), respectively. The relative center contributes nine free coordinates and a 256-dimensional fermion factor. These counts include the rank-one child cases.

Both \(-i[B_I,B_J]\) and \(-i[Y_I,Y_J]\) are Hermitian block-diagonal matrices. The former has zero relative-center coefficient, while the latter need not. Including this color direction is necessary for the identity between the coefficient sum and the full cross quartic. Block scalar means drop out of the internal potential and slow Yukawa operator. Consequently \(H_{\rm ch}\) contains both complete child Hamiltonians with ambient normalization \(N\), their free relative center, and the full child fermion factors. It makes no child-singlet projection.

The independent cross variables are the raw axial coordinates \(Y_2,\ldots,Y_9\), held fixed under every block derivative. This is the essential coordinate hypothesis in the supercharge argument. Correlation of these coordinates with the block variables or fermions places no restriction on the proof.

## Supercharge identity

Source equations (6)–(12) have the correct unordered-pair normalization. With the convention \(\{\psi,\psi\}=1\) for each real Majorana, the kinetic and multiplication Clifford contractions give

\[
\frac1{16}\sum_\alpha K_\alpha^2=T_B,
\qquad
\frac1{16}\sum_\alpha W_\alpha(\lambda)^2
=\frac N2\sum_{I<J,a}
\bigl(\mathcal F_{IJ}^a+\lambda\mathcal Q_{IJ}^a\bigr)^2.
\tag{1}
\]

All multiplication coefficients commute. The anticommutator of the Majorana coefficients of \(K\) and \(W\) contracts to \(\operatorname{Tr}((\Gamma^I)^T\Gamma^{JK})=0\), so the first-order differential term vanishes after summation over the supercharge label. The derivative \(\partial_B\mathcal Q\) is zero in the specified coordinates. The remaining derivative of \(\mathcal F\), using \(\sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J\), is exactly \(16F_{\rm s}\), with the sign in source equation (5). The relative central direction does not change this calculation, because its structure constants vanish.

It follows that the sixteen symmetric supercharges give the source identity for every real \(\lambda\), on the unrestricted compact smooth core before a gauge projection. A traced identity suffices; the argument does not assume an untraced supersymmetry algebra for the deformed charges. The fast fermion space and any finite external factors can remain correlated spectators.

## Coherent child comparison

Source equations (13)–(17) follow from the nonnegative real quadratic

\[
h+\lambda c+\lambda^2v
=\frac1{16}\sum_\alpha\|Q_\alpha(\lambda)f\|^2,
\qquad
|c|\le2\sqrt{hv},
\qquad
h+c+v\ge(1-\varepsilon)h
-\frac{1-\varepsilon}{\varepsilon}v.
\tag{2}
\]

Here \(h=q_{H_{\rm ch}}[f]\), \(c=\langle f,\mathcal R_{\rm curv}f\rangle\), and \(v=\langle f,V_Yf\rangle\). The final inequality assumes \(0<\varepsilon<1\). No normalization of \(f\) is needed. If \(v=0\), nonnegativity for both signs of \(\lambda\) forces \(c=0\); the source correctly handles this case without division.

The retained energy scales the child kinetic, quartic, and slow Yukawa terms together. This is the substantive content of the comparison. A Cauchy estimate using only \(V_{\rm int}\) would not give it. All inequalities are for the same joint vector, so no conditional fermion vacuum or product-state assumption enters.

## Physical ordered form

Source equations (18)–(22) correctly insert the comparison into the actual ordered-coordinate form. The harmonic square-root density has no scalar correction. Its gradient depends only on the distinguished block coordinate, whereas the first component of \(C_Y\) vanishes. The angular derivative therefore commutes with the density change as stated in the kinetic source.

The full retained angular form is

\[
q_{\rm ang}[f]
=\frac1{2N}\int
\left\|A^{-1/2}
\bigl(\boldsymbol\ell f-C_Y^*P_Bf-D^*P_Yf\bigr)
\right\|^2\,dB\,dY.
\tag{3}
\]

Its block derivative remains live. The complete finite orbital covector includes the fermion and external representation generators. Neither a commuting-background restriction nor a coefficient-frozen fast metric is introduced. The separate flat block kinetic term is exactly the term used in \(H_{\rm ch}\).

The block/cross parity decomposition of the potential gives \(V_{\rm int}+V_{\rm lin}+\mathcal R_{\rm curv}+V_Y\). The fermion multiplication gives \(F_{\rm s}+F_{\rm f}+F(Y)\). Block/cross orthogonality gives the two scalar mass terms with their complete coefficients. Thus applying (2) to this exact decomposition changes only the coherent child-curvature combination. Residual block equivariance is preserved, and arbitrary invariant open Dirichlet subdomains are allowed at the compact-core level.

## Complete fermion comparison

Source equations (23)–(29) pass with the stated weighted constant. The ordered rectangular Dirac operator obeys \(\{\Gamma^1,h\}=2D_1\), where \(D_1\ge rI\). Taking its expectation in each normalized eigenvector gives \(|\lambda|\ge r\). The opposite cross orientation has the same absolute spectrum, so the full fast one-particle matrix satisfies \(|\mathscr A|\ge rI\), without a bound on any other block amplitude.

The exact one-particle and color trace normalization is

\[
2\|\mathscr C(Y)\|_{\rm HS}^2
=\operatorname{Tr}\mathscr D(Y)^2
=32N|Y|^2,
\qquad
\epsilon_{\rm f}=-\frac14\operatorname{Tr}|\mathscr A|.
\tag{4}
\]

In real orthonormal fast Majoranas, each positive frequency contributes \(\omega_j(c_j^*c_j-1/2)\). Thus \(F_{\rm ex}=\sum_j\omega_jc_j^*c_j\). Because \(F(Y)\) is off diagonal in slow/fast color parity, it is precisely the sum of the mixed bilinears in source equation (26).

With \(c=(\gamma_1+i\gamma_2)/\sqrt2\), \(\zeta_a=\sum_\mu L_{a\mu}\xi_\mu\), and \(\ell=(i\zeta_1-\zeta_2)/\sqrt2\), odd anticommutation gives

\[
c^*\ell+\ell^*c=i\gamma_1\zeta_1+i\gamma_2\zeta_2,
\qquad
\eta\omega c^*c+c^*\ell+\ell^*c
=\eta\omega\left(c+\frac\ell{\eta\omega}\right)^*
\left(c+\frac\ell{\eta\omega}\right)
-\frac{\ell^*\ell}{\eta\omega}.
\tag{5}
\]

The square is positive without any canonical anticommutation requirement on its shifted operator. For every slow/fast joint vector, the Hilbert-space triangle inequality and the slow Majorana normalization imply

\[
\ell^*\ell\le\zeta_1^2+\zeta_2^2
=\frac12\sum_\mu(L_{1\mu}^2+L_{2\mu}^2)I.
\tag{6}
\]

Each \(\omega_j^{-1}\) weights both real rows of its fast pair. Summing (5)–(6) therefore gives exactly the trace remainder \(\operatorname{Tr}(\mathscr C^*|\mathscr A|^{-1}\mathscr C)/(2\eta)\), followed by \(8N|Y|^2/(\eta r)\). This is a full-Fock operator bound and leaves \(F_{\rm s}\) untouched. The basis is used only at a fixed point to prove a multiplication inequality; no change of basis is applied to a block derivative, so no derivative connection has been suppressed. Spectral crossings do not affect the argument.

Source equation (30) follows by spending \(\eta F_{\rm ex}\) in this bound. The complete scalar fast minimum remains, together with \((1-\eta)F_{\rm ex}\). The entire child energy and angular square retain the coefficients already established in (22).

## Cap constant

Source equations (31)–(33) correctly assume both row and column operator caps. With \(\kappa=L^2/r\), \(Q=\sum_iY_i^2\), and \(p\ge q\), the cap gives \(\operatorname{Tr}Q^2\le2q\kappa^2\) and \(|Y|^2\le2q\kappa\). The independent algebraic estimate is

\[
\sum_{i<j}\|[Y_i,Y_j]\|_{\rm HS}^2
\le2\left(1-\frac1s\right)\operatorname{Tr}Q^2,
\qquad
V_Y\le2Nq\left(1-\frac1s\right)\frac{L^4}{r^2}.
\tag{7}
\]

It follows by retaining the diagonal anticommutator squares and applying Hilbert--Schmidt Cauchy--Schwarz to \(Q=\sum_iY_i^2\). For \(s=1\), both the quartic and its bound vanish. Combining (7) with the quadratic Yukawa remainder gives

\[
E_{\rm cap}
=\frac{Nq}{r^2}
\left[
2\left(1-\frac1s\right)\frac{1-\varepsilon}{\varepsilon}L^4
+\frac{16}{\eta}L^2
\right]
\le\frac{pq}{r^2}
\left[
4\left(1-\frac1s\right)\frac{1-\varepsilon}{\varepsilon}L^4
+\frac{32}{\eta}L^2
\right].
\tag{8}
\]

The last inequality uses \(N=p+q\le2p\). The source correctly retains the actual ambient normalization at nested splits instead of applying this replacement to a larger ambient coefficient. The final error is extensive for fixed cap and comparison parameters. The rank-one example in the cap source confirms that the older aggregate Hilbert--Schmidt cap does not imply this domain with a uniform \(L\). Hence the local estimate supplies no covering assertion.

## Form domain and scope

Each supercharge is symmetric on the flat compact core and therefore closable. The finite column of supercharges is closable as well, and its graph closure defines the nonnegative supercharge form. On the common finite form domain of \(H_{\rm ch}\) and \(V_Y\), the source defines the curvature extension through \(U_\alpha=W_\alpha(1)-W_\alpha(0)\). Its normalization gives

\[
\left|\frac18\operatorname{Re}\sum_\alpha
\langle Q_\alpha(0)f,U_\alpha f\rangle\right|
\le\frac18
\left(16q_{H_{\rm ch}}[f]\right)^{1/2}
\left(16\langle f,V_Yf\rangle\right)^{1/2}
=2\sqrt{q_{H_{\rm ch}}[f]\langle f,V_Yf\rangle}.
\tag{9}
\]

Polarization gives a continuous mixed form in the common form norm. It agrees with multiplication by \(\mathcal R_{\rm curv}\) on the compact core. The source correctly requires integrability for a literal multiplication interpretation beyond that core; it does not infer separate kinetic or quartic control from supersymmetric child energy alone.

A compactly supported smooth physical test function on an open ordered domain extends by zero to a smooth compactly supported function in the full flat variables. This justifies the algebraic comparison even when the ordered domain depends jointly on \(B,Y\). Extending the complete physical lower comparison beyond that core still requires control of its remaining signed fast terms, as the source states.

Finally, a moving true normal frame would generally make \(\partial_B\mathcal Q\ne0\) and change the mixed supercharge calculation. The proved identity uses fixed raw coordinates. The result therefore closes the stated coherent-curvature and full-Fock multiplication comparisons on the specified cap while leaving the live fast heat problem and the global thermal problem open.
