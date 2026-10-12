# Recursive eigenstate source

## Result

The complete five-halves source gain extends from one root to the full adaptive stopping forest. The retained coefficients are not required to be eigenvectors of their individual child Hamiltonians. Their canonical product equations have one-power weighted forcing, which is enough for the forced child complement estimate. The previously retained connection and diagonal are compressed exactly at each step; their contraction-defect feedback also has the required five-halves weight.

Use the adaptive forest of [Adaptive physical forest frame](adaptive-forest-frame.md), with

$$
\delta=(8\sqrt N)^{-1},\qquad
\Omega_j=(R_0^2+\rho_j^2)^{1/2},\qquad
m\le N-1.
\tag{1}
$$

Here $\rho_j^2$ is the sum of every current canonical bosonic radius squared, including active children, stopped physical cores, and free centers. One child is processed per component at each stage. Its cutoff follows all the remaining coordinates. Let $G_j:\mathcal K_j\to\mathcal K_{j+1}$ be the resulting even contraction and put

$$
F^{(0)}=1,\qquad F^{(j+1)}=G_jF^{(j)},
\qquad \mathfrak F=F^{(m)}.
\tag{2}
$$

Fix $E<\infty$. The radius $R_0$ can be chosen above an explicit combination of the polynomial scales specified below, uniformly for $0<\varepsilon\le E$. On each ordinary canonical coefficient charge domain there is a bounded self-adjoint odd correction $B_{j,\alpha}$ such that every actual physical charge multiplet satisfies

$$
Q_\alpha\Psi=\sqrt\varepsilon\,\Psi\Gamma_\alpha,
\qquad \eta_j=F^{(j)}\Psi,
$$

$$
\boxed{
\begin{aligned}
(T^{(j)}_\alpha+B_{j,\alpha})\eta_j
 &=\sqrt\varepsilon\,\eta_j\Gamma_\alpha+s_{j,\alpha},\\
\|\Omega_j^{5/2}s_{j,\alpha}\|_{\rm rms}
 &\le C_N(1+\sqrt E)\|\Psi\|,\\
\|\Omega_0^{3/2}(\Psi-\mathfrak F^*\mathfrak F\Psi)\|
 &\le C_N(1+\sqrt E)\|\Psi\|.
\end{aligned}}
\tag{3}
$$

The last line concerns the final map. Constants can be chosen polynomial in rank after the indicated radius conditions; no optimal rank exponent is asserted. The complete source includes every inherited source and every discarded-vector feedback. For each fixed $p\ge0$, the retained correction obeys

$$
\boxed{
\max_\alpha\|\Omega_j^{p+1}B_{j,\alpha}\Omega_j^{-p}\|
\le C_{N,p},
\qquad
\|B_{j,\alpha}\|\le C_N/R_0.
}
\tag{4}
$$

The correction contains the exact local common-band diagonals as well as the geometric connection. It need not be diagonal after later compression. Moving all of $B_j\eta_j$ into the source would lose (3). Self-adjointness is on the ordinary canonical domain; exact supersymmetry of the corrected coefficient charges is not asserted.

This is a source and reconstruction theorem, not a propagation theorem for the remaining stopped-core products. The final coefficient still has its actual compatibility condition and physical cross-tree coupling. The proof does not identify its different terminal groupings with one free product. Written 2026-10-12, seventeenth batch.

## Local forced input

Let $T^{(j)}_\alpha$ denote the canonical graded tensor sum on $\mathcal K_j$. All of its squares are the same nonnegative canonical Hamiltonian. Suppose a coefficient $u$ satisfies

$$
T^{(j)}_\alpha u
=\sqrt\varepsilon\,u\Gamma_\alpha+g_\alpha,
\qquad \|\Omega_jg_\alpha\|_{\rm rms}<\infty.
\tag{5}
$$

The single-child result in [Forced child fast source](forced-child-fast-source.md) gives a collared exact diagonal $W^{\rm loc}_{j,\alpha}$ and the complete local connection $K^{\rm loc}_{j,\alpha}$. Define

$$
U_{j,\alpha}=W^{\rm loc}_{j,\alpha}-K^{\rm loc}_{j,\alpha},
\qquad
\widehat T^{(j+1)}_\alpha=T^{(j+1)}_\alpha+U_{j,\alpha},
$$

$$
\Delta_j[u]=(1-G_j^*G_j)u,
\qquad
r_{j,\alpha}[u]
=(\widehat T^{(j+1)}_\alpha G_j-G_jT^{(j)}_\alpha)u.
\tag{6}
$$

For one polynomial constant $A_N$, uniform over the selected child, spectators, and current forest labels,

$$
\boxed{
\begin{aligned}
&\|\Omega_j^{3/2}\Delta_j[u]\|
+\|\Omega_{j+1}^{5/2}r_{j,\alpha}[u]\|_{\rm rms}\\
&\qquad\le A_N\left(
q_{T^{(j)}}[u]^{1/2}+\|u\|
+\|\Omega_jg_\alpha\|_{\rm rms}\right).
\end{aligned}}
\tag{7}
$$

There is a possibly enlarged polynomial $a_N$ such that

$$
\max_\alpha\|\Omega_{j+1}^{p+1}U_{j,\alpha}
\Omega_{j+1}^{-p}\|
\le a_N(1+4/R_0^2)^{p/2},\qquad p\ge0.
\tag{8}
$$

For each fixed $p$ the harmless numerical dependence is included in the constant. Identity operations have $U_j=r_j=\Delta_j=0$.

The local proof uses the weak forced Hamiltonian identity

$$
(H_{\rm can}-\varepsilon)u
=\frac1{16}\sum_\alpha
\bigl(T^{(j)}_\alpha g_\alpha+
\sqrt\varepsilon\,g_\alpha\Gamma_\alpha\bigr)
\tag{9}
$$

only as a form-dual equation. Thus (7) requires no derivative of $g$. The active child radius is bounded below by a fixed multiple of $\delta\Omega_j$, so its fast Hamiltonian complement has the needed total-radius gap. The proof includes physical interacting spectators, the moving radial cutoff, all original gates, and the common-band transition. The extracted forcing $G_jg$ is not assigned a five-halves weight by that lemma.

## Radius transport

On every exterior kernel of $G_j$, exact orthogonal block coordinates give

$$
\rho_j^2=\rho_{j+1}^2+|t_j|^2,
\qquad |t_j|^2\le4.
\tag{10}
$$

The core does not change the radius. Therefore, for $p\ge0$ and a consecutive composition $G_{b-1}\cdots G_a$ of length $k=b-a$,

$$
\begin{aligned}
\|\Omega_b^p(G_{b-1}\cdots G_a)\Omega_a^{-p}\|&\le1,\\
\|\Omega_a^p(G_a^*\cdots G_{b-1}^*)\Omega_b^{-p}\|
&\le c_k(p):=(1+4k/R_0^2)^{p/2}.
\end{aligned}
\tag{11}
$$

These are the previously established weighted contraction and additive squared-radius-loss estimates. They do not assume commutation of a fast extraction with the radius. Direct sums use the maximum component bound, so the number of forest labels does not occur.

The local critical estimate (8) has the same origin. The scalar pre-extraction connection commutes with its common physical total radius. Inserting that weight into $\mathcal A\mathcal C\mathcal A^*$ gives an analysis factor at power $p+1$, the multiplier $\Omega\mathcal C$, and a synthesis factor at power $p$. The diagonal is a multiplier with $\|\Omega W^{\rm loc}\|\le C_N$. This proves every exponent needed below from the actual maps.

## Exact retained correction

Set $B_{0,\alpha}=0$ and define

$$
\boxed{
B_{j+1,\alpha}
=U_{j,\alpha}+G_jB_{j,\alpha}G_j^*.
}
\tag{12}
$$

Every term is bounded, self-adjoint, and odd. Hence $T^{(j)}_\alpha+B_{j,\alpha}$ is self-adjoint on $D(T^{(j)}_\alpha)$, and its average-square form is closed on the ordinary common canonical form domain. No inverse Gram operator occurs.

Expand (12) into the sum of local corrections compressed by all subsequent extractions. Using (8) and (11) gives

$$
\max_\alpha\|\Omega_j^{p+1}B_{j,\alpha}\Omega_j^{-p}\|
\le a_N j\,c_j(p).
\tag{13}
$$

The small loss in a local connection's synthesis factor is included as one of the at most $j$ fast integrations. For the diagonal its bound is smaller. If $R_0^2\ge4N$, then $c_j(p)$ is bounded by a constant depending only on fixed $p$. In particular, choose a polynomial $L_N$ such that

$$
\max_{j\le m,\alpha}
\left\{
\|\Omega_jB_{j,\alpha}\|,
\|\Omega_j^{5/2}B_{j,\alpha}\Omega_j^{-3/2}\|
\right\}\le L_N.
\tag{14}
$$

Both exponents are needed. The first supplies the forcing in (5); the second controls the inherited correction acting on the newly discarded vector. A small unweighted norm alone would not suffice.

## Source recurrence

The actual coefficients belong to the ordinary canonical form domains by the existing all-form forest theorem. Its graph estimate and contractivity give a uniform bound

$$
q_{T^{(j)}}[\eta_j]^{1/2}+\|\eta_j\|
\le U,
\qquad
U=C_N(1+\sqrt E)\|\Psi\|.
\tag{15}
$$

This input was proved for every physical form vector and does not depend on the new weighted source conclusion. Choose the existing geometric radius scales so the constant in (15) is polynomial in $N$ and independent of $j$ and $\varepsilon\le E$.

Initially $s_{0,\alpha}=0$. Suppose the equation in (3) has been established through stage $j$, and set

$$
S_j=\|\Omega_j^{5/2}s_{j,\alpha}\|_{\rm rms},
\qquad
g_{j,\alpha}=s_{j,\alpha}-B_{j,\alpha}\eta_j.
\tag{16}
$$

Since $\Omega_j\ge R_0$, equations (14)--(16) give

$$
\|\Omega_jg_{j,\alpha}\|_{\rm rms}
\le R_0^{-3/2}S_j+L_N\|\eta_j\|.
\tag{17}
$$

Thus the canonical equation for $\eta_j$ meets the local forced hypothesis (5). No individual child eigenvalue has been introduced. Write

$$
d_j=\Delta_j[\eta_j],\qquad
r_{j,\alpha}=r_{j,\alpha}[\eta_j],
\qquad U'=(1+L_N)U.
$$

Equation (7) becomes

$$
\|\Omega_j^{3/2}d_j\|
+\|\Omega_{j+1}^{5/2}r_{j,\alpha}\|_{\rm rms}
\le A_N(U'+R_0^{-3/2}S_j).
\tag{18}
$$

The exact next equation follows from (6) and (12):

$$
\begin{aligned}
(T^{(j+1)}_\alpha+B_{j+1,\alpha})\eta_{j+1}
&=\sqrt\varepsilon\,\eta_{j+1}\Gamma_\alpha+s_{j+1,\alpha},\\
s_{j+1,\alpha}
&=G_js_{j,\alpha}+r_{j,\alpha}-G_jB_{j,\alpha}d_j.
\end{aligned}
\tag{19}
$$

The last term is indispensable. It is precisely the difference between compressing the old correction and pretending that $G_j$ were an isometry. The five-halves bound follows from the second operator in (14), the three-halves discard in (18), and weighted analysis contractivity. Therefore

$$
S_{j+1}
\le(1+aR_0^{-3/2})S_j+aU',
\qquad a:=A_N(1+L_N).
\tag{20}
$$

Take, in addition to the earlier geometric and gap conditions,

$$
\boxed{\quad R_0^{3/2}\ge2Na.\quad}
\tag{21}
$$

Since $m\le N-1$, iteration from $S_0=0$ gives

$$
S_j\le ja\,e^{jaR_0^{-3/2}}U'
\le e^{1/2}NaU',
\qquad j\le m.
\tag{22}
$$

All quantities on the right are polynomial in rank times $(1+\sqrt E)\|\Psi\|$. The small factor $R_0^{-3/2}$ in (17), rather than a fixed iteration loss, prevents an exponential dependence on forest depth. Equation (18) also yields

$$
\sup_{j<m}\|\Omega_j^{3/2}d_j\|
\le C A_NU'.
\tag{23}
$$

This proves the complete source part of (3). It keeps the actual common diagonal through every compression and does not replace it by a source controlled only at the older $7/4$ weight.

## Physical reconstruction

The contraction defects telescope exactly:

$$
\Psi-\mathfrak F^*\mathfrak F\Psi
=\sum_{j=0}^{m-1}(F^{(j)})^*d_j.
\tag{24}
$$

Apply synthesis in (11) with exponent $3/2$ and then (23). This gives

$$
\|\Omega_0^{3/2}(\Psi-\mathfrak F^*\mathfrak F\Psi)\|
\le\sum_{j<m}c_j(3/2)\|\Omega_j^{3/2}d_j\|
\le C N A_NU'.
\tag{25}
$$

Thus the full reconstruction gains three halves, not merely the half power known for arbitrary physical form vectors. The improvement uses the actual forced equations at every stage; the older all-form theorem is not being strengthened on arbitrary vectors.

All infinite-radius arguments are inherited from bounded multiplier tests in the local lemma. The present recurrence has only finitely many stages and applies bounded maps between their canonical form domains. It therefore introduces no additional ambient Hamiltonian-domain assumption, differentiated source, or unbounded-radius test.

## Scope

The full forest now has a complete five-halves source and a three-halves physical reconstruction error for actual eigenstates, with the exact compressed common diagonals and geometric connection retained. The statement holds uniformly on any bounded parent-energy interval after choosing one sufficiently large polynomial frame radius. It does not require any information about the child point spectra.

The available [threshold-uniform division theorem](threshold-uniform-charge.md) concerns one canonical product charge, or an exact scalar frame over that same product. The current forest contains different physical terminal products and a retained critical correction. Equation (4) gives one inverse radius, whereas the general threshold perturbation theorem would require inverse-square smallness. It is therefore not valid to absorb $B_j\eta_j$ using (3), or to infer a full-state first moment from this source improvement alone.

The stronger discard does help compare actual channel representations and their interface sources. The [fully broken physical comparison](forest-ground-overlap.md), the [rank-three point-child theorem](two-core-second-jet.md), and the remaining continuous-child dynamics address separate parts of that comparison. No positive eigenvalue is constructed or excluded here, and the finite-mass accumulation question remains unresolved.
