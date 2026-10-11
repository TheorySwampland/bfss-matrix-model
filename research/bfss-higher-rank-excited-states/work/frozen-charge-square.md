# Frozen SU(2) charge square

Date: 2026-10-12. Status: explicit algebraic derivation and exact variational certificate for the frozen model; not independently reviewed.

## Result

Freezing one SU(2) color vector and removing its momenta does not leave a supersymmetric nonnegative Hamiltonian on the remaining transverse coordinates. On the rank-one slice described below, the exact averaged frozen supercharge square contains only $7/16$ of the transverse Yukawa term:

$$
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha^{\rm fr})^2
=H_R-\frac9{16}B_\perp.
}
\tag{1}
$$

The missing $9B_\perp/16$ is indefinite and changes the fast fermionic occupation by one. It cannot be dropped in a lower bound.

There is also a direct exact certificate of negative frozen energy. In the low stabilizer types carried by the slow fermion module, a two-state trial has Rayleigh quotient

$$
\boxed{
\mathcal E_R=
\frac{-18/\omega^2+280/\omega^5}{1+16/\omega^3}
=-\frac9{R^2}+O(R^{-5}),
\qquad \omega=\sqrt2R.
}
\tag{2}
$$

This certificate concerns Spin(8) types with first coordinate at most two. It does not establish a negative state in the target regime $\nu_1\ge6$, and does not determine the full physical SU(2) threshold. It does show that exact nonnegativity of the frozen operator is unavailable as a shortcut to the required angular gap.

## Source and convention

Use the supercharge and Clifford convention in the authorized [SU(2) manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), equation `eq:supercharges` and the proof of `eq:form`:

$$
Q_\alpha=-i\gamma^i_{\alpha\beta}\theta^a_\beta\partial_{ia}
+\frac12 f_{abc}x_i^b x_j^c\gamma^{ij}_{\alpha\beta}\theta^a_\beta,
\qquad f_{abc}=\sqrt2\varepsilon_{abc},
\qquad \{\theta^a_\alpha,\theta^b_\beta\}=\delta_{ab}\delta_{\alpha\beta}.
$$

The preceding [low-label cancellation calculation](su2-low-label-cancellation.md) identifies the frozen oscillator and its residual off-diagonal Yukawa coupling. The present calculation keeps the full quartic term and all 48 real fermions.

Set

$$
x^1=Re_9,\qquad x^2=z_2,\qquad x^3=z_3,
\qquad z_2,z_3\in e_9^\perp\cong\mathbb R^8.
$$

The frozen operator on $L^2(\mathbb R^{16};\mathcal F)$ is

$$
H_R=-\frac12\Delta_z+R^2|z|^2+V_4+B_0+B_\perp,
\qquad V_4=|z_2\wedge z_3|^2,
$$

where

$$
B_0=i\sqrt2R\,\theta^2\gamma^9\theta^3,
\qquad
B_\perp=i\sqrt2\,\theta^1
\bigl(\gamma(z_3)\theta^2-\gamma(z_2)\theta^3\bigr).
\tag{3}
$$

All statements below are identities or form estimates for this explicitly defined frozen operator. Passing to an actual principal-axis gauge coordinate chart additionally involves the kinetic metric, its density, the angular derivative, and the removed slow derivative.

## Frozen supercharge

Keep only the kinetic derivatives $(a,i)\in\{2,3\}\times\{1,\ldots,8\}$ and retain the complete quadratic superpotential evaluated at the displayed slice. Then

$$
Q_\alpha^{\rm fr}=A_\alpha+W^R_\alpha+W^\perp_\alpha,
$$

with

$$
A_\alpha=-i\sum_{i=1}^8\gamma^i_{\alpha\beta}
\left(\theta^2_\beta\partial_{z_{2i}}
+\theta^3_\beta\partial_{z_{3i}}\right),
$$

$$
W^R_\alpha=\sqrt2R\sum_{i=1}^8
\gamma^{i9}_{\alpha\beta}
\left(z_{3i}\theta^2_\beta-z_{2i}\theta^3_\beta\right),
$$

$$
W^\perp_\alpha=\sqrt2\sum_{1\le i<j\le8}
(z_{2i}z_{3j}-z_{3i}z_{2j})
\gamma^{ij}_{\alpha\beta}\theta^1_\beta.
\tag{4}
$$

These are symmetric polynomial-coefficient first-order operators on the compact smooth core. Their averaged square is understood at least as the nonnegative sum of their quadratic forms; the displayed differential identity is valid on that core.

Clifford anticommutation and the gamma trace identities used in the supplied manuscript give

$$
\frac1{16}\sum_\alpha A_\alpha^2=-\frac12\Delta_z,
\qquad
\frac1{16}\sum_\alpha(W^R_\alpha+W^\perp_\alpha)^2
=R^2|z|^2+V_4.
\tag{5}
$$

The first-order differential part of the averaged cross term vanishes, since $\operatorname{tr}((\gamma^i)^t\gamma^{jk})=0$. Its multiplication part, before specialization, is

$$
-\frac i{16}
\sum_{\substack{(a,i)\ {m retained}\\c,\beta,\delta\\j<k}}
(\partial_{ia}y^c_{jk})
(\gamma^i\gamma^{jk})_{\beta\delta}
\theta^a_\beta\theta^c_\delta,
\qquad y^c_{jk}=f_{cab}x_j^a x_k^b.
\tag{6}
$$

For the rank-one term $B_0$, the undifferentiated coordinate is $x^1_9=R$. Both nonzero derivative color orders are retained, and all eight transverse spatial indices are retained. Its coefficient is therefore exactly one.

For a term proportional to $z_{2j}$ or $z_{3j}$, only seven transverse indices $i\ne j$ are retained, compared with eight in the full charge calculation. Only one of its two fermionic color orders is retained: the derivative in color 1 has been removed. The two color orders contribute equally to the full Yukawa term by antisymmetry of the structure constants and the fermions. Thus

$$
\frac1{16}\sum_\alpha\{A_\alpha,W^R_\alpha\}=B_0,
\qquad
\frac1{16}\sum_\alpha\{A_\alpha,W^\perp_\alpha\}
=\frac7{16}B_\perp.
\tag{7}
$$

Equations (5) and (7) prove (1). More specifically, the removed color-1 derivatives account for $B_\perp/2$, and the removed longitudinal fast derivatives account for $B_\perp/16$. No residual first-order gauge or angular term survives this complete spinor-index average. Such terms can occur in individual charge anticommutators and in the actual coordinate expression for the physical kinetic energy; they are not part of the flat frozen identity (1).

## Exact two-state certificate

Put

$$
H_{\rm osc}=-\frac12\Delta_z+R^2|z|^2+B_0,
\qquad \omega=\sqrt2R.
$$

The fast annihilation operators can be taken as

$$
f=\frac{\theta^2+i\gamma^9\theta^3}{\sqrt2},
\qquad B_0=\omega(N_f-8).
$$

Let $\Omega$ be the normalized 16-dimensional bosonic oscillator ground state times the $N_f=0$ fast vacuum and an arbitrary normalized slow fermion vector. Then

$$
H_{\rm osc}\Omega=0.
$$

Every term of $B_\perp\Omega$ creates exactly one bosonic quantum and one fast fermionic quantum. Hence

$$
H_{\rm osc}B_\perp\Omega=2\omega B_\perp\Omega.
\tag{8}
$$

The bosonic ground-state probability has variance $v=(2\omega)^{-1}$ in each of the 16 real coordinates. Gaussian contraction gives

$$
\langle\Omega,V_4\Omega\rangle
=(8^2-8)v^2=\frac{14}{\omega^2}.
\tag{9}
$$

For either fast color, its vacuum covariance is
$\langle\theta^a_\beta\theta^a_\delta\rangle=\delta_{\beta\delta}/2$.
Using $(\gamma(z))^2=|z|^2$ and $\sum_\beta(\theta^1_\beta)^2=8$ therefore gives, after the bosonic integration,

$$
\|B_\perp\Omega\|^2=8\langle|z|^2\rangle
=\frac{64}{\omega}.
\tag{10}
$$

The mixed $z_2,z_3$ term integrates to zero by either separate sign change. The same argument applies with the even weight $V_4$. Since $V_4$ is homogeneous of degree four, the Gaussian identity in dimension sixteen gives

$$
\langle|z|^2V_4\rangle=(16+4)v\langle V_4\rangle
=\frac{140}{\omega^3},
$$

and consequently

$$
\langle B_\perp\Omega,V_4B_\perp\Omega\rangle
=\frac{1120}{\omega^3}.
\tag{11}
$$

Take the explicit trial

$$
\psi_R=\Omega-\frac1{2\omega}B_\perp\Omega.
$$

Fast occupation parity makes $\Omega$ orthogonal to $B_\perp\Omega$, kills the $V_4$ cross term, and kills the diagonal cubic expression involving three factors of $B_\perp$. Equations (8)–(11) then give exactly

$$
\|\psi_R\|^2=1+\frac{16}{\omega^3},
\qquad
\langle\psi_R,H_R\psi_R\rangle
=-\frac{18}{\omega^2}+\frac{280}{\omega^5}.
\tag{12}
$$

This proves (2), with negative numerator whenever $\omega^3>140/9$. It is an exact Rayleigh quotient, not a truncated perturbation series; only its final large-$R$ expansion uses asymptotic notation.

The bosonic and fast vacua are Spin(8) scalars, while the slow fermion module has first weight at most two. Both $B_\perp$ and $H_R$ commute with Spin(8), so choosing the slow vector in a specified irreducible constituent preserves that same stabilizer type throughout the trial. In particular the certificate does not reach $\nu_1\ge6$.

## Remaining term

The desired high-label comparison still requires a lower bound in the restricted stabilizer sector. Equation (1) supplies the exact residual term $9B_\perp/16$; positivity of the frozen squares does not control its sign, and it does not itself produce the required linear angular gap.

The actual physical principal-axis problem also retains slow and angular kinetic energy, gauge constraints and orbit directions, and the coordinate density. These can contribute at precisely the inverse-square scale seen in (2). Their explicit contribution must be combined with an occupation-sensitive bound for the residual coupling before a full SU(2) threshold estimate follows. Neither an exact central-charge inequality in the $\nu_1\ge6$ sector nor the required global lower bound is established here.
