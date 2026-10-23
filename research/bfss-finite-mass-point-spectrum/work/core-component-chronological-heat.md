# Conditional component heat with the complete fermion chronology

Forward notice (batch 83): [Adaptive spatial-block heat](core-spatial-block-chronological-heat.md) gives a common positive block gain on an actual source observation with at most $126$ channels and one chronological Fock factor per channel. The remaining coupled heat integral is not controlled at the required rate. [The induced-action calculation](core-component-induced-action.md) shows why naive Gaussian iteration cannot freeze the earlier determinant or background: the next component acquires a negative induced quartic term and changes the earlier conditional mean.

## Result

A spatial matrix component can be integrated while retaining the complete chronological Fock evolution. The original quartic couplings in that component give a positive Gaussian path measure, with no inverted thermal oscillator and no restriction on the native time. The remaining fermion propagator follows the deterministic mean path of that Gaussian. Its fluctuation influence is bounded by the exact component-current variance and a convergent, fully ordered Wick expansion.

The original joint killed-domain indicator stays inside the conditional expectation. Operator Cauchy–Schwarz and a two-branch Wick bound control it by the square root of its actual conditional probability. Thus the argument does not discard a domain indicator from a possibly signed chronological trace.

On the actually captured eight-component annulus from [the spatial-component source theorem](core-spatial-component-heat-transfer.md), the positive bosonic determinant beats the fluctuation cost at every sufficiently small fixed native time. This supplies a strictly extensive conditional gain. The remaining quantity is still a complete chronological Fock heat integral with its endpoint fiber, mean action, domain probability and all auxiliary variables. It is not proved to have a negative total rate, and the original finite-mass point-spectrum problem remains unresolved.

These batch-82 results are pending independent review. The [component Wick influence](core-component-wick-influence.md) proves the current variance, ordered contractions and killed-indicator estimate used below. This note supplies their actual native Gaussian realization, color-cap control, an explicit rank-independent interaction-picture bound, and the complete endpoint heat comparison.

## Original native path

Use the doubled native operator and original normalization

$$
\mathscr H_D=-h^2\Delta+2U+2\Phi\ge0,
\qquad d=N^2-1,\quad h=d^{-1},\quad
\beta=td,\quad \delta=(Nd)^{-1/2},\quad a_N=d/N^2.
\tag{1}
$$

The actual bounded Dirichlet domain obeys $|x|\le R$ and $\tau(x)\le M_0/\sqrt N$. Its full Fock module has dimension $2^{8d}$. Write

$$
x=(y,\xi),\qquad y=x_9\in\mathbb R^d,
\qquad \xi=(x_1,\ldots,x_8),
\qquad
D_8=\operatorname{proj}_\xi D,
\quad D_\xi=\{y:(y,\xi)\in D\}.
\tag{2}
$$

As before, the quartic splitting is exact:

$$
2U(y,\xi)=2U_8(\xi)+\langle y,B_\xi y\rangle,
\qquad
B_\xi=\frac dN\sum_{j=1}^8\operatorname{ad}_{\xi_j}^2\ge0.
\tag{3}
$$

For a continuous retained bridge $\xi_u\in D_8$, $0\le u\le1$, write $\mathcal B$ for multiplication by $B_{\xi_u}$ on $L^2((0,1);\mathbb R^d)$. Define

$$
\begin{gathered}
G_0=(-\partial_u^2)^{-1}_{\rm Dir},\qquad
G_B=(-\partial_u^2+4t^2\mathcal B)^{-1}_{\rm Dir},\\
\mathcal D_B=
\det\left(I+4t^2G_0^{1/2}\mathcal B G_0^{1/2}\right)>0.
\end{gathered}
\tag{4}
$$

The determinant is a Fredholm determinant on time and the complete color space. The positive quadratic multiplication is bounded along the retained path, and $G_0$ is trace class in time. All color kernels remain.

## Positive Gaussian tilt and exact mean

Let $m_B(u)y$ be the unique minimizer among vector paths with both endpoints equal to $y$ of

$$
S_B[y]
=\min_{v(0)=v(1)=y}
\left\{\frac1{4t}\int_0^1|v'|^2\,du
+t\int_0^1\langle v,B_{\xi_u}v\rangle\,du\right\}\ge0.
\tag{5}
$$

It solves $-v''+4t^2B_{\xi_u}v=0$. For the original centered component bridge $z$ with covariance $(2t/d)G_0$, completing the positive quadratic action gives

$$
\boxed{
\begin{aligned}
&\mathbb E_z\left[
 e^{-td\int_0^1\langle y+z_u,B_{\xi_u}(y+z_u)\rangle du}
\mathcal F[y+z]\right]\\
&\quad=\mathcal D_B^{-1/2}e^{-dS_B[y]}
\mathbb E_{\zeta,B}\mathcal F[m_By+\zeta],
\qquad
\operatorname{Cov}(\zeta)=\frac{2t}{d}G_B.
\end{aligned}
}
\tag{6}
$$

Equation (6) first holds for bounded cylinder functionals and then for the integrable matrix-valued functionals below, by finite Gaussian integration and approximation. The tilt is nonnegative and at most one. There is no thermal negative quadratic term, so (4)–(6) hold for every $t>0$.

Two properties of the actual mean and covariance are useful. First,

$$
\boxed{
\|G_B(u,v)\|_{\rm op}\le G_0(u,v)
=\min(u,v)-uv.}
\tag{7}
$$

For a direct proof, apply the one-dimensional matrix Feynman–Kac representation to the auxiliary operator $-\partial_u^2+4t^2B_{\xi_u}$. Its potential is positive on the color Hilbert space, so each chronological matrix factor is a contraction. Taking the operator norm bounds its heat kernel by the scalar killed heat kernel. Integration in auxiliary heat time proves (7).

Second, the mean map is unital, completely positive and trace preserving when extended from traceless Hermitian matrices to all Hermitian matrices:

$$
\boxed{
\|m_B(u)y\|_{\rm op}\le\|y\|_{\rm op},
\qquad
\|m_B(u)y\|_{\rm HS}\le\|y\|_{\rm HS}.}
\tag{8}
$$

Indeed $B_{\xi_u}=(d/N)\sum_j[\xi_j,[\xi_j,\,\cdot\,]]$. Each exponential $e^{-sB_{\xi_u}}$ is a unital trace-preserving completely positive map: the single-commutator-square exponential is the Gaussian average of unitary conjugations, and Trotter products treat the sum. The solution of the boundary-value problem in (5) is the one-dimensional Brownian exit average of chronological products of these maps, with the same boundary matrix $y$ at both endpoints. Every path exits the interval, so the average remains unital and trace preserving. Positivity gives operator-norm contraction, while the matrix Schwarz inequality and trace preservation give Hilbert–Schmidt contraction. This also preserves Hermiticity and tracelessness.

For the full mean tuple $\overline x_u=(m_B(u)y,\xi_u)$, the actual endpoint and projected cap therefore imply

$$
\tau(\overline x_u)\le\frac{\sqrt2M_0}{\sqrt N},
\qquad |\overline x_u|\le\sqrt2R.
\tag{9}
$$

The mean tuple need not lie inside the original joint domain. That domain is retained separately below.

## Complete mean propagator and fluctuation current

Let the full Fock propagator along this actual mean path be

$$
U_0'(u)=-\beta V_0(u)U_0(u),\qquad U_0(0)=I,
\qquad V_0(u)=2\Phi(\overline x_u).
\tag{10}
$$

The component coefficients are the constant Hermitian quadratic fermion operators

$$
J_a=\frac{\partial\,2\Phi(y,\xi)}{\partial y^a},
\qquad
2\Phi(m_By+\zeta,\xi)=V_0+\sum_a\zeta_aJ_a.
\tag{11}
$$

Write the full chronological propagator as $T_\zeta(u)=U_0(u)W_\zeta(u)$. Then

$$
W_\zeta'(u)=-\beta\sum_a\zeta_a(u)J_a^I(u)W_\zeta(u),
\qquad
J_a^I(u)=U_0(u)^{-1}J_aU_0(u).
\tag{12}
$$

No instantaneous Fock state or scalar free energy is inserted in (10)–(12). The matrices $J_a^I$ need not be Hermitian.

The complete current theorem in the companion note gives

$$
\boxed{\left\|\sum_aJ_a^2\right\|\le v_*:=\frac{320}{3}.}
\tag{13}
$$

The same constant bounds both the row and column norm squared. Its proof retains both eight-Majorana color actions, including every Fock sector. The native normalization is part of (11); no color-Casimir truncation is made.

## Explicit interaction-picture bound

The one-particle flow for (10) is complex orthogonal. Its generator has norm at most $L$ in normalized time, where (9) gives the rank-independent choice

$$
L=12\sqrt2\,tM_0.
\tag{14}
$$

Thus both the flow and its inverse have norm at most $e^L$. Its polar decomposition is $Oe^H$, with $O$ real orthogonal, $H^*=H$, $H^T=-H$, and $\|H\|\le L$. These properties follow from complex orthogonality and uniqueness of the positive polar factor; the real orthogonal factor has a unitary implementer on the complete Clifford module.

For completeness, the nonunitary part can also be controlled without a full-Fock condition number. Choose the real cutoff

$$
\chi(r)=
\begin{cases}
1,&|r|\le1,\\
\cos^2\bigl(\pi(|r|-1)/2\bigr),&1<|r|<2,\\
0,&|r|\ge2,
\end{cases}
\qquad
q_L(r)=(e^{2Lr}-1)\chi(r).
\tag{15}
$$

Its exact norms are $\|\chi\|_2^2=11/4$ and $\|\chi'\|_2^2=\pi^2/4$. With Fourier inversion normalized by $1/(2\pi)$, Cauchy–Schwarz and Plancherel give

$$
\frac1{2\pi}\int_{\mathbb R}|\widehat q_L(v)|\,dv
\le\frac1{\sqrt2}
\left(\|q_L\|_2^2+\|q_L'\|_2^2\right)^{1/2}
\le9Le^{4L}.
\tag{16}
$$

The last inequality follows from $|e^{2Lr}-1|\le4Le^{4L}$ on the support and the displayed cutoff norms. On the spectral interval of $\operatorname{ad}_H$, which lies in $[-2L,2L]$,

$$
e^{\operatorname{ad}_H}
=I+\frac1{2\pi}\int_{\mathbb R}\widehat q_L(v)
 e^{iv\operatorname{ad}_H/(2L)}\,dv,
\qquad L>0.
\tag{17}
$$

Each $e^{ivH/(2L)}$ is real orthogonal because $H$ is Hermitian and antisymmetric. Therefore every conjugation in the integral has a unitary Fock implementer and preserves the joint row and column norms of the entire coefficient family. Formula (17) is applied to the one-particle quadratic Lie algebra, not to an arbitrary full-Fock operator. The scalar part of a Fock lift cancels in conjugation.

It follows that the actual interaction-picture coefficients satisfy

$$
\boxed{
\sup_{0\le u\le1}
\max\left\{
\left\|\sum_a(J_a^I(u))^*J_a^I(u)\right\|,
\left\|\sum_aJ_a^I(u)(J_a^I(u))^*\right\|
\right\}
\le v_*\,\mathcal C(L)^2,
\qquad \mathcal C(L)=1+9Le^{4L}.
}
\tag{18}
$$

At $L=0$ use the identity conjugation and $\mathcal C(0)=1$. This bound is independent of rank and of the full Fock dimension. It avoids estimating $\|U_0\|\|U_0^{-1}\|$ on the many-body space.

## Killed chronology retained

Define the exact conditional native indicator and its probability by

$$
K_D[\zeta;\xi,y]
=\mathbf1_{\{(m_B(u)y+\zeta_u,\xi_u)\in D\ \text{for all }u\}},
\qquad p_D[\xi;y]=\mathbb E_{\zeta,B}K_D\in[0,1].
\tag{19}
$$

From (7),

$$
\int_0^1\!\int_0^1
\|\operatorname{Cov}(\zeta_u,\zeta_v)\|\,du\,dv
\le\frac{2t}{d}\int_0^1\!\int_0^1G_0(u,v)\,du\,dv
=\frac{t}{6d}.
\tag{20}
$$

The companion Wick theorem, using the actual row and column bound (18), consequently has the explicit exponent

$$
\kappa_t
=\frac{\beta^2}{2}\,v_*\mathcal C(L)^2\frac{t}{6d}
=\frac{80}{9}\mathcal C(L)^2t^3d.
\tag{21}
$$

It proves $\|\mathbb E W_\zeta\|\le e^{\kappa_t}$ and $\|\mathbb E W_\zeta^*W_\zeta\|\le e^{4\kappa_t}$. In particular, the actual indicator satisfies

$$
\begin{aligned}
(\mathbb E K_DW_\zeta)^*(\mathbb E K_DW_\zeta)
&\le p_D\,\mathbb E(W_\zeta^*W_\zeta),\\
\boxed{\|\mathbb E K_DW_\zeta\|\le p_D^{1/2}e^{2\kappa_t}.}
\end{aligned}
\tag{22}
$$

The first inequality is operator Cauchy–Schwarz: apply scalar Cauchy–Schwarz to $K_DW_\zeta f$ for every fixed vector $f$, then use $K_D^2=K_D\le1$. Thus (22) does not require a sign for the chronological trace and does not replace the truncated Gaussian by an untruncated Wick expectation.

The complete conditional Fock trace therefore obeys

$$
\boxed{
\left|\mathbb E_{\zeta,B}
 K_D\operatorname{Tr}_{\mathcal F}T_\zeta(1)\right|
\le\|U_0(1)\|_1\,p_D^{1/2}e^{2\kappa_t}.}
\tag{23}
$$

Its right side retains the full mean-path chronological propagator and the actual joint boundary probability. Any polar cancellation in its trace is a separate possible gain; it is not assumed here.

## Complete native heat bound

Let $W(y,\xi)\ge0$ be a bounded scalar endpoint weight. The original matrix Feynman–Kac formula, exact Gaussian disintegration (6), and (23) give

$$
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl(W e^{-td\mathscr H_D}\bigr)
\le{}&\left(\frac d{4\pi t}\right)^{9d/2}e^{2\kappa_t}
\int_{D_8}d\xi\;\mathbb E_{\xi,\xi}^{\beta}
\Biggl[\mathbf1_{D_8}[\xi_\cdot]
 e^{-2td\int_0^1U_8(\xi_u)du}\,
\mathcal D_B^{-1/2}\\
&\qquad\times\int_{D_\xi}W(y,\xi)
 e^{-dS_B[y]}\,
 p_D[\xi_\cdot;y]^{1/2}\,
 \|U_0[\xi_\cdot;y](1)\|_1\,dy
\Biggr].
\end{aligned}
}
\tag{24}
$$

Here $\mathbb E_{\xi,\xi}^{\beta}$ is the ordinary retained-coordinate bridge. If that path exits $D_8$, the original joint indicator is zero; the explicit projected killed indicator is therefore legitimate. No other native boundary has been dropped. The endpoint fiber $D_\xi$ is the original one, and the full component mean action is nonnegative.

The full Fock propagator in (24) is not replaced by a product of instantaneous Gibbs factors. When useful, the exact [thermal memory identity](core-thermal-path-entropy.md) supplies

$$
\|U_0(1)\|_1
=\exp\left[\int_0^1 F_\beta(\overline x_u)\,du
-\mathcal E_\beta[2\Phi(\overline x_\cdot)]\right].
\tag{25}
$$

This is the entropy of the actual mean-path propagator in (10). It is not identified with the entropy of the fluctuating original path; the latter fluctuations have the explicitly paid influence (21)–(23). Equation (25) preserves the mean-path transport cost that instantaneous scalarization discards.

## A proved conditional gain on the captured source

The actual component source theorem supplies a domain $D$ with

$$
|\xi|^2>\rho_8^2:=\gamma/2>0,
\qquad
Y^*Y\ge a\gamma/R^2,
\qquad q_D[Yf]\le(e_N+Ch^2/\gamma)\|f\|^2.
\tag{26}
$$

This source entry uses only the original native form and is unchanged by the present heat calculation. In particular it does not rely on the scalarized heat reference.

The exact determinant in (4) has

$$
\begin{gathered}
0\le4t^2G_0^{1/2}\mathcal B G_0^{1/2}
\le\ell_t^+I,\qquad
\ell_t^+=\frac{16a_Nt^2M_0^2}{\pi^2},\\
\frac12\log\mathcal D_B
\ge4t^2d\,\vartheta(\ell_t^+)
\int_0^1u(1-u)|\xi_u|^2du
\ge\frac23\rho_8^2t^2d\,\vartheta(\ell_t^+),\\
\vartheta(s)=\frac{\log(1+s)}s,\qquad\vartheta(0)=1.
\end{gathered}
\tag{27}
$$

The proof uses the exact color trace $\operatorname{Tr}B_\xi=2d|\xi|^2$, the cap $B_\xi\le4a_NM_0^2I$, and scalar $\log(1+s)\ge\vartheta(\ell)s$ on $[0,\ell]$. It includes every color kernel.

Consequently the determinant and the complete killed-influence cost in (24) obey the rank-uniform bound

$$
\boxed{
 e^{2\kappa_t}\mathcal D_B^{-1/2}
\le e^{-d q_t},\qquad
q_t=\frac23\rho_8^2t^2
\vartheta\left(\frac{16t^2M_0^2}{\pi^2}\right)
-\frac{160}{9}\mathcal C(12\sqrt2tM_0)^2t^3.}
\tag{28}
$$

For every fixed captured radius $\rho_8>0$ and cap $M_0<\infty$, $q_t>0$ for all sufficiently small fixed $t>0$, since

$$
q_t=\frac23\rho_8^2t^2+O_{M_0,\rho_8}(t^3).
\tag{29}
$$

This is a proved positive rate for the conditional component integral on the actually captured domain, with all constants and costs displayed. It removes the order-$t^2$ endpoint thermal penalty of the earlier scalar component expansion. Its remaining endpoint action is favorable, while the full mean-path Fock trace and remaining eight-matrix path integral are still present.

If ordinary auxiliary children or relative centers are present, condition on their paths together with $\xi$. Their kinetic factors, quartic interactions, chronological Fock factors, endpoint coordinates and joint boundary indicator remain in (24). The selected component current acts in its original bulk Fock factor, and the auxiliary propagator commutes with it, so (18)–(23) keep their constants. Their complete contribution is not omitted from $\|U_0\|_1$ or from the remaining path integral. Exact parent-to-own scaling is required before using (1).

## Limitation and provenance

The new comparison sees fermion transport through a genuine chronological propagator rather than a positionwise choice of a favorable Fock level. Its component fluctuation cost is extensive of order $t^3$ at small fixed time, and its actual bosonic component gain starts at order $t^2$. This does not by itself bound the entire right side of (24): the remaining chronological trace, scalar quartic action, endpoint measure, auxiliary factors and original source count still require their full estimates. No negative total heat rate or exact point-spectrum exclusion is claimed.

The exact unit entry was reread in full. The new native ingredients are the positive Gaussian disintegration, the completely positive mean-path cap, the Fourier control of the interaction-picture current, and their combination with the companion Wick theorem. All source and domain operations are the stated actual ones. No other research unit, forum, partner material or AGENTS2.md was used. No numerical spectrum or unchanged certificate rerun is a premise.
