# Two-temperature cover of the thermal balance set

Batch 82 continuation: the [clipped quadratic dual](core-joint-clipped-dual-heat.md) now combines the frozen mismatch gain with an extensive chronological entropy loss in a valid upper bound for the genuine penalized heat on each buffered native domain. The [exact auxiliary-noise representation](core-balance-noise-representation.md) gives a separate retained-phase interface; its [noise-memory limitation](core-joint-noise-memory-limit.md) shows why taking noise absolute values cannot supply a new fixed extensive gain at $\kappa=o(d)$. The [bounded-variable-dual scalar-well calculation](core-linear-dual-instability.md#bounded-variable-dual-on-the-scalar-well) also quantifies the remaining certificate loss: at least one branch of this finite cover retains scalar energy $-5/4+o(1)$, while the clipped entropy threshold obeys $\epsilon_*/\tau\le1/(20000r_0^2)$. Its frozen gain is already included in that scalar reference, so the displayed joint certificate still cannot close every well branch. This is not a lower bound on the true matrix heat, and no actual source capture in the well is inferred.

Two fixed native temperatures suffice to cover a capped annulus by regions where the finite-Fock balance penalty has a strictly extensive normalization deficit. The thermal mean moves by a uniform amount between the two temperatures, even when arbitrarily many one-particle modes are soft or zero. A finite scalar partition selects the appropriate temperature without localizing all matrix coordinates to a small ball.

At one fixed temperature there is a real matching regime: if the scalar offset cancels the thermal excitation mean to order $d^{-1/2}$, a quadratic penalty with $\kappa=o(d)$ gives only a polynomial factor. A uniform normal approximation proves this assertion for the actual finite-Fock product law. This is a statement about that scalar occupation distribution, not about Gaussian evolution of the quartic-in-fermions penalized Hamiltonian.

The two-temperature result removes this particular finite-Fock matching obstruction. The full spatial heat can still outweigh both normalization deficits. The [companion source construction](core-balance-temperature-source.md) retains the actual source and complete heat factors. This batch-81 derivation uses the accepted normalization in [the balance-penalized heat calculation](core-balance-penalized-heat.md); new mathematical conclusions await independent review. The own-unit entry was read in full. No other research unit, forum, or `AGENTS2.md` was accessed.

## Complete finite-Fock law

Keep

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\Phi=h\sum_{j=1}^{8d}\lambda_j(n_j-\tfrac12),\qquad
E=h\sum_j\lambda_jn_j,\qquad
B=b_0+E,\qquad b_0=2U-G,
\tag{1}
$$

where $G=(h/2)\sum_j\lambda_j$ and all zero-frequency slots remain. On the actual capped annulus assume

$$
0<x_-\le x=|y|\le x_+,\qquad
0\le\lambda_j(y)\le\Lambda,\qquad
\frac1d\sum_j\lambda_j^2=16x^2.
\tag{2}
$$

The constants in (2) are fixed independently of rank. For the doubled Yukawa factor $e^{-2t\Phi}$ at $t=\tau d$, the occupations are independent Bernoulli variables with

$$
p_j(\tau)=\frac1{1+e^{2\tau\lambda_j}},\qquad
\mu_\tau=\mathbb E_\tau E=\frac1d\sum_j\lambda_jp_j,
\qquad
v_\tau=d\operatorname{Var}_\tau(E)
=\frac1d\sum_j\lambda_j^2p_j(1-p_j).
\tag{3}
$$

Thus the scalar thermal mean of $B$ is

$$
m_\tau=b_0+\mu_\tau
=2U-G_\tau,
\qquad
G_\tau=\frac1{2d}\sum_j\lambda_j\tanh(\tau\lambda_j).
\tag{4}
$$

The moment and cap give the uniform estimates

$$
\boxed{\quad
4x_-^2\operatorname{sech}^2(\tau\Lambda)
\le v_\tau\le4x_+^2,
\qquad
\partial_\tau\mu_\tau=
\partial_\tau m_\tau=-2v_\tau.
\quad}
\tag{5}
$$

No lower bound on an individual nonzero frequency appears. The positive aggregate variance follows directly from the complete second moment and the upper cap.

## A gap-free mismatch estimate

Write $X=E-\mu_\tau$. Each centered summand $d^{-1}\lambda_j(n_j-p_j)$ has range length $\lambda_j/d$. Its logarithmic moment function has second derivative at most $\lambda_j^2/(4d^2)$ under every real tilt. Integrating twice from zero and summing gives

$$
\log\mathbb E_\tau e^{sX}
\le\frac{s^2}{8d^2}\sum_j\lambda_j^2
\le\frac{2x_+^2s^2}{d}.
\tag{6}
$$

Optimizing scalar Chernoff bounds for both signs proves

$$
\boxed{\qquad
\mathbb P_\tau(|E-\mu_\tau|\ge a)
\le2\exp\left[-\frac{da^2}{8x_+^2}\right].
\qquad}
\tag{7}
$$

For $\kappa>0$ let the exact finite-Fock penalty factor be

$$
q_\kappa(\tau d;y)
=\mathbb E_{\tau,y}e^{-\tau d\kappa B^2}.
\tag{8}
$$

If $|m_\tau(y)|\ge a>0$, split at $|B|=\delta$, where $0<\delta<a$. On $|B|\ge\delta$ the penalty is at most $e^{-\tau d\kappa\delta^2}$. The complementary event requires a one-sided fluctuation of $E-\mu_\tau$ by at least $a-\delta$, in the direction opposite to the sign of $m_\tau$. The one-sided version of (7) therefore gives $q_\kappa\le e^{-\tau d\kappa\delta^2}+e^{-d(a-\delta)^2/(8x_+^2)}$. Equating the two exponents gives $\delta=a/[1+\sqrt{8\tau\kappa}\,x_+]$, hence

$$
\boxed{\quad
q_\kappa(\tau d;y)\le2e^{-d c(\tau,\kappa,a)},\qquad
c(\tau,\kappa,a)=
\frac{\tau\kappa a^2}{(1+\sqrt{8\tau\kappa}\,x_+)^2}>0.
\quad}
\tag{9}
$$

Both positive and negative thermal mismatch are covered. Equation (9) uses the exact unpenalized quadratic Fock law; it makes no quasifree assertion about the penalized state.

## The matching regime at one temperature

Fix $\tau>0$. Define

$$
S=\sum_j\lambda_j(n_j-p_j),\qquad
\sigma^2=dv_\tau,\qquad
W=S/\sigma,\qquad
a_d=\sqrt d\,m_\tau.
\tag{10}
$$

The independent centered summands satisfy

$$
\sum_j\mathbb E|\lambda_j(n_j-p_j)|^3
\le\Lambda\sum_j\lambda_j^2p_j(1-p_j)
=\Lambda\sigma^2.
\tag{11}
$$

Apply [Raič, arXiv:1802.06475v3, Theorem 1.1](https://arxiv.org/html/1802.06475v3). Its one-dimensional case bounds the difference of the probability of every interval and that of the standard normal by $58\sum_j\mathbb E|\lambda_j(n_j-p_j)/\sigma|^3$. Hence the error here is at most $58\Lambda/\sqrt{dv_\tau}$. This is the only external probabilistic input.

The level sets of $w\mapsto\exp[-\tau\kappa(\sqrt{v_\tau}w+a_d)^2]$ are intervals. Integrating their probability differences over the level parameter gives, uniformly in $\kappa\ge0$ and $m_\tau\in\mathbb R$,

$$
\boxed{\quad
\left|q_\kappa(\tau d;y)-Q_\kappa(\tau d;y)\right|
\le\frac{58\Lambda}{\sqrt{dv_\tau}},
\quad}
\tag{12}
$$

where a direct Gaussian integral gives

$$
Q_\kappa(\tau d;y)
=\frac{\exp\left[-\dfrac{\tau\kappa d m_\tau^2}
{1+2\tau\kappa v_\tau}\right]}
{\sqrt{1+2\tau\kappa v_\tau}}.
\tag{13}
$$

No limiting frequency distribution, arithmetic nonlattice condition, or spectral gap is assumed. Lattice atoms are included in (12). The estimate is absolute; it is not useful as a relative approximation when its Gaussian term is exponentially small.

On the matching tube $|m_\tau|\le A/\sqrt d$, however, (5) implies $Q_\kappa\ge C_A(1+\kappa)^{-1/2}$ with $C_A>0$ independent of rank. Thus for any sequence $\kappa_d=o(d)$,

$$
\boxed{\quad
q_{\kappa_d}=Q_{\kappa_d}
\left[1+O_A\left(\sqrt{\frac{1+\kappa_d}{d}}\right)\right],
\qquad |m_\tau|\le\frac A{\sqrt d}.
\quad}
\tag{14}
$$

For sufficiently large rank its logarithm is therefore

$$
\begin{aligned}
-\log q_{\kappa_d}
={}&\frac12\log(1+2\tau\kappa_dv_\tau)
+\frac{\tau\kappa_d d m_\tau^2}{1+2\tau\kappa_dv_\tau}\\
&+O_A\left(\sqrt{\frac{1+\kappa_d}{d}}\right).
\end{aligned}
\tag{15}
$$

For fixed $\kappa$ the deficit is order one. For $\kappa_d\to\infty$ with $\kappa_d=o(d)$ it is $\tfrac12\log\kappa_d+O_A(1)$. In particular the scalar free-energy barrier $-(\tau d)^{-1}\log q_{\kappa_d}$ vanishes in this regime. The actual source bound $\langle B^2\rangle=O(d^{-1})$ by itself does not impose a variance scale smaller than the thermal one in (3), so it does not bypass this matching calculation. The allowed source cost of growing $\kappa$ is recorded in the preceding balance-penalized heat note and is not omitted here.

## A uniform two-temperature separation

Choose fixed $0<\tau_1<\tau_2<\infty$ and set

$$
v_*=4x_-^2\operatorname{sech}^2(\tau_2\Lambda),\qquad
\Delta=\frac{8x_-^2}{\Lambda}
[\tanh(\tau_2\Lambda)-\tanh(\tau_1\Lambda)]
\ge2(\tau_2-\tau_1)v_*>0,
\qquad m_i=m_{\tau_i}.
\tag{16}
$$

Integrating (5) at each actual center proves

$$
\boxed{\qquad m_1(y)-m_2(y)\ge\Delta.\qquad}
\tag{17}
$$

Consequently no center can lie in both tubes $|m_i|<\Delta/2$. This is a uniform separation for all actual frequency lists satisfying (2), including lists with soft and zero modes. Very large fixed temperatures can make $\Delta$ small; no rank-independent numerical strength beyond (16) is asserted.

## Scalar regularity and finite partition

The relevant scalar means are uniformly Lipschitz on the capped domain. To make the rank cancellation explicit, let $\widehat A_y$ be the Hermitian one-particle matrix with eigenvalues $\pm\lambda_j(y)$ and the accepted linear normalization

$$
\|\widehat A_y-\widehat A_{y'}\|_{\rm HS}^2
=32d\,|y-y'|^2,
\qquad
G_\tau(y)=\frac1{4d}\operatorname{Tr}f_\tau(\widehat A_y),
\qquad f_\tau(u)=|u|\tanh(\tau|u|).
\tag{18}
$$

The scalar derivative obeys $|f_\tau'|\le2$. The ordered-eigenvalue trace-norm bound and the dimension $16d$ then give

$$
|G_\tau(y)-G_\tau(y')|
\le\frac2{4d}\|\widehat A_y-\widehat A_{y'}\|_1
\le8\sqrt2\,|y-y'|.
\tag{19}
$$

If $\operatorname{Lip}(U)\le L_U$ on the native cap, then

$$
\operatorname{Lip}(m_i)\le L_m:=2L_U+8\sqrt2.
\tag{20}
$$

This bound is independent of rank and of the two fixed temperatures. One may use local Lipschitz extensions across the existing buffered cap; no derivative of an occupation projection is taken.

Choose a smooth $\vartheta:\mathbb R\to[0,\pi/2]$ equal to zero on $(-\infty,\Delta/4]$ and to $\pi/2$ on $[\Delta/2,\infty)$, with $|\vartheta'|\le C/\Delta$. Define

$$
\chi_1(y)=\sin\vartheta(m_1(y)),\qquad
\chi_2(y)=\cos\vartheta(m_1(y)).
\tag{21}
$$

Then

$$
\boxed{\begin{gathered}
\chi_1^2+\chi_2^2=1,\qquad
\sum_i|\nabla\chi_i|^2\le C L_m^2/\Delta^2,\\
\chi_1\ne0\ \Longrightarrow\ m_1>\Delta/4,\qquad
\chi_2\ne0\ \Longrightarrow\ m_2<-\Delta/2.
\end{gathered}}
\tag{22}
$$

For an original native domain $D$ obeying (2), take the genuine buffered subdomains

$$
D_i=D\cap\{|m_i|>\Delta/8\},\qquad i=1,2.
\tag{23}
$$

Each $\chi_i$ has a positive scalar buffer from the added boundary of $D_i$. The original native boundary of $D$ remains. Applying (9) on the whole $D_i$ gives the uniform finite-Fock bound

$$
\boxed{\quad
q_\kappa(\tau_i d;y)\le2e^{-dc_i},\qquad
c_i=\frac{\tau_i\kappa\Delta^2}
{64(1+\sqrt{8\tau_i\kappa}\,x_+)^2}>0,
\qquad y\in D_i.
\quad}
\tag{24}
$$

The scalar partition commutes with $B$ and all pointwise functions of $B$. It changes the actual state only through the established scalar native product rule. The companion source note carries out the complete two-row energy, Gram, depletion and covariance accounting at the two different heat times. Equations (21)–(24) alone are not a source count or a spatial heat bound.

## Radial geometry of one matching set

There is a useful additional exact identity. Matrix scaling makes $U$ homogeneous of degree four and every $\lambda_j$ homogeneous of degree one. With the Euler derivative $\mathcal D=y\cdot\nabla$, differentiation of (4) gives

$$
\mathcal D m_\tau
=8U-G_\tau-2\tau v_\tau
=4m_\tau+3G_\tau-2\tau v_\tau.
\tag{25}
$$

The scalar inequality $u\operatorname{sech}^2u\le\tanh u$ for $u\ge0$ implies $2\tau v_\tau\le G_\tau$. On a matching center $m_\tau=0$ this proves

$$
\boxed{\qquad
\mathcal D m_\tau\ge2G_\tau=4U.
\qquad}
\tag{26}
$$

Thus a noncommuting matching level is transverse to radial scaling. This is not an extensive number of independent spatial constraints. In particular a single regular scalar level can leave all of its tangential directions available. The positive fixed-Fock rate in (24), or the radial transversality in (26), must still be combined with the complete native heat comparison; neither settles its sign.

## Remaining scope

The single-temperature matching formula (14)–(15) is uniform over the actual finite-Fock frequency lists on a capped annulus. Its Gaussian appears only as a normal approximation to a scalar sum of independent occupations in the unpenalized law. The two-temperature cover uses the exact mean derivative and a direct finite-Fock concentration estimate, so its extensive rate is independent of that approximation theorem.

The result gives a constructive finite scalar cover of all centers with a useful penalty at one of two fixed times. It does not prove that the complete penalized heat on either $D_i$ has a negative normalized logarithm. The companion [scalar-balance well](core-scalar-balance-well.md) exhibits a separate surviving negative scalar well for the relevant penalty range, even after a finite scalar partition. Thus the finite-Fock deficit is not automatically a sufficient bound for the spatially scalarized reference; the full joint heat retains information that this scalar upper comparison loses. Native spatial volume, kinetic and potential contributions, actual source covariance and any other retained child or environment still have to be controlled. The increasing-rank positive point-spectrum problem remains unresolved.
