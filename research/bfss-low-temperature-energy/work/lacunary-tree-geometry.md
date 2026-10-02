# Lacunary tree geometry

A quantitatively separated commuting point cloud has an actual recursive two-block normal chart on an explicit open neighborhood. The normal addition map is injective after the macroscopic blocks are selected by a fixed spatial spectral projection. Internal eigenvalue collisions are permitted. The child domains remain prescribed neighborhoods, rather than being enlarged to unrestricted internal amplitude balls.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The physical local input is the [near-unit charged two-block theorem](near-unit-two-block-heat.md); the temperature and scalar accounting are in the separate [charged tree budget](charged-cluster-tree-budget.md). The [block normal geometry](block-normal-geometry.md), [valley quantum localization](valley-quantum-localization.md), and [commuting orbit cover](valley-commuting-cover.md) were read. This note proves geometry and domain nesting, not another local Hamiltonian comparison.

All twenty-five numbered equations and the complete injectivity and domain-nesting argument passed the [independent review](lacunary-tree-geometry-review.md).

The sufficient condition below is deliberately explicit. Large radial amplitude and the existing normalized Hilbert–Schmidt commuting approximation do not establish it. Neither a complete valley cover nor its quantum localization cost is asserted.

## Commuting certificate

Let \(x_1,\ldots,x_N\in\mathbb R^9\) be the joint eigenvalue points of a commuting tuple, with \(\sum_a x_a=0\). A vertex \(v\) of a binary tree is a nonempty subset of these points. Write \(n_v\) for its cardinality and \(c_v\) for its arithmetic mean. Fix a terminal cap \(M_*>0\).

The following finite procedure supplies a sufficient certificate. Stop at \(v\) if

\[
b_v:=\max_{a\in v,\ I}|x_{a,I}-c_{v,I}|\le M_*.
\tag{1}
\]

Otherwise choose a Euclidean minimum spanning tree on the points of \(v\), delete one longest edge of length \(e_v\), and denote the two resulting components by \(v_1,v_2\). Fix ties in any prescribed way. Define

\[
D_v=\max\{\operatorname{diam}(v_1),\operatorname{diam}(v_2)\},
\quad R_v=|c_{v_2}-c_{v_1}|,
\quad M_v=\max(b_{v_1},b_{v_2}).
\tag{2}
\]

An active split is certified only if

\[
e_v\ge256D_v,\qquad
R_v\ge2\underline r_v,
\tag{3}
\]

where \(\underline r_v>0\) is the chosen required local gap. Recurse on both components. A cloud is certified when every active split passes (3) and every terminal vertex passes (1). The procedure is finite. It is a sufficient test, not a necessary characterization of all possible physical charts.

The endpoints of the deleted edge lie in different components, each within its component diameter of the corresponding centroid. Also, the diameter of a convex hull equals the diameter of the original finite set. These observations give

\[
e_v-2D_v\le R_v\le e_v+2D_v,\qquad
M_v\le D_v\le\frac{R_v}{254},
\qquad
R_w\le\frac{R_v}{254}
\tag{4}
\]

for any active child \(w\) of \(v\). Thus (3) supplies both a substantial internal-cap margin and geometric decay of the active scales. The minimum-spanning-tree choice makes the test concrete; the proof below only needs the inequalities in (4). Rank-one components and repeated points within a component cause no difficulty.

For the gap choice already used in the charged tree budget, one may take

\[
\begin{aligned}
\gamma_v&=(n_v/N)^{1/3},\qquad
a_v=\frac{n_v}{\min(n_{v_1},n_{v_2})},\\
\underline r_v&=L\max\{1,\gamma_va_v\},\\
\delta_v&=\delta_0\left[
(n_v/N)^{1/3}
-(\max(n_{v_1},n_{v_2})/N)^{1/3}\right],\\
0<\delta_0&\le\frac16,\qquad
L^3\ge\frac{3\cdot2^{24}}{\delta_0}.
\end{aligned}
\tag{5}
\]

That separate algebraic result proves \(\delta_v\underline r_v^3\ge2^{24}(n_v/N)\), controls all inherited temperatures, and sums the scalar and excitation costs. The geometric statement here remains valid for other prescribed gaps.

## Quantitative normal projection

First consider one split, with no commuting assumption on its internal blocks. Let

\[
D_I=C_I+A_I,\qquad
C_I=\operatorname{diag}(c_{1,I}1_{n_1},c_{2,I}1_{n_2}),
\quad R=|c_2-c_1|,\quad
\max_I\|A_I\|_{\rm op}\le M\le R/128.
\tag{6}
\]

The internal blocks of \(A_I\) are traceless. A common scalar tuple may be subtracted throughout without changing any statement below. Let \(P_{\rm d},P_{\rm o}\) be the diagonal-block and off-block pinching maps. Both are contractions in operator norm.

Suppose \(X=D+E\), where \(e=\max_I\|E_I\|_{\rm op}\le2^{-30}R\). On the real Banach space of off-block anti-Hermitian \(K\), define

\[
Z_I(K)=e^{-K}X_Ie^K,\qquad
\mathfrak F_X(K)=\sum_{I=1}^9
[P_{\rm d}Z_I(K),P_{\rm o}Z_I(K)].
\tag{7}
\]

The equation \(\mathfrak F_X(K)=0\) is exactly the normal constraint for the block-diagonal base \(B=P_{\rm d}Z\) and normal displacement \(Y=P_{\rm o}Z\). At \(X=D,K=0\), its derivative is \(\mathscr S_D=\sum_I\operatorname{ad}_{D_I}^2\) on the off-block anti-Hermitian space. In the operator-to-operator norm,

\[
\begin{aligned}
\|\mathscr S_D-R^2I\|
&\le12RM+36M^2<\frac{R^2}{10},&
\|\mathscr S_D^{-1}\|&\le\frac{5}{4R^2},\\
\|\mathfrak F_X(0)\|_{\rm op}
&\le(3R+18M+18e)e<4Re.
\end{aligned}
\tag{8}
\]

Indeed, on cross matrices \(\operatorname{ad}_{C_I}\) has norm \(|c_{2,I}-c_{1,I}|\), while \(\operatorname{ad}_{A_I}\) has norm at most \(2M\). Expand \(\mathscr S_D\), use \(\sum_I|c_{2,I}-c_{1,I}|\le3R\), and apply the Neumann series. The same estimates hold for noncommuting internal \(A_I\).

Here is a uniform derivative bound sufficient for the contraction argument:

\[
\|d\mathfrak F_X(K)-\mathscr S_D\|_{{\rm op}\to{\rm op}}
\le216Re+1008R^2\|K\|_{\rm op}.
\tag{9}
\]

To verify it, subtract the common center and use \(\max_I\|D_I\|,\max_I\|X_I\|\le2R\). With \(k=\|K\|_{\rm op}\) and an off-block anti-Hermitian variation \(H\),

\[
\begin{aligned}
dZ_I(K)[H]&=[Z_I(K),T_KH],
&T_KH&=\int_0^1e^{-sK}He^{sK}\,ds,\\
\|T_KH-H\|&\le k\|H\|,
&\|Z_I(K)-D_I\|&\le e+4Rk,\\
\|dZ_I(K)[H]\|&\le4R\|H\|,
&\|dZ_I(K)[H]-[D_I,H]\|
&\le(2e+12Rk)\|H\|.
\end{aligned}
\tag{10}
\]

In the derivative of \([P_{\rm d}Z_I,P_{\rm o}Z_I]\), the term containing \(P_{\rm o}Z_I\) contributes \(8Re+32R^2k\) per spatial index. Splitting the other term about \(D_I,[D_I,H]\) contributes another \(8Re+32R^2k\) and \(8Re+48R^2k\). Summing the nine indices proves (9).

The Newton map \(K\mapsto K-\mathscr S_D^{-1}\mathfrak F_X(K)\) has Lipschitz constant at most \(126270e/R<1/4\) on the operator-norm ball \(\|K\|\le100e/R\), and its value at zero has norm at most \(5e/R\). It therefore has a unique fixed point there. The fixed-point estimate gives

\[
\boxed{
\|K\|_{\rm op}\le8e/R,\qquad
\max_I\|Y_I\|_{\rm op}\le24e,\qquad
\max_I\|B_I-D_I\|_{\rm op}
\le e+\frac{256e^2}{R}.
}
\tag{11}
\]

For the normal radius, the cross commutator has the sharper bound \(\|[D_I,K]\|\le(R+2M)k\). Unitary conjugation and integration along \(sK\) therefore give \(\|Y_I\|\le e+(R+2M)k<10e\), which is stronger than the allowance in (11). For the last inequality, the first commutator of a block-diagonal \(D_I\) with off-block \(K\) is off block. Its diagonal pinching vanishes. The remaining conjugation series is bounded by \(3Rk^2\), while conjugating \(E_I\) costs at most \(2ek\). Thus the diagonal error is at most \(e+3Rk^2+2ek\le e+208e^2/R\), which implies (11). This quadratic correction, rather than a fixed multiplicative loss, is essential for recursion.

The fixed point depends smoothly on \(X\), by the same uniformly invertible derivative. No internal eigenvector or internal simple-spectrum assumption is used.

## Spectral selection and injectivity

The preceding local construction does not by itself justify identifying different gauge representatives. The following tagged branch gives an actual injective normal addition map.

Fix the reference centers in (6), and set

\[
\widehat e=(c_2-c_1)/R,\qquad
t=\widehat e\cdot(c_1+c_2)/2.
\tag{12}
\]

Consider the branch consisting of unitary conjugates of two-block tuples \(B\) whose actual centers \(c'_j\) and internal parts satisfy

\[
|c'_j-c_j|<R/512,\qquad
\max_I\|A'_I\|_{\rm op}<R/128.
\tag{13}
\]

The labels are fixed by the lower and upper spectral bands of \(\widehat e\cdot B\). The branch allows every internal stabilizer and internal eigenvalue collision. On its normal bundle, restrict to

\[
\sum_I[B_I,Y_I]=0,\qquad
\max_I\|Y_I\|_{\rm op}<a,\qquad
0<a<R/2^{24}.
\tag{14}
\]

Then normal addition \(B+Y\) is injective modulo the two internal block-unitary groups.

To prove this, the two spectra of \(\widehat e\cdot B-t\) lie respectively below \(-243R/512\) and above \(243R/512\). Since \(\|\widehat e\cdot Y\|\le3a\), both this operator and \(\widehat e\cdot X-t\), \(X=B+Y\), have distance at least \(3R/8\) from zero. Let \(P_B\) be the lower-block projector, and let \(Q_X\) be the negative spectral projector of \(\widehat e\cdot X-t\). The resolvent representation of the sign function gives

\[
\|P_B-Q_X\|_{\rm op}\le
\frac{\|\widehat e\cdot Y\|_{\rm op}}{2(3R/8)}
\le\frac{4a}{R}.
\tag{15}
\]

For clarity, if two invertible self-adjoint matrices have spectra outside \((-b,b)\), the resolvent identity and the absolutely convergent difference of their sign integrals bound their negative-projector difference by
\(\|H_1-H_2\|(2\pi)^{-1}\int_{\mathbb R}(b^2+s^2)^{-1}ds=\|H_1-H_2\|/(2b)\).

If two decompositions obey (13)–(14) and give the same \(X\), their projectors differ by at most \(8a/R\). The principal-angle decomposition of two nearby projections supplies an off-block anti-Hermitian logarithm \(K\) carrying one projector to the other, with

\[
\|K\|_{\rm op}\le2\|P_B-P_{B'}\|_{\rm op}\le16a/R.
\tag{16}
\]

In a principal two-dimensional plane this is simply a rotation through angle \(\arcsin\|P_B-P_{B'}\|\); the displayed bound holds since the norm difference is below \(1/2\).

Apply (7)–(9) with the first \(B\) as background and \(E=Y\), using the common allowance \(a\), even if this particular \(Y\) vanishes. Its actual center gap \(R_B\) lies in \([255R/256,257R/256]\). Here \(M/R_B\le2/255<1/127\); direct substitution in (8) still gives relative perturbation below \(1/10\), so the same inverse bound applies. On \(\|K\|\le100a/R_B\), the Newton derivative norm is below \(0.00756\). Both zero and the logarithm in (16) solve \(\mathfrak F_X(K)=0\), so uniqueness forces \(K=0\). Pinching \(X\) then determines \(B\) and \(Y\) themselves.

The spectral gap makes the tagged reducible branch smooth: its two invariant subspaces are recovered by the indicated spectral projection at \(Y=0\), while all within-block tuple coordinates remain free. The same invertible normal-projection derivative, or the shape bound \(10a/r<1\) from the block-normal geometry, gives local nonsingularity of normal addition. Together with injectivity this supplies a genuine smooth normal patch over (13), including internal collisions. No injectivity of the complete untagged reducible locus is claimed.

## Uniform tree neighborhood

Return to a certified cloud and assume there is at least one active vertex. Put

\[
R_*=\min_{v\ {\rm active}}R_v,\qquad
\eta_v=n_v/N,
\]
\[
\boxed{
0<\epsilon\le
\min\left\{
2^{-32}R_*,
\frac{M_*}{4},
\frac1{96}\min_{v\ {\rm active}}
\sqrt{\frac{\eta_v}{R_v}}
\right\}.
}
\tag{17}
\]

This is one physical operator-norm radius for the entire tree. It may shrink with \(N\) and with the reference cloud. It is distinct from the individual nodewise normal radii.

For each vertex, let \(D_v^0\) denote its centered diagonal reference tuple. To state nesting in the canonical center-removed coordinates without losing a factor of two at each generation, use distance modulo common scalar tuples:

\[
\begin{aligned}
d_v(A)
&=\inf_{\substack{U\in U(n_v)\\ b\in\mathbb R^9}}
\max_I\|A_I-U D_{v,I}^0U^*-b_I1_{n_v}\|_{\rm op},\\
\mathcal U_v(s)
&=\{A\in\operatorname{Herm}_0(n_v)^9:d_v(A)<s\}.
\end{aligned}
\tag{18}
\]

These sets are open and gauge invariant. Because both centered tuples have trace zero, a scalar shift attaining error below \(s\) has \(|b_I|<s\); ordinary distance to the same orbit is therefore below \(2s\). Conversely ordinary orbit distance below \(s\) implies membership in (18). The scalar quotient is used only for geometric bookkeeping, not to alter any Hamiltonian coordinate or regulator.

Set

\[
\epsilon_{\rm root}=\epsilon,\qquad
\epsilon_w=\epsilon_v+\frac{256\epsilon_v^2}{R_v}
\quad\text{for either child }w\text{ of an active }v.
\tag{19}
\]

For every vertex,

\[
\epsilon_v\le
\frac{\epsilon}
{1-\frac{256\cdot254}{253}\epsilon/R_*}
<2\epsilon.
\tag{20}
\]

Indeed, (19) gives \(1/\epsilon_w\ge1/\epsilon_v-256/R_v\). Along a path, the geometric decrease in (4) gives \(\sum R_v^{-1}\le254/(253R_*)\). Equation (17) makes the denominator positive and proves (20), independently of the depth or balance of the tree.

Every \(A\in\mathcal U_{\rm root}(\epsilon)\) now has a unique recursive normal representation in the selected tagged branches. At a vertex, choose a representative differing from \(D_v^0\), up to a scalar tuple, by \(E\) of radius less than \(\epsilon_v\). Common scalar translations do not change (7). Apply (11), and pass its two uncentered diagonal blocks to the children. Their errors are below \(\epsilon_w\). Removing their actual scalar centers changes their differences from \(D_w^0\) only by scalar tuples, which are already quotiented in (18). Consequently the exact domain inclusion is

\[
A\in\mathcal U_v(\epsilon_v)
\quad\Longrightarrow\quad
A_{v_1}^{\rm actual}\in\mathcal U_{v_1}(\epsilon_{v_1}),
\qquad
A_{v_2}^{\rm actual}\in\mathcal U_{v_2}(\epsilon_{v_2}).
\tag{21}
\]

This procedure is equivalent to carrying uncentered compressed blocks through the induction and centering them separately for each canonical Hamiltonian. Replacing the quotient distance by its factor-two ordinary bound at every generation would invalidate the depth-independent estimate.

At each active vertex, one may use the fixed physical constants

\[
\begin{aligned}
R_{0,v}&=R_v-12\epsilon,&
\widetilde M_v&=M_v+4\epsilon,\\
r_v&=R_{0,v}-6\widetilde M_v
=R_v-6M_v-36\epsilon,&
\widetilde M_v&<R_{0,v}/64,\qquad r_v>R_v/2.
\end{aligned}
\tag{22}
\]

The center difference loses at most \(12\epsilon\): each child compression has coordinatewise error below \(2\epsilon\), and the common scalar shift cancels between the two child centers. Each centered internal block loses at most \(4\epsilon\) in operator norm. Equations (4) and (17) give the two final inequalities in (22).

The normal displacement satisfies

\[
\boxed{
a_{Y_v}<24\epsilon_v<48\epsilon
\le\frac12\sqrt{\frac{\eta_v}{R_v}}
<\sqrt{\frac{\eta_v}{r_v}}.
}
\tag{23}
\]

In the centered parent convention, the individual child centers differ from their reference values by at most \(12\epsilon\) in Euclidean norm. Thus they lie in the bands (13); also \(\widetilde M_v<R_v/128\) and \(48\epsilon<R_v/2^{24}\). The injectivity theorem above applies at every vertex. Its uniqueness makes the construction independent of the chosen unitary representative in (18), and makes the projectors smooth and gauge covariant. The recursive composition is therefore an actual injective chart, modulo its within-block unitary frames, rather than an algebraic assignment of color subsets.

At a leaf, the complete centered tuple has

\[
\max_I\|A_{\ell,I}^{\rm actual}\|_{\rm op}
<M_*+4\epsilon\le2M_*.
\tag{24}
\]

If the tree has no active vertex, use any \(0<\epsilon\le M_*/4\) in (18); the bounded-leaf conclusion follows directly. The normal construction is then empty.

## Compatibility with the local comparison

With the parameter choice (5), equations (3) and (22) give \(r_v\ge\underline r_v\). Hence

\[
\delta_v r_v^3\ge2^{24}\eta_v,\qquad
0<\delta_v\le1/6,\qquad
a_{Y_v}<\sqrt{\eta_v}\,r_v^{-1/2}.
\tag{25}
\]

These are exactly the ambient-scaled numerical and fast-cone conditions of the near-unit theorem at rank \(n_v\) and ambient coefficient \(N\). Equation (22) supplies its internal cap, and the spectral selection argument supplies its chosen branch and injectivity. All constants are uniform on the stated node domain.

The domain nesting is part of the conclusion. In the parent comparison, retain the specific product
\(\mathcal U_{v_1}(\epsilon_{v_1})\times\mathcal U_{v_2}(\epsilon_{v_2})\)
as the internal Dirichlet domain. It lies inside the parent's amplitude cap \(\widetilde M_v\). The image of \(\mathcal U_v(\epsilon_v)\) under the exact normal chart need not itself be a Cartesian product. Its Dirichlet sections may be extended by zero into that product times the center comparison domain and full fast fiber. This is the usual enlargement after establishing the physical form bound; injectivity is required only on the actual chart. Enlarging the child variables directly to the entire amplitude ball would discard (21) and would not justify the next tree step.

Thus the theorem supplies recursively compatible physical domains for each certified neighborhood. The charged multiplicity argument and the temperature, terminal, and scalar budgets remain the separate analytic inputs already recorded in the near-unit theorem and tree-budget source.

## Conditional coverage requirement

Define the certified region to be the union of the root neighborhoods (18), with radii satisfying (17), over clouds passing (1)–(3). The construction above is an actual geometric cover of this explicitly specified region. A sufficient geometric condition for applying it to another domain is that every point of that domain be within the stated operator distance, modulo scalar tuples and simultaneous conjugation, of at least one such certified cloud.

This is a concrete condition on a joint-eigenvalue cloud, its computable spanning-tree splits, and its absolute perturbation size. It does not assume normal-map injectivity or domain nesting; those conclusions have been proved above. The numerical rank-tree budget alone does not imply the condition.

For the complete valley, two additional issues remain. First, the existing commuting approximation controls a normalized Hilbert–Schmidt error of order \(Rh_R\), whereas (17) is an absolute operator-norm requirement that decreases with the active gap. It also supplies no lacunarity test such as (3). Second, even a geometric cover requires an actual invariant partition with controlled derivatives and label cost before it can bound the full heat trace. No partition or estimate for the complementary configurations is supplied here.

Consequently this result establishes a positive, explicitly certified family of nested physical charts. It does not prove that arbitrary large-amplitude or valley configurations belong to that family, nor does it establish a global mass-uniform heat bound or a prescribed thermal limit.
