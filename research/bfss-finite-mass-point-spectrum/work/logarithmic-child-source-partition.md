# Logarithmic child partition in the actual source equation

The batch-84 [whole-product logarithmic source](cluster-logarithmic-source.md) extends this estimate to the aggregate internal radius of any fixed finite product, retaining its entire joint kernel. The [coherent cover](fixed-rank-coherent-cover.md) and [finite source/current recurrence](finite-coherent-forest-current.md) use it in the [all-fixed-rank curvature induction](fixed-rank-curvature-induction.md). No quantitative control of the source constants or curvature modulus as rank grows is claimed.

## Result

A quadratic scalar partition across a logarithmically wide child-to-parent radius ratio has a small **strong canonical source** on the actual low-energy coefficient. The estimate uses the full positive child space and the entire zero kernel. It does not assign a spectral window to a forced child or assume uniqueness of its ground state.

Let $\eta_E$ be the original canonical coefficient at fixed rank four, with its actual orthogonal pattern labels, and assume the established bounds

$$
\|\eta_E\|\le M,\qquad
\mathfrak q[\eta_E]\le C_*EM^2,\qquad
\|B^{-2}\eta_E\|\le C_*EM.
\tag{1}
$$

Here $\mathfrak q$ is the complete canonical product energy and $B$ is the regularized total canonical radius. These are applied to the original positive physical window, denoted $P_4^+(E)=\mathbf1_{(0,E]}(H_4)$, or to an actual coefficient for which (1) has separately been proved. An inverse-radius estimate tending to zero is not asserted on a fixed parent zero-mode component.

For $0<\delta<1/2$ and $L\ge1$, the construction below gives a real scalar isometry $V_{\delta,L}$ with one branch supported where every nontrivial child satisfies $\langle x_a\rangle\le\delta B$. Its full canonical commutator column obeys

$$
\boxed{
\|[T^\oplus_\alpha,V_{\delta,L}]\eta_E\|
\le\frac C L\left(\sqrt E+\delta^{-2}e^{2L}E\right)M.
}
\tag{2}
$$

The constant is uniform in $\delta,L,E$; it depends on the fixed-rank child Hardy and whole-kernel moment constants and on the bounds in (1). The same estimate holds in the sixteen-charge root-mean-square norm and for actual finite charge multiplets.

There is a useful simultaneous choice. If

$$
\delta(E)=E^a,\qquad L(E)=c\log(1/E),\qquad
a>0,\quad c>0,\quad a+c<\frac14,
\tag{3}
$$

then the complete new source is $o(\sqrt E)$, while the near branch is supported in the deepening region $\langle x_a\rangle/B\le E^a$ and equals one when every ratio is at most $E^{a+c}$. The exact quadratic partition preserves all supplied global inverse-radius norms and keeps the summed canonical energy $O(E)$. Only the first charge form domain is used.

The complete existing connection remains as $V_{\delta,L}\mathcal B_\alpha V_{\delta,L}^*$, with every cross-label block retained. Its original source and any subsequent spectral-filter feedback are displayed below. Thus (2) controls the new localization source; it does not by itself make an already critical inherited connection small or prove coverage by the near branch.

This is a batch-83 derivation, pending independent review. The main accepted inputs are the [whole-kernel moment and reduced Hardy theorem](binary-improved-threshold-inverse.md), the actual canonical charge structure, and the stated actual low-energy bounds (1).

## Canonical product and whole kernel

On one actual exterior pattern, write

$$
\mathcal H=\left(\bigotimes_{a=1}^p\mathcal H_{n_a}\right)
\otimes\mathcal H_{\rm sp},\qquad
\mathscr H=\sum_{a=1}^pH_{n_a}+K_{\rm sp},\qquad
T_\alpha^2=\mathscr H.
\tag{4}
$$

Every interacting child is an ordinary physical child. At rank four, $n_a\le3$ and $p\le2$. The spectator includes all free centers, unchanged coordinates and fermions. The full graded product charges are used. The scalar symbol is exact:

$$
[T_\alpha,f]^*[T_\alpha,f]
=\frac12|\nabla f|^2I
\quad\text{for real scalar }f.
\tag{5}
$$

Set

$$
X_a=\langle x_a\rangle,\qquad
B=\left(1+|z|^2+\sum_a|x_a|^2\right)^{1/2},\qquad
R_a=\left(1+|z|^2+\sum_{b\ne a}|x_b|^2\right)^{1/2}.
\tag{6}
$$

Thus $B^2=R_a^2+|x_a|^2$, $B\ge X_a,R_a$, and $B\le R_aX_a$. These are canonical-coordinate identities, before any child projection. A fixed equivalent mass-normalized radius changes only constants. The original unregularized radius is also equivalent on its fixed exterior support.

For child $a$, retain the full projections and a whole-kernel isometry

$$
P_{0,a}=\mathbf1_{\{0\}}(H_{n_a})=J_aJ_a^*,\qquad
P_{+,a}=I-P_{0,a},\qquad
A_{a,s}=\|X_a^sJ_a\|<\infty\quad(0\le s<7/2).
\tag{7}
$$

The accepted theorem gives (7), including the whole possibly multidimensional kernel. If that kernel is zero, the corresponding terms below vanish. It also gives the reduced Hardy form, tensoring with arbitrary spectators:

$$
\|X_a^{-1}P_{+,a}v\|
\le h_a\|H_{n_a}^{1/2}v\|,
\qquad v\in D(\mathscr H^{1/2}).
\tag{8}
$$

No child spectral restriction is needed in (8). Nonnegativity gives $\sum_a\|H_{n_a}^{1/2}v\|^2\le\mathfrak q[v]$.

## Ordered kernel-weight transfer

The parent radius depends on the projected child coordinate, so it is not commuted through $P_{0,a}$. Instead, the pointwise inequality $B\le R_aX_a$ and adjunction prove the ordered operator bound

$$
\boxed{
\|R_a^{-s}J_a^*B^s\|
=\|B^sJ_aR_a^{-s}\|
\le A_{a,s},\qquad 0\le s<7/2.
}
\tag{9}
$$

For example, the adjoint acts at each spectator coordinate by inserting a whole-kernel vector; its squared norm is bounded by that vector's $X_a^{2s}$ moment. The bound is independent of the spectator coordinate and preserves its full covariance. Consequently, for $v_a=J_a^*v$,

$$
\|R_a^{-s}v_a\|\le A_{a,s}\|B^{-s}v\|.
\tag{10}
$$

Let $0<k<1$ and let $\mathbf1_{\rm tr,a}$ be supported where $X_a\ge kB$. In each spectator fiber this implies $X_a\ge kR_a$. For $1\le s<7/2$,

$$
\|X_a^{-1}\mathbf1_{\rm tr,a}J_av_a\|_{x_a}
\le k^{-s}R_a^{-s}A_{a,s-1}\|v_a\|.
\tag{11}
$$

Since $B^{-1}\le X_a^{-1}$, integrating (11) and then using (10) gives

$$
\boxed{
\|(X_a^{-1}+B^{-1})\mathbf1_{\rm tr,a}P_{0,a}v\|
\le2k^{-s}A_{a,s-1}A_{a,s}\|B^{-s}v\|.
}
\tag{12}
$$

At $s=2$, only the first and second whole-kernel norm moments occur. There is no assertion that $P_{0,a}v$ retains the geometric support of $v$. Its possible spatial spreading has been paid through the exact ordered row (9).

## Exact logarithmic quadratic partition

Choose a fixed smooth nondecreasing angle $\varphi$ with values in $[0,\pi/2]$, equal to zero on $(-\infty,0]$ and to $\pi/2$ on $[1,\infty)$. Put

$$
k=\delta e^{-L},\qquad
t_a=\frac{\log(X_a/(\delta B))+L}{L},\qquad
\vartheta_a=\varphi(t_a),\qquad
f_{a,0}=\cos\vartheta_a,\quad f_{a,1}=\sin\vartheta_a.
\tag{13}
$$

The phase derivative is supported on $kB<X_a<\delta B$ and satisfies

$$
|\nabla\vartheta_a|
\le\frac{C_\varphi}{L}
(X_a^{-1}+B^{-1})\mathbf1_{\rm tr,a}.
\tag{14}
$$

For $\sigma\in\{0,1\}^p$, define

$$
\chi_\sigma=\prod_{a=1}^pf_{a,\sigma_a},\qquad
V_{\delta,L}v=(\chi_\sigma v)_\sigma.
\tag{15}
$$

The near branch is $\sigma=(0,\ldots,0)$. Direct differentiation of the sine/cosine pairs gives the exact identities

$$
\boxed{
\sum_\sigma\chi_\sigma^2=1,\qquad
\sum_\sigma\chi_\sigma\nabla\chi_\sigma=0,\qquad
\sum_\sigma|\nabla\chi_\sigma|^2
=\sum_{a=1}^p|\nabla\vartheta_a|^2.
}
\tag{16}
$$

The mixed phase terms cancel by $\sum_{\epsilon=0}^1f_{a,\epsilon}\partial_{\vartheta_a}f_{a,\epsilon}=0$. Thus no number of scalar labels appears in the derivative budget. Apply (15) separately to every actual exterior pattern, and use the identity column on the retained core or on a pattern without an interacting child. The resulting complete direct-sum scalar map is still an isometry. Every original label remains present.

## Strong source estimate

Let

$$
\mathcal L_\alpha=[T_\alpha^\oplus,V_{\delta,L}],\qquad
\mathcal L_\alpha v=([T_\alpha,\chi_\sigma]v)_\sigma.
\tag{17}
$$

Equations (5) and (16) give

$$
\|\mathcal L_\alpha v\|^2
=\frac12\sum_a\|\,|\nabla\vartheta_a|v\|^2.
\tag{18}
$$

For each phase, split its actual input as $P_{+,a}v+P_{0,a}v$. Since $B^{-1}\le X_a^{-1}$, (8) controls the complete positive part of (14). Equation (12) controls its entire zero-kernel part. Cauchy--Schwarz over the at most two children then proves the all-form estimate

$$
\boxed{
\|\mathcal L_\alpha v\|
\le\frac {C_s} L\left(
\mathfrak q[v]^{1/2}+k^{-s}\|B^{-s}v\|
\right),\qquad 1\le s<7/2.
}
\tag{19}
$$

The constant can be taken from the maximum Hardy constant and the finite sum of $A_{a,s-1}A_{a,s}$. On an orthogonal sum of actual patterns, another Cauchy--Schwarz inequality uses the summed canonical energy and norm; it does not count chart labels. Equation (2) follows directly from (1) and (19) at $s=2$.

There is also an ordered output-kernel version. Let $\mathcal L_{\alpha,a}$ be the contribution to (17) obtained by differentiating phase $a$ only, so $\mathcal L_\alpha=\sum_a\mathcal L_{\alpha,a}$. For $1\le s<7/2$,

$$
\boxed{
\|P_{0,a}^\oplus\mathcal L_{\alpha,a}B^s\|
\le\frac C L k^{-s}A_{a,s-1}.
}
\tag{20}
$$

To prove this, take the adjoint row. On its transition, $B^s(X_a^{-1}+B^{-1})\le2k^{-s}X_a^{s-1}$. The scalar coefficients multiplying $[T_\alpha,\vartheta_a]$ have sum of squares one over $\sigma$. Pointwise Cauchy--Schwarz in that row followed by the whole-kernel $X_a^{s-1}$ moment gives (20). Thus it introduces no count of scalar labels. The estimate concerns the derivative of this child's phase; a derivative belonging to another child is not asserted to be small after projection onto $P_{0,a}$ alone.

## Energy and global weight

The cutoff functions are bounded smooth gauge-invariant scalar multipliers with bounded first derivatives. They preserve the canonical charge form domain. Expanding the square of $T_\alpha\chi_\sigma v$ and using the middle identity of (16) yields the exact charge IMS identity

$$
\boxed{
\sum_\sigma\mathfrak q[\chi_\sigma v]
=\mathfrak q[v]+\|\mathcal L_\alpha v\|^2.
}
\tag{21}
$$

The expression is independent of the chosen unit charge. It extends from the compact physical product core by the ordinary first-graph approximation. No second charge, Hamiltonian operator domain, or differentiated source is needed.

For every scalar global weight $w$, in its natural multiplication domain,

$$
\boxed{
\sum_\sigma\|w\chi_\sigma v\|^2=\|wv\|^2.
}
\tag{22}
$$

In particular, all already proved bounds $\|B^{-s}\eta_E\|\le C_sE^{s/2}M$ are preserved exactly by the complete localized column. This statement commutes only scalar multipliers; it does not commute a radius weight through a child spectral projection. Equation (21) and (2) also show

$$
\sum_\sigma\mathfrak q[\chi_\sigma\eta_E]
\le C_*EM^2+
\frac C{L^2}\left(E+k^{-4}E^2\right)M^2.
\tag{23}
$$

For fixed $\delta,L$, this is $O_{\delta,L}(E)$; for the varying choice (3), it is $C_*E+o(E)$ times $M^2$. Any further weighted graph estimate requires only the explicit first-graph product rule $T(wv)=wTv+[T,w]v$, but no additional weighted graph estimate is assumed in (22)--(23).

## Small source with a deepening near branch

For (3), $k(E)=E^{a+c}$. Therefore (2) becomes

$$
\boxed{
\|\mathcal L_\alpha(E)\eta_E\|
\le\frac{C}{c\log(1/E)}
\left(\sqrt E+E^{1-2(a+c)}\right)M
=o(\sqrt E)M.
}
\tag{24}
$$

For example, $a=c=1/16$ gives a near support $X_a/B\le E^{1/16}$, an inner plateau $X_a/B\le E^{1/8}$, and a source bounded by $C(\sqrt E+E^{3/4})/\log(1/E)$. These estimates hold uniformly on the original physical positive low window whenever (1) is uniform there. They use no point-state wavelength improvement.

When the supplied global inverse-moment estimate is available at a general $1<s<7/2$, equation (19) gives the stronger range

$$
\boxed{
\|\mathcal L_\alpha(E)\eta_E\|
\le\frac{C_s}{c\log(1/E)}
\left(\sqrt E+E^{s(1/2-a-c)}\right)M
=o(\sqrt E)M,
\qquad a+c<\frac{s-1}{2s}.
}
\tag{24a}
$$

Thus every $a+c<5/14$ can be used by first choosing a fixed admissible $s<7/2$ sufficiently close to $7/2$. The endpoint $5/14$ is not claimed. This variant requires the corresponding already proved actual $B^{-s}$ estimate, rather than inferring it from (1) alone.

All branches of the quadratic partition remain. The near branch can have small or large norm; (24) makes no capture claim for it. The other branches carry the exact remaining coefficient and source. Their retained support provides the corresponding lower child-to-parent radius ratio, with the logarithmic transition fully included.

## Complete corrected equation

Suppose the actual coefficient satisfies the complete corrected equation

$$
(T_\alpha+\mathcal B_\alpha)\eta
=q\eta\Gamma_\alpha+s_\alpha,
\tag{25}
$$

where $\mathcal B_\alpha$ retains the full center and mixed connection, including its actual nonlocal kernels. Define on the enlarged scalar-label space

$$
\mathcal B_\alpha^V=V\mathcal B_\alpha V^*,\qquad V=V_{\delta,L}.
\tag{26}
$$

Because $V^*V=I$, the exact localized equation is

$$
\boxed{
(T_\alpha^\oplus+\mathcal B_\alpha^V)V\eta
=q(V\eta)\Gamma_\alpha+Vs_\alpha+\mathcal L_\alpha\eta.
}
\tag{27}
$$

Its connection blocks are $\chi_\sigma\mathcal B_\alpha\chi_\tau$. Keeping only the diagonal blocks would change (27). No assumption that the center connection commutes with the child-radius cutoff is made. The sole added source in this exact isometric localization is the strong $\mathcal L_\alpha\eta$ estimated above. The inherited source remains $Vs_\alpha$ in its original order.

For the full original physical low window, the canonical form of the same identity is

$$
(T_\alpha^\oplus VF-VFQ_{4,\alpha})P_4^+(E)
=V(T_\alpha F-FQ_{4,\alpha})P_4^+(E)
+\mathcal L_\alpha F P_4^+(E).
\tag{28}
$$

Thus (24) applies to an actual strong source operator after the original analysis map, not only to a commutator inside a bounded quadratic form. The complete original canonical residual in the first term of (28) is not replaced by an intrinsic source with a better weight.

If a canonical spectral projection $\Pi$ is subsequently inserted, it commutes with the canonical product charges but need not commute with $\mathcal B_\alpha^V$. Its exact compressed equation retains the feedback

$$
\begin{aligned}
(T_\alpha^\oplus+\Pi\mathcal B_\alpha^V\Pi)\Pi V\eta
={}&q(\Pi V\eta)\Gamma_\alpha
+\Pi(Vs_\alpha+\mathcal L_\alpha\eta)\\
&-\Pi\mathcal B_\alpha^V(I-\Pi)V\eta.
\end{aligned}
\tag{29}
$$

Equation (24) makes the new scalar localization compatible with a source estimate at the charge scale. It does not remove the final term in (29), prove that the original residual in (28) is $o(\sqrt E)$, or preserve geometric support after $\Pi$. Those requirements remain explicit in any further spectral insertion.

## Provenance

The full unit entry was reread for batch 83, and the Markdown style skill is applied. The whole-kernel moments and reduced Hardy inequality are accepted own-unit inputs. A focused helper derived the ordered kernel transfer and its output-row version; the exact multiple-child partition, strong source estimate, varying-parameter consequence, global-weight identity and retained-connection equation are derived here. No external source, other research unit, forum or AGENTS2.md was used. Only this new note was created, with no historical proof or shared metadata edit and no commit. The increasing-rank finite-mass point-spectrum problem remains unresolved.
