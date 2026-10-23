# Thermal memory in the actual fermion heat path

**Batch 81 update.** The [exact polar-flow theorem](core-thermal-polar-flow.md) and [actual entropy anti-concentration theorem](core-thermal-entropy-anti-concentration.md) extend the extensive entropy estimate to every fixed native time without the small-time polar expansion. The [actual scalar balance well](core-scalar-balance-well.md) shows that their stated explicit $\epsilon_*$ certificate is too small to overcome the scalar heat exponent on that well. This limits that proved certificate, not the true chronological entropy or its additional polar loss.

## Result

The chronological full-fermion trace has an exact entropy loss relative to the instantaneous scalar free-energy bound. The loss survives arbitrarily fine time subdivision. It compares each instantaneous Gibbs state with a positive Gaussian state determined by the preceding part of the actual path, rather than comparing neighboring time slices and losing the estimate as their separation tends to zero.

For the native BFSS heat on a bounded capped domain, this entropy has an explicit lower bound in terms of the path's deviation from its past average. A Brownian-bridge small-ball estimate then gives a rank-uniform extensive penalty on the good paths and an explicit exponentially small absolute remainder. No fermion gap, frozen sea, commuting time evolution or independent state is assumed.

This is a batch-80 forward derivation, pending independent review. It strengthens the moving-fermion scalar comparison developed in [the actual heat note](core-moving-fermion-heat.md). It does not prove that the resulting complete heat trace is small enough to exclude the original finite-mass point spectrum.

## Exact changing-Schatten identity

Let $V_s$ be a continuous Hermitian matrix path on $0\le s\le\beta$ acting on a finite-dimensional fermion space. Define the actual chronological propagator by

$$
T_s'=-V_sT_s,\qquad T_0=I,\qquad
Z_s=\operatorname{Tr}e^{-\beta V_s},\qquad
\rho_s=Z_s^{-1}e^{-\beta V_s}.
\tag{1}
$$

The path may subsequently be an actual continuous Brownian bridge. At this stage it is deterministic. Since $T_s$ is invertible, put

$$
p_s=\frac{\beta}{s},\qquad
\sigma_s=\frac{(T_sT_s^*)^{p_s/2}}
{\operatorname{Tr}(T_sT_s^*)^{p_s/2}},
\qquad
\mathcal E_\beta[V]=\frac1\beta\int_0^\beta
D(\sigma_s\Vert\rho_s)\,ds.
\tag{2}
$$

Here $D(\sigma\Vert\rho)=\operatorname{Tr}\sigma(\log\sigma-\log\rho)$ is the ordinary relative entropy. Every state in (2) is strictly positive. The exact identity and its trace consequence are

$$
\boxed{
\begin{aligned}
\log\|T_\beta\|_1
&=\frac1\beta\int_0^\beta\log Z_s\,ds-\mathcal E_\beta[V],\\
|\operatorname{Tr}T_\beta|
&\le
\exp\left[\frac1\beta\int_0^\beta\log Z_s\,ds
-\mathcal E_\beta[V]\right].
\end{aligned}
}
\tag{3}
$$

The last step is the trace-norm inequality; the chronological trace is not identified with its trace norm. Any polar-factor cancellation remains an additional possible loss.

To prove (3), set $S_s=T_sT_s^*$, $N_s=\operatorname{Tr}S_s^{p_s/2}$ and $F_s=p_s^{-1}\log N_s$. Differentiation under the finite-dimensional trace uses $S_s'=-V_sS_s-S_sV_s$ and gives

$$
\begin{aligned}
F_s'
&=\frac{p_s'}{p_s^2}\operatorname{Tr}\sigma_s\log\sigma_s
-\operatorname{Tr}\sigma_sV_s\\
&=\frac1\beta\left[S(\sigma_s)-\beta\operatorname{Tr}\sigma_sV_s\right]
=\frac1\beta\left[\log Z_s-D(\sigma_s\Vert\rho_s)\right].
\end{aligned}
\tag{4}
$$

Indeed $p_s'/p_s^2=-1/\beta$. The noncommuting derivative of $S_s^{p_s/2}$ causes no missing term: the derivative of its trace is $(p_s/2)\operatorname{Tr}S_s^{p_s/2-1}S_s'$ at fixed exponent, and cycling the trace evaluates the two products in $S_s'$. The exponent derivative is the displayed logarithmic term.

The initial limit is $F_s\to0$ as $s\downarrow0$, since $\|T_s\|$ and $\|T_s^{-1}\|$ are $e^{O(s)}$ and the dimension factor in the Schatten norm is $\dim(\mathcal F)^{s/\beta}$. Integrating (4) proves (3). Relative-entropy nonnegativity follows directly from the finite-dimensional Gibbs variational inequality, or by scalar Jensen in the eigenbases of its two density matrices. Thus the new term cannot weaken the usual chronological Hölder bound.

## Full Gaussian state and one-particle entropy

Now take $V_s$ to be the actual quadratic Majorana fermion operator, with no scalar part. Write $m=16d$ for the number of real Majorana generators $c_a=\sqrt2\psi_a$, so $\{c_a,c_b\}=2\delta_{ab}$ and $\dim\mathcal F=2^{m/2}$. For a purely imaginary Hermitian antisymmetric matrix $G$, use

$$
\mathcal Q(G)=\frac14\sum_{a,b}c_aG_{ab}c_b,\qquad
\varrho_G=\frac{e^{-\mathcal Q(G)}}{\mathcal Z(G)},\qquad
\mathcal F(G):=\log\mathcal Z(G)
=\frac12\operatorname{Tr}\log\!\left(2\cosh(G/2)\right).
\tag{5}
$$

Every trace after the last equality is on the $m$-dimensional one-particle space. A real orthogonal block diagonalization of $-iG$ reduces (5) to the product of the two-level partition functions $2\cosh(\kappa_j/2)$. Its covariance is

$$
C_G=(I+e^G)^{-1},\qquad
(C_G)_{ab}=\frac12\operatorname{Tr}_{\mathcal F}
\left(\varrho_Gc_bc_a\right).
\tag{6}
$$

Let $G_s$ be the actual thermal generator, defined by $\beta V_s=\mathcal Q(G_s)$. The memory state $\sigma_s$ in (2) is also Gaussian. There is an explicit positive-polar formula for its generator. Define the one-particle matrix $R_s$ by $T_sc_aT_s^{-1}=(R_s)_{ab}c_b$. Then

$$
R_s'=R_sG_s/\beta,\qquad R_0=I,\qquad
\widehat G_s=\frac{\beta}{2s}\log(R_s^*R_s),
\qquad
\boxed{\sigma_s=\varrho_{\widehat G_s}.}
\tag{7}
$$

The order in the differential equation is essential. With column Majorana components, conjugation acts by an antihomomorphism: the matrix for a product $T_1T_2$ is $R_2R_1$. The CAR give $R_s^TR_s=I$, and adjunction gives $R_{T_s^*}=R_s^*$. Thus the one-particle action of $T_sT_s^*$ is $R_s^*R_s$.

For completeness, the positive logarithm in (7) is in the required quadratic Lie algebra. Conjugation by a positive matrix is positive and self-adjoint on Hilbert–Schmidt operator space, and it leaves the Majorana span invariant here. Thus $R_s^*R_s$ is positive Hermitian as well as complex orthogonal. Its logarithm is Hermitian and antisymmetric. The Gaussian operator having that conjugation action agrees with $T_sT_s^*$ up to a positive scalar, because the full Clifford module is irreducible. The scalar is one: both logarithms have zero full-Fock trace, since $V_s$ is traceless and $\det T_s=1$. Taking the power in (2) proves (7). No many-body inverse or spectral gap is used.

The exact relative entropy has either of the one-particle forms

$$
\begin{aligned}
D(\varrho_G\Vert\varrho_K)
&=\mathcal F(K)-\mathcal F(G)
+\frac12\operatorname{Tr}(K-G)C_G\\
&=\frac12\operatorname{Tr}\big[
C_G(\log C_G-\log C_K)
+(I-C_G)(\log(I-C_G)-\log(I-C_K))\big].
\end{aligned}
\tag{8}
$$

To see the first identity, use $\operatorname{Tr}_{\mathcal F}\varrho_G\mathcal Q(K)=\frac12\operatorname{Tr}KC_G$, which follows from (6) and antisymmetry. Subtract the two Gaussian logarithms. The second identity follows by substituting $G=\log(I-C_G)-\log C_G$. These are formulas for the entire Fock states, with the factor $1/2$ removing the particle-hole duplication.

Strong scalar convexity under the trace gives the useful bounds

$$
\boxed{
\begin{aligned}
D(\varrho_G\Vert\varrho_K)
&\ge\|C_G-C_K\|_{\mathrm{HS}}^2,\\
D(\varrho_G\Vert\varrho_K)
&\ge
\frac{\|G-K\|_{\mathrm{HS}}^2}{16\cosh^2(L/2)}
\quad\text{if }\|G\|,\|K\|\le L.
\end{aligned}
}
\tag{9}
$$

For the first line, the scalar function $a\log a+(1-a)\log(1-a)$ has second derivative at least four on $(0,1)$, and (8) is one-half its trace Bregman divergence. For the second, $\frac12\log(2\cosh(a/2))$ has second derivative at least $[8\cosh^2(L/2)]^{-1}$ on $[-L,L]$. Its trace Bregman divergence is the first line of (8), because its derivative differs from $-C_G/2$ only by the constant identity contribution on traceless directions. Integrating the trace Hessian along the segment from $G$ to $K$ proves (9); the eigenbasis divided differences give the same scalar lower bound on every Hessian entry. The estimates are extensive one-particle estimates, not exponentially weak full-density Hilbert–Schmidt bounds.

If $\sup_{0\le u\le s}\|G_u\|\le L$, the evolution in (7) gives singular values of $R_s$ between $e^{-sL/\beta}$ and $e^{sL/\beta}$. Consequently

$$
\boxed{\|\widehat G_s\|\le L.}
\tag{10}
$$

Thus the same cap controls the current and memory states without any one-particle gap.

## Past-average comparison with a retained noncommuting error

Put $\theta=s/\beta$ and abbreviate $G(\theta)=G_{\beta\theta}$. Suppose $\sup_\theta\|G(\theta)\|\le L$. Define

$$
\overline G_\theta=\frac1\theta\int_0^\theta G(a)\,da,
\qquad
\widehat G_\theta=\frac1{2\theta}\log(R_{\beta\theta}^*R_{\beta\theta}).
\tag{11}
$$

The positive polar logarithm is generally not the past average. The following rigorous estimate keeps their difference:

$$
\boxed{
\|\widehat G_\theta-\overline G_\theta\|_{\mathrm{HS}}
\le\frac43 e^{4L}\sqrt m\,\theta^2L^3,
\qquad0<\theta\le1.
}
\tag{12}
$$

Here is a direct Dyson proof, avoiding a formal Magnus truncation. Write $R=I+A_1+A_2+\cdots$, where $A_1=\int_0^\theta G(a)\,da$ is Hermitian and $\|A_j\|\le a^j/j!$ for $a=\theta L$. Hermiticity of the input gives $A_2+A_2^*=A_1^2$. Therefore $R^*R$ and $e^{2A_1}$ have identical terms through degree two. The sums of all terms of degree at least three in either expression are at most $(4/3)e^{2a}a^3$ in operator norm. Hence

$$
\|R^*R-e^{2A_1}\|_{\mathrm{HS}}
\le\frac83e^{2a}\sqrt m\,a^3.
\tag{13}
$$

Both positive matrices have smallest eigenvalue at least $e^{-2a}$. The resolvent integral for their logarithms therefore bounds the Hilbert–Schmidt logarithm difference by $e^{2a}$ times (13). Division by $2\theta$ proves (12). The cancellation of degree two is exact; the third-order remainder still contains the full noncommuting chronology.

Combining (9), (10), (12), and $\|v+w\|^2\ge\frac12\|v\|^2-\|w\|^2$ gives

$$
\boxed{
\mathcal E_\beta[V]
\ge
\frac1{16\cosh^2(L/2)}
\left[
\frac12\int_0^1\|G(\theta)-\overline G_\theta\|_{\mathrm{HS}}^2\,d\theta
-\frac{16}{45}e^{8L}mL^6
\right].
}
\tag{14}
$$

The error uses $\int_0^1\theta^4\,d\theta=1/5$. Since the left side is nonnegative, the positive part of the right side is also a lower bound. Formula (14) is useful at small bounded $L$; no smallness is needed for its validity.

## Actual native normalization

Use the original native variables

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad \beta=td,\qquad
\mathscr H_D=-h^2\Delta+2U+2\Phi
\tag{15}
$$

on a bounded actual Dirichlet domain $D$. Suppose

$$
D\subset\left\{y:\ |y|\le R,\quad
\tau(y)\le M_0/\sqrt N\right\},
\qquad R,M_0>0.
\tag{16}
$$

For the actual path $y(\theta)$, take $V_{\beta\theta}=2\Phi(y(\theta))$. The fixed Majorana convention identifies the thermal generator with $2\beta\delta A_{y(\theta)}$ up to a fixed sign and orthogonal convention. Only its invariant identities are used:

$$
\begin{gathered}
\|G(\theta)\|\le L:=12tM_0,\\
\|G_z\|_{\mathrm{HS}}^2
=128\,\frac{\beta^2}{d}|z|^2
=128t^2d\,|z|^2,\\
\mathcal V[y]
=\int_0^1\left|y(\theta)-\frac1\theta\int_0^\theta y(a)\,da\right|^2\,d\theta.
\end{gathered}
\tag{17}
$$

The second identity uses the full $16d$-dimensional adjoint-Clifford trace $\operatorname{Tr}A_z^2=32N|z|^2$. The first uses the accepted color-cap bound $\|A_y\|\le6M_0/\sqrt N$ and $\sqrt d/N\le1$.

Since $m=16d$, (14) becomes the actual path estimate

$$
\boxed{
\frac{\mathcal E_\beta[2\Phi(y)]}{d}
\ge
\frac1{\cosh^2(L/2)}
\left[
4t^2\mathcal V[y]
-\frac{16}{45}e^{8L}L^6
\right]_+.
}
\tag{18}
$$

The past average in (17) is taken in the original Cartesian matrix coordinates. The estimate retains every direction and fermionic mode. No projection onto an instantaneous sea has been made.

## Exact heat path and a controlled small-ball remainder

Define the full instantaneous free energy and scalar comparison operator by

$$
\mathfrak F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},
\qquad
W_\beta(y)=2U(y)-\beta^{-1}\mathfrak F_\beta(y),
\qquad
\mathscr L_{\beta,D}=-h^2\Delta_D+W_\beta.
\tag{19}
$$

For a standard $n=9d$ dimensional Brownian bridge $B_\theta$ on $[0,1]$, let

$$
Y_\theta=x+\sqrt{2\beta}\,hB_\theta.
\tag{20}
$$

The bounded-domain matrix Feynman–Kac formula, followed by (3), gives the complete path upper bound

$$
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-\beta\mathscr H_D}
\le{}&(4\pi\beta h^2)^{-n/2}
\int_D dx\,
\mathbb E\left[
\mathbf1_{\{Y\subset D\}}
\exp\left(
-\beta\int_0^1W_\beta(Y_\theta)\,d\theta
-\mathcal E_\beta[2\Phi(Y)]
\right)\right].
\end{aligned}
}
\tag{21}
$$

The path restriction is the actual Dirichlet killing event. The potential, free energy and entropy all use the same path. The matrix path factor can have a polar or phase loss; (21) bounds its absolute trace and never treats it as a scalar positive evolution. Dropping only the entropy recovers the scalar heat trace $\operatorname{Tr}e^{-\beta\mathscr L_{\beta,D}}$.

There is an explicit small-ball estimate for the path variance in (17). For a one-dimensional standard bridge put $U_\theta=B_\theta-\theta^{-1}\int_0^\theta B_a\,da$. Cauchy–Schwarz gives

$$
\int_0^1U_\theta^2\,d\theta
\ge3\left(\int_0^1\theta U_\theta\,d\theta\right)^2,
\qquad
\int_0^1\theta U_\theta\,d\theta
=\int_0^1(2\theta-1)B_\theta\,d\theta.
\tag{22}
$$

The last Gaussian has variance $1/180$. For example, writing the bridge as $W_\theta-\theta W_1$ turns it into the Wiener integral with coefficient $a-a^2-1/6$, whose squared integral is $1/180$. The $n$ coordinate copies are independent. Since the constant endpoint $x$ cancels from $\mathcal V$,

$$
\mathcal V[Y]\ge\frac{t}{30d}\chi^2_{9d}.
\tag{23}
$$

Here the right side is the actual sum of squares of these independent bridge functionals; (23) is a coupling inequality, not a claim of equality in law for the entire variance. In particular, for $0<c<3/10$, define

$$
a_c=\frac{10c}{3},\qquad
I(c)=\frac92\left(a_c-1-\log a_c\right)>0.
\tag{24}
$$

The elementary lower-tail bound obtained from $\mathbb E e^{-\lambda\chi_n^2}=(1+2\lambda)^{-n/2}$ gives, uniformly over $x$,

$$
\boxed{\mathbb P\{\mathcal V[Y]<ct\}\le e^{-dI(c)}.}
\tag{25}
$$

This is an unconditioned bridge bound. The conditioning and scalar weight in (21) are not asserted to preserve that probability. Instead the bad contribution is bounded absolutely, as follows.

Suppose

$$
\eta_{t,c}:=\frac{4ct^3-\frac{16}{45}e^{8L}L^6}
{\cosh^2(L/2)}>0.
\tag{26}
$$

On the good event, (18) supplies $\mathcal E_\beta\ge d\eta_{t,c}$. On the bad event use $U\ge0$ and the full Clifford bound

$$
\mathfrak F_\beta(y)
\le8d\log2+8\sqrt2\,\beta R
\quad(y\in D).
\tag{27}
$$

The actual domain volume is at most $(2\pi eR^2/n)^{n/2}$, by a Gaussian majorant of its containing ball. Equations (21), (25) and (27) therefore prove the unconditional native heat estimate

$$
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-td\mathscr H_D}
\le{}&e^{-d\eta_{t,c}}\operatorname{Tr}e^{-td\mathscr L_{td,D}}\\
&+\exp\left\{
d\left[
8\log2+8\sqrt2\,tR
+\frac92\log\frac{eR^2}{18t}
-I(c)
\right]\right\}.
\end{aligned}
}
\tag{28}
$$

All constants are explicit and independent of rank. The second term does not use a lower bound on the probability that a bridge stays in $D$, so the theorem also applies to thin or irregular Dirichlet subdomains.

The parameter range is nonempty at fixed $R,M_0$. For example, choose $c=t^2$ and then take fixed $t>0$ sufficiently small. One has $c<3/10$,

$$
\eta_{t,t^2}=4t^5+O_{M_0}(t^6)>0,
\qquad
8\log2+8\sqrt2\,tR+\frac92\log\frac{eR^2}{18t}-I(t^2)
=\frac92\log t+O_R(1)\longrightarrow-\infty.
\tag{29}
$$

Thus an extensive loss relative to the moving-fermion scalar trace is available with an exponentially small absolute remainder at a sufficiently short fixed native time. The trace on the first line of (28) remains the complete scalar comparison; its size is not replaced by one, a free heat factor, or the frozen pressure determinant.

## Scope and provenance

The exact temporal loss is the relative entropy in (2), and the Gaussian formula (8) keeps the whole fermion state. Its lower bound (18) compares the actual history with its past average while paying a rigorous noncommuting polar-logarithm remainder. The Brownian estimate controls the bad path contribution without changing the physical source or asserting typicality under an unproved conditioned measure.

Neither (21) nor (28) establishes a negative complete heat exponent for the source required by the original finite-mass problem. The remaining scalar heat, its actual observation, and any external child or center factors still have to be controlled. The result also supplies no amplitude-injectivity or point-atom claim.

The exact own-unit ENTRY was read in full. The argument uses the accepted full-Clifford normalization, adjoint trace, native color cap and bounded-domain heat framework at their stated scope. The changing-Schatten identity, Gaussian entropy formula, positive-polar remainder and bridge small-ball computation are derived here. No external source or numerical certificate is a premise. No forum, partner material, other research unit, AGENTS2.md, shared metadata edit or commit is part of this work.
