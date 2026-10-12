# Transfer of a finite core count to a massive spectral window

A lower bound on the 256th outer Dirichlet level suppresses the entire global massive spectral window in a smaller ball, with arbitrarily high polynomial accuracy. The proof combines the quantitative radius-residence bound in [core-soft-flow.md](core-soft-flow.md) with the coefficient-independent comparison of global and Dirichlet spectral filters in [core-projection-count.md](core-projection-count.md). No inner eigenvalue bound, global zero-state information, or point-spectrum hypothesis is required.

Written 2026-10-12, eleventh batch. This is a conditional core-separation theorem; it does not prove its local count premise.

The twelfth-batch [450-dimensional ground-state trial](core-trial.md) gives an opposing upper count from explicit truncated anisotropy and boundary ratios. Those rank-dependent ratios remain unproved, so neither result decides whether the lower-count premise below holds beyond the turning region.

## Result

Fix $0<a<b<B<\infty$. Write $H_N$ for the canonical global physical BFSS Hamiltonian, and $\lambda_i(R)$ for its ordered physical Dirichlet eigenvalues on $B_R$. Suppose

$$
\lambda_{256}(R_1)\ge\frac{B}{2N},
\qquad L=R_1-R_0>0.
\tag{1}
$$

There is a finite constant $D=D(a,b,B)$ such that, whenever $L>2D\sqrt N$, for every fixed $m>0$,

$$
\boxed{
\left\|\mathbf1_{B_{R_0}}
\mathbf1_{[a/(2N),b/(2N)]}(H_N)\right\|
\le C_m(a,b,B)\left(1+\frac L{\sqrt N}\right)^{-m}.
}
\tag{2}
$$

The constants are independent of $N$, the two radii, and the BFSS potential bound. At $R_i=C_i s_N$, $0<C_0<C_1$, the right side can be made $O(N^{-p})$ for every fixed $p>0$. In particular, under (1), every normalized global eigenvector with eigenvalue in the stated massive window has probability $1-O(N^{-p})$ outside $B_{C_0s_N}$ for every fixed $p$. Equation (2) also covers superpositions throughout the global spectral window, including its continuous part.

This strengthens the earlier conditional positive-eigenspace estimate in [core-separation.md](core-separation.md). The lower bound (1) remains unproved beyond the turning region.

## Radius residence

Put

$$
A=\frac a2,
\qquad C=\frac{b+B}{2},
\qquad q=\frac BC>1.
$$

Thus $0<A<a<b<C<B$. Let $C(q)$ be the explicit constant in [core-soft-flow.md, equations (3)–(4)](core-soft-flow.md). The scale-uniform plateau theorem there states that

$$
e\le\lambda_i(r_1)\le\lambda_i(r_0)\le qe,
\qquad \lambda_{256}(r_1)\ge q^2e,
\qquad i\le255
\quad\Longrightarrow\quad
(r_1-r_0)\sqrt e\le C(q).
\tag{3}
$$

For each $i\le255$, consider the set of radii in $[R_0,R_1]$ at which

$$
\frac A{2N}\le\lambda_i(R)\le\frac C{2N}.
$$

The selected ordered eigenvalue is continuous and nonincreasing. Cover this energy interval by the geometric bands $[e_k,qe_k]$, where

$$
e_k=\frac C{2N}q^{-(k+1)},\qquad k=0,\ldots,K,
\qquad e_K<\frac A{2N}\le qe_K.
$$

The radius preimage of each band is an interval, possibly empty. By (1) and domain monotonicity, $\lambda_{256}(R)\ge B/(2N)$ throughout the radius interval. Also $q^2e_k\le q^2e_0=B/(2N)$. Hence (3) bounds the length of every band preimage. Summing the geometric series gives

$$
\left|\left\{R\in[R_0,R_1]:
\lambda_i(R)\in[A/(2N),C/(2N)]\right\}\right|
\le \frac{C(q)\sqrt{2q/A}}{1-q^{-1/2}}\sqrt N.
\tag{4}
$$

Endpoints and a possible constant segment at a band endpoint only produce harmless overcounting. Thus one may take

$$
D=255\frac{C(q)\sqrt{2q/A}}{1-q^{-1/2}}.
\tag{5}
$$

The union of all bad radius sets has measure at most $D\sqrt N$. If $L>2D\sqrt N$, it cannot cover the outer half of $[R_0,R_1]$. Choose

$$
R\in(R_0+L/2,R_1)
$$

outside that union. No eigenvalue with index at most 255 lies in $[A/(2N),C/(2N)]$ at this radius. Every remaining eigenvalue is at least $B/(2N)>C/(2N)$. Consequently the entire physical Dirichlet spectrum at the selected radius avoids the enlarged window:

$$
\boxed{
\sigma(H_D(B_R))\cap[A/(2N),C/(2N)]=\varnothing.
}
\tag{6}
$$

The selected radius depends only on the Dirichlet eigenvalue curves and the fixed mass endpoints, before any global vector is chosen.

## Spectral filter transfer

Choose a fixed real $f\in C_c^\infty((A,C))$ that equals one on $[a,b]$. Equation (6) gives

$$
f(2NH_D(B_R))=0.
\tag{7}
$$

The interior comparison in [core-projection-count.md](core-projection-count.md) follows from the self-adjoint doubled charge

$$
\mathcal D_R=
\begin{pmatrix}0&Q_{\min,R}^*\\Q_{\min,R}&0\end{pmatrix},
\qquad
\mathcal D_R^2=
\operatorname{diag}(H_D(B_R),Q_{\min,R}Q_{\min,R}^*).
$$

For completeness, the comparison uses the following domain facts. A bounded radial Lipschitz multiplier preserves both the minimal and maximal charge domains. The minimal-domain statement follows by graph closure from the product rule, and the maximal-domain statement follows by duality. The doubled operator is self-adjoint for every closed densely defined minimal charge, and its scalar commutator has norm at most $\|\nabla\chi\|_\infty/\sqrt2$. Bounded distance weights therefore satisfy

$$
\|e^{s\rho}e^{it\mathcal D_R}e^{-s\rho}\|
\le e^{s|t|/\sqrt2}
\qquad (|\nabla\rho|\le1).
$$

Sending $s$ to infinity between separated radial supports gives propagation speed $1/\sqrt2$. A maximal-domain vector supported strictly inside the ball can be approximated in its charge graph norm by physical smooth compactly supported vectors: use interior mollification for the constant principal coefficients, smoothness of the potential on the compact support, and gauge averaging. Its zero extension thus lies in the global charge domain and has the same differential charge image.

Before a wave from $B_{R_0}$ reaches $\partial B_R$, finite propagation and this extension property identify its doubled evolution with the global doubled evolution, by uniqueness of the self-adjoint evolution equation. Their first components are respectively $\cos(t\sqrt{H_D(B_R)})$ and $\cos(t\sqrt{H_N})$. This proves their equality on supported data for $|t|/\sqrt2<R-R_0$, first for smooth data and then by density. No potential estimate enters the resulting time interval or the unitary norm bounds.

Fourier inversion for the even Schwartz function $h(s)=f(s^2)$ now yields, for zero extension $J_R$ and every $u$ supported in $B_{R_0}$,

$$
\begin{aligned}
\|f(2NH_N)u-J_Rf(2NH_D(B_R))u\|
&\le C_{f,m}\left(1+\frac{R-R_0}{\sqrt N}\right)^{-m}\|u\|\\
&\le C_m\left(1+\frac L{\sqrt N}\right)^{-m}\|u\|.
\end{aligned}
\tag{8}
$$

The first $u$ in the Dirichlet expression denotes its restriction to the ball. The comparison uses only support, so no form-domain assumption on $u$ is necessary. Combining (7) and (8) gives

$$
\|f(2NH_N)\mathbf1_{B_{R_0}}\|
\le C_m\left(1+L/\sqrt N\right)^{-m}.
$$

Take adjoints, and use $f(2NH_N)P=P$ for $P=\mathbf1_{[a/(2N),b/(2N)]}(H_N)$. This proves (2).

## Scope

The argument needs a positive lower endpoint $a$. It supplies no suppression of the full interval $[0,b/(2N)]$, which can contain the zero state and the positive near-zero directions constructed in [core-soft-flow.md, equation (15)](core-soft-flow.md). Their form energy is of order $L^{-2}$, below the fixed positive mass window when $L\gg\sqrt N$.

The count premise remains the decisive missing input. Conversely, if the global massive spectral projection has inner-core norm bounded below by a fixed inverse power of $N$ at natural radii along a rank subsequence, then (1) cannot hold eventually on that subsequence. This is a count-versus-core-concentration alternative, not an unconditional construction of 256 low levels or an exclusion of positive point spectrum.
