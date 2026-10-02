# Tree normal frame obstruction

The imaginary-coordinate Kato frame from [Normal screen frame](normal-screen-frame.md) has an explicit endpoint failure on an infinite regular-tree model. Its Hilbert–Schmidt gap is fixed and positive, all coefficient operators have norm at most one, and the adaptive left covariance is scalar. Nevertheless, finite-rank input tuples with uniformly bounded matrix column norm produce frame outputs whose matrix column norm grows at least as the square root of their support radius.

This is a counterexample in a bounded-operator, infinite-dimensional model. It does not by itself furnish finite matrices with a uniform full rectangular gap, and it is not a thermal counterexample to the [BFSS problem](../input/problem.md). The complete [entry](../ENTRY.md) and problem were read. The proof below derives the frame, tree gap, Green function, and heat estimate directly.

All twenty-one equations pass the [independent review](tree-normal-frame-review.md). The separate [finite expander approximation](expander-free-approximation.md), with its [full review and combined corollary](expander-free-review.md#combined-endpoint-consequence), supplies the additional finite-dimensional realization.

## Closed frame formula

First let \(W\) be a Hilbert space and suppose \(L=(L_\perp,0):W\to W^{\oplus8}\oplus W\) is bounded, with
\[
G=L_\perp^*L_\perp\ge cI,\qquad
S=G^{1/2},\qquad
R=L_\perp S^{-1},\qquad
Q=I-RR^*.
\tag{1}
\]
Thus \(R\) is an isometry and \(W^{\oplus8}=\ker R^*\oplus\operatorname{Ran}R\). On the second summand together with the ninth coordinate, use the unitary identification \((x,z)\mapsto(Rx,z)\). The imaginary-coordinate path \(N_t=L+itJ_9\) has range projection
\[
P_t=
\begin{pmatrix}
S^2(G+t^2)^{-1}&-itS(G+t^2)^{-1}\\
itS(G+t^2)^{-1}&t^2(G+t^2)^{-1}
\end{pmatrix}.
\tag{2}
\]
It vanishes on \(\ker R^*\). Define the mutually commuting functions
\[
c_t=S(G+t^2)^{-1/2},\qquad
s_t=t(G+t^2)^{-1/2},\qquad
M_t=
\begin{pmatrix}
c_t&is_t\\
is_t&c_t
\end{pmatrix}.
\tag{3}
\]
Writing \(\theta_t=\arctan(tS^{-1})\) gives \(M_t=\exp(i\theta_t\sigma_x)\). Direct differentiation of (2) gives
\(\dot M_tM_t^*=[\dot P_t,P_t]\), and \(M_0=I\). Consequently the exact Kato propagator is the identity on \(\ker R^*\) and \(M_t\) on this two-coordinate summand. Since \(S\) is bounded,
\[
M_\infty=
\begin{pmatrix}0&iI\\iI&0\end{pmatrix}.
\]
The frame convention of the source is \(V=T_\infty^*J_8\). Therefore, with the same sign as that source,
\[
\boxed{\quad
VY=\bigl(QY,-iR^*Y\bigr)
=\bigl((I-L_\perp G^{-1}L_\perp^*)Y,\,
-iG^{-1/2}L_\perp^*Y\bigr).
\quad}
\tag{4}
\]
This identity holds on finite-dimensional Hilbert spaces and on the bounded, gapped infinite-dimensional model below. It identifies an endpoint obstruction for the actual Kato frame, rather than for an arbitrary isometry onto the normal space.

## Tree model

Let \(\mathbb F_3\) be the free group on \(g_1,g_2,g_3\), let \(\mathcal H=\ell^2(\mathbb F_3)\), and let \(U_j e_x=e_{g_jx}\) be the left regular unitaries. On \(W=S_2(\mathcal H)\), define six Hermitian coefficient operators, with the last three set to zero:
\[
A_{2j-1}=B_{2j-1}=\frac{U_j+U_j^*}{2},
\qquad
A_{2j}=B_{2j}=\frac{U_j-U_j^*}{2i},
\qquad 1\le j\le3,
\]
\[
A_7=A_8=A_9=B_7=B_8=B_9=0.
\tag{5}
\]
All six nonzero coefficient norms are at most one, and
\[
\sum_{I=1}^9A_I^2=\sum_{I=1}^9B_I^2=3I_{\mathcal H}.
\tag{6}
\]
Set \(L_IX=A_IX-XB_I=[A_I,X]\). The paired real and imaginary parts give
\[
GX=\sum_IL_I^2X
=\sum_{j=1}^3\bigl(2X-U_jXU_j^*-U_j^*XU_j\bigr).
\tag{7}
\]
To see the Hilbert-space gap, the matrix units split orthogonally into invariant subspaces
\[
W=\bigoplus_{z\in\mathbb F_3}
\overline{\operatorname{span}}\{\,|x\rangle\langle xz|:x\in\mathbb F_3\,\}.
\tag{8}
\]
On each subspace, conjugation by \(U_j\) is left translation in \(x\). Thus \(G\) is a direct sum of copies of \(\Delta=6I-\mathsf A\), where \(\mathsf A\) is adjacency on the six-regular tree.

Here is an elementary gap calculation. Orient the tree toward any fixed end, so every vertex has one parent and five children. The operator \(Tf(x)=f(\operatorname{parent}(x))\) has norm \(\sqrt5\), since every vertex has five preimages. Moreover \(\mathsf A=T+T^*\), giving \(\|\mathsf A\|\le2\sqrt5\). This bound is sharp: for \(f_K(x)=5^{-|x|/2}\mathbf1_{\{|x|\le K\}}\),
\[
\|f_K\|_2^2=1+\frac65K,\qquad
\langle f_K,\mathsf A f_K\rangle=\frac{12K}{\sqrt5}.
\]
The Rayleigh quotient tends to \(2\sqrt5\). In particular,
\[
\boxed{\quad G\ge c_0 I_W,\qquad c_0=6-2\sqrt5>0.\quad}
\tag{9}
\]
The identity operator on \(\mathcal H\) is not Hilbert–Schmidt, so it is not a missing zero mode in (8)–(9).

## Finite-rank input

For an integer radius \(R\ge1\), define real diagonal operators \(D_j\) by
\[
D_je_x=a_j(x)e_x,\qquad
a_j(x)=\bigl(|x|-|g_jx|\bigr)
\mathbf1_{\{\max(|x|,|g_jx|)\le R\}}.
\tag{10}
\]
Multiplication by a generator changes reduced-word length by exactly one. Hence each \(D_j\) has finite rank and norm at most one. Put
\[
Y_{2j-1}=\frac{D_jU_j^*-U_jD_j}{2},
\qquad
Y_{2j}=\frac{i(D_jU_j^*+U_jD_j)}2,
\qquad
Y_7=Y_8=0.
\tag{11}
\]
These are finite-rank, anti-Hermitian operators, which are admissible vectors in the complex space \(W^{\oplus8}\). A direct expansion gives, for each \(j\),
\[
Y_{2j-1}^*Y_{2j-1}+Y_{2j}^*Y_{2j}
=\frac12\bigl(D_j^2+U_jD_j^2U_j^*\bigr)\le I.
\]
Consequently their matrix column norm obeys
\[
\boxed{\quad
\|Y\|_{\mathrm{col},\infty}
:=
\left\|\sum_{I=1}^8Y_I^*Y_I\right\|_{\mathrm{op}}^{1/2}
\le\sqrt3.
\quad}
\tag{12}
\]
Since each component is anti-Hermitian, its row square is equal to its column square, and the same bound holds for the row norm.

The real/imaginary commutator pair in (5), (11) simplifies exactly to
\[
[A_{2j-1},Y_{2j-1}]+[A_{2j},Y_{2j}]
=U_jD_jU_j^*-D_j.
\]
The right side is diagonal. Summing it counts outward minus inward edges of the ball of radius \(R\), with unit weight on each included edge. At the root there are six outward edges; at levels \(1,\ldots,R-1\) there are five outward edges and one inward edge; at level \(R\) there is only the inward included edge. Therefore
\[
L_\perp^*Y=\operatorname{diag}(h_R),\qquad
h_R(x)=
6\mathbf1_{\{|x|=0\}}
+4\mathbf1_{\{1\le|x|<R\}}
-\mathbf1_{\{|x|=R\}}.
\tag{13}
\]
This is an explicit finite-rank tuple and exact divergence identity; it uses no abstract existence assertion for a tree flow.

## Heat estimate

The diagonal Hilbert–Schmidt subspace is the \(z=e\) summand of (8), so \(G\) restricted to it is \(\Delta\). The kernel of \(e^{-t\Delta}\) is the probability kernel of the continuous-time nearest-neighbor walk with total jump rate six:
\[
e^{-t\Delta}
=e^{-6t}\sum_{k=0}^\infty\frac{t^k}{k!}\mathsf A^k.
\tag{14}
\]
Let \(X_t\) start at the identity \(e\), and write \(r_t=|X_t|\). The number \(N_t\) of jumps has Poisson mean \(6t\), and \(r_t\le N_t\). Thus Markov's inequality gives
\[
\mathbb P(r_t<R)\ge1-\frac{6t}{R}\ge\frac12,
\qquad 0\le t\le R/12.
\tag{15}
\]

The negative shell term has uniformly bounded weighted occupation. To prove this directly, the function
\[
g(x)=\frac5{24}5^{-|x|}
\tag{16}
\]
is in \(\ell^2(\mathbb F_3)\) and satisfies \(\Delta g=\delta_e\): at a vertex of radius \(r\ge1\), one neighbor has radius \(r-1\) and five have radius \(r+1\); at the root, \(6g(e)-6g(g_1)=1\). The gap proves \(g=\Delta^{-1}\delta_e\). Since the sphere of radius \(R\ge1\) has \(6\cdot5^{R-1}\) vertices, positivity and the Laplace representation give
\[
\int_0^\infty\mathbb P(r_t=R)\,dt
=\sum_{|x|=R}g(x)=\frac14.
\tag{17}
\]
In particular,
\[
\int_0^\infty t^{-1/2}\mathbb P(r_t=R)\,dt
\le\int_0^1t^{-1/2}\,dt+
\int_1^\infty\mathbb P(r_t=R)\,dt
\le\frac94.
\tag{18}
\]

The inverse-square-root Laplace representation converges in \(\ell^2\), since \(h_R\) has finite support and \(\Delta\ge c_0I\). Evaluation at the root is a bounded \(\ell^2\) functional. Using
\(h_R=4\mathbf1_{\{|x|<R\}}+2\delta_e-\mathbf1_{\{|x|=R\}}\), then (15) and (18), gives the explicit lower bound
\[
\begin{aligned}
(\Delta^{-1/2}h_R)(e)
&=\frac1{\sqrt\pi}\int_0^\infty
t^{-1/2}\mathbb E[h_R(X_t)]\,dt\\
&\ge\frac1{\sqrt\pi}
\left(
4\int_0^{R/12}t^{-1/2}\frac12\,dt-\frac94
\right)\\
&=\boxed{\frac{2}{\sqrt{3\pi}}\sqrt R-
\frac{9}{4\sqrt\pi}}.
\end{aligned}
\tag{19}
\]
The positive term outside the displayed time interval was discarded. There is no assumption that the full integrand has a fixed sign.

## Frame and adaptive consequence

By (4), (13), and the diagonal reduction, the ninth component of the actual Kato frame is
\[
(VY)_9=-i\,\operatorname{diag}(\Delta^{-1/2}h_R).
\]
The column norm dominates the norm of any component, which in turn dominates a diagonal matrix element. Hence
\[
\boxed{\quad
\|VY\|_{\mathrm{col},\infty}
\ge
\frac{2}{\sqrt{3\pi}}\sqrt R-
\frac{9}{4\sqrt\pi},
\qquad
\|Y\|_{\mathrm{col},\infty}\le\sqrt3.
\quad}
\tag{20}
\]
Thus this fixed model has no bounded extension of its Hilbert-space Kato frame to matrix column operator norm, even when tested only on finite-rank input tuples. There is no contradiction with its exact Hilbert–Schmidt isometry.

For the adaptive linear coordinate map from [Normal screen](normal-screen.md#contraction-and-static-squeeze), fix \(\omega,\kappa>0\), let \(p=\omega^2I+\kappa\sum_IA_I^2\), let \(P\) apply \(p\) on the left in each of the nine coordinates, and set \(F=V^*PV\), \(T=VF^{-1/4}\). Equation (6) makes these algebraic operators scalar:
\[
p=(\omega^2+3\kappa)I,\qquad
F=(\omega^2+3\kappa)I,\qquad
T=(\omega^2+3\kappa)^{-1/4}V.
\tag{21}
\]
The same divergence in (20), multiplied by this fixed positive factor, therefore holds for \(T\). This statement only uses bounded Hilbert-space operators and their spectral calculus; no infinite-dimensional Gaussian determinant or thermal trace is defined or needed.

## Scope

The obstruction concerns the matrix-operator-norm endpoint of this particular Kato frame and its stated adaptive linear squeeze. It leaves the Hilbert–Schmidt frame theorem intact and is consistent with the interior Schatten estimates in [AB Riesz control](ab-riesz-control.md). It does not imply a fourth-moment obstruction by itself.

The coefficients in this source act on the infinite space \(\ell^2(\mathbb F_3)\). A separate approximation argument preserving a full finite-dimensional rectangular gap would be needed to turn (20) into a finite-matrix counterexample. Plainly compressing the coefficients to a finite ball does not establish such a gap, and finite square tuples with \(A=B\) always have the identity intertwiner. This source makes neither inference. It gives no obstruction to another choice of normal frame or charged carrier and no claim about the full BFSS energy or its prescribed limits.
