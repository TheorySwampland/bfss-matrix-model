# Rank-four curvature compression at zero energy

The batch-84 [fixed-rank induction](fixed-rank-curvature-induction.md) extends the whole-window estimate to every fixed $N$ and gives a positive point gap near zero at every fixed rank. Its [coherent cover](fixed-rank-coherent-cover.md), [whole-product source](cluster-logarithmic-source.md), [common-cluster comparison](fixed-partition-cluster-connection.md), and [finite current recurrence](finite-coherent-forest-current.md) retain the original maps and mixed patterns. These later conclusions remain pending independent review; no quantitative growing-rank modulus or gap bound is proved.

## Result

The original physical rank-four curvature has a strict charge-scale compression estimate on its whole low-energy spectral interval. The proof includes the continuous spectrum, every proper-child zero mode, both fermion parities and every physical rotation type. It uses no parent point-state premise.

For the prescribed physical operator and signed quadratic charge multiplier, put

$$
P_4^+(E)=\mathbf1_{(0,E]}(H_4),\qquad
P_4(E)=\mathbf1_{[0,E]}(H_4),\qquad
\omega_4(E)=\max_{1\le\alpha\le16}
\|P_4(E)M_{4,\alpha}P_4(E)\|.
\tag{1}
$$

Then

$$
\boxed{\omega_4(E)=o(\sqrt E),\qquad E\downarrow0.}
\tag{2}
$$

This is a batch-83 derivation, pending independent review. The geometric parameters are fixed before the low-energy limit and then chosen in the order specified below. No power law or rank-uniform constant is claimed. In particular, (2) does not settle the increasing-rank finite-mass point-spectrum problem.

The new ingredients are the [strong logarithmic source partition](logarithmic-child-source-partition.md), [actual cluster connection](rank-four-cluster-connection.md), [coherent rank-four cover](rank-four-coherent-cover.md) and [deep-cluster spectral transfer](deep-cluster-curvature-transfer.md). This note supplies their complete retained-current assembly.

## Original retained form and actual cover

Fix an admissible original root floor and write $P_E=P_4^+(E)$ and $q=\sqrt E$. The complete original one-refinement current, including the root core and bounded correction current, gives

$$
P_EM_{4,\alpha}P_E
=P_EF^*M_{0,\alpha}FP_E+O_{\mathcal B}(E^{3/4}).
\tag{3}
$$

Here $F$ is the grouped actual first-cut map and $M_0$ is its complete graded child curvature. Equation (3) is the fixed-rank conclusion of [normal threshold error](normal-curvature-threshold-error.md#higher-rank-remainder), with redundant decoration removed as in [paired first-cut contraction](paired-first-cut-curvature.md). Its complete corrected equation is

$$
(T_{0,\alpha}-K_{0,\alpha})F-FQ_{4,\alpha}=e_{0,\alpha},
\qquad \|e_{0,\alpha}P_E\|\le CE^{3/4}.
\tag{4}
$$

Use the actual stagewise version of the coherent cover. The coarse logarithmic cosine and sine are denoted $\theta_0,\zeta_0$, with width $\delta_0$, length $L_0$ and inner ratio $a_0=\delta_0e^{-L_0}$. On a $3+1$ label the internal radius is $|Y_3|$; on a $2+2$ label it is $(|Y_A|^2+|Y_B|^2)^{1/2}$. Their exact scalar identity gives

$$
F^*M_0F
=(\theta_0F)^*M_0(\theta_0F)
+(\zeta_0F)^*M_0(\zeta_0F).
\tag{5}
$$

The combined $2+2$ logarithmic cutoff satisfies the same strong source estimate by the full-product-kernel argument in [deep transfer, equation (4a)](deep-cluster-curvature-transfer.md#actual-coefficient-and-deep-localization). This avoids replacing it by a different product cutoff.

The deep term in (5) obeys

$$
\limsup_{E\downarrow0}q^{-1}
\|P_E(\theta_0F)^*M_0(\theta_0F)P_E\|
\le C\left(\delta_0+L_0^{-1}+(\delta_0+L_0^{-1})^2\right).
\tag{6}
$$

The whole rank-three child and both rank-two children are retained in this estimate. It is the continuous rank-three theorem, not its point-gap corollary, that enters the $3+1$ part.

On the complementary coefficient, the coherent cover opens the rank-three child in a $3+1$ row. In a $2+2$ row it first applies the real unit selector $V$ and opens the selected rank-two child. The selected radius is at least $a_0B/2$. Keep its exact connection

$$
C_{V,\alpha}=[T_{0,\alpha},V]V^*+
V[T_{0,\alpha},V]^*,\qquad
\bar K_{0,\alpha}=C_{V,\alpha}+VK_{0,\alpha}V^*,
\qquad F_0=V\zeta_0F.
\tag{7}
$$

Take $V=I$ on the other root types. Since $(T_0^\oplus-C_V)V=VT_0$, its ordinary derivative creates no discarded source. The coarse cutoff commutator with the actual root connection is an order-$B^{-3}$ row by the common scalar second jet. Thus

$$
(T_0^\oplus-\bar K_0)F_0-F_0Q_4=\bar e_0,
\qquad
\|\bar e_0P_E\|\le \frac C{L_0}q+o_E(q).
\tag{8}
$$

All constants in an $o_E(q)$ term keep the stated geometry fixed. The coefficient $C$ in front of $L_0^{-1}$ is independent of the coarse width and length.

Let $G_0$ be the genuine first auxiliary extraction, using the original fixed-floor child map. Its output has one candidate rank-two child. Apply the common logarithmic cosine/sine column $V_1=(\theta_1,\zeta_1)$ to that child, using its full radius divided by the total radius, with $a_1=\delta_1e^{-L_1}$. Choose $\delta_1$ after $a_0$, as in the coherent cover. On the sine branch open that child by its original rank-two map; on the cosine branch use the identity. Denote this last direct-sum map by $G_1$ and put

$$
H_0=V_1G_0,\qquad G=G_1H_0.
\tag{9}
$$

Every opened child radius is at least a fixed positive multiple of $B$. On a persistent $2+1+1$ branch, all three terminal center gaps are at least a fixed multiple of $a_0B$. On a fully broken branch, all pair gaps are at least a fixed multiple of $a_1B$. Actual child cores remain in these maps; the opening inequalities put their support in a fixed total-radius ball.

The scalar columns in (5), (7) and (9) are exact isometries on their actual stage spaces. Their common terminal restrictions agree through the physical second jet, with the corresponding extraction commutators retained in the source estimates. No equality $G_0\zeta_0=\zeta_0^{\rm terminal}G_0$ is asserted, and no unrefined $3+1$ space is identified with a $2+2$ space.

## Weighted first graph and actual discard

Every actual intermediate coefficient $\eta_j$ has, at fixed cover parameters,

$$
\|\eta_j\|\le C,\qquad
\mathfrak q_j[\eta_j]\le C_{\rm par}E,\qquad
\|B^{-s}\eta_j\|\le C_{{\rm par},s}E^{s/2},
\quad s=1,3/2,2.
\tag{10}
$$

The summed canonical allocation follows from the exact first-graph product rule, the original all-form extraction estimate and the scalar IMS identity. The selector can enlarge its constant by a factor depending on $a_0$. This is why the second logarithmic length is chosen afterward. Multiplication weights pass through the actual hard-gated maps with their proved bounded endpoint-radius comparison; the scalar isometries preserve them exactly.

There is enough weighted first graph to use the intrinsic extraction row. At the original root, (4), the weighted bound on $FQ_4P_E$, and the order-$B^{-1}$ connection give $\|B^{-3/2}T_0FP_E\|=O(E^{3/4})$. For each later stage the same product rule and the positive canonical sum of squares give

$$
\|B^{-3/2}Q_{{\rm open},\beta}\eta_j\|
+\|B^{-3/2}\eta_j\|
\le C_{\rm par}E^{3/4}.
\tag{11}
$$

To see the induction without a higher-graph assumption, apply the canonical form identity to $B^{-3/2}\eta_j$. Its scalar derivative is bounded by $CB^{-5/2}$. On a logarithmic transition, each fixed derivative coefficient is bounded by $C_{\rm par}B^{-1}$, so its weighted source is a higher inverse-radius mass term. The selector has the same pointwise bound. The actual corrected extraction recurrence is

$$
\begin{aligned}
K_{j+1}&=K_{{\rm loc},j}+G_jK_jG_j^*,\\
e_{j+1}&=G_je_j+r_jF_j+G_jK_j\Delta_jF_j,\\
r_j&=(T_{j+1}-K_{{\rm loc},j})G_j-G_jT_j,
\qquad \Delta_j=I-G_j^*G_j.
\end{aligned}
\tag{12}
$$

The plus sign of the final feedback in (12) is essential. Its weighted version in (11) is harmless because $K_j$ has order $B^{-1}$ and $\Delta_j$ is bounded between the same inverse-radius weighted spaces. The intrinsic shell row uses only $r_{\rm open}^{-3/2}Q_{\rm open}\eta_j$ and $r_{\rm open}^{-3/2}\eta_j$. The opening inequality and (11) therefore give $r_j\eta_j=O_{\rm par}(E^{3/4})$. This closes the finite induction. No derivative of $e_j$ is taken.

The unweighted feedback needs the actual normal reconstruction estimate, rather than boundedness of $\Delta_j$. Its weighted form, including the removed original fast tail and band, is

$$
\|B^{-1}\Delta_j\eta_j\|
\le C_{\rm par}S^{-3/2}q+C_{\rm par}E
+C_{{\rm par},S}E^{3/4},
\qquad S\ge S_{\rm par}.
\tag{13}
$$

This is the comparable-branch estimate from [the actual squeeze comparison](first-cut-child-squeeze-commutator.md#comparable-child-and-actual-refinement), with the general-rank normal and band budgets of [normal threshold error](normal-curvature-threshold-error.md#actual-weighted-tube-budget). The proof inserts $B^{-1}$ in the original normal-gap estimate, uses $r_{\rm open}\ge\kappa B$, and keeps its true mass weight. The inner part uses the hard-gated radius relation. It applies to these actual coefficients using (10); it does not require a selected-child spectral interval. Hence the feedback in (12) is $o(q)$ after $E\downarrow0$ and then $S\to\infty$.

## Complete one-step current

For one opened child retain its actual bounded even squeeze correction $C_j$. The complete product-current identity is

$$
i[T_j,C_j]
=3(M_j-G_j^*M_{j+1}G_j)+\mathcal E_j.
\tag{14}
$$

The error includes the discarded spectator curvature. This term cannot be inferred from a discarded norm alone. For each actual normal, band or fast-tail vector $h=w,y,y_f$, the fixed opening inequality gives

$$
|M_{{\rm sp},\alpha}[h,h]|
\le C_\kappa\|h\|
\left(q_{
\rm sp}[h]+C_\kappa\int B|h|^2\right)^{1/2}.
\tag{15}
$$

The actual weighted tube estimates give $\sum\|h\|^2\le C\mathcal J_1$, $\sum\int B|h|^2\le C\mathcal J_0$ and the summed spectator energy $O(E)$. Here $\mathcal J_1=O(E)$ and $\mathcal J_0=O(q)$ by (10). Thus (15) is $O(E^{3/4})$. These are precisely the signed spectator forms in [the full forest current](forest-physical-current.md#spectator-quadratic-contribution), with the opening inequality replacing its moving-floor support condition.

The selected-child normal, retained-normal, removed-band, original-tail, scalar-patch and cutoff-current terms satisfy the same strict bound. Indeed the all-form threshold error is controlled by $\mathcal J_{1/2}+\sqrt{\mathcal J_0\mathcal J_1}$; (10) gives $\mathcal J_{1/2}=O(E^{3/4})$. Consequently

$$
|\mathcal E_j[\eta_j,\eta_j]|
\le C_{\rm par}E^{3/4}.
\tag{16}
$$

All core pieces of the opened-child current have bounded total-radius support. Their actual multiplier is retained and contributes a strict compact-radius term. It is not assigned a free-center Hamiltonian.

## Two-stage identity and local connection

The logarithmic column in (9) has canonical source $\mathcal L_1=[T_1,V_1]$. In the following two-stage algebra set

$$
\begin{gathered}
\widetilde K_{
\rm loc}=V_1K_{{\rm loc},0}V_1^*,\qquad
\widetilde r_0=V_1r_0+\mathcal L_1G_0,
\qquad T_1^\oplus H_0-H_0T_0
=\widetilde K_{
\rm loc}H_0+\widetilde r_0,\\
C_{
\rm aux}=C_0+H_0^*C_1H_0.
\end{gathered}
\tag{17}
$$

The second correction is zero on the persistent branch. Since scalar localization commutes with the curvature multiplier and is an exact isometry, (14) telescopes to

$$
\begin{aligned}
i[T_0,C_{
\rm aux}]&=3(M_0-G^*M_2G)+\mathcal E_{
\rm aux},\\
\mathcal E_{
\rm aux}
&=\mathcal E_0+H_0^*\mathcal E_1H_0
-H_0^*i[\widetilde K_{
\rm loc},C_1]H_0\\
&\quad+i(H_0^*C_1\widetilde r_0
-\widetilde r_0^*C_1H_0).
\end{aligned}
\tag{18}
$$

The local connection term has not been labeled intrinsic error. On a $3+1$ root it is the actual rank-three connection paired with the second-child squeeze, on the region where the rank-three radius is at least $a_0B$ and that child radius is at least $a_1B$. The regular three-center kernel in [the earlier paired theorem](first-cut-child-squeeze-commutator.md#three-center-squeeze-kernel), tensoring the unchanged outer spectator, bounds this term by $o(q)$. All three child-center distances are fixed fractions of $B$, so that theorem's normal defect, retained-to-squeeze Gram remainder and weighted ordinary derivative estimates apply using (10)--(13).

On a $2+2$ root the bare local connection acts only on the first opened child's free center and labels. With fixed child floors it commutes with the other child's even squeeze. The intervening scalar factors from $V_1$ remain: their kernel commutators have the order-$B^{-3}$ or order-$B^{-2}$ bounds of the coherent second jet, giving $O(E)$ paired errors. Thus in both root types

$$
\|P_EF_0^*H_0^*i[\widetilde K_{
\rm loc},C_1]H_0F_0P_E\|=o(q).
\tag{19}
$$

The second logarithmic source obeys $\|\mathcal L_1G_0F_0P_E\|\le C_{a_0}L_1^{-1}q+o_E(q)$ by its exact whole-child estimate and the actual canonical allocation. Its bounded-current pairing in (18) has this same bound. The remaining part of $\widetilde r_0$ is $O(E^{3/4})$ by (11).

## Physical pullback and inherited root current

The exact two-leg identity from (8) is

$$
\begin{aligned}
3F_0^*(M_0-G^*M_2G)F_0
={}&i[Q_4,F_0^*C_{
\rm aux}F_0]
+F_0^*i[\bar K_0,C_{
\rm aux}]F_0\\
&+i(\bar e_0^*C_{
\rm aux}F_0
-F_0^*C_{
\rm aux}\bar e_0)
-F_0^*\mathcal E_{
\rm aux}F_0.
\end{aligned}
\tag{20}
$$

This identity requires only the charge form pairings. In particular it differentiates neither an inherited source nor a normal discard.

The physical observable current in (20) is strict. The exact [gated forest correction bound](gated-forest-squeeze-budget.md) applies to these contractions and scalar isometries. The original normal budget gives a total norm loss $O_{\rm par}(q)$ on (10), so its loss-factor bound gives

$$
\|P_EF_0^*C_{
\rm aux}F_0P_E\|
\le C_{
\rm par}E^{1/4},\qquad
\|P_Ei[Q_4,F_0^*C_{
\rm aux}F_0]P_E\|
\le C_{
\rm par}E^{3/4}.
\tag{21}
$$

The weaker norm-loss rate used here is sufficient. No child ground projection is needed to prove (21).

For the inherited commutator in (20), keep the partial common module until the persistent/fully broken distinction has been handled. The first auxiliary squeeze is estimated by the mixed-root rows in [the cluster connection theorem](rank-four-cluster-connection.md#two-stage-auxiliary-suffix): in a persistent region its squeezed pairs are all external to the retained cluster; in the fully broken region use the actual final reconstruction. At the appropriate complete cross-pair vacuum, the leading squeeze overlap is zero. For an internal or center Clifford coefficient it is the bosonic zero mean, and for an off-diagonal Clifford coefficient it is fast fermion parity. No fast Clifford is commuted through a squeeze.

The second squeeze needs one additional distinction. In a deep persistent-pair collar, one terminal branch keeps that pair while another may open it in the logarithmic transition. An individual cross-terminal squeeze row need not have zero overlap. Estimate the paired commutator on the common full rank-two module before this final opening. The center reference commutes with the even full-child squeeze and with the common scalar cutoff, so its entire paired commutator is exactly zero. The actual remainder is controlled by the cluster kernel estimate applied on its two legs, including the squeeze leg. The latter has $\|B^{-2}\nabla(C_2\eta)\|\le C(\|B^{-2}\nabla\eta\|+\|B^{-3/2}\eta\|)$ and the same inverse-radius norms, by the explicit original gated kernels in [the earlier squeeze graph estimate](first-cut-child-squeeze-commutator.md#actual-input-budget). Tensoring the extra free center does not change that calculation. On the complementary regular region, both legs can instead be reconstructed with the final actual extraction, and the complete-vacuum zero-overlap argument applies.

This last split is only a partition of a bounded paired commutator, using a common collar at fixed multiples of $\delta_1$. Its scalar-kernel commutators are of order $B^{-2}$ or better, so the double-commutator remainder is $O_{\rm par}(E)$. It adds no canonical localization source. Thus mixed terminal patterns are handled before applying a zero-overlap statement that requires the same extracted pair set.

On the persistent region the error is bounded by $C_{a_0}\delta_1/B$ plus the proved $B^{-5/2}+B^{-3}\nabla$ remainder. On the fully broken region there is no internal $Y$ term. The discarded and retained-to-squeeze Gram terms are kept in the same expansion and are controlled by (13) and the actual Gram remainder. The selector contributes zero on the persistent plateau; on its transition both children are opened and its complete central reference and lower-order row are those in the cluster theorem, equations (32)--(33). Scalar stopping factors commute with the leading kernel and contribute their actual second-jet commutators. Consequently

$$
\limsup_{E\downarrow0}q^{-1}
\|P_EF_0^*i[\bar K_0,C_{
\rm aux}]F_0P_E\|
\le C_{a_0}\delta_1+C_{
\rm par}S^{-1},
\tag{22}
$$

after enlarging $S$ if needed; the faster $S^{-3/2}$ discard term is included. The constants in the first term are independent of sufficiently small $\delta_1$ and of $L_1$; all constants multiplying a negative power of $S$ may depend on the fixed cover. Combining (8), (16), and (18)--(22), and then taking $S\to\infty$, gives

$$
\begin{aligned}
\limsup_{E\downarrow0}q^{-1}
\|P_EF_0^*(M_0-G^*M_2G)F_0P_E\|
\le C L_0^{-1}+C_{a_0}L_1^{-1}
+C_{a_0}\delta_1.
\end{aligned}
\tag{23}
$$

Every term of the complete retained-current identity has now been accounted for. In particular (23) would be unjustified if either the local connection in (18) or the discarded spectator forms in (15) were omitted.

## Persistent curvature and limit

The noncompact interacting part of $M_2$ is the whole persistent rank-two curvature on the $2+1+1$ branch. The fully broken branch has zero curvature. Its actual coefficient is the cosine branch of $H_0F_0$; the last extraction acts as the identity there.

The exact recurrence (12), the logarithmic sources, the actual connection comparison, and (13) give for this persistent coefficient an intertwining residual with its center-reference charge of norm

$$
r_E\le\left(C L_0^{-1}+C_{a_0}L_1^{-1}
+C_{a_0}\delta_1+C_{
\rm par}S^{-1}\right)q
+o_{{\rm par},S}(q).
\tag{24}
$$

The reference acts on the complete interacting rank-two module, satisfies $A_\alpha^2\ge H_2$, and commutes strongly with $H_2$. The actual common cutoff permits its full-row comparison; incompatible persistent-cluster rows and original cores are bounded-radius terms by the selected-gap support argument. No scalar-frame range projection or flatness assertion is needed.

Apply the dominating-charge spectral insertion and signed energy-dependent sandwich of deep transfer to (24). Since $\omega_2(c^2E)=O(E^{3/4})$ for any fixed $c>1$, it gives

$$
\limsup_{E\downarrow0}q^{-1}
\|P_EF_0^*G^*M_2GF_0P_E\|
\le C(b+b^2),\qquad
b=C L_0^{-1}+C_{a_0}L_1^{-1}+C_{a_0}\delta_1,
\tag{25}
$$

after $S\to\infty$. Fixed total-radius core terms are included in the vanishing error. This spectral projection is used only to estimate the original retained form; no projected vector is substituted as a new geometric source.

Here is the ordered limit. Keep $\delta_0,L_0$ fixed, so $a_0>0$. Choose any sufficiently small fixed $\delta_1$ satisfying the coherent-cover gap inequalities, and any fixed $L_1$. First take $E\downarrow0$, then the auxiliary comparison radius $S\to\infty$. Next take $L_1\to\infty$ and then $\delta_1\downarrow0$, while $a_0$ remains fixed. Finally take $L_0\to\infty$ and $\delta_0\downarrow0$. No original map, fast gate or child floor is changed in these limits. The leading coefficients in (6), (8), (22) and (24) have precisely the parameter independence needed for this order.

Combining (3), (5)--(6), and (23)--(25) in that order proves

$$
\boxed{\|P_4^+(E)M_{4,\alpha}P_4^+(E)\|=o(\sqrt E).}
\tag{26}
$$

## Whole zero kernel and scope

Let $P_{0,4}=\mathbf1_{\{0\}}(H_4)$ and $f=r^2/2$. The accepted whole-kernel quadratic Ward primitive and its finite second position moment give

$$
P_{0,4}M_{4,\alpha}P_{0,4}=0,\qquad
\|P_4^+(E)M_{4,\alpha}P_{0,4}\|
\le\tfrac13E^{3/2}\|fP_{0,4}\|.
\tag{27}
$$

The opposite cross block is the adjoint. Thus adding the entire physical zero eigenspace to (26) proves (2). This is the same whole-kernel argument used in [the rank-three theorem](rank-three-curvature-threshold.md#inclusion-of-the-whole-zero-eigenspace), now at rank four. Ground-state uniqueness is unnecessary.

The accepted fixed-rank point-source transfer then also gives a positive point gap near zero at rank five: its proper children have ranks at most four, and all their full curvature moduli are now $o(\sqrt E)$. The proof is the actual fixed-floor, then increasing-floor argument in [the previous rank-four point theorem](rank-three-curvature-threshold.md#actual-rank-four-point-argument), with rank five in place of rank four. It retains the complete canonical residual and requires no upper position moment of the point state. Neither this corollary nor (2) gives a lower bound on such gaps as rank grows.

## Provenance

The exact unit entry was read in full for batch 83 and the Markdown style skill is applied. The new companion source partition, cluster kernel, coherent cover and deep transfer have been read at their stated scopes. Focused derivations checked the dominating-charge insertion, combined $2+2$ Hardy step, exact two-stage current signs, discarded spectator term, local-connection current and weighted first-graph source. The proof uses original physical maps and accepted own-unit estimates throughout. No external premise, other research unit, forum, AGENTS2.md, shared metadata edit or commit is part of this note. The finite-mass existence problem at increasing rank remains unresolved.
