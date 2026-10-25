# Chart fiber compression

An arbitrary ambient cutoff supported in an injective gauge chart can be compressed to one slice Hilbert space without introducing a new negative cutoff-density correction. Conjugating each fixed-group-coordinate geometric density first produces a nonnegative derivative term from a normalized one-dimensional fiber. The remaining scalar term is an average of the geometric density corrections already controlled for the moving chart.

The full ambient IMS error must still be paid. The compression does not cancel an uncontrolled slice cutoff or turn an orbit-tube cutoff into a chart-supported cutoff. Its value is to remove the product-cutoff requirement once a suitable ambient localization budget is available.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The exact chart and metric are those of [moving core Coulomb chart](moving-core-coulomb-chart.md). This new algebraic deduction has not undergone independent review.

## Chart and arbitrary cutoff

Consider an injective chart

\[
\Phi(w,x)=\operatorname{Ad}(e^w)\chi(x),
\]

with positive geometric Jacobian \(J_w(x)\), retained-coordinate metric \(q_x\), and \(g_x=q_x^{-1}\). The metric depends on \(x\), not on \(w\). Keep the complete fixed fermion and auxiliary module \(\mathcal R\). A physical wavefunction pulls back as

\[
\Psi(\Phi(w,x))=\rho(e^w)f(x).
\tag{1}
\]

Let \(a(w,x)\) be any real smooth cutoff supported strictly inside this product chart. It need not factor into group and slice functions. The exact tangent-gradient contribution of the localized physical vector is

\[
\int dw\,dx\,J_w(x)
\left|\nabla_x\big(a(w,x)f(x)\big)\right|_{g_x}^2.
\tag{2}
\]

The remaining normal-gradient contribution is nonnegative and retains all complete Gauss charges and cutoff derivatives. Formula (2) therefore gives a lower kinetic form without an assumption of fast-sector neutrality.

## Exact compression identity

Put

\[
p(x)=\int a(w,x)^2J_w(x)\,dw,\qquad
\psi(x)=\sqrt{p(x)}\,f(x),
\]

and, where \(p(x)>0\),

\[
\omega_x(w)=\frac{a(w,x)\sqrt{J_w(x)}}{\sqrt{p(x)}}.
\tag{3}
\]

The real function \(\omega_x\) has norm one in \(L^2(dw)\). For each fixed \(w\), first apply the geometric density conjugation

\[
\int J_w|\nabla u|_{g_x}^2dx
=\int\left[
|\nabla(\sqrt{J_w}u)|_{g_x}^2
+V_w(x)|\sqrt{J_w}u|^2
\right]dx,
\]

where

\[
V_w(x)=\frac1{\sqrt{J_w(x)}}
\operatorname{div}_x\!\left(g_x\nabla_x\sqrt{J_w(x)}\right).
\tag{4}
\]

Now \(\sqrt{J_w}af=\omega_x(w)\psi(x)\). Differentiating the normalization
\(\int\omega_x(w)^2dw=1\) removes the cross term. The result is the exact identity

\[
\boxed{
\begin{aligned}
\int dw\,dx\,J_w|\nabla_x(af)|_{g_x}^2
=\int dx\bigg[
|\nabla\psi|_{g_x}^2
+\left(\int\omega_x(w)^2V_w(x)\,dw+\mathcal H(x)\right)|\psi|^2
\bigg],\\
\mathcal H(x)=\int|\nabla_x\omega_x(w)|_{g_x}^2dw\ge0.
\end{aligned}}
\tag{5}
\]

All derivatives of the metric are included in (4). No derivative of \(\log p\) needs a separate estimate. Zeros of \(p\) can be treated by restriction to its positive set and the usual regularization and form closure; the calculation is initially on a compact smooth chart core.

Thus a uniform geometric bound \(V_w(x)\ge-C_{\rm geom}\) implies

\[
\int J_w|\nabla_x(af)|_{g_x}^2
\ge\int\left[|\nabla\psi|_{g_x}^2-C_{\rm geom}|\psi|^2\right]dx.
\tag{6}
\]

The extra variable \(w\) contributes only the normalized vector \(\omega_x\). There is one target slice copy, not a tensor factor carrying a continuum of independent states or an infinite heat multiplicity.

## Orbit normalization

For finitely many ambient chart cutoffs \(\zeta_j\), define

\[
\mathcal A(Y)=\sum_j\int_G\zeta_j(gY)^2dg>0,
\qquad
\mathcal B(Y)=\sum_j\int_G|\nabla(\zeta_j\circ g)(Y)|^2dg.
\tag{7}
\]

The continuously orbit-averaged normalized partition is
\(\zeta_j(gY)/\sqrt{\mathcal A(Y)}\), and its exact IMS density is

\[
\mathcal L(Y)=\frac{\mathcal B(Y)}{\mathcal A(Y)}
-\frac{|\nabla\mathcal A(Y)|^2}{4\mathcal A(Y)^2}.
\tag{8}
\]

In chart \(j\), take

\[
a_j(w,x)=
\frac{\zeta_j(\Phi_j(w,x))}{\sqrt{\mathcal A(\chi_j(x))}}.
\tag{9}
\]

Because \(\mathcal A\) is invariant, its denominator is independent of \(w\). Let

\[
p_j(x)=\int a_j(w,x)^2J_{j,w}(x)\,dw,
\qquad \psi_j(x)=\sqrt{p_j(x)}\,f_j(x).
\tag{10}
\]

Gauge covariance, unitarity, and change of variables give

\[
\boxed{\sum_j\|\psi_j\|_{L^2(dx;\mathcal R)}^2
=\|\Psi\|_{\rm phys}^2.}
\tag{11}
\]

The normalized fiber in (3) is independent of \(\mathcal A\):

\[
\omega_{j,x}(w)
=\frac{\zeta_j(\Phi_j(w,x))\sqrt{J_{j,w}(x)}}
{\left[\int\zeta_j(\Phi_j(v,x))^2J_{j,v}(x)\,dv\right]^{1/2}}.
\tag{12}
\]

Orbit normalization occurs in the isometric target vector and in the explicit IMS error, not in an additional fiber-derivative estimate.

Suppose \(\mathcal L\le\Lambda\) and \(V_{j,w}\ge-C_j\) on all relevant chart supports. The full multiplication potential and Yukawa operator transform covariantly, so (5), IMS, and (11) give

\[
q_H[\Psi]\ge
\sum_j q_{\widetilde H_j}[\psi_j]
-\frac{\Lambda}{2N}\|\Psi\|^2,
\]

where

\[
\widetilde H_j
=-\frac1{2N}\operatorname{div}(g_j\nabla)
+V_N(\chi_j(x))+F_N(\chi_j(x))
-\frac{C_j}{2N}.
\tag{13}
\]

All target fibers retain the complete module \(\mathcal R\). Any remaining physical compatibility constraints may be dropped only after the isometry (11). If the comparison realizations are semibounded with finite heat traces, min–max yields

\[
\boxed{
\operatorname{Tr}_{\rm phys}e^{-\beta H}
\le e^{\beta\Lambda/(2N)}
\sum_j\operatorname{Tr}e^{-\beta\widetilde H_j}.}
\tag{14}
\]

For the moving selected-core chart, the separate [moving graph density Hessian](moving-graph-density-hessian.md) and [graph metric density reduction](graph-metric-density-reduction.md) provide the geometric scalar estimate at scale \(n\dim E/\rho^2\). Their exact hypotheses and metric are required in applying (13).

## What does not cancel

Equation (5) does not remove an arbitrary ambient IMS cost. One can see the surviving term directly. Let

\[
u=\nabla_x\log a,\qquad
s=\nabla_x\log J_w,\qquad
t=\nabla_x\log p=\mathbb E_\omega(2u+s).
\]

The fiber term minus the tangent cutoff-gradient contribution is

\[
\boxed{
\mathcal H-\mathbb E_\omega|u|_g^2
=\mathbb E_\omega(u\cdot g s)
+\frac14\mathbb E_\omega|s|_g^2
-\frac14|t|_g^2.}
\tag{15}
\]

In particular, for constant \(J_w\), this difference is
\(-|\nabla\log p|_g^2/4\), which need not vanish. The variance of the cutoff score cancels; its mean need not.

A simple example makes the limitation independent of geometry. Take \(J_w=1\), \(g=1\), a fixed normalized group function \(a(w)\), and two cutoffs
\(a(w)\cos\theta(x)\) and \(a(w)\sin\theta(x)\), on a region where both trigonometric factors are positive. Each normalized fiber is the same fixed \(a(w)\), so \(\mathcal H=0\), whereas

\[
\|(\cos\theta\,f)'\|^2+\|(\sin\theta\,f)'\|^2
=\|f'\|^2+\int|\theta'|^2|f|^2.
\tag{16}
\]

An uncontrolled slice partition cannot have its localization energy erased by fiber compression.

The [Gaussian gauge chart cutoff](gaussian-gauge-chart-cutoff.md) controls the actual group-coordinate part of the inner normalization. The current identity shows that arbitrary chart-supported cutoffs need no additional negative cutoff-density estimate once their full ambient IMS budget is established. The [convolved gauge chart partition](convolved-gauge-chart-partition.md) supplies that budget and ordinary-chart support under the proved raw-tube margins. The earlier invariant orbit-tube cutoffs alone did not supply such support; the new construction uses both nested ordinary-image inclusions explicitly.
