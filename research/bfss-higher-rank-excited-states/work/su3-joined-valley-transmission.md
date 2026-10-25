# SU(3) joined valley transmission

Date: 2026-10-25. Batch: 103. The retained physical valley admits an exact transmission reduction with one coherent boundary operator and a source containing no derivative of the unknown field. The interface lies in the actual binary/regular overlap; its two sides retain the original complete Hamiltonian. The reduction removes the separate ordinary shape-cutoff currents from the equation. It does not estimate the resulting transmission inverse or replace a binary child by a free product.

The research [entry](../ENTRY.md) was read fully, together with the current first next step in [status](../STATUS.md). The accepted inputs are the [shrinking valley source](su3-shrinking-valley-source.md), its [actual chart join](su3-shrinking-valley-chart-join.md), and the [physical cover](su3-numerical-physical-cover.md). The companion [coherent shape connection](su3-coherent-shape-connection.md) describes the same cancellation in the redundant chart row. The new result here is a closed actual transmission operator, its exact derivative-free source, and the complete observed response that still needs a bound. These deductions await independent review.

## Fixed physical problem

Keep the actual physical Hamiltonian, all ordinary labels and the unchanged active height:

\[
\begin{gathered}
H=H_3^{\rm phys}=-\tfrac12\Delta+V+F,
\qquad q=\sqrt{2V}/\rho,\qquad \rho=|X|,\\
p=1+M,\quad M\ge1,\quad E\in[M/2,M],
\quad R=2^{800}p,\quad \sigma=2^{24}\log(2p),\\
a=(\sigma/R)^{1/2},\qquad \mu=aR/8,
\qquad z=E+i\zeta,\qquad
\zeta=2^{-19500}\sqrt M\,p^{-5}.
\end{gathered}
\tag{1}
\]

Let

\[
\Omega_{\rm v}=\{\rho<3R\}\cup\{q<3a\},
\qquad H_{\rm v}=H_{\rm v}^D,
\qquad R_{\rm v}(z)=(H_{\rm v}-z)^{-1}.
\tag{2}
\]

The Dirichlet realization in (2) is the one original physical form restriction. In particular, its nonnegative closed form \(q_{\rm v}\) contains the original bosonic potential, Yukawa matrix, gauge condition and full Clifford carrier. No internal energy band is removed.

The already proved smooth multiplier \(b\) and its complete source obey

\[
\begin{gathered}
N(z)=[H,b](H-z)^{-1},\qquad
\|N(z)\|\le\epsilon_{\rm src}
=2^{-15}/\log(2p),\\
b(H-z)^{-1}
=e_{\rm v}R_{\rm v}(z)r_{\rm v}(b+N(z)),
\qquad
\|(1-b)(H-z)^{-1}\|\le4\mu^{-2}.
\end{gathered}
\tag{3}
\]

These inputs are not reproved here. They retain every physical source and every possible point or continuous branch.

## Actual separating surface

To make the transmission operator concrete, use the existing intrinsic binary foot \(X=C+B+Y\), with \(r=|C|\), \(b_c=|B|\), wherever that foot is defined. The symbol \(b_c\) distinguishes the child radius from the multiplier \(b\) in (3). Put

\[
\varepsilon=2^{-12},\qquad
\alpha=\varepsilon^2/8=2^{-27},\qquad
s(X)=\frac{2b_c^2}{r^2+b_c^2},\qquad
s_*=\frac32\alpha.
\tag{4}
\]

Split (2) into three open physical pieces, ignoring their measure-zero common boundary:

\[
\begin{aligned}
\Omega_c&=\Omega_{\rm v}\cap\{\rho<4R\},\\
\Omega_b&=\{\rho>4R,\ q<3a,\ \text{binary foot defined},\ s<s_*\},\\
\Omega_r&=\bigl(\Omega_{\rm v}\cap\{\rho>4R\}\bigr)
\setminus\overline{\Omega_b}.
\end{aligned}
\tag{5}
\]

The exterior boundary between \(\Omega_b\) and \(\Omega_r\) is the literal surface \(s=s_*\). It has no boundary at a binary chart failure: on \(s\le s_*\), the child ratio is below \(\varepsilon/2\), while the actual normal width is at most \(2q<6a\). Both are strictly inside the accepted binary foot domain. At \(s=s_*\),

\[
\frac{\varepsilon}{4}<\frac{b_c}{r}<\frac{\varepsilon}{2}.
\tag{6}
\]

The surface is smooth. In the true-normal bundle coordinates, changing the child radial coordinate at fixed center gives
\(\partial_{b_c}s=4b_cr^2/(r^2+b_c^2)^2>0\). The local addition map is a diffeomorphism, so this nonzero differential remains nonzero in physical coordinates. This argument uses a moving normal frame, not an inadmissible variation that holds a full-child normal vector fixed while changing its base.

The interface is inside the actual regular chart as well. Here is a direct verification that does not assume regular activity in advance. The full-child principal-axis identity and the external commutator bound give, whenever \(b_c\ge\varepsilon r/4\) and the binary row is active,

\[
B=B_0+Z,\qquad
|Z|\le\frac{\kappa_B}{b_c}
\le16\varepsilon^{-1}q,
\qquad |Y|\le2q.
\tag{7}
\]

Thus \(A=C+B_0\) is a commuting tuple within \(2^{17}q\) of \(X\). Its inner squared root ratio differs from \(s(X)\) by at most \(2|Z|^2/r^2\); its two external ratios are bounded away from zero. A nearest commuting tuple \(A'\) exists because the commuting cone is closed, and \(|A'-A|\le2|X-A|\le2^{18}q\). Gap stability keeps \(A'\) regular; normal stationarity and the accepted nearest-foot theorem then identify it with the genuine unique regular foot. Root-ratio stability changes the inner squared ratio by at most \(2^{23}q/r\). At \(r\ge\rho/2>2R\), \(q<3a\), these two errors sum to less than \(\alpha/8\). Hence on (6) with \(s=s_*\), the actual inner ratio lies in \((11\alpha/8,13\alpha/8)\), and the two external switches equal one. Both original coarse rows are active there.

The same argument shows that \(\Omega_r\) lies in the regular foot domain. If a point there had zero regular raw weight, the accepted low-potential cover would make the binary row active. Its ratio would be at least \(s_*\), and (7) would give a genuine regular foot with inner squared ratio greater than \(\alpha\), a contradiction. Thus (5) has the stated physical binary and regular meanings.

Let \(\Sigma\) be the union of \(\{\rho=4R\}\cap\Omega_{\rm v}\) and the exterior surface \(s=s_*\). Its junctions with the valley wall are allowed. All surfaces are gauge- and rotation-invariant. In particular, the splitting does not choose ordinary angular labels. The binary interior includes the growing noncommuting child family from the chart-join note; (7) is used only near the interface.

## One common trace space

Let \(\mathcal V=D(q_{\rm v})\), equipped with the positive energy norm

\[
\|u\|_{\mathcal V,p}^2=q_{\rm v}[u]+p\|u\|^2.
\tag{8}
\]

Let \(\mathcal V_D\) be the closed subspace obtained by imposing zero trace on \(\Sigma\), in addition to the original valley boundary condition. Equivalently, it is the closure in (8) of physical form-core functions supported away from \(\Sigma\). Its associated operator is the actual direct sum

\[
H_D=H_c^D\oplus H_b^D\oplus H_r^D,
\qquad R_D(z)=(H_D-z)^{-1}.
\tag{9}
\]

Each summand is the original Hamiltonian with a temporary Dirichlet wall. In particular, \(H_b^D\) is not \(H_2-\Delta_C/2\) on an independent product. It retains the cone, complete child, physical metric, connections and potential. Every summand is nonnegative by restriction of the original nonnegative physical form.

The common physical trace Hilbert space is the quotient

\[
\mathcal G_p=\mathcal V/\mathcal V_D,
\qquad
\|g\|_{\mathcal G_p}^2
=\inf_{[u]=g}\bigl(q_{\rm v}[u]+p\|u\|^2\bigr).
\tag{10}
\]

This definition specifies the trace at the noncompact interface and its junctions without assuming an unweighted global kinetic estimate. On a bounded smooth piece it is the usual common Dirichlet trace with its induced norm. Opposite sides share one trace because (10) is taken from the original global form domain. Independent boundary data or incompatible junction values are not added.

Let \(P_0:\mathcal G_p\to\mathcal V\) be the unique lift orthogonal to \(\mathcal V_D\) in (8). Then

\[
q_{\rm v}[v,P_0g]+p\langle v,P_0g\rangle=0
\quad(v\in\mathcal V_D),\qquad
\|P_0g\|_{\mathcal V,p}=\|g\|_{\mathcal G_p},
\qquad \|P_0\|_{\mathcal G_p\to\mathcal H_{\rm v}}\le p^{-1/2}.
\tag{11}
\]

Thus \(P_0\) is the actual Poisson lift at energy \(-p\). Adjoint signs below use inner products antilinear in the first argument. Boundary operators are represented using the norm (10), rather than silently changing to an unweighted surface \(L^2\) norm.

## Actual transmission operator

For the same nonreal \(z\) as in (1), set

\[
\boxed{
P(z)=\bigl[I+(z+p)R_D(z)\bigr]P_0,
\qquad
\Lambda_p(z)=I-(z+p)P_0^*P(z).
}
\tag{12}
\]

The first map preserves the trace and solves \((H-z)P(z)g=0\) weakly inside each piece. Indeed, (11) gives the negative-energy residual \(-(z+p)P_0g\), which the displayed Dirichlet correction cancels. For any lift \(v\) of a trace \(h\),

\[
\langle h,\Lambda_p(z)g\rangle_{\mathcal G_p}
=q_{\rm v}[v,P(z)g]-z\langle v,P(z)g\rangle.
\tag{13}
\]

Changing \(v\) by a vector in \(\mathcal V_D\) does not change (13). Taking \(v=P_0h\) and using its (8)-orthogonality proves exactly the second formula in (12).

On smooth local data, (13) is the sum of the outward conormal derivatives \(\frac12\partial_{\nu_j}P(z)g\) from all pieces incident on the interface. Thus \(\Lambda_p(z)\) is the Riesz representation, in (10), of the actual summed Dirichlet-to-Neumann form. The full density and Clifford transitions are already included because (13) is written in the common physical form. It is not a sum of independently chosen free normal derivatives.

For every nonreal \(z\), \(\Lambda_p(z)\) is boundedly invertible. A domain-safe proof uses the orthogonal decomposition
\(\mathcal V=\mathcal V_D\oplus P_0\mathcal G_p\) in (8). The form \(q_{\rm v}-z\) is invertible on \(\mathcal V\to\mathcal V^*\), and its \(\mathcal V_D\) block is invertible because \(H_D\) is self-adjoint. Its Schur complement is exactly (13). This argument supplies the common domain as well as the inverse; it makes no assertion of a limiting real-energy inverse.

The normalized inverse has the unconditional bound

\[
\boxed{
\|\Lambda_p(z)^{-1}\|
\le\sup_{\lambda\ge0}\frac{\lambda+p}{|\lambda-z|}
\le1+\frac{|z+p|}{\zeta}
\le1+\frac{2p}{\zeta}.
}
\tag{14}
\]

For the first inequality, represent \(q_{\rm v}-z\) on the Hilbert space (8). Its inverse has the displayed spectral bound, and the boundary block of that inverse is \(\Lambda_p(z)^{-1}\). Formula (14) retains the full inverse-height loss. The mere existence of this actual inverse is therefore not the missing positive observation bound.

## Derivative-free source and exact response

Let \(F\in\mathcal H_{\rm v}\) be arbitrary. The exact boundary forcing is

\[
\boxed{
s_z(F)=P(\bar z)^*F
=P_0^*\bigl[I+(z+p)R_D(z)\bigr]F.
}
\tag{15}
\]

This is a bounded Hilbert-space source; it contains no boundary derivative of \(F\) and no derivative of the unknown solution. Its direct numerical source bound is

\[
\|s_z(F)\|_{\mathcal G_p}
\le p^{-1/2}
\bigl(\|F\|+|z+p|\,\|R_D(z)F\|\bigr).
\tag{16}
\]

The factor \(p^{-1/2}\) is the paid norm of the energy-normalized trace lift. The Dirichlet response in the same formula is retained; (16) is not a height-free estimate of the complete source.

The single boundary equation and full reconstruction are

\[
\boxed{
\Lambda_p(z)g=s_z(F),\qquad
R_{\rm v}(z)F
=R_D(z)F+P(z)\Lambda_p(z)^{-1}s_z(F).
}
\tag{17}
\]

To verify the source sign, first test the reconstructed vector against \(v\in\mathcal V_D\); the Dirichlet equation and the homogeneous Poisson equation give the required volume forcing. Testing against \(P_0h\) gives
\(\Lambda_p(z)g=P_0^*F+(z+p)P_0^*R_D(z)F\), precisely (15). These two test spaces span \(\mathcal V\), proving (17) by uniqueness. In classical language, the sum of the outward conormal derivatives of \(R_D(z)F+P(z)g\) is zero. The two opposite interface currents cancel before any norm is taken.

In particular, no term of the form \([H,\chi_b]u\) or \([H,\chi_r]u\) occurs in (15)--(17). The order-one integrated separate shape current has been replaced by exact continuity and conormal matching. The price is the true transmission inverse \(\Lambda_p(z)^{-1}\), not a small asserted norm of each original current. Artificial Dirichlet wall poles in the two terms of (17) must also be combined coherently; neither term alone is the original physical response.

The exact optical sign on the boundary is useful:

\[
\begin{aligned}
\operatorname{Im}\Lambda_p(z)&=-\zeta P(z)^*P(z),\\
\operatorname{Im}\Lambda_p(z)^{-1}
&=\zeta\Lambda_p(z)^{-*}P(z)^*P(z)\Lambda_p(z)^{-1}
\ge0.
\end{aligned}
\tag{18}
\]

For the first line use the lift \(v=P(z)g\) in (13), then polarize. The second line follows from the inverse identity. Thus the boundary map retains its actual positive response instead of imposing an outgoing condition by hand. At the fixed height (1), no real radiation limit or point-state exclusion follows from this sign alone.

## Exact remaining observed operator

Use the unchanged capture radius and margin

\[
L=2^{4835}p,\qquad \kappa_*=2^{-14672}p^{-4},
\qquad X_L=\mathbf1_{\{\rho<L\}},
\qquad P_{\rm v}=\mathbf1_{\{\rho<R\}\cup\{q<a\}},
\qquad A=X_LP_{\rm v}.
\tag{19}
\]

The smooth multiplier satisfies \(bA=A\). The actual complete volume and boundary source maps to be used in (17) are therefore

\[
\begin{aligned}
\mathcal F_z&=r_{\rm v}\bigl[A+N(z)A\bigr],
&\|\mathcal F_z\|&\le1+\epsilon_{\rm src},\\
\mathcal S_z&=P(\bar z)^*\mathcal F_z,\\
\mathcal U_z&=R_D(z)\mathcal F_z
+P(z)\Lambda_p(z)^{-1}\mathcal S_z.
\end{aligned}
\tag{20}
\]

Every operator in (20) is now specified on the actual physical domains (2), (5) and (10). Combining (3) and (17) gives the exact response identity

\[
e_{\rm v}\mathcal U_z=b(H-z)^{-1}A,
\qquad
\bigl|\|\zeta(H-z)^{-1}A\|-\zeta\|\mathcal U_z\|\bigr|
\le4\zeta\mu^{-2}.
\tag{21}
\]

The right side is at most \(2^{-20316}\sqrt M\,p^{-6}\). If
\(B_\zeta(E)=\zeta\operatorname{Im}(H-z)^{-1}\), the complete physical optical identity is
\(\|AB_\zeta(E)A\|=\|\zeta(H-z)^{-1}A\|^2\). The previously proved coercive-observation deletion has error less than \(\kappa_*/4\). Consequently the concrete sufficient remaining estimate is

\[
\boxed{
\zeta\left\|
R_D(z)\mathcal F_z
+P(z)\Lambda_p(z)^{-1}P(\bar z)^*\mathcal F_z
\right\|
\le2^{-7337}p^{-2}.
}
\tag{22}
\]

Indeed, the right side is \(\sqrt{\kappa_*}/2\), and the error in (21) divided by \(\sqrt{\kappa_*}\) is at most \(2^{-12980}\). Equation (22) would give \(\|AB_\zeta A\|<\kappa_*/2\), hence \(\|X_LB_\zeta X_L\|<3\kappa_*/4\). This is the actual compact observation target, not a proposed small norm for the unrestricted global resolvent, whose continuous spectrum must remain.

The bound (22) has not been proved. The already small normal-cut source remains in \(\mathcal F_z\); passing it through \(P(\bar z)^*\) or the inverse in (22) requires the displayed response norms. Smallness of \(N(z)\) alone supplies none of those bounds. Likewise, estimating the Dirichlet and boundary terms separately may lose their cancellation near an artificial wall pole.

The unresolved object is now the explicitly defined coherent transmission response (22), or a radiation estimate for that same actual source. Its complete child, ordinary angular, core and binary/regular branches remain. The result supplies the closed reduced operator and source requested by the current interface; it does not resolve the positive-point-spectrum question.
