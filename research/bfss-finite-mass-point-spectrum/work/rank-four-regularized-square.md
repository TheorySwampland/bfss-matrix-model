# Fixed-rank regularized curvature square

**Batch 91 continuation.** The [rank-calibrated current](rank-calibrated-mass-current.md) keeps the actual finite-rank coefficients inside a heterogeneous child energy/count observable. Every massive point sequence must retain a positive value of that observable. External source costs can be paid by a larger forest floor; intrinsic calibration growth remains unproved.

## Result

The rank-three mechanism extends to every fixed physical rank. The useful induction variable is an exact bounded-current normal form, rather than the corrected square alone. Its remainder is small with an inverse-energy input on the reduced space. The bounded current has a second decomposition that controls its regularized column, including every proper-child zero channel.

For the canonical rank-$n$ operator, put

$$
P_n(e)=\mathbf1_{[0,e]}(H_n),\qquad
B_{n,\alpha}(e)=P_n(e)M_{n,\alpha}P_n(e).
\tag{1}
$$

For every fixed $n\ge2$ there is a function $\eta_n(e)\to0$ such that, uniformly over the sixteen charges,

$$
\boxed{
\|B_{n,\alpha}(e)(H_n+e^2)^{-1/2}P_n(e)\|
\le\eta_n(e),\qquad
B_{n,\alpha}(e)^2
\le\eta_n(e)^2(H_n+e^2)
\quad\hbox{on }\operatorname{Ran}P_n(e).
}
\tag{2}
$$

In particular (2) supplies the missing rank-four corrected square. It does not assert a pure curvature inverse-energy column touching zero. The regularizer permits the actual proper-child zero transitions identified in [the channel obstruction](rank-three-channel-zero-column.md).

For every fixed integer $m$, the original increasing-rank terminal map consequently satisfies

$$
\boxed{
\|P_NF_N^*M_{\le m,\alpha}F_NP_N\|
=o_m(N^{-1/2}),\qquad
P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N),
\quad 0<a_*<b_*<\infty.
}
\tag{3}
$$

Here $M_{\le m}$ includes every leaf of rank between two and $m$, even beside arbitrary higher-rank cores. A deterministic, sufficiently slowly increasing $m(N)\to\infty$ can also be chosen for (3). No growth rate for that choice is proved. A massive positive eigenmultiplet must carry its leading signed current in leaves above this cutoff; that remaining current is not controlled.

This is a batch-90 derivation, pending independent review. The argument retains the actual first-cut maps, the original finite coherent geometry, mixed connections, complete sources, ordinary physical child Hamiltonians and entire zero kernels. The original finite-mass existence question remains unresolved. No estimate here makes the constants uniform when the intrinsic child rank itself grows.

## Fixed root interface

For each rank up to the fixed rank under discussion, choose its original admissible floor once. Write $P_{0,n}=\mathbf1_{\{0\}}(H_n)$ and $P_{+,n}=I-P_{0,n}$. On one reduced rank-$n$ form vector use the notation

$$
a_u=\|H_n^{1/2}u\|,\qquad n_u=\|u\|,
\qquad \rho=(1+r^2)^{1/2}.
\tag{4}
$$

The actual grouped first-cut contraction $F_n$ has canonical charge $T_n$, self-adjoint connection $K_n$, original bounded squeeze $C_n$, and corrected residual $e_n$:

$$
(T_n-K_n)F_n-F_nQ_n=e_n,
\qquad
\mathfrak q_s[F_nu]^{1/2}+\|B^{-1}F_nu\|
\le C_n a_u,
\qquad u=P_{+,n}u.
\tag{5}
$$

The canonical product retains both proper children and the free center. The subscript $s$ denotes this complete product. All charge directions are suppressed in formulas when the same direction is used on both sides. Every constant in this section is allowed to depend on the fixed rank and original floors.

The stronger one-root normal argument in [the rank-three reduction](rank-three-regularized-column-reduction.md) applies at arbitrary fixed rank. Its extra fast row uses only $\|E_\alpha J\|_{\rm rms}\le C_n\delta_bB^{-3/2}$, the actual slow form, and the restricted normal form controlling $\delta_bv$, its ordinary gradient and $B^{1/2}v$. Here $\delta_b^2$ is the sum of the proper-child quartics. Testing the slow form with $B^{-3/2}$ and the actual normal equation at weight $s=1$ gives

$$
\|B^{1/2}w[u]\|+\|\nabla_bw[u]\|
+\|\delta_bw[u]\|+\|\rho_\oplus^{1/2}d[u]\|
\le C_n a_u.
\tag{6}
$$

The removed common band has its genuine positive fast gap, and its original cutoff derivatives have order $B^{-1}$. These pay the same estimate for that band. The fast-tail test retains its potential term. The compact-line calculation transfers to the original Gaussian with its unchanged rapidly decaying columns and first derivatives. None of these steps requires a free proper child or a vanishing common-fast curvature.

Substitution into the complete normal, tail, scalar and core terms of [the original current error](normal-curvature-threshold-error.md) therefore gives the exact reduced form identity

$$
\boxed{
P_{+,n}M_nP_{+,n}
=\frac{i}{3}[Q_n,C_n^+]
+P_{+,n}F_n^*M_sF_nP_{+,n}+R_n^{\rm root},
\qquad
|R_n^{\rm root}[u,v]|\le C_n a_ua_v,
}
\tag{7}
$$

where $C_n^+=P_{+,n}C_nP_{+,n}$. Every interacting child multiplier stays in $M_s$. The retained root core is included in $R_n^{\rm root}$ using reduced Hardy. The exact normal-leg formula and (6) also give

$$
|C_n^+[u,v]|
\le C_n\left(
a_u(a_vn_v)^{1/2}+(a_un_u)^{1/2}a_v
\right).
\tag{8}
$$

These statements concern one original root on a reduced physical input. They are not inserted as a reduced estimate on an unprojected forced child coefficient.

The local complete residual calculation retains radius order $3/2$. Its weighted all-form version, obtained by inserting the output weight before summing its radially local kernels, is

$$
\|B^t e_nu\|
\le C_{n,t}\left(
\|\rho^{t-3/2}Q u\|_{\rm rms}
+\|\rho^{t-3/2}u\|\right),
\qquad 0\le t\le3/2.
\tag{9}
$$

The intrinsic row, common diagonal, original fast tail, decoration, geometric discard and fixed transition are all retained as in [the complete first-cut source](first-cut-ground-current.md#complete-corrected-first-cut-source). The general-rank common diagonal uses the same quartic slow-form estimate, with a fixed-rank constant. Reduced Hardy at exponent one and interpolation may be used in (9), but no derivative of $e_nu$ is required.

## Whole-kernel column and its available moment

The [improved threshold theorem](binary-improved-threshold-inverse.md#stronger-exterior-input-and-whole-kernel) proves $\rho^sP_{0,n}\in\mathcal B$ for every $s<7/2$ at every fixed rank. This is an improvement of the earlier $s<5/2$ whole-kernel statement, not merely an improvement for reduced vectors. The kernel is finite dimensional. The ordinary shell graph hierarchy assigns cost one to a coordinate and one-half to a momentum or curvature letter.

With $f_n=r^2/2$, define

$$
\mathcal B_n=
\frac{H_nf_nP_{0,n}-P_{0,n}f_nH_n}{3i},
\qquad
J_n^0=
\frac{Q_nf_nP_{0,n}-P_{0,n}f_nQ_n}{3i}.
\tag{10}
$$

The first operator is bounded, self-adjoint and even; the second is bounded, self-adjoint and odd. The exact whole-kernel Ward identity gives

$$
M_n-P_{+,n}M_nP_{+,n}=i[Q_n,\mathcal B_n],
\qquad \mathcal B_n=\{Q_n,J_n^0\}.
\tag{11}
$$

The second equality uses $Q_nf_nP_{0,n}=[Q_n,f_n]P_{0,n}$ and $Q_nP_{0,n}=0$. It is valid as a graph form. The zero diagonal of $M_n$ is exactly zero.

The columns of $H_nf_nP_{0,n}$ have graph cost at most $3/2$. They therefore have position norm weight $3/2$ and an unweighted ordinary derivative: their required costs are at most three and two, both below $7/2$. The columns of $Q_nf_nP_{0,n}$ have cost one and satisfy the same properties with room to spare. Consequently all finite columns used below satisfy

$$
\|\langle x\rangle^{3/2}\Phi\|
+\|\nabla_x\Phi\|<\infty.
\tag{12}
$$

A finite operator $G=\Phi g\Phi^*$ of this kind preserves radius weights $|s|\le3/2$, including when tensored with arbitrary spectator centers. For the first graph, center derivatives remain on the input. Directly in the finite-column formula,

$$
\|B^{-3/2}\nabla(Gz)\|
\le C_G\left(
\|B^{-3/2}\nabla z\|+\|B^{-1}z\|\right).
\tag{13}
$$

For an internal derivative, pair the input with $B\Phi$, using its first moment, and differentiate the fixed output column. For a spectator derivative, use the bounded conjugation $B^{-3/2}GB^{3/2}$ and keep that derivative on $z$. Thus (13) makes no derivative-free assertion about arbitrary oscillatory center coefficients.

## Actual finite-forest connection lemma

The following interface is the geometric step needed for the induction. It is stronger than applying a spectral norm estimate to a forced child. Let $D_s$ be a fixed finite recursive correction on the proper children, made from the original gated squeezes, original analysis/synthesis maps, and even finite operators satisfying (12). At every physical rank use the same correction and the same original map on every occurrence of that rank. Suppose the recursion is a function of the current physical child module, not of its ancestor label.

For actual reduced root inputs $u,v$, the complete connection then satisfies: for every $\epsilon>0$ there is $C_{n,\epsilon}$ such that

$$
\boxed{
\left|\langle F_nu,i[K_n,D_s]F_nv\rangle\right|
\le\left(\epsilon n_u+C_{n,\epsilon}a_u\right)a_v.
}
\tag{14}
$$

The adjoint bound is obtained by exchanging the two inputs. Equation (14) is not claimed for an arbitrary bounded even $D_s$. Its finite actual construction and shared future are essential.

Here is the full asymmetric bookkeeping. Use the finite [coherent partition cover](fixed-rank-coherent-cover.md) only to localize this bounded commutator form. Its scalar profiles may be fixed at any finite logarithmic length. No profile is inserted as a source in a charge equation. On an active continuation region, the child being compared has radius at least a fixed multiple of total $B$, and the original maps reach the common persistent module. The actual all-form allocation, with its scalar squared-gradient cost, gives on every such prefix $Z_u,Z_v$

$$
\begin{gathered}
\|Z_u\|\le C n_u,\quad
\mathfrak q[Z_u]^{1/2}+\|B^{-1}Z_u\|\le C_{\rm par}a_u,\\
\|B^{-3/2}\nabla Z_u\|\le C_{\rm par}a_u,
\end{gathered}
\tag{15}
$$

and the same assertions with $u$ replaced by $v$. The last line follows from the canonical scalar form identity at weight $B^{-3/2}$; its Yukawa loss costs $\|B^{-1}Z_u\|^2$. Applying the original first-graph estimate at this weight and then (13) proves (15) with any complete fixed future correction on the differentiated leg. This uses only one ordinary derivative.

On a deep common persistent module, the complete center reference is multiplication in the external centers and labels, with the retained block gradings. The future is the same even operator on every compatible history. Therefore the paired reference commutator is exactly zero. In particular, a rank-four $3+1$ history and a $2+2$ history approaching the same persistent rank-two block both retain the same full $D_2$ there. They are not assigned different terminal vacua before this cancellation. On a persistent rank-three block all compatible copies retain the same full $D_3$.

The actual [common-module kernel](fixed-partition-cluster-connection.md) differs from that reference by $C_{\rm past}\delta/B$, plus $B^{-5/2}$ and $B^{-3}\nabla$ rows. Its leading two-leg contribution is at most $C_{\rm past}\delta n_u a_v$, placing the inverse radius on the input $v$. In the derivative row, split $B^{-3}$ into two $B^{-3/2}$ weights and use (15). The mass row splits into weights one and $3/2$. Both cost $C_{\rm par}a_ua_v$. The leading constant uses the fixed derivative-free norm of the future; it is independent of later comparison-profile derivatives.

For an external raw squeeze, the central retained-to-squeeze matrix element is zero with the full Clifford insertion: either its bosonic Euler mean is zero or fast fermion parity is opposite. The actual kernel comparison, including the genuine slow-coordinate flow, gives the same strict mass and derivative rows. Its original Gram remainders and reconstruction defects must still be retained. If $d_u,d_v$ denote those actual defects, their bounds needed here are

$$
\begin{aligned}
\|d_u\|&\le C_{\rm par}(a_u+(a_un_u)^{1/2}),\\
\|\mathbf1_{B>S}B^{-1}d_v\|
&\le C_{\rm par}(S^{-3/2}+S^{-1}+S^{-1/2})a_v.
\end{aligned}
\tag{16}
$$

For the first line, the full normal/band/discard budget is $O(a_u^2+a_un_u)$ by (15) and interpolation. For the second, the original weighted normal and tail bounds retain respectively $S^{-3}\mathfrak q[Z_v]+\|B^{-2}Z_v\|^2$ and $S^{-4}\mathfrak q[Z_v]+\|B^{-3/2}Z_v\|^2$. On $B>S$, their mass norms are at most $S^{-1}a_v$ and $S^{-1/2}a_v$. This proves the displayed estimate without using $n_v$.

The output defect pairs with the inverse-radius input, so costs $C(a_u+(a_un_u)^{1/2})a_v$. The input defect pairs with the bounded output and costs the second line of (16) times $Cn_u$. On $B\le S$, both actual input legs have norm at most $C_Sa_u,C_Sa_v$ by the radius-one bound. Hard-gated endpoint-radius comparison makes this a genuine compact two-leg estimate. Smooth radial localization adds only energy-order errors. Thus no large unweighted norm of $v$ enters the compact part.

The finite-column terms require separate treatment because their kernels are nonlocal in a child coordinate. If such a term remains inside a persistent block, retain it in the full common future before the reference cancellation. If that block is external at the present comparison stage, its radius is at least $\kappa B$. On a fixed external-center shell $L\asymp R$, its actual input column has $|x|\ge c_\kappa R$. With any fixed $1<\beta\le3/2$, (12) gives

$$
\|\mathbf1_{|x|>c_\kappa R}\Phi\|\le C R^{-\beta},\qquad
\|B\mathbf1_{|x|>c_\kappa R}\Phi\|
\le C R^{1-\beta}.
\tag{17}
$$

Hence $\|G\chi_{\rm external}z\|\le C_\kappa\|B^{-1}z\|$ on the buffered actual stage. Place the connection's inverse radius on the opposite physical leg. The resulting external finite-column pairing is $O(a_ua_v)$; the other orientation follows by taking the adjoint before applying the estimate. No finite column is assigned the hard support of the input.

The same column argument pays finite-column localization commutators. On a deep center shell, subtract the scalar profile at $x=0$; its variation is at most $C|x|/R$ and its central value commutes with $G$. The first column moment pays that variation. The tails are (17), not a false local-kernel bound for $G$. Their dyadic sum is bounded by $\|L^{-1}w\|$, because $\sum_R R^{-2(\beta-1)}<\infty$. The genuine center derivative from slow-coordinate Taylor stays on $w$ and is paid by its center form. This is the same column/adjoint mechanism as [finite-column transport](first-cut-finite-column-transport.md), with moment $\beta>1$ and an unweighted column derivative in place of its stronger sufficient hypothesis. Original fixed core rows are handled by their separate compact physical-radius estimate.

For the original local kernels, the coherent scalar second jet gives the existing order-$B^{-2}$ or stronger commutator errors, which pair as $O(a_ua_v)$. Finite words are expanded with their exact analysis/synthesis factors before these comparisons: every reconstruction defect is on an actual prefix input, and every surviving finite column is treated by (17). No normal-energy bound is applied to an arbitrary future-corrected vector. Nonlocal finite-column spill, the original gates, the mixed-label kernels and both orientations are therefore included.

Summing the finite cover gives, before its geometric choices,

$$
\begin{aligned}
|\langle F_nu,i[K_n,D_s]F_nv\rangle|
\le{}&C_n\sum_k D_k\delta_k\,n_ua_v
+C_{\rm par}S^{-1/2}n_ua_v\\
&+C_{{\rm par},S}\bigl(a_u+(a_un_u)^{1/2}\bigr)a_v.
\end{aligned}
\tag{18}
$$

As in the coherent kernel theorem, each $D_k$ depends only on earlier collars and the fixed correction norm. Choose the widths successively, then $S$, and finally use $(a_un_u)^{1/2}\le\tau n_u+(4\tau)^{-1}a_u$ with a sufficiently small fixed $\tau$. This proves (14). The profiles only partition a bounded commutator, so no logarithmic localization source or energy-dependent choice of width is hidden in the argument.

## Recursive bounded-current normal form

Set the rank-one quantities to zero. Assume the normal form has been constructed at every smaller rank. Let $D_s$ be the ordinary sum of their even bounded corrections on each proper-child product, and let $R_s$ be the graded sum of their odd remainders. Define

$$
\boxed{
D_n=\mathcal B_n+\frac13C_n^+
+P_{+,n}F_n^*D_sF_nP_{+,n}.
}
\tag{19}
$$

The exact two-leg transfer through (5), combined with (7) and (11), gives

$$
\begin{aligned}
M_n&=i[Q_n,D_n]+R_n,\\
R_n={}&R_n^{\rm root}+P_{+,n}F_n^*R_sF_nP_{+,n}
+P_{+,n}F_n^*i[K_n,D_s]F_nP_{+,n}\\
&+iP_{+,n}\left(e_n^*D_sF_n-F_n^*D_se_n\right)P_{+,n}.
\end{aligned}
\tag{20}
$$

This is an identity of physical graph-continuous forms. In particular $R_n=P_{+,n}R_nP_{+,n}$; whole-parent zero couplings are in the bounded current (11).

The class of $D_n$ used in the connection lemma is closed. Expanding $P_{+,n}=I-P_{0,n}$ in (19) writes $D_n$ as an original squeeze, an actual pullback of the smaller finite forest, and finitely many even finite-column repairs. The new finite columns lie in the span of $P_{0,n}$ and $T_n^{\rm b}P_{0,n}$, where $T_n^{\rm b}=C_n/3+F_n^*D_sF_n$. Radius-weight transport gives their $3/2$ moment. The finite-word first graph and the whole-kernel ordinary graph give their unweighted derivative. Thus they satisfy (12). Unrolling this finite recursion expresses $D_n$ as a sum of original-prefix pullbacks of a single squeeze or a single finite repair at each node. No finite ground projection is inserted into an input prefix on which the actual normal estimate is used. Every occurrence of a rank uses precisely this same fixed physical operator, establishing the shared-future rule rather than assuming unrelated corrected modules coincide.

For the source term in (20), use output weight one in its first orientation and weight $1/2$ in its second. Equations (5), (9), weighted boundedness of $D_s$, and $\|\rho^{-1/2}u\|\le C(a_un_u)^{1/2}$ give

$$
\begin{aligned}
|\langle e_nu,D_sF_nv\rangle|
&\le C\bigl(a_u+(a_un_u)^{1/2}\bigr)a_v,\\
|\langle D_sF_nu,e_nv\rangle|
&\le C(a_un_u)^{1/2}a_v.
\end{aligned}
\tag{21}
$$

No unweighted $n_v$ factor is introduced. By Young's inequality these are infinitesimal in the output norm relative to an input energy norm. The same is true of (14).

The induction therefore proves the stable remainder statement

$$
\boxed{
\forall\epsilon>0\quad\exists C_{n,\epsilon}<\infty:
\quad |R_n[u,v]|
\le\left(\epsilon n_u+C_{n,\epsilon}a_u\right)a_v,
\qquad u,v\in D(q_n),
}
\tag{22}
$$

and its adjoint bound. For whole inputs the zero projections are understood in $R_n$; their removal cannot increase $a$ or $n$. The smaller-rank terms amplify to arbitrary entangled products by Cauchy--Schwarz and Hölder. The finite number of children changes only the fixed-rank constants, and the actual reduced allocation (5) then preserves (22). The base case is the energy-form remainder at rank two. This proves the exact normal form (20) at all fixed ranks.

## Second decomposition of the bounded current

The norm of $D_n$ alone would not suffice after regularization. Its recursive construction has the additional decomposition

$$
D_n=A_n+\{Q_n,J_n\}+S_n.
\tag{23}
$$

Here $A_n$ is bounded, self-adjoint and even, $J_n$ is bounded, self-adjoint and odd, while $S_n$ is a self-adjoint graph-continuous form. Boundedness of $S_n$ on the whole Hilbert space is not asserted.

On each canonical product, $A_s,S_s$ are ordinary sums and $J_s$ is the graded sum. Consequently the free-center charge anticommutes with $J_s$, and the cross-child anticommutators cancel. The exact recursion is

$$
\begin{aligned}
A_n&=\frac13C_n^++P_{+,n}F_n^*A_sF_nP_{+,n},\\
J_n&=J_n^0+P_{+,n}F_n^*J_sF_nP_{+,n},\\
S_n&=P_{+,n}\Bigl(
F_n^*S_sF_n+F_n^*\{K_n,J_s\}F_n
+e_n^*J_sF_n+F_n^*J_se_n\Bigr)P_{+,n}.
\end{aligned}
\tag{24}
$$

It follows by substituting the smaller decompositions into (19) and using $T_nF_n=F_nQ_n+K_nF_n+e_n$. Both source signs in the anticommutator are plus. No second charge is applied to the residual.

The following bounds close under (24):

$$
\boxed{
\begin{aligned}
|A_n[u,v]|&\le C_n\left(
a_u(a_vn_v)^{1/2}+(a_un_u)^{1/2}a_v\right),\\
|\langle u,J_nu\rangle|&\le C_n a_un_u,\\
|S_n[u,v]|&\le C_n(a_u+n_u)a_v.
\end{aligned}
}
\tag{25}
$$

For $A_n$, use (8) and actual reduced allocation. For $J_n^0$, the form is bounded by $Ca_un_u$ because $f_nP_{0,n}$ is bounded; the proper-child part follows by allocation and tensor Hölder. The operators $J_n$ preserve radius weights through $3/2$ by their finite recursion and whole-kernel moments.

For the anticommutator in $S_n$, the complete connection has inverse-radius order on both original legs. Place that inverse radius on $v$ in each term, using weighted boundedness of $J_s$. This costs $Cn_ua_v$ and requires no reference cancellation. Its two source terms have the bound (21) with $D_s$ replaced by $J_s$. Finally $(a_un_u)^{1/2}\le(a_u+n_u)/2$, and the smaller $S_s$ class is preserved by finite product amplification and (5). This proves (25). The formula defines legitimate pullbacks of forms using the actual canonical form allocation.

## Regularized column

Fix $n$, and abbreviate

$$
P=\mathbf1_{(0,e]}(H_n),\qquad
G=P(H_n+e^2)^{-1/2}.
\tag{26}
$$

The input $P$ has $(a,n)\le(\sqrt e,1)$, while $G$ has $(a,n)\le(1,e^{-1})$. Equations (25) and Hermitian polarization give

$$
\begin{array}{c|cc}
&\|P(\,\cdot\,)P\|&\|P(\,\cdot\,)G\|\\ \hline
A_n&Ce^{3/4}&C(1+e^{1/4})\\
J_n&C\sqrt e&\text{not required}\\
S_n&C\sqrt e&C.
\end{array}
\tag{27}
$$

Since $Q_n$ preserves its own spectral interval, $\|Q_nP\|\le\sqrt e$ and $\|Q_nG\|\le1$. On these bounded compressions, $[Q_n,\{Q_n,J_n\}]=[H_n,J_n]$. Therefore (23), (27) imply

$$
\begin{aligned}
\|P\,i[Q_n,A_n]G\|&\le C\sqrt e,\\
\|P\,i[H_n,J_n]G\|&\le C\sqrt e,\\
\|P\,i[Q_n,S_n]G\|&\le C\sqrt e.
\end{aligned}
\tag{28}
$$

The second line uses $\|H_nG\|\le\sqrt e$ and $\|G\|\le e^{-1}$. These are ordered compressed form identities; they do not require $S_n$ to be bounded or a spectral projection to preserve a position weight.

The remainder (22) has a stronger positive-input extension:

$$
\|P R_n\mathbf1_{(0,h]}(H_n)H_n^{-1/2}\|
\le\epsilon+C_{n,\epsilon}\sqrt e,
\qquad 0<h\le e.
\tag{29}
$$

It is obtained first on positive intervals bounded away from zero and then by the uniform energy-space bound. In particular it applies with the input replaced by $G$. Taking $e\downarrow0$ and then $\epsilon\downarrow0$ in (20), (28)--(29) proves the positive-output, positive-input part of (2).

The whole-parent zero terms are supplied by the actual Ward identity:

$$
\|P_n(e)M_nP_{0,n}\|\le C_ne^{3/2},\qquad
\|P_{0,n}M_nP H_n^{-1/2}\|\le C_ne,
\qquad P_{0,n}M_nP_{0,n}=0.
\tag{30}
$$

The regularized zero input costs only $e^{-1}$, so its contribution is $O(\sqrt e)$. Adding both zero orientations proves the full column (2). Its square follows by conjugating the positive square of that bounded column by $(H_n+e^2)^{1/2}$ on $\operatorname{Ran}P_n(e)$. No stronger pure inverse column for $M_n$ has been inferred from (29), which concerns only the remainder after its exact bounded current.

## Actual terminal insertion at fixed child rank

Fix $m$ before sending the external rank $N$ to infinity, and put $\eta_{\le m}(e)=\max_{2\le n\le m}\eta_n(e)$. On each actual terminal pattern, let $H_{\le m}$ be the sum of the ordinary Hamiltonians of leaves of ranks two through $m$, and let $p_*\le N/2$ be their largest possible count. Every other physical child and every free center remains a spectator.

Before total-energy compression, the graded odd child curvatures anticommute. Thus (2) gives

$$
\|\mathbf1_{[0,e]}(H_{\le m})M_{\le m,\alpha}
\mathbf1_{[0,e]}(H_{\le m})\|
\le\eta_{\le m}(e)\sqrt{e+p_*e^2}.
\tag{31}
$$

The accumulated proper-child-zero debit is $p_*e^2$, with the same vanishing prefactor. It is $O(e)$ when $p_*=O(N)$ and $e\asymp N^{-1}$.

The actual canonical terminal charge obeys $T_\alpha^2\ge H_{\le m}$ and strongly commutes with $H_{\le m}$. Applying the complete dominating-charge insertion exactly as in [the trimer theorem](trimer-mass-current-column.md#complete-source-insertion), with the signed envelope constant for this fixed finite set of ranks, yields

$$
\boxed{
\begin{aligned}
\|PF^*M_{\le m,\alpha}FP\|
\le{}&\eta_{\le m}(c^2E)
\sqrt{c^2E+p_*c^4E^2}\\
&+C_{m,c}\sqrt{p_*}
\left(r_E+\frac{r_E^2}{\sqrt E}\right),
\end{aligned}
}
\tag{32}
$$

where $c>1$ is fixed, $P$ is supported in $(0,E]$, and $r_E=\|(T_\alpha F-FQ_{N,\alpha})P\|$ is the full canonical source. All high-rank spectator charges remain in the dominating charge during the insertion. A right multiplet involution is paid by the same positive form sandwich.

For the unchanged original floor $R_N=C_*(N)N^{227/14}$, $C_*(N)\to\infty$, the established source is $r_N=o(N^{-3/2})$ and the complete physical current error is $o(N^{-1/2})$. Take $P=P_N$ and $E=b_*/(2N)$ in (32). Its first term is $o_m(N^{-1/2})$ and its source remainder is $o_m(N^{-1})$, proving (3). The fixed intrinsic floors used to establish (2) do not change with this external forest floor.

For a normalized actual eigenmultiplet in the massive window, the unchanged physical Ward/current identity therefore forces, for every fixed $m$,

$$
\boxed{
\operatorname{Re}\langle\eta_N\Gamma_\alpha,
M_{>m,\alpha}\eta_N\rangle
=\frac{q_N}{3}+o_m(q_N),
\qquad q_N=\sqrt{\varepsilon_N},\qquad
\eta_N=F_N\Psi_N.
}
\tag{33}
$$

For $m=4$ this is the necessary rank-at-least-five leaf current. More generally it concerns all bounded-rank leaves on every actual label, not merely patterns entirely composed of small children. No norm-capture hypothesis is used, and the omitted signed current retains the root core and every other higher-rank core.

## Slow diagonal cutoff and limitation

For the fixed massive window, let $b_m(N)$ be the proved upper bound for $N^{1/2}\|P_NF_N^*M_{\le m,\alpha}F_NP_N\|$, maximized over the sixteen charges. Equation (32) gives $b_m(N)\to0$ for each fixed $m$. Choose increasing integers $N_j\ge j$ so that $b_j(N)\le1/j$ for every $N\ge N_j$, and put $m(N)=j$ on $N_j\le N<N_{j+1}$. Then

$$
\boxed{
m(N)\longrightarrow\infty,\qquad
\|P_NF_N^*M_{\le m(N),\alpha}F_NP_N\|
=o(N^{-1/2}),
}
\tag{34}
$$

and (33) holds with this deterministic cutoff. The choice uses the proven finite-rank moduli and envelope constants; it is not an energy-dependent change to the geometric parameters inside a fixed-rank proof. No explicit growth rate for $N_j$ or $m(N)$ is available.

The conclusion is escape of the necessary signed terminal current to unbounded child rank. It is not a lower bound on the norm carried by those labels, a uniform exclusion at $e\asymp1/n$, or an existence theorem for positive eigenstates. The original question requires control of precisely this still-growing-rank contribution, or a construction of exact eigenstates. Neither is supplied here.

## Provenance

The unit entry was reread in full for batch 90, and the published rank-three result was inspected before continuation. One focused helper developed the general reduced-root normal estimate, checked the recursive form algebra and its two input orientations, and clarified the finite-column graph requirements. The route lead developed the asymmetric bounded-commutator lemma, assembled the fixed-rank induction, and inserted the result into the original massive-band current. The updated whole-kernel moment source is used explicitly; its older weaker predecessor is not treated as the final available range.

Only this new own-unit note is written. No older proof, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The Markdown style skill is applied. Unchanged proofs are used at their stated interfaces without a broad independent audit. All new mathematical conclusions await independent review.
