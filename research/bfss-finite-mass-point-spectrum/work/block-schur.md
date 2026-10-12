# Ordered block Schur form

Twelfth-batch continuation: [Smooth common fast band](common-fast-band.md) replaces the rank-jumping extraction in the final section by a smooth cutoff inside a simple collar, proves the quadratic frozen-energy curvature bound, and derives sixteen simultaneous physical equations. [Global physical frame reduction](global-frame-reduction.md) uses the all-charge tube estimate to construct an exact global quotient form with the core retained.

## Result

The exact Hamiltonian on a fixed fast-coordinate tube has a complement gap above the selected ordered-block fast line, after an arbitrarily small compact truncation of that line. The proof keeps the entire internal block curvature. It gives an exact Hamiltonian Schur form at energy of order $N^{-1}$ and a threshold-relative comparison with the square of the compressed slow charge. A selfadjoint compressed-charge inverse is not required.

The compressed diagonal correction is retained in this result. Schur elimination does not, by itself, provide an identity cancelling that correction. The resulting local effective equation also retains the physical localization source and does not establish a positive internal spectral atom.

Use the binary ordered root chart and conventions of [Ordered line remainder row](block-line-row.md). In particular,

$$
D_v=E_v+D^s_v+\mathcal B_{2,v}+\mathcal T_v,
\qquad
\mathcal T_v=\sum_{\mu\perp e}C_{v\mu}p_{b_\mu}+\mathcal C_{3,v},
\tag{1}
$$

and the selected unit spinor $v$ gives the exact physical identity $D_v^2=H$ on the smooth physical core. Put

$$
B=\|b\|,\quad g=\operatorname{gap}(b_e),\quad
\rho=1+B/g,\quad
n=8\dim\mathfrak n,\quad \ell=9\dim\mathfrak k_0.
\tag{2}
$$

Fix $h>0$ independently of rank. Let $U$ be a gauge-invariant open slow domain with

$$
B>R,\qquad g\ge B/(16N^{3/2}),
\tag{3}
$$

and let $H_{U,h}$ be the Friedrichs Hamiltonian of the physical sliced form on $U\times\{|t|<h\}$. Replacing $16$ by any other fixed chart constant changes only absolute constants. All statements below concern this Dirichlet realization. No artificial condition on the internal block potential is imposed.

There is an even, neutral, equivariant compact fast line $J_h\eta=\chi_h\eta$, obtained from the exact line $J\eta=\chi\eta$, such that, for $R\ge C_hN^{19/2}$,

$$
\boxed{
C_h^{\rm comp}:=Q_hH_{U,h}Q_h\ \ge\
\Delta_R Q_h,\qquad
\Delta_R=c_hR/N^{9/2},\qquad Q_h=1-J_hJ_h^*.
}
\tag{4}
$$

The compression in (4) is defined by restriction of the closed Hamiltonian form. Write

$$
A_h=J_h^*D_vJ_h=D^s_v+W_h,
\qquad B_h=Q_hD_vJ_h.
\tag{5}
$$

The slow coefficient is separately physical because $\chi_h$ is equivariant. The slow Dirichlet form is therefore $q_s[\eta]=\|D^s_v\eta\|^2$. For $0\le\varepsilon\le\Delta_R/2$, the exact Schur form $s_\varepsilon$ satisfies

$$
\boxed{
\left|s_\varepsilon[\eta]
-\bigl(\|A_h\eta\|^2-\varepsilon\|\eta\|^2\bigr)\right|
\le C_h\left[
\frac{N^{41/2}}{R^3}\|A_h\eta\|^2
+\frac{N^{16}}{R^2}\|\eta\|^2\right].
}
\tag{6}
$$

Consequently, at $\varepsilon\asymp N^{-1}$, this is a threshold-relative effective Hamiltonian whenever $R\ge C_hN^{19/2}$: the error is $o(\|A_h\eta\|^2+N^{-1}\|\eta\|^2)$ along any such large-rank sequence. The powers are conservative. The substantive point is that the comparison is an operator-form statement on all slow tests, preserving their internal energy.

## Curvature grouping

Extend the selected $v$ to an orthonormal spinor basis $v_1,\ldots,v_{16}$. Define

$$
\mathcal A_\alpha=D^s_{v_\alpha}+\mathcal B_{2,v_\alpha},\qquad
q_E[u]=\frac1{16}\sum_\alpha\|E_{v_\alpha}u\|^2,
\qquad
q_A[u]=\frac1{16}\sum_\alpha\|\mathcal A_\alpha u\|^2.
\tag{7}
$$

The sum of squared $\mathcal A_\alpha$ has the exact identity

$$
q_A[u]=\frac12\|\nabla_bu\|^2
+\frac12\sum_{i<j}\|([b_i,b_j]+[t_i,t_j])u\|^2
+\langle u,F_s(b)u\rangle.
\tag{8}
$$

Here the commutator norm and normalization are those of the canonical slow Hamiltonian. Indeed, $\mathcal B_2$ replaces its curvature coefficient $[b_i,b_j]$ by $[b_i,b_j]+[t_i,t_j]$. The new term is independent of $b$, so differentiation in $b$ still produces precisely the original slow Yukawa term. Averaging over the sixteen spinors annihilates the non-scalar gamma components, including gauge and rank-four terms; no Jacobi identity for the shifted curvature is assumed. Since $F_s(b)\ge-C_NB$ with $C_N\le CN^{3/2}$,

$$
\|\nabla_bu\|^2\le2q_A[u]+2C_N\int B|u|^2.
\tag{9}
$$

The form $q_A$ is nonnegative by its definition as a sum of squares. Equation (8) does not require the slow coefficient of $u$ to obey a separate slow Gauss constraint.

This grouping is essential. Estimating $\mathcal B_2$ after discarding the internal slow curvature would lose the nonnegative shifted quartic in (8). Internal block energy has not been replaced by a bounded multiplier.

## Mixed term

Let

$$
K=\frac1{16}\sum_\alpha\{E_{v_\alpha},\mathcal A_\alpha\}.
\tag{10}
$$

The anticommutation of fast and slow Clifford generators cancels the undifferentiated products. Thus $K$ contains only slow derivatives of the coefficients of $E$ and fast derivatives of $\mathcal B_2$. It is linear in $(p_t,t)$, contains no slow derivative, and contains no internal curvature multiplier. It is odd in fast fermion parity. Since the exact selected vacuum $\chi$ is even,

$$
PKP=0,\qquad P=JJ^*.
\tag{11}
$$

Here and below such identities first hold on the smooth fiber core. Put $k=\ell+n\rho$. The linear-oscillator coefficient estimates give the following safe bounds at each frozen $b$:

$$
\begin{aligned}
\|p_tu\|^2+g^2\|tu\|^2
&\le C\rho^2\|E_vu\|^2+Cng\rho^4\|u\|^2,\\
\|Ku\|&\le a\|E_vu\|+b_0\|u\|,\\
a&=Ck\rho^2/g,\qquad
b_0=Ck\sqrt n\rho^3/\sqrt g.
\end{aligned}
\tag{12}
$$

For the first line, expand the square of the linear charge. Its positive quadratic oscillator part controls $p_t^2+g^2t^2$ by the inverse phase-matrix bound, while its bounded Clifford part costs at most $Cng\rho^4$. For the last two lines, $\partial_bE$ has coefficients bounded by $C\rho(|t|+g^{-1}|p_t|)$; summing slow directions costs at most $\ell$. The derivative of $\mathcal B_2$ is linear in $t$, and the fast kinetic coefficient of $E$ is bounded by $C\rho$; summing its fast directions costs at most $Cn\rho$. Applying the first line gives (12).

There is a useful parity-gap estimate. Suppose $E^2\ge\Delta(1-P)$, $KP=PKP+QKP$ with $PKP=0$, and $\|Ku\|\le a\|Eu\|+b\|u\|$. Writing $u=Pu+w$ gives

$$
\begin{aligned}
|\langle u,Ku\rangle|
&\le \left(\frac a{\sqrt\Delta}+\frac b\Delta\right)\|Eu\|^2
+\frac{2b}{\sqrt\Delta}\|Eu\|\,\|Pu\|\\
&\le2\eta\|Eu\|^2+\frac{b^2}{\eta\Delta}\|u\|^2
\end{aligned}
\tag{13}
$$

whenever $a/\sqrt\Delta+b/\Delta\le\eta$. This uses $\|KPu\|\le b\|Pu\|$ and $\|w\|\le\Delta^{-1/2}\|Eu\|$, rather than a bound on $\|u\|$ by the fast energy.

The established selected-line gap has $\Delta\ge cg/\rho^2$. Since $\|E_vu\|^2\le16q_E[u]$, choosing a fixed small $\eta$ in (13) yields

$$
|\langle u,Ku\rangle|
\le\frac14q_E[u]+\frac{Ck^2n\rho^8}{g^2}\|u\|^2
\quad\text{if}\quad
g^{3/2}\ge Ck\sqrt n\rho^5.
\tag{14}
$$

All coefficients in (14) can be integrated over $b$ pointwise. Compact fast support is not required for this mixed-term estimate.

## Tube coercivity

On $|t|<h$, the exact derivative and cubic remainder bounds give

$$
\frac1{16}\sum_\alpha\|\mathcal T_{v_\alpha}u\|^2
\le \frac{CNh^2}{g^2}\|\nabla_bu\|^2
+\frac{CN^5}{g^2}\|u\|^2.
\tag{15}
$$

Using (9), followed by the elementary inequality $\|x+y\|^2\ge(3/4)\|x\|^2-3\|y\|^2$, gives

$$
\boxed{
q_H[u]\ge c\bigl(q_E[u]+q_A[u]\bigr)
-C\int\left[
\frac{k^2n\rho^8}{g^2}
+\frac{Nh^2C_NB+N^5}{g^2}
\right]|u|^2,
}
\tag{16}
$$

provided $CNh^2/g^2$ is sufficiently small and (14) holds. Here $q_H[u]=\|D_vu\|^2=16^{-1}\sum_\alpha\|D_{v_\alpha}u\|^2$ on the physical core. The full physical charge identity, rather than an individual kinematic slow-charge identity, justifies this equality.

On the root region (3), $\rho\le CN^{3/2}$, $k\le CN^{7/2}$, and $n,\ell\le CN^2$. Thus the error in (16) is at most

$$
C_h\left(\frac{N^{24}}{B^2}+\frac{N^{11/2}}B\right),
\tag{17}
$$

and the conditions in (14)--(16) follow from $B\ge C_hN^{19/2}$. The selected frozen gap is at least $cB/N^{9/2}$. The error (17) is smaller than a fixed fraction of that gap under the same condition, with a sufficiently large absolute prefactor.

## Compact line and domain

Choose a radial real cutoff $\zeta_h(t)$ equal to one on $|t|\le h/2$, supported in $|t|<3h/4$, and define

$$
\chi_h(b,t)=\frac{\zeta_h(t)\chi(b,t)}{\|\zeta_h\chi(b)\|_f},
\qquad P_h=|\chi_h\rangle\langle\chi_h|.
\tag{18}
$$

The cutoff preserves fast parity, residual gauge equivariance, and neutrality. For every fixed integer $m$, Gaussian moments give

$$
\|(1-\zeta_h)\chi\|^2
\le C_{m,h}\left(\frac{n\rho^2}{g}\right)^m
\le C_{m,h}\left(\frac{N^{13/2}}B\right)^m.
\tag{19}
$$

The same method with the established differentiated Gaussian moments controls parameter derivatives of the difference. Hence all fixed finite graph norms of the difference are smaller than any prescribed inverse power of $B$, with a polynomial rank cost depending on that power.

If $w=Q_hw$, then

$$
\|E_vw\|^2
\ge\frac{cB}{N^{9/2}}
\left(1-C\|(1-\zeta_h)\chi\|^2\right)\|w\|^2.
\tag{20}
$$

This follows by bounding its old $P$ component by $\|P-P_h\|\|w\|$. Combining (16)--(20), and reserving a fixed part of $q_E$ to absorb (17), proves

$$
\boxed{
q_H[w]\ge c_h\bigl(q_E[w]+q_A[w]\bigr),\qquad
\int B|w|^2\le C_hN^{9/2}q_H[w],\qquad
\|\nabla_bw\|^2\le C_hN^6q_H[w]
}
\tag{21}
$$

on the physical complement form domain. This proves (4).

For completeness, the projection preserves the Friedrichs form domain. On the tube, $\mathcal B_2$ is bounded, so the averaged canonical slow charge form obeys $q_s[u]\le2q_A[u]+C_h\|u\|^2$. Equation (16) therefore controls $q_s[u]$ by $q_H[u]+C\|u\|^2$ on the whole physical tube, before taking a complement. The bounded commutator $[D^s,P_h]$ then controls the slow form of $\eta=J_h^*u$. This coefficient is slow physical. The selected-charge column estimate below bounds $q_H[J_h\eta]$ by that slow form plus its norm. Compact approximation proves $P_hD(q_H)\subset D(q_H)$. In particular $Q_hD(q_H)$ is closed in the form norm, and restriction defines the selfadjoint positive operator in (4).

Conversely, the same column graph estimate shows $J_hV_s\subset V$, where $V_s$ is the canonical slow Dirichlet form domain. Thus $P_hV=J_hV_s$ and $V=J_hV_s\oplus Q_hV$ as a topological direct sum in the form norm. The Schur domain below is exactly $V_s$.

This argument does not require $E_{v_\alpha}\chi=0$ for all sixteen spinors. Only the selected $E_v$ annihilates $\chi$ in the general noncommuting construction.

The compact line is necessary for this convenient Dirichlet setup: the original Gaussian line does not preserve a hard fast boundary. No assertion of selfadjointness for the first-order charge with Dirichlet boundary is made. If $D_{v,\min}$ denotes its graph closure, then $H_{U,h}=D_{v,\min}^*D_{v,\min}$.

## Row and column

Parity gives the exact compressed identity in (5). In more detail, $J_h^*E_vJ_h=0$, the derivative remainder has zero compression including its derivative on $\chi_h$, and

$$
W_h=c_v(-i\langle\chi_h,d\chi_h\rangle)
+J_h^*(\mathcal B_{2,v}+\mathcal C_{3,v})J_h.
\tag{22}
$$

It differs from the exact Gaussian $W$ by the arbitrarily small tail estimates just described. The same bounds as for $W$ and the Gaussian row hold with enlarged constants:

$$
\|W_h(b)\|\le C_hN^{14}/B,
\tag{23}
$$

$$
\|J_h^*D_vw\|_s
\le\frac{C_hN^8}B\|w\|_f
+\frac{C_hN^{21/4}}{B^{3/2}}\|\nabla_bw\|_f,
\qquad w=Q_hw.
\tag{24}
$$

The additional fast term is $\langle E_v\chi_h,w\rangle$. Since $E_v\chi_h=[E_v,\zeta_h]\chi/\|\zeta_h\chi\|$, (19) with $m=4$ bounds its coefficient by $C_hN^{29/2}/B^2$, which is covered by the first term in (24) for $B\ge C_hN^{19/2}$. Parameter differentiation of (18) and the Gaussian moment bounds cover the remaining terms in exactly the same way.

Apply (21) to (24), using $B^{-2}\le R^{-3}B$ and $B^{-3}\le R^{-3}$. The result is the relative row estimate

$$
\boxed{
\|J_h^*D_vw\|\le\kappa_Rq_H[w]^{1/2},
\qquad \kappa_R=C_hN^{41/4}R^{-3/2}.
}
\tag{25}
$$

The normal line derivative and the adjoint remainder column give

$$
\|B_h\eta\|
\le\frac{C_hN^{21/4}}{R^{3/2}}q_s[\eta]^{1/2}
+C_h\left(\frac{N^8}R+\frac{N^{77/4}}{R^{5/2}}\right)\|\eta\|.
\tag{26}
$$

The derivative term here uses a weighted slow kinetic estimate. Applying the slow charge identity to $B^{-3/2}\eta$, bounding the Yukawa term by $C_NB$, and commuting the scalar weight gives

$$
\|B^{-3/2}\nabla_b\eta\|^2
\le CR^{-3}q_s[\eta]+C_N(R^{-2}+R^{-5})\|\eta\|^2.
\tag{26a}
$$

No unweighted slow kinetic estimate or positive radius moment of $\eta$ is substituted into (26).

Using (23) to replace $q_s^{1/2}$ by $\|A_h\eta\|+\|W_h\eta\|$ costs another term of the second order displayed in (26). At $R\ge C_hN^{19/2}$ that term is absorbed by $N^8/R$. Thus

$$
\boxed{
\|B_h\eta\|\le\beta_R\|A_h\eta\|+\alpha_R\|\eta\|,
\quad
\beta_R=C_hN^{21/4}R^{-3/2},\qquad
\alpha_R=C_hN^8/R.
}
\tag{27}
$$

These are form-graph estimates on arbitrary slow tests. They do not assume a low internal-energy spectral cutoff.

## Exact Schur definition

Write $V=D(q_H)$ and $V_Q=Q_hV$, and abbreviate the positive complement operator in (4) by $C$. For $\eta$ in the slow form domain, Riesz representation gives $L\eta\in Q_h\mathcal H$ such that

$$
q_H[w,J_h\eta]=\langle C^{1/2}w,L\eta\rangle,
\qquad w\in V_Q.
\tag{28}
$$

Indeed, writing the two components of $D_vw$ relative to $P_h+Q_h$ and using (25),

$$
|q_H[w,J_h\eta]|
\le\left(\kappa_R\|A_h\eta\|+\|B_h\eta\|\right)q_H[w]^{1/2}.
\tag{29}
$$

For $0\le\varepsilon<\Delta_R$, define

$$
T_\varepsilon\eta=C^{1/2}(C-\varepsilon)^{-1}L\eta,
\qquad Z_\varepsilon\eta=J_h\eta-T_\varepsilon\eta.
\tag{30}
$$

The exact Schur form is

$$
\begin{aligned}
s_\varepsilon[\eta,\xi]
={}&q_H[J_h\eta,J_h\xi]-\varepsilon\langle\eta,\xi\rangle\\
&-\langle L\eta,C(C-\varepsilon)^{-1}L\xi\rangle.
\end{aligned}
\tag{31}
$$

Equivalently,

$$
s_\varepsilon[\eta]
=\inf_{w\in V_Q}
\left(q_H[J_h\eta+w]-\varepsilon\|J_h\eta+w\|^2\right)
=q_H[Z_\varepsilon\eta]-\varepsilon\|Z_\varepsilon\eta\|^2.
\tag{32}
$$

These definitions use only the positive Hamiltonian complement inverse. The gap gives

$$
\|T_\varepsilon\eta\|
\le\frac{\kappa_R\|A_h\eta\|+\|B_h\eta\|}
{(1-\varepsilon/\Delta_R)\sqrt{\Delta_R}}.
\tag{33}
$$

Put $a=\|A_h\eta\|$, $b=\|B_h\eta\|$, and $t_\varepsilon=(1-\varepsilon/\Delta_R)^{-1}$. Equations (29)--(32) give the useful two-sided bound

$$
\boxed{
a^2+b^2-\varepsilon\|\eta\|^2-t_\varepsilon(\kappa_Ra+b)^2
\le s_\varepsilon[\eta]
\le a^2+b^2-\varepsilon\|\eta\|^2.
}
\tag{34}
$$

In the lower bound the leading $b^2$ cancels, leaving its coefficient $-(t_\varepsilon-1)=-\varepsilon/(\Delta_R-\varepsilon)$. For $\varepsilon\le\Delta_R/2$, (27) and elementary quadratic inequalities yield

$$
|s_\varepsilon[\eta]-(a^2-\varepsilon\|\eta\|^2)|
\le C\left[(\kappa_R+\beta_R)^2a^2+\alpha_R^2\|\eta\|^2\right],
\tag{35}
$$

which proves (6). Polarization gives the corresponding continuous sesquilinear-form estimate. Since its relative bound is less than one for the stated exterior scale, $s_\varepsilon$ is a closed semibounded form on the domain of the slow Dirichlet charge.

At mass energy, the two relative errors in (6) are $O(N^{41/2}R^{-3})$ and $O(N^{17}R^{-2})$. Both vanish at $R\ge C_hN^{19/2}$.

## Diagonal and charge distinction

The form $\|A_h\eta\|^2$ contains the full $W_h$, not merely its expectation on a selected state. Its small-curvature behavior and the explicit noncommuting $2+1$ example are given in [Ordered line remainder row](block-line-row.md). Formula (34) accounts for the normal column energy $\|B_h\eta\|^2$ and its self-energy. It gives no identity identifying that self-energy with $\{D^s_v,W_h\}+W_h^2$.

For comparison, if an actual selfadjoint charge realization had block matrix

$$
D=\begin{pmatrix}A&B^*\\B&C_D\end{pmatrix}
\tag{36}
$$

and $C_D-\lambda$ were invertible, its charge Schur operator would be $A-\lambda-B^*(C_D-\lambda)^{-1}B$. The corresponding Hamiltonian block is instead

$$
Q D^2Q=C_D^2+BB^*,
\tag{37}
$$

with mixed block $BA+C_DB$. Invertibility of (37) minus $\varepsilon$ does not imply invertibility of $C_D\pm\sqrt\varepsilon$. The tube construction proves the former, in the precise closed-form sense, and does not silently assert the latter. First-order Dirichlet domain issues are an additional reason to use (28)--(32).

If comparison with the canonical slow Hamiltonian is desired, rather than retention of $W_h$, (23) supplies a separate sufficient scale:

$$
\left|\|A_h\eta\|^2-q_s[\eta]\right|
\le2w_Rq_s[\eta]^{1/2}\|\eta\|+w_R^2\|\eta\|^2,
\qquad w_R=C_hN^{14}/R.
\tag{38}
$$

Thus $R\gg N^{29/2}$ gives a threshold-relative comparison with $q_s-\varepsilon$ at $\varepsilon\asymp N^{-1}$. This conclusion estimates the retained diagonal; it is not an off-diagonal cancellation of it. A stronger intrinsic cancellation on low internal-energy subspaces would require an additional calculation.

## Actual source

Suppose a physically localized vector $u\in V$ obeys

$$
q_H[v,u]-\varepsilon\langle v,u\rangle=f[v],\qquad v\in V,
\tag{39}
$$

where $f\in V^*$ is its localization source. No $L^2$ second-derivative cutoff estimate is needed. Set $\eta=J_h^*u$. Complement coercivity solves the $Q_h$ equation in $V_Q$. Orthogonality of the Schur lift to that complement for $q_H-\varepsilon$ then gives the exact reduced equation

$$
\boxed{\quad s_\varepsilon[\xi,\eta]=f[Z_\varepsilon\xi].\quad}
\tag{40}
$$

When $f=0$, the lift identifies the kernel of the Schur form with the $\varepsilon$ eigenspace of the tube Hamiltonian. For an actual cutoff global eigenstate, $f$ contains the original scalar localization commutator and generally is not zero. If its fast cutoff is supported in $|t|\le h/2$, (18) gives $J_h^*u=\|\zeta_h\chi\|_f^{-1}J^*u$, so replacing the Gaussian coefficient by the compact-line coefficient loses only the controlled tail normalization.

This closes the complement-inverse and internal-energy issues for the local ordered binary channel. The full slow Hamiltonian remains present, including internal spectral parameters arbitrarily close to $\varepsilon$; no threshold division or positive radius moment is inferred. It leaves the global localization source, sufficient exterior norm, and conversion of a local effective equation into a physical point-spectrum statement unresolved.

## Common Hamiltonian band

The same coercivity supplies a separate spinor-independent low fast band, without an everywhere-gapped fermion matrix or a common zero mode of the sixteen fast charges. Write $\overline H_f(b)=16^{-1}\sum_\alpha E_{v_\alpha}(b)^2$ and choose a fixed smooth lower gap scale

$$
\delta_0(b)=cB/N^{9/2}\le\operatorname{gap}(E_v(b)^2).
\tag{41}
$$

The frozen operator has compact resolvent. Its bosonic quadratic part has a positive kinetic matrix and a positive potential matrix, while its fermionic part is bounded at fixed $b$. The selected-charge inequality implies

$$
\overline H_f(b)\ge\frac1{16}E_v(b)^2
\ge\frac{\delta_0(b)}{16}(1-P_v(b)).
\tag{42}
$$

The min--max principle therefore gives $\lambda_2(\overline H_f(b))\ge\delta_0(b)/16$, counting multiplicity on the fast fermion module. This conclusion does not require proximity to scalar or commuting children.

Let $e_0(b)=\lambda_1(\overline H_f(b))$ and define

$$
G=\{b:e_0(b)<\delta_0(b)/32\},\qquad
\overline P(b)=
\begin{cases}
\text{ground projection of }\overline H_f(b),&b\in G,\\
0,&b\notin G.
\end{cases}
\tag{43}
$$

On $G$ this is a unique line, with spectral separation at least $\delta_0/32$ from all excited states. Everywhere,

$$
\boxed{\quad
\overline H_f(b)\ge\frac{\delta_0(b)}{32}(1-\overline P(b)).
\quad}
\tag{44}
$$

Combining (16)--(17) and (44) yields the actual tube capture estimate

$$
\boxed{
\|(1-\overline P)u\|^2
\le C_h\left[
\frac{N^{9/2}}R q_H[u]
+\left(\frac{N^{57/2}}{R^3}+\frac{N^{10}}{R^2}\right)\|u\|^2
\right].
}
\tag{45}
$$

For example, $R/N^{19/2}\to\infty$, bounded norm, and $q_H[u]=O(N^{-1})$ force the discarded norm to zero. The estimate controls both excited fast states over $G$ and the entire state outside $G$. No spatial cutoff to $G$ is applied in deriving it, so no derivative of its boundary enters.

The line on $G$ is even and neutral. If $\psi_0$ is its unit ground vector, (42) gives

$$
\|(1-P_v)\psi_0\|^2\le16e_0/\delta_0<1/2.
\tag{46}
$$

Since parity and the central gauge group commute with $\overline H_f$, its simple ground line has fixed parity and a definite central character. Its nonzero overlap with the even neutral selected line forces the same parity and trivial character. Furthermore,

$$
\overline\chi_v(b)=
\frac{\overline P(b)\chi_v(b)}{\|\overline P(b)\chi_v(b)\|}
\tag{47}
$$

is a smooth equivariant section on $G$, with denominator greater than $1/\sqrt2$. The ground projection is independent of the chosen spinor frame; only the displayed phase uses $v$. Local smoothness follows from the isolated simple eigenvalue of the positive quadratic oscillator with smoothly varying matrices. Equivalently, one can use its common local oscillator form domain and its isolated spectral contour.

Equation (45) concerns a common Hamiltonian low band, whose ground energy can be positive. The [common-kernel obstruction](common-fast-kernel.md) remains valid: noncommuting tuples have no simultaneous zero vector for all sixteen charges. The rank-zero continuation of $\overline P$ across the boundary of $G$ is not smooth, so (45) alone does not authorize a differentiated global channel equation using this projection. A transition filter or a further localization construction would be needed for that purpose.
