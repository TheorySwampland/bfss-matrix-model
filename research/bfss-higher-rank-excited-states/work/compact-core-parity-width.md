# Compact core parity width

Date: 2026-10-14. Batch: 042. Status: an actual compact core spanning a complete charge multiplet has a controlled leakage Gram and an exact relation between its two parity Feshbach functions. At a radiating conservative center, the opposite parity has a strictly signed conservative displacement. Simultaneous conservative zeros of both parity blocks force zero radiation. No actual zero-width center or positive BFSS eigenvalue is constructed. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [weighted quartic physical transfer](weighted-quartic-core-operator.md), the full physical charge algebra in [holomorphic physical supercharge](holomorphic-physical-supercharge.md), and the companion [compact Clifford core frame](compact-clifford-core-frame.md). The frame is built from actual full-space charges on compact smooth physical vectors. No Dirichlet charge algebra is imposed.

## Finite graph estimate

Let $u_h$ be the normalized fixed-profile physical transfer before the distant Dirichlet filter, and let

$$
\lambda_h=\langle u_h,P_hu_h\rangle,
\qquad
\|(P_h-\lambda_h)u_h\|=O(h^{4/3}).
\tag{1}
$$

Its configuration support and semiclassical wavefront support lie in fixed compact sets. The construction supplies more than the single norm in (1): for every fixed nonnegative integer $j$,

$$
\boxed{
\|P_h^j(P_h-\lambda_h)u_h\|\le C_{j,\phi}h^{4/3},
\qquad
\|P_h^ju_h\|\le C_{j,\phi}.
}
\tag{2}
$$

Only $j\le8$ is required below. To justify the upgrade, choose a compact semiclassical phase-space cutoff $\Psi_h$, equal to one near the fixed wavefront support of the graph-FIO transfer. The squeezed fixed profile, its finite corrections, and the compact configuration cutoff have

$$
(1-\Psi_h)(P_h-\lambda_h)u_h
=O(h^\infty)
\tag{3}
$$

in every fixed semiclassical Sobolev norm. The normal localization scale is $h^{1/3}$ and its semiclassical momentum scale is $h^{2/3}$; both stay inside the fixed cutoff. Repeated nonstationary phase outside this cutoff gives (3), including derivatives. All profile seminorms used here are fixed.

Choose $\Psi_h$ with fixed compact output support as well. The differential operator $P_h^j\Psi_h$ is uniformly bounded on $L^2$, because its symbol has fixed compact position and semiclassical momentum support. Applying it to the residual proves the first estimate in (2); the negligible complement remains negligible after the finitely many derivatives and polynomial multipliers. The second estimate follows in the same way. This is a finite graph upgrade of the existing compact construction, not a new long-time propagation or variable-profile bound.

## Actual compact charge module

Use the real physical charges with

$$
Q_{\alpha,h}Q_{\beta,h}+Q_{\beta,h}Q_{\alpha,h}
=2\delta_{\alpha\beta}P_h,
\qquad \alpha,\beta=1,\ldots,16.
\tag{4}
$$

All compact smooth vectors and their finite charge products belong to every required operator domain. The companion construction selects a nonzero superspin type $\kappa$ from a fixed finite list and produces an isometry

$$
J_h:\mathbb C^{256}\otimes V_\kappa\longrightarrow\mathcal H_{\rm phys},
\qquad \Pi_h=J_hJ_h^*.
\tag{5}
$$

Its range consists of compact smooth vectors supported in one fixed ball. It is invariant under physical rotations, superspin rotations, and the original canonical-conjugation sign. Its even and odd dimensions are both $128\dim V_\kappa$. The carrier factor is included; no magnetic copy is discarded. This construction selects a nonzero component of the original state and completes it; the resulting core need not contain $u_h$ itself.

Here is the normalization data from that construction. If $z_h$ is its selected occupation and superspin seed, put $M_j=\langle z_h,P_h^jz_h\rangle$. The even and odd vectors have squared norms $M_{16}$ and $M_{15}$ before normalization. A finite selection argument gives a uniform positive lower bound for both; it does not assume a small Gram eigenvalue is bounded away from zero. Define

$$
a_h^2=\frac{M_{16}}{M_{15}},
\qquad
\Delta_h=\frac{M_{17}}{M_{16}}-\frac{M_{16}}{M_{15}}\ge0.
\tag{6}
$$

Let $\mathsf E$ and $\mathsf O$ denote the two physical parity projections in the coefficient space, and let $\Gamma_\alpha$ be its normalized Clifford matrices, including the identity on $V_\kappa$. Equations (2) and the exact moment formulas give

$$
\begin{aligned}
T_{\alpha,h}:=J_h^*Q_{\alpha,h}J_h&=a_h\Gamma_\alpha,\\
D_h:=J_h^*P_hJ_h&=a_h^2I+\Delta_h\mathsf E,\\
a_h^2&=\lambda_h+O(h^{4/3}),\qquad
\Delta_h=O(h^{8/3}).
\end{aligned}
\tag{7}
$$

The companion proves compactness despite using normalized charges as an intermediate device: the denominators in every Clifford word are cleared by the indicated powers of $P_h$, including after the finite superspin Haar projection. Thus (5) is an actual compact core, not merely a nonlocal spectral module.

## Exact leakage Gram

Define the charge leakage and Hamiltonian coupling by

$$
L_{\alpha,h}=(1-\Pi_h)Q_{\alpha,h}J_h,
\qquad
V_h=(1-\Pi_h)P_hJ_h.
\tag{8}
$$

The balanced frame has an exact asymmetry: every charge maps its odd part into its even part, while leakage is possible from its even part only. More precisely,

$$
\boxed{
L_{\alpha,h}\mathsf O=0,
\qquad
L_{\alpha,h}^*L_{\beta,h}
=\Delta_h\mathsf E\Gamma_\alpha\Gamma_\beta\mathsf E.
}
\tag{9}
$$

In particular $\|L_{\alpha,h}\|=\sqrt{\Delta_h}=O(h^{4/3})$. Compressing (4) gives the exact positive identity

$$
T_{\alpha,h}T_{\beta,h}+T_{\beta,h}T_{\alpha,h}
=2\delta_{\alpha\beta}D_h
-L_{\alpha,h}^*L_{\beta,h}-L_{\beta,h}^*L_{\alpha,h}.
\tag{10}
$$

For $\alpha=\beta$, $D_h-T_{\alpha,h}^2=\Delta_h\mathsf E$ is the common leakage Gram. It is not set to zero by the finite-dimensional Clifford relation for $T_{\alpha,h}/a_h$.

For a direct derivation, use the exact positive-energy decomposition into a Clifford factor and a multiplicity Hamiltonian $p$. In the selected superspin component, let $b_h$ be the normalized odd multiplicity vector. The even one is

$$
b_{h,\mathrm E}=\frac{\sqrt p\,b_h}{a_h},
\qquad
\langle b_h,pb_h\rangle=a_h^2.
\tag{11}
$$

The common odd leakage vector is $(p-a_h^2)b_h/a_h$, whose squared norm is $\Delta_h$. Its Clifford factor is $\Gamma_\alpha$ applied to the even input. This proves (9) and also gives

$$
\|V_h\mathsf O\|^2=a_h^2\Delta_h,
\qquad
\|V_h\mathsf E\|^2
=\frac{M_{18}}{M_{16}}
-\left(\frac{M_{17}}{M_{16}}\right)^2,
\qquad
\|V_h\|=O(h^{4/3}).
\tag{12}
$$

Both variances are controlled by (2). These are operator norms on the whole normalized core, not estimates for isolated columns with an untracked dimension factor.

There is a precise obstruction to exact compact closure. If $\Delta_h=0$, then $(p-a_h^2)b_h=0$ and (11) has the same even and odd profile. Every vector of the compact core is then a positive-energy BFSS eigenvector. Local elliptic uniqueness excludes a nonzero compactly supported eigenvector. Thus $\Delta_h>0$ for every member of this actual compact family. More generally, a nonzero finite-dimensional compact-smooth subspace invariant under every actual $Q_\alpha$ would be invariant under $P_h=Q_\alpha^2$ and would contain such an eigenvector. Compact finite charge closure can be approximate, but cannot be exact.

## Two scalar Feshbach blocks

Remove the entire core (5), and let $B_h$ be the physical nonnegative form restriction to its orthogonal complement. The exact matrix self-energy and Feshbach function are

$$
\Sigma_h(z)=V_h^*(B_h-z)^{-1}V_h,
\qquad
F_h(z)=D_h-zI-\Sigma_h(z).
\tag{13}
$$

The coupling is in $L^2$. Its positive matrix measure has total mass

$$
\Omega_h([0,\infty))
=V_h^*(B_h+1)^{-1}V_h\preceq V_h^*V_h=O(h^{8/3})I.
\tag{14}
$$

Retain all background poles. On the physical resolvent set,

$$
J_h^*(P_h-z)^{-1}J_h=F_h(z)^{-1}.
\tag{15}
$$

The common multiplicity profiles in (11) make the left side exactly scalar on each parity block. Set

$$
k_{\mathrm O}(z)=\langle b_h,(p-z)^{-1}b_h\rangle,
\qquad
k_{\mathrm E}(z)=\langle b_{h,\mathrm E},(p-z)^{-1}b_{h,\mathrm E}\rangle.
$$

Since $p(p-z)^{-1}=I+z(p-z)^{-1}$, the exact physical charge identity becomes

$$
\boxed{
 k_{\mathrm E}(z)=\frac{1+zk_{\mathrm O}(z)}{a_h^2},
\qquad
 F_{\mathrm E}(z)=\frac{a_h^2F_{\mathrm O}(z)}{z+F_{\mathrm O}(z)},
\qquad
 F_h=F_{\mathrm E}\mathsf E+F_{\mathrm O}\mathsf O.
}
\tag{16}
$$

Here $F_{\mathrm E}=1/k_{\mathrm E}$ and $F_{\mathrm O}=1/k_{\mathrm O}$, with their meromorphic meanings at zeros or poles. They use different constrained scalar backgrounds, because their core multiplicity profiles differ. Neither is substituted for the old one-vector filtered or unfiltered Feshbach function.

The identity also continues under an actual deformation fixed on the common compact support. It does not require dividing by a complete background inverse at a pole: first use (15) where it is invertible, then continue the scalar identities. A zero of $z+F_{\mathrm O}$ is a possible even-background pole and must be retained. At a nonzero zero of $F_{\mathrm O}$, both parity functions vanish with the same order. If a physical atom of $p$ at $e>0$ has odd core weight $\alpha_{\mathrm O}$, its even weight is exactly $\alpha_{\mathrm E}=e\alpha_{\mathrm O}/a_h^2$.

## Radiation at a conservative kernel

The following boundary statement applies where the actual outgoing limits exist and are finite. It does not supply a new LAP theorem for every ordinary output sector. Write

$$
F_\bullet(e+i0)=A_\bullet(e)-i\gamma_\bullet(e),
\qquad \gamma_\bullet(e)\ge0,
\qquad \bullet\in\{\mathrm E,\mathrm O\}.
\tag{17}
$$

At an odd conservative center $A_{\mathrm O}(e)=0$, put $\gamma=\gamma_{\mathrm O}(e)$. For $e>0$, (16) gives the evaluated matrix relation

$$
\boxed{
A_{\mathrm E}(e)
=\frac{a_h^2\gamma^2}{e^2+\gamma^2},
\qquad
\gamma_{\mathrm E}(e)
=\frac{a_h^2e\gamma}{e^2+\gamma^2}.
}
\tag{18}
$$

Thus a positive odd width gives a strictly positive even conservative displacement. The conservative kernel is then exactly the odd $128\dim V_\kappa$ block, while both radiation blocks are positive. Simultaneous conservative zeros of the even and odd blocks imply $\gamma=0$. Equivalently, a conservative kernel containing the full charge module is radiation-free. This implication is an exact consequence of the actual balanced-core construction; a conservative zero in only one parity does not satisfy its hypothesis.

The identities also give

$$
\gamma_{\mathrm O}(e)\gamma_{\mathrm E}(e)=eA_{\mathrm E}(e),
\qquad
0\le\gamma_{\mathrm E}(e)\le\frac{a_h^2}{2},
\qquad
\left(A_{\mathrm E}-\frac{a_h^2}{2}\right)^2
+\gamma_{\mathrm E}^2=\frac{a_h^4}{4}.
\tag{19}
$$

These constrain the partner response without evaluating a complementary inverse. They do not provide a positive lower bound for $\gamma_{\mathrm O}$, nor make it vanish. The small leakage parameter $\Delta_h$ controls the integrated coupling variance in (12)–(14); it is not the on-shell width in (18). There is no justified replacement of one by the other.

The exact block charge identity identifies where a further estimate would enter. Write $R_B(z)=(B_h-z)^{-1}$. Commutation of the full physical resolvent with $Q_{\alpha,h}$ and the block resolvent formula give

$$
\boxed{
[F_h(z),T_{\alpha,h}]
=F_h(z)L_{\alpha,h}^*R_B(z)V_h
-V_h^*R_B(z)L_{\alpha,h}F_h(z).
}
\tag{20}
$$

All sources in (20) are actual compact $L^2$ vectors. The formula also continues under a deformation fixed on their support. Thus small charge leakage does not by itself make the conservative matrix commute with the compressed charges: the dressed leakage contains the actual background response. Its elementary norm bound has the factor $\|L_{\alpha,h}\|\|V_h\|\|R_B(z)\|=O(h^{8/3})\|R_B(z)\|$, whose last factor remains unevaluated. The exact parity relation (18) avoids substituting that unknown inverse by a claimed uniform bound.

## Symmetry and scope

The superspin projection retains a complete $256\dim V_\kappa$ multiplet with the original canonical-conjugation sign. Starting from ordinary $(6,6,6,0)$ only gives a finite list of possible superspins; it does not ensure that every ordinary constituent of the completed module has third row greater than four. The bounds supplied by the companion are $\kappa_3\ge4$ and, after full completion, ordinary third row at least two. Therefore the earlier high-row matching/LAP construction cannot be applied to the whole module without checking its output constituents. The global physical algebra and nonreal resolvent identities above require no such omission.

The actual gains are a compact, uniformly normalized full charge core; exact charge-leakage positivity with a known $O(h^{8/3})$ Gram; and the two-parity Feshbach relation (16), which gives (18) at a conservative kernel. Exact compact supersymmetric closure is impossible, and approximate closure alone leaves one scalar radiation function unevaluated. No argument here proves that its conservative kernel contains both parities or that its width is zero.
