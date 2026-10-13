# Approximate angular constraint without a potential gap

The thirty-seventh-batch [propagation note](core-constraint-propagation.md) proves actual exponential lower-potential observation and an exact mean-drift identity. The latter separates centered kinetic and potential matrix elements between low radial states at $O(h^{1/3})$. These matrix elements do not control outgoing Yukawa or potential images, so the commutator closure identified below remains open.

## Result

The actual invariant-scalar transversality has a quantitative extension to every angular vector, with no gap assumption on the potential variance. Use the centered operators

$$
\delta A_\alpha=A_\alpha-\overline A,
\qquad
\delta B_\alpha=B_\alpha-\overline B,
\qquad
S_B=\frac1{16}\sum_\alpha(\delta B_\alpha)^2=2v-\overline B^2.
\tag{1}
$$

For a smooth real scalar $q$ invariant under gauge and spatial rotation, put

$$
\mathscr T_q=\frac1{16}\sum_\alpha
[\delta A_\alpha,q]^*[\delta A_\alpha,q].
\tag{2}
$$

This is a bounded multiplication operator: the first-order derivatives cancel in the commutators. At every point with $v>0$,

$$
\boxed{
\mathscr T_q
\ge\frac9{64}|\nabla_Sq|^2I
-\frac9{64}\frac{|\nabla_Sq|^2}{v}\,S_B.
}
\tag{3}
$$

For the actual potential, $|\nabla_Sv|^2\le8v$. Thus the singular ratio disappears and gives the principal conclusion

$$
\boxed{
|\nabla_Sv|^2I\le\frac{64}{9}\mathscr T_v+8S_B.
}
\tag{4}
$$

Every coefficient in (4) is independent of $N$. The inequality holds through $v=0$ and through every degeneracy of the pointwise potential frequencies. It does not require closeness to a chosen kernel projection. Its exact-kernel coefficient is weaker than the $7/8$ coefficient in [Joint angular kernel](core-joint-constraint.md); the gain here is stability with a controlled potential-variance error.

There is also an exact multiplier identity, valid on the physical angular space,

$$
\boxed{[\delta B_\alpha,F]=-[\delta A_\alpha,v].}
\tag{5}
$$

For a sixteen-component row use $\|z\|_{\rm row}^2=16^{-1}\sum_\alpha\|z_\alpha\|^2$, and let $\mathcal B u=(\delta B_\alpha u)_\alpha$. Equations (4)--(5) imply, for every physical angular $u\in L^2$,

$$
\boxed{
\big\||\nabla_Sv|u\big\|^2
\le\frac{64}{9}\|\mathcal B(Fu)-F\mathcal B u\|_{\rm row}^2
+8\|\mathcal B u\|_{\rm row}^2.
}
\tag{6}
$$

In particular, with the established actual Yukawa bound $\|F\|\le\kappa_N=4\sqrt{2Nd}$, $d=N^2-1$,

$$
\boxed{
\big\||\nabla_Sv|u\big\|^2
\le\frac{128}{9}\langle Fu,S_BFu\rangle
+\left(\frac{4096}{9}Nd+8\right)\langle u,S_Bu\rangle.
}
\tag{7}
$$

Thus simultaneous small potential variance of $u$ and $Fu$ forces weighted concentration near the critical set of the scalar potential. Neither (4) nor (7) gives an unweighted lower bound on that set. These are new thirty-sixth-batch derivations, pending independent review; they do not establish a radial count or determine the positive point spectrum.

## Actual horizontal frame

Retain the actual fermion coefficient maps from [Full charge potential variance](core-potential-variance.md#actual-frame):

$$
(E\xi)^a=\sum_i n_i^a\gamma^i\xi,
\qquad
(b\xi)^a=-\sum_{i<j}[n_i,n_j]^a\gamma^{ij}\xi,
\qquad c(z)=\sqrt2\theta(z).
\tag{8}
$$

At $v>0$ write $s=\sqrt{2v}$ and $f=b/s$. For $g=\nabla_Sq$, let $(G\xi)^a=\sum_i g_i^a\gamma^i\xi$. Gauge and spatial invariance of $q$ give the exact relations established in [Joint angular kernel](core-joint-constraint.md#horizontal-gradient):

$$
E^{\mathsf T}E=f^{\mathsf T}f=I,
\quad E^{\mathsf T}f\text{ skew},
\quad E^{\mathsf T}G=0,
\quad G^{\mathsf T}G=|g|^2I,
\quad f^{\mathsf T}G\text{ skew}.
\tag{9}
$$

For clarity, the two horizontal cancellations have different sources. Tangency and spatial invariance make $\langle n_i,g_j\rangle$ symmetric and trace free, proving $E^{\mathsf T}G=0$. Gauge invariance gives $\sum_i[n_i,g_i]=0$, eliminating the grade-one component of $b^{\mathsf T}G$; its remaining grade-three component is skew.

Where $g\ne0$, set $Z=G/|g|$ and define two dimensionless Hermitian Clifford means,

$$
\beta=\frac{\overline B}{s}
=-\frac i{16}\sum_\alpha c(E_\alpha)c(f_\alpha),
\qquad
h=-\frac i{16}\sum_\alpha c(E_\alpha)c(Z_\alpha).
\tag{10}
$$

The sixteen individual terms defining $\beta$ are Hermitian involutions, so $\|\beta\|\le1$ and

$$
I-\beta^2=\frac{S_B}{s^2}.
\tag{11}
$$

The frames $E$ and $Z$ are mutually orthogonal. Therefore the sixteen involutions $-ic(E_\alpha)c(Z_\alpha)$ commute, and

$$
\operatorname{spec}h\subset\{-1,-7/8,\ldots,7/8,1\}.
\tag{12}
$$

Let $P$ project onto the two extreme eigenspaces $h=\pm1$, and write $Q=I-P$. This auxiliary projection is used only pointwise in a finite Clifford calculation. It is not a potential-kernel projection and is never differentiated. Equation (12) gives

$$
h^2\le P+\frac{49}{64}Q.
\tag{13}
$$

## Endpoint compression

The key estimate is

$$
\boxed{P\beta^2P\le\frac18P.}
\tag{14}
$$

Here the cross Gram matrix $E^{\mathsf T}f$ can be arbitrarily degenerate. To prove (14), decompose the actual potential frame as

$$
f=ET+ZR+Y,
\qquad
T=E^{\mathsf T}f,
\quad R=Z^{\mathsf T}f,
\quad E^{\mathsf T}Y=Z^{\mathsf T}Y=0.
\tag{15}
$$

Both $T$ and $R$ are real skew. Since $f$ is an isometry,

$$
\|T\|_{\rm HS}^2+\|R\|_{\rm HS}^2+\|Y\|_{\rm HS}^2=16.
\tag{16}
$$

The active real coefficient space $\mathcal W_0=\operatorname{im}E\oplus\operatorname{im}Z$ has dimension thirty-two. Either extreme eigenspace of $h$ is its sixteen-mode Clifford vacuum, with complex structure $J_*E=\pm Z$, tensored with the unrestricted residual module. First choose a pure Gaussian vacuum on the residual module as well. Put

$$
\mathscr M=Ef^{\mathsf T}-fE^{\mathsf T},
\qquad
\beta=\frac18\mathcal J_{\rm Cl}(\mathscr M),
\qquad
\mathcal J_{\rm Cl}(\mathscr M)=-\frac i2\theta^{\mathsf T}\mathscr M\theta.
\tag{17}
$$

The vacuum expectation of $\beta$ vanishes, because $\operatorname{Tr}(\mathscr M J_*)$ is, up to sign, $2\operatorname{Tr}(Z^{\mathsf T}f)=2\operatorname{Tr}R=0$. The quadratic Clifford variance formula gives

$$
\langle\beta^2\rangle
=\frac1{256}\|\mathscr M_{\rm anti}\|_{\rm HS}^2,
\qquad
\mathscr M_{\rm anti}=\frac12(\mathscr M+J_*\mathscr M J_*).
\tag{18}
$$

The decomposition (15) evaluates this norm without a gap or an inverse Gram matrix. The $T$ contribution to $\mathscr M$ is $-2ETE^{\mathsf T}$; its anti-complex projection has squared norm $2\|T\|_{\rm HS}^2$. The $R$ contribution is $-ERZ^{\mathsf T}-ZRE^{\mathsf T}$; it is already anti-complex and has squared norm $2\|R\|_{\rm HS}^2$. The $Y$ contribution is $EY^{\mathsf T}-YE^{\mathsf T}$; its anti-complex projection has squared norm $\|Y\|_{\rm HS}^2$, since its original and complex-rotated matrices have orthogonal $E$ and $Z$ factors. These three contributions are mutually orthogonal. Thus

$$
\begin{aligned}
\|\mathscr M_{\rm anti}\|_{\rm HS}^2
&=2\|T\|_{\rm HS}^2+2\|R\|_{\rm HS}^2+\|Y\|_{\rm HS}^2\\
&=16+\|T\|_{\rm HS}^2+\|R\|_{\rm HS}^2\le32.
\end{aligned}
\tag{19}
$$

This proves (14) for either active vacuum and Gaussian residual states. It also proves it for arbitrary residual states: $\beta$ has no residual-residual quadratic term, so its squared expectation after fixing the active vacuum depends only on the residual two-point covariance. A real skew covariance has canonical block parameters in $[-1,1]$ and is a convex combination of pure Gaussian covariances obtained by choosing the two signs independently in each block. The same bound therefore holds for every residual state. Finally, $\beta^2$ has Clifford degree at most four and cannot connect the two active vacua, which differ in all sixteen occupations. This removes cross terms and proves (14) on their full direct sum.

## Variance estimate

For any fiber vector $u$, put

$$
p=\|Pu\|^2,
\qquad
e=\left\langle u,\frac{S_B}{s^2}u\right\rangle.
\tag{20}
$$

Equations (11), (14), and $\|\beta\|\le1$ imply

$$
\begin{aligned}
\|u\|^2-e
=\|\beta u\|^2
&\le\left(\frac1{\sqrt8}\|Pu\|+\|Qu\|\right)^2\\
&\le\frac12\|Pu\|^2+\frac43\|Qu\|^2.
\end{aligned}
\tag{21}
$$

The last line is the elementary inequality $(a+b)^2\le4a^2+(4/3)b^2$. Rearranging gives

$$
p\le\frac25\|u\|^2+\frac65e.
\tag{22}
$$

By (13),

$$
\begin{aligned}
\|u\|^2-\|hu\|^2
&\ge\frac{15}{64}\|Qu\|^2\\
&\ge\frac9{64}\|u\|^2-\frac9{32}e.
\end{aligned}
\tag{23}
$$

The angular Leibniz rule is $[A_\alpha,q]=-c(E_\alpha)c(G_\alpha)$. Its centered row variance is therefore

$$
\langle u,\mathscr T_q u\rangle
=|g|^2\bigl(\|u\|^2-\|hu\|^2\bigr).
\tag{24}
$$

Substitution of $s^2=2v$ in (23)--(24) proves (3). Points with $g=0$ satisfy it trivially.

For completeness, the rank-independent force bound follows directly from the actual potential $v=\tfrac12\sum_{i<j}\|[n_i,n_j]\|^2$. Its ambient gradient in spatial component $i$ is, up to sign, $\sum_j[n_j,[n_i,n_j]]$. The Hermitian commutator inequality gives

$$
\begin{aligned}
\|\nabla v\|^2
&\le2\sum_i\left(\sum_j\|n_j\|\,\|[n_i,n_j]\|\right)^2\\
&\le2\sum_{i,j}\|[n_i,n_j]\|^2=8v,
\end{aligned}
\tag{25}
$$

where $\sum_j\|n_j\|^2=1$. Orthogonal tangential projection can only reduce this norm. Equations (3) and (25) prove (4) where $v>0$. At $v=0$ the gradient vanishes, so (4) holds there as well. This extension involves no division by $v$ and no continuity assumption on any kernel projection.

## Exact commutator

The established physical angular identities are

$$
B_\alpha^2=2v,
\qquad
\{A_\alpha+1,B_\alpha\}=2F.
\tag{26}
$$

Their commutator gives

$$
2[B_\alpha,F]
=[B_\alpha,\{A_\alpha+1,B_\alpha\}]
=[B_\alpha^2,A_\alpha+1]
=-2[A_\alpha,v].
\tag{27}
$$

Subtracting the label average proves (5). The calculation is first on the smooth physical core. Both sides are bounded multipliers, so it extends to all physical angular $L^2$ sections. In particular, there is no kinetic-endpoint assumption in (5)--(7).

Equation (5) implies $\langle u,\mathscr T_vu\rangle=\|\mathcal B(Fu)-F\mathcal B u\|_{\rm row}^2$. This proves (6), and $(a+b)^2\le2a^2+2b^2$ together with $\kappa_N^2=32Nd$ proves (7). An available bound for $F\mathcal B u$ can replace the global $\kappa_N$ estimate; the exact form (6) retains that correlation.

An exact-kernel consequence is stronger than requiring a common harmonic endpoint: if $u$ and $Fu$ both lie in $\ker S_B$, then (6) gives $|\nabla_Sv|u=0$. The scalar potential is nonconstant and real analytic, and its critical set has spherical measure zero, as shown in [Joint angular kernel](core-joint-constraint.md#scalar-multiplication). Hence

$$
\boxed{u\in\ker S_B,\quad Fu\in\ker S_B\quad\Longrightarrow\quad u=0.}
\tag{28}
$$

This is a failure of invariance under Yukawa multiplication, not an assertion that the potential kernel or the joint kinetic-potential kernel is zero.

## Radial interpretation

For the actual radial drift $M_\alpha(r)=A_\alpha/r+r^2B_\alpha$, define the centered row $\mathcal M_r u=(\delta M_\alpha(r)u)_\alpha$. A scalar multiplier commutes with every $B_\alpha$, so

$$
\mathcal M_r(vu)-v\mathcal M_r u
=r^{-1}([\delta A_\alpha,v]u)_\alpha.
\tag{29}
$$

For $u\in H^1$ and fixed $r>0$, (4) becomes

$$
\boxed{
\big\||\nabla_Sv|u\big\|^2
\le\frac{64}{9}r^2
\|\mathcal M_r(vu)-v\mathcal M_r u\|_{\rm row}^2
+8\langle u,S_Bu\rangle.
}
\tag{30}
$$

The individual radial rows require the first-order angular domain; their difference is the bounded multiplier in (29), which extends to all $L^2$. This bound measures the defect in transporting scalar-potential multiplication through the actual centered radial constraint. It retains both the original row and the row after multiplication by $v$. Neither term may be dropped from the difference.

For example, on $\{|\nabla_Sv|\ge\eta\}$ with $\eta>0$, the squared norm of $u$ is bounded by $\eta^{-2}$ times any of the right sides of (6), (7), or (30). This is a quantitative localization statement away from the critical set. It supplies no control where the force vanishes, and the rank growth in the simplified estimate (7) can be significant. The estimates are for full angular images: a finite retained system must include the outgoing parts of $\mathcal B(Fu)$ and $\mathcal M_r(vu)$ rather than replace them by compressed rows.

No uniform positive gap of $S_B$, differentiable potential-kernel bundle, scalar-potential invariance of the joint kernel, or angular regularity gain has been assumed. Additional radial information is still required to turn these coefficient and graph constraints into a spectral count.
