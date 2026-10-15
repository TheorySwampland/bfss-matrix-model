# Stationary point charge graph

Date: 2026-10-16. Batch: 051. Status: a source-specific physical charge-graph and compact-observation bound for the complete removable stationary point correction. Under the existing sharp-energy $C^3$ residual hypothesis, the correction and its first energy derivative have orders $h^5$ and $h^4$ in the physical charge graph. A compact weak conormal row retains the same orders when its actual lift has a uniform graph budget. The argument constructs neither the missing stationary jet nor a global positive-weight point-projection bound. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Complete point correction

Use the actual physical Hamiltonian $H=H_h\ge0$, with $Q_{\alpha,h}^2=H$ on the gauge-invariant space. Work in the reducing high-superspin sum of [the point-band budget](high-superspin-point-band-budget.md), or in another permitted reducing physical space where the pole compatibility below has been established. All projections are actual spectral projections in that space. Put $P_{\rm p}=P_{\rm p}(H)$, including every point eigenvalue, and fix

$$
I=[a,b]\Subset(0,\infty),\qquad I_0\Subset(a,b),\qquad
w=b-a,\qquad d=\operatorname{dist}(I_0,\mathbb R\setminus I)>0.
\tag{1}
$$

The source column $r:I\to\mathcal B(\mathbb C^m,\mathscr H)$ is $C^3$ in norm and obeys the actual compatibility

$$
P_\lambda r(\lambda)=0
\qquad (\lambda\in\sigma_{\rm p}(H)\cap I).
\tag{2}
$$

For a genuine comparison residual $r(e)=(H-e)P(e)$, this is the charge Green identity established in [stationary residual point window](stationary-residual-point-window.md). It is not assumed for an arbitrary compact forcing. All physical complementary components and cutoff sources required by that identity must be retained.

Define the complete correction

$$
\begin{aligned}
A(e)&=A_I(e)+A_{\rm far}(e),\\
A_I(e)&=\sum_{\lambda\in\sigma_{\rm p}(H)\cap I}
\frac{P_\lambda r(e)}{\lambda-e},\\
A_{\rm far}(e)&=P_{\rm p,\mathbb R\setminus I}(H-e)^{-1}r(e).
\end{aligned}
\tag{3}
$$

At $e=\lambda$, the corresponding near term is $-P_\lambda r'(\lambda)$, with derivative $-\tfrac12P_\lambda r''(\lambda)$. These are removable values; they are not the frozen-source vertical resolvent limit at that eigenenergy. Each $P_\lambda$ includes its entire eigenspace.

For $N_j=\sup_{e\in I}\|r^{(j)}(e)\|$, set

$$
\begin{aligned}
B_0&=d^{-1}N_0+N_1+wN_2,\\
B_1&=d^{-2}N_0+d^{-1}N_1+\tfrac12N_2+\tfrac12wN_3.
\end{aligned}
\tag{4}
$$

The cited point-window theorem proves $\|A\|\le B_0$ and $\|A'\|\le B_1$, without eigenvalue-count, multiplicity, or spacing factors. Its spectral-multiplier proof is used here without repetition.

## Exact graph equation

The complete correction is $C^1$ into $D(H)$ with its graph norm, and

$$
\boxed{\begin{aligned}
HA(e)&=eA(e)+P_{\rm p}r(e),\\
HA'(e)&=eA'(e)+A(e)+P_{\rm p}r'(e).
\end{aligned}}
\tag{5}
$$

For the near part this follows on its bounded spectral subspace. At a removed pole, (2) gives the first identity, while $A_\lambda(\lambda)=-P_\lambda r'(\lambda)$ gives the second. For the far part, the multipliers

$$
\frac{\lambda}{\lambda-e},\qquad
\frac{\lambda}{(\lambda-e)^2}
\tag{6}
$$

are bounded on $\lambda\in\sigma(H)\setminus I$, uniformly for $e\in I_0$. Their bounds are at most $1+|e|/d$ and $d^{-1}+|e|d^{-2}$. Consequently the far expression maps an arbitrary $L^2$ source into $D(H)$, including its unbounded upper spectral tail. No $D(H)$ assumption on $r$ is needed. Equation (5) and the already proved $C^1$ Hilbert-norm dependence then give the claimed graph differentiability by closedness of $H$.

Let $E_*\ge\sup_{e\in I_0}e$, and write

$$
S_0=N_0,\qquad S_1=B_0+N_1,\qquad
G_j=\bigl(E_*B_j^2+B_jS_j\bigr)^{1/2},\quad j=0,1.
\tag{7}
$$

For every physical charge,

$$
\boxed{\begin{aligned}
\|H A^{(j)}\|&\le E_*B_j+S_j,\\
\|Q_{\alpha,h}A^{(j)}\|&\le G_j,
\qquad j=0,1.
\end{aligned}}
\tag{8}
$$

Indeed apply (5) to each source-coordinate vector and use $\|Q_{\alpha,h}u\|^2=\langle u,Hu\rangle$. The estimate is in column operator norm; replacing it by a sum of norms of eigenvectors or source columns is unnecessary. The same bound works for all sixteen charges.

Suppose the genuine stationary residual satisfies the explicit hypothesis from the cited theorem:

$$
w\le c_wh,\qquad d\ge c_dh,\qquad
N_j\le C_jh^{6-j},\quad j=0,1,2,3,
\qquad E_*=O(1).
\tag{9}
$$

Then (4), (7), and (8) give

$$
\boxed{\begin{aligned}
\|A\|+\|Q_{\alpha,h}A\|+\|HA\|&=O(h^5),\\
\|A'\|+\|Q_{\alpha,h}A'\|+\|HA'\|&=O(h^4).
\end{aligned}}
\tag{10}
$$

Thus the actual compatible point correction has the desired physical graph orders without the $h^{-61}$ whole-band weight loss. This is a consequence of (9), not a proof that the sharp-energy jet in (9) exists.

## Compact weighted observation

Let $\chi_R$ be a smooth physical scalar cutoff, supported where $\rho(x)=\langle x\rangle\le CR$, with $R\ge1$, $|d\chi_R|\le C/R$, and $|\chi_R|\le C$. Choose it gauge-invariant. It need not preserve exact superspin, since the resulting quantities are local physical observations, not a new reducing-sector restriction. The charge product rule is

$$
[Q_{\alpha,h},\chi_R]=-ih\sigma_\alpha(d\chi_R),
\qquad
\|[Q_{\alpha,h},\chi_R]\|\le Ch/R.
\tag{11}
$$

For every fixed $q\ge0$, the source-specific local weighted graph bounds are

$$
\boxed{\begin{aligned}
\|\rho^q\chi_RA^{(j)}\|&\le C_qR^qB_j,\\
\|\rho^qQ_{\alpha,h}(\chi_RA^{(j)})\|
&\le C_qR^qG_j+C_qhR^{q-1}B_j,
\qquad j=0,1.
\end{aligned}}
\tag{12}
$$

The weight in the second line is outside the charge; no derivative of $\rho^q$ is hidden. If the charge instead acts on $\rho^q\chi_RA^{(j)}$, add the explicit term $h\|\sigma_\alpha(d\rho^q)\chi_RA^{(j)}\|$. On an annular collar $\rho\asymp R$ this is $O_q(hR^{q-1}B_j)$; on a ball it is at most $C_qh\max(1,R^{q-1})B_j$.

Any compact $L^2$ test column $F$, supported in this collar, therefore obeys $\|F^*A^{(j)}\|\le\|F\|B_j$, and its weighted version costs at most the displayed $R^q$. A compact form-dual observation is bounded by its actual dual graph norm times $B_j+G_j$. The norm of the chosen observation is part of the estimate; compact support alone does not normalize a lift or its derivatives.

## Actual local kinetic scale

In the binary scaling used for the fifth-order comparison, the actual Cartesian Hamiltonian is

$$
H_h=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x),
\qquad V_4\ge0,\qquad \|V_F(x)\|\le C|x|.
\tag{13}
$$

In particular the Yukawa coefficient is one in this scaling; it is not $h$. Equation (13) is the convention used in [stationary normalized height comparison](stationary-normalized-height-comparison.md), equation (6). The singular quartic term is retained with its positive sign.

For $u=A^{(j)}$ and $f_j=(H-e)u$, equation (5) gives $\|u\|\le B_j$ and $\|f_j\|\le S_j$. The physical cutoff identity and (13) yield

$$
\boxed{
\tfrac12\|h\nabla(\chi_Ru)\|^2
+\|h^{-1}V_4^{1/2}\chi_Ru\|^2
\le C\left[(E_*+R+h^2/R^2)B_j^2+B_jS_j\right].
}
\tag{14}
$$

This can be proved directly by the IMS identity, or by (11), $Q_{\alpha,h}^2=H$, and the local lower bound $V_F\ge-CR$. It uses no unweighted global kinetic estimate. At a fixed compact collar (14) preserves the orders in (10). At a growing collar the displayed $R$ remains.

The accepted local Cartesian graph estimate gives an $H_h^2$ bound on a smaller fixed collar with right side $C(B_j+S_j)$. A universal complete Sobolev trace estimate would then cost $h^{-1/2}$ and give raw trace orders $h^{9/2}$ and $h^{7/2}$. Those are not silently identified with (10). The compact weak row below avoids that universal trace conversion when the actual matching coordinate has a controlled lift.

## Compact weak conormal row

Fix the actual interface chart, including its coordinate normalization and physical conormal convention. Let $\Omega$ denote one side of its interface $\Sigma$, and let $L_h:\mathbb C^n\to D(q_H)$ be a compact physical lift of its finite boundary test coordinates, supported in a collar of radius at most $CR$. Its restriction to $\Omega$ has the prescribed trace. Choose $\chi_R=1$ near $\Sigma$ on that collar. Write $q_{h,\Omega}$ for the one-sided physical Hamiltonian form, with the chart's boundary density and normal convention.

For a solution $(H-e)u=f$, its weak conormal row is represented by

$$
\begin{aligned}
\mathcal B_{L,h}(e;u,f)
={}&q_{h,\Omega}(L_h,\chi_Ru)
-e\langle L_h,\chi_Ru\rangle_\Omega\\
&-\langle L_h,\chi_Rf\rangle_\Omega
-\langle L_h,[H,\chi_R]u\rangle_\Omega.
\end{aligned}
\tag{15}
$$

This is Green's formula for $(H-e)(\chi_Ru)=\chi_Rf+[H,\chi_R]u$. The one-sided form and the true commutator are essential: replacing (15) by a full-space weak equation would give zero, rather than the interface row. Any conversion from this conormal convention to another chart coordinate must retain its actual finite conversion matrix.

Define an explicit lift budget

$$
\mathcal L_{h,R}
=\|Q_{\alpha,h}L_h\|
+(1+E_*+R)^{1/2}\|L_h\|.
\tag{16}
$$

The local kinetic and quartic norms of the lift are bounded by $C\mathcal L_{h,R}$ using its compact physical extension, $Q_{\alpha,h}^2=H$, and $V_F\ge-CR$. Their restrictions to $\Omega$ obey the same bounds. Equation (14) gives the analogous bound for $\chi_Ru$.

The commutator in (15) is retained as a form-dual source. On its support, which is away from $\Sigma$, the exact identity

$$
[H,\chi_R]
=Q_{\alpha,h}[Q_{\alpha,h},\chi_R]
+[Q_{\alpha,h},\chi_R]Q_{\alpha,h}
\tag{17}
$$

and the charge product rule give

$$
|\langle L_h,[H,\chi_R]u\rangle|
\le \frac{Ch}{R}
\left(\|Q_{\alpha,h}L_h\|\,\|u\|
+\|L_h\|\,\|Q_{\alpha,h}u\|\right).
\tag{18}
$$

Here the lift is extended smoothly across the commutator support; this support does not meet the interface. The same estimate follows by integration by parts in the actual kinetic commutator. No discarded interface distribution is replaced by an $L^2$ source.

Consequently, for $u=A^{(j)}$, $f=f_j$, and $j=0,1$,

$$
\boxed{
\|\mathcal B_{L,h}(e;A^{(j)},f_j)\|
\le C\mathcal L_{h,R}
\left[G_j+(1+E_*+R)^{1/2}B_j
+S_j+\frac hR B_j\right].
}
\tag{19}
$$

This is a bound for the chosen finite physical row, not for every normalized boundary distribution. It includes the lift graph budget, collar radius, and charge commutator. There is no eigenvalue-count factor and no universal Sobolev trace loss.

For an energy-independent lift and interface, differentiating the row for $A$ gives exactly the row for $A'$ with source $f_1=A+P_{\rm p}r'$. Thus (19) controls both the actual row and its energy derivative. If a lift depends on energy, its differentiated row adds the same estimate with $L_h'$ and its explicit graph budget. At a fixed collar, bounded $E_*$ and uniformly bounded $\mathcal L_{h,R}$ make (19) $O(h^5)$ and $O(h^4)$ under (9). Any $h$-dependent normalization of the real matching lift must instead be inserted in (16); it is not assumed harmless.

## Scope

The estimates concern a compatible actual residual and its complete removable point correction. They provide physical operator and charge graphs, arbitrary compact weighted observations with explicit radius cost, and finite weak interface rows with an explicit lift budget. They apply to coherent sums across all point energies and all multiplicities because the spectral correction is summed before norms are taken.

They do not imply $\|\rho^qP_{\rm p}\mathbf1_{(0,\Lambda]}(H)f\|\le C\Lambda^\alpha\|f\|$ with a smaller global exponent for an arbitrary compact source. A weighted eigenvector estimate controls each energy eigenspace, while infinite-time averaging removes cross-energy terms; it does not recover their coherent weighted norm at the original time. Compactness and an unweighted charge graph alone do not justify that missing step.

The sharp-energy $C^3$ residual construction, its actual pole compatibility, the normalized lift budget, and the continuous comparison response remain separate inputs. The present result removes the whole-band positive-weight projection from the specified point-correction and compact-row estimates once those inputs are available.
