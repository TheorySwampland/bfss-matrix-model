# Nearest exterior Hessian

A global nearest commuting tuple imposes an operator inequality on every exterior block viewed from one retained color. Its symmetrized center–matrix moment dominates two positive quadratic forms in the cross row. In particular, an exact exterior joint eigenvector at the retained center cannot couple to that color. The inequality retains the unrestricted exterior residual; it does not supply a positive gap floor for that moment operator.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is an additional actual-nearest-point constraint for the gap left in [separated core curvature](separated-core-curvature.md). It is not inferred from an enlarged fixed chart or a merely horizontal residual.

## Setting

Let \(X=(X_1,\ldots,X_d)\) be a Hermitian tuple and \(C\) a global Hilbert--Schmidt nearest commuting tuple. The BFSS case is \(d=9\). Choose a common eigenbasis

\[
C_I=\operatorname{diag}(c_{1I},\ldots,c_{NI}).
\]

For each fixed basis, minimization over its commuting diagonal tuple gives
\((X_I)_{aa}=c_{aI}\). The nearest-point condition therefore says that the joint diagonal objective

\[
\mathcal S(U)=\sum_I
\|\operatorname{diag}(U^*X_IU)\|_{\rm HS}^2
\tag{1}
\]

has a global maximum at \(U=I\).

Fix one color \(a\), and any joint spectral projection \(Q\) supported on colors other than \(a\). No requirement is made on the other retained colors. On \(\operatorname{ran}Q\), set

\[
q_I=QC_IQ-c_{aI}I_Q,\qquad
D_I=QX_IQ-c_{aI}I_Q,\qquad
z_I=e_a^*X_IQ.
\tag{2}
\]

Here \(z_I\) is a row vector. In the chosen common eigenbasis of \(C\), define

\[
\begin{aligned}
M_a&=\sum_I\operatorname{Sym}(q_ID_I),
&\operatorname{Sym}(AB)&=\frac12(AB+BA),\\
G_a&=\sum_Iz_I^*z_I,
&W_a&=\operatorname{diag}_{b\in Q}
\left(\sum_I|(z_I)_b|^2\right).
\end{aligned}
\tag{3}
\]

All three operators act on the exterior color space. The result is

\[
\boxed{M_a\succeq G_a+W_a\succeq0.}
\tag{4}
\]

It holds for every choice of common eigenbasis, including within a degenerate joint eigenspace. The explicitly diagonal term \(W_a\) refers to that same chosen basis.

## Second variation

For any Hermitian generator \(H\), differentiate (1) along \(U(t)=e^{itH}\). The sign of the first commutator depends on the chosen orientation of this curve, but the second-variation inequality is

\[
\boxed{
\sum_I
\langle i[H,C_I],i[H,X_I]\rangle_{\rm HS}
\ge
\sum_I\|\operatorname{diag}(i[H,X_I])\|_{\rm HS}^2.
}
\tag{5}
\]

The inner product is real for the displayed Hermitian matrices. To obtain (5), expand \(\mathcal S''(0)/2\) as the squared diagonal first derivative minus
\(\sum_I\langle C_I,[H,[H,X_I]]\rangle_{\rm HS}\),
use \(\mathcal S''(0)\le0\), and move one commutator by the Hilbert--Schmidt trace identity. Both the change of basis and the reoptimized diagonal entries are included; keeping only the fixed-orbit second variation would omit the right side of (5).

Let \(h\) be an arbitrary complex row on \(\operatorname{ran}Q\), and take

\[
H(h)_{aQ}=h,\qquad H(h)_{Qa}=h^*,
\tag{6}
\]

with all other entries zero. Since \(C\) is diagonal, its commutator with \(H(h)\) is supported only on these two rectangular blocks. The same blocks of the commutator with \(X\) are

\[
[H(h),C_I]_{aQ}=h q_I,\qquad
[H(h),X_I]_{aQ}=h D_I.
\tag{7}
\]

Possible couplings to other retained colors do not enter the inner product in (5). Equations (3), (7) give its exact left side:

\[
\sum_I
\langle i[H(h),C_I],i[H(h),X_I]\rangle_{\rm HS}
=2hM_ah^*.
\tag{8}
\]

For each \(I\), put \(\alpha_I=h z_I^*\). The diagonal entries of \(i[H(h),X_I]\) are

\[
\bigl(i[H(h),X_I]\bigr)_{aa}
=-2\operatorname{Im}\alpha_I,
\]

\[
\bigl(i[H(h),X_I]\bigr)_{bb}
=2\operatorname{Im}\!\left(h_b\overline{(z_I)_b}\right),
\qquad b\in Q,
\tag{9}
\]

and all other diagonal entries vanish.

Apply (5) both to \(H(h)\) and to \(H(ih)\). Their left sides sum to \(4hM_ah^*\). In (9), multiplication of \(h\) by \(i\) exchanges the imaginary and real parts. The sum of the right sides is therefore

\[
4\sum_I|h z_I^*|^2
+4\sum_{b\in Q}|h_b|^2\sum_I|(z_I)_b|^2
=4h(G_a+W_a)h^*.
\tag{10}
\]

Because \(h\) is arbitrary, (8)–(10) prove (4). This is a finite-dimensional operator inequality; no thermal trace, limiting domain, or regularity of the nearest-point map is involved.

## Normality

The first variation of the same global nearest-point problem gives

\[
\sum_I[C_I,X_I]=0.
\]

Its \(aQ\) row is

\[
\boxed{\sum_Iz_Iq_I=0.}
\tag{11}
\]

Thus (4) is available together with the exact nearest-point normality condition. Neither statement replaces \(D_I\) by \(q_I\).

## Exterior mode consequence

For an arbitrary exterior vector \(v\), equation (4) gives

\[
\begin{aligned}
\sum_I|z_Iv|^2
+\sum_{b\in Q}|v_b|^2\sum_I|(z_I)_b|^2
&\le v^*M_av\\
&=\sum_I\operatorname{Re}\langle q_Iv,D_Iv\rangle\\
&\le
\left(\sum_I\|q_Iv\|^2\right)^{1/2}
\left(\sum_I\|D_Iv\|^2\right)^{1/2}.
\end{aligned}
\tag{12}
\]

In particular, if an exterior vector is an exact common eigenvector of the compressed actual matrices at the retained center,

\[
QX_IQ\,v=c_{aI}v
\quad\text{for every }I,
\tag{13}
\]

then the right side of (12) is zero. Every positive summand on its left vanishes:

\[
\boxed{
z_Iv=0\quad\text{for every }I,
\qquad
v_b\ne0\ \Longrightarrow\ (z_I)_b=0
\quad\text{for every }I.
}
\tag{14}
\]

The first condition forbids coupling to that joint eigenvector. The second is stronger: on every basis color where the eigenvector is nonzero, the entire cross-row coefficient vanishes. If \(v\) has full support in the chosen exterior joint-center basis, then \(z_I=0\) for all \(I\).

Equation (12) also treats approximate exterior modes, but retains their center moment \(\sum_I\|q_Iv\|^2\). A lower bound on center distances is not an upper bound on that moment.

## Remaining gap

Write \(D_I=q_I+V_I\), where \(V_I=Q(X_I-C_I)Q\) is the unrestricted exterior residual. Then

\[
M_a=\sum_Iq_I^2+
\sum_I\operatorname{Sym}(q_IV_I).
\tag{15}
\]

Even when every exterior center is a large distance from \(c_a\), equation (4) does not separately bound the signed second term in (15). No estimate \(M_a\succeq cG^2I_Q\), with \(G\) a center gap and \(c>0\), has been proved here.

The new constraint rules out an exact exterior joint mode coupled to the retained color and identifies the complete positive moment available from optimized second variation. It does not remove the exterior-residual hypothesis in the separated-core curvature estimate or establish the spatially isolated rank-uniform compression bound.
