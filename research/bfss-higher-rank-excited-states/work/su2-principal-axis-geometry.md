# SU(2) principal-axis geometry

Date: 2026-10-12. This note derives the exact principal-color slice measure and kinetic form needed to use the joint fast-fermion gap at $\mu_2\ge6$. It supplies explicit geometric and localization terms. It does not yet yield a global positive numerical SU(2) threshold.

## Coordinate and residual action

View $X$ as a real $9\times3$ matrix. On the open set where its largest singular value $r$ is simple, choose its principal color axis and write

$$
X=(re,z_2,z_3),\qquad |e|=1,\qquad z_2,z_3\perp e.
$$

Let $Z=(z_2,z_3)$ in an orthonormal frame of $e^\perp$, and set

$$
G=Z^TZ,\qquad S=r^2I_2-G>0.
$$

The remaining color group is SO(2), acting on the pair of fast columns and their color fermions. Slice wavefunctions retain this equivariance. Reversing the principal color axis produces the usual finite normalizer identification; using the oriented color sphere double-covers this description and changes only a fixed integration constant.

The choice of the largest color eigenspace and the splitting are Spin(9)-equivariant. Local frames for $e^\perp$ are only coordinate devices; their transition functions act simultaneously on $Z$ and the corresponding fast variables.

## Exact metric and density

Put $w=de\in e^\perp$, and write

$$
dz_\alpha=v_\alpha-e(z_\alpha\cdot w),\qquad v_\alpha\in e^\perp.
$$

Here $v_\alpha$ is the covariant differential of $z_\alpha$ under parallel transport in $e^\perp$. Let $\theta\in\mathbb R^2$ be an infinitesimal off-axis color rotation, with convention

$$
\delta x^1=Z\theta,\qquad \delta x^\alpha=-re\,\theta_\alpha.
$$

The Euclidean metric is exactly

$$
\boxed{
|dX|^2=dr^2+\sum_{\alpha=2,3}|v_\alpha|^2
+|rw+Z\theta|^2+|Z^Tw+r\theta|^2.
}
\tag{1}
$$

The angular/color block is

$$
\begin{pmatrix}
r^2I_8+ZZ^T&2rZ\\
2rZ^T&r^2I_2+G
\end{pmatrix}.
$$

If $\lambda_1,\lambda_2$ are the eigenvalues of $G$, its determinant is $r^{12}(r^2-\lambda_1)^2(r^2-\lambda_2)^2$. Thus, relative to $d^9(re)\,dZ$ and the color-axis angular measure, the exact density is

$$
\boxed{
j(r,Z)=r^2\det(I_2-G/r^2)=\frac{\det S}{r^2}.
}
\tag{2}
$$

There is no replacement of $j$ by its value at $Z=0$.

## Exact kinetic square

Let $\xi=-i\nabla_e^{\mathrm{hor}}$ denote the eight-component angular derivative holding the fast vectors parallel in $e^\perp$. Let $\mathsf S=(\mathsf S_2,\mathsf S_3)$ be the Hermitian matrices imposed by gauge equivariance in the two off-axis color directions. Their signs are fixed by the convention in (1); explicitly they are the corresponding signs of $i\sum_\beta\theta^1_\beta\theta^\alpha_\beta$.

To invert the metric, let $p$ be the ambient covector in the transverse part of color column one and let $q$ be the pair of longitudinal covectors in columns two and three. Then

$$
\xi=rp-Zq,\qquad \mathsf S=Z^Tp-rq.
$$

Consequently define, with coefficient matrices multiplying on the left,

$$
\mathcal Q=S^{-1}(Z^T\xi-r\mathsf S),\qquad
\mathcal P=r^{-1}(\xi+Z\mathcal Q).
\tag{3}
$$

The exact physical kinetic form, after integrating the gauge orbit, is

$$
\boxed{
K(\Psi)=C_{\rm orb}\int j\left(
|\partial_r\Psi|^2+|\nabla_Z\Psi|^2
+|\mathcal P\Psi|^2+|\mathcal Q\Psi|^2
\right)d^9(re)\,dZ.
}
\tag{4}
$$

This is a quadratic-form identity, so (3) requires no implicit choice of differential-operator ordering. The fast and radial derivative terms are orthogonal to the angular/color block. The gauge-fermion connection is retained by the last two positive squares rather than estimated by an unspecified error.

At $Z=0$, the last two squares reduce to $r^{-2}(|\xi\Psi|^2+|\mathsf S\Psi|^2)$. Away from zero they are still nonnegative and may be dropped in a lower estimate. Their coefficients become singular at a principal-eigenvalue collision, which is a coordinate singularity that must be handled if this chart is used globally.

## Half-density correction

Absorb the constant orbit volume and set $\phi=j^{1/2}\Psi$. The remaining measure is $d^9(re)\,dZ=r^8dr\,d\Omega_e\,dZ$. The density is constant under horizontal angular transport and color rotations, so it commutes with the operators in (3).

Write

$$
T=\operatorname{tr}S^{-1},\qquad U=\operatorname{tr}S^{-2}.
$$

For the fast derivative alone,

$$
\nabla_Z\log j=-2ZS^{-1},
$$

and the exact conjugation potential is

$$
\boxed{
W_Z=\tfrac12\Delta_Z\log j+\tfrac14|\nabla_Z\log j|^2
=-6T-r^2T^2.
}
\tag{5}
$$

The radial operator before conjugation is $-r^{-8}j^{-1}\partial_r(r^8j\partial_r)$. Since

$$
\partial_r\log j=2rT-2/r,
$$

its conjugation potential is

$$
W_r=7T-2r^2U+r^2T^2-6/r^2.
$$

The combined correction is therefore particularly simple:

$$
\boxed{
W_{r,Z}=W_r+W_Z=T-2r^2U-6/r^2.
}
\tag{6}
$$

Equation (4) becomes the exact flat-measure identity

$$
K(\Psi)=\int\left(
|\partial_r\phi|^2+|\nabla_Z\phi|^2
+W_{r,Z}|\phi|^2
+|\mathcal P\phi|^2+|\mathcal Q\phi|^2
\right)d^9(re)\,dZ.
\tag{7}
$$

These formulas first apply to smooth vectors supported away from a principal-eigenvalue collision. They extend by the usual local form closure on a strictly separated chart.

## Explicit cone bound and radial compensation

Assume

$$
\operatorname{tr}G\le\eta r^2,\qquad 0\le\eta<1.
\tag{8}
$$

For fixed trace, convexity in the two eigenvalues puts the largest negative correction at $(\lambda_1,\lambda_2)=(\eta r^2,0)$. Equations (5) and (6) give the sharp bounds

$$
W_Z\ge-\frac{(2-\eta)(8-7\eta)}{(1-\eta)^2r^2},
$$

and

$$
\boxed{
W_{r,Z}\ge-\frac{C_{\rm geom}(\eta)}{r^2},\qquad
C_{\rm geom}(\eta)=7+\frac2{(1-\eta)^2}-\frac1{1-\eta}.
}
\tag{9}
$$

At $Z=0$, the fast correction is $-16/r^2$, whereas the combined radial and fast correction is only $-8/r^2$.

More usefully, the radial derivative in the remaining measure supplies

$$
\int|\partial_r\phi|^2r^8dr
\ge\frac{49}{4}\int|\phi|^2r^6dr.
\tag{10}
$$

This is valid also for a vector supported in the cone (8), by extending it by zero in the radial variable. Dropping the positive angular/color squares, equations (7)–(10) yield

$$
\boxed{
K(\Psi)\ge\int|\nabla_Z\phi|^2
+\left[\frac{49}{4}-C_{\rm geom}(\eta)\right]
\int r^{-2}|\phi|^2.
}
\tag{11}
$$

In particular, the geometric correction costs no net inverse-square energy whenever

$$
\eta\le\eta_*=1-\frac{2(\sqrt{43}-1)}{21}
=0.47072\ldots.
\tag{12}
$$

Thus the fast half-density loss should not be charged to the angular kinetic reserve without also retaining the available radial derivative. For $q_2=(1/2)K+V+B$, an allocation $\delta+\kappa=1/2$ may reserve $\delta K$ for the full spherical bound and use $\kappa$ times (11) for the joint oscillator. If $\mu_2\ge6$, this gives the additional explicit term

$$
\left\{
\frac{\delta(1369/4)}{1+\eta}
+\kappa\left[\frac{49}{4}-C_{\rm geom}(\eta)\right]
\right\}r^{-2},
\tag{13}
$$

before the joint oscillator and transverse fermion estimates. The two Hardy contributions in (13) use disjoint allocated pieces of the kinetic form.

There is also a useful algebraic indication for a more refined estimate. On the fast fermion ground, the covariance in either transverse color separately is $\langle\theta^\alpha_\beta\theta^\alpha_\gamma\rangle=\delta_{\beta\gamma}/2$. Hence

$$
P_{f,0}(\mathsf S_2^2+\mathsf S_3^2)P_{f,0}=8P_{f,0}.
$$

At $Z=0$, that gauge centrifugal contribution cancels the remaining $-8/r^2$ in (6). This is a ground-block identity, not a uniform operator lower bound for arbitrary fermion occupation.

## Exact invariant IMS cost

Let $\rho=|X|$, retain $r$ as the largest singular value, and define

$$
\tau=\frac{\rho^2-r^2}{r^2}=\frac{\operatorname{tr}G}{r^2},
\qquad
\beta=\arctan\sqrt\tau=\arccos(r/\rho).
$$

At a simple largest singular value, $|\nabla r|=1$ and $\langle X,\nabla r\rangle=r$. Direct differentiation gives

$$
|\nabla\tau|^2=\frac{4\tau(1+\tau)}{r^2},
\qquad
\boxed{|\nabla\beta|^2=\rho^{-2}.}
\tag{14}
$$

Take an invariant partition $\chi_{\rm in}=\cos\vartheta(\beta)$ and $\chi_{\rm out}=\sin\vartheta(\beta)$. For the Hamiltonian kinetic coefficient $1/2$, the IMS loss is exactly

$$
\boxed{
\frac12\sum_j|\nabla\chi_j|^2
=\frac{|\vartheta'(\beta)|^2}{2\rho^2}.
}
\tag{15}
$$

A transition from zero to $\pi/2$ across $\beta_0<\beta_1$ has a Lipschitz choice with constant derivative and loss

$$
\frac{\pi^2}{8(\beta_1-\beta_0)^2\rho^2}.
\tag{16}
$$

Smooth approximations have arbitrarily close constants. The singular-value function is globally Lipschitz; the relevant partition can be held constant through the eigenvalue-collision region, so derivatives are needed only in the separated chart. A narrow shape transition can therefore consume a substantial angular kinetic budget even when both unlocalized pieces look positive.

## Remaining quantitative step

Equations (3), (6), (13), and (15) specify the gauge connection, measure correction, available radial compensation, and localization loss without unspecified geometric constants. They can be combined with an occupation-preserving estimate for $B_\perp$.

A global positive threshold still requires one allocation that makes both the principal cone and its complement positive after paying the same IMS loss. The present calculation does not exhibit such an allocation. It does show that discarding the radial derivative overestimates the geometric loss, and that retaining the gauge-fermion square may improve the fast-ground block further.
