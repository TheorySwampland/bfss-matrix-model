# Complete child signed partition current

Date: 2026-10-20. Batch: 068. Status: exact cancellation of the signed cutoff current for one complete-child principal, an explicit positive charge realization retaining its large child connection, and higher-order bounds for the actual finite-child projection leakage. The construction preserves the full child Hamiltonian and the projection order. It does not identify independently constructed physical channel responses with one common response. The unit [entry](../ENTRY.md) was read in full.

The input is the actual complete-band child estimate in [SU(3) complete-band continuum localization](su3-complete-band-continuum-localization.md), equations (6a)--(6b). The physical application must still retain the [deep child source](su4-deep-child-return-source.md) and its full source Gram. The finite-child charge-orbit moments used below are those already retained in the [actual binary source](su4-positive-threshold-resolvent.md), equations (8)--(9). No moment is assigned to a child continuum vector.

## Complete common principal

Let

$$
K=H_3+T_y,\qquad T_y=-\frac12\Delta_y,\qquad
P=\Pi_M\otimes1_y,\qquad Q=1-P,
\tag{1}
$$

where $\Pi_M$ is the actual finite child point projection in the complete-band theorem. Thus $[K,Q]=0$. Its range is finite dimensional in the child factor; it is not finite dimensional after tensoring with the free spectator.

Take a finite real smooth partition on this same complete product space,

$$
\sum_{j=1}^n\chi_j^2=1,\qquad
Wu=(\chi_1u,\ldots,\chi_nu),\qquad W^*W=1.
\tag{2}
$$

The functions are physical gauge-invariant multipliers. Any angular or Jacobi comparison needed to put the actual columns on this common product has already been made before (2) is used. The identity is not asserted for path weights whose original physical partition has a deficit.

A deep cutoff can have the form

$$
\chi_{\rm d}=\chi\!\left(\frac{\rho_3}{\varepsilon r}\right),
\qquad r=\langle y\rangle,\qquad
|d_{X_3}\chi_{\rm d}|\le\frac{C}{\varepsilon r},
\qquad |d_y\chi_{\rm d}|\le\frac Cr.
\tag{3}
$$

The following calculation keeps the child derivative in (3). It neither substitutes a fine free Hamiltonian for $H_3$ nor estimates this derivative independently against the deep return.

For the actual kinetic normalization in (1), the scalar product rule gives

$$
\boxed{
\begin{aligned}
\sum_j\chi_j[K,\chi_j]&=V_\chi,\\
\sum_j[K,\chi_j]\chi_j&=-V_\chi,\\
\sum_j[K,\chi_j^2]&=0,
\qquad V_\chi=\frac12\sum_j|d\chi_j|^2.
\end{aligned}
}
\tag{4}
$$

The potential and fermionic multiplication terms commute with each scalar cutoff. The first-order terms cancel because $\sum_j\chi_jd\chi_j=0$. The two ordered families in the first two lines have opposite signs. Keeping only one of them leaves the critical multiplier $V_\chi$.

On the child transition of (3), this multiplier can be as large as $C\varepsilon^{-2}r^{-2}$. Combining that size with the $\varepsilon^2$ bound of the complete-band theorem gives only a fixed constant. It does not give a small current or prove a contraction by taking $\varepsilon\downarrow0$. Equation (4) instead cancels the signed pair before estimating either factor.

The same conclusion holds with the actual projection outside the whole current:

$$
Q\sum_j[K,\chi_j^2]Q=0.
\tag{5}
$$

In particular, define the positive operators $E_j=Q\chi_j^2Q$ on $Q\mathscr H$. They satisfy $\sum_jE_j=Q$ and $\sum_j[K_Q,E_j]=0$, where $K_Q=K|_{Q\mathscr H}$. This exact order does not require $Q$ to commute with $\chi_j$.

## Positive charge connection

There is an explicit principal that incorporates the entire connection in (3), including its child component. Choose one complete physical product charge $S$ with

$$
S^2=K,\qquad [S,a]=-i\sum_\mu c_\mu\,\partial_\mu a
\tag{6}
$$

for scalar physical multipliers. The index $\mu$ runs over the complete child and spectator coordinates; the $c_\mu$ are its fixed first-order Clifford coefficients. All physical symmetry restrictions remain in the charge domain.

On the finite path factor put

$$
\mathsf P=WW^*,\qquad
\Gamma_\mu=[\mathsf P,\partial_\mu\mathsf P],\qquad
S_\parallel=S_{\rm diag}-i\sum_\mu c_\mu\Gamma_\mu.
\tag{7}
$$

The matrices $\Gamma_\mu$ are skew-adjoint. The partition is real, so $W^*\partial_\mu W=0$. The projection identity gives

$$
\partial_\mu\mathsf P+[\Gamma_\mu,\mathsf P]=0,
\qquad
\Gamma_\mu W=-\partial_\mu W.
\tag{8}
$$

Consequently, on the physical core and then on its closed charge domain,

$$
\boxed{
[S_\parallel,\mathsf P]=0,\qquad
S_\parallel W=WS.
}
\tag{9}
$$

For each fixed positive aperture, the cutoffs can be smoothly completed across the fixed inner region with bounded derivatives. The correction in (7) is then a bounded self-adjoint multiplication operator on the charge Hilbert space. Thus $S_\parallel$ is self-adjoint on the original diagonal charge domain. Gauge invariance of the cutoffs preserves the physical subspace.

Choose $\gamma>0$ and define the positive closed form operator

$$
H_\parallel=S_\parallel^2+\gamma(1-\mathsf P).
\tag{10}
$$

Both $\mathsf P$ and $1-\mathsf P$ reduce it. Its restriction to $\mathsf P\mathscr H^n$ is exactly $WKW^*$, and its complementary restriction is at least $\gamma$. The identities are therefore

$$
\boxed{
H_\parallel W=WK,\qquad
W^*(H_\parallel-z)^{-1}W=(K-z)^{-1},
\quad \operatorname{Im}z\ne0.
}
\tag{11}
$$

This construction uses the charge square, so its positivity does not require a separate lower bound for a fermionic multiplication potential. The child terms in $\Gamma$ may have size $(\varepsilon r)^{-1}$. They are part of the principal in (10), not an error whose norm is multiplied by a localized resolvent.

Transport the actual child projection by

$$
\mathsf Q=WQW^*.
\tag{12}
$$

It is an orthogonal projection on the coherent path bundle and reduces $H_\parallel$. In particular,

$$
\boxed{
\mathsf Q(H_\parallel-z)^{-1}\mathsf Q
=WQ(K-z)^{-1}QW^*.
}
\tag{13}
$$

Neither $\mathsf Q$ nor $Q$ is replaced by the diagonal family of separately cut child projections.

The position weights commute with $W$. Hence the complete-band estimate transfers directly to (13), with the same constant. If $m$ is supported in $\rho_3\le\varepsilon r$, the actual ordered deep estimate becomes

$$
\boxed{
\|r^{-1}m\,\mathsf Q(H_\parallel-z)^{-1}
\mathsf Qm^*r^{-1}\|
\le \widetilde C_M\varepsilon^2,
\qquad \operatorname{Re}z\le M+b.
}
\tag{14}
$$

Here $m$ acts identically in each path component. Equation (14) retains the large child connection exactly through (10)--(13). It is a model selected inverse for one complete common child principal. It does not identify that principal with the actual physical higher-rank synthesis.

## Separate projection compression

The projection leakage can be described without taking a derivative of a continuum eigenfunction. On the $Q$ space define

$$
A_j=Q\chi_jQ,\qquad
L_j=P\chi_jQ,\qquad
C_j=P[K,\chi_j]Q=K_PL_j-L_jK_Q,
\tag{15}
$$

where $K_P=K|_{P\mathscr H}$. The final equality is an identity on the operator core, used afterwards only in its first-form realization.

Let

$$
B=\sum_jL_j^*L_j\ge0.
\tag{16}
$$

Resolving the intermediate identity as $Q+P$ proves

$$
\boxed{\sum_jA_j^2=Q-B.}
\tag{17}
$$

Thus the compressed multipliers $A_j$ do not satisfy the square partition in (2). The full column with components $A_j$ and $L_j$ is the isometry $WQ$ resolved into its $Q$ and $P$ path slots. Deleting the $L_j$ slots changes its Gram by $B$.

The two separately compressed current families obey

$$
\boxed{
\begin{aligned}
\sum_jA_j[K_Q,A_j]
&=QV_\chi Q-\sum_jL_j^*C_j,\\
\sum_j[K_Q,A_j]A_j
&=-QV_\chi Q+\sum_jC_j^*L_j.
\end{aligned}
}
\tag{18}
$$

Indeed the first identity inserts $Q+P$ between $\chi_j$ and $[K,\chi_j]$ in (4). For the second use $[K,\chi_j]^*=-[K,\chi_j]$. Summing the two gives

$$
\boxed{
\sum_j\bigl(A_j[K_Q,A_j]+[K_Q,A_j]A_j\bigr)
=-[K_Q,B].
}
\tag{19}
$$

This is the precise finite-child leakage left by separate compression. The critical IMS terms cancel even here. The remaining ordered products in (18), rather than separate terms such as $L_j^*K_PL_j$ and $BK_Q$, are the useful first-graph source expressions.

## Finite child leakage bound

Fix an outer annulus $r\asymp R$, put $a=\varepsilon R\ge1$, and take $0<\varepsilon\le1$. Suppose the actual partition has a child-independent value in the inner child region:

$$
\chi_j=c_j(y)+\eta_j,\qquad
\eta_j=0\quad\hbox{for }\rho_3\le c a.
\tag{20}
$$

For the deep piece $c_j=1$; for its complementary pieces $c_j=0$. More general smoothly varying child-independent values are allowed, with their natural outer derivative bounds. The required cutoff bounds are

$$
|d_{X_3}\eta_j|\le C a^{-1},\qquad
|d_y\eta_j|\le C R^{-1},\qquad
|d_y^2\eta_j|\le C R^{-2},
\tag{21}
$$

with these derivatives supported in the child tail of (20). A smooth inner recut is retained separately.

The actual finite child space and its complete charge orbit obey

$$
\|\rho_3^q\Pi_M\|<\infty,\qquad
\|\rho_3^q S_3\Pi_M\|<\infty,\qquad
0\le q<\frac52,
\tag{22}
$$

for each fixed child charge $S_3$ with $S_3^2=H_3$. These are finite-dimensional operator norms. Because $Pc_j(y)Q=0$, (20)--(22) imply

$$
\|L_j\|\le C_q a^{-q}.
\tag{23}
$$

For the child current, pair against a finite child vector $\phi$. The charge form identity is

$$
\langle\phi,[H_3,\chi_j]u\rangle
=\langle S_3\phi,[S_3,\chi_j]u\rangle
+\langle\phi,[S_3,\chi_j]S_3u\rangle.
\tag{24}
$$

The bounded coefficient $[S_3,\chi_j]$ has size $a^{-1}$ and is supported in the tail $\rho_3\gtrsim a$. Both finite bra vectors in (24) have the moment in (22). Thus the child part of $C_j$ has Hilbert output norm at most $C_qa^{-q-1}$ times the complete child first charge graph of $u$. This argument does not bound an arbitrary ordinary Cartesian child gradient by $H_3$.

The spectator identity

$$
[T_y,\chi_j]=-\nabla_y\chi_j\cdot\nabla_y-\frac12\Delta_y\chi_j
\tag{25}
$$

uses (21) and the same finite child tail. With $\mathcal V_K=D((K+1)^{1/2})$, the resulting estimate is

$$
\begin{aligned}
\|C_ju\|
&\le C_q\left[
a^{-q-1}\|u\|_{D((H_3+1)^{1/2})}
+R^{-1}a^{-q}\|\nabla_yu\|
+R^{-2}a^{-q}\|u\|
\right]\\
&\le C_q a^{-q-1}\|u\|_{\mathcal V_K}.
\end{aligned}
\tag{26}
$$

The last inequality uses $a=\varepsilon R$, $0<\varepsilon\le1$, and $R\ge1$. The first graph is the complete product graph. No child-energy expansion of a continuum response is made.

Equations (23) and (26) give

$$
\boxed{
\|L_j^*C_ju\|
\le C_q a^{-(2q+1)}\|u\|_{\mathcal V_K}.
}
\tag{27}
$$

The reflected term $C_j^*L_j$ has the corresponding form-adjoint estimate. Write $\mathcal V_{K,a}=\{u:r^au\in\mathcal V_K\}$. Thus the annular weighted pairing in (19) has size

$$
C_q\varepsilon^{-(2q+1)}
R^{s+t-(2q+1)}
\|v\|_{\mathcal V_{K,-t}}\,
\|u\|_{\mathcal V_{K,-s}}.
\tag{28}
$$

Every fixed $q>1/2$ gives more than two powers; $q>1$ gives more than three. The Gram defect $B$ itself has gain $2q$. These estimates require only finite child point moments. Their constants are not claimed uniform as the cone aperture tends to zero. For each fixed aperture, the extra exterior powers distinguish these leakage terms from the critical IMS multiplier.

The simpler commutator $[Q,\chi_j]$ consists of $L_j$ and its adjoint. Its corresponding current $[Q,[K,\chi_j]]$ consists of $C_j$ and its form adjoint. Thus any actual rearrangement of a single finite projection must retain a linear leakage term with the orders $q$ or $q+1$, rather than automatically assigning it the quadratic order in (27).

## Regular child penalty

The physical deep-row response can use the regular child operator

$$
h_3=H_3+\mathcal B,\qquad
\mathcal B=C_3C_3^*\ge0,
\tag{29}
$$

where the actual complete source column $C_3$ and its bounded positive penalty are retained. This operator is distinct from $H_3$ in (1). Its coherent parallel realization is

$$
H_\parallel^{h}=H_\parallel+W\mathcal BW^*.
\tag{30}
$$

The nonlocal penalty is transported as the displayed full operator. It is not replaced by independent diagonal penalties on the cut path copies. Exact intertwining gives

$$
\boxed{
H_\parallel^{h}W=W(h_3+T_y),\qquad
W^*(H_\parallel^{h}-z)^{-1}W=(h_3+T_y-z)^{-1}.
}
\tag{31}
$$

The finite projection in (1) generally does not reduce this regular operator. Instead,

$$
\boxed{
[H_\parallel^{h},\mathsf Q]
=W[\mathcal B,Q]W^*.
}
\tag{32}
$$

There is no cutoff derivative in (32), but the actual penalty leakage remains. Finite child rank alone supplies neither spectator decay nor a limiting absorption estimate for this leakage. The complete-band estimate for $H_3$ is therefore not transferred to $h_3$ by (31). Such a transfer requires the actual regular-response argument and source Gram.

## Common response condition

The exact cancellation has a precise compatibility requirement. Suppose the actual comparisons have put responses $u_j$ in the same complete child space. For any chosen common response $u$,

$$
\boxed{
\sum_j[K,\chi_j^2]u_j
=\sum_j[K,\chi_j^2](u_j-u).
}
\tag{33}
$$

For physical extraction columns $I_j$ and a common comparison column $I_0$, the corresponding identity is

$$
\boxed{
\sum_jI_j[K,\chi_j^2]u_j
=I_0\sum_j[K,\chi_j^2](u_j-u)
+\sum_j(I_j-I_0)[K,\chi_j^2]u_j.
}
\tag{34}
$$

The second term is the actual extraction discrepancy times the current. The first is the current of the response mismatch. Neither vanishes solely because each individual product response satisfies a weighted estimate. The full nonlocal source Gram and reflected identity determine whether the physical synthesis supplies the required common response.

Equations (4)--(14) therefore give a concrete way to keep the bad child gradient inside one complete coherent principal, with the genuine child critical response unchanged. Equations (15)--(28) control the finite point-projection ordering errors when a separate compression is needed. They do not cancel the current of independently cut regular responses, identify the oblique physical defect $1-U_dU^*$ with $Q_M$, or close the physical SU(4) return without its actual compatibility identity.
