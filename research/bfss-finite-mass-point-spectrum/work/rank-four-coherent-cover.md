# Rank-four coherent cluster cover

## Result and scope

There is a compatible finite cluster cover for the original grouped rank-four first-cut maps. It has deep $3+1$, deep $2+2$, persistent $2+1+1$, and fully broken $1+1+1+1$ sectors. The persistent sector uses a single physical ratio $|Y|/B$ on every tree describing the same rank-two cluster. It does not use the different native ratios obtained from different first cuts.

The only additional choice needed before reaching these common sectors is which child of a $2+2$ root to open first. An ordinary smooth isometric selector makes this choice, with its exact scalar connection retained. Its derivative is not assigned a small localization-source bound. The selector is constant on each sufficiently deep persistent-child collar; on its transition both children are opened, and its reference connection acts only on terminal centers and labels.

This establishes the geometric and exact algebraic cover needed for a later analytic assembly. It does not assert a global rank-four curvature estimate. Actual refinement discards, source terms, the full Gram identity, and the connection comparison remain present. This is an eighty-third-batch derivation, pending independent review. The inputs are [the partition intersection estimate](partition-graf-geometry.md#projection-lattice), [the shared scalar second jet](shared-child-assembly.md#complete-scalar-compatibility-on-a-shared-collar), and [the actual shared-cluster kernel](rank-four-cluster-connection.md).

## Common scalar partition

First work on the relative commuting center space

$$
E_4=\{x=(x_1,x_2,x_3,x_4)\in(\mathbb R^9)^4:\ \textstyle\sum_i x_i=0\},
\qquad R=|x|,\qquad B=(1+R^2)^{1/2}.
\tag{1}
$$

We work outside $R\ge1$; the original bounded core is kept. There are seven unordered binary partitions $a$: four of type $3+1$ and three of type $2+2$. With $P_a$ the block-average projection, put

$$
r_a=|(1-P_a)x|.
\tag{2}
$$

Distinct binary partitions have the one-block partition as their common coarsening. The rank-four intersection estimate gives

$$
R^2\le64(r_a^2+r_b^2),\qquad a\ne b.
\tag{3}
$$

Consequently their supports $r_a<\delta_0B$ are disjoint if, for example, $\delta_0<1/64$. We also take $\delta_0$ below the fixed original selected-gap constants, so that every active original cut in such a tube preserves its unique coarse partition. Only its ordering and original scalar labels can differ.

Choose a smooth nondecreasing function $h:\mathbb R\to[0,\pi/2]$, equal to zero on $(-\infty,0]$ and to $\pi/2$ on $[1,\infty)$. For $L_i\ge1$ and $a_i=\delta_i e^{-L_i}$ define

$$
\theta_i(s)=h\!\left(\frac{\log(s/a_i)}{L_i}\right),
\qquad c_i(s)=\cos\theta_i(s),\qquad s_i(s)=\sin\theta_i(s).
\tag{4}
$$

At zero use the constant plateau values. Thus $c_i=1$ below $a_i$, $c_i=0$ above $\delta_i$, and $c_i^2+s_i^2=1$. Put

$$
\chi_a=c_0(r_a/B),\qquad
\eta_0=\prod_{a\ {\rm binary}}s_0(r_a/B).
\tag{5}
$$

Disjointness gives the exact quadratic identity

$$
\sum_{a\ {\rm binary}}\chi_a^2+\eta_0^2=1.
\tag{6}
$$

On the support of $\eta_0$, every $r_a\ge a_0B$. There are six unordered pairs $A=\{i,j\}$, with

$$
r_A=|x_i-x_j|/\sqrt2.
\tag{7}
$$

Choose $0<\delta_1<a_0/16$. Two different pairs cannot both satisfy $r_A<\delta_1B$ where $\eta_0\ne0$. Disjoint pairs would give a binary $2+2$ radius at most $\sqrt2\delta_1B$. If the pairs overlap, say $12$ and $13$, then

$$
r_{123|4}^2
=\tfrac13(|x_1-x_2|^2+|x_1-x_3|^2+|x_2-x_3|^2)
\le2(r_{12}^2+r_{13}^2)
\le4\delta_1^2B^2.
\tag{8}
$$

Either conclusion contradicts $r_a\ge a_0B$. Hence

$$
\chi_A=\eta_0c_1(r_A/B),\qquad
\chi_{1111}=\eta_0\prod_{A\ {\rm pair}}s_1(r_A/B)
\tag{9}
$$

give the common partition

$$
\boxed{
\sum_{a\ {\rm binary}}\chi_a^2
+\sum_{A\ {\rm pair}}\chi_A^2
+\chi_{1111}^2=1.
}
\tag{10}
$$

Its finite combinatorics are independent of the original scalar-frame labels, all of which remain. On the fully broken support every pair radius is at least $a_1B$, so every pair distance is at least $\sqrt2a_1B$.

## Persistent physical cluster

Let the persistent rank-two block $A$ have its full traceless tuple $Y$, mean $p$, and two singleton means $b,c$, with $2p+b+c=0$. Set

$$
Z=((b-c)/\sqrt2,2p),\qquad
B=(1+|Y|^2+|Z|^2)^{1/2}.
\tag{11}
$$

No diagonalization of $Y$ is used. On this physical stratum, the three coarse partitions preserving $A$ have exactly the radii

$$
\begin{aligned}
r_{(AB)|C}^2&=|Y|^2+\tfrac23|p-b|^2,\\
r_{(AC)|B}^2&=|Y|^2+\tfrac23|p-c|^2,\\
r_{A|(BC)}^2&=|Y|^2+\tfrac12|b-c|^2.
\end{aligned}
\tag{12}
$$

Use these full-tuple radii in (5), and use $r_A=|Y|$ in (9). The coarse factors for partitions splitting $A$ are inactive on this collar. This definition involves only the physical cluster tuple and its centers, and is invariant under the constant Jacobi and Weyl identifications.

If $\eta_0\ne0$ and $|Y|\le\delta_1B$, (12) gives

$$
\begin{aligned}
|p-b|^2,\ |p-c|^2
&\ge\tfrac32(a_0^2-\delta_1^2)B^2,\\
|b-c|^2&\ge2(a_0^2-\delta_1^2)B^2.
\end{aligned}
\tag{13}
$$

In particular all three center gaps are at least $a_0B$ for the chosen hierarchy. A fixed buffered collar may use $|Y|\le2\delta_1B$ and gaps at least $a_0B/2$.

Take $\delta_1$ still smaller than a fixed multiple of $a_0$ times the original selected-gap constant. For the conservative constant $\alpha_*=1/128$, one sufficient choice is

$$
\delta_1\le\alpha_*a_0/4096.
\tag{14}
$$

Every active root cut and every active nonpersistent-child cut then preserves $A$ on the enlarged hard tube. Its axial interval has width at most $2|Y|$, whereas a selected root gap is at least $\alpha_*B$ and a selected nonpersistent-child gap is at least a fixed multiple of $\alpha_*a_0B$. Original hard normal coordinates shift these inequalities only by bounded amounts; choose the exterior radius after fixing the parameters. The original band, gate, and floor are unchanged.

The native denominators are not interchangeable. A $3+1$ tree may test $|Y|/|p-b|$ or $|Y|/|p-c|$, while a $2+2$ tree may test $|Y|/|b-c|$. Those functions can disagree already at zero fast coordinate. Formula (9), interpreted using (11), is the common stopping function.

## Actual partial refinement

Start with each original grouped root coefficient. Its coarse cutoff is $c_0(r/B)$, where $r$ is its full internal radius: $r=|Y_3|$ in type $3+1$, and $r=(|Y_1|^2+|Y_2|^2)^{1/2}$ in type $2+2$. Its complementary cutoff is $s_0(r/B)$. On the active zero-fast root chart, these are exactly the corresponding restrictions of (5): if another coarse factor were active, uniqueness of the coarse partition would force the root to be that partition. Actual cross-chart discrepancies are covered by the second-jet estimate below.

On a $3+1$ complement, $|Y_3|\ge a_0B$. Apply the original fixed-floor rank-three first-cut map to that child. Every exterior output is a rank-two candidate child and two singleton centers. The original child core vanishes once the exterior radius is above its fixed floor divided by $a_0$; every actual extraction discard remains.

On a $2+2$ complement, at least one child has radius comparable to $a_0B$. The following selector chooses a child that can be opened without assigning any source-smallness to its ordinary derivative. Write

$$
r^2=r_1^2+r_2^2,\qquad u=r_1^2/r^2.
\tag{15}
$$

Choose a smooth $\phi:[0,1]\to[0,\pi/2]$, equal to zero on $[0,1/4]$ and to $\pi/2$ on $[3/4,1]$, and put

$$
V=\binom{v_1}{v_2}=\binom{\sin\phi(u)}{\cos\phi(u)},\qquad V^*V=1.
\tag{16}
$$

In branch $1$ open child $1$ by its original rank-two map; in branch $2$ open child $2$. On the support of $v_i$, $r_i\ge r/2\ge a_0B/2$. The selector may be smoothly extended inside the unused region $r<a_0B$ while preserving its unit-column identity. Its extension has no effect on the exterior complementary coefficient.

Each partial output now has one candidate rank-two child $Y$. Apply the common pair cutoff $c_1(|Y|/B)$. Retain the entire interacting child on this piece. On the complementary $s_1$ piece, $|Y|\ge a_1B$; open it with its original fixed-floor map to obtain a fully broken coefficient.

The zero-fast restrictions of this procedure realize (10) without identifying unrefined spaces. Each actual stagewise scalar column has its exact quadratic identity; the intervening fast extractions retain their actual Gram defect. If any physical pair has radius below $\delta_1B$, gap preservation forces every active root and partial refinement to leave precisely that pair as the candidate. In a $2+2$ root its selector is on the plateau that opens the other child. If there is no such pair, the persistent cutoff vanishes on every partial path. Thus the terminal restrictions agree with (9), including where the persistent and fully broken cutoffs overlap. Different trees are identified only after their actual nonpersistent-child extractions, by the genuine constant graded Weyl and Jacobi maps.

## Exact selector connection

Let $T$ be the full canonical charge in a root $2+2$ coefficient space and let $T^\oplus$ act on its two selector copies. The scalar selector is real, so with

$$
A_V=T^\oplus V-VT=[T,V],\qquad
C_V=A_VV^*+VA_V^*,
\tag{17}
$$

the quadratic identity gives $V^*A_V=\frac12[T,V^*V]=0$. Therefore $A_V^*V=0$, $C_V=C_V^*$, and

$$
\boxed{(T^\oplus-C_V)V=VT.}
\tag{18}
$$

Take $V=I$ on the other root types. For the complete original retained connection $K$, including mixed root types, define

$$
K^V=C_V+VKV^*.
\tag{19}
$$

Then $(T^\oplus-K^V)V=V(T-K)$ exactly. All selector labels and mixed blocks remain. In particular $[T,V]$ has not been added to the small source.

Let $G$ denote the subsequent genuine partial refinements, let $D-U$ be their corrected canonical charge, and put

$$
\mathscr E=GT^\oplus-(D-U)G,\qquad
\Delta_G=1-G^*G,\qquad
\widehat K=U+GK^VG^*.
\tag{20}
$$

The exact extraction mismatch is

$$
\boxed{
G(T^\oplus-K^V)-(D-\widehat K)G
=\mathscr E-GK^V\Delta_G.
}
\tag{21}
$$

Thus the feedback includes the selector connection. Its smallness, where needed, must follow from the actual refinement-discard estimate. The selector is an isometry; the actual fast extraction $G$ is not silently made one.

On the shared persistent collar, one root $2+2$ child has radius at most $2\delta_1B$, while the other is bounded below by a multiple of $a_0B$. Equations (14) and (16) put $V$ on a constant plateau. For sufficiently large $B$, both endpoints of every original hard kernel remain on that plateau. Hence the selector contribution $GC_VG^*$ vanishes there exactly. In the selector transition both child radii are at least $a_0B/2$; both children are ultimately opened because $\delta_1\ll a_0$.

On that fully broken transition, the full physical radii have the form $r_i^2=|z_i|^2+|t_i|^2$. Therefore

$$
\begin{aligned}
V-V_\infty&=O_{a_0}(|t|^2/B^2),\\
D_Z(V-V_\infty)&=O_{a_0}(|t|^2/B^3),\\
D_tV&=O_{a_0}(|t|/B^2).
\end{aligned}
\tag{22}
$$

The zero-fast normal Clifford symbol vanishes; the remaining leading selector connection is a center-and-label operator. The actual nested fast kernel, with its spin action and half-density, gives the same lower-order row as the [shared-cluster comparison](rank-four-cluster-connection.md): a bounded multiple of $B^{-5/2}$ plus $B^{-3}\nabla_Z$ on a buffered coefficient. The normal derivative in (22) is retained in obtaining this bound.

The exact reference for $GC_VG^*$ is $G_\infty C_{V,\infty}G_\infty^*$, including every original refinement scalar factor. The full reference connection is recursively

$$
C_\infty^{\rm full}
=C_{G,\infty}
+G_\infty C_{V,\infty}G_\infty^*
+G_\infty V_\infty C_{r,\infty}V_\infty^*G_\infty^*.
\tag{23}
$$

It is not replaced by the bare selector connection or by an arbitrary extension of a final-column connection off its range. The complete center column before multiplication by the geometric localizers is $I_\infty=G_\infty V_\infty r_\infty$ and has $I_\infty^*I_\infty=1$. Formula (23) uses the full canonical charge convention. In a persistent sector it has the conserved cluster parity factor: $C_\infty^{\rm full}=\Pi_{\rm cl}C_\infty^{\rm center}$. After that factor is extracted, its coefficients act only on center and label factors under the genuine constant graded identifications. The reference charge is $Q_{\rm cl}+\Pi_{\rm cl}(D_Z^\oplus-C_\infty^{\rm center})$, whose square dominates the whole retained child Hamiltonian. No finite child point projection is introduced.

## Scalar compatibility and source interface

The common restrictions in (5), (9), and (12) are essential. For an original physical scalar with one of those restrictions, residual cluster-gauge invariance kills its first interblock fast derivative, also at a noncommuting persistent $Y$. The established scalar second jet gives, at fixed cover parameters,

$$
\begin{aligned}
|\chi(Y,Z,t)-\chi(Y,Z,0)|&\le C|t|^2/B^2,\\
|D_{Y,Z}(\chi(Y,Z,t)-\chi(Y,Z,0))|&\le C|t|^2/B^3.
\end{aligned}
\tag{24}
$$

Opening the persistent child has the exact identity $|Y|^2=|y|^2+|t_A|^2$, so the full-child and terminal-center versions have this same second-jet compatibility. These statements compare the same scalar restriction on two actual charts; they do not equate unequal native stopping ratios.

After genuine partial refinement the shared kernel changes retained coordinates by $O(|t|^2/B)$. Hence the common cutoff commutes with the leading center connection, and its commutator with the actual kernel has the bounded hard-gate estimate $\|B^3[\widehat K,\chi]\|\le C$. All constants here may depend on the fixed cover parameters. The full mixed-label kernel is included.

Only the two logarithmic stopping partitions are assigned a source-smallness task. Their derivatives satisfy

$$
|d\theta_i(r/B)|
\le\frac{C}{L_i}\left(\frac{|dr|}{r}+\frac{|dB|}{B}\right)
\quad\text{on }a_iB\le r\le\delta_iB.
\tag{25}
$$

The [strong logarithmic source estimate](logarithmic-child-source-partition.md#strong-source-estimate), with its [canonical energy allocation](logarithmic-child-source-partition.md#energy-and-global-weight), applies here at the stage where each cutoff is used. At the first stage the canonical child is $H_3$ or $H_2\otimes I+I\otimes H_2$. At the second stage the actual nonpersistent extraction has produced the canonical factor $H_2\widehat\otimes L^2(\mathbb R^{18})$. A coordinate-dependent reslice alone would not give this premise. The two-child kernel is the full tensor product of the two child kernels, and its complement is controlled by the two reduced Hardy inequalities.

For an actual canonical coefficient with form allocation at most $ME$ and the stated whole-kernel moment of order $s>1$, a cosine/sine pair has derivative source bounded by

$$
\frac{C\sqrt M}{L_i}\sqrt E
+\frac{C_{s,M}}{L_i a_i^s}E^{s/2}.
\tag{26}
$$

The Hardy coefficient is independent of the two cutoff thresholds. The raw radius $r$ used here is comparable to $\langle r\rangle$ on the transition once $B\ge2/a_i$; the remaining fixed bounded region belongs to the lower-order term. The finite tensor product of the two cosine/sine stages preserves their exact derivative-square sum. The [complete corrected equation](logarithmic-child-source-partition.md#complete-corrected-equation) keeps every localized connection block.

The ordinary selector can increase the canonical form-allocation constant to $M=M(a_0)$, because $|dV|\le C_{a_0}B^{-1}$ on its support. This is harmless with the order below, but it means the second-stage leading source coefficient may be $C_{a_0}/L_1$. No uniform claim about that allocation is needed. The selector creates no new equation source after its exact connection is retained in (18)–(23).

All choices are finite before the low-energy limit. First choose the deep coarse width $\delta_0$, then $L_0$ and $a_0=\delta_0e^{-L_0}$; choose $\delta_1$ after $a_0$ to satisfy (14), then $L_1$ and $a_1=\delta_1e^{-L_1}$. Only then choose the exterior radius above the original floors divided by the resulting positive opening thresholds. The analytic estimate may take $E\downarrow0$ with these parameters fixed, followed by the needed choices of widths and logarithmic lengths. There is no uniform assertion as a geometric threshold vanishes, and no energy-dependent change of an original floor or gate.
