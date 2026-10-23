# Paired first-cut curvature at the threshold

**Batch 80 update.** The [complete positive-child current](positive-child-squeeze-current.md) retains the polar-contracted connection used here. Its [paired squeeze commutator](first-cut-child-squeeze-commutator.md) is $o(\sqrt E)$, closing [whole rank-three curvature compression](rank-three-curvature-threshold.md). Different fast kernels and complete partition errors are retained.

**Batch 79 update.** The [actual bounded-current transfer](first-cut-ground-current.md), using [finite-column cross-axis transport](first-cut-finite-column-transport.md), controls the entire ground-to-positive child curvature by $O(E^{3/4})$ on the full positive rank-three low interval. The positive-to-positive forced child block remains. Different fast kernels and every center derivative are retained.

The redundant dyadic decoration of the original root partition can be removed from its actual retained child curvature at an energy-order cost on the full positive low-energy interval. The key is an exact orthogonality of the signed multiplication form after polar contraction. It eliminates both low-discard cross terms before any estimate. The same contraction removes the decoration part of the canonical geometric source up to a right-weighted order-$5/2$ operator, again of energy order on this interval.

This separates the actual paired curvature from the known Coulomb-order connection between individual decoration labels. The finite connection among different first cuts remains. No point-state escape is used, and no full rank-three strict compression theorem is asserted. This is a batch-78 forward derivation, pending independent review.

## Result

Fix a physical rank $n$ and an admissible fixed floor $R$. Use the original one-refinement analysis and denote its exterior coefficient by $\eta=F_{\rm dec}u$. A label consists of a binary first cut $c=(e,h)$ and its redundant dyadic decoration $\nu$. Copies with the same $c$ have the same exact slice, fast section, gate, band cutoff, canonical product charges and child multiplier.

Let $N_0$ be the real unit decoration column evaluated at zero fast coordinate, defined below. Set

$$
\chi=N_0^*\eta,\qquad
\delta=(I-N_0N_0^*)\eta,
\qquad
\eta=N_0\chi+\delta.
\tag{1}
$$

Write $M_{{\rm dec},\alpha}$ for the original graded child curvature sum on decorated copies, and $M_{{\rm cut},\alpha}$ for the same sum on one copy of each first cut. Then

$$
\boxed{
M_{{\rm dec},\alpha}[\eta,\eta]
=M_{{\rm cut},\alpha}[\chi,\chi]
+M_{{\rm dec},\alpha}[\delta,\delta].
}
\tag{2}
$$

There are no mixed terms in (2). For all reduced physical form vectors,

$$
\boxed{
|M_{{\rm dec},\alpha}[\delta,\delta]|
\le C_{n,R}q_n[u],
\qquad u\in D(q_n)\cap(\ker h_n)^\perp.
}
\tag{3}
$$

Consequently, on $P_n^+(E)=\mathbf1_{(0,E]}(h_n)$,

$$
\boxed{
\left\|P_n^+(E)\left(
F_{\rm dec}^*M_{{\rm dec},\alpha}F_{\rm dec}
-(N_0^*F_{\rm dec})^*M_{{\rm cut},\alpha}(N_0^*F_{\rm dec})
\right)P_n^+(E)\right\|
\le C_{n,R}E.
}
\tag{4}
$$

The contraction also has the exact norm identity

$$
\|\eta\|^2=\|\chi\|^2+\|\delta\|^2,
\qquad
\|\delta\|\le C_{n,R}\|\rho^{-3}u\|,
\quad \rho=(1+r^2)^{1/2}.
\tag{5}
$$

The weighted Hardy estimate at exponent two therefore makes the additional norm-squared loss in (5) $O(E^2)$ on the full positive low interval. No independent channel or different-cut identification replaces the original coefficient.

At canonical charge level, the decoration source disappears up to an operator $G_\alpha$ satisfying

$$
\boxed{\|G_\alpha u\|_{\rm rms}
\le C_{n,R}\|\rho^{-5/2}u\|,
\qquad
\|G_\alpha P_n^+(E)\|_{\rm rms}\le C_{n,R}E.}
\tag{6}
$$

The surviving geometric term is the actual grouped first-cut row $\Gamma_{\rm cut}[Q_\alpha,r]$. Its general inverse-radius bound is retained. Equation (6) removes only the redundant decoration part, and does not assert that the entire canonical residual is $o(\sqrt E)$.

## Original polar column

The construction is the one already defined in [the first-cut source reduction](stopped-first-cut-source.md#original-polar-column-without-a-small-denominator). Let $u_m$ be the original nonnegative dyadic profiles, with $\sum_{m\ge0}u_m(t)^2=1$, and put

$$
U(t)=(u_m(t))_{m\ge0},\qquad
w_+(t)=\sqrt{1-u_0(t)^2}.
\tag{7}
$$

There is a globally defined smooth unit column $\widehat W$ with $ (u_m(t))_{m\ge1}=w_+(t)\widehat W(t)$: it is the constant first basis vector for $t\le2$ and the original noncollision column for $t\ge2$. These definitions agree to all orders at two. No division by $w_+$ is performed at its zero set.

For the first cut $c=(e,h)$, set $t_i=g_{e,i}/s$, with the original root scale $s=r/(16n^{3/2})$. Including the unchanged exterior radial factor in $r_c$, the exact original scalar column is

$$
\begin{aligned}
r_c&=\rho_1(r/R)\,\omega_e
\prod_{i<h}u_0(t_i)\,w_+(t_h),\\
n_c&=\widehat W(t_h)\otimes\bigotimes_{i>h}U(t_i),\\
a_{c\nu}&=r_cn_{c\nu},
\qquad \|n_c\|_{\ell^2(\nu)}=1,
\qquad n_c^*dn_c=0.
\end{aligned}
\tag{8}
$$

Let $N=\operatorname{diag}_c n_c$ on physical cut copies and let $r=(r_c)_c$ be the grouped scalar analysis. Thus $a=Nr$, $N^*N=I$, and $\sum_cr_c^2=\rho_1^2\le1$. The retained radial core is unaffected throughout this note.

In the exact slice of a fixed cut, the selected-axis matrix is $X_e=b_e$, the fast component in that axis is zero, and

$$
r^2=B^2+|t|^2,\qquad B=\|b\|.
\tag{9}
$$

Define $n_c^0(b)=n_c(b,0)$ and $N_0=\operatorname{diag}_c n_c^0$. Use the unit multiplier extension from the cited first-cut construction away from the actual exterior. It agrees on every analyzed support and has bounded canonical commutator. In particular,

$$
N_0^*N_0=I,
\qquad
N_0^*[T_\alpha,N_0]=0,
\qquad
\|[T_\alpha,N_0](b)\|_{\ell^2}\le C_{n,R}/B
\tag{10}
$$

on the exterior. Here $T_\alpha$ denotes the unchanged canonical product charge, with the same charge on every decoration of a fixed cut. The potential commutes with the real scalar column; (10) follows from its unit normalization and first-derivative budget. These properties preserve all canonical charge domains needed below.

## Fast transport on the actual root map

Let $\Gamma_c=\vartheta_c\sigma_cJ_c^*U_c\zeta_c$ be the original partial-chart extraction, and use its identical copies in $\Gamma_{\rm dec}$. Put

$$
\mathcal T=\Gamma_{\rm dec}N-N_0\Gamma_{\rm cut}.
\tag{11}
$$

Every factor other than $n_c$ is the same on its decoration copies. The dependence of $n_c$ on the fast variable is only through the radius in the arguments $g_{e,i}/s$; their numerators depend on $b_e$ alone. The original profile derivative bounds and the finite tensor-product square sum therefore give

$$
\|n_c(b,t)-n_c^0(b)\|_{\ell^2}
\le C_n\frac{|t|^2}{B^2},
\qquad |t|\le2.
\tag{12}
$$

One can see (12) by integrating the bounded logarithmic profile derivative from $B$ to $\sqrt{B^2+|t|^2}$. This does not require a Hessian of an ordered eigenvalue gap.

The actual common Gaussian has $\||t|^2\chi_c^{\rm f}\|\le C_n/B$. Thus the fiber row in (11), with the original $\sigma_c,\vartheta_c,\zeta_c$ retained, has norm at most $C_nB^{-3}$. The matching root norm budget and comparison of both gated radii imply

$$
\boxed{
\|\mathcal T r u\|\le C_{n,R}\|\rho^{-3}u\|.
}
\tag{13}
$$

The same proof allows any fixed redistribution of radius weights between input and output. It sums the decoration column before taking its norm; no factor counting dyadic labels occurs.

Since

$$
\eta=\Gamma_{\rm dec}Nru
=N_0\Gamma_{\rm cut}ru+\mathcal T r u,
\tag{14}
$$

the orthogonal decoration defect in (1) is $\delta=(I-N_0N_0^*)\mathcal T r u$. This proves the second assertion of (5). It does not identify $\chi$ with $\Gamma_{\rm cut}ru$: their exact difference remains $N_0^*\mathcal T r u$.

## Exact curvature orthogonality

On each cut all copies of $M_s$ are identical graded multiplication forms on the same ordinary physical product. Real scalar entries of $N_0$ commute with them. Hence, on the compact canonical core,

$$
N_0^*M_{{\rm dec},\alpha}N_0=M_{{\rm cut},\alpha},
\qquad
M_{{\rm dec},\alpha}[N_0\chi,\delta]
=M_{{\rm cut},\alpha}[\chi,N_0^*\delta]=0.
\tag{15}
$$

The adjoint pairing is zero as well. The weak signed forms and the graph-bounded multiplier maps extend (15) to the actual coefficients by closure. This proves (2). In particular, the estimate is not a triangle-inequality treatment of two small-norm errors against an unbounded multiplier.

Let $\mathfrak q$ be the canonical direct-sum energy. The [weighted actual allocation](physical-charge-form-envelope.md#weighted-actual-allocation) and (10) give

$$
\begin{aligned}
\mathfrak q[\eta]^{1/2}
&\le C_{n,R}\left(q_n[u]^{1/2}+\|\rho^{-1}u\|\right),\\
\mathfrak q[\chi]^{1/2}+\mathfrak q[\delta]^{1/2}
&\le C_{n,R}\left(q_n[u]^{1/2}+\|\rho^{-1}u\|\right).
\end{aligned}
\tag{16}
$$

For the second line, commute a canonical charge through $N_0^*$ and $N_0$ and use $\|B^{-1}\eta\|\le C_n\|\rho^{-1}u\|$, which follows directly from the original gated contraction. No second charge derivative or higher canonical energy moment is invoked.

For $u\perp\ker h_n$, the reduced Hardy inequality bounds the right side of (16) by $C_{n,R}q_n[u]^{1/2}$, and (13) gives $\|\delta\|\le C_{n,R}q_n[u]^{1/2}$. The [signed charge-form envelope](physical-charge-form-envelope.md) is valid for the complete graded child row, so

$$
|M_{{\rm dec},\alpha}[\delta,\delta]|
\le C_n\left(\mathfrak q[\delta]
+\mathfrak q[\delta]^{1/2}\|\delta\|\right)
\le C_{n,R}q_n[u].
\tag{17}
$$

This proves (3), and polarization on the original positive spectral interval proves (4). The higher [weighted Hardy bound](point-weighted-hardy-escape.md) at exponent two gives $\|\rho^{-3}P_n^+(E)\|\le\|\rho^{-2}P_n^+(E)\|\le C_nE$, which proves the stated additional norm-squared loss after (5).

## Canonical decoration source

The corresponding source cancellation can be quantified directly at one refinement. Define

$$
\mathcal A_\alpha
=\Gamma_{\rm dec}[Q_\alpha^{\oplus},N]
-[T_\alpha,N_0]\Gamma_{\rm cut}.
\tag{18}
$$

This is a zeroth-order extraction row. The exact sliced charge has the canonical slow symbol, its frozen fast symbol, and the original missing-momentum symbol whose coefficient is linear in $t$ and bounded by $C_n|t|/B$. The scalar derivatives obey

$$
\begin{aligned}
\|d_tn_c\|_{\ell^2}&\le C_n|t|/B^2,\\
\|d_bn_c-d_bn_c^0\|_{\ell^2}&\le C_n|t|^2/B^3,\\
\|d_bn_c\|_{\ell^2}&\le C_n/B.
\end{aligned}
\tag{19}
$$

The middle inequality compares first derivatives at the same ordered slow tuple. The weak gap derivative is unchanged when only $t$ is set to zero, so only scalar profile coefficients and the radius are differentiated; no spectral-gap Hessian is used. The canonical slow Clifford symbol commutes through the even fast section. Therefore the first moment of the Gaussian bounds the fast-symbol and missing-momentum parts of (18) by $C_nB^{-5/2}$, while its second moment bounds the slow difference by $C_nB^{-4}$. Consequently

$$
\boxed{
\|\mathcal A_\alpha r u\|_{\rm rms}
\le C_{n,R}\|\rho^{-5/2}u\|.
}
\tag{20}
$$

For the exact cancellation, retain the original local extraction residual

$$
\mathcal R_{\alpha}^{\rm loc}
=T_\alpha^{\rm dec}\Gamma_{\rm dec}
-\Gamma_{\rm dec}Q_\alpha^{\oplus}.
\tag{21}
$$

It contains the original fast-gate, common-band, normal-feedback and diagonal terms. None is estimated away in the following identity. The original canonical equation for $\eta$ has scalar source $\Gamma_{\rm dec}[Q_\alpha^{\oplus},Nr]u$. Apply $N_0^*$ and the ordinary charge product rule. Equations (10)--(11), (18) give

$$
\boxed{
T_\alpha^{\rm cut}\chi-(N_0^*F_{\rm dec})Q_\alpha u
=N_0^*\mathcal R_{\alpha}^{\rm loc}Nru
+\Gamma_{\rm cut}[Q_\alpha,r]u
+G_\alpha u,
}
\tag{22}
$$

where the complete new error is exactly

$$
\boxed{
G_\alpha
=N_0^*\mathcal A_\alpha r
+[T_\alpha,N_0^*]\mathcal T r
+N_0^*\mathcal T[Q_\alpha,r].
}
\tag{23}
$$

Indeed the two apparent orientation terms are $N_0^*[T_\alpha,N_0]\Gamma_{\rm cut}ru$ and $[T_\alpha,N_0^*]N_0\Gamma_{\rm cut}ru$; both vanish by (10). The other terms are exactly (23), so the scalar source has not been deleted without its transport error.

The first term of (23) has order $5/2$ by (20). Each other term combines the order-three transport in (13) with one original inverse-radius scalar derivative, hence has order four. Original gated endpoint comparison justifies their weight redistribution. This proves the first estimate in (6). The exponent-two weighted Hardy bound then proves its full-interval $O(E)$ consequence. This source cancellation uses the same contraction $N_0^*$ for all sixteen charges.

## The rank-three two-block coefficient

The paired cancellation has a concrete interpretation in the actual $2+1$ geometry. Summing the original decoration weights at a fixed first cut gives exactly

$$
\sum_\nu a_{e,h,\nu}^2
=\rho_1^2\omega_e^2
\prod_{i<h}u_0(g_i/s)^2
\bigl(1-u_0(g_h/s)^2\bigr).
\tag{24}
$$

All later-gap decorations have disappeared by their quadratic normalization. This is an identity for the original weights, not a new partition assigned to the physical input.

In the rank-three $2+1$ chart, write the internal rank-two coordinate as $x$ and the canonical center as $c$, with $L=|c|$. On $|x|\le\epsilon_3 L$ and the original tube $|t|\le2$, for a sufficiently small fixed $\epsilon_3$, every active axis has one cross-block gap greater than $2s$ and every internal gap smaller than $s$. Thus only the first cut separating that same rank-two block survives. Orientation changes only exchange its two ordered sides. Its grouped amplitude is exactly $r_c=\omega_e$ on the radial exterior plateau.

The individual dyadic amplitudes can have a term linear in $\lambda(x_e)/L$, as in [the actual ground-row obstruction](ground-row-geometry.md). If $a_\nu=a_\nu^\infty+d_\nu\lambda/L+O(L^{-2}|x|^2)$, equation (24) gives

$$
\boxed{\sum_\nu a_\nu^\infty d_\nu=0,
\qquad
\sum_\nu a_\nu d_xa_\nu
=\omega_e d_x\omega_e
=O(|x|L^{-2}).}
\tag{25}
$$

The first-order internal spectral-edge coefficient therefore cancels in the complete paired scalar quantity even though an individual ambient connection entry has size $L^{-1}$.

This statement has a whole-kernel version on a fixed canonical two-block product. Put $P_{0,2}=\mathbf1_{\{0\}}(h_2)$ and

$$
A_2=\||x|P_{0,2}\|,\qquad A_4=\||x|^2P_{0,2}\|.
\tag{26}
$$

Both are finite by the accepted uniform zero-mode moments. The grouped scalar column obeys

$$
\begin{aligned}
\|(r-r^\infty)P_{0,2}\|_{\ell^2}&\le C A_4L^{-2},\\
\|d_xr\,P_{0,2}\|_{\ell^2}&\le C A_2L^{-2},\\
\|(d_cr-d_cr^\infty)P_{0,2}\|_{\ell^2}&\le C A_4L^{-3}.
\end{aligned}
\tag{27}
$$

Inside the two-block tube these are the Taylor estimates for the axis weights, whose internal dependence begins quadratically. Outside it, the original quadratic partition and derivative budget combine with the second and fourth ground moments. Other first cuts occur only in this latter region. The same algebra as in [the saturated scalar comparison](saturated-root-frame.md#charge-and-connection-comparison) therefore compares the paired scalar connection with a free-center scalar connection up to $C(A_2L^{-2}+A_4L^{-3})$ on the whole ground column and row. That free-center connection commutes with the child Hamiltonian, including its conserved grading. No zero-mode uniqueness is needed.

Equations (24)--(27) concern this fixed canonical product. They do not replace different-axis fast-extracted kernels by the identity or make the actual range of the complete finite-cut map a direct sum of independent free channels.

## Remaining threshold interface

Combining (4) with [the complete normal-curvature error](normal-curvature-threshold-error.md) gives, at every fixed rank,

$$
\left\|P_n^+(E)\left(
M_{n,\alpha}-(N_0^*F_{\rm dec})^*
M_{{\rm cut},\alpha}(N_0^*F_{\rm dec})
\right)P_n^+(E)\right\|
\le C_{n,R}E^{3/4}.
\tag{28}
$$

Thus the remaining form in the full-window problem can be taken on the actual finite first-cut contraction, with no dyadic decoration curvature left at the charge scale. Its canonical source is (22), including the genuine first-cut amplitude row and all original local extraction terms. The same-axis part is confined to the original collision/noncollision transition; different-axis blocks retain their actual coordinate and fast-state kernels, as in the accepted first-cut source theorem.

The [spectral-moment descent criterion](spectral-moment-curvature-descent.md) gives a separate route if a sufficiently strong canonical graph moment of this actual contracted coefficient can be proved. No such second or fractional higher-energy allocation is established here. In particular, the first charge-form bound (16) is not promoted to a higher moment by differentiation of its norm estimate.

The exact entry was read in full. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was used. The new result is the exact paired-form orthogonality, its energy-order threshold cost, and the explicit first-root source transport estimate (18)--(23). Earlier scalar polar identities and complete physical maps are retained at their original scope. The full rank-three and all-fixed-rank strict spectral-window question remains open; the original increasing-rank existence problem is unchanged.
