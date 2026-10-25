# Relative tube nonlinear square

The nonlinear quadratic supercharge multiplier has a Gaussian form bound on an operator-norm tube whose width is a small fraction of the normal gap. This preserves the completed oscillator's vacuum cancellation and permits the width itself to grow. Averaging the square comparison over the sixteen original spinors removes the charged detuning loss entirely. The averaged flat-normal operator has an explicit projected Yukawa defect relative to the full polynomial Hamiltonian; that defect is retained below.

This is a frozen normal-plane theorem. It does not supply an actual angular cover or control the moving chart's kinetic and connection terms. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The probability input is [convex tube quartic tilt](convex-tube-quartic-tilt.md), whose primary convex-domain source is specified there. The Gaussian entropy normalization is also derived in [quartic vacuum form bound](quartic-vacuum-form-bound.md#gaussian-entropy-estimate). The deduction has not undergone independent review.

## Completed scalar oscillator

Consider a rank-\(n\) split at ambient coefficient \(N\ge n\), pair gaps \(r_{ij}>0\), and

\[
\Delta=n^2-\sum_i n_i^2,
\qquad D=8\Delta,
\qquad g=\min_{i<j}r_{ij}.
\tag{1}
\]

Work in the fixed perpendicular real normal plane \(\mathcal E\), with physical coordinates \(Y\) and the induced Hilbert–Schmidt metric. Its scalar bosonic oscillator is

\[
H_{\mathrm B}
=-\frac1{2N}\Delta_{\mathcal E}
+\frac N2\sum_{i<j}r_{ij}^2|Y_{ij}|_{\mathbb R^{16n_in_j}}^2,
\qquad E_0=\frac12\sum_{i<j}16n_in_jr_{ij}.
\tag{2}
\]

Put \(\mathcal N_r=H_{\mathrm B}-E_0\succeq0\). The normalized vacuum \(\phi_0\) is a positive Gaussian; its probability measure \(d\gamma=|\phi_0|^2dY\) has covariance at most \((2Ng)^{-1}I\). The balanced fermion oscillator gives

\[
H_{\mathrm{osc}}=H_{\mathrm B}+F(c)
=\mathcal N_r+[F(c)+E_0],
\qquad F(c)+E_0\succeq0.
\tag{3}
\]

Any retained internal fermion factor is tensored throughout. In particular,
\(\mathcal N_r\preceq H_{\mathrm{osc}}\), with no zero-point constant on the right.

Use the convex invariant tube and the original quartic

\[
\Omega_K=\{Y\in\mathcal E:\max_I\|Y_I\|_{\mathrm{op}}<K\},
\qquad
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2.
\tag{4}
\]

All form domains below are Dirichlet closures in this original normal plane. They do not involve a metaplectic change of the tube.

## Gaussian form bound

For a normalized smooth spinor supported in \(\Omega_K\), write \(\psi=\phi_0 f\), allowing \(f\) to take values in the full finite fermion module. The exact scalar ground-state transform and the anisotropic Gaussian logarithmic Sobolev inequality give

\[
\langle\psi,\mathcal N_r\psi\rangle
=\frac1{2N}\int|\nabla f|^2d\gamma,
\qquad
\operatorname{Ent}_\gamma(|f|^2)
\le\frac1{Ng}\int|\nabla|f||^2d\gamma
\le\frac2g\langle\mathcal N_r\rangle_\psi.
\tag{5}
\]

The covariance bound supplies the first entropy constant by a linear change from the variance-\(1/2\) Gaussian. The final inequality is the vector-valued modulus inequality. Zero extension of a Dirichlet form vector belongs to the full Gaussian Sobolev space, so no logarithmic Sobolev constant for a conditional Gaussian is assumed.

The positive-tilt theorem proves

\[
\log\int_{\Omega_K}e^{\lambda V_4}d\gamma
\le4096\lambda\frac nN\frac\Delta{g^2},
\qquad \lambda K^2\le g/96.
\tag{6}
\]

The entropy variational inequality for \(|f|^2d\gamma\), supported in the tube, and (5)–(6) imply

\[
\langle V_4\rangle_\psi
\le4096\frac nN\frac\Delta{g^2}
+\frac2{\lambda g}\langle\mathcal N_r\rangle_\psi.
\]

Choose \(\lambda=g/(96K^2)\). Homogeneity in \(\psi\) and form closure prove

\[
\boxed{
V_4\preceq4096\frac nN\frac\Delta{g^2}
+192\frac{K^2}{g^2}\mathcal N_r
\quad\text{on the Dirichlet tube.}
}
\tag{7}
\]

The constant term has the oscillator-vacuum scale and the second term charges excitations. No positive quartic exponential moment on the unbounded Gaussian is used.

## One square and charged detuning

Let \(E\) be a frozen linear fast supercharge and \(R=L_\alpha(Y)\) its complete original quadratic multiplier, using all fermions of the rank-\(n\) block. The exact multiplication identity is

\[
R^2=V_4\,1.
\tag{8}
\]

Suppose on the chosen invariant sector that
\(\mathcal N_r\preceq a^{-1}E^2\), for some \(a>0\). Then, for \(0<\varepsilon<1\),

\[
\begin{aligned}
\|(E+R)\psi\|^2
&\ge(1-\varepsilon)\|E\psi\|^2
-(\varepsilon^{-1}-1)\|R\psi\|^2\\
&\ge\left(1-\varepsilon-\frac{192K^2}{a\varepsilon g^2}\right)
\|E\psi\|^2
-\frac{4096n\Delta}{N\varepsilon g^2}\|\psi\|^2.
\end{aligned}
\tag{9}
\]

On the central-torus-neutral fast sector, \(E^2=H_{\mathrm{osc}}\), so \(a=1\) is valid. On the full charged scalar-center fast space, a sufficient value is the relative detuning

\[
a=\min_{i<j}\left(1-
\frac{|u\cdot(c_i-c_j)|}{r_{ij}}\right)>0,
\tag{10}
\]

where \(u\) is the spinor direction. In the circular occupation basis, the bosonic and fermionic excitation frequencies of \(E^2\) are \(r_{ij}\pm u\cdot(c_i-c_j)\), while \(\mathcal N_r\) counts only bosonic occupations with frequency \(r_{ij}\). This proves the stated domination. A weighted inverse-detuning moment does not provide a rank-independent positive \(a\); (9) alone therefore does not handle the uncontrolled charged soft sector.

The notation in (9) refers to positive square forms \(\|E\psi\|^2\), not a self-adjoint first-order Dirichlet boundary condition. At every finite rank the tube multiplier is bounded, so adding \(R\) preserves the square form domain. The inequality extends from the compact core.

## Averaged square without detuning

Let \(E_\alpha\), \(1\le\alpha\le16\), be the sixteen frozen linear fast supercharges at the same scalar centers and in the same fixed normal plane. Their exact charged square identities give

\[
E_\alpha^2=H_{\mathrm{osc}}+G(z_\alpha),
\qquad
z_\alpha=\sum_I\Gamma^I_{\alpha\alpha}c_I.
\]

Since \(\operatorname{Tr}_{16}\Gamma^I=0\), the central Gauss terms cancel in the average, on every fast charge sector:

\[
\boxed{\frac1{16}\sum_\alpha E_\alpha^2=H_{\mathrm{osc}}.}
\tag{11}
\]

Set \(R_\alpha=L_\alpha(Y)\), so every \(R_\alpha^2=V_4\). Define the averaged positive Dirichlet form

\[
\mathcal A_K[\psi]
=\frac1{16}\sum_\alpha\|(E_\alpha+R_\alpha)\psi\|^2.
\tag{12}
\]

Apply the elementary square inequality before averaging and use (7), (11), and \(\mathcal N_r\preceq H_{\mathrm{osc}}\). The result is

\[
\boxed{
\mathcal A_K\succeq
\left(1-\varepsilon-\frac{192K^2}{\varepsilon g^2}\right)
H_{\mathrm{osc}}^D
-\frac{4096n\Delta}{N\varepsilon g^2}.
}
\tag{13}
\]

This retains every charged fast sector and has no minimum-detuning denominator. Choosing \(\varepsilon=8\sqrt3K/g\), when this is smaller than \(1/2\), gives

\[
\boxed{
\mathcal A_K\succeq
\left(1-16\sqrt3\frac Kg\right)H_{\mathrm{osc}}^D
-\frac{512}{\sqrt3}\frac nN\frac\Delta{gK}.
}
\tag{14}
\]

Thus the width may grow while the relative width \(K/g\) is small. If the coefficient \(\vartheta\) in (13) is positive, min-max and enlargement of the comparison Dirichlet domain imply

\[
\boxed{
\operatorname{Tr}e^{-\beta\mathcal A_K}
\le D_{\mathrm{slow}}
\exp\left(\frac{4096\beta n\Delta}{N\varepsilon g^2}\right)
\prod_{i<j}\coth(\beta\vartheta r_{ij}/2)^{16n_in_j}.
}
\tag{15}
\]

Here \(D_{\mathrm{slow}}\) is any explicitly retained finite internal fermion multiplicity on which the frozen oscillator acts trivially. It is not a replacement for a dynamical slow sector. All traces are ordinary traces.

## Exact projected Yukawa defect

The average (12) must not be identified silently with the original Hamiltonian restricted to the normal plane. The missing term is explicit.

Use the full ambient coordinate label \(\mu=(I,a)\) inside the rank-\(n\) block and define the kinetic Clifford row

\[
T_{\alpha\mu}=N^{-1/2}\Gamma^I_{\alpha\beta}\psi_\beta^a.
\]

Let \(\Pi\) be the constant orthogonal projection onto \(\mathcal E\) at \(c\), and let \(L_\alpha(X)\) denote the complete original quadratic multiplier. The projected kinetic operator is

\[
P_{\alpha,\Pi}=-i\sum_{\mu,\nu}T_{\alpha\mu}\Pi_{\mu\nu}\partial_\nu.
\tag{16}
\]

On the affine normal plane, \(E_\alpha+R_\alpha=P_{\alpha,\Pi}+L_\alpha(c+Y)\). The multiplier square is the full \(V(c+Y)\). The averaged first-order kinetic–multiplier term vanishes because its coefficient is proportional to \(\operatorname{Tr}_{16}(\Gamma^I\Gamma^{JK})=0\). Differentiating the multiplier leaves the exact multiplication operator

\[
\boxed{
F_\Pi(X)=-\frac i{16}
\sum_{\alpha,\mu,\nu}
\Pi_{\mu\nu}T_{\alpha\mu}\partial_\nu L_\alpha(X),
\qquad
\mathcal A_K=T_\Pi+V(c+Y)+F_\Pi(c+Y).
}
\tag{17}
\]

Here \(T_\Pi=-\Delta_{\mathcal E}/(2N)\), and equality is on the compact Dirichlet core and then in the associated closed form. The full averaged charge calculation gives the original Yukawa operator with \(\Pi\) replaced by the identity. Consequently

\[
\boxed{
F_{\mathrm{miss}}(X):=F(X)-F_\Pi(X)
=-\frac i{16}\sum_{\alpha,\mu,\nu}
(1-\Pi)_{\mu\nu}T_{\alpha\mu}
\partial_\nu L_\alpha(X).
}
\tag{18}
\]

At the scalar commuting center, \(dL_\alpha(c)\) annihilates the gauge tangent, block-center, and internal-block directions. Those span the orthogonal complement of the fast normal plane, so \(F_{\mathrm{miss}}(c)=0\). Since \(dL_\alpha(X)\) is linear in \(X\),

\[
F_{\mathrm{miss}}(c+Y)=F_{\mathrm{miss}}(Y).
\tag{19}
\]

Thus the full frozen polynomial operator is exactly

\[
T_\Pi+V(c+Y)+F(c+Y)
=\mathcal A_K+F_{\mathrm{miss}}(Y).
\tag{20}
\]

The defect is a linear, generally nonzero fermion bilinear. Averaging the spinor removes the fixed central charge but does not restore the omitted derivative directions. Equation (13) controls \(\mathcal A_K\); a comparison for (20) or the actual moving gauge slice must retain or bound (18). The eliminated Gauss momentum and induced fermion connection are precisely among the terms that can contribute when the true slice is used. Their cancellation with (18) is not proved here.

## Recursive numerical condition

For a desired coefficient loss \(0<\delta<1\), choose \(\varepsilon=\delta/2\). The sufficient condition

\[
\frac Kg\le\frac\delta{\sqrt{768}}
\tag{21}
\]

makes (13) at least

\[
\mathcal A_K\succeq(1-\delta)H_{\mathrm{osc}}^D
-\frac{8192n\Delta}{N\delta g^2}.
\tag{22}
\]

At a split with \(q=n-\max_i n_i\), set \(\delta=cq/n\). If \(g^2\ge\kappa N/q\), its additive debt is bounded by

\[
\frac{8192n^2}{c\kappa N^2}\Delta
\le\frac{8192}{c\kappa}\Delta.
\tag{23}
\]

The existing [temperature-loss budget](cluster-temperature-loss-budget.md) then applies to these numerical coefficient losses. The width premise becomes \(K/g\le cq/(\sqrt{768}n)\). It can allow growing widths for a well-balanced separated split but can be restrictive for a one-color split. It does not uniformly supersede the earlier natural-width pointwise estimate at every rank ratio.

The concrete progress is the quartic excitation form bound and the charged, spinor-averaged relative-tube comparison. The exact defect (18), the moving geometry, and a common physical cover remain necessary before applying it to the original angular heat trace.
