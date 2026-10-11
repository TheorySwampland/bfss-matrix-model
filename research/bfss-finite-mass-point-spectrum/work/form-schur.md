# Schur control on the slow form domain

## Result

The exact Hamiltonian Schur remainder and its dilation defect can be estimated on slow $H^1_0$, without a second derivative. The residual is then a functional on the closed-block form domain rather than an $L^2$ column. This removes a regularity cost from the local argument and makes its estimates applicable without a common absolute upper bound on the slow radius, provided the stated gap and commutator bounds hold there. It does not itself control physical localization sources or prove global eigenvalue exclusion.

Use the actual scalar-chart Hamiltonian, $P=J_0J_0^*$, $Q=1-P$, and $C=QH_\Omega Q$ from [schur-column.md](schur-column.md). Assume

$$
C\ge a_0K_s+\Delta Q,\qquad K_s=-\Delta_c/2,
\qquad 0\le\varepsilon\le\Delta/2,
\qquad\gamma=\Delta-\varepsilon.
\tag{1}
$$

All derivatives below are flat slow derivatives. $D$ denotes the closed charge form map and $q[u]=\|Du\|^2$. No self-adjoint Dirichlet charge is assumed. Put $n_s=9(N-1)$ and retain the first correction and its exact remainder,

$$
J=J_0-W,\qquad DJ=JD_s+K,\qquad
K=\sum_{\mu=1}^{n_s}\mathsf A_\mu p_\mu+\mathsf b.
$$

Use the established uniform finite-column bounds

$$
\|W\|\le w,\quad \|\nabla W\|\le w_1,
\quad \|\mathsf A\|_{\rm row}\le A_0,
\quad \|\mathsf b\|\le B_0,
\quad\|\nabla\mathsf A\|_{\rm row}\le\ell A_0.
\tag{2}
$$

The derivative bound in (2) controls each individual coefficient derivative. To avoid identifying a row norm with its transposed row norm, the estimates below retain factors $\sqrt{n_s}$ and $n_s$ when taking the formal adjoint.

## Residual as a form functional

The exact core identity is

$$
r_\varepsilon=Q(DK+KD_s)-W(H_s-\varepsilon),
\qquad H_s=D_s^2.
\tag{3}
$$

For $a\in C_c^\infty(\Omega)$ and $v\in QD(q)$, integrate one slow derivative by parts:

$$
\begin{aligned}
\langle v,r_\varepsilon a\rangle
={}&\langle Dv,Ka\rangle
+\langle K^*v,D_sa\rangle\\
&-\frac12\sum_\mu\langle\partial_\mu(W^*v),\partial_\mu a\rangle
+\varepsilon\langle v,Wa\rangle.
\end{aligned}
\tag{4}
$$

This formula defines the residual continuously when $a\in H^1_0$. In fact,

$$
\|K^*v\|
\le\sqrt{n_s}A_0\|\nabla v\|
+(B_0+n_s\ell A_0)\|v\|,
$$

$$
\|\nabla(W^*v)\|
\le w\|\nabla v\|+w_1\|v\|.
\tag{5}
$$

By (1), $\|\nabla v\|\le\sqrt{2/a_0}\|C^{1/2}v\|$ and $\|v\|\le\Delta^{-1/2}\|C^{1/2}v\|$. Define

$$
\begin{aligned}
\Lambda_1&=C_{a_0}\left[(1+\sqrt{n_s})A_0+w
+\frac{B_0+n_s\ell A_0+w_1}{\sqrt\Delta}\right],\\
\Lambda_0&=C_{a_0}\left[B_0+\frac{\varepsilon w}{\sqrt\Delta}\right],\\
\mathcal F(a)&=\Lambda_1\|D_sa\|+\Lambda_0\|a\|.
\end{aligned}
\tag{6}
$$

Equations (4)–(5) prove

$$
\boxed{\|C^{-1/2}r_\varepsilon a\|\le\mathcal F(a).}
\tag{7}
$$

Here $C^{-1/2}r_\varepsilon a$ means the Riesz vector of the functional (4) on the Hilbert space with norm $\|C^{1/2}v\|$. It does not require $r_\varepsilon a\in L^2$.

Writing that Riesz vector as $u_a$, the eliminated correction is
$R_\varepsilon r_\varepsilon a=C^{1/2}(C-\varepsilon)^{-1}u_a$. Hence

$$
\|C^{1/2}R_\varepsilon r_\varepsilon a\|
\le\frac\Delta\gamma\mathcal F(a),\qquad
\|R_\varepsilon r_\varepsilon a\|
\le\frac{\sqrt\Delta}\gamma\mathcal F(a).
\tag{8}
$$

The completed-square identity extends from the core by continuity:

$$
s_\varepsilon[a]
=q[Ja]-\varepsilon\|Ja\|^2
-\langle u_a,C(C-\varepsilon)^{-1}u_a\rangle.
\tag{9}
$$

For $s=\|D_sa\|$, $n=\|a\|$, $j=\sqrt{1+w^2}$, and $k(a)=C(A_0s+B_0n)$, put

$$
E_g(a)=w^2(s^2+\varepsilon n^2)+2jsk(a)+k(a)^2.
$$

Then the actual Schur form satisfies

$$
\boxed{|s_\varepsilon[a]-(s^2-\varepsilon n^2)|
\le E_g(a)+\frac\Delta\gamma\mathcal F(a)^2.}
\tag{10}
$$

This is a bound on the natural slow form domain. In particular it is not obtained by imposing an energy-scale Hessian on the amplitude.

## Dilation derivative

Use the corrected total generator $A_d$ and moving-domain derivative from [schur-dilation.md](schur-dilation.md). Assume the proved bounds

$$
|M_Q[v]|\le M_Cq_C[v],\quad M_C\le C\kappa N^2,
\qquad
\|i[D,A_d]v\|\le C\sqrt\kappa N\|Dv\|,
\quad v\in QD(q).
\tag{11}
$$

The second inequality follows on $Q$ from total charge homogeneity, $K_{\rm phys}+V\le C\kappa N^2q_C$, and the established bound on $DLv$ for the finite-rank correction. It is not a bound on the entire physical form domain.

For a slow-to-full column set $\delta Y=i(YA_s-A_dY)$. Since $[A_d,Q]=0$, differentiation of (3) gives

$$
\begin{aligned}
\delta r_\varepsilon=Q\bigl(&i[D,A_d]K+D\delta K
+(\delta K)D_s+KD_s\bigr)\\
&-(\delta W)(H_s-\varepsilon)-2WH_s.
\end{aligned}
\tag{12}
$$

Pair the first term with $v$ by transferring $i[D,A_d]$ to $v$, then use (11). All other terms have exactly the integrations by parts in (4). The finite-column identities
$\delta K=\tfrac52K_1+4K_2-iF_dK$ and
$\delta W=\tfrac32W-iF_dW$ show that their coefficients and first coefficient derivatives cost at most $CN$ times (2). Here $F_d$ is bounded by $CN$ on each fixed Hermite degree; differentiating its bounded vacuum correction costs $CN^{3/2}/\rho$, already absorbed by $\ell$ and $w_1$. Thus

$$
\boxed{\|C^{-1/2}\delta r_\varepsilon a\|
\le C\sqrt\kappa N\mathcal F(a).}
\tag{13}
$$

Differentiating the last term in (9) in the dual form spaces gives

$$
\left|\frac d{dt}\langle r_\varepsilon a,R_\varepsilon r_\varepsilon a\rangle\right|
\le\left[C\sqrt\kappa N\frac\Delta\gamma
+M_C\left(\frac\Delta\gamma\right)^2\right]\mathcal F(a)^2.
\tag{14}
$$

These operations first hold on the smooth core. The bounds (7), (13), and the actual transported form comparison extend them by density to $H^1_0$. Thus the energy derivative and defect identity retain their exact form,
$\partial_\varepsilon s_\varepsilon=-Z_\varepsilon^*Z_\varepsilon$ and
$\mathfrak d_\varepsilon=\dot s_\varepsilon-2s_\varepsilon+2\varepsilon\partial_\varepsilon s_\varepsilon$, with

$$
\boxed{
|\mathfrak d_\varepsilon[a]|
\le CN E_g(a)+C\kappa N^2\mathcal F(a)^2
+2\varepsilon\left(w n+\frac{\sqrt\Delta}\gamma\mathcal F(a)\right)^2.
}
\tag{15}
$$

This remains a transported derivative. A fixed-domain virial must still justify the domain or boundary term; (15) does not set it to zero.

## Rank scale

Under $\kappa N^4\rho^{-3/2}\le1$, the previously proved coefficients can be taken as

$$
\begin{gathered}
A_0=C\kappa N^5\rho^{-3/2},\quad
B_0=C\kappa^{5/2}N^8\rho^{-5/2},\quad
w=C\kappa N^4\rho^{-3/2},\\
\ell=C\kappa^{3/2}N^{3/2}\rho^{-1},\qquad
w_1=C\kappa^{5/2}N^{11/2}\rho^{-5/2}.
\end{gathered}
$$

When $\Delta\asymp\rho$, equation (6) implies

$$
\Lambda_1\le C(\kappa N^{11/2}\rho^{-3/2}
+\kappa^{5/2}N^8\rho^{-3}),\qquad
\Lambda_0\le C(\kappa^{5/2}N^8\rho^{-5/2}
+\varepsilon\kappa N^4\rho^{-2}).
\tag{16}
$$

For $\kappa=O(N^k)$, $\rho=N^p$, $k\ge1$, $n\le1$, $s=O(N^{-1/2})$, and $\varepsilon=O(N^{-1})$, (10) is $o(N^{-1})$ if $p>k+17/5$. The stronger sufficient condition

$$
\boxed{p>\max\left\{k+\frac{13}{3},\frac{6k+19}{5}\right\}}
\tag{17}
$$

makes (15) $o(N^{-1})$. Indeed the two dominant conditions come from $\kappa N^2\Lambda_1^2s^2$ and $\kappa N^2\Lambda_0^2n^2$; the second term of $\Lambda_1$, its energy-dependent zeroth coefficient, and $NE_g$ give weaker requirements. For $\kappa=O(N)$, $p>16/3$ suffices. These powers only quantify an existing channel reduction.

The main improvement is the domain statement: a first-derivative form bound now supplies both the actual Schur error and its dilation defect. Actual-state second-order regularity remains useful for strong physical sources, but is no longer intrinsically required by this residual estimate. Unbounded-cone applications still require global projection/form stability, a justified dilation domain, and physical source or inner-boundary control.
