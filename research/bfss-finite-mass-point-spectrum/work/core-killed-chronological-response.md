# Killed chronological Gaussian response and local matrix closure

## Result

The actual conditional Gaussian bridge has an exact current-response identity before any absolute value or full-Fock trace norm is taken. Its response contains a chronological current insertion, the derivative of the original internal quartic action, and a boundary matrix from the genuine joint killing. The boundary matrix has an exact exit-supported representation; it is not discarded or assigned a favorable sign.

The same conditional calculation has a closed local equation if its conditional color coordinate and complete Fock matrix are retained as state variables. It is a matrix Fokker–Planck equation with a known Gaussian-bridge drift, the original linear fermion potential, the original internal quartic action, and the actual moving Dirichlet boundary. Integrating that equation over the color coordinate recovers a hierarchy of current moments and boundary fluxes, rather than a closed scalar self-energy equation.

These are batch-85 analytic results pending independent review. They use the actual Gaussian disintegration from [the simultaneous spatial-block heat calculation](core-spatial-block-chronological-heat.md) and retain its original source, endpoints, determinant and mean action. The [complete Wick influence](core-component-wick-influence.md) gives the corresponding uncut ordered pairing expansion. No new source capture or total heat estimate is asserted here.

## Actual conditional object

Fix a retained path $\xi_u$, a removed endpoint $y=(y_i)_{i\in I}$, and the actual domain $D_J$ of the spatial-block construction. Let $r=|I|$, $d=N^2-1$, $\beta=td$, and $\delta=(Nd)^{-1/2}$. The original scalar splitting is

$$
2U(y,\xi)=2U_I(y)+2U_J(\xi)
+\sum_{i\in I}\langle y_i,B_{\xi}y_i\rangle,
\qquad B_\xi=\frac dN\sum_{j\in J}\operatorname{ad}_{\xi_j}^2\ge0.
\tag{1}
$$

Write $\mu_i(u)=m_B(u)y_i$ for the exact Gaussian mean. The centered product bridge has covariance, with $\alpha=(i,a)$ and $\nu=(j,b)$,

$$
C_{\alpha\nu}(u,v)
=\delta_{ij}\frac{2t}{d}(G_B)_{ab}(u,v),
\qquad
G_B=(-\partial_u^2+4t^2B_{\xi_\cdot})_{\rm Dir}^{-1}.
\tag{2}
$$

The complete quadratic-Majorana current and retained interaction are

$$
\begin{gathered}
J_{ia}=Q(2\delta\gamma_i\otimes D_a),
\qquad Q(G)=\frac14cGc,
\qquad D_a=\operatorname{ad}_{t_a},\\
V_\zeta(u)=2\Phi(\mu_u+\zeta_u,\xi_u)
=V_0(u)+\sum_\alpha J_\alpha\zeta_\alpha(u),
\qquad V_0(u)=2\Phi(\mu_u,\xi_u),\\
\partial_vT(v,u)=-\beta V_\zeta(v)T(v,u),
\qquad T(u,u)=I.
\end{gathered}
\tag{3}
$$

No fermion sector or retained interaction is omitted. Introduce the original internal action and joint killed indicator

$$
\begin{gathered}
\mathcal A_I[\zeta]=2\beta\int_0^1U_I(\mu_u+\zeta_u)du,
\qquad
K_D[\zeta]=\mathbf1_{\{(\mu_u+\zeta_u,\xi_u)\in D_J\ \forall u\in[0,1]\}},\\
\mathscr F[\zeta]=e^{-\mathcal A_I[\zeta]}T(1,0),
\qquad
\mathcal M[\xi;y]=\mathbb E_B[K_D\mathscr F].
\end{gathered}
\tag{4}
$$

This is an unnormalized conditional matrix. In particular it is not divided by a survival probability or a scalar partition function. It need not be Hermitian or have a nonnegative trace for each fixed retained path. Positivity of the full native diagonal heat kernel becomes available after the complete retained-path integration; it is not a premise for the conditional identities below.

## Exact finite-slice response

First fix finitely many interior times and let $z$ be their centered correlated Gaussian vector, with positive covariance matrix $\Sigma$. Let $\Omega$ be their actual allowed support. For a smooth matrix-valued $F$, Gaussian integration by parts over a Lipschitz support gives

$$
\boxed{
\mathbb E[\mathbf1_\Omega z_jF]
=\sum_k\Sigma_{jk}
\left\{\mathbb E[\mathbf1_\Omega\partial_kF]
-\int_{\partial\Omega}F\,n_k\phi_\Sigma\,dS\right\}.}
\tag{5}
$$

Here $n$ is the outward unit normal. The statement also holds for finite-perimeter supports with the reduced-boundary integral; smooth inner approximation is sufficient for the limiting construction below. It is an entrywise matrix identity, so no matrix phase or sign is changed.

For the chronological product $T=T_L\cdots T_1$, where $T_\ell=e^{-\beta\Delta_\ell V_\ell}$, take the scalar quadrature $\mathcal A_I=2\beta\sum_\ell\Delta_\ell U_I(\mu_\ell+z_\ell)$. The exact insertion is

$$
\begin{aligned}
\partial_{z_{\ell\alpha}}T
={}&-\beta\Delta_\ell T_{>\ell}
\left[\int_0^1
 e^{-(1-s)\beta\Delta_\ell V_\ell}
 J_\alpha e^{-s\beta\Delta_\ell V_\ell}ds\right]T_{<\ell},\\
\partial_{z_{\ell\alpha}}\bigl(e^{-\mathcal A_I}T\bigr)
={}&e^{-\mathcal A_I}\partial_{z_{\ell\alpha}}T
-(\partial_{z_{\ell\alpha}}\mathcal A_I)e^{-\mathcal A_I}T,
\qquad
\partial_{z_{\ell\alpha}}\mathcal A_I
=2\beta\Delta_\ell\partial_\alpha U_I.
\end{aligned}
\tag{6}
$$

Thus replacing the slice derivative by $-\beta\Delta_\ell J_\alpha T$ would already change the answer. The derivative of the original internal quartic weight is a separate required term. With the native normalization in (1), it is explicitly

$$
U_I(y)=\frac d{2N}\sum_{i<j\in I}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
\nabla_{y_i}U_I(y)=\frac dN\sum_{j\in I\setminus\{i\}}
[y_j,[y_j,y_i]].
\tag{7}
$$

## Boundary response as an exit contribution

For a finite-dimensional direction $g$, let $\ell_g=\langle\Sigma^{-1}z,g\rangle$ and $D_gF=g\cdot\nabla F$. Define

$$
\mathcal B_g(F)=\int_{\partial\Omega}F(g\cdot n)\phi_\Sigma\,dS.
\tag{8}
$$

The uncut Gaussian identity $\mathbb E(\ell_gF-D_gF)=0$ gives the exact alternative

$$
\boxed{
\mathcal B_g(F)
=\mathbb E[\mathbf1_{\Omega^c}(\ell_gF-D_gF)],
\qquad
\mathbb E[\mathbf1_\Omega\ell_gF]
=\mathbb E[\mathbf1_\Omega D_gF]-\mathcal B_g(F).}
\tag{9}
$$

This representation does not estimate the individual faces of a fine time mesh. The boundary contribution is supported on actual exits. It is generally a matrix without a sign; Dirichlet killing does not set it to zero.

For the continuum bridge, its Cameron–Martin space is $H_0^1((0,1);\mathbb R^{rd})$ with norm

$$
\|g\|_{\mathcal H_B}^2
=\frac d{2t}\int_0^1
\left(|g'(u)|^2+4t^2\sum_{i\in I}
\langle g_i(u),B_{\xi_u}g_i(u)\rangle\right)du.
\tag{10}
$$

Its Gaussian score $\ell_g$ has variance $\|g\|_{\mathcal H_B}^2$. Define the weak hard-boundary response directly by

$$
\boxed{
\mathcal B_g(\mathscr F)
:=\mathbb E_B[(1-K_D)(\ell_g\mathscr F-D_g\mathscr F)].}
\tag{11}
$$

Then (9) holds exactly with $K_D$ and this definition. The ordinary uncut Cameron–Martin integration by parts proves it. No path-space surface measure is assumed.

This weak response is also the limit of genuine finite-slice boundary responses. Use inner domains $D_J^\varepsilon=\{x:\operatorname{dist}(x,D_J^c)>\varepsilon\}$, impose their constraints on nested time meshes, refine the meshes, and then take $\varepsilon\downarrow0$. For a continuous path, compactness identifies the final event exactly with $x([0,1])\subset D_J$. Smooth support approximations give (5) at each stage. Sampled Cameron–Martin scores converge in $L^2$ to $\ell_g$. At fixed rank, Gaussian exponential integrability controls the chronological matrices and their Duhamel derivatives; the quartic derivative only adds polynomial factors. Consequently the exit formula passes to the limit entrywise. This construction asserts no uniform bound on the surface areas of the finite-slice supports.

For example, the covariance representer $g_{u\alpha}(v)=C(v,u)e_\alpha$ belongs to $\mathcal H_B$ and has score $\ell_{g_{u\alpha}}=\zeta_\alpha(u)$. Its exact hard-killed response is

$$
\boxed{
\begin{aligned}
\mathbb E_B[K_D\zeta_\alpha(u)\mathscr F]
={}&-\beta\int_0^1C_{\alpha\nu}(u,v)
\mathbb E_B\left[K_De^{-\mathcal A_I}
T(1,v)J_\nu T(v,0)\right]dv\\
&-2\beta\int_0^1C_{\alpha\nu}(u,v)
\mathbb E_B\left[K_D(\partial_\nu U_I)(\mu_v+\zeta_v)
\mathscr F\right]dv
-\mathcal B_{g_{u\alpha}}(\mathscr F).
\end{aligned}
}
\tag{12}
$$

Repeated $\nu$ is summed. Every current remains at its chronological position. Repeated differentiation generates all pairings, including crossing pairings, together with the required internal-action and boundary responses.

A possible boundary estimate requires separate exit information. For fixed Fock vectors $f_1,f_2$, $p=\mathbb E_BK_D$, and $H_g=\ell_g\mathscr F-D_g\mathscr F$, the uncut mean of $H_g$ is zero, so

$$
|\langle f_1,\mathcal B_g(\mathscr F)f_2\rangle|^2
\le p(1-p)\,
\mathbb E_B|\langle f_1,H_gf_2\rangle|^2.
\tag{13}
$$

This optional estimate is not used to replace (12). The accepted mean color cap provides neither a small exit probability nor positive clearance from the joint boundary; the mean can itself leave that domain.

## Soft killing and the exact memory hierarchy

Let $q(u,z)\ge0$ be a smooth scalar killing rate with derivatives of at most polynomial growth, and retain the internal quartic by defining

$$
\begin{gathered}
a_q(u,z)=2\beta U_I(\mu_u+z)+q(u,z),\qquad
L_q(s)=\exp\left[-\int_0^sa_q(v,\zeta_v)dv\right],\\
M_q(s)=\mathbb E_B[L_q(s)T(s,0)],\\
I_{q,\nu}(s,v)=\mathbb E_B[L_q(s)T(s,v)J_\nu T(v,0)],
\qquad
G_{q,\nu}(s,v)=\mathbb E_B[(\partial_\nu a_q)(v,\zeta_v)L_q(s)T(s,0)].
\end{gathered}
\tag{14}
$$

Differentiation in $s$, followed by uncut Gaussian integration by parts, gives the exact causal identity

$$
\boxed{
\begin{aligned}
M_q'(s)
={}&-\beta V_0(s)M_q(s)
-\mathbb E_B[a_q(s,\zeta_s)L_q(s)T(s,0)]\\
&+\beta^2\sum_{\alpha,\nu}J_\alpha
\int_0^sC_{\alpha\nu}(s,v)I_{q,\nu}(s,v)dv\\
&+\beta\sum_{\alpha,\nu}J_\alpha
\int_0^sC_{\alpha\nu}(s,v)G_{q,\nu}(s,v)dv.
\end{aligned}
}
\tag{15}
$$

The last term includes both $2\beta\partial_\nu U_I$ and $\partial_\nu q$. The insertion $I_{q,\nu}$ is not replaced by $J_\nu M_q$ or by a product of separate averaged propagators. Such a replacement loses correlations between intervals and crossing contractions. Differentiating its exact expression produces further ordered insertions, so (15) is a hierarchy, not a finite closed self-energy equation.

Hard killing is obtained through the inner-domain construction above, or smooth scalar penalties converging to it. In that limit the killing response becomes the weak boundary term in (12); it cannot be set to zero on the ground that the limiting propagator has Dirichlet boundary data.

## Closed conditional-coordinate equation

The Gaussian covariance in (2) is Markovian because its precision is a local second-order operator. This gives a genuine local closure when the conditional coordinate is kept. For $0\le u<1$, solve the color matrix boundary problem

$$
F_B''(u)=4t^2B_{\xi_u}F_B(u),\qquad
F_B(1)=0,\quad F_B'(1)=-I,
\qquad
P_B(u)=-F_B'(u)F_B(u)^{-1}.
\tag{16}
$$

The solution is invertible before the final endpoint. Its Wronskian makes $P_B$ symmetric, and its positive Dirichlet energy gives $P_B(u)\ge(1-u)^{-1}I$. It satisfies $P_B'=P_B^2-4t^2B$. The centered product bridge has the diffusion representation

$$
d\zeta_u=-\bigl(I_r\otimes P_B(u)\bigr)\zeta_u\,du
+\sqrt{2t/d}\,dW_u,
\qquad \zeta_0=0,\quad \zeta_1=0.
\tag{17}
$$

The terminal equality is the almost-sure pinned limit. For $B=0$, (17) is the ordinary Brownian-bridge drift $-\zeta_u/(1-u)$, which fixes the normalization.

Define the matrix-valued forward density for $0<s<1$ by

$$
\mathsf N_q(s,z)dz
=\mathbb E_B\left[
\mathbf1_{\{\zeta_s\in dz\}}L_q(s)T(s,0)\right].
\tag{18}
$$

The exact local equation is

$$
\boxed{
\begin{aligned}
\partial_s\mathsf N_q
={}&\frac td\Delta_z\mathsf N_q
+\nabla_z\cdot\left[(I_r\otimes P_B(s))z\,\mathsf N_q\right]\\
&-\left[\beta V_0(s)+\beta\sum_\alpha J_\alpha z_\alpha
+a_q(s,z)I\right]\mathsf N_q,
\qquad \mathsf N_q(0,z)=\delta_0(z)I.
\end{aligned}
}
\tag{19}
$$

The matrix potential multiplies on the left, exactly as in (3). This equation follows directly from the diffusion generator and the chronological multiplicative functional, so it does not replace chronology by an ordinary exponential.

For hard killing, remove the soft rate and use the actual killed multiplicative functional on the moving support:

$$
\begin{gathered}
\Omega_s=\{z:(\mu_s+z,\xi_s)\in D_J\},\\
\mathsf N_D(s,z)dz
=\mathbb E_B\left[
\mathbf1_{\{\zeta_s\in dz\}}
\mathbf1_{\{(\mu_v+\zeta_v,\xi_v)\in D_J\ \forall v\le s\}}
e^{-2\beta\int_0^sU_I(\mu_v+\zeta_v)dv}T(s,0)\right],\\
\boxed{\mathcal M[\xi;y]
=\lim_{s\uparrow1}\int_{\Omega_s}\mathsf N_D(s,z)dz.}
\end{gathered}
\tag{20}
$$

For a merely continuous retained path, (20) defines the killed martingale or Feynman–Kac mild solution through the same inner-domain and time-slice approximation. It is not an assertion of a classical boundary trace on a smoothly moving domain. Under adequate boundary regularity it is the solution of (19), with $q=0$ and zero Dirichlet boundary value. The terminal density concentrates at the pinned coordinate, while its integral tends to the unnormalized conditional matrix in (4); evaluating a terminal density at $z=0$ would be incorrect.

When the moving support is smooth on a compact subinterval of $(0,1)$, integrating (19) displays its actual boundary flux:

$$
\begin{aligned}
\frac d{ds}\int_{\Omega_s}\mathsf N_D\,dz
={}&\frac td\int_{\partial\Omega_s}\partial_n\mathsf N_D\,dS
-\beta V_0(s)\int_{\Omega_s}\mathsf N_D\,dz\\
&-\beta\sum_\alpha J_\alpha\int_{\Omega_s}z_\alpha\mathsf N_D\,dz
-2\beta\int_{\Omega_s}U_I(\mu_s+z)\mathsf N_D\,dz.
\end{aligned}
\tag{21}
$$

The boundary-motion and drift boundary terms vanish because the density itself has zero Dirichlet value; its normal derivative need not vanish. The displayed flux is still a matrix without a sign. Formula (21) also shows exactly what is lost by eliminating the coordinate: the first color moment, the internal-action moment and the boundary flux are new unknowns.

The closed state in (19) is therefore the full matrix function of $rd$ real conditional coordinates, not only a Fock matrix depending on time. Its coefficients still depend on the complete retained path through $B$, $\mu$ and $V_0$. This is a local conditional evolution at fixed rank, not an estimate of the remaining retained-path integral.

## Original heat reconstruction and limitation

Let $w\ge0$ be the original scalar endpoint weight and $P_t=(d/4\pi t)^{9d/2}$. The unchanged Gaussian determinant is $\mathcal D_B=\det(I+4t^2G_0^{1/2}B_{\xi_\cdot}G_0^{1/2})$, and its endpoint action is $S_B[y_i]=(4t)^{-1}\int|\mu_i'|^2+t\int\langle\mu_i,B_{\xi_\cdot}\mu_i\rangle$. Exact Gaussian disintegration retains all of these factors:

$$
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl(w e^{-td\mathscr H_{D_J}}\bigr)
={}&P_t\int_{D_{J,\rm ret}}d\xi\;
\mathbb E_{\xi,\xi}^{\beta}\Biggl[
\mathbf1_{D_{J,\rm ret}}[\xi_\cdot]
 e^{-2td\int_0^1U_J(\xi_u)du}\mathcal D_B^{-r/2}\\
&\qquad\times\int_{(D_J)_\xi}w(y,\xi)
 e^{-d\sum_{i\in I}S_B[y_i]}
 \operatorname{Tr}_{\mathcal F}\mathcal M[\xi_\cdot;y]dy
\Biggr].
\end{aligned}
}
\tag{22}
$$

The actual internal quartic and joint boundary are inside $\mathcal M$, and the full Fock chronology is retained before taking its trace. No pointwise trace norm, replica Jensen estimate, determinant relaxation, source recapture or extra source weight is introduced.

The response identity and conditional-coordinate equation provide exact ways to retain the cancellations lost by the earlier norm envelope. They do not yet provide a rank-uniform estimate of (22). A successful estimate must control the actual matrix evolution and its boundary response, or exploit the full retained-path integration; the covariance alone does not close the ordered insertion hierarchy.

The exact unit entry was reread in full. A focused helper supplied the finite-slice boundary and exit identities, which were read and incorporated with the original quartic derivative. The continuous current response, bridge drift, matrix forward equation and full heat reconstruction are analytic. No other research unit, forum, partner material, AGENTS2.md, numerical spectrum or external premise was used. No metadata, existing proof or commit was changed. The increasing-rank finite-mass point-spectrum problem remains unresolved, and these results await independent review.
