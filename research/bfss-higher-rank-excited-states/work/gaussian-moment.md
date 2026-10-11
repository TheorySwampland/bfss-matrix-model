# Exact Gaussian moment for a determinant trial

Date: 2026-10-12. Status: exact algebraic derivation for the trial below, not independently reviewed. The result supplies matrix elements for a finite-dimensional SU(3) variational calculation; it does not establish a subthreshold state.

## Setup

Let $d=N^2-1\geq3$, $X\in\mathbb R^{9\times d}$, and

$$
z_i^a=x_{2i-1}^a+i x_{2i}^a,
\qquad Z=(z_i^a)_{1\leq i\leq3,\,1\leq a\leq d},
\qquad P_n(Z)=\det(ZZ^t)^n,
\qquad n\in\mathbb Z_{\geq0}.
$$

The polynomial is color SO($d$) invariant, harmonic in the real coordinates, and has degree $6n$. Write $\langle\cdot\rangle_{n,\alpha}$ for normalized integration against

$$
|P_n(Z)|^2e^{-\alpha|X|^2}\,dX,
\qquad \alpha>0.
$$

Set

$$
q=2n,\qquad D=d+q,\qquad K=3D,
\qquad A=ZZ^\dagger,\qquad B=ZZ^t,
\qquad T=\operatorname{tr}A,\qquad R_1=A_{11}.
$$

The three unused real spatial rows are independent centered Gaussians with covariance $(2\alpha)^{-1}I_d$.

## Result

The unnormalized norm is

$$
\boxed{
\int|P_n|^2e^{-\alpha|X|^2}\,dX
=\left(\frac\pi\alpha\right)^{9d/2}\alpha^{-6n}C_{n,d},
}
\tag{1}
$$

where

$$
C_{n,d}=64^n
(1)_n(3/2)_n(2)_n
((d-2)/2)_n((d-1)/2)_n(d/2)_n.
\tag{2}
$$

Here $(a)_n=a(a+1)\cdots(a+n-1)$ and $(a)_0=1$. Define the three real Gram-wedge contributions by active, mixed, and passive row pairs:

$$
W=W_a+W_c+W_p
=\sum_{I<J}\left(|x_I|^2|x_J|^2-(x_I\cdot x_J)^2\right).
$$

Their exact expectations are

$$
\boxed{
\begin{aligned}
\langle W_a\rangle&=\frac{3D[5(d-1)+4q]}{4\alpha^2},\\
\langle W_c\rangle&=\frac{9D(d-1)}{2\alpha^2},\\
\langle W_p\rangle&=\frac{3d(d-1)}{4\alpha^2}.
\end{aligned}}
\tag{3}
$$

For the actual quartic potential in the specified BFSS normalization,

$$
\boxed{\langle V_4\rangle=\frac N{d-1}\langle W\rangle.}
\tag{4}
$$

The same color averaging remains valid with a factor $R_1$, and

$$
\boxed{
\langle V_4R_1\rangle
=\frac{N}{3(d-1)\alpha}
\left[(K+2)\langle W_a\rangle
+(K+1)\langle W_c\rangle
+K\langle W_p\rangle\right].
}
\tag{5}
$$

In particular, for SU(3), $d=8$,

$$
\boxed{
\begin{aligned}
\langle V_4\rangle
&=\frac{9(8n^2+109n+336)}{14\alpha^2},\\
\langle V_4R_1\rangle
&=\frac{3(n+4)(24n^2+335n+1064)}{7\alpha^3},\\
\langle R_1\rangle&=\frac{2n+8}{\alpha},\\
\langle R_1^2\rangle&=\frac{(2n+8)(2n+9)}{\alpha^2},\\
\langle |X|^2\rangle&=\frac{6n+36}{\alpha},\\
\langle R_1|X|^2\rangle&=\frac{(2n+8)(6n+37)}{\alpha^2}.
\end{aligned}}
\tag{6}
$$

All expectations in (3)–(6) are normalized by (1).

## Derivation

### Row distribution

The polynomial transforms as $P_n(GZ)=\det(G)^{2n}P_n(Z)$ for every complex $3\times3$ matrix $G$. In the complex polar decomposition $Z=A^{1/2}U$, $UU^\dagger=I_3$,

$$
|P_n(Z)|^2=\det(A)^{2n}|\det(UU^t)|^{2n}.
$$

The second factor depends only on the Stiefel variable. Consequently, after its integration, the exact density of $A$ is the complex Wishart density proportional to

$$
\det(A)^{D-3}e^{-\alpha\operatorname{tr}A}\,dA.
$$

Equivalently, its Laplace transform is $\langle e^{-\operatorname{tr}(HA)}\rangle=\det(I+H/\alpha)^{-D}$ for $H\geq0$. Differentiating gives

$$
\langle T\rangle=\frac K\alpha,
\quad
\langle T^2\rangle=\frac{K(K+1)}{\alpha^2},
\quad
\langle\operatorname{tr}A^2\rangle=\frac{3D(D+3)}{\alpha^2},
\quad
\langle R_1^2\rangle=\frac{D(D+1)}{\alpha^2}.
\tag{7}
$$

In particular, $T$ has the gamma distribution with shape $K$ and rate $\alpha$. The full radius $|X|^2$ has the gamma distribution with shape $6n+9d/2$ and rate $\alpha$.

### Symmetric Gram moment

Work first at $\alpha=1$ in the Bargmann Gaussian inner product, where multiplication by $z_i^a$ is adjoint to $\partial_{z_i^a}$. Put

$$
\mathcal D_{ij}=\sum_a\partial_{z_i^a}\partial_{z_j^a},
\qquad E_{ij}=\sum_a z_i^a\partial_{z_j^a}.
$$

Direct differentiation on invertible $B$, followed by polynomial continuation, gives

$$
\mathcal D_{ij}P_n
=q(d+q-4)P_n(B^{-1})_{ij},
\qquad E_{ij}P_n=q\delta_{ij}P_n.
\tag{8}
$$

For completeness, differentiating $\partial_{z_i^a}P_n=qP_n(B^{-1}z^a)_i$ produces $q^2B^{-1}_{ij}$ from differentiating $P_n$, and $q(d-4)B^{-1}_{ij}$ from differentiating the remaining factor. This proves (8).

The oscillator commutator is

$$
\sum_{i,j}[\mathcal D_{ij},B_{ij}]
=12d+8\sum_iE_{ii}.
$$

Also $\sum_{ij}B_{ij}\mathcal D_{ij}P_n=3q(d+q-4)P_n$. Adjointness therefore yields

$$
\langle\operatorname{tr}BB^\dagger\rangle
=3q(d+q-4)+12d+24q
=3D(q+4).
$$

Restoring the scale gives

$$
\boxed{\langle\operatorname{tr}BB^\dagger\rangle
=\frac{3D(q+4)}{\alpha^2}.}
\tag{9}
$$

Let $S_a$ be the real color Gram matrix of the first six rows. Since

$$
S_a=\frac12(Z^\dagger Z+Z^t\overline Z),
\qquad
\operatorname{tr}S_a^2
=\frac12\operatorname{tr}A^2+\frac12\operatorname{tr}BB^\dagger,
$$

one has

$$
W_a=\frac12T^2-\frac14\operatorname{tr}A^2
-\frac14\operatorname{tr}BB^\dagger.
$$

Equations (7) and (9) give the first line of (3). For each passive row $y$,

$$
\mathbb E_y\sum_{I\leq6}
\left(|x_I|^2|y|^2-(x_I\cdot y)^2\right)
=\frac{d-1}{2\alpha}T.
$$

There are three such rows and three pairs of passive rows. This proves the remaining lines of (3).

### Color contraction

The specified generator normalization gives $f^{acd}f^{bcd}=2N\delta^{ab}$. On color two-forms, the quadratic form

$$
u\wedge v\longmapsto\frac12\|[u^at^a,v^bt^b]\|_{\mathrm{HS}}^2
$$

has trace $Nd/2$ on the $d(d-1)/2$ dimensional space $\Lambda^2\mathbb R^d$. Averaging this quadratic form under SO($d$) therefore yields $N/(d-1)$ times its Euclidean norm squared. For the BFSS values $d=3,8,15,\ldots$, $\Lambda^2\mathbb R^d$ is irreducible under SO($d$), so the trace determines the average. The density and $R_1$ are SO($d$) invariant. Summing the spatial pairs gives (4) and its version with an inserted $R_1$. For SU(2), the coefficient is one, consistently with the exact Gram-wedge potential used in the earlier trial.

### Sextic reduction

The active density is U(3) invariant, and $W_a$ is U(3) invariant. Thus insertion of $R_1$ is equivalent, after integration, to insertion of $T/3$. Homogeneity of the degree-four polynomial $W_a$, together with the gamma radial distribution, gives

$$
\langle R_1W_a\rangle
=\frac{K+2}{3\alpha}\langle W_a\rangle.
$$

The passive conditional average of $W_c$ is proportional to $T$, while that of $W_p$ is constant. Therefore

$$
\langle R_1W_c\rangle
=\frac{K+1}{3\alpha}\langle W_c\rangle,
\qquad
\langle R_1W_p\rangle
=\frac K{3\alpha}\langle W_p\rangle.
$$

This proves (5). The same full radial argument proves the last line of (6).

### Norm recursion

The rectangular symmetric-Gram differential identity is

$$
\det(\mathcal D_{ij})\det(B)^n
=b_{n,d}\det(B)^{n-1},
\qquad
b_{n,d}=\prod_{j=0}^2(2n+j)(2n+d-4+j).
\tag{10}
$$

An explicit way to check (10) uses the independent symmetric entries of $B$. Let $\nabla^s_{ii}=\partial_{B_{ii}}$ and $\nabla^s_{ij}=\tfrac12\partial_{B_{ij}}$ for $i\ne j$. On functions of $B$ the exact radial differential operator is

$$
\mathcal D_{ik}
=2d\nabla^s_{ik}
+4\sum_{j,l}B_{jl}\nabla^s_{ij}\nabla^s_{kl}.
\tag{11}
$$

Substitute (11) into

$$
\det\mathcal D
=\mathcal D_{11}\mathcal D_{22}\mathcal D_{33}
+2\mathcal D_{12}\mathcal D_{13}\mathcal D_{23}
-\mathcal D_{11}\mathcal D_{23}^2
-\mathcal D_{22}\mathcal D_{13}^2
-\mathcal D_{33}\mathcal D_{12}^2.
$$

Applying this expression to $\det(B)^n$ gives the product in (10); covariance fixes the remaining determinant power. Gaussian adjointness then implies $C_{n,d}=b_{n,d}C_{n-1,d}$, with $C_{0,d}=1$, which is (2). At $n=1,d=8$, the coefficient is $24\cdot336=8064$. The same value follows directly from Cauchy–Binet: the $\binom83=56$ squared $3\times3$ minors are mutually orthogonal in the Gaussian inner product, and each has squared norm $3!\,4!=144$.

The coefficient calculation in (10) also admits a finite exact polynomial check. At $B=I$, an operator of order at most six applied to $\det(B)^n$ is polynomial in $n$ of degree at most six. Applying (11) to the degree-six Taylor expansion of $\det(I+H)^n$, with symbolic $d$, gives the following values for $n=0,\ldots,6$:

$$
\begin{array}{c|l}
n&b_{n,d}\\\hline
0&0\\
1&24d(d-1)(d-2)\\
2&120d(d+1)(d+2)\\
3&336(d+2)(d+3)(d+4)\\
4&720(d+4)(d+5)(d+6)\\
5&1320(d+6)(d+7)(d+8)\\
6&2184(d+8)(d+9)(d+10)
\end{array}
$$

These seven exact values agree with the degree-six product in (10), proving the coefficient identity for every $n$. This finite calculation used rational arithmetic and symbolic polynomials in $d$ through `uv run --with sympy python`; it does not involve a fitted numerical ansatz.

## Variational use

For any fixed normalized fermion vector $v$, the normalized scalar-factor trial $P_ne^{-\alpha|X|^2/2}v$ has kinetic expectation

$$
\left\langle-\frac12\Delta\right\rangle
=\frac\alpha2\left(6n+\frac{9d}{2}\right).
$$

If the fermionic expectation of the Yukawa coefficient vanishes, its diagonal energy is this kinetic term plus (4). Formula (5) supplies the quartic matrix element when the squared norm of a second trial is proportional to $R_1|P_n|^2e^{-\alpha|X|^2}$. Establishing that relation for a chosen fermion vector, and evaluating the remaining Yukawa and kinetic matrix elements, requires the corresponding Clifford calculation; those claims are not assumed here.

## Two-row SU(2) variant

The same argument works with $m$ active complex rows, $m\leq d$, and $r=9-2m$ passive real rows. Keep $P_n=\det(ZZ^t)^n$, $q=2n$, $D=d+q$, and now $K=mD$. Then

$$
\begin{aligned}
\alpha^2\langle W_a\rangle
&=\frac{mD}{4}\left[(2m-1)(D-1)-q\right],\\
\alpha^2\langle W_c\rangle
&=\frac{rmD(d-1)}2,\\
\alpha^2\langle W_p\rangle
&=\frac{r(r-1)d(d-1)}8.
\end{aligned}
\tag{12}
$$

The potential average is still $N/(d-1)$ times their sum. The insertion rule replaces $3$ in (5) by $m$, and simplifies to

$$
\boxed{
\frac{\langle V_4R_1\rangle}{\langle R_1\rangle}
=\langle V_4\rangle
+\frac1{\alpha^2}\left(4N+\frac{N(m-1)q}{d-1}\right).
}
\tag{13}
$$

For SU(2), $d=3$, $m=2$, $r=5$, the exact scalar moment formulas are

$$
\begin{aligned}
\langle V_4\rangle&=\frac{4n^2+32n+54}{\alpha^2},\\
\frac{\langle V_4R_1\rangle}{\langle R_1\rangle}
&=\frac{4n^2+34n+62}{\alpha^2},\\
\langle R_1\rangle&=\frac{2n+3}{\alpha},\\
\left\langle-\frac12\Delta\right\rangle
&=\left(2n+\frac{27}{4}\right)\alpha.
\end{aligned}
\tag{14}
$$

For the highest fermion vector $v\in44^{\otimes3}$ of weight $(6,0,0,0)$, the separate Clifford calculation gives $\|B(X)v\|^2=16R_1$ and makes $B(X)v$ holomorphic linear in $z_1$. Consequently, the two trials $P_ne^{-\alpha|X|^2/2}v$ and $B(P_ne^{-\alpha|X|^2/2}v)$ have common exact physical type $(2n+6,2n,0,0)$. Their normalized form matrix is

$$
\begin{pmatrix}
(2n+27/4)\alpha+(4n^2+32n+54)\alpha^{-2}
&4\sqrt{(2n+3)/\alpha}\\
4\sqrt{(2n+3)/\alpha}
&(2n+29/4)\alpha+(4n^2+34n+62)\alpha^{-2}
\end{pmatrix}.
\tag{15}
$$

Here the potential is quartic multiplication and the notation $B$ in (15) is the Yukawa operator, not the symmetric Gram matrix used earlier. Odd spatial parity makes the Yukawa diagonal and the non-Yukawa off-diagonal entries vanish; holomorphy gives the kinetic shift $\alpha/2$.

At $n=3$ the type is $(12,6,0,0)$ and the matrix has entries

$$
a=\frac{51}{4}\alpha+186\alpha^{-2},\qquad
d=\frac{53}{4}\alpha+200\alpha^{-2},\qquad
b=12\alpha^{-1/2}.
$$

The explicit choice $\alpha=3$ gives the exact upper bound

$$
\boxed{
e_2(12,6,0,0)
\leq\frac{544}{9}-\frac{\sqrt{65233}}{36}
<53.350.
}
\tag{16}
$$

One-variable numerical optimization gives $\alpha\simeq3.008184392985$ and $53.3493383429533$; (16), rather than the numerical optimum, is the directly certified bound. When the branching calculation admits this internal type in a specified SU(3) channel, (16) is an upper bound on that channel threshold. It is not a lower bound and cannot by itself certify SU(3) binding.
