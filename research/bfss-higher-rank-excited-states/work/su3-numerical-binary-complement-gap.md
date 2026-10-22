# SU(3) numerical binary complement gap

Date: 2026-10-22. Batch: 075. Status: an explicit gap and graph inequality for the actual full physical SU(3) Hamiltonian on the binary fast complement. The noncommuting SU(2) child, the slow normal connection, and the complete coarse orbit covector are retained. The [ENTRY](../ENTRY.md) was read fully.

The new numerical inputs are the [actual kinetic and density comparison](su3-explicit-binary-connection-density.md) and the [actual potential and Yukawa comparison](su3-explicit-binary-potential-comparison.md). The [binary normal geometry](su3-explicit-binary-normal-geometry.md) specifies the actual coordinate, comparison vacuum, and cutoff. This note combines those inputs into an unconditional full-Hamiltonian estimate; it does not use a frozen gap in place of the full operator.

## Actual cone and projection

In the trace-metric binary normal chart write \(X=b+Y\), \(b=C+\operatorname{diag}(B,0)\), \(r=|C|\), and \(s=|Y|\). Fix

$$
\varepsilon=1/4096,\qquad
|B|<\varepsilon r,\qquad s<1,\qquad r\ge1024.
\tag{1}
$$

Use exact physical gauge reconstruction and exact density flattening. The Gaussian covariance \(\Omega(b)\) and the fast fermion ground line depend on the full noncommuting \(B\). Let \(J_\kappa\) be their normalized embedding with the fixed fast cutoff
\(\kappa(Y)=1-\theta(4|Y|-1)\), equal to one on \(s\le1/2\) and supported in \(s<3/4\). Set

$$
P_\kappa=J_\kappa J_\kappa^*,\qquad Q_\kappa=1-P_\kappa.
\tag{2}
$$

The projection is only in the fast fiber. It acts identically on the complete slow Clifford space, child variables, and any independent macro factor.

Write

$$
q_{\mathrm{slow}}
=q_2^{\mathrm{ung}}+T_C^{\mathrm{hor}}+T_{\mathrm{orb}}\ge0,
\qquad
H_{\mathrm{app}}
=T_Y+\tfrac12Y^T\Omega^2Y-\tfrac12\operatorname{Tr}\Omega
+F_f(b)+\tfrac14\operatorname{Tr}|\mathcal D|.
\tag{3}
$$

The child form is the complete ungauged nonnegative SU(2) charge form before imposing a child singlet condition. The horizontal center and orbit forms have their actual induced connection and full covector. No angular, energy, occupation, or child spectral projection occurs in (3).

## Full Hamiltonian inequality

The kinetic module proves, in the actual flattened physical measure,

$$
T_X\ge
\left(1-\frac9r\right)
(T_B+T_C^{\mathrm{hor}}+T_{\mathrm{orb}}+T_Y)
-\frac{81}{8r}.
\tag{4}
$$

The scalar terms in this and the following displays are integrated against \(|w|^2\); the variable kinetic coefficients multiply the corresponding form densities. The potential comparison, equation (20), therefore gives on the entire local form domain

$$
\begin{aligned}
q_{H_3}\ge{}&
\left(1-\frac9r\right)q_{\mathrm{slow}}
+\left(1-\frac9r-\frac{25}{24576}\right)H_{\mathrm{app}}\\
&-\left[\frac{180}{r}
+\frac1{4096}\left(\frac{319}{3}+\frac{126}{r}\right)\right]r
-28-\frac{81}{8r}.
\end{aligned}
\tag{5}
$$

Thus (5) includes the actual child curvature cross term, the full Yukawa multiplier, both zero-point shifts, and the first-derivative density loss.

On \(Q_\kappa w=w\), the already specified cut-vacuum oscillator bound is
\(H_{\mathrm{app}}\ge gr\), with \(g=2295/2048\). Apply it only to the part remaining after reserving half of \(H_{\mathrm{app}}\). The numerical inequalities recorded in the potential note give

$$
q_{H_3}[w]\ge
\left(1-\frac9r\right)q_{\mathrm{slow}}[w]
+\tfrac12\langle w,H_{\mathrm{app}}w\rangle
+\int\left(\frac r2-226-\frac{81}{8r}\right)|w|^2.
\tag{6}
$$

The remaining oscillator coefficient is positive on (1). At \(r=1024\),
\(r/4-226-81/(8r)>0\), and this difference increases with \(r\). Also \(1-9/r\ge1/2\). Hence the actual full gap is

$$
\boxed{
q_{H_3}[w]\ge
\tfrac12q_{\mathrm{slow}}[w]
+\tfrac12\langle w,H_{\mathrm{app}}w\rangle
+\tfrac14\int r|w|^2,
\qquad Q_\kappa w=w,\quad r\ge1024.
}
\tag{7}
$$

This is a physical SU(3) estimate on its true fast complement, with a numerical onset. Its proof retains arbitrary noncommuting child positions in the cone. Tensoring with an independent free macro factor adds its full kinetic form with coefficient one to both the actual operator and the lower bound. No macro momentum cutoff is required.

The inequalities first hold on the compact physical complementary core. The fixed normalized projection preserves the actual form domain, as in the established real vacuum reduction. Closure therefore gives (7) on the complete complementary form domain with slow and fast Dirichlet boundaries. These boundaries specify a local form realization, not a boundary condition on an unlocalized eigenvector.

## Compression and inverse

Let \(R\ge1024\), and let \(\mathcal V_{Q,R}\) be that complementary physical form domain in \(r>R\), with \(|B|<\varepsilon r\) and \(s<1\). An additional outer Dirichlet boundary may be imposed. Let \(D_R\) be the self-adjoint operator associated with the restriction of the actual \(q_{H_3}\) to \(\mathcal V_{Q,R}\). This form definition specifies the compression without assigning an undeclared domain to a formal \(Q_\kappa H_3Q_\kappa\).

For \(0\le E\le M\) and

$$
R\ge\max\{1024,8M\},
\tag{8}
$$

put \(\ell_{E,R}[w]=q_{H_3}[w]-E\|w\|^2\). Equation (7) gives

$$
\begin{aligned}
\ell_{E,R}[w]
&\ge\tfrac12q_{\mathrm{slow}}[w]
+\tfrac12\langle w,H_{\mathrm{app}}w\rangle
+\tfrac18\int r|w|^2,\\
\ell_{E,R}[w]&\ge\tfrac12q_{H_3}[w],
\qquad
\|w\|^2\le\frac8R\ell_{E,R}[w].
\end{aligned}
\tag{9}
$$

In particular,

$$
\boxed{
\|(D_R-E)^{-1}\|\le\frac8R,\qquad
\|(D_R-E)^{-1/2}\|\le\sqrt{\frac8R},\qquad
\|(D_R-E)^{-1/2}\|_{L^2\to\mathcal V_o}\le\sqrt3,
}
\tag{10}
$$

where \(\|w\|_{\mathcal V_o}^2=q_{H_3}[w]+\|w\|^2\). The last inequality uses \(2+8/R<3\). These are actual local Hamiltonian-compression bounds, uniform throughout the energy band and all child and angular labels.

## Relative-cone cutoff

One primitive physical cutoff can also be specified without a coordinate constant. Define

$$
\chi_{\mathrm{cone}}(X)
=1-\theta\!\left(\frac{2|B|}{\varepsilon r}\right).
\tag{11}
$$

It is one for \(|B|\le\varepsilon r/2\) and zero for \(|B|\ge\varepsilon r\). It is smooth at \(B=0\), since it is constant nearby. The reference differential of \(t=|B|/r\) has squared norm
\((1+t^2)/r^2\), with no fast or orbit covector. The actual metric comparison in the binary geometry note therefore implies

$$
|\nabla_Xt|\le\frac2r,\qquad
|\nabla_X\chi_{\mathrm{cone}}|
\le\frac{20}{\varepsilon r}
=\frac{81920}{r}.
\tag{12}
$$

The normal connection has not been discarded: the fast differential is zero for this scalar function, and the exact inverse metric has already been applied. This is a bound for the specified relative-cone factor, not for a subsequently normalized global angular partition.

## Actual complementary cutoff response

Let \(\{\zeta_I\}\) be the complete normalized-charge orbit of an actual energy-\(E\) eigenvector, and let \(\mathcal A\) contain the support of the selected cone derivative and its other bounded padding factors. Put
\(N_{\mathcal A}^2=\sum_I\|\mathbf1_{\mathcal A}\zeta_I\|^2\).
For this one derivative column write \(K_\alpha\) for the corresponding scalar-multiplied commutator with \(Q_\alpha\). Equation (12) gives
\(\|K_\alpha\|\le G_R/\sqrt2\), with \(G_R=81920/R\).

Its exact weak source is

$$
F_I(w)=\frac1{16}\sum_{\alpha=1}^{16}
\left(
\langle Q_\alpha w,K_\alpha\zeta_I\rangle
-\langle K_\alpha w,Q_\alpha\zeta_I\rangle
\right),\qquad w\in\mathcal V_{Q,R}.
\tag{13}
$$

Keep both terms. The identities
\(\frac1{16}\sum_\alpha\|Q_\alpha w\|^2=q_{H_3}[w]\)
and \(Q_\alpha\zeta_I=\pm\sqrt E\,\zeta_{I'}\), together with the orbit permutation, give the joint dual bound

$$
\left|\sum_I F_I(w_I)\right|
\le G_R\left(1+2\sqrt{M/R}\right)N_{\mathcal A}
\left(\sum_I\ell_{E,R}[w_I]\right)^{1/2}
\le2G_RN_{\mathcal A}
\left(\sum_I\ell_{E,R}[w_I]\right)^{1/2}.
\tag{14}
$$

No inverse lower energy endpoint or charge-word count enters. Let \(u_I\in\mathcal V_{Q,R}\) be the unique complementary form response
\(\ell_{E,R}[w,u_I]=F_I(w)\). Equations (9)–(14) imply

$$
\begin{aligned}
\sum_I\ell_{E,R}[u_I]&\le4G_R^2N_{\mathcal A}^2,\\
\sum_I\|u_I\|^2&\le\frac{32G_R^2}{R}N_{\mathcal A}^2,\\
\sum_I\|u_I\|_{\mathcal V_o}^2&\le12G_R^2N_{\mathcal A}^2.
\end{aligned}
\tag{15}
$$

Thus this original physical cutoff column has the fully numerical complementary response

$$
\boxed{
\left(\sum_I\|u_I\|^2\right)^{1/2}
\le5\cdot10^5R^{-3/2}N_{\mathcal A},\qquad
\left(\sum_I\|u_I\|_{\mathcal V_o}^2\right)^{1/2}
\le3\cdot10^5R^{-1}N_{\mathcal A}.
}
\tag{16}
$$

The response is one forcing component of the actual complementary equation. It is not identified with the whole complementary part of the eigenvector: the mixed retained coupling and the other physical cutoff columns remain present. Nor is the ordinary cone source estimated separately as a weighted current; its retained part still requires the exact shared-row matching.

## Remaining capture input

The full binary Hamiltonian gap and its energy-antidual response are now numerical. They do not by themselves control the compressed individual charge \(Q_\kappa S_oQ_\kappa\), which also loses the retained leakage \(\|J_\kappa^*S_oQ_\kappa w\|^2\). Numerical individual-charge coefficients, the physical-to-retained graph contraction, and the actual coarse/direct-fine comparison remain to be evaluated. The normalized global cover and its angular derivative constants also remain distinct from the primitive cutoff (11). Those are the remaining steps before the completed dyadic and transverse budgets yield a full numerical physical capture inequality.
