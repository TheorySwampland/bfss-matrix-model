# Nearest certificate not necessary

A globally nearest two-matrix commuting approximation need not admit a carrier with spectral oscillation at most one. The explicit example below has a unique nearest tuple, but every Hermitian carrier completion has oscillation at least \(10/9\). Thus the positive-matrix certificate in [nearest circle compression](nearest-circle-compression.md) and [nearest Hodge compression](nearest-hodge-compression.md) is sufficient and is not necessary.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. Global nearestness is proved over all complex orthonormal bases. No numerical optimizer or local-to-global inference is used.

## Matrix pair

Set

\[
J_z=\begin{pmatrix}-1&0&0\\0&0&0\\0&0&1\end{pmatrix},
\qquad
J_x=\frac1{\sqrt2}
\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},
\]

\[
X_1=J_z,\qquad X_2=tJ_x,\qquad
C_1=J_z,\qquad C_2=0,
\qquad \frac12<t<\frac1{\sqrt3}.
\tag{1}
\]

Both matrices are Hermitian and traceless. The remaining seven matrix coordinates may be zero. The proof of nearestness rests on the following sharp basis inequality:

\[
\boxed{
\sum_{j=1}^3\langle w_j,J_z w_j\rangle^2
+\frac13\sum_{j=1}^3\langle w_j,J_x w_j\rangle^2
\le2
}
\tag{2}
\]

for every complex orthonormal basis \(w_1,w_2,w_3\).

## Reduction of the basis inequality

Let the basis vectors be the columns of a unitary matrix, with rows \(a,b,c\in\mathbb C^3\). Define the orthonormal rows

\[
u=\frac{a+c}{\sqrt2},\qquad
v=\frac{c-a}{\sqrt2},\qquad w=b.
\tag{3}
\]

Multiplying each basis vector by a phase changes none of its expectations. Choose these phases so that every component of \(u\) is real and nonnegative, and write \(u=r\), \(\sum_jr_j^2=1\). Components where \(u_j=0\) require no particular phase choice. The expectations then are

\[
z_j:=\langle w_j,J_z w_j\rangle
=2r_j\operatorname{Re}v_j,\qquad
x_j:=\langle w_j,J_x w_j\rangle
=2r_j\operatorname{Re}w_j.
\tag{4}
\]

The use of \(w\) for the row in (3) is separate from the indexed basis vectors \(w_j\).

Put \(p_j=r_j^2\), and let \(M\) denote the restriction of the quadratic form \(\operatorname{diag}(p_1,p_2,p_3)\) to the real plane \(r^\perp\). Write its nonnegative eigenvalues as \(\lambda_1\ge\lambda_2\). The real vectors
\(v_{\rm R}=\operatorname{Re}v\), \(w_{\rm R}=\operatorname{Re}w\) lie in this plane. Taking real parts of the completeness relation for the orthonormal triple \(r,v,w\) gives

\[
v_{\rm R}v_{\rm R}^{\mathsf T}
+w_{\rm R}w_{\rm R}^{\mathsf T}
\le I-rr^{\mathsf T}.
\tag{5}
\]

Thus the real matrix with columns \(v_{\rm R},w_{\rm R}\) is a contraction on that plane. For \(0\le\tau\le1\), equations (4)–(5) imply

\[
\begin{aligned}
\frac14\sum_j(z_j^2+\tau x_j^2)
&=\operatorname{Tr}M
\bigl(v_{\rm R}v_{\rm R}^{\mathsf T}
+\tau w_{\rm R}w_{\rm R}^{\mathsf T}\bigr)\\
&\le\tau\operatorname{Tr}M
+(1-\tau)v_{\rm R}^{\mathsf T}Mv_{\rm R}\\
&\le\lambda_1+\tau\lambda_2.
\end{aligned}
\tag{6}
\]

The first inequality writes the matrix in parentheses as
\(\tau(v_{\rm R}v_{\rm R}^{\mathsf T}+w_{\rm R}w_{\rm R}^{\mathsf T})+(1-\tau)v_{\rm R}v_{\rm R}^{\mathsf T}\).
The second uses \(|v_{\rm R}|\le1\). In particular, complex phases cannot exceed this real two-dimensional bound.

Define

\[
\sigma_2=p_1p_2+p_1p_3+p_2p_3,\qquad
\sigma_3=p_1p_2p_3.
\]

The trace and determinant of \(M\) are

\[
\lambda_1+\lambda_2=1-\sum_jp_j^2=2\sigma_2,
\qquad
\lambda_1\lambda_2=3\sigma_3.
\tag{7}
\]

For the determinant, the restriction formula is
\(r^{\mathsf T}\operatorname{adj}(\operatorname{diag}p)r
=\sum_jp_j\prod_{k\ne j}p_k=3\sigma_3\).
It also holds when some \(p_j=0\), either directly or by continuity. Therefore

\[
\lambda_{1,2}=\sigma_2\pm\sqrt{\sigma_2^2-3\sigma_3}.
\tag{8}
\]

## Polynomial bound

The remaining scalar inequality is

\[
\boxed{\lambda_1+\frac13\lambda_2\le\frac12.}
\tag{9}
\]

Since \(0\le\sigma_2\le1/3\), the quantity \(3/4-2\sigma_2\) is positive. Substitution of (8), followed by squaring against that positive quantity, shows that (9) is equivalent to

\[
f(p):=\sigma_2^2-\sigma_2+\sigma_3+\frac3{16}\ge0
\quad\text{on }p_j\ge0,\quad \sum_jp_j=1.
\tag{10}
\]

Here is a complete minimum argument on the closed simplex. On its boundary, \(\sigma_3=0\) and \(0\le\sigma_2\le1/4\), so

\[
f=(\sigma_2-1/4)(\sigma_2-3/4)\ge0.
\tag{11}
\]

This includes the vertices. At an interior constrained minimum, the differences of the Lagrange equations are

\[
(p_j-p_i)(2\sigma_2-1+p_k)=0,
\qquad \{i,j,k\}=\{1,2,3\}.
\tag{12}
\]

If the three \(p_i\) were distinct, all three second factors would vanish, forcing \(p_1=p_2=p_3\), a contradiction. Hence every interior minimum has at least two equal coordinates; the fully equal point is included. After permutation write \(p=(a,a,1-2a)\), \(0<a<1/2\). Direct substitution gives

\[
f=(a-1/2)^2(9a^2-5a+3/4)\ge0.
\tag{13}
\]

The second factor is positive for every real \(a\), since its leading coefficient is positive and its discriminant is \(25-27=-2\). Compactness ensures that a minimum occurs either on the treated boundary or at one of these interior points. This proves (10), and hence (9). Combining (6) at \(\tau=1/3\) with (9) proves the basis inequality (2).

## Unique global nearest tuple

For any fixed orthonormal basis, the best commuting Hermitian approximation is its diagonal expectation tuple. Thus the nearest-commuting problem is equivalent to maximizing

\[
S_t=\sum_jz_j^2+t^2\sum_jx_j^2
\tag{14}
\]

over unitary bases. Equation (2) gives, when \(t^2<1/3\),

\[
S_t
\le2-(1/3-t^2)\sum_jx_j^2
\le2.
\tag{15}
\]

The coordinate basis attains \(2\). If another basis attains \(2\), then (15) forces \(\sum_jx_j^2=0\) and \(\sum_jz_j^2=2=\operatorname{Tr}J_z^2\). Equality between the squared norm of a matrix and that of its diagonal means that every off-diagonal entry vanishes. Hence the basis diagonalizes \(J_z\). Its eigenvalues are distinct, so such a basis differs from the coordinate basis only by phases and permutation, and produces exactly \(C=(J_z,0)\).

Therefore \(C\) is the unique global nearest commuting tuple for the interval in (1). Its squared approximation error is \(2t^2\). This statement already includes all complex bases and the traceless constraint; adding the seven zero coordinates changes neither the optimization nor its uniqueness.

## Every diagonal completion fails the unit bound

Write

\[
D=C_1+iC_2=J_z,\qquad Z=X_1+iX_2.
\]

Every Hermitian solution of \(Z=D+[D,A]\) has the form

\[
A=A_0+\operatorname{diag}(h_1,h_2,h_3),\qquad h_i\in\mathbb R,
\]

\[
\boxed{
A_0=\frac{t}{\sqrt2}
\begin{pmatrix}
0&-i&0\\
i&0&-i\\
0&i&0
\end{pmatrix}.
}
\tag{16}
\]

Indeed, distinctness of the diagonal entries of \(D\) fixes every off-diagonal entry of \(A\), and leaves precisely its real diagonal free. The eigenvalues of \(A_0\) are \(-t,0,t\).

For a Hermitian matrix \(T\), let
\(\operatorname{osc}(T)=\lambda_{\max}(T)-\lambda_{\min}(T)\).
This is convex because it is the sum of the convex functions \(\lambda_{\max}(T)\) and \(\lambda_{\max}(-T)\). Also \(A_0\) is purely imaginary, so

\[
-\overline{A_0+\operatorname{diag}h}
=A_0-\operatorname{diag}h
\]

has the same spectral oscillation as \(A_0+\operatorname{diag}h\). Applying convexity to these two matrices and their midpoint \(A_0\) gives

\[
\boxed{
\operatorname{osc}(A_0+\operatorname{diag}h)
\ge\operatorname{osc}(A_0)=2t.
}
\tag{17}
\]

The lower bound is attained when \(h\) is scalar. This proves the exact minimum over every allowed diagonal completion.

Take \(t=5/9\). Then
\(1/4<25/81<1/3\), so the nearest tuple is unique, whereas

\[
\boxed{
\inf_{h\in\mathbb R^3}
\operatorname{osc}(A_0+\operatorname{diag}h)
=\frac{10}{9}>1.
}
\tag{18}
\]

## Consequence

Global nearestness and the full freedom of Hermitian diagonal completion do not imply the unit oscillation hypothesis used by the positive-matrix certificate. The explicit nearest tuple in (1) supplies a counterexample to that necessity claim.

This does not contradict the Hodge compression inequality for carriers in its stated oscillation range. In particular, the value \(10/9\) in (18) is still below its coercive threshold \(\sqrt2\). The example does not prove that arbitrary nearest tuples satisfy that larger bound, nor does it decide the unrestricted rank-uniform compression question.
