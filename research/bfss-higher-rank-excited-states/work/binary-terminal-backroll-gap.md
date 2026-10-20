# Binary terminal backroll gap

Date: 2026-10-20. Batch: 065. Status: records the actual square-integrable core tail of a completed terminal birth and the precise additional mixed position estimate needed for the proposed weighted backward Cook argument. It preserves the unresolved physical return term after the new uniform child and exterior estimates. The unit [ENTRY](../ENTRY.md) was reread in full. No coefficient calculation or independent audit was run for this record.

## Actual completed birth

Let $b$ be an actual captured terminal birth at time $t$, with captured-source seminorm $\mathfrak n_t(b)$, and write $R_s\asymp R_t+s-t$ for $s\ge t$. Put

$$
w_s=W_hU_K(s-t)b,
\qquad
G_s=\chi(H_h)F_4(s)U_K(s-t)b.
\tag{1}
$$

The fixed physical energy cutoff is the one already permitted by exact intertwining in the target channel window. The captured localization and future comparison from [terminal completion](binary-terminal-channel-completion.md) and [Sylvester locality](binary-sylvester-locality.md) give

$$
\|\chi_{\rm core}G_s\|
\le C_{N,P}h^NR_s^{-P}\mathfrak n_t(b),
\qquad
\|w_s-G_s\|
\le ChR_s^{-1}\mathfrak n_t(b).
\tag{2}
$$

The post-extension physical filter in (1) is handled by its separated-support locality estimate; it is not assigned compact support. It follows that

$$
\boxed{
\|\chi_{\rm core}w_s\|
\le ChR_s^{-1}\mathfrak n_t(b),
\qquad
\int_t^\infty\|\chi_{\rm core}w_s\|^2\,ds
\le \frac{Ch^2}{R_t}\mathfrak n_t(b)^2.
}
\tag{3}
$$

For the actual $b_4(t)$, the bound $\mathfrak n_t(b_4(t))\le Ch^5R_t^{-2}$ makes the last expression $Ch^{12}R_t^{-5}$. This is a square-norm time estimate. Integrating the first bound in (3) as a norm instead gives only a logarithmically divergent upper bound.

The physically prepared column has the exact decomposition

$$
U_H(s-t)F_4(t)b
=w_s-U_H(s-t)(W_h-F_4(t))b.
\tag{4}
$$

The second term in (4) is retained. The estimate for $w_s$ does not by itself bound the return of that term.

## Mixed position identity

Let

$$
E_\tau=\chi(H_h)\mathcal R(F_4)(t+\tau),
\qquad
X_H^-(\tau)=U_H(\tau)XU_H(-\tau),
\qquad
X_K^-(\tau)=U_K(\tau)X_KU_K(-\tau).
\tag{5}
$$

Here $X$ is a physical coordinate and $X_K$ the matching comparison coordinate. On a common finite-time coordinate core, or first with bounded coordinate cutoffs, the exact identity is

$$
\begin{aligned}
XU_H(-\tau)E_\tau U_K(\tau)b
=U_H(-\tau)\bigl[&E_\tau U_K(\tau)X_Kb\\
&+\mathcal M_\tau U_K(\tau)b\bigr],\\
\mathcal M_\tau
&=X_H^-(\tau)E_\tau-E_\tau X_K^-(\tau).
\end{aligned}
\tag{6}
$$

This identifies a concrete missing mixed Heisenberg estimate. The source-specific bound

$$
\|E_\tau U_K(\tau)X_Kb\|
+\|\mathcal M_\tau U_K(\tau)b\|
\le Ch^2\frac{R_t}{(R_t+\tau)^2}\mathfrak n_t(b)
\tag{7}
$$

would be sufficient for an $O(h)\mathfrak n_t(b)$ position bound on the corresponding backward Cook integral, because its Duhamel factor is $h^{-1}$ and
$\int_0^\infty R_t(R_t+\tau)^{-2}\,d\tau=1$. Equation (7) is a target, not a proved consequence of (2).

The [uniform child estimate](binary-uniform-child-moment.md) now bounds position, one child momentum and one child charge for the actual restored complete retained window, in both comparison time directions. It also gives exponential cutoff tails without a rank factor. It controls the comparison side of (6). It does not identify the full physical operator $X_H^-(\tau)E_\tau$ with a retained comparison expression.

Similarly, [scaled exterior interaction](binary-scaled-exterior-interaction.md) proves an actual fixed-radius nonlocal Schur bound with coefficient $Ch^2$. Its complete physical reconstruction retains the independent high-output term $R_QQq$ and the repeated interaction term $G_0VGS$. Neither term has been given a uniform positive-normal propagation law. Consequently that stationary bound alone does not establish (7) through arbitrary physical return times.

## Endpoint and spectral qualification

For a dyadic interval $[s_j,s_{j+1}]$, the backward residual integral has the exact endpoint form

$$
D_j=
\left[
U_H(-\tau)\chi(H_h)F_4(t+\tau)U_K(\tau)b
\right]_{\tau=s_j}^{s_{j+1}}.
\tag{8}
$$

The identity supplies cancellation, but not a uniform bound for the two position-weighted endpoints. Higher finite-order local outgoing constructions leave a physical Duhamel remainder. Its small unweighted norm cannot be integrated for unbounded time without an additional return estimate.

There is also an exact spectral reason to retain this distinction. Since the range of $W_h$ is absolutely continuous,

$$
P_{\rm pp}(F_4(t)-W_h)b=P_{\rm pp}F_4(t)b.
\tag{9}
$$

No vanishing of the right side is assumed. Even after a point projection is removed, long continuous-spectrum residence requires its own bound. Applying $W_h^*$ at the final spectral extraction removes point states but does not prove the absolute position or time estimate in (7).

Thus the new uniform child and exterior results improve the available input to the backward problem, while the complete physical mixed position estimate and core matching residence remain unresolved. This is a limitation of the current argument, not evidence for an actual BFSS trapped state or long-lived resonance.
