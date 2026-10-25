# Physical heat time and the compressed scalar phase

## Result and scope

The strong determinant parameter of the preceding batch is coupled to the actual heat time and oscillator radius. At ordinary bounded-radius heat times, the entire variational polar determinant certificate is clipped at one, even when it retains the complete thermal mixedness. This is a limitation of that certificate; the entropy-free Ward estimate can remain nontrivial.

A proper lower color cut behaves differently. It forces a positive minimum bosonic degree in the physical coherent diagonal. At $\ell=2\omega t$, its Poisson factor supplies a cost linear in $t$, even though the displacement parameter tends to zero. This note derives a finite-rank compressed heat upper bound retaining that factor, then optimizes its full scalar phase over both $t$ and $\omega$.

The resulting scalar certificate cannot close the actual one-sided surviving well: its leading pressure is greater than $1.59$ per $d=N^2-1$, even if its entire fermion rank entropy is set to zero. This statement concerns the displayed upper certificate, not a lower bound for the compressed comparison or physical heat. It uses the already realized well after small low-color deletion. Survival through the later upper-color cut, sharper thermal correlations and the complete source capacity remain separate questions. These batch-95 derivations await independent review.

## The physical parameters are coupled

At native time $\beta=td$, use the scalar oscillator of frequency $\omega>0$ and write

$$
\begin{gathered}
h=d^{-1},\qquad \ell=2\omega t,\qquad
q_{\mathrm h}=\frac{\ell d}{4t\sinh\ell},\\
a_{\mathrm h}=\frac{q_{\mathrm h}}{3N^2},\qquad
R_\omega^2=\frac{9t}{\ell\tanh(\ell/2)},\\
a_{\mathrm h}R_\omega^2
=\frac{3d}{8N^2\sinh^2(\ell/2)}.
\end{gathered}
\tag{1}
$$

Here $R_\omega$ is the mean radius of the normalized ordinary oscillator diagonal. It is not the support radius of a source. These are the parameters appearing in the [adaptive integrated determinant](core-adaptive-block-inertia.md#the-physical-heat-interface).

For a fixed native cap $\tau(y)\le M/\sqrt N$, the Gaussian version of that theorem requires

$$
B=16C_{\mathrm{flag}}\frac{M^5}{R_\omega^9}\epsilon^2<1,
\qquad
0<\epsilon\le M^2/4,
\qquad
C_{\mathrm{flag}}=64\pi(9/8)^9e^{9/2}.
\tag{2}
$$

At fixed $\ell>0$ and $t\downarrow0$, $R_\omega^2$ is proportional to $t$ and $a_{\mathrm h}$ is proportional to $t^{-1}$. Nevertheless (2) forces

$$
\epsilon=O(t^{9/4}),
\qquad
a_{\mathrm h}\epsilon=O(t^{5/4}).
\tag{3}
$$

The stiff-block rate in the preceding theorem is at most $p\,a_{\mathrm h}\epsilon$. It therefore tends to zero in this application, despite $a_{\mathrm h}\to\infty$. The fixed-radius large-parameter conclusion of that theorem cannot be inserted with $R_\omega$ held artificially constant.

At fixed $\omega>0$ and $t\to\infty$, the opposite behavior is

$$
a_{\mathrm h}
=\frac{\omega d}{6N^2\sinh(2\omega t)}
\sim\frac{\omega d}{3N^2}e^{-2\omega t},
\qquad
R_\omega^2\longrightarrow\frac9{2\omega}.
\tag{4}
$$

Again $a_{\mathrm h}\epsilon\to0$ under the cap constraint. These statements concern the normalized-Gaussian implementation of the integrated theorem. One can instead use a fixed ball and the maximum Gaussian density, but then the ordinary heat normalization and the harmonic compensation on that ball must both be paid. The compressed calculation below does exactly that.

## A uniform clipping region for the complete polar family

Let $\Lambda_y$ be the original full inertia and $M_y$ the actual thermal mixedness matrix. The [full-inertia comparison](core-full-inertia-determinant.md#the-actual-thermal-commutator-matrix) uses

$$
\begin{gathered}
T_C=\frac1N\left(q_{\mathrm h}\Lambda_y+\frac12\mathfrak L(C)\right),
\qquad 0\preceq C\preceq M_y/8,\qquad M_y\preceq16I,\\
T_C I_N=0,\qquad
\operatorname{Tr}T_C
=2q_{\mathrm h}|y|^2+\operatorname{Tr}C
\le d\mu,\\
\mu=2+\frac{\ell R^2}{2t\sinh\ell}
\qquad\text{when }|y|\le R.
\end{gathered}
\tag{5}
$$

The trace is over the complete real Hermitian color space. The identity is a zero mode, leaving at most $d$ nonzero directions. The trace identity follows from $\operatorname{Tr}\Lambda_y=2N|y|^2$ and $\operatorname{Tr}\mathfrak L(C)=2N\operatorname{Tr}C$. It includes every allowed thermal clipping, with its actual orientation.

The complete polar expression is

$$
\begin{gathered}
\Pi_N=
C_N(a)\,
\frac{\det(I+\tau T_C/a)^{1/2}}
{\det(I+T_C/a_1)},\\
0<\rho<1,\qquad \varepsilon>0,\qquad
a\ge24/\rho^2,\qquad
a_1=(1+\varepsilon)(1+\rho),\qquad
\tau=[4\varepsilon(1-\rho^2)]^{-1},\\
C_N(a)=
2e^{N^2}a^{N^2/2}
2^{N(N-1)/2}\pi^{-N/2}N^{-N^2/2}
\prod_{j=1}^N\Gamma(j).
\end{gathered}
\tag{6}
$$

This is the full numerator and denominator, before taking its minimum with one. Put $k_N=C_N(24)^{1/d}$ and $\nu_N=N^2/d>1$. The numerator is at least one. Jensen applied to the denominator, the lower bound for $a$ and $a_1\ge1+\rho$ imply

$$
\Pi_N^{1/d}
\ge
\frac{k_N\rho^{-\nu_N}}
{1+\mu/(1+\rho)}.
\tag{7}
$$

If $\mu\le2(k_N-1)$, then $k_N\rho^{-\nu_N}\ge k_N/\rho \ge1+2(k_N-1)/(1+\rho)$. The second inequality, after multiplication by $\rho(1+\rho)$, has nonnegative difference $(1-\rho)(k_N+\rho)$. Consequently

$$
\boxed{
\mu\le\mu_{\mathrm{all},N}
:=
2\bigl[C_N(24)^{1/d}-1\bigr]
\quad\Longrightarrow\quad
\inf_{C,\rho,\varepsilon,a}\min\{1,\Pi_N\}=1.
}
\tag{8}
$$

Thus no choice within the complete variational family provides a saving in this region. The proof bounds the whole ratio from below; it does not replace it by the simpler inverse square root determinant.

The known dimension constant gives

$$
\begin{gathered}
\mu_{\mathrm{all},N}\longrightarrow
\mu_{\mathrm{all}}
=2\bigl(e^{1/4}\sqrt{48}-1\bigr)
\approx15.7919780793,\\
\frac t{R^2}>
\frac1{2(\mu_{\mathrm{all}}-2)}
\approx0.03625295785
\quad\Longrightarrow\quad
\text{(8) holds for every }\ell\ge0
\text{ at sufficiently large }N.
\end{gathered}
\tag{9}
$$

The strict inequality is the rank-independent version; (8) is the exact finite-rank condition, including varying parameters. In particular the whole family is trivial along $\ell$ comparable to $t$ at large $t$ on a fixed support ball.

For the explicit parameter choice $a=96$, $a_1=3$, $\tau=1/3$, retain the numerator through $f(x)=\log(1+x/3)-\frac12\log(1+x/288)$. This function is increasing and strictly concave. Thus $\Pi_{96}\ge C_N(96)e^{-df(\mu)}$. Writing $Q_N=C_N(96)^{2/d}$, the exact trace threshold is

$$
\boxed{
\mu\le\mu_{96,N}:=
\frac{
Q_N/32-6+
\sqrt{(Q_N/32-6)^2+36(Q_N-1)}
}{2}
\quad\Longrightarrow\quad
\Pi_{96}\ge1.
}
\tag{10}
$$

Its limit is approximately $55.2732480128$. The root solves $(1+\mu/3)^2=Q_N(1+\mu/288)$. This sharper threshold concerns the explicit choice only, whereas (8) covers all polar parameters.

There is no assertion that the true gauge integral is one. For the same $T_C$, the [Ward estimate](core-orbit-ward-character.md) is

$$
\mathcal G_C
\le
\exp\left[
-\frac{\operatorname{Tr}T_C}{2\|T_C\|}
\log(1+2\|T_C\|)
\right]
\quad(T_C\ne0).
\tag{11}
$$

At the actual point $y=0$, the full mixedness gives $T_C=2P_{I^\perp}$, so (11) is $5^{-d/2}$ while the polar family returns one. The clipping theorem is a certificate limitation, not a loss of all physical gauge suppression.

## A proper color cut retains a chronological cost

Let $P_N$ be a nonzero constant full-color Casimir projection supported in $C_G\ge cNd$, with $c>0$. It may also impose an upper color cut. Its rank is denoted $D_N$. The [physical coherent diagonal](core-correlated-gauge-heat.md) has the positive expansion

$$
\begin{gathered}
\frac{A(y)}{k_{\mathrm{diag}}(y)}
=e^{-s_y}\sum_{j\ge0}\frac{s_y^j}{j!}\mathsf T_j(y),
\qquad s_y=\frac{\omega d|y|^2}{\sinh(2\omega t)},\\
0\preceq\mathsf T_j\preceq I,\qquad
\nu_\lambda\ge\frac{c_\lambda}{18(N-1)},\qquad
\log\dim V_\lambda\ge
\kappa\,\frac{c_\lambda}{N-1},
\qquad \kappa=\frac{\log17}{144}.
\end{gathered}
\tag{12}
$$

Here $\nu_\lambda$ is the minimum matching bosonic degree for the actual Fock color type. The coherent isotypic factor also contains $(\dim V_\lambda)^{-1}$. Therefore, with

$$
m_N=\left\lceil\frac{cNd}{18(N-1)}\right\rceil,
\qquad
\delta_N=\kappa\,\frac{cN}{N-1},
\qquad
\mathcal Q_m(s)=\Pr\{\operatorname{Pois}(s)\ge m\},
\tag{13}
$$

one has the genuine positive-operator inequality

$$
0\preceq P_NA(y)P_N
\preceq
k_{\mathrm{diag}}(y)e^{-d\delta_N}
\mathcal Q_{m_N}(s_y)P_N.
\tag{14}
$$

This is valid before taking the trace against $e^{-2tdP_N\Phi(y)P_N}$. The compressed field is not called Gaussian. The ordinary stabilizer support or additional color information may improve (14), but is not required here.

Let $\Omega_N$ be a bounded gauge-invariant open domain and suppose its actual compressed field satisfies

$$
|y|\le R,\qquad U(y)\ge u_0,\qquad
-\lambda_{\min}\bigl(P_N\Phi(y)P_N|_{\operatorname{Ran}P_N}\bigr)
\le g
\quad(y\in\Omega_N).
\tag{15}
$$

The original physical Dirichlet form is restricted to $P_N$. The proper compressed Golden--Thompson comparison, (14), and the monotonicity of the Poisson tail give the finite-rank heat bound

$$
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathrm{phys},P_N}e^{-tdD_{\Omega_N,P_N}}
\le\mathcal B_N(t,\omega;c,R,u_0,g)
:={}&D_Ne^{-d\delta_N}
\left(\frac{\omega d}{2\pi\sinh(2\omega t)}\right)^{9d/2}
\operatorname{Vol}B_{9d}(R)\\
&\times
\exp\left\{2td(g-u_0)
+d\omega[\omega t-\tanh(\omega t)]R^2\right\}\\
&\times
\mathcal Q_{m_N}\left(
\frac{\omega dR^2}{\sinh(2\omega t)}
\right).
\end{aligned}
}
\tag{16}
$$

The radial coefficient is nonnegative because $\omega t\ge\tanh(\omega t)$. Thus bounding the radial factors by their values at $R$ and enlarging the spatial integration to the whole ball is legitimate. Equation (16) includes the full ball volume and ordinary heat normalization. An actual matrix cap can further restrict this volume; the present scalar certificate does not credit that extra restriction. It also uses the actual compressed norm bound $g$, rather than enlarging its exponential to an uncompressed Gaussian trace.

## The complete leading scalar phase

Suppose $\log D_N/d\to\sigma\ge0$. If the limit does not exist, apply the following formulas on any subsequence where it does; the rank lies between $1$ and $2^{8d}$. Introduce

$$
\begin{gathered}
\xi=c/18,\qquad k_0=9/2,\qquad k=k_0+\xi,\\
u=\omega t,\qquad v=\omega R^2,\qquad
\mathcal A=2(g-u_0)R^2,\qquad
z=\frac{v}{\sinh(2u)}.
\end{gathered}
\tag{17}
$$

Here $\mathcal A$ is a scalar parameter, distinct from the physical diagonal $A(y)$. For fixed $t,\omega,c,R,u_0,g$ with $\mathcal A>0$, Stirling's formula and the elementary Poisson large-deviation formula give the exact leading pressure of the certificate (16):

$$
\boxed{
\begin{aligned}
\lim_{N\to\infty}\frac1d\log\mathcal B_N
={}&\sigma-\kappa c
+k_0\log\frac{ev}{9\sinh(2u)}
+\frac{\mathcal A u}{v}
+v[u-\tanh u]
+\mathfrak q_\xi(z),\\
\mathfrak q_\xi(z)
={}&
\begin{cases}
0,&z\ge\xi,\\
-z+\xi+\xi\log(z/\xi),&0<z<\xi.
\end{cases}
\end{aligned}
}
\tag{18}
$$

For the second branch, Chernoff gives the upper exponent and the single Poisson term of degree $m_N$ gives the matching lower exponent. At $z\ge\xi$, a term of degree near $dz$ and the bound by one give exponent zero. This proves the stated limit without assuming a Gaussian compressed fermion state.

The phrase “pressure of the certificate” is essential: (18) evaluates the explicit upper-bound expression $\mathcal B_N$, not the actual heat trace or the less simplified spatial comparison.

For $z<\xi$, write its expression before the term $-z$ as

$$
\begin{gathered}
\mathcal F_{\mathcal A,\xi}(u,v)
=
\sigma-\kappa c+k-k_0\log9-\xi\log\xi\\
\hspace{25mm}
+k\log\frac{v}{\sinh(2u)}
+\frac{\mathcal A u}{v}
+v(u-\tanh u).
\end{gathered}
\tag{19}
$$

The convention $\xi\log\xi=0$ at zero is used. The full Poisson cost is retained in (18): on its lower branch, the pressure is $\mathcal F_{\mathcal A,\xi}-z$, with $0<z<\xi$. On its upper branch it is $\mathcal F_{\mathcal A,0}-\kappa c$, where $\mathcal F_{\mathcal A,0}$ has no color-dimension debit.

## Exact optimization over heat time and reference frequency

For $\mathcal A>k^2$, the global infimum of (19) is attained at

$$
v=\sqrt{\mathcal A},
\qquad
\tanh u=\frac{k}{\sqrt{\mathcal A}}.
\tag{20}
$$

Its value is

$$
\boxed{
\begin{aligned}
\mathfrak m_{\mathcal A}(\xi)
:={}&\inf_{u,v>0}\mathcal F_{\mathcal A,\xi}(u,v)\\
={}&
\sigma-\kappa c-k_0\log9-\xi\log\xi
+k\log\frac{\mathcal A-k^2}{2k}
+2\sqrt{\mathcal A}\,
\operatorname{artanh}\frac{k}{\sqrt{\mathcal A}}.
\end{aligned}
}
\tag{21}
$$

At $\mathcal A=k^2$, the infimum is attained as a limit $u\to\infty$, $v=k$, and the continuous value is

$$
\mathfrak m_{k^2}(\xi)
=\sigma-\kappa c-k_0\log9-\xi\log\xi+k\log(2k).
\tag{22}
$$

If $0<\mathcal A<k^2$, the infimum is $-\infty$.

Here is a direct global proof. For fixed $u>0$, the derivative in $v$ vanishes at the unique positive solution $v(u-\tanh u)+k-\mathcal A u/v=0$. At a joint stationary point, the derivative in $u$ is $-2k\coth(2u)+\mathcal A/v+v\tanh^2u=0$. Put $w=\tanh u$. Substitution of the first equation into the second gives

$$
\left(\frac{\mathcal A}{v}-v\right)
\left[u\frac{1+w^2}{w}-1\right]=0.
\tag{23}
$$

The second bracket is positive because $u>w>0$. Hence $v=\sqrt{\mathcal A}$ and then $w=k/\sqrt{\mathcal A}$, proving uniqueness. Along the minimizing $v$ for fixed $u$, the expression diverges at $u\to\infty$ when $\sqrt{\mathcal A}>k$. At $u\downarrow0$, it has a finite boundary value followed by the strictly negative correction $-(2/3)ku^2+O(u^4)$. Thus its global minimum is interior and is the unique point (20). Substitution gives (21). The critical case follows by continuity from $\mathcal A>k^2$, with the matching limiting sequence $v=k,u\to\infty$. For $\mathcal A<k^2$, the sequence $v=\sqrt{\mathcal A}$ and $u\to\infty$ has slope $2(\sqrt{\mathcal A}-k)<0$.

This optimizes the entire scalar expression, including spatial normalization and oscillator compensation, not only its linear large-$t$ term.

## The well and the color threshold

First use the optimistic scalar well data $R^2=3$, $u_0=4$, $g=8$, so $\mathcal A=24$. Define

$$
\xi_*=\sqrt{24}-\frac92,\qquad
c_*=18\xi_*=36\sqrt6-81.
\tag{24}
$$

The critical condition $\mathcal A=k^2$ is exactly $c=c_*$. This is the same threshold as the [physical upper color barrier](core-physical-color-heat.md), obtained there from the actual kinetic/charge inequality. It is not a new reason to retain colors above that barrier.

There is a uniform positive floor for the whole scalar certificate, not just a positive large-time slope. For fixed $\mathcal A$, the function $\mathcal F_{\mathcal A,\xi}(u,v)-\xi$ is concave in $\xi$: its only nonlinear dependence at fixed $u,v$ is $-\xi\log\xi$. Its infimum over $u,v$ is also concave. Therefore the minimum over $0\le\xi\le\xi_*$ occurs at an endpoint. Applying this to the lower Poisson branch in (18), and using the upper branch separately, gives

$$
\boxed{
\inf_{\substack{t,\omega>0\\0\le c\le c_*}}
\lim_{N\to\infty}
\frac{\log\mathcal B_N-\log D_N}{d}
\ge \Delta_{\mathrm{well}},
\qquad
\Delta_{\mathrm{well}}>1.11.
}
\tag{25}
$$

The exact constant on the right can be taken as

$$
\begin{gathered}
\Delta_{\mathrm{well}}=
\min\left\{
E_0-\kappa c_*,
\ E_*-\xi_*
\right\},\\
E_0=
\frac92\log\frac5{108}
+4\sqrt6\operatorname{artanh}\frac9{4\sqrt6}
\approx1.6509431639,\\
E_*=
-\kappa c_*-\frac92\log9-\xi_*\log\xi_*
+\sqrt{24}\log(2\sqrt{24})
\approx1.5181146455.
\end{gathered}
\tag{26}
$$

The smaller endpoint is $E_*-\xi_*\approx1.1191351599$. The full Fock rank would add $8\log2$; no such addition was needed for (25).

Equation (25) concerns extrema satisfying the displayed optimistic data. If a scalar bound containing the corresponding uncompressed well has larger $R$ or $g$, or smaller $u_0$, then $\mathcal A\ge24$ and the same lower floor for its certificate follows by monotonicity in $\mathcal A$. A proper color compression can reduce its actual $g$, so that premise must be checked for the actual retained space.

## A realized obstruction after the small low-color deletion

For the one-sided deletion, that check is already available. The actual [surviving well](core-surviving-joint-well.md#moments-of-the-surviving-vector) has, for its stated small fixed cuts,

$$
\begin{gathered}
r_N^2\to3,\qquad U(y_N)\to4,\qquad
P_N=\mathbf1_{\{C_G>cNd\}},\\
0<c<
\min\left\{\frac1{3840a_*},
\frac{a_0^2}{960a_*}\right\},
\qquad a_*>6,\\
\liminf_N
\left[-\lambda_{\min}(P_N\Phi(y_N)P_N)\right]
\ge8-\frac{33}{4092}.
\end{gathered}
\tag{27}
$$

Thus any scalar bounds of the form (15) on domains containing these points have limiting parameters satisfying

$$
\mathcal A\ge24-\frac{33}{682}>23.9,
\qquad 0<c<1.
\tag{28}
$$

This is an actual compressed-field statement from a projected eigenvector; no Gaussian assumption is made after projection. For a uniform conservative bound use $\mathcal A=23.9$ and allow the larger range $0\le c\le1$. In fact the scalar-certificate obstruction is uniform over rank-dependent heat times and frequencies:

$$
\boxed{
\liminf_{N\to\infty}
\inf_{\substack{t,\omega>0\\0\le c\le1\\\mathcal A\ge23.9}}
\left[
\frac1d\log\mathcal B_N-\frac1d\log D_N
\right]
\ge1.5964026699\ldots>1.59.
}
\tag{29}
$$

Here is the finite-rank reason no limit interchange is needed in (29). For $m\ge1$ and every $s>0$, monotonicity when $s\ge m$, the single term of degree $m$ when $s<m$, and the upper Stirling bound give

$$
\begin{gathered}
\mathcal Q_m(s)
\ge\frac{e^{-1/(12m)}}{\sqrt{2\pi m}}
\exp\left[d\,\mathfrak q_{m/d}(s/d)\right],\\
\xi_N=m_N/d\le1/16\quad\text{for all sufficiently large }N,\quad
0<c\le1,\qquad
\delta_N\le18\kappa\xi_N.
\end{gathered}
\tag{30}
$$

The $m=0$ case has exact tail one. The ball-volume Stirling error and the factor in (30) contribute only $O(\log d/d)$ to the pressure, uniformly in $t,\omega,R,g,u_0$ after the substitutions (17). Apply (21) and endpoint concavity on the slightly enlarged interval $0\le\xi_N\le1/16$. With $\sigma=0$, the relevant endpoint quantities are $\mathfrak m_{23.9}(0)\approx1.6185371492$, $\mathfrak m_{23.9}(0)-(9/8)\kappa\approx1.5964026700$, and $\mathfrak m_{23.9}(1/16)-1/16\approx1.7077417504$. The second is the smallest and gives (29). These are evaluations of the explicit formula (21), not a numerical optimization. Rational interval arithmetic checked the strict margins in (25) and (29), using $\log x=2\sum_{j=0}^{L}z^{2j+1}/(2j+1)+\mathcal R_L$, $z=(x-1)/(x+1)$, and $|\mathcal R_L|\le2|z|^{2L+3}/[(2L+3)(1-z^2)]$, after reduction of the logarithm argument to $[1,2]$, with rational square-root brackets. In particular the lower endpoint in (29) lies between $1.59640266998028$ and $1.59640266998031$.

The inequalities quantify failure of (16) for these genuine retained fibers. They do not show that the less simplified compressed comparison has the same floor, and they are not lower bounds for physical heat. A native cap volume estimate, a correlated matrix estimate or the actual thermal spectrum can improve a step that (16) has replaced by scalar extrema.

## What would suffice on an actual retained source

The same calculation gives a precise sufficient improvement. If the actual compressed field on a fixed physical target domain satisfies

$$
\boxed{
2(g-u_0)R^2<
\left(\frac92+\frac c{18}\right)^2,
}
\tag{31}
$$

then the certificate (16) has arbitrarily negative leading pressure at sufficiently large fixed native time. For example choose $\omega=k/R^2$. As $t\to\infty$, the Poisson lower-tail branch applies and

$$
\frac1t
\lim_{N\to\infty}\frac1d\log\mathcal B_N
\longrightarrow
2(g-u_0)-\frac{(9+c/9)^2}{4R^2}<0.
\tag{32}
$$

The source implication is ordinary: a retained source row with nonvanishing Gram and total energy $o(h)$ gives a positive limiting heat lower bound at every fixed $t$, while (31)--(32) give exponential decay in $d$ at one sufficiently large fixed $t$. All spatial and color localization costs must already be included in that source row. An adaptive block cutoff additionally retains the established condition $\eta^2\theta\gg h$ for its IMS error to be $o(h)$.

At the well values $R^2=3$ and $u_0=4$, condition (31) asks for

$$
g<
\frac{59}{8}+\frac c{12}+\frac{c^2}{1944}.
\tag{33}
$$

For a small lower cut this requires a compressed ground-magnitude bound below approximately $7.375$, whereas the actual one-sided witness in (27) remains above $7.9919$. The later two-sided color window is a genuine remaining distinction: the witness in (27) has not been transferred through its upper cut. Nor does (29) rule out retaining the actual thermal/color/spatial correlation instead of the scalar extremum $g$.

## Remaining scope

A companion [polynomial Pauli seed](core-compressed-pauli-polynomial.md) gives a stronger kind of obstruction on a different explicit patch: a lower bound for the actual two-sided compressed isotropic harmonic comparison itself. The [anisotropic uncompressed theorem](core-anisotropic-harmonic-phase-floor.md) covers every positive spatial quadratic potential before color compression. Neither result changes the distinction between the scalar certificate (16), the exact comparison and true physical heat.

The parameter analysis explains why the formal large-$a$ determinant gain does not automatically become a heat gain. It also isolates a real chronological contribution from a proper color projection and gives an exact optimization of one complete compressed scalar certificate. The failure on the one-sided surviving well is realized at actual projected fibers, with full normalization costs stated.

The complete interacting phase on the true retained source, its two-sided color correlation, any additional cap-volume gain and the sum of every target capacity are not established here. The Ward alternative and finer thermal correlation are outside the polar clipping obstruction. No conclusion about the original exact positive point spectrum is drawn.

## Provenance

The unit entry was reread in full and the published batch-94 report and clean own-unit state were inspected. Accepted own-unit inputs are the coherent physical diagonal, its Fock degree/dimension inequalities, the realized surviving well, and the physical source heat lower bound. The all-parameter polar clipping theorem was developed by a focused helper from the displayed batch-94 determinant formula. The physical parameter substitution, proper compressed scalar heat bound, exact two-variable phase optimization and its realized limitation are derived here.

The Markdown style skill remains applied. Only this research unit and temporary files were used. No AGENTS2.md, other research unit, forum, shared metadata edit or commit is part of this derivation.
