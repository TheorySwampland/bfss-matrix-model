# SU(4) global current and first moment

Date: 2026-10-16. Batch: 052. Status: a weak eigenstate current assembled from the actual channel equations and the new positive bounded principal field, giving an unrestricted SU(4) first spatial moment uniformly on bounded positive energy sets. The complete child continua, including all child thresholds and zero branches, remain present. This is a new deduction from the linked constructions and awaits independent review. No absence or existence of a positive eigenvalue is asserted. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Let $H_4$ be the specified physical SU(4) BFSS Hamiltonian, and let $\rho_4=\langle X\rangle$. For every finite $M>0$ there is a finite constant $C_M$ such that

$$
\boxed{
H_4\psi=E\psi,\quad0<E\le M
\quad\Longrightarrow\quad
\|\rho_4^{1/2}\psi\|^2\le C_M\|\psi\|^2.
}
\tag{1}
$$

The same constant, enlarged by the fixed size of the normalized-charge orbit, applies to every member of that orbit. There is no restriction on spatial angular type, superspin, child energy, or distance from a child threshold. The constants are qualitative and may depend on $M$; no high-energy rate is claimed.

Consequently the total positive point multiplicity below any finite ceiling is finite:

$$
\boxed{
\sum_{0<E\le M}\dim\ker(H_4-E)<\infty.
}
\tag{2}
$$

In particular there is no sequence of positive SU(4) eigenvalues tending to zero, even when angular labels vary. The statement allows a finite set of positive eigenvalues below each ceiling. It does not determine whether any such eigenvalue exists.

## One final principal field

The [common tree weight](common-cluster-tree-weight.md) supplies a specified convex homogeneous binary potential $\Phi_{\rm bin}$ on the 27-dimensional four-center space. Its exact deep $31$ and $22$ plateaus are outer-only. Its bounded regularization is proved in [bounded binary cluster current](bounded-binary-cluster-current.md), using the same finite sum of cluster-tree weights throughout all binary transitions.

For each pair $p$, use the exact orthogonal decomposition

$$
Z_4=M_p\oplus X_p,\qquad
\dim M_p=18,\quad\dim X_p=9,
\qquad R=|y|,\ s=|x|.
\tag{3}
$$

The [pair stratum construction](su4-pair-stratum-current.md) proves that the old potential is radial in $x$ on a sufficiently small pair tube. In this construction replace its illustrative simple maximum by the explicit radius floor $\mathsf G(R,s)$ in [convex normal radius floor](convex-normal-radius-floor.md). Put

$$
D_p(y,x)=\Phi_{\rm bin}(y,\mathsf G(R,|x|)e)
-\Phi_{\rm bin}(y,x)
\tag{4}
$$

on the pair tube, and extend $D_p$ by zero outside it. The expression is independent of the chosen unit normal vector $e$. It agrees to all orders with zero at the outer boundary. Set

$$
\Phi=\Phi_{\rm bin}+\sum_{|p|=2}D_p.
\tag{5}
$$

The nonzero corrections have disjoint support. If two pair tubes overlap, their centers lie in a protected $31$ or $22$ plateau, and the radius inflation stays inside that plateau; both corrections are identically zero there. Thus (5) is smooth away from the total origin, convex, permutation invariant, and homogeneous of degree five. It retains slightly smaller fixed deep binary plateaus. On the inner tube of each pair it equals one macro function $\phi_p(y)$, independent of every component of $x$.

The normal-radius note proves positivity through each entire new pair transition with the actual compatible tree factor and the suppressed incompatible trees. Its exact composition and critical-weight identities also cover a degenerate old plateau edge. [Bounded pair cluster current](bounded-pair-cluster-current.md) proves the corresponding finite-parameter statement for

$$
q=(5\Phi)^{1/5},\quad
h_N=(1+q/N)^{-4},\quad
\Psi_N'(u)=u^4(1+u/N)^{-4},\quad
U_N=\Psi_N(q),\quad
A_N=\tfrac12(\nabla U_N\cdot p+p\cdot\nabla U_N).
\tag{6}
$$

There is a fixed $c>0$ such that, for the same common tree weight $w$,

$$
\operatorname{Hess}U_N\ge0,
\qquad
\mathcal R_w[U_N]\ge c h_N\rho,
\qquad N>0.
\tag{7}
$$

This is the bounded regularization of the final nested field (5), not a substitution of the earlier separable two-vector current.

## Physical chart realization

Choose all geometric margins after fixing the finite profile parameters in (5). The [fixed-rank cover](fixed-rank-cluster-cover.md) permits the coarse chart supports and their transition collars to lie strictly inside the relevant principal plateau, with the finer charts filling the remaining compact set of normalized shapes. Padding is chosen before extracting coefficients.

The actual principal operators in the four chart types are

$$
\begin{array}{c|c|c}
\text{chart}&K_a&\text{principal field}\ \hline
31&H_3+T_9&\nabla U_N\text{ on the outer center only}\\
22&H_2\widehat\otimes1+1\widehat\otimes H_2+T_9
&\nabla U_N\text{ on the outer center only}\\
211&H_2+T_{18}&\nabla_y\Psi_N((5\phi_p(y))^{1/5})\\
1111&T_{27}&\nabla U_N\text{ from (6)}.
\end{array}
\tag{8}
$$

The retained $H_3$ and $H_2$ operators in (8) are complete physical operators. The plateau extends independently of their entire matrix variables, including noncommuting configurations. This defines a physical chart current without replacing the child by its commuting coordinates. Every principal field therefore commutes with its retained child Hamiltonian.

On a refinement collar, represent both currents in the common finest coordinates before comparing them. The collars were placed where the newly resolved center directions are inactive, so the principal fields agree exactly. The pair-stratum formula includes the mass factors $(2,1,1)$ and is invariant under the orthogonal Jacobi and Clifford identifications. Equal-block exchanges therefore preserve the same field.

Each chart has the appropriate positive product current and source estimate. In $31$ and $22$, this is the exact outer current with an arbitrary nonnegative internal operator. In $211$, the macro weight is the exact contracted three-block tree weight, and the bounded pair plateau estimate applies. In $1111$, it is (7). If $\mathcal E_{a,N}$ denotes the positive current energy, then, outside one fixed inner ball,

$$
\begin{aligned}
\mathcal E_{a,N}[f]&\ge c\|h_{a,N}^{1/2}R_a^{1/2}f\|^2,\\
\|R_a^{-5/2}A_{a,N}f\|^2
+\|R_a^{-5/2}i[S_a,A_{a,N}]f\|^2
&\le C\mathcal E_{a,N}[f].
\end{aligned}
\tag{9}
$$

Here $S_a^2=K_a$. The constants are independent of $N$, and $R_a$ is comparable to the physical radius on the chart. A fixed inner modification contributes only a bounded product-form error.

## Actual coefficient and source

For $0<E\le M$, take the finite normalized-charge orbit $(\zeta_I)_I$ of $\psi$. Its size is fixed by the sixteen supercharges, and

$$
\sum_I\|\zeta_I\|^2\le C\|\psi\|^2,
\qquad
H_4\zeta_I=E\zeta_I.
\tag{10}
$$

Normalization does not introduce an inverse-energy constant into the following estimates: each normalized charge has norm one on the energy-$E$ eigenspace, while every partner appearing in a source identity carries a factor $\sqrt E\le\sqrt M$.

Use the actual external extractions, the corrected coarse lift, and the [hybrid threshold row](su4-hybrid-threshold-row.md). The latter resums the deep inner interaction into the exact $H_3$ before an outer weight is inserted. On padded annuli these constructions give the two complete charge equations

$$
\begin{aligned}
S_af_{a,I}&=h_{a,I}+B_{a,I}+N_{a,I},\\
S_ah_{a,I}&=Ef_{a,I}+B'_{a,I}+N'_{a,I},
\qquad h_{a,I}=\pm\sqrt E f_{a,I'}.
\end{aligned}
\tag{11}
$$

The bulk source has the actual outer $5/2$ budget

$$
\sum_{a,I,R}R^5
\left(\|B_{a,I,R}\|^2+\|B'_{a,I,R}\|^2\right)
\le C_M\|\psi\|^2.
\tag{12}
$$

The ordinary geometric cutoff columns $N,N'$ are kept separately. They are not assigned the bound (12). Both columns in (11) are used below.

The physical annular control sequence can be chosen with

$$
\sum_R n_R^2\le C_M\|\psi\|^2.
\tag{13}
$$

The already proved source and comparison estimates have constants uniform over complete child Hilbert spaces. In particular, (12) is not obtained by replacing an inner $L^{-5/2}$ interaction by $R^{-5/2}$ when $L\ll R$; that false replacement is precisely avoided by the hybrid row.

The exterior fast complement has Hilbert norm $O(R^{-3/2})n_R$. Fixed-fast-boundary and potential-gate contributions have all required polynomial weights by [transverse eigenfunction localization](transverse-eigenfunction-localization.md). On their support $V_4\ge cR^2$, so its exponential weight is at least $\exp(c'R)$. The constants in that estimate are uniform for $E\le M$. These pieces therefore contribute only $C_M\|\psi\|^2$ to the current and first-moment accounting.

## Projection change for the macro field

The [projection switch comparison](su4-projection-switch-current.md) was written for an outer radial field. Its proof also applies to the macro field in (8), as follows. Let $T$ be the actual inner extraction embedding on a common collar, $P=TT^*$, and $Q=1-P$. The active macro coordinates are independent of this inner projection, so

$$
[A_{a,N},P]=0,
\qquad [i[S_a,A_{a,N}],P]=0.
\tag{14}
$$

For a $211\to1111$ switch there are eighteen such macro coordinates; for a binary switch there are nine. The high-macro-momentum argument uses only
$S_a^2=H_{\mathrm{int}}+T_{\mathrm{macro}}\ge T_{\mathrm{macro}}$.
Choose the high-momentum cutoff above $2\sqrt{2M+1}$. Three nested padded charge equations and the separated-momentum commutator estimate therefore give, exactly as for the nine-dimensional case,

$$
\|g_R\|\le C_MR^{-3/2}n_R,
\qquad
\|p_{\mathrm{macro}}g_R\|\le C_MR^{-3/2}n_R,
\tag{15}
$$

for the inner complementary coefficient and its charge partner. This is an improvement only of the free macro derivative; no bound of this strength is asserted for the complete child graph.

The final field satisfies $|\partial^j\nabla U_N|\le C_jR^{4-j}$ for $j\le3$, uniformly in $N$. Consequently the complete complementary current is bounded quadratically by

$$
\left|\langle g_R,i[K_a,A_{a,N}]g_R\rangle\right|
\le C\left(R^3\|p_{\mathrm{macro}}g_R\|^2+R\|g_R\|^2\right)
\le C_Mn_R^2.
\tag{16}
$$

The exact retained charge defect and the cutoff-symbol defect remain $O(R^{-5/2})n_R$. Applying (9) to those defects, while retaining both source columns, gives the same projection-switch estimate as before:

$$
|\text{complete complementary cutoff current}|
\le\epsilon\mathcal E_N+C_{\epsilon,M}n_R^2.
\tag{17}
$$

The identities behind (17) require only (14), the full two-column charge equations, and the bounded source defects. They do not require a radial macro field. Products of resolved projections and direct inner three-center projections have the same argument, since every unresolved child remains nonnegative and the excited complement has the same gap. Thus no skip incidence in $31/22\prec211\prec1111$ is omitted.

## Ordinary partition current

Use the [actual lateral refinement assembly](su4-lateral-refinement-assembly.md) and its [common refinement matrix current](su4-common-refinement-matrix-current.md). On each common fine patch the padded unpartitioned retained rows have full-graph difference $O(R^{-3/2})n_R$ and bulk charge defect $O(R^{-5/2})n_R$. The corrected coarse lift has the exact retained left inverse, so its completed extension uses the same fine representative.

For a real squared partition $\sum_a\theta_a^2=1$, introduce the actual finite row projection $P_\theta=\theta\theta^T$ and its connection

$$
\Gamma_j=[P_\theta,\partial_jP_\theta],
\qquad
\nabla^\Gamma(\theta f)=\theta\nabla f.
\tag{18}
$$

The common source after this identification is $O(R^{-5/2})n_R$. Its off-diagonal row error has graph norm $O(R^{-3/2})n_R$, so its quadratic current costs at most $CR^3R^{-3}n_R^2$. The connection curvature annihilates the common row; its remaining terms have the same quadratic bound.

Crucially, the signed IMS expression is combined before any positive-current estimate is taken. Its exact covariant compression cancels the terms containing derivatives of the squared partition. It is not bounded by an unknown first moment. Equations (16)–(18), summed over the finite incidence cover and the bounded-overlap annuli, therefore leave

$$
|\text{assembled ordinary-current error}|
\le\epsilon\mathcal E_N+C_{\epsilon,M}\|\psi\|^2.
\tag{19}
$$

Here $\mathcal E_N$ is the assembled positive principal energy after that signed cancellation. It contains the positive ground-state density and the mass remainder of the common field, with the partition transported by (18). It is not the unsigned sum of ordinary localized currents with their uncanceled IMS masses.

All principal fields agree on the actual comparison supports by (8). Hence the matrix identity applies to this specified field. The scalar positivity construction and the matching calculation are separate inputs, and both have now been supplied.

## Bounded weak identity and absorption

For the convention that the inner product is conjugate-linear in its first entry, the exact weak identity is

$$
\begin{aligned}
\mathcal C_{a,N}[f_{a,I}]
={}&2\operatorname{Re}i\left(
\langle G_{a,I},A_{a,N}f_{a,I}\rangle
-\langle A_{a,N}h_{a,I},F_{a,I}\rangle\right)\\
&+2\operatorname{Re}\langle F_{a,I},D_{a,N}f_{a,I}\rangle,
\qquad D_{a,N}=i[S_a,A_{a,N}],
\end{aligned}
\tag{20}
$$

where $F=B+N$ and $G=B'+N'$. Both ordinary columns remain in (20) until the joint calculation (19) is applied. The bulk columns obey (12), so (9), the finite charge-partner relation, and Young's inequality bound their sum by

$$
\epsilon\mathcal E_N+C_{\epsilon,M}\|\psi\|^2.
\tag{21}
$$

At fixed $N$ the current coefficients are bounded. Product-form regularization and then removal of an auxiliary compact cutoff justify (20) using only the existing unweighted charge graphs. Its cutoff errors tend to zero by those graph tails, with constants allowed to depend on fixed $N$. No first moment or differentiated source is presumed. The covariant identity (18) can be imposed on these same compact approximants and then closed; it introduces no new source domain assumption.

The positive current estimate, (19), and (21), with sufficiently small fixed $\epsilon$, now give

$$
\boxed{
\mathcal E_N\le C_M\|\psi\|^2,
\qquad N>0.
}
\tag{22}
$$

Every constant is independent of the current cutoff $N$ and of $E\in(0,M]$. The geometric profile and its positive margins are independent of $E$. The actual charge-lift and complement bounds use $|q|\le\sqrt M$ and a fixed exterior radius $R_0(M)$; their inverses use the fast gap, not $q^{-1}$. The bulk estimate (12), the high-momentum cutoff preceding (15), and the absorption in (21) use only the upper ceiling $M$. No time-average parameter or child spectral gap depending on a lower endpoint $E_{\min}$ occurs.

## Physical reconstruction and compactness

On the fixed channel cover, the retained mass controls the physical state up to the already bounded fast complement, coercive part, and compact core. All chart radii are comparable to $\rho_4$ there. Equations (9), (13), and (22) therefore imply

$$
\int \rho_4\left(1+\frac{C\rho_4}{N}\right)^{-4}
|\psi|^2
\le C_M\|\psi\|^2.
\tag{23}
$$

For the complementary mass, the direct dyadic bound is
$\sum_R R\,R^{-3}n_R^2\le C\sum_Rn_R^2$.
The same bound applies to the retained comparison differences used in changing a projection. The coercive and fixed-fast-boundary pieces were handled before projection, so no channel omitted mass is silently discarded.

The weight in (23) increases to $\rho_4$ as $N\to\infty$. Monotone convergence proves (1), and the finite orbit gives the same conclusion for its partners.

For (2), normalized positive eigenvectors with $E\le M$ have uniformly small tails,

$$
\|\mathbf1_{\rho_4>R}\psi\|^2\le C_M/R.
\tag{24}
$$

On every fixed physical ball the eigen-equation, bounded local polynomial coefficients, and the uniform charge form bound give a local ordinary $H^1$ bound. Rellich compactness then makes this entire normalized eigenvector family precompact in $L^2$. Eigenvectors at distinct eigenvalues are orthogonal, and an orthonormal basis can be chosen in each eigenspace. An infinite total point multiplicity would contradict that precompactness. This proves (2), including all angular sectors together and excluding accumulation at zero.

The first moment also supplies the separate kinetic, quartic, and absolute Yukawa expectations by the cutoff localization argument in [transverse eigenfunction localization](transverse-eigenfunction-localization.md#first-moment-criterion). The present argument is a weak eigenstate theorem. It does not by itself construct a global self-adjoint conjugate operator, prove a full SU(4) limiting absorption principle, or establish absence of the remaining positive point spectrum.
