# Radial control at the physical charge scale

## Result and scope

At each fixed rank, the full radial half-density derivative is controlled by the physical charge norm and one inverse radius. The same estimate places every normalized radial Clifford image in the physical charge form domain. On the complement of the full zero eigenspace, the reduced Hardy estimate absorbs that inverse radius, so both quantities are of charge order on the entire positive low spectral interval.

The proof uses the signed mixed-form envelope for the actual quadratic charge multiplier. It does not estimate the absolute-value multiplier or discard a fermionic component. The radial response identity is applied first to compact physical vectors away from the origin, where every product is an actual vector. A dyadic square partition and local ellipticity then give the global closed-domain result.

Fix $N\ge2$, write $D=9(N^2-1)$ and $\rho=(1+r^2)^{1/2}$, and use the actual physical quantities

$$
Q_\alpha^2=H,\qquad
\mathfrak q[u]=\|H^{1/2}u\|^2=\|Q_\alpha u\|^2,\qquad
\widehat C_\alpha=\frac{\sqrt2\,C_\alpha}{r},
\qquad C_\alpha=c_\alpha(X),\qquad C_\alpha^2=\frac{r^2}{2}.
\tag{1}
$$

The normalized multiplier is defined almost everywhere and has $\widehat C_\alpha^*=\widehat C_\alpha$ and $\widehat C_\alpha^2=I$. It preserves the physical gauge condition. Put

$$
\mathscr T=\partial_r+\frac{D-1}{2r}.
\tag{2}
$$

There is a finite fixed-rank constant $K_N$, uniform over the sixteen charges, such that

$$
\boxed{
\widehat C_\alpha D(H^{1/2})\subset D(H^{1/2}),\qquad
\max_\alpha\|H^{1/2}\widehat C_\alpha u\|
+\|\mathscr T u\|
\le K_N\left(
\|H^{1/2}u\|+\|\rho^{-1}u\|
\right).
}
\tag{3}
$$

The derivative in (3) is the actual maximal distributional derivative. No outer position moment or spectral assumption on $u$ is needed.

Let $P_0=\mathbf1_{\{0\}}(H)$ and $P_+=I-P_0$. The accepted whole-kernel reduced Hardy inequality consequently gives

$$
\boxed{
u\in D(H^{1/2})\cap\operatorname{Ran}P_+
\quad\Longrightarrow\quad
\max_\alpha\|H^{1/2}\widehat C_\alpha u\|
+\|\mathscr T u\|
\le K_N'\|H^{1/2}u\|.
}
\tag{4}
$$

In particular, for the full positive interval $P_q=\mathbf1_{(0,q^2]}(H)$,

$$
\boxed{
\|\mathscr T P_q\|
+\max_\alpha\|H^{1/2}\widehat C_\alpha P_q\|
\le K_N'q.
}
\tag{5}
$$

Continuous and singular continuous positive spectrum are included. The whole zero eigenspace is excluded in (4)–(5); its radial derivative need not vanish. There is no useful rank-growth estimate for $K_N$ or $K_N'$ here.

## The compact radial response needs no point equation

Write $M_\alpha$ for the signed quadratic part of $Q_\alpha$. On the physical compact core, the accepted [radial response identity](low-window-radial-bound.md#radial-clifford-form-domain) uses

$$
[H,C_\alpha]=-iQ_\alpha+3iM_\alpha,\qquad
\{Q_\alpha,\widehat C_\alpha\}=-i\sqrt2\,\mathscr T,\qquad
\{C_\alpha,M_\alpha\}=0.
\tag{6}
$$

If $u$ is compactly supported away from the origin, choose the annular scalar cutoff in that response identity to equal one on its support. Its Hamiltonian term is then $\operatorname{Re}\langle u,Hu\rangle=\mathfrak q[u]$. Thus

$$
\begin{aligned}
\mathfrak q[\widehat C_\alpha u]
={}&\mathfrak q[u]
-2\operatorname{Re}
\left\langle r^{-2}C_\alpha u,iQ_\alpha u\right\rangle\\
&+6\operatorname{Re}
\left\langle u,r^{-2}iC_\alpha M_\alpha u\right\rangle
+\frac12\|r^{-1}u\|^2.
\end{aligned}
\tag{7}
$$

This is an identity for general compact physical $u$, not a substitution of a point-state equation. At this stage $\widehat C_\alpha u$ and every multiplier product are smooth compact physical vectors, so the estimate below does not assume its own graph-domain conclusion.

The accepted [mixed physical charge envelope](physical-charge-form-envelope.md#result) is

$$
|M_\alpha[v,u]|
\le2C_N\left(
\|Qv\|\|Qu\|+\|Qv\|\|u\|+\|v\|\|Qu\|
\right).
\tag{8}
$$

Here each charge norm is the common physical form norm and can be evaluated with any one charge. Equation (8) is a signed-form pairing, and its use on the potential term of (7) is the new step.

## Closing the exterior graph estimate

Suppose $\operatorname{supp}u\subset\{r\ge R\}$ with $R\ge1$, and abbreviate

$$
a=\|Qu\|,\qquad
b=\|Q_\alpha\widehat C_\alpha u\|,\qquad
m=\|u\|,\qquad
v=r^{-1}\widehat C_\alpha u.
\tag{9}
$$

Since the physical charge is local, $Q_\alpha\widehat C_\alpha u$ has the same spatial support. The scalar symbol and the unitarity of $\widehat C_\alpha$ give

$$
\|v\|\le\frac mR,\qquad
\|Q_\alpha v\|
\le\frac bR+\frac{m}{\sqrt2R^2}.
\tag{10}
$$

The potential pairing in (7) is, up to a scalar phase and the factor $3\sqrt2$, exactly $M_\alpha[v,u]$. Consequently (8)–(10) imply

$$
\left|
6\operatorname{Re}
\langle u,r^{-2}iC_\alpha M_\alpha u\rangle
\right|
\le C_N\left[
\frac{(a+m)b}{R}
+\frac{(a+m)m}{R^2}
+\frac{am}{R}
\right].
\tag{11}
$$

The other cross term in (7) is at most $\sqrt2\,am/R$. Since $R\ge1$, all terms independent of $b$ are bounded by a fixed-rank multiple of $(a+m/R)^2$, while $(a+m)b/R\le(a+m/R)b$. Thus

$$
b^2\le C_N\left[
\left(a+\frac mR\right)^2+
\left(a+\frac mR\right)b
\right].
\tag{12}
$$

Young's inequality absorbs half of $b^2$ on the right. Using the anticommutator in (6) afterward gives

$$
\boxed{
\|H^{1/2}\widehat C_\alpha u\|
+\|\mathscr T u\|
\le K_N\left(\|H^{1/2}u\|+R^{-1}\|u\|\right),
\qquad \operatorname{supp}u\subset\{r\ge R\},\ R\ge1.
}
\tag{13}
$$

The same $K_N$ works for all such $R$ and all sixteen indices. No small-energy hypothesis was used. In particular the term containing the unknown graph norm in (11) is absorbed; it is not replaced by an assumed bound for the strong multiplier $M_\alpha u$.

## Restoring the actual inverse radius

Choose a smooth radial square partition $\{\chi_k\}_{k\ge0}$ with

$$
\sum_{k\ge0}\chi_k^2=1,\qquad
\operatorname{supp}\chi_0\subset\{r\le4\},\qquad
\operatorname{supp}\chi_k\subset\{2^{k-1}\le r\le2^{k+1}\}
\quad(k\ge1),
\qquad
\sum_k|\nabla\chi_k|^2\le C\rho^{-2}.
\tag{14}
$$

Harmless changes of the first two shells give such a partition. It has uniformly finite overlap. The exact scalar product rule, together with $\sum_k\chi_k\nabla\chi_k=0$, gives

$$
\sum_k\mathfrak q[\chi_k u]
=\mathfrak q[u]+\frac12
\int\sum_k|\nabla\chi_k|^2|u|^2
\le\mathfrak q[u]+C\|\rho^{-1}u\|^2.
\tag{15}
$$

Because $\chi_k$ commutes with $\widehat C_\alpha$, the same formula applied to $\widehat C_\alpha u$ implies, on the compact core away from zero,

$$
\mathfrak q[\widehat C_\alpha u]
\le\sum_k\mathfrak q[\widehat C_\alpha\chi_k u].
\tag{16}
$$

For every exterior shell use (13) with $R=2^{k-1}$. Since $R^{-1}\asymp\rho^{-1}$ on that shell,

$$
\sum_{k\ge1}
\mathfrak q[\widehat C_\alpha\chi_k u]
\le C_N\left(
\sum_{k\ge1}\mathfrak q[\chi_k u]
+\|\rho^{-1}u\|^2
\right).
\tag{17}
$$

This uses the actual radial partition and exact IMS identity. No radial weight is commuted through a nonlocal projection.

## The bounded core and the origin

On the support of $\chi_0$, the polynomial $M_\alpha$ is bounded. Write $Q_\alpha=D_\alpha+M_\alpha$, where $D_\alpha$ is the constant-symbol free charge and $D_\alpha^2=-\Delta/2$. Local ellipticity therefore gives

$$
\|\nabla(\chi_0u)\|
\le C_N\left(
\|Q_\alpha(\chi_0u)\|+\|\chi_0u\|
\right).
\tag{18}
$$

The dimension is $D\ge27$, so ordinary Hardy gives $\|r^{-1}v\|\le2\|\nabla v\|/(D-2)$ for compact $v$. The normalized Clifford coefficient satisfies $|\nabla\widehat C_\alpha|\le C_N/r$. Therefore

$$
\begin{aligned}
\|Q_\alpha\widehat C_\alpha\chi_0u\|
&\le C_N\left(
\|\nabla(\chi_0u)\|
+\|r^{-1}\chi_0u\|+\|\chi_0u\|
\right)\\
&\le C_N\left(
\|Q_\alpha(\chi_0u)\|+\|\chi_0u\|
\right).
\end{aligned}
\tag{19}
$$

The last norm is controlled by $C\|\rho^{-1}u\|$ on this fixed ball. Equations (15)–(19) prove

$$
\mathfrak q[\widehat C_\alpha u]
\le C_N\left(
\mathfrak q[u]+\|\rho^{-1}u\|^2
\right)
\tag{20}
$$

on compact physical vectors away from the origin.

Those vectors are dense in the physical form domain. For completeness, first use the accepted physical compact-core approximation. On a fixed compact ball, (18) gives local $H^1$ regularity. Removing a ball of radius $\varepsilon$ by a smooth radial cutoff costs at most a constant times the $L^2$ norm of $r^{-1}u$ on $r\le2\varepsilon$, which tends to zero by ordinary Hardy and absolute continuity. The remaining scalar derivative and bounded-potential terms also tend to zero. Gauge invariance is preserved by these radial cutoffs.

Now approximate an arbitrary form vector $u$ by that core. The right side of (20) makes the normalized Clifford images Cauchy in the physical form graph; their $L^2$ limit is $\widehat C_\alpha u$. Closedness gives the first part of (3). The anticommutator in (6) then supplies the distributional $\mathscr T u$ and its bound. There is no point-supported distribution at the origin: the same local Hardy approximation makes the product-rule terms converge in $L^2$. This proves (3) with its maximal closed-domain meaning.

## The positive spectral interval

The accepted whole-kernel [physical reduced Hardy estimate](physical-charge-form-envelope.md#full-kernel-hardy-input) says

$$
\|\rho^{-1}P_+u\|
\le C_N\|H^{1/2}P_+u\|.
\tag{21}
$$

It removes the full zero eigenspace and does not require uniqueness. Insert (21) into (3) to obtain (4). Spectral calculus gives $\|H^{1/2}P_q\|\le q$, proving (5).

In fact (4) applies to every kernel-orthogonal form vector, not only vectors with spectral support in a low interval. For a normalized such vector of mean energy at most $q^2$, it gives the same $O_N(q)$ bound. No claim is made that the radial Clifford image itself remains orthogonal to the kernel; only its charge norm is estimated.

This improves the energy dependence at fixed rank relative to the earlier massive-window radial bound. The constants in that earlier estimate were designed to retain rank dependence, whereas the present proof uses the fixed-rank signed envelope and Hardy coefficient. One cannot replace its constants by rank-independent values.

## Weighted angular consequence

For the actual angular Ward operator and the physical dilation, use

$$
\mathsf B
=i\operatorname{av}_\alpha[C_\alpha,Q_\alpha]
=2i\operatorname{av}_\alpha C_\alpha Q_\alpha-iA,
\qquad
A=-i\left(r\mathscr T+\frac12\right).
\tag{22}
$$

These are the actual operators from [the angular source calculation](point-angular-ward-source.md#a-local-angular-operator). Since $\|\rho^{-1}C_\alpha\|\le1/\sqrt2$, equations (3) and (22) give

$$
\boxed{
\|\rho^{-1}\mathsf B u\|
\le K_N\left(
\|H^{1/2}u\|+\|\rho^{-1}u\|
\right).
}
\tag{23}
$$

For general $u\in D(H^{1/2})$, the left side means the actual distributional weighted operator $2i\operatorname{av}_\alpha(\rho^{-1}C_\alpha)Q_\alpha-i\rho^{-1}A$. The right side proves that this expression is in $L^2$ and extends the compact-core product. It does not assign the unweighted $\mathsf B u$ an $L^2$ domain.

For the full positive spectral interval, (21) yields

$$
\boxed{
\|\rho^{-1}\mathsf B P_q\|\le K_N'q.
}
\tag{24}
$$

In particular, an actual primitive point multiplet with $H\Psi_j=q_j^2\Psi_j$ has the strong unweighted angular domain supplied by primitive regularity, and

$$
\|\mathscr T\Psi_j\|
+\max_\alpha\|H^{1/2}\widehat C_\alpha\Psi_j\|
+\|\rho^{-1}\mathsf B\Psi_j\|
=O_N(q_j).
\tag{25}
$$

This is an $O(q_j)$ bound. No little-$o$ radial derivative, positive source capture or point exclusion follows from it. The inverse radius in (23)–(25) is on the left of the actual angular operator; the proof gives no permission to move it through the physical resonant projection, a shrinking energy filter or the original analysis map. The unweighted vector $\mathsf B\Psi_j$ can still be large.

## Higher inverse-radius consequence

The exact radial commutation $[\mathsf B,\rho^t]=0$ allows additional inverse powers without commuting any spectral filter. For $1\le s<7/2$, the bounded scalar multiplier $\rho^{1-s}$ preserves the form domain. Apply (23) to $\rho^{1-s}u$ and use the physical scalar product rule to obtain

$$
\boxed{
\|\rho^{-s}\mathsf B u\|
\le C_{N,s}\left(
\|\rho^{1-s}Q_\alpha u\|+\|\rho^{-s}u\|
\right).
}
\tag{26}
$$

The derivative of the multiplier costs at most $(s-1)\|\rho^{-s}u\|/\sqrt2$. The identity and estimate extend from the physical core by the same weighted operator closure as (23).

The accepted [whole-positive-window Hardy estimate](binary-improved-threshold-inverse.md#reduced-hardy-estimate) gives $\|\rho^{-t}P_q\|\le C_{N,t}q^t$ for $0<t<7/2$. Since $Q_\alpha$ preserves the actual spectral interval, applying that estimate at $t=s-1$ to $Q_\alpha P_q$, and at $t=s$ to $P_q$, proves

$$
\boxed{
\|\rho^{-s}\mathsf B P_q\|\le C_{N,s}q^s,
\qquad 1\le s<7/2.
}
\tag{27}
$$

At $s=1$, the first term uses simply $\|Q_\alpha P_q\|\le q$. For the hypothetical fixed-rank primitive point sequence used in the source-transport reduction, its exact point equation and the accepted strict weighted Hardy consequence instead give

$$
\boxed{
\|\rho^{-s}\mathsf B\Psi_j\|=o(q_j^s),
\qquad 1<s<7/2.
}
\tag{28}
$$

Indeed the first term of (26) is $q_j\|\rho^{-(s-1)}\Psi_j\|=o(q_j^s)$, and its second term is $o(q_j^s)$. The endpoint $s=1$ remains the $O_N(q_j)$ assertion in (25). These are conditional source estimates; no little-$o$ operator bound on the full continuous spectral interval is inferred.

## Provenance

The own-unit entry was reread in full for batch 84. The physical radial response identity, signed mixed-form envelope, common charge domain, compact-core closure and whole-kernel reduced Hardy estimate are accepted own-unit inputs. The exterior absorption, dyadic inverse-radius restoration, origin closure and weighted angular consequence are derived above. The Markdown style skill is applied. No external source, other research unit, forum, old-note edit, shared metadata change or commit is part of this note. New conclusions await independent review.
