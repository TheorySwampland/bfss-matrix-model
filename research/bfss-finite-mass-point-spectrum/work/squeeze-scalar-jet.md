# Scalar jet and weighted squeeze remainder

## Result and scope

The three scalar-jet estimates proposed in [Squeeze current on the actual discarded frame](squeeze-discard-current.md#quantitative-remainder-calculation) follow from the actual dyadic tensor product, including the axis denominator and the moving spectator floor. Their weighted aggregation also closes. In the notation of that note,

$$
\boxed{
\begin{aligned}
\|\Omega^2\mathfrak E_\alpha\Omega^2\|
&\le Cn^9\delta^{-4},\\
\|\Omega\mathfrak E_\alpha\Omega\|
&\le Cn^9\delta^{-2}R_0^{-2},\\
\|\Omega^{5/2}\mathsf J_{d,\alpha}d\|
&\le Cn^3\delta^{-1}
\|\Omega_\oplus^{3/2}d\|.
\end{aligned}}
\tag{1}
$$

Here $\Omega_\oplus$ denotes the same physical weight on the direct sum of physical chart copies; this distinguishes it from the coefficient weight $\omega$. The last estimate holds for every $d$ in the displayed weighted space, and hence for the actual complete discard. The sufficient floor condition for absorbing its fast-odd term is $R_0\ge cn$, already weaker than the established extraction floor. Constants are uniform in the spectator dimension and in $0<\delta\le1$.

This is a completed local estimate, pending independent review. It removes the quantitative proviso on the bounds in equation (7) of [the twenty-sixth report](../output/batch-26.md#actual-squeeze-insertion). It does not by itself improve a physical virial estimate: the coefficient connection has matching source terms in the full physical identity, and the Gram, source, child-ground and domain contributions must be assembled together. No positive-point-spectrum conclusion is asserted.

All inputs are the actual root partition and extraction already fixed in this unit. No scalar factor is divided out, no derivative of a discarded vector is taken, and no spectral Hessian is used.

## Fixed binary geometry

Fix an axis $e$ and the lowest retained noncollision cut. Write $g$ for this binary geometry and $I_g$ for all dyadic labels with that axis and cut. There are at most $9(n-1)$ such geometries. In its exact slice,

$$
X_e=b_e,\qquad
\|X_i\|^2=\|b_i\|^2+\|t_i\|^2,\qquad
B^2=\sum_i\|b_i\|^2,\qquad r^2=B^2+|t|^2.
\tag{2}
$$

The slice map, original gate $\zeta(|t|)$, common fast section, common band cutoff and auxiliary collar depend on this geometry, rather than on the remaining dyadic labels. This is the binary choice in [Ordered root partition](root-partition.md#axis-selection) and the collar of [Ancestor-adapted child frame](ancestor-adapted-frame.md#fast-extraction-and-collar). Write their slow product as $q=\vartheta\sigma$; it is kept in every kernel below.

Set $c_n=(16n^{3/2})^{-1}$ and $R_c(z)=\sqrt{R_0^2+\delta^2|z|^2}$. For all labels of the fixed axis, before restriction to $I_g$,

$$
a_{\boldsymbol k}(b,t,z)
=P(b,t,z)U_{\boldsymbol k}(b_e,r),\qquad
P=\rho_1(r/R_c)\omega_e(X),\qquad
U_{\boldsymbol k}=\prod_{\ell=1}^{n-1}
u_{k_\ell}\!\left(\frac{g_\ell(b_e)}{c_nr}\right).
\tag{3}
$$

Restricting a vector or a covector-valued vector to $I_g$ contracts its $\ell^2$ norm. We may therefore derive the scalar bounds for the full tensor product. The all-collision label can be included for this calculation; the axis factor makes that branch vanish on the actual root support.

The physical slow covector means the block-diagonal and spectator part of the physical gradient at the point in (2). The remaining covector is fast. The spectral gradient of $g_\ell(X_e)$ is block diagonal, while each $i\ne e$ norm gradient is proportional to $b_i+t_i$. Consequently this splitting gives exactly $L_s$ and $L_f$ in the preceding note after applying the constant physical charge symbol. It is not differentiation of a sliced charge coefficient.

## Tensor derivative budget

Put $v(y)=(u_k(e^y))_{k\ge0}$. The smooth angle construction in [Spectral tree localization](tree-localization.md#scalar-spectral-partition) gives

$$
\|v\|=1,\qquad
\langle v,v'\rangle=0,\qquad
\|v'\|+\|v''\|\le C.
\tag{4}
$$

Both derivatives vanish for $y\le0$. At each $y$ only two adjacent components can be nonzero. For a zero gap use the constant vector $(1,0,\ldots)$, so no logarithm of zero is needed.

Let $d=n-1$ and $U=\bigotimes_{\ell=1}^d v(y_\ell)$, where $y_\ell=\log(g_\ell/c_n)-s$ and $s=\log r$. Orthogonality in (4) and the product rule yield

$$
\|U_s\|\le C\sqrt n,\qquad
\|U_{ss}\|\le Cn.
\tag{5}
$$

The mixed derivative needed below obeys, for arbitrary Hilbert-space-valued coefficients $h_\ell$,

$$
\left\|\partial_s
\sum_\ell(\partial_{y_\ell}U)h_\ell\right\|^2
\le Cn\sum_\ell\|h_\ell\|^2.
\tag{6}
$$

Here the norm is in the tensor product of the label space with the coefficient Hilbert space. To verify (6), decompose $v_\ell''=-\|v_\ell'\|^2v_\ell+w_\ell$, with $w_\ell\perp v_\ell$. The differentiated vector separates into mutually orthogonal sectors with zero, one and two factors perpendicular to $v_\ell$. The zero-factor coefficient is $\sum_\ell\|v_\ell'\|^2h_\ell$, with squared norm at most $Cn\sum\|h_\ell\|^2$. The one-factor sector costs at most $C\sum\|h_\ell\|^2$. The two-factor sector contains coefficients $h_\ell+h_m$, and

$$
\sum_{\ell<m}\|h_\ell+h_m\|^2
\le2(n-2)\sum_\ell\|h_\ell\|^2.
\tag{7}
$$

This proves (6). Taking every $h_\ell=1$ also proves the second estimate in (5). None of these estimates counts tensor-product labels.

Let $d_gU$ denote the physical gap differential at fixed $r$:

$$
K:=d_gU
=\sum_\ell(\partial_{y_\ell}U)\frac{dg_\ell}{g_\ell}.
\tag{8}
$$

Only $g_\ell>c_nr$ contributes. Ordered gaps have weak gradient norm at most $\sqrt2$, so (4), (6) and $r\ge B$ give

$$
\begin{aligned}
\|K\|_{\ell^2\otimes T^*}
&\le C\left(\sum_{g_\ell>c_nr}
\frac{|dg_\ell|^2}{g_\ell^2}\right)^{1/2}
\le Cn^2B^{-1},\\
\|K_s\|_{\ell^2\otimes T^*}
&\le C\sqrt n\left(\sum_{g_\ell>c_nr}
\frac{|dg_\ell|^2}{g_\ell^2}\right)^{1/2}
\le Cn^{5/2}B^{-1}.
\end{aligned}
\tag{9}
$$

In the second line the gaps and their physical first gradients are held fixed while $r$ changes. Thus no derivative of $dg_\ell$ appears. These calculations hold almost everywhere in $b_e$; the factors are constant near a zero gap and flat at the scalar transition endpoint. They therefore give bounds on the weak first-gradient representatives used in the frame construction, without choosing a spectral Hessian at a collision.

## Moving-floor and axis jet

Fix $t$ and put $W=|t|^2$, $w_i=\|t_i\|^2$. Interpolate by $t(\lambda)=\sqrt\lambda\,t$, $0\le\lambda\le1$, keeping $b,z$ fixed. Then

$$
r_\lambda^2=B^2+\lambda W,\qquad
p_{i,\lambda}=\frac{\|b_i\|^2+\lambda w_i}{r_\lambda^2},
\qquad
\dot s_\lambda=\frac{W}{2r_\lambda^2}.
\tag{10}
$$

The axis function is a smooth function of the nine variables $p_i$ on the compact simplex. Indeed, $f(\sqrt p)$ is identically zero near $p=0$, and its normalizing denominator is uniformly positive. Its first two derivatives are uniformly bounded. This explicitly includes the axis denominator, whose fast dependence must not be dropped.

Let $d_s$ denote the physical slow covector described after (3), including the spectator covector. Direct differentiation of (10), of $\rho_1(r/R_c)$, and of the smooth axis function gives

$$
\begin{gathered}
|P|\le1,\qquad
|\dot P|\le CW B^{-2},\qquad
|d_sP|\le CB^{-1},\qquad
|\partial_\lambda d_sP|\le CW B^{-3},\\
|d_fP|\le C|t|B^{-2}.
\end{gathered}
\tag{11}
$$

For completeness, $d_sp_i=2(b_i\mathbin{\cdot}db_i-p_i\sum_jb_j\mathbin{\cdot}db_j)/r^2$, so its norm and its $\lambda$ derivative are bounded by $C/B$ and $CW/B^3$. Also $|d_zR_c|\le\delta$. Whenever a derivative of $\rho_1$ is nonzero, $r/R_c$ stays in a fixed compact annulus. Every spectator term in (11) is therefore bounded by the same displayed estimate, with an additional factor at most $\delta\le1$. This uses the norm of the spectator covector and never its number of coordinates.

The slow and fast radial covectors satisfy

$$
\theta=d_s\log r=\frac{\sum_i b_i\mathbin{\cdot}db_i}{r^2},\qquad
|\theta|\le B^{-1},\qquad
|\dot\theta|\le WB^{-3},\qquad
|d_f\log r|=|t|/r^2.
\tag{12}
$$

The exact scalar differentials are

$$
d_sa=(d_sP)U+PK+PU_s\theta,
\qquad
d_fa=(d_fP)U+PU_s\,d_f\log r.
\tag{13}
$$

Differentiate the first expression only in $\lambda$. The terms involving $K$ cost $|\dot P|\|K\|+|P|\|K_s\||\dot s|\le Cn^{5/2}W/B^3$. All other terms use (5), (11), (12) and cost at most $CnW/B^3$. Similarly $\|\dot a\|\le C\sqrt n\,W/B^2$, while the second expression in (13) is at most $C\sqrt n\,|t|/B^2$. Integration over $\lambda$ proves

$$
\boxed{
\begin{aligned}
\|a-a^0\|_{\ell^2(I_g)}
&\le C\sqrt n\,|t|^2B^{-2},\\
\|L_{s,\alpha}-L_{s,\alpha}^0\|_{\ell^2(I_g)}
&\le Cn^{5/2}|t|^2B^{-3},\\
\|L_{f,\alpha}\|_{\ell^2(I_g)}
&\le C\sqrt n\,|t|B^{-2}.
\end{aligned}}
\tag{14}
$$

The Clifford multiplier norm is a universal constant times the physical covector norm. The trivialization and the slow Clifford generators are unchanged along this fast interpolation. Equations (14) are precisely the previously provisional scalar estimates, including their stated rank powers.

## Label-summed Gaussian row

For the fixed geometry, suppress its exact unitary and write

$$
\mathsf H_g=q_g^2|h_g\rangle\langle k_g|,
\qquad
h_g=\zeta_g\chi_g^{\rm f},\qquad
k_g=\zeta_g A_t\chi_g^{\rm f}.
\tag{15}
$$

These are rank-one operators in the fast factor and act identically on the slow Clifford factor. The accepted Gaussian moments are

$$
\||t|^k\chi_g^{\rm f}\|
\le C_kn^{5k/2}B_g^{-k/2},\qquad
\||t|^kA_t\chi_g^{\rm f}\|
\le C_kn^{1+5k/2}B_g^{-k/2}.
\tag{16}
$$

The second inequality also follows from the exact homogeneous-moment identity in [the preceding calculation](squeeze-discard-current.md#quantitative-remainder-calculation). The original gates contract these norms.

For a family of multiplication operators $M_j(t)$ with $\sum_j\|M_j(t)\|^2\le A^2|t|^{2k}$, Cauchy--Schwarz first in the label index and then in the fast integral gives

$$
\begin{aligned}
\|\operatorname{row}_j(M_j\mathsf H_g)\|
&\le A\||t|^kh_g\|\,\|k_g\|,\\
\|\operatorname{row}_j(\mathsf H_gM_j)\|
&\le A\|h_g\|\,\||t|^kk_g\|.
\end{aligned}
\tag{17}
$$

This argument also applies to the slow Clifford multipliers and does not trace over the slow spinor space. It sums the squared jets pointwise before integration; summing separate labelwise operator suprema would not justify (17).

The frozen $a_j^0$ and $L_{s,\alpha,j}^0$ commute with $\mathsf H_g$. Substituting (14) and (16) into (17) proves the three geometry-row bounds

$$
\begin{aligned}
\|R_{a,g}\|:=\|\operatorname{row}_{j\in I_g}[a_j,\mathsf H_g]\|
&\le Cn^{13/2}B_g^{-3},\\
\|R_{s,g}\|:=\|\operatorname{row}_{j\in I_g}[\mathsf H_g,L_{s,\alpha,j}]\|
&\le Cn^{17/2}B_g^{-4},\\
\|M_{f,g}\|:=\|\operatorname{row}_{j\in I_g}(\mathsf H_gL_{f,\alpha,j})\|
&\le Cn^4B_g^{-5/2}.
\end{aligned}
\tag{18}
$$

All constants are fiber bounds at the fixed $(b,z)$. In particular, the different $B_g$ are not replaced by a single physical radius before the geometry sum.

## Physical weight and geometry sum

Both kernel ends in (15) retain the original gate. In that slice,

$$
\Omega_g(t)^2=\omega_g^2+|t|^2,
\qquad \omega_g^2=R_0^2+B_g^2+|z|^2,
\qquad |t|,|t'|\le2.
\tag{19}
$$

On the auxiliary collar support, $B_g\ge cR_c(z)$, so $B_g\ge cR_0$ and $B_g\ge c\delta\omega_g$. For $R_0\ge1$, every fixed real power of the physical weight at either kernel end is comparable to the same power of $\omega_g$. Thus a geometry row of fiber size $A B_g^{-p}$ satisfies

$$
\boxed{
\|\Omega^aR_g\Omega_\oplus^b\|
\le C_{a,b}A\delta^{-h}R_0^{h-p},
\qquad h=a+b\in[0,p].}
\tag{20}
$$

Individual exponents $a,b$ may be negative. This follows by multiplying the kernel by its two endpoint weights, bounding their product by $C\omega_g^h$, and taking the scalar supremum of $\omega_g^hB_g^{-p}$ over the actual collar. Exact slice unitarity passes the result to physical chart copies.

The domains for different $g$ are orthogonal direct-sum components. Their outputs may overlap, so the combined row norm costs at most the square root of their number. Applying (20) to (18) and summing at most $9(n-1)$ geometries gives row constants $Cn^7$, $Cn^9$, $Cn^{9/2}$ and orders $p=3,4,5/2$, respectively. The dyadic labels have already been summed in (17), with no cardinality cost.

In particular, $\mathfrak E_\alpha=R_aL_\alpha+R_sV$. The established derivative column obeys $\|\Omega_\oplus L_\alpha\|\le Cn^2\delta^{-1}$ and commutes with the physical weight, while $V$ is an isometry commuting with that weight. For the first contribution to $\Omega^2\mathfrak E_\alpha\Omega^2$, factor

$$
\Omega^2R_aL_\alpha\Omega^2
=(\Omega^2R_a\Omega_\oplus)(\Omega_\oplus L_\alpha).
\tag{21}
$$

The row uses $h=3$ in (20), and the derivative column supplies the fourth power of $\delta^{-1}$. For $\Omega R_aL_\alpha\Omega$, use $h=1$ on the row and the same derivative column; this leaves $R_0^{-2}$. The $R_sV$ terms use $h=4$ and $h=2$, respectively. These are the first two inequalities of (1).

## Actual discard weight

For the fast row, use $a=5/2$, $b=-3/2$ and $h=1$ in (20). This gives the explicit pre-absorption bound

$$
\|\Omega^{5/2}\mathsf M_{f,\alpha}\Omega_\oplus^{-3/2}\|
\le Cn^{9/2}\delta^{-1}R_0^{-3/2}.
\tag{22}
$$

The other two terms in $\mathsf J_{d,\alpha}=-L_{s,\alpha}^*\mathsf H+\mathsf M_{f,\alpha}-F^*\mathscr R\mathcal C_\alpha$ are diagonal or already weighted frame compositions. Gate comparison (19), the critical scalar-gradient bound and $\|A_t\chi_g^{\rm f}\|\le Cn$ give, for each fixed $p$,

$$
\begin{gathered}
\|\Omega_\oplus^p\mathsf H\Omega_\oplus^{-p}\|
+\|\omega^p\mathscr R\Omega_\oplus^{-p}\|\le C_pn,\\
\|\Omega L_{s,\alpha}^*\|+
\|\Omega_\oplus\mathcal C_\alpha\|
\le Cn^2\delta^{-1},\qquad
\|\Omega^pF^*\omega^{-p}\|\le C_p.
\end{gathered}
\tag{23}
$$

There is no additional geometry count in (23): $\mathsf H$ and $\mathscr R$ are diagonal, $L_s$ is controlled by the complete scalar gradient column, and $F^*=V^*\Gamma^*$ uses the isometric scalar partition. With $p=3/2$ for the first term and $p=5/2$ for the last, (23) yields

$$
\|\Omega^{5/2}\mathsf J_{d,\alpha}\Omega_\oplus^{-3/2}\|
\le C\delta^{-1}
\left(n^3+n^{9/2}R_0^{-3/2}\right).
\tag{24}
$$

This proves the last inequality of (1) when $R_0\ge cn$. The extension follows first for finite component sums with compact support and then by bounded-operator completion. It uses the actual complete discard's existing three-halves weight and supplies no improved weight for an inherited source.
