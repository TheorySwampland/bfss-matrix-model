# SU(2) macro derivative charge lift

Date: 2026-10-22. Batch: 074. This note strengthens the numerical rank-two active correction by constructing its minimal inverse on the whole macro space before the final compact cutoff. The correction then has an explicit macro derivative bound for every input in the full fine form graph. No additional equation or differentiated source is required of the input.

The research [entry](../ENTRY.md) was read fully. The fixed inputs are the [actual SU(2) complementary gap](su2-explicit-active-complement-gap.md), the [numerical charge coefficient](su2-numerical-charge-coefficient.md), and the [numerical local lift](su2-numerical-local-charge-lift.md). The role of the new estimate is the macro derivative term in [hybrid current source](fixed-rank-hybrid-current-source.md), equation (34), and the correction-current term in [retained projection current](su4-projection-switch-current.md), equation (13). This construction supplies a uniform operator bound for the present SU(2) block; the larger-rank source-controlled statements in those notes are unchanged.

## Uniform local result

Keep the normalized cut-vacuum embedding \(J\), \(P=JJ^*\), \(Q=1-P\), and the complete product charges

\[
S_o^2=H_2+T_y,\qquad S_f^2=T_x+T_y,
\qquad
\|f\|_{\mathcal V_f}^2=\|f\|^2
+\tfrac12\bigl(\|\nabla_xf\|^2+\|\nabla_yf\|^2\bigr).
\tag{1}
\]

Here \(x=re\) is the active SU(2) slow coordinate and \(y\in\mathbb R^9\) is the unrestricted independent macro coordinate. The physical Clifford grading, residual gauge action and finite normalizer restriction are retained. Fix

\[
L\ge\max\{32768,32M\},\qquad |q|\le\sqrt M,
\qquad c\ge1.
\tag{2}
\]

For inputs supported in \(2L\le r\le4L\), \(|y|\le cL\), there is a correction \(Z^\infty_{q,L}\) with the same final compact support as the numerical local lift and with

\[
\boxed{
\begin{aligned}
\|Z^\infty_{q,L}f\|&\le411L^{-3/2}\|f\|_{\mathcal V_f},\\
\|Z^\infty_{q,L}f\|_{\mathcal V_o}
&\le500L^{-1}\|f\|_{\mathcal V_f},\\
\|p_yZ^\infty_{q,L}f\|
&\le600L^{-3/2}\|f\|_{\mathcal V_f},\\
\|(S_o-q)(J+Z^\infty_{q,L})f-J(S_f-q)f\|
&\le5\cdot10^7L^{-5/2}\|f\|_{\mathcal V_f},\\
J^*Z^\infty_{q,L}&=0.
\end{aligned}}
\tag{3}
\]

The output support is

\[
3L/2<r<9L/2,
\qquad s=|Z|<15/16,
\qquad |y|<(c+1/2)L.
\tag{4}
\]

The new superscript records a different intermediate minimal inverse. The claim is not that the bounded-macro-domain inverse from the previous note commutes with macro momentum.

## Whole macro minimal inverse

Take the minimal compressed charge on

\[
L<r<5L,\qquad s<1,\qquad y\in\mathbb R^9.
\tag{5}
\]

The active coordinates still have the physical minimal boundary domain. Only the artificial macro boundary has been removed. Translations in \(y\) preserve this domain and commute with its closed charge and adjoint. Thus the closed-range inverse and its cokernel projection are decomposable under macro Fourier transformation.

At macro momentum \(p\), write

\[
D(p)=QS_o(p)Q-q,
\qquad S_o(p)^2=H_2+|p|^2/2
\tag{6}
\]

in the form sense on the active core. Evenness of \(J\) makes the macro charge intertwine exactly. The retained leakage is the same active operator \(U\) as before. Consequently the coefficient estimate and the actual complementary gap give

\[
\begin{aligned}
\|D(p)w\|
&\ge\left(\sqrt{1-210^2L^{-3}}-\sqrt{2M/L}\right)
\|S_o(p)w\|\\
&\ge\tfrac12\|S_o(p)w\|
\ge\sqrt{\frac{L+|p|^2}{8}}\,\|w\|.
\end{aligned}
\tag{7}
\]

The first line follows from the two orthogonal charge output rows. In the last line, the active physical form on \(Q\) is at least \(L/2\), and the exact macro kinetic form adds \(|p|^2/2\). There is no macro spectral truncation in (7).

Let \(G_\infty(p)\) be the inverse of \(D(p)\) on its closed range, extended by zero on \(\ker D(p)^*\). Equivalently, use its polar decomposition. These measurable fibers define the whole-space closed-range inverse \(G_\infty\) and projection \(\Pi_\infty\), with

\[
\boxed{
\begin{gathered}
D_\infty G_\infty=1-\Pi_\infty,\qquad
\|G_\infty(p)\|\le\frac{\sqrt8}{\sqrt{L+|p|^2}},\\
\|G_\infty\|\le\sqrt{8/L},\qquad
\||p_y|G_\infty\|\le\sqrt8,
\qquad
\|G_\infty\|_{L^2\to\mathcal V_o}\le3.
\end{gathered}}
\tag{8}
\]

In particular \(G_\infty\) and \(\Pi_\infty\) commute strongly with scalar macro Fourier multipliers. Neither surjectivity nor self-adjointness of the minimal compression is inferred.

## Cokernel and compact support

The finite collar argument still applies. Its interior cutoffs now need only active radial and fast factors. Removing the macro factor decreases the commutator bound \(16\); the same three interior collars therefore give

\[
\|\Pi_\infty h\|\le(16/\lambda_L)^3\|h\|,
\qquad \lambda_L=\sqrt{L/8},
\tag{9}
\]

when \(h\) has the required active input support and \(s\le3/4\).

For clarity, the local domain argument also survives the whole macro space. Temporarily restrict a cokernel vector to \(|p_y|\le R\). This restriction commutes with the minimal charge, its adjoint and every active cutoff. The macro charge is then bounded, so the active interior graph identity gives
\(D_\infty\xi u_R=Q[S_o,\xi]u_R\).
The bound (7) makes these vectors Cauchy in the full graph as \(R\to\infty\). The restriction is removed in that limit, before the correction is defined. Compact approximation in the macro variable is permissible in its ordinary full first-order graph.

Set \(g_0=-G_\infty Bf\). Use exactly the two fast trimming collars and the final fast cutoff \(\beta\) from the numerical local-lift note. They are independent of \(y\), and their commutator bounds remain below \(18\). Finally multiply by the same slow product cutoff \(\alpha_x\alpha_y\), with transitions of width \(L/2\). Define

\[
Z^\infty_{q,L}f=\alpha_x\alpha_y\beta g_0.
\tag{10}
\]

Both final slow factors have gradient at most \(\pi/L\), and their combined charge commutator is at most \(\pi/L\). The final macro factor equals one on \(|y|\le cL\), so it does not alter the compact source \(Bf\). It is inserted after the inverse; no macro support property of \(G_\infty\) is presumed.

Every term in the previous finite residual calculation is consequently bounded by the same expression

\[
R_L=\frac\pi{L\lambda_L}
+\frac{9928}{\lambda_L^3}
+\frac{73728}{\lambda_L^4}
+\frac{1327104}{\lambda_L^5}
\le3\cdot10^5L^{-3/2}\le1/16.
\tag{11}
\]

The Hilbert, graph and charge-residual estimates in (3) therefore retain the previous numerical constants. This includes the cokernel term, fast trimming term and final macro cutoff term.

## Macro derivative without a source assumption

Use the evaluated coefficient split

\[
B=B_{\partial}+b_0,
\qquad
\|B_{\partial}f\|\le2L^{-3/2}\|\nabla_xf\|,
\qquad
\|b_0\|\le144L^{-1}.
\tag{12}
\]

Both coefficient operators are independent of \(y\). Apply the two different bounds in (8) to the two terms. For the derivative part,

\[
\|p_yG_\infty B_{\partial}f\|
\le2\sqrt8L^{-3/2}\|\nabla_xf\|.
\tag{13}
\]

For the multiplier part, commute macro momentum through \(G_\infty\) and \(b_0\):

\[
\|p_yG_\infty b_0f\|
=\|G_\infty b_0p_yf\|
\le144\sqrt8L^{-3/2}\|p_yf\|.
\tag{14}
\]

These are vector momentum norms; there is no factor depending on the number of macro coordinates. No mixed derivative \(\partial_x\partial_yf\) occurs. Since each derivative norm in (1) is at most \(\sqrt2\|f\|_{\mathcal V_f}\),

\[
\|p_yg_0\|\le584L^{-3/2}\|f\|_{\mathcal V_f}.
\tag{15}
\]

The active and fast trimming factors commute with \(p_y\). The only final derivative cost is
\(\|\nabla\alpha_y\|_\infty\|g_0\|\le411\pi L^{-5/2}\|f\|_{\mathcal V_f}\).
Thus

\[
\|p_yZ^\infty_{q,L}f\|
\le(584+411\pi/L)L^{-3/2}\|f\|_{\mathcal V_f}
\le600L^{-3/2}\|f\|_{\mathcal V_f}.
\tag{16}
\]

The proof starts on the compact core and extends by graph density. In particular it applies directly to actual bounded-energy input families, without first estimating a high-macro-momentum tail of their physical sources.

## Numerical macro budget

Writing \(g=Z^\infty_{q,L}f\), equations (3) and (16) give

\[
\boxed{\quad
L^3\|p_yg\|^2+L\|g\|^2
\le360001\|f\|_{\mathcal V_f}^2.
\quad}
\tag{17}
\]

Indeed the left side is bounded by
\((360000+168921L^{-2})\|f\|_{\mathcal V_f}^2\).
On (4), \(\langle y\rangle\le(c+1)L\), so also

\[
\|\langle y\rangle^{3/2}p_yg\|^2
+\|\langle y\rangle^{1/2}g\|^2
\le360001(c+1)^3\|f\|_{\mathcal V_f}^2.
\tag{18}
\]

For the scalar-charge partner \(qg\), adding the two budgets costs at most the factor \(1+M\). A partition depending only on active variables does not add a macro derivative to this estimate; summing its physical graph budgets and overlap remains an assembly step.

## Degree-four coarse current

There is an explicit current consequence for the exact coarse plateau field. On that plateau the center radius is \(q_c=c_0r_y\), where \(r_y=|y|\) and \(c_0\) is constant. Put \(a=c_0^4\le2\). The bounded degree-four radial current potential has

\[
U_N'(r_y)=a r_y^3u^3,
\qquad u=(1+c_0r_y/N)^{-1},
\qquad
A_N=\tfrac12(\nabla U_N\cdot p_y+p_y\cdot\nabla U_N).
\tag{19}
\]

This is only the exact coarse macro field. No fourth-derivative bound for a full fine transition profile is inferred. In macro dimension nine, direct radial differentiation gives

\[
\|\operatorname{Hess}U_N\|\le6r_y^2,
\qquad
\Delta_y^2U_N
=a(60u^6+120u^5+66u^4-48u^3),
\qquad |\Delta_y^2U_N|\le588.
\tag{20}
\]

The complete active operator commutes with this current. Its exact quadratic form is

\[
\mathfrak C_{U_N}[g]
=\int(\nabla_yg)^*\operatorname{Hess}U_N\nabla_yg
-\frac14\int\Delta_y^2U_N|g|^2.
\tag{21}
\]

Using (4), (3), and (16), uniformly in \(N\),

\[
\begin{aligned}
|\mathfrak C_{U_N}[Z^\infty_{q,L}f]|
&\le\left(2160000(c+1)^2L^{-1}
+24831387L^{-3}\right)\|f\|_{\mathcal V_f}^2\\
&\boxed{\le2.2\cdot10^6(c+1)^2L^{-1}
\|f\|_{\mathcal V_f}^2.}
\end{aligned}
\tag{22}
\]

The partner contributes at most the additional factor \(M\). This evaluates the local correction's coarse degree-four current term. It does not evaluate the unrelated extraction, exceptional-collar or global-incidence input masses required for a complete rank-three capture constant.
