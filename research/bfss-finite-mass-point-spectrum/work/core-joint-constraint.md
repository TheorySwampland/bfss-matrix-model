# Joint angular kernel and scalar transversality

The thirty-sixth-batch [approximate constraint](core-approximate-constraint.md) extends the scalar transversality mechanism to arbitrary vectors: $\lvert\nabla_Sv\rvert^2I\le(64/9)\mathscr T_v+8S_B$. It holds through zero potential and yields $u,Fu\in\ker S_B\Rightarrow u=0$ without the kinetic-endpoint premise. No uniform angular gap or radial count follows.

## Result

The actual pointwise potential kernel is transverse to multiplication by a nonconstant invariant scalar inside the joint kinetic kernel. Put

$$
\mathcal K_A=\bigcap_{\alpha=1}^{16}\ker(A_\alpha-\overline A),
\qquad
\mathcal K_B=\bigcap_{\alpha=1}^{16}\ker(B_\alpha-\overline B),
\qquad
\mathcal K=\mathcal K_A\cap\mathcal K_B.
\tag{1}
$$

For every smooth real scalar $q$ invariant under gauge and spatial rotation, the actual Clifford coefficients imply

$$
\boxed{
\frac1{16}\sum_\alpha
\|[A_\alpha-\overline A,q]u\|^2
\ge\frac78\int_{S^{9d-1}}|\nabla_Sq|^2|u|^2
\qquad(u\in\mathcal K_B).
}
\tag{2}
$$

The norm on the left is the full angular norm. The estimate also holds pointwise before integration wherever $v>0$. In particular,

$$
\boxed{u\in\mathcal K,\quad vu\in\mathcal K_A
\quad\Longrightarrow\quad u=0.}
\tag{3}
$$

Thus a nonzero joint kernel cannot be invariant under scalar-potential multiplication. This does not prove $\mathcal K=0$.

A single common kinetic endpoint has a stronger exact obstruction. If

$$
A_\alpha u=\lambda u,\qquad B_\alpha u=w
\quad\text{for every }\alpha,
\tag{4}
$$

then $w\in\mathcal K$, $Fu\in\mathcal K_A$, and

$$
\boxed{
\delta B_\alpha(Fu)=-\delta A_\alpha(vu),\qquad
\frac78|\nabla_Sv|^2|u|^2
\le\langle Fu,S_B Fu\rangle_{\mathcal F_N}
\le2v|Fu|^2.
}
\tag{5}
$$

Consequently every nonzero endpoint satisfying (4) has strictly positive potential variance after Yukawa multiplication: $Fu\notin\mathcal K_B$. These statements use the actual BFSS frames, rather than arbitrary operator matrices. They are thirty-fifth-batch derivations pending independent review. They supply neither a quantitative spectral gap on $\mathcal K^\perp$ nor a low radial level count.

## Horizontal gradient

Use $d=N^2-1$, $c(z)=\sqrt2\theta(z)$ and the actual frames of [Full charge potential variance](core-potential-variance.md#actual-frame):

$$
(E\xi)^a=\sum_i n_i^a\gamma^i\xi,
\qquad
(b\xi)^a=-\sum_{i<j}[n_i,n_j]^a\gamma^{ij}\xi,
\qquad
E^{\mathsf T}E=I,
\quad b^{\mathsf T}b=2vI,
\quad E^{\mathsf T}b\text{ skew}.
\tag{6}
$$

At a point where $v>0$, write $s=\sqrt{2v}$ and $f=b/s$. For $g=\nabla_Sq$, define

$$
(G\xi)^a=\sum_i g_i^a\gamma^i\xi.
\tag{7}
$$

Tangency gives $\sum_i\langle n_i,g_i\rangle=0$. Spatial-rotation invariance gives $\langle n_i,g_j\rangle=\langle n_j,g_i\rangle$. Clifford contraction therefore gives

$$
E^{\mathsf T}G=0,
\qquad G^{\mathsf T}G=|g|^2I.
\tag{8}
$$

Gauge invariance gives

$$
\sum_i[n_i,g_i]=0.
\tag{9}
$$

The grade-one coefficient in $b^{\mathsf T}G$ at $\gamma^r$ is

$$
\sum_j\langle[n_r,n_j],g_j\rangle
=\left\langle n_r,\sum_j[n_j,g_j]\right\rangle=0.
\tag{10}
$$

All remaining terms have Clifford grade three and are real skew. Hence

$$
f^{\mathsf T}G\text{ is skew}.
\tag{11}
$$

Both symmetries are used: spatial horizontality proves (8), while gauge horizontality proves (11).

## Clifford estimate

Let $\mathcal W=\operatorname{span}_{\mathbb R}(\operatorname{im}E,\operatorname{im}f)$. The relations in (6) imply that

$$
J(E\xi)=f\xi,
\qquad J(f\xi)=-E\xi
\tag{12}
$$

define a well-defined orthogonal complex structure on $\mathcal W$. Indeed the displayed transformation preserves the Gram matrix of every pair $E\xi+f\eta$, because $E^{\mathsf T}f$ is skew, and its square is minus the identity. It therefore preserves every linear relation. Since $\operatorname{im}E$ has real dimension sixteen, $\mathcal W$ has at least eight complex modes.

The common $+s$ eigenspace of the sixteen $B_\alpha=-is\,c(E_\alpha)c(f_\alpha)$ is the Clifford vacuum associated with one sign of $J$ on $\mathcal W$, tensored with the unrestricted residual Clifford module on $\mathcal W^\perp$. The common $-s$ eigenspace is the opposite vacuum. Their direct sum is $\ker S_B$, as proved in [Full charge potential variance](core-potential-variance.md#mean-drift-spectrum).

Define the Hermitian mean symbol

$$
H_g=-\frac i{16}\sum_\alpha c(E_\alpha)c(G_\alpha),
\qquad
\mathscr M=EG^{\mathsf T}-GE^{\mathsf T}.
\tag{13}
$$

Here $E_\alpha$ and $G_\alpha$ denote the columns of the two frames. By (8),

$$
H_g=\frac18\mathcal J_{\rm Cl}(\mathscr M),
\qquad
\mathcal J_{\rm Cl}(\mathscr M)=-\frac i2\theta^{\mathsf T}\mathscr M\theta,
\qquad
\|\mathscr M\|_{\rm HS}^2=32|g|^2.
\tag{14}
$$

First take a pure Clifford vacuum on the whole fermion coefficient space whose complex structure $J_*$ extends either sign of (12). The elementary quadratic Clifford variance formula, also used in [Common kinetic highest weight](core-joint-highest-weight.md#vacuum-clifford-reduction), is

$$
\langle\mathcal J_{\rm Cl}(\mathscr M)\rangle
=-\frac14\operatorname{Tr}(\mathscr M J_*),
\qquad
\operatorname{Var}\mathcal J_{\rm Cl}(\mathscr M)
=\frac14\|\mathscr M_{\rm anti}\|_{\rm HS}^2,
\qquad
\mathscr M_{\rm anti}=\frac12(\mathscr M+J_*\mathscr M J_*).
\tag{15}
$$

Its mean vanishes: by (11)--(12), $\operatorname{Tr}(\mathscr M J_*)$ is, up to sign, $2\operatorname{Tr}(G^{\mathsf T}f)=0$. Since the last operation in (15) is an orthogonal projection on skew matrices,

$$
\langle H_g^2\rangle
\le\frac1{256}\|\mathscr M\|_{\rm HS}^2
=\frac18|g|^2.
\tag{16}
$$

This bound extends to every state in either common potential eigenspace, including arbitrary residual states. Each factor $H_g$ contains a Clifford vector from $\mathcal W$, because every $E_\alpha$ lies there. After taking expectation in the fixed active vacuum, $H_g^2$ depends on the residual state only through its two-point covariance. Every residual fermion covariance is a convex combination of pure Gaussian covariances: put its real skew covariance in two-dimensional blocks with parameters in $[-1,1]$, and independently average the two choices of sign in each block. Thus its second moment in (16) is a convex combination of moments already bounded there.

There are no cross terms between the two common potential eigenspaces. They differ in the occupation of all the active complex modes, of which there are at least eight. A quadratic Clifford operator can change at most two active occupations, and its square at most four. Therefore neither $H_g$ nor $H_g^2$ connects these two spaces. We have proved the pointwise operator estimate

$$
\boxed{P_B H_g^2P_B\le\frac18|g|^2P_B,}
\tag{17}
$$

where $P_B$ is the full pointwise projection onto $\ker S_B$. The argument remains valid when the active dimension drops at a saturated cross-Gram singular value.

## Scalar multiplication

The first-order angular formula is $A_\alpha=a-C_\alpha\Gamma_\alpha\cdot\nabla_S$. Consequently

$$
[A_\alpha,q]=-c(E_\alpha)c(G_\alpha).
\tag{18}
$$

The sixteen Hermitian symbols $-ic(E_\alpha)c(G_\alpha)$ each square to $|g|^2I$. Their mean is (13). The Hilbert-space variance identity and (17) therefore yield, pointwise for $u\in\ker S_B$,

$$
\begin{aligned}
\frac1{16}\sum_\alpha|[\delta A_\alpha,q]u|^2
&=|g|^2|u|^2-|H_gu|^2\\
&\ge\frac78|g|^2|u|^2.
\end{aligned}
\tag{19}
$$

The noncommuting set $\{v>0\}$ has full spherical measure. Integrating proves (2), and the bounded smooth coefficients make the inequality valid for every angular $L^2$ section in $\mathcal K_B$.

If also $u,qu\in\mathcal K_A$ in the first-order domain, the left side of (2) vanishes. Hence $|\nabla_Sq|u=0$ almost everywhere. For $q=v$, the real analytic scalar potential is nonconstant on the connected sphere: it vanishes at commuting configurations and is positive at noncommuting ones. The coordinate rotation fields span every tangent space, so at least one analytic derivative $(n_\mu\partial_{n_\nu}-n_\nu\partial_{n_\mu})v$ is not identically zero. The critical set is contained in its zero set. A nonzero real analytic scalar on a connected analytic manifold has a measure-zero zero set, proving that $\{\nabla_Sv=0\}$ has spherical measure zero. This proves (3) without any assumption about a section's support or analyticity.

More quantitatively, for $u\in\mathcal K$,

$$
\boxed{
\langle vu,S_Avu\rangle
\ge\frac78\int|\nabla_Sv|^2|u|^2.
}
\tag{20}
$$

The weight on the right can vanish near critical configurations, so (20) is not a uniform angular gap.

## Common endpoint

Assume (4) on the common smooth domain. The actual identities

$$
A_\alpha^2-A_\alpha=\mathcal L,
\qquad B_\alpha^2=2v,
\qquad \{A_\alpha+1,B_\alpha\}=2F
\tag{21}
$$

give

$$
(A_\alpha+\lambda+2)w=2Fu,
\qquad B_\alpha w=2vu.
\tag{22}
$$

Thus $w\in\mathcal K$. Write $t=A_\alpha w$, independent of $\alpha$. The square identity gives $A_\alpha t=\mathcal Lw+t$, also independent of $\alpha$. Therefore $t\in\mathcal K_A$, and (22) gives $Fu\in\mathcal K_A$.

Apply the last identity of (21) to $w$ and center in $\alpha$:

$$
2\delta A_\alpha(vu)+\delta B_\alpha t=0.
\tag{23}
$$

Using $t=2Fu-(\lambda+2)w$ and $w\in\mathcal K_B$ proves the first equality in (5). Squaring and averaging gives an exact identity,

$$
\langle Fu,S_BFu\rangle
=\langle vu,S_Avu\rangle,
\tag{24}
$$

whose integrands agree pointwise after using (18). Applying (19) with $q=v$, and $0\le S_B\le2vI$, proves the rest of (5). For nonzero $u$, (3) or the critical-set argument proves that this common quantity is strictly positive.

The conclusion is deliberately one step weaker than an endpoint exclusion: $u$ and $w$ may both lie in $\mathcal K$, while $Fu$ lies only in $\mathcal K_A$ and $vu$ only in $\mathcal K_B$. Their failure to lie in the intersection is quantitatively linked by (24). No invariance of the whole joint kernel under $\overline B$, $F$ or $v$ has been assumed.
