# Yukawa image at the mass scale

## Result

The full Yukawa commutator column has a stronger rank bound than the preceding estimate obtained by bounding its coefficients separately. The improvement uses the bounded one-particle frequency band of a quadratic fermion observable. The dimension of the many-particle Clifford module does not enter that frequency band.

Use the true full physical Dirichlet operator on a fixed natural ball or annulus, with

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
x=r/\mathfrak s_N,\qquad \mathfrak s_N=\sqrt d\,N^{-1/6},\\
V=\frac dN v,\qquad f=\frac F{\sqrt{Nd}},\qquad
L=-h^2\Delta_y+2xf+2x^4V,\qquad
\Pi_\eta=\mathbf1_{[0,\eta]}(L).
\end{gathered}
\tag{1}
$$

All physical rotation types and both fermion parities are retained. For every fixed real smooth function $g$ on a neighborhood of $[-4\sqrt2,4\sqrt2]$, and every fixed $E_0<\infty$,

$$
\boxed{
\|L^{1/2}g(f)\Pi_\eta\|^2
\le \eta\|g(f)\Pi_\eta\|^2
+C_{g,E_0}\left(h^2+\frac h{\sqrt{Nd}}\right),
\qquad 0\le\eta\le E_0.
}
\tag{2}
$$

The error is $O_{g,E_0}(h^{7/4})$. At the original mass window

$$
\varepsilon=\frac b{dN^{4/3}}\asymp h^{5/3},\qquad b>0\ \text{fixed},
\tag{3}
$$

this gives

$$
\boxed{
\|L^{1/2}g(f)\Pi_\varepsilon\|^2
\le\varepsilon\bigl(\|g(f)\Pi_\varepsilon\|^2+O_g(N^{-1/6})\bigr).
}
\tag{4}
$$

Thus a fixed smooth Yukawa multiplier has image energy at the original mass order. The preceding [polynomial-image theorem](core-yukawa-packet.md) gave the larger error $O(h^{3/2})$ for this image. The separate [actual force theorem](core-force-packet.md), completed in this batch, removes the scalar-derivative loss as well and extends the mass-order bound to every fixed mixed polynomial. Equation (2) is the independent Yukawa-function input, with no angular compression or outgoing projection.

These are forty-first-batch derivations, pending independent review. They do not assert invariance of the exact original spectral interval, separate centered-charge norms, or a spectral count. They also do not decide the increasing-rank positive point-spectrum question.

The same mass-order estimate holds for compact natural-radius observation of the actual global low spectral packet, including its continuous part. This extension and a quantitative shrinking Yukawa-band version are stated below.

## Bounded-frequency quadratic row

We first record an elementary row estimate. Let $A$ and $B_j$ be real skew matrices on a finite-dimensional real one-particle space. In the CAR normalization $\{\psi_r,\psi_s\}=\delta_{rs}$, set

$$
\mathcal J(B)=-\frac i2\psi^{\mathsf T}B\psi,
\qquad T_j=\mathcal J(B_j),\qquad H=\mathcal J(A).
\tag{5}
$$

If $\|A\|\le\Lambda$, then

$$
\boxed{
\left\|([H,T_j])_j\right\|
\le C\Lambda\left\|(T_j)_j\right\|,
}
\tag{6}
$$

where the row notation is the operator column from the Clifford module to its direct sum over $j$. The constant is independent of the one-particle dimension, the Clifford dimension and the number of indices. For every fixed integer $m\ge1$, the same argument gives

$$
\left\|\bigl(\operatorname{ad}_H^mT_j\bigr)_j\right\|
\le C_m\Lambda^m\left\|(T_j)_j\right\|.
\tag{7}
$$

Here is a direct proof avoiding a many-particle operator-norm estimate for $H$. The quadratic commutator identity gives

$$
T_j(t)=e^{itH}T_je^{-itH}
=\mathcal J(e^{tA}B_je^{-tA}).
\tag{8}
$$

The column norm of $T(t)$ equals that of $T(0)$ for every real $t$. Diagonalize $A$ over the complexified one-particle space. Its eigenvalues are $i\lambda_a$, $|\lambda_a|\le\Lambda$. Every matrix entry on the right of (8), and hence the full operator-valued column, is a finite linear combination of frequencies $\lambda_a-\lambda_b$ in $[-2\Lambda,2\Lambda]$.

Choose one smooth compactly supported Fourier cutoff equal to one on $[-2,2]$. Its derivative-reproducing inverse Fourier kernel $k_m$ satisfies

$$
\int_{\mathbb R}k_m(t)e^{i\xi t}\,dt=(i\xi)^m
\quad\text{for }|\xi|\le2,
\qquad \|k_m\|_{L^1}<\infty.
\tag{9}
$$

Rescaling this fixed Schwartz kernel to the band $[-2\Lambda,2\Lambda]$ gives an $L^1$ norm $C_m\Lambda^m$. Apply (9) to the finite frequency expansion of (8). Then $T^{(m)}(0)$ is the integral of that kernel against $T(t)$, so its column norm is at most $C_m\Lambda^m\|T(0)\|$. Since $T^{(m)}(0)=i^m\operatorname{ad}_H^mT$, this proves (6)–(7). For $\Lambda=0$ the commutator vanishes directly.

Although $\|H\|$ itself may grow with the one-particle dimension, the frequencies relevant to conjugation of a quadratic observable are bounded by $2\|A\|$. Taking a separate many-particle commutator bound would lose this distinction.

## Actual Yukawa column

Retain the actual matrices from [the full Yukawa calculation](core-yukawa-packet.md#full-coefficient-commutator):

$$
F_j=\mathcal J(A_j),\qquad
A_j=\Gamma^I\otimes A_a,
\qquad j=(I,a),\qquad
A(\omega)=\sum_j\omega_jA_j.
\tag{10}
$$

Write $\omega=(X_1,\ldots,X_9)$ in the trace-orthonormal Hermitian color basis, so $\sum_I\operatorname{Tr}X_I^2=1$. The adjoint action satisfies

$$
\|A(X_I)\|\le2\|X_I\|_{\rm op}
\le2\|X_I\|_{\rm HS},
\qquad
\|A(\omega)\|
\le2\sum_I\|X_I\|_{\rm HS}\le6.
\tag{11}
$$

The [complete coefficient row](core-low-degree-yukawa.md) gives

$$
\left\|(F_j)_j\right\|^2
=\left\|\sum_jF_j^2\right\|\le240Nd.
\tag{12}
$$

Apply (6) pointwise with $A=A(\omega)$, using (11)–(12). It follows that

$$
\boxed{
\left\|([F(\omega),F_j])_j\right\|
\le C\sqrt{Nd}.
}
\tag{13}
$$

The earlier coefficientwise trace-norm bound gave $C N\sqrt d$ for this column. The gain in (13) retains the correlations between all coefficient matrices.

Put $f_j=F_j/\sqrt{Nd}$. Since $\nabla_{S,j}f=f_j-\omega_jf$,

$$
\boxed{
\left\|([f,\nabla_{S,j}f])_j\right\|
\le\frac C{\sqrt{Nd}}.
}
\tag{14}
$$

The same proof of (7) gives the stronger family

$$
\left\|\bigl(\operatorname{ad}_f^m(\nabla_{S,j}f)\bigr)_j\right\|
\le C_m(Nd)^{-m/2},\qquad m\ge1\ \text{fixed}.
\tag{15}
$$

These bounds hold on the full fermion module at every angular point. No angular degree, gauge singlet coefficient, or fermion trace is used. Physical gauge covariance is preserved when they are used as multiplication estimates.

## Smooth functional calculus

Extend $g$ smoothly to a compactly supported real function on the real line without changing it near the spectrum of $f$, which lies in $[-4\sqrt2,4\sqrt2]$. Let

$$
A_1(g)=\int_{\mathbb R}|t|\,|\widehat g(t)|\,dt,
\tag{16}
$$

with fixed Fourier normalization. This is finite. Duhamel differentiation of $e^{itf}$, followed by the full derivative-row estimate $\|((\nabla_{S,j}f)u)_j\|\le\sqrt{240}\|u\|$, gives

$$
\left\|((\nabla_{S,j}g(f))u)_j\right\|
\le C A_1(g)\|u\|.
\tag{17}
$$

For the commutator, write

$$
\begin{aligned}
\nabla_j e^{isf}
&=i\int_0^s e^{irf}(\nabla_jf)e^{i(s-r)f}\,dr,\\
[e^{itf},\nabla_jf]
&=i\int_0^t e^{i\ell f}[f,\nabla_jf]e^{i(t-\ell)f}\,d\ell.
\end{aligned}
\tag{18}
$$

The intervals are oriented for negative $s,t$. All right and left multipliers in these integrals are unitary and independent of $j$. Thus (14) and the two Fourier integrals imply

$$
\boxed{
\left\|([g(f),\nabla_{S,j}g(f)])_j\right\|
\le\frac{C A_1(g)^2}{\sqrt{Nd}}.
}
\tag{19}
$$

Cartesian derivatives of this angular multiplier insert $x^{-1}$. A polynomial $g$ is covered by choosing any fixed smooth extension equal to that polynomial near the bounded spectrum of $f$; the result does not require a globally integrable polynomial Fourier transform.

## Actual form estimate

The Hermitian multiplier $G=g(f)$ commutes with the actual potential $2xf+2x^4V$. The matrix multiplier identity is

$$
\begin{aligned}
q_L[Gu]
={}&\operatorname{Re}\langle G^2u,Lu\rangle
+h^2\sum_j\|(\partial_jG)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[G,\partial_jG]u\rangle.
\end{aligned}
\tag{20}
$$

For a unit $u\in\operatorname{Ran}\Pi_\eta$, the spectral term is bounded by $\eta\|G\Pi_\eta\|^2$. This is a whole-packet operator estimate and does not replace that norm by $\|Gu\|$ for an arbitrary individual packet vector.

The positive scalar potential, bounded Yukawa term and bounded outer radius give $\|h\nabla_yu\|\le C_{E_0}$. On an annulus $x^{-1}$ is bounded; on a ball the scaled Hardy inequality gives $\|x^{-1}u\|\le C_{E_0}$. Equations (17) and (19) therefore bound the two errors in (20) by

$$
C_{g,E_0}h^2,
\qquad
C_{g,E_0}\frac h{\sqrt{Nd}},
\tag{21}
$$

respectively. This proves (2). At each fixed rank, the smooth angular functional calculus has derivative bounded by a constant times $x^{-1}$, so Hardy and physical form closure justify (20) on the ball. The multiplier preserves the gauge constraint and the Dirichlet boundary trace.

The ratio of the error in (21) to (3) is $O_b(N^{-1/6})$. This proves (4). Bounded smooth radial scalar factors may be inserted with the same energy order by the actual charge product rule, adding only an $O(h^2)$ term and changing the constant. For a complex smooth function, separate its real and imaginary parts to obtain an $O_g(\eta+h^{7/4})$ form bound.

## Compact observation of the global packet

Now let $L$ be the full global normalized physical Hamiltonian and $\Pi_\eta$ its entire low spectral projection. Fix a smooth compact radial cutoff $\chi(x)$ in natural units. For every real smooth $g$ as above,

$$
\boxed{
\|L^{1/2}\chi g(f)\Pi_\eta\|^2
\le\eta\|\chi g(f)\Pi_\eta\|^2
+C_{\chi,g,E_0}\left(h^2+\frac h{\sqrt{Nd}}\right).
}
\tag{22}
$$

Choose a second fixed compact radial cutoff $\chi_0$ equal to one near the support of $\chi$. Scalar spectral IMS gives

$$
q_L[\chi_0u]\le\eta\|\chi_0\Pi_\eta\|^2+Ch^2,
\qquad
\|h\nabla_y(\chi_0u)\|+\|x^{-1}\chi_0u\|\le C_{\chi_0,E_0}
\tag{23}
$$

for a unit vector in the full packet. The second inequality follows from the positive quartic potential, the bounded Yukawa term on this compact support and Hardy. It requires no global bound for the ordinary kinetic energy of $u$.

Apply (20) to $G=\chi g(f)$. Its matrix commutator satisfies $[G,\partial_jG]=\chi^2[g(f),\partial_jg(f)]$; the derivative of $\chi$ contributes no such commutator. Every gradient pairing therefore lies where $\chi_0=1$ and is controlled by (23). The additional scalar cutoff derivative costs $O(h^2)$. This proves (22). Compact physical localization and form closure justify the calculation for the global packet. In particular (22) does not replace that packet by an outer Dirichlet spectral equation.

## Shrinking Yukawa interval

The constants in the derivative errors (17)–(21) are bounded by a fixed multiple of $A_1(g)^2$. Let $g_0$ be one fixed real compactly supported smooth profile and put

$$
g_{s,a}(t)=g_0((t-s)/a),\qquad 0<a\le1.
\tag{24}
$$

Fourier scaling gives $A_1(g_{s,a})=a^{-1}A_1(g_0)$ uniformly in the center $s$. Thus both (2) and (22) have the uniform error

$$
C_{g_0,E_0}a^{-2}\left(h^2+\frac h{\sqrt{Nd}}\right),
\tag{25}
$$

with the fixed radial-cutoff constants added in the global case. At mass energy, any widths satisfying $a_N\gg N^{-1/12}$ make (25) $o(\varepsilon)$. For example $a_N=N^{-1/24}$ is allowed. The constants are uniform in the interval center.

This is an absolute form-error estimate for a unit input. If the observed norm in a particular shrinking interval is very small, it does not by itself bound the Rayleigh quotient after renormalizing that observation. Neither arbitrary sharp characteristic functions nor a uniform sum over a growing number of intervals is asserted.

## Capture and remaining target

For every $A>0$, nonnegativity of $L$ and (4) give

$$
\boxed{
\|\mathbf1_{(A\varepsilon,\infty)}(L)g(f)\Pi_\varepsilon\|^2
\le\frac1A\left(\|g(f)\Pi_\varepsilon\|^2+O_g(N^{-1/6})\right).
}
\tag{26}
$$

Thus any fixed smooth Yukawa image can be captured, with arbitrarily small fixed norm loss, in a fixed enlargement of the original mass window. The enlargement factor depends on the desired loss and the multiplier. This is finer than capture in a window with a different power of rank. It is not exact invariance at $A=1$, and it gives no multiplicity estimate by itself.

The separate [actual force theorem](core-force-packet.md) improves the scalar-potential image error to the same $O(h^{7/4})$ order. Together the two estimates give mass-order form control and fixed-enlargement capture for every fixed mixed polynomial, and improve the [joint constraint](core-packet-constraint.md) to $O(h^{5/12})$ at mass energy. These stronger inputs leave the separate centered-charge norms, coupled angular count and original spectral question unresolved.

## Forty-second-batch continuation

The [forty-second-batch joint resolution](core-mass-scale-resolution.md) extends the fixed-polynomial force and image bounds to compact observation of the actual global packet. Its exact finite Fourier frame gives a growing simultaneous potential–Yukawa observation with total mass-order energy and no extra channel-count factor. The separate [homogeneous-Yukawa calculation](core-potential-frame-frequency.md) supplies an additional Clifford-valued kinetic constraint. Neither result gives a coupled angular count.
