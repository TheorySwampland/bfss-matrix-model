# Spectator planar strong exit gluing

Date: 2026-10-22. Batch: 077. Status: a nonlinear inclination theorem connecting perturbations of the accepted occupied-to-planar attachment to the actual positive axial unstable branch and its finite return port; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [finite attachment](spectator-planar-finite-flight.md), [complete projective block](spectator-planar-hyperbolic-block.md), [physical constraint correction](spectator-planar-c-escape.md#physical-constraint-correction), [actual constraint stratum](spectator-planar-constraint-slice.md), and [nonlinear axial return](spectator-planar-side-return.md). No old trajectory, certificate, spectrum, or numerical calculation is rerun.

The result is a connection between actual nonlinear trajectories. A suitably signed constrained perturbation of a fixed point on the attached tail spends a long time near the planar orbit, exits through the prescribed unstable side near the actual positive axial branch, and then reaches the finite return port. The normalized exit error is bounded by a positive power of the initial perturbation, and the exit radius is asymptotic to a positive constant times its inverse square root. The statement retains the complete forty-five-coordinate Hamiltonian and all physical moments. The parameter \(\varepsilon\) below measures classical initial-data displacement; it is independent of any semiclassical parameter \(h\) or \(\hbar\).

## Setting

Use the exact projective variables and vector field of the block note,

$$
\rho=|c|,\qquad A=\sqrt{\frac2{3\mu}},\qquad
X=\frac{Aq}{\rho},\qquad P=\frac{A^2Gp}{\rho^2},
\qquad \tau=\log(\rho/\rho_0),
\qquad Z'=V(Z).
\tag{1}
$$

The projective manifold has dimension eighty-nine. Its compact equilibrium orbit \(\mathcal N\) has dimension three; the stable and unstable ranks are eighty-three and three. The unstable eigenvalues are \(2,1,1\), and every stable real part is at most \(-\delta_*\), where

$$
\delta_*:=\frac{15-\sqrt{105}}{10},\qquad
d:=\frac{\delta_*}{2},\qquad
\nu:=\frac{\delta_*}{16},\qquad
\gamma:=\frac{\delta_*}{32}>0.
\tag{2}
$$

Fix sufficiently small stable and unstable widths in the exact block

$$
\mathcal B_{a,b}=\{f_s\le a^2,\ f_u\le b^2\},\qquad
W^{cs}=\{f_u=0\},\qquad W^{cu}=\{f_s=0\}.
\tag{3}
$$

Its padded neighborhood has \(g>0\), so \(\tau\) increases with physical time. The exact signs are \(Vf_s<0\) at the stable side and \(Vf_u>0\) at the unstable side. The widths below may be decreased once; neither depends on the perturbation parameter.

Let \(Z_0\) be a fixed interior point of \(W^{cs}\), sufficiently close to \(\mathcal N\), and let

$$
Z^0(\tau)=\Phi_V^\tau(Z_0),\qquad
Z^0(\tau)\longrightarrow n_\infty\in\mathcal N.
$$

The stable fiber construction gives, in a fixed smooth chart around \(n_\infty\),

$$
|Z^0(\tau)-n_\infty|\le C e^{-d\tau}.
\tag{4}
$$

This includes the convergence of orientation to its asymptotic phase. It does not freeze an orientation coordinate along the perturbed orbit. The constants may depend on the fixed entry point.

## Positive fast coefficient

Write \(L=DV(n_\infty)\). Let \(e_f\) be the positive axial eigenvector of eigenvalue \(2\), normalized once, and choose its spectral left row \(\ell_f\) with \(\ell_f e_f=1\). The remaining spectrum has real part at most one. Let \(Y(\tau,s)\) be the full variational transfer along \(Z^0\). Define

$$
\mathfrak a(v)
:=\lim_{\tau\to\infty}
e^{-2\tau}\ell_fY(\tau,0)v.
\tag{5}
$$

This limit exists, defines a nonzero linear functional, and satisfies

$$
Y(\tau,0)v
=e^{2\tau}\bigl[\mathfrak a(v)e_f+O(e^{-d\tau}|v|)\bigr].
\tag{6}
$$

Here and below an estimate of a vector uses all eighty-nine projective components. To prove (5)–(6), equation (4) gives

$$
DV(Z^0(\tau))=L+E(\tau),\qquad |E(\tau)|\le C e^{-d\tau}.
$$

Semisimplicity supplies a constant positive norm with \(\|e^{Lt}\|\le e^{2t}\) for \(t\ge0\). Duhamel and the integrability of \(E\) give

$$
\|Y(\tau,s)\|\le C e^{2(\tau-s)},\qquad \tau\ge s\ge0.
\tag{7}
$$

The derivative of the expression in (5) is \(e^{-2\tau}\ell_f E(\tau)Y(\tau,0)v\), of size \(O(e^{-d\tau}|v|)\). Its integral gives the fast-component limit and its error. On the complementary spectral subspace the forward kernel is bounded by \(C e^{\tau-s}\); integrating its forcing \(E(s)Y(s,0)v\) gives the complementary error in (6), since \(0<d<1\). Starting this argument at a sufficiently late entry makes its limiting row arbitrarily close to \(\ell_f\), which proves nonvanishing; invertible finite transport gives nonvanishing at the original entry.

Every tangent vector to \(W^{cs}\) has bounded or decaying forward variational behavior, allowing the limiting orientation to vary. Therefore

$$
\mathfrak a|_{T_{Z_0}W^{cs}}=0.
\tag{8}
$$

The correct sign condition at a finite entry is \(\mathfrak a(v)>0\). An arbitrary raw axial coordinate at an earlier point need not have this sign after the stable tail has transported it. On the actual attached tail this is the positive axial asymptotic normal direction identified by the accepted [geometric-row construction](spectator-planar-geometric-row.md); the change from remaining-time normalization to (1) only changes its positive normalization. A sufficiently late entry makes (5) a small perturbation of the axial spectral projection. No derivative or transversality of the old one-parameter shooting residual is being assumed.

## Exact outgoing branch

At each \(n\in\mathcal N\), the positive branch constructed in the return note lies in the exact \(D_3\times SO(6)\)-fixed sector. Its projective tangent is \(e_f(n)\). It is a smooth actual one-dimensional unstable branch, denoted \(W^{uu,+}(n)\); the terminology refers to its eigenvalue two, faster than the other two unstable roots.

Choose a smooth parameter \(\xi>0\) on this branch with

$$
w_n(\xi)=n+\xi e_f(n)+O(\xi^2),\qquad
\Phi_V^t w_n(\xi)=w_n(e^{2t}\xi)
\tag{9}
$$

whenever both points stay in the chart. Such a parameter follows directly by linearizing the scalar nonvanishing branch field \(r'=2r+O(r^2)\): the change
\(\xi=r\exp\int_0^r(2/F(u)-1/u)\,du\), where \(r'=F(r)\), is smooth and obeys \(\xi'=2\xi\). Thus (9) concerns the actual nonlinear branch.

For a fixed sufficiently small side width \(b\), there is a unique \(\xi_b>0\) with

$$
z_b^+(n):=w_n(\xi_b),\qquad f_u(z_b^+(n))=b^2.
\tag{10}
$$

The crossing is transverse. Equivariance allows the same parameter normalization and \(\xi_b\) for the entire compact orientation orbit. In particular the negative planar orientation of the accepted attachment is carried to the corresponding rotated branch; the axial shear sign is chosen consistently with its planar axis.

## Nonlinear exit theorem

Let \(\Gamma(\varepsilon)\) be a \(C^2\) curve of projective initial data with

$$
\Gamma(0)=Z_0,\qquad
\Gamma(\varepsilon)=Z_0+\varepsilon v+O(\varepsilon^2),
\qquad \mathfrak a(v)>0.
\tag{11}
$$

For every sufficiently small \(\varepsilon>0\), its first forward block exit is through \(f_u=b^2\). Write \(\tau_{\rm exit}(\varepsilon)\) for its logarithmic-radius exit time and \(Z_{\rm exit}(\varepsilon)\) for the exit shape. Then

$$
\boxed{
\begin{aligned}
Z_{\rm exit}(\varepsilon)
&=z_b^+(n_\infty)+O(\varepsilon^\gamma),\\
\tau_{\rm exit}(\varepsilon)
&=\frac12\log\frac1\varepsilon
+\frac12\log\frac{\xi_b}{\mathfrak a(v)}
+O(\varepsilon^\gamma),\\
\rho_{\rm exit}(\varepsilon)
&=\rho_0\sqrt{\frac{\xi_b}{\mathfrak a(v)}}\,
\varepsilon^{-1/2}\bigl[1+O(\varepsilon^\gamma)\bigr].
\end{aligned}}
\tag{12}
$$

There is no requirement to set the two slower unstable components to zero. Their initial size may be \(O(\varepsilon)\), with any fixed tangent coefficients, provided (11) holds. The statement is uniform on compact sets of entry points and curve tangents for which the stated local estimates hold and \(\mathfrak a(v)\) is bounded below by a positive constant.

Here is a two-stage proof with an explicit power. Put

$$
\tau_\varepsilon=\frac{1-\nu}{2}\log\frac1\varepsilon.
\tag{13}
$$

For the exact difference \(\Delta(\tau)=\Phi_V^\tau\Gamma(\varepsilon)-Z^0(\tau)\), Taylor expansion of the smooth full vector field gives

$$
\Delta'=DV(Z^0)\Delta+N(\tau,\Delta),\qquad
|N(\tau,\Delta)|\le C|\Delta|^2.
$$

Equation (7), its integral equation, and a bootstrap imply

$$
\begin{aligned}
|\Delta(\tau)|&\le C\varepsilon e^{2\tau},\\
\Delta(\tau)&=\varepsilon Y(\tau,0)v
+O(\varepsilon^2e^{4\tau}),
\qquad 0\le\tau\le\tau_\varepsilon.
\end{aligned}
\tag{14}
$$

For example the quadratic remainder is bounded by
\(C\int_0^\tau e^{2(\tau-s)}\varepsilon^2e^{4s}\,ds\le C\varepsilon^2e^{4\tau}\); the initial \(O(\varepsilon^2)\) error satisfies the same bound. The bootstrap closes because \(\varepsilon e^{2\tau_\varepsilon}=\varepsilon^\nu\to0\).

Combining (4), (6), (9), and (14) at the intermediate time yields

$$
\left|\Phi_V^{\tau_\varepsilon}\Gamma(\varepsilon)
-w_{n_\infty}\bigl(\mathfrak a(v)\varepsilon^\nu\bigr)\right|
\le C\left(\varepsilon^{d(1-\nu)/2}+\varepsilon^{2\nu}\right)
\le C\varepsilon^{2\nu}.
\tag{15}
$$

The last inequality uses \(d=8\nu\) and \(\nu<1/2\). The term \(\varepsilon^{\nu+d(1-\nu)/2}\) from the variational error is smaller and has been included in this bound.

For the second stage choose a constant norm adapted to the semisimple matrix \(L\), with maximal logarithmic norm two at \(n_\infty\). Shrinking the fixed coordinate ball gives

$$
\mu_{\rm log}(DV(Z))\le\frac94
\tag{16}
$$

throughout that ball. This bounds forward differences by \(e^{9t/4}\); negative stable eigenvalues do not enter as positive absolute Lipschitz rates. The exact branch point in (15) reaches (10) after

$$
T_\varepsilon
=\frac12\log\frac{\xi_b}{\mathfrak a(v)\varepsilon^\nu}
=\frac\nu2\log\frac1\varepsilon+O(1).
\tag{17}
$$

Apply (16) up to a fixed small time beyond this crossing, within the padded neighborhood. The error from (15) becomes at most

$$
C\varepsilon^{2\nu}e^{9T_\varepsilon/4}
\le C\varepsilon^{7\nu/8}.
\tag{18}
$$

A usual first-departure argument justifies remaining in the coordinate ball: the reference segment has fixed padding, and the bound (18) tends to zero. Transversality of \(f_u=b^2\) now gives an actual crossing with time and position errors of this same order. Before (13), the unstable coordinates are \(O(\varepsilon^\nu)\), so no unstable-side crossing has already occurred; the exact stable-side inequality excludes the other block side. The strict monotonicity of \(f_u\) gives uniqueness. Adding (13) and (17), and weakening \(7\nu/8\) to \(\gamma=\nu/2\), proves (12).

This proof compares actual full nonlinear solutions to an actual nonlinear outgoing branch. The first-stage linear transfer supplies its coefficient, and the explicitly estimated quadratic remainder is retained throughout the logarithmically long first stage.

## Exact constrained curve

The curve in (11) can be chosen on the actual constraint set, rather than merely in its linear tangent kernel. Work on the fixed physical radius \(\rho=\rho_0\), and identify the resulting phase section with the projective chart. Put

$$
F=(H,J_{SO(3)},J_{SO(6)}).
$$

At a regular zero-constraint point \(Z_0\in W^{cs}\) where the accepted stable corrections give

$$
\operatorname{rank}\bigl(dF|_{T_{Z_0}W^{cs}}\bigr)=19,
\tag{19}
$$

choose nineteen coordinates within \(W^{cs}\) on which this differential is invertible. Given any preliminary transverse tangent \(v_0\) with \(\mathfrak a(v_0)>0\), solve the nineteen exact equations \(F=0\) for these stable coordinates as the remaining coordinates follow a prescribed \(C^2\) curve. The implicit-function theorem gives a genuine constrained curve. Its tangent differs from \(v_0\) by a vector in \(T W^{cs}\), so (8) preserves the same positive coefficient. The two other unstable directions may still have arbitrary \(O(\varepsilon)\) coefficients. No quadratic moment equation has been discarded.

Such regular points occur arbitrarily close to a sufficiently late point of the actual attached tail. Choose a point where its nonzero active perpendicular configuration profile has amplitude \(\beta\ne0\), and write its perpendicular position and momentum matrices as

$$
B_0=\beta e_1F_0^{\mathsf T},\qquad
\Pi_0=\pi e_1F_0^{\mathsf T}.
$$

The free perpendicular projection of the escape graph allows a nearby generic rank-five matrix \(B\) and the prescribed momentum

$$
\Pi=(\pi/\beta)B.
\tag{20}
$$

Then \(J_{SO(6)}=0\) exactly. Keeping these perpendicular values fixed, the four stable radial and rotational corrections solve \(H=J_{SO(3)}=0\). At a late actual point their differentials remain invertible by the accepted ray calculation and continuity. All sixty perpendicular phase variables remain free graph coordinates before imposing (20). At the resulting generic rank-five point, their momentum variations give all fifteen spatial moment differentials, while the four corrections give the other four rows. This proves (19). A late time with \(\beta\ne0\) exists because the nontrivial active perpendicular solution cannot have its configuration identically zero on an interval; a phase-column canonical interchange gives the equivalent construction at a configuration zero.

There is also a curve through the actual singular tail point itself. Work in its forty-dimensional symplectic \(SO(5)\)-fixed phase space, where only a common active spatial line is selected. Its spatial moment is identically zero. The four independent stable \(H,J_{SO(3)}\) corrections and the positive axial tangent yield the same exact constrained curve there. The dynamics and the estimates (12) are restrictions of the complete full-coordinate system. This construction makes no claim that the surrounding singular zero set is a smooth level: the residual condition \(KN^{\mathsf T}-NK^{\mathsf T}=0\) remains present for general variations off that fixed stratum.

For regular entries, the constrained exit map has a relatively open preimage of every sufficiently small return neighborhood of its exit point. Hence the conclusion is not confined to a single curve or to the axial fixed sector. This openness is at each fixed \(\varepsilon>0\); no uniform lower bound for the size of the launch neighborhood as \(\varepsilon\downarrow0\) is asserted.

## Finite return port

Lift an exit shape \(Z=(X,P)\) to physical radius one by

$$
\iota(Z)=\left(X/A,\ A^{-2}G^{-1}P\right),
\qquad D_\lambda(q,p)=(\lambda q,\lambda^2p).
\tag{21}
$$

The reference lift \(\iota(z_b^+(n_\infty))\) follows the actual finite axial return of batch 076. At its first subsequent zero of \(c\), the solution is finite, the axial shear is nonzero, and \(p_c\ne0\). Use the smooth invariant section function

$$
\psi(q,p)=\langle c,p_c\rangle.
$$

At that point,

$$
\psi=0,\qquad X_H\psi=-\mu|p_c|^2<0.
\tag{22}
$$

Thus a small port \(\mathcal P_{\rm ret}\subset\{\psi=0\}\), selected near this crossing, is transverse to the full Hamilton field. The designated crossing is the one near the reference \(c=0\) time; it is distinct from the earlier radial maximum, which also has \(\psi=0\). By continuous dependence and the implicit-function theorem, there is a smooth full-coordinate finite hitting map \(\mathcal R\) from a neighborhood of \(\iota(z_b^+(n_\infty))\) to this port. Its definition uses ordinary physical time and does not continue the \(\rho=|c|\) projective chart through \(c=0\). The companion [finite canonical map](spectator-planar-finite-canonical-map.md) uses this same invariant port and its local fixed-orientation transversal, and records the full canonical and constraint geometry of the finite passage.

For the curves of the theorem, equation (12) therefore gives

$$
\mathcal R\bigl(\iota(Z_{\rm exit}(\varepsilon))\bigr)
=\mathcal R\bigl(\iota(z_b^+(n_\infty))\bigr)
+O(\varepsilon^\gamma).
\tag{23}
$$

Quartic homogeneity turns this normalized finite passage into the actual physical passage. If \(t_{\rm ret}(Z)\) is its normalized flight time, the physical trajectory starting from the exit point
\(D_{\rho_{\rm exit}}\iota(Z_{\rm exit})\) reaches

$$
\boxed{
D_{\rho_{\rm exit}(\varepsilon)}
\mathcal R\bigl(\iota(Z_{\rm exit}(\varepsilon))\bigr)
}
\tag{24}
$$

after physical time \(\rho_{\rm exit}^{-1}t_{\rm ret}(Z_{\rm exit})\). The section \(\psi=0\) is preserved by the dilation because \(\psi\circ D_\lambda=\lambda^3\psi\). All exact constraints are preserved along the Hamiltonian segments and by dilation of the zero level.

Equation (23) is convergence in normalized full phase coordinates. At a nearby full-coordinate port point one generally has \(c\ne0\); it is the smooth section \(\langle c,p_c\rangle=0\), not the higher-codimension equation \(c=0\), that persists. Likewise the absolute physical error after the dilation in (24) need not tend to zero. Its configuration and momentum components are scaled respectively by \(\rho_{\rm exit}\) and \(\rho_{\rm exit}^2\).

## Attachment composition

Choose a sufficiently late but finite point on the accepted actual attached tail, after it enters the existence neighborhood used above. The accepted batch-069 launch has nonzero transverse \(b,c\) data and is not on the invariant occupied manifold \(c=p_c=b=p_b=0\). The accepted trajectory between its accepted launch in the occupied collar and this point is a finite smooth Hamiltonian segment. Its inverse finite flow is defined on an open full-coordinate neighborhood of this late point and preserves \(H,J\).

The singular-stratum construction above produces exact constrained curves through this actual point. Pulling them back gives launch curves through the accepted launch in the occupied collar. For every sufficiently small positive curve parameter, their future follows the same exact itinerary:

$$
\boxed{
\text{near the accepted launch in the occupied collar}
\quad\longrightarrow\quad
\text{long full planar saddle passage}
\quad\longrightarrow\quad
\text{actual axial outgoing-side neighborhood}
\quad\longrightarrow\quad
\text{finite scaled return port}.
}
\tag{25}
$$

Alternatively choose a nearby regular constrained escape point by (20). It can be taken arbitrarily close to the actual late point, so its inverse finite image lies in any prescribed neighborhood of the accepted launch in the occupied collar. The regular constrained curves and their relatively open return neighborhoods then give full constrained launch data in that neighborhood, with generic rank-five perpendicular configurations and all six spatial rows at the chosen late entry. Full phase regularity is preserved by the finite Hamiltonian flow; configuration rank at an earlier launch is not needed. The positive fast coefficient in (11) is realized by the exact stable corrections; it is not an additional unproved matching assumption.

No numerical lower bound for the allowable entry neighborhood, side width, or perturbation threshold is asserted. In particular the old recorded finite cap is not certified to lie inside this smaller block. The actual tail's convergence supplies a sufficiently late entry, which suffices for the qualitative composition with the accepted finite attachment. The large radii in (12) belong to the homogeneous quartic scalar normal Hamiltonian. They do not establish a uniform extension of the original BFSS normal approximation to arbitrarily large normal coordinates. The conclusion stops at the indicated finite return port. It does not identify this port with a later occupied tube, prove a bounded itinerary, or supply a quantum reinjection or endpoint-domain statement.
