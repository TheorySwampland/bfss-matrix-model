# Entropy commuting source

The entropy-penalized normalized Moreau source has a squared source-error bound controlled by the distance to the commuting cone and \(O(\kappa N)\), with no logarithmic radius factor. This includes every active mixture. The corresponding one-sided source budget is also \(O(\kappa N)\) at commuting input, but its extension to arbitrary input does not follow from the norm bound.

The [entry](../ENTRY.md) was reread in full. The construction is [entropy penalized source](entropy-penalized-source.md), and the refinement estimate is [entropy centroid compaction](entropy-centroid-compaction.md).

## Definition

For an orthogonal partition \(\mathcal P=(P_p)\), write \(n_p=\operatorname{rank}P_p\), \(H(\mathcal P)=-\sum_p(n_p/N)\log(n_p/N)\), and let \(\Pi_{\mathcal P}\) be the projection onto its block-scalar tuples. Set

\[
\Phi_\kappa(Z)=\max_{\mathcal P}
\left\{\frac12|\Pi_{\mathcal P}Z|^2-\kappa N H(\mathcal P)\right\},
\qquad
Z=\operatorname{prox}_{\lambda\Phi_\kappa}(X),
\qquad
q=\frac{X-Z}{\lambda},
\qquad
B_\kappa(X)=(1+\lambda)q.
\tag{1}
\]

At the proximal point, \(q\) belongs to the convex hull of the active centroids \(C=\Pi_{\mathcal P}Z\). Define

\[
C_{\rm core}=18(2+\log2)<50,
\qquad
c_\lambda=\max\{1,\lambda^{-1}\}.
\tag{2}
\]

The compact-core estimate states that every active partition has
\(\sum_{p,I}|P_pZ_IP_p-c_{p,I}P_p|^2\le C_{\rm core}\kappa N\).

## Active atom at commuting input

Suppose \(Z=\operatorname{diag}(z_1,\ldots,z_N)\), with \(z_i\in\mathbb R^9\), and fix any active partition \(\mathcal P\), with ranks \((n_p)\). Its diagonal weights

\[
w_{pi}=(P_p)_{ii},
\qquad
w_{pi}\ge0,\qquad
\sum_pw_{pi}=1,\qquad
\sum_iw_{pi}=n_p
\tag{3}
\]

belong to the transportation polytope with these integer margins. This polytope is the convex hull of integral assignments of each color \(i\) to one block \(p\). For these fixed ranks the projection energy is the convex function

\[
F(w)=\frac12\sum_p\frac1{n_p}
\left|\sum_iw_{pi}z_i\right|^2.
\tag{4}
\]

Decompose \(w\) into integral assignments. Convexity gives an integral assignment with energy at least \(F(w)\); the penalty is unchanged because the ranks are unchanged. Since \(\mathcal P\) is globally active, the new diagonal partition \(\mathcal P'\) must attain exactly the same score. Its centroid \(C'\) is therefore active and satisfies

\[
|C'|^2=|C|^2,\qquad
|Z-C|^2=|Z|^2-|C|^2=|Z-C'|^2.
\tag{5}
\]

For the diagonal partition there is no cross-block residual. The compact-core estimate applies to the entire residual \(Z-C'\), proving for every original active atom

\[
\boxed{|Z-C|^2\le C_{\rm core}\kappa N.}
\tag{6}
\]

This argument does not require the original active partition or its centroid to commute with \(Z\).

## Normalized Moreau source on the commuting cone

Let the original input \(D\) be commuting. Uniqueness of the proximal point and gauge invariance imply that \(Z=\operatorname{prox}_{\lambda\Phi_\kappa}(D)\) is fixed by every unitary that fixes \(D\). In a simultaneous eigenbasis, its invariance under all diagonal phases makes every \(Z_I\) diagonal. Thus (6) applies to all active atoms at \(Z\).

Write \(q=\mathbb E_{\rm act}C\), \(E=D-B_\kappa(D)=Z-q\), and \(v=\mathbb E_{\rm act}|C-q|^2\). Since every active centroid is an orthogonal projection of \(Z\),

\[
Z\cdot q=\mathbb E_{\rm act}|C|^2,\qquad
q\cdot E=v,\qquad
|E|^2+v=\mathbb E_{\rm act}|Z-C|^2.
\tag{7}
\]

Consequently both the source norm and one-sided source budget satisfy

\[
\boxed{
\begin{aligned}
|D-B_\kappa(D)|^2&\le C_{\rm core}\kappa N,\\
0\le D\cdot(D-B_\kappa(D))
&=|E|^2+(1+\lambda)v
\le(1+\lambda)C_{\rm core}\kappa N.
\end{aligned}}
\tag{8}
\]

These bounds include proximal points with multiple active partitions and have no dependence on the commuting tuple's radius.

## Global source norm

The normalized Moreau Hessian satisfies
\(0\le DB_\kappa\le(1+\lambda)\lambda^{-1}I\).
Therefore the residual \(R_\kappa=I-B_\kappa\) is globally \(c_\lambda\)-Lipschitz: its almost-everywhere symmetric derivative has spectrum in \([-\lambda^{-1},1]\).

For any nearest commuting tuple \(D\) to \(X\), (8) proves

\[
\boxed{
|X-B_\kappa(X)|
\le c_\lambda d_{\mathcal M}(X)+\sqrt{C_{\rm core}\kappa N}.}
\tag{9}
\]

In particular, with \(e(X)=d_{\mathcal M}(X)^2/(2N)\),

\[
\boxed{
\frac{|X-B_\kappa(X)|^2}{2N}
\le
\left(c_\lambda\sqrt{e(X)}
+\sqrt{\frac{C_{\rm core}\kappa}{2}}\right)^2
\le2c_\lambda^2e(X)+C_{\rm core}\kappa.}
\tag{10}
\]

For \(\lambda\ge1\), the residual is nonexpansive and \(c_\lambda=1\).

## Gaussian source norm and actual current

Smooth with a centered Gaussian \(\xi\) of covariance \(a_0I/(2N)\) on the \(9(N^2-1)\)-dimensional configuration space, writing \(\overline B_\kappa(X)=\mathbb E_\xi B_\kappa(X+\xi)\). Since \(\mathbb E\xi=0\),

\[
X-\overline B_\kappa(X)=\mathbb E_\xi R_\kappa(X+\xi).
\]

The residual Lipschitz estimate, (9), and
\(\mathbb E|\xi|^2/(2N)\le9a_0/4\)
give, in the original physical Gibbs state,

\[
\boxed{
d_{\overline E}
:=
\sqrt{\frac{\langle|X-\overline B_\kappa(X)|^2\rangle}{2N}}
\le
c_\lambda\sqrt{\langle e\rangle}
+\sqrt{\frac{C_{\rm core}\kappa}{2}}
+\frac32c_\lambda\sqrt{a_0}.}
\tag{11}
\]

The global one-sided budget remains the proven comparator estimate from the construction note:

\[
|q_{\overline E}|
:=
\left|\frac{\langle X\cdot(X-\overline B_\kappa(X))\rangle}{2N}\right|
\le
\mathcal E_{\kappa,a_0}
=\langle e\rangle+
C_\lambda\kappa\left[1+\log\left(1+\frac{\langle w\rangle}{\kappa}\right)\right]
+C_\lambda a_0.
\tag{12}
\]

Using the separate norm and one-sided budgets, the complete Ward comparison is

\[
\boxed{
\frac{|k_N(X)-k_N(\overline B_\kappa)|}{s}
\le
\beta\mathcal E_{\kappa,a_0}
+\frac{\beta^2}{2}\mathfrak r_N
\left[
c_\lambda\sqrt{\langle e\rangle}
+\sqrt{\frac{C_{\rm core}\kappa}{2}}
+\frac32c_\lambda\sqrt{a_0}
\right].}
\tag{13}
\]

Every transition remains in the full weak current. The logarithmic radius factor has been removed from the norm term only. Equation (8) establishes a stronger one-sided budget on the commuting cone; a uniform extension of that particular bound to arbitrary input requires an additional argument.
