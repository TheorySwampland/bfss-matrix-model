# Full Casimir heat and native angular cost

The complete fermion representation has exponentially little dimension below a fixed small multiple of $N^3$ in color Casimir. Combining this representation estimate with the actual physical angular kinetic inequality gives a new $N^2$ heat penalty on every bounded native domain. A complementary orbit estimate records the extra gain available on a low quadratic-radius domain. The kinetic energy used to obtain either penalty is explicitly removed from the remaining free heat operator.

The resulting comparison keeps the full Yukawa heat factor and scalar potential, with all fermion components and both parities. It contains a new negative term in the counting exponent, together with the kinetic allocation and Hölder costs required to obtain it. No sign change of the optimized total exponent, uniform native rank bound, or resolution of the positive point-spectrum question is asserted. These sixty-sixth-batch derivations are pending independent review.

## Normalization

Use the full native normalization of [the accepted Casimir dynamics](core-casimir-native-dynamics.md) and [the coupled heat comparison](core-casimir-coupled-dynamics.md):

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
H=-h^2\Delta+2U+2\Phi,\qquad D_F=2^{8d}.
\tag{1}
$$

Let $\Omega\subset B_R\subset\mathbb R^n$ be a bounded gauge-invariant native open domain. Its physical Dirichlet form domain is the physical subspace of $H_0^1(\Omega;\mathcal F_N)$. The canonical energy is $H/2$. At each fixed $N$, the matrix and scalar potentials are bounded on this domain. Zero extension and physical smooth approximation implement every form comparison below; no smooth native boundary or Dirichlet supercharge is presumed.

The actual color representation and Casimir normalization are

$$
\mathcal F_N\cong\bigwedge(\mathbb C^8\otimes\mathrm{ad}_{\mathbb C}),
\qquad
C_F|_{V_\lambda}=c(\lambda),\qquad
c(\lambda)=\|\lambda\|_2^2+2\varrho\cdot\lambda,
\qquad \varrho_i=(N+1-2i)/2.
\tag{2}
$$

The highest weights occurring here are integral, have sum zero, and satisfy $\lambda_1\ge\cdots\ge\lambda_N$ and $|\lambda_i|\le8(N-1)$. Indeed every weight of the exterior representation is a sum of selected roots from eight copies of the adjoint representation; each coordinate can receive at most $8(N-1)$ positive and as many negative contributions. Highest weights are among these weights. The normalization is $c(\mathrm{ad})=2N$.

## Low Casimir dimension

Write $m_\lambda$ for the multiplicity of $V_\lambda$ in the full representation and $D_0$ for its singlet multiplicity. The accepted character and singlet estimate are

$$
\chi_F(g)=\det(1+\operatorname{Ad}_g)^8\ge0,
\qquad D_0=\int\chi_F(g)\,dg
\le CN^3D_F e^{-31N^2/25}.
\tag{3}
$$

Character orthogonality and $|\chi_\lambda(g)|\le\dim V_\lambda$ therefore imply

$$
0\le m_\lambda=\int\chi_F\overline{\chi_\lambda}\,dg
\le D_0\dim V_\lambda.
\tag{4}
$$

This estimates every matching color type; it does not project the fermion space onto singlets.

For $0<\epsilon$ and $0<b\le1$, suppose $c(\lambda)\le\epsilon N^3$. The type-$A$ Weyl dimension formula gives

$$
\log\dim V_\lambda
=\sum_{i<j}\log\left(1+\frac{\lambda_i-\lambda_j}{j-i}\right).
\tag{5}
$$

The formula and its determinant-shift extension to integral weights are stated in [Etingof et al., *Introduction to Representation Theory*, Theorem 4.63 and Proposition 4.64](https://math.mit.edu/~etingof/replect.pdf). Shifting all coordinates to make a partition does not change (5) or the associated $SU(N)$ dimension.

The elementary concave conjugate of $\log(1+u)$ is

$$
\log(1+u)\le\alpha u+L(\alpha),\qquad u\ge0,\quad\alpha>0,
\qquad
L(\alpha)=
\begin{cases}
-\log\alpha-1+\alpha,&0<\alpha<1,\\
0,&\alpha\ge1.
\end{cases}
\tag{6}
$$

Indeed the maximum of $\log(1+u)-\alpha u$ occurs at $u=\alpha^{-1}-1$ when $\alpha<1$ and at zero otherwise. Apply (6) to each pair with $u=(\lambda_i-\lambda_j)/(j-i)$ and $\alpha=(j-i)/(bN)$. Dominance and the exact root sum give

$$
\begin{aligned}
\log\dim V_\lambda
&\le\frac1{bN}\sum_{i<j}(\lambda_i-\lambda_j)
+\sum_{k=1}^{N-1}(N-k)L(k/(bN))\\
&\le\frac\epsilon b N^2
+N^2\int_0^1(1-s)L(s/b)\,ds\\
&=N^2\left(\frac\epsilon b+\frac b2-\frac{b^2}{12}\right).
\end{aligned}
\tag{7}
$$

The first sum is $2\varrho\cdot\lambda\le c(\lambda)$. For the second, the nonnegative function $(1-s)L(s/b)$ is decreasing on $0<s<1$ and zero for $s\ge b$; its right Riemann sum is bounded above by the integral. The logarithmic singularity at zero is integrable. Direct integration gives $b/2-b^2/12$. Thus no remainder or asymptotic assumption is used in (7).

Set

$$
B(\epsilon,b)=\frac\epsilon b+\frac b2-\frac{b^2}{12}.
\tag{8}
$$

There are at most $(16N+1)^N$ possible integral weight tuples in (2). Combining (3), (4), and (7) gives the complete finite-dimensional bound

$$
\boxed{\quad
\frac{\dim\mathbf1_{[0,\epsilon N^3]}(C_F)\mathcal F_N}{D_F}
\le CN^3(16N+1)^N
\exp\left[-\left(\frac{31}{25}-2B(\epsilon,b)\right)N^2\right].
\quad}
\tag{9}
$$

The stationary choice satisfies $\epsilon=b^2/2-b^3/6$ and gives $B=b-b^2/4$. In particular, choose

$$
\epsilon_* =\frac5{48},\qquad b_* =\frac12,\qquad
B(\epsilon_*,b_*)=\frac7{16},\qquad
\frac{31}{25}-2B(\epsilon_*,b_*)=\frac{73}{200}>\frac13.
\tag{10}
$$

The polynomial and $\exp[O(N\log N)]$ factors in (9) are smaller than $\exp[(73/200-1/3)N^2]$ for all sufficiently large $N$. Thus, for some fixed $N_0$,

$$
\boxed{\quad
\dim\mathbf1_{[0,\epsilon_*N^3]}(C_F)\mathcal F_N
\le D_F e^{-N^2/3},\qquad N\ge N_0.
\quad}
\tag{11}
$$

No claim about the size of $N_0$ is needed for the increasing-rank problem. This is an asymptotic dimension estimate for the complete representation, not a dynamical exclusion of low Casimir in an individual physical vector.

## Full Casimir heat

For every nonnegative increasing function $f$ on the Casimir spectrum and every $s\ge0$, define

$$
\mathfrak C_{N,f}(s)=D_F^{-1}\operatorname{Tr}_{\mathcal F_N}e^{-s f(C_F)}.
\tag{12}
$$

Splitting the actual trace at $\epsilon_*N^3$ and applying (11) proves

$$
\boxed{\quad
\mathfrak C_{N,f}(s)
\le\min\left\{1,e^{-N^2/3}+e^{-s f(\epsilon_*N^3)}\right\},
\qquad N\ge N_0.
\quad}
\tag{13}
$$

For example, $f(c)=c$ yields suppression of order $\exp[-c\min(N^2,sN^3)]$. Equation (9) can replace (11) whenever a variable cutoff $\epsilon$ gives a better tradeoff. All multiplicities, zero modes, and both parities remain in this trace.

The same dimension estimate gives a stronger direct bound for the linear Casimir heat trace. Put $P_N=\max\{1,CN^3(16N+1)^N\}$, with the constant from (3), and define

$$
\mathcal R(\tau)=
\begin{cases}
61\tau/300,&0\le\tau\le2,\\
31/25-2/\tau+2/(3\tau^2),&\tau\ge2.
\end{cases}
\tag{13a}
$$

Then, at every rank covered by (3),

$$
\boxed{\quad
D_F^{-1}\operatorname{Tr}e^{-\tau C_F/N}
\le\min\left\{1,P_N^{\min\{1,\tau/2\}}
 e^{-N^2\mathcal R(\tau)}\right\},\qquad \tau\ge0.
\quad}
\tag{13b}
$$

For $\tau\ge2$, take $b=2/\tau$ in (7), with $\epsilon=c(\lambda)/N^3$. It gives
$2\log\dim V_\lambda\le\tau c(\lambda)/N+(2/\tau-2/(3\tau^2))N^2$.
In the representation sum $\sum_\lambda m_\lambda\dim V_\lambda e^{-\tau c(\lambda)/N}$, use (4) and then this bound. The Casimir terms cancel, and the number of possible weights is bounded as before. This proves (13b) for $\tau\ge2$. The normalized trace is log convex in $\tau$, by ordinary scalar Hölder on its spectral measure. Interpolating its value one at zero with the bound at $\tau=2$ proves the first branch. This is interpolation of a finite spectral trace, not a dynamical interpolation of native spaces.

Since $\log P_N=O(N\log N)$ and $\mathcal R(\tau)>0$ for every fixed $\tau>0$, (13b) is a uniform leading $N^2$ entropy penalty at every fixed positive heat parameter in $C_F/N$. It is often sharper than using a single low-Casimir threshold in (13).

## Native kinetic allocation

The accepted angular Gauss inequality on physical vectors is

$$
-\Delta_{\mathbb S^{n-1}}\ge p_N(C_F),\qquad
p_N(c)=\frac{n-2}{18(N-1)}c+
\frac{c^2}{324(N-1)^2}.
\tag{14}
$$

For completeness, the mechanism is representation matching: degree-$l$ bosonic harmonics lie in the $l$-fold tensor power of nine adjoint copies; hence a matching fermion highest weight satisfies $\|\lambda\|_1\le2l$. The actual weight bound in (2) gives $c(\lambda)\le18(N-1)l$. Substitution into $l(l+n-2)$ proves (14). This argument uses the full physical space and its actual color action.

The radial Hardy inequality and $x=|y|\le R$ give

$$
K:=-h^2\Delta_\Omega^D
\ge\gamma_{N,R}+\frac{h^2}{R^2}p_N(C_F),
\qquad
\gamma_{N,R}=\frac{h^2(n-2)^2}{4R^2}.
\tag{15}
$$

On a domain with the additional actual support condition

$$
\rho^2=\left\|\sum_i(y_i/x)^2\right\|\le a^2,
\tag{16}
$$

there is a complementary orbit inequality

$$
K\ge\gamma_{N,R}+\frac{h^2}{4a^2R^2}C_F.
\tag{17}
$$

Indeed, the orbit inertia is $\Lambda_y=\sum_i\operatorname{ad}_{y_i}^*\operatorname{ad}_{y_i}$. For a Hermitian color vector $T$,

$$
\sum_i\|[T,y_i]\|_{\rm HS}^2
\le4\operatorname{Tr}\left(T^2\sum_i y_i^2\right)
\le4a^2R^2\|T\|_{\rm HS}^2.
\tag{18}
$$

The Gauss equation identifies the derivative along each orbit with the fermion generator. Minimizing the angular gradient subject to those derivatives gives the quadratic form with $\Lambda_y^+$; (18) bounds it below by $C_F/(4a^2R^2)$. Stabilizer directions annihilate physical vectors. Principal-orbit approximation and form closure extend the inequality without imposing a derivative on a singular stratum. The orbit and spherical estimates spend the same angular energy and are not added directly.

Choose $\kappa>0$, $\eta,\zeta\ge0$ with $\kappa+\eta+\zeta=1$, and set $\zeta=0$ when (16) is unavailable. Define

$$
\begin{aligned}
g_{N,R}&=(1-\kappa)\gamma_{N,R},\\
f_N(c)&=\frac{\eta h^2}{R^2}p_N(c)
+\frac{\zeta h^2}{4a^2R^2}c.
\end{aligned}
\tag{19}
$$

The orbit term is omitted when $\zeta=0$. Applying (15) to $\eta K$ and (17) to $\zeta K$ gives the genuine native form inequality

$$
\boxed{\quad
H_\Omega\ge\kappa K+g_{N,R}+f_N(C_F)+2U+2\Phi.
\quad}
\tag{20}
$$

This retains the fraction $\kappa K$ for the spatial heat calculation. In particular it does not insert a Casimir weight into the old heat trace while leaving its full kinetic energy untouched.

## Interacting heat comparison

Write

$$
Z_G(s)=\operatorname{Tr}_{\rm phys}e^{-sK},\qquad
k_s=(4\pi s h^2)^{-n/2},\qquad
\mathfrak Y_y(s)=D_F^{-1}\operatorname{Tr}_{\mathcal F_N}e^{-2s\Phi(y)}.
\tag{21}
$$

The full frequency identity is

$$
\mathfrak Y_y(s)=\prod_{j=1}^{8d}\cosh(s\delta_N\nu_j(y)),
\qquad \delta_N=(Nd)^{-1/2},
\qquad
\mathfrak Y_y(s)\le\cosh(\sqrt2s|y|/d)^{8d}.
\tag{22}
$$

For $\beta>0$, $q\ge1$, and $p>1$, write $p'=p/(p-1)$. Then the complete native heat trace satisfies

$$
\boxed{\begin{aligned}
\operatorname{Tr}_{\rm phys}e^{-\beta H_\Omega}
\le{}&e^{-\beta g_{N,R}}
Z_G(\kappa\beta)^{1-1/q}D_F^{1/q}
\mathfrak C_{N,f_N}(pq\beta)^{1/(pq)}\\
&\times\left[
k_{\kappa\beta}\int_\Omega e^{-2q\beta U(y)}
\mathfrak Y_y(p'q\beta)^{1/p'}\,dy
\right]^{1/q}.
\end{aligned}}
\tag{23}
$$

Here is a derivation retaining the order of every noncommuting operation. Min--max applied to (20), followed by Golden--Thompson on the full physical Hilbert space, bounds the heat trace by

$$
e^{-\beta g_{N,R}}
\int_\Omega e^{-2\beta U(y)}
\operatorname{Tr}\left[A_{\kappa\beta}(y)
 e^{-\beta(f_N(C_F)+2\Phi(y))}\right]dy,
\tag{24}
$$

where the diagonal kernel of the physical free heat operator obeys $0\le A_s(y)\le k_s I$ and $\int\operatorname{Tr}A_s=Z_G(s)$. These are the same kernel facts as in the accepted coupled heat comparison. Finite-dimensional trace Hölder in the spectral measure of the positive second factor, then spatial Hölder, bounds (24) by

$$
e^{-\beta g_{N,R}} Z_G(\kappa\beta)^{1-1/q}
\left[k_{\kappa\beta}\int_\Omega e^{-2q\beta U(y)}
\operatorname{Tr}e^{-q\beta(f_N(C_F)+2\Phi(y))}\,dy\right]^{1/q}.
\tag{25}
$$

Apply finite-dimensional Golden--Thompson at this stage, and then Schatten Hölder:

$$
\begin{aligned}
\operatorname{Tr}e^{-q\beta(f_N(C_F)+2\Phi(y))}
&\le\operatorname{Tr}\left(e^{-q\beta f_N(C_F)}e^{-2q\beta\Phi(y)}\right)\\
&\le\left(\operatorname{Tr}e^{-pq\beta f_N(C_F)}\right)^{1/p}
\left(\operatorname{Tr}e^{-2p'q\beta\Phi(y)}\right)^{1/p'}\\
&=D_F\mathfrak C_{N,f_N}(pq\beta)^{1/p}
\mathfrak Y_y(p'q\beta)^{1/p'}.
\end{aligned}
\tag{26}
$$

Substitution proves (23). The Golden--Thompson input is the same [Thompson inequality](https://www.math.cmu.edu/~af1p/Teaching/ATIRS/Papers/LRA/Thompson.pdf) used in the sixty-fifth batch. No commutation of $C_F$ and $\Phi$ is assumed. At fixed $N$ the fiber operators are finite dimensional; the semibounded kinetic version follows by its trace-class approximation. Both potentials are gauge covariant, so these comparisons preserve the complete physical space.

Any stronger actual estimate for the full frequency factor in (22), or for the integral containing $U$, can be inserted in (23). In particular the scalar potential remains in its original sign and with its actual coefficient.

## Rank scale

For general bounded $\Omega$, set $\zeta=0$, $\eta=1-\kappa>0$, and take $\beta=td$ with fixed $t>0$. Equations (13) and (19) give

$$
\begin{aligned}
\lim_{N\to\infty}f_N(\epsilon_*N^3)
&=\frac{1-\kappa}{R^2}
\left(\frac{\epsilon_*}{2}+\frac{\epsilon_*^2}{324}\right)
=:v_{\kappa,R}>0,\\
\limsup_{N\to\infty}\frac1d
\log\mathfrak C_{N,f_N}(pqtd)^{1/(pq)}
&\le-\mathcal V(\kappa,t,p,q;R),\\
\mathcal V(\kappa,t,p,q;R)
&=\max\left\{
\min\left\{\frac{1}{3pq},t v_{\kappa,R}\right\},
\frac1{pq}\mathcal R\left(\frac{pq t(1-\kappa)}{2R^2}\right)
\right\}.
\end{aligned}
\tag{27}
$$

The first bound inside the maximum follows from (13). For the second, use $f_N(c)\ge(1-\kappa)h^2(n-2)c/[18(N-1)R^2]$ in (13b); its rescaled heat parameter converges to $pq t(1-\kappa)/(2R^2)$. Thus the angular mechanism supplies an $N^2$ penalty without a low-radius capture hypothesis. In contrast, the orbit term alone has $f_N(\epsilon_*N^3)\asymp1/(Na^2)$: at $a\asymp N^{-1/3}$ its heat penalty has order $N^{5/3}$, and at $a\asymp N^{-1/2}$ it can have order $N^2$. On a nonempty domain, $\rho^2\ge1/N$, so the latter is the smallest possible quadratic-radius scale up to constants.

An explicit complete exponent displays the costs of (27). Retain the accepted functions

$$
\begin{aligned}
S_G(t,\ell;R)&=8\log2-\frac{31}{25}
+\frac{R^2\ell^2}{4t}-\frac92\ell
-9\log(1-e^{-\ell}),\\
S_B(t;R)&=\frac92\log\frac{eR^2}{18t},\qquad \ell>0.
\end{aligned}
\tag{28}
$$

For the native cutoff $E_N=\Lambda hN^{-4/3}$, the heat count $\operatorname{rank}\mathbf1_{[0,E_N]}(H_\Omega)\le e^{\beta E_N}\operatorname{Tr}e^{-\beta H_\Omega}$, (22), (23), ball volume, and the accepted physical free heat estimate imply

$$
\operatorname{rank}\mathbf1_{[0,E_N]}(H_\Omega)
\le\exp\{d[\mathcal S+o(1)]\},
\tag{29}
$$

where all displayed parameters are fixed and

$$
\boxed{\begin{aligned}
\mathcal S={}&\left(1-\frac1q\right)S_G(\kappa t,\ell;R)
+\frac1q\left[S_B(\kappa t;R)+8\log2
+\frac8{p'}\log\cosh(\sqrt2p'qtR)\right]\\
&-\frac{81t(1-\kappa)}{4R^2}
-\mathcal V(\kappa,t,p,q;R).
\end{aligned}}
\tag{30}
$$

The radial Hardy term in the second line is paid from the same allocated kinetic portion as in (20); it is not a second use of the free heat kinetic energy. The argument $\kappa t$ in both spatial factors and $p'qt$ in the Yukawa factor records the corresponding costs. The old comparison is recovered as a limiting choice $\kappa\uparrow1$, $p\to\infty$. A useful improvement requires comparing the complete expression, or retaining the sharper potential integral in (23); the negative Casimir term alone does not prove that $\mathcal S<0$.

## Provenance and remaining question

The character positivity, singlet integral bound, full frequency formula, and angular kinetic inequality are accepted own-unit inputs from the linked sixty-fourth and sixty-fifth-batch notes. The Weyl dimension formula was read from the primary MIT-hosted lecture text cited at (5) during this batch. The Casimir-constrained dimension estimate, full Casimir heat bound, and its native interacting comparison are the new derivations here. No spectral computation, finite-rank eigenstate construction, or other research unit is used in this note.

The next problem is quantitative and dynamical: combine the actual scalar-potential integral, spatial support of transferred rows, and the complete costs in (23) to control the surviving native count. Neither the small full-Fock fraction in (11) nor its heat use proves that an individual physical low-energy packet has small norm. The separate native Casimir dynamics supplies such a concentration statement where needed; the roles must remain distinct.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch Casimir frame and joint kinetic calculation](core-casimir-band-heat.md) gives exact original Gram, shrinking genuine Casimir bands with an error below mass order, and a stronger complete Gauss kinetic envelope. The full band--Yukawa trace and global useful heat exponent remain open.
