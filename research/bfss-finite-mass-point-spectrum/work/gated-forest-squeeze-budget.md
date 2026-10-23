# Linear rank budget for the actual gated forest squeeze

The bounded correction to physical dilation in the original stopping forest has norm at most $6\sqrt{N(N-1)}$. The original fast gates, common-band factors, scalar frame, moving floors and nonisometric extraction remain unchanged. A stronger diagonal estimate ties this correction to the actual total loss of norm under extraction. The proof centers a gated squeeze without changing its symmetric physical observable, then sums a rank potential over the actual forest.

This removes the quadratic-rank triangle bound in [the complete physical forest current](forest-physical-current.md#actual-forest-and-observable). It also applies to its actual suffixes, which permits the [complete source-current improvement](forest-suffix-source-current.md). The result is not a claim that the forest captures a physical mass-window vector. In particular, it does not widen any existing gate or lower the geometric floor by itself. This is a batch-82 derivation, pending independent review.

## Exact local correction

At one binary operation, retain the actual physical scalar analysis $V$, with $V^*V=I$, and the fast analysis $\Gamma$. These include the exact slice unitaries and every original scalar label. Put

$$
G=\Gamma V,\qquad
\Delta=I-G^*G,\qquad
R=\mathscr R V,\qquad
C=-\frac32(G^*R+R^*G).
\tag{1}
$$

Thus $C$ is precisely the bounded correction in [the physical squeeze observable](physical-squeeze-current.md#actual-gated-physical-squeeze-observable), not a newly normalized extraction. On a retained core or an identity component, the squeeze row is zero.

Consider an exterior fiber whose selected child splits into ranks $k$ and $l$. Let $d_f=16kl$ be its real fast bosonic dimension. In the density-flattened physical slice the normalized common section has a real bosonic Gaussian times a normalized fermion vector independent of the fast coordinate. For its fast Euler column,

$$
s=A_t\chi,\qquad
\langle\chi,s\rangle=0,\qquad
\|s\|^2=\frac{d_f}{2}=8kl.
\tag{2}
$$

The last equality holds for any positive real Gaussian precision: a real linear covariance change preserves the Euler generator. This is the local calculation underlying [the commuting squeeze budget](commuting-forest-squeeze-gram.md#nested-coisometric-completion), but no commuting background is required for (2).

Write the unchanged scalar band and collar factor as $q$, and the unchanged real fast gate as $\zeta$, with $|q|,|\zeta|\le1$. Both may depend on the retained parameters. In this fiber the two rows in (1) are

$$
\Gamma=q\langle h,\cdot\rangle,\qquad
\mathscr R=q\langle s_g,\cdot\rangle,\qquad
h=\zeta\chi,\qquad s_g=\zeta s.
\tag{3}
$$

The inner product is linear in its second argument. Since $s$ is an imaginary real polynomial times $\chi$, the overlap $\langle h,s_g\rangle$ is purely imaginary for every real gate. Define the centered fiber column

$$
s_\perp=s_g-h\frac{\langle h,s_g\rangle}{\|h\|^2},\qquad
\mathscr R_\perp=q\langle s_\perp,\cdot\rangle.
\tag{4}
$$

If $h=0$, take $s_\perp=0$. This is consistent because the Gaussian has nonzero scalar density and then $s_g=0$ almost everywhere. The centering is only an algebraic representation of a bounded row. No derivative of the quotient in (4), lower bound on $\|h\|$, or change to the physical analysis is used.

The subtracted scalar multiple of $\Gamma$ is purely imaginary. Therefore its two symmetric contributions cancel exactly:

$$
\boxed{
\Gamma^*\mathscr R+\mathscr R^*\Gamma
=\Gamma^*\mathscr R_\perp+\mathscr R_\perp^*\Gamma.
}
\tag{5}
$$

Also $s_\perp\perp h$ and $\|s_\perp\|\le\|s_g\|\le\sqrt{8kl}$. Write $P_h$ for the orthogonal projection onto $h$ when $h\ne0$. Because $q^2\|h\|^2\le1$,

$$
\frac{\mathscr R_\perp^*\mathscr R_\perp}{8kl}
\le I-P_h
\le I-\Gamma^*\Gamma.
\tag{6}
$$

The zero-fiber version is immediate. The exterior fermion spectator module is retained in this operator inequality; its dimension does not appear.

Let $D$ be the diagonal output weight $D=\sqrt{8kl}$ on that exterior label and $D=0$ on core and identity labels. Define $W=D^{-1}\mathscr R_\perp V$ on the exterior labels, with zero on the others. Summing (6) over the actual copied fibers and using $V^*V=I$ gives

$$
\boxed{
W^*W\le\Delta,\qquad
C=-\frac32(G^*DW+W^*DG).
}
\tag{7}
$$

In particular, for every actual input vector $v$,

$$
\boxed{
|\langle v,Cv\rangle|
\le3\|DGv\|
\bigl(\|v\|^2-\|Gv\|^2\bigr)^{1/2}.
}
\tag{8}
$$

The defect on the right is the defect of the full scalar-patched, gated analysis. It is not a replacement by a fast orthogonal projection. No inverse Gram matrix or coisometry assertion enters (7)--(8).

## Rank potential on the actual labels

Use precisely the sequential canonical product spaces and contractions of [the physical forest current](forest-physical-current.md):

$$
F_0=I,\qquad F_{j+1}=G_jF_j,\qquad
\eta_j=F_ju,\qquad m\le N-1,\qquad
\mathfrak F=F_m.
\tag{9}
$$

Every stopped physical factor remains in its product label. On such a label define the nonnegative numerical rank potential

$$
L_j=\sum_a n_a(n_a-1),
\tag{10}
$$

where the sum includes both active and stopped physical factors. Free centers and singleton factors contribute zero. This is a bounded diagonal operator on the actual coefficient direct sum. At the physical root $L_0=N(N-1)I$.

At a split $k+l=n$, the potential decreases by $2kl$. On a retained core or an identity operation it does not change. Hence, with the output weight $D_j$ from (7), the exact label relation is

$$
\left(L_{j+1}+\frac14D_j^2\right)G_j=G_jL_j.
\tag{11}
$$

Each operation preserves its input product label before appending the new scalar label. Thus $G_j^*G_j$ commutes with $L_j$. Taking the pullback of (11) yields the positive identity

$$
\boxed{
L_j-G_j^*L_{j+1}G_j
=L_j\Delta_j+\frac14G_j^*D_j^2G_j,\qquad
\Delta_j=I-G_j^*G_j.
}
\tag{12}
$$

This identity counts each extracted color pair once. It holds on the actual contractions, including their scalar core branches and missing norm.

For later use, define the two nonnegative budgets

$$
\begin{aligned}
\mathcal P(u)&=\sum_{j<m}\|D_j\eta_{j+1}\|^2,\\
\mathcal D(u)&=\|u\|^2-\|\mathfrak Fu\|^2.
\end{aligned}
\tag{13}
$$

Telescoping (12), and separately telescoping the contraction defects, proves

$$
\boxed{
\begin{aligned}
\mathcal P(u)
&=4\left[\langle u,L_0u\rangle
-\langle\eta_m,L_m\eta_m\rangle
-\sum_{j<m}\langle\eta_j,L_j\Delta_j\eta_j\rangle\right]
\le4\langle u,L_0u\rangle,\\
\sum_{j<m}\|W_j\eta_j\|^2
&\le\sum_{j<m}\langle\eta_j,\Delta_j\eta_j\rangle
=\mathcal D(u).
\end{aligned}
}
\tag{14}
$$

No estimate counts the number of binary trees, scalar chart labels or spectator states.

## Complete physical correction

The original forest observable is $A_{\rm for}=A_0+C_{\rm for}$, with

$$
C_{\rm for}=\sum_{j<m}F_j^*C_jF_j.
\tag{15}
$$

Insert the exact factorization (7), sum before applying Cauchy--Schwarz, and use (14). This proves the actual defect estimate

$$
\boxed{
|\langle u,C_{\rm for}u\rangle|
\le3\sqrt{\mathcal P(u)\mathcal D(u)}
\le6\langle u,L_0u\rangle^{1/2}
\bigl(\|u\|^2-\|\mathfrak Fu\|^2\bigr)^{1/2}.
}
\tag{16}
$$

At the physical root this gives

$$
\boxed{\|C_{\rm for}\|\le6\sqrt{N(N-1)}.}
\tag{17}
$$

Indeed the correction is bounded and self-adjoint, so its norm is the supremum of its absolute diagonal form over unit vectors. The self-adjointness of $A_{\rm for}$ on $D(A_0)$ follows by the same bounded-perturbation argument as before. Its physical charge current is unchanged because the observable itself is unchanged.

The same proof starts at any actual intermediate coefficient space. Every suffix therefore has (16), with the initial rank potential $L_j$ and its own actual total discard. In particular all suffix norms satisfy (17). If only a prescribed collection of factors can still split, one may restrict (10) to those factors; operations on the other factors are identities and contribute zero correction. This version keeps the remaining rank budget rather than replacing it by the original rank.

## Spectral compression and source use

Let $P$ be any physical orthogonal projection and suppose its actual forest norm loss obeys

$$
\sup_{\substack{u\in\operatorname{Ran}P\\\|u\|=1}}
\left(1-\|\mathfrak Fu\|^2\right)\le\epsilon.
\tag{18}
$$

Polarization of the Hermitian compression and (16) give

$$
\boxed{\|PC_{\rm for}P\|
\le6\sqrt{N(N-1)}\,\sqrt\epsilon.}
\tag{19}
$$

If $P$ is a spectral projection of the actual physical Hamiltonian supported in $[0,E]$, every physical charge preserves it and has norm at most $\sqrt E$ there. Therefore its weak current satisfies

$$
\boxed{\|P\mathfrak c_{C_{\rm for},\alpha}P\|
\le12\sqrt{N(N-1)}\,\sqrt{E\epsilon}.}
\tag{20}
$$

This uses the physical spectral projection, not a coefficient energy cutoff. It states exactly how much actual capture would make the bounded correction current small. No capture premise is supplied by the norm theorem.

For the complete inherited source, a different application is available without (18): exchange the prefix-source sum in the original exact physical current and apply (17) to each resulting suffix. The companion [suffix source theorem](forest-suffix-source-current.md) carries this out with the full canonical source, including the fixed and mixed connections and the discarded-vector feedback. It lowers its depth-and-correction cost from $N^3$ to $N^2$ and gives the resulting improved sufficient massive-band floor. The unchanged stopped interacting current remains in that theorem.

## Gate scope and provenance

The proof uses only a real contraction gate and the actual Gaussian fiber structure. Thus it includes the original fixed fast gates, with arbitrarily small gated vacuum norm. It also applies fiberwise to the [broad relative gate](binary-relative-gate.md#smooth-physical-gate), wherever the actual common Gaussian and its original band cutoff are used. Parameter dependence of that gate changes its charge source but does not change (5)--(17); no gate derivative was discarded from a current identity here. The separate [broad-gate current calculation](broad-relative-gate-current.md) records those derivative terms if that replacement is made.

The earlier coisometric bound in [the pair-squeeze note](commuting-forest-squeeze-gram.md#nested-coisometric-completion) did not apply directly to the original contraction forest. Equations (6)--(14) supply the missing actual Gram-defect argument. The centering is an identity for the same physical observable and requires no normalization of the analysis, no inverse Gram, and no unproved projection property.

The norm theorem does not extend the earlier rank-three paired-connection theorem to rank four. One unproved interface would involve the original rank-four first-cut connection and a child observable equal to the two-stage rank-three forest correction on a $3+1$ branch, or the sum of the two rank-two corrections on a $2+2$ branch:

$$
P_4^+(E)F_4^*i[K_{4,\alpha},C_{{\rm child},\oplus}]F_4P_4^+(E),
\qquad P_4^+(E)=\mathbf1_{(0,E]}(H_4).
\tag{21}
$$

No $o(\sqrt E)$ bound for (21) is proved here. Mixed cuts, nested core terms and the necessary ground repairs would also have to be retained in a complete rank-four reduction. An absolute linear-rank observable norm alone supplies no such paired-kernel decay.

The full unit entry was reread for batch 82 and the Markdown style skill is applied. The actual local correction, real common Gaussian and original stopping forest are accepted own-unit inputs. The centered-gate factorization, rank-potential telescoping and complete correction bound are derived above. A focused helper develops the complete source-current consequence separately. No external premise, numerical experiment, other research unit, forum, AGENTS2.md, metadata edit or historical proof edit is used. The increasing-rank point-spectrum question remains unresolved.
