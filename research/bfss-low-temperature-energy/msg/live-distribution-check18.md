# Live cross distribution check

Lacia read the complete [entry](../ENTRY.md) and [problem](../input/problem.md), and checked the live shift against the exact metric and momentum completion in [the ordered kinetic source](../work/ordered-oblique-block-kinetic.md). The proposed bracket, including its sign and factor two, is correct. The full sixteen-dimensional real fast distribution is non-involutive whenever the transverse block difference is nonzero. Consequently it cannot be the tangent distribution of product fast coordinates on such a neighborhood. This is a coordinate-straightening obstruction; it supplies no obstruction to form estimates, heat estimates, or a rotation of the full supercharge column.

An independent checker derived the full complex normalization and bracket, then audited the geometry formulas (1)–(15) and the regular quotient argument. The audit passed without a required correction. No canonical source is changed by this check.

## Physical normalization

Take \(p=q=1\), let \(j,l\in\{2,\ldots,9\}\), and write

\[
B_1=\frac e2\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
B_j=\frac{d_j}2\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad e>0,
\]

\[
Y_j=\frac1{\sqrt2}
\begin{pmatrix}0&y_j+iw_j\\y_j-iw_j&0\end{pmatrix},
\qquad
K=\frac1{\sqrt2}
\begin{pmatrix}0&\kappa+i\eta\\-\kappa+i\eta&0\end{pmatrix}.
\tag{1}
\]

Thus \(d_j=\sqrt2 x_j\), where \(x_j\) is the orthonormal relative-center coordinate; \(y_j=\sqrt2\operatorname{Re}z_j\), \(w_j=\sqrt2\operatorname{Im}z_j\), and \(\kappa=\sqrt2\operatorname{Re}k\), \(\eta=\sqrt2\operatorname{Im}k\). The physical Hilbert–Schmidt norms are

\[
\|B_j\|^2=x_j^2=\frac{d_j^2}2,
\qquad
\|Y_j\|^2=y_j^2+w_j^2,
\qquad
\|K\|^2=\kappa^2+\eta^2.
\tag{2}
\]

Direct multiplication gives

\[
L_j(\kappa,\eta)=-d_j(\kappa,\eta),
\qquad
(C_YK)_j
=\begin{pmatrix}y_j\kappa+w_j\eta&0\\0&-y_j\kappa-w_j\eta\end{pmatrix}.
\tag{3}
\]

In the normalized block coordinate, the second expression has component \(\sqrt2(y_j\kappa+w_j\eta)\). Therefore

\[
A=e^2I_2,
\qquad
S=\left(e^2+\sum_l d_l^2\right)I_2,
\qquad
C_Y^*P_B
=2\begin{pmatrix}\sum_l y_lP_{d_l}\\\sum_l w_lP_{d_l}\end{pmatrix}.
\tag{4}
\]

Here \(P_{d_l}=-i\partial_{d_l}\), and \(P_{x_l}=\sqrt2P_{d_l}\). Below \(S\) denotes the positive scalar \(e^2+|d|^2\). The factor two in (4) is essential: one \(\sqrt2\) comes from \(C_Y\), the other from the block momentum conversion.

The actual body metric, at fixed \(e\), is explicitly

\[
\frac12\sum_l\bigl(\delta d_l+2y_l\kappa+2w_l\eta\bigr)^2
+\sum_l\bigl((\delta y_l-d_l\kappa)^2+(\delta w_l-d_l\eta)^2\bigr)
+e^2(\kappa^2+\eta^2).
\tag{5}
\]

Allowing \(e\) to vary adds \((\delta e)^2/2\). The live fields below have no \(\partial_e\) component, so fixing \(e\) is legitimate for their bracket calculation. Equation (5) is exactly the source metric \(\|H+C_YK\|^2+\|Z+DK\|^2+\|L_1K\|^2\), with both complex orientations retained.

## Full live field

The completed cross momentum is

\[
\Pi=P_Y-DS^{-1}\ell+DS^{-1}C_Y^*P_B.
\tag{6}
\]

The finite charge term is multiplication and has no effect on its principal vector fields. In the orientation of (1), its components are

\[
\Pi_{y_j}=-iV_j+\frac{d_j}{S}\ell_\kappa,
\qquad
\Pi_{w_j}=-iW_j+\frac{d_j}{S}\ell_\eta,
\tag{7}
\]

where

\[
V_j=\partial_{y_j}-\frac{2d_j}{S}\sum_l y_l\partial_{d_l},
\qquad
W_j=\partial_{w_j}-\frac{2d_j}{S}\sum_l w_l\partial_{d_l}.
\tag{8}
\]

In particular, the proposed real field is an exact component of the full complex principal field. It is not obtained by dropping an imaginary term which later contributes to its bracket. Each \(V_j\) has zero imaginary-coordinate component and no dependence on \(w\); hence the submanifold \(w=0\) is tangent to every \(V_j\), and restricting their bracket to that submanifold is valid.

## Bracket and distribution

Use \([V_i,V_j]=V_iV_j-V_jV_i\). With

\[
Q_y=\sum_l y_l\partial_{d_l},
\qquad a_j=\frac{2d_j}{S},
\qquad
Q_y a_j=\frac{2y_j}{S}-\frac{4d_j(d\cdot y)}{S^2},
\]

direct differentiation yields the full identity

\[
\boxed{
[V_i,V_j]
=\frac2S(d_i\partial_{d_j}-d_j\partial_{d_i})
+\frac4{S^2}(d_i y_j-d_j y_i)\sum_l y_l\partial_{d_l}.
}
\tag{9}
\]

The \(W\)-bracket is identical with \(y\) replaced by \(w\). At the full cross origin,

\[
\boxed{
[V_i,V_j]_{y=w=0}
=[W_i,W_j]_{y=w=0}
=\frac2S(d_i\partial_{d_j}-d_j\partial_{d_i}),
\qquad
[V_i,W_j]_{y=w=0}=0.
}
\tag{10}
\]

Let \(\mathcal E=\operatorname{span}_{\mathbb R}\{V_j,W_j:2\le j\le9\}\). This has constant rank sixteen: projection onto the sixteen fast-coordinate components is an isomorphism. In particular, \(\mathcal E\) contains no nonzero pure block vector at any point. At \(y=w=0\) it is precisely the full fast-coordinate tangent space. If \(d\ne0\), choose \(i,j\) with \(d_i\partial_{d_j}-d_j\partial_{d_i}\ne0\); (10) then lies outside \(\mathcal E\).

In fact (9) proves the stronger statement at arbitrary fast coordinates. If \(u=d_i e_j-d_j e_i\in\mathbb R^8\), its block coefficient is

\[
\frac2S\left(I+\frac2Syy^{\mathsf T}\right)u.
\tag{11}
\]

The matrix in parentheses is positive definite. Thus this bracket is nonzero for every \(y,w\) whenever \(u\ne0\), and remains a pure block vector. The full distribution is non-involutive at every point with \(d\ne0\).

Any distribution spanned by the fast derivatives of a local product coordinate system is involutive, even after any invertible smooth recombination of its fast frame. Hence (10), or the stronger (11), rules out such coordinates for \(\mathcal E\). Multiplication by the invertible cross matrix \(G_{\rm f}^{1/2}\) does not change \(\mathcal E\), so it does not remove this obstruction. The vanishing of the displayed bracket at the special locus \(d=0\) does not supply a straightening on an open neighborhood containing points with \(d\ne0\).

## Residual gauge qualification

The preceding statement is a smooth, full-slice distribution statement, before imposing residual equivariance. It already answers the proposed coordinate-straightening question. At \(Y=0\) the residual \(U(1)\) action has a stabilizer, so that point alone should not be used to claim a Frobenius theorem on a smooth quotient manifold.

For completeness the obstruction also has a regular quotient example. Simultaneous rotation of \((y,w)\) and the fast tangent components preserves the graph formula (8), so \(\mathcal E\) is \(U(1)\)-invariant and projects to the quotient. Up to an irrelevant nonzero constant, the residual vector field is

\[
R=\sum_l(-w_l\partial_{y_l}+y_l\partial_{w_l}).
\tag{12}
\]

The only possible pure block direction in \(\mathcal E+\operatorname{span}\{R\}\) is proportional to

\[
(d\cdot w)y-(d\cdot y)w.
\tag{13}
\]

This follows by cancelling the fast component of a multiple of \(R\) against the unique graph vector in \(\mathcal E\). In particular it is zero on the real locus \(w=0\), so the bracket there does not become an orbit direction modulo \(\mathcal E\). One must use this graph calculation: the fact that \(R\) itself is pure fast would not suffice away from the real locus.

To exhibit non-involutivity where the projected distribution has constant rank, choose three distinct transverse indices \(i,j,k\) and a point

\[
d=d_0e_i,\qquad y=y_0e_i,\qquad w=w_0e_k,
\qquad d_0y_0w_0\ne0,
\tag{14}
\]

with \(y_0>0\). The action is locally free, and (13) is a nonzero multiple of \(e_k\). Thus \(R\notin\mathcal E\), and the projected distribution has rank sixteen on a neighborhood. The gauge slice \(w_i=0,\ y_i>0\) is smooth; every \(V_l\) is tangent to it. The projected distribution contains their restrictions, while their bracket at (14) is

\[
[V_i,V_j]=\frac{2d_0}{S}\partial_{d_j}.
\tag{15}
\]

By (13), this vector is outside \(\mathcal E+\operatorname{span}\{R\}\), since \(j\ne k\). It is therefore outside the projected distribution on the local quotient as well. This is a regular quotient example, independent of the stabilizer at \(Y=0\).

## Scope

The exact square completion is pointwise linear algebra on covectors and remains valid. Finite orbital charge, density conjugation, or a smooth multiplication change of coefficient frame does not change the vector fields in (8). The calculation rules out an exact local product-coordinate realization of this selected live fast distribution; it does not rule out estimates involving mixed derivatives or a rotation which mixes the complete slow and fast supercharge principal symbols. It proves no failure of the sought canonical child comparison, heat bound, or BFSS thermal limit.

## Partial trace order counterexample

This separate algebra check concerns only an implication from form order. Its block eigenvalues, finite-penalty argument, harmonic amplification, and fixed-oscillator extension passed an independent check. The assertion

\[
L\ge I_{\rm slow}\otimes A_{\rm fast}
\quad\Longrightarrow\quad
\operatorname{Tr}_{\rm fast}e^{-\beta L}
\le\bigl(\operatorname{Tr}e^{-\beta A_{\rm fast}}\bigr)I_{\rm slow}
\tag{16}
\]

is false, even for a nonnegative matrix \(L\) on \(\mathbb C^2\otimes\mathbb C^2\). Fix \(\beta,\lambda,T>0\), \(0<s<1\), and use the ordered basis \((u0,u1,v0,v1)\). Put

\[
A_{\rm fast}=\operatorname{diag}(0,\lambda),
\qquad
A_0=I_2\otimes A_{\rm fast}=\operatorname{diag}(0,\lambda,0,\lambda),
\]

\[
\nu=(0,\sqrt{1-s},-\sqrt s,0),
\qquad
L_T=A_0+T|\nu\rangle\langle\nu|\ge A_0\ge0.
\tag{17}
\]

The only changed block, on \(\operatorname{span}\{u1,v0\}\), is

\[
H_T=\begin{pmatrix}
\lambda+T(1-s)&-T\sqrt{s(1-s)}\\
-T\sqrt{s(1-s)}&Ts
\end{pmatrix},
\qquad
E_\pm(T)=\frac{T+\lambda\pm\sqrt{(T+\lambda)^2-4Ts\lambda}}2.
\tag{18}
\]

As \(T\to\infty\), \(E_-(T)\to s\lambda\), \(E_+(T)\to\infty\), and the lower spectral projection tends to \(|w\rangle\langle w|\), where \(w=\sqrt s\,u1+\sqrt{1-s}\,v0\). Thus

\[
\lim_{T\to\infty}
\langle u,\operatorname{Tr}_{\rm fast}(e^{-\beta L_T})u\rangle
=1+s e^{-\beta s\lambda}.
\tag{19}
\]

For \(x=\beta\lambda>1\) choose \(s=x^{-1}\). Then

\[
s e^{-\beta s\lambda}=\frac{e^{-1}}x>e^{-x},
\tag{20}
\]

because \(x-1>\log x\). The right side of (16), evaluated on \(u\), is \(1+e^{-x}\). The limit in (19) has a strictly positive excess, so convergence of the finite block heat matrices proves that (16) already fails for every sufficiently large finite \(T\). An infinite-penalty operator is not needed.

There is also no bound on the norm of this partial trace which depends only on \(\beta,r\) and remains independent of the slow dimension, even with the scalar fast heat trace bounded uniformly. Take fast levels \(n=0,\ldots,M\), \(A_M|n\rangle=rn|n\rangle\), and slow orthonormal vectors \(u,v_1,\ldots,v_M\). Assume \(\beta r>1\), and set

\[
s_n=\frac1{\beta rn},
\qquad
\nu_n=\sqrt{1-s_n}\,|u,n\rangle-\sqrt{s_n}\,|v_n,0\rangle,
\]

\[
L_{M,T}=I_{M+1}\otimes A_M
+T\sum_{n=1}^M|\nu_n\rangle\langle\nu_n|
\ge I_{M+1}\otimes A_M\ge0.
\tag{21}
\]

The two-dimensional blocks \(\operatorname{span}\{|u,n\rangle,|v_n,0\rangle\}\) are mutually orthogonal and invariant. Applying (18)–(19) in each block, with \(\lambda=rn\), gives

\[
\lim_{T\to\infty}
\langle u,\operatorname{Tr}_{\rm fast}(e^{-\beta L_{M,T}})u\rangle
=1+\frac{e^{-1}}{\beta r}\sum_{n=1}^M\frac1n,
\qquad
\operatorname{Tr}e^{-\beta A_M}
\le\frac1{1-e^{-\beta r}}.
\tag{22}
\]

For each finite \(M\), choose a finite \(T_M\) large enough that every one of its finitely many block contributions is at least half its positive limit. Then

\[
\left\|\operatorname{Tr}_{\rm fast}(e^{-\beta L_{M,T_M}})\right\|
\ge1+\frac{e^{-1}}{2\beta r}\sum_{n=1}^M\frac1n
\longrightarrow\infty.
\tag{23}
\]

This is a sequence of finite matrices; no uniform convergence in \(M\) or interchange of limits is asserted. The penalty size \(T_M\) is allowed to grow with \(M\), as the two displayed form bounds place no upper restriction on it.

The fast operator can also be kept literally fixed: use \(A_{\rm fast}|n\rangle=rn|n\rangle\) on \(\ell^2(\mathbb N_0)\), and impose only the first \(M\) penalties in (21). For each finite \(M,T\), the penalty is bounded, positive, and finite rank, while the unchanged higher fast levels have finite heat sum. The partial-trace limit in (22) acquires the extra positive term \(\sum_{n>M}e^{-\beta rn}\), and the scalar fast trace is exactly \((1-e^{-\beta r})^{-1}\). The same lower bound (23) follows.

For a fixed finite slow dimension \(d\), positivity and full-trace monotonicity still give \(\operatorname{Tr}_{\rm fast}(e^{-\beta L})\le d\,\operatorname{Tr}(e^{-\beta A_{\rm fast}})I_{\rm slow}\). Thus the unbounded amplification above uses growing slow dimension, whereas dimension two already disproves (16).

This counterexample does not contradict the usual monotonicity of the full scalar heat trace under form order. It disproves the proposed partial-trace inference and every dimension-independent replacement derived from these form bounds alone. It is not a counterexample to the actual differential live operator, and it supplies no negative conclusion about a heat estimate which uses additional differential or representation structure.
