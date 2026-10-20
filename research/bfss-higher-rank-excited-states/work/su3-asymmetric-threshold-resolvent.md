# SU(3) asymmetric threshold resolvent

Date: 2026-10-20. Batch: 065. Status: an asymmetric extension of the actual pole-subtracted SU(3) threshold resolvent, including its charge-form version. It permits an output weight strictly below one when the source supplies the complementary weight. This is a new weighted realization of the existing exact return, not an inference from its symmetric critical bound alone. The deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

The actual inputs are [opening return elimination](smooth-opening-return-elimination.md), [physical kernel identification](positive-threshold-optical-source.md), and the projected-response argument in [continuous threshold resolvent](su3-positive-threshold-continuous-resolvent.md). The [critical endpoint](su3-positive-threshold-endpoint.md) already proves the symmetric one-weight bound. The free multiplier below supplies the additional asymmetric estimate needed to move the actual return to a stronger output space.

## Statement

Let \(H=H_3\), let \(\rho=\langle X_3\rangle\) be the full physical child radius, and write

$$
\mathcal H_b=\{u:\rho^b u\in\mathscr H_3\}.
\tag{1}
$$

Fix a compact positive interval \(I\Subset(0,\infty)\), a slightly larger compact positive neighborhood \(I_+\), and the complete finite point projection \(P_I\) of \(H\) in \(I_+\). Put \(Q_I=1-P_I\). For

$$
\boxed{
\frac12<a<1,\qquad 2-a<\sigma<2,
}
\tag{2}
$$

the actual reduced resolvent satisfies

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\in I\\0<|\operatorname{Im}z|\le1}}
\bigl\|\rho^{-a}Q_I(H-z)^{-1}Q_I\rho^{-\sigma}\bigr\|
<\infty.
}
\tag{3}
$$

It has separate norm-continuous boundary values from the two physical sides on \(I\). Reflection gives the transposed bound with \(a\) and \(\sigma\) interchanged. All complete physical eigenspaces and angular types are retained.

For one fixed physical charge \(S\), \(S^2=H\), define

$$
\mathcal D_b=\{u:\rho^b u\in D(S)\},
\qquad
\mathcal Y_b=(\mathcal D_{-b})^*.
\tag{4}
$$

The same reduced family is bounded and separately norm continuous as

$$
\boxed{
Q_I(H-z)^{-1}Q_I:
\mathcal Y_\sigma\longrightarrow\mathcal D_{-a}.
}
\tag{5}
$$

The constants concern this fixed positive interval and these fixed strict weights. There is no assertion at child energy zero, no growing-energy bound, and no unweighted one-leg assertion.

## Free asymmetric multiplier

Let \(T=-\Delta/2\) on \(\mathbb R^9\), with an arbitrary fixed Hilbert multiplicity space. Put \(r=|x|\). For every

$$
\frac12<a<\frac32,\qquad m=3-2a\in(0,2),
\tag{6}
$$

the whole-space free inverse has the uniform homogeneous estimate

$$
\boxed{
\bigl\|r^{-a}(T-z)^{-1}r^{-(2-a)}\bigr\|
\le \frac1{\sqrt{3m(2-m)}}.
}
\tag{7}
$$

Initially \(z\notin[0,\infty)\); the selected boundary values have the same bound.

Here is the radial calculation. For a compact smooth source, write

$$
\kappa=\sqrt{-2z},\quad \operatorname{Re}\kappa=\beta>0,
\qquad
w=e^{\kappa r}r^4u,
\qquad
\mathcal A=-\Delta_{\mathbb S^8}+12\ge12.
\tag{8}
$$

The equation \((T-z)u=f\) becomes

$$
-w''+2\kappa w'+r^{-2}\mathcal Aw
=2e^{\kappa r}r^4f.
\tag{9}
$$

Multiply by \(r^me^{-2\beta r}\overline{w'}\), integrate in radius and angle, and take real parts. The bulk left side is

$$
\frac12\int_0^\infty e^{-2\beta r}
\left[
\left(mr^{m-1}+2\beta r^m\right)|w'|^2
+
\left((2-m)r^{m-3}+2\beta r^{m-2}\right)
\langle\mathcal Aw,w\rangle
\right]\,dr.
\tag{10}
$$

Every displayed coefficient is nonnegative. An exterior Dirichlet version has the additional nonnegative inner-boundary term \(R^me^{-2\beta R}|w'(R)|^2/2\). For the whole-space calculation, the inner terms vanish as \(R\downarrow0\), first for regular smooth sources and then by density. At infinity one may first integrate over finite radii and use the decaying nonreal response. This is the same boundary justification as in the critical free multiplier, with \(0<m<2\).

Set

$$
\begin{aligned}
X&=\|e^{-\beta r}r^{(m-1)/2}w'\|_{L^2(dr\,d\omega)},\\
Y&=\|r^{-a}u\|_{L^2(dx)},\\
F&=\|r^{2-a}f\|_{L^2(dx)}.
\end{aligned}
\tag{11}
$$

The source in (9) and Cauchy--Schwarz give

$$
mX^2+12(2-m)Y^2\le4FX.
\tag{12}
$$

Minimizing the quadratic expression \(mX^2-4FX\) proves (7). No angular cutoff occurs. Finite-dimensional approximation proves the same calculation for any Hilbert multiplicity.

Since \(\langle x\rangle^{-a}\le r^{-a}\) and \(r^{2-a}\langle x\rangle^{-(2-a)}\le1\), (7) implies

$$
R_0(z):L^2_{2-a}\longrightarrow L^2_{-a}
\quad\text{uniformly}.
\tag{13}
$$

The selected limits in (7)--(13) follow first on compact radial data in finitely many angular modes from the ordinary radial Green solution. The uniform estimate extends those limits strongly by density. At zero they give the same Newton inverse on both sides.

The strict version needed here is

$$
\boxed{
R_0(z):L^2_\sigma\longrightarrow L^2_{-a}
\quad\text{compact and norm continuous through }z=0,
\qquad a+\sigma>2,
}
\tag{14}
$$

for the weights in (2). To see the strict margins, choose

$$
\frac12<a_0<a,\qquad
\sigma_0=2-a_0<\sigma.
\tag{15}
$$

Truncation of the output outside radius \(M\) has norm \(O(M^{a_0-a})\), and truncation of the input has norm \(O(M^{\sigma_0-\sigma})\), by (13) with \(a_0\). On a fixed bounded region, local ellipticity and Rellich compactness apply.

Norm continuity at zero can also be checked before removing the input cutoff. If \(\chi_M\) is supported in a fixed ball, the nine-dimensional Newton kernel gives

$$
R_0(0)\chi_M:L^2_\sigma\longrightarrow L^2_{\sigma_0}.
\tag{16}
$$

Indeed its far field is \(O(r^{-7})\), and \(\sigma_0<3/2<5/2\), below the square-integrable Newton moment endpoint. Thus the exact identity

$$
\bigl(R_0(z)-R_0(0)\bigr)\chi_M
=zR_0(z)R_0(0)\chi_M
\tag{17}
$$

converges to zero in \(\mathcal B(L^2_\sigma,L^2_{-a_0})\) by (13). The two strict tails from (15) prove (14) for arbitrary approaches in either closed physical half-plane. At nonzero free energy the same strict weights give the selected norm-continuous free LAP; alternatively one uses the finite-radius Green limits and the uniform two-tail approximation above. The proof does not assert norm continuity at the equality case \(a+\sigma=2\).

## Actual return on the stronger output space

Fix a positive child opening threshold \(\tau\). Keep the actual regular reference, massive normalization, inner Gram collar, and every finite reference column from the opening-elimination construction. Its exact bordered operator is

$$
\mathcal L(z)=
\begin{pmatrix}
T-(z-\tau)+V(z)&b(z)\\
\ell(z)&d(z)
\end{pmatrix}.
\tag{18}
$$

Choose once and for all

$$
\frac12<t<a
\tag{19}
$$

for the regular reference inverse \(G_{\rm r}:\mathcal Y_t\to\mathcal D_{-t}\). Let

$$
X_{-a}=L^2_{-a}(\mathscr H_{\rm opening}),
\qquad
\mathbf X_{-a}=X_{-a}\oplus\mathbb C^N.
\tag{20}
$$

The established unfiltered source maps, valid on each prescribed finite weight interval, are

$$
P:L^2_b\longrightarrow\mathcal D_b,
\qquad
F:L^2_b\longrightarrow\mathcal Y_{b+5/2}.
\tag{21}
$$

Their exact return expressions give

$$
\begin{aligned}
V(z)&:X_{-a}\longrightarrow
L^2_{\nu},
&
\nu&=\min\{5/2-a,\,5/2-t\}=5/2-a,\\
b(z)&:\mathbb C^N\longrightarrow L^2_{5/2-t},
&
\ell(z)&:X_{-a}\longrightarrow\mathbb C^N.
\end{aligned}
\tag{22}
$$

All maps are norm continuous on the fixed reference half-neighborhood. In particular

$$
a+\nu=\frac52>2,
\qquad
a+\frac52-t>2.
\tag{23}
$$

Consequently (14) gives the norm-continuous Fredholm family

$$
\mathcal A_a(z)=
\begin{pmatrix}
1+R_0(z-\tau)V(z)&R_0(z-\tau)b(z)\\
\ell(z)&d(z)
\end{pmatrix}
=1+\mathcal K_a(z)
\quad\text{on }\mathbf X_{-a},
\tag{24}
$$

where \(\mathcal K_a(z)\) is compact. The high kinetic normalization is unchanged: (22) is the bounded order-zero interaction after the actual massive square root, not a raw second-order form error.

A kernel vector in \(\mathbf X_{-a}\) belongs to every previously used space \(\mathbf X_{-s}\) with \(s>1\). The existing exact optical identity and source-division argument therefore identify its reconstruction with a true physical vector in \(\ker(H-\tau)\). Conversely every such physical eigenvector has moments below \(5/2\); its exact extraction lies in \(\mathbf X_{-a}\). Thus the two boundary kernels of (24) are the same finite-dimensional physical eigenspace under the existing injective reconstruction. No absence of a threshold eigenvector is assumed.

## Forcing, reconstruction, and true point subtraction

For \(g\in\mathcal H_\sigma\), the exact opening forcing is

$$
g_{\rm o}(z)
=\sqrt\gamma\,[P(\bar z)^*-F(\bar z)^*G_{\rm r}(z)]g,
\qquad
g_{\rm b}(z)=B^*G_{\rm r}(z)g.
\tag{25}
$$

The first term in \(g_{\rm o}\) has weight \(\sigma\). The regular term has weight \(5/2-t\). Both are strictly greater than \(2-a\), so

$$
\bigl(R_0(z-\tau)g_{\rm o}(z),g_{\rm b}(z)\bigr)
:\mathcal H_\sigma\longrightarrow\mathbf X_{-a}
\tag{26}
$$

is bounded and norm continuous, including at the threshold. Here \(G_{\rm r}g\in\mathcal D_{-t}\) because \(\sigma>t\).

The actual reconstruction is

$$
u
=G_{\rm r}(z)g+\sqrt\gamma\,P(z)f
+G_{\rm r}(z)\,[Bc-\sqrt\gamma F(z)f].
\tag{27}
$$

It maps \(\mathcal H_\sigma\oplus\mathbf X_{-a}\) boundedly and norm continuously into \(\mathcal D_{-a}\): the direct term uses (21), while \(Ff\in\mathcal Y_{5/2-a}\subset\mathcal Y_t\), and \(\mathcal D_{-t}\subset\mathcal D_{-a}\). The exact extraction

$$
(f,c)=\operatorname{diag}(D(z)^{-1/2},1)
(\sqrt\gamma I,B)^*u
\tag{28}
$$

is bounded from \(\mathcal H_{-a}\) to \(\mathbf X_{-a}\).

Let \(P_\tau\) be the true complete eigenspace at \(\tau\). Its moments below \(5/2\) make \(P_\tau\) and \(Q_\tau\) bounded on the source and output weights in (2). Suppose the reduced bound from \(\mathcal H_\sigma\) to \(\mathcal H_{-a}\) fails arbitrarily near \(\tau\). Normalize projected resolvent responses so that

$$
(H-z_n)u_n=g_n,\qquad
Q_\tau u_n=u_n,\qquad
\|u_n\|_{\mathcal H_{-a}}=1,\qquad
\|g_n\|_{\mathcal H_\sigma}\longrightarrow0.
\tag{29}
$$

Extraction bounds their coordinates. Equations (24) and (26) imply that their return residual tends to zero. Compactness and norm continuity in (24) produce a subsequence converging to a kernel coordinate. Equation (27) then gives convergence in \(\mathcal H_{-a}\) to a nonzero true physical threshold eigenvector.

Physical orthogonality passes to this limit because each threshold eigenvector belongs to \(\mathcal H_a\). The limiting vector is therefore both in and orthogonal to the threshold eigenspace, a contradiction. This proves the local asymmetric reduced bound.

For operator-norm continuity, append the physical orthogonality rows to (24). This augmented map is bounded below at \(\tau\), since reconstruction identifies its kernel with the physical eigenspace and the additional rows remove that kernel. Subtract its equations at \(z\) and \(\tau\). The coefficient, forcing, reconstruction, and orthogonality-row differences tend to zero in their displayed norms by (24)--(27). The bounded-below estimate gives norm convergence of the projected coordinates, and then of the physical response in \(\mathcal B(\mathcal H_\sigma,\mathcal D_{-a})\).

There are finitely many relevant opening thresholds and actual point spaces in a fixed compact positive interval. A finite cover by these threshold neighborhoods and the existing nonthreshold LAP proves (3) on \(I\). At nonthreshold points the ordinary physical LAP already admits every output exponent above \(1/2\); the stronger source exponent in (2) is admitted by inclusion. Subtracting the additional finite point spaces in \(P_I\) preserves all displayed weighted maps.

## Charge-form extension

The Hilbert-to-form conclusion already follows from (27). For a full form-dual input, use one complete physical charge \(S\) with \(S^2=H\). The finite projection \(Q_I\) commutes with \(S\), since complete physical energy eigenspaces were removed.

Every \(g\in\mathcal Y_\sigma\) admits a graph-dual representation

$$
g=g_0+Sg_1,\qquad
g_0,g_1\in\mathcal H_\sigma,\qquad
\|g_0\|_{\mathcal H_\sigma}+\|g_1\|_{\mathcal H_\sigma}
\le C_\sigma\|g\|_{\mathcal Y_\sigma}.
\tag{30}
$$

To obtain it, represent \(\rho^\sigma g\) in the unweighted charge dual, then commute \(\rho^{-\sigma}\) through \(S\). The scalar charge product rule gives \([S,\rho^{-\sigma}]=O(\rho^{-\sigma-1})\), which contributes to \(g_0\). A bounded linear choice can be made with the unweighted graph Riesz map.

Write \(R_Q(z)=Q_I(H-z)^{-1}Q_I\). For nonreal \(z\),

$$
\begin{aligned}
R_Q(z)g&=R_Q(z)g_0+S R_Q(z)g_1,\\
S R_Q(z)g&=S R_Q(z)g_0+Q_Ig_1+zR_Q(z)g_1.
\end{aligned}
\tag{31}
$$

The second identity uses \(S^2R_Q=Q_I+zR_Q\). Every term is bounded in \(\mathcal H_{-a}\) by the Hilbert-to-form result, (3), and the weighted boundedness of \(Q_I\). Commuting \(\rho^{-a}\) through \(S\) costs only a bounded scalar term, so these are precisely the \(\mathcal D_{-a}\) bounds. Equation (31) also proves norm continuity for a fixed linear representation (30). Passing to the admitted boundary gives (5).

This form argument uses the physical charge graph; it does not replace it by an unrestricted kinetic Sobolev norm. The asymmetric conclusion is now available for actual child propagation with, for example, output exponent \(1-\varepsilon\) and source exponent \(5/4\), whenever \(0<\varepsilon<1/4\). Its use in a complete SU(4) conic coefficient or kernel bootstrap still requires the exact source factorization in the corresponding slots.
