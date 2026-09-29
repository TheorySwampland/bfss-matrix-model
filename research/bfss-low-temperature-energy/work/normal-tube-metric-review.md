# Normal-tube kinetic comparison

This note derives the exact Euclidean kinetic form in a normal tube around the regular commuting BFSS manifold. Flattening the fiber Jacobian retains the complete vertical kinetic coefficient \(1/(2N)\), an explicit scalar curvature potential, and a nonnegative horizontal square. The horizontal square includes both the normal-bundle connection and the horizontal derivative of the Jacobian; neither is discarded through an invalid expansion.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [frozen normal-fiber theorem](normal-fiber-completion.md) were read. The result below is a physical form comparison on an injective normal-coordinate patch. A bound on the shape operator ensures local nonsingularity but does not by itself prove global injectivity, cover collision regions, or establish a full heat-trace estimate.

## Regular commuting manifold

Let \(E\) be the real Euclidean space of nine traceless Hermitian matrices, with inner product

\[
\langle X,Z\rangle=\sum_{I=1}^9\operatorname{Tr}(X_IZ_I).
\]

Let \(M\subset E\) consist of commuting tuples whose \(N\) joint eigenvalue vectors in \(\mathbb R^9\) are pairwise distinct. Near every such point, some real linear combination of the nine matrices has simple spectrum. Diagonalizing that combination gives local smooth coordinates by the joint eigenvalues and the conjugation orbit, with the finite eigenvalue permutation ambiguity removed locally. Thus \(M\) is a smooth embedded manifold of dimension

\[
n_{\rm slow}=9(N-1)+(N^2-N)=N^2+8N-9.
\]

Its codimension in \(E\) is

\[
n_{\rm normal}=8N(N-1),
\]

agreeing with the normal-fiber dimension in the source.

At a diagonal point \(D\), tangent vectors are the direct orthogonal sum of diagonal traceless variations and orbit vectors \((i[K,D_I])_I\). In the root pair \(a<b\), the latter have spatial direction proportional to the joint root vector \(\Delta_{ab}\). The normal space is therefore exactly the off-diagonal space with \(\Delta_{ab}\cdot Y_{ab}=0\).

The manifold is minimal. Choose an orthonormal tangent basis consisting of diagonal vectors and the two normalized orbit vectors for each root. A diagonal line has zero ambient acceleration. For a single-root Hermitian generator \(K\), the orbit curve \(e^{itK}De^{-itK}\) has acceleration \(-[K,[K,D]]\), which is diagonal and hence tangent to \(M\). Therefore \(\mathrm{II}(e,e)=0\) for every member of this orthonormal tangent basis. Taking the trace proves

\[
\operatorname{Tr}S_\nu=0
\quad\text{for every normal vector }\nu,
\tag{1}
\]

where \(S_\nu\) is the shape operator. This argument is pointwise and extends to every regular commuting tuple by conjugation.

## Tube metric with normal connection

Work on a local coordinate patch of \(M\), with a smooth orthonormal normal frame \(n_a(p)\), \(1\le a\le n_{\rm normal}\). Use the conventions

\[
\langle S_a v,w\rangle=\langle\mathrm{II}(v,w),n_a\rangle,
\qquad
\nabla_v^E n_a=-S_av+\sum_b\omega_{ba}(v)n_b.
\tag{2}
\]

The normal connection matrix \(\omega(v)\) is skew-symmetric. For \(Y=\sum_a y^an_a(p)\), define

\[
S_Y=\sum_a y^aS_a,\qquad A=1-S_Y,
\qquad F(p,y)=p+Y.
\tag{3}
\]

Assume \(F\) is injective on the tube patch under consideration and

\[
\|S_Y\|_{\rm op}\le\kappa<1.
\tag{4}
\]

Thus \(A\) is positive and invertible. Condition (4) proves local immersion; the stated injectivity is a separate hypothesis.

For a tangent vector field \(v\), the connection-horizontal lift is

\[
H_v=v-\sum_a(\omega(v)y)^a\partial_{y^a}.
\tag{5}
\]

The tube differential satisfies the exact identities

\[
dF(H_v)=Av,\qquad dF(\partial_{y^a})=n_a.
\tag{6}
\]

The two images are orthogonal. Equivalently, in base coordinates the metric is

\[
ds_E^2=\langle A\,dp,A\,dp\rangle
+|dy+\omega(dp)y|^2.
\tag{7}
\]

The off-diagonal coordinate metric terms are precisely accounted for by the horizontal lifts; they are not zero in a varying normal frame. The determinant follows either from (7) by a triangular change of coframe or from its Schur complement:

\[
dX=J(p,y)\,d\mathrm{vol}_M(p)\,dy,
\qquad J=\det A>0.
\tag{8}
\]

Let \(e_i\) be an orthonormal tangent frame and write \(H_i=H_{e_i}\). For a scalar function \(\Psi\) pulled back through \(F\), its Euclidean energy density is exactly

\[
|\nabla_E\Psi|^2
=\sum_a|\partial_a\Psi|^2
+\sum_{i,j}(A^{-2})_{ij}
\overline{H_i\Psi}\,H_j\Psi.
\tag{9}
\]

This is a pointwise metric identity, so it needs no integration by parts in horizontal coordinates and no choice of a coordinate tangent frame.

## Flattening the fiber Jacobian

The unitary change of measure is

\[
u=J^{1/2}\Psi,
\qquad \ell=\log J.
\tag{10}
\]

It maps the tube Hilbert space to \(L^2(d\mathrm{vol}_M\,dy)\). Direct differentiation gives

\[
\partial_a\Psi
=J^{-1/2}(\partial_a u-\tfrac12\partial_a\ell\,u),
\qquad
H_i\Psi
=J^{-1/2}(H_i u-\tfrac12H_i\ell\,u).
\tag{11}
\]

In particular,

\[
H_i\ell=e_i\ell-\sum_a(\omega(e_i)y)^a\partial_a\ell.
\tag{12}
\]

Replacing this by a derivative at fixed normal coordinates would omit a connection term.

For compactly supported smooth functions in the tube, integration by parts only in the flat fiber variables yields

\[
\int\sum_a|\partial_a u-\tfrac12\partial_a\ell\,u|^2\,dy
=\int\left[\sum_a|\partial_a u|^2
+\left(\tfrac12\Delta_y\ell+\tfrac14|\nabla_y\ell|^2\right)|u|^2\right]dy.
\tag{13}
\]

There is no boundary term on the compact core. The horizontal term is retained as the complete square

\[
q_{\rm hor}[u]
=\frac1{2N}\int
\sum_{i,j}(A^{-2})_{ij}
\overline{\left(H_i u-\tfrac12H_i\ell\,u\right)}
\left(H_j u-\tfrac12H_j\ell\,u\right)
\,d\mathrm{vol}_M\,dy
\ge0.
\tag{14}
\]

Consequently the exact flattened kinetic form is

\[
\boxed{
q_T[J^{-1/2}u]
=\frac1{2N}\int|\nabla_yu|^2
+q_{\rm hor}[u]
+\int V_J|u|^2,
\qquad
V_J=\frac1{4N}\Delta_y\ell
+\frac1{8N}|\nabla_y\ell|^2.
}
\tag{15}
\]

All integrals in (15) use \(d\mathrm{vol}_M\,dy\). The vertical differential expression is exactly \(-\Delta_y/(2N)\), with no loss of its coefficient. In contrast, replacing (14) by a square containing only \(H_i u\) is not justified: its cross terms with \(H_i\ell\) have no fixed sign.

## Explicit vertical potential

At fixed \(p\), each \(S_a\) is independent of \(y\). Differentiating the log determinant gives

\[
\partial_a\ell=-\operatorname{Tr}(A^{-1}S_a),
\qquad
\partial_a^2\ell
=-\operatorname{Tr}(A^{-1}S_aA^{-1}S_a).
\]

Thus

\[
\boxed{
V_J=
\frac1{8N}\sum_a
\left[
\bigl(\operatorname{Tr}(A^{-1}S_a)\bigr)^2
-2\operatorname{Tr}(A^{-1}S_aA^{-1}S_a)
\right].
}
\tag{16}
\]

The latter trace is the nonnegative squared Hilbert–Schmidt norm of \(A^{-1/2}S_aA^{-1/2}\). From (4),

\[
\|A^{-1/2}S_aA^{-1/2}\|_{\rm HS}
\le(1-\kappa)^{-1}\|S_a\|_{\rm HS}.
\]

Discarding only the nonnegative trace-square term in (16) proves

\[
\boxed{
V_J(p,y)\ge
-\frac{1}{4N(1-\kappa)^2}
\sum_a\|S_a(p)\|_{\rm HS}^2
=-\frac{|\mathrm{II}(p)|^2}{4N(1-\kappa)^2}.
}
\tag{17}
\]

No tangent-dimension factor is introduced. The lower bound holds even without the mean-curvature condition (1). For the regular commuting manifold, (1) additionally gives the exact value

\[
V_J(p,0)=-\frac{|\mathrm{II}(p)|^2}{4N}.
\tag{18}
\]

These formulas are independent of the choice of orthonormal normal frame: \(S_Y\), \(J\), and \(\sum_a\|S_a\|_{\rm HS}^2\) are geometric quantities, and a frame rotation rotates the flat fiber variables orthogonally.

## Fermion frame and form domain

The formulas remain valid for functions taking values in the fixed BFSS fermion space, with scalar products replacing scalar products of complex numbers. In the original Cartesian fermion trivialization there is no additional fermion connection. If a base-dependent unitary trivialization \(U(p)\) is used, then (14) contains

\[
\mathcal H_i u-\tfrac12H_i\ell\,u,
\qquad
\mathcal H_i=H_i+U(p)^*e_iU(p).
\tag{19}
\]

The extra matrix is skew-Hermitian and must stay inside that square. Since \(U\) depends on the base rather than on \(y\), the vertical derivative and the scalar potential (16) are unchanged. Gauge singlet equivariance restricts the allowed functions, but it does not change the exact metric identity or nonnegativity of (14).

All identities above are first proved on compactly supported smooth functions in an injective normal chart, and likewise on any Dirichlet subdomain. The scalar Jacobian is smooth and strictly positive there. Pullback and multiplication by \(J^{1/2}\) therefore identify the corresponding compact cores and their quadratic forms. The identities and lower comparisons extend by Friedrichs form closure whenever the displayed negative curvature majorant is bounded below on the chosen patch, or locally after restricting to compact base subpatches. A global extension with an unbounded curvature majorant requires a separate form-domain argument; it is not implicit in the pointwise estimate.

## Physical frozen-fiber consequence

On an injective patch satisfying (4), further restrict to the source's normal cone

\[
\max_I\|Y_I\|_{\rm op}<\rho(p)/32,
\qquad
\rho(p)=\min_{a<b}|\Delta_{ab}(p)|>0.
\]

Multiplication by \(J^{1/2}\) changes neither the quartic nor the Yukawa multiplication operators. At each fixed base point, the vertical kinetic term in (15) has exactly the normalization required by the [frozen all-state comparison](normal-fiber-completion.md#complete-fermion-comparison). Applying that comparison to the complete fermion-valued fiber and then integrating over the base gives, on the compact chart core,

\[
\boxed{
\begin{aligned}
q_{N,m}^{\rm tube}[J^{-1/2}u]\ge{}&
q_{\rm hor}[u]
+\int\left\langle u,
\tfrac14H_{\rm fast}^{(0)}(p)u\right\rangle_y
\,d\mathrm{vol}_M(p)\\
&+\int M_m(p+Y)|u|^2\\
&-\int\left[
\frac{978d}{\rho(p)^2}
+\frac{|\mathrm{II}(p)|^2}{4N(1-\kappa)^2}
\right]|u|^2.
\end{aligned}
}
\tag{20}
\]

The inner product in the fast term includes fiber integration. The scalar regulator remains nonnegative. In fact \(p\) is tangent to the commuting cone through its radial direction, so \(\langle p,Y\rangle=0\) and \(M_m(p+Y)=Nm^2(|p|^2+|Y|^2)/2\).

Equation (20) is a comparison for the actual pulled-back physical quadratic form on the stated tube, with its full normal connection and Jacobian retained. It is not a full singlet heat-trace bound. The geometric estimate below supplies a quantitative curvature bound. An injective or suitably localized normal cover and control of the singular collision strata remain separate inputs. Dropping the nonnegative horizontal square would also remove the slow kinetic control needed for a subsequent trace estimate, so that step cannot substitute for an analysis of the slow geometry.

## Rank-uniform geometric bound

The following shape and curvature bounds were supplied independently by two collaborators and rederived here from the displayed tangent formulas. Work at a diagonal regular tuple \(D\), and write a tangent vector as \(T=H+V\), where \(H\) is diagonal and \(V=[K,D]\) for an off-diagonal anti-Hermitian \(K\). The joint root gap implies

\[
\|K\|_{\rm HS}\le\frac{\|V\|_{\rm HS}}\rho.
\]

The second fundamental form obeys

\[
\mathrm{II}(H,H')=0,\qquad
\mathrm{II}(H,V_K)=P_\perp[K,H],\qquad
\mathrm{II}(V_K,V_L)=P_\perp[K,[L,D]].
\]

The last expression is symmetric after normal projection: its antisymmetric part is \([[K,L],D]\), which is tangent. These formulas also follow directly by differentiating \(e^K(D+H)e^{-K}\).

Let \(a=\max_I\|Y_I\|_{\rm op}\). The commutator bound \(\|[Y_I,K]\|_{\rm HS}\le2a\|K\|_{\rm HS}\), followed by Cauchy–Schwarz over the nine spatial directions, gives

\[
|\langle Y,\mathrm{II}(T,T)\rangle|
\le\frac{6a}{\rho}\left(\|V\|^2+2\|H\|\|V\|\right).
\]

The largest absolute eigenvalue of the corresponding two-by-two quadratic form is \(3(1+\sqrt5)\). Thus

\[
\boxed{\|S_Y\|_{\rm op}
\le3(1+\sqrt5)\frac a\rho
\le10\frac a\rho.}
\tag{21}
\]

For the squared second fundamental form, use orthonormal diagonal tangent vectors and root orbit vectors \(V_p=[t_p/\omega_p,D]\), where the \(t_p\) are orthonormal real off-diagonal anti-Hermitian color generators. There are \(9(N-1)\) diagonal vectors and \(N(N-1)\) orbit vectors. The adjoint Casimir identity in this normalization is

\[
\sum_{t\ \mathrm{full\ color\ basis}}
\|[t,Z]\|_{\rm HS}^2=2N\|Z\|_{\rm HS}^2.
\]

It applies componentwise to tuples. Dropping the normal projection and enlarging the off-diagonal color sum to the full color sum shows that the mixed diagonal–orbit contributions, with both orders counted, are at most \(36N(N-1)/\rho^2\). Similarly the orbit–orbit contribution is at most \(2N^2(N-1)/\rho^2\). The diagonal–diagonal contribution vanishes. Hence

\[
\boxed{
|\mathrm{II}(D)|^2
\le\frac{2N(N-1)(N+18)}{\rho^2}
\le\frac{40}{3}\frac{Nd}{\rho^2}.
}
\tag{22}
\]

For the final inequality, \(2(N+18)/(N+1)\le40/3\) for \(N\ge2\). This calculation bounds the complete Hilbert–Schmidt sum over tangent pairs and introduces no hidden dependence on the largest root frequency.

On the cone \(a\le\rho/32\), (21) permits \(\kappa=5/16\). Combining (17) and (22) gives

\[
\boxed{
V_J\ge-\frac{2560}{363}\frac d{\rho^2}
\ge-8\frac d{\rho^2}.
}
\tag{23}
\]

The first numerical constant is \((40/3)/(4(1-5/16)^2)\). Therefore the actual physical form on an injective regular normal tube contained in the operator-norm cone satisfies the simplified all-state comparison

\[
\boxed{
q_{N,m}^{\rm tube}[J^{-1/2}u]
\ge q_{\rm hor}[u]
+\int\left\langle u,\tfrac14H_{\rm fast}^{(0)}(p)u\right\rangle_y
\,d\mathrm{vol}_M(p)
+\int M_m(p+Y)|u|^2
-\int\frac{986d}{\rho(p)^2}|u|^2.
}
\tag{24}
\]

Here \(978\) is the frozen-fiber cost and \(8\) bounds the geometric cost. If the base region has \(\rho(p)\ge\rho_0>0\), the negative term is bounded by \(986d/\rho_0^2\), and the closed-form passage described above applies with a uniform lower bound. Neither (21) nor (24) supplies global injectivity or an estimate at a collision where \(\rho=0\). The horizontal square in (24) is precisely (14), including (12) and any connection (19); it is not an assumed unitary connection after Jacobian flattening.
