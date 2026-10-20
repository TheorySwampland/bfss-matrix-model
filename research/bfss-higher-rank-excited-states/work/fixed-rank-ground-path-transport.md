# Fixed-rank ground-path transport

Date: 2026-10-20. Batch: 066. Status: exact grouped transport through intermediate ground projections, preservation of the known-image graph bounds under explicit total-energy filters at every node, and relative image estimates for the actual scalar-coefficient ground blocks. The estimates retain the ancestor center as an operator and use its Hardy inequality. They do not assign separate homogeneous regularity to the individual terms of a ground-projection expansion. The unit [ENTRY](../ENTRY.md) was read in full. This deduction awaits independent review.

The path is the actual finite extraction path of [primitive current tree](fixed-rank-primitive-current-tree.md). The input on its final end is the explicitly filtered compact primitive image of [primitive product orbit](fixed-rank-primitive-product-orbit.md). Ground moments, raw-generator moments, and the unfiltered weighted generator estimate are supplied by [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md). The local upper-energy derivative estimate and the first ground-leakage calculation are recorded in [primitive image transport](fixed-rank-primitive-image-transport.md).

## Exact path

Let the decreasing active ranks on one path be \(m_0,\ldots,m_d\). At node \(j\), retain the entire accumulated spectator space \(\mathcal S_j\), and put

$$
K_j=H_{m_j}+H_{\mathrm{sp},j},\qquad
\Sigma_j=K_j^{1/2},\qquad
D_j=A_{m_j}^0+D_{\mathrm{sp},j},\qquad
P_j=(1-\Pi_{m_j})\otimes1_{\mathcal S_j}.
\tag{1}
$$

The spectator charge square includes every center introduced by earlier edges and every untouched complete child. Each spectator generator is the actual unfiltered projected child generator or free center dilation.

Let \(J_j\) be the actual cut embedding from node \(j\) to node \(j-1\), including canonical tensor reassociation and acting as the identity on already accumulated spectators. Write

$$
I_j=P_{j-1}J_jP_j .
\tag{2}
$$

There are exact identities

$$
[D_j,P_j]=0,\qquad [K_j,P_j]=0,
\tag{3}
$$

and hence, on the compatible core,

$$
D_{j-1}I_j-I_jD_j
=P_{j-1}(D_{j-1}J_j-J_jD_j)P_j .
\tag{4}
$$

In particular no derivative of \(P_j\), and no separately normalized \(\Pi_{m_j}\) block, occurs in the grouped single-edge transport identity.

For the finite path, the unfiltered telescoping identity is

$$
D_0I_1\cdots I_d-I_1\cdots I_dD_d
=\sum_{j=1}^d
I_1\cdots I_{j-1}
(D_{j-1}I_j-I_jD_j)
I_{j+1}\cdots I_d .
\tag{5}
$$

If a smooth total-energy filter \(g_j(K_j)\) is inserted at node \(j\), it commutes with \(P_j\). Expanding the corresponding filtered version of (5) adds only the explicit terms \([D_j,g_j(K_j)]\), with

$$
[D_j,P_jg_j(K_j)]=P_j[D_j,g_j(K_j)] .
\tag{6}
$$

The same statement holds with filtered self-adjoint product conjugates, using nested plateaus for their filters. A plateau must contain the current filter at the relevant node. The raw first-current resolvent calculus controls the spectral commutators in (6); their order is retained.

The construction used here has an explicit upper total \(K_j\) filter at **every** intermediate node. A terminal filter alone is not an assumption of this result. Introducing these filters uses the separated single-edge model-energy insertion with accumulated spectator Hamiltonians tensored in. Its errors remain node-local primitive families with the spectator spectral parameter retained. Their compactification and assembly are separate from the projection algebra above.

## Why the expansion stays grouped

One can expand \(P_j=1-\Pi_{m_j}\) algebraically. A telescoping expansion of the path gives a raw cut-embedding path and finitely many terms of the form

$$
U_k(\Pi_{m_k}\otimes1)V_k .
\tag{7}
$$

The factors \(U_k,V_k\) are the corresponding earlier and later actual path factors; factors on one side can be left grouped rather than expanding every projection. For an orthonormal basis \(\phi_{k,\alpha}\) of the ground space, (7) is

$$
\sum_\alpha
U_k(|\phi_{k,\alpha}\rangle\otimes1)
(\langle\phi_{k,\alpha}|\otimes1)V_k .
\tag{8}
$$

This is finite rank only in the intermediate active variables. Its complete spectator identity remains.

The expansion is useful for ordinary kernel estimates but not for assigning a separate homogeneous bound to each summand. In the exact product \(K=h+H_s\), a nonzero block \(\Pi B\Pi\otimes1\) has relative fiber

$$
(h+\lambda)^{-1/2}\Pi B\Pi(h+\lambda)^{-1/2}
=\lambda^{-1}\Pi B\Pi .
\tag{9}
$$

Thus its norm can diverge at zero spectator energy even when the grouped \(pBp\) form is homogeneous-bounded. Spatial moments of the ground vectors do not remove (9). Nor may the ground vectors in (8) be assigned a positive fast-complement gap.

Equations (2)--(6), rather than termwise estimates of (7), preserve the cancellations required at zero.

## Intermediate image

Suppose the final primitive image has its proved ordinary bound

$$
W_d=f_d(K_d)(c_{m_d,L}\otimes1)f_d(K_d)\Sigma_d^{-1},
\qquad
\|W_d\|\le C(1+L)^M .
\tag{10}
$$

Recursively define the known images in their actual order by

$$
W_{j-1}
=g_{j-1}(K_{j-1})P_{j-1}J_jP_jW_j .
\tag{11}
$$

All cut embeddings and ground projections are bounded. The left filter in (11) therefore gives, for every fixed \(k\ge0\),

$$
\boxed{
\|W_j\|+\|K_j^kW_j\|\le C_{j,k}(1+L)^{M_j}.
}
\tag{12}
$$

The identity \(P_jg_j(K_j)=g_j(K_j)P_j\) is exact. Its ground component does not have to be differentiated separately to obtain (12).

On a node ball of radius \(R\), the actual local upper-energy estimate consequently gives

$$
\|\nabla^k(\eta_RW_j)\|
\le C(1+L)^{M_j}R^{k/2},
\qquad k=1,2,3 .
\tag{13}
$$

These are ordinary bounds on the known image. A projected vector need not have the original compact cone support. Any physical output support needed in a later step comes from the actual left cut embedding \(J_j\), not from \(P_j\).

The normalized extraction from the original parent can be appended on the right of these images as a bounded operator, using the homogeneous path estimate below. Thus (12)--(13) also apply to the known image with the actual parent inverse charge on its input.

The homogeneous identifications also survive all grouped projections. The single-edge homogeneous extraction estimate, tensored with accumulated spectators, gives

$$
\|\Sigma_{j-1}^{-1}I_j\Sigma_j\|\le C_j .
\tag{14}
$$

Indeed the active charge part is the known extraction bound, while the accumulated spectator charge commutes with \(J_j\) and is controlled by its ordinary operator norm. Both \(P_j\) and each \(g_j(K_j)\) commute with their own \(\Sigma_j\). Thus (14) composes along the path with the filters in their actual places.

## Actual ancestor radius

Fix an intermediate active child \(h=q^2\), with \(\Pi=\Pi_0(h)\), \(p=1-\Pi\), and \(a=A_m^0\). Let \(y\) be a retained ancestor free-center coordinate and let

$$
K=h+H_s,\qquad \Sigma=K^{1/2},\qquad H_s\ge T_y,
\qquad r=r(y)\ge1,\qquad r(y)\asymp\langle y\rangle .
\tag{15}
$$

An equivalent exterior radius can be used on the corresponding cut support. The dimension of a nontrivial BFSS center factor is at least nine. Free Hardy and \(K\ge T_y\) therefore give the bounded extensions

$$
\boxed{
\|\Sigma^{-1}r^{-1}\|+\|r^{-1}\Sigma^{-1}\|\le C_H .
}
\tag{16}
$$

All other complete children remain present in \(H_s\). No spectral gap for them is used.

Let \(c=c(B,Z)\) be a real scalar coefficient in the active variables \(B\), depending arbitrarily on nondifferentiated spectator parameters \(Z\), including \(y\). Assume

$$
|\nabla_Bc|\le C/r,\qquad
|c(B,Z)-c(0,Z)|\le C\rho(B)/r .
\tag{17}
$$

The zero-order part \(c(0,Z)\) is scalar in the active child. More generally it can be an operator commuting with \(a\) and \(\Pi\). This qualification is necessary for a matrix coefficient.

For a ground vector \(\phi\), set \(u=(c-c(0,Z))\phi\). The charge product rule and the first ground moment give

$$
\|u\|+\|\rho qu\|
\le Cr^{-1}\|\rho\phi\|.
\tag{18}
$$

The unfiltered weighted generator estimate puts \(u\) in \(D(a)\). Since \(a\Pi=0\),

$$
\boxed{
\|r\,a c\Pi\|+\|r\,\Pi c a\|\le C .
}
\tag{19}
$$

These are operators on the full product, uniform in \(Z\). No spectator derivative has been taken.

The exact block identity is

$$
[c,a]=p[c,a]p+\Pi c a-a c\Pi ,
\qquad \Pi[c,a]\Pi=0 .
\tag{20}
$$

Define \(\operatorname{off}_{\Pi}[c,a]=\Pi c a-a c\Pi\). Combining (16) and (19) gives the required known-image bound:

$$
\boxed{
\|\Sigma^{-1}\operatorname{off}_{\Pi}[c,a]\,W_j\|
\le C\|W_j\|
\le C(1+L)^{M_j}.
}
\tag{21}
$$

Indeed insert \(r^{-1}r\) immediately before the off-diagonal block. The radius commutes with this active-child block, but it is not commuted through a spectral filter.

For example, if left and right total-energy filters occur in the actual term, the same proof gives

$$
\|\Sigma^{-1}F(K)\operatorname{off}_{\Pi}[c,a]\,
g(K)W_j\|
\le C_{F,g}(1+L)^{M_j}.
\tag{22}
$$

Here only \(F(K)\Sigma^{-1}=\Sigma^{-1}F(K)\) is used. The factor \(g(K)\) stays to the right of the leakage operator. For a current image \(W_j=C_j\Sigma_j^{-1}\), this is precisely a two-sided relative commutator estimate. Its adjoint handles the other current endpoint.

The physical ancestor lift preserves (21)--(22): multiply on the left by the already established homogeneous identification
\[
Q_0^{-1}P_0g_0(H_0)I_1\cdots I_j\Sigma_j .
\]
Its norm is bounded by (14) and the physical first-edge identification. This retains the physical energy filter and every ancestor cut embedding in their original order.

Freezing \(r\) as a numerical annulus parameter before this step would discard (16) and reintroduce the false ground-endpoint singularity in (9).

## Finite-rank ground factor

The same mechanism treats scalar coefficients crossing the actual ground correction in the generator. Let \(G_m\) denote either \(\Pi_m\) or

$$
D_m
=-\Pi_mA_{m,\mathrm{raw}}
-A_{m,\mathrm{raw}}\Pi_m
+\Pi_mA_{m,\mathrm{raw}}\Pi_m .
\tag{23}
$$

Its finite-rank factors are ground vectors and their raw-generator images. The proved moments give

$$
\|\rho^sG_m\|+\|G_m\rho^s\|<\infty,\qquad s<5/2.
\tag{24}
$$

Subtracting the scalar \(c(0,Z)\) in the commutator yields

$$
\boxed{
\|r[c,G_m]\|
\le C\bigl(\|\rho G_m\|+\|G_m\rho\|\bigr).
}
\tag{25}
$$

Thus

$$
\|\Sigma^{-1}[c,G_m]W_j\|
\le C(1+L)^{M_j}.
\tag{26}
$$

Only first moments enter (25)--(26). This controls an actual ordered ground-correction coefficient error on a known image. It does not require \(A_m^0A_{m,\mathrm{raw}}\phi\) or an unfiltered second generator derivative of a ground vector.

There is a stronger cancellation for a common scalar squared partition. Let real bounded \(\theta_\nu(B,Z)\) satisfy

$$
\sum_\nu\theta_\nu^2=1,\qquad
|\nabla_B\theta_\nu|\le C/r .
\tag{27}
$$

The exact grouped error

$$
\Delta_{G_m}
=\sum_\nu\theta_\nu G_m\theta_\nu-G_m
=-\frac12\sum_\nu[\theta_\nu,[\theta_\nu,G_m]]
\tag{28}
$$

has the kernel multiplier
\(-\tfrac12\sum_\nu(\theta_\nu(B,Z)-\theta_\nu(B',Z))^2\).
With \(\delta_\nu=\theta_\nu-\theta_\nu(0,Z)\), each double commutator is
\(\delta_\nu^2G_m-2\delta_\nu G_m\delta_\nu+G_m\delta_\nu^2\).
The second moments in (24), including the mixed finite-rank norm \(\|\rho G_m\rho\|\), therefore prove

$$
\boxed{
\|r^2\Delta_{G_m}\|
\le C\bigl(
\|\rho^2G_m\|+\|\rho G_m\rho\|+\|G_m\rho^2\|
\bigr)<\infty .
}
\tag{29}
$$

The exponent \(s=2\) is available and is the largest integer moment used here. The complete spectator identity is unchanged.

Two applications of outer Hardy give

$$
\|\Sigma^{-1}\Delta_{G_m}\Sigma^{-1}\|\le C.
\tag{30}
$$

If an actual known-image generator term \(dW_j\) obeys
\(\|r^{-1}dW_j\|\le C(1+L)^M\), as supplied by its ordered cone and component estimate, then

$$
\boxed{
\|\Sigma^{-1}\Delta_{G_m}dW_j\|
\le C(1+L)^M .
}
\tag{31}
$$

The factorization is
\((\Sigma^{-1}r^{-1})(r^2\Delta_{G_m})(r^{-1}dW_j)\).
No derivative is moved from the known image onto an arbitrary complementary vector. Equation (31) is a statement about the grouped common partition; separate terms \(\theta_\nu G_m\theta_\nu\) do not satisfy its argument.

## Charge ordering

The alternative compensation by an actual spectator charge remains valid when that charge is already present in the kernel. The second ground moment and the unfiltered mixed bound give

$$
\|h^{-1/2}p a c\Pi\|\le C/r,
\qquad
\|h^{-1/2}p c\Pi\|\le C/r .
\tag{32}
$$

For a coefficient with a fixed parameter scale, if \(B=pa c\Pi\) or \(B=pc\Pi\), and \(Q_s^2=H_s\), then the correctly ordered block is

$$
\Sigma^{-1}B Q_s\Sigma^{-1}
=(\Sigma^{-1}h^{1/2}p)
(h^{-1/2}B)
(\Pi Q_s\Sigma^{-1}).
\tag{33}
$$

The outer factors have norm at most one. Adjunction gives the estimate for \(\Sigma^{-1}Q_sB^*\Sigma^{-1}\). This does not move \(Q_s\) through a spectator-dependent coefficient. Equations (21) and (33) are different legitimate mechanisms: the former retains the actual outer \(r^{-1}\) and uses Hardy, while the latter uses an explicitly present spectator charge on the ground endpoint.

## Scope

The grouped path and explicit per-node total filters remove an artificial intermediate-projection domain problem. Equations (21), (25)--(26), and (29)--(31) supply the actual scalar-coefficient ground estimates needed in a current-image comparison. They retain all ancestor coupling parameters, all complete spectators, and the physical filters. They use only the already available moments with \(s\le2<5/2\).

A general coordinate pullback or matrix overlap \(U\) is not automatically a scalar coefficient. For such a term, the precise additional ground-kernel requirement is a weighted estimate on the actual difference from a ground-preserving leading operator \(U_0\). A sufficient one is

$$
\sup_Z r(Z)\left(
\|(U-U_0)\Pi_m\|
+\|\rho_mQ_m(U-U_0)\Pi_m\|
\right)<\infty,
\tag{34}
$$

with the corresponding adjoint endpoint and with \(U_0\) commuting with \(A_m^0,\Pi_m\). The weighted raw-generator estimate then proves the analogue of (19), and outer Hardy proves the analogue of (21). A magnitude estimate for \(U-U_0\) alone does not supply (34). The geometric, phase, and pullback calculations must establish their own actual version of this estimate or avoid it by their known-image pairing.

No whole-radius cutoff of a persistent current, no isolated homogeneous estimate for a \(\Pi_m\) insertion, and no completed physical relative Dini theorem is asserted in this note.
