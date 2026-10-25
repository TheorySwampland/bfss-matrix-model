# Gaussian gauge chart cutoff

A Gaussian cutoff in the eliminated group coordinates has a controlled contribution to the actual orbit-averaged IMS ratio. Its cost is \(C\lambda n\Delta/\rho^2\), where \(n\) is the core rank, \(\Delta=\dim E\), and one can take \(\lambda=C_\delta(1+\sqrt m)\) for \(m\) core cells and fixed small group radius \(\delta\). Thus the physical kinetic cost is at most \(C\lambda n\Delta/(N\rho^2)\), with no exponential determinant ratio.

The proof uses the exact determinant as a weighted Gaussian measure. A Hilbert–Schmidt Hessian bound alone is insufficient; a uniform operator-norm score bound is also used. The conditional estimate is then transferred to the actual orbit average by invariant testing, without assuming a quotient multiplicity formula.

This result controls the group-cutoff contribution. Derivatives of a compact slice cutoff are a distinct remaining term, so a bound for the complete inner chart normalization is not claimed. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The chart is the [moving core Coulomb chart](moving-core-coulomb-chart.md). These new deductions have not undergone independent review.

## Group determinant

Fix one slice point \(x\) in the moving chart. Let \(n=\operatorname{rank}P\), let \(E\subset\mathfrak{su}(n)\) be its far color space, and put \(\Delta=\dim E\). The normalized group Jacobian has the form

\[
B_w=L_x A_w|_E,\qquad
L_x=P_E+T_x,\quad \|T_x\|\le\eta,
\qquad
A_w=\int_0^1e^{-t\operatorname{ad}w}\,dt.
\tag{1}
\]

Here compact generators are written in the anti-Hermitian convention, with the equivalent Hermitian convention understood for operator norms. All normed maps in (1) use the trace metric. The chart computation permits, for example, \(\eta<0.14\) and \(\delta=1/32\). On

\[
\Omega=\{w\in E:\|w\|_{\rm op}\le\delta\},
\qquad \gamma=1-\delta-\eta>0,
\tag{2}
\]

one has \(\|B_w^{-1}\|\le\gamma^{-1}\), and \(\det B_w>0\). The scalar factor \(\det(I_C)^{1/2}\) in the full Jacobian is independent of \(w\) and does not affect any logarithmic derivative below. Write

\[
f_x(w)=\log\det B_w.
\tag{3}
\]

## Hessian and score

Ordered Duhamel integration gives

\[
\|DA_w[h]\|_{\rm HS}\le\frac12\|\operatorname{ad}h\|_{\rm HS},
\qquad
\|D^2A_w[h,h]\|_1\le\frac13\|\operatorname{ad}h\|_{\rm HS}^2.
\tag{4}
\]

For the second estimate, each ordered product of two adjoint insertions has trace norm at most \(\|\operatorname{ad}h\|_{\rm HS}^2\); the two orders and integration over \(0\le s_1\le s_2\le t\le1\) give the factor \(1/3\).

Using \(\|\operatorname{ad}h\|_{\rm HS}^2=2n|h|^2\) and differentiating the nonsymmetric determinant gives

\[
\boxed{
|D^2f_x(w)[h,h]|
\le Hn|h|^2,
\quad
H=2\left[\frac{1+\eta}{3\gamma}
+\frac{(1+\eta)^2}{4\gamma^2}\right].}
\tag{5}
\]

The formula is
\(\operatorname{tr}(B^{-1}B'')-\operatorname{tr}[(B^{-1}B')^2]\).
Trace-class and Hilbert–Schmidt bounds control its two terms, so no symmetry of \(B_w\) is assumed. No factor \(\Delta\) occurs in (5).

There are also uniform score bounds throughout \(\Omega\). Temporarily allow an arbitrary full-color variation \(h\). Since

\[
\|\operatorname{ad}h\|_1
=\sum_{a,b}|\lambda_a(h)-\lambda_b(h)|
\le2n\|h\|_1,
\]

the first Duhamel integral gives
\(\|DA_w[h]\|_1\le n\|h\|_1\).
The full-color representing score \(Q_w\) therefore satisfies

\[
\|Q_w\|_{\rm op}\le\frac{n(1+\eta)}{\gamma}.
\tag{6}
\]

The Hilbert–Schmidt trace estimate instead gives

\[
\|Q_w\|_{\rm HS}
\le S\sqrt{n\Delta},
\qquad S=\frac{1+\eta}{\sqrt2\gamma}.
\tag{7}
\]

The actual score on \(E\) is \(P_EQ_w\). Orthogonal projection preserves (7). For the far block mask, the row norm gives

\[
\|P_EQ_w\|_{\rm op}
\le\sqrt m\,\|Q_w\|_{\rm op}.
\]

Thus the required uniform bounds on the actual coordinate score are

\[
\boxed{
\|\nabla_E f_x(w)\|_{\rm op}\le Bn,
\qquad
|\nabla_E f_x(w)|\le S\sqrt{n\Delta},
\qquad B=\frac{1+\eta}{\gamma}\sqrt m.}
\tag{8}
\]

The square-root cell factor is explicit. No operator-norm contraction of a general far mask is assumed.

## Weighted Gaussian lemma

The following finite-dimensional lemma is useful beyond this determinant. Suppose a \(C^2\) function \(f\) on \(\Omega\) satisfies

\[
\nabla^2f\preceq Hn\,1_E,\qquad
\|\nabla f\|_{\rm op}\le Bn,\qquad
|\nabla f|\le S\sqrt{n\Delta}.
\tag{9}
\]

For

\[
\lambda\ge C\left(H+S^2+B/\delta+\delta^{-2}\right),
\tag{10}
\]

with a numerical \(C\), the probability measure on \(\Omega\) proportional to
\(e^{-\lambda n|w|^2+f(w)}dw\)
has mass at least \(0.9\) in \(\|w\|_{\rm op}\le\delta/2\), and

\[
\mathbb E_\Omega|w|^2
\le\frac{\Delta}{\lambda n}
\left(1+\frac{S^2}{4\lambda}\right).
\tag{11}
\]

Here the inner-mass statement needs the operator-norm score bound throughout \(\Omega\), not only at zero.

To prove the mass statement, extend \(f\) by its upper tangent paraboloids:

\[
f_{\rm ext}(w)=\inf_{v\in\Omega}
\left[f(v)+Df(v)(w-v)+\frac{Hn}{2}|w-v|^2\right].
\tag{12}
\]

Semiconcavity on the convex set \(\Omega\) shows that (12) equals \(f\) on \(\Omega\). Globally,

\[
f_{\rm ext}(w)=\frac{Hn}{2}|w|^2+h(w),
\]

where \(h\) is concave. Every almost-everywhere gradient of \(h\) lies in the convex hull of
\(\{\nabla f(v)-Hnv:v\in\Omega\}\), so

\[
\|\nabla h(w)\|_{\rm op}\le n(B+H\delta).
\tag{13}
\]

The whole-space measure
\(d\mu_{\rm ext}\propto e^{-\lambda n|w|^2+f_{\rm ext}(w)}dw\)
is strongly log-concave with curvature
\(\kappa=n(2\lambda-H)\). Integration by parts gives

\[
\kappa\,\mathbb E_{\rm ext}w=\mathbb E_{\rm ext}\nabla h(w),
\qquad
\|\mathbb E_{\rm ext}w\|_{\rm op}
\le\frac{B+H\delta}{2\lambda-H}.
\tag{14}
\]

The concave \(h\) can be smoothed by convolution; concavity and the slope bound survive, and passage to the limit is justified by Gaussian tails.

For clarity, the concentration fact used here is the elementary strong-convexity estimate

\[
\log\mathbb E e^{t\ell(w-\mathbb Ew)}
\le\frac{t^2|\ell|^2}{2\kappa}.
\tag{15}
\]

For a smooth potential with Hessian at least \(\kappa\), the integration-by-parts identity for its diffusion generator gives the Poincaré bound
\(\operatorname{Var}(F)\le\kappa^{-1}\mathbb E|\nabla F|^2\).
Apply this to the linear functional \(\ell\) under every linearly tilted measure, whose curvature is unchanged; integrating the second derivative of its logarithmic moment generating function proves (15). Smooth approximation gives the stated nonsmooth convex case.

For a unit vector \(u\in\mathbb C^n\), the real linear functional \(u^*wu\) restricted to \(E\) has trace-metric norm at most one. A \(1/4\)-net with at most \(9^{2n}\) elements and (15) give

\[
\Pr_{\rm ext}
\{\|w-\mathbb E_{\rm ext}w\|_{\rm op}>t\}
\le2\,9^{2n}e^{-\kappa t^2/8}.
\tag{16}
\]

Choose (10) so that the mean in (14) is at most \(\delta/4\), and use \(t=\delta/4\). The right side is then at most \(0.1\). Because \(\mu_{\rm ext}\) agrees with the original density on \(\Omega\), conditioning on \(\Omega\) can only increase the mass of its inner ball.

The second-moment estimate can be proved on the original domain, without controlling the Hilbert–Schmidt score of the extension. Define

\[
Z(t)=\int_{t\Omega}e^{-\lambda n|w|^2+f(w)}dw,
\qquad 0<t\le1.
\]

Since \(t\Omega\) is increasing, \(Z'(1-)\ge0\). Substituting \(w=tz\) and differentiating gives

\[
2\lambda n\,\mathbb E_\Omega|w|^2
\le\Delta+\mathbb E_\Omega\langle w,\nabla f(w)\rangle.
\]

The last term is at most
\(S\sqrt{n\Delta}(\mathbb E_\Omega|w|^2)^{1/2}\).
Young's inequality proves (11).

## Cutoff energy

Choose a Lipschitz cutoff \(\chi(w)\), equal to one on the operator ball of radius \(\delta/2\), vanishing outside radius \(3\delta/4\), and satisfying

\[
0\le\chi\le1,\qquad |\nabla\chi|\le C/\delta.
\]

The operator norm is one-Lipschitz in the trace metric, so such a cutoff has a dimension-independent gradient bound. Smooth approximations inside the support margin are allowed. Put

\[
a(w)=\chi(w)e^{-\lambda n|w|^2/2}.
\tag{17}
\]

The inner-mass estimate bounds its squared norm below by \(0.9\) times the uncut integral on \(\Omega\). Using (11),

\[
\boxed{
\frac{\int_E|\nabla a(w)|^2e^{f(w)}dw}
{\int_Ea(w)^2e^{f(w)}dw}
\le C[(\lambda+S^2)n\Delta+\delta^{-2}]
\le C\lambda n\Delta.}
\tag{18}
\]

The case \(\Delta=0\) has no group cutoff and zero group-coordinate cost. For \(\Delta>0\), (10) absorbs the last term. Applying (5), (8) at every slice point yields the same bound uniformly in \(x\). At fixed \(\delta,\eta\), one may take

\[
\lambda=C_\delta(1+\sqrt m).
\tag{19}
\]

No maximum-to-minimum comparison of \(\det B_w\) enters the proof.

## Transfer to the actual orbit average

Let \(\Phi(w,x)\) be an injective product chart, and let a real slice cutoff \(b(x)\) be supported in its slice domain. Extend

\[
\zeta(\Phi(w,x))=a(w)b(x)
\]

by zero outside the chart. Define its actual orbit normalization

\[
\mathcal A(Y)=\int_G\zeta(gY)^2\,dg,
\tag{20}
\]

with normalized Haar measure. Let \(\mathcal B_w\) denote the orbit average of
\(b(x)^2|\nabla_w a(w)|^2\), evaluated using chart coordinates and set to zero outside the chart.

For every nonnegative invariant test function \(h\), Haar and Lebesgue invariance, followed by the injective chart change of variables, give

\[
\begin{aligned}
\int h(Y)\mathcal B_w(Y)\,dY
&=\int dx\,h(\chi(x))b(x)^2
\int dw\,|\nabla a(w)|^2\mathcal J(w,x)\\
&\le C\lambda n\Delta
\int dx\,h(\chi(x))b(x)^2
\int dw\,a(w)^2\mathcal J(w,x)\\
&=C\lambda n\Delta\int h(Y)\mathcal A(Y)\,dY.
\end{aligned}
\tag{21}
\]

The Jacobian factor independent of \(w\) cancels from (18). Both functions in (21) are invariant. Testing their invariant superlevel sets proves

\[
\boxed{\mathcal B_w(Y)\le C\lambda n\Delta\,\mathcal A(Y)}
\tag{22}
\]

almost everywhere. This argument does not assume a residual subgroup, regular orbit type, or a global quotient-coordinate formula.

The moving chart inverse also satisfies

\[
\|D_Yw\|_{\rm HS\to HS}
\le\frac{\sqrt{1+\alpha^2}}{(1-\zeta)\rho}.
\tag{23}
\]

Indeed, its normal block is
\(I_C^{1/2}\mathcal B_w(x)\), and the normal covector is
\(U_C^*-J_xP_0\). Both are core-only. In particular, arbitrarily large buffer fields do not appear in (23).

Using (23) in (21)–(22) proves the actual ambient group-cutoff estimate

\[
\boxed{
\frac{\mathcal B_{w,\rm amb}(Y)}{\mathcal A(Y)}
\le C\frac{\lambda n\Delta}{\rho^2}.}
\tag{24}
\]

The same assertion holds for a sum of charts with common upper constants, by summing before division. Since \(n\le N\) and \(\Delta\le n^2-1\), its physical kinetic cost is at most
\(C\lambda N^2/\rho^2\). A polylogarithmic cell count gives only a polylogarithmic loss through (19).

## The slice-cutoff term

The complete ambient cutoff gradient is

\[
\nabla_Y\zeta
=b(x)\nabla_Y a(w)+a(w)\nabla_Y b(x).
\tag{25}
\]

For the complete far threshold, the inverse map to retained core coordinates has a uniform Hilbert–Schmidt derivative bound. To see this, the retained part of the scalar orbit map comes only from omitted near directions, whose center gaps are less than \(\rho\); the hard component is removed by the fixed normal projection. Thus

\[
\|P_{0,\rm core}\mathcal G_XA_w|_E\|
\le \rho\delta+6(e\rho+K),
\]

and the block inverse together with (23) gives
\(\|D_Yx_{\rm core}\|\le C\).
For a buffer-independent \(b\), (25) therefore gives

\[
\frac{\mathcal B(Y)}{\mathcal A(Y)}
\le C\frac{\lambda n\Delta}{\rho^2}
+C\,\frac{
\int_Ga(w(gY))^2|\nabla_{\rm core}b(x(gY))|^2dg}
{\int_Ga(w(gY))^2b(x(gY))^2dg}.
\tag{26}
\]

The second ratio is not bounded by (18). It concerns where the residual orbit visits the slice cutoff, rather than the eliminated group-coordinate distribution.

Nor can a compact cutoff be assumed to satisfy a global pointwise bound
\(|\nabla b|^2\le Cb^2/\rho^2\) up to its zero boundary. An estimate for this remaining orbit-weighted ratio, or a chart-frame construction that handles its sum, is still required. The invariant outer operator-tube IMS partition controls a different normalization and does not supply it automatically.

Finally, the exact normalized IMS density is

\[
\mathcal L=\frac{\mathcal B}{\mathcal A}
-\frac{|\nabla\mathcal A|^2}{4\mathcal A^2}.
\tag{27}
\]

The negative term may cancel a common invariant factor in the slice cutoff. The present proof bounds the group contribution directly and does not discard that possible improvement when formulating the remaining problem.

The determinant-weighted Gaussian step and its transfer to the actual orbit average are therefore complete. Within this product-cutoff method, the remaining issue is the retained slice cutoff and its residual-orbit geometry. A separate construction now resolves inner normalization: [convolved gauge chart partition](convolved-gauge-chart-partition.md) gives arbitrary chart-supported cutoffs with a complete ambient IMS budget, and [chart fiber compression](chart-fiber-compression.md) transfers them without an additional negative cutoff-density term.
