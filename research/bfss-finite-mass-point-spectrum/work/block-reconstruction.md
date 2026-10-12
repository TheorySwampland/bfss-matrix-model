# Physical reconstruction from block coefficients

The first-root coefficients reconstruct the actual exterior state up to an error with a finite first physical-radius moment. This includes the part discarded by the off-block cutoff. Consequently a first radius moment of the original eigenstate is equivalent to the summed first slow-radius moment of its retained coefficients. Neither moment is presumed. The reconstruction also permits the angular localization source to be retained as an explicit operator between coefficients, leaving a three-halves-weighted error.

The input is the [ordered root partition](root-partition.md), [actual fast capture](block-line-projection.md), and [complement moment](block-complement-moment.md). The argument uses their actual physical vectors and exact unitary slice maps. It does not require an inverse of the analysis map or a common fast line across charts. Written 2026-10-12, eleventh batch; no separate independent review has been added.

## Analysis and synthesis

Let $H_N\Psi=\varepsilon\Psi$, $\|\Psi\|=1$, and choose $R\ge4$. Write $\rho_R$ for the radial cutoff equal to zero on $r\le R$ and one on $r\ge2R$, and set

$$
\psi_R=\rho_R\Psi,
\qquad
M_0=\|\psi_R\|^2,
\qquad
Q_R=q_N[\psi_R].
\tag{1}
$$

Write $\chi_\alpha$ for the homogeneous scalar root partition, so $\sum_\alpha\chi_\alpha^2=1$ on $r>0$. On its binary chart let $t_\alpha$ be the off-block radius, $\zeta_\alpha=\zeta(t_\alpha)$ the fixed cutoff with $0\le\zeta\le1$, $\zeta=1$ on $t\le1$, and $\zeta=0$ on $t\ge2$. Let $U_\alpha$ be the exact physical slice unitary and $J_\alpha$ the normalized even equivariant fast-line inclusion. The scalar angular multiplier $\chi_\alpha$ is distinct from the fast section used to define $J_\alpha$.

Define a radial-cutoff-free analysis operator and its adjoint by

$$
\begin{aligned}
(T\phi)_\alpha
&=J_\alpha^*U_\alpha\zeta_\alpha\chi_\alpha\phi,\\
T^*\eta
&=\sum_\alpha\chi_\alpha\zeta_\alpha
 U_\alpha^*J_\alpha\eta_\alpha.
\end{aligned}
\tag{2}
$$

The second expression means the physical reconstruction on the indicated chart, extended by zero where its scalar multiplier vanishes. The factors and the slice map are interpreted in their corresponding physical or slice variables. On physical coefficients this reconstruction is gauge invariant. Contractivity of $J_\alpha^*$ and the quadratic partition imply

$$
\|T\phi\|^2
\le\sum_\alpha\|\zeta_\alpha\chi_\alpha\phi\|^2
\le\|\phi\|^2,
\qquad
0\le A:=T^*T\le I.
\tag{3}
$$

For the actual exterior state put

$$
u_\alpha=U_\alpha\zeta_\alpha\chi_\alpha\psi_R,
\qquad
\eta_\alpha=J_\alpha^*u_\alpha,
\qquad
w_\alpha=(1-P_\alpha)u_\alpha,
\qquad P_\alpha=J_\alpha J_\alpha^*.
\tag{4}
$$

These are the same coefficients as in [the projected equation](block-channel-equation.md), with the radial cutoff applied before $T$. Their slow support obeys $B=\|b\|\ge R/2$, since the original vector has $t\le2$ and $r^2=B^2+t^2\ge R^2$. Projection changes fast support but does not change this slow support.

## Weighted synthesis

For $p\ge0$ define

$$
c_p(R)=\left(1+\frac{16}{R^2}\right)^{p/2}.
\tag{5}
$$

For every coefficient family supported in the slow sets just described,

$$
\boxed{
\|r^{p/2}T^*\eta\|^2
\le c_p(R)\sum_\alpha\|B^{p/2}\eta_\alpha\|^2.
}
\tag{6}
$$

To prove this, use pointwise Cauchy--Schwarz with the angular weights $\chi_\alpha$, rather than with their products with $\zeta_\alpha$. Since $\sum\chi_\alpha^2=1$,

$$
\|r^{p/2}T^*\eta\|^2
\le\sum_\alpha
\|r^{p/2}\zeta_\alpha U_\alpha^*J_\alpha\eta_\alpha\|^2.
$$

Every term on the right has $t_\alpha\le2$. Thus
$r^p=(B^2+t_\alpha^2)^{p/2}\le c_p(R)B^p$ on its support. The unitary slice map and the normalization of $J_\alpha$ prove (6). No Gaussian moment or rank-dependent coefficient is needed for this synthesis estimate: the cutoff remains in the synthesized vector.

The corresponding analysis estimate is

$$
\boxed{
\sum_\alpha\|B^{p/2}(T\phi)_\alpha\|^2
\le\|r^{p/2}\phi\|^2,
}
\tag{7}
$$

whenever the right side is finite. Indeed, $B$ commutes with fiber contraction and $B\le r$ on the slice. Apply contractivity before summing the squared cutoffs. Both inequalities extend from finite branch families and truncated weights by norm convergence and monotone convergence.

## Removed off-block part

The root geometry gives pointwise

$$
t_\alpha^2\le CN^3\frac{\delta_X^2}{r^2},
\qquad
\delta_X^2=\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2.
\tag{8}
$$

Hence the part removed before fast projection has the measured first moment

$$
\begin{aligned}
\mathcal T_1
&:=\sum_\alpha\int
 r\,\mathbf1_{\{t_\alpha\ge1\}}
 \chi_\alpha^2|\psi_R|^2\,dX\\
&\le CN^3\int r^{-1}\delta_X^2|\psi_R|^2\,dX\\
&\le CN^3\left[
\frac{Q_R}{R}
+\left(C_N+R^{-3}\right)M_0\right],
\qquad C_N=4\sqrt{2N(N^2-1)}.
\end{aligned}
\tag{9}
$$

The final line is the proved $p=1$ [weighted physical form estimate](moving-block.md#weighted-physical-form), applied directly to $\psi_R$. It does not assume an unweighted quartic, kinetic, or radius expectation. The angular partition disappears from this bound through $\sum\chi_\alpha^2=1$, so only the radial form $Q_R$ is needed.

## Reconstruction error

Set $\delta_R=\psi_R-T^*\eta=(I-A)\psi_R$. The exact identity $u_\alpha=J_\alpha\eta_\alpha+w_\alpha$ gives

$$
\boxed{
\begin{aligned}
\delta_R&=d_t+d_f,\\
d_t&=\sum_\alpha\chi_\alpha^2
(1-\zeta_\alpha^2)\psi_R,\\
d_f&=\sum_\alpha\chi_\alpha\zeta_\alpha
U_\alpha^*w_\alpha.
\end{aligned}
}
\tag{10}
$$

Pointwise convexity and $0\le1-\zeta_\alpha^2\le\mathbf1_{\{t_\alpha\ge1\}}$ give $\|r^{1/2}d_t\|^2\le\mathcal T_1$. For $d_f$, repeat the weighted synthesis argument, retaining $\zeta_\alpha$ with $w_\alpha$. The complement need not itself have bounded fast support. Its cutoff does, so

$$
\|r^{1/2}d_f\|^2
\le c_1(R)\sum_\alpha\int B\|w_\alpha(b)\|_f^2\,db
=c_1(R)\mathcal W_1.
$$

The [actual complement theorem](block-complement-moment.md) supplies $\mathcal W_1\le CN^{9/2}\mathcal F$, with the previously defined summed charge budget $\mathcal F$. Therefore

$$
\boxed{
\|r^{1/2}\delta_R\|
\le\sqrt{\mathcal T_1}+\sqrt{c_1(R)\mathcal W_1}<\infty.
}
\tag{11}
$$

This is an estimate on the difference between the actual physical state and the synthesized coefficients. It does not assert invertibility of $T$, or that $TT^*$ is the identity on the coefficient space.

For $0<\varepsilon\le b/(2N)$, define $\nu(R)=\int_{r\ge R}|\Psi|^2$. The exact radial IMS identity gives $Q_R\le\varepsilon M_0+CR^{-2}\nu(R)$ and $M_0\le\nu(R)$. At the established scale $R\gg N^{23/2}$, the tail version of the complement estimate has $\mathcal W_1\le CN^{7/2}\nu(R)$. Thus

$$
\boxed{
\|r^{1/2}\delta_R\|\le CN^{9/4}\sqrt{\nu(R)}.
}
\tag{12}
$$

The removed off-block part is the larger term in this conservative bound. Both terms of (10) vanish for $r<R/2$, so (11) also implies
$\|\delta_R\|\le\sqrt{2/R}\,\|r^{1/2}\delta_R\|$.

The same statements apply to each fixed normalized physical charge partner. The sixteen-partner domination from [the projected equation](block-channel-equation.md#chart-dependent-charge) controls sums of the corresponding budgets. Reconstruction itself requires a common physical input: coefficients of different chart-dependent partner states are not asserted to reconstruct one state. For the coupled system, retain a common finite Clifford-orbit matrix and use its Hilbert--Schmidt norm throughout.

## Moment equivalence

For each fixed rank and actual eigenstate covered above,

$$
\boxed{
\int r|\Psi|^2<\infty
\quad\Longleftrightarrow\quad
\sum_\alpha\int B\|\eta_\alpha(b)\|^2\,db<\infty.
}
\tag{13}
$$

The forward implication is (7). For the reverse implication, (6) makes $r^{1/2}T^*\eta$ square integrable, while (11) does the same for the difference from $\psi_R$. The original state equals $\psi_R$ outside $r=2R$, and its interior first moment is bounded by $2R\|\Psi\|^2$. This proves (13) without a new tail premise or a nonzero lower bound on the retained norm.

Equation (13) identifies where a future first-moment theorem must act. The obstruction is in the retained slow coefficients; it cannot be hidden entirely in the fast complement or in the discarded off-block region.

## Angular source

For a fixed selected spinor $v_\alpha$ on each branch, define

$$
(L\phi)_\alpha
=J_\alpha^*U_\alpha\zeta_\alpha
[Q_{v_\alpha},\chi_\alpha]\phi.
\tag{14}
$$

The exact Clifford symbol, $B\le r$, and the root partition cost imply

$$
\boxed{
\|B^{3/2}L\phi\|^2
\le CN^4\|r^{1/2}\phi\|^2.
}
\tag{15}
$$

This is a row estimate on arbitrary input with the displayed moment, not a moment assumption on $\Psi$. Applying it to the already controlled $\delta_R$ gives the exact angular source decomposition

$$
\boxed{
L\psi_R=K\eta+L\delta_R,
\qquad K=LT^*,
\qquad
\|B^{3/2}L\delta_R\|
\le CN^2\left(\sqrt{\mathcal T_1}
+\sqrt{c_1(R)\mathcal W_1}\right).
}
\tag{16}
$$

At the mass scale, the final bound is $CN^{17/4}\sqrt{\nu(R)}$. The radial cutoff commutator is separate and has bounded physical support. The operator $K$ connects different chart coefficient spaces and can be nonlocal in their slow variables. Its definition does not prove symmetry, a common domain, or a useful dilation commutator. Those structural questions are treated in [Block frame connection](block-frame-connection.md). Equation (16) is an exact source closure with a stronger error, not an assertion that the resulting coefficient operator is already a self-adjoint global channel Hamiltonian.
