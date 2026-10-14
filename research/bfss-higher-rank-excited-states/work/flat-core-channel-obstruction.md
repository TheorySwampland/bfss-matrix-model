# Flat core channel obstruction

Date: 2026-10-14. Batch: 038. Status: an explicit full transverse quadratic operator and a residual bound for fixed-profile packets around the new flat cone; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The [weighted quartic operator](weighted-quartic-core-operator.md) is the starting expression. New tensor calculations are in [active spin-three quartic](active-spin-three-quartic.md); a separate full-operator fixed-support obstruction is in [characteristic normal profile](characteristic-normal-profile.md).

## Result

The complete normal quartic has a flat cone in the negative-kinetic spin-three block. Its scalar potential is exactly

$$
\mathcal V_4(0,c,0,0)
=\frac92\operatorname{Tr}\left(Q-\frac{\operatorname{Tr}Q}{3}I\right)^2,
\qquad Q_{ij}=\operatorname{Tr}(C_iC_j).
\tag{1}
$$

One nonzero zero is

$$
C^\star=(E_{23}+E_{32},E_{31}+E_{13},E_{12}+E_{21}),
\qquad e=C^\star/\sqrt6.
\tag{2}
$$

Its rotations and positive multiples form a four-dimensional cone. This zero has a genuine classical explanation: $q(t)(\cos\theta\,\mathbf T+\sin\theta\,C^\star)$ is an exact breathing family.

The flat cone does **not** supply a square-integrable transverse oscillator band. Its full 41-dimensional transverse quadratic operator contains three inverted spin-three oscillators, three inverted shear oscillators, three negative bound oscillators, and thirty-two free coordinates. It has no $L^2$ distributional eigenvector at any real energy.

More concretely, let $\Psi_R$ be a normalized packet around radius $R$ on the cone, with radial width $R^{1/2}$ and all 41 transverse widths $R^{-1/2}$, obtained from one fixed nonzero smooth compact equivariant profile. Then

$$
\inf_{\lambda\in\mathbb R}
\|(\mathcal K_4-\lambda)\Psi_R\|
=R\,\sigma_\Phi+O_\Phi(R^{1/2}),
\qquad \sigma_\Phi>0.
\tag{3}
$$

The positive constant is the variance of the explicit transverse operator on the chosen profile, as defined in (13). Equation (3) is a bound for actual test profiles of the full normal differential expression. It includes every transverse coordinate and controls the complete fermion matrix term. It rules out this fixed-profile tube construction. It does not rule out carefully varying transverse profiles or determine the real approximate spectrum of the full minimal operator.

## Full curvature

Write the normal kinetic matrix as

$$
G=\operatorname{diag}
(I_5,-\mu I_7,-3\mu I_3/2,I_{30}/2),
\qquad \mu=\langle q^2\rangle>0.
\tag{4}
$$

The new exact cell calculation gives the full scalar Hessian at $c=Re$:

| Coordinate | Dimension | Kinetic coefficient in $G$ | Scalar Hessian |
| --- | ---: | ---: | ---: |
| Cone radius and rotation | 4 | $-\mu$ | $0$ |
| Spin-three shape normal $z_c$ | 3 | $-\mu$ | $24R^2/5$ |
| Off-diagonal shear $z_o$ | 3 | $1$ | $-12\mu R^2$ |
| Diagonal shear $z_d$ | 2 | $1$ | $0$ |
| Active spin one $z_a$ | 3 | $-3\mu/2$ | $-8R^2/35$ |
| Perpendicular spin two $z_b$ | 30 | $1/2$ | $0$ |

All mixed Hessian blocks vanish. Canonical conjugation, time reflection, and perpendicular spatial reflection give the block exclusions. The values come from the complete constrained periodic cell, including the removed-group response. In particular, zero perpendicular curvature results from cancellation of the direct, cell, radial, and charge terms; those terms are not individually omitted.

The first four directions are tangent to the cone, not directions to suppress by a delta function. The stabilizer of $e$ in SO(3) is the finite tetrahedral group. Locally the cone is $\mathbb R_+\times\operatorname{SO}(3)/H$, and its Euclidean normal bundle inside $E$ has rank 41. The global residual stabilizer covariance remains imposed on this bundle, with its full fermion fiber.

## Transverse operator

At radius $R$, scale every coordinate normal to the cone by $R^{-1/2}$. The leading transverse operator is $R\mathcal Q$, where

$$
\begin{aligned}
\mathcal Q={}&
\left(-\frac\mu2|D_{z_c}|^2+\frac{12}{5}|z_c|^2\right)
+\left(\frac12|D_{z_o}|^2-6\mu|z_o|^2\right)\\
&-\left(\frac{3\mu}{4}|D_{z_a}|^2+\frac4{35}|z_a|^2\right)
+\frac12|D_{z_d}|^2+\frac14|D_{z_b}|^2.
\end{aligned}
\tag{5}
$$

The dimensions are $3+3+3+2+30=41$. The last thirty-two coordinates are retained as free quantum variables. They are not fixed at zero. Equation (5) is scalar on the complete finite Clifford fiber.

The three characteristic frequencies are

$$
\omega_c=\sqrt{\frac{24\mu}{5}},\qquad
\omega_o=\sqrt{12\mu},\qquad
\omega_a=\sqrt{\frac{12\mu}{35}}.
\tag{6}
$$

A real linear canonical change in each inverted oscillator, implemented by a Fourier transform, a quadratic phase, and a scaling, sends its quadratic operator to plus or minus a dilation

$$
A_x=\frac12(xD_x+D_xx)
=-i\left(x\partial_x+\frac12\right).
$$

On each half-line, the unitary map $f(x)\mapsto e^{t/2}f(\pm e^t)$ sends $A_x$ to $D_t$ on the whole real line. The positive quadratic oscillator inside the third bracket of (5) has the usual Hermite basis. Fourier transformation handles $z_d,z_b$. Consequently (5) is unitarily represented by multiplication, on each sign and Hermite component, by

$$
-\omega_c\sum_{j=1}^3\xi_{c,j}
+\omega_o\sum_{j=1}^3\xi_{o,j}
-\omega_a\left(|n|+\frac32\right)
+\frac12|\zeta_d|^2+\frac14|\zeta_b|^2.
\tag{7}
$$

At least one coefficient of the six real $\xi$ variables is nonzero. Every level set of (7) therefore has Lebesgue measure zero in those variables. This proves

$$
(\mathcal Q-\nu)\Phi=0,\quad
\Phi\in L^2,\quad \nu\in\mathbb R
\quad\Longrightarrow\quad \Phi=0.
\tag{8}
$$

The same argument applies to distributional eigen-equations with an $L^2$ vector: after the unitary transformations, multiplication by (7) forces that vector to be supported on a measure-zero level set. In the natural quadratic realization its spectral measures are absolutely continuous. No boundary condition for an inverted quartic is being introduced here; the dilation coordinates range over complete real lines.

Tensoring with the Clifford fiber or the compact angular variable cannot create an eigenvector. Restricting to the inherited finite-isotropy, Spin(6), conjugation, or half-return covariance also cannot create one: an eigenvector in any invariant restricted space would already be an $L^2$ eigenvector of (5). The spin-three and shear hyperbolic terms alone suffice for this conclusion, independently of the signed oscillator levels or the free-coordinate spectrum.

## Actual tube packet

Use tubular coordinates around the cone

$$
c=r\,g e+\rho_c,\qquad
\rho_c\perp T_{rge}\mathcal C,
\qquad s,a,b\text{ retained},
$$

where $g$ is interpreted modulo the finite stabilizer. For large $R$, set

$$
r=R+R^{1/2}\tau,
\qquad
(\rho_c,s,a,b)=R^{-1/2}(z_c,z_s,z_a,z_b).
\tag{9}
$$

Let $\Phi(\tau,g,z)$ be one fixed smooth compact profile in these coordinates, with the required bundle covariance and unit norm. The compact support in $\tau$ leaves $r>0$ for large $R$. Include the exact square root of the tubular Jacobian in the pullback, obtaining an isometric insertion $I_R$ and the actual test vector $\Psi_R=I_R\Phi$.

Such nonzero equivariant profiles exist. For example, choose scalar bumps even under the finite normalizer actions, invariant under the compact stabilizer on the transverse norm, and combine them with the same nonzero half-return seed used in the squeezed-core construction. Taking the whole compact SO(3) orbit respects the group covariance. This avoids a shrinking normalization caused by projecting one narrow angular cap.

For each fixed $\Phi$, direct substitution gives

$$
\left\|R^{-1}I_R^*\mathcal K_4I_R\Phi
-\mathcal Q\Phi\right\|
\le C_\Phi R^{-1/2}.
\tag{10}
$$

Here are all the terms in that estimate.

* The transverse kinetic derivatives in (9) give $R$ times exactly the kinetic expression in (5). The radial derivative costs $R^{-1}$ in the unscaled operator. Angular derivatives have metric coefficient $O(R^{-2})$. The smooth normal-frame connection and the Jacobian correction are smaller than the stated error; the normal displacement divided by the cone radius is $O_\Phi(R^{-3/2})$.
* The scalar potential and its gradient vanish on the cone. Its Hessian is the displayed $r^2$ matrix. Thus the quadratic contribution is $R$ times (5), with an $O_\Phi(R^{1/2})$ error from $r/R=1+R^{-1/2}\tau$. The homogeneous quartic Taylor expansion has remaining cubic term of size $r(R^{-1/2})^3=O_\Phi(R^{-1/2})$ and fourth-degree term of size $O_\Phi(R^{-2})$.
* The full matrix term is $\mathcal F_1(s)+\mathcal F_r(b)$. The spin-three average vanishes identically, so there is no matrix term proportional to $r$. On (9) the retained matrix has norm $O_\Phi(R^{-1/2})$. This is an estimate on the full fiber, including its action out of the initial seed.

All constants depend on finitely many seminorms and the support of the fixed profile. Equivariance makes the bounds uniform over the compact angular orbit. Equation (10) is an estimate for the complete polynomial normal operator on its compact test domain, not a restriction of that operator to the classical curve.

For any real centers with $\lambda_R/R\to\nu$, (10) gives

$$
\frac1R\|(\mathcal K_4-\lambda_R)\Psi_R\|
\longrightarrow\|(\mathcal Q-\nu)\Phi\|>0.
\tag{11}
$$

The conclusion also permits optimal selection of the center. For a unit vector in a symmetric operator's domain,

$$
\inf_{\nu\in\mathbb R}\|(\mathcal Q-\nu)\Phi\|^2
=\|\mathcal Q\Phi\|^2
-|\langle\Phi,\mathcal Q\Phi\rangle|^2.
\tag{12}
$$

Distance to the real span of $\Phi$ is a 1-Lipschitz function of the other vector. Applying that fact to (10) proves (3), with

$$
\sigma_\Phi=
\left(\|\mathcal Q\Phi\|^2
-|\langle\Phi,\mathcal Q\Phi\rangle|^2\right)^{1/2}>0.
\tag{13}
$$

Strict positivity follows from (8). Thus energy-center selection cannot repair a fixed transverse profile. A constant radial carrier can shift the leading scalar center; it does not create a transverse eigenvector or remove this variance.

## Full-operator support obstruction

The separate [characteristic-profile calculation](characteristic-normal-profile.md#positive-commutator) applies to every compact test vector of the full $45$-mode operator, without a tube ansatz. With

$$
A=\frac12(y\cdot GD+D^{\mathsf T}Gy),
\qquad M=\|GD u\|,
\qquad \delta=\|(\mathcal K_4-\lambda)u\|,
$$

it proves, for a unit vector supported in $|y|\le R$,

$$
M^2\le C_4R^4+C_1R
+2\delta\left(RM+\frac12|\operatorname{tr}G|\right).
\tag{14}
$$

The constants are explicit finite coefficient suprema of the actual quartic and linear matrix. This positive commutator controls all derivative directions despite the indefinite kinetic form. Rellich compactness and the Rayleigh identity then reduce a hypothetical zero-residual sequence in that ball, even with freely varying real center, to a nonzero compactly supported distributional eigenvector.

The uniqueness step is specifically Holmgren at a supporting hyperplane with normal $\nu$ satisfying $\nu^{\mathsf T}G\nu\ne0$. Its principal normal matrix is the nonzero scalar matrix $(\nu^{\mathsf T}G\nu/2)I$. The coefficients are analytic polynomials. Vanishing on the exterior side of that noncharacteristic plane excludes the compactly supported limit. This uses no elliptic unique-continuation claim for the indefinite operator.

Consequently, for each finite $R$,

$$
\inf_{\substack{\lambda\in\mathbb R,
\ u\in\mathcal D_{0,\chi},\ \|u\|=1\\
\operatorname{supp}u\subset\overline B_R}}
\|(\mathcal K_4-\lambda)u\|>0.
\tag{15}
$$

The constant in (15) is not evaluated. The detailed proof, including the finite scalar-principal matrix system and its primary-source uniqueness reference, is in the linked note. Its scope is larger than the tube bound, while (3) gives a quantitative asymptotic obstruction for a particular natural expanding family.

## Remaining spectral question

Equation (15) excludes arbitrarily oscillatory null packets in one fixed effective ball. Equation (3) excludes fixed transverse profiles around the concrete flat cone, even when their centers escape. Together they narrow two tempting shortcuts to an $o(1)$ original-energy residual.

They do not prove that the minimal equivariant operator has empty real approximate-point spectrum. In particular, (8) does not give a uniform spectral gap for $\mathcal Q$: it has continuous spectrum, and varying transverse profiles can have arbitrarily small variance. Turning such profiles into vectors for the full quartic operator would require an error estimate compatible with their growing support and derivative norms, including the higher transverse quartic and full fermion term. The fixed-profile constant in (10) supplies no such estimate.

An expanding-support compact sequence for $K_{\min,\chi}$, a noncompact eigenvector in its inherited graph domain, or another controlled channel remains open. No real approximate eigenvalue, $o(1)$ BFSS residual, or exact positive BFSS eigenvalue is asserted here.
