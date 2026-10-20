# SU(4) energy-adapted spectator defect

Date: 2026-10-20. Batch: 061. Status: an exact removal of the scalar cutoff defect from the fast source coordinate, followed by an invertible return block for the genuine exterior fast columns. The proof uses the existing rank-four reference and its one-weight physical fast compression. It retains the complete deep products and every cross Gram. It does not supply the remaining active radiation-free source division. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Reference and scope

Keep the actual reference and source row of [coisometric return reduction](su4-coisometric-return-reduction.md):

$$
K=H_4+\mathcal J\mathcal J^*,\qquad
G^\pm(z)=(K-z)^{-1},\qquad
\mathcal M^\pm=1-\mathcal J^*G^\pm\mathcal J.
\tag{1}
$$

Use its established continuous boundary family
$G^\pm:\mathcal Y_t\to\mathcal D_{-t}$ on a fixed real energy neighborhood. Here $\mathcal D_a$ is the physical charge-form graph with spatial weight $a$, and $\mathcal Y_a=(\mathcal D_{-a})^*$. This note fixes

$$
\frac12<t<1
\tag{2}
$$

before choosing a new exterior radius. In particular $t=3/4$ is allowed. The complete $31$ product, its lifted $W_3$ column, the deep $22$ product with its two genuine leaves, and the finite parent border remain in the active row. Only the comparable-scale $22\leftrightarrow211$ neck is changed here.

## Exact scalar completion

Let $J_0$ be the actual normalized SU(2) scalar embedding on the exterior child base. It includes the exact density, equivariant phase, and normalized compact fast cutoff. Its construction and physical charge-domain preservation are given around equation (8) of [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md). In particular it is defined geometrically, including where a later scalar chart cutoff vanishes; it is never defined by dividing a cut embedding by that cutoff.

On one padded neck use the common fast profile and a common-center scalar multiplier $0\le m\le1$:

$$
P=J_0J_0^*,\qquad Q=1-P,\qquad
U=J_0m,\qquad d=(1-m^2)^{1/2}.
\tag{3}
$$

The old coarse source is the entire spectator Hilbert space. Its contraction defect is exactly

$$
D_U=(1-UU^*)^{1/2}=Q+J_0dJ_0^*.
\tag{4}
$$

Thus $AD_U$ is not an energy-small column merely because $U$ is a Gaussian embedding. Where $1-m^2$ is bounded below, its vacuum component has order zero even on low-energy vacuum packets.

The coisometric replacement of a coarse column $A$ is $A\mapsto[AU,AD_U]$. Split the second source by the unitary identification
$J_0\oplus\iota_Q:\mathscr F\oplus Q\mathscr C\to\mathscr C$, where $\iota_Q$ is inclusion. This gives

$$
[AU,AD_U]\ \simeq\
[AJ_0m,\ AJ_0d,\ A\iota_Q].
\tag{5}
$$

The scalar matrix

$$
\begin{pmatrix}m&d\\ d&-m\end{pmatrix}
\tag{6}
$$

is unitary on the first two fine copies. Right multiplication therefore changes (5) exactly to

$$
\boxed{[AJ_0,\ 0,\ A\iota_Q].}
\tag{7}
$$

The zero column is an identity-return coordinate. The remaining defect is the genuine fast complement, with its ordinary Hilbert norm on $Q\mathscr C$. No inverse Gram occurs.

The padded scalar cutoff bounds give
$|\nabla(m^2)|^2\le C R^{-2}m^2$ and
$|\nabla(m^2)|^2\le C R^{-2}(1-m^2)$
on a neck annulus. Consequently $m,d$ have weak first derivatives $O(R^{-1})$, including at their endpoints, and (6) preserves the first charge graph. The finite frame rotations and the source subdivision are the same bounded operations as in the preceding coisometric note.

The choice of common profile matters. If an original cutoff varies along the fast fiber, it need not factor as (3) through this $J_0$. Choose the padded normalized comparison profile first and retain the profile difference in the established mismatch column. The source completion itself is exact for any chosen contraction and does not change $AA^*$. This does not erase an original physical cutoff.

After (7), match the fine copies using their actual incidence weights. Their squared sum is one, and the existing smooth orthogonal rotation produces one coherent fine column and the controlled mismatch columns. Different positive leaves still count separately. All genuine fast columns $A\iota_Q$ are retained until the return reduction below.

## Alignment with the physical fast complement

Write $C$ for the finite row of genuine fast neck columns after this completion and source subdivision. Let $J_{\mathrm f}$ denote the actual fine $211$ physical embedding on a padded neck, retaining the complete SU(2) child, and set $P_{\mathrm f}=J_{\mathrm f}J_{\mathrm f}^*$ there. Thus $1-P_{\mathrm f}$ is the full fast complement. The positive point bra belongs to the source column $A$; it is not included in $P_{\mathrm f}$.

The arbitrary-form-vector comparison behind equation (11) of [inherited penalty comparison](su4-inherited-penalty-comparison.md), with the same scalar cutoff placement, gives

$$
Q A^*J_{\mathrm f}:
\mathcal V_{\mathrm f}\longrightarrow\mathscr C,
\qquad
\|Q A^*J_{\mathrm f}f\|
\le C R^{-3/2}\|f\|_{\mathcal V_{\mathrm f}}.
\tag{8}
$$

Indeed the principal term of $A^*J_{\mathrm f}$ is the normalized child section $J_0$ composed with the positive leaf bra and the scalar incidence multiplier, and $QJ_0=0$. The leaf bra is bounded on the full retained graph and has the already established spatial moments. The coordinate shift, density, phase, and profile differences are precisely the retained mismatch. The estimate is on that full retained graph, not on arbitrary unfiltered Hilbert inputs.

Decomposing a physical vector by $P_{\mathrm f}$ and its full fast complement therefore gives, on each padded annulus,

$$
\|C^*u\|
\le C\|(1-P_{\mathrm f})u\|
+C R^{-3/2}\|u\|_{\mathcal V}.
\tag{9}
$$

The first term includes the fixed local cutoff appropriate to that column. Finitely many padded patches and their dyadic refinements have bounded overlap. Equation (9) identifies the completed column with the physical fast sector up to the already controlled leakage; it does not identify the coarse and fine projections exactly.

## Filtered fast estimate

Choose a real $F\in C_c^\infty$ equal to one on a neighborhood of the fixed energy window. The actual arbitrary-vector estimate (2) of [resolvent current compression](su4-resolvent-current-compression.md) gives one Hilbert weight for the physical full fast complement of $(H_4+1)^{-1}$. It applies to $F(K)$ because

$$
F(K)=(H_4+1)^{-1}(H_4+1)F(K),
\qquad
(H_4+1)F(K)=(K+1)F(K)-(K-H_4)F(K).
\tag{10}
$$

The right factor is bounded. Its weighted versions follow from the already established rank-four spatial spectral calculus and the actual bounded weighted penalty kernels; see equations (36)--(38) of [reference filtered domain](su4-reference-filtered-domain.md).

For completeness, the weighted form of the physical fast estimate follows by repeating its localized complementary test with the extra factor $R^{2a}$. Differentiating that weight adds a scalar charge commutator $O_a(R^{-1})$ and is absorbed on the exterior. The fixed inner part stays bounded. Thus every fixed finite weight interval has the same one-weight fast estimate, together with its half-weight complementary-form estimate. No new all-rank moment assertion is used here.

Combine this estimate with (9), the weighted extraction bound, and bounded-overlap dyadic summation. For every fixed finite $a$,

$$
C^*F(K):L_a^2\longrightarrow X_{a+1}.
\tag{11}
$$

Here $X_a$ is the weighted Hilbert sum of the genuine fast source coordinates. The leakage term in (9) has the stronger gain $3/2$. Taking the actual weighted adjoint gives

$$
F(K)C:X_a\longrightarrow L_{a+1}^2.
\tag{12}
$$

Use a smooth source partition $\kappa_R^2+\eta_R^2=1$, with $\eta_R$ supported beyond radius $R$, and put $C_R=C\eta_R$. Equations (11)--(12) imply

$$
\boxed{
\|C_R^*F(K)\|_{L_{-t}^2\to X_0}
+\|F(K)C_R\|_{X_0\to L_t^2}
\le C R^{-(1-t)}.}
\tag{13}
$$

There is also the off-energy estimate

$$
\boxed{\|C_R^*(K+1)^{-1}C_R\|\le C R^{-1}.}
\tag{14}
$$

To see this, use (9) on each endpoint. The genuine physical fast compression of $(K+1)^{-1}$ has the same one-weight bound as in (10), with $F(K)$ replaced by $(K+1)^{-1}$. The leakage maps into the physical form dual with gain $3/2$, and $(K+1)^{-1}:\mathcal Y_0\to\mathcal D_0$ is bounded. These cross terms have the smaller norm $O(R^{-3/2})$. Equivalently, (14) bounds the square of $(K+1)^{-1/2}C_R$; no square root of the fast projection is being estimated.

## Massive full fast return

Write

$$
G^\pm(z)=F(K)G^\pm(z)F(K)+r_z(K),
\qquad
r_z(\lambda)=\frac{1-F(\lambda)^2}{\lambda-z}.
\tag{15}
$$

Because $F=1$ near the energy window,
$(\lambda+1)r_z(\lambda)$ is uniformly bounded and continuous up to both boundaries. Equations (13), (14), and the reference LAP therefore give

$$
\boxed{
\|C_R^*G^\pm(z)C_R\|
\le C\bigl(R^{-1}+R^{-(2-2t)}\bigr).}
\tag{16}
$$

This is an estimate on the entire finite source row. It includes cross terms between different fast columns; they are not discarded as orthogonal.

The far mismatch row $E_R$ from the preceding coisometric construction can be eliminated at the same time. Its gain $3/2$ gives a stronger version of (13) and a stronger positive-resolvent estimate than (14). Set

$$
D_R=[C_R,E_R].
\tag{17}
$$

Positivity and Cauchy--Schwarz for the $(K+1)^{-1}$ sandwich control the mixed off-energy entries. The near-energy entries are controlled directly by the norm of $F(K)D_R$. Hence (16) holds for $D_R$ as well. For a sufficiently large fixed $R$,

$$
B_R^\pm(z)=1-D_R^*G^\pm(z)D_R,\qquad
\|(B_R^\pm)^{-1}\|\le2.
\tag{18}
$$

The inverse acts on the ordinary Hilbert source. At $t=3/4$ the slowest displayed rate is $R^{-1/2}$. This proves a massive return block for the actual genuine fast columns without assigning them an unfiltered spatial gain.

## Exact remaining row

The source operations and the squared radial subdivision give an exact row

$$
\widetilde{\mathcal J}=[A,D_R],\qquad
K=H_4+AA^*+D_RD_R^*.
\tag{19}
$$

The row $A$ includes the coherent fine columns, all compact-region fast and mismatch columns, the full deep $31$ and $22$ products, the persistent lifted $W_3$ columns, and the finite parent border. The latter deep columns have not been replaced by inner asymptotic models.

Schur elimination of (18), with all cross Gram entries present, gives

$$
\mathcal M_{\mathrm{active}}^\pm
=1-A^*G_A^\pm A,
\qquad
G_A^\pm
=G^\pm+G^\pm D_R(B_R^\pm)^{-1}D_R^*G^\pm.
\tag{20}
$$

For nonreal $z$, this is the ordinary resolvent identity for

$$
K_A=K-D_RD_R^*=H_4+AA^*.
\tag{21}
$$

The positive bounded potential gives the same physical form domain. Equations (13)--(15), together with off-energy spatial form calculus, show
$G^\pm D_R:X_0\to\mathcal D_{-t}$
and
$D_R^*G^\pm:\mathcal Y_t\to X_0$.
They are continuous to the boundary, so (20) gives the continuous weighted LAP for $K_A$ at this fixed $t$.

Reflection is exact:
$(B_R^+)^*=B_R^-$ and $(G_A^+)^*=G_A^-$.
The usual resolvent algebra also gives

$$
\operatorname{Im}G_A^+
=\mathcal F_+^*(\operatorname{Im}G^+)\mathcal F_+,
\qquad
\mathcal F_+=1+D_R(B_R^+)^{-1}D_R^*G^+.
\tag{22}
$$

These are full operator identities, not a diagonal approximation of the return Gram.

## Stronger complete-product estimate

There is a useful stronger estimate on the isolated $22$ spectator model. Let
$k=e+H_2+T_y$, with the actual positive leaf $e$ fixed, and use the genuine child $Q$ from (3). For a comparable-neck cutoff $\eta$ and a compact smooth spectral factor $f$,

$$
\eta Qf(k):L_a^2\longrightarrow L_{a+3/2}^2
\tag{23}
$$

with one weight in the complementary form norm. To prove this on the fixed child exterior, use the exact block identity

$$
Q(H_{2,\mathrm e}-\lambda)^{-1}
=R_Q(\lambda)Q
-R_Q(\lambda)M P(H_{2,\mathrm e}-\lambda)^{-1}.
\tag{24}
$$

Choose the exterior so the complementary gap is above the support of $f$. Almost-analytic integration kills the first term. The second term uses the actual $3/2$ Hilbert gain of $R_Q(\lambda)M$ in [SU(2) zero resolvent](su2-zero-resolvent.md), equation (10). A bounded spectator spectral cutoff, equal to one on the total spectral support, keeps $\lambda=z-e-T_y$ in a fixed bounded set. The weighted resolvent growth in $\operatorname{Im}z$ is absorbed by the order of the almost-analytic extension.

The full-versus-exterior interface terms have arbitrary spatial decay for smooth spectral factors; retain them explicitly. A positive finite point penalty contributes finite Schwartz kernels and does not change (23). Inner radial gain becomes total radial gain here because $\eta$ is supported on the comparable neck.

Thus the square of this filtered defect has gain three. For the corresponding actual filtered neck column $E$, with its physical cutoff placement retained,

$$
EE^*:\mathcal D_a\longrightarrow\mathcal Y_{a+3}.
\tag{25}
$$

This uses the two Hilbert gains, not a three-weight complementary-form estimate. It does not justify deleting the unfiltered column or its scalar vacuum defect. Equations (7) and (18) handle those points separately.

## Remaining active problem

The scalar cutoff obstruction is removed exactly, and the entire far genuine-fast return block is invertible with its cross Gram included. The actual active return in (20) still requires its coherent threshold comparison and optical kernel argument.

In particular, removing $C_RC_R^*$ does not give that physical potential a three-weight gain. Its influence on a dressed low-energy equation must be computed through the complementary inverse. Equation (25) is a filtered statement; it cannot replace that computation for an arbitrary active source. Consequently this note does not transfer the older radiation-free source class through $\mathcal F_+$ merely from the reference LAP, and it does not claim the full SU(4) inherited-threshold resolvent theorem.
