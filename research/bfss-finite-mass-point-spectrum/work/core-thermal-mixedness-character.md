# Thermal mixedness and the physical gauge average

Batch-97 update: the [chronological overlap theorem](core-chronological-gaussian-overlap.md) derives the exact two-density Gaussian affinity from this covariance convention. It retains both covariance and mixedness change, inserts their metric inside the actual physical two-slice kernel, and integrates a cap-dependent endpoint penalty. Its gain is not independently multiplied by the static character bound below.

Batch-93 update: [positive invariant moments](core-thermal-invariant-moment.md) replace the concentration coefficient by a clipped, spectrum-retaining Haar estimate, improve the radius-only exponent at least eightfold at leading order and combine displacement without a Hölder loss. The [retained determinant](core-thermal-determinant-refinement.md) adds a conditional quadratic gain and exact Gaussian-Haar limitations. The present determinant and frequency identities remain inputs; its original coefficient is no longer the strongest available.

## Result and scope

The full quadratic thermal multiplier has an extensive gauge-character deficit controlled by its total Majorana mixedness. Unlike the preceding maximum-covariance estimate, this bound needs only a native radius bound, with no matrix operator-norm cap. Its proof retains the orientation of the covariance relative to the gauge rotation and then uses a dimension-dependent concentration estimate on the actual color group.

The resulting physical heat comparison keeps the original Yukawa time, quartic phase and full spatial domain. A second consequence bounds the same thermal density's low-Casimir weight. These improvements do not prove that the complete spatial heat exponent is negative or that the summed source capacity is below $256$. The new inequalities in this batch-92 note await independent review.

## Gaussian determinant with orientation

Let $c_1,\ldots,c_{2m}$ be Majoranas with $\{c_a,c_b\}=2\delta_{ab}$, and let $\rho_K$ be an even Gaussian density with real antisymmetric covariance

$$
K_{ab}=-\frac i2\operatorname{Tr}\rho_K[c_a,c_b],
\qquad S=I+K^2,\qquad 0\preceq S\preceq I.
\tag{1}
$$

For a spin implementation of $O\in SO(2m)$, use $U^\dagger cU=Oc$. Define

$$
\chi_K(O)=\operatorname{Tr}(\rho_KU),\qquad
X=\frac{I+O}{2},\qquad Y=\frac{I-O}{2},
\qquad A=X+iKY.
\tag{2}
$$

The exact squared trace is

$$
\boxed{\chi_K(O)^2=\det A.}
\tag{3}
$$

The sign of the spin lift disappears after squaring. A harmless scalar phase also disappears in the modulus used below. To see the normalization directly, first take $\|K\|<1$. A canonical block $kJ$ has density $(I-ikc_1c_2)/2$, proportional to $e^{-i\operatorname{arctanh}(k)c_1c_2}$. Its complex orthogonal one-particle exponential is

$$
E=(I-iK)(I+iK)^{-1},\qquad
\chi_K(O)^2
=\frac{\det(I+EO)}{\det(I+E)}
=\det\frac{I+O+iK(I-O)}2.
\tag{4}
$$

The product spin-trace identity used in (4) is [Klich, §IV, equations (37)--(39)](https://arxiv.org/html/1403.7824#S4), with his quadratic generator rescaled to $c^TQc/4$. It can also be obtained by the canonical two-plane trace and the Lie-algebra homomorphism near the identity, followed by analyticity of the squared trace and determinant. Thus no square-root branch is selected in (3). Boundary covariances follow by continuity. Replacing the implementation convention replaces $O$ by $O^T$ and preserves the modulus.

Direct multiplication gives

$$
\begin{aligned}
A^\dagger A
&=B+\frac i2(K-O^TKO),\\
B&=I-Y^TSY=\operatorname{Re}(A^\dagger A),
\qquad 0\preceq B\preceq I.
\end{aligned}
\tag{5}
$$

Here the real part is entrywise. Positivity of $B$ follows by averaging the two positive Hermitian matrices $A^\dagger A$ and its entrywise conjugate; the upper bound follows from $S\succeq0$. These two matrices have equal determinant. Concavity of $\log\det$, with an $\epsilon I$ regularization when necessary, gives

$$
\boxed{
|\chi_K(O)|
\le\det\!\left[I-\frac14(I-O)^TS(I-O)\right]^{1/4}
\le
\exp\!\left[-\frac1{16}
\operatorname{Tr}\{S(2I-O-O^T)\}\right].
}
\tag{6}
$$

The last step is $\log\det B\le\operatorname{Tr}(B-I)$. Orthogonality implies $(I-O)^T(I-O)=(I-O)(I-O)^T=2I-O-O^T$. No commutation between $K$ and $O$ was used. The determinant bound is exact when they commute. The exponential coefficient $1/16$ is sharp already for $K=0$ and one infinitesimal rotation plane.

The bound in (6) also recovers the scalar-covariance product estimate in [the preceding thermal-character note](core-thermal-gauge-character.md#a-clifford-attenuation-comparison) from $S\succeq(1-k^2)I$. Its additional content is the retained actual mixedness in every Majorana direction.

## Haar concentration with the actual color dimension

Now $2m=16d$, $d=N^2-1$, and $O_g=I_{16}\otimes\operatorname{Ad}_g$ is the actual Majorana gauge action. Define the real symmetric adjoint-space matrix

$$
M=\operatorname{Tr}_{\mathbb R^{16}}S,\qquad
T=\operatorname{Tr}S=\operatorname{Tr}M,\qquad
0\preceq M\preceq16I,
\qquad F(g)=\operatorname{Tr}(M\operatorname{Ad}_g).
\tag{7}
$$

The adjoint representation has no invariant vector, so $\int F\,dg=0$. Since $M$ is positive and $\operatorname{Ad}_g$ is orthogonal, $F(g)\le T$. Equation (6) becomes

$$
|\chi_K(g)|\le e^{-(T-F(g))/8}\le1.
\tag{8}
$$

Give $SU(N)$ its bi-invariant metric from the fundamental trace, with traceless Hermitian generators $t_a$ normalized by $\operatorname{Tr}(t_at_b)=\delta_{ab}$. Write $A_a$ for their real antisymmetric adjoint generators. The adjoint Casimir normalization gives

$$
\operatorname{Tr}(A_a^TA_b)=2N\delta_{ab},\qquad
\operatorname{Ric}=\frac N2\,g.
\tag{9}
$$

For the curvature identity, the bi-invariant formula is $\operatorname{Ric}(X,X)=\frac14\sum_a\|[t_a,X]\|^2$, and the same adjoint Casimir evaluates the sum as $2N\|X\|^2$.

Bessel's inequality in the real matrix Hilbert space gives a global gradient bound:

$$
|\nabla F(g)|^2
=\sum_a|\operatorname{Tr}(MA_a\operatorname{Ad}_g)|^2
\le2N\|M\|_{\rm HS}^2
\le32NT.
\tag{10}
$$

The concentration constant needed here can be derived directly. If $P_s$ is the group heat semigroup with generator $\Delta$, the Bochner identity and (9) give, for positive $f$,

$$
\frac{|\nabla P_sf|^2}{P_sf}
\le e^{-Ns}P_s\!\left(\frac{|\nabla f|^2}{f}\right),
\qquad
\operatorname{Ent}(f)
=\int_0^\infty\int
\frac{|\nabla P_sf|^2}{P_sf}\,dg\,ds
\le\frac1N\int\frac{|\nabla f|^2}{f}\,dg.
\tag{11}
$$

The weighted gradient estimate follows from the Bochner gradient estimate and Cauchy--Schwarz under $P_s$; the entropy identity follows by differentiating $\int(P_sf)\log(P_sf)$ and letting the compact connected group heat converge to its mean. Apply (11) to $f=e^{\eta F}$ and integrate the resulting differential inequality for $\eta^{-1}\log\int e^{\eta F}$. Since $\int F=0$, this yields

$$
\log\int e^{\eta F(g)}\,dg
\le \frac{\eta^2}{N}\sup|\nabla F|^2
\le2\eta^2\|M\|_{\rm HS}^2
\le32\eta^2T.
\tag{12}
$$

For $0\le\tau\le1$, the nonpositive exponent in (8) may be weakened by $\tau$. Taking $\eta=\tau/8$ in (12) proves

$$
\int|\chi_K(g)|\,dg
\le
\exp\!\left[-\frac{\tau T}{8}
+\frac{\tau^2\|M\|_{\rm HS}^2}{32}\right]
\le\exp\!\left[\left(-\frac\tau8+\frac{\tau^2}2\right)T\right].
\tag{13}
$$

In particular $\tau=1/8$ gives the dimension-free mixedness theorem

$$
\boxed{\int_{SU(N)}|\chi_K(g)|\,dg\le e^{-T/128}.}
\tag{14}
$$

The first bound in (13) is sometimes stronger: for $T>0$ its minimizing parameter is $\min\{1,2T/\|M\|_{\rm HS}^2\}$. Equation (14) is the simpler uniform form. It allows pure directions and does not divide by the least eigenvalue of $S$. If $T=0$, it gives only the trivial bound, as it should.

## Actual thermal mixedness without a matrix cap

Use the accepted native operator and time

$$
h=d^{-1},\qquad n=9d,\qquad
L_D=-h^2\Delta_D^D+2U+2\Phi,\qquad
\beta=t/h=td,\qquad r^2=\sum_i\operatorname{Tr}y_i^2.
\tag{15}
$$

The full thermal multiplier is $\rho_y=e^{-2\beta\Phi(y)}/Z_F(y,\beta)$. With the actual Yukawa frequencies $\pm\nu_j$ and $\delta_F=(Nd)^{-1/2}$, the [full-Clifford trace and exact second moment](core-casimir-potential-entropy.md#a-uniform-full-clifford-gibbs-deficit) give

$$
\begin{gathered}
b_j=\beta\delta_F\nu_j,\qquad
Z_F(y,\beta)=\prod_{j=1}^{8d}2\cosh b_j,\\
\sum_{j=1}^{8d}\nu_j^2=16Nr^2,\qquad
\sum_{j=1}^{8d}b_j^2=16dt^2r^2,\qquad
T_y=2\sum_{j=1}^{8d}\operatorname{sech}^2b_j.
\end{gathered}
\tag{16}
$$

The scalar function $f(z)=\operatorname{sech}^2\sqrt z$ is convex on $[0,\infty)$. For $x=\sqrt z>0$,

$$
f''(z)=
\frac{\operatorname{sech}^2x}{2x^3}
\left[\tanh x+x(3\tanh^2x-1)\right]\ge0.
\tag{17}
$$

Indeed the bracket vanishes at zero and has derivative $2\tanh^2x+6x\tanh x\,\operatorname{sech}^2x\ge0$; continuity handles zero. Jensen's inequality in (16), followed by (14), proves

$$
\boxed{
T_y\ge16d\,\operatorname{sech}^2(\sqrt2\,tr),
\qquad
\int|\chi_{K_y}(g)|\,dg
\le
\exp\!\left[-\frac d8\operatorname{sech}^2(\sqrt2\,tr)\right].
}
\tag{18}
$$

In particular the same bound holds uniformly with $r$ replaced by $R$ on any physical domain with $r\le R$. No bound on $\|\sum_i y_i^2\|$ was used. The covariance may have nearly pure outlying directions; its exact second moment still forces the displayed extensive total mixedness.

## Original-time physical heat

The physical Golden--Thompson and gauge-diagonal interface in [the preceding note](core-thermal-gauge-character.md#physical-heat-before-hölder) applies before taking any absolute character. Dropping only its nonnegative spatial displacement exponent and inserting the pointwise bound (18) yields

$$
\boxed{
\operatorname{Tr}_{\rm ph}e^{-(t/h)L_D}
\le
k_{t/h}\int_D
e^{-2tU(y)/h}Z_F(y,t/h)
\exp\!\left[-\frac d8\operatorname{sech}^2(\sqrt2\,tr)\right]\,dy,
\quad
k_\beta=(4\pi\beta h^2)^{-9d/2}.
}
\tag{19}
$$

A harmonic reference is retained with its full compensation. For $\ell=2t\omega>0$, exactly the same Mehler comparison gives

$$
\boxed{
\begin{aligned}
\operatorname{Tr}_{\rm ph}e^{-(t/h)L_D}
\le{}&
\left(\frac{\ell}{\sinh\ell}\right)^{9d/2}k_{t/h}
\int_D Z_F(y,t/h)\\
&\times\exp\!\left\{
\frac1h\left[
\frac{\ell(\ell-2\tanh(\ell/2))}{4t}r^2-2tU(y)
\right]
-\frac d8\operatorname{sech}^2(\sqrt2\,tr)
\right\}\,dy.
\end{aligned}
}
\tag{20}
$$

Both estimates retain the original scalar interaction and Yukawa time. The original bounded gauge-invariant Dirichlet domain is not replaced by a larger radius ball unless that separate scalar enlargement is deliberately made. For a legitimate constant color compression, ordinary form restriction first bounds its heat by the uncompressed physical heat. Only after that enlargement is the Gaussian density used. No compressed exponential $e^{-2\beta P\Phi P}$ is assumed Gaussian.

The actual displacement can instead remain jointly with (6) inside the group integral. The [displacement calculation](core-orbit-displacement-phase.md) gives a separate refinement retaining inertia. Bounds obtained by separately integrating two penalties cannot simply be multiplied.

## Thermal low-color weight at a radius bound

Let $C_G$ have adjoint eigenvalue $2N$, and put $P_c=\mathbf1_{\{C_G\le cNd\}}$. The central projector argument of [the preceding thermal note](core-thermal-gauge-character.md#thermal-low-color-weight) gives

$$
p_c(K):=\operatorname{Tr}(\rho_KP_c)
\le
\left(\sum_{c_\lambda\le cNd}(\dim V_\lambda)^2\right)^{1/2}
\|\chi_K\|_{L^2}.
\tag{21}
$$

Since $|\chi_K|\le1$, (14) also gives $\|\chi_K\|_2\le e^{-T/256}$. Retain the explicit Weyl bound already derived there:

$$
\begin{gathered}
\mathscr J_N(c)=
\sum_{j=1}^{N-1}(N-j)
\log\!\left(1+\frac{2\sqrt{cNd}}{j\sqrt{N-j}}\right)
\le4\sqrt2\,c^{1/4}N^2,\\
p_c(K)
\le
\min\left\{1,\,
(1+\lfloor2\sqrt{cNd}\rfloor)^{(N-1)/2}
e^{\mathscr J_N(c)-T/256}\right\}.
\end{gathered}
\tag{22}
$$

For fixed $t,R>0$ set $f_R=\operatorname{sech}^2(\sqrt2\,tR)$ and $c_R=(f_R/(128\sqrt2))^4$. Equations (18) and (22) imply, uniformly on $r\le R$,

$$
\boxed{
\operatorname{Tr}(\rho_yP_{c_R})
\le
\exp[-f_RN^2/32+O_{t,R}(N\log N)].
}
\tag{23}
$$

The constants are deliberately conservative. For a positive Casimir factor at the same interaction time, the operator inequality $e^{-sC_G/N}\le P_c+e^{-scd}I$ then gives

$$
\boxed{
\frac{\operatorname{Tr}(e^{-sC_G/N}e^{-2t\Phi(y)/h})}
{Z_F(y,t/h)}
\le
\exp[-f_RN^2/32+O_{t,R}(N\log N)]
+e^{-sc_Rd},
\qquad s>0.
}
\tag{24}
$$

Positivity of $\rho_y$ is sufficient to take this trace; commutation with $C_G$ is unnecessary. This is a statement about the explicit full thermal density, not about the unknown color distribution of a low-energy physical source.

## Remaining target

The improvement replaces the worst-mode mixedness by an extensive average forced by the exact actual frequency moment. It removes a matrix-cap dependence from the gauge and low-color entropy bounds and makes the saving a definite function of the true radius. The saving still deteriorates when $tr$ grows. Its maximum displayed size is $d/8$, so positivity of this correction alone does not establish the needed total sign.

The full spatial phase, actual source support, patch sum and original-space Gram threshold remain. A bound on a one-time finite-domain heat trace also does not supply the global zero-subtracted large-time heat integral required for the intrinsic rank calibration. No exact positive spectral atom, massive-window exclusion or solution of the original question is asserted.

## Provenance

The full unit entry was reread for this continuation. The only imported formula in this note is the product Gaussian spin-trace identity from Klich's primary arXiv version 1403.7824v2, §IV, equations (37)--(39), read at the linked source. Its convention and squared analytic form are specified above. The orientation-sensitive determinant inequality, mixedness Haar estimate, radius-only thermal consequence and its original-time physical applications are derived here, using the accepted own-unit frequency moment and physical heat interface.

A focused helper derived the noncommuting determinant step with its own algebraic support and reported 200 small Jordan--Wigner consistency checks, with maximum squared-trace error $2.51\times10^{-14}$. Those checks are diagnostic evidence only; the displayed proof carries the claim. They are not a BFSS spectral computation or mathematical certification. The Markdown style skill is applied. No other research unit, forum or AGENTS2.md is used. New mathematical conclusions await independent review.
