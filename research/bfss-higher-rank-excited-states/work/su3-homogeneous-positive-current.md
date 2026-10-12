# SU(3) homogeneous positive current

The additional actual regularity is now supplied by [localized child intertwiner](su3-local-child-intertwiner.md). Combining it with this positive commutator and the domain construction gives a physical weighted LAP on every compact interval in one fixed small positive interval; it does not give uniformity through zero or a theorem at arbitrary positive energy.

Date: 2026-10-12. Status: a new actual assembled charge-form comparison and low-energy positive commutator, with no angular restriction. The proof uses arbitrary-vector homogeneous extraction and signed overlap cancellation. The accompanying domain construction realizes the parent-filtered current as a self-adjoint operator. Additional regularity needed for a limiting absorption theorem is not inferred from this result. These deductions await independent review.

## Result

Write $H=H_3=Q_\alpha^2$, $P=1-\Pi_0(H)$, and $\rho=\langle X\rangle$. Fix the finite physical channel cover and its inner radii. In a proper channel use

$$
a_a=A_2^0+a_y,\qquad
A_2^0=(1-\Pi_0(H_2))A_2(1-\Pi_0(H_2)),
$$

where $A_2$ is the actual scalar-lift SU(2) generator. Use total Cartan dilation in a regular channel. With the compatible cutoffs included in the extraction $L_a$, set

$$
\mathcal A_{\rm raw}=\sum_aL_a^*a_aL_a.
\tag{1}
$$

For every physical charge there is a Hermitian form $\mathfrak r_\alpha$ such that

$$
\boxed{
\mathfrak c_{Q_\alpha}(\mathcal A_{\rm raw})[x,y]
=\langle x,Q_\alpha y\rangle+\mathfrak r_\alpha[x,y],
\qquad
|\mathfrak r_\alpha[x,y]|
\le C\|Q_\alpha x\|\,\|Q_\alpha y\|.
}
\tag{2}
$$

The initial domain is the ground-orthogonal weighted charge core on which $\mathcal A_{\rm raw}$ is defined; the right side extends to $(D(Q_\alpha)\cap P\mathcal H)^2$. One constant can be used for all sixteen charges. No eigenfunction equation, charge-orbit normalization by an eigenvalue, or positive lower spectral cutoff is assumed in (2).

Fix a real parent filter $F\in C_c^\infty(\mathbb R)$, with $F=1$ on $[0,\delta_1]$. The [domain construction](su3-low-current-domain.md) gives the self-adjoint closure

$$
A=F(H)P\mathcal A_{\rm raw}PF(H),
\qquad D(\rho)\subset D(A).
\tag{3}
$$

It also turns (2) into genuine bounded commutators $B_\alpha=i[Q_\alpha,A]$ and $B_H=i[H,A]$, with $Q_\alpha,H\in C^1(A)$ in the resolvent sense. For $0<\delta\le\delta_1$,

$$
\boxed{
E_{(0,\delta]}(H)B_HE_{(0,\delta]}(H)
\ge(2-C\sqrt\delta)H E_{(0,\delta]}(H).
}
\tag{4}
$$

Consequently one fixed $\delta_0>0$ gives a strict Mourre estimate on every compact interval $I\subset(0,\delta_0)$, with lower constant at least $\inf I$. Equation (4) is relative to $H$ down to zero; it is not an assertion of a positive constant at zero.

The operator is parent-filtered only. The internal current in (1) has no child energy filter or time-average correction. Its bounded ground-space correction is retained in every overlap.

## Homogeneous input

The [actual homogeneous extraction](su3-homogeneous-extraction.md) gives, for $v\in D(Q_\alpha)\cap P\mathcal H$,

$$
\begin{aligned}
\sum_a\bigl(
\|S_aL_av\|^2+\|r_a^{-1}L_av\|^2
+\|r_aF_a^{\rm bulk}v\|^2\bigr)&\le C\|Q_\alpha v\|^2,\\
\|\mathcal Mv\|&\le C\|Q_\alpha v\|,
\qquad \mathcal M=(1-\mathcal L^*\mathcal L)^{1/2},\\
\sum_a\|r_a^{-1}a_aL_av\|^2&\le C\|Q_\alpha v\|^2,
\end{aligned}
\tag{5}
$$

where $\mathcal L v=(L_av)_a$ is a contraction and $S_a^2=H_2-\Delta_y/2$ or the free regular Hamiltonian. The actual defect is split as

$$
S_aL_a-L_aQ_\alpha
=F_a^{\rm bulk}+F_a^{\rm ang}.
\tag{6}
$$

The angular part consists of the leading retained terms $[S_a,\theta]f_{a,+}$. It does not obey a homogeneous estimate after multiplication by $r_a$. The proof therefore never treats it as another bulk source. Fixed compact radial terms are already covered by (5), using the global ground-shift Hardy inequality.

The same companion proves the exact proper-model identity

$$
\mathfrak c_{S_a}(a_a)[f,g]
=\langle f,S_ag\rangle+\mathfrak r_a[f,g],
\qquad
|\mathfrak r_a[f,g]|\le C\|S_af\|\,\|S_ag\|.
\tag{7}
$$

The child ground removal makes (7) valid for arbitrary model form vectors, including their ground component. In a regular scalar chart the remainder is zero. The sum of (7)'s remainders on actual extractions is bounded by the right side of (2), by (5).

## Principal angular cancellation

The exact charge-current formula is

$$
\begin{aligned}
\mathfrak c_{Q_\alpha}(\mathcal A_{\rm raw})[x,y]
={}&\sum_a\mathfrak c_{S_a}(a_a)[L_ax,L_ay]\\
&+i\sum_a\left(-\langle F_ax,a_aL_ay\rangle
+\langle a_aL_ax,F_ay\rangle\right).
\end{aligned}
\tag{8}
$$

After (7), the principal term is $\sum_a\langle L_ax,S_aL_ay\rangle$. Its conversion to $Q_\alpha$ includes an angular term as well as a bulk term; both must be accounted for.

On a regular overlap let $\theta_j$ be the common degree-zero squared partition. Let $f_j,h_j$ be enlarged proper extractions of $x,y$, and $f_0,h_0$ the common regular extraction. The actual inner embedding $T_j$ gives

$$
f_j=T_jf_0+d_j,\qquad h_j=T_jh_0+e_j,
\qquad
\|d_j\|\le CR^{-1/2}\mathfrak a_R(x),\quad
\|e_j\|\le CR^{-1/2}\mathfrak a_R(y).
\tag{9}
$$

Here $\sum_R\mathfrak a_R(v)^2\le C\|Q_\alpha v\|^2$, and every retained mass on this annulus is at most $CR\mathfrak a_R(v)$. These are raw form-domain estimates; the complementary norm is $R^{-1/2}$ times the charge control, without the stronger eigenstate reconstruction.

The principal angular contribution has the form

$$
\sum_j\langle\theta_jf_j,[S_j,\theta_j]h_j\rangle.
\tag{10}
$$

Replace $f_j,h_j$ using (9). Every term containing a mismatch is bounded by

$$
CR^{-1}\left(\|d_j\|\|h_j\|+
\|T_jf_0\|\|e_j\|\right)
\le CR^{-1/2}\mathfrak a_R(x)\mathfrak a_R(y).
\tag{11}
$$

The known-section cutoff-symbol remainder is $O(R^{-5/2})$ by the actual [bra comparison](regular-chart-graph-comparison.md), and its two retained masses give the same bound. The leading known-section terms sum to

$$
\left\langle f_0,
\sum_j\theta_j[S_0,\theta_j]h_0\right\rangle=0,
\tag{12}
$$

because $\sum_j\theta_j^2=1$. The finite local-frame transition uses the same Clifford and Jacobi identification as the existing overlap proof. Fixed radial transition terms have compact support and satisfy the homogeneous bound directly. Thus (10), summed over the cover, contributes at most $C\|Q_\alpha x\|\|Q_\alpha y\|$.

The remaining conversion now gives

$$
\sum_a\langle L_ax,S_aL_ay\rangle
=\langle x,Q_\alpha y\rangle
-\langle\mathcal Mx,\mathcal MQ_\alpha y\rangle
+\sum_a\langle L_ax,F_a^{\rm bulk}y\rangle
+\mathfrak e_{\rm ang}[x,y].
\tag{13}
$$

The omitted-mass term uses $\|\mathcal Mx\|\le C\|Q_\alpha x\|$ and $\|\mathcal MQ_\alpha y\|\le\|Q_\alpha y\|$; it requires no second charge derivative of $y$. The bulk principal term is paired as $r_a^{-1}L_ax$ with $r_aF_a^{\rm bulk}y$. Equation (5) and the estimate for (10) therefore bound every error in (13) by the right side of (2).

## Generator transport

The bulk part of the second line of (8) is bounded directly by (5). Its angular part is the signed partition transport. It must be compared before taking absolute values separately in each chart.

The homogeneous neck calculation in [the extraction companion](su3-homogeneous-extraction.md#homogeneous-neck-transport) proves

$$
|\mathfrak T_R[x,y]|
\le C_s(R^{-1/2}+R^{1-s})
\mathfrak a_R(x)\mathfrak a_R(y),
\qquad 1<s<5/2.
\tag{14}
$$

For the uncorrected child generator, its proof expands the proper coefficient as in (9) and moves a derivative only onto a known scalar section. In the representative term $\langle M_jf_j,a_j\theta_jh_j\rangle$, write its difference from the known-section term as

$$
\langle M_jd_j,a_j\theta_jh_j\rangle
+\langle M_jT_jf_0,a_j\theta_je_j\rangle.
\tag{15}
$$

The first uses $\|M_j\|=O(R^{-1})$ and the original-support generator estimate. In the second, move $a_j$ onto $M_jT_jf_0$ and extract before differentiating. This avoids differentiating the unknown complementary vector or the product $M_jd_j$.

The leading scalar transports sum to zero because the common total dilation commutes with every degree-zero $\theta_j$. The child ground correction $D_2=A_2^0-A_2$ has both input and output tails $O(R^{-s})$, for $s<5/2$. Its additional angular pairing costs $R^{-1-s}$ times two retained masses, giving the $R^{1-s}$ term in (14). It is not assumed to preserve a cone.

Summing (14) and the compact radial terms proves the homogeneous bound for the full second line of (8). Combining this with (7) and (13) proves (2). In particular both angular contributions, (10) and (14), have been controlled. The critical uncancelled source $r_a[S_a,\theta]f_{a,+}$ has never been assigned a false homogeneous norm bound.

## Hamiltonian current

The bounded form in (2) can be represented on the ground complement as

$$
\mathfrak r_\alpha[x,y]
=\langle Q_\alpha x,K_\alpha Q_\alpha y\rangle,
\qquad K_\alpha=K_\alpha^*,\quad\|K_\alpha\|\le C.
\tag{16}
$$

Indeed the range of $Q_\alpha$ on its ground-orthogonal form domain is dense in $P\mathcal H$, and the bound in (2) permits Riesz extension there. Hermiticity follows from the exact weak current and the self-adjoint principal charge. Equation (16) is a bounded form representation, not a claim that $K_\alpha$ is compact or regular under the current.

Set $G=PF(H)$. On the parent-filtered physical core, the actual bounded charge commutator is consequently

$$
B_\alpha=GQ_\alpha G
+GQ_\alpha K_\alpha Q_\alpha G.
\tag{17}
$$

The [self-adjoint domain proof](su3-low-current-domain.md) justifies this as a genuine commutator and gives $B_H=Q_\alpha B_\alpha+B_\alpha Q_\alpha$. For $u$ with spectral support in $(0,\delta]$, where $F=1$, the exact square identity yields

$$
\begin{aligned}
\langle u,B_Hu\rangle
&=2\|Q_\alpha u\|^2
+\mathfrak r_\alpha[Q_\alpha u,u]
+\mathfrak r_\alpha[u,Q_\alpha u],\\
\left|\langle u,(B_H-2H)u\rangle\right|
&\le2C\|Hu\|\,\|Q_\alpha u\|
\le2C\sqrt\delta\,q_H[u].
\end{aligned}
\tag{18}
$$

This proves (4), after renaming the constant. The spectral vectors used in (18) are arbitrary. The earlier eigenstate estimate $\|\rho^{-1}\psi_j\|^2=o(E_j)$ is neither assumed nor needed.

## Scope

The result supplies an actual fixed self-adjoint low-energy positive current, its bounded first charge and Hamiltonian commutators, and the spatial comparison $\langle A\rangle^s\rho^{-s}\in\mathcal B$ for $0\le s\le1$ from the domain note. The proof is uniform over all angular types at this fixed rank.

It does not establish the required norm or Dini regularity of the first commutator under $A$-conjugation. In particular the noncompact proper-child term is not replaced by a compact global error. A bounded operator $K_\alpha$ in (16) alone has no such regularity. No SU(3) limiting absorption principle, absence of singular continuous spectrum, or higher-energy point-spectrum exclusion follows here without an additional argument.
