# Quintic floor weight gradient

Date: 2026-10-20. Batch: 071. This note records the weight-gradient bounds for the explicit profile in [quintic normal floor margin](quintic-normal-floor-margin.md). They supplement the potential derivative bounds in [quintic incompatible-tree bound](quintic-floor-incompatible-tree-bound.md), and keep the ground-state derivative exactly.

Here \(\rho\) denotes the homogeneous center radius, not the physical inhomogeneous position weight. Put \(K=\sqrt{K_0}=\delta^{-1}e^4\), with \(\delta=10^{-4}\). For the full three-tree weight \(W=w_4h^{-1/2}\), the bounds are

$$
|\nabla U\cdot\nabla\log W|
\le G_0h\rho^2,\qquad
|(\operatorname{Hess}U)\nabla\log W|
\le G_1h\rho,\qquad
G_0=\frac{14}{\delta},\qquad G_1=1000K.
\tag{1}
$$

All calculations are initially on the regular set of the cluster weights. The uniform bounds extend across its limiting strata in the established current-form interpretation.

## Tree reduction

Write \(W=\sum_jW_j\), where \(j=12,13,23\). Since the adaptive factor is common,

$$
\nabla\log W=\sum_j\pi_j\nabla\log W_j,\qquad
\pi_j=W_j/W,\qquad \pi_j\ge0,\qquad\sum_j\pi_j=1.
\tag{2}
$$

It is therefore enough to prove the same bounds for each tree in its relevant region.

Outside all three modified tubes, each pair radius obeys
\(\rho_j\ge\delta\rho/\sqrt{1+\delta^2}\), and \(q=\rho\).
The root and adaptive logarithmic gradients together have norm at most \(9/(2\rho)\); the pair contribution is at most \(9/(2\rho_j)\). Thus
\(|\nabla\log W_j|\le14/(\delta\rho)\).
Here \(|\nabla U|=h\rho^3\), while the previously proved global Hessian bound is \(45h\rho^2\). This proves \(G_0\le14/\delta\) and \(G_1\le630/\delta\le630K\) in this region.

Inside one modified tube use \(r=|y|\), \(s=|x|\), \(t=s/r\le\delta\), and \(\rho^2=r^2+s^2\). An incompatible tree has the bound
\(|\nabla\log W_j|\le13/r\le14/\rho\)
from the incompatible-tree calculation. The elementary gradient bound below then gives \(G_0\le70\), and the global Hessian estimate gives \(G_1\le630\). Both fit inside (1).

## Compatible tree

For the singular compatible tree,
\(W_c=\rho^{-9/2}s^{-9/2}h^{-1/2}\).
Let \(A=1+2H\), \(\sigma=b/t\), and \(u=L/(L+q)\). Direct differentiation at fixed \(L\) gives

$$
U_r=hr^3A(A-t^2\sigma),\qquad
U_s=hr^3At\sigma,\qquad
|\nabla U|\le5h\rho^3,\qquad
U_s/s=hr^2A\sigma\le2h\rho^2.
\tag{3}
$$

Indeed \(1\le A\le2\), \(0\le\sigma\le1\), and \(t\le1/8\). The radius satisfies \(q\ge\rho\) and \(|\nabla q|\le3/2\). Separating the singular normal logarithm gives

$$
\nabla\log W_c=-\frac9{2s}e_s+\ell_{\mathrm{sm}},\qquad
\ell_{\mathrm{sm}}
=-\frac92\frac{(y,x)}{\rho^2}
+\frac32\frac{\nabla q}{L+q},
\qquad
|\ell_{\mathrm{sm}}|\le\frac{27}{4\rho}.
\tag{4}
$$

Equations (3)–(4) prove
\(|\nabla U\cdot\nabla\log W_c|
\le(135/4+9)h\rho^2=(171/4)h\rho^2\).
In particular the singular \(1/s\) has canceled before the estimate; it is not replaced by \(1/\eta\).

For the Hessian contraction, let \(X=b'-b/t\). Its normal column is
\((\operatorname{Hess}U)e_s=U_{rs}e_r+U_{ss}e_s\), with

$$
\begin{aligned}
\frac{U_{ss}}{hrs}
&=\frac{A(\sigma+X)}t+(3u-1)t\sigma^2,\\
\frac{U_{rs}}{hrs}
&=A\bigl((3u-1)\sigma-X\bigr)
+(1-3u)t^2\sigma^2.
\end{aligned}
\tag{5}
$$

On the untrimmed ramp, \(|X|\le4\sigma\) and \(\sigma/t\le K\). Hence the absolute values of the two right sides are at most \(12K\) and \(13\), respectively.

On the flat start, put \(\nu=\beta t^4\). The bounds are
\(\sigma\le\nu\le1\), \(|X|\le14\nu\), and
\(\nu/t=\beta t^3\le8B\eta<1\).
Thus the same two right sides are at most \(31\) and \(33\). On both regions it is safe to use \(40K\) and \(33K\). Combining this with \(\|\operatorname{Hess}U\|\le45h\rho^2\) in the smooth part of (4) gives

$$
|(\operatorname{Hess}U)\nabla\log W_c|
\le\left[\frac92(40+33)K+\frac{27}{4}\,45\right]h\rho
\le\frac{2529}{4}K\,h\rho
<1000K\,h\rho.
\tag{6}
$$

Here \(r\le\rho\) and \(K\ge1\) were used. The regionwise bounds and the exact average (2) prove (1) for the full weight.

## Current convention

The exact energy is the ground-state current form from [common cluster tree weight](common-cluster-tree-weight.md), equations (11)–(12), with the adaptive weight of [Mellin plateau current](fixed-rank-mellin-plateau-current.md):

$$
\begin{aligned}
\mathcal E_L[f]
&=\int W^2\operatorname{Hess}U_L
\left(\nabla(f/W),\nabla(\overline f/W)\right)
+\int\mathcal R_W[U_L]|f|^2\\
&=\langle f,i[T,A_L]f\rangle,\qquad
D_W=\nabla-\nabla\log W,\qquad T=-\tfrac12\Delta.
\end{aligned}
\tag{7}
$$

Consequently its kinetic term controls \(D_Wf\) in the Hessian metric. Any source estimate involving the ordinary derivative must retain the weight-gradient corrections bounded in (1). No unweighted-gradient energy identity is asserted.
