# Deep-cluster curvature transfer at rank four

## Result

The complete retained curvature on a deep rank-four $3+1$ or $2+2$ region is smaller than the charge scale after the geometric localization parameters are taken to their stated limits. The result uses the full rank-three compression theorem in a $3+1$ region and both complete rank-two factors in a $2+2$ region. Every child zero mode and continuous spectral component remains.

The useful point is that the actual scalar connection need not be removed from the canonical source. Its center-only reference can be kept in the comparison charge: the square of that charge still dominates the interacting cluster Hamiltonian. A source-controlled spectral insertion then cuts only the interacting cluster energy.

Let

$$
P_E=\mathbf1_{(0,E]}(H_4),\qquad q=\sqrt E,
\qquad \omega_n(e)=\max_\alpha
\|\mathbf1_{[0,e]}(H_n)M_{n,\alpha}\mathbf1_{[0,e]}(H_n)\|.
\tag{1}
$$

Fix the original rank-four root map $F$, its original floor, profiles, bands and fast gates. Let $\Theta_{\delta,L}$ select one deep coarse cluster as defined below, and let $M_{\rm cl,\alpha}$ be its complete graded interacting curvature. Then

$$
\begin{aligned}
\limsup_{E\downarrow0}q^{-1}
\|P_EF^*\Theta_{\delta,L}M_{\rm cl,\alpha}
\Theta_{\delta,L}FP_E\|
\le C\left(\delta+L^{-1}+(\delta+L^{-1})^2\right).
\end{aligned}
\tag{2}
$$

Here $\delta>0$ is sufficiently small, $L\ge1$, and $C$ is independent of these two parameters. The estimate holds for the finite orthogonal sum of the deep coarse cluster labels, with a fixed-rank change of $C$. Thus the right side tends to zero by first taking $L\to\infty$ and then $\delta\downarrow0$.

This is a batch-83 derivation, pending independent review. It proves the deep-coarse interface. It does not cover the complementary $2+1+1$ and fully broken regions, and therefore does not claim $\omega_4(E)=o(\sqrt E)$ or a new point-gap theorem.

## Actual coefficient and deep localization

Use the complete grouped exterior coefficient $\eta=Fu$. The accepted all-form allocation, global weighted estimate and complete corrected first-cut source give, uniformly for $u\in\operatorname{Ran}P_E$,

$$
\begin{gathered}
\|Fu\|\le\|u\|,\qquad
\mathfrak q_{
\rm can}[Fu]\le CE\|u\|^2,\qquad
\|B^{-s}Fu\|\le C_sE^{s/2}\|u\|,
\quad s=1,3/2,2,\\
(T_\alpha-K_\alpha)F-FQ_{4,\alpha}=e_\alpha,
\qquad \|e_\alpha P_E\|\le CE^{3/4}.
\end{gathered}
\tag{3}
$$

The source bound in (3) is the fixed-rank argument in [the complete corrected first-cut source](first-cut-ground-current.md#complete-corrected-first-cut-source). Its shell estimate is $CL^{-3/2}(q_4[v]^{1/2}+\|v\|)$ at shell radius $L$. The common diagonal obeys the same estimate by its $\sqrt{\delta_b}/B^2$ cancellation and the full child Yukawa lower bound $-C_4B$. The proof therefore applies to rank four with different fixed constants; it uses no rank-two kernel or child spectral property. The global $\rho^{-3/2}$ estimate proves the last bound in (3). All original root-transition and retained-core source terms remain in $e_\alpha$.

On a $3+1$ label, put $X=\langle Y\rangle$, where $Y$ is the entire rank-three tuple. On a $2+2$ label, put $X_A=\langle Y_A\rangle$ and $X_B=\langle Y_B\rangle$. In both cases $B$ is the full regularized canonical radius. Choose the real logarithmic cosine cutoff from [the actual source partition](logarithmic-child-source-partition.md):

$$
\begin{gathered}
\theta_a=\cos\varphi\left(
\frac{\log(X_a/(\delta B))+L}{L}\right),
\qquad k=\delta e^{-L},\\
\Theta_{\delta,L}=\theta
\quad(3+1),\qquad
\Theta_{\delta,L}=\theta_A\theta_B
\quad(2+2).
\end{gathered}
\tag{4}
$$

The fixed smooth angle $\varphi$ is zero below zero and $\pi/2$ above one. The cutoff is supported where every retained child radius is at most $\delta B$, and equals one where each is at most $kB$. Apply it to the complete set of ordering, axis and original scalar labels for that physical coarse cluster. Constant graded swaps identify the same two factors in a fixed order; they are not omitted.

The same theorem holds for the combined $2+2$ cutoff obtained by replacing the product in (4) by the single cosine at $X_{AB}=(1+|Y_A|^2+|Y_B|^2)^{1/2}$. Indeed the kernel of $H_A+H_B$ is the full product kernel, its $X_{AB}^s$ moments follow from the two child moments, and

$$
\|X_{AB}^{-1}(I-P_{0,A}P_{0,B})v\|
\le h_A\|H_A^{1/2}v\|+h_B\|H_B^{1/2}v\|.
\tag{4a}
$$

To prove (4a), split $I-P_{0,A}P_{0,B}=P_{+,A}+P_{0,A}P_{+,B}$ and use $X_{AB}\ge X_A,X_B$ after each projection. The second projection commutes with $H_B$. No weight is commuted through a projection. The ordered whole-kernel argument and the logarithmic source proof therefore apply to this combined cluster. The unregularized combined radius on the fixed exterior transition gives the same estimate; bounded remaining radii are part of the strict inner term. This version matches the coarse cutoff in the coherent cover.

For small fixed $\delta$, the original selected-gap condition prevents any active root cut from splitting a deep block. An internal axial interval has width at most twice its full internal radius, whereas an allowed root gap is at least a fixed multiple of $B$. Thus an exterior output in this deep cluster can couple only to the same physical coarse partition. The actual coordinate changes shift the retained tuple by $O(|t|^2/B)$. A fixed buffer accounts for this displacement; every remaining incompatible root-coarse-pattern or core contribution has bounded total radius and is included in (3) and the inner estimate below. In particular, no unrefined $3+1$ module is identified with a $2+2$ module.

The complete logarithmic partition has an exact quadratic sum. Selecting its near row can only decrease its strong source norm. Its whole-kernel transfer and reduced Hardy estimate therefore give

$$
\|[T_\alpha,\Theta_{\delta,L}]FP_E\|
\le \frac C L q+C_{\delta,L}E.
\tag{5}
$$

The coefficient $C$ in front of $L^{-1}$ is independent of $\delta,L$. This uses the entire child kernel with its first and second position moments. It does not commute a global radius through a child projection. The same quadratic partition and its exact charge IMS identity keep the summed localized canonical energy $O(E)$ for fixed $\delta,L$ and preserve every global multiplication-weight budget in (3).

## Center connection retained in the charge

After the constant graded and Jacobi identifications, the cluster charges and Hamiltonians are

$$
\begin{array}{lll}
3+1:& Q_{\rm cl,\alpha}=Q_{3,\alpha},
&H_{\rm cl}=H_3,\\
2+2:& Q_{\rm cl,\alpha}=Q_{2,\alpha}^A\otimes I+
\Pi_A\otimes Q_{2,\alpha}^B,
&H_{\rm cl}=H_2^A+H_2^B.
\end{array}
\tag{6}
$$

Their grading is $\Pi_{\rm cl}=\Pi_3$ or $\Pi_A\otimes\Pi_B$. The [actual deep-cluster comparison](rank-four-cluster-connection.md) supplies a center-only reference $K_{\infty,\alpha}=\Pi_{\rm cl}C_{\infty,\alpha}$ on the complete original label space. Extend its center coefficient symmetrically and boundedly outside the enlarged center cone. The comparison charge is

$$
\begin{aligned}
A_\alpha
&=Q_{\rm cl,\alpha}
+\Pi_{\rm cl}(D_{c,\alpha}^\oplus-C_{\infty,\alpha}),\\
A_\alpha^2
&=H_{\rm cl}+
(D_{c,\alpha}^\oplus-C_{\infty,\alpha})^2
\ge H_{\rm cl}.
\end{aligned}
\tag{7}
$$

The center operator is self-adjoint by bounded perturbation. Its coefficients commute with the whole internal charge; the internal grading anticommutes with that charge. These facts prove (7) on the complete cluster module and show that $A_\alpha$ strongly commutes with $H_{\rm cl}$. Neither flatness of the label connection nor equality of the sixteen squares is required. No projection onto the range of the scalar reference column is imposed.

The cutoff (4) is the same scalar function on the compatible center labels, so $[K_{\infty,\alpha},\Theta_{\delta,L}]=0$. The actual connection comparison gives, for every sufficiently large fixed $S$,

$$
\begin{aligned}
\|\Theta_{\delta,L}(K_\alpha-K_{\infty,\alpha})FP_E\|
\le C\delta q+C_{\delta,L}S^{-1}q
+C_{\delta,L,S}E^{3/4}.
\end{aligned}
\tag{8}
$$

For completeness, its exterior kernel remainder consists of $C\delta B^{-1}$, $C_{\delta,L}B^{-5/2}$ and $C_{\delta,L}B^{-3}\nabla$. The full interacting Yukawa bound and the canonical form identity imply $\|B^{-2}\nabla Fu\|\le Cq\|u\|$; restricting the last term to $B>S$ pays $S^{-1}$. On the inner part, the original hard gates give $|B_{\rm in}^2-B_{\rm out}^2|\le C_{\rm gate}$, so the bounded connection costs $C_{\delta,L,S}\|B^{-3/2}Fu\|$. This is the strict $E^{3/4}$ term in (8), without requiring a stronger compact-region gradient estimate. The original bands and gate tails remain in this comparison.

Put $F_D=\Theta_{\delta,L}F$ on this deep block. Equations (3), (5) and (8) yield the exact source identity and bound

$$
\begin{gathered}
\mathcal R_{\alpha,E}
:=(A_\alpha F_D-F_DQ_{4,\alpha})P_E\\
=\left(\Theta_{\delta,L}e_\alpha
+[T_\alpha,\Theta_{\delta,L}]F
+\Theta_{\delta,L}(K_\alpha-K_{\infty,\alpha})F\right)P_E,\\
\|\mathcal R_{\alpha,E}\|
\le a_{\delta,L,S}q+C_{\delta,L,S}E^{3/4},\qquad
a_{\delta,L,S}=C(\delta+L^{-1})+C_{\delta,L}S^{-1}.
\end{gathered}
\tag{9}
$$

The inherited connection has been retained in $A_\alpha$, and its actual error is the last term of the exact first equality. There is no assertion that $T_\alpha F_D-F_DQ_{4,\alpha}$ itself is $o(q)$.

## Spectral insertion with a dominating charge

The following bounded-map lemma is useful beyond this geometry. Suppose $A,Q$ are self-adjoint, $Q^2=H$, $J\ge0$ strongly commutes with $A$, and

$$
A^2\ge J,
\qquad \|F\|\le1,
\qquad \|(AF-FQ)P\|\le r,
\qquad P=\mathbf1_{[0,q^2]}(H).
\tag{10}
$$

The same conclusion holds with $P$ replaced by $\mathbf1_{(0,q^2]}(H)$. Fix $c>1$, let $\Pi_>=\mathbf1_{(c^2q^2,\infty)}(J)$, and set $X=\Pi_>FP$. On this reducing output space, $A^{-1}$ exists and has norm at most $(cq)^{-1}$. The exact Sylvester equation gives the norm-convergent Neumann representation

$$
X=\sum_{j=0}^{\infty}A^{-j-1}\Pi_>(AF-FQ)P(QP)^j.
\tag{11}
$$

Indeed $AX-XQP=\Pi_>(AF-FQ)P$, and multiplication by $A^{-1}$ is a contraction with ratio at most $1/c$ on the homogeneous term. This also proves uniqueness, without separating the positive and negative spectra of $A$. Therefore

$$
\boxed{
\|X\|\le\frac r{(c-1)q},\qquad
\|J^{1/2}X\|\le\|AX\|
\le\frac c{c-1}r.
}
\tag{12}
$$

The middle inequality is the form domination in (10), applied to each input vector. Closedness of $A$ and the original graph identity justify the series in its graph domain. No common square for a charge family, finite right Clifford multiplet or child eigenvector is needed.

Apply this lemma with $J=H_{\rm cl}$, $A=A_\alpha$, $F=F_D$ and the source (9). Write

$$
U=\mathbf1_{[0,c^2q^2]}(H_{\rm cl})F_DP_E,
\qquad V=\mathbf1_{(c^2q^2,\infty)}(H_{\rm cl})F_DP_E,
\qquad r=\|\mathcal R_{\alpha,E}\|.
\tag{13}
$$

Every individual interacting child has energy at most $c^2q^2$ on $U$, because its Hamiltonian is a nonnegative summand of $H_{\rm cl}$. Spectral projections are used only in the estimate of the original form. Their spatial support and their compatibility with the actual scalar frame are not assumed.

## Signed curvature estimate

The [physical signed form envelope](physical-charge-form-envelope.md) tensors with arbitrary center and label factors. Its graded product version gives

$$
|M_{\rm cl,\alpha}[z,z]|
\le C\left(\|H_{\rm cl}^{1/2}z\|^2
+\|H_{\rm cl}^{1/2}z\|\|z\|\right).
\tag{14}
$$

For the two-factor case, split the commuting spectator grading into its two eigenspaces and then sum the two child bounds. Thus (14) uses $H_{\rm cl}$ alone, not the center kinetic energy or $A_\alpha^2$.

Young's inequality gives the common positive sandwich

$$
-\mathcal F_q\le M_{\rm cl,\alpha}\le\mathcal F_q,
\qquad
\mathcal F_q=C\left((1+q^{-1})H_{\rm cl}+
\frac q4I\right),
\qquad 0<q\le1.
\tag{15}
$$

Consequently $|M_{\rm cl,\alpha}[z,w]|\le\mathcal F_q[z]^{1/2}\mathcal F_q[w]^{1/2}$. Equations (12)--(13) imply, for any unit physical input $u$,

$$
\mathcal F_q[Uu]\le C_cq,
\qquad \mathcal F_q[Vu]\le C_c r^2/q.
\tag{16}
$$

The high-energy diagonal and both mixed terms therefore cost

$$
\left|M_{\rm cl,\alpha}[F_DP_Eu,F_DP_Eu]
-M_{\rm cl,\alpha}[Uu,Uu]\right|
\le C_c(r+r^2/q).
\tag{17}
$$

This is the charge-scale sandwich used in [source-compatible transfer](source-compatible-curvature-transfer.md), now with a dominating comparison charge and an internal-energy projection. Replacing (15) by an $H_{\rm cl}+1$ graph estimate would lose the needed rate.

On the low-energy part, the full child spectral compression gives

$$
|M_{\rm cl,\alpha}[Uu,Uu]|
\le \Omega_{
\rm cl}(c^2E),\qquad
\Omega_{
\rm cl}(e)=
\begin{cases}
\omega_3(e),&3+1,\\
2\omega_2(e),&2+2.
\end{cases}
\tag{18}
$$

The rank-two theorem gives $\omega_2(e)=O(e^{3/4})$. The [rank-three theorem](rank-three-curvature-threshold.md) gives $\omega_3(e)=o(\sqrt e)$, including its whole zero eigenspace. Thus both functions in (18) are $o(\sqrt e)$.

The forms are Hermitian, so their uniform diagonal bounds give the operator norm of the original compressed form. Combining (9), (17) and (18), and then taking $E\downarrow0$ at fixed $\delta,L,S$, yields

$$
\limsup_{E\downarrow0}q^{-1}
\|P_EF_D^*M_{\rm cl,\alpha}F_DP_E\|
\le C_c(a_{\delta,L,S}+a_{\delta,L,S}^2).
\tag{19}
$$

Take $S\to\infty$ at fixed $\delta,L$. This proves (2). Only afterward take $L\to\infty$ and $\delta\downarrow0$. The sixteen charges are finite in number, so the estimates are uniform over them after increasing fixed constants. A slowly varying diagonal choice of the geometric parameters is possible, but no explicit power law in $E$ is claimed.

## Remaining assembly

The result concerns the true deep-coarse retained form, with original maps and complete sources. In particular, the $3+1$ part uses the continuous rank-three curvature theorem and the $2+2$ part retains both child Hamiltonians. It does not replace either child by its kernel or a selected point sector.

To deduce the full rank-four compression, one must also retain and estimate the complementary coefficients. In a shared $2+1+1$ region, different root trees need actual nonpersistent-child refinement before their modules agree. In the fully broken region, the full inherited connection, each local extraction current, every refinement discard and the scalar selection connections must be assembled with the same labels and signs. The center-reference and mixed-squeeze estimates in [the cluster connection note](rank-four-cluster-connection.md) supply parts of that argument; they do not alone provide the global identity. No such unproved assembly is used in (2).

## Provenance

The unit entry was read in full for batch 83 and the Markdown style skill is applied. The complete source, weighted allocation, signed form envelope, low-rank compression and actual slice comparisons are accepted own-unit inputs at the scopes stated above. The logarithmic localization and cluster-reference estimates are the accompanying new notes. The dominating-charge insertion and its actual deep-cluster application are derived here. No external premise, other research unit, forum, AGENTS2.md, existing-file edit, shared metadata edit or commit is part of this note. The increasing-rank finite-mass point-spectrum problem remains unresolved.
