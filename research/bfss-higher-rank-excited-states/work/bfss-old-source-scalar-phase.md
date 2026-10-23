# BFSS old source scalar phase

Date: 2026-10-23. Batch: 092. The [entry](../ENTRY.md) and current status were reread. The inputs are the original [finite physical BFSS transfer](spectator-finite-bfss-normal-scale.md), the [full quartic tube](spectator-planar-nonlinear-attracting-tube.md), and the new [actual scalar tube](bfss-old-source-classical-tube.md). The old transferred trace, canonical gauge, action carrier and full coefficient are retained. No coefficient or trajectory is reevaluated. These deductions await independent review.

The scalar remainder can now be included in an actual BFSS classical continuation from the old entrance to a fixed sufficiently small normal radius. Its action correction is anchored to the old entrance phase and has size at most \(C\Delta^5\). The possibly large quotient \(\Delta^5/h\) is therefore a phase scale, not a norm-loss estimate. The full Clifford transport along the continued rays is unitary and admits a summable comparison that uses no eigenvector projection. This closes the classical support and scalar-action steps. A uniform physical quantum continuation of the old germ, with its complete tangential and fast-mode response and all source/rest terms, is still not proved.

## Actual energy reduction

Use the same finite canonical chart as the accepted transfer, with fast pair \( (\theta,I) \), old action \(I_0\), and all forty-five normal pairs \(Z=(Q,P)\). The complete bosonic group moment is zero at the scalar principal level. Set \(J=I-I_0\), \(E_0=h_0(I_0)\), and \(\omega_0=h_0'(I_0)>0\). The companion note proves the exact local form

$$
H=h_0(I)+H_4(Z)+D(\theta,I,Z),\qquad
D=R_6(\theta,Z)+J A(\theta,J,Z),
\tag{1}
$$

where \(R_6=O_{\mathrm w}(6)\) and \(A=O_{\mathrm w}(2)\), with uniform rescaled coefficient bounds. The normal weights are \(w(Q)=1,w(P)=2\). The term \(JA\) includes the allowed action times quadratic-normal coupling and remains in the exact Hamiltonian. No axial sixth coefficient or static cell is substituted for \(D\).

Let \(E=E_0+\epsilon_E\), with \( |\epsilon_E|\le C\delta_{\mathrm{in}}^4 \). On an annulus \(Z=\mathcal D_\delta z=(\delta q,\delta^2p)\), \(\delta\ge\delta_{\mathrm{in}}\), introduce the scalar homotopy

$$
H_s=h_0(I)+H_4(Z)+sD(\theta,I,Z),\qquad
H_s(\theta,I_{E,s}(\theta,Z),Z)=E,
\quad 0\le s\le1.
\tag{2}
$$

The positive action derivative and the exact energy equation give, uniformly in \(s,\theta\) and the compact normalized flight tube,

$$
J_{E,s}=O(\delta^4),\qquad
(H_s)_I=\omega_0+O(\delta^2)>0,\qquad
\partial_s I_{E,s}
=-\frac{D(\theta,I_{E,s},Z)}{(H_s)_I}
=O(\delta^6).
\tag{3}
$$

The reference root is \(I_{E,0}=h_0^{-1}(E-H_4)\); it is not replaced by an independently fixed fast action throughout the flight. For evolution in the monotone variable \(\theta\), the exact reduced Hamiltonian is

$$
K_{E,s}(\theta,Z)=-I_{E,s}(\theta,Z),\qquad
\partial_s K_{E,s}
=\frac{D(\theta,I_{E,s},Z)}{(H_s)_I}.
\tag{4}
$$

On every complete flight, \(d\theta=(H_s)_I\,dt_s\). Thus the action variation in (4) is precisely the original scalar remainder integrated in physical time, including the energy-dependent \(JA\) contribution. No fast dependence has been discarded.

The new companion proof gives, for every \(s\in[0,1]\), the actual normalized return estimate \(F_s-F_0=O(\delta^2)\). In the enlarged normal shape space, including the normalized scalar energy, the eighty-five stable directions obey \(\|v_{j+1}\|\le(7/8)\|v_j\|+C\delta_j^2\). The three orientation directions drift by at most \(C\delta_j^2\) per cycle. For a fixed sufficiently small \(\Delta>0\), the old entrance therefore reaches a port with \(\Delta\le\delta_N<17\Delta\), and

$$
8<\frac{\delta_{j+1}}{\delta_j}<17,\qquad
\sum_{j<N}\delta_j^2\le C\Delta^2,\qquad
T_N\asymp\delta_{\mathrm{in}}^{-1}.
\tag{5}
$$

This is the exact scalar BFSS flow in the fixed finite chart, rather than an indefinite continuation of its quartic truncation. The constants and the allowed positive \(\Delta\) are not numerically evaluated. Its full fast-angle map is not uniformly differentiable as \(\delta_{\mathrm{in}}\to0\).

## Entrance phase

Choose the original group-saturated incoming slow port in its existing finite atlas, or its local slice representative. Its conormal annihilates the compact group orbit, so changing only that normal covector preserves the complete zero classical moment. Write \( (\nu,p_\nu) \) for a local normal canonical pair and \( (y,\eta) \) for all tangential pairs. In particular \(\theta\) and its covector \(I\) belong to the tangential data. On the compact normalized entrance the accepted transversality gives \( |(H_0)_{p_\nu}|\ge c\delta_{\mathrm{in}}^2 \). Keep the old tangential phase, all \( (y,\eta) \), the action/Maslov carrier, and the complete coefficient. Solve the actual energy equation only for the normal root:

$$
H_s\bigl(\nu_{\mathrm{in}},y,
p_{\nu,s}(y,\eta),\eta\bigr)=E,
\qquad
p_{\nu,s}-p_{\nu,0}=O(\delta_{\mathrm{in}}^4).
\tag{6}
$$

The implicit-function estimate follows from the \(O(\delta_{\mathrm{in}}^6)\) energy defect divided by the transverse velocity of size \(\delta_{\mathrm{in}}^2\). Its normalized momentum change is \(O(\delta_{\mathrm{in}}^2)\), within the smaller padded tube used in (5). This is the outgoing characteristic root determined by the original trace, not a later independently selected packet.

It would be incorrect to keep every slow \(Z\), solve for a different \(I_E\), and call that the same tangential entrance phase: \(I\) is tangent to this port. The graph \(I=I_{E,s}\) in (2) is used to describe evolution after (6); it is not permission to alter the incoming fast covector. The same prescription applies in each mixed phase chart of the actual old germ, with its existing transition phases and coefficient incidence retained.

Let \(S_s\) denote the scalar Hamilton–Jacobi phase generated from this entrance. Its boundary value is fixed to the old phase, not independently normalized at the last port. In a local configuration chart,

$$
H_s(q,\partial_qS_s)=E,\qquad
S_s\big|_{\Sigma_{\mathrm{in}}}
=S_{\mathrm{old}}\big|_{\Sigma_{\mathrm{in}}},
\qquad
X_{H_s}(\partial_sS_s)=-D.
\tag{7}
$$

The final identity follows by differentiating the first equation at fixed \(q\). In a mixed chart the same identity follows after its endpoint Legendre transform. Consequently, along the \(s\)-dependent ray and at a fixed endpoint of that phase chart,

$$
\boxed{
\partial_sS_s(q_{\mathrm{out}})
=-\int_{\mathrm{in}}^{\mathrm{out}}
D(\theta(t_s),I(t_s),Z(t_s))\,dt_s
=-\int\partial_sK_{E,s}\,d\theta.
}
\tag{8}
$$

The incoming boundary term vanishes because the phase in (7) is held fixed. The formula also applies to local generating phases of the corresponding canonical relation when the old datum is a superposition rather than one configuration-space graph. Caustics require the usual phase atlas and its inherited Maslov transitions; no globally single-valued graph is asserted.

The fixed-endpoint and full-carrier qualifications in (8) matter. The bare actions of two trajectories ending at different fast angles include different \(I_0\theta\) terms. An \(O(\delta)\) change of the terminal fast angle can then create an \(O(\delta)\) carrier difference, despite the \(O(\delta^5)\) remainder action. Equations (7)–(8) compare the source-anchored phases in the same endpoint coordinates, retaining that carrier and the mixed endpoint terms. They do not subtract bare actions at mismatched endpoints or reset the fast phase.

## Summable action correction

On one annulus, \(D=O(\delta^6)\) and the physical flight time is \(O(\delta^{-1})\). Equation (8) therefore bounds its contribution to the action variation by \(C\delta^5\). For the homotopy of the full finite chain, use (5) uniformly in \(s\). Integration in \(s\) and summation over its annuli give the local phase-branch bound

$$
\boxed{
|S_1-S_0|\le C\sum_{j<N}\delta_j^5
\le C'\Delta^5.
}
\tag{9}
$$

This is a bound for the fixed-endpoint, source-anchored phase comparison wherever the corresponding mixed phase branches are defined. It is not a global bound on derivatives of the full return map. Its differential generates the accompanying displacement of the continued canonical relation; the actual support has the \(O(\Delta^2)\) normalized displacement in (5). A scalar phase correction alone on the unchanged old support would not incorporate that change of dynamics.

For real \(S_1-S_0\),

$$
\left|\exp\!\left(\frac{i(S_1-S_0)}h\right)\right|=1.
\tag{10}
$$

Thus the \(\Delta^5/h\) term in the earlier direct source comparison is no longer a candidate lower bound for norm loss. It was the cost of applying the scalar remainder to an uncorrected reference field. Equations (7)–(9) incorporate that remainder in the actual characteristic phase and support. They do not prove that every amplitude, quantization or cutoff error is small.

For the original scale \(\delta_{\mathrm{in}}=h^{1/3}L_h\), one can begin this construction within the established comparison range \(\delta_{\mathrm{in}}=o(h^{1/5})\). The old finite transfer then supplies the actual incoming trace with its existing error. All its tangential components and any entrance forcing remain. The phase boundary condition in (7) neither removes that forcing nor promotes the old approximate physical germ to an exact homogeneous one.

## Complete matrix along the ray

The accepted periodic unitary preparation removes the orbit matrix transport and puts the complete first normal matrix coefficient in its weight-one form \(\mathcal B_1(Z)\). It preserves the fixed gauge-singlet ordinary type and conjugation/half-return incidence. After the complete physical moment is placed by its fixed-sector identity, its remaining Hermitian matrix coefficient has size \(O(\delta^2)\); action corrections \(J=O(\delta^4)\) satisfy the same bound. These are the matrix and connection parts of the accepted \(h\delta^2\) remainder. Scalar ordering and tangential operator remainders are not all finite matrices and are not included in the following ray statement.

In the positive flux frame along an actual scalar ray \(\gamma\), retain every finite Clifford component and its connection. Its leading matrix transport solves

$$
\frac{d\Gamma}{dt}
=-i\bigl(\mathcal B_1(Z(t))
+\mathcal C_2(\theta(t),I(t),Z(t))\bigr)\Gamma,
\qquad
\Gamma(t_{\mathrm{in}})=\mathbf1,
\quad
\mathcal C_2^*=\mathcal C_2,\quad
\|\mathcal C_2\|\le C\delta^2.
\tag{11}
$$

The expression includes any Hermitian connection term from that frame. It is equivalent to the time-ordered full matrix transport in the original physical frame. Let \(\Gamma_1^\gamma\) be the transport of \(\mathcal B_1\) along the **same actual ray**, with the same initial identity. Duhamel's formula and the unitarity of both factors give

$$
\Gamma^*\Gamma=\mathbf1,\qquad
\|\Gamma-\Gamma_1^\gamma\|
\le\int\|\mathcal C_2\|\,dt
\le C\sum_{j<N}\delta_j
\le C'\Delta.
\tag{12}
$$

No commutation between the matrices at different times is required. This comparison does not replace the actual ray by the old quartic ray; an accumulated orientation change would require its own comparison. It also does not replace the full transported coefficient by the initially selected intertwiner or an instantaneous eigenvector. Full matrix mixing is kept. For fixed small \(\Delta\), the right side of (12) is small by choosing that radius, not necessarily vanishing as \(h\to0\). One can instead retain the exact matrix (11) without taking this comparison error.

Equations (11)–(12) are finite-dimensional ray transport. They do not estimate the complete tangential pseudodifferential evolution, diffraction, fast-action complement, or the operator error of a growing sequence of physical Poisson pieces. In particular the fixed-representation moment identity still includes the normal orbital term; setting the bosonic quantum charge to zero would be incorrect.

## Remaining quantum bridge

The old trace and its source determine the required physical continuation. On the entrance collar, a correct construction must use that entire trace and forcing, then follow the actual phase and support above. Simply solving a homogeneous problem with a replacement coefficient and declaring agreement of its classical center is insufficient. Even matching the trace requires retention of the actual normal-root factorization and its full matrix correction; a scalar root alone does not give quantum matching.

The original compact finite Poisson construction can be applied on fixed finite pieces, but its prior estimates cannot be imported uniformly into the present \(h\)-dependent chain. The first annulus shrinks, its total duration grows as \(\delta_{\mathrm{in}}^{-1}\), the fast angle has singular derivatives, and the old shrinking reference apertures do not automatically contain the displaced actual support. The new classical estimate is \(C^0\) in the normalized shape and does not supply the full anisotropic symbol estimates needed to control quantization, transformed fast derivatives and proper physical reconstruction.

Any such construction must retain all outputs. If \(a_h\) is the unchanged incoming trace and \(b_{\mathrm{sel}},b_{\mathrm{rest}}\) are a complete positive-current partition of an actual outgoing trace, its desired conservation statement has the form

$$
\|b_{\mathrm{sel}}\|^2+\|b_{\mathrm{rest}}\|^2
=\|a_h\|^2+\text{retained source work}+o(1).
\tag{13}
$$

Neither a nonzero selected output nor the \(o(1)\) term in (13) is proved here. A fixed classical support theorem and unitary Clifford transport do not by themselves control the discarded trace or the scalar differential cutoff source. The physical endpoint cut still produces its actual current; it is not removed by a real action correction.

The strongest new result is the actual all-normal classical bridge, together with its entrance-anchored \(O(\Delta^5)\) action correction and complete unitary matrix along each ray. The unresolved step is a uniform same-source physical quantum implementation on that bridge. No occupied core reinjection, fixed-aperture containment, minimal-domain conclusion or spectral conclusion follows from this batch.

The [new symbolic check](bfss-old-source-scalar-phase.py) and its [record](bfss-old-source-scalar-phase.json) concern only the implicit-energy, entrance-root, action and geometric-summation identities used here. They contain no old coefficient evaluation or trajectory computation.
