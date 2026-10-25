# Nearest compression noncontraction

Block compression along the joint spectral projections of a globally nearest commuting tuple need not decrease the commutator energy. An explicit traceless \(3\times3\) example below has a unique global nearest tuple and increases that energy by the factor \(1024/969\). This excludes a contraction with constant one; it does not exclude a larger universal constant.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This addresses the nearest-point qualification left open in [protected core curvature obstruction](protected-core-curvature-obstruction.md). The global certificate below is analytic and uses no numerical optimizer.

## Global certificate

Choose pairwise distinct points \(c_a=(c_{a1},c_{a2})\in\mathbb R^2\), \(1\le a\le N\), with \(\sum_a c_a=0\). Let \(e\) be a real skew-symmetric \(N\times N\) matrix and set

\[
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
C_I=\operatorname{diag}(c_{1I},\ldots,c_{NI}),
\qquad
(E_{1,ab},E_{2,ab})=e_{ab}R(c_a-c_b)
\quad(a\ne b),
\tag{1}
\]

with \(E_{I,aa}=0\). Since both \(e_{ab}\) and \(c_a-c_b\) change sign on exchanging \(a,b\), each \(E_I\) is real symmetric. Put \(X_I=C_I+E_I\), and set the remaining seven spatial matrices to zero.

The certificate is

\[
\boxed{
\|e\|_{\rm op}\le\frac12
\quad\Longrightarrow\quad
C\text{ is a global Hilbert--Schmidt nearest commuting tuple to }X.
}
\tag{2}
\]

If the norm inequality is strict, \(C\) is the unique nearest commuting tuple.

Define a real symmetric matrix \(K\) by

\[
K_{aa}=|c_a|^2,
\qquad
K_{ab}=2c_a\cdot E_{ab}\quad(a\ne b).
\tag{3}
\]

The off-diagonal definition is symmetric because
\((c_a-c_b)\cdot E_{ab}=0\). For \(u\in\mathbb R^2\), let \(v_a=u-c_a\). Direct multiplication gives

\[
\begin{aligned}
\bigl(K+|u|^2I-2u\cdot X\bigr)_{aa}&=|v_a|^2,\\
\bigl(K+|u|^2I-2u\cdot X\bigr)_{ab}
&=-2e_{ab}\,v_a^{\mathsf T}Rv_b.
\end{aligned}
\tag{4}
\]

Let \(V_u:\mathbb C^N\to\mathbb C^N\otimes\mathbb C^2\) be the block-diagonal map with block \(v_a\) on the \(a\)-th coordinate. Equation (4) is the exact factorization

\[
\boxed{
K+|u|^2I-2u\cdot X
=V_u^*\bigl(I_{2N}-2e\otimes R\bigr)V_u.
}
\tag{5}
\]

The matrix \(e\otimes R\) is real symmetric and has operator norm \(\|e\|_{\rm op}\). Hence (2) makes (5) positive semidefinite for every \(u\).

For any unit vector \(w\in\mathbb C^N\), choose
\(u=(\langle w,X_1w\rangle,\langle w,X_2w\rangle)\). Taking its expectation in (5) gives

\[
\sum_{I=1}^2\langle w,X_Iw\rangle^2\le\langle w,Kw\rangle.
\tag{6}
\]

Summing (6) over an arbitrary complex orthonormal basis \(w_1,\ldots,w_N\) proves

\[
\sum_{j,I}\langle w_j,X_Iw_j\rangle^2
\le\operatorname{Tr}K
=\sum_a|c_a|^2.
\tag{7}
\]

The coordinate basis attains equality. For each chosen basis, the best commuting approximant is the diagonal tuple of those expectations. Thus maximizing the left side of (7) is exactly the global nearest-commuting problem, proving (2). Since the original matrices are traceless, all such diagonal approximants are traceless automatically.

For uniqueness, suppose \(\|e\|_{\rm op}<1/2\) and put
\(\varepsilon=1-2\|e\|_{\rm op}>0\). Equation (5) gives the stronger inequality

\[
\langle w,Kw\rangle-|u|^2
\ge\varepsilon\sum_a|w_a|^2|u-c_a|^2.
\tag{8}
\]

Every maximizing basis in (7) must have zero right side in (8) for each of its vectors. Distinctness of the \(c_a\) then forces each basis vector to be supported on one coordinate. The phases and permutation of such a basis produce exactly the same commuting tuple \(C\), proving uniqueness.

## Explicit example

Take

\[
c_1=(-1,-1/3),\qquad
c_2=(1,-1/3),\qquad
c_3=(0,2/3),
\]

\[
e_{12}=\frac13,\qquad
e_{13}=-\frac14,\qquad
e_{23}=\frac14,
\qquad e_{ba}=-e_{ab}.
\tag{9}
\]

For a real skew-symmetric matrix of size three, its two nonzero singular values are both
\(\sqrt{e_{12}^2+e_{13}^2+e_{23}^2}\). Consequently

\[
\|e\|_{\rm op}^2=\frac19+\frac1{16}+\frac1{16}
=\frac{17}{72}<\frac14.
\tag{10}
\]

The matrices supplied by (1) are

\[
\boxed{
X_1=
\begin{pmatrix}
-1&0&-1/4\\
0&1&1/4\\
-1/4&1/4&0
\end{pmatrix},
\qquad
X_2=
\begin{pmatrix}
-1/3&-2/3&1/4\\
-2/3&-1/3&1/4\\
1/4&1/4&2/3
\end{pmatrix}.
}
\tag{11}
\]

Their diagonal tuple \(C\) is therefore the unique global nearest commuting tuple. In particular,
\(P=\operatorname{diag}(1,1,0)\) is an actual joint spectral projection of that tuple, rather than a projection chosen independently of the nearest-point problem.

Direct multiplication gives

\[
[X_1,X_2]=
\begin{pmatrix}
0&29/24&-1/3\\
-29/24&0&1/3\\
1/3&-1/3&0
\end{pmatrix},
\qquad
[PX_1P,PX_2P]\big|_{\operatorname{ran}P}
=
\begin{pmatrix}
0&4/3\\
-4/3&0
\end{pmatrix}.
\tag{12}
\]

The complementary one-dimensional compression has zero commutator. Therefore

\[
\boxed{
\|[X_1,X_2]\|_{\rm HS}^2=\frac{323}{96},
\qquad
\sum_{B\in\{P,I-P\}}
\|[BX_1B,BX_2B]\|_{\rm HS}^2=\frac{32}{9},
}
\tag{13}
\]

and their ratio is

\[
\boxed{\frac{32/9}{323/96}=\frac{1024}{969}>1.}
\tag{14}
\]

## Scope

The example respects the original matrix dimension, the traceless convention, an actual spectral partition of a unique global nearest commuting tuple, and the nine-matrix setting by zero extension. The strict certificate in (10) makes it unnecessary to resolve any competing local optimizer.

It proves that global nearest-point geometry does not make the intrinsic compressed curvature a contraction of the full curvature. The amplification in (14) is bounded. This note neither constructs a family with an unbounded ratio nor rules out an estimate with a larger universal constant or a dimension-dependent constant.

The certificate (2) also supplies a controlled analytic family for further exploration. A numerical stationary point is not being substituted for global nearestness in that family.
