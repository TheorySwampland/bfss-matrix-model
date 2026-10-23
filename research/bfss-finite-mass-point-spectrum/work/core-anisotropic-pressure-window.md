# Anisotropic pressure window and affine localization cost

**Batch 80 update.** The [moving-fermion comparison](core-moving-fermion-heat.md) keeps the complete thermal force and stiffness debit, and [temporal entropy](core-thermal-path-entropy.md) supplies an extensive improvement relative to its scalar heat. The [assembly obstruction](core-pressure-assembly-obstruction.md) rules out the stated direct homothetic-ellipsoid certificate on its low-quartic region and quantifies broad-axis coverage loss. Clipped geometry with a smaller actual displacement radius remains outside that obstruction.

## Result

The actual local oscillator comparison admits an exact frequency-dependent spatial weight smaller than the earlier isotropic Gaussian weight. The new heat bound retains every zero mode, the negative affine-shift factor and the complete nonlinear error. A corresponding fixed-matrix translation-frame benchmark depends on an effective number of soft directions instead of the full dimension $9d$.

This is a local interface, not a global source construction. The Gaussian minimizing the moment-based Fisher cost has unbounded support and becomes broad in hard oscillator directions. Nonlinear excursions and center-dependent frame normalization remain. A complementary uncertainty theorem shows that localization in a small native affine radius still costs order-one kinetic energy on a capped noncommuting region.

This batch-79 derivation uses the existing [actual affine comparison and Mehler normalization](core-quantum-transverse-heat.md) and [universal pressure theorem](core-universal-fractional-determinant.md). New conclusions await independent review.

## Native oscillator and exact weight

On the original real bosonic space of dimension $n=9d$, retain

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad \beta=td.
\tag{1}
$$

At a fixed Hermitian center $y$, put $M_y=L_y^*L_y$, including its entire kernel, and

$$
B_\varepsilon=(1-\varepsilon)\frac dN M_y,\qquad
\Theta=\beta h\sqrt{B_\varepsilon}
=\beta\delta\sqrt{1-\varepsilon}\sqrt{M_y},
\qquad 0<\varepsilon<1.
\tag{2}
$$

The native affine oscillator is

$$
H^{\rm osc}_{y,\varepsilon}
=-h^2\Delta_z+
\langle z+y/2,B_\varepsilon(z+y/2)\rangle+2\Phi(y).
\tag{3}
$$

The shift $y/2$ follows from the exact quadratic commutator identity and is retained. Define

$$
g(\theta)=\frac{2\theta}{\sinh(2\theta)},\qquad g(0)=1,
\qquad G=g(\Theta),\qquad C_\beta=\frac{G}{\beta h^2}.
\tag{4}
$$

Every eigenvalue of $G$ is strictly positive at finite time. In an oscillator coordinate with frequency $\omega\ge0$, write $\theta=\beta h\omega$ and $p=(\omega/h)\tanh\theta$. The accepted diagonal Mehler formula gives

$$
\int_{\mathbb R}e^{-\gamma z^2}K_\omega(z,z)\,dz
=
\left[
4\beta h^2\gamma\frac{\sinh(2\theta)}{2\theta}
+4\sinh^2\theta
\right]^{-1/2}
\exp\left[-\frac{\gamma p}{\gamma+p}\frac{y_\omega^2}{4}\right].
\tag{5}
$$

At $\gamma=(\beta h^2)^{-1}g(\theta)$, both factors simplify exactly:

$$
\left[
4\beta h^2\gamma\frac{\sinh(2\theta)}{2\theta}
+4\sinh^2\theta
\right]^{-1/2}=\frac1{2\cosh\theta},
\qquad
\frac{\gamma p}{\gamma+p}
=\frac{g(\theta)\tanh^2\theta}{\beta h^2}.
\tag{6}
$$

Indeed, $p/\gamma=\sinh^2\theta$. At zero frequency, the Gaussian prefactor is $1/2$ and the shift exponential is $1$. The chosen $\gamma$ is the smallest scalar weight for which the first factor in (5) is at most $(2\cosh\theta)^{-1}$. The earlier constant weight $(\beta h^2)^{-1}$ is stronger than necessary in every positive-frequency direction.

## Actual local heat theorem

Let $\Omega$ be an actual translated Dirichlet domain with

$$
\langle z,C_\beta z\rangle\le dL,\qquad
|z|\le R,\qquad \tau(z)\le T
\quad(z\in\Omega),\qquad L>0.
\tag{7}
$$

The original affine comparison gives, on the native form domain,

$$
H_\Omega\ge H^{\rm osc}_{y,\varepsilon,\Omega}-E_\Omega,
\qquad
E_\Omega=\frac{2d}{N\varepsilon}T^2R^2+8\sqrt2R.
\tag{8}
$$

Here the quartic remainder uses $\|B(z)\|^2\le2\tau(z)^2|z|^2$ with coefficient at most $d/(N\varepsilon)$. The second term is the accepted full-Clifford Yukawa variation. No unrestricted Gaussian average of a positive quartic exponential is used.

Use $\mathbf1_\Omega(z)\le\exp(dL-\langle z,C_\beta z\rangle)$ in scalar Dirichlet heat-kernel domination. Multiplication of (5)–(6), with the full fermion trace, gives

$$
\begin{aligned}
\log\operatorname{Tr}e^{-\beta H_\Omega}
\le{}&
dL-d\log2+\mathcal P_{c,\varepsilon}(y)+\beta E_\Omega
-\frac{\langle y,G\tanh^2(\Theta)y\rangle}{4\beta h^2},
\\
\mathcal P_{c,\varepsilon}(y)
={}&\frac12\operatorname{Tr}\log\cosh(c|A_y|)
-\operatorname{Tr}\log\cosh
\left(c\sqrt{1-\varepsilon}\sqrt{M_y}\right),
\qquad c=\beta\delta.
\end{aligned}
\tag{9}
$$

All $9d$ real bosonic coordinates and $8d$ fermionic pairs give the factor $2^{-d}$. The affine shift is nonpositive and contains the original bosonic vector $y$.

The accepted bound $\delta\operatorname{Tr}\sqrt{M_y}\le12|y|$ yields $\mathcal P_{c,\varepsilon}\le\mathcal P_c+12\beta\varepsilon|y|$. Thus

$$
\boxed{
\begin{aligned}
\frac1d\log\operatorname{Tr}e^{-tdH_\Omega}
\le{}&L-\log2+\frac{\mathcal P_c(y)}d
+t\left(E_\Omega+12\varepsilon|y|\right)\\
&-\frac{\langle y,G\tanh^2(\Theta)y\rangle}{4t}.
\end{aligned}
}
\tag{10}
$$

The universal inequality $\mathcal P_c(y)\le0$, with its strict noncommuting deficit, applies at every center. Equation (10) concerns the original interacting local operator.

On the center cap $\tau(y)\le M_0/\sqrt N$, one has $\|\Theta\|\le6tM_0$ and $G\ge g(6tM_0)I$. Therefore the full ellipsoid in (7) has

$$
R^2\le\frac{tL}{g(6tM_0)}.
\tag{11}
$$

If the domain also stays inside the original color cap, then $T\le2M_0/\sqrt N$, and the quartic term in (8) is at most $8M_0^2R^2/\varepsilon$. This is a legitimate nonlinear error bound; small weighted radius alone is not a substitute for it.

## Exact covariance and Fisher optimization

Fix a positive matrix $C$ on $\mathbb R^n$. Let $w\in H^1(\mathbb R^n)$ be real, normalized and centered, with finite positive-definite covariance

$$
\Sigma=\int zz^T|w(z)|^2\,dz,\qquad
J=\int\nabla w(z)\nabla w(z)^T\,dz.
\tag{12}
$$

Integration by parts gives $\int z_iw\partial_jw=-\delta_{ij}/2$. The Schur complement of the joint Gram matrix therefore gives

$$
J\ge\frac14\Sigma^{-1},\qquad
I_w:=h^2\|\nabla w\|^2
\ge\frac{h^2}{4}\operatorname{Tr}\Sigma^{-1}.
\tag{13}
$$

The exact scalar translation-frame IMS debit is $I_w$. If $\operatorname{Tr}(C\Sigma)\le dL$, Hilbert--Schmidt Cauchy--Schwarz gives

$$
\operatorname{Tr}\Sigma^{-1}\,
\operatorname{Tr}(C\Sigma)
\ge(\operatorname{Tr}\sqrt C)^2.
\tag{14}
$$

Equality in both inequalities is attained by the centered real Gaussian with probability covariance

$$
\Sigma_*=\frac{dL}{\operatorname{Tr}\sqrt C}\,C^{-1/2}.
\tag{15}
$$

Thus the infimum under only the second-moment constraint is exactly $h^2(\operatorname{Tr}\sqrt C)^2/(4dL)$. Hard ellipsoid support implies that constraint but excludes the Gaussian minimizer.

For the fixed matrix $C=C_\beta$, define the effective count

$$
\nu_\beta(y)=\frac1d\operatorname{Tr}\sqrt{g(\Theta)}.
\tag{16}
$$

Since $\beta h^2=t/d$, the exact moment-class optimization is

$$
\boxed{
\inf I_w=\frac{\nu_\beta(y)^2}{4tL},
\qquad
\inf_{L>0}\left(L+t\inf I_w\right)=\nu_\beta(y).
}
\tag{17}
$$

At fixed finite rank, center and stiffness,

$$
0<\nu_\beta(y)\le9,\qquad
\lim_{\beta\to\infty}\nu_\beta(y)
=\frac{\dim\ker M_y}{d}.
\tag{18}
$$

Only zero frequencies survive this limit. No rank-uniform interchange of time and small frequency is claimed.

The benchmark (17) does not assemble (10). Its minimizing Gaussian has unbounded support, and $\Sigma_*$ grows in hard directions because $g$ decays exponentially. Neither the quartic nor Yukawa remainder is controlled by this weighted second moment. Furthermore, $C_\beta(y)$ varies with the center; individually optimized windows are not automatically a norm frame.

There is an exact normalization identity. For a differentiable real family $w_y(x-y)$, define $a(x)=\int|w_y(x-y)|^2\,dy$ and $v_y(x)=a(x)^{-1/2}w_y(x-y)$ where $a>0$. Then $\int|v_y(x)|^2dy=1$, and the native IMS density is

$$
h^2\int|\nabla_xv_y(x)|^2\,dy
=h^2\left[
\frac{\int|\nabla_xw_y(x-y)|^2\,dy}{a(x)}
-\frac14|\nabla\log a(x)|^2
\right].
\tag{19}
$$

This follows by differentiating the normalization and is nonnegative. It is not identified with the separate fixed-center optima. The normalized actual family and its mass capture remain to be controlled.

## Affine-radius obstruction

A separate exact optimization shows why replacing the Hilbert--Schmidt radius by a small native affine radius does not make localization inexpensive. Set

$$
B_0=\frac dN M_y,\qquad
\int\langle z,B_0z\rangle|w(z)|^2\,dz\le a^2.
\tag{20}
$$

Applying (13)–(14) on the support of $B_0$ gives

$$
\boxed{
I_w\ge
\frac{h^2(\operatorname{Tr}\sqrt{B_0})^2}{4a^2}
=\frac{\delta^2(\operatorname{Tr}\sqrt{M_y})^2}{4a^2}.
}
\tag{21}
$$

This is the exact infimum in the second-moment class: positive directions use covariance proportional to $B_0^{-1/2}$, while null-direction covariance tends to infinity and its kinetic debit tends to zero. The estimate already grants free spreading in every null direction.

For actual adjoint operators,

$$
\operatorname{Tr}M_y=16N|y|^2,\qquad
\|M_y\|\le\|A_y\|^2\le\frac{36M_0^2}{N}
\quad\text{on }\tau(y)\le\frac{M_0}{\sqrt N}.
\tag{22}
$$

For $M_0>0$, use $\operatorname{Tr}\sqrt{M_y}\ge\operatorname{Tr}M_y/\sqrt{\|M_y\|}$ in (21). This yields

$$
\boxed{
I_w\ge\frac{16}{9}\frac{N^2}{d}
\frac{|y|^4}{M_0^2a^2}.
}
\tag{23}
$$

The cap also gives $U(y)\le dM_0^2|y|^2/N^2$, so a simpler rank-uniform consequence is

$$
I_w\ge\frac{16}{9}\frac{U(y)^2}{M_0^6a^2}.
\tag{24}
$$

On a capped region with $U(y)\ge u_0>0$, small affine-radius localization therefore has an order-one debit even after all null directions have been released. This is not an artifact of isotropic balls or an assumed full-rank matrix.

## Remaining interface

The exact weight (4) improves the local heat comparison and identifies which directions need a Gaussian majorant. The complete affine shift and nonlinear error remain in (10). The effective count distinguishes a possible soft-direction observation from isotropic localization, while (23)–(24) rule out a cheap conclusion based only on a small native affine second moment.

An actual source theorem using these windows still needs controlled nonlinear excursions and a normalized center-dependent analysis family. The separate [endpoint wave transfer](core-pressure-wave-source-transfer.md) supplies a source comparison without a Fisher debit, retaining its own overlap and propagation cost. No completed global capacity bound or increasing-rank point-spectrum exclusion is asserted.

The exact unit entry was read in full. No forum, partner unit, other research unit or AGENTS2.md was used. The derivation is analytic and uses no numerical certificate. Existing affine and Mehler formulas were used at their stated scope, without independently re-auditing unchanged research.
