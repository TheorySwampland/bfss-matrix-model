# Fixed-rank curvature induction

**Batch 90 continuation.** The [regularized-square continuation](rank-four-regularized-square.md) strengthens the fixed-rank result to $B_n(e)^2\le\eta_n(e)^2(H_n+e^2)$ with $\eta_n(e)\to0$, including the entire zero kernel. Its exact bounded-current induction and actual terminal insertion force the necessary massive current to unbounded child rank, without a rank-uniform modulus.

The batch-85 [bounded-child mass current](bounded-child-mass-current.md) proves a graded $\sqrt p$ product bound and a conditional requirement of order $\sqrt N$ terminal dimers at the massive scale. The [rank cost of logarithmic stopping](rank-cost-logarithmic-stopping.md) improves the whole-kernel moment bound and quantifies the source-length and core-capture costs. The qualitative theorem below is unchanged; positive-to-positive energy-column control and high-rank signed-current capture remain unproved, so these refinements do not give a uniform mass-window theorem.

## Result

For every fixed finite rank, the full physical curvature compression is smaller than the charge scale at zero energy. All physical rotation types, both fermion parities, the continuous spectrum and the entire zero eigenspace are included.

Let $H_n$ be the prescribed physical relative Hamiltonian and $M_{n,\alpha}$ its signed quadratic charge multiplier. Define

$$
P_n^+(E)=\mathbf1_{(0,E]}(H_n),\qquad
P_n(E)=\mathbf1_{[0,E]}(H_n),\qquad
\omega_n(E)=\max_{1\le\alpha\le16}
\|P_n(E)M_{n,\alpha}P_n(E)\|.
\tag{1}
$$

The induction step is

$$
\boxed{
\bigl[\omega_m(E)=o(\sqrt E)\text{ for every }2\le m<N\bigr]
\quad\Longrightarrow\quad
\omega_N(E)=o(\sqrt E).
}
\tag{2}
$$

Together with the proved rank-two base case, this gives

$$
\boxed{
\forall N\ge2,\qquad \omega_N(E)=o_N(\sqrt E)
\quad(E\downarrow0).
}
\tag{3}
$$

This is a batch-84 derivation, pending independent review. The subscript in (3) is essential: the modulus, admissible energy interval, whole-kernel constants, geometric thresholds and compact-radius constants may all deteriorate with $N$. There is no estimate at a simultaneous limit $E\asymp1/N$.

The proof uses the original physical first-cut maps and finite actual refinements. Its new general inputs are [the coherent fixed-rank cover](fixed-rank-coherent-cover.md), [the aggregate logarithmic source](cluster-logarithmic-source.md), [the fixed-partition connection comparison](fixed-partition-cluster-connection.md), and [the finite coherent forest current](finite-coherent-forest-current.md). The rank-four assembly is the first nontrivial instance of the argument; no new mean-energy inference substitutes for an actual source estimate.

## Original interval and first cut

Fix $N$ and assume the premise of (2). Set $P_E=P_N^+(E)$ and $q=\sqrt E$. Choose once an admissible original map and floor for every rank at most $N$. Every occurrence of a given rank uses those same original profiles, bands, gates and scalar labels.

The complete original first-cut current and corrected source give

$$
\begin{gathered}
P_EM_{N,\alpha}P_E
=P_EF^*M_{0,\alpha}FP_E+O_{N}(E^{3/4}),\\
(T_{0,\alpha}-K_{0,\alpha})F-FQ_{N,\alpha}=e_{0,\alpha},
\qquad \|e_{0,\alpha}P_E\|\le C_NE^{3/4}.
\end{gathered}
\tag{4}
$$

These are the general fixed-rank normal-current and weighted first-cut results used in the [rank-four theorem](rank-four-curvature-threshold.md#original-retained-form-and-actual-cover). The common diagonal uses its actual cancellation; all root-core, scalar-patch, gate-tail and geometric-discard terms remain. The core contribution is already strict on $P_E$.

The canonical allocation and actual radius transfer give

$$
\mathfrak q_0[Fu]\le C_NE\|u\|^2,
\qquad \|B^{-s}Fu\|\le C_{N,s}E^{s/2}\|u\|,
\qquad s=1,3/2,2,
\quad u\in\operatorname{Ran}P_E.
\tag{5}
$$

The whole physical positive interval is used. No vector in $\operatorname{Ran}P_E$ is assumed to satisfy a point-state equation.

## Finite universal refinement

At a state $\pi$ with $k$ current physical blocks, let

$$
r_\pi^2=\sum_{A\in\pi}|Y_A|^2,
\qquad B^2=1+r_\pi^2+\sum_{A\in\pi}|A|\,|z_A|^2,
\qquad \sum_A|A|z_A=0.
\tag{6}
$$

Every $Y_A$ is the entire noncommuting internal tuple. A logarithmic cosine/sine partition of $r_\pi/B$ stops all current blocks on its cosine branch. Its sine branch has $r_\pi\ge a_kB$, where $a_k=\delta_ke^{-L_k}$. On that branch a smooth real unit selector chooses one child satisfying $r_A\ge a_kB/(2\sqrt N)$, and the original fixed-floor map opens that child. A rank-one leaf has zero selector weight. At $k=N$ every leaf is a singleton and the process stops.

For $a_1=1/2$, choose the level widths successively with

$$
0<\delta_k\le\gamma_N a_{k-1},\qquad L_k\ge1,
\qquad a_k=\delta_ke^{-L_k},
\qquad 2\le k<N,
\tag{7}
$$

where $\gamma_N>0$ is the explicit fixed-rank gap margin in the coherent cover. There are at most $N-2$ auxiliary physical splits on a path after the root. Identity padding retains every earlier stopped branch and every original child core.

The cover proves three facts needed here. First, actual stagewise scalar columns are exact isometries, and their terminal restrictions are the same partition-lattice cutoffs through the physical second jet. Second, simultaneously supported terminal partitions form a refinement chain. Third, on a terminal $k$-block collar,

$$
r_\pi\le\delta_kB,
\qquad \min_{A\ne C}|z_A-z_C|\ge\kappa_kB,
\qquad \kappa_k=\frac{a_{k-1}}{\sqrt N},
\tag{8}
$$

with a fixed enlarged collar at a fixed fraction of this gap. The leading separation depends only on the preceding threshold. At the fully broken level put $\delta_N=0$.

All histories reaching the same unordered physical partition at level $k$ use the same future stop profiles, symmetric selector and rank-specific original maps. After the genuine constant graded identifications, their conditional future is therefore one common operator on the entire retained cluster product. A history-specific future rule would invalidate the paired connection cancellation below.

## Complete source convention

Write an intermediate corrected equation as $(T-K)F_j-F_jQ_N=e_j$. For an ordinary real unit selector $V$, keep its exact connection

$$
C_V=[T,V]V^*+V[T,V]^*,\qquad
K^V=C_V+VKV^*,\qquad
(T^\oplus-K^V)V=V(T-K).
\tag{9}
$$

Thus its derivative is retained in the connection. A logarithmic scalar column $V_k=(\theta_k,\zeta_k)$ instead uses the exact copy convention

$$
(T^\oplus-K^\oplus)V_kF_j-V_kF_jQ_N
=V_ke_j+[T^\oplus,V_k]F_j
-(K^\oplus V_k-V_kK)F_j.
\tag{10}
$$

Here $K^\oplus$ is the same complete connection on each scalar copy. Equation (10) is not an equality $V_kKV_k^*=K^\oplus$. The actual connection-cutoff commutator is displayed explicitly.

On the actual active coefficient, the coherent scalar restriction and the fixed-buffer kernel comparison make the last term of (10) a strict inverse-radius source. The estimate is localized to the active continuation collar; no ambient bound on arbitrary inactive histories is required. The logarithmic term has

$$
\|[T^\oplus,V_k]F_jP_E\|
\le\beta_kq+o_{{\rm par}}(q),
\qquad \beta_k=\frac{B_k}{L_k}.
\tag{11}
$$

The finite constant $B_k$ is chosen from the actual incoming canonical allocation, aggregate reduced Hardy constant, and full product-kernel moments. It depends only on $N$ and parameters fixed before level $k$. The factors $(\delta_ke^{-L_k})^{-s}$ multiply higher powers of $E$ at fixed parameters. The whole-product-kernel derivation is [the aggregate source estimate](cluster-logarithmic-source.md), including its ordered projection weights.

For a genuine physical extraction $G_j$, use

$$
\begin{aligned}
r_j&=(T_{j+1}-U_j)G_j-G_jT_j,\qquad
\Delta_j=I-G_j^*G_j,\\
K_{j+1}&=U_j+G_jK_jG_j^*,\\
e_{j+1}&=G_je_j+r_jF_j+G_jK_j\Delta_jF_j.
\end{aligned}
\tag{12}
$$

The last feedback has a plus sign in this minus-$K$ convention. It includes every earlier selector and physical connection. No contraction is replaced by an isometry.

The finite weighted-first-graph lemma in the forest note gives, on every actual prefix,

$$
\|B^{-3/2}T_jF_jP_E\|
+\|B^{-3/2}F_jP_E\|
\le C_{{\rm par}}E^{3/4}.
\tag{13}
$$

It follows by nonsquare total-radius localization, the original first-graph analysis bound and hard-gated endpoint-radius comparison. Scalar steps obey the same estimate by the first product rule. This argument does not assume an already small unweighted corrected source, so there is no circularity with (12).

Every selected child radius is a fixed positive fraction of $B$. Thus (13) makes its intrinsic row $O_{{\rm par}}(E^{3/4})$. The original normal, band and removed-tail budgets give

$$
\|B^{-1}\Delta_jF_jP_E\|
\le C_{{\rm par}}S^{-3/2}q
+C_{{\rm par}}E+C_{{\rm par},S}E^{3/4},
\qquad S\ge S_{{\rm par}}.
\tag{14}
$$

Hence the feedback in (12) is strict after $E\downarrow0$ and then $S\to\infty$. Earlier strong errors pass through contractions and scalar isometries. Their coefficients are not multiplied by later derivative constants. Child-core outputs on a selected opening branch have bounded total radius; their actual source and curvature remain compact-radius errors.

## Exact ancestor current

The finite forest current note telescopes the complete product curvature, including the actual discarded spectator forms. In its notation let $H_{j,k}=G_{j-1}\cdots G_k$ and let

$$
C^{(k)}=\sum_{j\ge k}H_{j,k}^*C_jH_{j,k}
\tag{15}
$$

be the entire even bounded descendant correction. Scalar steps have $C_j=0$; their exact sources or selector connections remain. The exact canonical ancestor identity has the form

$$
\begin{aligned}
i[T_0,C^{(0)}]
={}&3(M_0-H_{m,0}^*M_mH_{m,0})
+\sum_jH_{j,0}^*\mathcal E_jH_{j,0}\\
&-\sum_aH_{a+1,0}^*i[U_a,C^{(a+1)}]H_{a+1,0}\\
&+i\sum_a\left(
H_{a+1,0}^*C^{(a+1)}r_aH_{a,0}
-H_{a,0}^*r_a^*C^{(a+1)}H_{a+1,0}\right).
\end{aligned}
\tag{16}
$$

For the current identity one may take a logarithmic step's canonical residual to be $r_a=[T,V_k]$ and $U_a=0$. Its corrected source still uses the separately displayed convention (10). An ordinary selector has $r_a=0$ and $U_a=C_V$. This distinction keeps both identities exact.

Each complete $\mathcal E_j$ is $O_{{\rm par}}(E^{3/4})$ on the actual coefficient. In particular its spectator curvature is evaluated on the real normal, band and fast-tail vectors; the bounds $\|h\|^2=O(E)$, $\int B|h|^2=O(q)$ and summed spectator energy $O(E)$ give the strict signed form estimate. No unbounded multiplier is transported using only a Gram-defect norm.

After physical pullback, (16) adds the root paired term $i[K_0,C^{(0)}]$ and the exact root-source pairings. All inherited connections are therefore paired with their entire descendant correction. The physical bounded-observable current is strict: the original gated loss-factor bound gives compressed correction $O_{{\rm par}}(E^{1/4})$ from total loss $O_{{\rm par}}(q)$, and the invariant physical charge interval supplies the extra factor $q$.

## Paired cancellation on the common module

Consider one ancestor term in (16), or the root term, on a common terminal collar $\pi$. Before assigning different terminal vacua, retain its entire interacting module

$$
\mathcal H_\pi^{\rm cl}=\widehat\bigotimes_{A\in\pi}\mathcal H_{|A|},
\qquad H_\pi=\sum_{A\in\pi}H_{|A|}.
\tag{17}
$$

Every original macro cut preserves these blocks. Its actual nonpersistent-merge refinements reach the same module. The fixed-partition comparison keeps the original phases, half-densities, fast gates, band factors, scalar columns and graded Weyl actions.

At zero internal tuple its complete connection is a center-and-label multiplication operator $K_{\infty,\alpha}=\Pi_\pi C_{\infty,\alpha}$. The pulled-back future correction $C_\pi(Z)$ is fiberwise in those centers, is even in each persistent block, and is the same operator on every ancestor-label copy. Therefore

$$
[K_{\infty,\alpha},I_{\rm label}\otimes C_\pi(Z)]=0.
\tag{18}
$$

Equation (18) is a paired cancellation on the common full module. It does not set an individual cross-terminal squeeze overlap to zero, and it does not claim $[D_Z,C_\pi]=0$. The actual center derivatives of conditional profiles are included in the graph and source estimates.

The remaining macro corrections have one genuine external-pair squeeze leg. Their central overlap with the complete extracted cross-pair vacuum vanishes by its bosonic zero mean or fast fermion parity, with the full physical Clifford coefficient retained. Unequal terminal pair sets are first reduced to (18) on their common coarser module.

The actual row remainder has a leading $D_k\delta_k/B$ term plus $B^{-5/2}+B^{-3}\nabla$ terms. The first term uses only weighted norm transport and the profile-independent fixed-rank bound on $C_\pi$. The weighted first-graph estimate for every finite conditional correction controls the derivative on its squeeze leg. Reconstruction defects and retained-to-squeeze Gram remainders are kept. A bounded-form partition of the paired commutator adds only strict scalar-kernel errors, rather than a new canonical source. Consequently the finite sum of all ancestor terms has

$$
\limsup_{E\downarrow0}q^{-1}
\|P_E\mathcal K_{\rm anc,\alpha}P_E\|
\le C_N\sum_{k=2}^{N-1}d_k+C_{{\rm par}}S^{-1},
\qquad d_k=D_k\delta_k.
\tag{19}
$$

Here $D_k$ is fixed by $N$, the earlier gap collar $\kappa_k$ and the already fixed earlier profiles. It is independent of the current width and all later parameters. Later derivative constants occur only in the term sent to zero with $S$ or in strict powers of $E$. This separation is essential for the parameter choice.

Let $F_{\rm stop}$ be the complete final noncompact stopped coefficient and $M_{\rm stop}$ its direct-sum whole-child curvature. Equations (4), (11), and (13)--(19) give

$$
\begin{aligned}
\limsup_{E\downarrow0}q^{-1}
\|P_E(M_{N,\alpha}-F_{\rm stop}^*M_{\rm stop,\alpha}F_{\rm stop})P_E\|
\le C_N b+C_{{\rm par}}S^{-1},\qquad
b=\sum_{k=2}^{N-1}(\beta_k+d_k).
\end{aligned}
\tag{20}
$$

Every core curvature removed from the noncompact stopped sum remains in the strict compact-radius error in (20). The fully broken stopped multiplier is zero.

## Whole-cluster spectral insertion

The separate stopped source equations use (10), so a stopped unresolved module is not identified with a later refined one. On a stopped partition $\pi$, the comparison charge is

$$
A_{\pi,\alpha}=Q_{\pi,\alpha}
+\Pi_\pi(D_{Z,\alpha}^\oplus-C_{\infty,\alpha}),
\qquad A_{\pi,\alpha}^2\ge H_\pi.
\tag{21}
$$

It is self-adjoint, strongly commutes with $H_\pi$, and acts on the whole product (17). The center coefficient has a bounded symmetric center-only extension outside the fixed cone. No flatness or common square for the sixteen comparison charges is needed.

Take the direct sum of these reference charges and internal Hamiltonians over the actual stopped patterns. The complete source recurrence, common-cutoff commutator, local kernel comparison and (14) give

$$
\begin{gathered}
r_E:=\|(A_{\rm stop,\alpha}F_{\rm stop}
-F_{\rm stop}Q_{N,\alpha})P_E\|,\\
\limsup_{E\downarrow0}r_E/q
\le C_N b+C_{{\rm par}}S^{-1}.
\end{gathered}
\tag{22}
$$

This is an operator source bound on the original physical interval. It is stronger than a small mean stopped energy and does not assume a parent point multiplet.

Fix $c>1$. The dominating-charge insertion gives a high-internal-energy tail with norm at most $r_E/((c-1)q)$ and internal energy norm at most $cr_E/(c-1)$. The signed energy-dependent sandwich then gives

$$
\begin{aligned}
\|P_EF_{\rm stop}^*M_{\rm stop,\alpha}F_{\rm stop}P_E\|
\le N\max_{2\le m<N}\omega_m(c^2E)
+C_{N,c}(r_E+r_E^2/q).
\end{aligned}
\tag{23}
$$

For patterns with only singletons the first term is zero. Equation (23) is the finite-product estimate in the aggregate source note, using the exact strong source (22). It retains all zero and positive child spectral components. The spectral projection estimates the original form and is not substituted as a new geometric coefficient.

By the induction hypothesis, the first term of (23) is $o(q)$ at fixed $N$. Combining (20), (22) and (23), and then taking $S\to\infty$ at fixed hierarchy, yields

$$
\limsup_{E\downarrow0}q^{-1}
\|P_EM_{N,\alpha}P_E\|
\le C_{N,c}(b+b^2).
\tag{24}
$$

## Successive parameter choice

Fix any $\varepsilon>0$. At level $k$, every earlier threshold, $\kappa_k$, $D_k$ and incoming allocation constant $B_k$ has already been fixed. Choose $\delta_k$ to satisfy (7) and $D_k\delta_k\le\varepsilon/(N-2)$, and then choose $L_k$ so that $B_k/L_k\le\varepsilon/(N-2)$. For $N=2$ there is no auxiliary hierarchy. Continue through the finite list of levels.

This gives $b\le2\varepsilon$. All later constants are finite because all thresholds remain positive. First take $E\downarrow0$, then the comparison radius $S\to\infty$, with this entire hierarchy fixed. Equation (24) is bounded by $C_{N,c}(2\varepsilon+4\varepsilon^2)$. Since $\varepsilon$ was arbitrary, it proves the positive-window conclusion in (2).

There is no circular reshrinking of an earlier width: the leading kernel term at that earlier stage uses only the fixed-rank bounded correction norm, and strong sources inherit contractively. Later derivative constants multiply only strict $E$ remainders or negative powers of $S$. The order of choices is part of the proof, rather than a claim of uniform estimates as all thresholds vanish simultaneously.

The full zero kernel is added by the accepted quadratic Ward primitive. For $P_{0,N}=\mathbf1_{\{0\}}(H_N)$ and $f=r^2/2$,

$$
P_{0,N}M_{N,\alpha}P_{0,N}=0,\qquad
\|P_N^+(E)M_{N,\alpha}P_{0,N}\|
\le\tfrac13E^{3/2}\|fP_{0,N}\|<\infty.
\tag{25}
$$

Its finite whole-kernel second moment is at the established fixed-rank scope. Adding the adjoint block proves (2) for $P_N(E)$. The base $\omega_2(E)=O(E^{3/4})$ is [the normal-threshold rank-two theorem](normal-curvature-threshold-error.md#rank-two-compression-and-point-gap). Ordinary induction now proves (3).

## Point spectrum and rank dependence

For every fixed $n\ge2$, (3) gives a positive point gap near zero:

$$
\boxed{
\exists e_n^*>0:\qquad
\sigma_{\rm p}(H_n)\cap(0,e_n^*)=\varnothing.
}
\tag{26}
$$

Indeed an actual positive point eigenvalue $e$ has a nonzero charge eigensector with charge $\pm\sqrt e$. Its physical weak virial identity gives a normalized curvature value $\pm\sqrt e/3$, which is incompatible with $\omega_n(e)=o(\sqrt e)$ for sufficiently small $e$. This is a point gap, not a gap in the continuous spectrum or exclusion of positive eigenvalues at all energies.

There is also the direct next-rank consequence of the induction hypothesis and conclusion through rank $N$: the complete fixed-floor point-source transfer gives a positive point gap at rank $N+1$ before its continuous-window induction step is used. All proper stopped children have ranks at most $N$ and full moduli $o(\sqrt E)$. The actual weighted allocation and point wavelength escape give residual $\kappa_Rq+o_R(q)$ with $\kappa_R\to0$ as the fixed root floor increases. Source-compatible insertion gives child curvature $o(q)+C(\kappa_R+\kappa_R^2)q$. The complete physical point current has Ward value $q/3$ and zero bounded-observable current. Taking the point-energy limit first and then $R\to\infty$ gives the contradiction. This is the original [actual next-rank point argument](rank-three-curvature-threshold.md#actual-rank-four-point-argument), now with its proper-child premises available at every fixed rank.

None of these statements controls $e_n^*$ or $\omega_n$ as $n\to\infty$. The aggregate Hardy constant involves $\sum h_a^2$, the product-kernel moment bound can involve $\prod A_{a,s}$, the geometric collar starts with $\alpha_N=(16N^{3/2})^{-1}$, and the successive thresholds and finite-kernel constants depend on $N$ and earlier choices. No useful bound on their combined growth is proved. Exact positive eigenvalues at increasing rank with $2nE$ tending to a positive finite limit therefore remain compatible with the present fixed-rank theorem.

## Provenance

The unit entry was reread in full for batch 84 and the Markdown style skill is applied. The new cover, product source, physical cluster kernel and finite current notes provide the stated general interfaces. Their combination above retains the original gates and floors, all mixed cluster patterns, actual source feedback and the common-module paired cancellation. No external theorem about the target spectrum, other research unit, forum, AGENTS2.md, existing-file modification, shared metadata edit or commit is part of this derivation. The original finite-mass existence question remains unresolved.
