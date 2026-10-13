# Constant physical potential variance

For every $N\ge2$, the full potential variance has a uniform positive spherical average on every constant gauge-invariant fermion vector. Put $d=N^2-1$, $D=9d$, and use normalized measure $d\sigma$ on $S^{D-1}$. With the actual frame and notation of [Full charge potential variance](core-potential-variance.md#actual-frame), define

$$
\mu_N=\int v\,d\sigma=\frac{4N}{9d+2},\qquad
c_d=\frac{32d+78}{3(9d+4)}.
\tag{1}
$$

If $u$ is any constant gauge-singlet fermion vector, then

$$
\boxed{
\int\langle u,\overline B^2u\rangle\,d\sigma
\le c_d\mu_N\|u\|^2,\qquad
\int\langle u,S_Bu\rangle\,d\sigma
\ge(2-c_d)\mu_N\|u\|^2.
}
\tag{2}
$$

Here $c_d$ decreases with $d$, so

$$
c_d\le\frac{58}{31}<2,\qquad
2-c_d\ge\frac4{31},\qquad
c_d\longrightarrow\frac{32}{27}.
\tag{3}
$$

The estimate applies to the entire constant physical fermion space, with either fermion parity. It is a direct thirty-eighth-batch bound, pending independent review. It is not an exact formula for the averaged operator, and does not apply automatically to nonconstant common free-charge solutions or their Kelvin transforms.

## Gaussian reduction

Let $X_1,\ldots,X_9$ be independent standard real Gaussian vectors in the trace-orthonormal color algebra $\mathfrak{su}(N)\simeq\mathbb R^d$. Thus their covariance is $I_d$, rather than $I_d/2$. Let $f_{abc}$ be the completely alternating structure constants, normalized by

$$
\sum_{a,b}f_{abc}f_{abe}=2N\delta_{ce}.
\tag{4}
$$

Extend the actual coefficient $\overline B$ homogeneously to a cubic polynomial in $X$. The Clifford reduction from [Common kinetic highest weight](core-joint-highest-weight.md#vacuum-clifford-reduction) is an operator identity, independent of its subsequent vacuum evaluation:

$$
\overline B(X)=\frac18\mathcal J(\mathscr A(X)),\qquad
\mathcal J(A)=-\frac i2\theta^{\mathsf T}A\theta,
\tag{5}
$$

where

$$
\begin{aligned}
\mathscr A(X)&=\sum_{r=1}^9 C_r(X)\otimes\gamma^r
+\sum_{i<j<k}D_{ijk}(X)\otimes\gamma^{ijk},\\
C_r(X)&=\sum_{j\ne r}X_j\wedge[X_j,X_r]_{\mathfrak g},\\
D_{ijk}(X)&=X_i\odot[X_j,X_k]_{\mathfrak g}
-X_j\odot[X_i,X_k]_{\mathfrak g}
+X_k\odot[X_i,X_j]_{\mathfrak g}.
\end{aligned}
\tag{6}
$$

Here $x\wedge y=xy^{\mathsf T}-yx^{\mathsf T}$ and $x\odot y=xy^{\mathsf T}+yx^{\mathsf T}$. Each $C_r$ is skew, and each $D_{ijk}$ is symmetric. Spatial Gaussian parity gives zero covariance between distinct $C$ labels, between distinct $D$ labels, and between every $C$ and $D$ label. In particular all mixed terms vanish in $\mathbb E\mathcal J(\mathscr A)^2$.

Write

$$
(K_a)_{bc}=f_{bca},\qquad K(x)=\sum_a x_aK_a.
\tag{7}
$$

These are skew matrices satisfying $[y,x]_{\mathfrak g}=K(x)y$ and $\sum_a K_a^{\mathsf T}K_a=2NI_d$.

## Covariance bound

For a real skew color matrix $K$ and independent standard Gaussian vectors $x,y$, direct quadratic Gaussian contraction gives

$$
\begin{aligned}
\langle K,y\wedge[y,x]\rangle_{\rm HS}
&=2y^{\mathsf T}KK(x)y,\\
\mathbb E_y\langle K,y\wedge[y,x]\rangle_{\rm HS}
&=-2\langle K,K(x)\rangle_{\rm HS},\\
\operatorname{Var}_y\langle K,y\wedge[y,x]\rangle_{\rm HS}
&=8\|\operatorname{sym}(KK(x))\|_{\rm HS}^2.
\end{aligned}
\tag{8}
$$

Condition on $X_r=x$. The eight summands in $C_r$ are conditionally independent, so (8) proves the exact covariance decomposition

$$
\mathbb E\langle K,C_r\rangle_{\rm HS}^2
=64\sum_a\|\operatorname{sym}(KK_a)\|_{\rm HS}^2
+256\sum_a\langle K,K_a\rangle_{\rm HS}^2.
\tag{9}
$$

Because both factors are skew,

$$
\sum_a\|\operatorname{sym}(KK_a)\|_{\rm HS}^2
=2N\|K\|_{\rm HS}^2
-\frac14\sum_a\|[K,K_a]\|_{\rm HS}^2
\le\frac{3N}{2}\|K\|_{\rm HS}^2.
\tag{10}
$$

For the inequality, the last sum is the $\operatorname{SU}(N)$ Casimir form on $\Lambda^2\mathfrak g$. This representation has no trivial summand: an invariant skew endomorphism of the real adjoint representation is zero. All its irreducibles have root-lattice highest weight, and every nonzero dominant root-lattice weight has Casimir at least $2N$ in the normalization (4). An elementary verification is as follows. Write such a weight as $\lambda=(\lambda_1,\ldots,\lambda_N)\in\mathbb Z^N$, with decreasing entries and zero sum. Every proper partial sum is a positive integer; otherwise monotonicity and the zero total force all entries to vanish. Consequently

$$
\|\lambda\|^2\ge2,\qquad
2\langle\rho,\lambda\rangle
=2\sum_{k=1}^{N-1}\sum_{j=1}^k\lambda_j
\ge2(N-1),
\tag{11}
$$

and $C(\lambda)=\langle\lambda,\lambda+2\rho\rangle\ge2N$. Combining (9) and (10) gives

$$
\mathbb E\langle K,C_r\rangle_{\rm HS}^2
\le96N\|K\|_{\rm HS}^2
+256\sum_a\langle K,K_a\rangle_{\rm HS}^2.
\tag{12}
$$

For a real symmetric color matrix $H$, define the alternating tensor

$$
(f_H)_{abc}
=\sum_e\bigl(H_{ae}f_{ebc}+H_{be}f_{aec}+H_{ce}f_{abe}\bigr).
\tag{13}
$$

For three distinct spatial labels, (6) gives $\langle H,D_{ijk}\rangle=2f_H(X_i,X_j,X_k)$. Independence and (4) therefore imply

$$
\mathbb E\langle H,D_{ijk}\rangle_{\rm HS}^2
=4\|f_H\|^2
\le72N\|H\|_{\rm HS}^2.
\tag{14}
$$

The last bound uses the triangle inequality on the three terms in (13), each of squared norm $2N\|H\|_{\rm HS}^2$. The coefficient $72N$ is attained in (14) by a scalar $H$, but only its weaker upper bound $96N$ is needed below.

## Clifford and gauge bound

Put $m=16d$. If $F_j$ is an orthonormal Hilbert--Schmidt basis of the real skew $m\times m$ matrices, the Clifford spin representation gives

$$
\sum_j\mathcal J(F_j)^2=\frac{m(m-1)}{16}I.
\tag{15}
$$

Indeed each normalized elementary skew matrix has $\mathcal J(F_j)^2=I/8$, and there are $m(m-1)/2$ such matrices. The spin matrices $\gamma^r$ and $\gamma^{ijk}$ appearing in (6) are mutually Hilbert--Schmidt orthogonal, each of norm four. Therefore the normalized tensor coefficient matrices in (6) form part of an orthonormal skew-matrix basis. Equations (12)--(15) imply the operator inequality

$$
\mathbb E\mathcal J(\mathscr A)^2
\le16(96N)\frac{m(m-1)}{16}I
+256\sum_{r=1}^9\sum_{a=1}^d
\mathcal J(K_a\otimes\gamma^r)^2.
\tag{16}
$$

The last term is bounded on gauge-singlet vectors without estimating it by the full Clifford Casimir. For fixed $r$, let $P_\pm^r=(I\pm\gamma^r)/2$, both of rank eight, and put

$$
G_a^\pm=\mathcal J(K_a\otimes P_\pm^r).
\tag{17}
$$

The total gauge generator is $G_a^++G_a^-$. Hence a gauge-singlet vector $u$ satisfies

$$
\mathcal J(K_a\otimes\gamma^r)u=2G_a^+u.
\tag{18}
$$

The positive subspace contains eight real adjoint fermion copies. Its Clifford representation has no highest weight exceeding $8\rho$: for each positive root, its eight fermion modes contribute at most eight times one half of that root. More explicitly, all its weights are obtained from $8\rho$ by subtracting sums of positive roots, with zero-weight modes supplying only multiplicity. Thus the largest possible gauge Casimir is bounded by

$$
C(8\rho)=80\|\rho\|^2
=\frac{20}{3}Nd,
\qquad \|\rho\|^2=\frac{N(N^2-1)}{12}.
\tag{19}
$$

Casimir monotonicity here follows because both highest weights are dominant: if $8\rho-\lambda$ is a sum of positive roots, then its inner product with $8\rho+\lambda+2\rho$ is nonnegative. It follows from (18)--(19) that

$$
\sum_{a=1}^d\|\mathcal J(K_a\otimes\gamma^r)u\|^2
\le\frac{80}{3}Nd\|u\|^2.
\tag{20}
$$

Sum over the nine spatial labels in (16), divide by $64$ from (5), and use $m=16d$. This proves the raw Gaussian estimate

$$
\boxed{
\mathbb E\|\overline B(X)u\|^2
\le\bigl(384Nd^2+936Nd\bigr)\|u\|^2.
}
\tag{21}
$$

## Spherical and radial consequence

The standard $D$-dimensional Gaussian radius satisfies $\mathbb E R^6=D(D+2)(D+4)$. Also each of the thirty-six commutators has expected squared norm $2Nd$, so $\mathbb E v(X)=36Nd$. Homogeneity yields

$$
\begin{aligned}
\int v\,d\sigma
&=\frac{36Nd}{D(D+2)}=\mu_N,\\
\int\|\overline B(n)u\|^2\,d\sigma
&\le\frac{Nd(384d+936)}{D(D+2)(D+4)}\|u\|^2
=c_d\mu_N\|u\|^2.
\end{aligned}
\tag{22}
$$

The identity $S_B=2vI-\overline B^2$ proves (2). For the degree-zero physical angular space, every kinetic angular operator equals $a=(D-1)/2$, so its centered kinetic columns vanish. Consequently the full centered radial variance on a constant gauge-singlet vector obeys

$$
\frac1{16}\sum_{\alpha=1}^{16}
\left\|\left(M_\alpha(r)-\overline M(r)\right)u\right\|_{L^2(S^{D-1})}^2
\ge r^4(2-c_d)\mu_N\|u\|^2,
\qquad M_\alpha(r)=\frac{A_\alpha}{r}+r^2B_\alpha.
\tag{23}
$$

At a fixed natural radius $r=\rho\sqrt d\,N^{-1/6}$ with $\rho>0$, this lower bound is of order $N^{7/3}$. It holds for arbitrary radial functions valued in the whole constant gauge-singlet fermion space. The argument does not control cancellation with nonconstant angular components in a general physical state, and it does not evaluate the potential variance of a Kelvin-transformed common negative family.
