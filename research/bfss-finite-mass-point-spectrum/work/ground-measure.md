# Ground-state measure and scalar gap

Status: exact scalar-form identity, finite-moment consequence of the accepted exterior estimate, and explicit conditional criteria for a zero scalar gap. The actual scalar gap and the exponential tail of the BFSS zero mode remain undetermined. Written 2026-10-12.

## Result

Let $\Omega_N$ be the stipulated unique normalized BFSS zero vector and put

$$
\rho_N(X)=\|\Omega_N(X)\|_{\mathcal F_N}^2,
\qquad d\mu_N=\rho_N(X)\,dX,
\qquad r=|X|.
$$

For real gauge-invariant scalar multipliers,

$$
q_N(f\Omega_N)=\frac12\int|\nabla f|^2\,d\mu_N.
\tag{1}
$$

The accepted exterior estimate implies the definite BFSS statement

$$
\boxed{\quad \int r^p\,d\mu_N<\infty
\quad\text{for every fixed }N\ge2\text{ and }0<p<5.\quad}
\tag{2}
$$

In particular, the second and fourth moments are finite. Their divergence cannot be used to force a zero scalar Poincaré gap under the stipulated input. The constants in (2) depend on rank through the starting radius of the exterior estimate.

On the other hand, a positive scalar gap $\lambda_{\mathrm{sc},N}$ would imply

$$
\int e^{tr}\,d\mu_N<\infty
\qquad\text{for every }0<t<\sqrt{8\lambda_{\mathrm{sc},N}}.
\tag{3}
$$

The accepted exterior estimate gives polynomial upper-tail bounds, not the lower-tail information needed to contradict (3). The radial capacity and annular criteria below specify concrete sufficient information for proving $\lambda_{\mathrm{sc},N}=0$ without an explicit formula for $\Omega_N$.

## Scalar form

Use any real unit-spinor charge $D_u$ with $D_u^2=h_N$ on the physical space. The accepted [domain and symbol lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), source commit `adc7f12`, gives

$$
D_u\Omega_N=0,\qquad
[D_u,f]=-i\sigma_u(\nabla f),\qquad
\sigma_u(\xi)^2=\frac12|\xi|^2\,1
$$

for real $\xi$. Thus (1) first holds for bounded real Lipschitz gauge-invariant $f$ with bounded gradient, and extends by form closure whenever both sides converge. The mean-zero Rayleigh infimum is

$$
\lambda_{\mathrm{sc},N}
=\inf_{f\text{ real, gauge invariant}}
\frac{\tfrac12\int|\nabla f|^2\,d\mu_N}
{\operatorname{Var}_{\mu_N}(f)},
\tag{4}
$$

over nonconstant functions in this closed scalar form domain. Every function of $r$ is admissibly gauge invariant. Centering $f$ makes $f\Omega_N$ orthogonal to $\Omega_N$.

The real qualification avoids an additional assumption about the ground-state current. For a general vector-valued zero mode and a complex multiplier $f=a e^{i\phi}$, the kinetic expansion can also contain

$$
\int a^2 j_{\Omega_N}\cdot\nabla\phi\,dX,
\qquad
j_{\Omega_N}=\operatorname{Im}\langle\Omega_N,\nabla\Omega_N\rangle.
$$

No pointwise vanishing theorem for this current is used here. All claims in this note use real multipliers, for which (1) is exact without such a theorem.

## Finite moment from the exterior charge estimate

The accepted [exterior-estimate proof](../input/openai/threshold-bound-state/sections/06-profiles.tex), especially `prof:fixed-annulus-bound` and `prof:weighted-ims`, supplies every fixed coefficient

$$
0<c<\frac5{2\sqrt2}
$$

after choosing a sufficiently large finite radius $R_{N,c}$. Namely,

$$
\|rD_uF\|\ge c\|F\|,
\qquad \operatorname{supp}F\subset\{r>R_{N,c}\}.
\tag{5}
$$

The extraction of this coefficient from the source is recorded in [uniform-exclusion.md](uniform-exclusion.md). It requires no assumption about a moment of $\Omega_N$.

Fix $R>R_{N,c}$ and a radial Lipschitz cutoff $\chi$ equal to zero on $r\le R$, increasing linearly to one on $R<r<2R$, and equal to one thereafter. Let

$$
w_L(r)=\min(r^s,L^s),\qquad s>0,\qquad L\ge2R.
$$

Then $|r w_L'|\le s w_L$. To apply (5), first include a compact outer cutoff $\eta_T$ with $|r\eta_T'|$ uniformly bounded. At fixed $L$, its error tends to zero as $T\to\infty$, since $w_L$ is bounded and $\Omega_N\in L^2$. The charge kills $\Omega_N$, so the product rule and the Clifford symbol imply

$$
\begin{aligned}
c\|\chi w_L\Omega_N\|
&\le\frac1{\sqrt2}\|r\nabla(\chi w_L)\Omega_N\|\\
&\le\frac{s}{\sqrt2}\|\chi w_L\Omega_N\|
+\sqrt2(2R)^s.
\end{aligned}
\tag{6}
$$

The last term is supported in the fixed inner transition shell. For $s<\sqrt2c$, (6) gives a uniform bound in $L$. Monotone convergence then proves $r^s\Omega_N\in L^2$. More explicitly,

$$
\int r^{2s}\,d\mu_N
\le(2R)^{2s}
\left[1+\frac{2}{(c-s/\sqrt2)^2}\right].
\tag{7}
$$

Choosing $c$ arbitrarily close to $5/(2\sqrt2)$ proves (2). The endpoint $p=5$ is not supplied by this argument, and no divergence at that endpoint is asserted.

For example, setting $p=2s<5$ and $c=(p+5)/(4\sqrt2)$ gives the explicit bound

$$
\int r^p\,d\mu_N
\le (2R)^p\left[1+\frac{64}{(5-p)^2}\right],
\qquad R>R_{N,(p+5)/(4\sqrt2)}.
$$

These are fixed-rank bounds. The known necessary growth of the radius in [exterior-radius.md](exterior-radius.md) prevents treating their constants as uniform in $N$.

## An unconditional scalar trial

Write $M_p=\int r^p\,d\mu_N$. By (2), the real scalar multiplier $f=r^2-M_2$ belongs to the form domain: bounded truncations converge in $L^2(\mu_N)$ using $M_4<\infty$, and their form gradients converge using $M_2<\infty$. Its exact norm and energy are

$$
\|(r^2-M_2)\Omega_N\|^2=M_4-M_2^2,
\qquad
q_N((r^2-M_2)\Omega_N)=2M_2.
$$

The variance is strictly positive because a nonzero absolutely continuous probability measure cannot be supported on one sphere. Consequently

$$
\boxed{\quad
\lambda_{\mathrm{sc},N}\le\frac{2M_2}{M_4-M_2^2}.
\quad}
\tag{8}
$$

This supplies an actual physical form-domain vector orthogonal to the zero mode. It does not supply a positive eigenvalue or a bound of order $1/N$: the variance and its rank dependence are not yet controlled.

The finite fourth moment also makes every gauge-invariant quadratic quadrupole an admissible scalar multiplier. Put $G_{IJ}=\operatorname{Tr}(X_IX_J)$ and choose a real symmetric traceless $9\times9$ matrix $T$ with $\operatorname{Tr}T^2=1$. Then

$$
f_T=\operatorname{Tr}(TG),\qquad
S_2=\int\left(\operatorname{Tr}G^2-\frac{r^4}{9}\right)d\mu_N.
$$

The stipulated Spin(9) singlet property of $\Omega_N$ makes $\mu_N$ rotation invariant. Hence $\mu_N(f_T)=0$, $q_N(f_T\Omega_N)=2M_2/9$, and irreducibility of the 44-dimensional symmetric traceless representation gives

$$
\|f_T\Omega_N\|^2=\frac{S_2}{44},\qquad
\frac{q_N(f_T\Omega_N)}{\|f_T\Omega_N\|^2}
=\frac{88M_2}{9S_2}.
$$

Here $S_2>0$: its vanishing polynomial is not identically zero, so its zero set cannot carry a nonzero absolutely continuous probability measure. This is a well-defined trial in the rotation type relevant to a quadrupole probe. It is not the bounded fixed probe stipulated in #71, and it does not establish a singleton spectral weight.

## Annular tail criterion

Let

$$
T(R)=\mu_N\{r\ge R\}.
$$

For $L>0$, use a radial ramp $h$ equal to zero below $R$, linear on $[R,R+L]$, and equal to one above $R+L$. Equation (1) and the two regions on which $h$ is constant give

$$
\frac12\int|\nabla h|^2\,d\mu_N
=\frac{T(R)-T(R+L)}{2L^2},
\qquad
\operatorname{Var}_{\mu_N}(h)
\ge(1-T(R))T(R+L).
$$

Thus, whenever the denominator is positive,

$$
\lambda_{\mathrm{sc},N}
\le\frac{T(R)-T(R+L)}
{2L^2(1-T(R))T(R+L)}.
\tag{9}
$$

In particular, if there are $R_j\to\infty$ and a fixed $\eta>0$ with

$$
T(2R_j)\ge\eta T(R_j)>0,
\tag{10}
$$

then $\lambda_{\mathrm{sc},N}=0$. The centered normalized vectors

$$
\psi_j=\frac{(h_j-\mu_N(h_j))\Omega_N}
{\sqrt{\operatorname{Var}_{\mu_N}(h_j)}}
$$

are exact gauge-invariant trial vectors, orthogonal to $\Omega_N$, with energy tending to zero. The upper-tail bound supplied by (2) does not establish the lower ratio (10).

## Radial capacity criterion

Let $w(r)\,dr$ be the radial pushforward of $\mu_N$, and let $m$ be a median. Assume the inverse density is locally integrable on the intervals considered, and put

$$
I(m,R)=\int_m^R\frac{ds}{w(s)}.
$$

The energy-minimizing radial ramp between $m$ and $R$ is

$$
h_R(r)=
\begin{cases}
0,&r\le m,\\
I(m,r)/I(m,R),&m<r<R,\\
1,&r\ge R.
\end{cases}
$$

It has form energy $1/(2I(m,R))$. Its variance is at least $T(R)/2$, since the set below the median has probability at least one half. Therefore

$$
\lambda_{\mathrm{sc},N}\le\frac1{T(R)I(m,R)}.
\tag{11}
$$

Divergence of $T(R)I(m,R)$ along a sequence is another explicit sufficient condition for zero scalar gap. It can detect a low-density radial bottleneck even when the simpler dyadic tail ratio is small.

For illustration of compatibility with (2), a radial density with $w(r)\sim Cr^{-\beta}$, $\beta>1$, has

$$
T(R)I(m,R)\sim\frac{R^2}{(\beta-1)(\beta+1)}\longrightarrow\infty.
$$

Taking $\beta>6$ gives all moments of order below five, while the scalar gap is still zero. This is a conditional tail calculation, not an asserted asymptotic for the BFSS zero mode.

## Exponential moment forced by a positive gap

Suppose $\lambda=\lambda_{\mathrm{sc},N}>0$. For $r_L=\min(r,L)$ define $M_L(t)=\int e^{tr_L}\,d\mu_N$. The bounded radial multiplier $e^{tr_L/2}$ is gauge invariant. Poincaré and its gradient bound give

$$
\left(1-\frac{t^2}{8\lambda}\right)M_L(t)
\le M_L(t/2)^2.
\tag{12}
$$

For $0<t<\sqrt{8\lambda}$, iterate (12). Since the first moment of $r$ is finite by (2), this yields uniformly in $L$

$$
\log M_L(t)
\le t\,\mu_N(r_L)
+\sum_{j=0}^{\infty}2^j
\left[-\log\left(1-\frac{t^2}{8\lambda4^j}\right)\right]
\le t M_1+
\frac{t^2}{4\lambda(1-t^2/(8\lambda))}.
$$

Monotone convergence proves (3). Equivalently, if

$$
\alpha_*=
\sup\left\{t\ge0:\int e^{tr}\,d\mu_N<\infty\right\},
$$

then

$$
\lambda_{\mathrm{sc},N}\le\frac{\alpha_*^2}{8}.
\tag{13}
$$

In particular, proving $\alpha_*=0$ would settle the zero-gap question for the scalar ansatz. Neither the accepted uniqueness theorem nor the inverse-square exterior estimate establishes $\alpha_*=0$.

## Limitation

The full BFSS continuum reaching zero does not identify the Rayleigh infimum on the special vectors $f\Omega_N$. That scalar family is not an invariant subspace of the Hamiltonian: [ground-transform-coupling.md](ground-transform-coupling.md) proves that a compact radial multiplier already creates a normal spinor component, and no positive eigenvector is a radial multiple of $\Omega_N$. [Ground-transform.md](ground-transform.md) records the full Berry compression and a complementary gauge-curvature obstruction. Conversely, zero scalar gap would construct low-energy trial vectors but would not turn their spectral measure into positive point spectrum.

The present definite BFSS output is finite moments through every order below five and the normalized scalar trial (8). The later [quadrupole ground-lift theorem](quadrupole-ground-lift.md) proves that no nonzero homogeneous quadratic multiplier $f_T\Omega_N$ is itself an exact eigenvector, while leaving possible atomic weight of its spectral measure open. A zero scalar gap still needs actual tail or radial-capacity information such as (10), divergence in (11), or absence of exponential moments in (13). No such BFSS tail statement is inferred from supersymmetry alone here.
