# Physical charge-scale form envelope

The later [pair-squeeze rank calculation](commuting-forest-squeeze-gram.md#prescribed-mean-energy-and-rank-lower-bound) proves that every constant in this envelope satisfies $C_N\ge2\sqrt2\cot(\pi/(2N))$, so rank-independent control is impossible. Its actual kernel-orthogonal packets have mean energy exactly $1/N$ and curvature $\gtrsim\sqrt N$; no spectral-window support is claimed. Actual source control and a rank-uniform spectral exclusion remain open. The [commuting normal-width estimate](commuting-normal-width-rank-scale.md) separately quantifies the original fixed-gate limitation without invalidating the available broad relative gates.

At each fixed rank, the signed quadratic part of a physical charge satisfies a global form estimate with a charge-scale term and an energy term. Consequently its expectation is $O(\sqrt e)$ on normalized vectors of mean physical energy $e\le1$. This is the form estimate needed for forced ordinary child coefficients, which need not occupy a spectral interval.

The proof restores the inverse physical radius in the actual common-frame allocation and in the complete current error. It does so by exact radial plateau identities and finite overlap, without commuting a radial multiplier through the fast extraction. The original frame, both physical children, the original fast tail, and every term of the current are retained. This is a batch-77 derivation, pending independent review.

## Result

Let $H_n\ge0$ be the physical relative Hamiltonian, $Q_\alpha^2=H_n$, and $q_n[u]=\|Q_\alpha u\|^2$. Write $M_{n,\alpha}$ for the signed weak quadratic form established in [the physical virial-domain theorem](physical-virial-domain.md). For each fixed rank there is a finite $C_n$, uniform over the sixteen charges, such that

$$
\boxed{
|M_{n,\alpha}[u,u]|
\le C_n\left(q_n[u]+q_n[u]^{1/2}\|u\|\right),
\qquad u\in D(q_n).
}
\tag{1}
$$

In particular,

$$
q_n[u]\le\|u\|^2
\quad\Longrightarrow\quad
|M_{n,\alpha}[u,u]|
\le2C_nq_n[u]^{1/2}\|u\|.
\tag{2}
$$

No useful rank growth bound for $C_n$ is proved. The constant uses the fixed-rank reduced Hardy coefficient and zero-mode graph norms. The form in (1) is signed; no estimate for the absolute-value multiplication form or for $\|M_{n,\alpha}u\|$ is asserted.

The bound has the mixed consequence

$$
\boxed{
|M_{n,\alpha}[u,v]|
\le 2C_n\left(
q_n[u]^{1/2}q_n[v]^{1/2}
+q_n[u]^{1/2}\|v\|
+\|u\|q_n[v]^{1/2}
\right).
}
\tag{3}
$$

This prevents an off-shell child tail with energy norm $o(\sqrt e)$ and the corresponding spectral mass bound from producing an uncontrolled low-tail pairing. The derivation of (3), including the optimization needed to preserve the rate, appears below.

## Full-kernel Hardy input

Put $P_{0,n}=\mathbf1_{\{0\}}(H_n)$, $P_{+,n}=1-P_{0,n}$, and $w=\langle r\rangle^{-1}$. The [uniform zero-mode moment argument](binary-full-kernel-observation.md#uniform-zero-mode-moment) gives finite-dimensionality of the full kernel and every position moment below five, uniformly on its unit ball. Therefore the proof of [the reduced Hardy theorem](reduced-hardy-form.md) applies with the whole kernel removed:

$$
\boxed{
\|wu\|^2\le a_n^{-1}q_n[u],
\qquad u\in D(q_n)\cap\operatorname{Ran}P_{+,n},
\qquad a_n>0.
}
\tag{4}
$$

For clarity, the exterior weighted-zero-mode bootstrap in that proof shows that every distributional common charge zero vector with finite $L^2_{-1}$ norm is an actual $L^2$ zero vector; uniqueness is unnecessary for this statement. In the subsequent compactness contradiction, orthogonality to the full kernel passes to the weighted limit because each vector in a finite orthonormal kernel basis has a finite second moment. The limit is thus simultaneously in the kernel and its orthogonal complement. The same exterior inequality prevents the normalized weighted mass from escaping. This proves (4) at the full-kernel scope used here.

The zero block and cross block of $M_{n,\alpha}$ are controlled separately. The [quadratic Ward primitive](point-quadratic-ward-resonance.md#ground-to-continuum-compression) gives

$$
P_{0,n}M_{n,\alpha}P_{0,n}=0,
\qquad
M_{n,\alpha}P_{0,n}
=\frac13Q_\alpha H_n fP_{0,n},
\qquad f=r^2/2.
\tag{5}
$$

Every zero vector has the closed-domain products in (5) by [the zero-state quadratic primitive](binary-quadratic-threshold-primitive.md). Since the kernel is finite dimensional, $H_nfP_{0,n}$ is bounded. Consequently

$$
|M_{n,\alpha}[u_+,u_0]|
\le\frac13\|H_nfP_{0,n}\|\,
q_n[u_+]^{1/2}\|u_0\|,
\qquad u_0=P_{0,n}u_0.
\tag{6}
$$

The proof below first establishes (1) on the full kernel complement and then uses (5)–(6).

## Weighted actual allocation

Fix an admissible floor $R\ge C_0n^{19/2}$, $R\ge1$, and retain exactly the physical analysis $F_R$, canonical direct-sum charge $D^0_\alpha$, and corrected charge $D_{R,\alpha}$ from [the common-frame construction](common-frame-connection.md). Write

$$
\rho_R=R+r,
\qquad
q_\oplus[F_Ru]
=q_n[a_{0,R}u]+\sum_jq_{s,j}[\eta_{j,R}].
\tag{7}
$$

Then the original floor estimate admits the weighted upgrade

$$
\boxed{
\begin{aligned}
\|(D^0_\alpha F_R-F_RQ_\alpha)u\|_{\rm rms}
&\le Cn^{77/4}R^{-3/2}q_n[u]^{1/2}
+Cn^{17}\|\rho_R^{-1}u\|,\\
q_\oplus[F_Ru]^{1/2}
&\le(1+Cn^{77/4}R^{-3/2})q_n[u]^{1/2}
+Cn^{17}\|\rho_R^{-1}u\|.
\end{aligned}
}
\tag{8}
$$

The same residual bound holds with $D^0_\alpha$ replaced by $D_{R,\alpha}$. Only the fixed-rank consequence of (8) is needed for (1).

Here is the localization argument. Choose a smooth nonincreasing $c$ with $c=1$ on $[0,1]$ and $c=0$ on $[2,\infty)$. Let $L_0=4R$ and define the nonsquare partition

$$
\theta_0=c(r/L_0),\qquad
\theta_k=c(r/(2^kL_0))-c(r/(2^{k-1}L_0)),\quad k\ge1.
\tag{9}
$$

Thus $\theta_k\ge0$, $\sum_k\theta_k=1$, $\sum_k\theta_k^2\le1$, and, with $s_k=2^{k-1}L_0$,

$$
\operatorname{supp}\theta_k\subset\{s_k\le r\le4s_k\},
\qquad
\sum_k|\nabla\theta_k|^2\le C\rho_R^{-2}.
\tag{10}
$$

The physical scalar product rule gives

$$
\sum_kq_n[\theta_ku]
\le2q_n[u]+C\|\rho_R^{-1}u\|^2.
\tag{11}
$$

For $k\ge1$, set $\ell_k=s_k/4=2^{k-1}R$. Both root radial cutoffs are on their exterior plateau on the shell in (10). The other ingredients of analysis are independent of the floor, and the auxiliary collar equals one on every actual analyzed support. Hence

$$
F_R(\theta_ku)=F_{\ell_k}(\theta_ku),
\qquad
F_RQ_\alpha(\theta_ku)=F_{\ell_k}Q_\alpha(\theta_ku).
\tag{12}
$$

The second equality uses locality of the physical charge. Canonical $D^0_\alpha$ is the same direct-sum operator at both floors. The accepted all-form estimate, with its bounded connection restored, therefore bounds the canonical residual on this shell by

$$
Cn^{77/4}\ell_k^{-3/2}q_n[\theta_ku]^{1/2}
+Cn^{17}\ell_k^{-1}\|\theta_ku\|.
\tag{13}
$$

These shell residuals have uniformly finite overlap on the output space. Indeed, the original fast gate has $|t_j|<2$, and the exact slice obeys $r^2=B_j^2+|t_j|^2$. The output of $F_R\theta_k$ in every exterior branch is therefore supported in

$$
s_k/2\le B_j\le4s_k.
\tag{14}
$$

The same is true after a canonical charge, because it is a local first-order operator in the slow coordinates. The core output is zero for $k\ge1$. Only a universal number of dyadic intervals in (14) meet any fixed slow point. Pointwise Cauchy–Schwarz, followed by the branch sum and the sixteen-charge average, consequently bounds the square norm of the residual sum by a fixed multiple of the sum of the squared bounds (13).

On the inner support $r\le8R$, $R^{-1}\le9\rho_R^{-1}$; on an outer support, $\ell_k^{-1}\le17\rho_R^{-1}$. Equations (11)–(14) now give the first line of (8), after increasing the universal constant. The contribution of (11) multiplied by $n^{77/4}R^{-3/2}$ is absorbed in $Cn^{17}$: at the admissible floor its coefficient is at most $Cn^5$. The second line follows from contraction of $F_R$.

For completeness, the corrected connection satisfies the matching weighted bound. Its physical-copy factorization is $K_R=\mathcal A\mathcal C_R\mathcal A^*$, and the actual scalar derivative budget gives

$$
\|\mathcal C_R(X)\|\le Cn^2/\rho_R(X).
\tag{15}
$$

Physical and coefficient inverse radii are comparable on the original gate. Weighted fiber contraction on both sides of $\mathcal A$ therefore gives

$$
\|K_RF_Ru\|\le Cn^2\|\rho_R^{-1}u\|.
\tag{16}
$$

This proves the corrected version of (8). No coefficient spectral projection or radius-commutation approximation was used. The partial sums in (9) converge in the physical graph norm. Finite overlap makes their residuals converge in the output norm, and the accepted closed canonical domains identify the limit with the residual of the original fixed $F_R$.

## Weighted complete error

Write the exact physical one-refinement identity as

$$
-3M_{n,\alpha}[u,u]+\mathfrak c_{C_{R,\alpha}}[u,u]
=-3M_{n,\alpha}[a_{0,R}u,a_{0,R}u]
-3\sum_jM_{s,j,\alpha}[\eta_{j,R},\eta_{j,R}]
+\mathcal E_{R,\alpha}[u],
\tag{17}
$$

where $\|C_{R,\alpha}\|\le C_n$. All terms are those of [the complete gated current](gated-chart-current.md#complete-one-refinement-identity). At fixed rank,

$$
\boxed{
|\mathcal E_{R,\alpha}[u]|
\le C_n\left(q_n[u]+\|\rho_R^{-1/2}u\|^2\right).
}
\tag{18}
$$

This estimate already follows from the original budgets; it does not require the sharper normal-budget improvement developed separately in this batch. To see its local input, use a floor $L\ge R$, set $x=q_n[v]^{1/2}$, $m=\|v\|$, and retain the summed fast budget

$$
\mathfrak F_L\le C_n(x^2+L^{-1}m^2).
\tag{19}
$$

The retained-normal estimate is bounded by

$$
C_n\left(L^{-2}\sqrt{\mathfrak F_Lq_s}
+L^{-3/2}\sqrt{\mathfrak F_L}\,m\right),
\qquad q_s\le C_n(\mathfrak F_L+m^2).
\tag{20}
$$

The complete normal-normal and removed-band estimates are bounded by

$$
C_nL^{-1/2}\left(\mathfrak F_L+\sqrt{\mathfrak F_L}\,m\right).
\tag{21}
$$

The original fast tail costs $C_nL^{-1}(x^2+L^{-1}m^2)$, and the complete cutoff and scalar-patch terms cost $C_nL^{-1}m^2$. All rank powers in the cited estimates are absorbed into $C_n$, and $L\ge1$. Young's inequality, in particular

$$
L^{-1/2}\sqrt{\mathfrak F_L}\,m
\le\tfrac12\mathfrak F_L+\tfrac12L^{-1}m^2,
\tag{22}
$$

therefore proves the local bound

$$
|\mathcal E_{L,\alpha}[v]|
\le C_n\left(q_n[v]+L^{-1}\|v\|^2\right).
\tag{23}
$$

It remains to justify the weighted restoration for the original error, rather than formally replacing $L$ by $r$. Use the nonsquare partition (9) and polarize the error form. It has a uniformly banded dyadic matrix:

$$
\mathcal E_{R,\alpha}[\theta_ku,\theta_lu]=0
\quad\text{if }|k-l|>J,
\tag{24}
$$

for one fixed $J$, treating $k=0$ as the inner shell. This exact support fact follows either from the complete expression in the cited current or from (17). The physical multiplier and retained core are local. All other nonlocal factors act only in a single chart's fast fiber at fixed slow $b$, with the original gate on the physical input legs. Their slow output supports satisfy (14); differentiation by a physical or canonical charge preserves those supports. The cutoff terms contain a gate or its derivative on both physical legs, and the scalar patch has the same gated squeeze kernel. The original removed fast-tail multiplier is local even where that gate vanishes. Thus none of these terms connects widely separated shells. There is no derivative of a discarded vector in this argument.

For interacting outer shells, choose $L$ to be one quarter of their smaller shell radius. On both supports all radial factors in (17) agree with their original-floor values. The auxiliary collar remains on its plateau. Hence their error pairing is exactly the corresponding pairing for $\mathcal E_{L,\alpha}$. Polarizing (23) yields

$$
|\mathcal E_{R,\alpha}[\theta_ku,\theta_lu]|
\le C_n b_kb_l,
\qquad
b_k^2=q_n[\theta_ku]+s_k^{-1}\|\theta_ku\|^2,
\tag{25}
$$

with $s_0=R$; the bounded shell overlap absorbs the difference between neighboring radii. Inner interactions use (23) at floor $R$. Summing (25) over the finitely many neighbors in (24), then using (10)–(11), gives

$$
|\mathcal E_{R,\alpha}[u]|
\le C_n\sum_kb_k^2
\le C_n\left(q_n[u]+\|\rho_R^{-1/2}u\|^2\right).
\tag{26}
$$

The partial sums converge in the physical charge graph and the complete error was already graph continuous. This justifies the limiting identity and proves (18), including every original term.

## Rank induction

Take $u=P_{+,n}u$. Since $\rho_R^{-1}\le\langle r\rangle^{-1}$, (4), (8), and the original norm contraction imply

$$
\sum_jq_{s,j}[\eta_{j,R}]\le C_{n,R}q_n[u],
\qquad
\sum_j\|\eta_{j,R}\|^2\le\|u\|^2.
\tag{27}
$$

Also,

$$
\|\rho_R^{-1/2}u\|^2
\le\|\rho_R^{-1}u\|\,\|u\|
\le a_n^{-1/2}q_n[u]^{1/2}\|u\|.
\tag{28}
$$

The retained core is supported in $r\le C R$, where $\|M_{n,\alpha}(X)\|\le C_nr^2$. Its expectation is therefore bounded by $C_{n,R}\|wu\|^2$, hence by $C_{n,R}q_n[u]$. The bounded squeeze commutator satisfies

$$
|\mathfrak c_{C_{R,\alpha}}[u,u]|
\le2\|C_{R,\alpha}\|q_n[u]^{1/2}\|u\|.
\tag{29}
$$

Assume (1) at every proper child rank. Its tensor extension follows by applying the child estimate on spectator fibers and using Cauchy–Schwarz. A separate spectator grading is a commuting self-adjoint unitary; splitting its two eigenspaces preserves the estimate. Both proper physical children in each actual coefficient are consequently covered. Their summed energy is bounded by the complete canonical slow energy, and the free center has no quadratic multiplier. Thus

$$
\left|\sum_jM_{s,j,\alpha}[\eta_{j,R},\eta_{j,R}]\right|
\le C_{<n}\left(
\sum_jq_{s,j}[\eta_{j,R}]
+\sqrt{\sum_jq_{s,j}[\eta_{j,R}]}
\sqrt{\sum_j\|\eta_{j,R}\|^2}
\right),
\tag{30}
$$

after a fixed factor for the two children is included in $C_{<n}$. No row count is introduced. Equations (17)–(18), (27)–(30) prove (1) on the full kernel complement. The induction starts at rank one, whose quadratic multiplier is zero.

For arbitrary $u=u_++u_0$, $q_n[u_+]=q_n[u]$, and (5)–(6) bound the additional cross terms by $C_nq_n[u]^{1/2}\|u\|$. This proves (1) on the entire form domain, with the same signed extension as in the accepted weak-domain theorem.

## Mixed form bound

The diagonal estimate gives, for every $t>0$, the two-sided form inequality

$$
-C_nF_t\le M_{n,\alpha}\le C_nF_t,
\qquad
F_t[u]=(1+t)q_n[u]+\frac{\|u\|^2}{4t}.
\tag{31}
$$

Its bounded self-adjoint sandwich yields

$$
|M_{n,\alpha}[u,v]|
\le C_nF_t[u]^{1/2}F_t[v]^{1/2}.
\tag{32}
$$

Set $a=\sqrt{q_n[u]}$, $b=\|u\|$, $c=\sqrt{q_n[v]}$, $d=\|v\|$, and $X=ac$, $Y=ad+bc$, $Z=bd$. If $Y>0$, choose $t=\max\{1,Z/Y\}$. Expanding the product of two sums bounds the right side of (32), divided by $C_n$, by

$$
(1+t)X+\sqrt{\frac{1+t}{4t}}\,Y+\frac Z{4t}.
\tag{33}
$$

Since $XZ=(ad)(bc)\le Y^2/4$, the first term is at most $2X+Y/2$; the second is at most $Y/\sqrt2$, and the last at most $Y/4$. Their sum is bounded by $2(X+Y)$. If $Y=0$, either one vector is zero or both vectors belong to the zero kernel, where (5) gives zero. This proves (3).

For a useful scale-matched consequence, let $0<\delta\le1$, and suppose

$$
q_n[u]^{1/2}\le A\delta\|u\|,
\qquad
q_n[v]^{1/2}\le r_* ,
\qquad
\|v\|\le B r_*/\delta.
\tag{34}
$$

Then (3) gives

$$
|M_{n,\alpha}[u,v]|
\le C_{n,A,B}\,r_*\|u\|,
\qquad
|M_{n,\alpha}[v,v]|
\le C_{n,B}\,r_*^2/\delta.
\tag{35}
$$

If $r_*=o(\delta)$, these pairings are $o(\delta)$ for bounded $\|u\|$. The estimate concerns actual form vectors; (34) must still be established for the original source-driven child tail.

## Scope

In particular,

$$
\|\mathbf1_{[0,E]}(H_n)M_{n,\alpha}
\mathbf1_{[0,E]}(H_n)\|
\le C_n(E+\sqrt E).
\tag{36}
$$

The actual ground-plus-fixed-positive-band construction in [the squeeze-compression note](low-energy-squeeze-compression.md#forced-child-limitation) shows why the $O(\sqrt e)$ mean-energy conclusion cannot be replaced by uniform $o(\sqrt e)$ on all normalized form vectors. The current result establishes the non-strict estimate that this example permits. It does not prove a strict spectral compression rate or exclude positive point spectrum: the exact eigenspace Ward value $Q_\alpha/3$ is compatible with (36).

The exact unit entry was read in full. The forum is closed, there is no partner, and no other unit or `AGENTS2.md` was used. The Markdown style skill is applied. The full-kernel zero-mode domain and moment results, complete current identity, and original all-form estimates are accepted own-unit inputs. A focused helper supplied the exact nonsquare-partition allocation proof. The weighted complete-error restoration, rank induction, and mixed-form optimization are derived above. No external source, numerical experiment, metadata change, or commit is part of this note. The original finite-mass existence question remains unresolved; rank-uniform constants and the source estimates needed at the physical mass scale remain separate requirements.
