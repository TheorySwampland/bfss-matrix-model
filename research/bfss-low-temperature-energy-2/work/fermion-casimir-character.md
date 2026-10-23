# Fermion Casimir character

The actual maximally mixed fermion-singlet variance obeys the rank-uniform lower bound

\[
\operatorname{Var}_s(A_N)
\ge\frac{2688}{25}(N^2-1)+\frac{63}{5}(N-1).
\]

It also has an exact positive coefficient formula at every rank, involving a polynomial in \(N\) variables rather than a matrix on the \(2^{8(N^2-1)}\)-dimensional fermion space. Exact calculations at ranks two through five give \(\operatorname{Var}_s(A_N)/(N^2-1)\) between approximately \(128.86\) and \(130.27\). The subsequent [global antipodal bound](fermion-global-antipodal-bound.md) supplies the matching \(O(N^2)\) upper bound, so the actual variance has order \(\Theta(N^2)\). A limiting normalized variance constant remains unproved.

The [entry](../ENTRY.md) was read in full. This continues the exact [flavor variance reduction](fermion-effective-variance.md) and uses the actual singlet density and the effective operator of [large-mass effective fermion energy](large-mass-effective-fermion.md). No additional state or thermal prescription is substituted. The derivations below have not undergone independent review.

## Positive coefficient formula

Let \(d=N^2-1\), let \(\rho\) be the \(SU(N)\) Weyl vector, and use the Euclidean metric in which roots have squared length two. In particular,

\[
|\rho|^2=\frac{N(N^2-1)}{12}.
\tag{1}
\]

Define the homogeneous polynomial

\[
\mathcal P_N(z_1,\ldots,z_N)
=\prod_{i<j}(z_i-z_j)(z_i+z_j)^8
=\sum_e a_e z_1^{e_1}\cdots z_N^{e_N}.
\tag{2}
\]

Its coefficients are integers, and every exponent in its support satisfies

\[
\sum_i e_i=\frac92N(N-1).
\]

Set

\[
\begin{aligned}
\mathcal Z_N&=\sum_e a_e^2,\\
\mathbb P_N(e)&=\frac{a_e^2}{\mathcal Z_N},\\
\mu_i(e)&=e_i-\frac92(N-1),\\
\mathcal K_N(e)&=\sum_i\mu_i(e)^2-\frac{N(N^2-1)}{12}.
\end{aligned}
\tag{3}
\]

Zero coefficients contribute no mass. This is an ordinary finite positive probability law. The exact identities are

\[
\boxed{\begin{aligned}
M_N&=\frac{2^{8(N-1)}}{N!}\mathcal Z_N,\\
\mathbb E_{\mathbb P_N}\mathcal K_N
&=\frac{16}{15}Nd,\\
\operatorname{Var}_s(A_N)
&=\frac{54}{N^2}
\operatorname{Var}_{\mathbb P_N}(\mathcal K_N).
\end{aligned}}
\tag{4}
\]

More strongly, the distribution of \(\mathcal K_N\) in (3) is exactly the distribution of the intermediate gauge Casimir \(C_+\) in the actual fermion-singlet trace. Thus all its moments, not only those displayed in (4), are represented by (3). The full nine-matrix operator \(A_N\) has the variance relation in (4); equality of its entire distribution with an affine function of \(\mathcal K_N\) is not asserted.

## Character derivation

Let \(\chi_\rho\) be the character of the representation whose highest weight is the Weyl vector. The Weyl character formula simplifies to

\[
\chi_\rho(e^{i\theta})
=\prod_{i<j}2\cos\left(\frac{\theta_i-\theta_j}{2}\right).
\tag{5}
\]

Indeed, the numerator alternant at \(\rho+\rho=2\rho\) divided by the denominator alternant at \(\rho\) is the product of the corresponding root factors. The eight-real-flavor representation \(\mathcal R_4\), used for the intermediate Casimir, has character

\[
\chi_{\mathcal R_4}(U)
=\det(1+\operatorname{Ad}U)^4
=2^{4(N-1)}\chi_\rho(U)^8.
\tag{6}
\]

The determinant acts on the complexified traceless adjoint. Its neutral eigenvalues produce the displayed power of two. The remaining paired roots give (5) to the eighth power. Both sides of (6) are exact characters.

Write

\[
\chi_\rho^8=\sum_\lambda n_\lambda\chi_\lambda.
\tag{7}
\]

The multiplicities \(n_\lambda\) are nonnegative integers. Since \(\chi_\rho\) is self-dual, \(n_\lambda=n_{\lambda^*}\). The singlet pairing of two copies of (6) gives

\[
M_N=2^{8(N-1)}\sum_\lambda n_\lambda^2,
\qquad
\mathbb P(C_+=C_2(\lambda))
=\frac{n_\lambda^2}{\sum_\nu n_\nu^2},
\tag{8}
\]

with coincident Casimir values combined. This is the physical multiplicity distribution, with no factor \(\dim V_\lambda\): an irreducible representation and its dual contribute one invariant pairing per multiplicity pair.

Let \(\delta\) be the Weyl denominator. In eigenvalue coordinates \(z_i=e^{i\theta_i}\),

\[
\delta(z)\chi_\rho(z)^8
=\left(\prod_i z_i^{-9(N-1)/2}\right)\mathcal P_N(z).
\tag{9}
\]

On the other hand, applying the Weyl character formula to (7) gives

\[
\delta\chi_\rho^8
=\sum_\lambda n_\lambda
\sum_{w\in S_N}\operatorname{sgn}(w)
 e^{i\langle w(\lambda+\rho),\theta\rangle}.
\tag{10}
\]

Different dominant \(\lambda+\rho\) have disjoint Weyl orbits, each of size \(N!\). The coefficient at each point of such an orbit is \(\pm n_\lambda\). Singular weights have coefficient zero. Thus \(\mathcal Z_N=N!\sum_\lambda n_\lambda^2\), and the quadratic function in (3) is constant on each orbit, with value

\[
|\lambda+\rho|^2-|\rho|^2
=(\lambda,\lambda+2\rho)=C_2(\lambda).
\tag{11}
\]

Equations (8)–(11) prove the distributional assertion and the first line of (4). The mean is the already established exact single-flavor Casimir and Gauss-law identity. The last line follows from the all-rank flavor tensor theorem \(\operatorname{Var}_s(A_N)=54\operatorname{Var}_s(C_+)/N^2\).

## Exact finite-rank value

The standard-library script [exact-fermion-variance.py](exact-fermion-variance.py) expands (2) by integer convolution and evaluates (3) with rational arithmetic. Its independent normalization check is the mean identity in (4), which is not used to construct the coefficient distribution. The exact output is stored in [exact-fermion-variance.json](exact-fermion-variance.json).

From the repository root, reproduce the recorded ranks with:

```sh
uv run research/bfss-low-temperature-energy-2/work/exact-fermion-variance.py 2 3 4 5
```

The elementary edge factor used by the script is

\[
(x-y)(x+y)^8
=\sum_{k=0}^9
\left[\binom8k-\binom8{k-1}\right]x^{9-k}y^k,
\tag{12}
\]

where out-of-range binomial coefficients are zero. No floating-point computation enters the coefficient, multiplicity or rational-moment results. The decimal column below is only a display conversion.

| Rank \(N\) | Nonzero coefficient count | \(\operatorname{Var}_s(A_N)/(N^2-1)\), decimal |
| ---: | ---: | ---: |
| 2 | 10 | 130.26461538461538 |
| 3 | 246 | 129.34689373506947 |
| 4 | 11016 | 129.01639125809024 |
| 5 | 723960 | 128.8616219092891 |

For example, the exact first two values are

\[
\operatorname{Var}_s(A_2)=\frac{127008}{325},
\qquad
\operatorname{Var}_s(A_3)
=\frac{13539128779008}{13084126325}.
\tag{13}
\]

The rank-two result also follows directly from the old [complete \(\operatorname{Spin}(9)\) decomposition](../../bfss-low-temperature-energy/work/twisted-character-decomposition.json): retain color spin zero and use \(A_2=27-C/4\). It gives \(M_2=366080\), \(\langle A_2\rangle=-153/5\), and the variance in (13). The higher-rank values above use the new coefficient formula, without constructing an effective Hamiltonian matrix.

The table is consistent with an extensive variance. Four ranks cannot establish a uniform bound, convergence or monotonicity. The exact formula also gives no efficient arbitrary-rank algorithm by itself: its multivariate support grows rapidly.

## Angular second-moment formula

There is a second exact representation useful for an analytic bound. Let \(\Delta_G\) denote the group Laplacian normalized so that

\[
-\Delta_G\chi_\lambda=C_2(\lambda)\chi_\lambda,
\qquad
c=C_2(\rho)=\frac{Nd}{4}.
\tag{14}
\]

Away from the zero set of \(\chi_\rho\), define

\[
h=\log|\chi_\rho|,
\qquad
R=|\nabla h|^2,
\qquad
d\nu_N(U)=
\frac{\chi_\rho(U)^{16}\,dU}
{\int\chi_\rho^{16}\,dU}.
\tag{15}
\]

The singular set has measure zero. All terms below are integrable because the sixteenth power of the character cancels the finite inverse powers introduced by the derivatives. Put \(f=\chi_\rho^8\). The product rule and (14) give

\[
-\frac{\Delta_G f}{f}=8c-56R.
\tag{16}
\]

The first Casimir moment is \(\int f(-\Delta_Gf)/\int f^2\). The second moment is \(\int(-\Delta_Gf)^2/\int f^2\), by self-adjointness and the character expansion. Hence

\[
\boxed{\begin{aligned}
\mathbb E_{\nu_N}R&=\frac c{15}=\frac{Nd}{60},\\
\operatorname{Var}_s(C_+)&=56^2\operatorname{Var}_{\nu_N}(R),\\
\operatorname{Var}_s(A_N)
&=\frac{169344}{N^2}\operatorname{Var}_{\nu_N}(R).
\end{aligned}}
\tag{17}
\]

Equation (17) represents the variance exactly. Higher Casimir moments are not ordinary moments of the local function \(8c-56R\); additional derivatives appear when the Laplacian is applied again.

In the diagonal angle coordinates, with \(\sum_i\theta_i=0\),

\[
\begin{aligned}
h(\theta)&=\sum_{i<j}
\log\left|2\cos\frac{\theta_i-\theta_j}{2}\right|,\\
R(\theta)&=\frac14\sum_i
\left(\sum_{j\ne i}\tan\frac{\theta_i-\theta_j}{2}\right)^2,\\
d\nu_N(\theta)&\propto
\prod_{i<j}
\left|2\sin\frac{\theta_i-\theta_j}{2}\right|^2
\left|2\cos\frac{\theta_i-\theta_j}{2}\right|^{16}d\theta.
\end{aligned}
\tag{18}
\]

This is an explicit positive measure. The required all-rank estimate is \(\operatorname{Var}_{\nu_N}(R)=O(N^4)\); the later [global antipodal bound](fermion-global-antipodal-bound.md) establishes it through the exact root reduction.

## Actual variance lower bound

The angular representation proves a strictly positive extensive lower bound for the actual variance. Put \(g=\nabla h\), \(H_0=-\nabla^2h\), and let \(V=-16h-w\) be the negative log-density on the trace-zero angle space, where

\[
w=2\sum_{i<j}\log\left|2\sin\frac{\theta_i-\theta_j}{2}\right|.
\tag{18a}
\]

Its weighted diffusion generator is \(L=\Delta-\nabla V\cdot\nabla\), symmetric in \(L^2(\nu_N)\). The radial character equation and (17) give

\[
Lh=-c+15R,
\qquad
\mathbb E R=\frac c{15}.
\tag{18b}
\]

Integration by parts using \(\nabla R=-2H_0g\) yields

\[
2\mathbb E(g^{\mathsf T}H_0g)
=\mathbb E[R Lh]
=15\operatorname{Var}(R).
\tag{18c}
\]

The integrated weighted Bochner identity gives a second relation:

\[
225\operatorname{Var}(R)
=\mathbb E[(Lh)^2]
=\mathbb E\operatorname{Tr}(H_0^2)
+\mathbb E[g^{\mathsf T}(\nabla^2V)g].
\tag{18d}
\]

This identity follows by integrating the ordinary Hessian expansion for \(\frac12L|\nabla h|^2-\nabla h\cdot\nabla Lh\). All derivatives and traces in (18b)–(18d) are in the \((N-1)\)-dimensional Euclidean trace-zero angle space, with the same root normalization as (1).

The two Hessians have the exact root sums

\[
\begin{aligned}
H_0&=\frac14\sum_{i<j}
\sec^2\frac{\theta_i-\theta_j}{2}\,
(e_i-e_j)(e_i-e_j)^{\mathsf T},\\
\nabla^2V&=\sum_{i<j}
\left[\frac12\csc^2\frac{\theta_i-\theta_j}{2}
+4\sec^2\frac{\theta_i-\theta_j}{2}\right]
(e_i-e_j)(e_i-e_j)^{\mathsf T}.
\end{aligned}
\tag{18e}
\]

For every real angle away from the zeros,

\[
\frac12\csc^2x+\frac{49}{2}\sec^2x\ge32,
\tag{18f}
\]

by \(a/s+b/(1-s)\ge(\sqrt a+\sqrt b)^2\). Since \(\sum_{i<j}(e_i-e_j)(e_i-e_j)^{\mathsf T}=N\,1\) on the trace-zero subspace, this proves

\[
\nabla^2V+82H_0\succeq32N\,1,
\qquad
H_0\succeq\frac N4\,1.
\tag{18g}
\]

Combining (18c), (18d), and the first inequality in (18g) gives

\[
840\operatorname{Var}(R)
\ge\mathbb E\operatorname{Tr}(H_0^2)+\frac{32Nc}{15}.
\tag{18h}
\]

The second inequality in (18g) implies \(\operatorname{Tr}(H_0^2)\ge N^2(N-1)/16\). Substituting \(c=Nd/4\) and then (17) proves

\[
\boxed{\begin{aligned}
\operatorname{Var}_{\nu_N}(R)
&\ge\frac{N^2d}{1575}
+\frac{N^2(N-1)}{13440},\\
\operatorname{Var}_s(A_N)
&\ge\frac{2688}{25}d+\frac{63}{5}(N-1).
\end{aligned}}
\tag{18i}
\]

The integrations can be justified by deleting small neighborhoods of all root collision and antipodal hypersurfaces and passing to the limit. At a character zero the density contains a sixteenth-order vanishing factor, while the derivatives in these identities have only fixed inverse powers of distance, of degree at most five in the boundary fluxes. At an eigenvalue collision, \(h\) is smooth and Weyl symmetric, so its normal derivative vanishes linearly; the squared Haar zero then suppresses the collision flux. At intersections the corresponding factors multiply. These observations also give local integrability of every term in (18c)–(18d), and periodic boundaries cancel. Thus no integration through an uncontrolled singular boundary is used.

This is a lower bound for the actual maximally mixed singlet trace. It proves that an extensive variance survives in that trace; it supplies no upper bound and no interchange of rank and coupling limits.

## Direct convexity limitation

The angular density in (18) is strongly log-concave on every convex cell cut out by eigenvalue collisions and antipodal pairs. This observation alone does not complete the variance bound.

To see the issue precisely, let \(b=\nabla w\), where \(w=2\sum_{i<j}\log|2\sin((\theta_i-\theta_j)/2)|\), and put \(H=-\nabla^2h\). On each such cell,

\[
H=\frac14\sum_{i<j}
\sec^2\frac{\theta_i-\theta_j}{2}
(e_i-e_j)(e_i-e_j)^{\mathsf T}\succeq\frac N4\,1,
\qquad
-\nabla^2w\succeq\frac N2\,1
\tag{19}
\]

on the trace-zero angle subspace. The radial Laplacian equation for \(\chi_\rho\) is

\[
\operatorname{div}(\nabla h)+b\cdot\nabla h+R=-c.
\tag{20}
\]

Integration by parts against the density \(e^{16h+w}\) gives, separately in each cell,

\[
\mathbb E R=\frac c{15},
\qquad
2\mathbb E[(\nabla h)^{\mathsf T}H\nabla h]
=15\operatorname{Var}(R).
\tag{21}
\]

For the second equality, apply the divergence identity to \(R\nabla h\), using \(\nabla R=-2H\nabla h\). Boundary terms vanish: the sixteenth-order character zeros dominate the at-most-third-order poles in that flux, while the squared Haar zeros suppress collision boundaries. Thus the means in different cells agree, and mixing cells adds no variance of their means.

The basic convex-measure variance inequality would bound

\[
\operatorname{Var}(R)
\le\mathbb E\!\left[
(\nabla R)^{\mathsf T}
\bigl(16H-\nabla^2w\bigr)^{-1}
\nabla R\right].
\tag{22}
\]

Dropping the positive Haar Hessian yields only

\[
\operatorname{Var}(R)
\le\frac14\mathbb E[(\nabla h)^{\mathsf T}H\nabla h]
=\frac{15}{8}\operatorname{Var}(R).
\tag{23}
\]

This is a valid but uninformative inequality. It does not disprove the usefulness of retaining the full Hessian or adding a sharper estimate. It explains why quoting strong convexity without controlling the score gradient does not establish the required rank scaling.

## Remaining estimate

The new coefficient law (3) and the angular identity (17) both use the actual singlet weights. The later [global antipodal estimate](fermion-global-antipodal-bound.md) proves the uniform \(O(N^4)\) angular score variance and hence the desired \(O(N^2)\) effective variance. The normalized full-sequence variance limit and higher connected cumulant bounds remain open.

The explicit [flavor-invariant singlet counterfamily](fermion-effective-variance.md#state-uniform-obstruction) has effective variance of order \(N^4\), so its existence excludes an argument based only on flavor symmetry and Gauss' law. The precise coefficient weights in (3), or an equally specific feature of the maximally mixed trace, must enter. No fixed-mass planar heat limit or uniform interacting remainder follows from the finite-rank computations recorded here.
