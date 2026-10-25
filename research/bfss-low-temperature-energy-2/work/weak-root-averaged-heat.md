# Weak-root averaged heat

The full nonlinear spinor-averaged square on a fixed weak-root normal plane has an extensive ordinary Dirichlet heat bound using only a Hilbert–Schmidt radius. No operator-norm tube is needed. The essential new estimate bounds the projected Yukawa multiplication operator by \(12\sqrt{nR}|Y|\), where \(R\) is the retained real coordinate dimension. Positivity of the averaged square then turns this scalar floor into a counting cost, rather than an exponentially large energy subtraction.

This is a fixed-coordinate nonlinear theorem. Its operator retains the quartic potential and every term in the averaged projected square. It does not establish a lower split of the actual moving angular operator into weak and hard parts. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The projected-square identity was derived in [relative tube nonlinear square](relative-tube-nonlinear-square.md#exact-projected-yukawa-defect). The density count is from [dense cloud variance profile](dense-cloud-variance-profile.md#local-density-criterion). The positive-spectrum counting argument is also recorded for a single square in [weak-root nonlinear heat](weak-root-nonlinear-heat.md). The deduction has not undergone independent review.

## Projected fermion multiplier

Work first at color rank \(n\), with the original trace-orthonormal Hermitian basis and complete sixteen-real-species fermion module. Use the real Hermitian bracket \([X,Y]_R=-i[X,Y]\). Write the original quadratic supercharge multiplier as

\[
L_\alpha(X)=\sqrt N\,l_\alpha(X)\cdot\psi,
\qquad
l_\alpha(X)
=\sum_{I<J}\epsilon_{IJ}\,
\Gamma^{IJ}_{\alpha\bullet}\otimes[X_I,X_J]_R.
\tag{1}
\]

The common signs \(\epsilon_{IJ}\), fixed by the supercharge convention, do not affect the norm estimates below. There are 36 spatial pairs, and every row \(\Gamma^{IJ}_{\alpha\bullet}\) has norm one. The multiplier normalization is the one for which \(L_\alpha(X)^2=V_N(X)\).

Let \(\mu=(I,a)\) index the \(9(n^2-1)\) real matrix coordinates. Define the row vectors

\[
t_{\alpha\mu}=\Gamma^I_{\alpha\bullet}\otimes e_a,
\]

and let \(T_\alpha\) be the matrix with these rows. The real Clifford identities give

\[
T_\alpha T_\alpha^{\mathsf T}=I_{9(n^2-1)}.
\tag{2}
\]

Indeed, off-diagonal spatial row pairings are diagonal entries of the real antisymmetric matrix \(\Gamma^I\Gamma^J\), and therefore vanish. Let \(\Pi\) be any real orthogonal coordinate projection of rank \(R\). Equation (2) implies

\[
\|T_\alpha^{\mathsf T}\Pi\|_{\mathrm{HS}}=\sqrt R.
\tag{3}
\]

For a variation \(H\), the 36-term Cauchy–Schwarz inequality in (1) gives

\[
|d l_\alpha(Y)H|^2
\le36\sum_{I<J}
\|[H_I,Y_J]_R+[Y_I,H_J]_R\|_{\mathrm{HS}}^2.
\tag{4}
\]

Sum over the full orthonormal coordinate basis \(H=e_I t_a\). Each spatial index has eight partners, and
\(\sum_a\|[t_a,Y_J]_R\|_{\mathrm{HS}}^2=2n\|Y_J\|_{\mathrm{HS}}^2\). Thus

\[
\boxed{
\|d l_\alpha(Y)\|_{\mathrm{HS}}^2
\le576n|Y|^2.
}
\tag{5}
\]

The projected Yukawa operator from the spinor-averaged square is

\[
F_\Pi(Y)=-i\psi^{\mathsf T}K_\Pi(Y)\psi,
\qquad
K_\Pi(Y)=\frac1{16}\sum_\alpha
T_\alpha^{\mathsf T}\Pi\,d l_\alpha(Y).
\tag{6}
\]

All factors of the ambient \(N\) cancel between the kinetic row and the multiplier. The trace of \(K_\Pi\) vanishes, by the same identity \(\operatorname{Tr}_{16}\Gamma^I\Gamma^{JK}=0\) that removes the averaged first-order term. Only its real antisymmetric part contributes in (6). For a real antisymmetric matrix \(K\) and Majoranas with \(\{\psi_a,\psi_b\}=\delta_{ab}\), canonical two-by-two block diagonalization gives

\[
\|-i\psi^{\mathsf T}K\psi\|\le\frac12\|K\|_1.
\]

Antisymmetrization does not increase trace norm. Schatten Cauchy–Schwarz, (3), and (5) consequently prove

\[
\boxed{
\|F_\Pi(Y)\|
\le12\sqrt{nR}\,|Y|.
}
\tag{7}
\]

This is a full fermion operator-norm bound. It does not assume a product fermion state, a selected charge sector, or a coordinate-aligned projection. Its dependence on the retained coordinate dimension is through \(\sqrt R\), rather than the full matrix-coordinate dimension.

## Nonlinear weak square

Now take a distinct scalar-center cloud \(c_1,\ldots,c_N\), and select all roots with \(r_{ab}=|c_a-c_b|\le\rho\). Let \(\Pi_w\) project onto their perpendicular normal coordinates, with

\[
R=16\#\{a<b:r_{ab}\le\rho\}.
\tag{8}
\]

For each original spinor, let

\[
Q_{w,\alpha}=P_{w,\alpha}+L_\alpha(c+Y),
\qquad Y\in\operatorname{ran}\Pi_w.
\]

Define the positive averaged Dirichlet form on an open domain \(\Omega\) in this fixed weak plane by

\[
\mathcal H_w[\psi]
=\frac1{16}\sum_\alpha\|Q_{w,\alpha}\psi\|^2.
\tag{9}
\]

The exact averaged differential expression is

\[
\boxed{
\mathcal H_w=T_w+V_N(c+Y)+F_{\Pi_w}(c)+F_{\Pi_w}(Y),
\qquad T_w=-\frac1{2N}\Delta_Y.
}
\tag{10}
\]

The quartic potential in (10) is the entire \(V_N(c+Y)\), including its normal cubic term. It is nonnegative. The expression \(F_{\Pi_w}\) is the exact projected Yukawa from (6), rather than the original full Yukawa with omitted directions silently restored.

At the scalar center, the selected roots are independent completed oscillator pairs. Their projected fermion ground energies have magnitudes \(8r_{ab}\), so

\[
\|F_{\Pi_w}(c)\|
\le\frac12\sum_{\text{selected real modes}}r_e
\le\frac R2\rho.
\tag{11}
\]

Suppose the original domain satisfies the Hilbert–Schmidt radius bound

\[
\Omega\subset\{|Y|^2<C_0N\rho^2\}.
\tag{12}
\]

Equation (7) at \(n=N\), followed by (10)–(12), gives the two simultaneous form lower bounds

\[
\boxed{
\mathcal H_w\succeq0,
\qquad
\mathcal H_w\succeq T_w-B,
\qquad
B=\left(\frac R2+12\sqrt{C_0}\,N\sqrt R\right)\rho.
}
\tag{13}
\]

There is no operator-norm assumption on \(Y\). The domain need not be convex or a product. At fixed finite rank its bounded radius makes the potential coefficients bounded; the scalar elliptic principal part and (13) give the usual closed Dirichlet form with compact resolvent.

## Positive-spectrum count

Put \(q=\sqrt N\,Y\), so \(T_w=-\Delta_q/2\) and the transformed domain lies in a ball with

\[
L^2=C_0N^2\rho^2.
\tag{14}
\]

Let \(d_F\) be the fermion dimension being retained. For a scalar Dirichlet Laplacian in any open subset of \(B_R(L)\), the free heat-kernel bound and optimization over its inverse temperature give

\[
\mathcal N_T(\Lambda)
\le\left(\frac{2e^2L^2\Lambda}{R^2}\right)^{R/2},
\qquad \Lambda>0.
\tag{15}
\]

For clarity, \(\mathcal N_T(\Lambda)\le e^{t\Lambda}\operatorname{Tr}e^{-tT}\), the ball-volume bound is \(\operatorname{Tr}e^{-tT}\le[eL^2/(tR)]^{R/2}\), and the choice \(t=R/(2\Lambda)\) gives (15).

Min-max and (13) imply

\[
\mathcal N_{\mathcal H_w}(E)
\le d_F\mathcal N_T(E+B),\qquad E\ge0.
\]

Since \(\mathcal H_w\ge0\), its full ordinary trace equals the integral of this counting function against \(\beta e^{-\beta E}\). Set \(p=R/2\), which is an integer for a nonempty root selection. If \(E\) is exponential of rate \(\beta\), Minkowski's inequality and \((p!)^{1/p}\le p\) give

\[
\left(\beta\int_0^\infty e^{-\beta E}(E+B)^p dE\right)^{1/p}
\le B+\frac p\beta.
\]

Therefore

\[
\boxed{
\operatorname{Tr}e^{-\beta\mathcal H_w}
\le d_F\left[
1+\frac{2e^2L^2}{R^2}
\left(B+\frac{R}{2\beta}\right)
\right]^{R/2}.
}
\tag{16}
\]

The addition of one only weakens the estimate. Positivity is used before the spectral integral; no factor \(e^{\beta B}\) is incurred.

For \(\beta\ge\beta_0>0\), put \(x=R/N^2\le8\). Substitution of (13)–(14) into (16) gives

\[
\frac{L^2}{R^2}\left(B+\frac{R}{2\beta}\right)
\le C_{C_0,\beta_0}
\left[\frac{\rho^3}{x}+\frac{\rho^3}{x^{3/2}}+
\frac{\rho^2}{x}\right].
\]

It follows that

\[
\boxed{
\log\operatorname{Tr}e^{-\beta\mathcal H_w}
\le\log d_F+
C_{C_0,\beta_0}R\log(e+\rho)
+C R\log_+\frac{N^2}{R}.
}
\tag{17}
\]

This form displays the absence of a rank-squared logarithm of the rank.

## Density budget and active fermion

Suppose the cloud obeys the local density condition

\[
\frac1N\#\{b\ne a:r_{ab}\le r\}
\le A(r/D)^\nu,
\quad 0<r\le D,
\qquad A\ge1,\quad\nu>0.
\tag{18}
\]

Take \(\ell_D=\log(e+D)\) and \(\rho=D\ell_D^{-1/\nu}\). The weak-root count gives
\(R\ell_D\le8AN^2\). Also

\[
R\log_+(N^2/R)\le N^2/e.
\tag{19}
\]

Using the entire original fermion module would give \(\log d_F=8(N^2-1)\log2\), already an extensive cost. There is a more local option. The kinetic part uses only weak-root colors. The linear multiplier \([c,Y]\) uses the same colors, and \([Y,Y]\) uses only diagonal colors and roots of length at most \(2\rho\): every nonzero matrix product has an intermediate color, and \(r_{ab}\le r_{ac}+r_{cb}\). Hence all sixteen supercharges in (9) act only on the Clifford algebra over

\[
\mathfrak a=\mathfrak t\oplus
\bigoplus_{a<b:r_{ab}\le2\rho}\mathfrak g_{ab}^{\mathbb R},
\qquad
\dim\mathfrak a\le N-1+2\#\{a<b:r_{ab}\le2\rho\}.
\tag{20}
\]

The active fermion module has dimension \(2^{8\dim\mathfrak a}\). The density bound, extended trivially to radii larger than \(D\), bounds its logarithm by
\(C[N+2^\nu A N^2/\ell_D]\). Any unused spectator Clifford factor is an explicit identity factor in this fixed model. Active weak and hard fermion spaces can overlap, so (20) is not a tensor-factorization claim for their coupled dynamics.

Combining (17)–(20) proves, with either the active or the full fermion convention,

\[
\boxed{
\operatorname{Tr}e^{-\beta\mathcal H_w}
\le e^{C_{A,\nu,C_0,\beta_0}N^2},
\qquad \beta\ge\beta_0,
\qquad |Y|^2<C_0N\rho^2.
}
\tag{21}
\]

The empty weak sector is handled separately by its finite fermion multiplicity. No minimum pair gap, operator-norm cutoff, or independent weak-pair neutrality is required.

The explicit estimate (16) also allows polynomial warming. For any fixed \(p\ge0\) and \(b>0\), the same extensive conclusion holds on \(\beta^{-1}\le b(1+D)^p\), with the constant now depending on \(b,p\). Indeed, the extra logarithmic cost is at most \(C_pR\ell_D\), already bounded by \(CN^2\). In particular, an inverse temperature of order \(D^{-1}\) is covered; the fixed-\(\beta_0\) presentation in (21) is not a restriction on that use.

## Remaining physical split

Equation (21) is a nonlinear estimate for the full positive averaged square on a fixed retained weak plane. It is compatible with a nearest-center source of the radius bound (12), but does not itself prove that radius bound in the actual state or chart.

The averaging is substantive. A single projected supercharge square generally retains a first-order magnetic term; the scalar lower bound (13) does not follow for it merely from (7). Conversely, the average controls its own heat trace, not automatically the trace of any individual square.

Finally, positivity of the weak square does not justify granting it an independent copy of the weak kinetic energy when it is coupled to a hard sector. A lower comparison of the actual chart with retained weak kinetic dynamics and an operator-valued hard family must keep the cross derivatives, full Gauss condition, moving measure and projected-Yukawa corrections. Equation (21) supplies the weak nonlinear counting input once such a split is established.
