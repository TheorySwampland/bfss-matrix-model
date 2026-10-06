# Quartic spectral response and Schatten bound

The complete matrix response admits the sharp, rank-uniform pointwise chain
\[
\boxed{\qquad
\operatorname{Tr}K_0^2\le\operatorname{Tr}K^2
\le288N B_5\le9216N^2 A_8,
\qquad A_8=\sum_{I=1}^9\operatorname{Tr}X_I^8.
\qquad}
\tag{1}
\]
Here \(K\) is the matrix-valued dilation response from the [corner variance derivation](quartic-corner-variance-derivation18.md), \(K_0\) its traceless part, and \(B_5\ge0\) the quartic-potential variation under the equivariant field \(X_I\mapsto P_0(X_I^5)\). Thus either actual original-Gibbs input \(\langle B_5\rangle=O(N^3)\) or the stronger sufficient input \(\langle A_8\rangle=O(N^2)\) would imply the desired \(O_k(N^2)\) corner variance. Neither input is established by the previous single-trace work. The pointwise constants in (1) cannot be decreased, even for the traceless response if they are to hold uniformly in rank.

Lacia read the full [entry](../ENTRY.md), [problem](../input/problem.md), [new response task](quartic-response-task18.md), [physical separated pin](../work/physical-separated-pin.md), its [review](../work/physical-separated-pin-review.md), and all three prior [single-trace task](single-trace-moment-task18.md), [response](single-trace-moment-response18.md), and [review](single-trace-moment-review18.md) files. This note is a new algebraic reduction and audit of their scope. It does not promote a conditional estimate to an actual Gibbs theorem.

## Definition

For traceless Hermitian \(N\times N\) matrices, put
\[
\begin{gathered}
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad F_I=\nabla_IV=N\sum_J[X_J,[X_J,X_I]],\\
K=\frac12\sum_I\{X_I,F_I\},\qquad
K_0=K-\frac{4V}{N}1,
\qquad
\operatorname{Tr}K=4V,\\
B_5=\delta_{(P_0X_I^5)_I}V
=N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
\bigl([X_I,X_J]^*[X_I^5,X_J]\bigr).
\end{gathered}
\tag{2}
\]
The force notation here is bosonic; the scalar Yukawa term will be denoted separately below. The projection \(P_0Y=Y-\operatorname{Tr}(Y)1/N\) drops out of every commutator. Differentiating the ordered-pair potential gives exactly the coefficient \(N\) in \(B_5\).

For real \(x,y\), define the continuous divided difference
\[
q_4(x,y)=x^4+x^3y+x^2y^2+xy^3+y^4.
\]
It obeys the exact identity
\[
q_4(x,y)
=\frac{x^4+y^4}{2}
+\frac{(x+y)^2(x^2+y^2)}2
\ge\frac{x^4+y^4}{2}.
\tag{3}
\]
Diagonalizing \(X_I\) identifies its ordered summand in \(B_5/N\) as \(\sum_{a,b}|[X_I,X_J]_{ab}|^2q_4(x_a,x_b)\). This proves positivity and retains the favorable fourth-power spectral weight.

## Pair response

Fix one unordered pair and write \(X=X_I\), \(Y=X_J\), and \(C=[X,Y]\). Its contribution to \(K\) is exactly
\[
K_{X,Y}=N\bigl(-C^2+XCY-YCX\bigr).
\tag{4}
\]
For example, this follows by inserting the pair forces \(N[Y,[Y,X]]\) and \(N[X,[X,Y]]\) in \(\{X,F_X\}/2+\{Y,F_Y\}/2\). Expanding (4) gives the same quartic word expansion as that anticommutator expression. This pair matrix is Hermitian.

Define nonnegative numbers
\[
T_X=\operatorname{Tr}(C^*CX^4),\qquad
T_Y=\operatorname{Tr}(C^*CY^4).
\tag{5}
\]
Since \(C^*=-C\), the two ways of placing \(C\) on either side of \(X^2\) have equal Hilbert–Schmidt norm, and their squared norm is \(T_X\); likewise for \(Y\). Consequently Hilbert–Schmidt Cauchy–Schwarz gives
\[
\|XCY\|_{\rm HS}^2
=\langle X^2C,CY^2\rangle_{\rm HS}
\le\sqrt{T_XT_Y}\le\frac{T_X+T_Y}{2},
\qquad
\|YCX\|_{\rm HS}=\|XCY\|_{\rm HS}.
\tag{6}
\]
The inner product in (6) is nonnegative real because it equals the displayed squared norm.

The remaining term is controlled without assuming that \(X\) and \(Y\) commute. Put \(D=iC\) and \(S=X^2+Y^2\). Positivity of \((X\pm iY)^*(X\pm iY)\) gives
\[
-S\le D\le S.
\tag{7}
\]
In a basis diagonalizing \(D\), write its eigenvalues as \(d_a\). Then \(|d_a|\le S_{aa}\) and \((S^2)_{aa}\ge S_{aa}^2\), hence
\[
\operatorname{Tr}D^4
\le\operatorname{Tr}(D^2S^2)
\le2\operatorname{Tr}\bigl(D^2(X^4+Y^4)\bigr)
=2(T_X+T_Y).
\tag{8}
\]
The middle step is the genuine operator inequality \(S^2\le2(X^4+Y^4)\), obtained from \((X^2-Y^2)^2\ge0\), paired with the positive matrix \(D^2\). It does not square (7). Thus \(\|C^2\|_{\rm HS}^2\le2(T_X+T_Y)\). The triangle inequality applied to (4) and (6)–(8) yields
\[
\|K_{X,Y}\|_{\rm HS}^2
\le8N^2(T_X+T_Y).
\tag{9}
\]

Let \(B_{5;X,Y}\) be the sum of the two ordered terms for this pair, including their coefficient \(N\). By (3), the term with \(X^5\) is at least \(NT_X\): the two weights \(x_a^4\) and \(x_b^4\) contribute equally because \(|C_{ab}|=|C_{ba}|\). The term with \(Y^5\) is similarly at least \(NT_Y\). Therefore
\[
B_{5;X,Y}\ge N(T_X+T_Y),
\qquad
\|K_{X,Y}\|_{\rm HS}^2\le8N B_{5;X,Y}.
\tag{10}
\]
There are \(\binom92=36\) unordered pairs. Hilbert-space Cauchy–Schwarz in their sum proves
\[
\operatorname{Tr}K^2
\le36\sum_{I<J}\|K_{X_I,X_J}\|_{\rm HS}^2
\le288N B_5.
\tag{11}
\]

## Schatten estimate

Put \(a_I=\operatorname{Tr}X_I^8\). The ordered trace in \(B_5/N\) expands into four words, each containing six occurrences of \(X_I\) and two of \(X_J\). Schatten Hölder with eight equal exponents gives
\[
\left|\operatorname{Tr}W(X_I,X_J)\right|
\le a_I^{3/4}a_J^{1/4}
\tag{12}
\]
for every such word, irrespective of its order. Terms with \(I=J\) vanish before this bound. Weighted Young and summation over the other eight flavors then give
\[
\begin{aligned}
B_5
&\le4N\sum_{I\ne J}a_I^{3/4}a_J^{1/4}\\
&\le4N\sum_{I\ne J}\left(\frac34a_I+\frac14a_J\right)
=32N A_8.
\end{aligned}
\tag{13}
\]
Combining (11) and (13) gives \(\operatorname{Tr}K^2\le9216N^2A_8\).

There is also a direct Schatten check of this constant. The exact response word expansion is
\[
K=N\sum_{I,J}
\left(X_I^2X_J^2+X_IX_J^2X_I-2X_IX_JX_IX_J\right).
\tag{14}
\]
For \(b_I=\|X_I\|_8^2=a_I^{1/4}\), each word has Schatten-2 norm at most \(b_Ib_J\). The \(I=J\) summands again cancel exactly. Hence
\[
\begin{aligned}
\|K\|_{\rm HS}
&\le4N\sum_{I\ne J}b_Ib_J
\le32N\sum_Ib_I^2\\
&\le96N\sqrt{A_8},
\end{aligned}
\tag{15}
\]
which reproduces 9216 on squaring. Finally, the scalar subtraction is exact:
\[
\operatorname{Tr}K_0^2
=\operatorname{Tr}K^2-\frac{16V^2}{N}.
\tag{16}
\]
It therefore requires no additional scalar allowance and cannot worsen the bound.

For \(s\ge2\) flavors, the same proof gives constants \(4s(s-1)\), \(4(s-1)\), and \(16s(s-1)^2\), respectively, in (11), (13), and the final Schatten bound. The coefficient \(N/4\) and the ordered-pair convention remain unchanged.

## Optimal constant

Take nine \(16\times16\) traceless Hermitian Clifford generators \(\Gamma_I\) with \(\{\Gamma_I,\Gamma_J\}=2\delta_{IJ}\). Such a family is obtained from the usual four-fold Pauli tensor construction. Set \(X_I=a\Gamma_I\) at \(N=16\), with real nonzero \(a\). Every pair contribution in (4) is \(8Na^4 1\), and every inequality (6), (8), (9), (11), and (13) is an equality. In particular,
\[
K=288Na^4 1,\qquad
B_5=288N^2a^8,\qquad
A_8=9Na^8.
\tag{17}
\]
This proves optimality of the uncentered constants 288, 32, and 9216.

For the centered response, embed this same family into a fixed 16-dimensional block of arbitrary \(N\ge16\), setting it to zero on the orthogonal complement. If \(P_{16}\) is that block projector, then
\[
\begin{gathered}
K=288Na^4P_{16},\qquad
\operatorname{Tr}K_0^2
=\left(1-\frac{16}{N}\right)\operatorname{Tr}K^2,\\
\frac{\operatorname{Tr}K_0^2}{N B_5}
=288\left(1-\frac{16}{N}\right),
\qquad
\frac{\operatorname{Tr}K_0^2}{N^2 A_8}
=9216\left(1-\frac{16}{N}\right).
\end{gathered}
\tag{18}
\]
Letting \(N\to\infty\) proves that no smaller rank-uniform constants work for the centered response either. These are algebraic sharpness configurations, not Gibbs-state examples.

## Prior thermal status

The existing [physical separated pin](../work/physical-separated-pin.md), equation (13), leaves \(\langle\operatorname{Tr}(\sum_I X_I^2)^2\rangle=O(N)\) conditional. The [single-trace response](single-trace-moment-response18.md) proves the favorable cubic variation, its fermionic-current bound, and the regularized actual-Gibbs identity, but explicitly leaves the required kinetic stress or stress-minus-force excess bound open. Its independent review certifies this reduction; it does not provide the missing power gain. Thus there is no proved single-trace closure in these sources that can be substituted into (1).

The previously established original-Gibbs mixed hierarchy gives
\[
\langle R^{2p}V^q\rangle=O(N^{p+2q}),
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{19}
\]
The elementary divided-difference bound \(|q_4(x,y)|\le5\max(|x|,|y|)^4\) yields
\[
0\le B_5\le20R^4V,
\qquad
\langle B_5\rangle=O(N^4).
\tag{20}
\]
Also \(A_8\le R^8\) gives only \(\langle A_8\rangle=O(N^4)\). Inserting (20) into (11) reproduces the already proved \(O(N^5)\) response bound. It does not improve its rank power. The bridge identifies the exact new sufficient gain:
\[
\boxed{\quad
\langle B_5\rangle=O(N^3)
\quad\Longrightarrow\quad
\langle\operatorname{Tr}K_0^2\rangle=O(N^4)
\quad\Longrightarrow\quad
\langle\mathcal V_V\rangle=O_k(N^2).
\quad}
\tag{21}
\]
The second implication uses the proved \(\langle R^8\rangle=O(N^4)\) remainder estimate. Alternatively \(\langle A_8\rangle=O(N^2)\) implies the first premise by (13). These implications retain the actual original Gibbs law and do not identify an arbitrary invariant law with it.

The previously sought first-moment estimate \(\langle A_4\rangle=O(N)\), even if proved by itself, would not automatically supply \(\langle A_8\rangle=O(N^2)\). For example, a nonthermal invariant configuration law supported with probability \(1/N\) on the conjugacy orbit of \(X_1=\sqrt N\operatorname{diag}(1,-1,0,\ldots)\), and otherwise at zero, has \(\langle A_4\rangle=2N\), all radial upper scales in (19) with \(q=0\), but \(\langle A_8\rangle=2N^3\). This only checks the logical nonimplication between the moment statements.

## Polynomial virial interface

The bridge uses a lower-order equivariant field than direct control of \(A_8\). Let \(f_{5,I}=P_0(X_I^5)\), and on the physical compact core define
\[
\mathscr K_5=\frac1N\sum_{I,a,b}
p_I^a(Df_{5,X_I})_{ab}p_I^b\ge0,
\qquad A_6=\sum_I\operatorname{Tr}X_I^6.
\tag{22}
\]
Its positivity is the monotonicity of the divided differences of \(x^5\). Traceless completeness gives the exact scalar correction
\[
\begin{aligned}
\operatorname{div}f_5
&=\sum_I\left[
\left(2N-\frac5N\right)\operatorname{Tr}X_I^4
+(\operatorname{Tr}X_I^2)^2\right],\\
\mathscr C_5:=\frac1{4N}\Delta\operatorname{div}f_5
&=\left(5N-\frac{15}{N}+\frac{15}{N^3}\right)R^2\ge0.
\end{aligned}
\tag{23}
\]
Let \(\mathscr F_5\) be the full Yukawa variation under \(f_5\). The already checked exact one-direction fermion-current norm and scalar Hölder give
\[
\begin{aligned}
\|\mathscr F_5\|
&\le8(9/7)^{1/6}N^{7/6}A_6^{5/6}\\
&\le\varepsilon Nm^2A_6
+\frac{12800000}{567\varepsilon^5m^{10}}N^2.
\end{aligned}
\tag{24}
\]
For the first line use \(\sum_{a=1}^N|2a-N-1|^6\le N^7/7\), the midpoint inequality for the convex sixth power, followed by Hölder over the nine flavors. The second line maximizes a scalar function of \(A_6\); it preserves the full sixteen-Majorana normalization.

With \(A_{f_5}=(f_5\cdot p+p\cdot f_5)/2\), the exact compact-core identity is
\[
i[H,A_{f_5}]
=\mathscr K_5-\mathscr C_5-B_5-Nm^2A_6-\mathscr F_5.
\tag{25}
\]
The separate [physical Ward proof](quartic-spectral-response18-ward.md), equations (18)–(24), establishes the regularized passage to the actual original singlet Gibbs state. Lacia independently checked its complete flow, common form domain, first variation, quantum-correction dominator, and monotone kinetic limit. Thus (25) yields the genuine thermal inequality
\[
\langle B_5\rangle+(1-\varepsilon)Nm^2\langle A_6\rangle
\le\langle\mathscr K_5\rangle
+\frac{12800000}{567\varepsilon^5m^{10}}N^2.
\tag{26}
\]
Here the nonnegative correction \(\mathscr C_5\) was discarded. Thus an actual \(\langle\mathscr K_5\rangle=O(N^3)\) bound is sufficient for (21). The newly justified fifth-power Ward identity supplies (26), but does not establish this additional stress estimate. No unbounded commutator is cyclically traced: the passage uses an entropy-preserving physical unitary flow and the Gibbs variational principle.

## Independent check

An independent reviewer separately derived the Schatten constant 9216, the pair decomposition, the positive-matrix argument (7)–(8), the coefficient 288, and the fixed-block Clifford sharpness for the traceless response. A further independent review checked all twenty-six equations, including the fifth-power correction and current coefficient. The algebraic chain is **PASS**.

The separate Ward proof's analytic passage also passes independent inspection. At each fixed cutoff its matrix field has bounded derivatives, so the complete equivariant flow and its Jacobian half-density preserve the physical kinetic form domain. The bounds on quartic, mass, and Yukawa variations give a common full form domain and dominate the Gibbs energy derivative. For its quantum correction, the stated eigenvalue Hessian row bound is exactly \(c_0(N-1/N)\); the eigenvalue-exchange segment proves the quotient bound in the radial Laplacian, giving \(c_0(N^2-1)^2/N\). The uniform scalar third-derivative estimate supplies an integrable cutoff-independent dominator. Local convergence of those derivatives also handles eigenvalue collisions. Finally the Jacobian, mass, and positive quartic terms increase with the cutoff; the remaining terms converge under domination. The finite-cutoff identity therefore bounds the kinetic expectations before taking their monotone limit. No weighted kinetic estimate is assumed to justify itself, and every flow preserves singlet support.

Consequently (26) is an actual Gibbs inequality. Its additional stress premise, and the equivalent or sufficient response improvements discussed above, remain unproved. No new potential-pin transport or actual Gibbs rank-power gain follows without that further estimate.
