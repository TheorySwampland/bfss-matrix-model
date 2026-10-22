# SU(3) numerical transverse localization

Date: 2026-10-22. Batch: 074. Status: explicit global transverse localization constants for actual physical eigenvectors, followed by a numerical binary fast-cutoff source budget. No position moment, child spectral estimate, or parent projection is assumed. The [ENTRY](../ENTRY.md) was read fully.

The cutoff and domain argument is the accepted [transverse eigenfunction localization](transverse-eigenfunction-localization.md). This note supplies numerical polynomial constants and retains the resulting bounds through a specified actual source column. It uses the new [binary normal geometry](su3-explicit-binary-normal-geometry.md) only after proving the global estimate.

## Global polynomial constant

Write

$$
H_3=-\tfrac12\Delta+V+V_F,\qquad
V=\tfrac12\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|_{\mathrm{HS}}^2,\qquad
\rho=\sqrt{1+|X|^2},\qquad U=V/\rho.
\tag{1}
$$

The Frobenius commutator inequality
\(\|[A,B]_{\mathbb R}\|_{\mathrm{HS}}\le2\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}\)
follows from the two product bounds separately. Applied to the commutator map and its differential, it gives

$$
0\le V\le|X|^4,\qquad
|dV(X)[h]|^2\le16|X|^2V(X)|h|^2.
\tag{2}
$$

Indeed the squared norm of its differential is at most \(8|X|^2|h|^2\), while the squared norm of the commutator map is \(2V\). Consequently

$$
|\nabla U|
\le\frac{4|X|\sqrt V}{\rho}+\frac{V}{\rho^2}
\le5\sqrt V,\qquad
|\nabla U|^2\le25V.
\tag{3}
$$

The actual full-fermion estimate in [first-moment Hermite capture](first-moment-hermite-capture.md), equation (9), supplies

$$
\|V_F(X)\|\le16\sqrt3\,|X|\le28\rho.
\tag{4}
$$

This is an ambient matrix bound and remains valid on the physical gauge subspace.

## Explicit weighted eigenvector bound

Let \(H_3\psi=E\psi\), \(0\le E\le M\), and put

$$
b=M+29,\qquad
F_K=\min(U/10,K),\qquad
w_K=\rho^{-1/2}e^{F_K}.
\tag{5}
$$

All these multipliers are gauge invariant. The spatial-cutoff localization identity first gives the separate weighted domain
\(\rho^{-1/2}\nabla\psi,\sqrt{V/\rho}\,\psi\in L^2\), exactly as in the cited transverse theorem. For fixed \(K\), (3) then justifies removal of the spatial cutoff in the identity for \(w_K\). The only exponential truncation remaining is the bounded \(F_K\); no final exponential integrability is presumed.

The actual localization identity and the elementary derivative bound are

$$
\begin{aligned}
\tfrac12\|\nabla(w_K\psi)\|^2
+\int w_K^2\langle\psi,(V+V_F-E)\psi\rangle
&=\tfrac12\int|\nabla w_K|^2|\psi|^2,\\
\tfrac12|\nabla w_K|^2
&\le e^{2F_K}\left(\tfrac14\rho^{-3}
+\rho^{-1}|\nabla F_K|^2\right)
\le e^{2F_K}\left(\tfrac14+\tfrac14U\right).
\end{aligned}
\tag{6}
$$

Using (4), dropping the nonnegative kinetic term, and slightly enlarging the constant gives

$$
\int\left(\tfrac34U-b\right)e^{2F_K}|\psi|^2\le0.
\tag{7}
$$

On \(U\ge4b\), the coefficient is at least \(U/2\). On \(U<4b\), the exponential is at most \(e^{4b/5}\). Thus, writing \(A_j(K)=\int U^j e^{2F_K}|\psi|^2\),

$$
\int_{U\ge4b}Ue^{2F_K}|\psi|^2
\le2b e^{4b/5}\|\psi\|^2,\qquad
A_0(K)\le\tfrac32 e^{4b/5}\|\psi\|^2,\qquad
A_1(K)\le6b e^{4b/5}\|\psi\|^2.
\tag{8}
$$

Monotone convergence supplies the uniform actual estimate

$$
\boxed{
\int(1+U)e^{U/5}|\psi|^2
\le C_M\|\psi\|^2,\qquad
C_M=(8b+2)e^{4b/5}.
}
\tag{9}
$$

The same identity retains weighted kinetic control. Equation (6) gives
\(\|\nabla(w_K\psi)\|^2\le2bA_0(K)+A_1(K)/2\).
The product rule then yields
\[
\int\rho^{-1}e^{2F_K}|\nabla\psi|^2
\le(4b+1)A_0(K)+2A_1(K).
\]
Combining this with (8), adding the quartic term \(A_1(K)\), and taking the limit gives

$$
\boxed{
\int\rho^{-1}e^{U/5}
\left(|\nabla\psi|^2+V|\psi|^2\right)
\le K_M\|\psi\|^2,\qquad
K_M=(24b+2)e^{4b/5}.
}
\tag{10}
$$

The numerical choices contain slack. For the band \(0\le E\le1\), \(b=30\) and \(e^8<3000\) give

$$
C_1<7\cdot10^{12},\qquad K_1<2\cdot10^{13}.
\tag{11}
$$

The estimate holds for every vector in an entire same-energy eigenspace, including degenerate superpositions, and therefore for every normalized-charge orbit member. It is not a radial moment estimate inside a commuting valley.

## Actual binary collar

In the true \(2+1\) normal chart, retain the arbitrary noncommuting child \(B\), the center radius \(r\), and the physical normal vector \(Y\). The numerical geometry note proves, on
\[
r\ge32,\qquad |B|\le r/32,\qquad \tfrac12\le |Y|\le1,
\]
the actual potential inequality

$$
V(X)\ge\frac{17}{100}\rho^2,\qquad
U(X)\ge\frac{17}{100}\rho.
\tag{12}
$$

Let \(\mathcal A_{\mathrm f}\) denote any subset of this valid collar. For every \(p\ge0\), (9) gives

$$
\int_{\mathcal A_{\mathrm f}\cap\{\rho\ge R\}}
\rho^{2p}|\psi|^2
\le C_M R^{2p}e^{-17R/500}\|\psi\|^2,
\qquad
R\ge\max\{1,1000p/17\}.
\tag{13}
$$

The condition makes \(\rho^{2p}e^{-17\rho/500}\) decreasing. The derivative version follows from (10):

$$
\int_{\mathcal A_{\mathrm f}\cap\{\rho\ge R\}}
\rho^{2p}\left(|\nabla\psi|^2+V|\psi|^2\right)
\le K_M R^{2p+1}e^{-17R/500}\|\psi\|^2,
\qquad
R\ge\max\{1,500(2p+1)/17\}.
\tag{14}
$$

These are estimates on the physical eigenvector before any fast projection. An output of a projection or inverse is not assigned the collar support.

## Fast-cutoff source

Choose the fixed physical fast switch
\(\chi_{\mathrm f}(X)=1-\theta(4|Y|-1)\) on the valid normal chart. It is constant off its transition \(1/2<|Y|<3/4\). In true normal coordinates the fiber radius has the exact physical derivative
\[
d|Y|=\langle Y,dX\rangle/|Y|,\qquad |\nabla_X|Y||=1.
\]
To see this directly, its pairing with every base tangent and every gauge-orbit tangent is zero; the normal connection is skew and hence preserves \(|Y|\). Thus no coordinate-condition number enters this particular scalar cutoff. The physical Clifford symbol gives

$$
|[Q_\alpha,\chi_{\mathrm f}]\psi|^2
=\tfrac12|\nabla\chi_{\mathrm f}|^2|\psi|^2
\le200\,\mathbf1_{\mathcal A_{\mathrm f}}|\psi|^2.
\tag{15}
$$

Let \(\tau_a\) be any actual normalized slow-channel factors with
\(\sum_a\tau_a^2\le1\), and include only this specified fast derivative in
\(F_{a,\mathrm f}=\tau_a[Q_\alpha,\chi_{\mathrm f,a}]\psi\).
Different binary collars all satisfy (12), so (13), with \(p=2\), gives

$$
\sum_a\|\rho^2\mathbf1_{\rho\ge R}F_{a,\mathrm f}\|^2
\le200C_MR^4e^{-17R/500}\|\psi\|^2,\qquad R\ge128.
\tag{16}
$$

Inserting a normalized fast extraction or a direct isometric transport preserves this bound, because its retained center radius is at most \(\rho\), as in the [radial source calculation](physical-radial-cutoff-source-budget.md). Other derivatives of \(\tau_a\) are separate columns.

The full charge-sign orbit introduces no additional count factor. The two-column current uses the matched factor \(4M+1\), and the complete-product dual norm is \(2\cdot10^9\). Therefore the contribution of this selected exceptional source obeys

$$
\boxed{
|\mathfrak R_{\mathrm f}|
\le\varepsilon\mathcal E_{\mathrm{sum}}
+\frac{8\cdot10^{20}C_M(4M+1)}{\varepsilon}
R^4e^{-17R/500}
\sum_I\|\zeta_I\|^2.
}
\tag{17}
$$

For \(M\le1\), its explicit coefficient is
\[
\frac{2.8\cdot10^{34}}{\varepsilon}R^4e^{-17R/500};
\]
allocating \(\varepsilon=1/2\) gives \(5.6\cdot10^{34}R^4e^{-17R/500}\).
Every displayed numerical constant concerns the original physical column before contraction, with the actual gauge and fermion normalization.

The global localization constants (9)–(10) are available for other specified coercive collars as soon as their physical potential lower bound and polynomial coefficient bounds are evaluated. The note does not assign (17) to all exceptional sources collectively: normalized angular-cutoff derivatives, the remaining outer SU(3) charge coefficients, and their assembly are still separate physical inputs.
