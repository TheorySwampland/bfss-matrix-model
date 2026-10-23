# SU(2) high-row collar graph

Date: 2026-10-23. Batch: 089. The [entry](../ENTRY.md) was read in full. This note extends the accepted [high-row spectral-window tail](su2-high-row-spectral-window-tail.md) from two ambient derivatives to every fixed finite derivative and polynomially weighted graph. It then gives an exponentially small child cutoff source at a sublinear radius $K(R)=D R^{2/3}$, with an adjustable exponential rate.

Only the ordinary reducing sum $\mu_2>2$ is used. Its accepted Agmon estimate and spectral-window rank count are inputs, not recalculated here. The argument is local elliptic bootstrapping of the actual matrix Schrödinger equation, followed by the same finite-rank summation. No bound for the unrestricted child point spectrum or continuum is inferred.

## Complete spectral window

Use

$$
\Pi=\mathbf1_{\{\text{ordinary Spin(9) type }\mu_2>2\}},
\qquad
P_L=\mathbf1_{[0,8L]}(H_2|_{\operatorname{Ran}\Pi}),
\qquad L\ge1,
\tag{1}
$$

extended by zero on the complementary physical subspace. The actual ambient operator is

$$
H_2=-\tfrac12\Delta_B+\mathcal U_4(B)+\mathcal Y(B),
\qquad B\in\mathbb R^{27},
\tag{2}
$$

where the coefficients are the fixed quartic scalar and linear finite Clifford polynomials. The input supplies $\operatorname{rank}P_L\le C(1+L)^{81/2}$ and a uniform eigenvector tail with exponent $-c(r-C_0(1+L))^{3/2}$.

Let $q,w,j$ be fixed nonnegative integers and put $p_q=4\lceil q/2\rceil$. There are constants $C_{q,w,j}$ and a sufficiently large fixed onset $A_q$, independent of $L$, angular label and multiplicity, such that

$$
\boxed{
\begin{aligned}
&\sum_{|\alpha|\le q}
\|\mathbf1_{\{|B|>r\}}\langle B\rangle^w
\partial_B^\alpha H_2^jP_L\|\\
&\quad\le
C_{q,w,j}(1+L)^{81/4+j}
(1+L+r)^{w+p_q}
\exp\!\left[-c_q\bigl(r-C_q(1+L)\bigr)^{3/2}\right],
\qquad r\ge A_q(1+L).
\end{aligned}}
\tag{3}
$$

All derivatives are taken after the full spectral projection, into the ambient finite-fermion-fiber space. They need not preserve the physical subspace or ordinary type. No derivative is commuted through the ordinary projection.

## Fixed-order elliptic bootstrap

An actual eigenvector with energy $\lambda\in[0,8L]$ satisfies the ambient equation $H_2\psi=\lambda\psi$. On a ball of fixed radius centered at $b$, every coefficient derivative needed at a fixed order is bounded by $C_q\langle b\rangle^4$. Define $A_b=1+L+\langle b\rangle^4$.

The interior Laplacian estimate and the equation give an $H^2$ bound by $C A_b$ times the $L^2$ norm on a slightly larger ball. Differentiate the equation, retain every derivative of its polynomial coefficients, and use nested concentric balls between radii one and two. Induction gives

$$
\sum_{|\alpha|\le q}\|\partial_B^\alpha\psi\|_{L^2(B(b,1))}
\le C_q A_b^{\lceil q/2\rceil}
\|\psi\|_{L^2(B(b,2))}.
\tag{4}
$$

The constants may grow with $q$, but the total enlargement remains fixed. This is ordinary ambient elliptic regularity; the auxiliary ball cutoffs are not inserted into the high-row coercivity inequality.

Multiplication by $\langle B\rangle^w$ adds a local factor $C_w\langle b\rangle^w$. Sum the squares of (4) over a bounded-overlap exterior cover and apply the accepted weighted eigenvector norm. A fixed enlargement of the turning radius absorbs the ball radii. The inequality

$$
(s+v)^{3/2}\ge s^{3/2}+v^{3/2}\qquad(s,v\ge0)
\tag{5}
$$

absorbs the polynomial coefficient on distant balls into the displayed prefactor at $r$. Thus the individual-eigenvector bound has the polynomial degree $w+p_q$ in (3), with a fixed possibly decreased exponent coefficient $c_q>0$.

Choose an orthonormal basis of the whole $P_L$ window consisting of eigenvectors, including every multiplicity. Hilbert–Schmidt summation costs the square root of the accepted rank bound, namely $(1+L)^{81/4}$. The factor $H_2^j$ contributes at most $(8L)^j$. This proves (3) for the entire spectral window, without restricting an incoming coefficient to one child eigenstate.

Any fixed polynomial differential graph is covered by (3): a coefficient of polynomial growth degree $d$ is paid by increasing $w$ by $d$, and a differential order $q$ by the corresponding $p_q$. In particular the fixed weighted graphs needed through four slow derivatives, or through five derivatives after one child commutator, are available. The statement also holds after tensoring with arbitrary spectator Hilbert spaces, so child–spectator entanglement is allowed.

## Exact child evolution

Because $P_L$ is a reducing spectral projection, $e^{-itH_2}$ is unitary on its range and commutes with it. For every fixed tail or graph operator $T$ appearing above,

$$
\|T e^{-itH_2}P_L\|=\|T P_L\|,
\qquad t\in\mathbb R.
\tag{6}
$$

Thus every estimate in (3) is uniform for the exact child evolution at every time. Fixed time derivatives are covered by the factor $H_2^jP_L$. This uses exact spectral invariance; it does not replace the evolution by phases in a chosen finite basis.

## Child cutoff commutator

Choose a smooth scalar radial $\chi_0$ equal to one on $|B|\le1$ and zero on $|B|\ge2$, and set $\chi_K(B)=\chi_0(B/K)$ for $K\ge1$. This radial cutoff preserves the physical and high-row reducing subspaces. The exact commutator is

$$
[H_2,\chi_K]
=-\nabla\chi_K\cdot\nabla_B-\tfrac12\Delta\chi_K.
\tag{7}
$$

Every coefficient is supported in the collar $K\le|B|\le2K$. Its $s$th ambient derivative is bounded by $C_sK^{-1-s}$ for the first-order coefficient and by $C_sK^{-2-s}$ for the scalar coefficient. Applying (3) after Leibniz differentiation gives, for $q\le4$,

$$
\boxed{
\begin{aligned}
&\sum_{|\beta|\le q}
\|\langle B\rangle^w\partial_B^\beta
[H_2,\chi_K]H_2^jP_L\|\\
&\quad\le C_{q,w,j}(1+L)^{81/4+j}
K^{w-1}(1+L+K)^{12}
\exp\!\left[-c\bigl(K-C_0(1+L)\bigr)^{3/2}\right]
\end{aligned}}
\tag{8}
$$

once $K\ge A(1+L)$. The degree twelve is the convenient common choice $p_5=12$, because four derivatives of (7) require at most five derivatives of the eigenvector. Constants $c,C_0,A$ are fixed for these chosen orders. Applying any further fixed polynomial graph only changes the polynomial prefactor and the fixed constants; it does not remove the stretched-exponential tail.

## Sublinear collar with adjustable rate

Now fix $L$ and $D>0$ and take

$$
K(R)=D R^{2/3}.
\tag{9}
$$

For sufficiently large $R$, depending on $L,D$ and the fixed graph orders, $K-C_0(1+L)\ge K/2$. Therefore

$$
c\bigl(K-C_0(1+L)\bigr)^{3/2}
\ge c_D R,
\qquad c_D=2^{-3/2}cD^{3/2}.
\tag{10}
$$

Equations (3) and (8) imply, for each of the fixed weighted collar graphs $T_K$,

$$
\boxed{
\|T_{K(R)}e^{-itH_2}P_L\|
\le C_{L,D,T}(1+R)^{M_T}e^{-c_DR},
\qquad t\in\mathbb R.
}
\tag{11}
$$

For example (8) allows $M_T=2(w+12)/3$, a deliberately enlarged nonnegative power. Given any desired rate $\sigma>0$, choose a fixed $D$ with $c_D>\sigma$. The polynomial can then be absorbed into the surplus exponent for all large $R$. At the same time

$$
\frac{K(R)}R=D R^{-1/3}\longrightarrow0.
\tag{12}
$$

Thus the child cutoff can have an arbitrarily prescribed exponential decay rate while remaining in a narrowing relative binary cone. The threshold in $R$ and polynomial constants depend on the chosen fixed $D$; no uniformity as $D\to\infty$ is asserted.

## Moving collar

If $K=K(t)$, its additional Schrödinger source is retained explicitly:

$$
\partial_t\chi_K(B)
=-\frac{\dot K}{K}\,(B/K)\cdot\nabla\chi_0(B/K).
\tag{13}
$$

For $q\le4$, the same argument gives

$$
\begin{aligned}
&\sum_{|\beta|\le q}
\|\langle B\rangle^w\partial_B^\beta
(\partial_t\chi_K)H_2^jP_L\|\\
&\quad\le C_{q,w,j}\frac{|\dot K|}{K}
(1+L)^{81/4+j}K^w(1+L+K)^8
\exp\!\left[-c\bigl(K-C_0(1+L)\bigr)^{3/2}\right].
\end{aligned}
\tag{14}
$$

For (9), $\dot K/K=(2/3)\dot R/R$. This velocity factor must be kept in any time integral; it has not been bounded or absorbed into the exponent. Higher time derivatives introduce the corresponding finite derivatives of $\log K$, in addition to the exact child energy factors already covered by (3).

## Scope

The child spectral restriction is essential. These estimates use the accepted linear radial coercivity on the ordinary sum $\mu_2>2$. Merely knowing Schwartz decay for a broader positive-point sector does not give (10), an adjustable exponential rate, or a comparable moving-collar budget.

This note closes the child cutoff and its fixed weighted graph estimates for that reducing window. It does not by itself make a full physical normal-band construction uniform on the growing region $|B|\le D R^{2/3}$; any constants or remainders in that construction must still be tracked there. It also does not estimate a time integral without the duration and the moving-collar factor in (14). No higher-rank eigenvalue or spectral exclusion is obtained. The new deduction awaits independent review.
