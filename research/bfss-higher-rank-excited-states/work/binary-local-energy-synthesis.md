# Binary local energy synthesis

Date: 2026-10-16. Batch: 053. Status: a finite-time construction of an exact local stationary family from the unchanged packet and its actual regular binary detector. Its integrated complete-current observation is nonzero. The family retains the longitudinal Hermite profile and squeezed transverse variables; it is not the fixed-lobe stationary family of batch 052. Identification with the true global spectral diagonal remains open. The construction, normalization and error budget received focused review in this batch. The unit [ENTRY](../ENTRY.md) was read in full.

The inputs are the unchanged source and complete observation of [complete contact higher-pair observation](complete-contact-higher-pair-observation.md), the actual regular detector and four retained histories of [binary fifth-order comparison](binary-fifth-order-comparison.md), and the connected local inverse of [stationary connected source realization](stationary-connected-source-realization.md). No new asymptotic coefficient is substituted for the complete prepared coefficient.

## Actual preparation

Write $H=\mathbb H_h$. Let $s_h$ be the normalized original physical contact source, let $d_h^{\rm reg}$ be its normalized regular binary detector, and retain the original final time $t_f$. Thus

$$
M_h=\langle d_h^{\rm reg},e^{-it_fH/h}s_h\rangle
=c_hh^{25/6}+O(h^{67/16}),\qquad |c_h|\ge c>0.
\tag{1}
$$

The detector has the exact action, half-density, fourth-order retained endpoint and fifth-order physical reconstruction of that theorem. Its captured input and full asymptotic coefficient obey

$$
\left\|\frac{J_0(0)f_h}{\|J_0(0)f_h\|}-d_h^{\rm reg}\right\|
+\left\|\frac{W_ha_{{\rm out},h}}{\|a_{{\rm out},h}\|}-d_h^{\rm reg}\right\|
\le Ch^5,
\qquad a_{{\rm out},h}=f_h+\sum_{j=1}^4a_{j,h}.
\tag{2}
$$

Every retained history stays in (2). Neither $a_{{\rm out},h}=f_h$ nor $a_{{\rm out},h}=W_h^*d_h^{\rm reg}$ is imposed.

Use the two exact time evolutions

$$
u(t)=e^{-itH/h}s_h,\qquad
v(t)=e^{-i(t-t_f)H/h}d_h^{\rm reg}.
\tag{3}
$$

Their physical inner product is $M_h$ for every $t$. True point components, if present, are part of (3).

## Finite passage and graph

Choose a regular outgoing section inside the common finite forward cover, after the two ordered switches and before the binary construction leaves its regular child chart. All characteristic normal velocities in this cover have a fixed positive lower bound. Retain all finite-order branches and decorations, not just the selected $D\to M\to P$ history. Fix a larger buffered section tube $\mathcal O_1$ and a smaller tube $\mathcal O_0$.

There are fixed times $T_-<T_+$ and a smooth compact time cutoff $\eta$ such that $\eta=1$ during the passage through $\mathcal O_1$, while the two temporal transition regions occur before entry and after departure of every required finite history. On those transition regions,

$$
\|\mathbf1_{\mathcal O_1}u(t)\|_{H_h^2}
+\|\mathbf1_{\mathcal O_1}v(t)\|_{H_h^2}
\le Ch^5.
\tag{4}
$$

Smooth nested cutoffs are understood in (4). The same assertion holds for the physical graphs used to define the complete conormal. The times and tube are chosen after the finite phase cover and before $h\downarrow0$.

Here is the finite-source justification needed for (4). Expand the **actual initial filtered map** through order five on its existing localized source class, retaining its order-three, order-four and order-five coefficients as well as the original exact $T_\rho$. Propagate these actual initial jets through the common finite cover with the physical Hamiltonian jets through order five. The finite-source resolvent and Sylvester expansions in the cited comparison give an actual remainder $O(h^6)$ in every fixed graph needed here. Applying one additional fixed physical graph only requires finitely many additional slow derivatives and oscillator moments; the scaled Hamiltonian is bounded on that enlarged finite source class. Duhamel, with its factor $h^{-1}$ on a fixed time interval, gives $O(h^5)$ in those graphs. Every calculated jet is absent on the two temporal transition regions by the positive-normal geometry. This proves (4).

In particular, this argument does **not** replace the original preparation by the bare $J_{c,5}$ packet. Their known physical difference is only $O(h^3)$. The higher initial jets just described are coefficients of the original map, and that entire difference is retained. This is the same finite-source locality operation already used for the separated-phase remainder in the complete-contact proof; no extra physical binary reconstruction column is introduced.

One may take a fixed compact energy interval $I$ containing the principal energies of this finite construction with a buffer. The initial exact filters and the finite elliptic expansion through order five give $O(h^6)$ energy tails in the fixed graphs needed below. The smooth temporal cutoff has an arbitrarily decaying Fourier tail across the fixed energy buffer. These tails are retained as errors. No child spectral measure or parent point spectrum is deleted.

## Fourier construction

Use the unitary semiclassical time transform

$$
(\mathcal F_h w)(E)=(2\pi h)^{-1/2}
\int e^{itE/h}w(t)\,dt,
\qquad
U_0(E)=\mathcal F_h(\eta u)(E),\quad
V_0(E)=\mathcal F_h(\eta v)(E).
\tag{5}
$$

The subscripts here label uncorrected fields, not energy derivatives. Equation (3) gives the exact residual signs

$$
(H-E)U_0(E)=-ih\mathcal F_h(\eta'u)(E)=r_u(E),
\qquad
(H-E)V_0(E)=-ih\mathcal F_h(\eta'v)(E)=r_v(E).
\tag{6}
$$

The temporal endcaps in (6) have not been discarded. By (4) and Plancherel, after a spatial cutoff equal to one on the smaller tube,

$$
\|r_u\|_{L^2(I;L^2(\mathcal O_1))}
+\|r_v\|_{L^2(I;L^2(\mathcal O_1))}
\le Ch^6.
\tag{7}
$$

Use an actual measurable choice $\mathcal R(E)$ of the connected local right inverse on these residuals. Its bounds, uniform on the fixed energy range after the finite cover is chosen, are

$$
\|\mathcal R(E)g\|_{H_h^2}\le Ch^{-1}\|g\|,
\qquad
\|\mathcal C_\Sigma\mathcal R(E)g\|\le Ch^{-3/2}\|g\|.
\tag{8}
$$

Such a choice can be made on finitely many local analytic energy charts for each $h$, using the inverse continuation already established in [stationary comparison energy derivative](stationary-comparison-energy-derivative.md), and a partition in energy. Only measurability and (8) are needed; there is no derivative loss from that partition. Let $\zeta_1$ be one on $\mathcal O_0$ and supported in $\mathcal O_1$. Set

$$
U(E)=U_0(E)-\mathcal R(E)(\zeta_1r_u(E)),\qquad
V(E)=V_0(E)-\mathcal R(E)(\zeta_1r_v(E)).
\tag{9}
$$

Then $(H-E)U(E)=(H-E)V(E)=0$ on $\mathcal O_0$, and

$$
\boxed{
\begin{aligned}
\|U-U_0\|_{L^2_EH_h^2}+\|V-V_0\|_{L^2_EH_h^2}&\le Ch^5,\\
\|\mathcal C_\Sigma(U-U_0)\|_{L^2_E}
+\|\mathcal C_\Sigma(V-V_0)\|_{L^2_E}&\le Ch^{9/2}.
\end{aligned}}
\tag{10}
$$

The complete pair $\mathcal C_\Sigma$ includes value, actual scaled conormal, density, moving frame, and all fast components. In particular, the derivative of every endpoint map occurs in its lower row. This is an exact local stationary family built from the actual packets. The inverse selects a local continuation; it does not choose an incoming or outgoing global resolvent.

## Current bound

The main complete-pair norms in (10) are bounded in $L^2(dE)$ without the generic extra factor $h^{-1/2}$. To see this, use the finite positive-root physical inclusion on the section. Its complete Green matrix $J_\Sigma$ satisfies

$$
C_+(E)^*J_\Sigma C_+(E)=I,
\qquad
\|C_+(E)a\|\asymp\|a\|,
\tag{11}
$$

uniformly on the finite energy and phase cover. The bounds on every normal root, the complete flux Gram and the high-fast reconstruction are all part of (11).

Integrate the positive current of the actual finite-order propagated packet across the section. Its endpoint mass is bounded by a constant, and its $O(h^6)$ physical residual contributes $O(h^5)$ after division by $h$. Positivity in (11) therefore bounds its integrated squared trace by a constant. The $O(h^5)$ physical-graph error in the exact evolution contributes only $O(h^{9/2})$ in the generic trace estimate on this fixed time interval. This applies to both (3), since every backward-emitted history of the detector still has positive **forward** normal root on the chosen cover. Consequently

$$
\boxed{
\|\mathcal C_\Sigma U_0\|_{L^2_E}
+\|\mathcal C_\Sigma V_0\|_{L^2_E}
+\|\mathcal C_\Sigma U\|_{L^2_E}
+\|\mathcal C_\Sigma V\|_{L^2_E}\le C.
}
\tag{12}
$$

This is a source-specific time-integrated trace estimate. It is not a uniform trace estimate for arbitrary stationary resolvent corrections. Using the generic trace inequality for the main fields instead would give an inadequate $O(h^4)$ cross error in (10).

## Integrated observation

Choose one real smooth increasing escape cutoff $\chi$, zero near the initial source and one near the final regular detector. Its transition crosses the section inside the regular outgoing cover. Extend it as a genuine global cutoff; it is not a compact bump with an unrecorded second cap. The exact identity is

$$
\frac{d}{dt}\langle v(t),\chi u(t)\rangle
=\left\langle v(t),\frac{i}{h}[H,\chi]u(t)\right\rangle.
\tag{13}
$$

At the earlier endpoint $\chi u$ is negligible; at the later endpoint $(1-\chi)v$ is negligible. Every complementary history remains in the fields in (13). Integrating, with the actual packet graph errors retained, gives $M_h+O(h^5)$.

Localize the **current operator** $(i/h)[H,\chi]$ to a compact piece of the section tube containing the packet passage. Denote this symmetric order-one operator by $\mathcal J_{\rm cap}$. The omitted lateral, fast and chart-transition pairings are $O(h^5)$ for these particular packets by (4) and finite-source locality. They are retained in the error, rather than asserted zero for an arbitrary stationary field. Multiplication by $\eta^2$ changes the integrated current by another $O(h^5)$, since its changes occur only on the temporal transition regions. Plancherel therefore gives

$$
\int_I\langle V_0(E),\mathcal J_{\rm cap}U_0(E)\rangle\,dE
=M_h+O(h^5).
\tag{14}
$$

The bulk bound in (10) changes (14) by $O(h^5)$. Equivalently, deform the cap current to the complete Green pair on the section, keeping the localized lateral terms. The trace version of (10), together with (12), gives the conservative error $O(h^{9/2})$. Thus the local stationary family has

$$
\boxed{
\int_I
\langle\mathcal C_\Sigma V(E),J_\Sigma\mathcal C_\Sigma U(E)\rangle\,dE
=c_hh^{25/6}+O(h^{67/16})+O(h^{9/2}).
}
\tag{15}
$$

Here the section pairing includes the stated localization; all complementary edge currents have the preceding explicit error. Since $67/16-25/6=1/48$ and $9/2>25/6$, its integral is nonzero for small $h$. The integrand is an $L^1(I)$ function by (12), so it is nonzero on a set of positive Lebesgue measure. No pointwise normalization at a zero of an energy profile is made, and no positive lower bound for the measure of this set is inferred.

There is no conflict with compact-cut cancellation. The fields in (9) are corrected only on the open section tube. We have not made them homogeneous on an entire closed cut containing both temporal endpoint regions, and $\mathcal J_{\rm cap}$ is not the complete commutator of a compact cutoff. Adding all complementary caps to such a compact homogeneous cut would restore the exact zero identity.

## Energy coordinate and source row

The normalization can be checked exactly on each strict planar fiber of the actual comparison $K=A_h+p_y^2/2$. Retain the full child spectral parameter $\lambda$ and transverse outer momentum $\xi$, and put

$$
k(E,\lambda,\xi)=\sqrt{2(E-\lambda)-|\xi|^2}>0.
\tag{16}
$$

If $\widehat f(\lambda,k,\xi)$ is the unitary outer Fourier coefficient, the unitary energy coefficient and unit-current normal column are

$$
a(E;\lambda,\xi)=k^{-1/2}\widehat f(\lambda,k,\xi),
\qquad Q_E(x)=k^{-1/2}e^{ikx/h},
\tag{17}
$$

because $dk=dE/k$. With the transverse Fourier transform implicit,

$$
\psi(t)=(2\pi h)^{-1/2}\int e^{-itE/h}Q_Ea(E)\,dE,
\qquad
\mathcal C Q_E=\binom{k^{-1/2}}{k^{1/2}}e^{ikx/h},
\qquad (\mathcal C Q_E)^*J(\mathcal C Q_E)=1.
\tag{18}
$$

Thus an energy-delta-normalized spectral column is $Q_E/(2\pi h)^{1/2}$. The factor multiplies both Cauchy rows. In the spherical outer chart this same coarea rule becomes the existing $r^{7/2}\widehat f(\lambda,r\omega)$; there is no discrepancy between the two Jacobians.

On an actual regular branch, the phase in the corresponding local Poisson construction is the Hamilton action, with $\partial_E S$ equal to travel time. Its principal amplitude is the actual inverse square root of normal velocity times the transverse half-density. The finite physical root and flux corrections, and the differentiated reconstruction in the lower row, are precisely those in [stationary contact Poisson map](stationary-contact-poisson-map.md). The time construction (5)--(10) realizes this local energy change on the specified packets and retains its finite jets without freezing that action or replacing the longitudinal envelope.

For any reference complete source frame $S_{2,h}(E)$ whose phase box contains the derived family, retain its full Gram extractor

$$
\Gamma_{2,h}(E)=
[S_{2,h}(E)^*J_-S_{2,h}(E)]^{-1}S_{2,h}(E)^*J_-.
\tag{19}
$$

At an incoming section where the same local construction is made, define the coefficient and complementary pair exactly by

$$
a_h(E)=\Gamma_{2,h}(E)\mathcal C_-U(E),\qquad
e_h(E)=[I-S_{2,h}(E)\Gamma_{2,h}(E)]\mathcal C_-U(E).
\tag{20}
$$

Neither $a_h(E)$ nor $e_h(E)$ is reset. In particular, the full matrix bright correction from the energy change, the squeezed $p_C$ profile, all physical virtual components and the radial Hermite envelope remain in (20). Independent radial Hermite modes are energy profiles; no pointwise inverse on their finite index space is asserted. Equation (15) concerns the complete fields, not only the first term $S_{2,h}a_h$ in (20).

## Preparation distinction and global limit

The original regular detector in (2) is the transported, normalized
$V_h\Theta(p_C/h^{1/3})f_{D,h}$. Its contact labels have $C=O(h^{2/3})$, $p_C=O(h^{1/3})$, and the radial Hermite derivative specified in the complete-contact theorem. The fixed-lobe stationary detector instead starts with $g_\epsilon$ supported in $\epsilon/4<|C|<3\epsilon/4$, with $\epsilon$ fixed. An energy change preserves the transverse canonical labels. Pulling back a fixed even cutoff in $C$ by the actual two-switch relation separates these two preparations. Both physical Cauchy rows and the finite reconstructed graphs preserve that separation; scalar flux normalization cannot remove it.

The family (9) therefore replaces the fixed-lobe family only by an explicitly derived actual family. It does not identify the old fixed-lobe detector with the original $J_0f_h$. If the reference phase box in (19) is changed to contain this squeezed family, the full matrix good-set theorem of batch 052 is not automatically a theorem for the new box or its energy profiles.

Finally, $U(E)$ and $V(E)$ are local Fourier-and-correction coordinates. They are not asserted to equal the true global spectral fibers of either physical packet. Their temporal endcap sources and the selected local inverse are still visible in (6) and (9). The exact same-preparation escape-cap identity is recorded separately in [binary prepared cap diagonal](binary-prepared-cap-diagonal.md). Connecting its true channel diagonal to (15) requires the mixed incoming continuation, including every cap, lateral and fast source and the full original coefficient row. The local nonzero result (15) does not itself evaluate that mixed spectral jump, impose core matching, or decide the positive point-spectrum question.

No numerical certificate or unchanged test was run. A focused mathematical and formatting review checked the source convention, Fourier sign, coarea factor, current bound and error conversion. The new work is the actual finite-time energy construction, its complete-pair $L^2(dE)$ budget and the integrated current identity.
