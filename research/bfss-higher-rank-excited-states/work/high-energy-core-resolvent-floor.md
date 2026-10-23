# High energy core resolvent floor

Date: 2026-10-23. Batch: 082. The accepted compact squeezed quasimodes force a scaled localized resolvent of size at least \(h^{-4/3}\) at imaginary height of order \(h^{4/3}\). They also force a positive finite-height observation and a quantitative local return interval. In original BFSS units the quasimode residual and the critical absolute height are bounded, and the resulting resolvent lower bound is of order one. These conclusions distinguish a genuine obstruction to an energy-uniform nontrapping estimate from a statement about point spectrum.

The research [entry](../ENTRY.md) was read in full. The inputs are the actual compact vectors in [squeezed quantum core](squeezed-quantum-core.md), equations (1)--(2), and, for comparison, [polynomial-time core quasimode](polynomial-time-core-quasimode.md), equations (1)--(3). Their unchanged constructions are accepted and are not audited here. The exact dilation and the distinction from the Hermitian matching kernel are those of [stationary high-energy observation](stationary-high-energy-observation.md). The new deductions await independent review.

## Exact sector and scale

Work first in the physical gauge-singlet ordinary Spin(9) type \(\lambda_0=(6,6,6,0)\) with canonical conjugation sign minus. The accepted squeezed construction supplies a sequence \(h_j\downarrow0\) and unit vectors \(u_j\in C_c^\infty\) in this exact sector such that

\[
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F,
\qquad
\delta_h:=\|(P_h-1)u_h\|\le\Delta_h:=C h^{4/3}.
\tag{1}
\]

Here and below \(h\) ranges over this sequence; no all-small-\(h\) existence claim is made. The constant \(C\ge1\) is fixed after enlarging the accepted residual constant. All supports lie in one fixed compact set \(K\) in the scaled configuration variable \(x\).

Choose one smooth gauge-, rotation-, and conjugation-invariant multiplication cutoff \(0\le\chi\le1\), equal to one on a neighborhood of \(K\). Because \(P_h\) is a local differential operator,

\[
\chi u_h=u_h,
\qquad
\chi(P_h-1)u_h=(P_h-1)u_h.
\tag{2}
\]

Thus both the vector and its actual \(L^2\) residual are captured exactly. A larger spatial observation with the same value one on \(K\) has the same consequences. No assumption that this compact observation captures every possible eigenstate is made.

Let \(E=h^{-4/3}\), and let \(\mathcal D_E\) be the unitary dilation from scaled to original coordinates, \(X=E^{1/4}x\). The exact identities are

\[
\mathcal D_E^*H_3\mathcal D_E=E P_h,
\qquad
\widetilde u_h=\mathcal D_Eu_h,
\qquad
\chi_E=\mathcal D_E\chi\mathcal D_E^*.
\tag{3}
\]

The physical cutoff \(\chi_E\) has radius of order \(E^{1/4}\). The dilation preserves the exact gauge, angular, and conjugation sector, and

\[
\|(H_3-E)\widetilde u_h\|=E\delta_h\le C.
\tag{4}
\]

This bounded residual is not assumed to tend to zero.

## Localized resolvent lower bound

For every \(\eta>0\), the actual self-adjoint resolvent satisfies

\[
\boxed{
\|\chi(P_h-1-i\eta)^{-1}\chi\|
\ge\frac1{\sqrt{\delta_h^2+\eta^2}}
\ge\frac1{\sqrt{C^2h^{8/3}+\eta^2}}.
}
\tag{5}
\]

To prove it, set \(f_h=(P_h-1-i\eta)u_h\). Equation (2) gives \(\chi f_h=f_h\), while the resolvent equation gives \(\chi(P_h-1-i\eta)^{-1}\chi f_h=u_h\). Self-adjointness makes \(\langle u_h,(P_h-1)u_h\rangle\) real, so

\[
\|f_h\|^2=\delta_h^2+\eta^2.
\]

Dividing the exact reconstructed norm by \(\|f_h\|\) proves (5). There is no outgoing boundary limit, radiation-space projection, or assumed absence of embedded eigenvalues in this argument. Positive imaginary part is enough.

At each fixed \(a>0\), (5) gives

\[
\|\chi(P_h-1-i a h^{4/3})^{-1}\chi\|
\ge\frac{h^{-4/3}}{\sqrt{C^2+a^2}}.
\tag{6}
\]

Consequently no uniform estimate \(O(h^{-\beta})\), with \(\beta<4/3\), can hold on an imaginary-height region that contains \(\eta=a h^{4/3}\) along the accepted sequence. In particular, \(O(h^{-1})\), \(O(h^{-1}|\log h|^m)\) for fixed \(m\), and every loss \(o(h^{-4/3})\) are ruled out on such a region. Loss \(O(h^{-4/3})\), or a larger loss, remains compatible with this lower bound. Compatibility is not an upper-bound theorem.

The height qualification is essential. If an estimate is required only for \(\eta\ge c h\), the elementary global resolvent bound \(\|(P_h-1-i\eta)^{-1}\|\le\eta^{-1}\) already gives \(O(h^{-1})\). That restricted statement is consistent with (5). The obstruction is to continuing the same loss into the much thinner region \(\eta=O(h^{4/3})\), including any limiting absorption estimate uniform there.

For an exterior detector \(B_h\) that vanishes on \(K\), the same compact vector rules out

\[
\|u\|\le C_0\bigl(\|B_hu\|+a_h\|(P_h-1)u\|\bigr)
\quad\text{whenever}\quad a_h=o(h^{-4/3}).
\tag{7}
\]

This remains an unrestricted-test-vector obstruction. The vector \(u_h\) has not been placed in the exact Hermitian matching kernel, so (7) says nothing by itself about an estimate restricted to that kernel.

## Positive finite height observation

The positive observation associated with the same original scaled operator is

\[
\mathcal B_h(\eta)
=\chi\frac{\eta^2}{(P_h-1)^2+\eta^2}\chi.
\tag{8}
\]

Its norm has the stronger near-unit information

\[
\boxed{
\|\mathcal B_h(\eta)\|
\ge\frac{\eta^2}{\delta_h^2+\eta^2}
\ge\frac{\eta^2}{C^2h^{8/3}+\eta^2}.
}
\tag{9}
\]

Indeed the spectral probability measure of \(u_h\) for \(P_h-1\) has second moment \(\delta_h^2\). The function \(y\mapsto\eta^2/(y+\eta^2)\) is convex on \([0,\infty)\). Jensen's inequality, applied to \(y=(\lambda-1)^2\), gives (9). This proves the bound at the exact quasimode center; no energy averaging or displacement to a nearby center is needed.

If \(\eta/h^{4/3}\to\infty\), (9) tends to one. If \(\eta=a h^{4/3}\), it gives the fixed positive floor \(a^2/(C^2+a^2)\). If \(\eta/h^{4/3}\to0\), the lower bound can tend to zero and does not itself obstruct a sufficiently fine observation.

In particular, if an exclusion argument using this cutoff or a larger one has a justified point-capture threshold \(0<\kappa_h<1\), then a necessary condition for the finite-height test \(\|\mathcal B_h(\eta)\|<\kappa_h\) is

\[
\boxed{
\eta<C h^{4/3}\sqrt{\frac{\kappa_h}{1-\kappa_h}}.
}
\tag{10}
\]

No such capture threshold for this compact core alone is supplied by the quasimodes. Equation (10) is a necessary condition for any proposed test with an independently established threshold; it is not an eigenvalue exclusion.

## Absolute and relative height

Write \(\zeta>0\) for the imaginary height in original BFSS energy units. It is related to the scaled relative height by

\[
\eta=\zeta/E=h^{4/3}\zeta.
\tag{11}
\]

Dilation of (5) and (9) gives

\[
\boxed{
\|\chi_E(H_3-E-i\zeta)^{-1}\chi_E\|
\ge\frac1{\sqrt{C^2+\zeta^2}},
}
\tag{12}
\]

\[
\boxed{
\left\|\chi_E\frac{\zeta^2}{(H_3-E)^2+\zeta^2}\chi_E\right\|
\ge\frac{\zeta^2}{C^2+\zeta^2}.
}
\tag{13}
\]

Thus, at any fixed positive absolute height \(\zeta\), the localized resolvent cannot decay to zero as \(E\to\infty\) along this sequence. A scaled loss \(h^{-\beta}\) corresponds to the physical upper scale

\[
E^{-1}h^{-\beta}=E^{-1+3\beta/4}.
\tag{14}
\]

The nontrapping scale \(h^{-1}\) would therefore give \(E^{-1/4}\) in (12), contradicting its positive constant floor. The borderline loss \(h^{-4/3}\) gives order one and is compatible. A fixed physical compact cutoff is a different observation: it need not contain the dilated quasimodes, so (12) is asserted for \(\chi_E\), not for that unrelated fixed cutoff.

A scaled height \(\eta\asymp h\) corresponds to an absolute height \(\zeta\asymp h^{-1/3}=E^{1/4}\), which grows without bound. Equation (13) then tends to one. Calling that scaled height small must not be confused with resolving a fixed absolute energy interval.

In original units, (10) becomes simply

\[
\zeta<C\sqrt{\frac{\kappa_h}{1-\kappa_h}}.
\tag{15}
\]

For a capture constant bounded away from zero, this only requires a bounded sufficiently small absolute height. If the available capture constant tends to zero with energy, the necessary absolute height tends to zero at least at its square-root scale. The core quasimodes alone do not rule out that finer regime.

## Band return and residence

The compact residual also gives an actual unitary propagation estimate without a new nonlinear normal-form construction. Let

\[
U_h(\tau)=e^{-i\tau P_h/h},\qquad
G_h=\mathbf1_{[1/2,3/2]}(P_h).
\tag{16}
\]

Spectral calculus gives

\[
\|(U_h(\tau)-e^{-i\tau/h})u_h\|
\le|\tau|\delta_h/h,
\qquad
\|(1-G_h)u_h\|\le2\delta_h.
\tag{17}
\]

No domain beyond that of the accepted actual residual is required. Combining (2) and (17), the complete band-return kernel satisfies

\[
\boxed{
\|\chi U_h(\tau)G_h\chi\|
\ge1-2\Delta_h-|\tau|\Delta_h/h.
}
\tag{18}
\]

For \(\Delta_h\le1/16\), set

\[
\tau_h=\frac h{8\Delta_h}=\frac1{8C}h^{-1/3}.
\tag{19}
\]

Then the kernel norm in (18) is at least \(3/4\) throughout \(|\tau|\le\tau_h\). In particular, any integrable upper envelope for the complete band-return norm has total integral at least \(3h/(16\Delta_h)\), of order \(h^{-1/3}\). A uniform order-one bound on that integral in core semiclassical time is impossible for this observation and band.

The corresponding positive time-average is

\[
\mathcal M_{h,T}
=\frac1{2T}\int_{-T}^{T}
G_hU_h(\tau)^*\chi^2U_h(\tau)G_h\,d\tau.
\tag{20}
\]

Testing on the original unit vector \(u_h\) is legitimate even though it is only approximately band-limited: (18) was proved by estimating \(\chi U_h(\tau)G_hu_h\) itself. It gives

\[
\boxed{
\|\mathcal M_{h,T}\|
\ge\frac9{16}\min\left\{1,\frac h{8\Delta_hT}\right\}.
}
\tag{21}
\]

Thus, if an independently justified eigenstate capture threshold satisfies \(\kappa_h<9/16\), a passing time-average test necessarily requires

\[
T>\frac{9h}{128\Delta_h\kappa_h}
=\frac9{128C}\frac{h^{-1/3}}{\kappa_h}.
\tag{22}
\]

The time conversion is crucial. Original Schrödinger time \(s\) and the semiclassical core time \(\tau\) satisfy

\[
e^{-isH_3}\simeq e^{-isEP_h}
=U_h(\tau),\qquad
\tau=sEh=s h^{-1/3},\qquad s=h^{1/3}\tau.
\tag{23}
\]

Accordingly, (19) is only a fixed positive interval \(|s|\le1/(8C)\) in original time. The necessary original observation time from (22) is

\[
S>\frac9{128C\kappa_h}.
\tag{24}
\]

The squeezed family does not force an additional positive power of \(E\) in (24) when \(\kappa_h\) is fixed. It forces a constant physical residence interval and a \(\kappa_h^{-1}\) cost when a very small capture threshold is used.

This residence interval remains much shorter than the core-time distance of order \(h^{-1}\) to a vacuum-based channel interface at physical radius of order \(E\), as recorded in [high-energy radiation scale](high-energy-radiation-scale.md) and the stationary observation note. The residual estimate therefore does not provide propagation to that interface, all-time confinement, or a complete outgoing matching solution.

## Comparison with the polynomial construction

Using only the independently constructed compact family with

\[
\|(P_h-1)u_h\|\le C_\epsilon h^{1+\epsilon},
\qquad 0<\epsilon<1/8,
\tag{25}
\]

the same exact proofs give a scaled resolvent floor of order \(h^{-1-\epsilon}\) at height \(\eta\asymp h^{1+\epsilon}\). Thus that family rules out every loss \(h^{-\beta}\) with \(\beta<9/8\), after choosing one fixed \(\epsilon\) with \(\beta<1+\epsilon<9/8\). It does not by itself reach \(\beta=9/8\). Its physical residual and critical absolute height are of order \(E^{1/4-3\epsilon/4}\), and its physical resolvent floor is of order \(E^{-1/4+3\epsilon/4}\).

The squeezed input improves these statements to the borderline \(4/3\) and a bounded physical residual. This improvement does not mean that its residual vanishes, and neither construction proves a resonance or an exact point eigenvalue. All lower bounds remain within the specified fixed symmetry sector and therefore also obstruct a uniform estimate on the full physical space. An estimate restricted to another sector, to a deliberately reduced resolvent, or to the exact Hermitian matching range requires its own argument.

## Remaining estimate

The direct finite-height and return criteria in [finite height return observation](su3-finite-height-return-observation.md) can be used at high energy only after retaining this core floor. An argument that assumes an energy-uniform nontrapping \(h^{-1}\) loss down to relative height \(h^{4/3}\), or that treats fixed scaled height \(h\) as fixed absolute resolution, is incompatible with the accepted actual quasimodes.

The estimates leave room for a localized upper bound with loss \(h^{-4/3}\) or worse, for substantially finer absolute spectral resolution, and for observations controlled specifically on genuine globally matched fields. Establishing one of those statements still requires an upper estimate on the actual operator. No such upper estimate is inferred from the lower bounds, and the original higher-rank positive-point-spectrum assertion remains unresolved.
