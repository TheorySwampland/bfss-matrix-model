# Binary uniform child moment

Date: 2026-10-20. Batch: 065. Status: a uniform scaled child position, momentum and charge estimate, strengthened to an exponential operator-norm tail for the complete actual child energy window. It removes the child part of the backward refocusing issue in the terminal Cook source and makes fixed-radius child cutoff errors exponentially small in $1/h$. The full physical clock response, including core return, is not bounded here.

The unit [entry](../ENTRY.md) was read in full. The input is the sharp coordinate and first-derivative part of [growing child window word bound](growing-child-window-word-bound.md#result), together with the actual [ordinary branching inequality](internal-valley-coercivity.md#lower-superspin-cutoff) and the unchanged [terminal channel completion](binary-terminal-channel-completion.md). No earlier coefficient calculation was rerun.

## Actual child sector

The original source and its late binary observation have physical ordinary type

$$
\Lambda_*=(6,6,6,0)
$$

and conjugation sign minus, as fixed in [principal radiation tensor](binary-principal-radiation-tensor.md#result). The unprojected binary branching inequality is

$$
\mu_2\ge \lambda_3-2.
\tag{1}
$$

Thus a channel coefficient of ordinary type $\Lambda_*$ contains only child types $\mu_2\ge4$. In particular it belongs to the complete reducing child sum $\Pi_{>2}$ on which the coercivity and word estimates hold. This conclusion uses ordinary type alone, without an additional superspin projection.

There is a qualification for the preparation history. An individual constant-boost chart need not preserve the parent ordinary type. The [wave-operator construction](binary-effective-propagation.md#channel-wave-operator) restores that type by covariance or by the final exact type projection. Accordingly, (1) is used on the restored channel coefficient, not on every raw boost-chart seed.

Let $P_*^{\rm phys}$ and $P_*^{\rm ch}$ denote these exact type-and-sign projections. The physical projection commutes with $H_h$, and equivariance gives

$$
P_*^{\rm phys}W_h=W_hP_*^{\rm ch}.
\tag{2}
$$

Applying $P_*^{\rm phys}$ to the complete Cook identity therefore preserves its already type-pure original endpoint. Its terminal coefficients become $P_*^{\rm ch}u_4$ and $P_*^{\rm ch}b_4$, and every physical remainder is retained under the same projection. This is an exact restoration of the existing physical construction. It does not identify $P_*^{\rm phys}J_i$ with $J_iP_*^{\rm ch}$ in a single unsaturated chart.

## Exact scaling

Write $A=H_2|_{\Pi_{>2}}$ in the original child coordinate $X$, and let $\mathcal D_h$ be the unitary child dilation. With

$$
L=h^{-2/3},\qquad B=L^{-1}X,
$$

the normalized operators are

$$
\begin{aligned}
A_h&=L^{-1}\mathcal D_h A\mathcal D_h^*,\\
p_{B,h}&=-ih\nabla_B
=hL\,\mathcal D_h(-i\nabla_X)\mathcal D_h^*,\\
P_{h,\Lambda}&=\mathbf1_{[0,\Lambda]}(A_h)
=\mathcal D_h\mathbf1_{[0,L\Lambda]}(A)\mathcal D_h^*.
\end{aligned}
\tag{3}
$$

Here $\Lambda$ is a fixed normalized child ceiling containing all the original preparation and source plateaux. The projection retains the complete child window, with all its multiplicities.

The unscaled word theorem, equations (2) and (8), gives

$$
\begin{aligned}
\|\langle X\rangle^qP_M\|&\le C_q(1+M)^q,\\
\|\langle X\rangle^q\nabla_XP_M\|
+\|\langle X\rangle^qV_{4,2}^{1/2}P_M\|
&\le C_q(1+M)^{q+1/2}.
\end{aligned}
\tag{4}
$$

For $0<h\le1$, use
$\langle L^{-1}X\rangle^q\le C_q(1+L^{-q}\langle X\rangle^q)$
and insert $M=L\Lambda$. Since $hL^{3/2}=1$, (3)–(4) imply

$$
\boxed{
\begin{aligned}
\|\langle B\rangle^qP_{h,\Lambda}\|
&\le C_q(1+\Lambda)^q,\\
\|\langle B\rangle^q p_{B,h}P_{h,\Lambda}\|
&\le C_q(1+\Lambda)^{q+1/2},\\
\|\langle B\rangle^q h^{-1}V_{4,2}(B)^{1/2}P_{h,\Lambda}\|
&\le C_q(1+\Lambda)^{q+1/2}.
\end{aligned}}
\tag{5}
$$

The last line uses the degree-two homogeneity of $V_{4,2}^{1/2}$: its scaling factor is $h^{-1}L^{-2}=h^{1/3}$, equal to the momentum factor $hL$. Every normalized physical child supercharge is a fixed Clifford contraction of these momentum and commutator terms. Hence

$$
\|\langle B\rangle^q Q_{\alpha,h}P_{h,\Lambda}\|
\le C_q(1+\Lambda)^{q+1/2}.
\tag{6}
$$

This argument does not require a charge to preserve each child ordinary type: it estimates its explicit physical expression on the retained input window.

All constants in (5)–(6) are independent of $h$, time, the number of retained levels and their spacing. In contrast, directly scaling the coarse higher-derivative estimate in the same word theorem gives only

$$
\|B^d p_{B,h}^mP_{h,\Lambda}\|
\le C_{d,m,\Lambda}h^{-m}
\tag{7}
$$

for a fixed differential word with $m\ge2$. No uniform arbitrary-word estimate is asserted.

## Retained propagation

The exact comparison $K_h=A_h+p_y^2/2$ commutes with the child spectral window and the total ordinary projection. For every restored coefficient $f=P_{h,\Lambda}P_*^{\rm ch}f$, (5) consequently gives

$$
\sup_{\tau\in\mathbb R}
\left(
\|\langle B\rangle^q e^{-i\tau K_h/h}f\|
+\|\langle B\rangle^q p_{B,h}e^{-i\tau K_h/h}f\|
+\|\langle B\rangle^q Q_{\alpha,h}e^{-i\tau K_h/h}f\|
\right)
\le C_{q,\Lambda}\|f\|.
\tag{8}
$$

Both time directions are included. In particular, no growing child cone is needed to control one child position or charge graph of these exact retained coefficients.

For the original four histories, let $u_i^*=P_*^{\rm ch}u_i$ and $b_4^*(t)=P_*^{\rm ch}b_4(t)$. The original norm and captured-birth estimates imply

$$
\begin{aligned}
\|\langle B\rangle^q u_i^*(t)\|
+\|\langle B\rangle^q p_{B,h}u_i^*(t)\|
&\le C_qh^i,\\
\sup_{\tau\in\mathbb R}
\left(
\|\langle B\rangle^q e^{-i\tau K_h/h}b_4^*(t)\|
+\|\langle B\rangle^q p_{B,h}e^{-i\tau K_h/h}b_4^*(t)\|
\right)
&\le C_qh^5R_t^{-2}.
\end{aligned}
\tag{9}
$$

The same statements hold with one child supercharge. Here using the coefficient Hilbert norm is legitimate because (5) is an operator bound on the entire actual spectral window. The original captured-birth seminorm must still be used for the separate outer phase-space and source-cutoff estimates.

For a fixed radial child cutoff $\theta(B/R)$ equal to one near zero, (5) also gives

$$
\|(1-\theta(B/R))P_{h,\Lambda}\|
\le C_{N,\Lambda}R^{-N},
\qquad R\ge1.
\tag{10}
$$

This is uniform child tightness. At a fixed radius it is not an arbitrary power of $h$.

## Uniform exponential cutoff

The actual scaled coercivity gives a stronger bound outside a sufficiently large fixed child radius. Scaling equation (2) of [internal valley coercivity](internal-valley-coercivity.md#result), including its positive-gap absorption of the norm term, gives one constant $c_0>0$ such that

$$
q_{A_h}[u]\ge c_0\left(
\||B|^{1/2}u\|^2+\|p_{B,h}u\|^2
+h^{-2}\|V_{4,2}(B)^{1/2}u\|^2
\right)
\tag{11}
$$

on the entire reducing sum $\Pi_{>2}$. The constant is independent of $h$. Radial multiplication preserves this sum.

Choose a fixed
$R_1\ge2(2\Lambda+1)/c_0$,
and a smooth nonnegative radial function $\phi$ such that

$$
\phi=0\quad(r\le R_1),\qquad
|\nabla\phi|^2\le c_0r,\qquad
\phi(r)\ge a r^{3/2}\quad(r\ge2R_1),
\tag{12}
$$

where $a>0$ is sufficiently small and fixed. Smooth the transition if necessary. Take bounded smooth truncations $\phi_M$ with $0\le\phi_M\le\phi$, $\phi_M\uparrow\phi$, the same derivative bound, and $\phi_M=0$ on $r\le R_1$. Put

$$
w_M=e^{\phi_M/h},\qquad
\mathcal M_M=\|w_MP_{h,\Lambda}\|.
$$

For a unit vector $f\in\operatorname{Ran}P_{h,\Lambda}$, the exact scalar IMS identity is

$$
q_{A_h}[w_Mf]
-\frac12\||\nabla\phi_M|w_Mf\|^2
=\operatorname{Re}\langle w_MA_hf,w_Mf\rangle
\le\Lambda\mathcal M_M^2.
\tag{13}
$$

The last inequality is an operator-norm estimate:
$A_hf=P_{h,\Lambda}A_hf$ and
$\|A_hf\|\le\Lambda$.
It does not apply a separate estimate to each eigenvector.

By (11)–(12), the left side of (13) is at least

$$
\frac{c_0}{2}\||B|^{1/2}w_Mf\|^2
+c_0\|p_{B,h}w_Mf\|^2
+c_0h^{-2}\|V_{4,2}^{1/2}w_Mf\|^2.
$$

Its first term is at least
$(2\Lambda+1)\|w_Mf\|^2
-(2\Lambda+1)\|\mathbf1_{r\le R_1}f\|^2$.
Taking the supremum over unit $f$ in the spectral window therefore gives

$$
(2\Lambda+1)\mathcal M_M^2-(2\Lambda+1)
\le\Lambda\mathcal M_M^2.
$$

Monotone convergence in the truncation proves

$$
\boxed{
\|e^{\phi/h}P_{h,\Lambda}\|^2
\le\frac{2\Lambda+1}{\Lambda+1}\le2.
}
\tag{14}
$$

Keeping the other positive terms in (13) gives uniform bounds for
$p_{B,h}(w_Mf)$ and
$h^{-1}V_{4,2}^{1/2}w_Mf$.
The difference between $w_Mp_{B,h}f$ and $p_{B,h}(w_Mf)$ is the multiplier $i\nabla\phi_M\,w_Mf$, already controlled by the first positive term. Closedness and passage to the truncation limit consequently give

$$
\boxed{
\|e^{\phi/h}p_{B,h}P_{h,\Lambda}\|
+\|e^{\phi/h}h^{-1}V_{4,2}^{1/2}P_{h,\Lambda}\|
+\|e^{\phi/h}Q_{\alpha,h}P_{h,\Lambda}\|
\le C_\Lambda.
}
\tag{15}
$$

Thus a fixed child cutoff whose omitted region begins beyond $R\ge2R_1$ has the actual complete-window bounds

$$
\|(1-\theta(B/R))P_{h,\Lambda}\|
+\|(1-\theta(B/R))p_{B,h}P_{h,\Lambda}\|
\le C e^{-cR^{3/2}/h},
\tag{16}
$$

after adjusting the fixed cutoff radii. The charge and commutator graphs obey the same estimate. Every prescribed finite external derivative of the cutoff Gram matrix gains only fixed powers of $R^{-1}$ and child coordinates, which can be absorbed by slightly reducing the exponential rate.

The constants are uniform over the entire actual window, so there is no channel-count or spectral-spacing factor. At a sufficiently large fixed scaled radius, these exponential errors are smaller than $h^N R^{-M}$ for every prescribed finite $N,M$. This improves (10) for the distant child cutoff and avoids a growing radius introduced solely to turn its polynomial tail into a small power of $h$.

## Physical scope

Equations (8)–(9) remove the child refocusing issue for the actual retained terminal birth and its exact comparison propagation. They also apply after the genuine finite child projection in the physical exterior Schur reduction.

They do not identify the global physical filter $\chi(H_h)$ with that child projection. The complete defect still contains

$$
P_*^{\rm phys}\mathcal F_h^\sharp(t)
=P_*^{\rm phys}G(t)
+P_*^{\rm phys}F_4(t)b_4(t)-W_hb_4^*(t),
\tag{17}
$$

including the high-output source, physical collar term and nonlocal terminal wave-operator term. A source inserted into the exact physical evolution is not replaced by its retained comparison propagation in (8).

The desired mixed clock estimate
$\int\|(T_K-t)\Pi W_h^*\mathcal F_h^\sharp(t)\|\,dt
=O(h^{3/2+\varepsilon})$
therefore remains open. Its outer return term and the complete physical core residence remain to be estimated.
