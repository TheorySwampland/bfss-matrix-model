# Rank-four connection on a shared interacting cluster

## Result and scope

The actual rank-four connection has a free-center scalar-frame reference on a deep $3+1$ or $2+2$ region, and on a regular $2+1+1$ region after the nonpersistent child is refined by its original map. The reference acts on the entire retained interacting cluster Hilbert space, including the full $\mathcal H_3$ in $3+1$. It does not replace that cluster by a finite point sector or a Gaussian.

Let $\eta_E$ be an actual localized coefficient satisfying the canonical low-window budget below. Let $\chi$ select a smaller compatible cluster collar, with a fixed larger collar understood. For the complete refined connection $\widehat K_\alpha$, including the local refinement connection, the actual kernel comparison gives

$$
\boxed{
\|\chi(\widehat K_\alpha-K_{\infty,\alpha})\eta_E\|
\le C_{4,\kappa}\delta\sqrt E
+C_{4,\kappa,\delta}S^{-1}\sqrt E
+C_{4,\kappa,\delta,S}E^{3/4},
\qquad S\ge S_{4,\kappa,\delta}.
}
\tag{1}
$$

Here $\delta$ bounds the persistent internal radius divided by the total radius. For $2+1+1$, $\kappa>0$ bounds all three terminal center separations from below. For $3+1$ and $2+2$ one may fix $\kappa$ to an absolute constant. All original floors, scalar profiles, band factors and fast gates stay fixed. The leading constant in (1) is independent of sufficiently small $\delta$.

Thus the connection replacement is a norm-source estimate, with limit order $E\downarrow0$, then $S\to\infty$, then $\delta\downarrow0$, at fixed $\kappa$. It is not an unrestricted operator-norm identification. A reference with the form $A_{\rm ref}=Q_{\rm cluster}+\Pi_{\rm cluster}(D_{\rm center}-C_\infty)$ satisfies $A_{\rm ref}^2\ge H_{\rm cluster}$ on the full interacting cluster module.

The proof also supplies the same small norm estimate for the root-connection row with one nonpersistent squeeze leg. This is an interface for a retained-curvature comparison. The full physical child current, intrinsic extraction source, actual refinement discard and localization assembly remain separate terms. No global rank-four closure is asserted here.

This is an eighty-third-batch derivation, pending independent review. Its inputs are [the rank-three whole-child transport](first-cut-child-squeeze-commutator.md#deep-two-block-part), [shared child current](shared-child-current.md), [shared child assembly](shared-child-assembly.md), [the actual forest overlap](forest-ground-overlap.md), and the original scalar frame. Only their stated fixed-rank geometric and all-form estimates are used.

## Cluster module and actual refinement

For $2+2$, let $A,B$ be the two physical rank-two blocks, with complete traceless tuples $Y_A,Y_B$ and canonical relative center $c\in\mathbb R^9$. Put $B=(1+|Y_A|^2+|Y_B|^2+|c|^2)^{1/2}$. The retained module and charge are

$$
\begin{aligned}
\mathcal H_{\rm cl}^{22}
&=\mathcal H_2^A\widehat\otimes\mathcal H_2^B,\\
Q_{\rm cl}^{22}
&=Q_2^A\otimes I+\Pi_A\otimes Q_2^B,\qquad
\Pi_{\rm cl}^{22}=\Pi_A\otimes\Pi_B,\\
D^{22}
&=Q_{\rm cl}^{22}+\Pi_{\rm cl}^{22}D_c,\qquad
(D^{22})^2=H_2^A+H_2^B-\tfrac12\Delta_c.
\end{aligned}
\tag{2}
$$

The deep region is $|Y_A|+|Y_B|\le\delta B$. An ordering reversal uses the actual constant graded swap. On homogeneous vectors its child part is $\xi_A\widehat\otimes\xi_B\mapsto(-1)^{|\xi_A||\xi_B|}\xi_B\widehat\otimes\xi_A$. It is retained, rather than replaced by an ungraded permutation.

For $2+1+1$, let $A$ be the persistent rank-two block with tuple $Y$, and let its mean and the singleton means be $p,b,c$, with $2p+b+c=0$. Use

$$
Z=\left((b-c)/\sqrt2,\,2p\right),\quad
\rho=|Z|,\quad B=(1+|Y|^2+\rho^2)^{1/2},
\qquad
D^{211}=Q_2^A+\Pi_A D_Z,\quad
(D^{211})^2=H_2^A-\tfrac12\Delta_Z.
\tag{3}
$$

The buffered region has $|Y|\le2\delta B$ and $\min\{|p-b|,|p-c|,|b-c|\}\ge\kappa B/2$. The child $A$ is never opened in the present comparison.

A uniform conservative selected-gap constant for every rank at most four is

$$
\alpha_*=\frac1{16\cdot4^{3/2}}=\frac1{128}.
\tag{4}
$$

On a sufficiently large $2+1+1$ shell, every nonpersistent merge child has radius at least $\kappa B/2$. The axial eigenvalue interval of the persistent pair has width at most $2|Y|$. Thus the safe restriction

$$
0<\delta\le\kappa/4096
\tag{5}
$$

makes that interval shorter than any permitted root or nonpersistent refinement gap on the enlarged tube. Every active cut therefore preserves $A$. The only coarse partitions are $(AB)|C$, $(AC)|B$, and $A|(BC)$. Their original nonpersistent-child extractions end at the same partition $A|B|C$. In the deep $2+2$ region both pairs must be preserved, so only $A|B$, its ordering reversal and its axis labels remain.

Write $F_r$ for the original grouped root map and $G=\operatorname{diag}_jG_j$ for these actual nonpersistent-child refinements. Each $G_j$ includes its original scalar column, band factor, fast gate, exact density and fermion gauge action. It is the identity on the persistent child module. In the $2+2$ region $G=I$. The actual shared coefficient is

$$
\xi=GF_ru.
\tag{6}
$$

No unrefined $3+1$ coefficient space is identified with a $2+2$ coefficient space. Their constant Jacobi and Weyl identifications are applied only after (6).

The exterior threshold can be chosen above $C\kappa^{-1}(1+\max R_{\rm original})$. It puts every nonpersistent operation on its exterior radial plateau. On the scaled enlarged collars there is a finite original-band constant $C_{{\rm band},4,\kappa}$ such that

$$
e_0/\delta_0\le C_{{\rm band},4,\kappa}
\left(|Y|^4/B^4+B^{-2}\right).
\tag{7}
$$

For $2+2$, replace $|Y|$ by $|Y_A|+|Y_B|$. Choose additionally $\delta\le(1024C_{{\rm band},4,\kappa})^{-1/4}$ and increase the fixed exterior threshold. Every original band factor is then one on the relevant original hard gates. This is a proved plateau property, not a replacement of the band. The bounded inner region, including every remaining original transition, is retained in the estimates below.

## Exact center reference

At $Y=0$, or $Y_A=Y_B=0$, retain every original root scalar label and every original nonpersistent-child scalar label. Denote their columns by $r_\infty(Z)$ and $V_\infty^{\rm child}(Z)$. The complete center scalar column is

$$
I_\infty=V_\infty^{\rm child}r_\infty,\qquad
I_\infty^*I_\infty=I.
\tag{8}
$$

Both equalities hold on the exterior center cone; $V_\infty^{\rm child}=I$ in the deep $2+2$ case. The scalar frame acts as the identity on the entire interacting cluster module, after the constant graded identifications. The equality follows from the original quadratic root partition and the complete quadratic child partitions. Discarding an inconvenient child label would invalidate it.

Let $C_\infty^r$ and $C_\infty^{\rm child}$ be their exact free-center scalar connections. The reference for the complete refined connection is the recursive expression

$$
C_\infty
=C_\infty^{\rm child}
+V_\infty^{\rm child}C_\infty^r(V_\infty^{\rm child})^*,
\qquad
(D_{\rm center}^\oplus-C_\infty)I_\infty
=I_\infty D_{\rm center}.
\tag{9}
$$

The root-only compression has just the second term of (9). It must not be identified with the full connection in (9) before its local refinement term is included. Nor is the recursive connection silently replaced by the connection of a single final column on its orthogonal complement.

With the explicit cluster parity restored, put $K_{\infty,\alpha}=\Pi_{\rm cluster}C_{\infty,\alpha}$. It contains only center and label coefficients, the conserved cluster grading, and the constant ordering actions. Choose a bounded symmetric center-only extension outside the enlarged cone, without changing it on the comparison region.

The ordering actions may equivalently be absorbed into honest constant identifications of each label with the reference module. In $2+2$, the graded swap intertwines $Q_A\otimes I+\Pi_A\otimes Q_B$ with the same graded tensor charge in the reversed order; after naming the two factors in the fixed reference order, every copy has exactly the same $Q_{\rm cluster}$. In $2+1+1$, the constant Weyl transport identifies the same persistent physical $A$ with the fixed reference $A$. The orthogonal Jacobi change acts only on the center coordinate and center Clifford module. These are the honest fermion/Weyl actions of the forest construction, so their composition has no omitted projective sign. After these constant conjugations, $C_\infty$ acts only on center and label factors and commutes with the entire cluster charge. Thus

$$
A_{{\rm ref},\alpha}
=Q_{{\rm cluster},\alpha}
+\Pi_{\rm cluster}(D_{{\rm center},\alpha}^\oplus-C_{\infty,\alpha}),
\qquad
A_{{\rm ref},\alpha}^2
=H_{\rm cluster}
+(D_{{\rm center},\alpha}^\oplus-C_{\infty,\alpha})^2
\ge H_{\rm cluster}.
\tag{10}
$$

The anticommuting grading in (2)–(3) proves the cancellation of the cross term. The center operator is self-adjoint on its free domain by bounded perturbation. The two nonnegative squares in (10) are thus an operator/form statement, not only a formal differential identity. In particular, no compatibility condition $I_\infty I_\infty^*\xi=\xi$ is needed for the inequality.

## Actual connection and source bookkeeping

Let $K_\alpha^r$ be the complete retained root scalar connection. Let $U_\alpha$ be the complete local refinement correction, in the convention where the corrected shared canonical charge is $D_\alpha-U_\alpha$. Define

$$
\widehat K_\alpha=U_\alpha+GK_\alpha^rG^*,\qquad
\Delta_G=I-G^*G.
\tag{11}
$$

The intrinsic source keeps every local common-band, original-gate, diagonal and normal term. To fix its sign, define $\mathscr E_\alpha=GT_\alpha-(D_\alpha-U_\alpha)G$. Then the exact corrected extraction mismatch is

$$
\boxed{
G(T_\alpha-K_\alpha^r)
-(D_\alpha-\widehat K_\alpha)G
=\mathscr E_\alpha-GK_\alpha^r\Delta_G.
}
\tag{12}
$$

Thus the feedback source is $-GK_\alpha^r\Delta_G$ in this extraction-mismatch convention. If the canonical equation is instead written with the mismatch moved to its right side, its sign reverses. The feedback is never dropped. Any original diagonal assigned to $U_\alpha$ instead of $\mathscr E_\alpha$ is retained on that same side of (12).

The mixed-root part of the new geometric estimate concerns exactly $G_SK_{ST,\alpha}^rG_T^*$, with the two actual root fast extractions already present in $K_{ST,\alpha}^r$. Root scalar factors are counted once. The local $U_\alpha$ is then compared to the first term of (9). Original diagonal terms, if included in $U_\alpha$, have the shared bound $C_{4,\kappa}(\delta_YB^{-3}+B^{-4})$ from the actual diagonal comparison, hence are at most $C_{4,\kappa}\delta^2/B+C_{4,\kappa}B^{-4}$ on this tube. They have zero central reference.

## Actual geometry kernel

There are four extracted color pairs in the $2+2$ case and five in the $2+1+1$ case. Their real fast bosonic dimensions are respectively $64$ and $80$. The internal pair of $A$, and both internal pairs in $2+2$, remain in the interacting coefficient space.

First apply the exact full-background linear fast identification, with its positive half-density and full fermion action. Then the actual transition between two compatible partially refined trees has

$$
(Y',Z')=(Y,Z)+\Delta(Y,Z,t),\qquad
|\Delta|\le C_{4,\kappa}|t|^2/B,\qquad
|D_{Y,Z}\Delta|\le C_{4,\kappa}|t|^2/B^2.
\tag{13}
$$

For $2+2$ the notation $Y$ includes both child tuples. The nonlinear fast transformation has remainder $O_{4,\kappa}(|t|^2/B)$, and the gauge implementer differs from its constant ordering action by $O_{4,\kappa}(|t|/B)$. Only separated cross-color directions are inverted. No persistent-child eigenvalue difference is inverted, and no simultaneous diagonalization of $Y$ is made.

These are the implicit-coordinate estimates used in [the shared child comparison](shared-child-current.md#actual-coefficient-and-source). The absence of a linear retained shift follows from $[\mathfrak n,\mathfrak k]\subset\mathfrak n$, also at a noncommuting persistent child. The bounded coordinate-flow Jacobians in (13) are part of the proof, rather than a formal translated-wavefunction notation.

At central internal tuple zero, the actual fast line is the normalized product over those four or five cross pairs, at their actual terminal center differences. The pair vacuum is even and neutral. Its positive linear-coordinate half-density composes exactly, and every extracted pair occurs once at its least common ancestor. Consequently the central kernel is the identity on the whole cluster module times the scalar reference kernel in (9). It contains no vacuum for an internal persistent pair.

Integrating the original band derivative from zero to $Y$, with fixed Gaussian weights, changes a section and its exact linear identification by $C_{4,\kappa}|Y|/B$. The original scalar column has zero first internal derivative at zero by residual child-gauge invariance. Its internal derivative is $O_{4,\kappa}(|Y|/B^2)$; its center derivative differs from the central one by $O_{4,\kappa}(|Y|^2/B^3)$. The native phase changes are retained in these estimates. At nonzero $Y$ the edge-band projectors factor, but their native phases are not declared equal.

An ancestor section depends on the descendant fast coordinate. Its first parameter derivative costs $C_{4,\kappa}/B$, and a fixed Gaussian moment of that coordinate costs $B^{-1/2}$. This adds the genuine $B^{-3/2}$ amplitude error before the scalar connection's $B^{-1}$ factor. The same order includes the nonlinear gauge-spin, half-density and fast-coordinate errors.

More precisely, on $B\asymp R$, a block of $\widehat K_\alpha$ is an actual kernel

$$
(\widehat K_{ST,\alpha}w)(Y,Z)
=\int H_{ST,\alpha}(Y,Z,t)
\,w_T\bigl((Y,Z)+\Delta_{ST}(Y,Z,t)\bigr)\,dt.
\tag{14}
$$

Its central amplitude integrates to $K_{\infty,ST,\alpha}$. For the finite label cover, or in the square-integrated original scalar-label norm, the difference has a positive majorant $p_R(t)$ with

$$
\begin{gathered}
\int p_R(t)\,dt\le C_{4,\kappa},\qquad
\int p_R(t)|t|^j\,dt\le C_{4,\kappa,j}R^{-j/2},\\
\|H_{ST,\alpha}-H^\infty_{ST,\alpha}\|
\le C_{4,\kappa}
\left(\frac{|Y|}{R^2}+R^{-5/2}\right)p_R(t),\qquad
\|H^\infty_{ST,\alpha}\|\le C_{4,\kappa}R^{-1}p_R(t).
\end{gathered}
\tag{15}
$$

The zero-fast child tuple is used only in the reference. The actual integrand remains a nested conditional product, with the original compact gates. Their omitted Gaussian tails in the central comparison are exponentially small and are absorbed in (15). Every original band derivative on the bounded remaining region is handled directly below. Constants in (13)–(15) are finite suprema of the exact scaled slice derivatives, normalized scalar-frame derivatives and isolated-band derivatives on the fixed enlarged rank-four gap collars. There are at most two active binary vertices and at most five extracted pairs; no unspecified growing-rank or child-spectrum constant occurs.

Using the integral first-order Taylor formula along (13), Gaussian Cauchy–Schwarz and the bounded flow Jacobian gives the localized Sobolev row estimate

$$
\boxed{
\|\chi(\widehat K_\alpha-K_{\infty,\alpha})\chi_+w\|
\le C_{4,\kappa}\delta\|B^{-1}\chi_+w\|
+C_{4,\kappa,\delta}
\left(\|B^{-5/2}\chi_+w\|
+\|B^{-3}\nabla_{Y,Z}(\chi_+w)\|\right).
}
\tag{16}
$$

Here $\chi_+$ is one on a fixed buffer of $\operatorname{supp}\chi$. Equation (16) is initially an exterior estimate. It applies to arbitrary coefficients with the displayed ordinary weighted derivative, not only finite child columns. It does not infer that derivative from a child charge norm without the Yukawa calculation below.

## Localization and fixed inner region

Choose $\chi,\chi_+$ as common scalar functions of the persistent cluster radii and the terminal center geometry, using the constant graded identifications on every active label. On those compatible labels,

$$
[K_{\infty,\alpha},\chi]=0.
\tag{17}
$$

On an actual kernel, the difference of its two cutoff values is at most $C_{4,\kappa,\delta}|t|^2/B^2$ by (13). The original hard gates alone therefore give

$$
\|B^3[\widehat K_\alpha,\chi]\|
\le C_{4,\kappa,\delta}.
\tag{18}
$$

Gaussian moments can improve the exterior power, but are unnecessary here. Equation (18) includes the full mixed-root kernel, not just same-axis multiplication blocks.

For large enough $B$, an output in $\operatorname{supp}\chi$ has input in $\{\chi_+=1\}$ by the same displacement estimate and the fixed buffer. Therefore $\chi\widehat K_\alpha(1-\chi_+)$ has only bounded-radius support. This is the localization-compatible action meant in (1).

There is an especially useful exact inner-radius fact. At each original extraction, $r_{\rm physical}^2=r_{\rm slow}^2+|t|^2$. Each original hard fast gate has bounded total $|t|$, and there are at most two extracted vertices. Hence the input and output slow radii of every kernel in (11) satisfy

$$
|B_{\rm in}^2-B_{\rm out}^2|\le C_{\rm gate},
\tag{19}
$$

where $C_{\rm gate}$ is fixed by those original gate supports; for support $|t|\le2$ at each vertex one may take $C_{\rm gate}=16$. Thus boundedness of the original connection yields

$$
\|\mathbf1_{\{B\le S\}}(\widehat K_\alpha-K_{\infty,\alpha})w\|
\le C_{4,\kappa,\delta,S}\,
\|\mathbf1_{\{B\le C(S+1)\}}w\|.
\tag{20}
$$

No derivative of $w$ appears in (20). In particular one need not seek a strict compact-region raw-gradient estimate to use the source comparison.

## Low-window norm consequence

Suppose the actual coefficient, before the smaller output localization, has the canonical allocation

$$
\|\eta_E\|\le C,\qquad
\mathfrak q_{\rm can}[\eta_E]\le CE,\qquad
\|B^{-s}\eta_E\|\le C_sE^{s/2},
\quad s=1,3/2,2.
\tag{21}
$$

These are the actual fixed-rank all-form and weighted Hardy budgets for the original extraction, with the squared scalar-localization cost retained. They are hypotheses on the true coefficient used in this lemma; an arbitrary forced child vector is not placed in a sharp child spectral interval.

The persistent rank-two Yukawa multipliers have lower bound $-C(|Y_A|+|Y_B|)$ or $-C|Y|$. Apply the genuine canonical scalar form identity to $B^{-2}\eta_E$, keeping its nonnegative quartic term before dropping it. Bounded weight approximation and the charge product rule give

$$
\|B^{-2}\nabla_{Y,Z}\eta_E\|
\le C\left(\mathfrak q_{\rm can}[\eta_E]^{1/2}
+\|B^{-3/2}\eta_E\|+\|B^{-3}\eta_E\|\right)
\le C\sqrt E.
\tag{22}
$$

The same holds after the buffered scalar cutoff, with an additional $C_{\kappa,\delta}\|B^{-3}\eta_E\|$. This is an ordinary derivative estimate derived from the full interacting Hamiltonian. No fast Clifford is commuted through a squeeze or through a child charge.

For output $B>S$, equations (16), (19) and (22) cost at most

$$
C_{4,\kappa}\delta\sqrt E+
C_{4,\kappa,\delta}(S^{-3/2}+S^{-1})\sqrt E.
\tag{23}
$$

For output $B\le S$, equation (20) and $\|\mathbf1_{\{B\le C(S+1)\}}\eta_E\| \le C_SE^{3/4}$ give the last term of (1). The bounded-radius buffer failure has the same bound. This proves (1). Also (18), (21) give $\|[\widehat K_\alpha,\chi]\eta_E\|\le C_{4,\kappa,\delta}E$.

The same argument applies separately to the root-only compressed connection and its own reference, and to the local refinement connection. Their sum is used in (1). Keeping the sum is essential when (10) is subsequently used.

## Actual discard and compatibility

If a nonpersistent child is comparable to the total radius, the original weighted normal and fast-tail estimates give, with fixed collar parameters,

$$
\|B^{-1}\Delta_G\eta_E\|
\le C_{4,\kappa}S^{-3/2}\sqrt E
+C_{4,\kappa}E
+C_{4,\kappa,S}E^{3/4},
\tag{24}
$$

with a possible $S^{-2}\sqrt E$ tail term absorbed in the displayed bound for $S\ge1$. The proof is the same original-gate split as [the rank-three comparable-child estimate](first-cut-child-squeeze-commutator.md#comparable-child-and-actual-refinement): the child gap is at least $c_\kappa B$ outside $S$, and the actual original fast gate shell is kept separately. Thus the feedback in (12) is $o(\sqrt E)$ because the original root connection has its two-sided inverse-radius bound. Formula (24) concerns the actual $\Delta_G$, not an ideal orthogonal oscillator complement.

Let $F_{\rm sh}=GF_r$ and $\mathsf G=F_{\rm sh}F_{\rm sh}^*$. The exact same-input compatibility identity is

$$
(I-I_\infty I_\infty^*)F_{\rm sh}u
=F_{\rm sh}(I-F_{\rm sh}^*F_{\rm sh})u
+(\mathsf G-I_\infty I_\infty^*)F_{\rm sh}u.
\tag{25}
$$

If the shared collar or a terminal-partition block is selected, the omitted core and other-partition blocks in the right side remain present. Scalar isometry (8) does not set (25) to zero. The kernel proof (13)–(16) supplies the needed actual different-root comparison without making that replacement. The positivity (10) holds on the whole label space and therefore does not require a separate inversion of this Gram defect.

The exact source identity (12), estimate (24), and connection norm comparison (1) can be inserted together into a localized charge equation. The original intrinsic source $\mathscr E_\alpha$ must still be estimated at its proved norm-source order. This note does not infer such an estimate from a bound on its paired current.

## Squeeze interface for retained curvature

Let $S_G^*$ be the actual synthesis in which one extracted nonpersistent-child fast vacuum is replaced by its dilation squeeze. It includes precisely that child's original scalar factors, band gate and fast gate, and leaves the entire persistent cluster factor untouched. At the central internal tuple, its common cross-pair product is denoted $S^\infty$, while the vacuum synthesis is $J^\infty$. For every frozen physical Clifford coefficient $\Theta$,

$$
\boxed{(J^\infty)^*\Theta S^\infty=0.}
\tag{26}
$$

For a cluster or center Clifford this is the zero bosonic squeeze mean in the extracted modes. For an off-block Clifford it is fast fermion parity. The statement does not assert that the actual fast Clifford commutes with the squeeze. If the extracted child has two cross pairs, its squeeze is the sum of their Euler squeezes; each summand has zero overlap separately.

Replacing one Gaussian factor by this fixed quadratic Gaussian polynomial changes only the finite moments in (15). Therefore the mixed-root row, with all original root factors already in $K_\alpha^r$, obeys

$$
\boxed{
\|\chi G K_\alpha^r S_G^*\chi_+w\|
\le C_{4,\kappa}\delta\|B^{-1}\chi_+w\|
+C_{4,\kappa,\delta}
\left(\|B^{-5/2}\chi_+w\|
+\|B^{-3}\nabla_{Y,Z}(\chi_+w)\|\right).
}
\tag{27}
$$

Its central reference is zero by (26). The same fixed-inner-region argument proves the bound (1) for this row on a coefficient satisfying (21). Its adjoint is used in the same paired form, retaining every graded sign. The retained-to-squeeze overlap without $K_\alpha^r$ has the corresponding powers improved by one.

The persistent physical child squeeze is even. It commutes with the center reference including $\Pi_{\rm cluster}$ and, in $2+2$, with the simultaneous graded exchange when the two identical child corrections are summed. Its original gated kernel preserves the finite radius weights and the weighted derivative estimate (22), as in the rank-three calculation. Consequently (1) also gives the expected two-limit paired commutator bound with that persistent squeeze.

Equations (26)–(27) control the root-connection/squeeze interface needed when refining the original retained curvature. They do not by themselves identify the original retained curvature with the persistent-cluster curvature: that assertion additionally uses the exact child physical-current identity, its local connection contribution, the intrinsic source, and the actual discard feedback (12). Those terms must be assembled with one consistent sign convention. The present result supplies an actual norm-source reference and the required mixed-root normal-leg estimate, while leaving that final current assembly explicit.

## Two-stage auxiliary suffix

The mixed-root estimate also covers a fully opened rank-three coarse child, or both opened rank-two children, using at most two auxiliary fixed-floor stages. Assume every child opened by this suffix has radius at least $\kappa B$ on the buffered region, and every selected directional gap has its original fixed fraction of that child radius. Write $G=G_q\cdots G_1$, $q\le2$, with identity padding on inactive branches. Replace one stage by its actual squeeze synthesis:

$$
S^{(\ell)*}
=G_1^*\cdots G_{\ell-1}^*S_\ell^*G_{\ell+1}^*\cdots G_q^*,
\qquad 1\le\ell\le q.
\tag{28}
$$

All untouched maps in (28) remain the actual contractions. At the central commuting intercluster background, the pairs squeezed at stage $\ell$ are exactly those assigned to that stage's least common ancestor. The common vacuum still contains each extracted pair once. Their Euler squeeze has zero mean against that vacuum, so (26) applies to each $S^{(\ell)*}$ with the full graded physical Clifford coefficient. At most all six color pairs are extracted, giving $96$ real fast bosonic coordinates and at most three total vertices including the root.

The actual nested dependence, linear full-background identification and nonlinear flow are the same finite compositions used in (13)–(16). A degree-two squeeze at one vertex retains a fixed Gaussian-polynomial majorant after composition; replacing ancestor backgrounds by their central values is an error of order $B^{-3/2}$, and is paid before using the zero leading overlap. Consequently (27), and its low-window consequence (1), hold for every row $G K_\alpha^r S^{(\ell)*}$, with constants depending on the fixed buffered suffix geometry. Summing the at most two stages preserves the estimate. For the exact inner-radius bound (19), one may now use $C_{\rm gate}=24$ when every original gate has $|t|\le2$.

The complete refined connection still uses the finite recurrence: each local connection is compressed by every later actual stage, and the inherited root connection is $G K_\alpha^rG^*$. Its center reference uses the identical recurrence with the original center scalar columns. Its feedback is the telescoped version of (12), with the actual suffix defect $I-G^*G$. The radius condition here does not authorize replacement of an original fixed-floor suffix by an ancestor moving-floor stopping rule. At a fixed auxiliary floor, any residual core on $r_{\rm child}\ge\kappa B$ has bounded total radius and is paid by the compact estimate in (20).

This extension supplies the mixed-root squeeze interface on a specified compatible $2+1+1$ or fully broken suffix. It does not construct a coherent global partition between those suffix patterns or among different persistent pairs.

## Deep rank-three cluster

The same norm-source theorem holds for the entire interacting rank-three child in a deep $3+1$ channel, with no auxiliary refinement. Let $A$ be the persistent triple, $Y\in\mathfrak{su}(3)^9$ its full physical tuple, and $c\in\mathbb R^9$ its canonical relative center. Then

$$
B=(1+|Y|^2+|c|^2)^{1/2},\qquad
\mathcal H_{\rm cluster}=\mathcal H_3,
\qquad
D^{31}_\alpha=Q_{3,\alpha}+\Pi_3D_{c,\alpha},
\qquad (D^{31}_\alpha)^2=H_3-\tfrac12\Delta_c.
\tag{29}
$$

Choose the smaller tube $|Y|\le\delta B$, an enlarged tube $|Y|\le2\delta B$, and $\delta\le1/4096$, with the analogous original-band restriction in (7). Set $G=I$. On a sufficiently large shell, the persistent triple's axial spectral interval has width at most $2|Y|$, whereas every original active rank-four root cut has gap at least $\alpha_*r$ with $\alpha_*=1/128$. Therefore no active root cut can split that triple. The only active cut is $A|\{4\}$, up to its original order, axis and scalar labels.

This comparison uses three extracted cross pairs, hence $48$ real fast bosonic coordinates. At $Y=0$ their vacuum product is the central $3\times1$ line. It is tensored with the entire physical $\mathcal H_3$; none of the three internal pairs in $A$ is inserted as a Gaussian. The exact full-background slice identification inverts only the separated $3\times1$ cross directions. It gives the same retained-coordinate displacement (13), including the full noncommuting $Y$ displacement, with a fixed rank-four constant.

The original common-band derivative integrated from zero to $Y$ is $C_4|Y|/B$ in each fixed Gaussian norm. Residual $SU(3)$ invariance makes the scalar frame's first internal derivative zero at the collapsed child, since the adjoint representation has no invariant linear functional. Its scalar derivative errors are consequently the same $C_4|Y|/B^2$ and $C_4|Y|^2/B^3$ used in (15). The common-band energy estimate depends on $\|[Y,Y]\|^2\le C|Y|^4$, so (7) and the band plateau require no rank-two curvature refinement. These facts prove (16) with $Y$ now the full rank-three tuple.

The ordinary weighted derivative is also unchanged: the physical rank-three Yukawa multiplier obeys $Y_{\rm ferm}\ge-C_3|Y|$, and its quartic term is nonnegative. Applying the exact scalar form identity to $B^{-2}\eta_E$ proves (22) on $\mathcal H_3$. Thus (1) holds with a fixed absolute $\kappa$ and $\widehat K_\alpha=K_\alpha^r$. Original diagonal and normal source terms remain in their actual root source; they are not identified with the scalar connection.

The source estimate includes all original root input rows. To make that point explicit, synthesize an output in the smaller deep tube using its original hard gate. The physical tuple differs from its two-block slow tuple by a uniformly bounded fast coordinate. In every other candidate axis, the triple spectral interval therefore widens by at most $C_{\rm gate}$, by the finite-dimensional Hermitian eigenvalue perturbation bound. For sufficiently large $B$, this is still shorter than every permitted active root gap. An incompatible root scalar factor and its derivative are both zero, with a strict support margin. If $P_{\rm inc}$ selects those incompatible root labels and $P_0$ the actual root core, then on this local labeled cover

$$
\mathbf1_{\{B>R_*\}}\chi K_\alpha^r(P_{\rm inc}+P_0)=0.
\tag{30}
$$

For the core term one can also use its original compact physical radial support directly. On $B\le R_*$ every remaining row is bounded, and the exact hard-gated radius relation (19) bounds it by $C_{R_*}E^{3/4}$. For a core input this is the original physical compact-cutoff estimate on $u$; no free-center Hamiltonian is assigned to that core. The same argument excludes root cuts splitting either persistent pair in deep $2+2$, or the persistent pair in the $2+1+1$ output collar. Hence the localized action in (1) can be applied to the actual complete root input, rather than to an input whose incompatible root rows were assumed absent. Coupling to a different terminal refinement selected by an additional global partition is a separate assembly question; (30) does not discard such a connection.

After the honest constant child and Weyl identifications, the deep $3+1$ center reference is again $K_{\infty,\alpha}=\Pi_3C_{\infty,\alpha}$. Its reference charge therefore has

$$
A_{{\rm ref},\alpha}^{31}
=Q_{3,\alpha}+\Pi_3(D_{c,\alpha}^\oplus-C_{\infty,\alpha}),
\qquad
(A_{{\rm ref},\alpha}^{31})^2
=H_3+(D_{c,\alpha}^\oplus-C_{\infty,\alpha})^2\ge H_3.
\tag{31}
$$

This holds on the entire child Hilbert space. It needs neither a flat center connection nor a common square for different choices of $\alpha$.

## Additional normalized child selector

A fixed smooth real unit selector $V$ deciding which rank-two child to open in a $2+2$ row can be included, with its exact scalar connection $C_V=[T,V]V^*+V[T,V]^*$ retained. Assume the selector is constant near either endpoint of the ratio $r_1/(r_1^2+r_2^2)^{1/2}$ and is used away from $r_1=r_2=0$. On a persistent-pair collar, choosing $\delta$ below its plateau ratio times $\kappa$ makes $dV=0$ at every relevant gated kernel endpoint for sufficiently large $B$. Its contribution $GC_VG^*$ is then exactly zero there.

On the selector transition, suppose at least one child has radius $a_0B$. Both then have radius at least $c a_0B$, and both are refined with their original maps. In their rank-two slices $r_i^2=|c_i|^2+|t_i|^2$, which gives the actual second-jet bounds

$$
V-V_\infty=O_{a_0}(|t|^2/B^2),\qquad
\partial_Z(V-V_\infty)=O_{a_0}(|t|^2/B^3),\qquad
\partial_tV=O_{a_0}(|t|/B^2).
\tag{32}
$$

In particular the leading fast-Clifford derivative symbol is zero; no commutation with a fast Clifford is used. The true central reference for this compressed term is $K_{V,\infty}=G_\infty C_{V,\infty}G_\infty^*$, including every original refinement scalar factor. The fully opened regular kernel comparison then gives

$$
\|(GC_VG^*-K_{V,\infty})\xi_R\|
\le C_{4,a_0}\left(R^{-5/2}\|\xi_R\|
+R^{-3}\|\nabla_{\rm Cartan}\xi_R\|\right).
\tag{33}
$$

The original bands, gates, spin action and half-density remain in (33). The local refinement connection is a separate exact term: the full recurrence is $C_G+GC_VG^*$ together with every inherited term. This verifies the selector interface on its stated compatible regions without constructing the global selector partition.

All limits above keep rank four, $\kappa$, the original floors and the original profiles fixed. After $E\downarrow0$, take $S\to\infty$, then $\delta\downarrow0$. No uniform $\kappa\downarrow0$ estimate or global cover over different persistent-cluster choices has been proved here.
