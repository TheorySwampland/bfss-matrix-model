# Nearest Hodge compression

A flat matrix Hodge identity gives a rank-independent compression estimate for the entire certified two-matrix nearest-point family. Its joint centers may have arbitrary radial variation. If \(D\) is normal, \(A=A^*\) has spectral oscillation at most one, and

\[
Z=D+[D,A],\qquad X_1=\operatorname{Re}Z,\quad
X_2=\operatorname{Im}Z,
\]

then \(C=(\operatorname{Re}D,\operatorname{Im}D)\) is globally nearest and every joint-spectral block pinching satisfies

\[
\boxed{
\sum_p\|[P_pX_1P_p,P_pX_2P_p]\|_{\rm HS}^2
\le(17+12\sqrt2)\|[X_1,X_2]\|_{\rm HS}^2.
}
\tag{1}
\]

The constant is approximately \(33.9706\), independent of rank, block size, joint gaps, or the location of the joint centers. This proves a uniform estimate on the stated family; it does not show that an arbitrary nearest commuting tuple belongs to that family with the required oscillation bound.

The same argument also gives this factor for a nine-coordinate family with arbitrary commuting centers: \(X_I=C_I-i\sum_J\mathsf J_{IJ}[C_J,A]\), where \(\mathsf J\) is a fixed real skew-symmetric spatial matrix and \(\operatorname{osc}(A)\|\mathsf J\|_{\rm op}\le1\). That extension is proved below, including its global-nearest certificate.

The [entry](../ENTRY.md) was read in full. The global-nearest certificate is [nearest circle compression, equation (3)](nearest-circle-compression.md#certified-family), whose certificate applies to arbitrary normal \(D\). The new argument replaces the circle-specific curvature identity, without changing that earlier note or its sharper factor-nine result on circles.

## Flat derivation

Write

\[
S_1=\operatorname{Re}D,\qquad
S_2=\operatorname{Im}D,\qquad [S_1,S_2]=0,
\qquad \delta_j(T)=i[S_j,T].
\tag{2}
\]

Use the Hilbert–Schmidt inner product \(\langle U,V\rangle=\operatorname{Tr}(U^*V)\). The maps \(\delta_j\) are commuting skew-adjoint derivations. They preserve the adjoint operation. For \(A=A^*\), define

\[
B_j=\delta_jA,\qquad
H_{ij}=\delta_i\delta_jA=H_{ji},\qquad
\Delta A=H_{11}+H_{22},\qquad
\alpha_j=[A,B_j].
\tag{3}
\]

The matrices \(B_j,H_{ij}\) are Hermitian and \(\alpha_j\) are anti-Hermitian. For any pair \((\alpha_1,\alpha_2)\), the elementary Hodge identity is

\[
\boxed{
\sum_{i,j=1}^2\|\delta_i\alpha_j\|_{\rm HS}^2
=\|\delta_1\alpha_1+\delta_2\alpha_2\|_{\rm HS}^2
+\|\delta_1\alpha_2-\delta_2\alpha_1\|_{\rm HS}^2.
}
\tag{4}
\]

To verify it, expand both squared norms on the right. Skew-adjoint integration by parts and commutation of \(\delta_1,\delta_2\) give

\[
\operatorname{Re}\langle\delta_1\alpha_1,\delta_2\alpha_2\rangle
=\operatorname{Re}\langle\delta_1\alpha_2,\delta_2\alpha_1\rangle,
\]

so the two cross terms cancel. This is an exact finite-dimensional identity.

For the particular one-form in (3), the derivation rule gives

\[
\begin{aligned}
\delta_1\alpha_1+\delta_2\alpha_2&=[A,\Delta A],\\
\delta_1\alpha_2-\delta_2\alpha_1&=2[B_1,B_2],\\
\delta_i\alpha_j&=[B_i,B_j]+[A,H_{ij}].
\end{aligned}
\tag{5}
\]

In the squared sum of the last line, the mixed inner products cancel between \((i,j)\) and \((j,i)\): the first matrix is antisymmetric in those labels and the second is symmetric. Hence

\[
\sum_{i,j}\|\delta_i\alpha_j\|_{\rm HS}^2
=2\|[B_1,B_2]\|_{\rm HS}^2
+\sum_{i,j}\|[A,H_{ij}]\|_{\rm HS}^2.
\]

Combining this with (4)–(5) proves the exact identity

\[
\boxed{
2\|[B_1,B_2]\|_{\rm HS}^2
=\sum_{i,j=1}^2\|[A,H_{ij}]\|_{\rm HS}^2
-\|[A,\Delta A]\|_{\rm HS}^2.
}
\tag{6}
\]

In particular, the final nonnegative subtraction must be retained before taking an upper bound. A direct estimate of two first derivatives would miss this cancellation.

## Oscillation estimate

Let

\[
\eta=\lambda_{\max}(A)-\lambda_{\min}(A).
\tag{7}
\]

Diagonalizing \(A\) gives, for every matrix \(T\),

\[
\|[A,T]\|_{\rm HS}\le\eta\|T\|_{\rm HS}.
\tag{8}
\]

The commuting skew-adjoint derivations also satisfy

\[
\boxed{
\sum_{i,j=1}^2\|H_{ij}\|_{\rm HS}^2
=\|\Delta A\|_{\rm HS}^2.
}
\tag{9}
\]

For example, \(\langle\delta_1^2A,\delta_2^2A\rangle
=\|\delta_1\delta_2A\|_{\rm HS}^2\), by two integrations by parts. Expanding the right side of (9) then proves it. Equivalently, one may check (9) entrywise in a simultaneous spectral basis of \(S_1,S_2\).

Equations (6), (8), and (9) therefore imply

\[
\boxed{
\|[B_1,B_2]\|_{\rm HS}
\le\frac{\eta}{\sqrt2}\|\Delta A\|_{\rm HS}.
}
\tag{10}
\]

All factors in this estimate are independent of matrix dimension.

## Complete curvature

Set \(K=[D,A]=B_2-iB_1\), and put \(L=-\Delta A\). Normality of \(D\) and the Jacobi identity give

\[
[D,K^*]=[K,D^*]=-L.
\tag{11}
\]

The nonlinear curvature is

\[
[K,K^*]=-2i[B_1,B_2].
\]

Thus, for the complete \(Z=D+K\),

\[
\boxed{
F:=[Z,Z^*]=-2L+R,\qquad
R=-2i[B_1,B_2],\qquad
\|R\|_{\rm HS}\le\sqrt2\,\eta\|L\|_{\rm HS}.
}
\tag{12}
\]

This bounds the quadratic curvature together with the linear weighted Laplacian. It makes no assumption about a smallest joint gap or the absolute size of \(D\). In particular, for \(\eta<\sqrt2\),

\[
\boxed{
(2-\sqrt2\,\eta)\|L\|_{\rm HS}
\le\|F\|_{\rm HS}
\le(2+\sqrt2\,\eta)\|L\|_{\rm HS}.
}
\tag{13}
\]

Unlike the circle-specific argument, (6) supplies the needed control when \(|d_a|\) varies among the joint centers.

## Pinching and nearestness

Let \(P_1,\ldots,P_k\) be mutually orthogonal joint spectral projections of \(D\), with sum \(I\), and set

\[
\mathcal E(T)=\sum_pP_pTP_p,\qquad
A'=\mathcal E(A),\qquad Z'=\mathcal E(Z).
\tag{14}
\]

Because \(\mathcal E\) commutes with the two derivations,

\[
Z'=D+[D,A'],\qquad L'=\mathcal E(L).
\tag{15}
\]

Positivity and unitality of the pinching imply
\(\lambda_{\min}(A)I\le A'\le\lambda_{\max}(A)I\),
so its spectral oscillation is no larger than \(\eta\). Hilbert–Schmidt orthogonal projection gives \(\|L'\|_{\rm HS}\le\|L\|_{\rm HS}\). Applying (13) to the primed and unprimed matrices proves

\[
\boxed{
\|[Z',Z'^*]\|_{\rm HS}
\le
\frac{2+\sqrt2\,\eta}{2-\sqrt2\,\eta}
\|[Z,Z^*]\|_{\rm HS},
\qquad \eta<\sqrt2.
}
\tag{16}
\]

This algebraic estimate holds throughout the displayed oscillation range. The existing global-nearest certificate applies when \(\eta\le1\): adding a scalar to \(A\) makes \(\|A\|_{\rm op}\le1/2\), without changing \([D,A]\). If \(\eta<1\) and the joint centers are distinct, that certificate also gives uniqueness of the nearest commuting tuple. Neither uniqueness nor distinctness is needed for (16).

Finally,

\[
[Z,Z^*]=-2i[X_1,X_2],\qquad
[Z',Z'^*]=\bigoplus_p
-2i[P_pX_1P_p,P_pX_2P_p].
\]

Squaring (16), and using \(\eta\le1\), yields

\[
\left(\frac{2+\sqrt2\,\eta}{2-\sqrt2\,\eta}\right)^2
\le
\left(\frac{2+\sqrt2}{2-\sqrt2}\right)^2
=(3+2\sqrt2)^2=17+12\sqrt2,
\]

which proves (1). Scalar trace removal and zero extension to the remaining seven BFSS matrices preserve the result.

## Nine-coordinate family

The Hodge calculation works for any number \(q\) of commuting skew-adjoint derivations. With \(B_i=\delta_iA\), \(H_{ij}=\delta_i\delta_jA\), and \(\Delta=\sum_i\delta_i^2\), the same divergence and exterior-derivative identity gives

\[
\boxed{
2\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2
=\sum_{i,j}\|[A,H_{ij}]\|_{\rm HS}^2
-\|[A,\Delta A]\|_{\rm HS}^2
\le\operatorname{osc}(A)^2\|\Delta A\|_{\rm HS}^2.
}
\tag{17}
\]

Indeed the exterior derivative has components \(2[B_i,B_j]\), its norm sums over \(i<j\), and the antisymmetric–symmetric cross terms still cancel in the sum over all \(i,j\). Commuting integration by parts gives \(\sum_{i,j}\|H_{ij}\|_{\rm HS}^2=\|\Delta A\|_{\rm HS}^2\).

Let \(C_1,\ldots,C_q\) be an arbitrary commuting Hermitian tuple, let \(A=A^*\), and fix a real skew-symmetric \(q\times q\) matrix \(\mathsf J\). Define

\[
\boxed{
E_I=-i\sum_J\mathsf J_{IJ}[C_J,A],
\qquad X_I=C_I+E_I,\qquad
\gamma=\operatorname{osc}(A)\|\mathsf J\|_{\rm op}.
}
\tag{18}
\]

Take \(q=9\) for BFSS. In a common spectral basis of \(C\), put \(r_{ab}=c_a-c_b\in\mathbb R^q\). Then
\(E_{I,ab}=-iA_{ab}(\mathsf J r_{ab})_I\), and \(r_{ab}\cdot\mathsf J r_{ab}=0\).

There is a direct global-nearest certificate for (18). Center \(A\) by a scalar so that \(\|A\|_{\rm op}=\operatorname{osc}(A)/2\), and set

\[
T_{aa}=|c_a|^2,\qquad
T_{ab}=2c_a\cdot E_{ab}\quad(a\ne b).
\]

The matrix \(T\) is Hermitian because \((c_a-c_b)\cdot E_{ab}=0\). For \(u\in\mathbb R^q\), define \(V_u w=(w_a(u-c_a))_a\). Direct multiplication gives

\[
\boxed{
T+|u|^2I-2u\cdot X
=V_u^*(I+2A\otimes i\mathsf J)V_u\ge0
\qquad(\gamma\le1).
}
\tag{19}
\]

The diagonal contribution of \(A\otimes i\mathsf J\) is zero because a real vector has zero quadratic form against a real skew matrix. For a unit vector \(w\), choose \(u_I=\langle w,X_Iw\rangle\) in (19). Summing the resulting inequality over any orthonormal basis bounds its total squared diagonal expectation by \(\operatorname{Tr}T=|C|^2\). The common eigenbasis of \(C\) attains equality. Thus \(C\) is a global nearest commuting tuple whenever \(\gamma\le1\). If \(\gamma<1\) and all joint centers are distinct, positivity in (19) gives uniqueness by the same zero-support argument as in the two-coordinate certificate.

Now split the full curvature into its linear and quadratic parts,

\[
\mathcal L_{IJ}=[C_I,E_J]+[E_I,C_J],
\qquad
\mathcal Q_{IJ}=[E_I,E_J],
\qquad
[X_I,X_J]=\mathcal L_{IJ}+\mathcal Q_{IJ}.
\tag{20}
\]

Let \(\delta_J=i[C_J,\cdot]\) and
\(\delta'_I=\sum_J\mathsf J_{IJ}\delta_J\). These are commuting skew-adjoint derivations and \(E_I=-\delta'_IA\). Equation (17) therefore gives

\[
\|\mathcal Q\|_{\rm pair}
\le\frac{\operatorname{osc}(A)}{\sqrt2}
\left\|\sum_I(\delta'_I)^2A\right\|_{\rm HS},
\]

where the pair norm squares and sums over \(I<J\). The rootwise formulas are

\[
\begin{aligned}
\left\|\sum_I(\delta'_I)^2A\right\|_{\rm HS}^2
&=\sum_{a,b}|\mathsf J r_{ab}|^4|A_{ab}|^2,\\
\|\mathcal L\|_{\rm pair}^2
&=\sum_{a,b}|r_{ab}\wedge\mathsf J r_{ab}|^2|A_{ab}|^2\\
&=\sum_{a,b}|r_{ab}|^2|\mathsf J r_{ab}|^2|A_{ab}|^2.
\end{aligned}
\tag{21}
\]

The last equality uses skew-symmetry of \(\mathsf J\). Thus

\[
\boxed{
\|\mathcal Q\|_{\rm pair}
\le\frac{\gamma}{\sqrt2}\|\mathcal L\|_{\rm pair},
\qquad
\left(1-\frac{\gamma}{\sqrt2}\right)\|\mathcal L\|_{\rm pair}
\le\|[X,X]\|_{\rm pair}
\le\left(1+\frac{\gamma}{\sqrt2}\right)\|\mathcal L\|_{\rm pair}.
}
\tag{22}
\]

For a joint-spectral pinching of \(C\), replace \(A\) by \(A'=\sum_pP_pAP_p\). This preserves the family (18), does not increase \(\operatorname{osc}(A)\), and sends \(\mathcal L\) to its Hilbert–Schmidt pinching componentwise. Applying (22) before and after pinching proves, for \(\gamma<\sqrt2\),

\[
\boxed{
\sum_{p,I<J}\|[P_pX_IP_p,P_pX_JP_p]\|_{\rm HS}^2
\le
\left(\frac{\sqrt2+\gamma}{\sqrt2-\gamma}\right)^2
\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
}
\tag{23}
\]

In the globally certified nearest range \(\gamma\le1\), the factor is again at most \(17+12\sqrt2\). This is uniform for arbitrary nine-dimensional joint center locations, arbitrary spectral blocks, and all ranks. It retains one common Hermitian parameter \(A\) and one fixed spatial skew matrix \(\mathsf J\); those are real restrictions on the residual tuple.

## Remaining class

The Hodge identity and its oscillation estimate are unconditional finite-matrix statements. The compression conclusion is unconditional for tuples of the form \(D+[D,A]\) in the stated oscillation range, and is an actual-nearest result in the certified subrange \(\eta\le1\).

For an arbitrary nearest pair, stationarity supplies perpendicular off-diagonal residuals. The later [certificate counterexample](nearest-certificate-not-necessary.md) proves that global nearestness does not supply a Hermitian carrier with oscillation at most one. The [carrier threshold](nearest-carrier-threshold.md) family also excludes any universal oscillation margin below \(\sqrt2\), even after all diagonal completions. These examples do not themselves violate a two-matrix compression bound.

For general nine-component tuples, the [spin linearization](spin-nearest-linearization.md) and [random spectral compression](random-spectral-compression.md) constructions now disprove rank-uniform comparison for arbitrary globally nearest tuples. The latter needs only three nonzero coordinates and can discard a sublinear number of colors. The single-\(A\), fixed-\(\mathsf J\) restrictions in (18) are therefore substantive: all estimates proved here remain valid on their stated certified families. Spatially concentrated and separated cores are not excluded by the new counterexample.
