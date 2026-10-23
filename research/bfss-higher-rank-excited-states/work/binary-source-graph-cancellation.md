# Binary source graph cancellation

Date: 2026-10-23. Batch: 089. Status: the exact leading ordered word of the completed-source graph is a Fréchet polynomial derivative, and its row pairing is nonsymmetric. These facts explain two failed routes to an adjoint-domain estimate. They prove neither closability nor a nonzero vertical limit.

The unit [ENTRY](../ENTRY.md) was read fully. The literal rows are those of [all-order nonclosure](binary-source-all-order-nonclosure.md), and their smooth coupled realization is [radial wave](binary-source-coupled-radial-wave.md). The following derivation uses the accepted recurrence without another coefficient calculation or numerical run.

## Ordered leading word

Fix $h>0$, $t=h^2$ and $E$. Keep the unchanged compact odd Gaussian row $g$, the actual shape expression $A$ and every actual multiplier $\alpha_j$. Write $B=\alpha_1$ and

$$
P_{l,0}=1,\qquad
P_{l,N+1}=AP_{l,N}
+\sum_{j=1}^{N}\frac{\Delta_{l,N}}{\Delta_{l,N-j}}
\alpha_jP_{l,N-j},
\qquad
\Delta_{l,N}=(2t)^N N!(l+4)_N.
\tag{1}
$$

The unique word containing no multiplier in $P_{l,N}$ is $A^N$. For $N\ge2$, the coefficient of the word $A^kBA^{N-2-k}$, $0\le k\le N-2$, is exactly

$$
2t(N-1-k)(N+l+2-k).
\tag{2}
$$

Indeed the insertion of $B$ occurs in the recurrence at index $N-1-k$, with coefficient $\Delta_{l,N-1-k}/\Delta_{l,N-2-k}$; the following $k$ steps multiply by $A$ on the left. No reordering is used.

Put $W_{n+1}=P_{5,n+1}-P_{7,n}A$. The words $A^{n+1}$ cancel. For $0\le k\le n-2$, the difference of the two coefficients of $A^kBA^{n-1-k}$ is

$$
2t\left[(n-k)(n+8-k)-(n-1-k)(n+9-k)\right]=18t.
\tag{3}
$$

The remaining endpoint word, $k=n-1$, occurs only in the first polynomial and also has coefficient $18t$. Therefore, for every $n\ge1$,

$$
\boxed{
W_{n+1}=18t\sum_{k=0}^{n-1}A^kBA^{n-1-k}+\mathcal R_n
=18t\left.\frac{d}{d\varepsilon}(A+\varepsilon B)^n\right|_{\varepsilon=0}
+\mathcal R_n.
}
\tag{4}
$$

This is a finite noncommutative polynomial identity on the common smooth core. It invokes no differentiability of a spectral realization.

Every word in $\mathcal R_n$ contains either a multiplier $\alpha_j$ with $j\ge2$ or at least two multipliers. Counting $A$ as differential order two and each $\alpha_j$ as order zero gives

$$
\operatorname{ord}\mathcal R_n\le2n-4,\qquad
P_{7,n}=A^n+\mathcal Q_n,\qquad
\operatorname{ord}\mathcal Q_n\le2n-4.
\tag{5}
$$

For $n=1$ the remainders in (5) vanish. Derivatives falling on a multiplier only lower differential order. The adjoint reverses every word; the sum in (4) is unchanged by reversal. Hence the literal rows satisfy

$$
q_n=A^ng+\mathcal Q_n^*g,\qquad
r_n=18t\sum_{k=0}^{n-1}A^kBA^{n-1-k}g+\mathcal R_n^*g.
\tag{6}
$$

All derivatives of the original cutoff remain in (6). No uncut Gaussian replaces $g$.

## Nonsymmetric row pairing

The exact first two graph inputs and outputs are

$$
q_0=g,\qquad q_1=Ag,\qquad r_0=0,\qquad r_1=18tBg.
\tag{7}
$$

On the original regular chart,
$B=\tfrac34(a_+^{-1}+a_-^{-1})>0$. Consequently

$$
\boxed{
\langle T_0q_1,q_0\rangle
=18t\int B|g|^2>0,\qquad
\langle q_1,T_0q_0\rangle=0.
}
\tag{8}
$$

The pairings are in the ambient shape Hilbert space. More precisely, let $\mathcal M=\overline{\operatorname{span}\{q_n\}}$ and compress the output to $\mathcal M$. The densely defined operator $P_{\mathcal M}T_0$ has the same pairings (8), so it is neither symmetric nor skew-symmetric. Thus an automatic closability argument based on either symmetry is unavailable. Nonsymmetry itself does not imply nonclosability.

## Failed estimate

Equation (6) lowers the differential order of the leading output by two, but it is not a fixed inverse of two derivatives. Its main term differentiates the polynomial in $A$ in the direction $B$; the number of ordered summands grows with $n$. The lower terms also retain their order-dependent coefficients and the literal cutoff derivatives.

An adjoint-domain estimate must control arbitrary combinations $\sum a_nr_n$ against the norm of $\sum a_nq_n$. Separate differential-order bounds for individual rows do not control cancellations in the latter sum. No uniform estimate for those combinations has been established here.

The smooth compact cutoff supplies no analytic-vector estimate or quantitative bound uniform in derivative order. The accepted plateau argument proves finite linear independence, but cannot replace control of a sequence whose norm is governed by the cutoff transition. This observation is a limitation of the attempted proof, not a construction of such a sequence.

The bounded attempt therefore yields (4) and (8) and stops there. It provides no nonzero vertical vector in the completed graph, no dense adjoint domain, and no conclusion about the complete physical forcing, filters, collar terms or global eigenfield. The original spectral question is unchanged.
