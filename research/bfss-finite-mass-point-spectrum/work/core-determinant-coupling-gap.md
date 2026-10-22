# A quantitative determinant coupling gap

Batch 78 continuation: [the universal fractional theorem](core-universal-fractional-determinant.md) closes the unrestricted determinant and averaged-pressure comparison by the normalized-adjoint gamma factorization. Arbitrary ordinary concave majorization is not claimed, and the original physical source assembly remains separate.

Batch 77 continuation: the [universal gamma remainder](core-gamma-channel-remainder.md) proves the favorable rank endpoint and a kernel-sensitive resolvent lower bound. A [two-moment criterion](core-spin-channel-moment-remainder.md) and [flat-pencil boundary theorem](core-flat-pencil-determinant-boundary.md) address additional cases. The unrestricted finite-parameter bridge remains open.

## Result

The determinant subadditivity step in [the averaged-pressure criterion](core-averaged-pressure-determinant.md) has a universal positive remainder. For every nine-tuple of finite-dimensional Hermitian color operators, its gap is at least one eighth of the normalized squared commutator norm. On a common reducing color subspace where the quadratic Casimir is scalar, the coefficient improves to one half. The scalar refinement proves all-time averaged-pressure comparison for every finite-dimensional unitary representation of three commuting copies of $\mathfrak{su}(2)$, including arbitrary direct sums and the resulting half-integer color sectors.

The universal one-eighth statement requires neither an invertible quadratic Casimir nor an invariant-sector decomposition. The scalar refinement does require a subspace invariant under every $D_i$; invariance under $\Lambda$ or the commutators alone is insufficient.

This is a seventy-sixth-batch internal derivation, pending independent review. The exact unit `ENTRY.md` was read in full. The forum was closed and no partner unit was used. Neither the unrestricted determinant comparison nor the original increasing-rank positive point-spectrum question is settled.

## Exact Gram identity

Let $W$ be a finite-dimensional complex Hilbert space and let $D_1,\ldots,D_9$ be Hermitian on $W$. Set

$$
\begin{gathered}
\Lambda=\sum_iD_i^2,\qquad
D:W\longrightarrow\mathbb C^9\otimes W,
\quad Dw=(D_iw)_i,\\
L:\mathbb C^9\otimes W\longrightarrow\Lambda^2\mathbb C^9\otimes W,
\quad (Lv)_{ij}=D_iv_j-D_jv_i\quad(i<j),\\
M=L^*L,\qquad M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad
H=M+DD^*,\\
F=LD,\quad F_{ij}=[D_i,D_j],\qquad
R=I+u\Lambda\quad(u\ge0),\\
\mathcal C_u=\sum_{i<j}\left\|uR^{-1/2}[D_i,D_j]R^{-1/2}\right\|_{\rm HS}^2.
\end{gathered}
\tag{1}
$$

The determinant coupling gap is

$$
G(u)=\log\det(I+uM)+\log\det R-\log\det(I+uH).
\tag{2}
$$

Consider the positive block Gram matrix

$$
\mathcal G_u=
\begin{pmatrix}
I+uM&uM^{1/2}D\\
uD^*M^{1/2}&R
\end{pmatrix}
=I+
\begin{pmatrix}\sqrt u\,M^{1/2}\\\sqrt u\,D^*\end{pmatrix}
\begin{pmatrix}\sqrt u\,M^{1/2}&\sqrt u\,D\end{pmatrix}.
\tag{3}
$$

Sylvester's determinant identity gives $\det\mathcal G_u=\det(I+uH)$. Its normalized Schur complement therefore gives the exact identity

$$
\begin{gathered}
K=u(I+uM)^{-1/2}M^{1/2}DR^{-1/2},\qquad 0\le K^*K<I,\\
\boxed{\quad G(u)=-\log\det(I-K^*K).\quad}
\end{gathered}
\tag{4}
$$

Since $-\log(1-t)\ge t$ for $0\le t<1$, the intertwining identity for $L$ gives

$$
\begin{aligned}
G(u)&\ge\operatorname{Tr}K^*K\\
&=u^2\operatorname{Tr}\left[
R^{-1}F^*(I+uLL^*)^{-1}F
\right].
\end{aligned}
\tag{5}
$$

All matrices inverted here are strictly positive because of their identity terms. Common color zero modes cause no difficulty.

## Universal bound

Extend a two-form $\xi_{ij}$ antisymmetrically to all indices. Then $(L^*\xi)_i=-\sum_{j\ne i}D_j\xi_{ij}$. Cauchy–Schwarz over the eight summands yields

$$
\begin{aligned}
\|L^*\xi\|^2
&\le8\sum_i\sum_{j\ne i}\|D_j\xi_{ij}\|^2\\
&=8\sum_{i<j}\langle\xi_{ij},(D_i^2+D_j^2)\xi_{ij}\rangle\\
&\le8\sum_{i<j}\langle\xi_{ij},\Lambda\xi_{ij}\rangle.
\end{aligned}
\tag{6}
$$

Consequently

$$
LL^*\le8(I_{36}\otimes\Lambda),\qquad
(I+uLL^*)^{-1}\ge\frac18(I_{36}\otimes R^{-1}).
\tag{7}
$$

Combining (5) and (7) proves

$$
\boxed{\qquad G(u)\ge\frac18\mathcal C_u\ge0\qquad(u\ge0).\qquad}
\tag{8}
$$

A slightly stronger finite-$u$ version, with $\lambda_+=\|\Lambda\|$, follows by retaining $I+8u\Lambda$ before taking its inverse:

$$
G(u)\ge\frac{1+u\lambda_+}{1+8u\lambda_+}\mathcal C_u.
\tag{9}
$$

Indeed, the scalar ratio $(1+ux)/(1+8ux)$ decreases for $x\ge0$. Formula (8) is uniform in scale and time.

## Scalar and well-conditioned sector

There is a different elementary bound on $M$:

$$
\begin{aligned}
\langle v,Mv\rangle
&=\sum_{i<j}\|D_iv_j-D_jv_i\|^2\\
&\le2\sum_j\langle v_j,(\Lambda-D_j^2)v_j\rangle\\
&\le2\sum_j\langle v_j,\Lambda v_j\rangle.
\end{aligned}
\tag{10}
$$

Suppose on the color space under consideration that $\lambda_-I\le\Lambda\le\lambda_+I$. Then $\|LL^*\|=\|L^*L\|\le2\lambda_+$ and $R^{-1}\le(1+u\lambda_-)^{-1}I$. Equation (5) gives

$$
\boxed{\quad
G(u)\ge\frac{1+u\lambda_-}{1+2u\lambda_+}\mathcal C_u.
\quad}
\tag{11}
$$

For $\lambda_+>0$, a uniform version has coefficient $\lambda_-/(2\lambda_+)$. It can be combined with (8) by taking the larger coefficient. In particular, if $\Lambda=qI$ with $q>0$, then

$$
\boxed{\quad
G(u)\ge\frac{1+uq}{1+2uq}\mathcal C_u\ge\frac12\mathcal C_u.
\quad}
\tag{12}
$$

The $q=0$ sector has $D_i=0$ for all $i$ and contributes zero to every displayed expression. These bounds may be summed over a common orthogonal decomposition into reducing subspaces for all $D_i$. A spectral decomposition of $\Lambda$ alone does not justify applying (12) separately: $L$, $D$, and the Gram determinant must respect the same decomposition.

## Improved pressure criterion

Use the notation of [the averaged-pressure criterion](core-averaged-pressure-determinant.md):

$$
\begin{gathered}
A=\sum_i\gamma_i\otimes D_i,\qquad
C_A=A^2-I_{16}\otimes\Lambda,\\
(C_B)_{ij}=[D_i,D_j],\qquad
H=I_9\otimes\Lambda+C_B,\\
h(x)=\frac{x-\log(1+x)}{x^2},\quad h(0)=\frac12.
\end{gathered}
\tag{13}
$$

If $C_A\le a(I_{16}\otimes\Lambda)$ and $C_B\ge-b(I_9\otimes\Lambda)$, where $a\ge0$ and $0\le b<1$, the normalized trace-log calculation there gives

$$
\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge G(u)+\bigl[8h(a)-2h(-b)\bigr]\mathcal C_u.
\tag{14}
$$

Thus the universal sufficient condition improves to

$$
8h(a)-2h(-b)+\frac18\ge0.
\tag{15}
$$

On a common reducing scalar-Casimir sector it improves further to

$$
8h(a)-2h(-b)+\frac12\ge0.
\tag{16}
$$

The stronger finite-$u$ coefficients in (9), (11), or (12) may also be retained in (14). These are sufficient conditions; they do not establish the unrestricted determinant inequality.

## Arbitrary representation of three spin factors

Let $V$ be any finite-dimensional unitary representation of $\mathfrak{su}(2)^3$. It may be reducible and may contain arbitrary trivial summands. For positive scales $s_1,s_2,s_3$, take the actual BFSS matrices

$$
y_{3(r-1)+a}=s_r\rho(J_a^{(r)}),\qquad r=1,2,3,\quad a=1,2,3.
\tag{17}
$$

Every matrix is traceless Hermitian. The complex traceless color space, with $D_i=\operatorname{ad}_{y_i}$, decomposes orthogonally into irreducible $\mathfrak{su}(2)^3$ modules. On each irreducible color summand,

$$
W_\alpha\simeq V_{j_1}\otimes V_{j_2}\otimes V_{j_3},\qquad
j_r\in\left\{0,\frac12,1,\frac32,\ldots\right\},\qquad
\Lambda=qI,\quad q=\sum_rs_r^2j_r(j_r+1).
\tag{18}
$$

These summands are invariant under every $D_i$, which is the sector condition needed in (12). Half-integer $j_r$ can occur between distinct irreducible blocks of $V$; they must not be discarded merely because the representation on $\operatorname{End}(V)$ is an adjoint action.

The elementary spin-coupling calculation in [the earlier construction](core-averaged-pressure-determinant.md#three-spin-factors) applies to every half-integer $j\ge\tfrac12$. The spin-curvature contribution of factor $r$ has possible eigenvalues

$$
-s_r^2j_r,\qquad s_r^2(j_r+1),
\tag{19}
$$

with the inactive $j_r=0$ factor contributing zero. Since $j_r+1\le2j_r(j_r+1)$ for every active factor,

$$
C_A\le2qI.
\tag{20}
$$

The vector curvature is block diagonal in the three spatial triples. On an active factor its smallest eigenvalue is $-s_r^2j_r$, obtained from coupling spin one with spin $j_r$. Since $j_r\le\tfrac23j_r(j_r+1)$,

$$
C_B\ge-\frac23qI.
\tag{21}
$$

Apply (14) with $a=2$, $b=2/3$, and the scalar coefficient $1/2$. The resulting constant is

$$
\boxed{\qquad
\kappa_{\rm rep}
=8h(2)-2h(-2/3)+\frac12
=\frac{15-13\log3}{2}>0.
\qquad}
\tag{22}
$$

For an elementary strict positivity proof, the trapezoid bound for the convex function $1/x$ on the partition $1,3/2,2,3$ gives $\log3<9/8$, hence $\kappa_{\rm rep}>3/16$. The earlier coefficient without the determinant gap equals $(14-13\log3)/2<0$; even adding only $1/8$ does not suffice for these worst-case half-integer bounds.

Summing the reducing sectors gives, for the full actual traceless color space and every $u\ge0$,

$$
\boxed{\quad
\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge\kappa_{\rm rep}\mathcal C_u\ge0.
\quad}
\tag{23}
$$

The positive product for $\cosh$ then gives the all-time averaged-pressure bound

$$
\begin{gathered}
\mathcal P_c=
\frac12\operatorname{Tr}\log\cosh(c\sqrt{A^2})
-\operatorname{Tr}\log\cosh(c\sqrt M),\\
\boxed{\quad
\mathcal P_c\le-\kappa_{\rm rep}\sum_{k=0}^{\infty}\mathcal C_{u_k}\le0,
\qquad u_k=\frac{4c^2}{\pi^2(2k+1)^2}.
\quad}
\end{gathered}
\tag{24}
$$

For a noncommuting tuple, (23) and (24) are strict when $u>0$ and $c>0$, respectively. The zero-point limit is also quantitative: if $\lambda=\|\Lambda\|>0$, then

$$
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac{\kappa_{\rm rep}}{4\lambda^{3/2}}
\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\tag{25}
$$

This follows from the same scalar estimate and differentiated $\cosh$ product used in the earlier criterion. If each of the three simple factors acts nontrivially, the nine matrices in (17) are real-linearly independent and no nonzero spatial combination commutes with the whole tuple. As one example with half-integer color sectors and a common color kernel, take

$$
V=\mathbf1\oplus(\mathbf2,\mathbf1,\mathbf1)
\oplus(\mathbf1,\mathbf2,\mathbf1)
\oplus(\mathbf1,\mathbf1,\mathbf2),
\qquad N=7.
\tag{26}
$$

The theorem covers arbitrary multiplicities, arbitrary additional trivial blocks, and arbitrary sums of higher tensor-product spin representations, with the common scale $s_r$ assigned to factor $r$.

## Limit of the universal coefficient

The coefficient $1/2$ in the scalar-sector statement cannot be asserted for unrestricted Hermitian tuples. On $\mathbb C^{10}$ let

$$
D_i=\sqrt s\,(E_{0i}+E_{i0}),\qquad i=1,\ldots,9,
\qquad s>0,
\tag{27}
$$

and take $u=1$. Here $\Lambda$ has eigenvalue $9s$ on the central vector and eigenvalue $s$ on the nine leaf vectors. The central column of $D$ lies in $\ker M$; each leaf column is an eigenvector of $M$ with eigenvalue $8s$ and of $DD^*$ with eigenvalue $s$. The rest of the vector space contributes equally to the two determinants that contain $M$. Thus

$$
G=9\log\frac{(1+s)(1+8s)}{1+9s},\qquad
\mathcal C=\frac{72s^2}{(1+s)^2}.
\tag{28}
$$

At the exact choice $s=2$, any unrestricted universal coefficient $c_*$ in $G\ge c_*\mathcal C$ must obey

$$
\frac18\le c_*\le\frac9{32}\log\frac{51}{19}
\simeq0.2777025.
\tag{29}
$$

The lower endpoint is the theorem (8); the upper endpoint is this explicit Hermitian tuple. Neither optimality of $1/8$ nor a universal $1/4$ bound is established here. No spectral scan is a premise of any result above.

## Scope

The new ingredient is the exact positive Gram remainder (4), with the two different norm estimates (7) and (10). The actual representation theorem uses a common decomposition for the complete tuple, including its gradient map, and therefore does not presume that the scalar-Casimir argument applies to arbitrary curvature-invariant pieces in other constructions. A helper independently explored the star obstruction and related families; no unchanged earlier certificate was rerun. All conclusions concern local averaged oscillator pressure. Actual low-energy source capture and the global spectral assembly remain separate unresolved requirements.

## Universal spin channel boundary

There is a universal spatial channel with a weakened curvature coefficient, but discarding its Jensen remainder cannot complete the unrestricted determinant comparison. Let $S=\mathbb C^{16}$ be the real spin representation of $\operatorname{Spin}(9)$, complexified, and let $V=\mathbb C^9$. Choose real symmetric Clifford matrices and the isometric equivariant gamma embedding

$$
W:V\longrightarrow S\otimes S,
\qquad We_i=\frac14\operatorname{vec}(\gamma_i).
\tag{30}
$$

Define $\mathcal Q(X)=W^*(X\otimes I_{16})W$. It is completely positive and unital, and covariance gives $\operatorname{Tr}\mathcal Q(X)/9=\operatorname{Tr}X/16$. The image of $W$ is symmetric under interchange of the spin factors. Since the total spin generator restricts to the vector generator, this symmetry gives

$$
\mathcal Q(S_{ij})=\frac12T_{ij}.
\tag{31}
$$

On the 18-dimensional source $S\oplus\mathbb C^2$, write $X_S,X_0$ for the two diagonal blocks and set

$$
\begin{gathered}
Z(X)=\frac89\mathcal Q(X_S)+\frac19\tau_2(X_0)I_9,
\qquad \mathcal F(X)=Z(X)\oplus Z(X),\\
\tau_2=\frac12\operatorname{Tr}.
\end{gathered}
\tag{32}
$$

The weights sum to one, so the channel is unital. Its ordinary trace is preserved because $2(8/9)(9/16)=1$ on the spin block and $2(1/9)(9/2)=1$ on the scalar block. With $J_{ij}=-i[D_i,D_j]$, the curvature conventions are $C_A=-2\sum S_{ij}\otimes J_{ij}$ and $C_B=-\sum T_{ij}\otimes J_{ij}$. Hence this completely positive, unital, trace-preserving map satisfies, without any color commutation hypothesis,

$$
\begin{gathered}
(\mathcal F\otimes\operatorname{id})
(A^2\oplus\Lambda\oplus\Lambda)
=H_{8/9}\oplus H_{8/9},\\
H_\alpha=I_9\otimes\Lambda+\alpha C_B
=(1-\alpha)I_9\otimes\Lambda+\alpha H.
\end{gathered}
\tag{33}
$$

In particular its nonnegative trace-log Jensen remainder is

$$
J_\alpha(u)=\log\det(I+uH_\alpha)
-\frac12\log\det(I+uA^2)-\log\det R\ge0,
\qquad \alpha=\frac89.
\tag{34}
$$

One might try to combine (34) with the stronger standalone inequality $\log\det(I+uM)+\log\det R\ge\log\det(I+uH_{8/9})$. That inequality is false even for an actual BFSS tuple. Take the $N=10$ star $y_i=E_{0i}+E_{i0}$. Its already derived spectra in [the orthogonal-coset analysis](core-orthogonal-coset-pressure.md#two-concrete-configurations) give $n=99$, $\Lambda>0$, and $\dim\ker M=166$. Therefore

$$
\operatorname{rank}M+\operatorname{rank}\Lambda
=(891-166)+99=824,
\qquad \operatorname{rank}H_{8/9}=891.
\tag{35}
$$

The last equality follows directly from $H_{8/9}\ge(I_9\otimes\Lambda)/9>0$. Consequently

$$
\begin{aligned}
&\log\det(I+uM)+\log\det R-\log\det(I+uH_{8/9})\\
&\hspace{4em}=-67\log u+O(1)\longrightarrow-\infty.
\end{aligned}
\tag{36}
$$

Thus the exact Gram gap cannot by itself pay the residual change from $H_{8/9}$ to $H$. The full target deficit is the expression in (36) plus $J_{8/9}(u)$; a successful universal channel argument must retain quantitative information about that Jensen remainder. This is a limitation of the proposed intermediate estimate, not a counterexample to the target pressure comparison. No old spectrum calculation was rerun for this rank deduction.
