# Stable radial sampling of the actual low space

This supporting derivation is part of the [radial count transfer](core-radial-count-transfer.md). It keeps the full outgoing angular column throughout.

## Result

The actual low retained spectral space admits a stable injection into a finite direct sum of instantaneous angular spaces. At the mass-window scale, a fixed multiple of $N$ radial samples suffices. Each sampled angular space has small quadratic form for both the full positive angular square $W$ and the complete outgoing variance $J$.

Keep the fixed angular projection $P$, fixed interval $I=[\rho_-,\rho]$, and actual dimensionless Dirichlet operator

$$
L_P=-h^2\partial_x^2+W+h\overline m',
\qquad W=\overline m^2+J\ge0,
\qquad h=(N^2-1)^{-1},
\tag{1}
$$

from [Radial equation and the complete charge defect](core-radial-equation.md). Let $0<\varepsilon\le h$ and $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L_P)$.

Partition $I$ into cells $I_j$ with lengths $w_j$ and maximum length $\Delta\le c\sqrt h$, and choose any node $x_j\in I_j$. Set

$$
\kappa_\Delta=\varepsilon+\Delta\sqrt\varepsilon,
\qquad
Z_j=\frac{W(x_j)}h+\frac{J(x_j)}{\kappa_\Delta},
\qquad E_j=\mathbf1_{[0,M]}(Z_j).
\tag{2}
$$

There are a sufficiently small fixed $c>0$ and sufficiently large fixed $M$, independent of rank and angular dimension, such that

$$
\boxed{\quad
\frac12\|\phi\|_{L^2}^2
\le\sum_j w_j\|E_j\phi(x_j)\|^2
\le\frac54\|\phi\|_{L^2}^2
\qquad(\phi\in\operatorname{Ran}\Pi_\varepsilon).
\quad}
\tag{3}
$$

Consequently the weighted sample map is injective, with all its singular values between $1/\sqrt2$ and $\sqrt5/2$, and

$$
\boxed{\quad
\dim\operatorname{Ran}\Pi_\varepsilon
\le\sum_j\operatorname{rank}
\mathbf1_{[0,M]}\left(
\frac{W(x_j)}h+\frac{J(x_j)}{\kappa_\Delta}\right).
\quad}
\tag{4}
$$

The positive sum in (2) is used directly; its two terms need not commute. Every $u\in\operatorname{Ran}E_j$ satisfies the simultaneous form bounds

$$
\langle u,W(x_j)u\rangle\le Mh\|u\|^2,
\qquad
\langle u,J(x_j)u\rangle\le M\kappa_\Delta\|u\|^2.
\tag{5}
$$

For the actual massive window $\varepsilon\asymp h^{5/3}$, a uniform mesh with $\Delta\asymp\sqrt h$ uses $O(h^{-1/2})=O(N)$ samples and has $\kappa_\Delta\asymp h^{4/3}=O(N^{-8/3})$. A finer mesh with $\Delta\asymp\sqrt\varepsilon$ uses $O(N^{5/3})$ samples and retains the original variance scale $\kappa_\Delta\asymp\varepsilon$.

The right side of (4) is an actual finite-matrix count still requiring control. No numerical or rank-independent bound for it is proved. The construction assumes no smooth low-eigenvalue bundle, variance gap, or commutation of angular projections. This is a thirty-sixth-batch scratch derivation, pending independent review.

## Actual column and regularity

Use the full angular columns

$$
K_\alpha(x)P
=\left(\frac{A_\alpha}{dx}+\sqrt{d/N}\,x^2B_\alpha\right)P,
\qquad d=N^2-1,
\tag{6}
$$

including their outgoing images. Define the isometry $\iota u=(u/4)_{\alpha=1}^{16}$ and the full column map $\mathcal K u=(K_\alpha P u/4)_\alpha$. Then

$$
\mathcal K^*\mathcal K=W,
\qquad
\mathcal R=\mathcal K-\iota\overline m,
\qquad
\mathcal R^*\mathcal R=J.
\tag{7}
$$

In (7), $\overline m$ takes values in $\operatorname{Ran}P$ before the isometric embedding. Thus $\mathcal R$ includes the retained centered rows and all outgoing rows, including the outgoing mean.

The actual column bounds and the positive-matrix estimate in the preceding radial-equation note give constants $A,B,D,F$ such that, for every $\phi\in\operatorname{Ran}\Pi_\varepsilon$,

$$
\begin{aligned}
\|\phi'\|_{L^2}&\le A h^{-1/2}\|\phi\|_{L^2},\\
\|\mathcal K\phi\|_{L^2}&\le B\sqrt h\|\phi\|_{L^2},
&\|\partial_x(\mathcal K\phi)\|_{L^2}
&\le D\|\phi\|_{L^2},\\
\|\mathcal R\phi\|_{L^2}&\le\sqrt\varepsilon\|\phi\|_{L^2},
&\|\partial_x(\mathcal R\phi)\|_{L^2}
&\le F\|\phi\|_{L^2}.
\end{aligned}
\tag{8}
$$

Here all constants are independent of rank, angular dimension, and the number of low eigenvalues. To spell out the needed implications, the actual form identity yields

$$
h^2\|\phi'\|^2+\|\mathcal K\phi\|^2
\le(\varepsilon+h\|\overline m'\|_\infty)\|\phi\|^2,
\tag{9}
$$

which proves the first two bounds since $\varepsilon\le h$. The positive-matrix identity gives

$$
\|\mathcal K h\phi'\|
=\|W^{1/2}h\phi'\|
\le C(\varepsilon+h)\|\phi\|.
\tag{10}
$$

Because $\mathcal K'$ is uniformly bounded, differentiating $\mathcal K\phi$ proves its derivative bound in (8). For $\mathcal R\phi$, its norm is controlled by the nonnegative variance part of the charge form. Its derivative is a fixed orthogonal component of the full charge-defect derivative, bounded in the preceding note. Equivalently, use $\mathcal R^*\mathcal R=J\le W$, the uniform bound on $\mathcal R'$, and (10).

All point evaluations below are well-defined: the low spectral space lies in the finite-angular Dirichlet $H^2$ domain. The estimates are uniform for arbitrary spectral packets, so sampling does not select a preferred eigenbasis.

## Quadrature estimate

For a Hilbert-valued $g\in H^1(I)$ and arbitrary nodes $x_j\in I_j$,

$$
\boxed{\quad
\left|\sum_jw_j\|g(x_j)\|^2-\|g\|_{L^2}^2\right|
\le2\Delta\|g\|_{L^2}\|g'\|_{L^2}.
\quad}
\tag{11}
$$

Indeed, on each cell the difference between the sampled squared norm and its value at any other point is bounded by the integral of the absolute derivative of that squared norm over the cell. Integration over the cell and summation give
$\Delta\int_I|\partial_x\|g\|^2|\,dx$; Cauchy--Schwarz proves (11). No boundary trace assumption is needed.

Applying (11) first to $g=\phi$ yields

$$
\left|\sum_jw_j\|\phi(x_j)\|^2-\|\phi\|^2\right|
\le2A\frac\Delta{\sqrt h}\|\phi\|^2.
\tag{12}
$$

Applying it to $\mathcal K\phi$ and $\mathcal R\phi$, respectively, gives

$$
\begin{aligned}
\sum_j w_j\langle\phi(x_j),W(x_j)\phi(x_j)\rangle
&\le\left(B^2h+2BD\Delta\sqrt h\right)\|\phi\|^2,\\
\sum_j w_j\langle\phi(x_j),J(x_j)\phi(x_j)\rangle
&\le\left(\varepsilon+2F\Delta\sqrt\varepsilon\right)\|\phi\|^2.
\end{aligned}
\tag{13}
$$

The smaller second scale uses the full small charge defect and its bounded ordinary derivative. Estimating this term only by the size of the coefficient $J$ would lose that scale.

## Projection and injection

Choose $c>0$ with $2Ac\le1/4$. For every partition with $\Delta\le c\sqrt h$, (12) gives

$$
\frac34\|\phi\|^2
\le\sum_jw_j\|\phi(x_j)\|^2
\le\frac54\|\phi\|^2.
\tag{14}
$$

Define

$$
C_Z=B^2+2BDc+\max(1,2F).
\tag{15}
$$

By (13) and the definition of $\kappa_\Delta$,

$$
\sum_jw_j\langle\phi(x_j),Z_j\phi(x_j)\rangle
\le C_Z\|\phi\|^2.
\tag{16}
$$

At each individual sample, the nonnegative spectral calculus for $Z_j$ gives
$\|(I-E_j)u\|^2\le M^{-1}\langle u,Z_j u\rangle$. Hence

$$
\sum_jw_j\|(I-E_j)\phi(x_j)\|^2
\le\frac{C_Z}{M}\|\phi\|^2.
\tag{17}
$$

Take $M\ge4C_Z$. Subtract (17) from the lower bound in (14), using orthogonality of each $E_j$, to obtain the lower frame bound in (3). The upper bound follows from (14) because the $E_j$ are contractions. The linear map

$$
S\phi=(\sqrt{w_j}\,E_j\phi(x_j))_j
\quad:\quad\operatorname{Ran}\Pi_\varepsilon
\longrightarrow\bigoplus_j\operatorname{Ran}E_j
\tag{18}
$$

is therefore injective. Comparing finite dimensions proves (4). This comparison preserves the full low multiplicity; it does not add separate estimates for individual eigenfunctions.

## Explicit angular pencil

The matrices appearing in the count can be expressed directly through the actual two-term BFSS columns. Put

$$
\mathcal A u=\frac14(A_\alpha Pu/d)_\alpha,
\qquad
\mathcal B u=\frac14(\sqrt{d/N}\,B_\alpha Pu)_\alpha,
\tag{19}
$$

and let $\overline a$ and $\overline b$ be the averages of their retained unnormalized rows. Define
$\mathcal A_c=\mathcal A-\iota\overline a$ and
$\mathcal B_c=\mathcal B-\iota\overline b$.
Then, with $t=x^3$,

$$
\begin{gathered}
\mathcal K(x)=x^{-1}(\mathcal A+t\mathcal B),
\qquad
\mathcal R(x)=x^{-1}(\mathcal A_c+t\mathcal B_c),\\
Z(x)=x^{-2}\mathcal C(t)^*\mathcal C(t),\qquad
\mathcal C(t)=
\begin{pmatrix}
h^{-1/2}(\mathcal A+t\mathcal B)\\
\kappa_\Delta^{-1/2}(\mathcal A_c+t\mathcal B_c)
\end{pmatrix}.
\end{gathered}
\tag{20}
$$

Thus the rank in (4) counts singular values at most $x_j\sqrt M$ of one explicitly weighted affine angular column pencil evaluated at $t_j=x_j^3$. Its Gram matrix is finite on the actual range of $P$ and retains every outgoing column. Formula (20) introduces neither a joint spectral decomposition of $W$ and $J$ nor an assumed small common kernel.

## Remaining count

For a uniform mesh of size comparable to $\sqrt h$, (4) reduces the actual radial count to $O(N)$ finite angular counts with $W$ quotient of order $N^{-2}$ and full variance quotient of order $N^{-8/3}$. A mesh comparable to $\sqrt\varepsilon$ keeps the full variance quotient at the mass-window scale, at the cost of $O(N^{5/3})$ angular samples.

No estimate for the number of small singular values in (20) has been obtained here. The stable sampling result therefore sharpens the finite angular datum needed for the radial count, but it does not itself prove a bound on the 256th level or address global radial mass capture.
