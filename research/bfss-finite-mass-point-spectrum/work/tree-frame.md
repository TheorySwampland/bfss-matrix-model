# Spectral tree frame

## Result

The moving internal coordinates of a spectral-tree branch have exact affine fibers. Their internal metric is Euclidean; no small perturbation argument is needed in the internal tangent directions. The nontrivial geometry lies in transverse derivatives and in the density of the affine fibers.

Use the notation and good region of [Spectral tree localization](tree-localization.md):

$$
r^2=\sum_i\|X_i\|_{\rm HS}^2,
\qquad
\delta^2=\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\qquad
s=\tau r/N^{3/2},
\qquad \delta\le s^2/256.
\tag{1}
$$

Fix one branch, with final color projections $P_a$ of ranks $n_a$. Let $\pi$ be the trace-metric orthogonal projection onto $\mathfrak h(X)=\bigoplus_a\mathfrak{su}(n_a)$, and let $\mathsf P=I_9\otimes\pi$ act on the real bosonic tangent space. Then:

* Every terminal-block-diagonal variation $V$ satisfies $D_VP_a=0$. In particular,

    $$
    \boxed{D_V\mathsf P=0\quad(V\in\operatorname{Ran}\mathsf P).}
    \tag{2}
    $$

    The internal integral leaves are open subsets of affine Euclidean subspaces of dimension $m=9\sum_a(n_a^2-1)$.

* The intrinsic relative color connection $K$ can be chosen off diagonal between final leaves. It satisfies

    $$
    \begin{aligned}
    D_VP_a&=[K(V),P_a],& K(V)&=0\quad(V\text{ terminal-block diagonal}),\\
    \|K(V)\|_{\rm HS}&\le C|V|/s,&
    \kappa^2:=\sum_\mu\|K(e_\mu)\|_{\rm HS}^2
      &\le C\sum_v\frac{n_{v,L}n_{v,R}}{g_v^2}
      \le\frac{CN^2}{s^2}.
    \end{aligned}
    \tag{3}
    $$

    Here $e_\mu$ is an orthonormal Cartesian basis of the full bosonic space, and $g_v$ is the actual directional gap at a binary tree edge. Consequently,

    $$
    \boxed{\quad
    \ell^2:=\sum_\mu\|\partial_\mu\mathsf P\|_{\rm HS}^2
       \le CN\kappa^2\le\frac{CN^3}{s^2}.
    \quad}
    \tag{4}
    $$

* A local color frame can be chosen constant on each affine internal leaf. Its orbital and fermionic connection terms therefore vanish on internal tangent vectors. The symmetric projected kinetic charge is exactly the canonical internal kinetic charge after unitary half-density transformation along these leaves.

* There is a separate exact density statement for the **complete linear partial-gauge slice** of the tree. Its density is $j=F^2$, with $\Delta_{\rm slice}F=0$. This removes the scalar density correction from the complete slice Cartesian kinetic form. It does not assert $\Delta_{\rm internal}F=0$.

These results supply the geometric input for [Moving block energy](moving-block.md). That note derives the comparison of actual full-operator energy with canonical internal forms. The present note establishes its geometry and identifies the scope of the density cancellation; it does not introduce an additional channel approximation.

## Affine internal leaf

At every tree vertex, the two child subspaces are spectral interval subspaces of a compression of one coordinate $X_{i(v)}$. A terminal-block-diagonal tuple $V$ is block diagonal across every ancestral cut. For sufficiently small real $t$, the compressed matrix $X_{i(v)}+tV_{i(v)}$ therefore preserves the two child subspaces and their spectral ordering. Its selected spectral projections are unchanged until a separating gap closes.

Apply this observation successively to the nine stages. Earlier projections stay fixed, so the same reasoning applies to the next compressed coordinate. Hence

$$
P_a(X+tV)=P_a(X)
\tag{5}
$$

locally whenever $V$ is terminal-block diagonal at $X$. The bin multipliers may vary along this line, but the branch's selected subspaces do not; the assertion concerns a local open branch where all selected gaps remain positive.

For an internal traceless $V$, define

$$
Y_{ai}=P_aX_iP_a-\frac{\operatorname{Tr}(P_aX_i)}{n_a}P_a,
\qquad
T_i=X_i-\sum_aP_aX_iP_a.
$$

Along (5), the internal tuple varies as $Y\mapsto Y+tV$, while $T_i$ and every block center remain exactly constant. Thus, in addition to (2),

$$
D_VT_i=0,
\qquad D_Vc_a=0,
\qquad D_V|T|=0
\quad(V\in\operatorname{Ran}\mathsf P).
\tag{6}
$$

In a sufficiently small foliation chart one can therefore write

$$
X(y,z)=X_0(z)+\sum_{A=1}^m y_AE_A(z),
\tag{7}
$$

where $E_A(z)$ is an orthonormal frame of the internal distribution and $z$ denotes complementary coordinates. The vectors $E_A$ are constant as $y$ varies. The allowed $y$ domain may depend on $z$ because the spectral ordering and branch support impose inequalities. Compactly supported vectors in that domain can be extended by zero when using the canonical internal form.

## Relative connection and derivative cost

For the final orthogonal partition, the unique off-leaf connection satisfying $dP_a=[K,P_a]$ is

$$
K=\sum_a(dP_a)P_a.
\tag{8}
$$

It is anti-Hermitian. The identity $\sum_aP_a=1$ verifies both its skew adjointness and the displayed commutator equation. Equation (5) gives $K(V)=0$ on every terminal-block-diagonal variation.

At a spectral split, the relative connection inside the parent has the Sylvester formula

$$
(K_v)_{ab}=\frac{(dS_v)_{ab}}{\lambda_b-\lambda_a}
\quad(a\in L,b\in R),
\tag{9}
$$

with the opposite block fixed by skew adjointness. Within a spatial stage, these pair spaces are orthogonal. The tree pinching calculation gives differential distortion less than two through the nine stages: its commutator recurrence is $\delta_{j+1}\le\delta_j+\sqrt2\delta_j^2/s^2$, and its covariant differential grows by at most $1+2\delta_j/s^2$ per stage. On (1), $\delta_j\le2\delta$ and the product of these nine factors is less than two.

It follows from (9) that the connection at one stage has operator norm at most $2/s$ as a map from bosonic tangent vectors to the Hilbert–Schmidt color algebra. The nine relative stages act in mutually orthogonal final-leaf pair spaces. Summing their squares proves the operator estimate in (3), with an absolute constant independent of binary-tree depth.

Tracing (9) over an orthonormal Hermitian basis gives

$$
\|K_v\|_{\rm HS\,map}^2
=2\sum_{a\in L,b\in R}(\lambda_b-\lambda_a)^{-2}
\le 2n_Ln_R/g_v^2.
\tag{10}
$$

The pullback distortion is bounded by the same constant. The exact rank identity

$$
\sum_vn_{v,L}n_{v,R}
=\frac12\left(N^2-\sum_an_a^2\right)
\tag{11}
$$

then proves the Hilbert–Schmidt-map estimate in (3). Each pair of final subspaces is counted at its first separating vertex, not once at every ancestor.

The internal color projection obeys

$$
D_V\pi=[\operatorname{ad}K(V),\pi].
\tag{12}
$$

Using the adjoint Casimir identity $\|\operatorname{ad}K\|_{\rm HS}^2=2N\|K\|_{\rm HS}^2$, the Hilbert–Schmidt ideal inequality for the commutator with an orthogonal projection, and the fixed factor of nine in $\mathsf P$, gives (4).

The connection (8) is an intrinsic relative connection, not a claim that its off-leaf part alone is a globally flat Maurer–Cartan form. A local actual color frame may also have a block-diagonal residual connection. This residual is handled by the internal gauge connection, or by choosing a local frame depending only on the projector flag. Such a frame is constant on every affine leaf. No uncontrolled choice of eigenvectors inside a collision leaf is required.

## Internal differential and external gradient

Let $\mathcal Y(X)$ denote the internal tuple, viewed in its moving color bundle. With the covariant derivative defined by (8),

$$
\nabla\mathcal Y(V)
=\mathsf PV+E(V),
\qquad
E(V)=\pi\bigl([T_i,K(V)]\bigr)_{i=1}^9,
\tag{13}
$$

up to the immaterial sign convention for $K$. Block-diagonal terms do not contribute to the internal projection of a commutator with an off-leaf $K$. The tree bound $|T|\le6\delta/s$ therefore gives

$$
\|E\|_{\rm op}\le C\delta/s^2,
\qquad E\mathsf P=0.
\tag{14}
$$

Thus for an internal cotangent vector $\xi$,

$$
\boxed{\quad
\|\nabla\mathcal Y^*\xi\|^2
=\|\xi\|^2+\|E^*\xi\|^2.
\quad}
\tag{15}
$$

The two terms are orthogonal because $E$ vanishes on the internal tangent space. The relative covariant cotangent distortion is consequently $O(\delta^2/s^4)$. More strongly, the metric **restricted to an internal affine leaf** is exactly Euclidean, regardless of this transverse mixing. Formula (15) is an intrinsic covariant statement; uncorrected coordinate derivatives in an arbitrary rotating leaf basis would also contain that basis's residual internal gauge connection.

For each nonzero internal radius $r_a=|Y_a|$, (13) yields $|\nabla r_a|\le1+C\delta/s^2$. The same statement holds weakly at zero. The off-block radius has a different bound. Its covariant derivative includes $[B,K]$, whose size need not be controlled by $\delta$:

$$
\boxed{\quad
|\nabla |T||\le C(1+r/s)
\le C\tau^{-1}N^{3/2}.
\quad}
\tag{16}
$$

Equation (6) still says that this radius is exactly constant in internal tangent directions. The large factor in (16) concerns transverse selection of the moving subspaces.

## Orbital and fermionic frame

Choose locally a color unitary $U(X)$ taking fixed reference leaf subspaces to $P_a(X)$, with $U$ a function only of the nested projector flag. It is constant along (7). Put $x=U^\dagger XU$ and $A=U^\dagger dU$. If $\rho$ is the unitary fermionic representation and

$$
\Phi(X)=\rho(U(X))\,\varphi(x(X)),
$$

then the exact chain rule is

$$
\rho(U)^{-1}d\Phi(V)
=d\varphi\bigl(U^\dagger VU-[A(V),x]\bigr)
+\rho_*(A(V))\varphi.
\tag{17}
$$

The orbital correction is $-[A(V),x]\cdot\nabla_x$ and the fermionic correction is $\rho_*(A(V))$. Together they are the moving-frame gauge connection; their signs in a Hermitian Gauss-generator convention follow from the chosen active or passive convention for $U$. Equation (17), which fixes the convention directly, does not omit either term.

For internal $V$, $A(V)=0$, so both corrections vanish exactly. In particular, rotating the fermions does not add a zeroth-order connection term to differentiation along an affine internal leaf.

For transverse estimates one may use the intrinsic off-leaf connection. If $k=iK$ is Hermitian, its Hermitian Clifford generator has norm

$$
\|S(k)\|
=\frac14\|\operatorname{ad}(k)\otimes I_{16}\|_*
\le4\sqrt{2N(N^2-1)}\,\|k\|_{\rm HS}.
\tag{18}
$$

This follows from skew normal form of the real fermion matrix and the adjoint Casimir identity. Consequently the summed off-leaf fermionic connection square is bounded by $CN^3\kappa^2\le CN^5/s^2$. This is a possible transverse error budget; it is not an internal kinetic loss, because the internal connection vanishes.

## Canonical internal half-density

Write the ambient Euclidean volume in (7) as

$$
dX=J(y,z)\,dy\,dz.
\tag{19}
$$

Since $E_A=\partial_{y_A}$ as a vector field in these coordinates,

$$
\operatorname{div}_X E_A=\partial_{y_A}\log J,
\qquad D_{E_A}E_B=0.
\tag{20}
$$

The divergence need not vanish. Affineness of individual fibers does not imply a constant transverse-volume density.

Let $c_\beta$ be the canonical Clifford map for supercharge $\beta$. Define the symmetric projected kinetic charge

$$
D_{h,\beta}
=\frac12\sum_\mu\{c_\beta(\mathsf Pe_\mu),-i\partial_\mu\}.
\tag{21}
$$

Using $\mathsf P=\sum_AE_A\otimes E_A$ and the second identity in (20), this is

$$
D_{h,\beta}
=\sum_Ac_\beta(E_A)
\left[-i\partial_{y_A}-\frac i2\partial_{y_A}\log J\right].
\tag{22}
$$

The color and fermion frame is constant in $y$. The unitary map

$$
u_z(y)=J(y,z)^{1/2}\rho(U(z))^{-1}\Phi(X(y,z))
\tag{23}
$$

therefore sends (22) to the canonical constant-frame internal kinetic charge $\sum_Ac_\beta(E_A^0)(-i\partial_{y_A})$. Internal bracket multipliers are carried to their usual rank-$n_a$ polynomials in $y$ at the same time. The canonical internal charges on different leaves anticommute in the graded tensor decomposition. This identifies the sum of their averaged square forms with the direct integral of the canonical internal BFSS forms used in [Moving block energy](moving-block.md).

This statement concerns the **symmetrized** projected kinetic charge. The bare expression $\int|\mathsf P\nabla\Phi|^2dX$ is a weighted internal kinetic form. Flattening that expression alone can produce an internal scalar density term. No assertion that this term vanishes is needed for (21)–(23).

On overlapping foliation charts, changes of internal color frame are constant along each affine leaf. Their fermionic lifts conjugate the canonical internal forms unitarily. The resulting direct-integral form is consequently independent of these local frame choices. A measurable transverse disintegration, or a partition depending only on the transverse coordinates, assembles the internal form without an internal derivative cost. The full-operator comparison is written intrinsically in $\mathsf P$ and its derivatives; it does not require differentiating arbitrary frame-patch choices.

## Complete slice density

For this density calculation, combine all cuts made in the same parent block at the same spatial stage into one multichild vertex. The resulting rooted tree has a spatial label $e(v)\in\{1,\ldots,9\}$ at each internal vertex, with distinct labels on every ancestor–descendant path. This is the actual nine-stage tree; the binary refinement used for rank accounting need not satisfy this distinct-label property.

Fix its reference color subspaces. Define the linear slice $\mathcal S$ by the conditions

$$
(X_{e(v)})_{I_{va},I_{vb}}=0
\quad\text{for every vertex }v\text{ and distinct children }a,b.
\tag{24}
$$

Keep every other matrix entry. In particular, keep the cross-child entries in the other spatial coordinates and every relative child-center coordinate. Global traceless conditions can be imposed throughout.

Let $B_{va}$ be the child compression of $X_{e(v)}$. On the regular ordered region define

$$
\begin{aligned}
L_{v,ab}(W)&=WB_{vb}-B_{va}W,\\
f_v&=\prod_{a<b}\det_{\mathbb C}L_{v,ab}
=\prod_{a<b}\prod_{p,q}(\lambda_{vb,q}-\lambda_{va,p}),\\
F&=\prod_v f_v>0.
\end{aligned}
\tag{25}
$$

The determinant is positive because the child spectra are strictly ordered. The local partial-gauge coordinate map is $[g,q]\mapsto gqg^\dagger$, from $G\times_{H_{\rm leaf}}\mathcal S$ to the ambient configuration space. With compatible Haar flag measure, its Jacobian is

$$
\boxed{j(q)=F(q)^2,}
\tag{26}
$$

up to a constant depending only on measure normalization.

To prove (26), decompose the off-leaf color algebra into the orthogonal subspaces $\mathfrak m_v$ of generators joining distinct children at $v$. The normals to $\mathcal S$ similarly split into the omitted entries of coordinate $e(v)$. The gauge-to-normal derivative is

$$
M_{vw}=P_{\mathcal N_v}[\Omega_w,X_{e(v)}].
\tag{27}
$$

It is zero if $w$ is a proper descendant of $v$, since then $\Omega_w$ stays within one child while $X_{e(v)}$ has zero entries between children. It is also zero for disjoint vertices. In ancestor-first order, $M$ is block lower triangular. Its diagonal block is the direct sum of the real forms of the Sylvester maps in (25). A complex-linear map with these real eigenvalues has real determinant equal to the square of its complex determinant. Thus $|\det_{\mathbb R}M|=F^2$. Tangential orbit derivatives only add a triangular shear and do not change the determinant.

## Harmonic density factor

The complete slice Laplacian satisfies

$$
\boxed{\Delta_{\mathcal S}F=0.}
\tag{28}
$$

First consider one vertex and all the complete child Hermitian matrix variables $B_a$. Let $\Delta_{\rm in}=\prod_a\prod_{p<q}(\lambda_{a,q}-\lambda_{a,p})$ be the within-child Vandermonde. For a function invariant under child conjugations, the Hilbert–Schmidt Cartesian radial Laplacian is

$$
\Delta_B h
=\sum_{a,p}\partial_{a,p}^2h
+2\sum_a\sum_{p<q}
\frac{\partial_{a,p}h-\partial_{a,q}h}
{\lambda_{a,p}-\lambda_{a,q}}
=\Delta_{\rm in}^{-1}\Delta_\lambda(\Delta_{\rm in}h).
\tag{29}
$$

Every Vandermonde polynomial is harmonic: its Laplacian is alternating of degree two lower, but a nonzero alternating polynomial must be divisible by the original Vandermonde. For $h=f_v$, the product $\Delta_{\rm in}f_v$ is the full Vandermonde of all child eigenvalues. Equation (29) gives $\Delta_Bf_v=0$. Polynomial continuation covers degeneracies within a child.

No later slice condition removes a coordinate appearing in this one-level Laplacian, because a later vertex on the same path uses a different spatial direction. Earlier conditions either use another direction or concern disjoint color support. Hence $\Delta_{\mathcal S}f_v=0$. Two different factors have orthogonal gradients: if their spatial labels differ, they use different coordinate matrices; if their labels agree, their vertices are incomparable and have disjoint color support. The product rule proves (28). Removing the common global trace direction does not change the identity, since every $f_v$ is invariant under common scalar translation of its child matrices.

The identity is for the complete slice. For a $2+1$ split, take

$$
B_1=\frac{s_0}{\sqrt2}I_2+\sum_{j=1}^3\frac{y_j}{\sqrt2}\sigma_j,
\qquad B_2=c.
$$

Then

$$
f=(c-s_0/\sqrt2)^2-|y|^2/2,
\qquad
\Delta_yf=-3,
\qquad
(\partial_{s_0}^2+\partial_c^2)f=3.
\tag{30}
$$

The relative center restores harmonicity. The cancellation remains after removing the global trace; it does not hold for the traceless internal Laplacian alone.

## Complete slice kinetic form

At a slice point, split an infinitesimal orbit direction into its tangential and normal parts, $A\Omega\in T\mathcal S$ and $M\Omega\in\mathcal N\mathcal S$. The exact metric and dual metric are

$$
\begin{aligned}
ds^2&=|dq+A\Omega|^2+|M\Omega|^2,\\
|p|^2&=|p_q|^2+
|M^{-T}(p_\Omega-A^Tp_q)|^2.
\end{aligned}
\tag{31}
$$

Fermionic gauge equivariance replaces the orbit derivative by its representation derivative; it does not change positivity of the second square. Thus the weighted Cartesian slice term is a lower bound for the full kinetic form. On compactly supported smooth sections inside the regular slice, put $u=F\psi$. Direct integration by parts gives

$$
\int_{\mathcal S}F^2|\nabla\psi|^2
=\int_{\mathcal S}|\nabla u|^2
+\int_{\mathcal S}\frac{\Delta_{\mathcal S}F}{F}|u|^2
=\int_{\mathcal S}|\nabla u|^2.
\tag{32}
$$

The angular term in (31) also changes under multiplication by $F$, but remains the square of the conjugated operator. Its density shifts cannot be dropped individually. One may flatten the **complete** slice by (32) and then discard unwanted nonnegative Cartesian kinetic directions. One may not replace (32) with an internal-only harmonicity assertion, as (30) demonstrates.

All the displayed form identities initially concern a compact regular branch core. Local partitioning and form closure give their usual extensions when the retained first-derivative budgets are finite. No claim about arbitrary boundary data at a colliding spectral wall is used here.

## Scale and use

The first-derivative geometry entering an operator comparison is controlled by

$$
\kappa^2\le C\tau^{-2}N^5/r^2,
\qquad
\ell^2\le C\tau^{-2}N^6/r^2.
\tag{33}
$$

The internal uncertainty mechanism itself loses no power through the moving metric: after (23), an internal radius cutoff is an ordinary cutoff in $9(n_a^2-1)$ flat coordinates, with the canonical fermion factor. Connection errors occur when comparing these symmetric projected charges with the full BFSS charges, not when applying the internal uncertainty inequality. The quantitative energy comparison and its sufficient exterior radius are proved in [Moving block energy](moving-block.md).

This removes the frame-transfer issue identified at the end of [Internal block localization](block-localization.md). It does not force a tree leaf below its natural radius, prove that an eigenstate reaches the exterior region, or turn a general internal block into a scalar fast vacuum.
