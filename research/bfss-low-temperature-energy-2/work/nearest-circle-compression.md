# Nearest circle compression

The globally certified nearest-point family has a rank-uniform compression estimate when its two-dimensional joint centers lie on a circle. For every spectral block partition of those centers, the compressed commutator energy is at most nine times the full energy. The bound applies in every matrix dimension and to arbitrary Hermitian parameters in the stated norm ball.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This extends the certificate in [nearest compression noncontraction](nearest-compression-noncontraction.md). It is a positive result for a specified family, not a bound for every nearest commuting tuple.

## Certified family

Let \(D=\operatorname{diag}(d_1,\ldots,d_N)\) be a normal diagonal matrix, with \(d_a=c_{a1}+ic_{a2}\). Let \(A\) be Hermitian and put

\[
Z=D+[D,A],\qquad
X_1=\frac{Z+Z^*}{2},\qquad
X_2=\frac{Z-Z^*}{2i},
\qquad
C_1=\operatorname{Re}D,\quad C_2=\operatorname{Im}D.
\tag{1}
\]

Subtracting the scalar traces of \(X_I,C_I\), when necessary, preserves all the conclusions. The remaining seven BFSS matrix coordinates may be zero.

The spectral oscillation of \(A\) is

\[
\delta=\lambda_{\max}(A)-\lambda_{\min}(A).
\tag{2}
\]

Adding a scalar to \(A\) changes none of (1). Thus \(\delta\le1\) permits centering \(A\) so that \(\|A\|_{\rm op}\le1/2\).

The certificate from the preceding note extends from real skew matrices to this full Hermitian family:

\[
\boxed{
\delta\le1
\quad\Longrightarrow\quad
C\text{ is a global nearest commuting tuple to }X.
}
\tag{3}
\]

For completeness, use \(e=-iA\), so \(e^*=-e\), and
\(R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
The off-diagonal entries in (1) satisfy
\(E_{ab}=e_{ab}R(c_a-c_b)\), interpreted as a two-component complex vector. They obey \(E_{ba}=\overline{E_{ab}}\) and \((c_a-c_b)\cdot E_{ab}=0\). With \(K\) and \(V_u\) defined as in that certificate, the exact factorization is now

\[
K+|u|^2I-2u\cdot X
=V_u^*(I_{2N}+2A\otimes iR)V_u\ge0.
\tag{4}
\]

Here \(iR\) is Hermitian with spectrum \(\{-1,1\}\). Possible diagonal entries of \(A\) introduce no extra scalar term because \(v^{\mathsf T}Rv=0\) for real \(v\). The same expectation and orthonormal-basis sum as in the preceding note proves (3) for all complex bases. If \(\delta<1\) and the \(d_a\) are distinct, the positive-definite version of (4) proves uniqueness.

## Circle identity

Assume that

\[
D=z_0I+rU,\qquad r>0,\qquad U^*U=UU^*=I.
\tag{5}
\]

The scalar shift and the factor \(r\) are harmless for commutator ratios, so first set \(z_0=0\), \(r=1\). Define

\[
A_+=UAU^*,\qquad A_-=U^*AU,\qquad
L=2A-A_+-A_-,
\qquad B=A_+-A_-.
\tag{6}
\]

Both \(B,L\) are Hermitian, and
\(\|B\|_{\rm op}\le\delta\): the two conjugates of \(A\) lie between the same scalar endpoints.

For \(K=[U,A]\), direct multiplication gives

\[
\begin{aligned}
[U+K,(U+K)^*]&=-2L+[K,K^*],\\
KK^*&=(A_+-A)^2,\qquad
K^*K=(A-A_-)^2.
\end{aligned}
\tag{7}
\]

Since \(A_+-A=(B-L)/2\) and \(A-A_-=(B+L)/2\), the complete curvature has the exact Sylvester form

\[
\boxed{
F:=[Z,Z^*]=-2L-\frac12\{B,L\}.
}
\tag{8}
\]

No quadratic curvature term is discarded. In a spectral basis of \(B\), with eigenvalues \(b_i\), this reads
\(F_{ij}=-[2+(b_i+b_j)/2]L_{ij}\).
Consequently, whenever \(\delta<2\),

\[
\boxed{
(2-\delta)\|L\|_{\rm HS}
\le\|F\|_{\rm HS}
\le(2+\delta)\|L\|_{\rm HS}.
}
\tag{9}
\]

This comparison is dimension independent. It uses the Hilbert--Schmidt norm, for which the displayed entrywise spectral calculation is exact.

## Spectral compression

Let \(P_1,\ldots,P_k\) be mutually orthogonal joint spectral projections of \(D\), summing to the identity, and let

\[
\mathcal E(T)=\sum_pP_pTP_p,
\qquad A'=\mathcal E(A),\qquad Z'=\mathcal E(Z).
\tag{10}
\]

Because every \(P_p\) commutes with \(U\),

\[
Z'=U+[U,A'],\qquad
L'=\mathcal E(L),\qquad B'=\mathcal E(B).
\tag{11}
\]

The pinching is unital and positive, so the spectral oscillation of \(A'\) is at most \(\delta\). It is an orthogonal projection in Hilbert--Schmidt norm, so \(\|L'\|_{\rm HS}\le\|L\|_{\rm HS}\). Applying (9) to the compressed tuple and the original tuple proves

\[
\boxed{
\|[Z',Z'^*]\|_{\rm HS}
\le\frac{2+\delta}{2-\delta}
\|[Z,Z^*]\|_{\rm HS},
\qquad \delta<2.
}
\tag{12}
\]

Restoring \(z_0,r\) multiplies both curvature norms by \(r^2\), so (12) remains unchanged.

Finally, \([Z,Z^*]=-2i[X_1,X_2]\), and \(Z'\) is block diagonal. Hence, in the certified nearest-point range \(\delta\le1\),

\[
\boxed{
\begin{aligned}
\sum_p\|[P_pX_1P_p,P_pX_2P_p]\|_{\rm HS}^2
&\le
\left(\frac{2+\delta}{2-\delta}\right)^2
\|[X_1,X_2]\|_{\rm HS}^2\\
&\le9\|[X_1,X_2]\|_{\rm HS}^2.
\end{aligned}
}
\tag{13}
\]

This holds for arbitrary block sizes, including a large protected core and a rank-one complement. No minimum gap between the circle points is required.

## Scope

The noncontractive \(3\times3\) example in the preceding note lies in this circle class, so a constant one is already excluded here. Equation (13) gives a dimension-independent upper bound without optimizing its constant.

The circle hypothesis is used in the exact identity (8). For a general normal diagonal \(D\), its radial variation produces additional terms; they have not been bounded by the same Sylvester argument. Nor has every globally nearest tuple been represented by a parameter \(A\) satisfying \(\delta\le1\). The rank-uniform compression question for the full nearest-point class remains open.
