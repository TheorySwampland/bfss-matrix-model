# Finite peeled cluster and diffuse bulk geometry

## Result

Small full weighted curvature has different consequences for the fixed-rank peeled block and the growing bulk. Write

$$
\mathfrak W(A,B)=
\ell\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
+k\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2,
\qquad k\le K,
\tag{1}
$$

with fixed total Hilbert–Schmidt radius. On a paid coefficient collar $\mathfrak W\le2t$, the peeled tuple admits a finite scalar partition into joint spectral-cluster branches. With

$$
r=C_K(t/\ell)^{1/4},
\tag{2}
$$

the branch projectors have first derivative $O_K(r^{-1})$, their centers have bounded first derivative, and every leaf is $O_K(r)$ from a scalar tuple. Clusters across a buffered spectral gap are retained separately; nearly degenerate directions are kept within a whole leaf. The scalar partition has an exact square sum one and total gradient cost $O_K(r^{-2})$.

Consequently an ordinary physical canonical coefficient is localized into these branches with no norm loss and canonical IMS cost

$$
C_Kh^2r^{-2}
\le C_Kh^2\sqrt{\ell/t}.
\tag{3}
$$

For $t=h^\beta$, $\ell\asymp h^{-1/2}$, this is $O_K(h^{7/4-\beta/2})$, below the mass scale $h^{5/3}$ whenever $0<\beta<1/6$. No fast capture at the new shrinking internal gaps is asserted here.

For the same native physical mass lift, its stronger peeled-curvature moment permits a direct physical application without cutting the bulk curvature. At $r=h^{7/48}$ the retained cluster row loses at most $C_{a,K}h^{2/3}M_a$ of the lifted norm squared and has physical energy at most $Q_a+C_{a,K}h^{41/24}\|\psi\|^2$. The complete scalar construction and its physical pullback are proved below.

For the bulk there is an exact admissible frozen family with $\mathfrak W\to0$, bulk operator radius tending to zero, fixed bulk Hilbert–Schmidt radius, and a fixed positive Hilbert–Schmidt distance from every commuting bulk tuple. Thus the new geometry does not justify replacing the bulk by jointly diagonal classical coordinates.

## Diffuse frozen family

Fix $k\ge1$, $k\le K$, constants $R>0$ and $a>0$, and let $\ell$ tend to infinity through even values. On $\mathbb C^\ell=\mathbb C^2\otimes\mathbb C^{\ell/2}$ set

$$
X=\sigma_x\otimes I_{\ell/2},\qquad
Z=\sigma_z\otimes I_{\ell/2},
\qquad X^2=Z^2=I,\quad XZ=-ZX.
\tag{4}
$$

Define the peeled and bulk tuples by

$$
\begin{aligned}
&A_9=R I_k,\qquad A_i=0\quad(i\ne9),\\
&B_1=\frac a{\sqrt\ell}X,\qquad
B_2=\frac a{\sqrt\ell}Z,\qquad
B_9=-\frac{kR}{\ell}I_\ell,
\qquad B_i=0\quad(i\ne1,2,9).
\end{aligned}
\tag{5}
$$

Then the full block tuple $b_i=\operatorname{diag}(A_i,B_i)$ is traceless in every spatial component. Its squared radius is

$$
\sum_i\operatorname{Tr}b_i^2
=kR^2+2a^2+\frac{k^2R^2}{\ell},
\tag{6}
$$

which stays in a fixed compact annulus. Constants can be chosen with a strict margin in any radius/gap regime allowing these fixed values. The quadratic color-radius blocks are exactly scalar:

$$
S_A=R^2I_k,\qquad
S_B=\left(\frac{2a^2}{\ell}+\frac{k^2R^2}{\ell^2}\right)I_\ell.
\tag{7}
$$

Hence the actual quadratic-radius split has rank $k$ versus $\ell$, and

$$
(S_A)_{\rm left}-(S_B)_{\rm right}
\ge\frac{R^2}{2}I
\tag{8}
$$

for all sufficiently large $\ell$. Take normal coordinate $z=0$. It satisfies the exact quadratic normal slice and every accepted transverse-width collar.

The only nonzero internal commutator is

$$
[B_1,B_2]=\frac{a^2}{\ell}[X,Z],\qquad
\|[B_1,B_2]\|_{\rm HS}^2=\frac{4a^4}{\ell}.
\tag{9}
$$

Thus

$$
\boxed{
\mathfrak W=\frac{4ka^4}{\ell}\longrightarrow0,
\qquad
\|B_1\|_{\rm HS}^2=\|B_2\|_{\rm HS}^2=a^2,
\qquad
\max_i\|B_i\|_{\rm op}=O(\ell^{-1/2}).
}
\tag{10}
$$

The internal commutator operator norm is $2a^2/\ell$, so every fixed sufficiently small-curvature hypothesis holds eventually. With the potential convention of [quadratic block extraction](core-quadratic-block.md),

$$
v(b)=\frac12\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2
=\frac{2a^4}{\ell}.
\tag{11}
$$

For $N=k+\ell$ and $s^2=(N^2-1)/N$, one has $s^2v(b)\to2a^4$. Thus the accepted fixed potential collar also holds after choosing $a$ sufficiently small for that fixed collar. No rank-dependent increase of its constant is needed.

The actual selected-symbol buffer can be retained. Compare (5) with the commuting tuple obtained by setting $B_1=B_2=0$ while keeping the two scalar ninth components. Its root separation is $R(1+k/\ell)e_9$. Choose a real unit spinor with $\gamma^8v=v$, so its vector bilinear points in direction $e_8$ and is perpendicular to that separation. The commuting selected symbol has a fixed positive gap. The change in the two bulk matrices has operator norm $O(\ell^{-1/2})$. The exact quadratic momentum maps and the actual modified fast potential are continuous in that operator norm with rank-independent bounds on the fixed gap buffer; the graph-curvature correction is $O(\ell^{-1})$. Therefore this spinor and a fixed small neighborhood of it remain active, with a uniform selected gap, for sufficiently large $\ell$. This uses the [actual selected charge](core-quadratic-capture.md), including its graph/Gauss correction, rather than an unmodified substitute.

## Exact bulk distance

For the tuple in (5),

$$
\boxed{
\inf_{[C_i,C_j]=0\ \forall i,j}
\sum_{i=1}^9\|B_i-C_i\|_{\rm HS}^2=a^2,
}
\tag{12}
$$

where the infimum is over Hermitian matrices. The same value holds if the traces of the $C_i$ are required to match the $B_i$.

To prove the lower bound, simultaneously diagonalize any commuting candidate and let $(u_j)_{j=1}^\ell$ be its orthonormal joint eigenbasis. For a fixed basis, the best diagonal approximation to a Hermitian matrix is its diagonal part. Consequently the two first components alone have error at least

$$
2a^2-\frac{a^2}{\ell}\sum_{j=1}^\ell
\left(\langle u_j,Xu_j\rangle^2
+\langle u_j,Zu_j\rangle^2\right).
\tag{13}
$$

For every unit vector $u$, anticommutation gives

$$
\|\alpha X+\beta Z\|_{\rm op}=\sqrt{\alpha^2+\beta^2},
\qquad
\langle u,Xu\rangle^2+\langle u,Zu\rangle^2\le1.
\tag{14}
$$

Thus (13) is at least $a^2$. Equality is attained by $C_1=B_1$, $C_2=0$, $C_9=B_9$, and all other $C_i=0$. These matrices commute and have the required traces. This proves (12) without a compactness argument, a numerical calculation, or an almost-commuting-matrix theorem.

The rescaled bulk matrices $\sqrt\ell B_1=aX$ and $\sqrt\ell B_2=aZ$ retain fixed noncommuting Pauli structure. The entire bulk becomes small in operator norm while carrying a nonvanishing Hilbert–Schmidt internal radius. It is therefore an admissible diffuse remainder for recursion, rather than a finite collection of scalar bulk centers obtained from $\mathfrak W\to0$ alone.

This construction is frozen geometry. It does not construct a physical low-energy vector, establish a nonzero observed norm, or satisfy the full physical charge equation. In particular its compatibility with the actual collar assumptions is not a claim about the existence of a BFSS eigenstate supported there.

## Finite peeled interface

Let $A=(A_1,\ldots,A_9)$ be a Hermitian $k\times k$ tuple with $1\le k\le K$, and write

$$
|A|^2=\sum_i\|A_i\|_{\rm HS}^2\le\rho^2,
\qquad
\delta^2=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2.
\tag{15}
$$

Fix a scale $r>0$. For example the hypothesis

$$
\boxed{\delta\le r^2/(8K)}
\tag{16}
$$

suffices for all estimates below. There is a finite exact real scalar row $(f_\tau)_\tau$, with number of outcomes depending only on $K$, such that

$$
\sum_\tau f_\tau(A)^2=1,
\qquad
\boxed{\sum_\tau|\nabla_A f_\tau(A)|^2\le C_Kr^{-2}.}
\tag{17}
$$

The weights are gauge invariant and invariant under each scalar translation $A_i\mapsto A_i+t_iI$. They are locally Lipschitz, and the gradient statement is the ordinary weak-gradient statement used by scalar IMS. They can be defined on all Hermitian tuples; only the sharp estimate in (17) requires (16).

On each active outcome there is a smooth orthogonal decomposition

$$
I=\sum_{\alpha\in\tau}P_\alpha,
\qquad a_{\alpha i}=\frac{\operatorname{Tr}(P_\alpha A_i)}{q_\alpha},
\qquad q_\alpha=\operatorname{rank}P_\alpha,
\tag{18}
$$

with the following properties:

$$
\begin{aligned}
\left(\sum_i\left\|A_i-\sum_\alpha P_\alpha A_iP_\alpha\right\|_{\rm HS}^2\right)^{1/2}
&\le \sqrt{8(K-1)}\,\delta/r,\\
\|P_\alpha A_iP_\alpha-a_{\alpha i}P_\alpha\|_{\rm op}
&\le 2(q_\alpha-1)r,\\
\left(\sum_i\left\|A_i-\sum_\alpha a_{\alpha i}P_\alpha\right\|_{\rm HS}^2\right)^{1/2}
&\le C_K(r+\delta/r),\\
\|dP_\alpha[\dot A]\|_{\rm HS}
&\le C_Kr^{-1}|\dot A|,\\
|da_\alpha[\dot A]|
&\le C_K|\dot A|.
\end{aligned}
\tag{19}
$$

Every pair of different terminal centers is separated: $|a_\alpha-a_\beta|>r$ on the active set. Also $\sum_\alpha q_\alpha|a_\alpha|^2\le\rho^2$. A rank-one leaf is exactly scalar. The maps $P_\alpha$ are gauge covariant; no basis or eigenvector inside a leaf is selected.

The derivatives in (19) are full ambient derivatives in the ordinary Hermitian $A$ coordinates. They are not restricted to tangents of the small-curvature locus. No moving external slice frame is differentiated in this construction.

## Spectral decision at one node

A node is an already constructed smooth projection $P$ of rank $q$. For $q=1$, terminate the node. For $q>1$, order the eigenvalues of each compression $A_i^P=P A_iP|_{\operatorname{ran}P}$ and set

$$
g_{i,j}=\lambda_{j+1}(A_i^P)-\lambda_j(A_i^P),
\qquad i=1,\ldots,9,\quad j=1,\ldots,q-1.
\tag{20}
$$

Choose a fixed smooth nondecreasing $\chi$ with $\chi(s)=0$ for $s\le1$ and $\chi(s)=1$ for $s\ge2$. Define

$$
u_{i,j}=\chi(g_{i,j}/r),\qquad
u_0=\prod_{i,j}(1-u_{i,j}),\qquad
w_a=u_a\left(u_0^2+\sum_{i,j}u_{i,j}^2\right)^{-1/2}.
\tag{21}
$$

Here $a=0$ is the stop option and $a=(i,j)$ is the split option. With at most $9(K-1)$ factors, the denominator has a fixed positive lower bound: either some $u_{i,j}\ge1/2$, or $u_0\ge2^{-9(K-1)}$. Thus $\sum_aw_a^2=1$ exactly.

If the stop weight is nonzero, every adjacent gap is less than $2r$. Hence each compressed matrix has diameter at most $2(q-1)r$, which gives the second line of (19).

If $w_{i,j}\ne0$, then $g_{i,j}>r$. Split $P$ into the lower $j$-dimensional spectral projection $Q$ of $A_i^P$, and $P-Q$. The projection is smooth on a neighborhood of the branch support, for instance wherever that gap exceeds $r/2$. Multiplicities and crossings strictly inside either side do not affect it.

Recursively apply the same decision to both children. A complete outcome is a finite binary tree with at most $K-1$ split nodes and at most $K$ stop nodes. Its scalar weight is the product of its node weights. Thus the construction terminates without a minimum eigenvalue separation inside the retained clusters.

## Curvature and discarded part

For a node $P$, define its global off-block row and its compressed curvature by

$$
E(P)^2=\sum_i\|(I-P)A_iP\|_{\rm HS}^2,
\quad
\delta(P)^2=\sum_{i<j}\|[A_i^P,A_j^P]\|_{\rm HS}^2.
\tag{22}
$$

Compression satisfies the exact identity

$$
[A_i^P,A_j^P]
=P[A_i,A_j]P-P A_i(I-P)A_jP+P A_j(I-P)A_iP.
$$

Consequently,

$$
\delta(P)\le\delta+\sqrt2\,E(P)^2.
\tag{23}
$$

For a split of $P$ by a gap greater than $r$ of $A_j^P$, the Sylvester equation between the two spectral intervals gives

$$
\sum_i\|(P-Q)A_iQ\|_{\rm HS}^2\le r^{-2}\delta(P)^2.
\tag{24}
$$

The old exterior and the new sibling have orthogonal ranges, so

$$
E(Q)^2\le E(P)^2+r^{-2}\delta(P)^2,
\tag{25}
$$

and the same holds for the other child. If a node has depth $d$, equations (16),(23)–(25) inductively give

$$
E(P)^2\le4d\,\delta^2/r^2,
\qquad \delta(P)\le2\delta.
\tag{26}
$$

Indeed the first bound and $d\le K-1$ imply $\sqrt2E(P)^2\le4\sqrt2K\delta^2/r^2\le\delta$. The child then adds at most $4\delta^2/r^2$.

Each split discards both adjoint off-diagonal blocks, with total tuple norm squared at most $8\delta^2/r^2$. Contributions from different tree nodes are orthogonal in matrix Hilbert–Schmidt space. Since there are at most $K-1$ splits, this proves the first line of (19). The scalar errors inside leaves are orthogonal to this discarded part and satisfy

$$
\sum_{\alpha,i}\|P_\alpha A_iP_\alpha-a_{\alpha i}P_\alpha\|_{\rm HS}^2
\le36\sum_\alpha q_\alpha(q_\alpha-1)^2r^2
\le36K(K-1)^2r^2.
\tag{27}
$$

This proves the stated scalarization error. If two final leaves first separate at a split of $A_j^P$, every Rayleigh quotient on one child lies below every Rayleigh quotient on the other by more than $r$. Their descendant trace means retain that separation in coordinate $j$. This proves the center-separation assertion. The radius bound for the centers is the Hilbert–Schmidt orthogonal-projection inequality.

## Sharp derivative through the recursion

The important point is that the compression derivative involves the small off-block part of $A$, rather than its full radius.

Fix an arbitrary ambient variation $\dot A$. For a node projection $P$, use Kato parallel transport with anti-Hermitian generator $K_P=[\dot P,P]$. The derivative of the compressed matrix in this transported fixed fiber is

$$
\nabla^P A_i^P=P\dot A_iP+P[A_i,K_P]P.
\tag{28}
$$

The second term has exactly one factor $(I-P)A_iP$ or its adjoint. Therefore

$$
\left(\sum_i\|\nabla^P A_i^P\|_{\rm HS}^2\right)^{1/2}
\le |\dot A|+2E(P)\|\dot P\|_{\rm HS}.
\tag{29}
$$

Suppose $\|\dot P\|_{\rm HS}\le D_d r^{-1}|\dot A|$. By (26),

$$
\|\nabla^P A^P\|_{\rm HS}
\le\left(1+4\sqrt K D_d\,\delta/r^2\right)|\dot A|.
\tag{30}
$$

For a child spectral projector, the within-fiber Sylvester formula costs at most $2/r$, and transporting its fiber costs at most $2\|\dot P\|_{\rm HS}$. Hence one can take

$$
D_{d+1}\le2+(2+8\sqrt K\,\delta/r^2)D_d
\le2+3D_d,
\qquad D_0=0.
\tag{31}
$$

Thus $D_d\le3^d-1$, giving the $C_K/r$ projector derivative in (19). In particular (30) is bounded by $C_K|\dot A|$, with no further inverse power of $r$.

Ordered eigenvalues are Lipschitz in the operator norm of their Hermitian matrix. Apply this in the transported fiber to (30). Every gap in (20) has full ambient weak gradient bounded by $C_K$. Equations (21) and the denominator lower bound now give

$$
\sum_a|\nabla_Aw_a|^2\le C_Kr^{-2}.
\tag{32}
$$

The center derivative is equally controlled: the trace is invariant under the fiber transport, and

$$
da_{Pi}[\dot A]=q^{-1}\operatorname{Tr}(\nabla^P A_i^P),
\qquad |da_P[\dot A]|\le q^{-1/2}\|\nabla^P A^P\|_{\rm HS}\le C_K|\dot A|.
\tag{33}
$$

This proves the last line of (19).

## Exact scalar partition and crossing

For exact real scalar rows $\sum_af_a^2=1$ and $\sum_bg_{ab}^2=1$, weak differentiation gives

$$
\sum_{a,b}|\nabla(f_ag_{ab})|^2
=\sum_a|\nabla f_a|^2
+\sum_af_a^2\sum_b|\nabla g_{ab}|^2.
\tag{34}
$$

The mixed term vanishes because $\sum_bg_{ab}\nabla g_{ab}=0$. Compose the node rows using (34). A complete tree has at most $2K-1$ decisions, so (32) proves (17). The number of possible rank-labelled and spatially labelled trees is finite depending only on $K$, for example it is bounded by a crude constant of order $(1+9(K-1))^{2K}$.

A descendant projector is only needed where its ancestor split weights are active. Those weights vanish before the relevant gap can close. The final product weights extend by zero across the inactive boundary, preserving local Lipschitz regularity and the bound (17). The spectral projector itself is smooth on the buffered active branch. Eigenvalue crossings inside retained blocks only affect the Lipschitz ordered-gap functions; they do not require eigenvector selection or produce any inverse internal gap.

Gauge conjugation preserves every ordered gap and conjugates every spectral projection, hence every fixed-labelled scalar weight is gauge invariant. Scalar translations preserve the gaps and projections and translate the centers. Spatial rotation covariance is not claimed for this fixed-coordinate finite row; it may be obtained by a fixed Haar-labelled rotation of the entire construction without changing any bound.

## Application to the paid curvature collar

Suppose $\ell\delta_A^2\le W_{\rm curv}\le2t$. Choose

$$
r=C_0(K)(t/\ell)^{1/4},
\qquad C_0(K)^2\ge8\sqrt2K.
\tag{35}
$$

Then (16) holds uniformly. The peeled tuple is scalar on each retained common cluster up to $C_K(t/\ell)^{1/4}$, and its discarded off-block tuple has the same bound. The ordinary canonical scalar IMS cost is

$$
h^2\sum_\tau|\nabla_Af_\tau|^2
\le C_K h^2\sqrt{\ell/t}.
\tag{36}
$$

With $h=(N^2-1)^{-1}$, $\ell\le N$, and $t=h^\beta$, this is

$$
O_K(h^{7/4-\beta/2})=o(h^{5/3})
\quad\text{whenever }\beta<1/6.
\tag{37}
$$

In particular $\beta=1/12$ gives $O_K(h^{41/24})$. The actual canonical application and the moving external physical pullback are supplied below.

## Canonical coefficient

Let $f$ be an ordinary physical canonical coefficient, with the parent parameters $h,s$, supported in the safe quadratic channel and in $\mathfrak W\le2t$. This can be the coefficient from the accepted [paid curvature collar](core-quadratic-curvature-collar.md); no curvature moment is transferred through an unmodified spectral projection here. Let $f_\tau^{\rm cl}(A)$ be the finite scalar row just constructed, and set

$$
f_\tau=f_\tau^{\rm cl}(A)f.
\tag{38}
$$

All weights are invariant under the full peeled block group, and they do not depend on the bulk matrices or relative-center coordinates. Therefore they preserve the ordinary physical Gauss condition. They multiply every slow-spinor component by the same real scalar. The original selected-spinor label stays fixed, and no Gaussian phase, Slater state, graph Spin factor or fermionic polarization is changed.

For the ordinary canonical selected charge $S$, the exact scalar commutator is
$[S,f_\tau^{\rm cl}]=-ih\,\theta_s(C_s\,d f_\tau^{\rm cl})$.
The real Clifford identity and the exact scalar square sum give

$$
\boxed{
\begin{aligned}
\sum_\tau\|f_\tau\|^2&=\|f\|^2,\\
\sum_\tau q_s[f_\tau]
&=q_s[f]+\frac{h^2}{2}\int
 \sum_\tau|\nabla_A f_\tau^{\rm cl}|^2\,|f|^2\\
&\le q_s[f]+C_Kh^2\sqrt{\ell/t}\,\|f\|^2.
\end{aligned}
}
\tag{39}
$$

The gradient in (39) is the inherited Hilbert–Schmidt metric. Translation invariance removes every scalar-center derivative, so restricting the full block tuple to its trace constraint introduces no additional factor. Locally Lipschitz weights with this bounded weak gradient preserve the physical form domain; the identity follows first on the smooth core and then by closure. The weights neither enlarge the safe support nor impose a boundary condition at an eigenvalue crossing.

On every active branch, the exact peeled tuple is within $C_Kr$ in total Hilbert–Schmidt norm of the commuting tuple

$$
A_i^{\rm sc}=\sum_{\alpha\in\tau}a_{\alpha i}P_\alpha.
\tag{40}
$$

The same branch retains the whole actual matrices $P_\alpha A_iP_\alpha$, their within-cluster fermions, and the explicit discarded off-block bound. Formula (40) is a geometric comparison, not a replacement of the canonical charge by a scalar model.

For $t=h^{1/12}$, equations (2) and (39) give

$$
r\asymp_K h^{7/48},\qquad
\sum_\tau q_s[f_\tau]\le q_s[f]+C_Kh^{41/24}\|f\|^2,
\qquad \frac{41}{24}>\frac53.
\tag{41}
$$

Thus a mass-order canonical coefficient is covered by finitely many actual near-scalar cluster branches with only a smaller-order form cost. The number of branches and the maximum number of retained centers depend on $K$, not on the bulk rank.

The fixed-coordinate scalar row need not preserve spatial symmetry term by term. If a covariant row is needed, apply the entire construction to $R^{-1}A$ and integrate its label over normalized $\operatorname{SO}(9)$ Haar measure. The square-sum and gradient identities persist because spatial rotation is orthogonal in the tuple metric. Derivatives hold the rotation label fixed. No new inverse gap or rank factor is introduced.

## Actual physical pullback

The scalar cluster row also admits a direct pullback to an already localized physical packet. This is useful after a separately paid physical curvature cutoff and does not require commuting a nonlocal native inverse through the row.

Let $P(y)$ be the original rank-$k$ spectral projection of the quadratic color radius $S(y)=\sum_i y_i^2$, with its existing fixed external gap. For a variation $\dot y$, the accepted spectral-gap formula gives

$$
\|\dot P\|_{\rm HS}\le C_a|\dot y|.
\tag{42}
$$

For a radius-dependent scalar threshold, its derivative is a scalar matrix and has no opposite-block entry, so the same estimate applies. Use Kato transport to identify the range of $P(y)$, and put $K_P=[\dot P,P]$. In that transported fiber the derivative of the peeled tuple is exactly

$$
\nabla^P A_i=P\dot y_iP+P[y_i,K_P]P.
\tag{43}
$$

Every term in the second summand contains one external off-block component of $y_i$. Hence, writing $z$ for that normal tuple,

$$
|\nabla^P A|\le|\dot y|+2|z|\|\dot P\|_{\rm HS}
\le C_a|\dot y|.
\tag{44}
$$

The last constant uses only the existing radius and gap buffer; the accepted much smaller normal-width support is also available. No estimate sums over the bulk matrix dimension.

Since each cluster scalar is gauge invariant, its differential does not depend on the internal Kato gauge. Pulling the covectors back using (44) yields

$$
\boxed{
\sum_\tau|\nabla_y(f_\tau^{\rm cl}(A(y)))|^2
\le C_{a,K}r^{-2}.
}
\tag{45}
$$

These pulled-back scalars are invariant under the entire parent gauge group. They commute with the actual density multiplier and graph Spin multiplication. The exact physical selected-charge commutator therefore gives, for a physical packet $\psi$ supported in the buffered actual geometry and in $\mathfrak W(A(y),B(y))\le2t$,

$$
\boxed{
\sum_\tau q_{\rm phys}[f_\tau^{\rm cl}(A(y))\psi]
\le q_{\rm phys}[\psi]
+C_{a,K}h^2\sqrt{\ell/t}\,\|\psi\|^2,
\qquad
\sum_\tau\|f_\tau^{\rm cl}(A(y))\psi\|^2=\|\psi\|^2.
}
\tag{46}
$$

Equation (46) is a local scalar IMS statement on the original physical packet. It does not differentiate a selected vacuum or change the physical fast projection. All original spin, graph, phase and Gauss factors stay inside the unchanged physical charge. If $\psi$ was obtained by a nonlocal native lift, (46) applies after that lift; no commutation of the scalar with its complementary inverse is asserted.

## Native lifted row

The new [weighted native-lift theorem](core-quadratic-weighted-lift.md) supplies an actual physical row $T\psi$ with unchanged native construction and the stronger peeled moment

$$
q[T\psi]\le Q_a+C_a h^{41/24}\|\psi\|^2,\qquad
\|T\psi\|^2\le M_a,\qquad
\|\kappa_A T\psi\|^2\le C_a(h/s)M_a.
\tag{47}
$$

Here $\kappa_A^2=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2$, and the notation includes the original row-label integral. The quantity $Q_a$ is its actual original form, while $M_a\le\|\psi\|^2$. At the original mass window $Q_a\le C_a h^{5/3}\|\psi\|^2$. The whole observation-row norm underlying that bound is retained; no estimate $Q_a\le eM_a$ is substituted.

Put $u_A=\kappa_A^2$. The commutator derivative
$d[A_i,A_j]=[dA_i,A_j]+[A_i,dA_j]$, the fixed peeled radius and (44) imply the actual scalar bound

$$
|\nabla_y u_A|^2\le C_{a,K}u_A.
\tag{48}
$$

Its constant has no bulk-rank factor. Choose
$\nu_r=r^4/(128K^2)$ and a fixed smooth angle $\vartheta$ equal to zero below one and $\pi/2$ above two. Define the exact real scalar pair

$$
c_r=\cos\vartheta(u_A/\nu_r),\qquad
b_r=\sin\vartheta(u_A/\nu_r),\qquad
c_r^2+b_r^2=1.
\tag{49}
$$

The good factor $c_r$ is supported where
$\kappa_A\le r^2/(8K)$, precisely the finite-cluster hypothesis. Equations (47)–(48) give

$$
\boxed{
\|b_rT\psi\|^2\le C_{a,K}(h/s)r^{-4}M_a,
\qquad
q[c_rT\psi]+q[b_rT\psi]
\le q[T\psi]+C_{a,K}\frac{h^3}{sr^8}M_a.
}
\tag{50}
$$

Indeed the scalar gradient square of the pair is
$|\vartheta'(u_A/\nu_r)|^2|\nabla u_A|^2/\nu_r^2$.
Its expectation is bounded by $C\nu_r^{-2}\|\kappa_A T\psi\|^2$. The bad norm uses $b_r^2\le\mathbf1_{\{u_A>\nu_r\}}$. This is a paid physical multiplication after the native lift, using its own untruncated moment.

Apply the exact cluster row to the good vector and set

$$
T_{\rm cl}\psi
=\bigl(f_\tau^{\rm cl}(A(y))\,c_rT\psi\bigr)_\tau.
\tag{51}
$$

The physical IMS estimate (45), with the gap scale $r$, and nonnegativity of the discarded physical form in (50) give

$$
\boxed{
\begin{aligned}
0\le\|T\psi\|^2-\|T_{\rm cl}\psi\|^2
&\le C_{a,K}(h/s)r^{-4}M_a,\\
q[T_{\rm cl}\psi]
&\le Q_a+C_a h^{41/24}\|\psi\|^2
+C_{a,K}\left(\frac{h^3}{sr^8}+\frac{h^2}{r^2}\right)M_a.
\end{aligned}
}
\tag{52}
$$

The cluster row itself loses no norm. The leading energy coefficient remains one because both localizations use exact scalar IMS and the discarded physical form is nonnegative. The same form bound holds for every one of the sixteen physical charges on the same output vectors.

For $r=h^\beta$, $0<\beta<1/6$, the added terms in (52) are $o(h^{5/3})$ and the bad mass tends to zero. In particular the scale matching (41) gives

$$
\boxed{
r=h^{7/48}:\qquad
\|T\psi\|^2-\|T_{\rm cl}\psi\|^2\le C_{a,K}h^{2/3}M_a,
\qquad
q[T_{\rm cl}\psi]\le Q_a+C_{a,K}h^{41/24}\|\psi\|^2.
}
\tag{53}
$$

At this scale the peeled-curvature IMS term is $O(h^{25/12})$, and the cluster IMS term is $O(h^{41/24})$. The bulk retains its original untruncated geometry. No full-$\mathfrak W$ cutoff is needed for this direct peeled-cluster application.

Thus the actual native reconstructed row has a finite peeled-cluster localization with a vanishing norm loss, leading energy coefficient one, and an error below mass order. This statement does not require differentiating a vacuum column. The [separate physical charge-graph reconstruction](core-quadratic-graph-reconstruction.md) retains its stated scope; (53) does not by itself assert its graph estimate for the newly discarded component. Neither a positive original observed norm nor an exact physical child-operator split is inferred.


## Recursive scope

The finite peeled block now has an explicit canonical and physical scalar coverage: finitely many retained near-degenerate clusters, separated branch choices, bounded center derivatives, and a rank-independent first-derivative cost below mass order at the stated scale. A further internal fast reduction still requires the charge/domain theorem at the newly shrinking gaps $r$. The scalar cluster estimate alone does not supply it.

The bulk example prevents a different shortcut. The [accepted actual vacuum-geometry theorem](core-quadratic-vacuum-geometry.md) gives its selected scalar dispersion $d_0=O(\ell^{-1})$, while (12) leaves its bulk distance to commuting tuples equal to $a$. Near compatibility of the actual fast vacua and small $\mathfrak W$ are therefore consistent with a diffuse nonclassical bulk of nonvanishing Hilbert–Schmidt radius.

A recursive treatment must keep that bulk as an interacting child, or develop a separate many-cluster/rank-counting estimate. For orientation, directly resolving the two Pauli bulk eigenspaces uses a component gap of order $\ell^{-1/2}$; the standard uniform inverse-gap scalar budget would be $h^2\ell\asymp h^{3/2}$, above $h^{5/3}$. This is the cost of that elementary method, not a lower bound excluding every alternative bulk reduction.

## Source record

The exact own-unit ENTRY was read in full at the start of batch 59. The published batch-58 geometry and paid canonical collar are accepted interfaces; their proofs were not re-audited. The potential normalization, original quadratic projection and selected-symbol buffer were used from the linked own-unit sources.

The new [weighted native-lift source](core-quadratic-weighted-lift.md) and [physical charge-graph reconstruction source](core-quadratic-graph-reconstruction.md) were read in full for integration. The former supplies the actual peeled moment and native energy in (47); the latter is linked only at its stated separate scope. The direct two-factor peeled collar and its cluster composition are displayed explicitly in (48)–(53).

One existing helper supplied the complete new finite-rank cluster recursion, its covariant derivative induction and scalar partition proof. Its full temporary derivation was read before integration. The actual canonical and physical pullback identities, and the exact admissible diffuse-bulk distance example, are recorded above.

No external retrieval, numerical research computation, other research unit, partner-local or partner-linked source, excluded batch-30 input, expanded agent tree, forum action, index edit or git operation was used. These new results are geometric/form-domain interfaces; they do not settle the original positive-point-spectrum question.

## Sixtieth-batch continuation

The [sixtieth-batch exact scaling](core-quadratic-cluster-scaling.md) fixes every child and center normalization and identifies the critical canonical radius $O(\sqrt N)$. The fixed-rank native threshold supplies a conditional positive kernel observation, but its required IMS constant comparison and actual physical child factorization remain open. The [internal dynamics](core-quadratic-cluster-dynamics.md) includes the slow curvature in the actual modified frozen charge.
