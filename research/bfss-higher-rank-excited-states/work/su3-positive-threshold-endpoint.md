# SU(3) positive threshold endpoint

Date: 2026-10-16. Batch: 052. Status: the actual unrestricted SU(3) resolvent, after subtraction of its true local point spectrum, is bounded with one physical position weight at each end throughout every compact positive energy window. This includes positive child thresholds and all angular types. It gives a correlated product localization estimate for the complete SU(3) child. Endpoint norm continuity and a growing-energy constant are not asserted. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The construction uses the exact [opening return elimination](smooth-opening-return-elimination.md), its [optical source](positive-threshold-optical-source.md), and [radiation-free source division](radiation-free-source-division.md). The [continuous threshold inverse](su3-positive-threshold-continuous-resolvent.md) proves the corresponding $s>1$ theorem and its true pole subtraction. The all-angular critical free estimate is already proved in [SU(2) zero free resolvent](su2-zero-free-resolvent.md). The earlier [finite-sector endpoint](positive-threshold-endpoint-localization.md) supplies the same spectral consequence in a restricted setting; that restriction is removed here by the actual full-space return construction.

## Statement

Put $H=H_3$, $\rho=\langle X\rangle$, and $\mathcal H_a=L^2_a$ in physical coordinates. Fix a positive child point energy $\tau$. Let $P_\tau$ be the complete physical eigenprojection of $H$ at $\tau$, possibly zero, and $Q_\tau=1-P_\tau$. There are $d>0$ and $C<\infty$ such that

$$
\boxed{
\sup_{|z-\tau|<d,\ \operatorname{Im}z\ne0}
\|\rho^{-1}Q_\tau(H-z)^{-1}Q_\tau\rho^{-1}\|
\le C.
}
\tag{1}
$$

Shrink $d$ so that there is no other parent eigenvalue in this neighborhood. This is possible by the already established finite total positive point multiplicity on compact windows. No finite angular restriction is imposed.

More generally, let $I\Subset(0,\infty)$ be compact, choose a slightly larger positive compact neighborhood $I_+$, and let $P_I$ be the sum of all actual parent eigenprojections in $I_+$. It is finite rank. With $Q_I=1-P_I$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-1}Q_I(H-\lambda-i\mu)^{-1}Q_I\rho^{-1}\|
\le C_I.
}
\tag{2}
$$

The constant depends on the fixed window and the actual matching inverse. There is no estimate for its growth as the window moves to high energy.

## Free endpoint with an improved source

Write $T=-\Delta_y/2$ on the full nine-dimensional opening space, with its complete finite child and center-fermion fiber, and $R_0(\zeta)=(T-\zeta)^{-1}$. Center weights below are $r=\langle y\rangle$. The critical radial multiplier in the free-resolvent note gives

$$
\sup_{\zeta\notin[0,\infty)}
\||y|^{-1}R_0(\zeta)|y|^{-1}\|\le\frac1{\sqrt3}.
\tag{3}
$$

Its whole-space version follows from the same calculation by sending the inner radius to zero. Since $r^{-1}\le |y|^{-1}$ and $|y|\le r$, it implies, uniformly on a bounded physical half-neighborhood of zero,

$$
R_0(\zeta):L^2_1\longrightarrow L^2_{-1}.
\tag{4}
$$

The two real boundary families and their strong limits on these spaces are included in the free proof. Their common zero limit is the Newton inverse. The norm continuity available with weights strictly greater than one is not being assumed at this endpoint.

There is, however, norm continuity and compactness if only the source weight is improved. For each fixed $\sigma>1$ in the finite range used below,

$$
\boxed{
R_0(\zeta):L^2_\sigma\longrightarrow L^2_{-1}
\text{ is compact and norm continuous at }\zeta=0.
}
\tag{5}
$$

Here is a direct proof. Let $\xi_M$ be a smooth cutoff to $r\le2M$, equal to one for $r\le M$. Equation (4) gives

$$
\|R_0(\zeta)(1-\xi_M)\|_{L^2_\sigma\to L^2_{-1}}
\le C M^{1-\sigma}.
\tag{6}
$$

For the compact source, the zero-energy weight theorem gives
$R_0(0)\xi_M:L^2_\sigma\to L^2_1$, with a finite constant depending on $M$. Consequently the ordinary resolvent identity is valid and gives

$$
(R_0(\zeta)-R_0(0))\xi_M
=\zeta R_0(\zeta)R_0(0)\xi_M.
\tag{7}
$$

For fixed $M$ the norm of (7) tends to zero by (4). First taking $M$ large in (6), then $\zeta$ small, proves the asserted norm continuity. This works for arbitrary approaches within either closed physical half-plane.

Compactness can be seen without an endpoint compact embedding. The zero inverse maps compact sources to $L^2_{1+\epsilon}$ for any fixed $0<\epsilon<3/2$, and local ellipticity gives local $H^2$ bounds. Thus $R_0(0)\xi_M:L^2_\sigma\to L^2_1$ is compact. Equation (7) makes $R_0(\zeta)\xi_M$ compact into $L^2_{-1}$ for every parameter under consideration. The uniform tail approximation (6) proves (5). These statements concern the source-improved map, not the map in (4).

## Critical return space

Keep the actual regular reference, inner cutoff, massive normalization and finite correction fixed as in the opening-elimination note. Its exact bordered equation is

$$
\mathcal L(z)=
\begin{pmatrix}
T-\zeta+V(z)&b(z)\\
\ell(z)&a(z)
\end{pmatrix},\qquad \zeta=z-\tau.
\tag{8}
$$

Set $X_1=L^2_{-1}$ and choose the regular physical reference weight $t=3/4$. Its existing unfiltered source estimates imply

$$
V(z):X_1\longrightarrow L^2_{3/2},\qquad
b(z):\mathbb C^m\longrightarrow L^2_{7/4},\qquad
\ell(z):X_1\longrightarrow\mathbb C^m.
\tag{9}
$$

Indeed the local interaction gains $5/2$ weights, while the feedback output has weight $5/2-t=7/4$. On an input of weight $-1$ the smaller output is $3/2$. These maps are norm continuous on the fixed reference half-neighborhood; they include the actual collar and every finite reference coordinate.

Equations (5) and (9) show that

$$
\mathcal A_1(z)=
\begin{pmatrix}
1+R_0(\zeta)V(z)&R_0(\zeta)b(z)\\
\ell(z)&a(z)
\end{pmatrix}
\tag{10}
$$

is identity plus a compact operator on $X_1\oplus\mathbb C^m$, and is norm continuous at $z=\tau$ from either physical side. Thus it is Fredholm of index zero at the endpoint. Compactness of the entire endpoint free inverse was neither needed nor asserted.

The kernel at $\tau$ is exactly the true physical eigenspace under reconstruction. To verify that the already proved kernel identification applies, use $X_1\subset L^2_{-s}$ for any $1<s<5/4$. A kernel vector of (10) is therefore in the previous return class. Its smooth high/low bootstrap, optical identity and radiation-free division put its reconstruction in $D(H)$ with energy $\tau$. Conversely every physical eigenvector has all moments below $5/2$, so its extraction lies in $X_1$. The coordinate extraction is injective on the kernel by the exact return identity. This also shows that both boundary branches have the same kernel.

## Physical forcing and reconstruction

Use the notation $P=J_dD^{-1/2}$, $F=ED^{-1/2}$ and $B$ for the finite reference columns. For a physical source $g\in\mathcal H_1$, the return forcing is exactly

$$
g_{\mathrm o}(z)=\sqrt\gamma\,[P(\bar z)^*-F(\bar z)^*G_{\mathrm r}(z)]g,
\qquad
d(z)=B^*G_{\mathrm r}(z)g.
\tag{11}
$$

The source and reference estimates give

$$
\|g_{\mathrm o}(z)\|_{L^2_1}+|d(z)|
\le C\|g\|_{\mathcal H_1}.
\tag{12}
$$

For the first term this is the weighted dual of the actual map $P:L^2_{-1}\to\mathcal D_{-1}$. For the second term, the reference maps $g$ into $\mathcal D_{-3/4}$ and the adjoint source gains $5/2$ weights, producing the stronger opening weight $7/4$. The finite row is bounded by the moments of $B$. Thus (4) controls the right side $(R_0g_{\mathrm o},d)$ of the preconditioned equation uniformly in the critical space.

The reconstructed physical response is

$$
u=G_{\mathrm r}(z)g
+\sqrt\gamma\,P(z)f
+G_{\mathrm r}(z)[Bc-\sqrt\gamma F(z)f].
\tag{13}
$$

Its map from $(g,f,c)$ to $\mathcal H_{-1}$ is bounded uniformly and norm continuous in the coordinate variables. The regular source $Ff$ has weight $3/2$, so the reference can again be used at weight $3/4$. All these are actual physical maps; no physical complementary gap is assigned to the reference's open channels.

For nonreal $z$, the inverse coordinate relation is

$$
\binom f c
=\operatorname{diag}(D(z)^{-1/2},1)
(\sqrt\gamma I,B)^*u.
\tag{14}
$$

The fixed extraction and massive inverse are bounded at weight $-1$. Consequently

$$
\|(f,c)\|_{X_1\oplus\mathbb C^m}
\le C\|u\|_{\mathcal H_{-1}},\qquad
\|u\|_{\mathcal H_{-1}}
\le C\bigl(\|g\|_{\mathcal H_1}+\|(f,c)\|\bigr).
\tag{15}
$$

The finite Gram factor and the finite reference coordinates stay in (8)--(15).

## True pole subtraction

Every vector in $\operatorname{Ran}P_\tau$ has physical moments below $5/2$. Hence $P_\tau$ and $Q_\tau$ act boundedly on both $\mathcal H_1$ and $\mathcal H_{-1}$.

Suppose (1) fails arbitrarily close to $\tau$. Choose a sequence $z_n\to\tau$ in one physical half-plane and normalized projected responses with

$$
(H-z_n)u_n=g_n,\qquad
Q_\tau u_n=u_n,\qquad
\|u_n\|_{\mathcal H_{-1}}=1,\qquad
\|g_n\|_{\mathcal H_1}\longrightarrow0.
\tag{16}
$$

For nonreal parameters these are actual physical resolvent vectors. Their return coordinates $x_n=(f_n,c_n)$ are bounded by (15). By (12), (4) and (10),

$$
\mathcal A_1(z_n)x_n\longrightarrow0.
\tag{17}
$$

Write $\mathcal A_1=1+\mathcal K_1$. Norm continuity and compactness of $\mathcal K_1(\tau)$ make a subsequence of $x_n$ converge in $X_1\oplus\mathbb C^m$ to a kernel coordinate $x$. The reconstruction (13) then converges in $\mathcal H_{-1}$ to the physical threshold eigenvector $u=\mathcal U^\pm(\tau)x$. Its norm is one by (16).

On the other hand, each $u_n$ is orthogonal to every threshold eigenvector. That pairing passes to the limit because those eigenvectors belong to $\mathcal H_1$. Thus $u$ is orthogonal to the whole threshold eigenspace while belonging to it, a contradiction. This proves a uniform bound in some punctured neighborhood of $\tau$, which is (1). No first derivative of the return matrix or the reference inverse was used.

For (2), the child point set is finite on each compact positive window. Use finitely many neighborhoods of the form (1), together with the established [nonthreshold physical LAP](su3-nonthreshold-continuous-resolvent.md) on the remaining compact set. Removing the additional finitely many parent eigenprojections is bounded at the two endpoint weights. A finite cover proves (2).

## Correlated product localization

Let $\omega$ be a bounded child spectral factor with norm at most one and compact support inside the fixed positive window. Let $T_y\ge0$ be any independent outer operator and put $\mathcal K=H_3+T_y$. For sufficiently small $a>0$ and any multiplication cutoff $\chi_L$ supported in $\rho\le L$ with norm at most one,

$$
\boxed{
\|\chi_L Q_I\omega(H_3)
\mathbf1_{\{|\mathcal K-E|\le a\}}\|
\le C_I\sqrt a\,L.
}
\tag{18}
$$

To prove it, first take a child spectral interval $[e-a,e+a]$ whose center lies in the neighborhood controlled by (2). Positivity of the imaginary resolvent gives

$$
Q_I\mathbf1_{[e-a,e+a]}(H_3)
\le2a\,\operatorname{Im}[Q_I(H_3-e-ia)^{-1}Q_I].
\tag{19}
$$

Sandwich by $\chi_L,\chi_L^*$ and use (2). This yields the square of (18) in the child space. The extra factor $\omega(H_3)$ is a contraction commuting with the spectral projection and $Q_I$. In the spectral representation of $T_y$, apply this bound at $e=E-t$. If the child interval misses the support of $\omega$, the fiber vanishes; otherwise, for small enough $a$, its center lies in the fixed neighborhood. Taking the essential supremum over outer fibers proves (18), with arbitrary child/outer energy correlations and no multiplicity factor.

In particular, with $a=cR^{-2}$ and $L=\delta R\ge1$,

$$
\boxed{
\|\chi_{\delta R} Q_I\omega(H_3)
\mathbf1_{\{|H_3+T_y-E|\le cR^{-2}\}}\|
\le C_I\sqrt c\,\delta.
}
\tag{20}
$$

This is the full-angular positive-child localization input for a deeper cluster calculation. It retains the actual finite point projection and the stated order of the spatial and spectral factors. Applying it to an actual higher-rank extraction still requires its separate source and geometry estimates.

The critical free inverse itself generally fails norm continuity at zero: sources escaping to radius $|\zeta|^{-1/2}$ preserve the scale-invariant difference. Accordingly this note claims boundedness at weight one. The compact return is norm continuous because its interaction supplies the additional source weight in (9). None of these statements constructs or excludes a positive eigenvalue, or settles the unbounded-positive-point-spectrum assertion.
