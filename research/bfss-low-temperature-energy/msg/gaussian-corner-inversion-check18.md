# Gaussian corner inversion check

Lacia independently checked the requested continuation-18 algebra for Owner. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [coordination](continuation18.md), and relevant portion of the [working construction](rank-response18.md) were read. The established physical positivity, natural corner coefficients, and elementary dilation certificate from [corner dilation slack](../work/corner-dilation-slack.md) are inputs; their completed proofs were not reopened. Only this message file is owned by this check.

The signed and inversion-selected identities both pass, with an essential correction when their conventions are mixed: the full derivative changes by \(2F_+\), whereas the corner derivative divided by \(\alpha\) changes by \(2\sqrt{x}F_+\). The combined work budget gives the averaged bounds (12)–(15) below. It does not control the surviving corner interaction by itself.

## Convention

Fix \(N>n\ge2\), \(x=n/N\), \(h=1-x\), and \(\alpha=(n^2-1)/(N^2-1)\). All branch expectations below are finite. Write \(T,V,M,F,W\) for the full physical branch moments and

\[
P=T+V+M,\qquad F_+=\max\{F,0\},\qquad
g=-2T+4V+2M+F.
\tag{1}
\]

Here \(F_+\) is the positive part of the scalar branch expectation. It is not the expectation of the positive spectral part of the Yukawa operator. The latter distinction matters when invoking the instrument's preservation of multiplication expectations.

For the naturally dilated complete \(SU(n)\) corner, use precisely

\[
T_A=\alpha T,\quad M_A=\alpha M,\quad
V_A=\alpha[xV+hW],\quad F_A=\alpha\sqrt{x}F,
\qquad g_A=-2T_A+4V_A+2M_A+F_A.
\tag{2}
\]

These are identities for physical full-rank inputs. The corner itself may carry charge. No lower-rank singlet positivity is being assumed.

## Inversion

Let \(\mathscr P_N\Psi(X)=\Psi(-X)\), with every fermion unchanged. This bosonic unitary commutes with gauge transformations, preserves the physical space, and preserves the finite-moment form class used here. Kinetic, quartic, mass, and \(W\) expectations remain unchanged; the Yukawa expectation changes from \(F\) to \(-F\). In particular, the expectation of the full massless Hamiltonian in the two physical states is \(T+V\pm F\). Its established positivity gives

\[
|F|\le T+V\le P.
\tag{3}
\]

The full bosonic inversion factors over a fixed orthogonal corner/complement split. Partial trace is therefore covariant under it, and the natural corner dilation commutes with it. It follows that inversion of the full input induces inversion of the complete corner marginal. Full and cut entropies, corner charge probabilities, and carrier dimensions remain unchanged. The Gaussian Gram multiplier is even in \(X\), so inversion also preserves the branch's Gram label and localization condition.

Choose the original branch if \(F\le0\) and its inverted image if \(F>0\). Use a superscript \(-\) for this selected branch. Then

\[
F^-=-|F|=F-2F_+,\qquad
g^-=g-2F_+,\qquad
F_A^-=-\alpha\sqrt{x}|F|,\qquad
g_A^-=g_A-2\alpha\sqrt{x}F_+.
\tag{4}
\]

Its full energy decreases by exactly \(2F_+\); its naturally dilated corner energy decreases by exactly \(2\alpha\sqrt{x}F_+\). These decreases are branchwise statements, so the branch probabilities are unaffected.

## Derivative identity

The exact signed identity follows directly from (1)–(2):

\[
\boxed{
\frac{g_A}{\alpha}
=g+h\left[4(W-V)-\frac{F}{1+\sqrt{x}}\right].
}
\tag{5}
\]

For the selected branch, the corresponding identity is

\[
\boxed{
\frac{g_A^-}{\alpha}
=g^-+h\left[4(W-V)+\frac{|F|}{1+\sqrt{x}}\right].
}
\tag{6}
\]

Consequently both useful mixed forms are

\[
\begin{aligned}
\frac{g_A}{\alpha}
&=g^-+h\left[4(W-V)-\frac{F}{1+\sqrt{x}}\right]+2F_+,\\
\frac{g_A}{\alpha}
&=g^-+h\left[4(W-V)+\frac{|F|}{1+\sqrt{x}}\right]+2\sqrt{x}F_+.
\end{aligned}
\tag{7}
\]

Replacing \(g\) by \(g^-\) in (5) without its \(2F_+\) correction is incorrect. Replacing both derivatives by their selected versions without replacing \(F\) by \(-|F|\) is also incorrect. The difference of the two bracket terms is \(2(1-\sqrt{x})F_+\), consistent with (4).

## Combined work

For each selected full branch define

\[
q^-(r)=Tr^{-2}+Vr^4+Mr^2-|F|r,\qquad
I^-=q^-(1)-\min_{r>0}q^-(r)\ge0.
\tag{8}
\]

Positive mass and normalized bosonic support give \(T,M>0\). Thus the minimum is attained at a unique positive scale: \((q^-)''(r)=6Tr^{-4}+12Vr^2+2M>0\), with derivative tending to opposite infinities at the two ends. Inversion followed by this full-rank dilation extracts exactly \(2F_++I^-\) from the original branch. The minimizer has zero full derivative; this does not imply that its naturally compressed corner has zero derivative.

Suppose the physical remixture argument has supplied the single budget

\[
\sum_jp_j\bigl[2(F_j)_++I_j^-\bigr]\le B.
\tag{9}
\]

For the actual Gaussian construction the anticipated energy-unit budget is \(B=e_\epsilon+\beta^{-1}H(p)\). That variational and countable-remixture justification is outside this algebra assignment. Crucially, (9) is one joint budget, rather than two separately added copies of the same budget.

The existing elementary certificate applies to \(q^-\) with the full physical moments. Indeed, (3) gives \(-3P\le g^-\le4P\), while \((q^-)''\le19P\) on \([3/4,5/4]\). The admissible trial displacement \(-g^-/(19P)\) consequently gives

\[
I^-\ge\frac{(g^-)^2}{38P}.
\tag{10}
\]

Set

\[
K=\sum_jp_jP_j,\qquad
B_F=2\sum_jp_j(F_j)_+,\qquad
B_I=\sum_jp_jI_j^-.
\quad
B_F+B_I\le B,\qquad B_F\le2K.
\tag{11}
\]

Weighted Cauchy–Schwarz and (10) give the clean selected estimate

\[
\boxed{
\sum_jp_j|g_j^-|
\le\sqrt{38K B_I}
\le\sqrt{38KB}.
}
\tag{12}
\]

For the original signed derivative, one may retain the sharper budget split or eliminate it:

\[
\begin{aligned}
\sum_jp_j|g_j|
&\le\sqrt{38K B_I}+B_F\\
&\le\sqrt{38K B_I}+\sqrt{2K B_F}
\le\boxed{\sqrt{40KB}}.
\end{aligned}
\tag{13}
\]

The last step uses the single combined budget (9). The weaker bound \(\sqrt{38KB}+B\) is also valid without using \(B_F\le2K\).

## Averaged corner relation

Introduce the scalar bracket for the selected convention,

\[
\mathcal J_j^-
=h\left[4(W_j-V_j)+\frac{|F_j|}{1+\sqrt{x}}\right].
\]

Equations (6), (7), and (11)–(13) give

\[
\boxed{
\begin{aligned}
\sum_jp_j\left|\frac{g_{A,j}^-}{\alpha}-\mathcal J_j^-\right|
&\le\sqrt{38KB},\\
\sum_jp_j\left|\frac{g_{A,j}}{\alpha}-\mathcal J_j^-\right|
&\le\sqrt{38K B_I}+\sqrt{x}B_F
\le\sqrt{(38+2x)KB},\\
\frac1\alpha\sum_jp_j|g_{A,j}-g_{A,j}^-|
&=\sqrt{x}B_F\le\sqrt{x}B.
\end{aligned}
}
\tag{14}
\]

If the signed bracket in (5) is preferred, the corresponding residual is exactly \(g_j\), and its averaged absolute value is at most \(\sqrt{40KB}\). Without absolute values, the precise bookkeeping is

\[
\begin{aligned}
\frac1\alpha\sum_jp_jg_{A,j}^-
&=\sum_jp_j\mathcal J_j^-+\eta,\\
\frac1\alpha\sum_jp_jg_{A,j}
&=\sum_jp_j\mathcal J_j^-+\eta+\sqrt{x}B_F,
\qquad |\eta|\le\sqrt{38K B_I}.
\end{aligned}
\tag{15}
\]

For \(\epsilon=1/n\), the established averaged positive moments and the proposed combined budget have \(K\le C_{m,I}N^2\) and \(B\le C_{m,I}(1+\log n)\). Hence (12)–(14) give full-derivative residuals bounded by \(C_{m,I}N\sqrt{1+\log n}\), with inversion corrections bounded by \(C_{m,I}(1+\log n)\). The actual corner residual is \(\alpha\) times the displayed full-scale residual; dividing it by \(d_n=\alpha d\) gives \(O_{m,I}(\sqrt{1+\log n}/N)\), uniformly for \(N>n\). These constants are not asserted uniform in the subsequent mass-removal limit.

## Boundary

The selected compression interaction is

\[
\mathcal D_j^-=W_j-V_j+\frac{|F_j|}{1+\sqrt{x}},
\qquad
\mathcal D_j^--\mathcal D_j
=\frac{2(F_j)_+}{1+\sqrt{x}},
\qquad
\sum_jp_j(\mathcal D_j^--\mathcal D_j)
\le\frac{B}{1+\sqrt{x}}.
\tag{16}
\]

The derivative bracket is not \(4h\mathcal D_j^-\): it equals \(4h\mathcal D_j^- -3h|F_j|/(1+\sqrt{x})\). Thus a small full derivative residual does not make the compression interaction small. Equations (12)–(15) compare the corner derivative with its surviving interaction bracket; they do not bound either quantity separately. The branches are not individually Gibbs, no branchwise sign of the original \(F_j\) is inferred, and no pressure, mass-removal, or low-temperature conclusion follows from this audit alone.

## Verification

A separate algebra check confirmed the constants \(38\), \(40\), and \(38+2x\), including the admissible descent interval and the use of the joint rather than duplicated budget. All sixteen equation tags, mathematical delimiters, relative links, and whitespace were checked. No work source, canonical file, or commit was changed.
