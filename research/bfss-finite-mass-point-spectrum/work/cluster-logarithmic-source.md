# Logarithmic source for a whole interacting cluster product

The batch-85 [rank-cost analysis](rank-cost-logarithmic-stopping.md) replaces the product kernel-moment bound used below by an additive bound and optimizes the logarithmic source majorant with its actual rank-dependent constants retained. The companion [bounded-child mass current](bounded-child-mass-current.md) gives the graded $\sqrt p$ bound and conditional dimer-count consequence. Neither supplies the missing positive-to-positive energy column or high-rank signed-current capture needed for a mass-window exclusion.

## Result

A single logarithmic cutoff of the aggregate internal radius has a small strong charge source on a finite product of complete physical children. The cutoff can stop all children simultaneously. Its estimate retains the entire product zero kernel and permits arbitrary correlations with every spectator and free center.

This is a batch-84 derivation, pending independent review. It extends [the rank-four child partition](logarithmic-child-source-partition.md) and [the combined two-child estimate](deep-cluster-curvature-transfer.md#actual-coefficient-and-deep-localization) to an arbitrary fixed finite cluster pattern. No child coefficient is assigned a sharp spectral interval or treated as an eigenvector.

Let the nontrivial physical factors have ranks $n_1,\ldots,n_p$, let $y_a$ be their complete internal tuples, and put

$$
H_{\pi}=\sum_{a=1}^pH_{n_a},\qquad
X_a=\langle y_a\rangle,\qquad
X=\left(1+\sum_{a=1}^p|y_a|^2\right)^{1/2},
\qquad B=\left(1+|z|^2+\sum_{a=1}^p|y_a|^2\right)^{1/2}.
\tag{1}
$$

The full canonical charge $T_\alpha$ includes these graded physical factors and all free-center and spectator charges, with nonnegative canonical Hamiltonian $\mathscr H\ge H_\pi$. Write $\mathfrak q[v]=\|\mathscr H^{1/2}v\|^2$. If the actual coefficient has

$$
\|\eta_E\|\le M,\qquad
\mathfrak q[\eta_E]\le C_*EM^2,\qquad
\|B^{-s}\eta_E\|\le C_*E^{s/2}M,
\qquad 1<s<7/2,
\tag{2}
$$

then the cosine/sine column $V_{\delta,L}$ defined below satisfies

$$
\boxed{
\|[T_\alpha^\oplus,V_{\delta,L}]\eta_E\|
\le\frac{C_{\pi,s}}L
\left(\sqrt E+(\delta e^{-L})^{-s}E^{s/2}\right)M.
}
\tag{3}
$$

The constant is independent of $\delta,L,E$ at the fixed cluster pattern and allocation constant. Its explicit kernel and Hardy dependence is given below. In particular, at fixed $\delta,L$, the only possibly critical term is $C_{\pi,s}L^{-1}\sqrt E$. No uniformity as ranks or the number of factors grow is claimed.

## Ordered aggregate Hardy bound

For each factor let $P_{0,a}=J_aJ_a^*$ be its entire zero projection and $P_{+,a}=I-P_{0,a}$. The accepted fixed-rank reduced Hardy and whole-kernel moment estimates are

$$
\|X_a^{-1}P_{+,a}w\|
\le h_a\|H_{n_a}^{1/2}w\|,
\qquad A_{a,s}:=\|X_a^sJ_a\|<\infty
\quad(0\le s<7/2).
\tag{4}
$$

These are the full-kernel estimates in [the improved threshold inverse](binary-improved-threshold-inverse.md), at its stated fixed-rank scope. Tensor amplification preserves (4), since the other factors are unrestricted spectators.

The kernel of $H_\pi$ is the whole product kernel. Define

$$
P_{0,\pi}=\prod_{a=1}^pP_{0,a}=J_\pi J_\pi^*,
\qquad J_\pi=\bigotimes_{a=1}^pJ_a,
\qquad P_{+,\pi}=I-P_{0,\pi}.
\tag{5}
$$

If any factor has no zero kernel, $P_{0,\pi}=0$. The ordered decomposition

$$
P_{+,\pi}
=\sum_{a=1}^p
\left(\prod_{b<a}P_{0,b}\right)P_{+,a}
\tag{6}
$$

is exact. Its summands are mutually orthogonal before multiplication by $X^{-1}$; no orthogonality after that multiplication is assumed. Since $X\ge X_a$, the triangle inequality, (4), and commutation of $H_{n_a}$ with the earlier kernel projections give

$$
\boxed{
\|X^{-1}P_{+,\pi}v\|
\le\sum_a h_a\|H_{n_a}^{1/2}v\|
\le h_\pi\|H_\pi^{1/2}v\|,
\qquad h_\pi=\left(\sum_a h_a^2\right)^{1/2}.
}
\tag{7}
$$

The inequality $X^{-1}\le X_a^{-1}$ is applied pointwise after the indicated projection. No radius weight is commuted through a child projection. Equation (7) holds on arbitrary product form vectors, including entangled vectors with all spectators.

The elementary inequality $1+\sum_a u_a\le\prod_a(1+u_a)$ for $u_a\ge0$ gives $X\le\prod_aX_a$. Therefore

$$
A_{\pi,s}:=\|X^sJ_\pi\|
\le\prod_{a=1}^p A_{a,s}<\infty,
\qquad 0\le s<7/2.
\tag{8}
$$

This deliberately coarse product bound exposes its possible deterioration with rank. It uses the complete product kernel, not a selected tensor of ground vectors.

## Kernel weight on a transition

Put $R=\langle z\rangle$, so $B\le RX$ and $B\ge X,R$. The ordered whole-kernel row is

$$
\boxed{
\|R^{-s}J_\pi^*B^s\|
=\|B^sJ_\pi R^{-s}\|
\le A_{\pi,s}.
}
\tag{9}
$$

The equality is adjunction. The bound follows in each spectator fiber from $B^s\le R^sX^s$, and thus preserves arbitrary spectator covariance.

Let $0<k<1$ and let $\mathbf1_{\rm tr}$ be supported where $X\ge kB$. This also implies $X\ge kR$. Applying the $(s-1)$ kernel moment on each fiber and then the ordered row (9) gives

$$
\boxed{
\|(X^{-1}+B^{-1})\mathbf1_{\rm tr}P_{0,\pi}v\|
\le2k^{-s}A_{\pi,s-1}A_{\pi,s}\|B^{-s}v\|,
\qquad 1\le s<7/2.
}
\tag{10}
$$

For example $X^{-1}\mathbf1_{X\ge kR}\le k^{-s}R^{-s}X^{s-1}$. The projection may spread the input outside its original spatial support; (9)--(10) pay for that spreading explicitly.

## Exact scalar column

Choose a fixed smooth nondecreasing $\varphi$ from $0$ to $\pi/2$, constant outside $[0,1]$. For $\delta\in(0,1/2)$ and $L\ge1$, put

$$
k=\delta e^{-L},\qquad
\vartheta=\varphi\left(\frac{\log(X/(\delta B))+L}{L}\right),
\qquad \theta=\cos\vartheta,\quad\zeta=\sin\vartheta,
\qquad V_{\delta,L}=\binom\theta\zeta.
\tag{11}
$$

The near branch stops the whole interacting product: its support has $X\le\delta B$, and it equals one when $X\le kB$. The other branch retains the complete complement. The exact identities are

$$
\theta^2+\zeta^2=1,\qquad
\theta\nabla\theta+\zeta\nabla\zeta=0,\qquad
|\nabla\theta|^2+|\nabla\zeta|^2=|\nabla\vartheta|^2.
\tag{12}
$$

On the transition, $|\nabla\vartheta|\le C L^{-1}(X^{-1}+B^{-1})$. The exact canonical scalar symbol is $[T_\alpha,f]^*[T_\alpha,f]=|\nabla f|^2I/2$ for real $f$. Split the actual input into $P_{+,\pi}v+P_{0,\pi}v$, and use (7) and (10). This gives the all-form estimate

$$
\begin{aligned}
\|[T_\alpha^\oplus,V_{\delta,L}]v\|
\le\frac{C_\varphi}L\bigl(
2h_\pi\mathfrak q[v]^{1/2}
+2k^{-s}A_{\pi,s-1}A_{\pi,s}\|B^{-s}v\|
\bigr).
\end{aligned}
\tag{13}
$$

Equation (3) follows. All sixteen charges obey the same estimate. On a direct sum of actual patterns, use the maximum of their finite constants and the actual summed energy and norm; no count of scalar or chart labels is required.

The unregularized aggregate radius $r_\pi=(\sum_a|y_a|^2)^{1/2}$ can be used in (11) on an exterior continuation branch. Once $B\ge2/k$, its transition has $r_\pi\ge2$, so its derivative is comparable to $X^{-1}$. The remaining fixed-radius region is treated by the actual compact coefficient bound. This comparison is made at fixed $k$; it asserts no uniform compact-radius constant as $k\downarrow0$.

The charge IMS identity and scalar weight identity are exact:

$$
\sum_{f\in\{\theta,\zeta\}}\mathfrak q[fv]
=\mathfrak q[v]+\|[T_\alpha^\oplus,V_{\delta,L}]v\|^2,
\qquad
\sum_{f\in\{\theta,\zeta\}}\|wfv\|^2=\|wv\|^2.
\tag{14}
$$

Here $w$ is any scalar multiplication weight in its natural domain. The proof needs only the first charge form domain. If there are no interacting factors, use the identity stop column and zero continuation column; there is no logarithmic source.

## Connection and spectral consequence

If an actual coefficient satisfies $(T-K)\eta=FQ u+e$, the exact isometric localization is

$$
(T^\oplus-VKV^*)V\eta
=VFQu+Ve+[T^\oplus,V]\eta.
\tag{15}
$$

Every mixed block of $VKV^*$ remains. In particular (13) does not make an inherited critical connection small. An ordinary normalized selector can instead retain its exact Kato connection; this is a separate operation from assigning the logarithmic derivative the small source (13).

There is a second exact convention when the common scalar kernel has separately been controlled. Let $K^\oplus$ be the same complete connection on each scalar copy. Then

$$
(T^\oplus-K^\oplus)V\eta
=V(T-K)\eta+[T^\oplus,V]\eta
-(K^\oplus V-VK)\eta.
\tag{15a}
$$

The last term is the actual connection-cutoff commutator. If its norm on the actual active coefficient is $o(\sqrt E)$, each stopped scalar copy has its own closed source equation. This avoids identifying its unresolved module with later refined modules. It does not assert $VKV^*=K^\oplus$ and does not discard the difference between those conventions. A localized active-collar estimate is enough; an ambient commutator bound is unnecessary.

On a compatible fixed cluster cone, suppose the whole product admits a center-only reference charge

$$
A_\alpha=Q_{\pi,\alpha}
+\Pi_\pi(D_{{\rm center},\alpha}^\oplus-C_{\infty,\alpha}),
\qquad
A_\alpha^2=H_\pi+
(D_{{\rm center},\alpha}^\oplus-C_{\infty,\alpha})^2\ge H_\pi.
\tag{16}
$$

The full graded product charge and its grading act on the complete internal product. If an actual bounded map $F_\pi$ has residual norm $r(E)=\|(A_\alpha F_\pi-F_\pi Q_N)P_N^+(E)\|$, the dominating-charge insertion of [deep-cluster transfer](deep-cluster-curvature-transfer.md#spectral-insertion-with-a-dominating-charge) and the signed product envelope give, for fixed $c>1$,

$$
\begin{aligned}
\|P_N^+(E)F_\pi^*M_{\pi,\alpha}F_\pi P_N^+(E)\|
\le\sum_{a=1}^p\omega_{n_a}(c^2E)
+C_{\pi,c}\left(r(E)+\frac{r(E)^2}{\sqrt E}\right).
\end{aligned}
\tag{17}
$$

The ordinary product form constant $C_{\pi,c}$ is fixed by the child ranks and $c$, rather than by the geometric cutoff or center connection. Every child energy is at most $c^2E$ on the inserted $H_\pi$ interval. The spectral projection is used only to estimate the original form, and is not assumed to preserve its geometric support. Formula (17) is the actual source interface for a fixed-rank induction; proving its residual premise still requires the physical connection and current assembly.

## Provenance

The unit entry was reread in full for batch 84, and the Markdown style skill is applied. The single-child full-kernel moment and reduced Hardy bounds are accepted own-unit inputs. The ordered finite-product estimates and aggregate stopping source are derived here. The spectral consequence uses the already proved dominating-charge lemma at precisely its operator-source scope. No external premise, other research unit, forum, AGENTS2.md, old-file change, shared metadata edit or commit is part of this note. The original increasing-rank finite-mass question remains unresolved.
