# A realizable well limitation of the joint gauge comparison

Batch-97 update: the [irreducible balanced-fiber construction](core-irreducible-fiber-inertia.md) gives an actual cap-two witness with full rescaled inertia gap at least $81/40$ and normalized distance greater than one from every nontrivial block profile. Its optimized joint multiplication potential is below $-8/5$, uniformly below $-3/2$ on a fixed native-cap neighborhood. The full orbit kinetic cost is retained, and neither proper-color retention nor a low-energy spatial source is inferred.

**Batch 88 continuation.** The [projected well theorem](core-surviving-joint-well.md) shows that this actual witness survives sufficiently small color-Casimir deletion. Exact projected first and second Yukawa moments give strict negativity on an explicit interval without assuming the projected density is quasifree. The true physical compressed heat and source occupation remain open.

The joint color-Casimir and Yukawa-square potential in the [ambient gauge comparison](core-gauge-orbit-fisher.md), equations (27)--(28), remains strictly negative on an actual full-Fock density at the scalar well scale. The witness retains the actual inertia, and the optimization allows every real scalar calibration parameter. The two fermion operators are never assumed to commute.

More precisely, there are native tuples and normalized pure quasifree vectors with $|y_N|^2\to3$, $U_N(y_N)\to4$, and $\Phi_N(y_N)\psi_N=(-2U_N+O(h_N))\psi_N$, for which the optimized joint comparison potential has expectation at most $-139477/112640+o(1)$. Thus positivity of that multiplication potential cannot supply the missing well exclusion. This does not rule out a spectral or heat gain from the full comparison operator with its retained kinetic energy, and it does not construct a low-energy BFSS source. These batch-86 conclusions await independent review.

## Native convention and comparison

Use the full $16d_N$ Majoranas, both fermion parities, and the native normalization

$$
\begin{gathered}
d_N=N^2-1,\qquad h_N=d_N^{-1},\qquad
\delta_N=(Nd_N)^{-1/2},\\
U_N(y)=\frac{d_N}{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
\Phi_N(y)=\mathcal Q\!\left(
\delta_N\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{y_i}\right),\\
\mathcal Q(A)=\frac14\sum_{r,s}c_rA_{rs}c_s,
\qquad
G_a=\mathcal Q(I_{16}\otimes\operatorname{ad}_{t_a}),
\qquad C_G=\sum_aG_a^2.
\end{gathered}
\tag{1}
$$

Write $r=|y|$, $\Lambda_y=R_y^TR_y$ for the actual color inertia, $\mathfrak a_y=(d_N/N)\|\Lambda_y\|$, and

$$
\mathcal D_y=240I-\frac{9C_G}{Nd_N}-\frac{\Phi_N(y)^2}{r^2}
\succeq0,
\qquad
\gamma_N=\frac{(9-2h_N)^2}{4}.
\tag{2}
$$

For $0\le\theta<1$ and a real gauge-invariant scalar $u(y)$, the accepted comparison is

$$
L_D\ge(1-\theta)(-h_N^2\Delta_D)+\mathcal M_{\theta,u}(y),
\qquad
\mathcal M_{\theta,u}
=2U_N+2\Phi_N+\theta\left[
\frac{\gamma_N}{r^2}I+2u\Phi_N-u^2\mathfrak a_y^2\mathcal D_y
\right].
\tag{3}
$$

The limit $\theta=1$ will also be included in the pointwise optimization. Allowing it only makes that optimization more favorable.

## Eight-direction Gaussian witness

First work at color rank $m$, with $d_m=m^2-1$. Let $x_1,\ldots,x_8$ have independent real traceless Hermitian coordinates of variance $v/d_m$, and set $x_9=0$. Take $v=3/8$. The elementary Gaussian identities give

$$
\mathbb E|x|^2=8v=3,
\qquad
\mathbb EU_m(x)=28v^2=\frac{63}{16}.
\tag{4}
$$

The exact Wick enumeration in the [Gaussian adjoint-Clifford calculation](core-gaussian-dirac-moment.md) applies with eight spatial labels. If

$$
\mathcal Y_m=\sqrt{d_m/m}\sum_{i=1}^8
\gamma_i\otimes\operatorname{ad}_{x_i},
\qquad
G_m(x)=-\min\sigma(\Phi_m(x))
=\frac1{4d_m}\operatorname{Tr}|\mathcal Y_m|,
\tag{5}
$$

the normalized even moments are

$$
\begin{aligned}
\frac{\mathbb E\operatorname{Tr}\mathcal Y_m^2}{16d_m}&=16v,\\
\frac{\mathbb E\operatorname{Tr}\mathcal Y_m^4}{16d_m}&=416v^2,\\
\frac{\mathbb E\operatorname{Tr}\mathcal Y_m^6}{16d_m}&=12992v^3,\\
\frac{\mathbb E\operatorname{Tr}\mathcal Y_m^8}{16d_m}
&=\left(451584+\frac{21504}{m^2}\right)v^4.
\end{aligned}
\tag{6}
$$

These are finite-rank formulas. In the existing integer enumeration, the raw polynomials for orders one through four are respectively $16m^2-16$, $416m^2-416$, $12992m^2-12992$, and $451584m^2-430080-21504m^{-2}$. Dividing by $d_m$ proves (6).

Use the same globally valid minorant

$$
P(z)=\frac{1176334640z-47542065z^2+1059144z^3-8720z^4}
{2604341376}\le\sqrt z\qquad(z\ge0).
\tag{7}
$$

Its accepted exact factorization proves the inequality on the entire half-line. Substitution of (6) gives

$$
\mathbb EG_m\ge4\sqrt v\left(c_8-\frac{69760}{968877m^2}\right),
\qquad
c_8=\frac{277076299}{81385668}.
\tag{8}
$$

The [scalar-well concentration proof](core-scalar-balance-well.md) applies unchanged after omitting the ninth matrix: $\operatorname{Var}|x|^2=16v^2/d_m$, $\operatorname{Var}G_m\le32v/d_m$, $\operatorname{Var}U_m=O(d_m^{-1})$, and the aggregate cap $\|\sum_i x_i^2\|^{1/2}<M/\sqrt m$ holds with probability tending to one for sufficiently large fixed $M$. Its estimates depend on an upper bound for the number of summands, so retaining eight only decreases that bound. Chebyshev and a diagonal choice therefore give deterministic tuples $x^{(m)}$ satisfying

$$
\begin{gathered}
|x^{(m)}|^2\longrightarrow3,
\qquad U_m(x^{(m)})\longrightarrow\frac{63}{16},\\
\liminf G_m(x^{(m)})\ge\sqrt6\,c_8,
\qquad
\left\|\sum_i(x_i^{(m)})^2\right\|^{1/2}<\frac M{\sqrt m}.
\end{gathered}
\tag{9}
$$

For example, take deviations of order $d_m^{-1/4}$ in the three concentration conditions. Their failure probabilities tend to zero, while (8) fixes the required one-sided ground bound.

## Color-block embedding at the scalar well

Choose $m=m_N$ with

$$
\frac{m_N}{N}\longrightarrow\alpha:=\frac{63}{64},
\qquad
y_i^{(N)}=x_i^{(m_N)}\oplus0_{N-m_N}
\quad(1\le i\le8),
\qquad y_9^{(N)}=0.
\tag{10}
$$

These are actual traceless Hermitian $N\times N$ matrices. Their radius and quartic energy obey the exact relations

$$
|y^{(N)}|^2=|x^{(m_N)}|^2\longrightarrow3,
\qquad
U_N(y^{(N)})
=\frac{d_Nm_N}{Nd_{m_N}}U_{m_N}(x^{(m_N)})
\longrightarrow4.
\tag{11}
$$

The one-particle subspace $\mathbb R^{16}\otimes\mathfrak{su}(m_N)$ is reducing for the embedded field. Keeping only its nonnegative trace-norm contribution gives

$$
G_N(y^{(N)})
\ge\sqrt{\frac{m_Nd_{m_N}}{Nd_N}}\,
G_{m_N}(x^{(m_N)}),
\qquad
\liminf G_N\ge\sqrt{6\alpha^3}\,c_8
>\frac{81}{10}>8.
\tag{12}
$$

The exact squared margin in (12) is

$$
6\alpha^3c_8^2-\left(\frac{81}{10}\right)^2
=\frac{62839616943657459}{86800884668825600}>0.
\tag{13}
$$

The aggregate cap in (9) remains a fixed native cap after embedding, since $m_N/N\to\alpha>0$. Consequently the one-mode spacings of the actual $\Phi_N$ are bounded by $\Lambda/d_N$ for a fixed $\Lambda$. The complete finite-Fock occupation argument in the scalar-well note then supplies an actual eigenlevel

$$
\mu_N=-2U_N(y^{(N)})+\varepsilon_N,
\qquad
0\le\varepsilon_N\le\Lambda/d_N,
\qquad \mu_N\longrightarrow-8.
\tag{14}
$$

All off-block color modes and every zero mode remain in the full fermion space. Dropping their nonnegative trace-norm contribution in (12) is only a lower bound on the full ground magnitude; it is not a replacement of the Fock space.

## A balanced eigenvector with small color moment

Let $\Gamma=\gamma_9\otimes I_{d_N}$. In the real Majorana basis it is a real symmetric involution with $8d_N$ eigenvalues of each sign. Since $y_9=0$, the Hermitian imaginary-skew one-particle field $J_N$ and the color generators $A_a=I_{16}\otimes\operatorname{ad}_{t_a}$ satisfy

$$
\Gamma J_N\Gamma=-J_N,
\qquad
\Gamma A_a\Gamma=A_a.
\tag{15}
$$

In the real $\Gamma$ eigenspace decomposition, $J_N=i\left(\begin{smallmatrix}0&B\\-B^T&0\end{smallmatrix}\right)$ with square real $B$. A real singular-value decomposition of $B$ pairs one positive-$\Gamma$ direction with one negative-$\Gamma$ direction in every canonical fermion plane. This also pairs the zero singular directions, so no zero-mode gap or kernel regularity is required.

Every occupation choice in these canonical planes is a pure quasifree eigenvector of $\Phi_N$, and its Hermitian covariance $K$ satisfies

$$
K^2=I,
\qquad \Gamma K\Gamma=-K.
\tag{16}
$$

In particular choose the occupation in (14), and call its vector $\psi_N$. Equations (15)--(16) give $\operatorname{Tr}(A_aK)=0$, hence $\langle G_a\rangle_{\psi_N}=0$ for every color generator. The exact pure quasifree Wick variance and $\sum_aA_a^2=2NI_{16d_N}$ now imply

$$
\begin{aligned}
\langle C_G\rangle_{\psi_N}
&=\sum_a\operatorname{Var}_{\psi_N}G_a
=\frac1{16}\sum_a\|[A_a,K]\|_{\rm HS}^2\\
&\le\frac14\sum_a\operatorname{Tr}A_a^2
=8Nd_N.
\end{aligned}
\tag{17}
$$

Thus the actual full-Fock density $\rho_N=|\psi_N\rangle\langle\psi_N|$ obeys

$$
c_N:=\frac{\operatorname{Tr}\rho_NC_G}{Nd_N}\le8,
\qquad
\operatorname{Tr}\rho_N\Phi_N=\mu_N,
\qquad
\operatorname{Tr}\rho_N\Phi_N^2=\mu_N^2\longrightarrow64.
\tag{18}
$$

This is a realizable joint moment statement. No commutation between $C_G$ and $\Phi_N$ has been used.

## Actual inertia and scalar-calibration optimization

For every tuple, the color Casimir gives $\operatorname{Tr}\Lambda_y=2Nr^2$, hence $\mathfrak a_y\ge2r^2$. The embedded tuple permits a slightly sharper bound: restrict the inertia quadratic form to its $\mathfrak{su}(m_N)$ color subspace. Its trace there is $2m_Nr^2$, so

$$
\mathfrak a_{y^{(N)}}
\ge\frac{2d_Nm_Nr^2}{Nd_{m_N}}
\longrightarrow\frac6\alpha.
\tag{19}
$$

Only a lower bound on the actual largest inertia eigenvalue is being used. It follows from its realized active color block, with no scalar upper-cap substitution.

Set $b_N=\mathfrak a_{y^{(N)}}^2\operatorname{Tr}(\rho_N\mathcal D_{y^{(N)}})$. Equations (18)--(19) give

$$
\begin{aligned}
\operatorname{Tr}(\rho_N\mathcal D_{y^{(N)}})
&=240-9c_N-\frac{\mu_N^2}{r^2}
\ge168-\frac{\mu_N^2}{r^2},\\
\liminf\operatorname{Tr}(\rho_N\mathcal D_{y^{(N)}})
&\ge\frac{440}{3},\\
\limsup\frac{\mu_N^2}{b_N}
&\le\frac{64}{(6/\alpha)^2(440/3)}
=\frac{2\alpha^2}{165}
=\frac{1323}{112640}.
\end{aligned}
\tag{20}
$$

The denominator is strictly positive for sufficiently large $N$. For every real $u$, completing its scalar square gives

$$
2u\mu_N-u^2b_N\le\frac{\mu_N^2}{b_N}.
\tag{21}
$$

Therefore the full joint fiber potential from (3) satisfies

$$
\boxed{
\limsup_{N\to\infty}\ \sup_{\substack{u\in\mathbb R\\0\le\theta\le1}}
\operatorname{Tr}\bigl(\rho_N\mathcal M_{\theta,u}(y^{(N)})\bigr)
\le-8+\frac{27}{4}+\frac{1323}{112640}
=-\frac{139477}{112640}<0.
}
\tag{22}
$$

Indeed, the bracket multiplying $\theta$ has positive optimized value, so its most favorable value is attained at $\theta=1$. The coarser universal inertia bound $\mathfrak a_y\ge2r^2$ already gives the simpler constant $-5/4+2/165=-817/660$.

If the unused kinetic fraction in (3) is subsequently replaced by its scalar Hardy lower bound, its added potential is $(1-\theta)\gamma_N/r^2$. The same argument gives exactly the bound (22), since the total Hardy term is then $\gamma_N/r^2$ and the remaining optimized gain is at most $\theta\mu_N^2/b_N$. Thus that additional scalar use of the kinetic fraction also fails to make the joint fiber potential positive.

For each fixed sufficiently large $N$, this failure persists on a full-dimensional open neighborhood of $y^{(N)}$. Keep the fixed Fock vector $\psi_N$ there: its moments, the radius, the quartic energy, and the largest inertia eigenvalue are continuous, while the denominator in (20) stays positive. The optimized expectation is consequently continuous and remains negative on a small neighborhood. The construction is therefore not merely a claim about a measure-zero eight-direction slice. No rank-uniform size or heat mass of these neighborhoods is asserted.

## Consequence and scope

For any choice of the scalar calibration, the minimum eigenvalue of the comparison potential is at most its expectation in $\rho_N$. Equation (22) hence excludes a uniform nonnegative matrix-potential estimate near the stated well based on (3), even with its joint $C_G$ and $\Phi^2$ dependence and actual inertia intact. Independent lower bounds on the two operators are not the source of this limitation: the witness already realizes both moments in one density.

The construction does not control spatial derivatives of a balanced eigenvector section, does not produce a physical covariant source, and does not bound the complete comparison heat trace from below. A method that keeps the unused kinetic energy, exploits spatial variation of the joint eigenspaces, or estimates the exact weighted covariance denominator from the gauge-density theorem may still obtain a stronger result. The original finite-mass positive point-spectrum question remains unresolved.

## Provenance and check

The own-unit entry was reread in full for batch 86. The ambient gauge comparison, the Gaussian Wick formula and global minorant, the scalar-well concentration argument, and the pure quasifree variance formula are accepted own-unit inputs. The new eight-direction coefficients were supplied in focused coordination with the Gaussian-moment branch and checked by calling `moment_polynomial(p, 8)` in the existing integer script for $1\le p\le4$. Exact rational arithmetic separately checked (8), (13), and the constants in (20)--(22). The color-block embedding, the zero-mode-compatible occupation choice, and the joint-potential limitation are the new argument. The Markdown style skill is applied. No old proof, shared metadata, other research unit, forum, AGENTS2.md, or commit was changed.
