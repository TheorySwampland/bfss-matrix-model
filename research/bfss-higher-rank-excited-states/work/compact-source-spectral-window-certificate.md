# Compact source spectral window certificate

Date: 2026-10-16. Batch: 047. Status: a positive Gaussian average of the actual complete-core source spectral measure has an explicit certificate from discrete compact-domain spectral data, in the same exact selected superspin sector. The error remains arbitrarily small at or below the dense threshold-mesh scale by increasing the comparison radius. Every lower channel and every spectral atom is retained. No smallness of the measured density, boundary width, resonance, or eigenvalue is concluded. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual positive background and compact-source wave propagation in [high-child interacting response](high-child-interacting-response.md), the [complete core frame](compact-clifford-core-frame.md), and its [leakage floor](completed-core-leakage-floor.md). The companion [high-child boundary spectral average](high-child-boundary-spectral-average.md) concerns a different, coherent channel spectral amplitude. The positive source measure below is the one entering the actual core self-energy.

## Actual source measure

Use original physical energy and the full compact frame at scale $E=h^{-4/3}$. With $H=H_3$, put

$$
\Pi_E=J_EJ_E^*,\qquad Q_E=I-\Pi_E,\qquad
F_E=Q_EHJ_E,\qquad B_E=Q_EHQ_E\big|_{\mathscr K_E}.
\tag{1}
$$

Here $\mathscr K_E$ is the background inside the exact selected parent superspin and canonical sign. The source columns satisfy

$$
\operatorname{supp}F_E\subset\{|X|\le r_E\},\qquad
r_E=C_*E^{1/4},\qquad \|F_E\|\asymp1.
\tag{2}
$$

The operator $B_E\ge0$ is self-adjoint. Its matrix-valued positive source measure and self-energy are

$$
\boldsymbol\mu_E(A)=F_E^*\mathbf1_A(B_E)F_E,
\qquad
\Sigma_E(z)=\int_{[0,\infty)}\frac{d\boldsymbol\mu_E(\lambda)}{\lambda-z}.
\tag{3}
$$

In particular $\boldsymbol\mu_E([0,\infty))=F_E^*F_E$. This is the actual interacting background measure. There is no child-channel projection in (3), and no lower-channel part of it is discarded.

## Supported form in the exact sector

Fix $R>r_E$. Let $b_E$ be the closed nonnegative form of $B_E$ and define

$$
\begin{aligned}
\mathcal D_{E,R}
&=\{u\in D(b_E):u=0\text{ almost everywhere on }|X|\ge R\},\\
\mathscr K_{E,R}
&=\overline{\mathcal D_{E,R}}^{\,L^2},\qquad
b_{E,R}=b_E\big|_{\mathcal D_{E,R}}.
\end{aligned}
\tag{4}
$$

The source space, exact superspin, canonical sign, physical gauge constraint, and orthogonality to the whole compact frame are already part of $\mathscr K_E$. Formula (4) intersects that space with a support constraint. It does **not** claim that multiplication by a radial cutoff preserves exact superspin, or that the nonlocal superspin projector commutes with a Dirichlet boundary.

The support constraint is closed in $L^2$, so $\mathcal D_{E,R}$ is complete in the form norm. The form is densely defined on $\mathscr K_{E,R}$ by its definition, and it represents a nonnegative self-adjoint operator $B_{E,R}$. Let $\iota_R:\mathscr K_{E,R}\to\mathscr K_E$ be the isometric inclusion and $F_{E,R}=\iota_R^*F_E$. Every source column belongs to $\mathcal D_{E,R}$, hence $\iota_RF_{E,R}=F_E$.

This compact-domain operator has compact resolvent. For $u\in\mathcal D_{E,R}$ the background form is the physical form, $b_E[u]=q_H[u]$. The nonnegative quartic potential and the linear bound on the fermion matrix give

$$
\frac12\|\nabla_Xu\|^2
\le b_E[u]+C R\|u\|^2.
\tag{5}
$$

The zero extension is therefore bounded in the ordinary $H^1$ norm on the fixed ball. Rellich compactness applies componentwise in the finite fermion fiber and then on its closed physical and exact-sector subspace. Thus $\mathscr K_{E,R}$ has a discrete spectral resolution for $B_{E,R}$, with finite multiplicities.

The use of the Hilbert closure in (4) is material: no density claim is needed for arbitrary $L^2$ sections supported in the ball, and no approximation by forbidden radial projections is used. Sector membership is retained; a Clifford algebra for the artificial compact-domain operator is not assumed.

## Exact agreement before the boundary is reached

The physical wave speed is $v_*=1/\sqrt2$. The accepted full-background construction extends $B_E$ to

$$
\widetilde B_E=H-J_EF_E^*-F_EJ_E^*\ge0
\tag{6}
$$

on the full physical Hilbert space. The finite-rank kernel in (6) is supported in the core ball times itself. Wave Duhamel propagation therefore gives, for every smooth compact source in that ball,

$$
\operatorname{supp}\cos(t\sqrt{B_E})F_E
\subset\{|X|\le r_E+v_*|t|\}.
\tag{7}
$$

The same assertion applies to $B_E^jF_E$ for every fixed integer $j\ge0$: applying the physical differential Hamiltonian and subtracting the finite core rows preserves smoothness, exact sector, and core support.

Set

$$
T_R=\frac{R-r_E}{v_*}.
\tag{8}
$$

For $|t|<T_R$, the full wave and its required derivatives belong to $\mathscr K_{E,R}$. It belongs to $D(B_{E,R})$ and satisfies the restricted strong wave equation, because its full operator image also lies in this supported form space. Uniqueness of the wave equation for the nonnegative self-adjoint $B_{E,R}$ then proves

$$
\boxed{
\iota_R\cos(t\sqrt{B_{E,R}})F_{E,R}
=\cos(t\sqrt{B_E})F_E,
\qquad |t|<T_R.
}
\tag{9}
$$

This argument retains exact superspin throughout. It uses the actual propagated vector as a solution of the restricted form equation while its support remains inside the ball, rather than inserting a radial cutoff into the exact sector. A possible longer round-trip agreement is unnecessary for the bounds below.

## Positive Gaussian energy window

Let $x>0$ be the energy being examined and $0<\Delta\le x$ the physical energy resolution. Put

$$
k=\sqrt x,\qquad d=\frac{\Delta}{2\sqrt x},\qquad
m_{x,\Delta}(\omega)
=e^{-(\omega-k)^2/(2d^2)}+e^{-(\omega+k)^2/(2d^2)},
\qquad
g_{x,\Delta}(\lambda)=m_{x,\Delta}(\sqrt\lambda).
\tag{10}
$$

The multiplier $m$ is even and positive. The positive spectral window $g$ has physical energy width comparable to $\Delta$ around $x$. Its exact normalization is

$$
\begin{aligned}
Z_{x,\Delta}
&=\int_0^\infty g_{x,\Delta}(\lambda)\,d\lambda\\
&=\Delta\sqrt{2\pi}\,
\operatorname{erf}\!\left(\frac{\sqrt2 x}{\Delta}\right)
+\frac{\Delta^2}{x}e^{-2x^2/\Delta^2}
\asymp\Delta.
\end{aligned}
\tag{11}
$$

Define the actual positive averaged source density and its compact-domain comparison by

$$
\begin{aligned}
\mathcal A_E(x,\Delta)
&=\frac1{Z_{x,\Delta}}
\int g_{x,\Delta}(\lambda)\,d\boldsymbol\mu_E(\lambda),\\
\mathcal A_{E,R}(x,\Delta)
&=\frac1{Z_{x,\Delta}}
F_{E,R}^*g_{x,\Delta}(B_{E,R})F_{E,R}.
\end{aligned}
\tag{12}
$$

Both are positive matrices. The quantity on the first line is directly an average of the actual source measure (3), rather than the squared norm of an observed spectral amplitude.

The elementary Gaussian Fourier formula gives

$$
g_{x,\Delta}(B)
=d\sqrt{\frac2\pi}\int_{\mathbb R}
e^{-d^2t^2/2}\cos(kt)\cos(t\sqrt B)\,dt
\tag{13}
$$

for any nonnegative self-adjoint $B$. Its operator-norm integral is absolutely convergent. Inserting (9) into (13), and bounding each remaining cosine by one, gives the explicit certificate

$$
\boxed{
\begin{aligned}
\|\mathcal A_E-\mathcal A_{E,R}\|
&\le\varepsilon_{E,R}(x,\Delta),\\
\varepsilon_{E,R}(x,\Delta)
&=\frac{4\|F_E\|^2}{Z_{x,\Delta}}
\operatorname{erfc}\!\left(
\frac{\Delta(R-r_E)}{2\sqrt x}\right)\\
&\le\frac{4\|F_E\|^2}{Z_{x,\Delta}}
\exp\!\left[-\frac{\Delta^2(R-r_E)^2}{4x}\right].
\end{aligned}
}
\tag{14}
$$

For example, before division by $Z$, the tail estimate is

$$
2\|F_E\|^2d\sqrt{\frac2\pi}
\int_{|t|\ge T_R}e^{-d^2t^2/2}\,dt
=4\|F_E\|^2\operatorname{erfc}(dT_R/\sqrt2).
$$

The last argument equals the one in (14) because $v_*=1/\sqrt2$. No asymptotic eigenfunction, channel completeness assertion, distorted inverse, or retained-threshold spacing enters this bound.

## Finite discrete certificate

Let $\lambda_j$ and $P_j$ be the eigenvalues and spectral projections of $B_{E,R}$. For $L>0$, retain only those in

$$
\mathcal W_{x,\Delta,L}
=\left[(k-Ld)_+^2,(k+Ld)^2\right],
\qquad
\mathcal A_{E,R,L}
=\frac1{Z_{x,\Delta}}
\sum_{\lambda_j\in\mathcal W_{x,\Delta,L}}
g_{x,\Delta}(\lambda_j)F_{E,R}^*P_jF_{E,R}.
\tag{15}
$$

This is a finite positive matrix sum, with entire degenerate eigenspaces included. Outside the displayed window, $g_{x,\Delta}\le2e^{-L^2/2}$. Positivity and the exact total mass give

$$
0\preceq\mathcal A_{E,R}-\mathcal A_{E,R,L}
\preceq\frac{2e^{-L^2/2}}{Z_{x,\Delta}}F_E^*F_E.
\tag{16}
$$

Consequently the actual full-background average obeys the finite-data enclosure

$$
\boxed{
\mathcal A_{E,R,L}-\varepsilon_{E,R}I
\preceq\mathcal A_E
\preceq\mathcal A_{E,R,L}+\varepsilon_{E,R}I
+\frac{2e^{-L^2/2}}{Z_{x,\Delta}}F_E^*F_E.
}
\tag{17}
$$

If discrete spectral data are computed with certified errors, those errors must also be added to (17). No such numerical evaluation is asserted here. The point of (17) is that the exterior contribution has an explicit bound independent of an unknown scattering inverse.

## Resolution at and below the mesh

Take $c_0E\le x\le C_0E$. Since $\|F_E\|=O(1)$ and $Z\asymp\Delta$, equations (14) and (16) imply

$$
\|\mathcal A_E-\mathcal A_{E,R,L}\|
\le\frac C\Delta\left(
e^{-c\Delta^2(R-r_E)^2/E}+e^{-L^2/2}\right).
\tag{18}
$$

Thus for any fixed $m>0$ and desired algebraic accuracy $E^{-N}$, the resolution $\Delta=E^{-m}$ is permitted by choosing

$$
R-r_E=A_{m,N}E^{m+1/2}\sqrt{\log E},
\qquad L=B_{m,N}\sqrt{\log E},
\tag{19}
$$

with sufficiently large fixed constants. At the actual threshold-mesh width $\Delta=E^{-1/2}$, this radius is $O(E\sqrt{\log E})$. Finer windows require the larger radius in (19). There is no assumed gap between child thresholds or between compact-domain eigenvalues.

This does not contradict the loss of high-child suppression at mesh resolution. Here the compact comparison region grows with the observation time needed to resolve the window and retains whatever high-child feed has occurred there. The certificate measures that response rather than declaring it negligible.

In normalized energy $w=x/E$, the window width is $\Delta/E$. The mesh width is $E^{-3/2}=h^2$, and the corresponding physical comparison radius is $O(h^{-4/3}\sqrt{\log(1/h)})$. With $F_h=E^{-1}F_E$ and $B_h=E^{-1}B_E$, the normalized averaged source density equals $E^{-1}\mathcal A_E(x,\Delta)$.

## Relation to the actual density

For fixed $E$ and any $x>0$, the kernels $g_{x,\Delta}/Z_{x,\Delta}$ form a positive approximate identity as $\Delta\downarrow0$. At Lebesgue points of the absolutely continuous matrix density, and almost everywhere with respect to ordinary energy, this gives

$$
\lim_{\Delta\downarrow0}\mathcal A_E(x,\Delta)
=\frac{d\boldsymbol\mu_{E,\mathrm{ac}}}{dx}(x)
=\frac1\pi\operatorname{Im}\Sigma_E(x+i0).
\tag{20}
$$

The last equality is the usual spectral-measure boundary identity at points where that boundary density exists. It is not asserted at every threshold or exceptional energy. If there is an atom at $x$, its contribution to (12) is asymptotic to $\boldsymbol\mu_E(\{x\})/(\sqrt{2\pi}\Delta)$ and is retained in the certificate. Singular spectral contributions are likewise included before taking any density limit.

Choosing $R(\Delta)$ and $L(\Delta)$ so the right side of (18) tends to zero makes the finite discrete expressions (15) approach this actual density at the same regular points. This is a quantitative route from compact-domain spectral data to the physical source measure, including resolutions below the mesh scale. It supplies no evaluated sign, size, or vanishing statement for that density.

The unresolved task is now concrete: evaluate or estimate the finite source-weighted spectral sum (15) at the required growing radius, or obtain a sharper dynamical bound that controls it. Replacing it by one decoupled child overlap would again discard the lower-channel feed. No such replacement is made here.
