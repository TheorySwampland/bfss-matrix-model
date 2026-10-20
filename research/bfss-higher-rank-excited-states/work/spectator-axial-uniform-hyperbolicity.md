# Spectator axial uniform hyperbolicity

Date: 2026-10-20. Batch: 055. Status: an analytic uniform transverse dichotomy for the zero-charge axial shear–spin-one family, using the accepted quartic coefficient and coefficient intervals; the quantum minimal-domain question remains open. New results await independent review.

## Result

The confined axial family in [the spectator quantum route](spectator-confined-quantum-route.md#axial-fixed-line-motion) has an actual invariant hyperbolic transverse pair, for every relative phase and every nonzero amplitude. This strengthens its previously unclassified two-frequency spin-three equation. Its instantaneous restoring sign does not imply stable dynamics.

The proof supplies the explicit scalar spectral margin

$$
\operatorname{dist}(0,\sigma(L_\phi))\geq\frac{19}{210}>0
\tag{1}
$$

for the auxiliary real-line operator defined below. This operator describes a variational equation in time; it is not the BFSS Hamiltonian or the quantum normal operator. Standard one-dimensional spectral dichotomy then gives continuous invariant stable and unstable real lines with uniform exponential bounds over the phase torus.

Consequently this axial family cannot support a continuous, uniformly nondegenerate, positive Gaussian covariance preserved by the complete transverse transport. No global approximate-point exclusion, quantum residual floor, or conclusion about the all-rank BFSS assertion follows from (1).

## Physical scalar pair

Use the complete transverse coefficient from [the preceding calculation](spectator-confined-quantum-route.md#complete-transverse-coefficient), retaining its coordinate normalization. Write

$$
s=Q(t)s_0,\qquad
s_{0,i}=\frac{\operatorname{diag}(1,1,-2)_{ij}T_j}{\sqrt{12}},
\qquad a=Z(t)e_z.
$$

The two occupied equations and positive factor energies are

$$
\ddot Q=-\kappa Q^3,\quad
H_s=\frac{\dot Q^2}{2}+\frac{\kappa Q^4}{4},
\qquad
\ddot Z=-\frac{8\mu}{25}Z^3,\quad
H_a=\frac{\dot Z^2}{3\mu}+\frac{4Z^4}{75}.
\tag{2}
$$

The full scalar energy on this subspace is $H_s-H_a$. Let $q$ be the even solution

$$
q''=-2q^3,\qquad q(0)=1,\quad q'(0)=0,
\qquad (q')^2+q^4=1.
\tag{3}
$$

Choose $A>0$, and put

$$
\begin{aligned}
Q(t)&=Aq(\theta),&
\theta&=A\sqrt{\kappa/2}\,t+\theta_0,\\
Z(t)&=Bq(\rho\theta+\phi),&
\frac{B^2}{A^2}&=\gamma=\sqrt{\frac{75\kappa}{16}},&
\rho&=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.
\end{aligned}
\tag{4}
$$

Then $H_s=H_a=\kappa A^4/4$, and the physical moment map vanishes: each occupied coordinate and its momentum are collinear in its representation. Both phases are retained.

The magnetic-weight-zero spin-three coordinate is a full decoupled variational pair. Its coefficient and equation are

$$
M_{c,0}(t)=-\frac{18\mu}{5}Q(t)^2-\frac4{175}Z(t)^2,
\qquad
\ddot c_0=2\mu M_{c,0}(t)c_0.
\tag{5}
$$

It survives the linearized moment constraint, as do the other $c$ variations at $c=p_c=0$. In the time coordinate $\theta$, (5) becomes

$$
y''+\left[\lambda q(\theta)^2+
\epsilon q(\rho\theta+\phi)^2\right]y=0,
\qquad
\lambda=\frac{72\mu^2}{5\kappa},\quad
\epsilon=\frac{16\mu\gamma}{175\kappa}.
\tag{6}
$$

Thus define, with domain $H^2(\mathbb R)$,

$$
L_\phi=-\partial_\theta^2-\lambda q(\theta)^2
-\epsilon q(\rho\theta+\phi)^2.
\tag{7}
$$

The spectral calculation concerns (7) at energy zero.

## Periodic reference gap

Let $\ell$ be the first positive zero of $q$; $q^2$ has period $2\ell$. On $[0,\ell]$, $q$ decreases from one to zero. Set

$$
L_0=-\partial_\theta^2-\lambda q(\theta)^2.
$$

Reflection symmetry at both endpoints decomposes its periodic and antiperiodic edge problems into Neumann and Dirichlet endpoint conditions. In particular, the first antiperiodic pair consists of the lowest $ND$ and $DN$ eigenvalues. Denote them by $E_{ND}$ and $E_{DN}$, with the first letter referring to $\theta=0$. Their open intervening interval is the first spectral gap when they are distinct. This follows by even/odd reflection to $[0,2\ell]$ and Sturm oscillation: each of these lowest mixed-boundary eigenfunctions has the first antiperiodic nodal count, while the higher mixed-boundary eigenfunctions have more zeros.

The accepted [coefficient interval](perpendicular-positive-computation.txt) lies inside the deliberately coarse rational bounds

$$
\frac9{20}\leq\mu\leq\frac{23}{50},
\qquad
\frac{18}{25}\leq\kappa\leq\frac{37}{50}.
\tag{8}
$$

They give

$$
\frac{729}{185}\leq\lambda\leq\frac{529}{125}
<\frac{67}{15}<6.
\tag{9}
$$

No old coefficient computation is repeated.

For the lower edge use $q$ as an $ND$ trial function. Equation (3) and the quartic virial identity give

$$
\frac{\int_0^\ell q^4\,d\theta}
{\int_0^\ell q^2\,d\theta}=\frac1{3\mu},
\qquad
E_{ND}\leq-\frac{\lambda-2}{3\mu}
\leq-\frac{3590}{2553}<-\frac15.
\tag{10}
$$

The upper edge needs a lower bound, not a trial-function upper bound. Use the explicit positive supersolution

$$
w=-q'\left(1-\frac{q^2}{10}\right).
\tag{11}
$$

It is positive on $(0,\ell]$, vanishes simply at zero, and satisfies $w'(\ell)=0$. Direct differentiation using (3), with $x=q^2$, gives

$$
\frac{L_0w}{w}
=\frac{\frac15+(6-\lambda)x-\frac1{10}(20-\lambda)x^2}
{1-\frac{x}{10}}.
\tag{12}
$$

Subtracting $1/5$ gives

$$
\frac{L_0w}{w}-\frac15
=\frac{x\left[(6-\lambda)+\frac1{50}
-\frac1{10}(20-\lambda)x\right]}{1-\frac{x}{10}}
\geq0.
\tag{13}
$$

Indeed $0\leq x\leq1$; the bracket is decreasing in $x$, and its value at one is $201/50-9\lambda/10\geq0$ when $\lambda\leq67/15$. The ground-state transform for the $DN$ form is therefore

$$
\int_0^\ell\left(|f'|^2-\lambda q^2|f|^2-\frac15|f|^2\right)d\theta
=\int_0^\ell w^2\left|\left(\frac f w\right)'\right|^2d\theta
+\int_0^\ell\left(\frac{L_0w}{w}-\frac15\right)|f|^2d\theta
\geq0.
\tag{14}
$$

The boundary contribution vanishes: $f(0)=0$, $w$ has a simple zero there, and $w'(\ell)=0$. First prove the identity on smooth functions with this Dirichlet condition and then use form density. Hence

$$
E_{DN}\geq\frac15,\qquad
\operatorname{dist}(0,\sigma(L_0))\geq\frac15.
\tag{15}
$$

Equations (10) and (14) also establish which of the first two antiperiodic edges is lower. The exact zero-energy Lamé discriminant already recorded in [the positive perpendicular channel](perpendicular-positive-channel.md#actual-periodic-return) is consistent with this gap, but is not needed to bound its width.

## Phase-uniform perturbation

The second occupied oscillator is a bounded perturbation of the scalar operator, regardless of its frequency or phase. Since $\kappa\leq37/50$,

$$
\gamma^2=\frac{75\kappa}{16}\leq\frac{111}{32}
<\frac{225}{64},\qquad \gamma<\frac{15}{8}.
$$

Together with (8), this gives

$$
0<\epsilon
\leq\frac{16(23/50)(15/8)}{175(18/25)}
=\frac{23}{210}.
\tag{16}
$$

As $0\leq q^2\leq1$, the norm of the perturbing multiplication operator is at most $23/210$. The self-adjoint bounded-perturbation resolvent estimate applied to (15) proves

$$
\operatorname{dist}(0,\sigma(L_\phi))
\geq\frac15-\frac{23}{210}=\frac{19}{210},
\qquad
\|L_\phi^{-1}\|\leq\frac{210}{19}.
\tag{17}
$$

This is uniform in both oscillator phases. In fact the scalar spectral estimate still holds if the second $q^2$ in (7) is replaced by any real measurable function with absolute value at most one. No numerical Hill integration, rational approximation to $\rho$, or assertion about its irrationality enters (17).

## Dynamical consequence

For a real bounded smooth scalar potential, an energy outside the whole-line spectrum gives an exponential dichotomy of the associated two-dimensional Schrödinger system. The original reference is R. Johnson, [*Exponential dichotomy, rotation number, and linear differential operators with bounded coefficients*](https://doi.org/10.1016/0022-0396(86)90125-7), J. Differential Equations 61 (1986), 54–78. The implication used here is also stated in the primary paper by Kellendonk and Zois, [*Rotation Numbers, Boundary Forces and Gap Labelling*, §2](https://web.ma.utexas.edu/mp_arc/c/04/04-217.pdf), immediately after its Theorem 1.

Applied to (17), this yields invariant real lines $E^s(\vartheta)$ and $E^u(\vartheta)$ for $\vartheta=(\theta,\rho\theta+\phi)$ modulo the period of $q^2$. If $\rho$ is irrational, the torus translation is minimal and the dichotomy is uniform on that torus. If $\rho$ is rational, all its orbits have a common period; each monodromy is hyperbolic by (17), and continuity on the compact phase torus gives uniform separation from the unit circle and uniform line angles. Thus either case gives constants $C,a>0$ such that, for the fundamental matrix $\Phi_\vartheta(t)$ of (6),

$$
\begin{aligned}
\|\Phi_\vartheta(t)v_s\|&\leq Ce^{-at}\|v_s\|,
&t&\geq0,\quad v_s\in E^s(\vartheta),\\
\|\Phi_\vartheta(-t)v_u\|&\leq Ce^{-at}\|v_u\|,
&t&\geq0,\quad v_u\in E^u(\vartheta).
\end{aligned}
\tag{18}
$$

Each line has dimension one because the real system preserves its Wronskian. Inverting the second estimate gives exponential forward growth on $E^u$. In physical time the rate is multiplied by $A\sqrt{\kappa/2}$, and $p_{c,0}=-\dot c_0/\mu$ is an invertible constant coordinate change for each fixed $A>0$.

This pair is an invariant direct summand of the full physical variational equation at the axial family. A continuous positive covariance, uniformly bounded and bounded away from zero over the compact phase torus, would define an invariant norm equivalent to the Euclidean norm. Equation (18) excludes such a norm. In particular, a continuous positive complex Gaussian polarization with these uniform bounds cannot solve the full transverse transport; including a finite-dimensional unitary Clifford factor does not change this classical covariance obstruction.

This does not exclude all transported states or all approximate eigenvectors. A Gaussian can squeeze without staying uniformly bounded on the torus, and broad or non-Gaussian states require separate analysis. To turn this actual dynamical instability into a local quantum residual bound, a positive commutator or normal-form estimate must include the hyperbolic pair, every remaining coordinate, the Clifford transport, nonlinear coupling, and the inherited compact minimal domain. The original [quantum residual target](spectator-confined-quantum-route.md#quantum-requirement), $o(h^{4/3})$ at the prescribed scaled energy, remains unmet by a construction here.

The companion [axial quantum tube](spectator-axial-quantum-tube.md) now carries out that commutator argument on a precisely specified shrinking phase-space tube around the full compact rotation saturation. It gives a residual floor $ch^{2-2\beta}$ for $\delta=h^\beta$, $1/3<\beta<1/2$, under rapid full microlocal localization. Wider states and the unrestricted minimal normal spectrum remain outside that result.
