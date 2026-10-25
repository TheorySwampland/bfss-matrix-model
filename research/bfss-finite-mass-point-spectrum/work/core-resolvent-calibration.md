# Physical core capacity for the intrinsic calibration

Batch-93 update: the [finite-core zero-resolvent certificate](core-zero-resolvent-certificate.md) supplies a positive $2^{14}(R/L)^4$ Dirichlet approximation error for the compact Birman--Schwinger alternative below. The complete zero kernel remains its eigenvalue-one channel, and an actual next core level gives a sufficient gap bound. Exterior onset and core-level rank growth remain open; this operator-norm result does not establish the stronger all-time trace-capacity integral.

## Result

The reduced Hardy constant in the growing-rank current calibration can be bounded by a genuine compactly supported observation of the global physical resolvent, with the whole zero kernel removed. That observation is an inverse-energy integral of the physical core spectral capacity. A further finite-propagation comparison expresses a sufficient bound through the actual Dirichlet core heat operator, retaining the local zero operator and an explicit boundary error.

There is also a bounded compact Birman--Schwinger alternative. Its eigenvalue one is exactly the whole-zero channel, and its next eigenvalue controls the reduced Hardy constant. This replaces the abstract interior compactness step by a concrete spectral capacity target.

The exterior starting radius remains an independent quantitative input. The original forest's explicit source estimates control each positive resolvent scale, but do not provide a uniform zero-resolvent estimate at a fixed floor. Thus the bridge unifies the calibration and physical core-capacity routes without proving the required capacity bound or an intrinsic rank-growth estimate.

This is a batch-92 derivation, pending independent review. The inputs are [reduced Hardy and its global domain](reduced-hardy-form.md), [weighted exterior selection](binary-global-selection.md), the [actual Dirichlet wave comparison](core-window-transfer.md#spectral-filter-transfer), and the [complete original forest source](forest-suffix-source-current.md). No model replaces a physical child.

## Exterior localization and the whole-zero complement

Fix a physical rank $n$, write $H=Q^2$, let $P_0$ be its entire zero-kernel projection, and put $P_+=1-P_0$. All operators act on the canonical gauge-physical Hilbert space with its full Clifford module. Set $w=\langle r\rangle^{-1}$.

Choose a radius $R\ge1$ certified by the accepted exterior theorem. For definiteness fix $c=13/(4\sqrt2)<7/(2\sqrt2)$ and require

$$
\|rQv\|\ge c\|v\|,
\qquad
q_H[v]\ge\gamma\|r^{-1}v\|^2,
\qquad
\gamma=(c-1/\sqrt2)^2=\frac{81}{32},
\quad \operatorname{supp}v\subset\{r>R\}.
\tag{1}
$$

The second inequality follows by applying the first to $r^{-1}v$ and using the exact scalar charge symbol. Both extend from physical compactly supported tests to the corresponding ordinary form domain. No quantitative upper bound for this certified $R$ is assumed.

Let $\zeta_R$ be a smooth radial multiplier equal to one on $r\le2R$ and zero on $r\ge3R$, with $0\le\zeta_R\le1$, and define $B_R=\zeta_Rw$. Choose a sine/cosine IMS partition with angle increasing from zero to $\pi/2$ on $[R,2R]$ and derivative bounded by $\pi/(2R)$. Nonnegativity of the inner form and (1) on the outer term give, for every global physical form vector,

$$
\boxed{
\|wu\|^2\le\gamma^{-1}q_H[u]
+C_{\gamma,R}\|B_Ru\|^2,
\qquad
C_{\gamma,R}
=1+\frac{\pi^2(1+4R^2)}{8\gamma R^2}
\le1+\frac{5\pi^2}{8\gamma}.
}
\tag{2}
$$

Indeed, the IMS loss is at most $\pi^2\|\mathbf1_{\{R<r<2R\}}u\|^2/(8R^2)$. On that annulus, $\zeta_R=1$ and $w^{-2}\le1+4R^2$. This proves every constant in (2) without an interior coercivity premise.

Define the reduced physical core Green observation by

$$
\begin{aligned}
K_R(z)&=B_RP_+(H+z)^{-1}P_+B_R,\qquad z>0,\\
\kappa_R&=\sup_{z>0}\|K_R(z)\|,\\
a_n&=\inf_{\substack{u\in D(Q)\cap\operatorname{Ran}P_+\\u\ne0}}
\frac{q_H[u]}{\|wu\|^2}.
\end{aligned}
\tag{3}
$$

Spectral energy duality, first with a positive regularizer and then by monotone convergence, identifies $\kappa_R$ with the supremum of $\|B_Ru\|^2/q_H[u]$ on the same reduced form domain. Since $B_R^2\le w^2$, (2) proves

$$
\boxed{
\kappa_R\le a_n^{-1}
\le\gamma^{-1}+C_{\gamma,R}\kappa_R.
}
\tag{4}
$$

The upper implication can be read with extended nonnegative values and does not assume reduced Hardy coercivity in advance. It becomes quantitative when $\kappa_R$ has an independent bound. The finite-rank positivity theorem already establishes its finiteness, but supplies no useful rank estimate.

## The precise spectral capacity that is needed

Use the actual global positive spectral measure, not the spectral projection of a restricted or frozen operator:

$$
A_R(t)=B_R\mathbf1_{(0,t]}(H)B_R,\qquad t>0.
\tag{5}
$$

For any $E,z>0$, positive spectral integration gives

$$
\boxed{
\begin{aligned}
\kappa_R
&\le E^{-1}\|B_RP_+B_R\|
+\int_0^E\|A_R(t)\|\frac{dt}{t^2},\\
\kappa_R
&\le(1+z/E)\|K_R(z)\|
+\int_0^E\|A_R(t)\|\frac{dt}{t^2}.
\end{aligned}
}
\tag{6}
$$

For the first line, integrate $1/\lambda=1/E+\int_\lambda^E t^{-2}dt$ below $E$ and bound the part above $E$ by $E^{-1}$. For the second, the scalar majorant is $(1+z/E)/(\lambda+z)$ plus $\mathbf1_{\{\lambda\le E\}}(1/\lambda-1/E)$. It dominates $1/\lambda$ on both sides of $E$.

The trace $\operatorname{Tr}A_R(t)$ can replace the norm whenever it has a finite proved bound. For example a genuine estimate $\|A_R(t)\|\le D_nt^{1+\sigma}$, $0<t\le E_*$, $\sigma>0$, gives a low-energy contribution at most $D_nE^\sigma/\sigma$. The inverse-energy integral itself is the target; no power law is required.

Equivalently,

$$
\boxed{
\kappa_R=
\left\|
\int_0^\infty B_R(e^{-tH}-P_0)B_R\,dt
\right\|.
}
\tag{7}
$$

The integral is an increasing positive form integral, bounded whenever $\kappa_R<\infty$. The subtraction is exact: $e^{-tH}-P_0=e^{-tH}P_+\ge0$. An integrable large-time operator bound suffices, while the short-time part up to $T$ costs at most $T\|B_RP_+B_R\|$. Integrating an unrestricted local heat trace down to time zero is unnecessary and generally introduces an ultraviolet divergence.

A one-window count or one positive-$z$ resolvent observation leaves the small-$t$ spectral integral in (6) uncontrolled. This is the additional information needed by the intrinsic calibration route.

## A genuine finite-core heat observable

The global observation in (7) can be compared to a bounded physical core with a fully paid boundary error. For $L>3R$, let $H_L^D$ be the ordinary physical Dirichlet form realization on $B_L$, and let $J_L$ denote zero extension. Define the compact self-adjoint operator

$$
D_{R,L}(t)
=B_RJ_Le^{-tH_L^D}J_L^*B_R-B_RP_0B_R,
\qquad
\mathfrak C_{R,L}(t)=\operatorname{Tr}\bigl(D_{R,L}(t)\bigr)_+.
\tag{8}
$$

The positive part is taken after subtracting the entire local zero operator. Subtracting only its dimension, or pretending that it commutes with the Dirichlet heat operator, would not give (8). At each fixed positive time this is a finite trace for the actual bounded-domain physical operator. All rotation types, fermion parities and Gauss constraints remain.

The accepted doubled-charge construction has propagation speed $1/\sqrt2$ and identifies its inner wave with the global wave before it reaches the boundary. Gaussian integration of that exact wave comparison gives

$$
\boxed{
\left\|B_R(e^{-tH}-P_0)B_R-D_{R,L}(t)\right\|
\le2\|B_R\|^2
\operatorname{erfc}\left(\frac{L-3R}{\sqrt{2t}}\right).
}
\tag{9}
$$

The factor two is the bound on the difference of the two cosine propagators. Their Gaussian integral agrees for wave times of absolute value below $\sqrt2(L-3R)$. This uses the minimal/maximal doubled charge only to establish propagation; it never substitutes the infinite boundary-kernel partner for $H_L^D$.

Since the global expression on the left of (7) is positive, its norm at time $t$ is at most $\mathfrak C_{R,L}(t)$ plus the right side of (9). In particular choose $T>0$, $\eta>0$, $\ell\ge0$, and the explicit enclosing radius

$$
L(t)=3R+
\sqrt{2t\left[\ell+(1+\eta)\log(2+t/T)\right]},
\qquad t\ge T.
\tag{10}
$$

Using $\operatorname{erfc}(x)\le e^{-x^2}$, the entire comparison error has the bound

$$
\int_T^\infty
2\|B_R\|^2
\operatorname{erfc}\left(\frac{L(t)-3R}{\sqrt{2t}}\right)dt
\le
\frac{2\|B_R\|^2e^{-\ell}T}{\eta\,3^\eta}.
\tag{11}
$$

Equations (4), (7)--(11) prove the finite-core capacity criterion

$$
\boxed{
a_n^{-1}\le\gamma^{-1}
+C_{\gamma,R}\left[
T\|B_RP_+B_R\|
+\int_T^\infty\mathfrak C_{R,L(t)}(t)\,dt
+\frac{2\|B_R\|^2e^{-\ell}T}{\eta\,3^\eta}
\right].
}
\tag{12}
$$

This is an actual family of finite physical cores, with no model exterior and no altered global domain. The increasing radius in (10) is necessary for this argument. At a fixed enclosing radius the propagation bound tends to a nonzero constant as $t\to\infty$, so its integral cannot be discarded.

A concrete sufficient tail is $\mathfrak C_{R,L(t)}(t)\le d_{n,R,T}(t/T)^{-1-\sigma}$ for every $t\ge T$, with $\sigma>0$; its contribution in (12) is at most $d_{n,R,T}T/\sigma$. A fixed-time improvement whose constant deteriorates with the enclosing radius does not by itself establish this all-time bound.

The existing [physical core-count target](core-separation.md) concerns a fixed massive window and a local level such as the 256th. It does not yet prove the coherent, whole-zero-subtracted all-time capacity in (12). Conversely, a bound on this capacity would quantitatively enter the Hardy constant used in [the calibrated current](rank-calibrated-mass-current.md). This is the promised common physical observable.

## A bounded compact spectral alternative

There is a second way to replace the interior compactness argument by a finite-core spectral target. Set

$$
w_R=(R^2+r^2)^{-1/2},\qquad
V_R=\frac{\beta}{R^2}\zeta_R^2,\qquad
W_R=H+V_R,\qquad
\beta=\gamma+\frac{\pi^2}{8}.
\tag{13}
$$

The same IMS partition proves

$$
\boxed{
q_{W_R}[u]\ge\gamma\|w_Ru\|^2.
}
\tag{14}
$$

Indeed, the added core term first pays the IMS error and then dominates the inner $w_R$ norm; the outer norm is supplied by (1). Thus the energy completion for $W_R$ embeds into the weighted physical space without invoking the unknown reduced Hardy constant.

Define the genuine compact core operator

$$
\mathcal K_R
=\lim_{z\downarrow0}
V_R^{1/2}(W_R+z)^{-1}V_R^{1/2},
\qquad 0\le\mathcal K_R\le1.
\tag{15}
$$

The limit is its energy-space Green realization. Compactness follows from (14), local elliptic regularity, compact support of $\zeta_R$ and Rellich compactness. More explicitly, a bounded energy input gives bounded local $L^2$ and charge norms; its localized inverse image is precompact in $L^2$. The full physical domain and coefficients are unchanged; $V_R$ is an auxiliary positive probe.

Its top eigenspace is exactly

$$
\boxed{
\ker(1-\mathcal K_R)
=V_R^{1/2}\ker H.
}
\tag{16}
$$

For an eigenvector of $\mathcal K_R$ at one, the corresponding energy-space solution has zero $H$ form and belongs to $L^2_{-1}$. The accepted critical weighted zero-mode bootstrap makes it an actual global zero vector. Conversely, $W_R\Omega=V_R\Omega$ gives every vector on the right of (16). Thus no exterior threshold solution or artificial boundary kernel has entered this subtraction.

Let $d_0=\dim\ker H$ and let

$$
g_R=1-\lambda_{d_0+1}(\mathcal K_R)>0.
\tag{17}
$$

Missing eigenvalues are assigned value zero. Compactness and (16) prove positivity at fixed rank. A quantitative bound $g_R\ge g$ is equivalent to the concrete capacity statement that $\mathcal K_R$ has exactly $d_0$ eigenvalues in $(1-g,1]$, counted with multiplicity.

The ordinary whole-zero complement differs from the complement in the $W_R$ energy inner product. That difference must be paid. The exact zero equation and (1), tested with truncated radial powers, give

$$
\|\langle r\rangle^sP_0\|
\le C_{s,c}R^s,
\qquad 0<s<\sqrt2c=\frac{13}{4}.
\tag{18}
$$

The proof absorbs the exterior differentiated-weight term, whose coefficient is $s^2/2<c^2$, and bounds the inner transition by $C_{s,c}R^{2s}$. It is uniform over the unit sphere of the whole kernel. In particular $\|w_R^{-1}P_0\|\le C R$ and $\|w_RP_0\|\le R^{-1}$.

For $u\perp\ker H$, decompose $u=v+\phi$ with $v$ energy-orthogonal to the kernel and $\phi\in\ker H$. The spectral gap of (15) gives $q_H[u]\ge g_Rq_{W_R}[v]$. Ordinary orthogonality gives $\phi=-P_0v$, so (18) bounds $\|w_Ru\|\le C\|w_Rv\|$. Finally $w\le Rw_R$. Therefore

$$
\boxed{
a_n^{-1}\le C\,\frac{R^2}{g_R}.
}
\tag{19}
$$

The numerical constant depends only on the fixed exterior coefficient and cutoff profiles. Equation (19) controls the reduced Hardy and required whole-ground moment constants by a certified exterior radius and a genuine compact core spectral gap. It does not assert that these quantities have favorable rank growth. The later coherent normal-form choices still have to retain their own stated dependence.

## The explicit original-forest source at resolvent scale

The source cannot be dropped when passing from these intrinsic observations to the actual forest. Use external rank $N$ and denote its original floor by $\mathcal R$ to distinguish it from the intrinsic certified radius $R$. The complete canonical all-form recurrence in [the suffix-source theorem](forest-suffix-source-current.md#all-form-rank-budget), including every inherited correction and defect feedback, gives

$$
\begin{aligned}
\|(T_\alpha F-FQ_{N,\alpha})u\|
&\le \bar\kappa_N\|Q_{N,\alpha}u\|+\alpha_N\|u\|,\\
\bar\kappa_N
&=C N^{81/4}\mathcal R^{-3/2},\\
\alpha_N
&=C\left(
N^{69/4}\mathcal R^{-3/2}
+N^{215/8}\mathcal R^{-7/4}
+N^{15/2}\mathcal R^{-1}\right).
\end{aligned}
\tag{20}
$$

The constants absorb the fixed conversion from the sixteen-charge root-mean-square estimate to a selected charge. The ordinary canonical target retains all stopped physical children and centers. These estimates hold at the original admitted floor $\mathcal R\ge C_0N^{27/2}$, with $C_0$ sufficiently large.

Apply (20) to $(Q_{N,\alpha}-i\sigma)^{-1}P_+f$ and use the exact resolvent intertwining identity. If $H_{\rm can}=T_\alpha^2$, then

$$
\boxed{
\begin{aligned}
\sigma\bigl\|[
(T_\alpha-i\sigma)^{-1}F
-F(Q_{N,\alpha}-i\sigma)^{-1}]P_+\bigr\|
&\le\bar\kappa_N+\alpha_N/\sigma,\\
\sigma^2\bigl\|[
(H_{\rm can}+\sigma^2)^{-1}F
-F(H_N+\sigma^2)^{-1}]P_+\bigr\|
&\le\bar\kappa_N+\alpha_N/\sigma.
\end{aligned}
}
\tag{21}
$$

The second line follows by taking the difference of the two charge resolvents at $\pm i\sigma$. Only the actual whole-zero input is subtracted. The canonical target's zero sectors remain, and $FP_0$ is not identified with a target zero projection.

At the published massive-current floor $\mathcal R=C_0N^{227/14}$, the explicit coefficients become

$$
\begin{aligned}
\bar\kappa_N
&=C C_0^{-3/2}N^{-57/14},\\
\alpha_N
&=C\left(
C_0^{-3/2}N^{-99/14}
+C_0^{-7/4}N^{-3/2}
+C_0^{-1}N^{-61/7}\right).
\end{aligned}
\tag{22}
$$

At the massive charge scale $\sigma\asymp N^{-1/2}$ the source debit in (21) vanishes. The same estimate is not uniform as $\sigma\downarrow0$ at a fixed floor. To make its mass term small at an additional prescribed scale one must pay $\alpha_N/\sigma$, or prove an improved actual weighted source; an eigenstate-only source estimate cannot be reassigned to the resolvent range.

This explains why the finite positive-$z$ observation in the second line of (6) can be separated from the unresolved zero-energy tail. Equation (21) supplies the exact source budget for a subsequent forest comparison of that observation, while its actual Gram and every retained core still have to be carried. No unproved transfer of the entire Green operator to a free terminal product is used here.

## Remaining task

The new quantitative endpoint is either the finite-core capacity integral in (12), or the compact physical spectral gap in (17)--(19), together with a certified exterior radius. These quantities explicitly control the interior reduced-Hardy bottleneck and whole-ground moments entering the growing-rank current calibration.

Neither the existing fixed-window core count nor the polynomial exterior source factors establish these bounds. Before whole-zero subtraction, ordinary Dirichlet restriction gives a smaller resolvent, so it cannot simply upper-bound the global core Green operator. Formula (9) is the required paid boundary comparison; its growing radius and operator-valued zero subtraction are essential.

The exterior onset is still supplied by fixed-rank profile compactness. Enlarging the original forest floor does not bound that intrinsic onset. The new bridge identifies a genuine common spectral observable and the exact source cost, but gives no unconditional rank-growth estimate and no resolution of the finite-mass positive point-spectrum question.

## Provenance

The unit entry was reread in full. One focused helper derived the compact-observation IMS equivalence and its spectral and heat integral. The route lead derived the actual Dirichlet heat comparison, its integrated radius choice, the compact Birman--Schwinger alternative with the whole-zero angle correction, and the explicit original-forest resolvent debit. The Markdown style skill is applied. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The new mathematical conclusions await independent review.
