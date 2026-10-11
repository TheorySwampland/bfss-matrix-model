# Radial barrier for the low spectral window

Seventh-batch refinement: [core-separation.md](core-separation.md#improved-fermion-bound-and-radial-barrier) proves the sharper coefficient $C_N=4\sqrt{2N(N^2-1)}$. Substitution in the comparison below extends (2) to every $c<(81/(32\sqrt2))^{1/3}\approx1.21415$. The original constants and proof remain valid as written.

## Result

The interior estimate can be strengthened from a polynomial probability bound to an exponential one, uniformly on the entire low spectral window. Write

$$
d=N^2-1,\qquad D=9d,\qquad C_N=24\sqrt{Nd},\qquad s_N=\sqrt d\,N^{-1/6}.
$$

For each fixed $b,L>0$,

$$
\boxed{\quad
\left\|\mathbf1_{\{r\le L\sqrt N\}}\mathbf1_{[0,b/(2N)]}(h_N)\right\|^2
\le \exp\{-3N^2\log N+O_{b,L}(N^2)\}.
\quad}
\tag{1}
$$

Moreover, for every fixed $0<c<3/4$, there is $\kappa_c>0$ such that

$$
\boxed{\quad
\left\|\mathbf1_{\{r\le cs_N\}}\mathbf1_{[0,b/(2N)]}(h_N)\right\|^2
\le \exp\{-\kappa_c N^2+O_{b,c}(N^{1/3}+\log N)\}.
\quad}
\tag{2}
$$

The constants are independent of rotation type and fermion parity. Neither statement assumes a radius moment, separate global kinetic and potential expectations, or an eigenstate virial identity. Both include the accepted zero state as well as continuous spectral packets. They do not distinguish positive atoms from continuum and hence do not settle [#70](../input/70-bfss-finite-mass-point-spectrum.md).

The proof uses only the exact local differential expression, nonnegativity of $h_N$, and the pointwise fermion estimate from [interior-escape.md](interior-escape.md):

$$
h_N=-\tfrac12\Delta+V+F,\qquad V\ge0,\qquad F(x)\ge-C_N|x|I.
\tag{3}
$$

All new deductions here await independent review. No additional external theorem is imported.

## Radial norm comparison

Consider a smooth vector-valued solution in a ball in $\mathbb R^n$ of

$$
\left(-\tfrac12\Delta+U\right)\Phi=e\Phi,
\qquad U(y)\ge-C|y|I,\qquad e\ge0.
\tag{4}
$$

The fiber can be any finite-dimensional Hilbert space. Put

$$
m=\frac{n-1}{2},\qquad
u(r,\omega)=r^m\Phi(r\omega),\qquad
f(r)=\|u(r,\cdot)\|_{L^2(S^{n-1})}.
$$

The angular kinetic term is nonnegative. Differentiating the norm, or using the convex norm regularization at a zero of $f$, gives in distributions

$$
f''(r)\ge\left[\frac{m(m-1)}{r^2}-2Cr-2e\right]f(r).
\tag{5}
$$

Only the lower bound on $U$ is used. Smooth local elliptic regularity is sufficient for this argument; no angular eigenfunction decomposition of $\Phi$ is required.

Fix $R$ such that

$$
\Delta_R=(n-2)^2-8CR^3-8eR^2\ge0,
\qquad
\nu_R=\frac{1+\sqrt{\Delta_R}}2.
$$

For $0<r\le R$, (5) implies $f''\ge\nu_R(\nu_R-1)f/r^2$. Since $\nu_R\le m$, smoothness at the origin gives

$$
\lim_{r\downarrow0}r^{\nu_R}\left(f'(r)-\frac{\nu_R}r f(r)\right)=0.
$$

Indeed $f=O(r^m)$ and $f'=O(r^{m-1})$ suffice. The derivative of the expression inside this limit is nonnegative by (5). Thus $f(r)/r^{\nu_R}$ is nondecreasing. With

$$
p_\Phi(r)=\int_{|y|\le r}|\Phi(y)|^2dy=\int_0^r f(t)^2dt,
$$

the weighted-average inequality gives

$$
\boxed{\quad
\frac{p_\Phi(s)}{p_\Phi(R)}
\le\left(\frac sR\right)^{\beta_R},\qquad
\beta_R=2+\sqrt{(n-2)^2-8CR^3-8eR^2}.
\quad}
\tag{6}
$$

The zero denominator case is immediate. For example, differentiating $p_\Phi(r)/r^{2\nu_R+1}$ shows it is nondecreasing, because $p_\Phi(r)\le rf(r)^2/(2\nu_R+1)$.

For a normalized exact BFSS eigenvector, take $n=D$, $e=\varepsilon$, and $C=C_N$. Since

$$
C_Ns_N^3=24d^2,
$$

every fixed $R=cs_N$ with $c<3/4$ satisfies the premise for all sufficiently large $N$ in the target window. This already proves exponential suppression inside any strictly smaller fixed multiple of $s_N$ for exact eigenvectors. The factor $3/4$ is the radial centrifugal turning scale of this particular lower comparison operator, not an asserted sharp BFSS radius.

## A sharper comparison at deep radius

For $e=0$, retain the linear potential instead of replacing it by its value at $R$. Assume

$$
2CR^3\le(m+1)^2,
\qquad
a_R=\frac{m+1-\sqrt{(m+1)^2-2CR^3}}{3R^3}.
\tag{7}
$$

The comparison function $v(r)=r^m e^{-a_Rr^3}$ satisfies

$$
\frac{v''}v
=\frac{m(m-1)}{r^2}-6a_R(m+1)r+9a_R^2r^4
\le\frac{m(m-1)}{r^2}-2Cr
$$

on $(0,R]$. The same Wronskian argument shows $f/v$ is nondecreasing. Consequently

$$
\frac{p_\Phi(s)}{p_\Phi(R)}
\le
\frac{\int_0^s t^{n-1}e^{-2a_Rt^3}dt}
{\int_0^R t^{n-1}e^{-2a_Rt^3}dt}
\le e^{2a_RR^3}\left(\frac sR\right)^n.
\tag{8}
$$

This retains the full ambient dimension in the deep-radius power. It will give the coefficient $3$ in (1), with only an $O(N^2)$ loss in the logarithm.

## Elliptic extension of a spectral vector

Let $\psi$ be normalized and belong to $\operatorname{Ran}\mathbf1_{[0,E]}(h_N)$. Define, for all finite real $t$,

$$
\Phi(x,t)=\cosh\bigl(t\sqrt{2h_N}\bigr)\psi(x).
\tag{9}
$$

The spectral cutoff makes every derivative in $t$ well-defined in $L^2_x$ and gives $\|\Phi(\cdot,t)\|\le\cosh(|t|\sqrt{2E})$. The exact equation is

$$
\left[-\tfrac12(\Delta_x+\partial_t^2)+V(x)+F(x)\right]\Phi=0.
\tag{10}
$$

Local elliptic regularity makes $\Phi$ smooth, so the preceding radial comparisons apply in dimension $n=D+1$ with $e=0$, $y=(x,t)$, and $C=C_N$. In fact $F(x)\ge-C_N|x|\ge-C_N|y|$. The extended function need not be globally square-integrable in $t$. Only finite balls are used, and

$$
p_\Phi(R)\le2R\exp(2R\sqrt{2E}).
\tag{11}
$$

To return to the $t=0$ slice, choose $0<r<s<R$, put

$$
\rho=\frac{r+s}{2},\qquad \ell=\sqrt{\rho^2-r^2}>0,
$$

and use the cylinder $|x|\le r$, $|t|\le\ell$, contained in $|y|\le\rho$. The elementary Hilbert-space trace inequality gives

$$
\|\mathbf1_{\{|x|\le r\}}\psi\|^2
\le\ell^{-1}\int_{\rm cylinder}|\Phi|^2
 +\ell\int_{\rm cylinder}|\partial_t\Phi|^2.
$$

A radial cutoff equal to one on $|y|\le\rho$, supported in $|y|\le s$, with gradient bounded by $2/(s-r)$, gives the local Caccioppoli estimate directly from (10):

$$
\int_{|y|\le\rho}|\nabla_y\Phi|^2
\le\left[\frac4{(s-r)^2}+2C_Ns\right]p_\Phi(s).
$$

Combining this estimate with (6) and (11) proves the explicit operator-norm bound

$$
\boxed{\quad
\|\mathbf1_{\{|x|\le r\}}\psi\|^2
\le 2R\left\{\ell^{-1}+\ell\left[\frac4{(s-r)^2}+2C_Ns\right]\right\}
e^{2R\sqrt{2E}}
\left(\frac sR\right)^{2+\sqrt{(D-1)^2-8C_NR^3}}.
\quad}
\tag{12}
$$

The square root is required to be real. All cutoffs are local, preserve gauge invariance in the $x$ variables, and are justified by the stipulated closed-form domain. This proof avoids the invalid pointwise inference $\operatorname{Re}\langle\psi(x),h_N\psi(x)\rangle\le E|\psi(x)|^2$ for a general spectral vector.

For $r=c_0s_N$, choose fixed $c_0<c_1<c_2<3/4$ and set $s=c_1s_N$, $R=c_2s_N$. Then

$$
2+\sqrt{(D-1)^2-8C_NR^3}
=d\sqrt{81-192c_2^3}+O(1),
$$

the prefactor in braces times $R$ grows only polynomially, and $R\sqrt E=O_b(N^{1/3})$. Thus (12) proves (2), for example with

$$
\kappa_{c_0}=\sqrt{81-192c_2^3}\log(c_2/c_1)>0.
$$

Replacing $d$ by $N^2$ changes the exponent by $O(1)$.

## Deep-radius exponent

For a convenient explicit trace bound choose $s=2r$, use the cylinder $|x|\le r$, $|t|\le r$, and a cutoff from radius $\sqrt2r$ to $2r$. Since $1+(2-\sqrt2)^{-2}<4$, the preceding argument gives

$$
\|\mathbf1_{\{|x|\le r\}}\psi\|^2
\le\left(\frac4r+4C_Nr^2\right)p_\Phi(2r).
$$

Applying (8) in dimension $D+1$ and then (11), one obtains

$$
\|\mathbf1_{\{|x|\le r\}}\psi\|^2
\le8\left(\frac Rr+C_N Rr^2\right)
\exp\{2a_RR^3+2R\sqrt{2E}\}
\left(\frac{2r}R\right)^{D+1},
\tag{13}
$$

where $m=D/2$ in (7), and $2r\le R$. Fix any $0<c<3/4$, take $R=cs_N$, $r=L\sqrt N$, and $E=b/(2N)$. Then $a_RR^3=O_c(N^2)$, the other exponential is $\exp O_{b,c}(N^{1/3})$, and the prefactor is polynomial. Finally

$$
(D+1)\log\frac{2L\sqrt N}{cs_N}
=-3N^2\log N+O_{c,L}(N^2).
$$

This proves (1). It also proves the same estimate for a normalized exact eigenvector by inclusion in the spectral window.

## Consequence and limitation

The [exterior-radius argument](exterior-radius.md) applies the accepted exterior charge estimate to the normalized zero state. Its only inner-radius input was that the zero-state probability tends to zero below a certain multiple of $s_N$. Replacing that input by (2) improves the necessary starting-radius bound to

$$
\boxed{\quad
\liminf_{N\to\infty}\frac{R_{N,\mathrm{ext}}}{s_N}\ge\frac34
\quad}
\tag{14}
$$

for any exterior charge estimate with a fixed positive coefficient. The same cutoff proof applies without a radius moment.

Also, if a normalized physical trial $\varphi_N$ has tail probability $\delta_N^2=\|\mathbf1_{\{r>L\sqrt N\}}\varphi_N\|^2$, then with $\Pi_N=\mathbf1_{[0,b/(2N)]}(h_N)$,

$$
\|\Pi_N\varphi_N\|
\le\exp\{-\tfrac32N^2\log N+O_{b,L}(N^2)\}+\delta_N.
\tag{15}
$$

This is an operator estimate on exact spectral weight, stronger than a form-energy comparison. A trial sequence with a merely vanishing outer tail still has only a vanishing-overlap conclusion, not an exponential conclusion unless its tail is comparably controlled.

The natural-scale and farther region remains available to exact positive eigenvectors. The simultaneous presence of the zero state and low-energy continuum makes clear why the radial barrier alone cannot exclude positive point spectrum. It supplies a quantitative constraint that any affirmative construction or global exclusion argument must respect.
