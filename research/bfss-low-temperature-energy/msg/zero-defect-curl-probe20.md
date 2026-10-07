# Zero-defect curl probe

The general fermion comparison extends to a positive noncentral gap. Two tempting bosonic reductions fail on explicit \(2\times2\) matrices: the stronger scalar-inertia determinant comparison, and the trace comparison after discarding the transverse curl. The original zero-defect zero-point inequality remains unresolved. The bounded numerical searches below found no counterexample to that original inequality.

Lacia read the complete [central-gap theorem](../work/central-gap-curl-heat.md), [noncentral commuting theorem](../work/noncentral-commuting-curl-heat.md), and [curvature-defect theorem](../work/ordered-curl-curvature-defect.md). This probe retains their normalizations and changes no existing source.

## Setting

Let \(e=D_1>0\), let \(D_2,\ldots,D_9\) be arbitrary Hermitian matrices on a finite-dimensional complex space, and put

\[
\begin{gathered}
D=(D_2,\ldots,D_9)^{\mathsf T},\quad
S=e^2+\sum_{j=2}^9D_j^2,\quad E=I_8\otimes e,\\
(K_0)_{ij}=\delta_{ij}S-D_jD_i,\qquad
G=I+De^{-2}D^*,\qquad Q=DD^*,\\
\mathscr D=\sum_{I=1}^9\Gamma^I\otimes D_I,\qquad
E_{\mathrm B}=\operatorname{Tr}\sqrt{G^{1/2}K_0G^{1/2}}.
\end{gathered}
\tag{1}
\]

The question is whether \(E_{\mathrm B}\ge\frac12\operatorname{Tr}|\mathscr D|\) always holds. The known comparison with a curvature allowance and the false ordering \(E_{\mathrm B}\ge E_9\) are not used to infer a zero-defect result.

## Noncentral fermion bound

Use the real chiral Clifford matrices \(c_a\) from the central-gap theorem, and set \(A_a=D_{a+1}\) and \(F=\sum_{a=1}^8c_a\otimes A_a\). Then

\[
\mathscr D=\begin{pmatrix}E&F\\F^*&-E\end{pmatrix},
\qquad
X_+=E^2+FF^*,\quad X_-=E^2+F^*F.
\tag{2}
\]

Pinching \(\mathscr D^2\) by \(\Gamma^1\) removes its off-diagonal blocks. Trace concavity of the square root, in the elementary finite-average form proved in the central source, gives

\[
\frac12\operatorname{Tr}|\mathscr D|
\le\frac12\left(\operatorname{Tr}\sqrt{X_+}
+\operatorname{Tr}\sqrt{X_-}\right).
\tag{3}
\]

For each standard basis vector \(e_s\in\mathbb R^8\), let \(U_s\) have column \(a\) equal to \(c_ae_s\), and let \(V_s\) have column \(a\) equal to \(c_a^{\mathsf T}e_s\). Both matrices are orthogonal. The two chiral trace identities have the same signs:

\[
\begin{gathered}
\frac18\operatorname{Tr}(c_a^{\mathsf T}c_i c_j^{\mathsf T}c_b)
=\frac18\operatorname{Tr}(c_a c_i^{\mathsf T}c_j c_b^{\mathsf T})\\
=\delta_{ai}\delta_{jb}-\delta_{aj}\delta_{ib}
+\delta_{ab}\delta_{ij},\\
\frac18\sum_s(U_s^{\mathsf T}\otimes I)X_+(U_s\otimes I)
=\frac18\sum_s(V_s^{\mathsf T}\otimes I)X_-(V_s\otimes I)
=K_0+Q.
\end{gathered}
\tag{4}
\]

Indeed, the averaged \(ab\) entry of either transverse square is
\(\delta_{ab}\sum_iA_i^2+A_aA_b-A_bA_a\), while \(E^2\) is unchanged. Applying the same trace-concavity inequality to the two averages separately proves

\[
\boxed{\qquad
\frac12\operatorname{Tr}|\mathscr D|
\le\operatorname{Tr}\sqrt{K_0+DD^*}.
\qquad}
\tag{5}
\]

The two unaveraged chiral blocks need not have the same spectrum. No commutator with \(e\) has been discarded before pinching.

## Stronger determinant failure

The prospective strengthening
\(\det(z+G^{1/2}K_0G^{1/2})\ge\det(z+S)^8\) fails even for a physical \(p=2,q=1\) background. Take

\[
e=\begin{pmatrix}1&0\\0&2\end{pmatrix},\quad
D_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
D_3=\sigma_x,\quad D_4=\sigma_y,\quad
D_j=0\ (j\ge5),\qquad S=\operatorname{diag}(3,7).
\tag{6}
\]

Denote the active six-dimensional matrices by \(K_a,G_a\). Ordering their basis as
\((a_1,b_2,c_2)\oplus(a_2,b_1,c_1)\) splits both into three-dimensional blocks. Their determinants are respectively \(95,18\) for \(K_a\), and \(3,7/4\) for \(G_a\). Direct determinant expansion gives

\[
\begin{gathered}
\det(z+G_aK_a)
=\frac{(z+1)(z+5)(z^2+24z+57)(2z^2+24z+63)}2,\\
\det(z+G_aK_a)-[(z+3)(z+7)]^3\\
=\frac{24z^5+469z^4+3238z^3+9390z^2+9486z-567}{2},\\
z=\frac1{100}:\quad
\det(z+G_aK_a)-[(z+3)(z+7)]^3
=-\frac{1177994393269}{5000000000}<0.
\end{gathered}
\tag{7}
\]

The five inactive components multiply this difference by the positive factor \([(z+3)(z+7)]^5\). At \(z=0\), the full determinant ratio is \(95/98<1\). Similarity of \(G_aK_a\) to \(G_a^{1/2}K_aG_a^{1/2}\) justifies using their common characteristic polynomial.

This determinant failure does not refute the original trace inequality. In fact the same characteristic polynomial gives

\[
\begin{gathered}
E_{\mathrm B}
=1+\sqrt5+\sqrt{24+2\sqrt{57}}
+\sqrt{12+3\sqrt{14}}+5(\sqrt3+\sqrt7),\\
1+\sqrt5+\sqrt{24+2\sqrt{57}}+\sqrt{12+3\sqrt{14}}
>\frac{27}{2}
>\frac{53}{4}>3(\sqrt3+\sqrt7),\\
E_{\mathrm B}>8\operatorname{Tr}\sqrt S
\ge\frac12\operatorname{Tr}|\mathscr D|.
\end{gathered}
\tag{8}
\]

For the elementary bounds in the second line, the first term equals \(1\) and the last three exceed \(2,6,9/2\), while \(\sqrt3<7/4\) and \(\sqrt7<8/3\). The final fermion bound follows by the full spin average of \(\mathscr D^2\) and trace concavity; it permits arbitrary transverse commutators.

Every matrix in (6) has an actual trace-adjusted block realization:
\(B_I^-=-\operatorname{tr}(D_I)/3\) and
\(B_I^+=D_I-\operatorname{tr}(D_I)I_2/3\).
Then \(\operatorname{tr}B_I^++B_I^-=0\), and the operator on \(2\times1\) columns is exactly \(D_I\). The first blocks are \(\operatorname{diag}(0,1)\) and \(-1\), so their ordered gap is at least one.

## Failure after dropping the curl

A useful general observation is that, for fixed \(G\ge I\) and \(Q\ge0\), the function
\(f(K)=\operatorname{Tr}\sqrt{G^{1/2}KG^{1/2}}-\operatorname{Tr}\sqrt{K+Q}\)
is nondecreasing in the positive Loewner order for \(K>0\). Its gradient is

\[
\begin{gathered}
\nabla f(K)=\tfrac12\left(R-(K+Q)^{-1/2}\right),\\
R=K^{-1/2}(K^{1/2}GK^{1/2})^{1/2}K^{-1/2}
\ge K^{-1/2}\ge(K+Q)^{-1/2}.
\end{gathered}
\tag{9}
\]

The first inequality uses \(K^{1/2}GK^{1/2}\ge K\). Integrating the nonnegative directional derivative proves monotonicity. Thus positivity of \(f(E^2)\) would be sufficient for the weaker bosonic comparison in (5), because \(K_0\ge E^2\). That sufficient base inequality is false.

For an explicit counterexample to the base inequality only, take

\[
e=\operatorname{diag}(1,2),\quad
D_2=\operatorname{diag}(4,0),\quad D_3=\sigma_x,\quad
D_j=0\ (j\ge4).
\tag{10}
\]

Let \(D_a=(D_2,D_3)^{\mathsf T}\) and \(E_a=I_2\otimes e\). The brackets in (11) denote horizontal concatenation. After a permutation, \(E_a^2+D_aD_a^*\) has blocks
\(\left(\begin{smallmatrix}17&4\\4&5\end{smallmatrix}\right)\) and \(\operatorname{diag}(4,2)\).
Replacing \(D_a\) by \(E_aD_ae^{-1}\) changes these blocks to
\(\left(\begin{smallmatrix}17&8\\8&8\end{smallmatrix}\right)\) and \(\operatorname{diag}(4,5/4)\).
For a positive two-dimensional matrix, its square-root trace is
\(\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}\). Hence

\[
\begin{aligned}
\|[E_a,D_a]\|_1
&=\sqrt{22+2\sqrt{69}}+2+\sqrt2
>9.628,\\
\|[E_a,E_aD_ae^{-1}]\|_1
&=\sqrt{25+12\sqrt2}+2+\frac{\sqrt5}{2}
<9.597.
\end{aligned}
\tag{11}
\]

For a rational certificate, \(\sqrt2<1.41422\), \(\sqrt5<2.23607\), and \(6.4785^2>25+12(1.41422)\) bound the second line by \(9.596535\). Conversely, \(\sqrt{69}>8.3066\), \(\sqrt2>1.4142\), and \(6.2139^2<22+2(8.3066)\) bound the first line below by \(9.6281\). Each auxiliary inequality follows by squaring positive terminating decimals.

The six inactive copies add \(18\) to both sides. The negative gap is about \(-0.0316662904\). Thus the transverse curl is essential even to this trace route. A negative value at the lower base \(E^2\) gives no negative conclusion for the actual \(K_0\), which contains the positive transverse curl.

## Bounded numerical check

The [finite matrix script](../work/zero-defect-curl-probe.py) uses Hermitian Clifford matrices and diagonalizes the positive frequency matrix, including all inactive modes. Reduced Clifford representations are multiplied by their sixteen-dimensional spin multiplicity. These numerical checks were exploratory, not proof.

| Check | Sample | Result |
| --- | --- | --- |
| Original target and intermediate trace | 1,500 seeded random backgrounds; \(h=2,3,4\), with 2, 3, 4, or 8 active transverse matrices | No negative gap |
| Weaker bosonic determinant target | 2,500 additional backgrounds at \(z=0,0.1,1,10,100\) | No negative gap |
| Stronger scalar-inertia determinant | Bounded search stopped at sample 236 | Led to exact counterexample (6)–(7) |
| Base trace after dropping the curl | Bounded search stopped at sample 181 | Led to exact counterexample (10)–(11) |
| Original target with separated gap eigenvalues | 720 backgrounds; gap ratios \(4,16,64,256,1024,4096\), transverse amplitudes near the geometric mean; both full and zero-diagonal transverse matrices | No negative gap |

The final hierarchy check used seed 1120719; its [saved result](../work/zero-defect-curl-hierarchy.json) records the smallest relative target gap, approximately \(0.0016613\). The first target search used seed 20261007. None of these passes proves the original inequality, and no larger search is proposed here.

The preserved script reproduces the two original-target checks from the repository root:

    uv run --with numpy python research/bfss-low-temperature-energy/work/zero-defect-curl-probe.py --mode generic
    uv run --with numpy python research/bfss-low-temperature-energy/work/zero-defect-curl-probe.py --mode hierarchy

The defaults retain the stated seeds and sample counts. Both modes were replayed after preservation; the generic minima were unchanged, and the hierarchy result exactly matched the saved JSON. The script writes no file by default; optional output paths enable saving JSON or the best tested background. The other searches in the table informed the exact route counterexamples and are recorded as exploratory observations.

## Scope and check

Equation (5) is a general intermediate fermion bound. Equations (7) and (11) are exact obstructions to two stronger proof routes. They neither prove nor refute the general zero-defect boson–fermion comparison. They supply no live Hamiltonian or complete heat theorem.

The same focused reviewer read the complete eleven-equation record and preserved the actual verification in the [independent review](zero-defect-curl-review20.md). That audit covers the two chiral signs, the complete strong-determinant example, the base trace example and its rational certificate, the monotonicity calculation, and the scope distinction. The author and root reviewer also read every equation and proof and scope paragraph. The preservation changes only links, reproducibility prose, and this review record; all equations and mathematical proofs are unchanged. No status, journal, canonical theorem, or commit was changed by this probe.
