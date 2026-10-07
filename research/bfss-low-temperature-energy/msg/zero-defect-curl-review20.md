# Zero-defect curl review

**Analytic result: PASS.** Lacia read the complete eleven-equation [probe](zero-defect-curl-probe20.md), including every proof and scope paragraph, and independently checked the calculations below. The full [central-gap source](../work/central-gap-curl-heat.md) and the relevant [noncentral definitions](../work/noncentral-commuting-curl-heat.md) fix the normalization. The general intermediate fermion bound is proved. The two exact examples obstruct proposed proof routes; neither refutes the original zero-defect comparison.

## Equation audit

The equation numbers in this table refer to the probe; the numbered equations below are independent verification formulas.

| Equation | Verification | Result |
| --- | --- | --- |
| (1) | Expanding the curl gives the displayed order \(D_jD_i\). The metric, realification normalization, and zero point agree with the source. | PASS |
| (2) | Squaring the chiral Dirac matrix gives the two stated diagonal blocks, without commuting \(e\) through \(F\). | PASS |
| (3) | Pinching is a two-unitary average, so trace concavity of the square root gives the stated direction. | PASS |
| (4) | Both column constructions are orthogonal and give the same four-Clifford trace signs. | PASS |
| (5) | Applying the finite-average inequality to the two chiral blocks separately yields the general fermion bound. | PASS |
| (6) | Direct substitution gives \(S=\operatorname{diag}(3,7)\); all four matrices admit the stated physical block realization. | PASS |
| (7) | The two three-dimensional reductions give the exact factored determinant, expanded difference, and negative value at positive \(z\). | PASS |
| (8) | The frequency roots give the stated zero point; the rational radical bounds prove this example satisfies the original comparison. | PASS |
| (9) | The displayed gradient equals the derivative of the frequency trace. Its two order inequalities imply monotonicity. | PASS |
| (10) | The stated two-direction data give the two pairs of positive blocks calculated below. | PASS |
| (11) | Their square-root traces and the rational upper and lower certificates give a strict failure of the base shortcut. | PASS |

## Chiral sign

Use the probe's notation \(A_a=D_{a+1}\), \(E=I_8\otimes e\), and \(F=\sum_a c_a\otimes A_a\). The off-diagonal blocks of \(\mathscr D^2\) are \(EF-FE\) and its adjoint. Pinching by \(\Gamma^1\otimes I\) removes these blocks through a trace-preserving average. It does not set their commutators to zero.

The matrices with columns \(c_ae_s\) and \(c_a^{\mathsf T}e_s\) are both orthogonal: for unequal columns, the relevant Clifford product is skew and its diagonal entry vanishes. The two required trace coefficients are

\[
\frac18\operatorname{Tr}(c_a^{\mathsf T}c_i c_j^{\mathsf T}c_b)
=\frac18\operatorname{Tr}(c_a c_i^{\mathsf T}c_j c_b^{\mathsf T})
=\delta_{ai}\delta_{jb}-\delta_{aj}\delta_{ib}
+\delta_{ab}\delta_{ij}.
\tag{1}
\]

These are the two chiral traces of the same four-gamma word. Their difference vanishes by conjugation with a transverse gamma outside its four indices, exactly as in the central source. This argument includes repeated indices. Both averaged transverse squares therefore have entry \(\delta_{ab}\sum_iA_i^2+A_aA_b-A_bA_a\), with the same signs. The \(E^2\) term is unchanged under either spin average. Applying trace concavity first to the pinching and then separately to the two chiral averages gives

\[
\frac12\operatorname{Tr}|\mathscr D|
\le\frac12\left(\operatorname{Tr}\sqrt{E^2+FF^*}
+\operatorname{Tr}\sqrt{E^2+F^*F}\right)
\le\operatorname{Tr}\sqrt{K_0+DD^*}.
\tag{2}
\]

The two unaveraged chiral blocks need not be isospectral. No such assertion is needed.

## Determinant obstruction

For probe (6), write \(a=D_2\), \(b=D_3\), and \(c=D_4\). In the common active ordering \((a_1,b_2,c_2)\oplus(a_2,b_1,c_1)\), the two block pairs are

\[
K_1=\begin{pmatrix}3&-1&i\\-1&6&-i\\-i&i&6\end{pmatrix},
\qquad
G_1=\begin{pmatrix}1&0&0\\0&2&-i\\0&i&2\end{pmatrix},
\]
\[
K_2=\begin{pmatrix}6&0&0\\0&2&i\\0&-i&2\end{pmatrix},
\qquad
G_2=\begin{pmatrix}5/4&1/4&i/4\\1/4&5/4&i/4\\-i/4&-i/4&5/4\end{pmatrix}.
\tag{3}
\]

Their determinants are \(95,18\) for the two \(K\) blocks and \(3,7/4\) for the two \(G\) blocks. Exact determinant expansion yields

\[
\begin{gathered}
\det(zI+G_1K_1)=(z+5)(z^2+24z+57),\\
\det(zI+G_2K_2)=\tfrac12(z+1)(2z^2+24z+63),\\
\Delta(z)=\det(zI+G_aK_a)-[(z+3)(z+7)]^3\\
=\tfrac12(24z^5+469z^4+3238z^3+9390z^2+9486z-567),\\
\Delta(1/100)=-\frac{1177994393269}{5000000000}<0.
\end{gathered}
\tag{4}
\]

Thus \(\det K_a=1710\) and \(\det G_a=21/4\). Similarity to the positive frequency square justifies computing with \(G_aK_a\). The five inactive components multiply \(\Delta(z)\) by \([(z+3)(z+7)]^5>0\) for positive \(z\), so the strict violation is also one for the full determinant. At zero the full ratio is \(95/98\).

The physical realization has \(p=2,q=1\), with

\[
B_I^-=-\frac{\operatorname{tr}D_I}{3},\qquad
B_I^+=D_I-\frac{\operatorname{tr}D_I}{3}I_2,
\qquad \operatorname{tr}B_I^++B_I^-=0.
\tag{5}
\]

On a two-component column, \(B_I^+Z-ZB_I^-=D_IZ\). The first blocks are \(\operatorname{diag}(0,1)\) and \(-1\), with minimum ordered gap one. The second blocks are \(\operatorname{diag}(-1/3,2/3)\) and \(-1/3\); the remaining active pairs are \((\sigma_x,0)\) and \((\sigma_y,0)\). All full matrices are Hermitian and traceless.

The factored polynomial also verifies probe (8) directly. Its active square-root trace is \(1+\sqrt5+\sqrt{24+2\sqrt{57}}+\sqrt{12+3\sqrt{14}}>27/2\), whereas \(3(\sqrt3+\sqrt7)<53/4\). Adding the five inactive traces gives \(E_{\mathrm B}>8\operatorname{Tr}\sqrt S\). A full spin average gives \(\frac12\operatorname{Tr}|\mathscr D|\le8\operatorname{Tr}\sqrt S\) without a commutation hypothesis. Consequently this determinant example strictly satisfies the original trace comparison.

## Gradient and base obstruction

For fixed \(G\ge I\) and \(Q\ge0\), let \(f(K)=\operatorname{Tr}\sqrt{G^{1/2}KG^{1/2}}-\operatorname{Tr}\sqrt{K+Q}\). For \(K>0\), differentiation gives

\[
\begin{gathered}
2\nabla f(K)=R-(K+Q)^{-1/2},\\
R=G^{1/2}(G^{1/2}KG^{1/2})^{-1/2}G^{1/2}
=K^{-1/2}(K^{1/2}GK^{1/2})^{1/2}K^{-1/2},\\
R\ge K^{-1/2}\ge(K+Q)^{-1/2}.
\end{gathered}
\tag{6}
\]

The two positive expressions for \(R\) both solve \(RKR=G\); conjugating by \(K^{1/2}\) proves uniqueness. The first order inequality follows by taking the square root of \(K^{1/2}GK^{1/2}\ge K\), and the second follows from inverse-square-root monotonicity. The derivative in every positive direction is therefore nonnegative. Integrating on a positive line segment proves the claimed Loewner monotonicity of \(f\).

At \(K=E^2\), similarity of the two frequency squares gives the first trace as \(\operatorname{Tr}\sqrt{EGE}\). Since \(EGE=E^2+EDe^{-2}D^*E\), the base comparison is exactly the horizontal-concatenation norm comparison in the probe. For probe (10), reorder the active coordinates as \((1,4)\oplus(2,3)\). Direct multiplication gives

\[
\begin{gathered}
E_a^2+D_aD_a^*
\cong\begin{pmatrix}17&4\\4&5\end{pmatrix}
\oplus\operatorname{diag}(4,2),\\
E_a^2+E_aD_ae^{-2}D_a^*E_a
\cong\begin{pmatrix}17&8\\8&8\end{pmatrix}
\oplus\operatorname{diag}(4,5/4),\\
R_0=\|[E_a,D_a]\|_1=\sqrt{22+2\sqrt{69}}+2+\sqrt2,\\
L_0=\|[E_a,E_aD_ae^{-1}]\|_1
=\sqrt{25+12\sqrt2}+2+\frac{\sqrt5}{2}.
\end{gathered}
\tag{7}
\]

The first two-dimensional blocks have trace and determinant \((22,69)\) and \((25,72)\), respectively. Applying \(\operatorname{Tr}\sqrt M=\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}\) proves the two radical formulas. The exact rational certificate is

\[
\begin{gathered}
\sqrt2<1.41422,\quad\sqrt5<2.23607,\quad
6.4785^2>25+12(1.41422)
\quad\Longrightarrow\quad L_0<9.596535,\\
\sqrt{69}>8.3066,\quad\sqrt2>1.4142,\quad
6.2139^2<22+2(8.3066)
\quad\Longrightarrow\quad R_0>9.6281.
\end{gathered}
\tag{8}
\]

Every terminating decimal here is an exact rational, and each auxiliary inequality follows by squaring positive numbers. The six inactive components add \(6\operatorname{Tr}e=18\) to both sides. Hence \(f(E^2)=L_0-R_0<0\). Monotonicity still gives \(f(K_0)\ge f(E^2)\), but this negative lower bound supplies no sign for \(f(K_0)\). The actual curl has not been removed from the original question.

## Scope and check

All eleven equations and the complete analytic arguments in the probe pass. The complete preserved probe was also reread after promotion, including its revised links, reproduction commands, and check record; all analytic claims retain their verified content and scope. The numerical table is a record of reported bounded searches, not an independently rerun computation or a theorem. Its stated absence of a negative target gap is consistent with the explicitly unresolved scope. The exact fermion bound and the two failed shortcuts neither prove nor refute the original zero-defect boson–fermion inequality, and establish no live Hamiltonian or complete heat theorem.

This review's full author read is complete: all eleven audit rows, eight numbered verification equations, the unnumbered block display, and every proof and scope paragraph pass. Sequential tags, math delimiters, equation environments, local links, control characters, whitespace, and the final status readback also pass. The independent full read of this review is complete and passes all eleven audit rows, eight numbered verification equations, the unnumbered block display, and every proof and scope paragraph. This review is frozen. Only this new review is owned by the focused reviewer; no status, journal, canonical source, or commit was changed.
