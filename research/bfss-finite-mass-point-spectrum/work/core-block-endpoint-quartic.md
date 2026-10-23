# Endpoint quartic control of the conditioned spatial block

## Result

The internal quartic residual in the accepted [spatial-block heat comparison](core-spatial-block-chronological-heat.md) supplies a quantitative endpoint estimate. Its combination with the exact Gaussian mean action controls the original removed-block endpoint quartic, with an explicit Gaussian debit and time threshold. The proof uses the common completely positive mean map, the actual aggregate color cap, and the genuine joint killed indicator. The full mean-path Fock propagator remains unchanged.

There is also a precise limitation. At zero removed endpoint, the internal quartic has an exact Gaussian expectation of order $t^2$. Jensen's inequality gives a lower bound on the residual, including its actual survival probability. On admissible capped native channels that probability tends to one at sufficiently small fixed time. Consequently the intrinsic residual suppression after its square root is at most $(8/5)t^3d$ for four removed components. This cannot by itself pay the accepted $(640/9)\mathcal C(L)^2t^3d$ fluctuation envelope in those channels. This comparison concerns that envelope, not a lower bound for the physical heat or a claim that no sharper chronological estimate exists.

These batch-84 derivations are pending independent review. The [induced-action calculation](core-component-induced-action.md) is accepted unchanged. The present argument does not freeze a prior determinant or Gaussian mean. The complementary [chronological envelope floor](core-block-chronological-envelope-floor.md) proves that the existing global block envelope cannot yield a negative rate on its stated canonical capped domain. The endpoint estimate here is a tool for a sharper chronological comparison, not a closure of that envelope. No source capture in a special endpoint set is asserted here.

## Actual conditional object

Let $I$ be the removed set of size $r$ and $J$ the retained set. The main case is $r=4$ and $|J|=5$. Keep the accepted normalization and residual:

$$
\begin{gathered}
d=N^2-1,\qquad a_N=d/N^2,\qquad
U_I(v)=\frac{d}{2N}\sum_{i<j\in I}\|[v_i,v_j]\|_{\rm HS}^2,\\
S=\sum_{i\in I}S_B[y_i],\qquad
\mu_i(u)=m_B(u)y_i,\qquad Y_i=\mu_i+\zeta_i,\\
\operatorname{Cov}(\zeta_i(u),\zeta_j(v))
=\delta_{ij}\frac{2t}{d}G_B(u,v),\qquad
G_B=(-\partial_u^2+4t^2B_{\xi_u})^{-1}_{\rm Dir},\\
\mathcal R_D=\mathbb E\left[\mathbf1_D[Y,\xi]
e^{-4td\int_0^1U_I(Y_u)du}\right].
\end{gathered}
\tag{1}
$$

The endpoint $y$ lies in the original native fiber, and the retained path is fixed throughout the conditional calculation. The original aggregate cap is $\tau(v)^2=\|\sum_i v_i^2\|_{\rm op}$. The common completely positive map and the actual killed event imply, respectively,

$$
\tau(y)\le\frac{M_0}{\sqrt N},\qquad
\tau(\mu_u)\le\frac{M_0}{\sqrt N},\qquad
\mathbf1_D=1\ \Longrightarrow\quad
\tau(Y_u)\le\frac{M_0}{\sqrt N}.
\tag{2}
$$

The mean-path factor in the accepted heat bound is still the complete chronological $U_0$ solving $U_0'=-td\,2\Phi(\mu,\xi)U_0$. Nothing below identifies it with an instantaneous trace or removes its dependence on the endpoint and retained path.

## Commutator control under the common cap

For any two Hermitian tuples $A,B$ of the same length, the commutator vector has the Lipschitz estimate

$$
\boxed{
\left|\sqrt{U_I(A)}-\sqrt{U_I(B)}\right|
\le\sqrt{\frac dN}\,[\tau(A)+\tau(B)]\,|A-B|.}
\tag{3}
$$

To prove it, put $e=A-B$ and write $[A_i,A_j]-[B_i,B_j]=[e_i,A_j]+[B_i,e_j]$. On the ordered index set, the two arrays have norms at most $2\tau(A)|e|$ and $2\tau(B)|e|$. This follows from $\sum_j\operatorname{ad}_{A_j}^2\le4\tau(A)^2I$ on the color Hilbert space. Passing from ordered pairs to $i<j$ divides the squared norm by two, and the normalization of $U_I$ gives (3). It uses no commutativity among components or preservation of commutators by the mean map.

Put $Q=\int_0^1U_I(\mu_u)du$. The mean has the same endpoint $y$ at both ends, so the Dirichlet Poincare inequality and its exact action give

$$
\int_0^1|\mu_u-y|^2du
\le\frac1{\pi^2}\int_0^1|\mu_u'|^2du
\le\frac{4t}{\pi^2}S.
\tag{4}
$$

Apply (3) with $A=y$, $B=\mu_u$, then use the triangle inequality in $L^2(0,1)$. For every $\lambda>0$,

$$
\boxed{
\begin{gathered}
\sqrt{U_I(y)}
\le\sqrt Q+\frac4\pi\sqrt{a_Nt}\,M_0\sqrt S,\\
S+\lambda Q
\ge\frac{\lambda U_I(y)}{1+16\lambda a_NtM_0^2/\pi^2}.
\end{gathered}}
\tag{5}
$$

The second inequality is weighted Cauchy–Schwarz applied to the first. It combines the endpoint variation cost with the internal quartic along the actual, possibly noncommuting, completely positive mean. No lower bound on $Q$ alone in terms of $U_I(y)$ is needed.

## Controlled Gaussian debit for the actual residual

Fix $0<\varepsilon<1$. On the actual killed event, (2)–(3) and the scalar inequality $(a+b)^2\le a^2/(1-\varepsilon)+b^2/\varepsilon$ imply

$$
U_I(Y_u)\ge
(1-\varepsilon)U_I(\mu_u)
-\frac{4a_NM_0^2(1-\varepsilon)}{\varepsilon}|\zeta_u|^2.
\tag{6}
$$

The indicator can therefore be kept until this inequality is applied, after which it can be bounded by one in the resulting nonnegative Gaussian moment:

$$
\mathcal R_D
\le e^{-4td(1-\varepsilon)Q}
\mathbb E\exp\left[\lambda_\varepsilon\int_0^1|\zeta_u|^2du\right],
\qquad
\lambda_\varepsilon=\frac{16td\,a_NM_0^2(1-\varepsilon)}{\varepsilon}.
\tag{7}
$$

This is a stated domain relaxation after use of the actual cap, not deletion of an indicator from a signed chronological trace. The covariance order $0\le G_B\le G_0$ gives the exact free-bridge moment bound

$$
\boxed{
\begin{gathered}
\omega_\varepsilon
=8tM_0\sqrt{\frac{a_N(1-\varepsilon)}{\varepsilon}}<\pi,\\
\mathbb E\exp\left[\lambda_\varepsilon\int_0^1|\zeta_u|^2du\right]
\le\left(\frac{\omega_\varepsilon}{\sin\omega_\varepsilon}\right)^{rd/2}.
\end{gathered}}
\tag{8}
$$

Indeed the Gaussian moment is the inverse square root of $\det(I-2\lambda_\varepsilon\operatorname{Cov}\zeta)$. The free covariance eigenvalues are $(2t/d)(\pi n)^{-2}$ with multiplicity $rd$. Eigenvalue monotonicity and the product for $\sin\omega/\omega$ prove (8). The threshold ensures every factor is positive; it is an explicit restriction of this estimate, not a restriction of the exact conditional Gaussian itself.

Combining (5), (7) and (8) proves the endpoint theorem

$$
\boxed{
e^{-dS}\mathcal R_D^{1/2}
\le\exp\left[d\Delta_{r,\varepsilon}(t)
-d c_{\varepsilon}(t)U_I(y)\right],
\quad
\begin{aligned}
c_{\varepsilon}(t)
&=\frac{2t(1-\varepsilon)}{1+32a_N(1-\varepsilon)t^2M_0^2/\pi^2},\\
\Delta_{r,\varepsilon}(t)
&=\frac r4\log\frac{\omega_\varepsilon}{\sin\omega_\varepsilon}.
\end{aligned}}
\tag{9}
$$

For fixed $\varepsilon$ and $M_0$,

$$
\begin{gathered}
c_\varepsilon(t)=2(1-\varepsilon)t+O(t^3),\qquad
\Delta_{r,\varepsilon}(t)
=\frac{8r}{3}\frac{a_NM_0^2(1-\varepsilon)}{\varepsilon}t^2+O(t^4),\\
\Delta_{r,\varepsilon}(t)
\le\frac{8r}{3}
\frac{a_NM_0^2t^2(1-\varepsilon)}
{\varepsilon\left[1-\omega_\varepsilon^2/\pi^2\right]}.
\end{gathered}
\tag{10}
$$

The last inequality follows by applying $-\log(1-s)\le s/(1-s_{\max})$ to the free covariance eigenvalues. Equation (9) can be inserted directly into the endpoint integral of the accepted block heat bound. It retains the original endpoint fiber and its weight, every retained-path factor, and the single complete factor $\|U_0[\xi;y](1)\|_1$. Its positive debit must be included in any resulting total rate. The endpoint quartic can vanish, so this theorem alone does not provide a common coercive gain on every captured channel.

## Exact Gaussian expectation of the internal quartic

The fluctuation residual also admits a quantitative lower comparison. Write $C_u=(2t/d)G_B(u,u)$ for the single-component color covariance. At each time, independence of the removed components and centering give

$$
\begin{aligned}
\mathbb E\|[Y_i,Y_j]\|_{\rm HS}^2
={}&\|[\mu_i,\mu_j]\|_{\rm HS}^2
+\operatorname{Tr}(C_u\operatorname{ad}_{\mu_i}^2)
+\operatorname{Tr}(C_u\operatorname{ad}_{\mu_j}^2)\\
&+\mathbb E\|[\zeta_i,\zeta_j]\|_{\rm HS}^2,
\qquad i\ne j.
\end{aligned}
\tag{11}
$$

All mixed terms vanish by independence and odd Gaussian moments. For trace-orthonormal color generators, $\operatorname{Tr}\operatorname{ad}_v^2=2N|v|^2$, and the squared norm of the color bracket tensor is $2Nd$. The original cap gives $B_\xi\le bI$, where $b=4a_NM_0^2$. Define

$$
\begin{gathered}
g_0(u)=u(1-u),\qquad
g_b(u)=\frac{\sinh(\nu u)\sinh(\nu(1-u))}{\nu\sinh\nu},
\qquad \nu=2t\sqrt b,\\
\frac{2t}{d}g_b(u)I\le C_u\le\frac{2t}{d}g_0(u)I.
\end{gathered}
\tag{12}
$$

The diagonal order follows from $(-\partial_u^2+4t^2b)^{-1}I\le G_B\le G_0I$, using approximation to time evaluation. For the last term in (11), the positive tensor order of $C_u\otimes C_u$ gives the corresponding bounds. Hence

$$
\boxed{
\begin{aligned}
U_I(\mu_u)+2t(r-1)g_b(u)|\mu_u|^2
+2r(r-1)t^2g_b(u)^2
&\le\mathbb E U_I(Y_u)\\
&\le U_I(\mu_u)+2t(r-1)g_0(u)|\mu_u|^2
+2r(r-1)t^2g_0(u)^2.
\end{aligned}}
\tag{13}
$$

These estimates keep the actual mean rather than assuming that a completely positive map preserves its commutators. In particular, when the removed endpoint is zero, the exact mean is zero, and

$$
\boxed{
\mathbb E\int_0^1U_I(\zeta_u)du
\le\frac{r(r-1)}{15}t^2,
\qquad
r=4:\quad \mathbb E\int_0^1U_I(\zeta_u)du\le\frac45t^2.}
\tag{14}
$$

Here $\int_0^1u^2(1-u)^2du=1/30$. This bound holds for every retained path under its stated cap and every native time; the upper covariance comparison does not require a positive color gap.

## Jensen floor with genuine survival

Keep the actual conditional survival probability $p_D=\mathbb E\mathbf1_D\in(0,1]$. Conditional Jensen and then (14) give, at zero removed endpoint,

$$
\boxed{
\begin{aligned}
\mathcal R_D^{1/2}
&\ge\sqrt{p_D}\,
\exp\left[-\frac{2td}{p_D}
\mathbb E\left(\mathbf1_D\int_0^1U_I(\zeta_u)du\right)\right]\\
&\ge\sqrt{p_D}\,
\exp\left[-\frac{2r(r-1)}{15p_D}t^3d\right].
\end{aligned}}
\tag{15}
$$

The first inequality is Jensen under the actual law conditioned on survival. The second uses positivity to bound its unnormalized first moment by the complete Gaussian first moment. No domain probability is declared free. If $p_D=0$, the residual is zero and (15) is simply not invoked.

For completeness, actual bounded channels can have $p_D\to1$ in the increasing-rank limit. Fix a family of retained tuples $\xi_0$, constant in time and with rank-independent strict margins, satisfying

$$
\rho<|\xi_0|=c<R,\qquad
N\tau(\xi_0)^2=M_\xi^2<M_0^2.
\tag{16}
$$

The family may be noncommuting. Such families also exist with only one retained component: a trace-zero, Hilbert–Schmidt normalized diagonal $H_N$ can be chosen with $\|H_N\|_{\rm op}\le\sqrt{2/N}$, and $\xi_0=(cH_N,0,\ldots,0)$ then has $M_\xi\le\sqrt2c$. Take the native domain to be the original geometric capped ball, followed by the accepted radial and channel cuts. For a channel of retained size $k=9-r$ and selector parameter $0<\alpha<1$, choose fixed margins $A,B>0$ satisfying

$$
A^2<\min\left\{R^2-c^2,\frac{9-\alpha k}{\alpha k}c^2\right\},
\qquad B^2<M_0^2-M_\xi^2.
\tag{17}
$$

Then $\sup_u|\zeta_u|<A$ and $\sup_u\tau(\zeta_u)<B/\sqrt N$ imply survival in this actual channel: they enforce the original radius, color cap and retained-share inequality, while $c>\rho$ enforces the radial cut. This is an admissible domain example, not a claim that an arbitrary given source domain has these margins or that the source is captured near this endpoint.

Here is an explicit survival bound. Put $\gamma_0=2^{1/4}-1$. Covariance order gives $\mathbb E|Z_u-Z_v|^2\le(2t/d)|u-v|$ for every scalar unit color functional of a component, and also for every unit functional of the stacked tuple. Dyadic Gaussian tails and finite sphere nets therefore give

$$
\boxed{
\begin{aligned}
p_D\ge p_N:=1
&-64\exp\left[rd\log5-\frac{\gamma_0^2dA^2}{16t}\right]\\
&-64r\exp\left[2N\log9-\frac{\gamma_0^2dB^2}{16rNt}\right].
\end{aligned}}
\tag{18}
$$

To see the constants, for a centered continuous scalar Gaussian path with increment variance at most $\sigma^2|u-v|$ and zero initial value, allocate the thresholds $u\gamma_0 2^{-n/4}$ to its dyadic increments. Their sum is $u$. A union bound over at most $2^n$ increments at level $n$ yields $\mathbb P(\sup|Z|>u)\le64\exp[-\gamma_0^2u^2/(2\sigma^2)]$. Use a $1/2$-net of the real stacked sphere, of cardinality at most $5^{rd}$, for the Hilbert–Schmidt radius. For each removed Hermitian matrix use a $1/4$-net of the complex unit sphere, of cardinality at most $9^{2N}$, and $\|A\|_{\rm op}\le2\max_{v\text{ in net}}|v^*Av|$. The implication $\tau(\zeta)\le\sqrt r\max_i\|\zeta_i\|_{\rm op}$ gives the second line of (18). The coefficient vector of $v^*\zeta_i v$ has Hilbert–Schmidt norm at most one, so the same scalar increment estimate applies.

For example, both exponents are uniformly negative if

$$
0<t\le\min\left\{
\frac{\gamma_0^2A^2}{32r\log5},
\frac{3\gamma_0^2B^2}{256r\log9}
\right\}.
\tag{19}
$$

Using $a_N\ge3/4$, these choices give $p_N\ge1-64\cdot5^{-rd}-64r\cdot9^{-2N}$, and in particular $p_N\to1$. Formula (15) is increasing as a function of its probability argument, so $p_N$ may replace $p_D$ whenever $p_N>0$.

For four removed components this proves the rate limitation

$$
\boxed{
\limsup_{N\to\infty}
\left[-\frac1d\log\mathcal R_D^{1/2}\right]
\le\frac85t^3.}
\tag{20}
$$

The conditional endpoint action is exactly zero in this example. Its full mean propagator is $U_0(1)=\exp[-td\,2\Phi(0,\xi_0)]$ on the original Fock module; it remains in the complete heat integrand. The retained action, Green determinant and endpoint measure also remain. Equation (20) rules out a uniform order-$t^2d$ intrinsic residual gain throughout these small-time admissible channels. It does not give a lower bound on the original signed chronological integrand or on the physical heat, and it does not establish that the source has mass in the example.

## Scope and provenance

The endpoint theorem (9) is a controlled replacement of the mean action and internal quartic residual by an endpoint quartic, with an explicit loss. It can be used where that quartic is useful, while keeping the single full-Fock chronological factor. The survival theorem and Jensen floor show why that endpoint coercivity has no positive uniform substitute when the removed endpoint is zero. The full coupled heat remainder and the increasing-rank finite-mass point-spectrum question remain unresolved.

The exact own-unit entry was reread in full. Only the accepted block and component constructions were used; their unchanged derivations were not reaudited. The estimates here are analytic and use no forum, partner material, other research unit, AGENTS2.md, numerical spectrum or external premise. No old file, metadata or commit was changed.
