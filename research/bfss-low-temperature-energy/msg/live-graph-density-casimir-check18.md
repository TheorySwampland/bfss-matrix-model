# Independent density Casimir check

**Disposition: pass.** Equations (1)–(5) of [the fixed-frame determinant note](live-graph-density-casimir18.md) are valid with the physical real metric in [the problem](../input/problem.md). The kinetic normalization gives the explicit allowances below. This review makes no identification with a Haar-normalized restriction density or a moving-slice Jacobian.

## Real metric and adjoint convention

Let \(V\) be the real space of traceless Hermitian color matrices, with inner product \(\operatorname{Tr}(HK)\), and let \(\iota_F:F\hookrightarrow V\) denote the fast-color inclusion. For the derivative of the orbit map, use the real skew-adjoint operator

\[
 C_aK=i[K,t^a].
\]

This fixes the sign convention implicit in the source's real adjoint notation. Changing the convention changes the corresponding derivative sign, but none of the norm estimates. In the normalization \(\operatorname{Tr}(t^at^b)=\delta_{ab}\),

\[
 \langle C_a,C_b\rangle_{\mathrm{HS},\mathbb R}
 =2N\delta_{ab},\qquad
 \sum_a C_aC_a^*=2NI_V.
\]

These are real-space identities; no additional doubling for complex root entries is appropriate. Indeed, the two normalized Hermitian coordinates of one root satisfy \(K_{ij}=(x+iy)/\sqrt2\), so the ordered HS norm is \(x^2+y^2\).

## First derivative

Write \(q=1-\varepsilon>0\), \(f=\log\det T\), and \(U=\Omega^{-1}T^{-1}R^*\). Extend the output of each block \(U_I:V\to F\) into \(V\). Cyclicity gives the exact derivative

\[
 \partial_{Ia}f=\operatorname{Tr}_V(U_IC_a).
\]

Applying Bessel's inequality to \(U_I^T\), since the trace pairing is \(\operatorname{Tr}(U_IC_a)\), gives

\[
 \|\nabla f\|^2
 \le2N\sum_I\|U_I\|_{\mathrm{HS}}^2
 =2N\|U\|_{\mathrm{HS}}^2
 \le C_*:=\frac{2Nd_F}{r^2q^2}.
\]

Here \(\|R^*\|_{\mathrm{HS}}^2=d_F\), because \(R\) is an isometry. Thus no separate factor of nine appears.

## Contracted second derivative

Let \(R_I:F\to V\) be the species block of \(R\). Since the diagonal frame and all coordinate directions are fixed,

\[
 \partial_{Ia}^2f=-\operatorname{Tr}_F M_{Ia}^2,
 \qquad
 M_{Ia}=T^{-1}R_I^*C_a\iota_F\Omega^{-1}.
\]

The projection step needed for the claimed constant is

\[
 \begin{aligned}
 \sum_{I,a}\|M_{Ia}\|_{\mathrm{HS}}^2
 &\le\frac1{r^2q^2}
       \sum_{I,a}\|R_I^*C_a\iota_F\|_{\mathrm{HS}}^2\\
 &\le\frac1{r^2q^2}
       \sum_{I,a}\|R_I^*C_a\|_{\mathrm{HS}}^2\\
 &=\frac{2N}{r^2q^2}\sum_I\|R_I\|_{\mathrm{HS}}^2
 =C_*.
 \end{aligned}
\]

Since \(|\operatorname{Tr}M^2|\le\|M\|_{\mathrm{HS}}^2\), this proves the source's sum of absolute diagonal second derivatives. For any fixed orthonormal configuration subspace \(S\), the derivative map into the Hilbert space of matrices obeys the same contraction estimate. Consequently,

\[
 \|\nabla_S f\|^2\le C_*,\qquad
 \sum_\mu|\partial_{v_\mu}^2f|\le C_*,\qquad
 |\Delta_Sf|\le C_*.
\]

This restriction argument requires fixed directions \(v_\mu\); it does not suppress derivatives of a moving normal frame.

## Kinetic allowance

For this fixed-frame calculation only, suppose \(j=\det T\) is used as a positive weight with the flat kinetic form on \(S\). Conjugating

\[
 -\frac1{2N}j^{-1}\operatorname{div}_S(j\nabla_S)
\]

from \(L^2(j\,dx)\) to \(L^2(dx)\) by multiplication by \(j^{1/2}\) gives

\[
 -\frac1{2N}\Delta_S+V_j,
 \qquad
 V_j=\frac{|\nabla_Sf|^2}{8N}+\frac{\Delta_Sf}{4N}.
\]

The precise scalar bounds are therefore

\[
 \boxed{
 V_j\ge-\frac{d_F}{2r^2(1-\varepsilon)^2},\qquad
 |V_j|\le\frac{3d_F}{4r^2(1-\varepsilon)^2}.}
\]

Since \(d_F\le N(N-1)\), these allowances are \(O(N^2/r^2)\) uniformly when \(\varepsilon\) stays bounded away from one. The squared-gradient contribution is nonnegative, so the lower allowance uses only the contracted Hessian bound.

The source correctly leaves derivatives of the actual moving constraint, the Schur correction, the Haar localization, and any nonconstant metric outside this calculation. The displayed flat-weight conjugation formula cannot be substituted for their analysis.
