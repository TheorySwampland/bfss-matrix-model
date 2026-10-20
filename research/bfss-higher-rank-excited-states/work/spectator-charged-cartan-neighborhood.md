# Spectator charged Cartan neighborhood

Date: 2026-10-20. Batch: 059. Status: an explicit admissible family with noncommuting shear, nonzero occupied angular momenta, and a quantitative transverse dichotomy; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [complete scalar classification](spectator-confined-family-classification.md), [complete perpendicular tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), and [Cartan quadratic certificate](spectator-cartan-instability.md). No previous computation or certificate validation is rerun. All new estimates below are analytic.

## Result

The Cartan-circle instability extends to a concrete family in which the shear plane no longer commutes and the spin-one angular momentum is nonzero. The shear may also be eccentric. Write \(e_s\) for its radial asymmetry and \(\varepsilon\) for the polarization angle defined below. For

$$
\boxed{\qquad
0\leq e_s\leq\frac1{2048},\qquad
0<\varepsilon\leq\frac1{2048},
\qquad}
\tag{1}
$$

the exact equal-energy zero-charge motion has twelve physical hyperbolic transverse pairs. More precisely, in each of six perpendicular spatial copies an invariant four-dimensional phase-space block has a \(2+2\) exponential dichotomy, uniformly over every occupied radial and angular phase. In time

$$
\tau=\sqrt\kappa\,r_0t,\qquad
r_0=\left(\frac{4\mathcal E}{3\kappa}\right)^{1/4},
$$

the stable and unstable estimates hold with rate \(3/512\) and multiplicative constant \(20\):

$$
\begin{aligned}
\|\Phi_\vartheta(\tau)v_s\|&\leq
20e^{-3\tau/512}\|v_s\|,\\
\|\Phi_\vartheta(-\tau)v_u\|&\leq
20e^{-3\tau/512}\|v_u\|,
\qquad \tau\geq0.
\end{aligned}
\tag{2}
$$

This excludes a bounded positive Gaussian transport on every member of (1), including the complete complementary normal space and Clifford fiber.

The neighborhood is explicit but has a stated scope: its shear planes preserve a physical reflection. Such polarization planes form a codimension-two stratum in the generic space of shear planes modulo physical rotations. The result is therefore not an open-neighborhood theorem in the full polarization space, nor a classification of all remaining confined trajectories.

## Admissible charged family

Keep \(b\) for the perpendicular coordinates and use

$$
w=\sqrt{\frac{2}{3\mu}}\,a,\qquad
k=\frac{12\mu^2}{25},\qquad
\rho=(k/\kappa)^{1/4}.
$$

The occupied equations and common positive energy are

$$
\ddot s=-\kappa|s|^2s,\qquad
\ddot w=-k|w|^2w,\qquad
H_s=H_a=\mathcal E>0,
$$

with actual momenta \(p_s=\dot s\), \(p_w=-\dot w\). Define

$$
E=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\qquad
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\qquad
O_{12}=\frac{e_{12}+e_{21}}{\sqrt2},
$$

$$
F_\varepsilon=\cos\varepsilon\,E_0+\sin\varepsilon\,O_{12}.
\tag{3}
$$

The matrices \(E,F_\varepsilon\) are trace-orthonormal. Their physical charge vector per unit planar angular momentum, in the accepted convention, is

$$
j(E,F_\varepsilon)
=-2\operatorname{vee}[E,F_\varepsilon]
=2\sin\varepsilon\,e_z.
\tag{4}
$$

Thus this is genuinely noncommuting for every \(\varepsilon>0\).

Let

$$
\lambda_s^2=
\frac{3\sqrt3(1-e_s^2)}{(3+e_s^2)^{3/2}},
\qquad
\ell_s=\lambda_s
\left(\frac{4\mathcal E}{3}\right)^{3/4}\kappa^{-1/4}.
$$

Choose the shear central orbit in the plane (3) with this energy and angular momentum. In normalized variables,

$$
S=\frac{r_0R_s}{\sqrt2}
\bigl(E\cos\theta+F_\varepsilon\sin\theta\bigr),
\qquad
\theta'=\frac{\lambda_s}{R_s^2},
\tag{5}
$$

where a prime now denotes \(\partial_\tau\). The exact turning radii give

$$
R_{s,\pm}^2
=(1\pm e_s)(1+e_s^2/3)^{-1/2},
\qquad
|R_s^2-1|\leq2e_s,\qquad
|\theta'-1|\leq2e_s.
\tag{6}
$$

The last two bounds hold for \(e_s\leq1/10\) and all phases.

Choose the spin-one orbit in the physical \(xy\) plane, with positive planar angular momentum

$$
\ell_a=2\sin\varepsilon\,\ell_s.
$$

Its normalized angular momentum is exactly

$$
\boxed{\lambda_a=2\rho\sin\varepsilon\,\lambda_s.}
\tag{7}
$$

This is the classification's necessary and sufficient charge condition. Indeed
\(J_s=\ell_sj\) and \(J_a=-w\times\dot w\), so the two nonzero physical moments cancel. Every radial and angular phase remains free. The full scalar energy is zero, both factors remain bounded, and the \(sa\) cotangent plane is an exact invariant subsystem.

Since \(\rho<2/3\), condition (1) implies

$$
0<\lambda_a\leq\frac43\varepsilon\leq\frac1{1536}<\frac1{100}.
\tag{8}
$$

The spin-one orbit is therefore close to radial in normalized angular momentum, although it never passes through the origin when \(\varepsilon>0\).

## Regular squared radius

The phase comparison near a radial orbit must account for its changed period. Comparing trajectories at the same uncorrected physical phase would introduce secular drift.

For a central quartic factor of coefficient \(k\), put \(Y=|w|^2\). Direct differentiation gives the regular equations

$$
\ddot Y=4\mathcal E-3kY^2,\qquad
\dot Y^2=8\mathcal E Y-2kY^3-4\ell_a^2.
\tag{9}
$$

The first equation has no singularity at the radial limit. Let

$$
R=\left(\frac{4\mathcal E}{k}\right)^{1/4},
\qquad
\Omega_0=\sqrt{k}\,R,\qquad
\lambda=\lambda_a.
$$

Define \(u\) as the small nonnegative root

$$
u-u^3=\frac{2\lambda^2}{3\sqrt3},
$$

and set

$$
D=\sqrt{4-3u^2},\qquad
v=\frac{D-u}{2},\qquad
m=\frac{D-3u}{2D},\qquad K_0=K(1/2).
\tag{10}
$$

The three roots of the normalized cubic in (9) are \(u,v,-(D+u)/2\). Factoring that cubic, or substituting in (9), gives

$$
\frac{Y(t)}{R^2}
=u+(v-u)\operatorname{cn}^2
\left(\Omega_0\sqrt{D/2}\,t+\zeta_0\mid m\right).
\tag{11}
$$

Use a fixed-period phase \(\phi\), with

$$
\dot\phi=\Omega_\lambda
=\Omega_0\sqrt{D/2}\frac{K_0}{K(m)},
$$

$$
\mathcal R_\lambda(\phi)
=u+(v-u)\operatorname{cn}^2
\left(\frac{K(m)}{K_0}\phi\mid m\right).
\tag{12}
$$

Every profile \(\mathcal R_\lambda\) has period \(2K_0\). This is an exact reparameterization of (11), not a finite-time approximation.

For \(0\leq\lambda\leq1/100\),

$$
\boxed{\quad
u\leq\lambda^2,\qquad
\|\mathcal R_\lambda-\operatorname{cn}^2(\,\cdot\,\mid1/2)\|_\infty
\leq2\lambda^2,\qquad
\left|\frac{\Omega_\lambda}{\Omega_0}-1\right|
\leq\lambda^2.
\quad}
\tag{13}
$$

Here is an elementary proof with explicit constants. If
\(d=2\lambda^2/(3\sqrt3)\), monotonicity of \(x-x^3\) near zero and
\(2d-(2d)^3\geq d\) give \(u\leq2d<\lambda^2\leq10^{-4}\). Consequently

$$
D\geq\frac{19}{10},\qquad
0\leq\frac12-m=\frac{3u}{2D}\leq\frac{15u}{19},
\qquad
1-u\leq v\leq1.
\tag{14}
$$

For the normalized profile
\(h_m(\phi)=\operatorname{cn}^2(K(m)\phi/K_0\mid m)\), symmetry reduces the estimate to \(0\leq\phi\leq K_0\). Define its amplitude \(\beta\) by

$$
\int_0^\beta\frac{dz}{\sqrt{1-m\sin^2z}}
=\frac{\phi}{K_0}K(m).
$$

The function \(\sin^2z/[2(1-m\sin^2z)]\) is increasing on \(0\leq z\leq\pi/2\). Implicit differentiation therefore gives

$$
0\leq\partial_m\beta\leq K'(m)
\leq\frac{\pi}{2\sqrt2}<\frac98,
\qquad
|\partial_mh_m|\leq\frac98.
$$

Together with (14), this proves \(\|h_m-h_{1/2}\|_\infty<u\). Also
\(u+(v-u-1)h_{1/2}\in[-u,u]\), and \(0\leq v-u\leq1\); the profile estimate in (13) follows.

Finally, differentiation under the complete elliptic integral gives \(K'(m)/K(m)\leq1\) for \(m\leq1/2\). Hence

$$
1\leq\frac{K_0}{K(m)}
\leq e^{15u/19}\leq1+u,
\qquad
1-u\leq\sqrt{D/2}=(1-3u^2/4)^{1/4}\leq1.
$$

Their product proves the frequency estimate. These arguments compare profiles at a common normalized phase; no uniform-in-time comparison of unadjusted trajectories is being assumed.

## Invariant perpendicular block

Every shear matrix in (5) is block diagonal with respect to \(xy\oplus z\). In one perpendicular spatial copy, the two-dimensional configuration space

$$
\mathcal B_-=\operatorname{span}(O_{13},O_{23})
\tag{15}
$$

is the odd eigenspace of reflection in \(z\), and is invariant under the complete perpendicular Hessian. The spin-one contribution to that Hessian is scalar, depending only on \(|a|^2\), so its angular precession does not break this invariance.

Write \(\Sigma=S/(r_0R_s)\). For \(B\in\mathcal B_-\), one has \(\operatorname{tr}(\Sigma B)=0\). The complete shear quadratic form on this block is therefore

$$
M_{s,-}(\Sigma;B)
=\left(2-\frac\kappa2\right)
\operatorname{tr}\Sigma^2\,\operatorname{tr}B^2
+(3\kappa-4)\operatorname{tr}(\Sigma^2B^2).
\tag{16}
$$

In the time \(\tau\), the corresponding stiffness is \(R_s^2M_{s,-}/\kappa\). The exact spin-one stiffness is

$$
-\omega^2\mathcal R_{\lambda_a}(\phi)I_2,
\qquad
\omega=3^{1/4}\rho.
\tag{17}
$$

The prefactor in (17) stays \(\omega^2\); it is not the square of the perturbed radial phase speed.

At \(\varepsilon=e_s=\lambda_a=0\), the two directions in (15) decouple into the accepted Cartan scalar equations. With the ordering in (3), their shear phase offsets are \(+\pi/6\) and \(-\pi/6\): the omitted shear eigenvalues are

$$
\Sigma_{22}=\frac1{\sqrt3}\cos(\theta+\pi/6),
\qquad
\Sigma_{11}=\frac1{\sqrt3}\cos(\theta-\pi/6).
$$

Let \(\alpha=\pi/(2K_0)\) and \(\psi=\alpha\phi\). Then

$$
\psi'=\nu_\lambda,\qquad
\nu_\lambda=\nu_0\frac{\Omega_{\lambda_a}}{\Omega_0},
\qquad
\nu_0=\alpha\omega<1.
\tag{18}
$$

Consequently \(|\psi'-\nu_0|\leq\lambda_a^2\) by (13).

In interleaved position-velocity coordinates, take the direct sum of the two accepted Cartan forms:

$$
\mathcal Q(\theta,\psi)=
\operatorname{diag}
\bigl(Q(\theta+\pi/6,\psi),Q(\theta-\pi/6,\psi)\bigr).
\tag{19}
$$

A constant permutation gives the same form in grouped \((y,y')\) coordinates. The accepted theorem supplies

$$
\operatorname{inertia}\mathcal Q=(2+,2-),\qquad
\|\mathcal Q\|<32,
$$

$$
(\partial_\theta+\nu_0\partial_\psi)\mathcal Q
+A_0^{\mathsf T}\mathcal Q+\mathcal QA_0
\geq\frac34I_4.
\tag{20}
$$

Its Fourier mode bounds, already recorded with that certificate, give directly

$$
\|\partial_\theta\mathcal Q\|<128,\qquad
\|\partial_\psi\mathcal Q\|<256.
\tag{21}
$$

The factors four and eight are the maximum angular frequencies in the two variables. No certificate coefficients have to be reevaluated to obtain (21).

## Quantitative perturbation

Let \(A_{\rm new}\) be the actual first-order matrix of the block (15). The three changes in its stiffness are bounded separately.

First, at unit normalized shear radius,

$$
\|\Sigma_\varepsilon-\Sigma_0\|_{\rm F}
\leq\frac{\varepsilon}{\sqrt2},
\qquad
\|\Sigma_\varepsilon\|_{\rm F}
=\|\Sigma_0\|_{\rm F}=\frac1{\sqrt2}.
$$

Thus
\(\|\Sigma_\varepsilon^2-\Sigma_0^2\|_{\rm op}\leq\varepsilon\).
For any symmetric \(B\) of trace norm one,
\(|\operatorname{tr}((\Sigma_\varepsilon^2-\Sigma_0^2)B^2)|\leq\varepsilon\).
The trace term in (16) is unchanged, and the rank-one term
\((\operatorname{tr}\Sigma B)^2\) vanishes throughout (15). Since
\(|3\kappa-4|/\kappa<3\), the polarization change contributes at most \(3\varepsilon R_s^2<4\varepsilon\).

Second, the reference shear-only stiffness on (15) has norm less than one:
its diagonal entries lie between \(1/2\) and \(2/(3\kappa)<1\).
Equation (6) therefore bounds the shear-radius change by \(2e_s\).

Third, \(\omega^2<0.65\) and (13) bound the spin-one profile change by
\(2\omega^2\lambda_a^2<2\lambda_a^2\).
Altogether,

$$
\boxed{\quad
\|A_{\rm new}-A_0\|
\leq2e_s+4\varepsilon+2\lambda_a^2.
\quad}
\tag{22}
$$

Combining (6), (18), and (20)–(22), the loss in the Lyapunov inequality is at most

$$
\begin{aligned}
&128|\theta'-1|+256|\psi'-\nu_0|
+64\|A_{\rm new}-A_0\|\\
&\hspace{1cm}\leq
384e_s+256\varepsilon+384\lambda_a^2.
\end{aligned}
\tag{23}
$$

On the explicit parameter box (1), (8) gives

$$
384e_s+256\varepsilon+384\lambda_a^2
\leq\frac5{16}+\frac1{6144}<\frac38.
$$

Therefore the exact charged eccentric flow satisfies

$$
\boxed{\quad
\frac{d\mathcal Q}{d\tau}
+A_{\rm new}^{\mathsf T}\mathcal Q
+\mathcal QA_{\rm new}
\geq\frac38I_4.
\quad}
\tag{24}
$$

This is a uniform inequality on the actual family with all radial and angular phases free. The estimate controls the altered phase speeds as well as the matrix values.

## Dichotomy from the indefinite form

For completeness, the strict indefinite inequality gives the claimed \(2+2\) dichotomy without an assumption about the other transverse blocks. Let

$$
\delta=\frac38,\qquad M=32,\qquad K=2.
$$

Equations (1), (8), and (22), together with \(\|A_0\|\leq1\), give
\(\|A_{\rm new}\|<K\). Write \(q(\tau)=X^{\mathsf T}\mathcal QX\), so that

$$
q'\geq\delta|X|^2.
\tag{25}
$$

For a terminal time \(T\), pull back the negative eigenspace of \(\mathcal Q(T)\) by the flow. This is a two-dimensional initial subspace. Its nonzero solutions have \(q(\tau)<0\) for \(0\leq\tau\leq T\). On them, \(w=-q\) obeys

$$
w'\leq-\frac{\delta}{M}w.
$$

For \(0\leq\tau\leq T-1\), integration of (25) over the next unit interval, using \(|X(\tau+r)|\geq e^{-Kr}|X(\tau)|\), also gives

$$
w(\tau)\geq
\delta\left(\int_0^1e^{-2Kr}\,dr\right)|X(\tau)|^2.
$$

These two estimates produce a uniform exponentially decaying bound, independent of \(T\). A Grassmann limit as \(T\to\infty\) gives a stable two-plane. Every bounded-forward solution must have \(q<0\) at every time, since a nonnegative value becomes positive and then grows exponentially by (25). The bounded-forward space therefore has dimension at most the negative index, two. The limiting stable plane is consequently unique, invariant, and continuous in the base. Reversing time and using the positive eigenspace gives the unstable two-plane. Their opposite definite signs imply complementarity.

For a stable solution, the exponential bound gives \(q(\infty)=0\). Integrating (25) to infinity improves the coercivity estimate to

$$
-q(\tau)\geq\frac{\delta}{2K}|X(\tau)|^2.
$$

It follows that

$$
\|\Phi(\tau)v_s\|
\leq
\sqrt{\frac{2KM}{\delta}}\,
e^{-\delta\tau/(2M)}\|v_s\|
\leq20e^{-3\tau/512}\|v_s\|.
$$

The reversed estimate is identical, proving (2). The same argument is uniform over the entire parameter box and all occupied phases. On each nondegenerate invariant torus the central-quartic action-angle coordinates give a rigid base translation, so the invariant projectors are smooth in the base phases. No uniform smooth parameterization through the circle or radial degeneracy is required for the estimates.

There are six identical perpendicular spatial copies of (15). Thus the complete physical system has twelve stable and twelve unstable real directions in an invariant symplectic subspace. The linearized moment constraint vanishes on these \(b,p_b\) variations at the occupied \(sa\) base. The complementary perpendicular coordinates and all seven spin-three coordinates have not been classified or removed.

## Scope

The construction gives exact nonzero charge cancellation, rather than perturbing the scalar equations without enforcing the physical moment map. It also treats the near-radial spin-one limit by its regular squared radius and exact period adjustment. These two features make the neighborhood a quantitative family of actual bounded classical motions.

Reflection-preserving shear planes have fewer polarization parameters than general planes. For a fixed reflection axis they lie in the three-dimensional even matrix space and form a two-dimensional Grassmannian; varying the axis adds two dimensions. The general oriented two-plane Grassmannian in the five-dimensional shear representation has dimension six. The construction therefore occupies a codimension-two polarization stratum before, and generically after, quotienting by physical rotations. Small perturbations breaking this reflection can couple (15) to the unclassified complementary perpendicular block; they are not covered by (24).

Every family member in (1) is obstructed as a uniformly bounded positive Gaussian transport in the full normal problem. This remains a classical transverse statement: a quantum residual floor would still require the nonlinear normal coupling, inherited equivariance, full Clifford transport, and minimal domain. No viable fully stable torus or unrestricted normal approximate eigenvector is obtained here.
