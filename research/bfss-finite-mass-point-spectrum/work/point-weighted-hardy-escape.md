# Weighted Hardy estimates and point-state inverse moments

**Batch 79 update.** The [improved physical threshold theorem](binary-improved-threshold-inverse.md) uses the previously established stronger exterior coefficient to extend the complete reduced Hardy range to $s<7/2$, including the ordered low-window induction and actual point-state little-o consequence. Constants remain fixed-rank; the inherited order-one source obstruction is not removed.

## Result

At each fixed rank $N$, the accepted exterior charge estimate gives a family of reduced Hardy inequalities. Put $\rho=(1+r^2)^{1/2}$, fix a real unit charge $Q$ with $Q^2=H_N$, and let $P_0=\mathbf1_{\{0\}}(H_N)$. For every $0<s<5/2$ there is a finite constant $C_{N,s}$ such that

$$
\boxed{
\|\rho^{-s}u\|
\le C_{N,s}\|\rho^{1-s}Qu\|,
\qquad u\in D(Q)\cap\operatorname{Ran}(I-P_0).
}
\tag{1}
$$

For $s<1$ the displayed right side is required to be finite. For $s\ge1$ this follows from $u\in D(Q)$. The constants have no established quantitative rank dependence.

Consequently, for $0<q\le1$,

$$
\boxed{
\|\rho^{-s}\mathbf1_{(0,q^2]}(H_N)\|
\le C'_{N,s}q^s,
\qquad 0<s<5/2.
}
\tag{2}
$$

This estimate covers the entire positive low spectral window, including its continuous part. For an actual normalized point sequence $H_N\psi_j=q_j^2\psi_j$, $q_j\downarrow0$, the [escape beyond the wavelength](stopped-wavelength-escape.md) strengthens it to

$$
\boxed{
\|\rho^{-s}\psi_j\|=o(q_j^s),
\qquad 0<s<5/2.
}
\tag{3}
$$

The distinction between (2) and (3) is essential: the latter uses the exact point equation through the wavelength escape theorem. No comparable little-$o$ operator estimate on the full continuous low window is asserted.

This is a seventy-sixth-batch forward derivation. The exact entry was reread in full. The proof extends the existing [reduced Hardy form](reduced-hardy-form.md) from its critical exponent one, using the same accepted exterior estimate and weighted zero-mode bootstrap. The relevant exterior coefficient and zero-state moment argument were already recorded in [ground-state measure](ground-measure.md#finite-moment-from-the-exterior-charge-estimate). No unchanged argument is independently re-audited. The complete ordered source consequences are given below; the critical positive-weight endpoint remains open.

## Exterior weighted inequality

The accepted exterior estimate supplies, for every fixed

$$
0<c<\frac5{2\sqrt2},
$$

a finite $R_{N,c}$ such that

$$
\|rQv\|\ge c\|v\|,
\qquad \operatorname{supp}v\subset\{r>R_{N,c}\}.
\tag{4}
$$

The coefficient follows directly from the accepted fixed-annulus lower bound and logarithmic IMS calculation. It was extracted in the earlier ground-state note; no uniformity of its exterior radius is claimed.

Fix $0<s<5/2$ and choose $c>s/\sqrt2$. Apply (4) to $v=r^{-s}u$, initially on the compact physical core. Since the scalar symbol satisfies $\|[Q,f](x)\|_{\rm op}=|\nabla f(x)|/\sqrt2$,

$$
\begin{aligned}
c\|r^{-s}u\|
&\le\|r^{1-s}Qu\|+\|r[Q,r^{-s}]u\|\\
&\le\|r^{1-s}Qu\|+\frac{s}{\sqrt2}\|r^{-s}u\|.
\end{aligned}
$$

Thus

$$
\boxed{
\left(c-\frac{s}{\sqrt2}\right)\|r^{-s}u\|
\le\|r^{1-s}Qu\|
}
\tag{5}
$$

for vectors supported in that fixed exterior. Outer cutoffs extend this to exterior-supported vectors with both indicated weighted norms finite. The error is bounded by the weighted norm of $u$ on the moving transition annulus and tends to zero. Replacing $r$ by $\rho$ only changes fixed exterior constants.

## The weighted distributional kernel

Suppose a physical distributional vector $u$ satisfies

$$
Qu=0,\qquad \rho^{-s}u\in L^2,
\qquad 0<s<5/2.
\tag{6}
$$

We claim that it is an actual square-integrable zero vector. Local ellipticity supplies local regularity. Choose a fixed radial cutoff $\chi$ equal to zero below the exterior radius and one beyond twice that radius, and put

$$
m_\epsilon(r)=(1+\epsilon r)^{-s}.
\tag{7}
$$

For fixed $\epsilon>0$, the vector $\chi m_\epsilon u$ is square integrable because $m_\epsilon$ is bounded by an $\epsilon$-dependent multiple of $\rho^{-s}$. Apply (4) after a compact outer cutoff. Its error tends to zero as the cutoff radius tends to infinity, since $m_\epsilon u\in L^2$. The product rule and

$$
|r m_\epsilon'(r)|\le s m_\epsilon(r)
$$

then give

$$
\left(c-\frac{s}{\sqrt2}\right)
\|\chi m_\epsilon u\|
\le C_{N,s}\|\mathbf1_{\{R<r<2R\}}u\|.
\tag{8}
$$

The inner transition bound is independent of $\epsilon$. Letting $\epsilon\downarrow0$ proves $\chi u\in L^2$ by Fatou, hence $u\in L^2$. Ordinary outer cutoffs now approximate it in the charge graph norm, so

$$
\boxed{
Qu=0,\quad u\in L^2_{-s},\quad0<s<5/2
\quad\Longrightarrow\quad u\in\ker H_N.
}
\tag{9}
$$

This excludes a larger weighted distributional kernel in the stated exponent range; it makes no positive-energy radiation assertion.

The same accepted exterior estimate supplies $\rho^sP_0\in\mathcal B$ for $s<5/2$. The earlier product-rule proof for a normalized zero vector has a uniform right side depending only on its norm, the fixed inner radius and $s$. It therefore works uniformly over the entire zero eigenspace. Uniform tails and local ellipticity make its unit ball relatively compact in $L^2$, so that zero eigenspace is finite dimensional. The stipulated uniqueness theorem is compatible with this argument, but uniqueness is unnecessary for (1).

## The global reduced estimate

If (1) failed, there would be $u_j\in D(Q)\cap\operatorname{Ran}(I-P_0)$ with

$$
\|\rho^{-s}u_j\|=1,
\qquad
\|\rho^{1-s}Qu_j\|\longrightarrow0.
\tag{10}
$$

The first bound controls local $L^2$ norms, and the second controls local charge graph norms. Local ellipticity and Rellich compactness give, after a subsequence, strong local $L^2$ convergence and weak convergence in $L^2_{-s}$ to a distributional zero vector $u$. By (9), $u\in\ker H_N$.

For any zero vector $\omega$, its finite $s$-moment passes orthogonality through this weighted limit:

$$
|\langle\mathbf1_{\{r>R\}}\omega,u_j\rangle|
\le\|\mathbf1_{\{r>R\}}\rho^s\omega\|
\|\rho^{-s}u_j\|.
\tag{11}
$$

The right side tends to zero as $R\to\infty$, uniformly in $j$. Hence $u$ is orthogonal to the full kernel and must vanish.

Fix an exterior cutoff $\chi_R$ equal to zero below $R$ and one above $2R$. Estimate (5), norm equivalence in the exterior, and the product rule give

$$
\|\rho^{-s}\chi_Ru_j\|
\le C_{N,s}\left(
\|\rho^{1-s}Qu_j\|
+\|\mathbf1_{\{R<r<2R\}}\rho^{-s}u_j\|
\right).
\tag{12}
$$

At fixed $R$ both terms tend to zero by (10) and local convergence to zero. The weighted norm inside $2R$ also tends to zero. This contradicts the normalization in (10), proving (1).

## The positive low spectral window

Let $P_q=\mathbf1_{(0,q^2]}(H_N)$. The case $s=1$ of (1) gives

$$
\|\rho^{-1}P_q\|\le C_Nq.
\tag{13}
$$

For $0<s<1$, Hölder's inequality between this estimate and $\|P_q\|\le1$ gives (2). No positive position moment of $QP_qu$ is required.

For $s>1$, the weight in the source side of (1) is bounded. Since $Q$ preserves the positive spectral window and $\|QP_q\|\le q$,

$$
\begin{aligned}
\|\rho^{-s}P_q\|
&\le C_{N,s}\|\rho^{-(s-1)}QP_q\|\\
&\le C_{N,s}q\|\rho^{-(s-1)}P_q\|.
\end{aligned}
\tag{14}
$$

Iterating (14), starting at an exponent in $(0,1]$, proves (2) for every $s<5/2$. This argument keeps the zero eigenspace excluded and does not replace the full low window by its point spectrum.

## Actual point states gain little-o

For the point sequence, the companion wavelength theorem gives

$$
\|\mathbf1_{\{q_j\rho\le A\}}\psi_j\|\longrightarrow0
\qquad(A<\infty).
\tag{15}
$$

Fix $0<s<p<5/2$. Equation (2) bounds $\|(q_j\rho)^{-p}\psi_j\|$ uniformly. On the set $q_j\rho\le A$, Hölder's inequality gives

$$
\begin{aligned}
\|\mathbf1_{\{q_j\rho\le A\}}(q_j\rho)^{-s}\psi_j\|
\le
\|(q_j\rho)^{-p}\psi_j\|^{s/p}
\|\mathbf1_{\{q_j\rho\le A\}}\psi_j\|^{1-s/p}
\longrightarrow0.
\end{aligned}
\tag{16}
$$

On the complement, the same norm is at most $A^{-s}$. First let $j\to\infty$ and then $A\to\infty$. This proves (3). For a fixed physical compact set it also gives the local norm rate $o(q_j^s)$ for every $s<5/2$. The endpoint $s=5/2$ and higher powers are not supplied by this argument.

## Consequence for the complete ordered source

Return to the fixed complete forest and its canonical point equation. Keep

$$
\eta_j=F\Psi_j,\quad
\Pi=Fa^2F^*,\quad K=I-\Pi,\quad
B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*,
\quad g_{\alpha,j}=e_{\alpha,j}-B_\alpha\eta_j.
\tag{17}
$$

The accepted orders are $BFb\in\mathcal R_1$, $K\in\mathcal R_0$, and $E_\alpha b,\Pi B_\alpha Fb\in\mathcal R_{5/2}$. In the fixed radial-conjugation convention, an order-$\sigma$ map $L$ gives

$$
\|\Omega^tL\Psi_j\|\le C\|\rho^{t-\sigma}\Psi_j\|.
\tag{18}
$$

Consequently the complete source retains the bounds

$$
\boxed{
\|B\eta_j\|_{\rm rms}+\|J_{\rm f}KB\eta_j\|_{\rm rms}
+\|g_j\|_{\rm rms}=o(q_j),
}
\tag{19}
$$

and, for every fixed $0<t<5/2$,

$$
\boxed{
\|\Omega^t e_j\|_{\rm rms}
+\|\Omega^t\Pi B\eta_j\|_{\rm rms}
=o(q_j^{5/2-t}).
}
\tag{20}
$$

At $t=0$, the available conclusion is $o(q_j^s)$ for each $s<5/2$; no endpoint rate is asserted. At $t=5/2$, the established source estimate is merely bounded. For the critical complement and $0\le t<1$,

$$
\boxed{
\|\Omega^tg_j\|_{\rm rms}
+\|\zeta^tJ_{\rm f}KB\eta_j\|_{\rm rms}
=o(q_j^{1-t}).
}
\tag{21}
$$

Equivalently, the complete source obeys $\|(q_j\Omega)^tg_j/q_j\|_{\rm rms}\to0$ at every $0\le t<1$. As in the companion note, the complement-source estimate persists after the ordered free resonant source map because its free-weight operator bounds are uniform. Every estimate concerns the actual full source and keeps the original contraction and mixed kernels. The parameter $q_j$ cannot be exchanged with a rank limit.

The new family controls all source weights strictly below the critical one-power endpoint and gives stronger decay of the already strong source rows. It does not estimate $\|\zeta J_{\rm f}KB\eta_j\|$ by a vanishing quantity, nor control $q_j\|\zeta^{5/2}P_{q_j,\theta}\mathscr F(J_{\rm f}KB\eta_j)\|$. The exact canonical shell and polarization concentration established in the companion note follows from (19), but closing the weighted resonant source remains necessary for a near-zero point exclusion.
