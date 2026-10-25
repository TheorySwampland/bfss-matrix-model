# Coulomb slice kinetic bound

The exact physical kinetic form on a fixed orthogonal Coulomb slice has a scalar lower bound with an inverse-gap cost proportional to the rank defect. The eliminated gauge momentum is retained as a positive square before being dropped; it includes the full fermionic charge and its couplings to all retained coordinates. The scalar half-density correction is bounded below without estimating its square and divergence separately.

The bound controls actual moving slice coefficients on a tube. It supplies neither a product decomposition of the remaining gauge constraint nor a comparison of the interacting potential with frozen oscillators. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The notation is that of [frozen Coulomb fast heat](frozen-coulomb-fast-heat.md). The deduction has not undergone independent review.

## Tube geometry

Fix a scalar block tuple \(c\) with separated vector centers, and put

\[
\mathcal I_c=\mathcal G_c^*\mathcal G_c,
\qquad U_c=\mathcal G_c\mathcal I_c^{-1/2},
\qquad
\mathcal S_c=\mathfrak k^9\oplus\ker\mathcal G_c^*
=(\operatorname{ran}\mathcal G_c)^\perp.
\tag{1}
\]

The map \(U_c:\mathfrak n\to\mathfrak g^9\) is an isometry. The dimension of the slice is

\[
L=9(N^2-1)-\Delta,
\qquad \Delta=\dim\mathfrak n.
\tag{2}
\]

Take \(X=b+Y=c+B+Y\in\mathcal S_c\), where \(B\in\mathfrak k^9\), \(Y\in\ker\mathcal G_c^*\subset\mathfrak n^9\), and assume

\[
\|L_{B_{I,i}}-R_{B_{I,j}}\|\le\varepsilon r_{ij},
\qquad \max_I\|Y_I\|_{\rm op}\le K,
\qquad g=\min_{i<j}r_{ij}>0.
\tag{3}
\]

The fixed color inertia is \(r_{ij}^2I\) on the real \((i,j)\) color pair. Define

\[
D(X)=\mathcal I_c^{-1/2}\mathcal G_c^*
\mathcal G_X\mathcal I_c^{-1/2}.
\tag{4}
\]

This matrix is symmetric on the slice. In fact the difference between \(\mathcal G_c^*\mathcal G_X\) and its transpose is, by the commutator of adjoint actions, an adjoint action of \(\sum_I[c_I,X_I]_R\). That sum vanishes because \(X\in\mathcal S_c\). Also

\[
\|\mathcal G_B\mathcal I_c^{-1/2}\|\le3\varepsilon,
\qquad
\|\mathcal G_Y\mathcal I_c^{-1/2}\|\le\frac{6K}{g}.
\tag{5}
\]

The second bound uses \(\|[w,Y_I]_R\|_{\rm HS}\le2K\|w\|_{\rm HS}\) in each of nine spatial directions. Hence, with

\[
\zeta=3\varepsilon+6K/g<1,
\]

one has

\[
\boxed{(1-\zeta)I\preceq D(X)\preceq(1+\zeta)I.}
\tag{6}
\]

The orbit-plus-slice parametrization is locally nonsingular on this tube. All assertions below are on an injective local chart or with the usual residual-group equivariance; they do not assert a global injectivity radius.

## Exact kinetic decomposition

Let \(f(X)\) be the pullback of a physical wavefunction to the slice in the original fixed fermion module, before density conjugation. Directional derivatives tangent to \(\mathcal S_c\) are exactly its slice derivatives. Decompose its ambient gradient into the fixed orthogonal spaces \(\mathcal S_c\) and \(\operatorname{ran}U_c\). Gauge equivariance determines the second component. In momentum notation,

\[
p_{\rm amb}f=p_{\mathcal S}f+U_c\xi_f,
\qquad
\mathcal G_X^*U_c\xi_f
=-\mathcal G_X^*p_{\mathcal S}f-G_F^{\mathfrak n}f.
\tag{7}
\]

The inverse in (7) exists by (6). The right side retains slow momenta, normal momenta, and the complete off-block fermionic gauge generator. Orthogonality gives the exact norm identity

\[
\boxed{
|p_{\rm amb}f|^2
=|p_{\mathcal S}f|^2+|\xi_f|^2.
}
\tag{8}
\]

This is a quadratic-form identity, with all derivative coefficients applied in their original order. It does not expand the second square into separate terms, so no derivative of its coefficients is discarded. In particular both slow and normal slice kinetic forms are retained simultaneously in the first term.

The exact scalar orbit density is

\[
j_c(X)
=\det(\mathcal I_c)^{1/2}\det D(X),
\qquad W(X)=j_c(X)^{1/2}.
\tag{9}
\]

The constant orbit-volume normalization has no effect below. Formula (9) follows from the orthogonal block determinant of the orbit-plus-slice differential. Positivity in (6) removes the absolute value on this chart.

For compactly supported smooth physical slice functions, dropping the last square in (8) proves

\[
T[f]\ge\frac1{2N}\int_{\mathcal S_c}
j_c(X)|\nabla_{\mathcal S}f(X)|^2\,dX.
\tag{10}
\]

This step does not require neutrality of the fast sector: its fermionic and orbital charge is among the terms in \(\xi_f\).

## Scalar half-density correction

Set \(\psi=Wf\). The usual compact-support integration by parts is an exact identity:

\[
\int j_c|\nabla(W^{-1}\psi)|^2
=\int\left[
|\nabla\psi|^2+\frac{\Delta_{\mathcal S}W}{W}|\psi|^2
\right].
\tag{11}
\]

The matrix \(D(X)\) is affine in the slice coordinates. For an orthonormal basis \((e_A)\) of \(\mathcal S_c\), put

\[
D_A=\partial_A D
=U_c^*\mathcal G_{e_A}\mathcal I_c^{-1/2},
\qquad
K_A=D^{-1/2}D_A D^{-1/2}.
\tag{12}
\]

These matrices are symmetric. Differentiating the determinant in (9) gives

\[
\boxed{
\frac{\Delta_{\mathcal S}W}{W}
=\frac14\sum_A(\operatorname{tr}K_A)^2
-\frac12\sum_A\operatorname{tr}(K_A^2).
}
\tag{13}
\]

The positive first term is retained before taking a lower bound. From (6),

\[
\sum_A\operatorname{tr}(K_A^2)
\le(1-\zeta)^{-2}\sum_A\|D_A\|_{\rm HS}^2.
\tag{14}
\]

Complete the slice basis to an orthonormal basis of \(\mathfrak g^9\). Positivity of the omitted summands and \(\|U_c^*\|=1\) imply

\[
\begin{aligned}
\sum_A\|D_A\|_{\rm HS}^2
&\le\sum_{I,a}
\|\mathcal G_{e_I\otimes t^a}\mathcal I_c^{-1/2}\|_{\rm HS}^2\\
&=18N\operatorname{tr}_{\mathfrak n}(\mathcal I_c^{-1}).
\end{aligned}
\tag{15}
\]

For the equality, use the trace-metric Casimir identity \(\sum_a\|[w,t^a]_R\|_{\rm HS}^2=2N\|w\|_{\rm HS}^2\) in each of the nine directions and sum over an orthonormal basis after applying \(\mathcal I_c^{-1/2}\). Therefore

\[
\boxed{
\frac1{2N}\frac{\Delta_{\mathcal S}W}{W}
\ge-\frac{9}{2(1-\zeta)^2}
\operatorname{tr}_{\mathfrak n}(\mathcal I_c^{-1})
\ge-\frac{9\Delta}{2(1-\zeta)^2g^2}.
}
\tag{16}
\]

Combining (10)–(16) proves the actual form bound on the common compact physical chart core and then its Dirichlet closure:

\[
\boxed{
WTW^{-1}\succeq
-\frac1{2N}\Delta_{\mathcal S}
-\frac{9}{2(1-\zeta)^2}
\operatorname{tr}_{\mathfrak n}(\mathcal I_c^{-1}).
}
\tag{17}
\]

The inverse-gap sum is \(\sum_{i<j}2n_in_j/r_{ij}^2\). Its coefficient has no additional rank factor. A uniform \(g>0\) makes its loss proportional to the rank defect, so such losses are compatible with telescoping cluster budgets.

## Angular form

The fixed slice is a linear space containing the radial vector \(X\). Its missing space \(\operatorname{ran}\mathcal G_c\) is orthogonal to \(X\), so the eliminated square in (8) is angular. The density in (9) is homogeneous of degree \(\Delta\), and \(W\) is homogeneous of degree \(l=\Delta/2\).

Write \(n=9(N^2-1)=L+\Delta\) and \(q_d=(d-1)(d-3)/4\). The radial half-density kinetic operator is the same before and after slice-density conjugation, because

\[
r^{(L-1)/2}W(r\omega)
=r^{(n-1)/2}W(\omega).
\tag{18}
\]

Moreover,

\[
q_n-q_L=l(l+L-2),
\qquad
\frac{\Delta_{\mathcal S}W(r\omega)}{W(r\omega)}
=\frac1{r^2}\left[
\frac{\Delta_{S^{L-1}}W(\omega)}{W(\omega)}
+l(l+L-2)
\right].
\tag{19}
\]

Thus the radial subtraction retains the centrifugal difference exactly. On a fixed-radius physical chart, the angular counterpart of (17) is

\[
\boxed{
WK_{\rm ang}W^{-1}
\succeq
\frac{-\Delta_{S^{L-1}}+q_L}{2Nr^2}
-\frac{9}{2(1-\zeta)^2}
\operatorname{tr}_{\mathfrak n}(\mathcal I_c^{-1}).
}
\tag{20}
\]

Here the angular density factor is \(W(\omega)\); its radial constant at the fixed radius does not affect the conjugation. The domain is the corresponding slice sphere chart with its residual equivariance. In particular one must not replace the Euclidean correction in (16) by the spherical logarithmic derivative alone and omit the difference in (19).

## Interaction and residual constraint

The original multiplication potentials commute with the scalar half-density transformation. Consequently (17) gives the same local lower bound for the full Hamiltonian after adding the unchanged \(V(X)+F(X)\), and (20) does so for the complete angular Hamiltonian \(B_N\). This is an actual physical operator comparison.

At scalar centers and after a separately justified quadratic normal approximation, the flat slice kinetic form in (17) has the correct perpendicular normal metric. Its standard bosonic oscillator and physical Yukawa term form the completed supersymmetric fast Hamiltonian, whose full charged trace is finite without selecting a spinor. This explains why dropping the positive square in (8) is benign for that particular scalar-center lower comparison.

Several further deductions do not follow from the kinetic estimate:

* At noncommuting \(b\), the positive eliminated square may contribute to the frozen normal metric needed to match the linear fast supercharge frequencies. Dropping it does not preserve that stronger matched operator automatically.
* The residual block gauge constraint is shared by slow coordinates, fast coordinates, and fermions. A charged fast state can screen a charged slow state. The remaining slow trace is therefore not bounded by simply replacing it with a separately singlet block trace.
* The retained potential still contains the full nonlinear normal coupling, internal block dynamics, and slow-normal interaction. The kinetic inequality does not supply their ordinary heat comparison or a Fubini factorization.

The result removes the previous uncontrolled scalar density correction from a fixed Coulomb tube and retains all slice kinetic directions. It leaves the potential comparison and recursive representation bookkeeping as distinct remaining requirements for the local heat theorem.
