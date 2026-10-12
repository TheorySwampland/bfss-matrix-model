# Block complement moment

The actual first-root complement has a finite first slow-radius moment and a finite unweighted slow gradient. These give a three-halves-weighted intrinsic source. The exact diagonal correction also has a stronger weighted bound because it vanishes on internally commuting tuples. A complete three-halves-weighted geometric localization source is not established.

## First moment

Use the binary branch notation of [First block line projection](block-line-projection.md), with $B=\|b\|$, $u=J\eta+w$, $w=(1-P)u$, and $r^2=B^2+t^2$. The actual vector before projection has $t\le2$ and $r\ge R\ge4$, so its slow support has $B\ge R/2$ and gap $g\ge B/(16N^{3/2})$. All projected vectors have this same slow support, even when their fast coordinates are no longer cut off.

Define the summed charge bound

$$
\mathcal F=
\left(\sqrt Q+4\sqrt{\mathcal S}+\sqrt{\mathcal R_2}\right)^2.
\tag{1}
$$

The pointwise frozen square gap is at least $cB/N^{9/2}$. Keeping this weight instead of replacing $B$ by $R/2$ in the earlier capture proof gives

$$
\boxed{
\mathcal W_1:=\sum_\alpha\int B\|w_\alpha(b)\|_f^2\,db
\le CN^{9/2}\mathcal F.
}
\tag{2}
$$

In particular, the actual fast complement has finite first slow-radius moment. No such moment is asserted for $u$ or its retained coefficient $\eta$.

## Slow derivative

The slow form is the spinor average of the canonical block-diagonal charges on the kinematic slow space. Its nonnegativity does not require separate slow Gauss invariance. The proved line commutator has norm at most $CN^8/B$ on every root branch. Thus

$$
\boxed{
\mathcal S_w^{1/2}:=
\left(\sum_\alpha q_{s,\alpha}(w_\alpha)\right)^{1/2}
\le\sqrt{\mathcal S}+\frac{CN^8}{R}\sqrt M.
}
\tag{3}
$$

This follows directly by writing $D_s(1-P)u=(1-P)D_su-[D_s,P]u$ and taking the norm in the Hilbert direct sum over all branches and all sixteen charges.

The canonical slow Yukawa coefficient satisfies $F_s(b)\ge-C_NB$, with $C_N=4\sqrt{2N(N^2-1)}$. This upper coefficient is valid for the direct sum of the internal blocks; the relative center has no Yukawa term. Hence (2)--(3) imply

$$
\boxed{
\mathcal K_w:=\sum_\alpha\|\nabla_b w_\alpha\|^2
\le C\bigl(\mathcal S_w+C_N\mathcal W_1\bigr).
}
\tag{4}
$$

The same right side controls the summed slow quartic expectation. For the domain statement, first cut off in $B$. Scalar charge IMS and closure bound the truncated slow form by (3) with a vanishing cutoff error. The fermion bound is integrable by (2), so the separate kinetic and quartic terms pass to the limit by lower semicontinuity. This argument proves the unweighted slow gradient of the complement rather than assuming it for the original state.

## Intrinsic projected defect

Retain the exact compressed diagonal in the selected effective charge:

$$
D_{\rm eff,v}=D_{s,v}+W_v,
\qquad
W_v=c_v(A)+J^*\mathcal R_vJ,
\qquad A=-i\langle\chi,d\chi\rangle_f.
\tag{5}
$$

The sign of the Berry term is positive in the compressed charge. This follows either by differentiating $J\eta=\chi\eta$ directly, or from the contraction identity in [Physical block transfer](physical-block-transfer.md).

For the binary remainder, its slow derivative coefficient is linear and odd in fast fermions. Both $\chi$ and its parameter derivatives have even fast fermion parity. Consequently the derivative part of $J^*\mathcal R_vJ$ vanishes, including its derivative acting on $\chi$. Thus $J^*\mathcal R_vJ$ in (5) is a multiplication operator. It includes the expected quadratic fast curvature and the cubic Clifford term; neither is discarded.

The Gaussian row bound in [Block line row](block-line-row.md) has the form

$$
\|J^*\mathcal R_vw\|_s
\le\frac{CN^{13/2}}B\|w\|_f
+\frac{CN^{21/4}}{B^{3/2}}\|\nabla_{b_\perp}w\|_f.
\tag{6}
$$

Here $b_\perp$ means the eight slow spatial components perpendicular to the slicing axis. The normal derivative contraction from $J^*D_s$ is bounded by $CN^8B^{-1}\|w\|_f$. Therefore the intrinsic off-diagonal defect

$$
e_v=-J^*\mathcal R_vw
-i\sum_\mu c_{v\mu}
\langle(1-P)\partial_\mu\chi,w\rangle_f
\tag{7}
$$

satisfies

$$
\boxed{
\left(\sum_\alpha\|B^{3/2}e_{v_\alpha}\|^2\right)^{1/2}
\le C\left(N^8\sqrt{\mathcal W_1}
+N^{21/4}\sqrt{\mathcal K_w}\right).
}
\tag{8}
$$

In particular this weighted source is finite for every actual retained vector for which the earlier budgets are finite. At $R\gg N^{23/2}$ and energy $O(N^{-1})$, (1)--(4) give $\mathcal W_1=O(N^{7/2})$, $\mathcal K_w=O(N^5)$, and the right side of (8) is $O(N^{39/4})$. These conservative powers are uniform along the stated sequences.

Equation (8) is stronger than the unweighted norm capture and does not require a first moment of $\eta$. It controls the intrinsic discarded-component feedback after the exact diagonal (5) is retained.

## Diagonal curvature

Write

$$
\delta_b^2=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2,
\qquad
\widehat M=\sum_\alpha\|\eta_\alpha\|^2.
\tag{9}
$$

The pointwise calculation in [Block line row](block-line-row.md) proves both $W_v(b)=0$ for every internally commuting tuple and the quantitative estimate

$$
\boxed{\quad
\|W_v(b)\|\le CN^{45/2}\frac{\sqrt{\delta_b}}{B^2}
\quad}
\tag{10}
$$

on the ordered root supports. This includes the Berry term in the fixed equivariant section. The bound uses a commuting approximation of distance at most $CN^{3/2}\sqrt{\delta_b}$, obtained by the deterministic nine-stage pinching argument, and parameter derivative bounds for the fast line. It is not a claim that the diagonal is identically zero away from the commuting variety.

The actual state supplies the needed weighted curvature expectation. At each physical configuration in a binary slice,

$$
[b_i,b_j]=\pi_0[X_i,X_j]-[t_i,t_j],
\qquad
\delta_b\le\delta_X+Ct^2.
\tag{11}
$$

Here $\pi_0$ is the block-diagonal orthogonal projection, and $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. On $t\le2$ and $r\ge R\ge4$, the radii $B$ and $r$ are comparable. The $p=1$ [weighted physical form estimate](moving-block.md#weighted-physical-form), the unitary slice transformation, and pointwise contraction by $J^*$ therefore give

$$
\begin{aligned}
\mathcal V_1
&:=\sum_\alpha\int\frac{\delta_{b,\alpha}^2}{B}
  \|\eta_\alpha(b)\|^2\,db\\
&\le\sum_\alpha\int\frac{\delta_{b,\alpha}^2}{B}
  \|u_\alpha(b)\|_f^2\,db\\
&\le C\left[\frac QR+
 \left(C_N+\frac1R+\frac1{R^3}\right)M\right]<\infty.
\end{aligned}
\tag{12}
$$

The term $M/R$ bounds the fast quartic contribution in (11). The argument only uses the cutoff on the original $u$, before projection. It does not assume fast support for $J\eta$ or $w$.

Combining (10)--(12) and Cauchy--Schwarz over slow position and branch label gives

$$
\boxed{
\left(\sum_\alpha
 \|B^{7/4}W_{v_\alpha}\eta_\alpha\|^2\right)^{1/2}
\le CN^{45/2}\mathcal V_1^{1/4}\widehat M^{1/4}.
}
\tag{13}
$$

Indeed, the squared left side is bounded by
$CN^{45}\sum_\alpha\int\delta_bB^{-1/2}\|\eta_\alpha\|^2$, and that last integral is at most $\mathcal V_1^{1/2}\widehat M^{1/2}$. In particular, (13) does not require a positive radial moment of $\eta$.

Moving the diagonal to the right side of the canonical slow equation gives the intrinsic source $h_v=e_v-W_v\eta$. Since $B\ge R/2$,

$$
\boxed{
\begin{aligned}
\left(\sum_\alpha\|B^{3/2}h_{v_\alpha}\|^2\right)^{1/2}
\le C\bigl[&N^8\sqrt{\mathcal W_1}
+N^{21/4}\sqrt{\mathcal K_w}\\
&+N^{45/2}R^{-1/4}
  \mathcal V_1^{1/4}\widehat M^{1/4}\bigr].
\end{aligned}
}
\tag{14}
$$

At mass energy and $R\gg N^{23/2}$, the additional bound $\mathcal V_1=O(N^{3/2})$ follows from (12). The right side of (14) is then $O(N^{39/4}+N^{183/8}R^{-1/4})$. These powers are conservative; finiteness and the distinction between intrinsic and localization sources are the main conclusions.

## Localization source

The [actual projected equation](block-channel-equation.md) contains scalar cutoff terms in addition to (14). Its off-block cutoff source has a three-halves-weighted estimate from the Gaussian third moment. The remaining geometric part, from the radial and root partitions, has gradient of order $1/B$ and currently has only a first-power-weighted estimate. Assigning it the weight $B^{3/2}$ would require a first radius moment of the retained state or a cancellation across charts. Neither is proved here.

Thus (14) closes the intrinsic weighted feedback calculation on an actual state. It does not prove a homogeneous channel equation, a nonzero amount of far exterior norm, or a physical internal spectral atom. Those distinctions remain necessary in applying these estimates to Physics Atlas #70.
