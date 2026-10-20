# Spectator mesoscopic quantum cone barrier

Date: 2026-10-20. Batch: 066. Status: an actual local quantum bound against selected outgoing-to-incoming transfer through the retained mesoscopic region, with explicit residual and lateral source; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [weighted actual cone and mesoscopic geometry](spectator-mesoscopic-incoming-localization.md), [selected boundary form](spectator-selected-boundary-flux.md), and [compatible full-section current](spectator-logarithmic-return-leakage.md#one-compatible-section-observable). No unchanged certificate or coefficient is recomputed.

The operator is the full

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3},
\qquad \zeta\in\mathbb R,
\tag{1}
$$

on its inherited minimal graph domain. All 45 configuration variables and the complete Clifford and intertwiner fiber remain present. The construction uses a scalar bounded observable, not a scalar quantum invariant subspace.

## Result

Write the occupied variable as \(z\), the complete perpendicular phase variable as \(\xi_b=(b,p_b)\in\mathbb R^{60}\), and all normal variables as \(y=(\xi_b,c,p_c)\). Fix the compact occupied neighborhoods and weighted form \(q_\rho(z,\xi_b)\) from the companion geometry note. Set

$$
r=\epsilon h^{1/6},\qquad
\theta=\frac h{r^2},\qquad
\ell_h=\log(1/h),\qquad
R_h=\frac{\eta}{\sqrt{\ell_h}},
\tag{2}
$$

with fixed permitted \(\epsilon,\eta>0\).

Let \(\Pi_+\) be a smooth outgoing section cutoff with a fixed positive-cone margin, containing the bounded actual selected outgoing face of the companion note. Let \(\Pi_-\) be a smooth incoming section cutoff with a fixed negative-cone margin, in particular supported in

$$
|\Xi|\ge c_\Xi r,\qquad |X|\le d_\rho r,
\qquad q_\rho\le-a_\rho r^2.
\tag{3}
$$

The section spaces retain all 44 tangential configuration variables and the full inherited fiber. Consider an actual local excursion channel \(\mathcal T_h\), assembled from uniformly bounded-time, uniformly transverse Poisson transfers, with total flight time

$$
0\le T_h\le C\ell_h.
\tag{4}
$$

Its whole retained propagation region is required to lie in the certified occupied neighborhood and \(|y|<R_h\). Normal and occupied lateral cutoff sources are either absent on the retained local solution or kept explicitly below. This is a hypothesis on the propagation channel, not a conclusion about every exterior branch.

For its homogeneous component with no lateral injection,

$$
\boxed{
\|\Pi_-\mathcal T_h\Pi_+\|
\le C\sqrt{\theta(1+T_h)}
=O\!\left(h^{1/3}\sqrt{\ell_h}\right).
}
\tag{5}
$$

The statement covers every complementary normal direction in the retained region. It does not require spin-three stability, a small middle perpendicular component along the flight, or an estimate comparing the actual propagator with its quadratic approximation.

For a local inhomogeneous solution, the corresponding trace estimate is

$$
\boxed{
\|\Pi_-a_{\mathrm{out}}\|
\le C\sqrt{\theta(1+T_h)}\,\|a_{\mathrm{in}}\|
+\frac{C\sqrt{1+T_h}}h
\|f_{\mathrm{eff}}\|_{L^2(\mathrm{flight})},
}
\tag{6}
$$

up to arbitrarily high microlocal separation errors. Here \(f_{\mathrm{eff}}\) includes the physical residual and every nontransported lateral localization commutator. Additional incoming data on an omitted lateral section must likewise be included as a source; they are not bounded by the first term of (6).

The error in (5) is smaller than \(1/L\), where \(L=\log(K^2r^2/h)\):

$$
L\sqrt{\theta(1+T_h)}\longrightarrow0.
\tag{7}
$$

Thus a feedback map that actually factors through the positive outgoing cutoff, this retained excursion, and the negative incoming cutoff is perturbative after the accepted \(O(L)\) return inverse. No such factorization is asserted for all discarded incoming data.

## A bounded actual cone observable

The accepted full scalar inequality is

$$
H_pq_\rho
\ge 2\sigma\Omega(z)q_\rho+\delta_\rho|\xi_b|^2,
\qquad \delta_\rho>0,
\tag{8}
$$

throughout the fixed small normal neighborhood used here. The exact homogeneous perpendicular equation also gives

$$
n=|\xi_b|^2,\qquad |H_pn|\le C_b n.
\tag{9}
$$

For \(n>0\), put \(s=q_\rho/n\). On a sufficiently small fixed interval \(|s|\le s_0\), equations (8) and (9) imply

$$
H_ps
=\frac{H_pq_\rho-sH_pn}{n}
\ge\frac{\delta_\rho}{2}.
\tag{10}
$$

Choose smooth nondecreasing functions \(0\le f,g\le1\). Let \(f\) rise from zero to one inside \(0<s<s_0\). Choose a fixed \(a_*>0\) below the outgoing \(q_\rho/r^2\) margin, and let \(g(t)\) rise from zero to one inside \(a_*<t<2a_*\). Shrink \(s_0,a_*\), if necessary, so that \(f=g=1\) on an enlarged support of the outgoing cutoff. Define

$$
a_r(z,\xi_b)
=f\!\left(\frac{q_\rho(z,\xi_b)}{|\xi_b|^2}\right)
 g\!\left(\frac{q_\rho(z,\xi_b)}{r^2}\right).
\tag{11}
$$

The expression extends smoothly by zero near \(\xi_b=0\). It equals zero on the incoming negative cone. On the support of \(g'\), one has \(q_\rho>0\), so (8) gives \(H_pq_\rho>0\). On the support of \(f'\), (10) applies. Consequently

$$
0\le a_r\le1,\qquad
H_pa_r
=f'g\,H_ps+fg'\frac{H_pq_\rho}{r^2}\ge0.
\tag{12}
$$

This is an inequality for the actual nonlinear scalar Hamiltonian. It retains arbitrary \(c,p_c\) and middle perpendicular variables inside the certified normal radius.

The angular cutoff is essential. Wherever a derivative of (11) is nonzero, \(|\xi_b|\ge cr\), and the positive angular margin makes \(q_\rho\) comparable to \(|\xi_b|^2\) when the \(g\)-transition is active. Thus

$$
|\partial_z^\alpha\partial_{\xi_b}^{\gamma}a_r|
\le C_{\alpha\gamma}r^{-|\gamma|}.
\tag{13}
$$

The sharper bound \(C|\xi_b|^{-|\gamma|}\) is available away from the radial transition. There are no \(c,p_c\) derivatives. In particular, this observable does not use a heat-regularized logarithm near a selected quantum-scale zero; the old \(R_h^3/\sqrt h\) estimate is irrelevant to (11).

## Full quantum commutator

Let \(B_h=\operatorname{Op}^{\mathrm{AW}}_h(a_r)\) in the actual Cartesian phase coordinates, with a smooth extension outside the working occupied region. Anti-Wick quantization gives

$$
0\le B_h\le I.
\tag{14}
$$

The extension is used only to define a bounded operator. Every commutator assertion is properly localized where (8) holds. The observable acts in occupied and perpendicular variables and as the identity on the spin-three and internal fibers.

On a slightly smaller occupied and normal support,

$$
\boxed{
\frac ih[P_{h,\zeta},B_h]
\ge-C\left(\frac h{r^2}+\frac hr+\frac{h^2}{r^2}\right)I
\ge-C\theta I.
}
\tag{15}
$$

Arbitrarily high separated-support errors are understood after the proper phase sandwiches. The constants are uniform for \(R_h\) below the fixed certified radius.

To justify the scale in (15), compare the Weyl and anti-Wick forms of the nonnegative symbol \(H_pa_r\). The anti-Wick smoothing commutator costs \(Ch/r^2\), using (13), the smooth occupied coefficients, and the tangency \(\dot\xi_b=O(|\xi_b|)\). Equivalently, scaled sharp Gårding has parameter \(h/r^2\). The remaining scalar Moyal term can be bounded more precisely than by treating every third derivative independently.

The scalar kinetic term has no third derivative. The quartic potential is separately even in total \(b\) and in \(c\). A term in its third-order Moyal contraction with three \(b\)-derivatives is \(O(|b|)\); the corresponding third derivative of \(a_r\) is \(O(|\xi_b|^{-3})\). Their product is \(O(r^{-2})\). A contraction with two \(b\)-derivatives and one occupied derivative has only two singular derivatives of \(a_r\), again \(O(r^{-2})\). Contractions with fewer \(b\)-derivatives are smaller. A \(c\)-derivative would pair with a \(p_c\)-derivative of \(a_r\), which is zero. The normalized scalar Moyal remainder is therefore \(Ch^2/r^2\).

The full Clifford symbol is linear in the original configuration variables. Since \(a_r\) is scalar in that fiber, its leading matrix commutator is zero, and the remaining normalized commutator is bounded by \(Ch/r\). All Clifford components are retained. The real spectral shift commutes exactly.

No evolution derivative growing like \(e^{CT_h}\) occurs in these estimates. They are local inequalities for one fixed observable.

## Actual section current

Use the compatible weighted Green construction from batch 065, rather than an independently quantized endpoint symbol. On the thin section \(v=0\), let \(K_D\) be the actual local Dirichlet Poisson operator and set

$$
\mathcal N=-\operatorname{tr}(hD_vK_D),\qquad
\mathcal G=\frac{\mathcal N+\mathcal N^*}{2},\qquad
\Lambda=\mathcal G^{1/2}.
\tag{16}
$$

On a branch with \(|p_v|\asymp r\), \(\mathcal G\ge cr\) microlocally. The flux-normalized Poisson operator is \(K=K_D\Lambda^{-1}\). Define

$$
B_\Sigma
=\Lambda^{-1}
\frac{B_h\mathcal N+\mathcal N^*B_h}{2}
\Lambda^{-1}.
\tag{17}
$$

The observable (11) has no \(v,p_v\) dependence, so it is tangential to this section before energy elimination. Formula (17) is its exact symmetrized weighted current on the full 44-variable trace space. In the radius-\(r\) section calculus,

$$
B_\Sigma=B_h|_\Sigma+O(\theta),\qquad
-C\theta I\le B_\Sigma\le(1+C\theta)I.
\tag{18}
$$

Its commutator with a smooth radius-\(r\) section cutoff is \(O(\theta)\). These are ordinary smooth-symbol bounds, stronger than the critical logarithmic estimate needed for the previous \(A_\Sigma\). The factor \(r^{1/2}\) in \(\Lambda\) occurs on both sides of the flux normalization and cancels; no inverse power of the small physical velocity remains.

Other uniformly transverse local sections use the same Poisson/current definition after a local canonical flow box. Intermediate bounded-time pieces may use regular occupied flow boxes. A full excursion must have a specified uniformly controlled cover; the result does not assert such a cover for glancing or unspecified exterior data.

## One-way propagation without long-time Egorov

For clarity, first consider one bounded local flight. A bounded compact-phase Hermitian completion of the symbol may be used to prove its local evolution identity. This completion is an auxiliary operator on that compact phase patch, not a self-adjoint extension or a boundary condition for the physical minimal operator. Terms distinguishing it from the physical equation are included in the local source.

For

$$
(ih\partial_t-P_{h,\zeta})v=f_{\mathrm{eff}},
\tag{19}
$$

the weighted identity for \(I-B_h\), combined with (15), gives

$$
\begin{aligned}
\langle v(T),(I-B_h)v(T)\rangle
\le{}&
\langle v(0),(I-B_h)v(0)\rangle
+C\theta\int_0^T\|v(t)\|^2\,dt\\
&+\frac2h\int_0^T
\left|\langle f_{\mathrm{eff}}(t),(I-B_h)v(t)\rangle\right|dt.
\end{aligned}
\tag{20}
$$

The same identity on actual Poisson solutions is the weighted Green identity with endpoint current (17). Replacing the endpoint current by its positive-contraction representative incurs \(O(\theta)\) per bounded piece, by (18). Full Clifford transport is part of the Hermitian equation and of the flux pairing.

The outgoing cutoff lies where \(a_r=1\), while the negative incoming cutoff lies where \(a_r=0\), with fixed margins in the rescaled coordinates. Separated-support calculus therefore makes their incompatible endpoint terms arbitrarily high powers of \(\theta\). For a homogeneous local flight, (20) bounds its negative-cone output squared norm by \(C\theta\) times the input norm.

Now concatenate \(J\le C(1+T_h)\) actual bounded-time pieces. Their endpoint currents are restrictions of the same observable (17); exact interior currents cancel in the sum. Local errors add as \(CJ\theta\). Full flux unitarity bounds the intermediate homogeneous norm by the input norm, up to the retained cutoff losses and arbitrarily high construction errors. This yields

$$
\|\Pi_-\mathcal T_h\Pi_+a\|^2
\le C\theta(1+T_h)\|a\|^2,
\tag{21}
$$

which proves (5). Each commutator is estimated on a bounded local piece. No \(T_h\)-time symbol pullback and no Ehrenfest-time Egorov theorem are used.

Smooth contractions inserted at intermediate sections can be handled by the exact two-channel IMS identity used in [selected boundary flux](spectator-selected-boundary-flux.md#section-trace-and-cutoff-loss). Their loss is retained as loss of squared flux, and their smooth-symbol commutator error is \(O(\theta)\). This does not remove the source made by cutting off an actual solution laterally.

For a physical cutoff \(K_{\mathrm{loc}}\), the source in (19) is

$$
f_{\mathrm{eff}}
=K_{\mathrm{loc}}f+
\bigl([ih\partial_t,K_{\mathrm{loc}}]
-[P_{h,\zeta},K_{\mathrm{loc}}]\bigr)u.
\tag{22}
$$

For a stationary cutoff this reduces to the residual plus its spatial commutator, with the indicated sign convention. One may use a transported wide cutoff on a specified finite covered branch; otherwise its lateral term remains in (22). Small commutators with \(B_h\) do not imply that (22) is small.

Separate the local solution into its homogeneous and forced components. The actual local Poisson/Duhamel estimate bounds the forced trace by \(C\sqrt{1+T_h}\|f_{\mathrm{eff}}\|/h\). Combining it with (21) proves (6). In particular, a physical \(o(h^{4/3})\) residual contributes \(o(h^{1/3}\sqrt{\ell_h})\) under the stated flight norm control, but the lateral source cannot be assigned that size without a separate estimate.

All Green identities are first taken on the inherited compact smooth core with proper phase cutoffs. The local trace/source estimates and the accepted minimal–maximal pairing extend them by graph closure. The argument uses no globally defined Schrödinger group for the possibly non-self-adjoint minimal realization.

## Incoming weight and remaining source

On the selected incoming face the previous logarithmic weight is

$$
w(|X|^2)
=\frac1L\log\frac{|X|^2+K^2r^2}{|X|^2+h}.
\tag{23}
$$

The companion geometry shows that the portion outside the negative cone in (3) has weight at most

$$
\frac{A_\rho}{L},\qquad
A_\rho=\log\left(1+\frac{K^2}{d_\rho^2}\right).
\tag{24}
$$

Thus (5) controls selected outgoing recycling into the stronger-weight incoming portion, as long as its entire propagation is retained in the mesoscopic region. The \(O(1/L)\) incoming corner cost is still explicit; it is on the scale of the logarithmic interior positivity and cannot be deleted.

A rest-only incoming component with small selected occupation can lie in the negative \(q_\rho\) cone without having crossed from the positive cone. The commuting-rest estimate

$$
|\mathcal B_{\mathrm{rest}}|
\le \frac{Ch}{L}
\langle\Gamma_{\mathrm{rest}}u,
\log(1+N_{\mathrm{sel}})\Gamma_{\mathrm{rest}}u\rangle
\tag{25}
$$

therefore remains a weighted source estimate, not a vanishing bound on that component. Likewise, propagation beyond \(R_h\) is outside (15), and its incoming trace is not controlled by (5).

The separate [selected metaplectic compression](spectator-selected-metaplectic-compression.md) records an exact low-occupation bound for a full linear canonical transfer, and its connection to actual reference excursions with \(b=p_b=0\). It does not upgrade that linear assertion to every nonlinear rest excursion.

The new conclusion is the quantitative local bound (5), with source (6), on the actual full flux space. It strengthens the matching problem but does not supply all missing incoming data or determine the unrestricted real approximate spectrum.
