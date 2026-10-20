# Binary low-energy matching inverse

Date: 2026-10-20. Batch: 067. Status: a new bridge from the physical low-energy resolvent bound to the actual finite-core matching inverse and a uniform full-radiation estimate on its Hermitian kernel. Interior Dirichlet poles are retained in a fixed augmentation. The argument neither assumes constant kernel dimension nor substitutes prepared radiation columns for the exact core lift. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no old coefficient calculation was rerun.

The physical input is [fixed-rank current regularity](fixed-rank-physical-current-regularity.md). The matching input is the actual SU(3) construction in [finite core radiation matrix](finite-core-radiation-matrix.md), with the fixed-coordinate form realization of [matching kernel energy derivative](matching-kernel-energy-derivative.md). The result concerns its permitted finite ordinary reducing sums, whose labels satisfy \(\lambda_3>4\), with a fixed physical conjugation sign if desired.

## Result

Write \(H=H_3\) on that physical reducing space. Let \(\delta>0\) be a low-energy constant supplied by the new physical resolvent theorem. For every \(E\in(0,\delta)\), the exact finite matching matrix satisfies

\[
\boxed{
M_E=A_E-iT_E^*T_E\ \text{is invertible},
\qquad
\ker A_E\cap\ker T_E=\{0\}.
}
\tag{1}
\]

This is a statement about the complete matching matrix, including its exact exterior reconstruction and interior-pole coordinates. It is not inferred from the rank of any selected coefficient family.

There is a stronger uniform form. Let \(I\Subset(0,\delta)\) be a compact regular interval avoiding the finitely retained exterior channel thresholds. One can use a single exterior interface, a single finite boundary cutoff, and a single finite interior spectral augmentation on \(I\). In that fixed coordinate space,

\[
\boxed{
\sup_{E\in I}\|M(E)^{-1}\|\le K_I<\infty .
}
\tag{2}
\]

Put \(\tau_I=\max(1,\sup_{E\in I}\|T(E)\|)\). Then

\[
\boxed{
\|x\|\le K_I\bigl(\|A(E)x\|+\tau_I\|T(E)x\|\bigr),
\qquad E\in I .
}
\tag{3}
\]

In particular,

\[
\boxed{
\|T(E)x\|\ge (K_I\tau_I)^{-1}\|x\|,
\qquad x\in\ker A(E),\quad E\in I .
}
\tag{4}
\]

No constant-rank hypothesis on \(\ker A(E)\) is needed. Constants may depend on the angular sum, physical sign, interval, interface, boundary cutoff, and interior augmentation. No uniformity in rank, high energy, or a semiclassical parameter is asserted.

## Physical resolvent input

Let \(P_{\mathrm g}=1-\Pi_0(H)\), and let \(\rho\ge1\) be the physical radius weight. The new physical theorem gives

\[
\sup_{\substack{|\operatorname{Re}z|\le\delta\\
0<|\operatorname{Im}z|\le1}}
\|\rho^{-1}P_{\mathrm g}(H-z)^{-1}P_{\mathrm g}\rho^{-1}\|
\le C_{\mathrm{LAP}}.
\tag{5}
\]

Set \(a=\inf I>0\). Since

\[
(H-z)^{-1}
 =P_{\mathrm g}(H-z)^{-1}P_{\mathrm g}-z^{-1}\Pi_0(H),
\tag{6}
\]

the full weighted resolvent on \(\operatorname{Re}z\in I\) obeys the bound \(C_{\mathrm{LAP}}+a^{-1}\). The ground contribution is retained; it is not set to zero by the boundary construction.

For later use, (5) rules out a physical eigenvector at every \(E\in(0,\delta)\). Indeed, an eigenvector at positive energy lies in the ground complement. If its nonzero spectral projection is \(P_E\), then \(\rho^{-1}P_E\rho^{-1}\ne0\), because multiplication by \(\rho^{-1}\) has dense range. The imaginary part of the weighted resolvent at \(E+i\eta\) contains the nonnegative term

\[
\eta^{-1}\rho^{-1}P_E\rho^{-1},
\tag{7}
\]

contradicting (5). Combined with the exact reconstruction isomorphism \(\ker M_E\cong\ker(H-E)\), this already proves (1), including at an exterior threshold. The uniform matching estimate below additionally relates the inverse to the actual physical resolvent.

## Fixed interior augmentation

The exterior construction is uniform on a compact energy set with fixed threshold pattern and open wave numbers bounded away from zero; see [distorted exterior matching](distorted-exterior-matching.md#distorted-inverse). Choose one sufficiently distant invariant interface \(\Sigma\) for \(I\), retaining the same finite internal channel window and the full complementary exterior inverse.

Let \(H_{\mathrm{int},D}\) be the bounded-interior Dirichlet operator. Choose a slightly larger compact energy neighborhood of \(I\), and let \(Z\) be the span of **all** its interior Dirichlet eigenvectors in that neighborhood. It is finite dimensional. Its orthogonal complement has a positive spectral distance from \(I\). Write

\[
H_Z=H_{\mathrm{int},D}|_Z,\qquad P_Z:\mathscr H_{\mathrm{int}}\longrightarrow Z.
\tag{8}
\]

Choose a fixed collar extension \(e_b\) of boundary value \(b\), with \(P_Ze_b=0\). Subtracting \(P_Ze_b\) enforces this without changing its trace. In a complex neighborhood of \(I\), define

\[
\begin{aligned}
R_D^\perp(z)&=((H_{\mathrm{int},D}-z)|_{Z^\perp})^{-1},\\
u_b^{\mathrm{reg}}(z)
 &=e_b-R_D^\perp(z)(1-P_Z)(H-z)e_b,\\
Cb&=P_Z(H-z)e_b=P_ZHe_b .
\end{aligned}
\tag{9}
\]

The map \(C\) is independent of energy. The regular field is orthogonal to \(Z\) and has interior residual \(Cb\). Green's identity, with conormal \(\partial_\nu/2\), identifies \(C^*a\) with the outward conormal of \(a\in Z\). Thus the exact augmented matching operator is

\[
\widehat M(z)=
\begin{pmatrix}
\Lambda_{\mathrm{int}}^{\mathrm{reg}}(z)+\Lambda_{\mathrm{ext}}(z)&C^*\\
C&H_Z-z
\end{pmatrix}.
\tag{10}
\]

The lower equation is the complete interior compatibility equation

\[
Cb+(H_Z-z)a=0.
\tag{11}
\]

The reconstructed interior field is \(u_b^{\mathrm{reg}}(z)+a\). Keeping \(H_Z-z\), rather than replacing it by zero, is essential when a Dirichlet eigenvalue crosses the energy. At real \(E\), the interior block is Hermitian, while the exterior optical identity gives

\[
-\operatorname{Im}\langle (b,a),\widehat M(E)(b,a)\rangle
=\|T_{\partial,E}b\|^2 .
\tag{12}
\]

The radiation map is extended by zero on the augmentation coordinate. This extension does not discard the effect of that coordinate on the boundary lift.

## High-boundary elimination

Set \(B=(1-\Delta_\Sigma)^{1/2}\) on the full physical boundary space. The exact boundary principal-symbol argument gives

\[
\Lambda_{\mathrm{int}}^{\mathrm{reg}}(E)
 +\Lambda_{\mathrm{ext}}^+(E)=B+C_b(E),
\tag{13}
\]

where \(C_b(E)\) is bounded on boundary \(L^2\). On the fixed regular interval its norm is uniformly bounded. Choose one large \(L\), put

\[
P_L=\mathbf1_{[0,L]}(B),\qquad
\mathscr V=\operatorname{Ran}P_L\oplus Z,\qquad
\Pi=P_L\oplus I_Z,\qquad Q=1-\Pi,
\tag{14}
\]

and take \(L\) large enough that the complete high boundary block

\[
D(z)=Q\widehat M(z)Q
\tag{15}
\]

is uniformly coercive at real \(E\in I\), and invertible in a sufficiently small upper-half-plane neighborhood. The operator \(Q\) contains boundary modes only. Neither the augmentation nor the infinite high-boundary response is discarded.

The exact lift and finite matrix are

\[
\begin{aligned}
\mathcal L(z)
 &=\Pi-D(z)^{-1}Q\widehat M(z)\Pi,\\
M(z)
 &=\Pi\widehat M(z)\Pi
 -\Pi\widehat M(z)QD(z)^{-1}Q\widehat M(z)\Pi .
\end{aligned}
\tag{16}
\]

They satisfy \(Q\widehat M(z)\mathcal L(z)=0\) and \(\Pi\mathcal L(z)=I_{\mathscr V}\). In particular \(M(z)\) is a finite Schur matrix, rather than the infinite boundary Dirichlet-to-Neumann map.

At real energy, let \(\Psi_E\) denote complete interior/exterior reconstruction after this lift. Polarizing (12) gives

\[
M(E)=A(E)-iT(E)^*T(E),\qquad
T(E)=T_{\partial,E}\mathcal L(E).
\tag{17}
\]

All open channels occur in \(T(E)\). Closed channels, threshold components when present at an individual energy, and the full eliminated complement remain in \(A(E)\) and \(\Psi_E\).

## Exact source identity

Use the fixed finite coordinate map on the physical form domain

\[
Ju=(P_L\operatorname{tr}_\Sigma u,\ P_Zu_{\mathrm{int}})
\in\mathscr V.
\tag{18}
\]

It is bounded in the form graph norm and onto. Its adjoint \(J^*\) is initially a **form-dual** source. Its boundary part is a finite smooth surface-density source, and its other part is the interior \(Z\) vector extended by zero.

For \(\operatorname{Im}z>0\), the form construction of the cited fixed-coordinate note supplies \(\Psi_zx\) with

\[
J\Psi_zx=x,\qquad
q_H(v,\Psi_zx)-z\langle v,\Psi_zx\rangle=0
\quad\text{when }Jv=0.
\tag{19}
\]

The remaining source is exactly

\[
(H-z)\Psi_zx=J^*M(z)x
\tag{20}
\]

in the full physical form dual. Let \(f\in\mathscr V\), and solve the actual form-resolvent equation \(u=(H-z)^{-1}J^*f\). It satisfies (19) with \(x=Ju\), and testing against an arbitrary finite-coordinate extension gives \(M(z)x=f\). Conversely (20) reconstructs this solution. Therefore

\[
\boxed{
M(z)^{-1}=J(H-z)^{-1}J^*,
\qquad
\Psi_zM(z)^{-1}=(H-z)^{-1}J^* .
}
\tag{21}
\]

The right sides in (21) use the full physical resolvent and the finite form-coordinate map (18). They are not an inverse of an infinite boundary operator, nor a compressed free-channel resolvent.

## Compact source lifting

One cannot insert \(J^*\) directly into the \(L^2\)-weighted estimate (5), because its boundary part is a surface delta. A finite compact lifting removes that issue exactly.

There are bounded finite-rank maps

\[
W:\mathscr V\longrightarrow H^1_{\mathrm{comp}},
\qquad
F:\mathscr V\longrightarrow L^2_{\mathrm{comp}}
\tag{22}
\]

such that

\[
J^*=(H+1)W+F
\tag{23}
\]

as form-dual maps. To construct the boundary part, take signed normal coordinate \(\tau\) in a fixed collar, a smooth cutoff \(\chi(\tau)\), and the smooth finite boundary density \(f_b\). A lift with leading term

\[
Wf_b=-\chi(\tau)|\tau|f_b
\tag{24}
\]

has the required surface delta under the scalar principal part \(-\Delta/2\). Its trace is continuous, and its normal derivative has the required jump. Curvature, tangential derivatives, the cutoff, and the smooth matrix potential contribute only compactly supported \(L^2\) terms. The interior augmentation source already lies in compactly supported \(L^2\), so it can be included in \(F\). The invariant collar and finite physical projections preserve the reducing sector.

Formula (23) is used in the form resolvent before estimating either summand. It gives

\[
(H-z)^{-1}J^*
 =W+(H-z)^{-1}F_z,
\qquad
F_z=F+(z+1)W.
\tag{25}
\]

The vectors \(F_zf\) have one common compact support and uniformly bounded \(L^2\) and \(\rho L^2\) norms on the fixed energy strip.

Let \(\chi_1,\chi_2\) be nested compact localizers containing the interface and the bounded interior. Local elliptic regularity for the actual smooth matrix Schrödinger operator gives

\[
\|J(H-z)^{-1}F_zf\|
\le C_J\left(
\|\chi_2(H-z)^{-1}F_zf\|_2+\|F_zf\|_2
\right).
\tag{26}
\]

The local \(H^2\) estimate supplies the boundary trace in this inequality; the augmentation coordinate needs only the interior \(L^2\) norm. The physical weighted bound controls its first term:

\[
\|\chi_2(H-z)^{-1}F_zf\|_2
\le
\|\chi_2\rho\|_\infty
(C_{\mathrm{LAP}}+a^{-1})\|\rho F_zf\|_2 .
\tag{27}
\]

Combining (21), (25), (26), and (27) proves

\[
\sup_{\substack{\operatorname{Re}z\in I\\0<\operatorname{Im}z\le\eta_0}}
\|M(z)^{-1}\|\le K_I .
\tag{28}
\]

For example, \(K_I\) may be bounded in terms of \(\|JW\|\), the compact lifting norms in (22), \(C_J\), \(\|\chi_2\rho\|_\infty\), and \(C_{\mathrm{LAP}}+a^{-1}\). These constants include the chosen physical interface and its potential bounds. No finite-time prepared-source estimate enters (28).

## Real-energy limit

Only continuity is required to pass (28) to the real matrices; no energy derivative of a threshold radiation amplitude is used.

On the fixed threshold-free interval, the finitely many free radial outgoing Green kernels and their first graph derivatives depend continuously on energy. Open wave numbers are separated from zero, and closed gaps stay positive. After the fixed exterior weights are inserted, the bounded kernel estimates used in the original exterior construction give norm continuity by dominated convergence. The complete complementary resolvent is continuous in the same weighted graph spaces by its uniform gap. Consequently the weighted interaction, its uniformly convergent Neumann inverse, and the compact-collar Poisson correction are continuous.

Local elliptic regularity transfers this continuity to the exterior conormal map. The regular interior map in (9) is analytic because the complementary interior spectrum stays separated. The radiation amplitudes are continuous functionals of the same weighted sources. Thus

\[
M(E+i\eta)\longrightarrow M(E),\qquad
T(E)\ \text{is norm continuous on }I .
\tag{29}
\]

The high inverse in (16) remains bounded by coercivity. A limit of finite square matrices with uniformly bounded inverses is invertible and obeys the same inverse bound. Equations (28)–(29) therefore prove (2).

There is also a shorter qualitative route: (1) and continuity of the fixed finite matrix on compact \(I\) imply (2) by compactness. The form-source proof above identifies the inverse with the actual physical resolvent and records why the surface source is admissible.

## Full matching observation

Using (17) and (2),

\[
\begin{aligned}
\|x\|
&\le K_I\|M(E)x\|\\
&\le K_I\bigl(\|A(E)x\|+\|T(E)\|\,\|T(E)x\|\bigr).
\end{aligned}
\tag{30}
\]

This proves (3) and (4). An equivalent coercivity statement on the whole fixed coordinate space is

\[
\boxed{
\|A(E)x\|^2+\|T(E)x\|^2
\ge \frac{\|x\|^2}{K_I^2(1+\tau_I^2)}.
}
\tag{31}
\]

If \(Z_E\) is any isometric coordinate inclusion with range \(\ker A(E)\), then the exact full-radiation Gram satisfies

\[
\boxed{
Z_E^*T(E)^*T(E)Z_E
\ge (K_I\tau_I)^{-2}I .
}
\tag{32}
\]

No choice of \(Z_E\) continuous in energy is needed. In particular changes in \(\dim\ker A(E)\) do not invalidate the estimate. If there are no open channels, (1) implies \(\ker A(E)=0\), and (32) is vacuous on that zero space.

Let \(D\) be a fixed bounded region containing the full core and interface. The actual Poisson maps and finite lift have

\[
C_{\mathrm{rec},I}
=\sup_{E\in I}\|\mathbf1_D\Psi_E\|<\infty .
\tag{33}
\]

Hence the actual full-core stationary transmission estimate is

\[
\boxed{
\|\mathbf1_D\Psi_Ex\|_2
\le C_{\mathrm{rec},I}K_I\tau_I\,\|T(E)x\|,
\qquad x\in\ker A(E),\ E\in I .
}
\tag{34}
\]

It applies to every Hermitian matching coordinate in the stated low-energy interval. It uses the complete physical radiation map. Replacing \(T(E)\) by the two or four prepared observation rows would require a separate coverage theorem and is not part of this deduction.

On the zero-flux space \(N(E)=\ker T(E)\), the same estimate instead reads

\[
\|x\|\le K_I\|A(E)x\|,\qquad x\in N(E).
\tag{35}
\]

The [exact conservative high-lift comparison](matched-collar-transmission.md) identifies \(A(E)x=S(E)x\) and the two physical lifts on this space. Thus (35) controls the **whole** conservative conormal residual of a radiation-free coordinate, including its component outside \(N(E)\). It is not an assertion that the compressed matrix \(P_{N(E)}A(E)|_{N(E)}\) has a spectral gap; that compression can lose the decisive transverse residual.

## Scope

At an individual exterior threshold inside \((0,\delta)\), the exact finite reconstruction and (7) still prove (1). The uniform fixed-chart estimate (2) was established on a compact threshold-free interval; no real-axis continuity or uniform threshold estimate is silently added.

The low-energy physical theorem is available at each fixed rank, but the exact finite matching interface used here is the established SU(3) one in its specified ordinary sector. No higher-rank matching construction is inferred merely from the all-rank resolvent statement.

Finally, this interval does not contain the original semiclassical radiation packet in its \(h\to0\) regime. Under its established dilation, fixed scaled energy corresponds to physical energy of order \(h^{-2/3}\). The source and cap are unchanged. The new theorem resolves the exact matching criterion at prescribed energies in the physical low-energy interval; it supplies no high-energy matching coverage and no conclusion about the existence of positive normalizable excited states outside that interval.
