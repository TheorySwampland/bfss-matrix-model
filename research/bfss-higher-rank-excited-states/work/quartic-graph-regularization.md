# Quartic graph regularization

Date: 2026-10-16. Batch: 048. Status: a uniform graph-equivalent regularization of compact approximate eigenvectors at a nearly quadratic momentum scale; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the complete [quartic operator and inherited domain](weighted-quartic-core-operator.md), the accepted positive commutator in [characteristic normal profile](characteristic-normal-profile.md#positive-commutator), and the [graph-small characteristic flux construction](tetrahedral-microlocal-flux.md). No old coefficient or certificate is rerun.

## Result

Use the actual operator on the full 45-dimensional normal configuration space and complete finite coefficient fiber:

$$
P_\lambda=\mathcal K_4-\lambda
=\frac12D^{\mathsf T}GD+W_\lambda(Y),
\qquad
W_\lambda=\mathcal V_4 I+\mathcal F_1(s)+\mathcal F_r(b)-\lambda I.
\tag{1}
$$

Here $G$ is the accepted invertible kinetic matrix of signature $(35,10)$, the scalar potential has degree four, and the full Clifford term has degree one. Fix $|\lambda|\le L$.

There are fixed $K,C>0$ such that, for $R\ge2$, the following momentum scale suffices:

$$
n_R=\left\lceil\sqrt{2\log_2R}\right\rceil,
\qquad
M_R=KR^2\,2^{n_R}=R^{2+o(1)}.
\tag{2}
$$

For every compact smooth equivariant $u$ supported in $B_R$, one can construct a compact smooth equivariant $v$ supported in $B_{3R}$ satisfying

$$
\boxed{
\|u-v\|
\le C\frac R{M_R}\|P_\lambda u\|
+CR^{-2}\|u\|,
}
\tag{3}
$$

$$
\boxed{
\|P_\lambda(u-v)\|
\le C\|P_\lambda u\|+CR^{-1}\|u\|,
}
\tag{4}
$$

and, for every fixed pair of multi-indices,

$$
\boxed{
\|Y^\alpha D^\beta v\|
\le C_{\alpha,\beta}R^{|\alpha|}M_R^{|\beta|}\|u\|.
}
\tag{5}
$$

No moment or momentum hypothesis on $u$ is imposed. The construction uses a scalar radial Fourier cutoff followed by a scalar radial configuration cutoff, so it preserves every inherited covariance, conjugation sign, and half-return condition. The complete Clifford matrix remains in the residual throughout.

Consequently, if $u_j$ is any hypothetical normalized compact approximate-eigenvector sequence with $R_j\to\infty$ and bounded real energies, the normalized $v_j$ constructed above has the same properties and

$$
\|u_j-v_j\|+\|P_{\lambda_j}(u_j-v_j)\|\longrightarrow0.
\tag{6}
$$

Normalization changes the stated bounds only by quantities tending to zero. Thus the near-kernel question admits representatives with nearly quadratic momentum growth in their global support radius. This removes a need to retain arbitrary additional oscillations at much larger momentum scales, such as the explicit $R^6$ perturbations of the preceding batch. It does not yet control the derivative flux across the remaining outer collars.

## Exact polynomial Fourier commutator

Choose a fixed smooth radial high-pass symbol $h(\xi)$ with values in $[0,1]$, equal to zero for $|\xi|\le1$ and to one for $|\xi|\ge2$. Set

$$
H_M=h(D/M),\qquad Q_M=1-H_M.
\tag{7}
$$

The kinetic term commutes with both multipliers exactly. Polynomiality gives the exact finite left-quantized identity

$$
[P_\lambda,H_M]
=-\sum_{1\le|\alpha|\le4}
\frac{(1/i)^{|\alpha|}}{\alpha!}
(\partial_Y^\alpha W_\lambda)(Y)
(\partial_\xi^\alpha h_M)(D),
\quad h_M(\xi)=h(\xi/M).
\tag{8}
$$

Each Fourier symbol on the right is supported in $M\le|\xi|\le2M$. The identity follows by the finite Taylor expansion of the polynomial potential inside the Fourier kernel. In particular there is no derivative of $u$ on the right side of (8).

A first, coarser consequence for $\operatorname{supp}u\subset B_R$ is

$$
\|[P_\lambda,Q_M]u\|
\le C\left(\frac{R^3}{M}+\frac{R^2}{M^2}
+\frac R{M^3}+\frac1{M^4}\right)\|u\|
\qquad(R,M\ge1).
\tag{9}
$$

One can obtain (9) directly by Taylor expanding $W(Y)-W(Y')$ about the input point $Y'$ and using the weighted $L^1$ moments of the Schwartz convolution kernel. This already yields graph-equivalent smoothing at $M\gg R^3$. The gain in (2) comes from keeping the frequency annulus in (8), rather than estimating its input by the whole norm.

## Exterior kernel tail

The low-pass kernel of $Q_M$ is $M^{45}q(M(Y-Y'))$ with $q$ Schwartz. Since $u$ is supported in $B_R$, outside $B_{2R}$ one has $H_Mu=-Q_Mu$. Repeated kernel estimates give, for fixed nonnegative integers $a,k,N$,

$$
\|1_{|Y|\ge2R}\langle Y\rangle^aD^kH_Mu\|
\le C_{a,k,N}R^aM^k(MR)^{-N}\|u\|.
\tag{10}
$$

The same bound holds for the compact-frequency annular multipliers occurring in (8), with their explicit factors $M^{-|\alpha|}$. For example, on the exterior kernel support $|Y-Y'|\ge R$ and $|Y|\le2|Y-Y'|$. Polynomial output weights can therefore be absorbed by additional kernel decay. Schur's two integral bounds prove (10).

Whenever $M\ge KR^2$, each finite collection of tails needed below is $O_N(R^{-N})\|u\|$, uniformly in $M$, after increasing the kernel decay order. This includes the tails with the polynomial potential, two derivatives, and the accepted first-order commutator observable. Constants in this statement are uniform over every dyadic step used below.

## High-frequency positive commutator

Use the accepted symmetric observable and identity

$$
A=\frac12\bigl(Y\cdot GD+D^{\mathsf T}GY\bigr),
\qquad
i[P_\lambda,A]=D^{\mathsf T}G^2D-B(Y),
\tag{11}
$$

$$
B(Y)=(GY)\cdot\nabla\mathcal V_4(Y)I
+\mathcal F(GY),\qquad \|B(Y)\|\le C\langle Y\rangle^4.
\tag{12}
$$

Its useful feature is the positive matrix $G^2$, despite the indefinite original kinetic form. This identity is an input; the new step is to apply it to the Fourier high-pass part

$$
w=H_Mu,
\qquad \|Dw\|\ge M\|w\|.
\tag{13}
$$

The vector $w$ is Schwartz. On $B_{2R}$, the potential term in (11) is bounded by $CR^4\|w\|^2$, while the complement contributes an arbitrarily rapid tail by (10). Also

$$
\|Aw\|\le CR\|Dw\|+O_N(R^{-N})\|u\|.
\tag{14}
$$

The zeroth-order coefficient of $A$ is absorbed into the first term using (13). Pairing (11) with $w$, using (13), and choosing fixed $K$ sufficiently large absorb $CR^4\|w\|^2$ into the positive kinetic term whenever $M\ge KR^2$. Cauchy–Schwarz and Young's inequality then give

$$
\boxed{
\|D H_Mu\|
\le CR\|P_\lambda H_Mu\|
+O_N(R^{-N})\|u\|.
}
\tag{15}
$$

No self-adjoint realization at infinity is used: all terms are defined on the Schwartz high-pass part of a compact test vector, and the identity follows by integration by parts.

Set

$$
\delta=\|P_\lambda u\|,\qquad a(M)=\|H_Mu\|.
\tag{16}
$$

On $B_{2R}$, the polynomial coefficient of an order-$j$ term in (8) is $O(R^{4-j})$. Since $H_{M/2}=1$ on the Fourier support of every derivative of $h_M$, all terms in (8) act only on $H_{M/2}u$. The exterior part is controlled by (10). Therefore

$$
\|[P_\lambda,H_M]u\|
\le C\frac{R^3}{M}a(M/2)
+O_N(R^{-N})\|u\|.
\tag{17}
$$

Combining (13), (15), (17), and
$P_\lambda H_Mu=H_MP_\lambda u+[P_\lambda,H_M]u$
gives the frequency recurrence

$$
\boxed{
a(M)\le C\frac RM\delta
+C\frac{R^4}{M^2}a(M/2)
+O_N(R^{-N})\|u\|,
\qquad M\ge KR^2.
}
\tag{18}
$$

This estimate controls both kinetic signs and the full fiber. In particular it does not assume that a high-frequency component is elliptic; characteristic high-frequency components satisfy the same supported-radius recurrence.

## Nearly quadratic cutoff

Enlarge the fixed $K$ if necessary and put

$$
M_j=KR^2\,2^j,\qquad a_j=a(M_j).
\tag{19}
$$

For $j\ge1$, the coefficient of $a_{j-1}$ in (18) is at most $4^{-j}$. The error constants remain uniform in $j$. Starting from $a_0\le\|u\|$, induction yields

$$
\boxed{
a_j\le C\frac R{M_j}\delta
+\left(2^{-j(j+1)}+C_NR^{-N}\right)\|u\|.
}
\tag{20}
$$

The product of the recurrence coefficients is
$\prod_{k=1}^j4^{-k}=2^{-j(j+1)}$.
The source term has a uniform constant because $M_j/M_{j-1}=2$ and $4^{-j}\le1/4$. The repeated exterior errors form a geometric sum bounded by $4/3$ times their uniform bound. Consequently neither constant in (20) grows with the number of dyadic steps.

Use (17) once more with (20) at $j-1$. For $j\ge1$,

$$
\begin{aligned}
\|P_\lambda H_{M_j}u\|
&\le C\delta
+C\frac{R^3}{M_j}2^{-(j-1)j}\|u\|
+C_NR^{1-N}\|u\|\\
&\le C\delta
+C\left(R\,2^{-j^2}+C_NR^{1-N}\right)\|u\|.
\end{aligned}
\tag{21}
$$

Choose $j=n_R$ from (2). Then $2^{-j^2}\le R^{-2}$. Taking, for example, exterior decay order $N=3$ gives

$$
\|H_{M_R}u\|
\le C\frac R{M_R}\delta+CR^{-2}\|u\|,
\tag{22}
$$

$$
\|P_\lambda H_{M_R}u\|
\le C\delta+CR^{-1}\|u\|.
\tag{23}
$$

The square-root logarithm in (2) compensates for the remaining factor $R$ in (21). In particular, for every fixed $\varepsilon>0$ the momentum cutoff is eventually smaller than $R^{2+\varepsilon}$ up to a fixed constant. No unproved limit with a growing differentiation order is used; the frequency iteration has uniform constants and uses only a fixed finite set of polynomial commutators and kernel estimates.

## Compact equivariant representative

Choose a fixed smooth scalar radial cutoff $\zeta_R(Y)=\zeta(Y/R)$ equal to one on $B_{2R}$ and supported in $B_{3R}$, and set

$$
v=\zeta_R Q_{M_R}u.
\tag{24}
$$

Every inherited transformation is orthogonal on the configuration space, with a unitary action on the coefficient fiber. Thus both factors in (24) commute with all inherited actions, including the prescribed finite characters. The result belongs to the actual compact smooth domain.

By (10), the discarded spatial tail has arbitrarily rapid graph decay:

$$
\|(1-\zeta_R)Q_{M_R}u\|
+\|P_\lambda((1-\zeta_R)Q_{M_R}u)\|
\le C_NR^{-N}\|u\|.
\tag{25}
$$

The differentiated cutoff terms use at most two derivatives of the Schwartz tail. The quartic multiplication term uses a weight of degree four; bounded $\lambda$ causes no further cost. Equations (22), (23), and (25) prove (3) and (4).

Before the spatial cutoff, $Q_{M_R}u$ has Fourier support in $|\xi|\le2M_R$. Leibniz's rule and Plancherel therefore give (5). The spatial cutoff introduces rapidly decaying Fourier tails, so exact band limitation is not claimed for the compact vector $v$. The actual derivative and mixed-position bounds (5) are sufficient to record its momentum regularity.

For normalized approximate eigenvectors, (3) implies $\|v_j\|\to1$, while (4) implies that $u_j-v_j$ tends to zero in the graph norm of the actual minimal operator. After division by $\|v_j\|$, the normalized sequence remains graph equivalent and has residual at most $C\|P_{\lambda_j}u_j\|+C/R_j$.

## What the representative choice resolves

The preceding [characteristic flux construction](tetrahedral-microlocal-flux.md#tetrahedral-angular-localization) produces actual equivariant perturbations with vanishing graph norm but large outer-collar flux. Such perturbations do not define distinct limiting graph classes. Equations (3)–(6) now provide an explicit regular representative of every hypothetical approximate-eigenvector class, rather than assuming that every original representative has well-behaved collar derivatives.

For the explicit preceding construction at wavelength parameter $M_{\mathrm{noise}}=R^6$, collar scale $\ell\asymp R^{1/4}$, and target flux $a_R=R^{1/4}$, its norm is $O(R^{-41/8})$. Applying the linear map (24) and the elementary commutator bound gives

$$
\|[P_\lambda,\chi_R]\,\zeta_R Q_{M_R}v_R^{\mathrm{noise}}\|
\le C\left(\frac{M_R}{\ell}+\ell^{-2}\right)
\|v_R^{\mathrm{noise}}\|
=O(R^{-27/8+o(1)})\longrightarrow0.
\tag{26}
$$

Thus this representative choice removes that concrete large-flux contamination. This conclusion uses the already established norm of the perturbation, not a rerun of its construction.

## Remaining collar issue

For a normalized regularized candidate, (5) alone gives at an outer cutoff of scale $\ell\asymp R^{1/4}$

$$
\|[P_\lambda,\chi_R]v\|
\le C\left(\frac{M_R}{\ell}+\ell^{-2}\right)
=R^{7/4+o(1)}.
\tag{27}
$$

This bound is much larger than the available quarter-power supported gap. The accepted global supported-radius derivative estimate gives the same leading power without the subpolynomial factor. The regularization theorem therefore does not yet absorb this collar, prove compactness of its derivative flux, or establish an approximate eigenvector.

Nor does it rule out characteristic graph-small perturbations at the classical momentum scale $R^2$. The earlier explicit perturbation required a much higher frequency because its polynomial potential was estimated directly by size. A construction satisfying the actual eikonal equation could behave differently; none is assumed here.

The result is a support-adapted regularization of small-residual families. It does not assert that a fixed global Fourier cutoff is uniformly bounded on the whole minimal graph domain, or that arbitrary configuration cutoffs are graph continuous. The remaining question concerns characteristic transport and collar control for the improved representatives, with all momenta up to the natural nearly quadratic scale still present.
