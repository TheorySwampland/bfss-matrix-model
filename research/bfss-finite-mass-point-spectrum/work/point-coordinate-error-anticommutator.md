# The coordinate commutator of the extraction error

**Batch 90 continuation.** The [whole-atom correlated-source theorem](point-coordinate-correlated-source.md) returns the complete ordered source through an adjoint telescope. Every physical prefix stays in the whole energy atom, so its physical source word vanishes exactly and no separate Gram error remains in that formulation. The sharpened actual weighted ledger gives an $o(q)$ returned atom for $R/N^{42}\to\infty$ at fixed width. The individual identities below and the unresolved full source norm/capture question retain their scope.

## Result and scope

The principal Clifford identity controls the anticommutator of the coordinate and extraction error. The ordinary commutator needed in the returned angular response retains twice the coordinate-weighted error. Its filtered return can nevertheless be written without applying a charge to the bounded coordinate defect. This identifies the remaining weighted term precisely, while retaining the full symmetric connection and the actual Gram action.

At $R=N^{16}$ the accepted upper bound for that weighted point error is $O(N^{15})$. This estimate is too large to prove smallness; it is not a lower bound, and does not show that the actual complete response fails to be small. Moving the coordinate to an adjoint Duhamel factor pays the same radius-weighted operator norm. The combined source still has its stronger whole-atom identity, stated below.

Use the original complete forest and an actual primitive point column:

$$
\begin{gathered}
D_\alpha=T_\alpha+B_\alpha,\qquad
E_\alpha=D_\alpha F-FQ_\alpha,\qquad
G=F^*F,\\
Z_\alpha=C_{{\rm can},\alpha}F-FC_{{\rm ph},\alpha},
\qquad
\eta=F\Psi,\qquad e_\alpha=E_\alpha\Psi,\\
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\qquad
K_\alpha=C_{{\rm can},\alpha}E_\alpha-E_\alpha C_{{\rm ph},\alpha},
\qquad \mathsf R_\alpha U=U\Gamma_\alpha.
\end{gathered}
\tag{1}
$$

Every diagonal, scalar, inherited and Gram-feedback term remains in $B_\alpha$. All averages below are over the sixteen physical charge indices. Write $\mathsf B_D=i\operatorname{av}_\alpha[C_{{\rm can},\alpha},D_\alpha]$ and $\mathsf B_{\rm ph}=i\operatorname{av}_\alpha[C_{{\rm ph},\alpha},Q_\alpha]$ for the two angular currents.

## What the principal identity cancels

The actual physical and canonical dilation identities are

$$
\{C_{{\rm ph},\alpha},Q_\alpha\}=A_{\rm ph},
\qquad
\{C_{{\rm can},\alpha},T_\alpha\}=A_{\rm can},
\qquad
\mathcal X=A_{\rm can}F-FA_{\rm ph}.
\tag{2}
$$

Here $\mathcal X$ is the bounded Euler defect from [the original angular transport](point-angular-source-transport.md#actual-coordinate-defect), including its squeeze, gate and scalar-partition rows. Insert $D_\alpha F=FQ_\alpha+E_\alpha$ and $C_{{\rm can},\alpha}F=FC_{{\rm ph},\alpha}+Z_\alpha$ into (2). On common cores this gives exactly

$$
\boxed{
C_{{\rm can},\alpha}E_\alpha+E_\alpha C_{{\rm ph},\alpha}
=\mathcal X+\{C_{{\rm can},\alpha},B_\alpha\}F
-D_\alpha Z_\alpha-Z_\alpha Q_\alpha.
}
\tag{3}
$$

Consequently the required ordinary commutator is

$$
\boxed{
K_\alpha
=2C_{{\rm can},\alpha}E_\alpha-\mathcal X
-\{C_{{\rm can},\alpha},B_\alpha\}F
+D_\alpha Z_\alpha+Z_\alpha Q_\alpha.
}
\tag{4}
$$

Thus the principal identity does not delete the coordinate-weighted extraction error. The distinction is already visible in the actual BFSS quadratic charge multiplier:

$$
\{C_{{\rm ph},\alpha},M_\alpha\}=0
\quad\Longrightarrow\quad
[C_{{\rm ph},\alpha},M_\alpha]=2C_{{\rm ph},\alpha}M_\alpha,
\qquad
\|[C_{{\rm ph},\alpha},M_\alpha]u\|
=\sqrt2\,\|rM_\alpha u\|.
\tag{5}
$$

These are the accepted [physical Clifford identities](point-radial-charge-graph.md#the-compact-radial-response-needs-no-point-equation) on compact cores, with their stated closed-domain extensions. Equation (5) is not an identification of $E_\alpha$ with $M_\alpha$, or a lower bound for $K_\alpha$. It shows why anticommutation alone supplies no cancellation in an ordinary commutator.

## Filtered return without a coordinate graph

Put $s=\sqrt H$, let $P=P^{\rm ph}$ be the complete physical polarization, and use the unchanged ordered source filter

$$
\begin{gathered}
\mathcal L=\frac{s+q}{3q}\chi_\delta(H/q^2)P,
\qquad
S^{\rm ph}=(s-q)\mathcal L,
\qquad P_E=\mathbf1_{\{q^2\}}(H),\\
C_e=\operatorname{av}_\alpha C_{{\rm can},\alpha}e_\alpha,
\qquad
\Sigma_B=\operatorname{av}_\alpha
\{C_{{\rm can},\alpha},B_\alpha\}\eta,\\
\mathcal J\Psi=\mathcal X\Psi+\Sigma_B,
\qquad
Z_\Gamma=\operatorname{av}_\alpha F^*Z_\alpha\Psi\Gamma_\alpha.
\end{gathered}
\tag{6}
$$

Here $0<\delta\le1/4$ and $\chi_\delta(t)=\chi((t-1)/\delta)$ is the fixed smooth source profile. The combined $\mathcal J$ is the original Euler/symmetric-connection defect. In particular, the exact scalar-copy cancellation inside it is retained.

Although $D_\alpha Z_\alpha\Psi$ has not been assigned a strong graph, its returned filtered form is legitimate. Use $F^*D_\alpha=Q_\alpha F^*+E_\alpha^*$ weakly and the identity $PQ_\alpha=sP\mathsf R_\alpha$. Equation (4) then becomes

$$
\boxed{
\mathcal L F^*\operatorname{av}_\alpha K_\alpha\Psi
=\mathcal L F^*(2C_e-\mathcal J\Psi)
+(s+q)\mathcal L Z_\Gamma
+\mathcal L\operatorname{av}_\alpha E_\alpha^*Z_\alpha\Psi.
}
\tag{7}
$$

The last term is bounded through $E_\alpha\mathcal L^*$, since $\mathcal L^*$ has physical $O(q^2)$ energy support. No energy-band assumption on $Z_\alpha\Psi$ is used. Primitive regularity, the accepted Euler domain, and the weighted point source justify the other grouped vectors; radial truncation extends the core identity to the actual column.

For comparison, the physical point equation gives

$$
\mathcal L\operatorname{av}_\alpha[F^*Z_\alpha,Q_\alpha]\Psi
=-(s-q)\mathcal L Z_\Gamma.
\tag{8}
$$

This term has zero whole $q^2$ atom. Equation (7) has $s+q$ instead, and its weighted term has no factor $s-q$.

Substitute (7)--(8) into the [compatible-image identity](point-compatible-image-angular-current.md#exact-image-cancellation). The filtered adjoint terms cancel exactly, leaving

$$
\boxed{
\mathcal L F^*\mathsf B_D\eta
=\mathcal L G\mathsf B_{\rm ph}\Psi
+i\mathcal L F^*(2C_e-\mathcal J\Psi)
+2iq\,\mathcal L Z_\Gamma.
}
\tag{9}
$$

This agrees with returning the accepted complete angular transport. It does not move $G$ past the unfiltered angular input. Nor does it replace $\Sigma_B$ by zero or move a right Clifford matrix through $P$. The possible cancellation in $2C_e-\mathcal J\Psi$ remains an actual combined term, not a separately estimated scalar principal symbol.

## The available bound at the smaller floor

The [complete mass-window source budget](point-mass-window-transport-budget.md#retained-diagonal-cancellation-in-the-source) gives, for $\Omega=(R^2+r_{\rm can}^2)^{1/2}$,

$$
\|\Omega^{3/2}e\|_{\rm rms}
\le CN^{21}(q+h_{N,R}),
\qquad
h_{N,R}=1+\frac{N^{18}}R.
\tag{10}
$$

Since $\|C_{{\rm can},\alpha}\Omega^{-1}\|\le1/\sqrt2$, no upper moment of $\Psi$ is needed to obtain

$$
\boxed{
\|C_e\|
\le CN^{21}R^{-1/2}(q+h_{N,R})
=O(N^{15})
\quad\text{when }R=N^{16},\ q\asymp N^{-1/2}.
}
\tag{11}
$$

The exponent is $21-8+2=15$: the last contribution is the actual $N^{18}/R$ in the all-form prefix graph bound. This is the provenance of the quoted upper estimate. In contrast, the already established $z=\max_\alpha\|Z_\alpha\|=O(N^{-9/2})$ and $\|E_\alpha\mathcal L^*\|=O(N^{-1})$ make the explicit $Z$ terms in (7)--(9) small.

Neither (10) nor (11) proves that $C_e$ is large. A sharper actual-source estimate or cancellation with $\mathcal J\Psi$ could improve (9). The bounded response and compatible curvature trace from batch 86 do not provide that estimate for the coordinate-weighted term.

## What adjoint Duhamel changes

For one charge, the actual evolution intertwiner on its form core is

$$
e^{itD_\alpha/q}F-Fe^{itQ_\alpha/q}
=\frac{i}{q}\int_0^t
e^{i(t-u)D_\alpha/q}E_\alpha e^{iuQ_\alpha/q}\,du.
\tag{12}
$$

The bounded ordered filter is obtained by Fourier integration and a finite telescope, retaining the order of all charge and right-Clifford factors. Pairing (12) against a test vector permits an adjoint formulation, but moving a coordinate to that adjoint does not remove its weight. For the resulting map $\mathcal T$ from physical to canonical columns, the exact single-row operator-norm identity is

$$
\boxed{
\|\mathcal T C_{{\rm ph},\alpha}\|
=\|C_{{\rm ph},\alpha}\mathcal T^*\|
=\frac1{\sqrt2}\|r\mathcal T^*\|
=\frac1{\sqrt2}\|\mathcal T r\|.
}
\tag{13}
$$

The equalities concern the corresponding bounded extensions when they exist. They follow from $C_{{\rm ph},\alpha}^2=r^2/2$ and the unitary normalized radial Clifford multiplier, first on the core away from zero. Thus the isolated operator estimate pays the same radius on the input or the adjoint output. This does not rule out a cancellation in the actual sixteen-row average; that would require additional information about its correlated point-source rows.

## The complete whole-atom constraint

The full source has a stronger combined constraint than isolated $K_\alpha$. Retain the exact quantities

$$
\begin{gathered}
V^{\rm ph}=\operatorname{av}_\alpha C_{{\rm ph},\alpha}\Psi\Gamma_\alpha,
\qquad
V^{\rm can}=FV^{\rm ph}+Z_V,
\qquad
Z_V=\operatorname{av}_\alpha Z_\alpha\Psi\Gamma_\alpha,\\
X_W=-iS^{\rm ph}V^{\rm ph},
\qquad
\mathcal Z_D=-iS_DV^{\rm can},
\qquad
\mathcal T=FS^{\rm ph}-S_DF.
\end{gathered}
\tag{14}
$$

Here $S_D$ is the full ordered corrected word; it is not a corrected simultaneous projection. Since $P_EX_W=0$, exact multiplication gives

$$
\boxed{
P_EF^*\mathcal Z_D
=P_E(G-I)X_W
+iP_EF^*\mathcal T V^{\rm ph}
-iP_EF^*S_DZ_V.
}
\tag{15}
$$

If $\varepsilon_{\rm obs}$ is the actual observation loss on the physical source shell, the complete bound is

$$
\|P_EF^*\mathcal Z_D\|
\le\sqrt{\varepsilon_{\rm obs}}\,\|X_W\|
+\frac1{\sqrt2}\|\mathcal T\Omega_{\rm ph}\|
+C\delta qz.
\tag{16}
$$

This uses $\Omega_{\rm ph}=(R^2+r^2)^{1/2}$, $\|\Omega_{\rm ph}^{-1}V^{\rm ph}\|\le1/\sqrt2$, and $(I-G)^2\le I-G$. It requires no coordinate moment of the point column. The accepted weighted filter estimate, however, bounds its middle term at $R=N^{16}$ only by $C_\delta N^{15}$. Adjoint Duhamel does not improve that coefficient by (13).

Equation (15) preserves the entire physical atom for the combined ordered response. It does not assign atom cancellation to $K_\alpha$, $C_e$, or a connection insertion separately. The angular version (9) still has the Gram operator acting on the unfiltered physical angular input; the full-source version (15) instead has the Gram operator on the already filtered $X_W$, together with the weighted filter error. These are the precise surviving coordinate and Gram terms in this attempted reduction.

## Provenance

The own-unit entry was reread in full for the bounded batch-87 calculation. The actual Clifford/dilation identity, primitive domain, complete angular transport, compatible-image identity and published mass-window source budget are accepted inputs. This note records the anticommutator reduction, its filtered returned form without a graph for $Z_\alpha$, and the exact cost of moving the coordinate to the adjoint estimate. It also retains the established combined whole-atom constraint. The Markdown style skill is applied. No new helper, route, old-proof edit, metadata change or commit is involved. No lower obstruction or failure of actual smallness has been proved; the increasing-rank source problem remains open.
