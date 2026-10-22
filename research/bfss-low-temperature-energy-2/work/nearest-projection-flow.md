# Flow along the nearest commuting projection

Scaling the nearest commuting component by \(t\) and its error by \(0<u\le t\) preserves the nearest-point decomposition exactly. This is a global statement about the commuting cone, not a local tubular approximation. On the image of a strict relative expansion, the nearest projection is Lipschitz with a dimension-independent constant. Its regular Jacobian has an exact curvature formula.

The map is injective but generally not onto. In particular, the regularity obtained on its image does not give a global Hessian bound for the original nearest projection or an estimate of the Gibbs weight outside that image.

## Global projection identity

Use the commuting cone \(\mathcal M\), the convex scalar \(\Phi\), and the nearest projection from [nearest commuting projection](nearest-commuting-projection.md). Let \(C\) be any nearest point to \(X\), and put \(E=X-C\). For

\[
t\ge u>0,
\qquad
S_{t,u}(X)=tC+uE=uX+(t-u)C,
\tag{1}
\]

one has

\[
\boxed{tC\text{ is a nearest commuting point to }S_{t,u}(X).}
\tag{2}
\]

To prove this directly, let \(r=|C|\). When \(X\ne0\), \(r>0\), because commuting tuples span the ambient tuple space. Minimizing over the radial coordinate of a cone point shows

\[
r=\max_{D\in\mathcal M,\ |D|=1}\langle X,D\rangle,
\qquad \langle X,C/r\rangle=r.
\tag{3}
\]

For every unit commuting \(D\),

\[
\begin{aligned}
\langle S_{t,u}(X),D\rangle
&=u\langle X,D\rangle+(t-u)\langle C,D\rangle\\
&\le ur+(t-u)r=tr.
\end{aligned}
\tag{4}
\]

The bound is attained at \(D=C/r\), proving (2). The zero tuple is immediate. If \(t>u\), equality in the second term of (4) forces \(D=C/r\) by equality in Cauchy–Schwarz. Therefore

\[
\boxed{t>u\quad\Longrightarrow\quad
C(S_{t,u}(X))=tC\text{ uniquely}.}
\tag{5}
\]

This uniqueness conclusion even holds if the original \(X\) had several nearest commuting points and one was chosen to define (1). Different choices then produce different output points.

On the unique-projection domain, the accompanying error is exactly

\[
E(S_{t,u}(X))=uE(X).
\tag{6}
\]

Consequently the two-parameter maps obey the semigroup law

\[
\boxed{S_{t_1,u_1}\circ S_{t_2,u_2}
=S_{t_1t_2,u_1u_2}.}
\tag{7}
\]

The same law holds globally on the space of chosen nearest-point pairs \((C,E)\). It need not hold for an arbitrary unrelated tie-breaking rule on the nonunique set. Gauge and \(SO(9)\) equivariance hold wherever the nearest point is unique.

## Injectivity and image regularity

Every nearest point \(C\) is a subgradient of the convex scalar \(\Phi\). Thus for any two choices \((X_i,C_i)\),

\[
\langle C_1-C_2,X_1-X_2\rangle\ge0.
\tag{8}
\]

Writing \(Y_i=uX_i+(t-u)C_i\), this implies

\[
\langle Y_1-Y_2,X_1-X_2\rangle
\ge u|X_1-X_2|^2.
\tag{9}
\]

Hence any single-valued choice of (1) is injective, and its inverse on its image is Lipschitz with constant \(1/u\). For \(t>u\), equality of output points also forces equality of the chosen nearest points. The inverse formula is

\[
\boxed{X=\frac{C(Y)}t+\frac{Y-C(Y)}u,\qquad Y\in\operatorname{im}S_{t,u}.}
\tag{10}
\]

There is a stronger bound for the nearest projection restricted to the image. Put \(q=u/t<1\). Using \(C(Y_i)=tC_i\) and (8),

\[
\begin{aligned}
\langle C(Y_1)-C(Y_2),Y_1-Y_2\rangle
&\ge(1-q)|C(Y_1)-C(Y_2)|^2.
\end{aligned}
\tag{11}
\]

Thus, without any smoothness assumption,

\[
\boxed{
|C(Y_1)-C(Y_2)|\le\frac1{1-q}|Y_1-Y_2|
\quad(Y_1,Y_2\in\operatorname{im}S_{t,u}).}
\tag{12}
\]

This dimension-independent estimate applies only between points of the image. It does not imply that the image is the entire configuration space.

## Regular shape and Jacobian

Let \(n=d(N^2-1)\) be the ambient real dimension and

\[
m=d(N-1)+N^2-N
\]

the regular commuting-manifold dimension. Suppose \(X=C+E\) has a regular nonfocal nearest point. Let \(S_E\) be its shape operator and \(\kappa_1,\ldots,\kappa_m\) its eigenvalues. The projection calculation gives

\[
D C_X=(I-S_E)^{-1}P_T,
\qquad \kappa_j<1,
\qquad \sum_j\kappa_j=0.
\tag{13}
\]

The last identity is minimality of the regular commuting manifold. No symmetry pairing the positive and negative shape eigenvalues is assumed or required.

The cone has \(T_{tC}\mathcal M=T_C\mathcal M\), and its second fundamental form scales by \(1/t\). At the output point \(Y=tC+uE\), the shape operator therefore is

\[
\boxed{S_{uE}\big|_{tC}=qS_E,\qquad q=u/t.}
\tag{14}
\]

The output nearest point is unique by (5), and its normal map is nonfocal because \(1-q\kappa_j>0\). Hence

\[
\boxed{
D C_Y=(I-qS_E)^{-1}P_T,
\qquad 0\le D C_Y\le\frac1{1-q}I.}
\tag{15}
\]

The bound also follows from the global image estimate (12) at its smooth points. Negative shape eigenvalues make their denominators larger and do not weaken it.

Differentiating (1) gives

\[
D S_{t,u}=uI+(t-u)D C_X.
\]

Its normal eigenvalues are \(u\), and its tangent eigenvalues are \((t-u\kappa_j)/(1-\kappa_j)\). Thus the exact positive Jacobian is

\[
\boxed{
\det D S_{t,u}(X)
=u^{n-m}\prod_{j=1}^m\frac{t-u\kappa_j}{1-\kappa_j}
=t^m u^{n-m}
\frac{\det(I-qS_E)}{\det(I-S_E)}.
}
\tag{16}
\]

Minimality yields a useful lower bound on this Jacobian. The function
\(f(z)=\sum_j\log(1-z\kappa_j)\) is concave on \([0,1]\) and satisfies \(f'(0)=-\sum_j\kappa_j=0\). It is therefore nonincreasing there. Since \(q\le1\),

\[
\boxed{\det D S_{t,u}(X)\ge t^m u^{n-m}.}
\tag{17}
\]

There is no corresponding uniform upper bound on the forward Jacobian near an input focal set. The projection has become regular at the output while the forward map can still stretch strongly near the input singularity.

For the outward subfamily \(S_{t,1}\), \(t\ge1\), (5), (16), and (17) specialize to

\[
C(S_{t,1}X)=tC(X),\qquad
\det D S_{t,1}\ge t^m.
\tag{18}
\]

All differential statements concern the regular domain. The preceding global projection, monotonicity, and image Lipschitz statements do not require differentiability there.

## Failure of surjectivity

The failure is explicit already for \(SU(2)\). A tuple is then a real \(d\times3\) coefficient matrix, and commuting tuples have rank at most one. If its singular values satisfy \(\sigma_1>\sigma_2\ge\sigma_3\), the nearest commuting point retains only the top singular component. Under (1), the singular values become

\[
t\sigma_1,\quad u\sigma_2,\quad u\sigma_3.
\tag{19}
\]

Therefore every nonzero output from the unique-projection domain satisfies

\[
\frac{\sigma_2(Y)}{\sigma_1(Y)}<q.
\tag{20}
\]

Conversely, a tuple satisfying (20) has the inverse (10) with a unique top singular component, so it belongs to this image. Even allowing nonunique input choices only replaces the strict inequality by a weak one. Thus the open set

\[
q<\frac{\sigma_2(Y)}{\sigma_1(Y)}<1
\]

is omitted whenever \(t>u\), although its own nearest commuting projection is unique. For \(t=u\), the map is simply the uniform dilation \(X\mapsto uX\), and this obstruction disappears.

These facts permit controlled differential estimates on the transformed image. They do not authorize a change of variables as though that image had full Gibbs measure, nor a global smooth-flow assertion across projection ties and focal sets. Any thermal transport or trial-state argument must retain the image support, its Jacobian, and its kinetic transformation explicitly.
