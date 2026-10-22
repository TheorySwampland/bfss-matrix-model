# Spectator planar forced lateral flux

Date: 2026-10-22. Batch: 075. Status: a source-specific outward-side observation forced by actual entry into the planar tail, using the full one-way endpoint domain and a signed flux balance; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full one-way flux map](spectator-planar-one-way-flux.md), [validated planar attachment](spectator-planar-finite-flight.md), [regular finite-cap geometry](spectator-planar-canonical-indicial.md), and the new [oriented side quantization](spectator-planar-oriented-side-flux.md) and [signed side flux theorem](spectator-planar-signed-side-flux.md). No old certificate or numerical trajectory is rerun.

## Result

Fix a sufficiently large tail entry radius \(R_0\), a fixed nonlinear planar phase block, and

$$
T_0=\frac{c}{R_0},\qquad
c=\sqrt{\frac2{3\mu}},\qquad
P_{h,\zeta}=P_h-\zeta h^{4/3},\qquad \zeta\in\mathbb R.
\tag{1}
$$

All constants below may depend on these fixed choices. The forty-five configuration variables, complete Clifford fiber, and inherited physical coefficient space remain present.

For actual minimal-domain data with the finite padded lateral observation required by the one-way theorem, let \(E_h(u)\) be the positive entry flux into the block. Let \(J_{\mathrm{in},h}(u)\) and \(J_{\mathrm{out},h}(u)\) be the integrated incoming and outgoing side currents constructed from the actual one-way generator. Then

$$
\boxed{
\left|
\sqrt{J_{\mathrm{out},h}(u)}
-\sqrt{E_h(u)+J_{\mathrm{in},h}(u)}
\right|
\le
C\left(
\frac{\sqrt{T_0}}h\|P_{h,\zeta}u\|
+\sqrt h\,T_0\|u\|
\right)
+O_N(h^N)\|u\|.
}
\tag{2}
$$

The incoming side term is part of the estimate. It is not set to zero or replaced by a selected outgoing history.

In particular,

$$
\boxed{
\sqrt{J_{\mathrm{out},h}(u)}
\ge \sqrt{E_h(u)}-\varepsilon_h(u),
}
\tag{3}
$$

where \(\varepsilon_h(u)\) is the right side of (2). This is a lower bound on an actual outward-side observation. It does not say that the outgoing side has escaped the complete exterior region or cannot subsequently return.

The validated connection supplies compatible finite launch caps for which the entry term can itself be observed. If \(a_{\mathrm{launch},h}(u)\) is the properly localized positive-flux trace on such a cap, then

$$
\boxed{
\sqrt{J_{\mathrm{out},h}(u)}
\ge c_{\mathrm{launch}}\|a_{\mathrm{launch},h}(u)\|
-\frac C h\|P_{h,\zeta}u\|
-C\sqrt h\,\|u\|
-O_N(h^N)\|u\|,
}
\tag{4}
$$

with \(c_{\mathrm{launch}}>0\). Formula (4) uses the complete covered finite bridge. Any additional nontransported interface contributes its actual source, as specified below.

## Full one-way data

The one-way construction uses the \(c\)-polar half-density and the outgoing characteristic root, with all forty-four remaining tangent variables. With compatible padded cutoffs, it gives

$$
w(t)=E_h B_{1,h}u,\qquad t=c/r,\qquad 0<t\le T_0,
$$

$$
(hD_t+K_t)w=f,\qquad K_t=K_t^*.
\tag{5}
$$

The positive elliptic factor \(E_h\asymp r\) is the actual full-operator factor, not a projection onto a radial or finite-Fock subspace. The generator is complete on the transverse Hilbert space. Its auxiliary extension outside the working phase cone is not a global selfadjoint realization of \(P_{\min}\).

For the localized minimal-domain class, the interaction-picture trace at \(t=0\) vanishes. The finite \(r\)-weighted side assumption guarantees that all currents below are integrable; its numerical size will not appear as an absolute \(h\mathcal Y_h\) source in (2).

Let \(B(t)\) be a smooth proper inner block observation, with \(C(t)=B(t)^*B(t)\). Its support, including its side transitions, lies strictly inside the tangential plateau of \(B_{1,h}\). Set

$$
m(t)=\|B(t)w(t)\|^2,\qquad
M_h(u)=\int_0^{T_0}m(t)\,dt,\qquad
E_h(u)=m(T_0).
\tag{6}
$$

These use the inherited one-way positive-flux metric. An unweighted Dirichlet trace is not substituted.

The root time and logarithmic radial flow satisfy the exact principal relation

$$
\partial_t+H_{K_0}=-t^{-1}V_{\log r}.
\tag{7}
$$

For a nonlinear block with contracting stable coordinate and expanding unstable coordinate, its scalar cutoff therefore satisfies

$$
(\partial_t+H_{K_0})b^2
=t^{-1}(j_{\mathrm{out}}-j_{\mathrm{in}}),
\qquad j_{\mathrm{out}},j_{\mathrm{in}}\ge0.
\tag{8}
$$

The incoming side includes the full stable/rest direction. It is not only the weak selected corner or the earlier aligned action family.

## Actual current and source

The new oriented-side theorem converts the unsplit current before splitting its signs. It constructs positive full-fiber observations with

$$
\nabla_t C(t)
=t^{-1}\bigl(J_{\mathrm{out}}(t)^*J_{\mathrm{out}}(t)
-J_{\mathrm{in}}(t)^*J_{\mathrm{in}}(t)\bigr)
+\mathcal E_t,
$$

$$
\|\mathcal E_t\|\le Ch t^2,
\qquad
\nabla_t C=\partial_t C+\frac ih[K_t,C].
\tag{9}
$$

Consequently,

$$
J_{\mathrm{out/in},h}(u)
=\int_0^{T_0}t^{-1}
\|J_{\mathrm{out/in}}(t)w(t)\|^2\,dt.
\tag{10}
$$

They are positive integrated transition currents. A sharp geometric trace identification is used only on a fixed transverse face cap; no uniform sharp trace through a shrinking glancing window is assumed.

The local physical source satisfies

$$
F_h(u):=\|Bf\|_{L^2(dt)}
\le C\left(
\|P_{h,\zeta}u\|+h^2R_0^{-2}\|u\|
\right)+O_N(h^N)\|u\|.
\tag{11}
$$

The support conditions in this assertion matter. Tangential side transitions of the wider localization are separated from the inner test. Radial momentum transitions are not declared separated by a tangential cutoff: they are away from both characteristic roots and are treated by the actual elliptic parametrix. Their source becomes \(O(h/r^3)P_{h,\zeta}u\) plus rapidly decreasing remainders. The wide radial onset is placed strictly below \(R_0\), so that it is outside the interval in (5). If an onset is kept at the entry radius, its actual inner-collar source must instead be appended to (11).

Thus (11) does not discard an uncontrolled side commutator. It uses the complete padded root factorization and the actual supports of the tested current. The earlier finite side assumption is still required for the endpoint-domain argument.

## Finite-endpoint clock

The vanishing endpoint trace, (9), and the inhomogeneous equation give the signed identity

$$
E_h+J_{\mathrm{in},h}
=J_{\mathrm{out},h}
+\text{physical source pairing}
+\text{quantum remainder}.
\tag{12}
$$

Its source pairing has magnitude at most
\(2F_hM_h^{1/2}/h\).
The quantum remainder has magnitude at most
\(ChT_0^2\|u\|^2\), by the actual \(L^2(dt)\) bound for the broad one-way map.

Multiplying the same identity by the actual time coordinate \(t\), before estimating, gives

$$
M_h+\int_0^{T_0}
\|J_{\mathrm{out}}(t)w(t)\|^2\,dt
\le T_0E_h
+\int_0^{T_0}\|J_{\mathrm{in}}(t)w(t)\|^2\,dt
+\frac{2T_0}{h}F_hM_h^{1/2}
+ChT_0^3\|u\|^2.
\tag{13}
$$

In particular,

$$
M_h
\le CT_0(E_h+J_{\mathrm{in},h})
+\frac{CT_0^2}{h^2}F_h^2
+ChT_0^3\|u\|^2.
\tag{14}
$$

This is the step missing from an arbitrary annular weak-current estimate: the actual finite-endpoint clock controls the mass in the source pairing.

Substituting (14) into (12) and completing the elementary quadratic inequality gives (2), with (11). The proof retains the side currents before taking norms. Replacing their derivative by the absolute commutator norm \(h\mathcal Y_h\) at the outset would lose this conclusion.

## Connection-fed observation

The validated attached trajectory eventually lies strictly inside every sufficiently small permitted planar phase block. Choose a fixed entry section there. The segment from its original launch to this section is a finite actual trajectory with compact image.

The accepted regular-cap construction supplies arbitrarily nearby full physical characteristic points with generic rank-five perpendicular data. Smooth finite-time dependence then gives compatible regular launch and entry caps with all eighty-eight scalar section dimensions. This thickens a finite flight only. It does not make the codimension-three infinite tail stable set open, and it does not identify the singular attached orbit with the principal physical stratum.

Choose an entry cap inside the plateau of \(B(T_0)\), and use its actual complete finite preimage as the launch cap. The full-fiber Poisson bridge, with compatible positive-flux normalization, gives

$$
a_{\mathrm{entry},h}
=U_{\mathrm{fin},h}a_{\mathrm{launch},h}
+g_{\mathrm{fin},h},
$$

$$
U_{\mathrm{fin},h}^*U_{\mathrm{fin},h}
=I+O(h^N),\qquad
\|g_{\mathrm{fin},h}\|
\le \frac C h\|P_{h,\zeta}u\|
+O_N(h^N)\bigl(\|u\|+h^{-1}\|P_{h,\zeta}u\|\bigr).
\tag{15}
$$

The transverse transport includes the full Clifford matrix. The wider cutoff is transported through the complete covered flight; its true source is used in (15).

Compatible entry observations satisfy

$$
\|a_{\mathrm{entry},h}\|
\le C\,E_h(u)^{1/2}
+O_N(h^N)\bigl(\|u\|+h^{-1}\|P_{h,\zeta}u\|\bigr).
\tag{16}
$$

Equations (3), (15), and (16) prove (4), after changing the fixed constants. An independently imposed, nontransported bridge cutoff contributes
\(h^{-1}\|[P,B_{\mathrm{fin}}]u\|\);
an uncovered branch contributes its own incoming trace. Such a term cannot be put in the rapidly decreasing remainder.

This bridge is the new exterior connection to the planar region. It is not the old thin annular excursion which was already a factor of the retained common return.

## Source scale and limitation

For

$$
\|u_h\|=1,\qquad
\|P_{h,\zeta}u_h\|=o(h^{4/3}),
\tag{17}
$$

with the stated finite side observation and fixed geometry, (2) has amplitude error

$$
o(h^{1/3})+O(h^{1/2})
=o(h^{1/3}L),
\qquad L\asymp\log(1/h).
\tag{18}
$$

If the launch trace is bounded below, (4) forces a corresponding nonvanishing outgoing lateral current. No absence of independent side input was needed for this lower bound: its nonnegative contribution only increases the incoming norm in (2).

This does not estimate the old weighted side norm by an unweighted flux. In the one-way coordinates, its characteristic size is

$$
\mathcal Y_h(u)^2
\sim\int t^{-2}\|\Gamma w(t)\|^2\,dt,
\tag{19}
$$

whereas the side current (10) has only one inverse power of \(t\). Even on covered face subcaps, controlling the former from the latter requires an additional time moment. Padding outside the oriented faces remains a separate observation.

Nor does (2) construct a complete exterior return map or a lower singular-value bound for
\(\mathcal G_\lambda=[Q_\lambda;\,I-\mathcal W_\lambda T_\lambda]\).
A norm balance does not identify the phases of the full incoming data, and outgoing side flux may feed another exterior region or return later. The needed capture of an arbitrary source by the launch cap is also unproved.

The completed result is a full-dimensional, source-specific forced side observation at the required amplitude accuracy. It shows precisely why a completion supported only along the planar tail cannot carry nonzero entry flux to its minimal endpoint while simultaneously having negligible residual and negligible outgoing side current. It does not supply a global spectral conclusion.
