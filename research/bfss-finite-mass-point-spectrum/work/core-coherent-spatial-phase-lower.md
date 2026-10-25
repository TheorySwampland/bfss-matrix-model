# A spatial lower bound for the actual coherent gauge comparison

Batch-95 update: an [unbalanced Pauli seed](core-anisotropic-harmonic-phase-floor.md) now gives a positive full-volume comparison floor uniformly over all gauge-invariant anisotropic harmonic potentials on the stated interior domains, resolving the $\ell\asymp t$ gap below. A separate [equivariant polynomial](core-compressed-pauli-polynomial.md) retains an actual two-sided color window and gives a uniform isotropic compressed-comparison floor. Neither is a physical heat lower bound or a source-occupation statement.

## Result and scope

The actual Pauli ground contribution extends from its zero-volume orbit to a full-dimensional neighborhood with only an exponential cost in $d=N^2-1$. The extension keeps the bosonic displacement, the original matrix exponential, the scalar quartic potential and the neighborhood volume inside the same comparison. Its main tool is a center-value inequality for Hilbert-valued polynomials on a centrally symmetric star body. Truncation of the positive coherent expansion and of the matrix exponential reduces the problem to that inequality without a Fock-dimension loss.

For a fixed oscillator parameter $\ell=2t\omega$, the resulting uncompressed comparison on a suitable Pauli neighborhood grows at least as $\exp[d(\gamma t-O(\log t))]$, with an explicit $\gamma>0$. The same positive linear rate holds when $\ell=o(t)$. This is a lower bound on the right side of the actual Golden--Thompson upper bound. It is not a lower bound on the physical heat trace, and it does not transfer to an arbitrary full-color compression. The domain must contain the specified neighborhood; no source-capture statement is assumed. Oscillator choices $\ell$ comparable to $t$ remain outside the obstruction proved here. These batch-93 derivations await independent review.

## The unchanged comparison

Use the full, uncompressed field and the exact positive diagonal from [the coherent gauge calculation](core-correlated-gauge-heat.md), equations (2)--(5). Set

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad \beta=td,\\
\ell=2t\omega,\qquad
c=\frac{\ell}{2t\sinh\ell},\qquad
\kappa=cd,\qquad
a=\frac{d\ell\coth\ell}{2t},\\
m_0=\left(\frac{\kappa}{2\pi}\right)^{n/2},\qquad
b=\frac{\ell^2}{4t}-\frac{\ell\coth\ell}{2t}.
\end{gathered}
\tag{1}
$$

The formulas at $\ell=0$ mean their continuous limits. Let $\mathcal B$ be the complexified bosonic color space, let $\Pi_l$ be the invariant projection in $\operatorname{Sym}^l(\mathcal B)\otimes\mathcal F_N$, and define the homogeneous polynomial map

$$
R_l(y)v=\Pi_l(y^{\otimes l}\otimes v),
\qquad \|R_l(y)\|\le |y|^l.
\tag{2}
$$

The exact physical diagonal and its full interacting pairing are

$$
\begin{aligned}
A(y)&=m_0e^{-a|y|^2}
\sum_{l=0}^{\infty}\frac{\kappa^l}{l!}R_l(y)^*R_l(y),\\
e^{\beta\omega^2|y|^2-2\beta U(y)}
\operatorname{Tr}\!\left[A(y)e^{-2\beta\Phi(y)}\right]
&=m_0e^{db|y|^2-2tdU(y)}
\sum_{l=0}^{\infty}\frac{\kappa^l}{l!}
\left\|R_l(y)e^{-\beta\Phi(y)}\right\|_{\rm HS}^2.
\end{aligned}
\tag{3}
$$

Write $\mathcal C_N(t,\ell;\Omega)$ for the integral of the second line over a bounded gauge-invariant open domain $\Omega$. The actual physical Dirichlet heat trace is at most $\mathcal C_N$. Every summand in (3) is positive. In particular, a fixed unit vector can be retained as one column at every configuration, even when it is an eigenvector of the field only at one center.

## A full-volume perturbation body

For a tuple $z$ of nine traceless Hermitian matrices, put

$$
\tau(z)=\left\|\sum_i z_i^2\right\|_{\rm op}^{1/2},
\qquad
K_N(\rho)=\left\{z:|z|\le\rho,\quad
\tau(z)\le\frac{16\rho}{\sqrt N}\right\}.
\tag{4}
$$

The function $\tau$ is the operator norm of the matrix row $(z_1,\ldots,z_9)$, so $K_N$ is convex and centrally symmetric. It is a star body with nonempty interior. Moreover, for every $N\ge2$,

$$
\operatorname{Vol}K_N(\rho)
\ge\frac12\operatorname{Vol}B_n(\rho).
\tag{5}
$$

Here is a direct verification of the rank-independent volume fraction. Take a standard Gaussian tuple $G$ in the real Hilbert--Schmidt coordinates. For each complex unit vector $v$, the real Gaussian $v^*G_iv$ has variance at most one. A $1/4$-net of the unit sphere has at most $9^{2N}$ elements, and the elementary net estimate for a Hermitian operator gives

$$
\mathbb P\{\max_i\|G_i\|_{\rm op}>8\sqrt N\}
\le18e^{-(8-2\log9)N}.
\tag{6}
$$

Also $|G|^2$ has the chi-square distribution with $9d$ degrees of freedom, so its exponential moment gives

$$
\mathbb P\{|G|^2<9d/2\}
\le e^{-(9d/2)(\log2-1/2)}.
\tag{7}
$$

Outside these two exceptional events, $\tau(G/|G|)\le8\sqrt2\sqrt{N/d}\le16/\sqrt N$. The sum of the bounds in (6)--(7) is less than $1/2$ for $N\ge2$. The Gaussian direction is uniform on the sphere; independent radial integration proves (5).

The body also controls the actual quartic potential near an arbitrary center. Suppose $|y_0|=x$ and $\tau(y_0)\le M_0/\sqrt N$. The normalization of the original potential is

$$
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2.
\tag{8}
$$

For any two Hermitian tuples, $\sum_{i,j}\|[y_i,z_j]\|_{\rm HS}^2\le4\tau(y)^2|z|^2$. The mixed commutator row therefore has norm at most $\sqrt8\tau(y_0)|z|$, and the pure $z$ row has norm at most $\sqrt2\tau(z)|z|$. The triangle and reverse triangle inequalities in that row space give, throughout $y_0+K_N(\rho)$,

$$
\boxed{
\left|\sqrt{U(y)}-\sqrt{U(y_0)}\right|
\le 2M_0\rho+16\rho^2.
}
\tag{9}
$$

In (9) the slightly sharper prefactor $\sqrt d/N\le1$ was discarded. Thus one can use

$$
U_{+,N}=\left(\sqrt{U(y_0)}+2M_0\rho+16\rho^2\right)^2,
\qquad R=x+\rho,
\tag{10}
$$

while $|y|\ge x-\rho$ when $\rho<x$, and $\tau(y)\le(M_0+16\rho)/\sqrt N$. Unlike a global quartic bound based only on the matrix cap, (10) preserves the true center value as $\rho\downarrow0$.

## A polynomial center-value inequality

Let $K\subset\mathbb R^n$ be any bounded centrally symmetric star body with positive volume, and let $P$ be a polynomial of total degree at most $D$ with values in a finite-dimensional Hilbert space. Put

$$
j=\lfloor D/2\rfloor,\qquad
\mathcal K(n,D)=\binom{n/2+j}{j}^{\!2},
\tag{11}
$$

where the binomial coefficient is defined by gamma functions. Then

$$
\boxed{
\int_K\|P(z)\|^2\,dz
\ge\frac{\operatorname{Vol}K}{\mathcal K(n,D)}\|P(0)\|^2.
}
\tag{12}
$$

To prove this, pair the two opposite rays of $K$. Their radial extents agree. Convexity of the squared norm allows replacement of $P(r\theta)$ and $P(-r\theta)$ by their even part, a polynomial of degree at most $j$ in the squared relative radius $u$. The normalized radial measure becomes $\alpha u^{\alpha-1}du$ on $[0,1]$, with $\alpha=n/2$. The squared norm of evaluation at $u=0$ on polynomials of degree at most $j$ for this measure is

$$
\sum_{k=0}^j\frac{2k+\alpha}{\alpha}
\binom{k+\alpha-1}{k}^{\!2}
=\binom{j+\alpha}{j}^{\!2}.
\tag{13}
$$

For completeness, the shifted Jacobi polynomial $P_k^{(0,\alpha-1)}(2u-1)$ has squared norm $\alpha/(2k+\alpha)$ for this probability measure and value $(-1)^k\binom{k+\alpha-1}{k}$ at zero. These formulas follow from its Rodrigues formula by integration by parts. Cauchy--Schwarz gives the evaluation bound, and the sum in (13) telescopes by the binomial recurrence. The same bound holds for a Hilbert-valued polynomial by an orthonormal-coordinate expansion. Integrating over the angular weights, which include the direction-dependent radial extents of $K$, proves (12). No inscribed ball comparable to $K$ is needed.

## Transfer from an actual ground seed

Assume a normalized vector and a positive physical-diagonal seed at the center are available:

$$
\Phi(y_0)\psi_0=-G_N\psi_0,\qquad
\frac{\langle\psi_0,A(y_0)\psi_0\rangle}
{m_0e^{-(a-\kappa)x^2}}\ge\iota_N>0.
\tag{14}
$$

This is an assumption on the actual uncompressed field and diagonal, not on separate lower bounds for their traces. Set $s_0=\kappa x^2$ and choose an integer $L$ such that

$$
\mathbb P\{\operatorname{Poisson}(s_0)>L\}\le\iota_N/2.
\tag{15}
$$

Define a Hilbert-valued function with values in the orthogonal sum of the first $L+1$ invariant tensor spaces:

$$
Z_L(y)=\bigoplus_{l=0}^L
\frac{\kappa^{l/2}}{\sqrt{l!}}
R_l(y)e^{-\beta\Phi(y)}\psi_0,
\qquad
S_N^2=\frac12e^{2tdG_N+s_0}\iota_N.
\tag{16}
$$

Equations (2), (14) and (15) imply $\|Z_L(y_0)\|\ge S_N$. In detail, the omitted squared norm at the center is at most $e^{2tdG_N+s_0}\mathbb P\{\operatorname{Poisson}(s_0)>L\}$.

On $|y|\le R$, the accepted full-Fock bound is $\|\Phi(y)\|\le V:=4\sqrt2R$. Replace the actual exponential by its Taylor polynomial

$$
E_M(y)=\sum_{q=0}^M\frac{(-\beta\Phi(y))^q}{q!},
\qquad
P_{L,M}(y)=\bigoplus_{l=0}^L
\frac{\kappa^{l/2}}{\sqrt{l!}}R_l(y)E_M(y)\psi_0.
\tag{17}
$$

This has total degree at most $D=L+M$. The matrix remainder estimate and (2) give the dimension-free uniform error

$$
\|Z_L(y)-P_{L,M}(y)\|
\le\delta_N:=
e^{\kappa R^2/2+tdV}\frac{(tdV)^{M+1}}{(M+1)!}.
\tag{18}
$$

Choose $M$ so that, with $\mathcal K_N=\mathcal K(n,L+M)$,

$$
\delta_N\le\frac{S_N}{4\sqrt{\mathcal K_N}}.
\tag{19}
$$

Then $\|P_{L,M}(y_0)\|\ge3S_N/4$. Apply (12) to the translated polynomial on $K_N(\rho)$, followed by the triangle inequality in $L^2(K_N)$ and (18)--(19). This yields

$$
\begin{aligned}
\left(\int_{y_0+K_N}\|Z_L(y)\|^2dy\right)^{1/2}
&\ge\frac{S_N}{2}\sqrt{\frac{\operatorname{Vol}K_N}{\mathcal K_N}},\\
\int_{y_0+K_N}\|Z_L(y)\|^2dy
&\ge\frac{\operatorname{Vol}K_N}{8\mathcal K_N}
e^{2tdG_N+s_0}\iota_N.
\end{aligned}
\tag{20}
$$

In particular, no pointwise sign or spectral-gap assertion for nearby ground states has been used. The noncommuting nearby field appears in its actual exponential until the controlled polynomial approximation. Only one Fock column is needed, so there is no factor $\dim\mathcal F_N$ in the remainder estimate.

Combining (3), (10) and (20) gives the finite-rank spatial comparison bound. If $0<\rho<x$ and $\Omega$ contains $y_0+K_N(\rho)$, then

$$
\boxed{
\mathcal C_N(t,\ell;\Omega)
\ge\frac{m_0\operatorname{Vol}K_N(\rho)}{8\mathcal K_N}
\exp\!\left[d b_{\min}-2tdU_{+,N}+2tdG_N+cdx^2\right]\iota_N,
}
\tag{21}
$$

where $b_{\min}=b_+(x-\rho)^2-b_-(x+\rho)^2$ and $b_\pm=\max\{\pm b,0\}$. All ingredients in this bound concern the same actual physical diagonal and field. A gauge-invariant domain may contain the gauge saturation of this neighborhood; integrating over the single neighborhood alone already proves (21).

## Degree cost and the Pauli specialization

For fixed $t,\ell,x$, suppose $G_N\to G$ and $-d^{-1}\log\iota_N\to C_I<\infty$. The degrees in (15) and (19) can be chosen proportional to $d$. Indeed take $L=\lceil\lambda d\rceil$ with $\lambda>cx^2$ and

$$
\lambda\log\frac{\lambda}{cx^2}-\lambda+cx^2>C_I+1.
\tag{22}
$$

The elementary exponential-moment Poisson bound proves (15) for large $N$. For $M=\lceil\mu d\rceil$, Stirling's formula gives

$$
\begin{gathered}
\frac1d\log\mathcal K_N\longrightarrow\chi(\lambda+\mu),\\
\chi(q)=2\left[\left(\frac92+\frac q2\right)
\log\left(\frac92+\frac q2\right)
-\frac92\log\frac92-\frac q2\log\frac q2\right].
\end{gathered}
\tag{23}
$$

A sufficient strict condition for (19) is

$$
\frac{cR^2}{2}+tV+\mu\log\frac{etV}{\mu}
<tG+\frac{cx^2}{2}-\frac{C_I}{2}
-\frac12\chi(\lambda+\mu).
\tag{24}
$$

Such a finite $\mu$ always exists: the left side decreases as $-\mu\log\mu$, whereas $\chi(\lambda+\mu)=O(\log\mu)$. Thus the full spatial transfer costs $e^{O(d)}$ at fixed parameters, not $e^{O(d\log d)}$.

For the balanced Pauli tuple from [the joint displacement calculation](core-pauli-displacement-correlation.md), take even $N$, $a=b=x/\sqrt2$, and its actual normalized ground vector. Then

$$
\begin{gathered}
|y_0|=x,\qquad \tau(y_0)=x/\sqrt N,\qquad
U(y_0)=\frac{d x^4}{2N^2},\qquad
G_N=\frac{4Nx}{\sqrt d},\\
\iota_N=L_N(1+s_0/N^2)^{-3N^2/8},\qquad
C_I=C_L+\frac38\log(1+cx^2),\qquad C_L\approx4.440285.
\end{gathered}
\tag{25}
$$

Here $L_N$ and $C_L$ are the explicit finite constant and its limit in that note, equations (11)--(12). Thus (14) is a proved seed, including the bosonic displacement, and (10) has the limit

$$
U_+=\left(\frac{x^2}{\sqrt2}+2x\rho+16\rho^2\right)^2.
\tag{26}
$$

Finally, (5) and the exact Euclidean ball volume imply $d^{-1}\log[m_0\operatorname{Vol}K_N]\to(9/2)\log(ec\rho^2/9)$: upper and lower comparison with the ball have the same limit. For any degrees satisfying the strict conditions (22), (24), equation (21) consequently proves

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1d\log\mathcal C_N(t,\ell;\Omega_N)
\ge\frac92\log\frac{ec\rho^2}{9}
+b_{\min}-2tU_++8tx+cx^2-C_I-\chi(\lambda+\mu).
}
\tag{27}
$$

The domain containment in (21) is required at each $N$.

## A genuine large-time comparison floor

Set $x=1$ and $\rho=1/64$. The original scalar phase has the positive margin

$$
\gamma=8-2\left(\frac1{\sqrt2}+\frac1{32}+\frac1{256}\right)^2
>6.89.
\tag{28}
$$

For sufficiently large $t$, choose $\lambda=1$ and $\mu=e^2Vt$, with $V=4\sqrt2(1+\rho)$. These choices satisfy (22) and (24). Indeed $c\le1/(2t)$ uniformly in $\ell\ge0$, so the Poisson rate diverges at least as $\log t$. The left side of (24) equals $cR^2/2-(e^2-1)Vt$, whereas its right side is $4t-O(\log t)$. Also $\chi(1+e^2Vt)=9\log t+O(1)$.

For every fixed $\ell\ge0$, equation (27) therefore gives

$$
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1d\log\mathcal C_N(t,\ell;\Omega_N)
\ge\gamma t-\frac{27}{2}\log t-O_\ell(1)
\qquad(t\to\infty).
}
\tag{29}
$$

The limit in rank is taken first. More generally, for any $\ell(t)\ge0$ with $\ell(t)=o(t)$, one has $\log c=o(t)$, $C_I=O(1)$ and $b_{\min}\ge-o(t)$, while the same degrees remain admissible. Hence

$$
\liminf_{t\to\infty}\frac1t
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac1d\log\mathcal C_N(t,\ell(t);\Omega_N)
\ge\gamma>0.
\tag{30}
$$

This excludes a sufficiently small large-time upper certificate from this exact uncompressed comparison for those oscillator regimes and domains. It does not exclude optimization with $\ell$ of order $t$: the oscillator normalization then has an order-$t$ negative rate that has not been defeated by the Pauli seed. The matrix-cap, radius and positive-potential bounds in (9)--(10) allow the neighborhood to fit inside a legitimate fixed-width native patch, but no assertion is made that a particular source-capturing cover contains it. Likewise, no lower bound for a full-color-compressed field follows from (21), and no lower bound for the physical heat trace follows from any lower bound on its Golden--Thompson majorant.

## A conditional interface for every oscillator parameter

The transfer has a useful conditional consequence for a different actual ground seed. Suppose the same centers and vectors obey (14) with $G_N\to G$, $U(y_0)\to U_0$, bounded $M_0$, and $\iota_N(t,\ell)\ge\exp[-C_0d-o_t(d)]$ uniformly in $\ell\ge0$ for every sufficiently large $t$, with $C_0$ independent of $t$. Let $U_+=(\sqrt{U_0}+2M_0\rho+16\rho^2)^2$, $r_-=x-\rho>0$ and $R=x+\rho$. The same degree choices are uniform in $\ell$. Furthermore,

$$
\begin{aligned}
\log c&\ge-\ell-\log(2t),\\
b_{\min}&\ge\frac{\ell^2r_-^2}{4t}
-\frac{(\ell+1)R^2}{2t},\\
\inf_{\ell\ge0}\left[-\frac92\ell+
\frac{\ell^2r_-^2}{4t}-\frac{(\ell+1)R^2}{2t}\right]
&=-\frac{t}{r_-^2}\left(\frac92+\frac{R^2}{2t}\right)^2
-\frac{R^2}{2t}.
\end{aligned}
\tag{31}
$$

The first two inequalities use $\sinh\ell\le\ell e^\ell$ and $\ell\coth\ell\le\ell+1$, including their limits at zero. Completing the square proves the last identity. The finite estimate (21), the uniform seed assumption and the same Stirling limits therefore give

$$
\boxed{
\liminf_N\inf_{\ell\ge0}\frac1d
\log\mathcal C_N(t,\ell;\Omega_N)
\ge\left[2(G-U_+)-\frac{81}{4(x-\rho)^2}\right]t
-\frac{27}{2}\log t-O(1).
}
\tag{32}
$$

Thus a seed satisfying $2(G-U_0)>81/(4x^2)$ would, after taking $\rho$ sufficiently small, exclude every oscillator parameter at large time on domains containing its neighborhood. The uniform exponential ground-weight hypothesis is essential and has not been proved here for a general non-Pauli seed. For the Pauli values $G=4x$ and $U_0=x^4/2$, the limiting margin is identically $-[(x^3-4)^2+17/4]/x^2<0$. Consequently this conditional criterion gives no all-parameter obstruction from the Pauli family itself.

## Provenance

The unit entry was read in full for this batch. Accepted inputs are the native normalization, the full-Fock linear field bound, the positive coherent diagonal expansion, and the actual Pauli seed proved in the preceding two fiber notes. The symmetric cap body, its volume bound, the quartic perturbation estimate, the Hilbert-valued center-value inequality, the controlled polynomial transfer and the full spatial lower bound are derived here. The Markdown style skill is applied. No external source, numerical spectral experiment, other research unit, forum, AGENTS2.md, shared metadata edit or commit is part of this focused derivation.
