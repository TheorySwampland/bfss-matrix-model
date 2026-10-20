# Spectator asinh return current

Date: 2026-10-20. Batch: 069. Status: an actual negative-cone packet test of the signed asinh term, together with a finite-flow boundary-current identity and its endpoint mismatch. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [weighted asinh calculus](spectator-weighted-asinh-functional-calculus.md), [actual quantum rest entry](spectator-quantum-rest-entry.md), [strict occupied cone](spectator-selected-return-cone.md), and [full thin-section quantization](spectator-thin-section-quantum-return.md). No earlier certificate, divided-difference proof, or unitarity calculation is rerun.

All forty-five configuration variables and the full Clifford and physical coefficient fiber remain present. The result concerns a covered actual finite flight. It neither constructs global stationary data nor identifies an uncovered flight with an external return.

## Result

Use the notation of the weighted asinh estimate:

$$
H=|b|^2+|hD_b|^2,\qquad
Q=\chi\widehat Q\chi,\qquad
\Gamma=(I-\chi^2)^{1/2},
$$

$$
g=(Q^2+M^2h^2)^{-1/4},\qquad
A=\frac{\operatorname{arsinh}(Q/(Mh))}{L},
\qquad
L=\operatorname{arsinh}\frac{C_QR^2}{Mh},
\tag{1}
$$

where \(M\) is the fixed sufficiently large constant already permitted there. Take

$$
r=\epsilon_0h^{1/6},\qquad
\theta=\frac h{r^2},\qquad
R=\frac{\kappa}{\sqrt{\log(1/h)}}.
\tag{2}
$$

The actual negative-cone packets from rest entry can be placed strictly inside the occupied and radius-\(R\) cutoff plateaus. Let \(v_h\) be a normalized, properly localized Poisson beam with a fixed smooth longitudinal envelope on a covered finite part of this flight. Then

$$
\boxed{
\begin{aligned}
\langle gv_h,T_\chi gv_h\rangle
&=-\int 2\sigma\Omega(z_h(t))\,d\nu(t)+o(1),\\
\|H^{1/2}\Gamma gv_h\|^2
+|\langle gv_h,D_\chi gv_h\rangle|
&=O_N(h^N)
\end{aligned}
}
\tag{3}
$$

for every fixed \(N\). Here \(\nu\) is the normalized longitudinal density of the beam, and

$$
T_\chi=\chi\,\sigma\{\Omega^w,\widehat Q\}\chi,
$$

$$
D_\chi=
\frac ih[P_0,\chi]\widehat Q\chi
+\frac ih\chi\widehat Q[P_0,\chi]
\tag{4}
$$

are exactly the signed term and cutoff commutator of the accepted estimate. The occupied compact set has \(\Omega\ge\Omega_->0\). Thus the first line of (3) is bounded above by a fixed negative constant for small \(h\).

This proves that the signed term cannot be estimated as a vanishing weighted collar defect, even on actual physical finite-flight data. Multiplication by \(h/L\) gives its full \(h/\log(1/h)\) contribution. The assertion does not say that every possible unshifted escape estimate fails; it identifies a term which the present estimate must balance.

For the associated flux-normalized section packets, the asinh endpoint current has the asymptotic formula

$$
\mathcal A_h(t)
=-\frac1L\log\frac{2|q_h(t)|}{Mh}
+O\!\left(\frac{\sqrt\theta}{L}\right),
\tag{5}
$$

where \(q_h(t)\) is the actual cone form at the packet center. Consequently,

$$
\mathcal A_h(T)-\mathcal A_h(0)
=-\frac1L\log\frac{|q_h(T)|}{|q_h(0)|}
+o(1/L).
\tag{6}
$$

The integrating factor which removes the signed drift changes this endpoint current by

$$
\boxed{
\widetilde{\mathcal A}_h(T)-\mathcal A_h(T)
=\frac1L\int_0^T2\sigma\Omega(z_h(t))\,dt+o(1/L).
}
\tag{7}
$$

Thus removing the signed term transfers its contribution to the endpoint comparison. Formula (7) is a packet asymptotic for the actual covered flight, rather than a commuting-operator assertion for arbitrary states.

## Actual negative-cone center

The accepted rest-entry construction supplies regular physical characteristic centers with

$$
\Pi_u(z_h(t))\zeta_b(t)=O(r^3),\qquad
|\Pi_F(z_h(t))\zeta_b(t)|\asymp r,
\qquad F=E^s\oplus E^0,
\tag{8}
$$

uniformly on a fixed flight interval. Its small fixed perpendicular amplitude is included in the constants. All complementary normal variables are \(O(r)\). The construction restores the scalar and charge constraints by an occupied correction \(O(r^2)\); it retains the generic physical coefficient space.

The strict cone form has no cross term between its invariant \(E^u\) and \(F\) components. It is positive definite on \(E^u\) and negative definite on \(F\). Equation (8) therefore gives fixed \(c,C>0\) such that

$$
-Cr^2\le q_h(t)
=q(z_h(t),\zeta_b(t))
\le-cr^2<0.
\tag{9}
$$

This uses the actual homogeneous perpendicular equation. The \(O(r^2)\) perturbation of its coefficients multiplies \(O(r)\) data and creates only \(O(r^3)\) selected expanding displacement on a fixed interval. The actual \(b^4\), \(b^2c^2\), occupied feedback, and complementary dynamics have not been removed.

Choose a covered finite segment with its full caps inside the plateaus of \(\chi\). The segment may be the actual annular entry or its established common-section continuation. When a full first-return continuation is used, its existence and coverage are required as in the accepted rest-entry note. A radius crossing alone does not establish that identification.

The actual Poisson transfer of a full 44-variable coherent section packet gives transverse widths \(O(\sqrt\theta)\) in the scaled calculus. Normal widths are \(O(\sqrt h)\). The full Hermitian Clifford transport is retained. The physical equivariant packet construction already used for rest entry applies: the cone form and the estimates in (8)–(9) are equivariant, so orbit-related packet charts give the same bounds after normalization.

## Spectral localization on this packet

The critical operator \(g(Q)\) is not generally pseudolocal. The reason it is controllable on the present family is the separate spectral gap (9).

Choose \(\psi\in C_c^\infty((-\infty,0))\) equal one on a neighborhood of the fixed interval containing \(q_h(t)/r^2\). The proper beam has semiclassical wavefront in that interval. Smooth functional calculus at the coarser scale \(r^2\), with parameter \(\theta=h/r^2\), gives

$$
(I-\psi(Q/r^2))v_h=O_N(\theta^N).
\tag{10}
$$

The statement also holds in any of the finitely many polynomial graph norms needed below, after fixed polynomial losses. One direct justification uses the Fourier representation of \(\psi\): the relevant \(Q\)-evolution times are \(O(h/r^2)=O(\theta)\), and its rapidly decreasing Fourier tail gives any required power of \(\theta\). On the local packet cap the rescaled symbol \(Q/r^2\) and its derivatives are uniform. The normal finite-Hermite range of the radius-\(R\) cutoff controls the polynomial weights on the complementary tail.

On the support of \(\psi\),

$$
g(Q)\psi(Q/r^2)
=r^{-1}F_h(Q/r^2),
$$

$$
F_h(s)=(s^2+M^2\theta^2)^{-1/4}\psi(s).
\tag{11}
$$

The functions \(F_h\) have uniformly bounded derivatives of every fixed order, since their support stays a fixed distance from zero. Hence the right side of (11) is an ordinary smooth functional calculus on this cap. The complementary term is harmless by (10), despite the global bound \(\|g\|=(Mh)^{-1/2}\). Taking the order in (10) sufficiently large absorbs this bound, the normal oscillator weight, and the fixed powers of \(r^{-1}\).

The same argument applies to the normalized asinh function after subtracting its constant leading term. It never replaces a general critical-scale functional calculus by a local symbol.

The plateaus contain the full packet cap with a fixed occupied margin, while \(r/R\to0\). Applying (11) therefore leaves the packet inside those plateaus to arbitrary order. This proves

$$
\Gamma gv_h=O_N(h^N)
\tag{12}
$$

in the \(H^{1/2}\) graph norm. The proper cutoff commutator \(D_\chi\) is negligible on the same family. Its fixed polynomial operator losses are absorbed by increasing \(N\), which proves the second line of (3).

On the negative cap, the principal scalar symbol of \(gT_\chi g\) is

$$
\frac{2\sigma\Omega\,q}
{\sqrt{q^2+M^2h^2}}
=-2\sigma\Omega+O(\theta^2).
\tag{13}
$$

The smooth scaled calculus in (11) and the packet width give the first line of (3), with an \(O(\sqrt\theta)\) error for the usual coherent family. No Clifford polarization is used in this calculation.

## Endpoint weight

The inherited positive-flux trace is used at both ends. On the negative spectral cap, (11) turns the observable into a smooth scalar symbol in the uniform section calculus. Its flux-current representative therefore has principal symbol \(\operatorname{arsinh}(q/(Mh))/L\); the composition and flux-normalization corrections on these packets are \(O(\theta/L)\). In particular the vanishing physical section speed of order \(r\) is already included in the accepted flux normalization.

For \(q\) satisfying (9),

$$
\operatorname{arsinh}(q/(Mh))
=-\log\frac{2|q|}{Mh}+O(\theta^2).
\tag{14}
$$

Packet averaging adds \(O(\sqrt\theta)\), which proves (5)–(6). The leading common endpoint value is

$$
-\frac{\log(r^2/h)}L=-\frac23+o(1)
\tag{15}
$$

at the scales (2). It cancels in the endpoint difference; the remaining boundary current has size \(1/L\).

Let

$$
a_h(t)=2\sigma\Omega(z_h(t)),\qquad
\alpha_h(t)=
\exp\!\left(-\int_0^t a_h(s)\,ds\right).
\tag{16}
$$

Both \(\alpha_h\) and its reciprocal stay bounded on the fixed flight. For negative \(q_h(t)\), (14) gives

$$
\operatorname{arsinh}(\alpha_h(t)q_h(t)/(Mh))
-\operatorname{arsinh}(q_h(t)/(Mh))
=-\log\alpha_h(t)+O(\theta^2).
\tag{17}
$$

This proves (7), including the \(o(1/L)\) packet error.

The scalar drift identity makes the same balance explicit:

$$
\frac{H_pq-a_hq}{|q|}
=a_h-\frac d{dt}\log|q|.
\tag{18}
$$

The accepted shifted inequality makes the left side positive on this flight. Its integral is

$$
\int_0^T a_h(t)\,dt
-\log\frac{|q_h(T)|}{|q_h(0)|}.
\tag{19}
$$

Thus the positive shifted bulk expression consists of the original endpoint change and the additional term in (7). It does not imply that the original endpoint change alone has the same positive lower bound.

## Moving cutoff identity

There is also an exact operator explanation of the boundary balance. Work in the accepted local first-order flux model on the full 44-variable section space and full internal fiber. Let its actual finite evolution satisfy

$$
\partial_tU_t=-\frac ihK_tU_t,\qquad U_0=I,
$$

$$
\nabla_t B=\partial_tB+\frac ih[K_t,B].
\tag{20}
$$

These are local finite-flow objects. Proper-cutoff and reduction errors remain in the source; no global realization of the original Hamiltonian is introduced.

For a transported bounded cutoff

$$
\chi_t=U_t\chi_0U_t^*,
\tag{21}
$$

one has \(\nabla_t\chi_t=0\). If \(q_t\) is a bounded selfadjoint observable family in this model and \(Q_t=\chi_tq_t\chi_t\), then

$$
\nabla_tQ_t=\chi_t(\nabla_tq_t)\chi_t.
\tag{22}
$$

For fixed \(\epsilon=Mh\) and fixed \(L\), the exact chain rule is

$$
\nabla_t\frac{\Phi_\epsilon(Q_t)}L
=\frac1L\mathcal T_{\Phi_\epsilon^{[1]}}^{Q_t}
\bigl(\chi_t(\nabla_tq_t)\chi_t\bigr).
\tag{23}
$$

Thus the moving-cutoff derivative cancels its cutoff commutator before the critical functional calculus is applied. This uses the accepted divided-difference identity, not a positivity assumption for that map.

The homogeneous boundary identity is

$$
U_T^*A_TU_T-A_0
=\int_0^T U_t^*(\nabla_tA_t)U_t\,dt.
\tag{24}
$$

For an inhomogeneous solution of

$$
(-ih\partial_t+K_t)w=f,
$$

the corresponding expectation identity has an error bounded by

$$
\frac2h\int_0^T\|f(t)\|\,\|w(t)\|\,dt,
\tag{25}
$$

when \(\|A_t\|\le1\). The actual local source, including proper-cutoff commutators, belongs in \(f\).

Equations (22)–(24) are statements about consistently chosen observable families in the first-order model. They do not assert that Poisson compression commutes with nonlinear functional calculus for arbitrary raw observables. The inherited physical current must be used in such a comparison. On the negative packet cap this comparison is justified by the smooth calculus (11), as used in (5).

Transporting the cutoff does not by itself remove the weighted defect. With

$$
H_t=U_tH_0U_t^*,\qquad
\Gamma_t=U_t\Gamma_0U_t^*,
$$

$$
\widehat Q_t=U_t^*Q_tU_t,\qquad
\widehat g_t=(\widehat Q_t^2+M^2h^2)^{-1/4},
$$

one has exactly

$$
\|H_t^{1/2}\Gamma_tg_tU_ta\|^2
=\|H_0^{1/2}\Gamma_0\widehat g_ta\|^2.
\tag{26}
$$

Even \(\Gamma_0a=0\) does not imply that the right side vanishes. The smallness in (3) used the additional negative spectral localization. If \(Q_t\) itself is fully transported, then \(\nabla_tQ_t=0\) and its entire asinh drift also vanishes.

## Shift removal and endpoint mismatch

For completeness, the noncommuting version of the integrating factor is also exact. Let \(\Omega_t\) be the bounded selfadjoint occupied-frequency representative in the local model and solve

$$
\nabla_tG_t=-\sigma\Omega_tG_t,\qquad G_0=I.
\tag{27}
$$

In the interaction picture this is an ordinary bounded-operator evolution. On a fixed flight,

$$
\|G_t^{\pm1}\|
\le\exp\!\left(\sigma\int_0^t\|\Omega_s\|\,ds\right).
\tag{28}
$$

Writing \(C_t=\nabla_tq_t-\sigma\{\Omega_t,q_t\}\), one obtains

$$
\nabla_t(G_t^*q_tG_t)=G_t^*C_tG_t.
\tag{29}
$$

The order

$$
\widetilde Q_t=\chi_tG_t^*q_tG_t\chi_t
\tag{30}
$$

then gives \(\nabla_t\widetilde Q_t=\chi_tG_t^*C_tG_t\chi_t\), without assuming that \(\chi_t\), \(G_t\), and \(\Omega_t\) commute.

Define \(\widetilde A_t=\Phi_\epsilon(\widetilde Q_t)/L\), retaining a common fixed normalization. Its endpoint comparison is

$$
\begin{aligned}
U_T^*A_TU_T-A_0
={}&U_T^*\widetilde A_TU_T-A_0\\
&-U_T^*(\widetilde A_T-A_T)U_T.
\end{aligned}
\tag{31}
$$

No sign or commuting-operator norm bound is assigned to the last term. On the actual negative-cone packets, the scalar principal transport of \(G_t\) is \(\alpha_h(t)^{1/2}\), so (17) gives precisely the positive mismatch (7). Removing the signed shift from the transported bulk form therefore does not remove its contribution from the original boundary comparison.

## Source and limitation

Take the actual Poisson beam with a nonzero fixed smooth longitudinal cutoff \(\eta\), and then a proper physical cutoff. The resulting \(v_h\) belongs to the inherited minimal graph domain. In the flow model its source contains

$$
\frac h i\,\eta'(t)K a_h,
\tag{32}
$$

in addition to the explicitly retained proper-cutoff and microlocal remainders. Its norm is of order \(h\) for a fixed envelope. This is not an \(o(h^{4/3})\) stationary approximate eigenfamily.

All identities extend from the inherited compact smooth core by the same localized graph closure as the accepted asinh estimate. The weighted forms in (3) are evaluated only on these properly localized beams. No raw oscillator form is assigned to arbitrary minimal-domain data without the required form regularity.

The new conclusion is the simultaneous behavior (3): actual physical negative-cone packets have negligible weighted cutoff defects and a non-negligible negative signed term. Moving the cutoff cancels its commutator but does not generally cancel its weighted defect. Removing the signed shift by congruence pays the endpoint mismatch (31), quantified by (7) on this family. Global stationary matching remains a separate problem.
