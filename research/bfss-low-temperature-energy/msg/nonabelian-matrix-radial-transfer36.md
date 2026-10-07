# Matrix radial transfer for a multiplicity-two block

Adding the same positive number to the three singular values of a real \(\nu\times3\) matrix gives an exact half-density isometry that contracts the complete Euclidean kinetic form when \(\nu\ge6\), including every angular direction. For \(\nu\ge9\), a matrix Hardy estimate controls the complete conjugated normal connection with constant \(53\). Combined with a cross-block radial shift and the separately proved canonical geometry, this gives actual physical transport on a \(\mathbb C\oplus M_2\) tube and an unordered five-abelian-block companion. Their common inner-union budget retains every strong-gap, rank-cap, frame-gap, and Young parameter. For fixed strong gap and smaller total rank at most \(N^{5/12}\), the full canonical tube union has original same-temperature growing-charge heat cost \(O(N^{2-1/324}\sqrt{\log N})=o(N^2)\).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. Root requested the singular-value shift and identified the possible negative real-root terms that prevent inferring kinetic contraction from the derivative alone. Lacia and root independently derived the complete half-density potential and its sign. The same existing focused reviewer independently checked the flat mechanism, ordinary form closure, matrix Hardy estimate, full connection row, and physical weak normalization. Root supplied the combined four-dimensional weak-form estimate; root and the author separately checked the full physical shape and Jacobian. The author read the complete new nonabelian normal-tube proof and the complete shrinking fourth-gap heat input before incorporating them. The author, root, and the same reviewer then each read the complete source, including all 46 displays, the gap-explicit physical appendix, and the five-block companion; all passed with no outstanding correction. The reviewer also read the complete new geometry proof and checked the shrinking fourth-gap input. The sole full-file [review](nonabelian-matrix-radial-transfer-review36.md) records these checks. This records shared development without claiming blind discovery.

## Flat statement

Let \(\nu\ge6\), \(a>0\), and let \(\mathcal K\) be any finite-dimensional coefficient Hilbert space. Equip \(\mathbb R^{\nu\times3}\) with the real Frobenius metric. Write \(\mathcal D\) for its full-column-rank open set. For \(Y\in\mathcal D\), set

\[
\begin{gathered}
G=Y^TY>0,\qquad P(Y)=YG^{-1/2},\qquad P(Y)^TP(Y)=I_3,\\
F_a(Y)=Y+aP(Y),\qquad
\sigma_i(F_a(Y))=\sigma_i(Y)+a,\qquad i=1,2,3,\\
\mathcal D_a=\{Z:\sigma_{\min}(Z)>a\},\qquad
F_a^{-1}(Z)=Z-aP(Z),\\
J_a(Y)=\det DF_a(Y)
=\prod_{i=1}^3\left(\frac{\sigma_i+a}{\sigma_i}\right)^{\nu-3}
\prod_{i<j}\frac{\sigma_i+\sigma_j+2a}{\sigma_i+\sigma_j}.
\end{gathered}
\tag{1}
\]

The unordered singular values in this formula are positive. The polar factor, \(F_a\), and \(J_a\) are smooth across all positive singular-value collisions. The map is a global diffeomorphism from \(\mathcal D\) onto \(\mathcal D_a\).

For an arbitrary open set \(\Omega\subset\mathbb R^{\nu\times3}\), put \(\Omega_a=F_a(\Omega\cap\mathcal D)\). Define the transformed function on this image by its half-density and extend it by zero outside the image. Then

\[
\begin{gathered}
(U_af)(F_a(Y))=J_a(Y)^{-1/2}f(Y),\\
\|U_af\|_{L^2(\Omega_a;\mathcal K)}
=\|f\|_{L^2(\Omega;\mathcal K)},\\
U_a:H_0^1(\Omega;\mathcal K)\longrightarrow H_0^1(\Omega_a;\mathcal K),
\qquad
\int_{\Omega_a}|\nabla U_af|^2\le\int_\Omega|\nabla f|^2.
\end{gathered}
\tag{2}
\]

Both Sobolev spaces have their ordinary Euclidean Dirichlet meaning. In particular, when \(\Omega\) is the full matrix space, this is a contraction from its full \(H^1\) domain into \(H_0^1(\mathcal D_a)\). Multiplication of both kinetic forms by the original physical coefficient \(1/(2N)\) preserves the inequality; the ambient rank \(N\) is independent of the row dimension \(\nu\).

The map and its density are \(O(\nu)\times O(3)\)-equivariant. Its displacement and radius change are

\[
|F_a(Y)-Y|=\sqrt3a,\qquad
|F_a(Y)|^2-|Y|^2
=2a\operatorname{Tr}\sqrt G+3a^2
\le2\sqrt3a|Y|+3a^2.
\tag{3}
\]

No singular-vector frame is retained as a physical label.

## Derivative and complete kinetic identity

By orthogonal equivariance, work at \(Y=(\Sigma,0)^T\), where \(\Sigma=\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)\). Write a variation as \(H=(A,B)^T\), with \(A\) a real \(3\times3\) matrix and \(B\) a real \((\nu-3)\times3\) matrix. Differentiating \(Y=P\sqrt G\), with the polar orthonormality constraint, gives

\[
\begin{gathered}
(DP(Y)[H])_{ij}=\frac{A_{ij}-A_{ji}}{\sigma_i+\sigma_j},
\quad 1\le i,j\le3,\qquad
(DP(Y)[H])_{\ell i}=\frac{B_{\ell-3,i}}{\sigma_i},
\quad \ell>3,\\
DF_a=I+a\,DP(Y).
\end{gathered}
\tag{4}
\]

Thus \(DF_a\) is self-adjoint and its eigenvalues, with all real ambient directions counted, are

\[
\begin{array}{c|c|c}
\text{variation}&\text{multiplicity}&DF_a\text{ eigenvalue}\\ \hline
A=A^T&6&1\\
A_{ij}=-A_{ji},\ i<j&3&1+2a/(\sigma_i+\sigma_j)\\
B_{ri},\ 1\le r\le\nu-3&3(\nu-3)&1+a/\sigma_i
\end{array}
\qquad
DF_a\ge I,\qquad \|(DF_a)^{-1}\|\le1.
\tag{5}
\]

This proves the determinant in (1). The six symmetric directions include the three difference-root angular directions at distinct singular values; their scale does not change under the common shift. The sum-root and lower Stiefel directions expand. Formula (4) remains regular when positive singular values coincide.

Put \(\ell=\log J_a\). Since \(\ell\) depends only on the singular values, its gradient is an upper symmetric variation, and \(DF_a\nabla\ell=\nabla\ell\). For a smooth compactly supported \(\mathcal K\)-valued \(f\) inside \(\Omega\cap\mathcal D\), change of variables and integration by parts give the exact full kinetic identity

\[
\begin{aligned}
\int_{\Omega_a}|\nabla U_af|^2
&=\int_\Omega
\left|(DF_a)^{-1}
\left(\nabla f-\tfrac12f\nabla\ell\right)\right|^2\\
&=\int_\Omega\langle\nabla f,(DF_a)^{-2}\nabla f\rangle
+\int_\Omega C_a(Y)|f|^2,\\
C_a&=\tfrac12\Delta_Y\ell+\tfrac14|\nabla_Y\ell|^2.
\end{aligned}
\tag{6}
\]

The cross term is the real inner product when the coefficient space is complex. The equality uses \(DF_a\nabla\ell=\nabla\ell\), not an estimate on this drift. Consequently the derivative contraction in (5) alone does not prove (2); the sign of \(C_a\) is required.

## Exact potential and its sign

On a chamber of positive distinct singular values, the singular-value density and the radial part of the Euclidean Laplacian are

\[
\begin{gathered}
w(\sigma)=\prod_i\sigma_i^{\nu-3}
\prod_{i<j}|\sigma_i^2-\sigma_j^2|,\qquad
\Delta_{\rm rad}=\sum_i\partial_i^2+
\nabla\log w\cdot\nabla,\\
\ell(\sigma)=\log w(\sigma+a\mathbf1)-\log w(\sigma),\\
V_w=\tfrac12\sum_i\partial_i^2\log w
+\tfrac14|\nabla\log w|^2,\qquad
C_a=V_w(\sigma+a\mathbf1)-V_w(\sigma).
\end{gathered}
\tag{7}
\]

For completeness, the density follows directly from the orbit differential. The paired left and right rotations in each \(i,j\) plane have metric factors \(\sigma_i-\sigma_j\) and \(\sigma_i+\sigma_j\); each of the \(\nu-3\) additional left rotations in column \(i\) has factor \(\sigma_i\). The three diagonal singular variations are orthonormal and orthogonal to these orbit directions. Their volume product is \(w\), and its divergence gives the radial Laplacian in (7). Only this action on the scalar function \(\ell\) is used; \(f\) itself is not assumed invariant under either orthogonal group.

Writing \(\alpha=\nu-3\), direct differentiation gives

\[
\begin{gathered}
\partial_i\log w=\frac{\alpha}{\sigma_i}
+\sum_{j\ne i}\left(\frac1{\sigma_i-\sigma_j}
+\frac1{\sigma_i+\sigma_j}\right),\\
\boxed{\displaystyle
V_w=
\frac{(\nu-3)(\nu-5)}4\sum_i\frac1{\sigma_i^2}
-\frac12\sum_{i<j}
\left[\frac1{(\sigma_i-\sigma_j)^2}
+\frac1{(\sigma_i+\sigma_j)^2}\right].}
\end{gathered}
\tag{8}
\]

All cross terms have been included. The short-root and pair-root cross terms cancel between \(i,j\). The remaining three-index terms cancel through

\[
\frac1{x_i-x_j}+\frac1{x_j-x_i}=0,\qquad
\sum_{i=1}^3
\frac{x_i}{(x_i-x_j)(x_i-x_k)}=0,
\quad x_i=\sigma_i^2,\quad\{i,j,k\}=\{1,2,3\}.
\tag{9}
\]

For each pair, its two squared-root contributions in \(|\nabla\log w|^2/4\) are \(+\tfrac12[(\sigma_i-\sigma_j)^{-2}+(\sigma_i+\sigma_j)^{-2}]\); the Laplacian contribution is minus one times that bracket. This explains the negative real-root coefficients in (8).

Define \(f_a(x)=x^{-2}-(x+a)^{-2}\), for \(x>0\), and \(A_\nu=(\nu-3)(\nu-5)/4\). The difference-root terms in (8) are unchanged by the common translation. The exact remaining potential is

\[
\boxed{\displaystyle
C_a(\sigma)=
-A_\nu\sum_i f_a(\sigma_i)
+\frac12\sum_{i<j}f_{2a}(\sigma_i+\sigma_j).}
\tag{10}
\]

The second term is positive. It is the precise cost that would be missed by inferring contraction solely from \(DF_a\ge I\). The function \(f_a\) is positive and convex because \(f_a''(x)=6[x^{-4}-(x+a)^{-4}]>0\). Hence

\[
\begin{gathered}
f_{2a}(x+y)=\frac14f_a\!\left(\frac{x+y}{2}\right)
\le\frac18\bigl[f_a(x)+f_a(y)\bigr],\\
C_a\le-\left(A_\nu-\frac18\right)\sum_i f_a(\sigma_i)
\le0\qquad(\nu\ge6).
\end{gathered}
\tag{11}
\]

Each index occurs in two of the three pairs, giving the coefficient \(1/8\). At \(\nu=6\), \(A_\nu=3/4\), and it increases thereafter. Equations (5), (6), and (11) prove full kinetic contraction on the regular compact core.

## Collision and rank boundary

The polar factor \(Y(Y^TY)^{-1/2}\) is real analytic wherever \(Y^TY\) is positive definite. Therefore \(F_a\), \(DF_a\), \(J_a\), and \(\ell\) are smooth at every positive singular-value collision. The apparent difference-root poles in (8) cancel exactly in (10). The latter formula is continuous on all of \(\mathcal D\). Since (6) is an ordinary Cartesian integration-by-parts identity, it extends across these collisions without removing their loci or imposing a collision boundary.

The rank-deficient set has a different role. The rank-\(r\) stratum of real \(\nu\times3\) matrices has dimension \(r(\nu+3-r)\); thus the entire set of rank at most two has codimension \(\nu-2>2\) for \(\nu\ge6\). Each smooth stratum admits a countable cover by compact coordinate pieces of codimension greater than two, each of zero local \(H^1\) capacity. Countable subadditivity, including the lower-rank strata, gives zero local capacity for the whole deficient set.

It follows that compact smooth functions avoiding this set are dense in \(H_0^1(\Omega;\mathcal K)\). Their images under \(U_a\) are compact smooth functions in \(\Omega_a\). The exact \(L^2\) isometry and kinetic contraction make these images Cauchy in the ordinary target \(H^1\) norm, so their limit lies in \(H_0^1(\Omega_a;\mathcal K)\). Its \(L^2\) limit is exactly the half-density function in (2). This proves the asserted domain statement and ordinary zero extension into the full ambient matrix space. In particular the translated boundary \(\sigma_{\min}=a\) acquires the required zero trace through form closure. No rank-uniform capacity constant is needed.

## Matrix Hardy estimate

For the connection estimate, consider \(\nu>4\). On \(\mathcal D\), the real matrix vector field \(\mathcal V(Y)=YG^{-1}\) satisfies

\[
|\mathcal V|^2=\operatorname{Tr}G^{-1},\qquad
\operatorname{div}\mathcal V=(\nu-4)\operatorname{Tr}G^{-1}.
\tag{12}
\]

To verify the divergence, the derivative of \(Y\) contributes \(\nu\operatorname{Tr}G^{-1}\). Differentiating the two appearances of \(Y\) in \(G=Y^TY\) contributes respectively \(-\operatorname{Tr}G^{-1}\) and \(-3\operatorname{Tr}G^{-1}\). Integration by parts against \(|u|^2\), followed by Cauchy--Schwarz, yields

\[
\begin{gathered}
(\nu-4)\int\operatorname{Tr}G^{-1}|u|^2
\le2\left(\int\operatorname{Tr}G^{-1}|u|^2\right)^{1/2}
\left(\int|\nabla_Yu|^2\right)^{1/2},\\
\boxed{\displaystyle
\int\operatorname{Tr}G^{-1}|u|^2
\le\frac4{(\nu-4)^2}\int|\nabla_Yu|^2.}
\end{gathered}
\tag{13}
\]

The proof first uses compact smooth functions away from rank deficiency. Its codimension \(\nu-2\) is greater than two for every integer \(\nu>4\), so the same zero-capacity approximation and Fatou's lemma extend (13) to every ordinary \(H_0^1\) source domain, including its full coefficient space.

Write \(Z=-\nabla_Y\ell\). In singular coordinates it has only symmetric radial components, with

\[
\begin{gathered}
Z_i=\frac{(\nu-3)a}{\sigma_i(\sigma_i+a)}
+\sum_{j\ne i}\frac{2a}
{(\sigma_i+\sigma_j)(\sigma_i+\sigma_j+2a)}
\le\frac{\nu-1}{\sigma_i},\\
|Z|^2\le(\nu-1)^2\operatorname{Tr}G^{-1},\qquad
\int|Z|^2|u|^2
\le\frac{4(\nu-1)^2}{(\nu-4)^2}\int|\nabla_Yu|^2
\le\frac{256}{25}\int|\nabla_Yu|^2
\quad(\nu\ge9).
\end{gathered}
\tag{14}
\]

The final ratio decreases with \(\nu>4\) and takes its maximum in the stated range at \(\nu=9\). This controls the complete half-density gradient without a column or orbit count.

## Conditional normal connection

The next assertion is local to an actual normal fiber identified isometrically with \(\mathbb R^{\nu\times3}\), \(\nu\ge9\). Assume this fiber lies in the original tuple space, with orthogonal normal projection \(\Pi\), and that its orbit connection is \(A_l=\Pi\operatorname{ad}_{K_l}\Pi\). The commutator acts on every tuple component and is skew-adjoint for anti-Hermitian \(K_l\). Require the complete generator-row bound

\[
\left\|\sum_l c_lK_l\right\|_{\rm HS}
\le g^{-1/2}|c|,\qquad
\|[K,W]\|_{\rm HS}\le2\|K\|_{\rm HS}|W|,
\qquad
A_l=\Pi\operatorname{ad}_{K_l}\Pi.
\tag{15}
\]

For example, if the actual cross-orbit Gram operator is \(\Gamma\ge gI\), the generators of an orthonormal orbit basis are \(K_l=\Gamma^{-1/2}e_l\), which gives (15). This is a hypothesis about the actual connection, not a consequence of the flat contraction theorem.

Use local fiber frames in which \(F_a\) has the formula (1), and the horizontal derivative is \(\mathcal H_l=\partial_l-(A_lY)\cdot\nabla_Y\). Orthogonal row transport and \(O(3)\) column transport commute with \(F_a\) and its half-density, so they contribute no conjugation error. For the remaining orbit directions let \(D_F=(DF_a)^{-1}\), assume the source has \(|Y|<R\), and put \(\sigma=R+\sqrt3a\). Exact half-density conjugation gives

\[
\begin{gathered}
v_l=D_FA_lF_a-A_lY,\qquad
U_a^{-1}\mathcal H'_lU_a-\mathcal H_l
=-\left(v_l\cdot\nabla_Y+\tfrac12\operatorname{div}v_l\right),\\
\operatorname{div}(J_aD_FA_lF_a)=0,\qquad
\operatorname{div}(A_lY)=0,\qquad
\tfrac12\operatorname{div}v_l
=\tfrac12\langle Z,[K_l,F_a]\rangle.
\end{gathered}
\tag{16}
\]

The middle identity is the divergence change-of-variables formula applied to the divergence-free target field \(A_lZ_{\rm target}\). For the last identity, it gives \(\operatorname{div}v_l=-\langle D_FA_lF_a,\nabla\ell\rangle\). Self-adjointness of \(D_F\), the identity \(D_F\nabla\ell=\nabla\ell\), and normality of \(Z\) remove both the inverse derivative and \(\Pi\) in this pairing. No preservation of singular values by \(A_l\) is assumed.

The complete rows are bounded by

\[
\begin{gathered}
\sum_l|v_l\cdot\nabla_Yu|^2
\le\frac{16\sigma^2}{g}|\nabla_Yu|^2,\\
\sum_l\left|\tfrac12\operatorname{div}v_l\right|^2
\le\frac{\sigma^2}{g}|Z|^2.
\end{gathered}
\tag{17}
\]

Indeed the map \(c\mapsto\sum_lc_lv_l\) has norm at most \(2(|F_a|+|Y|)/\sqrt g\le4\sigma/\sqrt g\). Duality proves the first complete row. For the second, \(c\mapsto\frac12\langle Z,[\sum_lc_lK_l,F_a]\rangle\) has norm at most \(|Z||F_a|/\sqrt g\). These are single operator-row estimates; summing separate generator norms would introduce an unnecessary dimension factor.

Combining (14), (17), and the squared two-term inequality, with the original ambient kinetic normalization, gives

\[
\begin{gathered}
T_{\rm vert}[u]=\frac1{2N}\int|\nabla_Yu|^2,\\
\boxed{\displaystyle
\frac1{2N}\sum_l
\left\|\left(v_l\cdot\nabla_Y+
\tfrac12\operatorname{div}v_l\right)u\right\|_2^2
\le\frac{1312}{25}\frac{\sigma^2}{g}T_{\rm vert}[u]
\le53\frac{\sigma^2}{g}T_{\rm vert}[u].}
\end{gathered}
\tag{18}
\]

Here \(1312/25<53\). The bound includes the entire first-order and amplitude correction for arbitrary full-Fock and external-carrier coefficients. The estimate extends through ordinary form closure by (13)--(14). It is a bound for the connection correction; a physical tubular kinetic comparison would still require its actual horizontal metric and Jacobian drifts.

## Physical weak inertia

Consider an isolated multiplicity-two block of total size \(N=2d\), with \(B=A\otimes I_2\), where \(A\) is an irreducible nine-tuple of traceless Hermitian \(d\times d\) matrices. Let \(\mathcal B\) be the stratum of all such tuples and their \(SU(N)\) conjugates. Let \(s_a=\sigma_a/\sqrt2\) be a trace-orthonormal Pauli basis, so \([s_a,s_b]=i\sqrt2\epsilon_{abc}s_c\). The [actual normal structure](nonabelian-double-block-suppression34.md#physical-stratum-and-normal-space) is

\[
\begin{gathered}
V_A=\left\{(Y_I)_I\in\operatorname{Herm}(d)^9:
\sum_I[A_I,Y_I]=0\right\},\qquad
\nu=\dim_{\mathbb R}V_A=8d^2+1\ge9,\\
N_B\mathcal B=V_A\otimes\mathbb R^3,\qquad
Y=\sum_{a=1}^3Y^a\otimes s_a,\qquad
G_{ab}=\sum_I\operatorname{Tr}_d(Y_I^aY_I^b),\\
t_a=\frac{I_d}{\sqrt d}\otimes s_a,\qquad
\|t_a\|_{\rm HS}=1,\qquad \|t_a\|_{\rm op}=N^{-1/2}.
\end{gathered}
\tag{19}
\]

The constraint divergence has rank \(d^2-1\) because its adjoint kernel is the scalar commutant, proving the dimension. Identity components in \(V_A\) are included. For \(d=1\), this is the nine-dimensional unconstrained column space.

Choose any orthonormal real basis of \(V_A\) to identify its three columns with a \(\nu\times3\) matrix. The shift multiplies these columns by \(I+aG^{-1/2}\), so every new column remains in \(V_A\). Thus it preserves true normality. Changing the orthonormal row basis or the Pauli basis leaves the map intrinsic. Block transport acts identically on the three copies of \(V_A\), and the stabilizer acts by an orthogonal adjoint rotation of the three columns, both covered by the equivariance above.

On the three-dimensional commutant space \(\mathcal C_0=\operatorname{span}\{t_a\}\), the exact weak diagonal is

\[
\begin{gathered}
Q_Y=\frac4N\bigl(\operatorname{Tr}G\,I_3-G\bigr),\qquad
G_F=(\sqrt G+aI_3)^2,\\
Q_{F_a(Y)}-Q_Y=
\frac{8a}{N}\bigl(\operatorname{Tr}\sqrt G\,I_3-\sqrt G\bigr)
+\frac{8a^2}{N}I_3,\\
\boxed{\displaystyle Q_{F_a(Y)}>\frac{8a^2}{N}I_3
\quad(Y\in\mathcal D).}
\end{gathered}
\tag{20}
\]

The Pauli commutator normalization in (19) gives the factor \(4/N\). Equivalently, the smallest eigenvalue of \(Q_F\) is \(4/N\) times the sum of the two smallest \((\sigma_i+a)^2\). Full rank makes the inequality strict. The bound persists as the unshifted Gram matrix approaches rank one or two. The ordinary source form domain retains those loci by the capacity argument; no pointwise extension of the polar map onto rank deficiency is asserted.

For an actual full-inertia conclusion, also assume the strong complement of \(\mathcal I_B\) satisfies \(\mathcal I_B|_{\mathcal C_0^\perp}\ge gI\). If \(W\) is a true normal displacement and \(|W|<2\sqrt g/1024\), normality gives \(\mathcal I_{B+W}t=\mathcal I_Wt\) for every \(t\in\mathcal C_0\). Consequently the weak-to-strong column \(M\) and the strong diagonal satisfy

\[
\begin{gathered}
M^*M\le4|W|^2Q_W,\qquad
\mathcal I_{B+W}|_{\mathcal C_0^\perp}
\ge(\sqrt g-2|W|)^2I,\\
\mathcal I_{B+W}\ge
\begin{pmatrix}Q_W/2&0\\0&(g/4)I\end{pmatrix},\\
|F_a(Y)|<2\sqrt g/1024,\qquad
\frac{4a^2}{N}<\frac g4
\quad\Longrightarrow\quad
\boxed{\displaystyle
\lambda_1(\mathcal I_{B+F_a(Y)})>\frac{4a^2}{N}.}
\end{gathered}
\tag{21}
\]

To verify the first bound, \(\|\mathcal I_Wt\|\le2|W|\|L_Wt\|\), with \(L_Wt=(i[t,W_I])_I\). The strong diagonal follows from the triangle inequality for \(L_B+L_W\). Young's inequality spends half the weak form and at most \(8|W|^2\) of the strong diagonal, leaving \(g/4\) on this cone. The last line uses \(W=F_a(Y)\), which is still true normal. If the strong complement is zero-dimensional, its inequalities are vacuous and the weak bound alone proves the conclusion.

For a multiplicity-two child of size \(M=2d\) inside an ambient rank \(N\), the normalized embedded generators and internal weak form are instead

\[
\begin{gathered}
\widetilde t_a=
\left(\frac{I_d}{\sqrt d}\otimes s_a\right)\oplus0,\qquad
\|\widetilde t_a\|_{\rm HS}=1,\qquad
\|\widetilde t_a\|_{\rm op}=M^{-1/2},\\
Q_Y^{\rm internal}
=\frac4M\bigl(\operatorname{Tr}G\,I_3-G\bigr),\qquad
Q_{F_a(Y)}^{\rm internal}>\frac{8a^2}{M}I_3,\qquad
T_{\rm ambient}=-\frac{\Delta_X}{2N}.
\end{gathered}
\tag{22}
\]

The normalization is in the ambient Hilbert--Schmidt metric. Only the internal weak formula uses \(M\); the physical kinetic coefficient retains \(N\). The child component proportional to \(I_2\) commutes with these generators, while cross-block commutators are orthogonal to the internal ones and add nonnegative energy. That observation alone does not control mixing with an additional weak generator. The next conditional product construction supplies the required estimate for the relative scalar of a \(\mathbb C\oplus M_2\) commutant.

## Conditional embedded product

Let \(N=n+M\), \(n\ge1\), \(M=2d\ge2\), and suppose
\(B=B_0\oplus(A\otimes I_2)\) has full commutant exactly \(\mathbb C\oplus M_2\). Its traceless commutant \(\mathcal C_0\) has real dimension four. Assume the actual strong complement has gap at least \(g>0\), and use the actual orthogonal normal decomposition

\[
\begin{gathered}
\mathcal I_B|_{\mathcal C_0^\perp}\ge gI,\qquad
N_B\mathcal B=
\mathcal E_{\rm cross}\oplus(V_A\otimes\mathbb R^3),\\
D_{\rm cross}:=\dim_{\mathbb R}\mathcal E_{\rm cross}=16nM\ge32,
\qquad \nu=\dim_{\mathbb R}V_A=8d^2+1\ge9,\\
Y=(Y_{\rm cross},Y_{\rm int}),\qquad
r=|Y_{\rm cross}|,\quad G=Y_{\rm int}^TY_{\rm int},\quad
\rho^2=r^2+\operatorname{Tr}G.
\end{gathered}
\tag{23}
\]

Here the cross constraint is \(\sum_I[B_I,Y_{{\rm cross},I}]=0\), and the internal constraint is the one in (19). Orthogonality of matrix blocks separates these constraints. The cross divergence has full real rank \(2nM\) by the strong gap, leaving \(18nM-2nM=16nM\) normal dimensions. The internal dimension is as in (19). Individual block centers do not alter these commutator constraints.

This is a pointwise normal-fiber setup. Any use of the following construction as a physical normal-bundle map also requires a compatible actual local chart and, for the connection estimate, the complete row hypothesis (15). No global injectivity or nearest-base assertion is part of the hypothesis verification here.

On \(r>0\) and \(\operatorname{rank}Y_{\rm int}=3\), define the product map

\[
\begin{gathered}
\mathcal F_a(Y)=
\left((r+a)\frac{Y_{\rm cross}}r,\ F_a(Y_{\rm int})\right),\qquad
\mathcal J_a=
\left(\frac{r+a}{r}\right)^{D_{\rm cross}-1}J_a(Y_{\rm int}),\\
|\mathcal F_a(Y)-Y|=2a,\qquad
|\mathcal F_a(Y)|^2-|Y|^2
=2a\left(r+\operatorname{Tr}\sqrt G\right)+4a^2
\le4a\rho+4a^2.
\end{gathered}
\tag{24}
\]

The cross part preserves its linear true-normal constraint, and the internal part preserves \(V_A\), so the product preserves full true normality. Its exact product half-density isometry \(\mathcal U_a\) contracts the entire flat normal kinetic form. Indeed the scalar cross radial factor has potential
\(- (D_{\rm cross}-1)(D_{\rm cross}-3)f_a(r)/4\le0\), and the internal factor has (10)--(11). Their inverse derivatives contract, and their potentials add. The cross origin and the internal rank-deficient set both have zero local \(H^1\) capacity. Product approximation therefore gives the same ordinary source and zero-extension target domains as in (2), without removing a boundary at either defect.

For the complete connection, the integrated square of the cross logarithmic density gradient is bounded by \(225/49\) times the cross gradient form, using the scalar Hardy inequality in dimension \(D_{\rm cross}\ge16\). The internal coefficient is \(256/25\) by (14). The full gradient uses the maximum of these constants, because the two fiber gradients are orthogonal. Hence, whenever the complete connection and generator row satisfy (15), the argument (16)--(18) applies even when the orbit connection mixes the two factors. With \(\sigma=R+2a\), it gives

\[
\begin{gathered}
\int|\nabla_Y\log\mathcal J_a|^2|u|^2
\le\frac{256}{25}\int|\nabla_Yu|^2,\qquad
\int|\nabla_Y\mathcal U_au|^2\le\int|\nabla_Yu|^2,\\
\frac1{2N}\sum_l
\left\|(\mathcal U_a^{-1}\mathcal H_l'\mathcal U_a-\mathcal H_l)u\right\|_2^2
\le53\frac{(R+2a)^2}{g}T_{\rm vert}[u],
\qquad |Y|<R.
\end{gathered}
\tag{25}
\]

As before, compatible block transport and stabilizer rotations commute with the product map. Equation (25) does not replace the actual tubular metric or Jacobian calculation.

The combined weak form can be controlled without an upper bound on \((r+a)/a\). Define the unit relative scalar

\[
\begin{gathered}
t_0=\operatorname{diag}
\left(\sqrt{\frac{M}{nN}}I_n,\,
-\sqrt{\frac{n}{MN}}I_M\right),\qquad
t=xt_0+u,\quad u=\sum_{a=1}^3u_a\widetilde t_a,\\
\|t\|_{\rm HS}^2=x^2+|u|^2,\qquad
\|u\|_{\rm op}=\frac{|u|}{\sqrt M},\qquad
\Delta_0=\sqrt{\frac{N}{nM}}\ge M^{-1/2},\\
E_{\rm cross}:=\|L_{\mathcal F_a(Y)_{\rm cross}}t\|^2
\ge\frac{(r+a)^2}{M}(|x|-|u|)_+^2,\qquad
E_{\rm int}:=\|L_{F_a(Y_{\rm int})}u\|^2
\ge\frac{8a^2}{M}|u|^2.
\end{gathered}
\tag{26}
\]

The last inequality is strict when \(u\ne0\). The cross estimate is the reverse triangle inequality: the relative scalar contributes \(|x|\Delta_0(r+a)\), and right multiplication by \(u\) has norm at most \((r+a)|u|/\sqrt M\). Internal and cross commutators occupy orthogonal matrix blocks, while \(t_0\) commutes with the internal displacement.

Put \(r'=r+a>a\). The cross estimate also gives \(|x|\le\sqrt M\,\sqrt{E_{\rm cross}}/r'+|u|\). Therefore

\[
\begin{gathered}
x^2+|u|^2
\le\frac{2M}{r'^2}E_{\rm cross}+3|u|^2
\le\frac{2M}{r'^2}E_{\rm cross}
+\frac{3M}{8a^2}E_{\rm int}
\le\frac{2M}{a^2}(E_{\rm cross}+E_{\rm int}),\\
\boxed{\displaystyle
Q_{\mathcal F_a(Y)}>\frac{a^2}{2M}I_{\mathcal C_0}.}
\end{gathered}
\tag{27}
\]

For a nonzero \(t\), the last comparison is strict: if \(E_{\rm cross}>0\), use \(r'>a\); if it vanishes, then \(u\ne0\) and the coefficient \(3/8<2\) is strict. Thus (27) controls the entire four-dimensional weak form, including its mixed central and internal entries.

Before transfer, the \(t_0\) test alone contributes \(\Delta_0^2r^2\ge r^2/M\) to the weak trace, and the three internal generator tests contribute \(8\operatorname{Tr}G/M\) from the internal displacement. Cross contributions to those latter tests are nonnegative. Applying the actual true-normal Schur estimate gives

\[
\begin{gathered}
\operatorname{Tr}_{\mathcal C_0}Q_Y
\ge\frac{r^2+8\operatorname{Tr}G}{M}
\ge\frac{\rho^2}{M},\\
|Y|<2\sqrt g/1024
\quad\Longrightarrow\quad
\lambda_4(\mathcal I_{B+Y})\ge
\frac{\operatorname{Tr}_{\mathcal C_0}Q_Y}{8}
\ge\frac{\rho^2}{8M},\\
|\mathcal F_a(Y)|<2\sqrt g/1024,\qquad
\frac{a^2}{4M}<\frac g4
\quad\Longrightarrow\quad
\boxed{\displaystyle
\lambda_1(\mathcal I_{B+\mathcal F_a(Y)})>
\frac{a^2}{4M}.}
\end{gathered}
\tag{28}
\]

For the second line, \(Q_Y\le4\rho^2I\) places all four eigenvalues of \(Q_Y/2\) below \(g/4\) on the stated cone. The fourth eigenvalue of the Schur lower operator is therefore \(\lambda_{\max}(Q_Y)/2\), at least \(\operatorname{Tr}Q_Y/8\). The last line uses (27) and the same strong block. These pointwise weak estimates do not construct a canonical nonabelian base or a globally single-valued physical transfer.

## Canonical physical tube

The separate [nonabelian normal-tube theorem](nonabelian-normal-tube36.md) now supplies the canonical geometry required above. We combine it with an abelian five-block companion and keep every parameter dependence explicit. Let \(g>0\), \(2\le Q<N/2\), and let \(\mathcal B_N(g,Q)\) be the disjoint union of the following regular bases:

\[
\begin{gathered}
\begin{array}{ll}
\operatorname{Comm}(B)=\mathbb C\oplus M_2:
&B\simeq B_0\oplus(A\otimes I_2),\
q=M=2d\le Q,\ n=N-M,\\
\operatorname{Comm}(B)=\mathbb C^5:
&(n_0,n_1,n_2,n_3,n_4)=(N-k,n_1,n_2,n_3,n_4),\
q=k=\sum_{i=1}^4n_i\le Q,
\end{array}\\
\lambda_5(\mathcal I_B)>g,\qquad
r_0=2^{-20}\sqrt g,\qquad
\Omega_-=\{B+Y:B\in\mathcal B_N(g,Q),\ Y\in N_B\mathcal B_N,\ |Y|<r_0\},\\
\Omega_+=\{B+Y:B\in\mathcal B_N(g,Q),\ Y\in N_B\mathcal B_N,\ |Y|<2r_0\}.
\end{gathered}
\tag{29}
\]

Every block rank is positive. The abelian smaller blocks are unordered, including exchanges of equal ranks. The largest block is intrinsic because \(q<N/2\). For the nonabelian type, its scalar and matrix summands are intrinsic algebraic types; no Pauli or matrix-unit frame is selected.

For \(\mathbb C\oplus M_2\), the cited theorem gives a smooth globally injective normal map up to radius \(2^{-16}\sqrt g\), with a gauge-equivariant inverse and the base as the unique nearest point in the entire closed type locus, across all rank types. For \(\mathbb C^5\), the [general-block theorem](three-block-inertia-rounding26.md#general-block-count) gives the corresponding statement up to radius \(\sqrt g/100\). The nonabelian theorem also proves that a base of its type with gap at least \(g\) has distance at least \(\sqrt g/250\) from every tuple admitting four orthogonal nonzero commuting projections. Thus the two enlarged tubes in (29) are disjoint, since \(4r_0<\sqrt g/250\). Both inverse maps therefore assemble into one smooth inverse on \(\Omega_+\).

The following physical estimates hold separately on each rank component and then on their entire disjoint union. Let \(L\) be the real space of trace-constrained fixed-algebra tuple variations. In the nonabelian block frame, \(L\) consists of \(H_0\oplus(H_1\otimes I_2)\), and the horizontal color generators are
\(\mathfrak m=\mathfrak m_{\rm cross}\oplus(\mathfrak{su}(d)\otimes\mathfrak{su}(2))\), written anti-Hermitian with the equivalent Hermitian tensor convention. In the abelian frame, \(L\) is the full block-diagonal tuple space and \(\mathfrak m\) consists of all cross generators. With \(O_ZK=([K,Z_I])_I\), put \(\Gamma=O_B^*O_B|_{\mathfrak m}\). Then

\[
\begin{gathered}
T_B\mathcal B_N=L\oplus O_B\mathfrak m,\qquad
\Gamma\ge gI,\qquad
\mathcal R:=\operatorname{Tr}_{\mathfrak m}\Gamma^{-1}\le\frac{2Nq}{g},\\
\begin{array}{c|c|c}
\text{type}&\dim_{\mathbb R}\mathfrak m&D:=\dim_{\mathbb R}N_B\mathcal B_N\\ \hline
\mathbb C\oplus M_2&2(N-q)q+3(q^2/4-1)&16(N-q)q+6q^2+3\\
\mathbb C^5&2\sum_{i<j}n_in_j&16\sum_{i<j}n_in_j
\end{array}\\
\dim_{\mathbb R}\mathfrak m\le2Nq,\qquad D\le16Nq,\qquad
s_0:=\sup_{|Y|<2r_0}\|S_Y\|
\le2^{14}(2r_0)/\sqrt g=\frac1{32}<\frac14.
\end{gathered}
\tag{30}
\]

The fixed-algebra color space normalizes \(\mathfrak m\), so its orbit derivatives stay orthogonal to \(L\). The nonabelian normalizer is exactly the sum of the commutant and fixed-algebra Lie algebras, as proved in the new tube source. Thus the tangent decomposition in (30) contains every physical base direction and removes only stabilizer and already-counted fixed-algebra orbit directions. For the abelian type, \(\sum_{i<j}n_in_j\le Nq\). For the nonabelian type, the displayed dimension formulas directly imply the bounds. No dimension of a chosen gauge slice is substituted for the actual normal dimension.

## Full shape and Jacobian

Set \(D_Y=P_LO_Y\), \(C_Y=O_B^*O_Y|_{\mathfrak m}\), and \(\mathsf A_Y=I-S_Y\). The exact shape, Schur determinant, and volume density are

\[
\begin{gathered}
S_Y=
\begin{pmatrix}
0&-D_Y\Gamma^{-1/2}\\
-\Gamma^{-1/2}D_Y^*&-\Gamma^{-1/2}C_Y\Gamma^{-1/2}
\end{pmatrix},\qquad
\operatorname{Tr}S_Z^2\le\frac{6N}{g}|Z|^2,\qquad
\operatorname{Tr}S_Z=0,\\
P_Y=\Gamma+C_Y-D_Y^*D_Y\ge\tfrac12\Gamma,\qquad
J_{\rm geo}=\det\mathsf A_Y
=\frac{\det_{\mathbb R}P_Y}{\det_{\mathbb R}\Gamma}>0,\qquad
\ell_{\rm geo}=\log J_{\rm geo}.
\end{gathered}
\tag{31}
\]

The mixed second fundamental form is obtained by differentiating \(e^K(B+H)e^{-K}\) in \(H\in L\) and \(K\in\mathfrak m\). Its pairing with \(Y\) is \(-\langle O_YK,H\rangle\), yielding the two mixed blocks. The orbit-orbit pairing yields the complete \(C_Y\) block. Its antisymmetric part is the pairing of \(Y\) with the tangent generated by \([K,K']\), hence vanishes by full normality. The projection \(O_B\Gamma^{-1/2}\) is an isometry. Thus the two mixed blocks cost two copies of \(\|O_Z\Gamma^{-1/2}\|_{\rm HS}^2\), and the orbit block costs at most one further copy. Ambient color completeness bounds each by \(2N|Z|^2/g\).

Minimality in (31) also holds for the nonabelian type. Its stabilizer contains the relative central circle and \(SU(2)\). The cross normal transforms nontrivially under the circle, and the internal normal is \(V_A\otimes\mathfrak{su}(2)_{\rm ad}\), which has no \(SU(2)\)-fixed vector. Thus no normal vector is invariant under the full stabilizer. The mean-curvature vector of a gauge-invariant stratum is stabilizer-invariant, so it is zero. In the abelian case every normal edge has a nontrivial relative phase under the stabilizer torus, giving the same conclusion.

Keeping the block or tensor frame fixed, extend \(C_Y\) symmetrically off the normal constraint. The free determinant derivatives and the actual moving-normal derivative are

\[
\begin{gathered}
d_B\ell_{\rm geo}[H]
=2\operatorname{Tr}\!\left(P_Y^{-1}O_H^*(O_B+\tfrac12O_Y)\right)
-2\operatorname{Tr}(\Gamma^{-1}O_H^*O_B),\\
d_Y\ell_{\rm geo}[Z]
=2\operatorname{Tr}\!\left(P_Y^{-1}O_Z^*
(\tfrac12O_B-P_LO_Y)\right),\qquad
\|d_B\ell_{\rm geo}\|+\|d_Y\ell_{\rm geo}\|
\le C\sqrt{N\mathcal R},\\
\Pi=P_{L^\perp}-O_B\Gamma^{-1}O_B^*,\qquad
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y],\\
|\widehat Y'|\le\frac{2|Y|}{\sqrt g}
\bigl(|H|+|O_BK|\bigr).
\end{gathered}
\tag{32}
\]

The trace-gradient estimate is the [cap-free contraction](radial-charge-transfer29.md#normal-jacobian), with normalized factors bounded on the dimensionless cone \(|Y|/\sqrt g<2^{-19}\). It uses the entire color completeness relation and introduces neither a base-matrix cap nor a tangent-dimension factor. To verify the moving-normal formula, differentiate \(O_B^*Y=0\) in the moving frame: \(O_B^*\widehat Y'=O_Y^*H\). Normal parallelism gives \(\Pi(\widehat Y'+[K,Y])=0\). These equations, together with \(\widehat Y'\in L^\perp\), give the displayed formula, including its complete orbit contribution.

Linearity of the shape, minimality, and (30)--(32) now give

\[
\begin{gathered}
|\nabla^h\ell_{\rm geo}|^2\le CN\mathcal R\le C\frac{N^2q}{g},\\
|\Delta_Y\ell_{\rm geo}|\le\frac{6ND}{g(1-s_0)^2},\qquad
|\nabla_Y\ell_{\rm geo}|^2
\le\frac{36N^2|Y|^2}{g^2(1-s_0)^2},\\
V_J=\frac{\Delta_Y\ell_{\rm geo}}{4N}
+\frac{|\nabla_Y\ell_{\rm geo}|^2}{8N},\qquad
|V_J|\le C\left(\frac Dg+\frac{N|Y|^2}{g^2}\right)
\le C\frac{Nq}{g}.
\end{gathered}
\tag{33}
\]

All constants in these geometric bounds are numerical and independent of \(N,q,g\). The last line uses the stated cone and \(q\ge2\). Flatten only the normal density, \(u=J_{\rm geo}^{1/2}\psi\). The complete original physical kinetic form is

\[
T[\psi]=\frac1{2N}\int|\nabla_Yu|^2
+\frac1{2N}\int\left|\mathsf A_Y^{-1}
\left(\mathcal Hu-\tfrac12\nabla^h\ell_{\rm geo}\,u\right)\right|^2
+\int V_J|u|^2.
\tag{34}
\]

Every integral retains the original induced base measure, the complete fermion fiber, and the fixed Cartesian external-carrier frame. Each of the two nonnegative terms is bounded by \(T+CNq\,\|\psi\|^2/g\). The base volume has not been flattened.

## Five-block companion and physical transfer

For the abelian type there are ten orthogonal physical normal edge fibers of real dimensions \(D_e=16n_in_j\ge16\). Translate every edge radius by \(a\), with the product radial half-density. The four-dimensional weak block-scalar form obeys

\[
\begin{gathered}
\mathcal F_a(Y)_e=(r_e+a)Y_e/r_e,\qquad
\mathcal J_a=\prod_{e=1}^{10}(1+a/r_e)^{D_e-1},\qquad
|\mathcal F_a(Y)-Y|=\sqrt{10}a,\\
\operatorname{Tr}Q_Y
=\sum_{i<j}r_{ij}^2(1/n_i+1/n_j)\ge\frac{\rho^2}{q},
\qquad
\lambda_4(\mathcal I_{B+Y})\ge\frac{\rho^2}{8q},\\
Q_{\mathcal F_a(Y)}>\frac{a^2}{q}I,\qquad
\lambda_1(\mathcal I_{B+\mathcal F_a(Y)})>\frac{a^2}{2q},\\
|B+\mathcal F_a(Y)|^2-|B+Y|^2
=2a\sum_e r_e+10a^2
\le2\sqrt{10}a\rho+10a^2.
\end{gathered}
\tag{35}
\]

The inertia assertions require source and image in \(\Omega_+\), and the last gap also requires \(a^2/(2q)<g/4\). Every edge meets a smaller block, proving the trace lower bound. For a traceless block scalar put \(v_i=x_i-x_0\), \(1\le i\le4\). Its norm is
\(\sum_{i=1}^4n_iv_i^2-(\sum_{i=1}^4n_iv_i)^2/N\le q\sum_{i=1}^4v_i^2\).
The four shifted edges meeting the largest block contribute strictly more than \(a^2\sum_i v_i^2\) on the regular source. The true-normal Schur estimate then proves the two actual inertia bounds, exactly as in (28), with weak dimension four.

The flat edge shift contracts the full vertical kinetic form by its nonnegative scalar centrifugal potential. Its complete connection is the same conjugation (16), with the logarithmic gradient of the ten-edge Jacobian. The ten separate Hardy inequalities sum over orthogonal fiber gradients:

\[
\begin{gathered}
\int|\nabla_Y\log\mathcal J_a|^2|u|^2
\le\frac{225}{49}\int|\nabla_Yu|^2,\\
\frac1{2N}\sum_l
\|(\mathcal U_a^{-1}\mathcal H_l'\mathcal U_a-\mathcal H_l)u\|_2^2
\le42\frac{(R+\sqrt{10}a)^2}{g}T_{\rm vert}[u],
\qquad |Y|<R.
\end{gathered}
\tag{36}
\]

Indeed each logarithmic gradient is bounded by \((D_e-1)/r_e\), and the Hardy coefficient is \(4(D_e-1)^2/(D_e-2)^2\le225/49\). The first-order row costs \(16(R+\sqrt{10}a)^2/g\); adding the amplitude row by the two-term inequality gives \(2(16+225/49)<42\). No factor ten is introduced by summing the gradient forms. All edge origins have zero local \(H^1\) capacity. Ordinary form closure, rather than a restriction to positive-radius states, restores them.

For either type, let \(\mathcal U_a\) denote its flat fiber isometry and set
\(U_a=J_{\rm geo}(\mathcal F_a(Y))^{-1/2}\mathcal U_aJ_{\rm geo}(Y)^{1/2}\).
It is an exact physical half-density isometry, still retaining the external carrier. Block-diagonal transport preserves the cross radial factor, and on the multiplicity-two internal factor it acts by the same orthogonal row transport on all three columns. Stabilizer rotations commute with both maps. Thus (25) or (36) estimates every remaining orbit connection, including mixing among the factors.

Write \(\sigma=R+\sqrt{10}a\), which bounds both image radii, and suppose \(\sigma<2r_0\). Linearity of the actual shape gives
\(\|\mathsf A_{\mathcal F_a(Y)}^{-1}\mathsf A_Y-I\|\le Ca/\sqrt g\).
Using (33)--(36), Young's inequality with \(0<\eta\le1\), and the lower bound on \(V_J\), gives the full physical estimate

\[
\begin{gathered}
T[U_a\psi]\le
\left[1+C\left(\frac a{\sqrt g}+\eta+
\frac{\sigma^2}{g\eta}\right)\right]T[\psi]
+C\left(1+\eta^{-1}+\frac{\sigma^2}{g\eta}\right)
\frac{Nq}{g}\|\psi\|^2,\\
R\le C_0a,\qquad \eta=a/\sqrt g\le1
\quad\Longrightarrow\quad
T[U_a\psi]\le
\left(1+C_{C_0}\frac a{\sqrt g}\right)T[\psi]
+C_{C_0}\left(1+\frac{\sqrt g}{a}\right)
\frac{Nq}{g}\|\psi\|^2.
\end{gathered}
\tag{37}
\]

The two horizontal logarithmic-density drifts have physical Young cost \(C(1+\eta^{-1})Nq/g\). The complete connection costs \(C\sigma^2T_{\rm vert}/(g\eta)\), with the larger numerical constant \(53\) covering both types. Converting the source nonnegative squares in (34) adds the remaining scalar term. This identifies every inverse-gap factor in (37). Its constants are independent of \(g,q,N,R,a\), apart from the displayed fixed ratio \(C_0\).

## Original Hamiltonian and common frame

Fix \(m,B_*>0\), \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), and \(E\subset\operatorname{ad}^{\otimes s}\) irreducible, with \(1\le s\le B_*N\). Retain the complete original fermion fiber \(\mathscr F_N\). Put \(B_N=32(N^2-1)/m^2\). If \(\Delta=\mathcal F_a(Y)-Y\), \(b=|\Delta|\le\sqrt{10}a\le1\), and \(R_X^2=\sum_I\operatorname{Tr}X_I^2\), the [original interaction bounds](radial-charge-transfer29.md#expanded-inertia-and-interaction) give

\[
\begin{gathered}
H_{N,m}+B_N\ge T+V+\tfrac12M_m\ge0,\qquad
M_m(X)=\frac{Nm^2}{2}R_X^2,\\
|V(X+\Delta)-V(X)|
\le3bV(X)+10bNR_X^2+3Nb^3,\\
M_m(X+\Delta)-M_m(X)
\le\tfrac12m^2bNR_X^2+m^2Nb,\qquad
\|F(X+\Delta)-F(X)\|
\le\sqrt{32N(N^2-1)}\,b.
\end{gathered}
\tag{38}
\]

The half-density exactly transports multiplication expectations. The full signed Yukawa operator is retained. Since \(B\in L\) and \(Y,\mathcal F_a(Y)\in L^\perp\), their full radius-square difference is their normal radius-square difference, bounded by \(C_{C_0}a^2\) on \(R\le C_0a\), with no cap on \(B\). Equations (37)--(38) therefore imply

\[
\begin{aligned}
H_{N,m}[U_a\psi]\le{}&
H_{E,m}[\psi]
+C_{m,C_0}\left(a+\frac a{\sqrt g}\right)
(H_{E,m}+B_N)[\psi]\\
&+C_{m,C_0}
\left[\left(1+\frac{\sqrt g}{a}\right)\frac{Nq}{g}
+aN^{3/2}\right]\|\psi\|^2 .
\end{aligned}
\tag{39}
\]

Here the notation on the left means the componentwise physical Hamiltonian before external-carrier absorption. The mass and cubic remainders are included in the scalar allowance. In particular (39) has no hidden strong-gap dependence.

Choose a common frame gap \(\gamma>0\), a radius ratio \(C_0>0\), and a frame Young parameter \(0<\xi\le1\). On every rank component let

\[
\begin{gathered}
a_q=\sqrt{8q\gamma},\qquad
a_*=\sqrt{8Q\gamma},\qquad
\sqrt{10}a_*\le1,\qquad
(C_0+\sqrt{10})a_*<2r_0,\\
0<R_q\le C_0a_q,\qquad
\Omega_{\rm in}^{\rm gen}
=\{B+Y:B\in\mathcal B_N(g,Q),\ |Y|<R_q\},\\
\delta_*=a_*(1+g^{-1/2}),\qquad
L_N=\log(100N),\qquad
\mathcal L_\gamma=L_N+\log(1+\gamma^{-1}).
\end{gathered}
\tag{40}
\]

The hypotheses imply \(\gamma<1\), \(a_q/\sqrt g<1\), and the strong-value restrictions in (28), (35). Every transported image has actual first inertia greater than \(2\gamma\). At fixed \(N\), the finitely many unordered rank types are relatively open and closed in their regular gapped bases; their rank parameter \(q\), shift, and radius are locally constant. The canonical inverse and type separation show that their base-preserving images are disjoint. The component maps consequently combine into one physical isometry \(U\), with no rank or commutant-type label.

On the actual gap region \(\mathcal I_X>\gamma I\), the [full-carrier word frame](radial-charge-transfer29.md#full-carrier-frame) has cap-independent derivative row \(C_{B_*}N^2L_N/\gamma\). Its invariant shell partition is indexed by \(j\ge0\) in \(\log_2(1+R_X^2/N)\), with caps \(R_j=4\sqrt{N2^{j+2}}\). The resulting globally coordinate-defined isometry \(\mathcal W_E\) and nonnegative ancillary energies satisfy

\[
\begin{gathered}
\mathcal W_E^*\mathcal W_E=I_E,\qquad
Q_{\mathcal W_E}\le C_{B_*}\frac{N^2L_N}{\gamma}I_E,\qquad
\log d_j\le C_{B_*}N(\mathcal L_\gamma+j),\\
e_j=\frac2{\beta_-}
\bigl[\log d_j+2\log(j+2)+\log2\bigr],\qquad
\sum_{j\ge0}d_je^{-u e_j}\le1\quad(u\ge\beta_-/2),\\
\sum_{j\ge0}\chi_j(R_X)^2e_j
\le C_{I,B_*}(N\mathcal L_\gamma+R_X^2).
\end{gathered}
\tag{41}
\]

The complete carrier row uses its Casimir and orthogonal normal insertions, keeping all full-Fock coefficients. The shell derivative adds \(C/N\), with vanishing mixed term. Mass coercivity pays the radius in the last line; after transfer its change is only \(C_{C_0}a_*^2\). The shell labels and their heat sum are fully paid, and no label is introduced to remember a rank component.

Let \(\mathscr V=\mathcal W_EU\) and
\(\mathbb H_{\rm out}=\bigoplus_{j\ge0}[(H_{N,m}+e_j)\otimes I_{\mathbb C^{d_j}}]\)
on the original full-singlet ancillary space. Equations (39)--(41) give the complete parameter-uniform inner comparison

\[
\begin{gathered}
\mathbb H_{\rm out}[\mathscr V\psi]
\le(1+\alpha_N)H_{E,m}^{\Omega_{\rm in}^{\rm gen}}[\psi]
+A_N\|\psi\|^2,\qquad
0\le\alpha_N\le C_{m,I,B_*,C_0}(\delta_*+\xi+N^{-1}),\\
0\le A_N\le C_{m,I,B_*,C_0}\mathfrak B_N,\\
\mathfrak B_N=
(\delta_*+\xi)N^2+\frac{NQ}{g}
+\frac{N\sqrt Q}{\sqrt{8\gamma g}}
+(1+\xi^{-1})\frac{NL_N}{\gamma}
+N\mathcal L_\gamma+a_*N^{3/2}.
\end{gathered}
\tag{42}
\]

The constants are independent of \(g,Q,\gamma,N\). The maximum of the geometric scalar term in (39) is exactly bounded by \(NQ/g+N\sqrt Q/\sqrt{8\gamma g}\). The physical common-frame row is \(C_{B_*}NL_N/\gamma\), producing its displayed Young allowance. The shell contribution gives relative \(O(1/N)\) and scalar \(O(N\mathcal L_\gamma)\). Increase component coefficients only on \(H+B_N\ge0\); its shift is covered by the first and fifth terms of \(\mathfrak B_N\). The size conditions bound \(\delta_*\), so composition produces no further parameter-dependent multiplier.

All ordinary form domains are retained. Fiber capacity approximation first removes only the zero-capacity origins and deficient Gram loci at each fixed rank. The flat contraction and complete connection bound extend the map back through them. Compact-base exhaustion and gauge averaging retain the actual base boundary, and the translated compact tests extend by zero into the original ambient domain. The complete physical bound (39), locally finite shells, and mass control then extend \(\mathscr V\) to the full source Hamiltonian form domain. Finite rank-type decomposition and disjoint images make this one isometry, with no interface contribution and no sum of rank-type heat estimates.

Write \(Z_E^\Omega\) for the original ordinary Dirichlet multiplicity trace on
\([L^2(\Omega)\otimes\mathscr F_N\otimes E]^{SU(N)}\), and \(Z_s\) for the unrestricted original same-rank, same-mass full-singlet trace. No carrier factor or division by \(\dim E\) is inserted. Whenever the resulting \(\alpha_N\le1\), min--max at \(u=\beta/(1+\alpha_N)\), (41), and the [original singlet energy bound](unitary-word-adjoint-heat23.md#normalized-heat-comparison) on \([\beta_-/2,\beta_+]\) give

\[
\begin{gathered}
Z_E^{\Omega_{\rm in}^{\rm gen}}(\beta)
\le e^{uA_N}\operatorname{Tr}e^{-u\mathbb H_{\rm out}}
\le e^{uA_N}Z_s(u),\\
\log Z_s(u)-\log Z_s(\beta)
\le(\beta-u)\mathcal E_{m,I}N^2,\qquad
\boxed{\displaystyle
\sup_{\beta\in I}
\log\frac{Z_E^{\Omega_{\rm in}^{\rm gen}}(\beta)}{Z_s(\beta)}
\le C_{m,I,B_*,C_0}\mathfrak B_N.}
\end{gathered}
\tag{43}
\]

The term \(\alpha_NN^2\) is already in \(C\mathfrak B_N\). Thus (43) applies eventually to every permitted parameter sequence with \(\delta_*+\xi+N^{-1}\to0\). It does not replace an intermediate temperature by the final one before paying that cost.

## Whole-tube comparison

The previous lemma also provides an explicit recursion with an arbitrary outer threshold \(\varepsilon>0\). Set \(\gamma=\varepsilon/4\), \(a_q=\sqrt{2q\varepsilon}\), and \(R_q^{\rm cut}=2a_q=\sqrt{8q\varepsilon}\). Use sine and cosine of a smooth angle in \(\rho/R_q^{\rm cut}\), zero below one, equal to \(\pi/2\) above two, and with derivative bounded by two. The source is \(\Omega_-\), and the two branch domains satisfy

\[
\begin{gathered}
\chi_{\rm in}\ne0\Longrightarrow\rho<2R_q^{\rm cut}=4a_q,\qquad
\chi_{\rm out}\ne0\Longrightarrow\rho>R_q^{\rm cut}
\Longrightarrow\lambda_4(\mathcal I_X)>\varepsilon,\\
w_N:=\sup\frac1{2N}
(|\nabla\chi_{\rm in}|^2+|\nabla\chi_{\rm out}|^2)
\le\sup_q\frac2{N(R_q^{\rm cut})^2}
=\sup_q\frac1{4Nq\varepsilon}\le\frac1{8N\varepsilon},\\
Z_E^{\Omega_-}(\beta)
\le e^{\beta w_N}
\left[
Z_s(\beta)\exp\{C_{m,I,B_*}\mathfrak B_N\}
+Z_E^{\{\lambda_4>\varepsilon\}}(\beta)
\right].
\end{gathered}
\tag{44}
\]

Here (40)--(43) are applied with \(C_0=4\) and inner radius \(\min(r_0,4a_q)\), assuming their size conditions and \(\alpha_N\le1\). The actual normal distance has gradient norm one away from the base, and the cutoffs are constant near it. Their parameters are locally constant on the canonical components. Positive cutoff truncation, source-core approximation, and gauge averaging put the products in the ordinary branch domains. The outer branch extends by zero into \(\{\lambda_4>\varepsilon\}\). The last line is the isometric two-branch IMS and variational min--max inequality, not operator monotonicity of the exponential.

In particular, fix \(g,m,B_*,I\) and choose

\[
\begin{gathered}
Q=N^{5/12},\qquad
\varepsilon=N^{-2/3},\qquad
\gamma=\frac14N^{-2/3},\qquad
a_q=\sqrt{2q}\,N^{-1/3},\qquad
a_*=\sqrt2\,N^{-1/8},\\
\xi=N^{-1/6}\sqrt{L_N},\qquad
\alpha_N\le C_{m,g,I,B_*}
(N^{-1/8}+N^{-1/6}\sqrt{L_N}),\\
\mathfrak B_N\le C_g
(N^{15/8}+N^{11/6}\sqrt{L_N}),\qquad
w_N=O(N^{-1/3}).
\end{gathered}
\tag{45}
\]

All size and small-error conditions hold at sufficiently large rank. The radial relative shift contributes \(O_g(N^{15/8})\); the two geometric scalars have powers \(17/12\) and \(37/24\), and the complete Yukawa displacement has power \(11/8\). The common frame and its Young shift contribute \(O(N^{11/6}\sqrt{L_N})\), with smaller shell cost. The [whole shrinking fourth-gap theorem, (42)](three-weak-charge-heat35.md#shrinking-fourth-gap), at \(b=2/3\), supplies the outer input in (44). Hence

\[
\boxed{\displaystyle
\sup_{\beta\in I}\log\frac{Z_E^{\Omega_-}(\beta)}{Z_s(\beta)}
\le C_{m,g,I,B_*}
N^{\,2-1/324}\sqrt{\log(100N)}
\qquad(N\ge N_{m,g,I,B_*}).}
\tag{46}
\]

This proves a same-temperature full growing-charge comparison on the entire canonical union (29), including both the nonabelian multiplicity-two child and the unordered five-abelian-block companion. The same bound holds on either type separately by ordinary Dirichlet inclusion. The trivial carrier follows directly by min--max. No rank, flag, Pauli-frame, or commutant-type heat multiplicity is added.

## Scope

The flat contraction (1)--(11) and matrix Hardy estimate (12)--(14) are unconditional statements on their ordinary Euclidean domains. The connection and weak-form calculations (15)--(28) identify the precise physical requirements for a multiplicity-two block and its embedded product. The independently proved canonical tube supplies those geometric requirements in (29), and the full shape, Jacobian, original interaction, and common frame are accounted for in (30)--(43). The resulting inner-union budget is uniform in the displayed strong gap, rank cap, frame gap, and Young parameter. Equations (44)--(46) give the actual whole-tube recursion and its fixed-gap subquadratic heat corollary.

This source does not prove that every tuple with four small inertia eigenvalues lies in these tubes. A whole fifth-gap theorem requires a separate actual spectral-rounding and diffuse-branch assembly. Nor is an actual Gibbs or deleted-corner weight of the tube inferred. The complete leading rank defect and the prescribed planar, mass-removal, and low-temperature limits remain outside these results.
