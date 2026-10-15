# Recursive deformation jet

Date: 2026-10-16. Batch: 045. Status: a constructive analytic induction step, conditional on the selected support compatibility stated below. It preserves the same previously fixed child maps, handles every finite derivative order, and constructs the new map by an ambient blend of unaligned direct products. The new deduction awaits independent review. The [entry](../ENTRY.md) was read in full.

## Statement and geometric input

Fix a finite target rank \(N\). Freeze a finite scalar-cluster cover, its nested shape and fast margins, and all parameter-independent smooth weights before the following analysis. At every selected fine test partition \(\mathcal R\), assume the geometric support construction supplies these properties on its noncommuting fine base and a slightly larger normal collar:

1. Every active target partition and every active intermediate child partition or alignment reference coarsens \(\mathcal R\). The intrinsic coarse flag on the fine base is exactly its grouped fine flag.
2. Every intermediate node containing at least two final blocks has radius \(r_v\ge c_N\rho\). Its ordinary-dilation coercive or compact branch is absent on the selected low-potential collar. The final children retain their entire previously fixed maps.
3. The real coordinate changes and their normal Taylor segments stay inside the frozen margins. Their differentiated normal-coordinate estimates hold at every fixed finite order. Slow weights have \(D^j\chi=O(\rho^{-j})\); fast and potential transition weights are constant on a smaller low-potential collar and have uniformly bounded finite derivatives elsewhere.
4. Every inherited partial alignment vanishes on the whole fine base. This follows from its defining equation and uniqueness only when its source and reference branches have the same value there; it is part of the support-and-restriction input, not a consequence of bounded map corrections.

These are support compatibility requirements. The companion [simultaneous support construction](simultaneous-cluster-support.md#actual-ambient-blend) supplies the exact shared base value, tangent identity, and vanishing of the inherited alignment parameters. Its [universal test collar](simultaneous-cluster-support.md#universal-test-collar-after-construction) is chosen after the actual family and its margins are frozen. The earlier [fixed-rank cover](fixed-rank-cluster-cover.md) and [partition-refinement overlap](partition-refinement-overlap.md) identify the underlying geometry and intermediate-node threshold test. The present note proves the analytic consequence; it does not infer support compatibility from a generic finite cover.

Suppose all proper children already have their actual same-map ungauged joint charge theorem, uniformly over arbitrary spectators. Require, on one rank-dependent parameter disk,

$$
\delta_{m,s}(B)=\Phi_s^{(m)}(B)-e^sB,
\qquad
\|D^j\delta_{m,s}\|_\infty\le A_{m,j}|s|
\quad\text{for every finite }j\ge0.
\tag{1}
$$

The constants may depend on \(j,m\) and the frozen geometry. No spatial analyticity or uniform bound as \(j\to\infty\) is assumed. The rank-two explicit construction and the finite formulas for the fixed rank-three and rank-four maps can be differentiated to all finite orders; the calculus below specifies the estimates needed when those formulas contain alignment and blending. Their exact selected-base restrictions remain governed by the geometric input above.

The induction constructs a single \(\Phi_s^{(N)}\), with all children unchanged, satisfying (1) at rank \(N\), the refinement invariant below on every selected fine test collar, and

$$
\begin{aligned}
\sup_{|s|<s_N}\sum_\alpha
\|Q_{N,\alpha}(s)u\|^2
&\le C_N\bigl(q_N^{\rm ung}[u]+C_N\|u\|^2\bigr),\\
|q_{N,s}^{\rm ung}[u]-q_N^{\rm ung}[u]|
&\le C_N|s|\bigl(q_N^{\rm ung}[u]+C_N\|u\|^2\bigr).
\end{aligned}
\tag{2}
$$

Here \(Q_{N,\alpha}(s)\) is the actual differential charge of the constructed map. The forms have the original ungauged joint charge domain, and the charges are bounded holomorphic maps from that domain to \(L^2\). The constants are independent of child angular labels and spectator representations. This is a finite-rank induction step under the stated support input, not an assertion of estimates uniform in rank.

## Invariant modulo a controlled gauge

On a fine collar write

$$
X=b+Y,\qquad b=C+\bigoplus_{a\in\mathcal R}B_a,
\qquad Y\in N_b,\quad |Y|<K,\quad \rho=|C|.
\tag{3}
$$

The coarse gaps are bounded below by a fixed multiple of \(\rho\), and \(\sum_a|B_a|\le\epsilon\rho\). Thus \(|X|\asymp\rho\), including all noncommuting final children. Use the true-normal projector and scalar-normal isometry

$$
S_b=L_b^*L_b\asymp\rho^2I,\quad
\Pi_b=I-L_bS_b^{-1}L_b^*,\quad
T_b:N_C\longrightarrow N_b.
\tag{4}
$$

The direct fine prescription is

$$
D_s(b+Y)=b_s+\mu W_sY,\quad
b_s=\lambda C+\bigoplus_a\Phi_s^{(n_a)}(B_a),\quad
W_s=T_{b_s}T_b^*,\quad
\lambda=e^s,\ \mu=e^{-s/2}.
\tag{5}
$$

Let \(\mathfrak m_{\mathcal R}\) be the fine off-block color space. A branch \(F_s\) satisfies the invariant if, in this real source chart,

$$
F_s=\exp(\operatorname{ad}K_s)(D_s+E_s),
\qquad K_s\in(\mathfrak m_{\mathcal R})_{\mathbb C},
\tag{6}
$$

with the conventional factor of \(i\) incorporated in \(K_s\), and

$$
\begin{gathered}
K_s(b,0)=E_s(b,0)=0,\qquad K_0=E_0=0,\\
|K_s|\le G_0|s||Y|/\rho,
\qquad |E_s|\le E_0^{\#}|s||Y|/\rho,\\
\|D^jK_s\|\le G_j|s|/\rho,
\qquad \|D^jE_s\|\le E_j|s|/\rho
\quad(j\ge1).
\end{gathered}
\tag{7}
$$

Derivatives are ambient derivatives in uniformly controlled real charts. In particular, a derivative in a bounded nonhomogeneous leaf does not receive an additional inverse radius. The symbol \(E_0^{\#}\) is a numerical bound, distinguished from the identically zero error at parameter zero.

Equation (7) includes the exact common-base value \(F_s(b)=b_s\) and all its tangent derivatives, including the complete final-child tangent maps. Its normal first jet obeys

$$
\Pi_{b_s}DF_s(b)Z
=\mu W_sZ+O(|s|/\rho)Z,
\qquad Z\in N_b.
\tag{8}
$$

The derivative of \(K_s\) contributes a target orbit vector and is killed by \(\Pi_{b_s}\). An unaligned or partially aligned ambient derivative can have an additional nondecaying orbit term. The invariant does not assert that this ambient term itself satisfies the bound for \(E_s\).

## Finite derivative calculus

All operations below take place on a fixed fast width. Zeroth-order estimates for a coordinate shift alone are insufficient; the differentiated estimates in the geometric input are used explicitly.

For sequences \(p_j,m_j\), define the finite Faà di Bruno polynomial

$$
\mathfrak B_j(p;m)=
\sum_{\pi\in\mathcal P_j}p_{|\pi|}
\prod_{A\in\pi}m_{|A|},\qquad
\mathfrak B_0(p;m)=p_0.
\tag{9}
$$

Thus \(\|D^j(f\circ h)\|\le\mathfrak B_j(p;m)\) if the corresponding jets of \(f,h\) are bounded by \(p,m\). Products use
\(\|D^j(fg)\|\le\sum_{\ell=0}^j\binom j\ell p_\ell m_{j-\ell}\).
These formulas supply explicit constants for each fixed order, with no unspecified infinite derivative norm.

The shifted-child term is particularly important. If the real source change satisfies

$$
|h|\le d_0|Y|^2/\rho,\qquad
\|D^jh\|\le d_j/\rho\ (j\ge1),\qquad
\|D^jB\|\le M_j\ (j\ge1),
\tag{10}
$$

then the exact identity

$$
\delta_s(B+h)-\delta_s(B)
=\int_0^1D\delta_s(B+th)[h]\,dt
\tag{11}
$$

gives an anchored error of the class (7). Put
\(A_j^+=A_{j+1}\), \(\widehat M_j=M_j+d_j/R_0\),
\(\widetilde d_0=K^2d_0\), and \(\widetilde d_j=d_j\) for \(j\ge1\). Its order-\(k\) bound is explicitly

$$
\|D^k(\delta_s(B+h)-\delta_s(B))\|
\le\frac{|s|}{\rho}
\sum_{\ell=0}^k\binom k\ell
\mathfrak B_\ell(A^+;\widehat M)\widetilde d_{k-\ell}.
\tag{12}
$$

The value bound before replacing \(|Y|\) by \(K\) is
\(A_1d_0|s||Y|^2/\rho\). The same formula applies to a linear vanishing shift with \(|Y|\) in place of \(|Y|^2\). Only the correction \(\delta_s\) appears here: the uniform linear part is combined with the coordinate identity first. Otherwise the necessary factor \(|s|\) would be absent.

For finite compositions carry the exact reference jets separately. If \(H=P+E\), \(K=Q+G\), then

$$
K\circ H-Q\circ P
=G\circ H+\int_0^1DQ(P+tE)[E]\,dt.
\tag{13}
$$

If radii change by at most a factor \(\kappa\), normal distances by at most \(\Lambda\), and the intermediate segment remains in the chart, the output error constants can be chosen as

$$
\begin{aligned}
e'_0&=\kappa\Lambda g_0+q_1e_0,\\
e'_k&=\kappa\mathfrak B_k(g;h)
+\sum_{\ell=0}^k\binom k\ell
\mathfrak B_\ell(q^+;p+|s_*|e/R_0)\widetilde e_{k-\ell},
\end{aligned}
\tag{14}
$$

where \(q_j^+=q_{j+1}\), \(\widetilde e_0=Ke_0\), and the other \(\widetilde e_j=e_j\). The reference jets themselves satisfy \(p'_k=\mathfrak B_k(q;p)\). Formula (14) uses error jets only through order \(k\). It is a derivative identity for the actual real source-coordinate and analytic reconstruction operations used here; it is not a claim that composition of arbitrary spatially smooth parameter families has a holomorphic parameter continuation.

## Hierarchical direct branch

Consider a target direct product branch and a finer selected test partition. By the support input its intermediate children either contain one final block, whose same complete map is left untouched, or have radius comparable to \(\rho\) and satisfy their already established refinement invariant. Embed each latter child's gauge and error into the target blocks. Its fixed-width normal coordinate is \(O(|Y|)\), and its inverse radius is at most \(C/\rho\), so (7) persists under this embedding and the real source-coordinate change.

For the exact hierarchical product pieces, resolve a fine normal vector as

$$
Z=Y_h+L_bw_h,\qquad
|Y_h|\le C|Z|,\qquad |w_h|\le C|Z|/\rho.
\tag{15}
$$

Every hierarchical fast coordinate has weight \(\mu\), and every source orbit tangent is carried to the target orbit tangent by equivariance. The complete child errors and transports therefore give

$$
DF_{h,s}(b)Z
=\mu Y_h+L_{b_s}(w_h+a_{h,s}Z)+E_{h,s}^{(1)}Z,
\qquad
\|a_{h,s}\|+\|E_{h,s}^{(1)}\|\le C|s|/\rho.
\tag{16}
$$

The target projection uses the exact identity
\(\Pi_{b_s}L_b=-\lambda^{-1}\Pi_{b_s}L_{\delta_s}\), with
\(\delta_s=\bigoplus_a\delta_{n_a,s}\). Hence

$$
\begin{aligned}
\Pi_{b_s}DF_{h,s}(b)Z-\mu W_sZ
={}&\mu(\Pi_{b_s}-W_s)Z
+\frac\mu\lambda\Pi_{b_s}L_{\delta_s}w_h
+\Pi_{b_s}E_{h,s}^{(1)}Z.
\end{aligned}
\tag{17}
$$

Every term has size \(C|s||Z|/\rho\). Finite derivatives of its coefficients have the same weaker inverse-radius bound: each differentiated bounded leaf correction is still accompanied by an external inverse radius. This is valid for several simultaneously noncommuting final children.

Away from the fine base, the homogeneous coordinate geometry gives base shifts \(O(|Y|^2/\rho)\), orbit shifts \(O(|Y|/\rho)\), and differentiated versions of (10). The uniform linear scaling and fast scaling leave geometric errors proportional to \(\mu-\lambda=O(|s|)\). The only nonhomogeneous child evaluation differences are (11). Child errors already represented by (6) are composed as whole errors using (13), rather than differentiated again to recreate their first jets. Thus (12)--(17) give all finite derivatives of the required error after removing the leading target orbit part. The next section removes that part by an actual finite equation.

This proves closure under the finite hierarchy: no child curvature is diagonalized, no internal spectral gap is inverted, and no fresh child map is chosen to fit an overlap.

## Implicit alignment and partial activation

With the real fine source foot fixed, solve the actual equation

$$
L_{b_s}^{\mathsf T}
\left(\operatorname{Ad}_{\exp(i\Omega_s(X))}F_s(X)-b_s\right)=0,
\qquad \Omega_s\in(\mathfrak m_{\mathcal R})_{\mathbb C}.
\tag{18}
$$

The superscript denotes the bilinear continuation of the real transpose. Divide the equation by \(\rho^2\). Its derivative in \(\Omega\) has a uniformly bounded inverse, since it is the normalized external Gram matrix plus a small perturbation. At \(s=0\) the solution is zero. At \(Y=0\), exact restriction gives the solution zero for every small \(s\). Uniqueness therefore gives

$$
\Omega_s(b,0)=0,\qquad
|\Omega_s|\le C|s||Y|/\rho,
\qquad \|D^j\Omega_s\|\le C_j|s|/\rho\quad(j\ge1).
\tag{19}
$$

The disk depends on the uniform inverse and low-order smallness, not on the requested derivative order. All higher derivatives are obtained on the same smaller disk.

Here is one explicit implicit-derivative recursion. Let \(\mathcal A(\omega,x)\) be the normalized left side of (18), let the inverse of \(\mathcal A_\omega\) have norm at most \(L\), and take

$$
\|D_x^j\mathcal A(0,x)\|\le H_j|s|/\rho,
\qquad \|D_x^pD_\omega^q\mathcal A\|\le M_{p,q}\quad(q\ge1).
\tag{20}
$$

After bounding the zeroth-order solution, say by \(c_0|s|/\rho\), the constants for positive derivatives may be chosen recursively as

$$
c_j=L\left[
H_j+M_{j,1}c_0+
\sum_{\substack{p+\sum_{r=1}^{j-1}rm_r=j\\
\sum_rm_r\ge1}}
\frac{j!\,M_{p,\sum_rm_r}}
{p!\prod_r m_r!(r!)^{m_r}}
\prod_{r=1}^{j-1}c_r^{m_r}
\right].
\tag{21}
$$

Choose \(|s_*|/R_0\le1\) when extracting the single factor \(|s|/\rho\) from products. The leading \(\mathcal A_\omega D^j\Omega\) has been removed from the sum. This proves that the implicit step loses no spatial derivative. The sharper value bound in (19) follows from its vanishing on the fine base and the normal derivative bound.

Alignment removes the target orbit term in (16), and (17), (12), and the finite composition estimates prove (7) for the aligned error. Conversely, if (6) already holds, applying its inverse gauge leaves \(D_s+E_s\); the further gauge needed to satisfy (18) is \(O(|s||Y|/\rho^2)\). Its action on \(D_s=O(\rho)\) preserves the error bound. Thus the canonical Gram alignment and the invariant (6) are equivalent for the estimates used here.

An inherited partial activation replaces its parameter by \(\vartheta(X)\Omega_s(X)\). Its value still vanishes on the fine base, and the product rule preserves every finite bound in (19). On a coarser alignment reference, its off-block space at the fine base is a subspace of \(\mathfrak m_{\mathcal R}\); the moving reference flag differs by \(O(|Y|/\rho)\). Its fine residual component is therefore \(O(|s||Y|^2/\rho^2)\), with finite differentiated bounds \(O(|s|/\rho^2)\).

Finite products of such gauges have a small logarithm. The residual part of that logarithm contains either this moving-projector term or a product of two \(O(|s|/\rho)\) parameters. Projecting the logarithm onto the fine off-block space leaves an action of size \(O(|s||Y|/\rho)\) on the ambient tuple; this is absorbed into \(E_s\). Matrix multiplication, logarithm, and exponential have ordinary finite jet bounds from (9). This proves closure under all inherited finite partial alignments, with the invariant's off-block representative restored after each product.

No smooth cutoff is evaluated at a complex target in (18)--(21). The source foot, projector, and cutoff are real source functions. The target equation uses only the already holomorphic child expressions and finite analytic matrix operations. Uniqueness gives the required gauge, spatial, and label covariance.

## Ambient blend identity

Suppose all active branches on a selected fine collar have the same direct reference \(D_s\) and satisfy
\(F_{\nu,s}=\exp(\operatorname{ad}K_{\nu,s})(D_s+E_{\nu,s})\).
Let the real source weights be nonnegative and sum to one. Set

$$
\bar K=\sum_\nu\chi_\nu K_\nu,
\qquad \mathcal R(K)=e^{\operatorname{ad}K}-I-\operatorname{ad}K.
\tag{22}
$$

There is an exact, nonasymptotic identity

$$
\begin{aligned}
\sum_\nu\chi_\nu F_{\nu,s}
&=e^{\operatorname{ad}\bar K}(D_s+\bar E_s),\\
\bar E_s
&=e^{-\operatorname{ad}\bar K}
\left[
\sum_\nu\chi_\nu e^{\operatorname{ad}K_\nu}E_\nu
+\left(\sum_\nu\chi_\nu\mathcal R(K_\nu)
-\mathcal R(\bar K)\right)D_s
\right].
\end{aligned}
\tag{23}
$$

The linear orbit term cancels because \(\sum_\nu\chi_\nu K_\nu=\bar K\). Moreover

$$
\mathcal R(K)=\int_0^1(1-t)e^{t\operatorname{ad}K}(\operatorname{ad}K)^2\,dt.
\tag{24}
$$

Every finite jet of (24) has two factors \(|s|/\rho\), while \(D_s\) and all its fixed-order jets are bounded by \(C_j\rho\). The second term in (23) is therefore \(O(|s|^2/\rho)\) in every finite jet. Its value is \(O(|s|^2|Y|^2/\rho)\). The first term has exactly the error bound (7). Thus the ambient blend itself satisfies the invariant, including on collars where individual branches are only partially aligned. Exact restriction also follows immediately because every \(K_\nu\) and \(E_\nu\) vanishes on the entire fine base.

For explicit recursive constants at order \(m\), use truncated exponential generating polynomials

$$
\mathbf G_\nu(z)=KG_{\nu,0}+\sum_{j=1}^mG_{\nu,j}z^j/j!,\quad
\mathbf E_\nu(z)=KE_{\nu,0}^{\#}+\sum_{j=1}^mE_{\nu,j}z^j/j!,
\tag{25}
$$

and \(\mathbf W_\nu(z)=\sum_{j=0}^m w_{\nu,j}R_0^{-j}z^j/j!\), where
\(\|D^j\chi_\nu\|\le w_{\nu,j}\rho^{-j}\).
Let \(\mathbf D(z)=\sum_{j=0}^md_jz^j/j!\) bound \(\rho^{-1}D^jD_s\), and put

$$
\mathbf G_* =\sum_\nu\mathbf W_\nu\mathbf G_\nu,\qquad
\ell=c_{\rm ad}|s_*|/R_0,\qquad
\mathbf A_\nu=e^{\ell\mathbf G_\nu},\quad
\mathbf A_*=e^{\ell\mathbf G_*}.
\tag{26}
$$

Products and exponentials are truncated after degree \(m\). A valid positive coefficient majorant for the error constants is

$$
\mathbf C=\mathbf A_*
\left[
\sum_\nu\mathbf W_\nu\mathbf A_\nu\mathbf E_\nu
+\frac{c_{\rm ad}^2|s_*|}{2}
\left(\sum_\nu\mathbf W_\nu\mathbf G_\nu^2\mathbf A_\nu
+\mathbf G_*^2\mathbf A_*\right)\mathbf D
\right].
\tag{27}
$$

In particular \(\|D^j\bar E_s\|\le j![z^j]\mathbf C\,|s|/\rho\) for \(1\le j\le m\). The vanishing value estimate follows separately from (23)--(24), before replacing \(|Y|\) by \(K\). This gives a finite algorithm for the constants, not merely a statement that a finite number of operations is harmless.

## Construction and derivative bookkeeping

At the new rank use the unaligned direct normal product map \(F_{\mathcal P,s}\) for each target channel partition \(\mathcal P\), with the already fixed global child maps. Define the single actual ambient map by

$$
\Phi_s^{(N)}(X)
=e^sX+\sum_{\mathcal P}\chi_{\mathcal P}(X)
\bigl(F_{\mathcal P,s}(X)-e^sX\bigr).
\tag{28}
$$

The remaining weight uses ordinary dilation on the coercive complement and compact interior. Channel corrections are extended by zero with their supported weights. No global gauge patch is inserted, and no order of target-rank alignments is chosen. On each low-potential overlap align the whole map (28) by the single fine equation (18) only for analysis.

Each local correction and every fixed finite derivative is bounded by \(A_{\mathcal P,j}^{\rm loc}|s|\). This follows from the bounded fast width, the homogeneous coordinate derivatives, the external Gram inverse, and the lower-rank bounds (1). For global weight derivative bounds \(W_{\mathcal P,j}\), the actual correction constants obey the explicit recursion

$$
A_{N,j}\le
\sum_{\mathcal P}\sum_{\ell=0}^j\binom j\ell
W_{\mathcal P,\ell}A_{\mathcal P,j-\ell}^{\rm loc}.
\tag{29}
$$

The \(A_{\mathcal P,j}^{\rm loc}\) are obtained by the product and composition polynomials (9) from geometric jets and lower actual-map jets of order at most \(j\). The fast and potential cutoffs have uniformly bounded derivatives of every fixed order on their transition support; slow shape derivatives have inverse-radius bounds. Thus (29) applies globally.

There are two separate derivative sequences in this induction. Ordinary-map bounds \(A_{N,j}\) use lower \(A_{m,\le j}\). Refinement error and gauge bounds of order \(j\) use lower error and gauge bounds only through order \(j\), together with lower ordinary-map bounds through \(j+1\) in (12). There is no consumption of a higher error derivative at each new rank. The extra ordinary derivative in (12) is genuine; a statement based only on bounded \(C^j\) data would be false. Carrying (1) for every finite order closes the induction without that fixed-order loss. For older constructions with nested shifted evaluations, each requested order still uses only finitely many higher ordinary derivatives along their fixed finite construction.

The small parameter disk can be chosen using the finite minimum of the child disks and low-order inverse bounds. Since \(\|D\Phi_s^{(N)}-e^sI\|\le A_{N,1}|s|\), the real map is a global diffeomorphism for small real \(s\), by the contraction equation for its bounded Lipschitz correction. Its inverse differential and Jacobian square root have uniform holomorphic coefficient continuations.

This parameter holomorphy uses child maps evaluated at real, parameter-independent source child coordinates, source weights, and finite analytic target reconstruction. It does not analytically continue a spatially smooth cutoff, or apply \(\Phi_s\) to a general complex spatial argument. Neither a spatially holomorphic extension nor a deformation group law is needed.

Fix any allowed fine test collar after the support margins have been frozen. Its active parent direct branches satisfy the hierarchical argument, and every child is the previously fixed same map. Equations (23)--(27) then prove (6)--(7) for (28) on that collar. Since the estimates depend only on its frozen constants, this reasoning applies to every selected test collar, rather than redesigning the new map for one overlap. This is the analytic preservation required by the induction.

## Full ungauged charge graph

The [multi-child normal-form lemma](multi-child-ungauged-normal-form.md) supplies the actual direct reference graph

$$
q_*=\sum_aq_{n_a}^{\rm ung}+t_C^{\rm hor}+t_{\rm orb}+q_{\rm ext},
\qquad
t_{\rm orb}=\tfrac12\|S_b^{-1/2}\eta\,\cdot\,\|^2,
\tag{30}
$$

equivalent to the real local parent graph after a fixed shift. It retains the full coarse orbital covector \(\eta\), all children, and the positive external charge square. It also proves that every actual complex direct charge is bounded \(\mathcal V\to L^2\). This input includes the sum of child curvatures and all triangle cubic terms; the geometric comparison does not replace it.

On an annulus \(R<\rho<2R\), its weighted estimates imply

$$
\|\rho^{-1}\nabla u\|
+\|\rho^{-1}\mathcal F(X)u\|
+\|Yu\|
\le C R^{-1/2}\|u\|_{\mathcal V}.
\tag{31}
$$

The first two bounds follow from the exact averaged charge identity and the linear Yukawa bound \(\|V_F(X)\|\le C\rho\), with weighted localization; the last uses the external oscillator estimate. The inverse differential and half-density coefficients of an aligned error (7) differ by \(O(|s|/\rho)\). Its quadratic charge multiplier differs by \(O(|s||Y|)\), because \(|D_s|=O(\rho)\) and \(|E_s|=O(|s||Y|/\rho)\). Consequently

$$
\|(Q_{\rm aligned,\alpha}(s)-Q_{D,\alpha}(s))u\|
\le C|s|R^{-1/2}\|u\|_{\mathcal V}.
\tag{32}
$$

This is a comparison of the actual differential coefficients on the entire joint graph. It is not a norm-small composition operator on an unbounded child.

Undoing the gauge requires a different bound on the ungauged space. With \(\mathfrak h\) the fine residual block algebra, retain the actual full generators. They obey

$$
\|\rho^{-1}G_{\mathfrak m}u\|
+\|\rho^{-2}G_{\mathfrak h}u\|
\le C\|u\|_{\mathcal V}.
\tag{33}
$$

The off-block generator is the coarse covector plus normal rotations and finite spin. The residual generator consists of \(\sum_aB_ap_{B_a}\), \(Yp_Y\), and finite spin. The extra inverse radius in its term permits the weighted child estimate and oscillator control. No unbounded generator is replaced by a bounded representation matrix.

For the gauge in (7), the Maurer--Cartan coefficient has off-block size \(O(|s|/\rho)\) and residual size \(O(|s|/\rho^2)\). A residual term requires either differentiating the moving projector or multiplying two small gauge parameters. With the finite fermion rotation included in the real gauge pullback \(K_g\), the exact charge chain rule is

$$
Q_\alpha K_g-K_gQ_\alpha
=\sum_{j,A}\Theta_{\alpha j}(g^{-1}\partial_jg)^A K_gG_A,
\tag{34}
$$

with the fixed convention for factors of \(i\). Equations (33)--(34) give an \(O(|s|)\) graph bound. That full ungauged shear need not have the decay in (32). Its inverse has the same bound. Removing the finite fermion multiplier is controlled by (31), so the actual coordinate-only map (28) has the claimed charge bound.

For complex parameter, continue the finite differential coefficient identity, including its inverse matrices and finite Clifford rotations. No bounded exponential of a complex unbounded orbital generator is used. The spectator Hilbert space is kept in a fixed trivialization throughout; all estimates tensor with its identity. Diagonal gauge invariants can subsequently be selected by compact group averaging with the same constants.

On a physical subspace the coordinate pullback of the gauge shear is multiplication by the finite fermion representation, or its inverse according to the pullback convention. Its difference from identity is \(O(|s||Y|/\rho)\), and its derivative is \(O(|s|/\rho)\). Equation (31) then gives the decaying physical charge and form comparison \(O(|s|R^{-1/2})\), including the unaligned and partial-alignment collar. This is a separate physical conclusion; it is not the estimate used for the unrestricted gauge generators in (34).

## Global common form and boundary

On the low-potential cover, (30)--(34) control the actual charges of (28). On the complement \(V\ge c\rho^2\), the separate bosonic form controls kinetic, quartic, and linear Yukawa terms. Equivariance gives direct quadratic bracket control: for real gauge tangent \([A,X]\),
\(D\Phi_s(X)[A,X]=[A,\Phi_s(X)]\). Taking \(A=X_j\), and then \(A=\Phi_{s,j}(X)\), bounds
\(|\mathcal F(\Phi_s(X))|\le C|\mathcal F(X)|\) by the uniform differential bound, with the same finite coefficient continuation at complex parameter. The half-density coefficient is bounded. Compact regions have ordinary bounded-coefficient local estimates.

A fixed invariant squared IMS partition and the first-order charge product rule combine these local estimates. Its charge commutators are bounded multipliers. They prove the first line of (2) on the compact Cartesian core and then on the joint charge completion. Coefficient holomorphy and the uniform graph bound imply operator holomorphy on a smaller disk; Cauchy's formula gives
\(\|Q_{N,\alpha}(s)-Q_{N,\alpha}(0)\|_{\mathcal V\to L^2}\le C|s|\).
The actual continued form is

$$
q_{N,s}^{\rm ung}[u,v]
=\frac1{16}\sum_\alpha
\langle Q_{N,\alpha}(\bar s)u,Q_{N,\alpha}(s)v\rangle.
\tag{35}
$$

For real \(s\), the averaged ungauged charge identity identifies (35) with the exact unitary half-density pullback. It is holomorphic and proves the second line of (2). A small relative form perturbation gives a common closed sectorial domain. Thus the actual individual charges establish the common form, rather than being inferred from its holomorphy.

There is no new rank-five analytic obstruction in this step. A rank-four child in its own slow blend is handled by (23), while a surviving noncommuting final child remains the same \(\Phi_s^{(n_a)}\) in every base value. The only additional estimates are finite-dimensional Gram inverses, the weighted multi-child graph, and the explicitly closed derivative calculus.

The logically separate input is support compatibility for the same frozen maps on all selected collars, supplied by the companion construction cited at the start. A branch that resolves across a final child's boundary instead of grouping whole final blocks, an intermediate ordinary-dilation branch, or a partial alignment nonzero on that base would violate the invariant; the analytic estimates cannot repair that value error. The recursion stops at a final child and retains its complete map, so its own internal transitions are allowed. With that support input, this note supplies the constructive analytic induction step. It asserts no Fredholm, threshold, Schur, or point-spectrum conclusion without their separate arguments.
