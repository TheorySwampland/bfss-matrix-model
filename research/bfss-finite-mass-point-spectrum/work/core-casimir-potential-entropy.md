# A native interaction bound with full Clifford entropy

The actual quartic interaction gives an extensive improvement of the native counting bound. Three new statements are proved here. A scalar cutoff sends actual low-energy native vectors into a domain with a fixed positive quartic floor. The complete Clifford Gibbs factor has a uniform strictly extensive deficit on every fixed positive radial annulus, without a quadratic-radius cap. A Gaussian comparison using all thirty-six commutators gives a further explicit extensive saving. These statements combine with the physical Gauss heat comparison; they preserve the complete fermion module, both parities and all Spin(9) types.

The resulting exponent improves the sixty-fifth-batch bound at order $N^2$. Its currently proved constants do not certify a negative total exponent in the remaining live-bulk regime. The native count and the exact-point existence problem therefore remain open. This is a sixty-sixth-batch derivation, pending independent review.

The accepted inputs are the full physical charge inequality and scalar localization from [the quadratic purity barrier](core-quadratic-purity-barrier.md), and the actual frequency identities, Clifford trace and physical heat comparison from [the coupled dynamics calculation](core-casimir-coupled-dynamics.md). Their unchanged proofs are not audited here. Every new estimate below is derived explicitly; no new external source or numerical input is used.

## Normalization

Write

$$
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
m_N=hN^{-4/3},\qquad H=-h^2\Delta+2U+2\Phi.
\tag{1}
$$

Thus $H$ is twice the canonical scaled operator in the purity-barrier note. A canonical spectral cutoff $Em_N$ is $2Em_N$ in (1). For nine traceless Hermitian matrices, use

$$
x^2=\sum_i\operatorname{Tr}y_i^2,\quad Q_y=\sum_i y_i^2,\quad
r^2=\|Q_y\|_{\rm op},\quad
\mathcal C_y=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,\quad
U=\frac d{2N}\mathcal C_y.
\tag{2}
$$

The ordinary native realization on an invariant open set $D\subset B_R$ is the closure of the full physical compact form core. Denote its nonnegative quadratic form by $q_D$, and put $T=h^2\|\nabla\cdot\|^2/2$. The accepted physical inequalities, in the present normalization, are

$$
H/2=T+U+\Phi,\qquad
\Phi[v]\ge-2\sqrt{T[v]U[v]},\qquad
\|\Phi(y)\|\le4\sqrt2 R.
\tag{3}
$$

These apply by zero extension to every invariant native subdomain of the ball. The last norm bound is on the full Clifford space. No positive-energy discreteness of the global BFSS operator is assumed.

## A genuine positive-potential domain

The radial Hardy inequality gives, for every native vector in $B_R$,

$$
T[v]\ge\frac{(9d-2)^2}{8d^2R^2}\|v\|^2
\ge T_0\|v\|^2,\qquad T_0=\frac{625}{72R^2}.
\tag{P1}
$$

Choose fixed $0<u_0<u_1<u_2<T_0$. On $D\cap\{U<u_2\}$, (3) and (P1) imply the full physical native gap

$$
H_{D\cap\{U<u_2\}}\ge gI,\qquad
g=2(\sqrt{T_0}-\sqrt{u_2})^2>0.
\tag{P2}
$$

Indeed, at unit norm, $T+U+\Phi\ge(\sqrt T-\sqrt U)^2$, and $T\ge T_0>u_2\ge U$. The negative Yukawa operator is retained in this argument.

The potential coordinate has a useful derivative bound. Set $B_y=\sum_i\operatorname{ad}_{y_i}^2$. Direct differentiation and the row-operator bound give

$$
\nabla_iU=\frac dN B_y y_i,\qquad
\sum_i\langle y_i,B_y y_i\rangle=2\mathcal C_y,\qquad
0\le B_y\le4r^2I.
$$

Consequently

$$
|\nabla U|^2\le16\frac dN r^2U.
\tag{P3}
$$

On $B_R\cap\{U<u_2\}$ this is at most $C_Rd/N$. On a native low-quadratic-radius domain $r/x<2a$, with $0<a\le1$, the stronger bound is $C_Ra^2d/N$.

Fix $0<E_0<g/2$ and let $\Pi_0=\mathbf1_{[0,E_0]}(H_D)$. Nested smooth cutoffs in the fixed potential buffer between $u_1$ and $u_2$, with $J$ layers, have derivative bounded by $CJ\sqrt{d/N}$. Their derivatives are supported where the preceding cutoff is one. The scalar IMS identity and (P2) yield, in operator norm,

$$
(g-E_0)\|f_j\Pi_0\|^2
\le Ch^2J^2(d/N)\|f_{j-1}\Pi_0\|^2.
\tag{P4}
$$

For completeness, the mixed spectral term is controlled after taking the operator norm: $f_jH_D\Pi_0=f_j\Pi_0(H_D\Pi_0)$, so its norm is at most $E_0\|f_j\Pi_0\|$. No observed vector is declared to be an eigenvector of the intersected domain. Taking $J=\lfloor c\sqrt{Nd}\rfloor$ makes each squared-norm factor at most $1/4$. This proves

$$
\|\mathbf1_{\{U\le u_1\}}\Pi_0\|
\le C e^{-c\sqrt{Nd}}.
\tag{P5}
$$

On the low-quadratic-radius domain the exponent improves to $c\sqrt{Nd}/a$, by taking $J=\lfloor c\sqrt{Nd}/a\rfloor$ in (P4).

Let $f(U)$ be a smooth contraction equal to one for $U\le u_0$ and zero for $U\ge u_1$, with fixed flat buffers, and define

$$
G_U=1-f(U).
\tag{P6}
$$

It is a real gauge- and Spin(9)-invariant scalar contraction, and its nonzero support lies in $U>u_0$. Applying (P5) with slightly larger buffers, followed by scalar IMS, gives

$$
\|(1-G_U)\Pi_0\|+
\|H_D^{1/2}(1-G_U)\Pi_0\|
\le\epsilon_N,\qquad
\epsilon_N=C e^{-c\sqrt{Nd}}.
\tag{P7}
$$

The derivative term is bounded by $Ch^2(d/N)$ times a larger forbidden observation; its polynomial factor is absorbed in the exponential. The low-radius variant has $\epsilon_N=C\exp(-c\sqrt{Nd}/a)$. Only the square-root form graph is asserted here.

This is an actual native output. Multiplication by $G_U$ sends the original form domain into the ordinary native form domain on

$$
D_U=D\cap\{U>u_0\}.
\tag{P8}
$$

To see the domain statement without boundary regularity, first approximate the original vector by compact core vectors, then multiply $G_U$ by smooth cutoffs vanishing where $G_U\le\varepsilon$. For each fixed $N$, the derivatives are dominated by a constant times $|\nabla G_U|$, and their difference is supported where $0<G_U\le2\varepsilon$. Dominated convergence gives form convergence to $G_Uv$. Thus this is an ordinary form restriction, not a new boundary condition for a charge image.

If $\Pi_E=\mathbf1_{[0,E]}(H_D)$ and $E\le E_0$, equations (P5)--(P7) show that $G_U\Pi_E$ is injective for large $N$, with squared norm at least $1-C\epsilon_N^2$ and Rayleigh quotient at most

$$
E_U=\frac{(\sqrt E+\epsilon_N)^2}{1-C\epsilon_N^2}.
$$

The min-max principle therefore gives the genuine native comparison

$$
\operatorname{rank}\Pi_E\le
\operatorname{rank}\mathbf1_{[0,E_U]}(H_{D_U}).
\tag{P9}
$$

At $E=\Lambda m_N$, $E_U=\Lambda m_N+o(m_N)$. The operation commutes with scalar support masks and constant fermion Casimir filters.

## Direct form entry and density

The potential cutoff also acts directly on arbitrary native form vectors. This is useful for actual decomposition rows that have a small form cost but are not spectral vectors.

The derivative estimate (P3), boundedness of $\Phi$ on $B_R$, and positivity of $U$ give a uniform relative form bound

$$
q_D[G_Uv]\le C_R\bigl(q_D[v]+\|v\|^2\bigr).
\tag{P10}
$$

Split $v=\Pi_0v+(1-\Pi_0)v$ only inside the proof. On the first term use (P7) and the form triangle inequality; on the second use (P10) and $\|(1-\Pi_0)v\|^2\le E_0^{-1}q_D[v]$. The actual output remains $G_Uv$, and the result is

$$
\boxed{\begin{aligned}
q_{D_U}[G_Uv]&\le Cq_D[v]+C\epsilon_N^2\|v\|^2,\\
0\le\|v\|^2-\|G_Uv\|^2
&\le Cq_D[v]+C\epsilon_N^2\|v\|^2.
\end{aligned}}
\tag{P11}
$$

For the second line use $0\le1-G_U^2\le\mathbf1_{\{U\le u_1\}}$ and (P5), with the same high-energy estimate. Constants depend on the fixed buffers and $R$, not on $N$. Thus a row with mass-scale form budget has mass-scale Gram loss and form budget after entry; there is no per-column normalization.

More explicitly, for a finite-rank analysis map $Z$ with range in the original form domain, (P11) can be summed over its columns. If its actual covariance obeys $ZZ^*\le bW^2$, where $W$ is a scalar multiplication mask, then

$$
(G_UZ)(G_UZ)^*\le bW^2G_U^2.
\tag{P12}
$$

This retains the original support and the actual mask, including a coupled support involving spectator variables. The trace form and Gram bounds are precisely the sums of (P11), with no replacement by an unrelated native spectral projection.

A positive potential floor alone does not give a fixed inner radius: the maximal quartic potential can grow with $N$ at fixed $x$. To use the annular estimate below, one may start with an actual annular domain, or compose with the accepted $G_{\rm mom}$ from the purity-barrier note. In the latter case

$$
1-G_UG_{\rm mom}=(1-G_U)+G_U(1-G_{\rm mom}),
$$

and (P10) plus the accepted norm and form bounds for $(1-G_{\rm mom})\Pi_0$ show an exponentially accurate scalar transfer into the true intersection

$$
D\cap\{x>r_0,\ U>u_0,\ Z>z_0\ \text{or}\ W_{\rm mom}>\eta_0\}.
\tag{P13}
$$

Here $Z,W_{\rm mom}$ are the actual quadratic moments; $W_{\rm mom}$ is distinct from the mask in (P12). The same cutoff approximation proves ordinary native form membership. No balanced-cap capture is asserted.

## A uniform full-Clifford Gibbs deficit

Let

$$
A_y=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,\qquad
\operatorname{spec}A_y=\{\pm\nu_j\}_{j=1}^{8d},\qquad
\delta=(Nd)^{-1/2}.
$$

The accepted exact full fermion trace is

$$
\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)}
=\prod_{j=1}^{8d}2\cosh(\beta\delta\nu_j).
\tag{G1}
$$

For $x>0$ put $\omega_i=y_i/x$, $Q=\sum_i\omega_i^2$, and

$$
z_j=\frac{d\nu_j^2}{2Nx^2},\qquad
\frac1{8d}\sum_jz_j=1,\qquad f_s(z)=\log\cosh(s\sqrt z).
$$

The actual fourth-moment identity becomes

$$
\frac1{8d}\sum_j(z_j-1)^2
=\frac{U(y)}{x^4}
+\frac d{N^2}\left(1+\frac Z2+\frac{\mathcal G_y}{x^4}\right)-1,
\quad Z=N\operatorname{Tr}Q^2-1,
\quad\mathcal G_y=\sum_{i,j}(\operatorname{Tr}y_iy_j)^2.
\tag{G2}
$$

Since $\mathcal G_y\ge x^4/9$, the variance in (G2) is at least $1/18$ for $N\ge5$. A bound on the largest frequency is not assumed.

For every fixed $0<s_-<s_+<\infty$, there are $c>0$ and $N_0$ such that every normalized actual nine-matrix tuple satisfies

$$
\boxed{\quad\frac1{8d}\sum_jf_s(z_j)\le f_s(1)-c
\quad(s_-\le s\le s_+,\ N\ge N_0).\quad}
\tag{G3}
$$

We prove the uniformity, including tuples with large maximal frequency. Strict concavity of $f_s$ gives the tangent gap

$$
g_s(z)=f_s(1)+f_s'(1)(z-1)-f_s(z)
\ge c_0\min\{(z-1)^2,|z-1|\}.
\tag{G4}
$$

The constant is uniform on the stated $s$ interval: the quotient has positive limits $-f_s''(1)/2$ at one and $f_s'(1)$ at infinity, and is positive on the remaining compact region.

Extend $A_\omega$ by zero on the identity color line, and set

$$
X=\sqrt{d/(2N)}A_\omega,\quad
\tau=\frac1{16N^2}\operatorname{Tr},\quad r_N=d/N^2,
\quad\Delta=f_s(1)-\frac1{8d}\sum_jf_s(z_j).
$$

Then

$$
\Gamma:=\tau g_s(X^2)=r_N\Delta+\frac{g_s(0)}{N^2},\qquad
\tau|X^2-I|\le c_0^{-1/2}\sqrt\Gamma+c_0^{-1}\Gamma.
\tag{G5}
$$

The second inequality splits $|X^2-I|\le1$ and its complement and applies Cauchy--Schwarz on the first part. Normalized partial trace over spin and then the right color factor gives exactly

$$
\mathbb E_{\rm right}\mathbb E_{\rm spin}(X^2)
=M=\frac d{2N}(Q+I/N),
\qquad M-I=\frac{r_N}{2}(NQ-I)-(1-r_N)I.
$$

These partial traces contract the normalized trace norm. Consequently, for $\eta=\operatorname{Tr}|Q-I/N|$ and $\varepsilon=\Delta+N^{-2}\le1$,

$$
\eta\le\frac2{r_N}\left(\tau|X^2-I|+N^{-2}\right)
\le C_0\sqrt\varepsilon.
\tag{G6}
$$

Thus near equality in scalar Gibbs Jensen would force trace-norm closeness of the actual quadratic matrix to $I/N$.

For this proof only, let $P=\mathbf1_{[0,4/N]}(Q)$, $b=\operatorname{Tr}(P^\perp Q)$ and $k=\operatorname{rank}P^\perp$. Then

$$
b\le4\eta/3,\qquad k/N\le\eta/3.
$$

Define a new full-$N$ traceless coefficient tuple

$$
\omega_i'=P\omega_iP-\alpha_iI,\qquad
\alpha_i=N^{-1}\operatorname{Tr}(P\omega_iP).
\tag{G7}
$$

Matrix-block orthogonality and tracelessness imply

$$
\sum_i\|\omega_i-\omega_i'\|_{\rm HS}^2\le2b,\qquad
1-3b\le x'^2:=\sum_i\|\omega_i'\|_{\rm HS}^2\le1,
\qquad Q':=\sum_i(\omega_i')^2\le10I/N.
\tag{G8}
$$

Indeed compression loses at most $2b$ in squared norm, $\sum_i\alpha_i^2\le kb/N^2$, and subtracting the trace decreases the squared distance to the original traceless tuple. Also $\sum_i(P\omega_iP)^2\le PQP\le4I/N$, while $2\sum_i\alpha_i^2I\le2I/N$. If $\eta\le1/8$, then $x'^2\ge1/2$.

This is a coefficient comparison in the same Clifford representation. No physical vector, Hamiltonian or fermion module is compressed.

The accepted actual coefficient bound $\|A_{\omega'}\|\le12\sqrt{\|Q'\|}$ gives, for $z_j'=d(\nu_j')^2/(2N)$,

$$
0\le z_j'\le720,\qquad
\frac1{8d}\sum_jz_j'=x'^2,\qquad
\frac1{8d}\sum_j(z_j'-x'^2)^2\ge\frac{x'^4}{18}\ge\frac1{72}.
\tag{G9}
$$

Let $k_0=\min_{s\in[s_-,s_+],\,z\in[0,720]}[-f_s''(z)]>0$ and $\delta_0=k_0/144$. Strong concavity yields

$$
\frac1{8d}\sum_j f_s(z_j')\le f_s(x'^2)-\delta_0
\le f_s(1)-\delta_0.
\tag{G10}
$$

To transfer this deficit, use $|\partial_u\log\cosh(su)|\le s$. Differentiating the trace along the Hermitian matrix path from $X$ to $X'=\sqrt{d/(2N)}A_{\omega'}$ gives

$$
|\tau\log\cosh(sX)-\tau\log\cosh(sX')|
\le s\sqrt{\tau(X-X')^2},
\qquad \tau(X-X')^2=r_N\sum_i\|\omega_i-\omega_i'\|_{\rm HS}^2.
$$

After division by $r_N$, (G6)--(G10) imply

$$
\Delta\ge\delta_0-C_1\sqrt\eta
\ge\delta_0-C_2\varepsilon^{1/4}.
\tag{G11}
$$

Choose $\varepsilon_*>0$ with $C_0\sqrt{\varepsilon_*}\le1/8$, $C_2\varepsilon_*^{1/4}\le\delta_0/2$ and $\varepsilon_*\le\min(1,\delta_0/4)$. The alternative $\Delta+N^{-2}<\varepsilon_*$ contradicts (G11). For $N^{-2}\le\varepsilon_*/2$, (G3) follows with $c=\varepsilon_*/2$. This gives explicit, though deliberately coarse, constants.

On a true fixed annulus $x_0<x<R$, take $\beta=td$ and fixed $q\ge1$. With $s=\sqrt2qt x$, (G1) and (G3) give

$$
\boxed{\quad
e^{-2q\beta U(y)}\operatorname{Tr}_{\mathcal F_N}e^{-2q\beta\Phi(y)}
\le e^{-8cd}e^{-2qt dU(y)}
[2\cosh(\sqrt2qt x)]^{8d}.
\quad}
\tag{G12}
$$

The quartic weight is still the actual interacting weight. The saving is $e^{-cN^2}$ uniformly in the quadratic radius and the higher moments. At $x=0$ the Clifford trace equals $2^{8d}$, so the positive inner-radius premise is necessary for a uniform fixed-$t$ constant.

## A Gaussian commutator integral

For $\kappa,u>0$, let $\mu_{\kappa,d}$ be the product Gaussian probability measure on the nine traceless Hermitian matrices, with density

$$
\left(\frac{\kappa d}{\pi}\right)^{9d/2}e^{-\kappa d x^2}.
$$

Define the genuine interacting Gaussian integral

$$
\mathcal Z_{B,N}(\kappa,u)
=\mathbb E_{\mu_{\kappa,d}}
\exp\left[-\frac{ud^2}{N}\mathcal C_y\right].
\tag{B1}
$$

For a star with one hub and $m$ leaves, integrate its leaves conditionally on the hub. Each real adjoint Gaussian gives a determinant to power $-1/2$. After setting $X=\sqrt{\kappa d}\,y_{\rm hub}$ and $z=u/\kappa^2$, the result is

$$
J_{m,N}(z)=\mathbb E_{X}
\det_{\rm ad}\left(I+\frac zN\operatorname{ad}_X^2\right)^{-m/2}
=\mathbb E_X\prod_{i<j}
\left(1+\frac zN(\lambda_i-\lambda_j)^2\right)^{-m}.
\tag{B2}
$$

Here $X$ has the traceless Hermitian density proportional to $e^{-\operatorname{Tr}X^2}$. The Cartan zero modes contribute determinant one; no color mode is discarded.

Consider any forest $F$ of disjoint stars on nine labeled vertices, with positive leaf counts $m_1,\ldots,m_k$, where

$$
\sum_{j=1}^k(m_j+1)\le9,\qquad e=\sum_jm_j\ge1.
$$

The remaining vertices are isolated. Averaging the commutator sum over permutations of this forest gives exactly $(e/36)\mathcal C_y$. Convexity of the exponential therefore proves the pointwise bound by the permutation average of the forest weight with coupling $36u/e$. Gaussian exchangeability and component independence give

$$
\mathcal Z_{B,N}(\kappa,u)
\le\prod_{j=1}^k J_{m_j,N}\left(\frac{36}{e}\frac{u}{\kappa^2}\right).
\tag{B3}
$$

All thirty-six original commutators enter the permutation average. Equation (B3) is stronger than simply deleting the non-star interactions at the original coupling.

There is a closed upper bound for each factor. Set

$$
M=N(N-1)/2,\qquad c_1=1,\qquad
c_m=\frac{(m-1)^{m-1}}{m^m}\quad(m\ge2).
$$

For every real gap $r$, $r^2(1+zr^2/N)^{-m}\le c_mN/z$. The eigenvalue density of $X$ is proportional to $e^{-\sum\lambda_i^2}\prod_{i<j}(\lambda_i-\lambda_j)^2$ on $\sum_i\lambda_i=0$. Cancelling the Vandermonde factors by the preceding pair estimate yields

$$
\boxed{\quad
J_{m,N}(z)\le B_{m,N}(z)
:=\min\left\{1,\frac{(2c_mN/z)^M}{\prod_{j=1}^N j!}\right\}.
\quad}
\tag{B4}
$$

Here the exact Gaussian ratio is $2^M/\prod_{j=1}^N j!$. One direct verification is to integrate the squared determinant of the monic Hermite polynomials. Their norms are $\sqrt\pi\,2^{-j}j!$, by Rodrigues' formula and integration by parts, so the full eigenvalue integral is $\pi^{N/2}2^{-M}\prod_{j=1}^N j!$. Removing the trace coordinate cancels the same one-dimensional Gaussian factor from numerator and denominator. Thus the ratio used in (B4) is also exact in the traceless space.

Let $\mathfrak F_9$ be the finite family of these nonempty star forests and define

$$
\mathcal B_N(z)=\min_{F\in\mathfrak F_9}
\prod_{j=1}^{k(F)}B_{m_j,N}\left(\frac{36z}{e(F)}\right).
\tag{B5}
$$

Equations (B3)--(B5) are a finite-$N$ bound with no large-$N$ premise. For fixed $z>0$, summation of $\log j!$ gives

$$
\log\mathcal B_N(z)\le-N^2\Psi(z)+O(N\log N),
\qquad
\Psi(z)=\max_{F\in\mathfrak F_9}
\frac12\sum_j\log_+\frac{36z/e(F)}{\vartheta_{m_j}},
\quad\vartheta_m=2e^{3/2}c_m.
\tag{B6}
$$

Indeed $\sum_{j=1}^N\log j!=\tfrac12N^2\log N-\tfrac34N^2+O(N\log N)$. Here $e^{3/2}$ is the exponential constant, distinct from the edge number $e(F)$.

For example, the eight-leaf star, three two-leaf stars, and four disjoint edges respectively give

$$
\Psi(z)\ge\max\left\{
\frac12\log_+\frac{(9/2)z}{\vartheta_8},\quad
\frac32\log_+\frac{6z}{\vartheta_2},\quad
2\log_+\frac{9z}{\vartheta_1}\right\}.
\tag{B7}
$$

The last expression is active when $z>2e^{3/2}/9$. Because at most four nontrivial components fit on nine vertices, this finite forest family has the exact large-$z$ order

$$
\Psi(z)=2\log z+O(1).
\tag{B8}
$$

This is a change in the interaction-dependent entropy order, not just an optimization of the preceding free-volume constant. It does not claim optimality over arbitrary commutator graphs or over all interacting integrals.

## A weighted phase bound

Suppose $D$ is a true native domain contained in $\{x_0<x<R,\ U\ge u_0\}$, with fixed $x_0>0$; if no positive potential floor is used, set $u_0=0$. Let $w\ge0$ be a bounded scalar weight and $J(y)$ a positive contraction on the full Clifford space. Define the actual phase integral

$$
I_D(w,J)=\int_D w(y)e^{-2udU(y)}
\operatorname{Tr}\bigl(J(y)e^{-2ud\Phi(y)}\bigr)\,dy,
\qquad u=qt.
\tag{C1}
$$

The trace is nonnegative even when $J$ does not commute with $\Phi$, and is bounded by the full trace. For $0\le\theta<1$, split the scalar potential weight using its actual floor and retain the remaining interaction in (B1):

$$
e^{-2udU}\le e^{-2\theta ud u_0}
e^{-2(1-\theta)udU}.
$$

Insert the Gaussian weight, use (G12), and take the radial envelope $e^{\kappa dR^2}[2\cosh(\sqrt2uR)]^{8d}$. With $k_\beta=(4\pi\beta h^2)^{-n/2}$ and $\beta=td$, Gaussian normalization gives the exact identity $k_\beta(\pi/(\kappa d))^{n/2}=(4t\kappa)^{-9d/2}$. Hence, for $N\ge N_0$,

$$
\boxed{\begin{aligned}
k_\beta I_D(w,J)\le{}&\|w\|_\infty
\exp\left\{d\left[
\kappa R^2-\frac92\log(4t\kappa)
+8\log(2\cosh(\sqrt2uR))
-8c-2\theta u u_0\right]\right\}\\
&\hspace{10mm}\times
\mathcal B_N\left(\frac{(1-\theta)u}{\kappa^2}\right).
\end{aligned}}
\tag{C2}
$$

The constant $c$ is the uniform one from (G3) on $[\sqrt2u x_0,\sqrt2uR]$. Formula (C1) preserves the actual $w,J,D$ and full interaction; (C2) is one explicit envelope. A sharper radial or support envelope can be kept instead of $\|w\|_\infty e^{\kappa dR^2}[2\cosh(\sqrt2uR)]^{8d}$.

This is a pointwise phase-integral comparison. It does not assert a weighted Golden--Thompson inequality for arbitrary noncommuting $w$ or $J$. Any use with an actual analysis covariance must first supply its legitimate native trace interface. In particular a constant Casimir compression must be defined by restriction of the original full form, not by assuming that Casimir commutes with $\Phi$.

## The actual native count

For $w=1$ and $J=I$, the accepted physical heat comparison is directly applicable:

$$
\operatorname{Tr}_{\rm phys}e^{-\beta H_D}
\le Z_G(\beta)^{1-1/q}
[k_\beta I_D(1,I)]^{1/q},
\qquad Z_G(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta K_D}.
\tag{C3}
$$

The physical trace here includes the full Gauss constraint and all matching nontrivial bosonic and fermionic representations. Its accepted kinetic bound, for fixed $t,\ell>0$, is

$$
\log Z_G(td)\le dS_G(t,\ell;R)+O(\log N),
$$

$$
S_G(t,\ell;R)=8\log2-\frac{31}{25}
+\frac{R^2\ell^2}{4t}-\frac92\ell
-9\log(1-e^{-\ell}).
\tag{C4}
$$

Combining (B6), (C2)--(C4) and $\operatorname{rank}\mathbf1_{[0,E]}(H_D)\le e^{\beta E}\operatorname{Tr}e^{-\beta H_D}$ gives, at $E=\Lambda m_N+o(m_N)$,

$$
\boxed{\begin{aligned}
\log\operatorname{rank}\mathbf1_{[0,E]}(H_D)
&\le d\left[(1-1/q)S_G(t,\ell;R)
+\frac1q S_{\rm int}(t,q,\kappa,\theta;D)\right]
+O(N\log N),\\
S_{\rm int}
&=\kappa R^2-\frac92\log(4t\kappa)
+8\log[2\cosh(\sqrt2qtR)]-8c-2\theta qt u_0\\
&\hspace{7mm}-\Psi\left(\frac{(1-\theta)qt}{\kappa^2}\right).
\end{aligned}}
\tag{C5}
$$

The rank-zero case is interpreted through the exponential upper bound. All parameters in (C5) are fixed as $N\to\infty$; its finite-$N$ version uses (C2), (B5), and the exact accepted kinetic heat bound. One may take the infimum over these fixed parameters after establishing the bounds.

There is a particularly transparent comparison with the preceding exponent. Set $\theta=0$ and $\kappa=9/(2R^2)$. Then

$$
\kappa R^2-\frac92\log(4t\kappa)
=S_B(t;R):=\frac92\log\frac{eR^2}{18t},
$$

so its phase term is improved from $S_B+S_F$, where $S_F=8\log[2\cosh(\sqrt2qtR)]$, to

$$
\boxed{\quad S_B+S_F-8c
-\Psi\left(\frac{4qtR^4}{81}\right).\quad}
\tag{C6}
$$

Thus the new bound has a strictly negative extensive correction even before the forest threshold is active; above that threshold the retained quartic interaction supplies an additional explicit negative correction. The floor obtained in (P8) supplies the optional $-2\theta qt u_0$ term in (C5). For an original nonannular low spectral space, the genuine scalar transfer in (P13) and min-max give the corresponding bound on the actual intersection domain. For a small-form analysis row, (P11)--(P12) provide the direct entry and preserve its covariance. Neither application identifies distinct native spectral projections.

## An allocated-Casimir interface

The independent [orbit and Casimir heat calculation](core-orbit-casimir-heat.md), equation (23), gives a second legitimate native starting point. Its proof is used as an interface here. To distinguish its kinetic fraction from the Gaussian parameter, write that fraction as $0<\sigma<1$. On a general bounded native domain use its spherical allocation, with no orbit premise. For $p>1$, $p'=p/(p-1)$, the interface retains the exact phase integral

$$
k_{\sigma\beta}\int_D e^{-2q\beta U(y)}
\mathfrak Y_y(p'q\beta)^{1/p'}\,dy,
\qquad
\mathfrak Y_y(s)=2^{-8d}\operatorname{Tr}_{\mathcal F_N}e^{-2s\Phi(y)}.
$$

Its other factors are the genuine kinetic trace at $\sigma\beta$, the full dimension $2^{8d/q}$, the allocated radial Hardy factor, and its normalized full-Casimir thermal factor. Applying (G3) at $s=\sqrt2p'qt x$, and then the same Gaussian forest argument, bounds this displayed phase integral by

$$
\begin{aligned}
\exp\bigg\{d\bigg[&\kappa R^2-\frac92\log(4\sigma t\kappa)
+\frac8{p'}\log\cosh(\sqrt2p'qtR)
-\frac{8c_p}{p'}-2\theta qt u_0\bigg]\bigg\}
\mathcal B_N\left(\frac{(1-\theta)qt}{\kappa^2}\right),
\end{aligned}
\tag{C7}
$$

where $c_p>0$ is (G3) for the interval $[\sqrt2p'qt x_0,\sqrt2p'qtR]$. The quartic coupling in (C7) is still $qt$; the additional $p'$ belongs only to the fermion Hölder factor.

The companion's full-Casimir low-tail bound uses $\epsilon_*=5/48$ and gives

$$
v_{\sigma,R}=\frac{1-\sigma}{R^2}
\left(\frac{\epsilon_*}{2}+\frac{\epsilon_*^2}{324}\right).
$$

Inserting (C7) into that actual native interface yields $\operatorname{rank}\mathbf1_{[0,E]}(H_D)\le\exp\{d[S_{\rm alloc}+o(1)]\}$, with

$$
\boxed{\begin{aligned}
S_{\rm alloc}={}&(1-1/q)S_G(\sigma t,\ell;R)\\
&+\frac1q\left[\kappa R^2-\frac92\log(4\sigma t\kappa)
+8\log2+\frac8{p'}\log\cosh(\sqrt2p'qtR)
-\frac{8c_p}{p'}\right.\\
&\hspace{18mm}\left.-2\theta qt u_0
-\Psi\left(\frac{(1-\theta)qt}{\kappa^2}\right)\right]\\
&-\frac{81t(1-\sigma)}{4R^2}
-\min\left\{\frac1{3pq},t v_{\sigma,R}\right\}.
\end{aligned}}
\tag{C8}
$$

Every cost of the kinetic and fermion allocations remains visible. In particular $\sigma t$ appears in both spatial heat factors, while $p'qt$ appears in the full fermion factor. The new interaction saving is added only after that allocation; no kinetic energy or Casimir penalty is counted twice. Equation (C8) is an optional strengthening of the actual bound, not an assertion about its optimized sign.

## What remains insufficient

Equations (C5)--(C6) are actual native improvements of order $N^2$, with the original full potential and fermion heat factor as their starting point. They do not establish that the optimized total exponent is negative in the unresolved compact-bulk range. The constant obtained in (G11) is positive but coarse; the Gaussian forest envelope weakens correlations between different commutators, and the radial envelope further loses their correlation with the exact Yukawa frequencies.

The failure is visible in a useful scaling of the explicit bound. At $q=1$, $\theta=0$, $t=s/R$ and $\kappa=k/R^2$, with fixed $s,k>0$, the uncorrected radial term grows as $(27/2)\log R$. Equation (B8) subtracts $6\log R+O(1)$, leaving $(15/2)\log R+O(1)$ in this family. The uniform Gibbs correction is bounded at fixed $s$, and the available potential floor is of order $R^{-2}$. This proves a substantial reduction in this envelope, but this parameter family still has positive growth for large $R$. It is not a proof that every possible optimization of (C5) fails.

There is also no pointwise implication from the accepted moment alternative to $U>u_0$. For example, take only one nonzero diagonal matrix, supported on an even number $k$ of color entries, with half the entries $1/\sqrt{k}$ and half $-1/\sqrt{k}$. Then $x=1$, $U=0$, $Z=N/k-1$, and $W_{\rm mom}=0$. Thus a fixed positive purity excess can coexist with zero commutator potential. This coefficient example is not a physical low-energy state; the native kinetic/charge argument (P1)--(P7) is exactly what excludes its small-potential neighborhood from low-energy native vectors.

What is still missing is a sufficiently strong joint estimate for the surviving potential, frequency distribution and physical kinetic trace, or another actual restriction on the live-bulk space. The present result supplies a positive-potential native domain, a uniform full-Clifford entropy deficit, and a finite interaction capacity while leaving that precise gap explicit. It uses neither a balanced-capture premise nor a finite-kernel replacement of ordinary child forms, and does not answer the original exact-point existence question.

## Sixty-seventh-batch continuation

The [sixty-seventh-batch complete phase calculation](core-interacting-phase-coercivity.md) proves a two-tube obstruction to this classical comparison on sufficiently large containing annuli, including its unsplit Casimir--Yukawa factor. The [local quantum comparison](core-quantum-transverse-heat.md) retains the actual transverse oscillator and gives a distinct negative local exponent, with global assembly costs still unpaid.
