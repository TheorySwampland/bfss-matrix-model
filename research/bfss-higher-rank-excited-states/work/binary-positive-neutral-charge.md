# Binary positive neutral charge

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) and the current high-frequency task were read fully. The actual normalized child column has a bounded first-order charge defect at every center momentum. Its charge error is $O(r^{-5+q/2})$, and its center derivative is $O(r^{-6+q/2})$. Exact commutation with the complete center Clifford carrier removes every coefficient multiplying a derivative of the input from this defect. This is a neutral-column statement; the physical fast graph and normal-form pullback require their own charge comparison. These deductions await independent review.

## Complete point multiplet and response

Let $P$ be a fixed finite sum of entire positive eigenspaces of the physical child Hamiltonian $H_2$, retaining both parities, every charge partner and the full center Clifford spectator. Write $Q=1-P$ and $E_P=H_2|_P$. Each actual self-adjoint child charge $Q_{2,\alpha}$ obeys $Q_{2,\alpha}^2=H_2$. Its spectral calculus therefore gives

$$
Q_{2,\alpha}P=PQ_{2,\alpha},
\qquad q_\alpha=Q_{2,\alpha}|_P,
\qquad q_\alpha^2=E_P,
\qquad \|q_\alpha\|\le\sqrt{E_+},
\tag{1}
$$

where $E_+=\max\sigma(E_P)$. This is exact invariance of the complete eigenspace under the actual charges, not invariance under the force multiplier. Selecting one ordinary type, one parity or an incomplete positive multiplet would not justify (1).

Use the [complete positive response](binary-positive-response-domain.md)

$$
X_\delta=\sum_{e\in\sigma(E_P)}
(H_2-e-i\delta)^{-1}Q\mathcal MP_e,
\qquad B_\delta=i(X_\delta-X_\delta^*).
\tag{2}
$$

All charge products below keep the actual full output. Strong charge commutation with $H_2$ and its spectral projections gives

$$
\boxed{
\begin{aligned}
Q_{2,\alpha}X_\delta
&=\sum_e(H_2-e-i\delta)^{-1}
Q Q_{2,\alpha}\mathcal MP_e,\\
[Q_{2,\alpha},X_\delta]
&=\sum_e(H_2-e-i\delta)^{-1}
Q[Q_{2,\alpha},\mathcal M]P_e.
\end{aligned}}
\tag{3}
$$

The commutator in the second line is evaluated on the actual Schwartz range of $P_e$. It is not declared bounded on arbitrary child fields. Both right-hand sources in (3) are fixed finite-rank Schwartz sources orthogonal to $P_e$. There is no projection inserted between $Q_{2,\alpha}$ and $\mathcal M$. The complete complementary response, including continuous child output, remains in (3).

The same positive-energy LAP and charge-resolvent proof as for (2) apply to these actual sources. In particular

$$
\|Q_{2,\alpha}X_\delta\|
+\|[Q_{2,\alpha},X_\delta]\|
+\|[Q_{2,\alpha},B_\delta]\|
\le C_\alpha\delta^{-1/2}.
\tag{4}
$$

These are bounded full-output operators. The first bound also follows from $\|Q_{2,\alpha}X\|^2=\langle X,H_2X\rangle$ and the actual resolvent equation. For every fixed weighted child derivative seminorm, the first two quantities in (3) have the same powers of $\delta$ as $X_\delta$ itself, with different fixed source constants.

Let $r=|C|$ and use the actual radial parameters

$$
\delta(C)=r^{-q},
\qquad K(C)=r^\alpha,
\qquad \Lambda(C)=r^{2\alpha},
\qquad 0<q<\alpha\le\frac14,
\qquad a(C)=m(C)^{-5}\asymp r^{-5}.
\tag{5}
$$

The analytic resolvent disk and chain rule from the [radial response theorem](binary-positive-radial-response.md) apply to each source in (3). Thus every finite center derivative of the operators in (4) gains $r^{-|\mu|}$, with the same remaining $\delta^{-1/2}$ factor. All regularization derivatives are included.

## Literal normalized column

Use the actual uncut response unitary and proper child localization from the [exterior column](binary-positive-exterior-column.md):

$$
\begin{aligned}
V(C)&=e^{ia(C)B_{\delta(C)}},\\
T(C)&=\chi_{2K(C)}\vartheta(p_B/\Lambda(C))\chi_{K(C)},\\
Z(C)&=T(C)V(C)P,
\qquad N(C)=(Z(C)^*Z(C))^{-1/2}|_P,
\qquad J(C)=Z(C)N(C).
\end{aligned}
\tag{6}
$$

The last $J$ denotes only the normalized neutral child column, before the physical fast graph. Its exact identity is $J(C)^*J(C)=P$. The proper cutoff and all center derivatives satisfy $N-P=O(r^{-L})$ for every prescribed $L$ in each fixed source norm. In particular $[q_\alpha,N]$ is rapid, since $q_\alpha$ is the fixed bounded matrix in (1).

The actual charge cutoff commutator is

$$
\begin{aligned}
[Q_{2,\alpha},T]
={}&[Q_{2,\alpha},\chi_{2K}]\Theta_\Lambda\chi_K
+\chi_{2K}[\mathcal P_\alpha,\Theta_\Lambda]\chi_K
+\chi_{2K}\Theta_\Lambda[Q_{2,\alpha},\chi_K],\\
[Q_{2,\alpha},\chi_K]
={}&-i\sum_Ac_{A,\alpha}\partial_A\chi_K,
\end{aligned}
\tag{7}
$$

where $Q_{2,\alpha}=\sum_Ac_{A,\alpha}p_A+\mathcal P_\alpha(B)$ is the actual charge and $\Theta_\Lambda=\vartheta(p_B/\Lambda)$. Its quadratic superpotential gives the exact finite momentum commutator

$$
[\mathcal P_\alpha,\Theta_\Lambda]
=-\sum_{1\le|\nu|\le2}
\frac{(-i)^{|\nu|}}{\nu!}
(\partial_B^\nu\mathcal P_\alpha)
(\partial_p^\nu\vartheta(p/\Lambda)).
\tag{8}
$$

Every term in (7)–(8) applied to $VP$ is rapid in $r$, together with every fixed center derivative. This follows from the [proper response localization](binary-positive-response-localization.md): $K\delta\to\infty$ and $\Lambda\delta^2\to\infty$, while $(V-I)P$ retains its factor $a$ in each fixed source graph. The inner and outer spatial Clifford currents and both superpotential momentum orders are kept; the kinetic part commutes with the scalar momentum cap exactly.

On the actual charge domain, bounded-commutator Duhamel gives

$$
[Q_{2,\alpha},V]
=ia\int_0^1 e^{i(1-t)aB}
[Q_{2,\alpha},B]e^{itaB}\,dt,
\qquad
\|[Q_{2,\alpha},V]\|\le Ca\delta^{-1/2}.
\tag{9}
$$

The identity is legitimate because $B$ has finite range in the actual charge domain and (4) supplies a bounded commutator. Combining (1), (6)–(9) gives the literal defect

$$
\begin{aligned}
Q_{2,\alpha}J-Jq_\alpha
={}&[Q_{2,\alpha},T]VPN
+T[Q_{2,\alpha},V]PN
+Z[q_\alpha,N].
\end{aligned}
\tag{10}
$$

Consequently, for every fixed finite center derivative order,

$$
\boxed{
\begin{aligned}
\|\partial_C^\mu(Q_{2,\alpha}J-Jq_\alpha)\|
&\le C_\mu r^{-5-|\mu|+q/2},\\
\|J-P\|&\le Cr^{-5+q/2},\\
\|\partial_C^\mu J\|
&\le C_\mu r^{-5-|\mu|+q/2},\qquad |\mu|\ge1.
\end{aligned}}
\tag{11}
$$

The last line retains the derivative of $B_{\delta(C)}$ inside $V$, the derivatives of $K$ and $\Lambda$ in $T$, and the exact normalization derivative. In particular the response term $a\,\partial_CB_\delta$ has the same order as $(\partial_Ca)B_\delta$.

## Exact center Clifford relation

Let $c_{\alpha j}^{\rm cen}$ be the constant center Clifford coefficients of the product charge. They satisfy

$$
\{c_{\alpha i}^{\rm cen},c_{\alpha j}^{\rm cen}\}
=\delta_{ij}I,
\qquad
\{Q_{2,\alpha},c_{\alpha j}^{\rm cen}\}=0.
\tag{12}
$$

The operators $H_2$, $\mathcal M$, $P$, $X_\delta$ and $B_\delta$ are even child operators and act trivially on the center Clifford spectator. The scalar child cutoffs have the same property. Functional calculus of their finite Gram preserves it. Because the whole center carrier was retained in $P$, these are exact intertwining identities:

$$
c_{\alpha j}^{\rm cen}P=Pc_{\alpha j}^{\rm cen},
\qquad
\boxed{c_{\alpha j}^{\rm cen}J
=J(c_{\alpha j}^{\rm cen}|_P).}
\tag{13}
$$

Define the full neutral and finite-reference charges

$$
S_{0,\alpha}=Q_{2,\alpha}
+\sum_jc_{\alpha j}^{\rm cen}p_{C,j},
\qquad
S_{P,\alpha}=q_\alpha
+\sum_j(c_{\alpha j}^{\rm cen}|_P)p_{C,j}.
\tag{14}
$$

Their squares are $T_C+H_2$ and $T_C+E_P$, respectively, on the physical product core and its closed realization. On a smooth compact exterior coefficient $f(C)\in P$, equations (10) and (13) give

$$
\boxed{
S_{0,\alpha}Jf-JS_{P,\alpha}f
=R_\alpha(C)f,
\qquad
R_\alpha=Q_{2,\alpha}J-Jq_\alpha
-i\sum_jc_{\alpha j}^{\rm cen}\partial_jJ,
\qquad
\|R_\alpha(C)\|\le Cr^{-5+q/2}.
}
\tag{15}
$$

There is no center-momentum factor on the right. It cancels by the exact relation (13), rather than being bounded under a momentum cap. Thus the identity extends by closure to the first-order coefficient graph at arbitrary center momenta. The actual child charge output in (10) remains full; the center cancellation does not project it back to $P$.

## Neutral extraction consequence

The first-order identity also controls the adjoint neutral extraction without assuming derivatives of that extraction in advance. Let $u$ belong to the maximal domain of $S_{0,\alpha}$ and let $\eta(C)$ be a smooth scalar cutoff supported in this exterior, with bounded first derivative. Testing (15) against $u$ gives the distributional identity

$$
S_{P,\alpha}(\eta J^*u)
=\eta J^*S_{0,\alpha}u
-\eta R_\alpha^*u
-i\sum_j(c_{\alpha j}^{\rm cen}|_P)
(\partial_j\eta)J^*u.
\tag{16}
$$

The right side is in $L^2$. Since $q_\alpha$ is bounded and the center principal symbol is elliptic, $\eta J^*u$ lies in the reference charge domain, and its square identity yields

$$
\boxed{
\|p_C(\eta J^*u)\|
\le C\left(
\|\eta S_{0,\alpha}u\|
+\|\eta r^{-5+q/2}u\|
+\||\nabla\eta|u\|\right).
}
\tag{17}
$$

In particular its momentum tail above any $K>0$ is bounded by the right side divided by $K$. This estimate has no fixed upper momentum cap and no $p_C^J$ loss. It concerns the actual normalized neutral column only. Applying it to arbitrary physical parent data still requires the charge-compatible physical fast injection and normal-form pullback; a Hamiltonian source estimate with high center derivatives is not a substitute for that remaining step.
