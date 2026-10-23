# Free first coefficient limit

The full physical first interaction coefficient has a full-sequence planar limit at every fixed occupation \(0<q\le1/32\). In fact, there is a continuous function \(\mathfrak a_1:[0,1/32]\to\mathbb R\) such that

\[
\boxed{
\lim_{N\to\infty}
\sup_{\tau\ge\log32}
\left|
\frac{a_{1,N}(\tau)}{\tau N^2}
-\mathfrak a_1(e^{-\tau})
\right|=0,
\qquad
\mathfrak a_1(0)=\frac{51}{5}.
}
\tag{1}
\]

An explicit equilibrium-kernel formula for \(\mathfrak a_1\) is derived below. Only an empirical-measure law of large numbers is needed: the exact quartic and gauge-Casimir means reduce to globally bounded smooth kernels.

The [entry](../ENTRY.md) was read in full. The coefficient normalization is that of [free interaction coefficient](free-interaction-coefficient.md). The proof extends [fermion equilibrium limit](fermion-equilibrium-limit.md) using the actual [free angular clustering](free-angular-clustering.md), and then uses [free quartic holonomy mean](free-quartic-holonomy-mean.md) and [free gauge Casimir variance](free-gauge-casimir-variance.md). These deductions have not undergone independent review.

## Free equilibrium family

Put \(q_*=1/32\), and define

\[
D_q(u)=1-2q\cos u+q^2,
\qquad
B_q(u)=9\log D_q(u).
\]

Let \(V_0\) be the extended collision-and-antipodal potential from the zero-occupation equilibrium note:

\[
V_0(u)=
-\log[\sin^2(u/2)\cos^{16}(u/2)]
\quad(0<|u|<\pi),
\]

with value \(+\infty\) at zero and for \(|u|\ge\pi\). Set

\[
V_q=V_0+B_q,
\qquad
I_q(\mu)=\frac12\iint V_q(x-y)\,d\mu(x)d\mu(y)
\tag{2}
\]

on the compact space

\[
\mathcal C=
\left\{\mu\in\mathcal P([-\pi,\pi]):
\int x\,d\mu=0,\quad
\operatorname{diam}(\operatorname{supp}\mu)\le\pi\right\}.
\]

The perturbation \(B_q\) is bounded and continuous, uniformly over the stated \(q\)-interval, so \(I_q\) has the same finite-energy domain as \(I_0\). Each \(I_q\) is lower semicontinuous and attains a finite minimum.

The free clustering calculation proves

\[
V_q''(u)\ge\kappa,
\qquad
\kappa=\frac{420}{121},
\qquad 0<u<\pi,\quad 0\le q\le q_*.
\tag{3}
\]

Increasing quantile interpolation preserves the center, the span bound, and the sign of almost every ordered pair difference. The proof of the zero-occupation displacement inequality therefore gives

\[
I_q(\mu_t)
\le(1-t)I_q(\mu)+tI_q(\nu)
-\frac{\kappa}{2}t(1-t)W_2(\mu,\nu)^2.
\tag{4}
\]

Consequently, there is a unique minimizer \(\mu_q\in\mathcal C\), and

\[
\boxed{
I_q(\nu)-I_q(\mu_q)
\ge\frac{\kappa}{2}W_2(\nu,\mu_q)^2.
}
\tag{5}
\]

Every \(\mu_q\) is nonatomic and even. The first assertion follows from the infinite diagonal energy; the second follows from reflection invariance and uniqueness. At \(q=0\), this is the equilibrium \(\mu_*\) already constructed.

The family is continuous in \(q\). Indeed, with

\[
L_B=\frac{18(1+q_*)}{(1-q_*)^2},
\]

one has

\[
\|B_q-B_r\|_\infty\le L_B|q-r|,
\qquad
|I_q(\nu)-I_r(\nu)|\le\frac{L_B}{2}|q-r|
\tag{6}
\]

for finite-energy \(\nu\). Minimality at \(r\), followed by (5), implies

\[
\boxed{
W_2(\mu_q,\mu_r)^2
\le\frac{2L_B}{\kappa}|q-r|.
}
\tag{7}
\]

## Conditional concentration

The actual free holonomy law is

\[
d\mu_{N,q}(\theta)\propto
\prod_{i<j}
\frac{\sin^2((\theta_i-\theta_j)/2)
\cos^{16}((\theta_i-\theta_j)/2)}
{D_q(\theta_i-\theta_j)^9}\,d\theta.
\]

Condition on the event \(\mathcal G_N\) that the angles fit in an open semicircle, and take their centered ordered lifts in \(\mathcal D_N\). Its density is exactly proportional to \(\exp[-\sum_{i<j}V_q(x_i-x_j)]\).

For fixed \(q\), the conditional empirical-measure large-deviation principle follows directly from the proved \(q=0\) principle. The additional energy is

\[
\sum_{i<j}B_q(x_i-x_j)
=N^2J_q(L_N)-\frac N2B_q(0),
\qquad
J_q(\mu)=\frac12\iint B_q(x-y)\,d\mu(x)d\mu(y).
\tag{8}
\]

The function \(J_q\) is bounded and continuous on the compact space \(\mathcal C\), and the diagonal term in (8) is a scalar that cancels from the normalized law. Applying the upper and lower Laplace bounds with this continuous perturbation yields rate

\[
I_q(\mu)-I_q(\mu_q).
\]

Thus (5) gives, for every fixed \(q\),

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\mathbb P_{N,q}
\left(W_2(L_N,\mu_q)\ge\varepsilon
\mid\mathcal G_N\right)
\le-\frac{\kappa}{2}\varepsilon^2.
\tag{9}
\]

This construction retains the original treatment of the excluded diagonal and both logarithmic barriers; no smooth approximation to those singularities is assumed.

## Uniform occupation convergence

A finite parameter grid upgrades (9) to a uniform statement. The conditional laws on the same chamber obey, for any event \(A\),

\[
\mathbb P_{N,q}(A\mid\mathcal G_N)
\le
e^{L_BN(N-1)|q-r|}
\mathbb P_{N,r}(A\mid\mathcal G_N).
\tag{10}
\]

This follows by bounding the change of each pair potential and the corresponding normalizing constant.

For fixed \(\varepsilon>0\), cover \([0,q_*]\) by finitely many grid points with distance at most

\[
\delta=\frac{\kappa\varepsilon^2}{32L_B}.
\]

Equation (7) moves the minimizer by at most \(\varepsilon/4\) between a parameter and its grid point. At each grid point, (9) bounds the probability of distance at least \(\varepsilon/2\), eventually by \(\exp[-\kappa\varepsilon^2N^2/16]\). There are finitely many grid points, so the threshold in \(N\) can be chosen jointly. The change-of-law cost in (10) is at most \(\exp[\kappa\varepsilon^2N^2/32]\). Therefore, eventually,

\[
\boxed{
\sup_{0\le q\le q_*}
\mathbb P_{N,q}
\left(W_2(L_N,\mu_q)\ge\varepsilon
\mid\mathcal G_N\right)
\le e^{-\kappa\varepsilon^2N^2/32}.
}
\tag{11}
\]

Define \(\widehat\mu_N=L_N\) from the centered lifts on \(\mathcal G_N\), and \(\widehat\mu_N=\delta_0\) otherwise. The actual free clustering theorem bounds \(\mathbb P_{N,q}(\mathcal G_N^c)\) by \(Ce^{-cN}\), uniformly in \(q\). Hence

\[
\sup_{0\le q\le q_*}
\mathbb P_{N,q}
\left(W_2(\widehat\mu_N,\mu_q)\ge\varepsilon\right)
\longrightarrow0.
\tag{12}
\]

All measures lie in the fixed compact space \(\mathcal C\). In particular,

\[
\sup_{0\le q\le q_*}
\mathbb E_{N,q}W_2(\widehat\mu_N,\mu_q)\longrightarrow0.
\tag{13}
\]

The speed-\(N^2\) estimate is conditional; the full-law transfer uses the separate speed-\(N\) exceptional estimate.

## Quartic mean limit

To distinguish it from the boson score below, write the position Poisson kernel as

\[
P_q(u)=\frac{1-q^2}{D_q(u)}.
\]

The exact quartic formula gives, on the clustered event,

\[
\frac{v_{N,q}(U)}{N^2}
=9T_q(\widehat\mu_N)-\frac{9P_q(0)^2}{N^2},
\]

\[
T_q(\mu)=
\int\left[\int P_q(x-y)\,d\mu(y)\right]^2d\mu(x).
\tag{14}
\]

The kernels \(P_q\) and their first derivatives are uniformly bounded. More explicitly, if \(P=\sup_{q,u}|P_q(u)|\) and \(B=\sup_{q,u}|P_q'(u)|\) on \(q\le q_*\), an independent product coupling gives

\[
|T_q(\mu)-T_q(\nu)|\le4PB\,W_2(\mu,\nu).
\]

The exact mean \(v_{N,q}/N^2\) is also globally bounded, including outside \(\mathcal G_N\). Equations (12)–(14) and the exceptional probability therefore prove

\[
\boxed{
\sup_{0\le q\le q_*}
\left|
\frac{\langle V\rangle_{\rho_q}}{N^2}
-\mathcal V(q)
\right|\longrightarrow0,
\qquad
\mathcal V(q)=9T_q(\mu_q).
}
\tag{15}
\]

Here the physical expectation is exactly the holonomy average of \(v_{N,q}\). No second-moment or fluctuation limit is needed.

## Gauge Casimir mean limit

Let \(b=\log\det(1-q\operatorname{Ad}U)^{-9}\) and

\[
c_{\mathrm B}=-\frac{\Delta_Ge^b}{e^b}.
\]

The exact Casimir transfer gives
\(\langle C_{\mathrm F}\rangle_{\rho_q}
=\mathbb E_{\mu_{N,q}}c_{\mathrm B}\).
For completeness, define the smooth scalar score and its collision-canceled kernels:

\[
H_q(u)=-9\log D_q(u),
\qquad
s_q(u)=-\frac{18q\sin u}{D_q(u)},
\qquad
A_q(u)=-\frac{18q(1+\cos u)}{D_q(u)},
\]

\[
\Lambda_q(x,y;z)=
-18q\,
\frac{
(1+q^2)[\cos(x-z)+\cos(y-z)]
-2q[1+\cos(x-y)]
}
{D_q(x-z)D_q(y-z)}.
\tag{16}
\]

The exact decomposition from the Casimir note is

\[
c_{\mathrm B}(\theta)
=\sum_{i<j}c_{2,q}(\theta_i,\theta_j)
+\sum_{i<j<k}c_{3,q}(\theta_i,\theta_j,\theta_k),
\]

\[
c_{2,q}(x,y)
=-2[H_q''(x-y)+A_q(x-y)+s_q(x-y)^2],
\tag{17}
\]

\[
\begin{aligned}
c_{3,q}(x,y,z)={}&
-\Lambda_q(x,y;z)
-\Lambda_q(x,z;y)
-\Lambda_q(y,z;x)\\
&-2[
s_q(x-y)s_q(x-z)
+s_q(y-x)s_q(y-z)
+s_q(z-x)s_q(z-y)].
\end{aligned}
\tag{18}
\]

These are symmetric, common-shift-invariant, globally smooth periodic kernels. The explicit bounds in the Casimir note control each kernel and each first partial derivative by \(Kq\), with \(K=20000\) valid throughout \(q\le1/4\).

The two-angle sum in (17), divided by \(N^3\), is \(O(q/N)\). Since the three-angle kernel is symmetric, replacing its distinct-index sum by the full empirical integral adds another \(O(q/N)\), uniformly in the angles. On \(\mathcal G_N\),

\[
\frac{c_{\mathrm B}(\theta)}{N^3}
=
\frac16\iiint
c_{3,q}(x,y,z)\,
d\widehat\mu_N(x)d\widehat\mu_N(y)d\widehat\mu_N(z)
+O(q/N).
\tag{19}
\]

The factor \(1/6\) converts ordered triples into unordered distinct triples. The repeated-index terms number only \(O(N^2)\).

The normalized insertion \(c_{\mathrm B}/N^3\) is globally bounded by \(Kq\), so the exceptional event is harmless. Applying (13) to the bounded smooth kernel in (19) proves

\[
\boxed{
\sup_{0\le q\le q_*}
\left|
\frac{\langle C_{\mathrm F}\rangle_{\rho_q}}{N^3}
-\mathcal C(q)
\right|\longrightarrow0,
\qquad
\mathcal C(q)=
\frac16\iiint c_{3,q}(x,y,z)\,d\mu_q^{\otimes3}.
}
\tag{20}
\]

In particular, the physical positivity and existing mean bound imply

\[
0\le\mathcal C(q)\le\frac{18q}{(1-q)^2}.
\tag{21}
\]

## Full physical first coefficient

The exact finite-rank identity is

\[
\frac{a_{1,N}(\tau)}{\tau N^2}
=
\frac{96}{5}\left(1-\frac1{N^2}\right)
-\frac45\frac{\langle C_{\mathrm F}\rangle_{\rho_q}}{N^3}
-\frac{\langle V\rangle_{\rho_q}}{N^2},
\qquad q=e^{-\tau}.
\tag{22}
\]

Define

\[
\boxed{
\mathfrak a_1(q)
=\frac{96}{5}
-\frac45\mathcal C(q)
-\mathcal V(q),
\qquad 0\le q\le\frac1{32}.
}
\tag{23}
\]

Equations (15), (20), and (22) prove the uniform convergence (1). Both limiting kernel functionals are continuous in \(q\), by (7) and their joint continuity on the compact parameter and measure spaces. Thus \(\mathfrak a_1\) is continuous.

At \(q=0\), \(P_0=1\) and \(c_{3,0}=0\), so \(\mathcal V(0)=9\), \(\mathcal C(0)=0\), and \(\mathfrak a_1(0)=51/5\). The established finite-rank bounds also pass to the limit:

\[
\boxed{
\frac{51}{5}-\frac{252}{5}\frac{q}{(1-q)^2}
\le\mathfrak a_1(q)
\le\frac{51}{5}+36\frac{q}{(1+q)^2}.
}
\tag{24}
\]

This identifies the full first physical derivative of the interaction pressure at zero coupling for fixed positive occupation in the stated interval. It neither requires a central limit theorem nor establishes convergence of the second coefficient, a uniform nonzero-coupling remainder, or a fixed-mass interacting pressure.
