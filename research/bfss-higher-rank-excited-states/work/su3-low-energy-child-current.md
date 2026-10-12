# SU(3) low-energy child current

Date: 2026-10-12. Status: an actual low-energy relative estimate for the adapted SU(2) current, supplying a fixed continuous-child current for the SU(3) proper channel. Ground-shift Hardy upgrades the charge extraction to a homogeneous estimate. The charge-current identity then gives an explicit relative error $O(\sqrt\delta)$ below child energy $\delta$. A bounded ground-space correction removes ground--continuous cross terms. No time average depending on the parent energy is needed. These deductions have not been independently reviewed.

The input is the actual embedding and charge block estimate in [SU(2) adapted Mourre](su2-adapted-mourre.md), the ground-shift Hardy estimate in [all-rank zero Green](all-rank-zero-green.md), and the generator bound in [aggregate weak virial](su3-aggregate-weak-virial.md). The result does not assert an assembled SU(3) Mourre theorem.

## Result

Write $H=H_2=Q^2$, $\beta=\langle B\rangle$, and let $\Pi_0$ be the actual ground-space projection. Let $A=IaI^*$ be the existing adapted SU(2) generator, with $a=\tfrac12(y\cdot p+p\cdot y)$ on the scalar channel. Define its weak Hamiltonian current by $\mathfrak c_H(A)$ and put

$$
\mathfrak k_A[u]=\mathfrak c_H(A)[u]-2\|Qu\|^2.
\tag{1}
$$

There is a fixed constant $C$ such that, for $u\in D(H)\cap(1-\Pi_0)\mathcal H$,

$$
\boxed{
|\mathfrak k_A[u]|
\le C\|Qu\|\,\|Hu\|+C\|Hu\|^2.
}
\tag{2}
$$

In particular, with $\Pi_\delta=\mathbf1_{(0,\delta]}(H)$,

$$
\boxed{
\Pi_\delta\,\mathfrak c_H(A)\,\Pi_\delta
\ge(2-C\sqrt\delta-C\delta)\,H\Pi_\delta.
}
\tag{3}
$$

The same estimate holds after further compression to the continuous subspace. For a fixed smooth compact upper energy filter $\eta$, the normalized filtered remainder

$$
H^{-1/2}P_{\mathrm c}\eta(H)\,
\bigl(\mathfrak c_H(A)-2H\bigr)\,
\eta(H)P_{\mathrm c}H^{-1/2}
\tag{4}
$$

is a compact bounded operator, with the inverse half-powers interpreted through the homogeneous form construction below. No unfiltered relative-compactness assertion is made.

Choose $\delta_0>0$ so that the coefficient in (3) is at least one. Fix $0\le\eta\le1$, equal to one on $[0,\delta_0/2]$, with nonnegative spectral support in $[0,\delta_0]$. Then

$$
\begin{aligned}
P&=1-\Pi_0,\qquad A_{\mathrm{low}}=P\eta(H)A\eta(H)P,\\
B_{\mathrm{low}}&=i[H,A_{\mathrm{low}}]\in\mathcal B(\mathcal H),\\
\boxed{\quad B_{\mathrm{low}}\ge H\eta(H)^2P\ge0.\quad}
\end{aligned}
\tag{5}
$$

Both the filter and the current are fixed once. In particular their constants do not diverge when the SU(3) parent energy tends to zero.

## Homogeneous extraction

Use the exact physical scalar extraction $L=I^*$ and its defect

$$
F=SL-LQ,\qquad S^2=-\tfrac12\Delta_y,\qquad r=\langle y\rangle.
\tag{6}
$$

The physical cutoff in $L=J^*\tau$ includes the inner radial cutoff. It is one on the support of the compact fast kernel away from the fixed radial collar, so exterior conic derivatives do not enter $F$. Its derivatives satisfy $|d\tau|\le C\beta^{-1}$. The actual ground-shift Hardy estimate gives

$$
\|\beta^{-1}v\|\le C\|Qv\|,
\qquad v\in D(Q)\cap P\mathcal H.
\tag{7}
$$

On the exterior write $\tau v=Jf+g$, where $f=Lv$ and $J^*g=0$. Put

$$
\mathfrak a(v)=\|Qv\|+\|\beta^{-1}v\|.
$$

The actual retained charge blocks imply

$$
\|QJf\|\le C\bigl(\|\nabla f\|+\|r^{-1}f\|\bigr),
\qquad
\|Qg\|\le C\bigl(\mathfrak a(v)+\|\nabla f\|\bigr).
\tag{8}
$$

Here $\|r^{-1}f\|\le C\|\beta^{-1}v\|$ by the exact physical weight comparison. The second estimate follows from $Qg=Q(\tau v)-QJf$ and the charge product rule. Compact radial terms obey the same estimate because their local $L^2$ norm is controlled by $\|\beta^{-1}v\|$.

On an exterior annulus $r\asymp R$, the established diagonal and complementary block estimates are

$$
\begin{aligned}
\|(A_{\mathrm{ch}}-S)f\|
&\le C\bigl(R^{-3}\|\nabla f\|+R^{-5/2}\|f\|\bigr),\\
\|Ug\|&\le C\bigl(R^{-3/2}\|Qg\|+R^{-1}\|g\|\bigr),\\
q_H[g]&\ge cR\|g\|^2.
\end{aligned}
\tag{9}
$$

They are estimates for the actual physical form compression. Sum them with a compatible dyadic partition; the partition derivatives cost only $\beta^{-1}v$ or $r^{-1}f$. Since $Sf=LQv+Fv$, increasing the fixed inner radius gives

$$
\|\nabla f\|\le C\mathfrak a(v)+\varepsilon\|Qg\|,
\tag{10}
$$

with $\varepsilon$ small enough to absorb (8). Hence $\|\nabla f\|+\|Qg\|\le C\mathfrak a(v)$. The global exterior complementary gap further gives $\|g\|\le C\mathfrak a(v)$.

Multiply the defect estimate by $r$. The diagonal terms in (9) become $R^{-2}\|\nabla f\|+R^{-3/2}\|f\|$, while the complementary term becomes $R^{-1/2}\|Qg\|+\|g\|$. The resulting square sum is bounded by $C\mathfrak a(v)^2$. This proves

$$
\boxed{
\|\nabla Lv\|+\|r^{-1}Lv\|+\|rFv\|
\le C\mathfrak a(v)\le C\|Qv\|,
\qquad v\perp\ker H.
}
\tag{11}
$$

The same calculation retains the useful tail:

$$
\|\mathbf1_{r>R}rFv\|\le CR^{-1/2}\|Qv\|.
\tag{12}
$$

For its complementary term, the localized gap and (8)--(10) give $\|g_{r>R}\|\le CR^{-1/2}\mathfrak a(v)$, including the radial localization error. The diagonal terms decay faster. The fixed radial collar is absent from the tail.

There is also a homogeneous bound for the omitted channel mass. Since $L$ is a contraction, put $M=(1-L^*L)^{1/2}$. The exact decomposition gives

$$
\|Mv\|^2=\|v\|^2-\|Lv\|^2
=\|(1-\tau^2)^{1/2}v\|^2+\|g\|^2.
$$

The exterior part outside the smaller scalar tube is massive: $V_4\ge c_\delta\beta^4$ and $V_F\ge-C\beta$. A smooth squared IMS partition therefore bounds its norm by $C\mathfrak a(v)$; the remaining fixed inner region is controlled by the weighted norm in $\mathfrak a(v)$. Together with the complementary gap this proves

$$
\boxed{\ \|Mv\|\le C\|Qv\|,\qquad v\perp\ker H.\ }
\tag{13}
$$

Equations (11) and (13) are homogeneous estimates on the ground complement. The earlier inhomogeneous extraction bound alone would not suffice for the conclusion at zero.

## Charge-current identity

Use inner products antilinear in the first variable and

$$
\mathfrak c_Q(A)[x,y]
=i\bigl(\langle Qx,Ay\rangle-\langle Ax,Qy\rangle\bigr).
$$

Since $i[S,a]=S$, the exact extraction identity is

$$
\mathfrak c_Q(A)[x,y]
=\langle Lx,S Ly\rangle
+i\bigl(-\langle Fx,aLy\rangle+\langle aLx,Fy\rangle\bigr).
\tag{14}
$$

On the physical smooth core,

$$
\mathfrak c_H(A)[u]
=\mathfrak c_Q(A)[Qu,u]+\mathfrak c_Q(A)[u,Qu].
\tag{15}
$$

Set $f=Lu$ and $h=LQu$. Substitute (14) into (15), and only then use $Sf=h+Fu$. The result is

$$
\begin{aligned}
\mathfrak k_A[u]
={}&-2\|MQu\|^2+2\operatorname{Re}\langle h,Fu\rangle\\
&+2\operatorname{Im}\langle FQu,af\rangle
+2\operatorname{Im}\langle Fu,ah\rangle.
\end{aligned}
\tag{16}
$$

This identity contains no second slow derivative. In particular one must not first replace $LHu$ by a scalar second-order equation and estimate $SaLu$ separately.

For every ground-orthogonal $v$, (11) gives

$$
\|r^{-1}aLv\|
\le C\bigl(\|\nabla Lv\|+\|r^{-1}Lv\|\bigr)
\le C\|Qv\|.
\tag{17}
$$

Apply (11), (13), and (17) to both $v=u$ and $v=Qu$; the latter remains ground-orthogonal. The main cross term is bounded by $\|r^{-1}h\|\|rFu\|\le C\|Hu\|\|Qu\|$. The last two pairings have the same bound. The missing-channel term is at most $C\|Hu\|^2$. This proves (2). On $\Pi_\delta\mathcal H$, $\|Hu\|\le\sqrt\delta\|Qu\|$, proving (3).

All weighted pairings in (16) extend continuously to $D(H)\cap P\mathcal H$ by these estimates. One may derive them first with compact physical cutoffs and lower energy cutoffs, then pass through the displayed bounded maps. Thus the assertion is a weak-current identity and does not assume that a general low-energy spectral vector lies in $D(A)$.

## Relative compactness at zero

Let $\eta$ be any fixed smooth compact upper filter, and write formally

$$
\mathcal B=H^{-1/2}P_{\mathrm c}\eta(H).
$$

This notation is used initially with a positive lower energy cutoff. Equation (7) and $\|Q\mathcal B\|\le\|\eta\|_\infty$ define its weighted homogeneous extension. No unweighted boundedness of $\mathcal B$ is asserted.

The operators $rF\mathcal B$ and $rFQ\mathcal B$ are compact. Their tails tend to zero in norm by (12). On each fixed physical ball, Hardy bounds the local $L^2$ norm of $\mathcal B$, while $H\mathcal B=H^{1/2}P_{\mathrm c}\eta(H)$ is bounded. Physical local elliptic regularity therefore bounds the local $H^2$ norm. Rellich compactness into local $H^1$, followed by the actual first-order extraction defect with its smooth compact fast kernel, gives compactness of each bounded-radius piece. The same argument applies to $Q\mathcal B$, since both its ordinary norm and its Hamiltonian image are bounded.

The operators $r^{-1}LQ\mathcal B$, $r^{-1}aL\mathcal B$, and $r^{-1}aLQ\mathcal B$ are bounded by (11) and (17). The remaining map $MQ\mathcal B$ is compact by the existing compact omitted-channel estimate: $M(H+1)^{-1/2}$ is compact, and $(H+1)^{1/2}Q\mathcal B$ is bounded. The statement for $M$ follows equivalently from the compact comparison for $1-II^*$ and its positive square root.

Factoring each pairing in (16) now proves compactness of (4). This is a compact relative error after a fixed upper filter, together with the explicit small-energy rate (3). It is stronger than ordinary compactness of the filtered Mourre remainder and avoids a time-average convergence rate entirely.

## Ground removal and fixed filter

The established global generator estimate is

$$
\|Av\|\le C_A\bigl(\|\beta Qv\|+\|v\|\bigr).
\tag{18}
$$

Every ground vector lies in $D(A)$, by approximation in this estimate and $Q\phi=0$. Since the ground space is finite-dimensional, $A\Pi_0$ is bounded finite rank. Therefore

$$
P\eta A\eta P-\eta A\eta
=-\Pi_0A\eta-\eta A\Pi_0+\Pi_0A\Pi_0
\tag{19}
$$

is bounded finite rank, with $\eta(0)=1$. Its range and adjoint range have the fixed energy support of $\eta$, so its commutators with every physical charge are bounded. The filtered weak current is consequently exactly the compression of the original one:

$$
B_{\mathrm{low}}=P\eta\,\mathfrak c_H(A)\,\eta P.
\tag{20}
$$

Equation (3) proves (5). In particular the ground block and all its cross terms vanish identically. The known SU(2) positive point-energy gap allows the fixed filter to be chosen below the first positive child point energy if desired.

The proper-tube bound remains the established one, with a bounded finite-rank addition:

$$
\|A_{\mathrm{low}}f\|
\le C\delta_{\mathrm{tube}}\|r_{\mathrm{out}}Qf\|+C_\eta\|f\|,
\tag{21}
$$

when the original physical input is supported in $\beta\le\delta_{\mathrm{tube}}r_{\mathrm{out}}$. The filter and projection are applied after that support condition. No support preservation by a spectral projection is used.

Even for the optional scaled family $\eta_\delta(H)=\chi(H/\delta)$, $0<\delta\le\delta_0$, this generator estimate has a uniform additive constant. Charge Fourier calculus gives $\|[\beta,Q\eta_\delta(H)]\|\le C$ and $\|[\beta,H\eta_\delta(H)]\|\le C\sqrt\delta$; the apparently divergent $\|[\beta,\eta_\delta(H)]\|=O(\delta^{-1/2})$ is always accompanied by a charge in (18). With ground removal included, the useful bounds are

$$
\begin{aligned}
\|A_{\mathrm{low},\delta}f\|
&\le C\|\beta Qf\|+C\|f\|,\\
\|[Q,A_{\mathrm{low},\delta}]f\|
&\le C\delta\|\beta f\|+C\sqrt\delta\|f\|.
\end{aligned}
\tag{22}
$$

There is a stronger charge-relative estimate for this ground-removed current:

$$
\boxed{
\|i[Q_\alpha,A_{\mathrm{low}}]v\|
\le C_\eta\|Q_\alpha v\|,
\qquad v\in D(Q_\alpha).
}
\tag{23}
$$

To prove it, test (14) between $\eta(H)Px$ and $\eta(H)Pv$. The principal term is bounded by $C\|x\|\|Q_\alpha v\|$ using the contraction $L$ and (11). Each defect pairing is bounded, by (11) and (17), by $C\|Q_\alpha\eta(H)Px\|\|Q_\alpha\eta(H)Pv\|\le C_\eta\|x\|\|Q_\alpha v\|$. Duality proves (23), including the norm-continuous extension of the initially defined weak commutator. The argument applies to every physical charge; removal of the ground projection ensures that each input satisfies the homogeneous estimates.

In particular, a bulk charge residual of norm $o(\sqrt E)$ paired with $[Q_\alpha,A_{\mathrm{low}}]f$, where $\|Q_\alpha f\|=O(\sqrt E)$, contributes $o(E)$ to the charge-to-Hamiltonian conversion. This uses (23), rather than the coarser spatial-growth estimate (22).

For the fixed current (5), no varying filter is needed. It supplies a uniform positive child form on the low strip; the actual SU(3) outer extraction, high-band source, neck, and compact-core terms still have to be included in any conclusion about zero accumulation.
