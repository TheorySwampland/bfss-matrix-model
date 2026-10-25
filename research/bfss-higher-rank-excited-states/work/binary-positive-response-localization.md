# Binary positive response localization

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) was read fully, together with the current moving-parent task. The actual positive-energy response admits a proper position and momentum localization whose error is smaller than every fixed inverse power of the outer radius, including in each fixed polynomial differential source norm. The precise scale conditions are $K\delta\to\infty$ and $\Lambda\delta^2\to\infty$. The Hamiltonian cutoff source retains both spatial currents and the complete quartic momentum commutator. Exact subtraction of the prepared point window is also retained, with its small loss of literal compact support quantified. These deductions await independent review.

## Response and scale

Let $P$ be a fixed finite sum of complete positive physical child eigenspaces, including the center Clifford spectator. Put $Q=1-P$, $H_P=H|_{\operatorname{Ran}P}$ and

$$
S=Q\mathcal MP,
\qquad
X_\delta=\sum_{e\in\sigma(H_P)}
(H-e-i\delta)^{-1}Q\mathcal MP_e,
\qquad 0<\delta\le1.
\tag{1}
$$

Here $H=H_2=-\Delta_B/2+U+V_F$, $\rho=\langle B\rangle$, and $\mathcal M=(|\nabla U|^2+V_F(\nabla U))/4$ is the actual completed force multiplier. All norms are operator norms from the finite input space $P$ to the full physical child space. The [positive response domain](binary-positive-response-domain.md) gives

$$
QX_\delta=X_\delta,
\qquad
HX_\delta-X_\delta H_P=S+i\delta X_\delta,
\qquad
\|X_\delta\|\le C\delta^{-1/2},
\qquad
\|\rho^s\mathcal MX_\delta\|\le C_s\delta^{-(s+7/2)}.
\tag{2}
$$

Its complete Schwartz estimate is, for integers $s,k\ge0$,

$$
p_{s,k}(X_\delta)
:=\sum_{|\gamma|\le k}\|\rho^s\partial_B^\gamma X_\delta\|
\le C_{s,k}\delta^{-(s+2k+1/2)}.
\tag{3}
$$

The stronger first-derivative bound $\|\rho^s\nabla X_\delta\|\le C_s\delta^{-(s+1)}$ will also be used below. No other-point or continuous output is removed from (1).

For $R\to\infty$, choose

$$
\delta=R^{-q},
\qquad K=R^\alpha,
\qquad \Lambda=R^\beta,
\qquad
0<q<\alpha<1,
\qquad \beta>2q.
\tag{4}
$$

The exponents are fixed. Constants may depend on their strict margins. The condition $\alpha<1$ places the proper child cutoff inside a sublinear binary cone when the center radius is comparable to $R$.

## Proper phase localization

Choose real radial smooth cutoffs $0\le\chi,\vartheta\le1$, both one on the unit ball and zero outside the ball of radius two. Define, on all twenty-seven child coordinates,

$$
\chi_K(B)=\chi(B/K),
\qquad \Theta_\Lambda=\vartheta(p_B/\Lambda),
\qquad
T_R=\chi_{2K}\Theta_\Lambda\chi_K.
\tag{5}
$$

This is the proper localization used in the [bounded physical fast graph](binary-ground-fast-graph-comparison.md#bounded-fast-graph), now with general scales. Its outer plateau equals one on the entire support of its inner plateau. The kernel has compact input and output base support, and $\|T_R\|\le1$. Each factor preserves physical Gauss equivariance and simultaneous rotations. The final spatial multiplication does not commute with the momentum cap and is not discarded.

For each integer $N\ge0$, write

$$
G_N(R)=(K\delta)^{-N}+(\Lambda\delta^2)^{-N}.
\tag{6}
$$

The quantitative localization estimate is

$$
\boxed{
p_{s,k}\bigl((T_R-I)X_\delta\bigr)
\le C_{s,k,N}\delta^{-(s+2k+1/2)}G_N(R),
\qquad s,k,N\in\mathbb N_0.
}
\tag{7}
$$

In particular every fixed seminorm in (7) is $O(R^{-L})$ for every prescribed $L>0$. Indeed the right side is

$$
C_{s,k,N}R^{q(s+2k+1/2)}
\left[R^{-N(\alpha-q)}+R^{-N(\beta-2q)}\right],
\tag{8}
$$

and $N$ may be chosen after $s,k,L$ are fixed. This is a statement about a fixed finite source family at a time, not a bound uniform over all Schwartz seminorm orders.

For the spatial part, the product rule and (3) give

$$
p_{s,k}\bigl((1-\chi_K)X_\delta\bigr)
\le C_{s,k,N}K^{-N}
\delta^{-(s+N+2k+1/2)}.
\tag{9}
$$

Every derivative of the cutoff is supported at $|B|\asymp K$ and supplies an additional $K^{-1}$. The corresponding reduction in response derivative order only improves (9).

For the momentum part, commute polynomial position weights through $1-\Theta_\Lambda$. Every resulting term is a differentiated momentum multiplier with the same high-momentum support. It gains $\Lambda^{-N}$ after applying $N$ more derivatives to the input. Since $s$ is an integer, these polynomial weights control $\rho^s$ and conversely. Thus, uniformly for $K,\Lambda\ge1$,

$$
\begin{aligned}
p_{s,k}\bigl((1-\Theta_\Lambda)\chi_KX_\delta\bigr)
&\le C_{s,k,N}\Lambda^{-N}p_{s,k+N}(\chi_KX_\delta)\\
&\le C_{s,k,N}\delta^{-(s+2k+1/2)}
(\Lambda\delta^2)^{-N}.
\end{aligned}
\tag{10}
$$

Differentiating a momentum multiplier contributes further $\Lambda^{-1}$ factors. Spatial cutoff multiplication is uniformly bounded on each fixed $p_{s,k}$ for $K\ge1$. Finally

$$
T_R-I=(\chi_K-I)+\chi_{2K}(\Theta_\Lambda-I)\chi_K
\tag{11}
$$

proves (7), including the outer cutoff and its derivative terms.

For later finite source inventories, if

$$
\mathcal D=\sum_\gamma a_\gamma(B)\partial_B^\gamma,
\qquad
w(\mathcal D)=\max_\gamma\bigl(\deg a_\gamma+2|\gamma|\bigr),
\tag{12}
$$

then (7) implies

$$
\boxed{
\|\mathcal D(T_R-I)X_\delta\|
\le C_{\mathcal D,N}\delta^{-(w(\mathcal D)+1/2)}G_N(R).
}
\tag{13}
$$

Matrix polynomial coefficients are allowed. A finite collection of actual source words may therefore be handled by taking the maximum of its displayed weighted degrees; no unspecified universal derivative count is needed.

## Hamiltonian cutoff source

The exact commutator is

$$
\begin{aligned}
[H,T_R]
={}&[H,\chi_{2K}]\Theta_\Lambda\chi_K
+\chi_{2K}[U+V_F,\Theta_\Lambda]\chi_K\\
&+\chi_{2K}\Theta_\Lambda[H,\chi_K],\\
[H,\chi_K]
={}&-\nabla\chi_K\cdot\nabla
-\frac12\Delta\chi_K.
\end{aligned}
\tag{14}
$$

The inner current has, for example, the explicit unweighted bound

$$
\|[H,\chi_K]X_\delta\|
\le C_N\left(K^{-1}\delta^{-1}
+K^{-2}\delta^{-1/2}\right)(K\delta)^{-N}.
\tag{15}
$$

This uses the stronger first-derivative estimate from (2)–(3). The same product-rule argument gives every fixed weighted derivative norm with additional fixed powers already accounted for by (13). The outer current in (14) vanishes on the unfiltered inner-cutoff input because its coefficient is supported outside the inner plateau. Its remaining action is on $(\Theta_\Lambda-I)\chi_KX_\delta$, which is controlled by (10).

The middle term in (14) is also retained exactly. In left coefficient ordering, the polynomial identity is

$$
\boxed{
[U+V_F,\Theta_\Lambda]
=-\sum_{1\le|\gamma|\le4}
\frac{(-i)^{|\gamma|}}{\gamma!}
\bigl(\partial_B^\gamma(U+V_F)\bigr)
\bigl(\partial_p^\gamma\vartheta(p/\Lambda)\bigr).
}
\tag{16}
$$

The derivatives of $V_F$ vanish after order one. The quartic terms through order four have not been replaced by a principal symbol. Each differentiated momentum multiplier has transition support $\Lambda\lesssim|p|\lesssim2\Lambda$ and norm $O(\Lambda^{-|\gamma|})$, so (10) gives an arbitrary additional $(\Lambda\delta^2)^{-N}$ gain. Polynomial coefficients and any further fixed source word add only their fixed degree cost.

Equivalently, after retaining the terms (14)–(16), their complete source estimate can be summarized by

$$
[H,T_R]X_\delta
=H(T_R-I)X_\delta
-(T_R-I)\bigl(S+X_\delta H_P+i\delta X_\delta\bigr).
\tag{17}
$$

The Hamiltonian has weighted degree four in the convention (12), and $S$ is a fixed Schwartz source. Consequently, for every fixed polynomial differential word $\mathcal D$ and every $L>0$,

$$
\boxed{
\|\mathcal D[H,T_R]X_\delta\|=O(R^{-L}).
}
\tag{18}
$$

The same conclusion holds for $[\mathcal M,T_R]X_\delta$. Spatial cutoffs commute with $\mathcal M$; its momentum commutator is the analogous finite polynomial sum through degree six. Alternatively apply (13) to $\mathcal M(T_R-I)X_\delta-(T_R-I)\mathcal MX_\delta$. The required source seminorms of $\mathcal MX_\delta$ follow from (3) and its fixed polynomial coefficients.

## Exact point subtraction and localized equation

Define the response used for an off-window correction by

$$
Y_R=QT_RX_\delta.
\tag{19}
$$

It has finite-rank Schwartz range and takes values exactly in the full complement of $P$. The point subtraction is small in every fixed Schwartz seminorm:

$$
Y_R-T_RX_\delta=-PT_RX_\delta
=-P(T_R-I)X_\delta,
\qquad
p_{s,k}(PT_RX_\delta)
\le C_{s,k,N}\delta^{-1/2}G_N(R).
\tag{20}
$$

The first equality is important for support. $T_RX_\delta$ is properly supported at $|B|\le4K$, whereas $Y_R$ also contains the actual Schwartz point tail in (20). It is not literally compactly supported. That tail is $O(R^{-L})$ for every prescribed $L$, and may be kept explicitly or handled by the same physical source estimates.

Since $Q$ commutes with $H$ and $QX_\delta=X_\delta$, the exact localized equation is

$$
\boxed{
HY_R-Y_RH_P
=S+i\delta Y_R+\mathcal E_R,
\qquad
\mathcal E_R=Q(T_R-I)S+Q[H,T_R]X_\delta.
}
\tag{21}
$$

For every fixed source word $\mathcal D$ and $L>0$, $\|\mathcal D\mathcal E_R\|=O(R^{-L})$. This follows from (18), the Schwartz tails of $S$, and the finite-rank Schwartz range of $P$. Therefore

$$
\|Y_R\|\le C\delta^{-1/2}+O(R^{-L}),
\qquad
\|HY_R-Y_RH_P-S\|
\le C\delta^{1/2}+O(R^{-L}).
\tag{22}
$$

The full multiplier bound is preserved:

$$
\boxed{
\|\rho^s\mathcal MY_R\|
\le C_s\delta^{-(s+7/2)}+O(R^{-L}),
\qquad s\in\mathbb N_0,
}
\tag{23}
$$

because $Y_R-X_\delta=Q(T_R-I)X_\delta$ is small in every fixed polynomial source norm. The same observation preserves all weighted derivative bounds (3), up to $O(R^{-L})$ errors. In particular $Y_R\in D(H)\cap D(\mathcal M)$; the bounded adjoint rows $Y_R^*H$ and $Y_R^*\mathcal M$ are well-defined on those domains.

For the bounded self-adjoint response generator $B_R=i(Y_R-Y_R^*)$, these actual-domain products also give

$$
\|B_R\|\le C\delta^{-1/2},
\qquad
\|[\mathcal M,B_R]\|
\le2\bigl(\|\mathcal MY_R\|
+\|Y_R\|\,\|\mathcal MP\|\bigr)
\le C\delta^{-7/2}+O(R^{-L}).
\tag{24}
$$

These statements retain all $Q\mathcal MP$ output. The exact $Q$ subtraction removes only the specified point window, not the embedded continuous spectrum.

## Compatible sublinear graph scale

The useful specialization

$$
\boxed{\Lambda=K^2=R^{2\alpha},\qquad 0<q<\alpha<1}
\tag{25}
$$

makes both localization margins positive. In (6) the two gains are respectively $R^{-N(\alpha-q)}$ and $R^{-2N(\alpha-q)}$. On a center annulus with $m\asymp R$, the actual elementary bounded-graph ratios become

$$
\frac Km=O(R^{-(1-\alpha)}),
\quad
\frac\Lambda{m^2}=O(R^{-2(1-\alpha)}),
\quad
\frac\Lambda{Km}=O(R^{-(1-\alpha)}),
\quad
\frac{K^3}{m\Lambda}=O(R^{-(1-\alpha)}).
\tag{26}
$$

Thus the same force and common-kinetic commutator ratios used in the existing bounded graph remain small, with a common power $R^{-(1-\alpha)}$. Equation (26) supplies compatible scales; it does not substitute for choosing the actual graph depth and the finite source-word family in a physical reconstruction.

The result resolves localization of the varying regularized response and its literal cutoff sources. It gives no parent propagator estimate by itself. The response norm and finite source costs in (3), (13) and (23) must still be combined with the physical reconstruction amplitude, its outer derivatives and the chosen propagation interval.
