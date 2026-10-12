# SU(3) filtered neck current

Date: 2026-10-12. Status: a new estimate for the full Hamiltonian partition current created by filtering the internal adapted generator. It uses the proved high-band moment and charge graph bound, without assuming that an internal spectral projection preserves the physical tube. Its small weighted remainder can be absorbed in the positive bulk estimate. These deductions have not been independently reviewed.

## Result

Let $A_2$ be the actual SU(2) adapted generator and choose real $\eta\in C_c^\infty(\mathbb R)$ equal to one on $[0,\Lambda]$, where $\Lambda>E_{\max}+1$. On a regular proper/scalar neck set

$$
q=1-\eta(H_2)^2,\qquad
D=\eta(H_2)A_2\eta(H_2)-A_2.
\tag{1}
$$

The internal operator $q$ is supported above the closed-channel cutoff $\Lambda$. For $K=H_2-\Delta_y/2$, a real scalar conic cutoff $\theta$, and a symmetric multiplier $a$, the exact Hamiltonian partition remainder is

$$
\begin{aligned}
\mathfrak N(a,\theta;u)
&=\langle u,i[K,\theta a\theta]u\rangle
-\langle\theta u,i[K,a]\theta u\rangle\\
&=2\operatorname{Re}i\langle a\theta u,[K,\theta]u\rangle.
\end{aligned}
\tag{2}
$$

The inner product is linear in the second entry. Formula (2) includes the terms obtained when a weak charge current is converted into the Hamiltonian bulk current. It is not merely its first-order partition-transport subexpression.

For $w=w_N(r)=Nr/(N+r)$, $r=\langle y\rangle$, every $\nu>0$ admits a constant $C_\nu$ such that the actual uncut coefficient $u_R$ on an $R$ neck annulus satisfies

$$
\boxed{
|\mathfrak N(wD,\theta;u_R)|
\le \nu w_N(R)n_R^2
+C_\nu R^2\|Q_2q\theta u_R\|^2
+C_\nu\|u_R\|^2.
}
\tag{3}
$$

The annular graph norm is bounded by $n_R$. The second and third terms have summable bounds $C_{E_{\max}}\|\psi\|^2$ for the actual eigenstate and its charge orbit. The first term has an arbitrarily small coefficient in front of the weighted graph norm. Constants can depend on the fixed cone opening, on the spectral cutoff, and on $\nu$.

## Global generator bound

Use a smooth internal radius $\beta\asymp\langle B\rangle$ with bounded gradient, chosen equal to the scalar slow radius on the support of the compact SU(2) fast section. The actual charge blocks imply

$$
\|A_2v\|\le C\bigl(\|\beta Q_2v\|+\|v\|_{D(Q_2)}\bigr).
\tag{4}
$$

This is the global graph estimate proved in [weighted orbit energy](su3-weighted-orbit-energy.md) and [aggregate weak virial](su3-aggregate-weak-virial.md). It follows from the weighted extraction defect $\beta_s(sL-LQ_2):D(Q_2)\to L^2$ and free weighted ellipticity. It does not require a coercive bound on the full internal kinetic energy by $H_2$.

For every Schwartz function $g$ of a physical charge, its Fourier representation and the bounded multiplication commutator $[Q_2,\beta]$ give

$$
\|[\beta,g(Q_2)]\|<\infty.
\tag{5}
$$

The same argument gives $\|[g(Q_2),\chi_R]\|\le C/R$ for a scalar cutoff with $|d\chi_R|\le C/R$. All charges commute with smooth functions of $H_2$.

Suppose $v$ has the original physical support $\beta\le aR$, with fixed $a$. Then

$$
\boxed{
\|A_2qv\|\le CR\|Q_2qv\|+C\|v\|.
}
\tag{6}
$$

To prove the weighted part of (6), choose $\chi_{\rm in}=1$ on the support of $v$, and $\chi_{\rm out}=1$ on the support of $\chi_{\rm in}$, both with support of radius $O(R)$ and derivatives $O(R^{-1})$. Put $g(t)=t\eta(t^2)^2$. Outside the larger support, $Q_2qv=-g(Q_2)v$. Moreover,

$$
\begin{aligned}
(1-\chi_{\rm out})\beta g(Q_2)v
={}&(1-\chi_{\rm out})[\beta,g(Q_2)]v\\
&+(1-\chi_{\rm out})[g(Q_2),\chi_{\rm in}]\beta v.
\end{aligned}
\tag{7}
$$

The first term is bounded by $C\|v\|$. The second is bounded by $CR^{-1}\|\beta v\|\le C\|v\|$. On the larger support, $\beta\le CR$. Hence $\|\beta Q_2qv\|\le CR\|Q_2qv\|+C\|v\|$. In (4), the remaining charge norm is absorbed by the first term since $R\ge1$, proving (6). This argument estimates the spectral tail explicitly; it does not assign compact support to $qv$.

The bounded commutator $[\eta(H_2),A_2]$ gives

$$
D=-A_2q+[\eta(H_2),A_2]\eta(H_2).
\tag{8}
$$

Consequently $\|D\theta u_R\|\le CR\|Q_2q\theta u_R\|+C\|u_R\|$.

## Full partition term

The model Hamiltonian has scalar kinetic principal part in the original internal matrix and center coordinates. Its multiplication potentials commute with $\theta$. Thus

$$
[K,\theta]u
=-\nabla\theta\cdot\nabla u-\tfrac12(\Delta\theta)u.
\tag{9}
$$

On the fixed neck, $|d\theta|\le C/R$, $|d^2\theta|\le C/R^2$, and the actual local physical inequality gives

$$
\|\nabla u_R\|^2
\le Cq_K[u_R]+CR\|u_R\|^2.
\tag{10}
$$

Therefore $\|[K,\theta]u_R\|\le CR^{-1/2}n_R$. No derivative of a spectral projection is involved in (9).

Equations (2), (8), and (10) bound the current by

$$
Cw_N(R)R^{1/2}\|Q_2q\theta u_R\|n_R
+Cw_N(R)R^{-1/2}\|u_R\|n_R.
\tag{11}
$$

Young's inequality gives

$$
\nu w_N(R)n_R^2
+C_\nu w_N(R)R\|Q_2q\theta u_R\|^2
+C_\nu\frac{w_N(R)}R\|u_R\|^2.
\tag{12}
$$

Since $w_N(R)\le R$, (12) proves (3). This estimate permits the physical $R^{1/2}$ kinetic loss; it is precisely the full high-band radius weight that pays for that loss.

## High graph and cutoff

The [continuous reconstruction theorem](su3-continuous-reconstruction.md) gives $\|rP_{\rm h}f_I\|\le C\|\psi\|$ on the full normalized-charge orbit. The actual source satisfies $\|rF_I\|\le C\|\psi\|$. Since the internal high projection commutes with $S_\alpha$ and with $r$,

$$
S_\alpha(rP_{\rm h}f_I)
=rP_{\rm h}h_I+rP_{\rm h}F_I
+[S_\alpha,r]P_{\rm h}f_I.
\tag{13}
$$

Bounded truncations of $r$ justify the formula before taking a limit. It follows that

$$
\sum_I\|rP_{\rm h}f_I\|_{D(K^{1/2})}^2
\le C_{E_{\max}}\|\psi\|^2.
\tag{14}
$$

The smooth multiplier $q$ has support in this high band, so it has the same bound.

Multiplication by the angular cutoff need not preserve that spectral band. Its error is explicit. Applying (5) to $\eta(Q_2^2)^2$ and $Q_2\eta(Q_2^2)^2$ gives

$$
\|[q,\theta]\|+\|Q_2[q,\theta]\|
\le C/R.
\tag{15}
$$

The second assertion follows from
$Q_2[\eta(H_2)^2,\theta]=[Q_2\eta(H_2)^2,\theta]-[Q_2,\theta]\eta(H_2)^2$.
Thus

$$
\|RQ_2q\theta u_R\|
\le C\|RQ_2q u_R\|+C\|u_R\|.
\tag{16}
$$

Summing (16) and using (14) proves the stated bound for the second term of (3). The scalar outer annular localization commutes with all internal spectral functions, so it introduces no additional internal commutator.

Finally, the weighted local graph sum in the first term of (3) is controlled by the physical weighted charge-orbit energy and mass, with a constant depending on the fixed overlap. The physical eigenstate localization identity gives that estimate for bounded $w_N$, and the actual extraction graph bounds transfer it to $n_R$. Its coefficient $\nu$ can therefore be chosen after the cone and the other current parameters, and absorbed into the positive weighted bulk current. This absorption uses only bounded truncations and does not assume the first moment being proved.
