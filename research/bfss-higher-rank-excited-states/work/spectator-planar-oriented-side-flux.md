# Spectator planar oriented side flux

Date: 2026-10-22. Batch: 075. Status: a positive quantization of the actual nonlinear stable and unstable side currents, with uniform \(h/r^3\) errors and an explicit distinction between ordinary flux and its inverse-clock moment. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The inputs are the new [nonlinear side geometry](spectator-planar-nonlinear-side.md), the accepted [full one-way factorization](spectator-planar-one-way-flux.md), and its actual [localized domain approximation](spectator-planar-weighted-cutoff-domain.md). The final clock-weight and source assembly is in [the signed side estimate](spectator-planar-signed-side-flux.md). No earlier spectrum, flight, or propagation certificate is rerun.

All forty-four tangential variables and the complete matrix fiber are retained. No finite-Fock projection is used. Stable incoming data remain an explicit positive input port.

## Nonlinear face input

Use the actual outgoing root and radial coordinate of the one-way construction:

$$
r=|c|,\qquad
c_*=\sqrt{\frac2{3\mu}},\qquad
t=\frac{c_*}{r},\qquad
\varepsilon(t)=\frac h{r^3}=\frac{ht^3}{c_*^3}.
\tag{1}
$$

The notation \(c_*\) denotes a constant, not the spin-three coordinate. In the geometric identities (2)–(8), \(k=k_0\) is the zero-energy outgoing root and \(\rho=-k_0\). The scalar Hamiltonian and the logarithmic radial field satisfy

$$
H_p=\mu k(\partial_r+H_k),
\qquad
V_{\log r}=r(\partial_r+H_k).
\tag{2}
$$

The zero-energy scalar one-way generator has principal symbol

$$
K_t=-\frac{r^2}{c_*}k.
\tag{3}
$$

Consequently, on a scalar observable restricted to this root,

$$
\boxed{
\partial_t+H_{K_t}
=-\frac1t V_{\log r}.
}
\tag{4}
$$

There is no additional radial-speed factor in (4). Increasing physical forward time means decreasing \(t\).

The nonlinear geometry supplies invariant smooth squared norms \(f_s,f_u\), after straightening the actual stable and unstable manifolds, such that

$$
-11f_s\le V_{\log r}f_s\le-\delta_* f_s,\qquad
f_u\le V_{\log r}f_u\le5f_u,\qquad
\delta_*=\frac{15-\sqrt{105}}{10}>0
\tag{5}
$$

on a sufficiently small full block. The compact orientation variable is retained and has no artificial chart boundary. These are the supplied nonlinear inequalities; no linearized cone is substituted for them.

Fix admissible positive widths \(\delta_s,\delta_u\), independent of \(h\) and \(r\). Let \(\chi_s,\chi_u\) be smooth nonnegative decreasing functions, equal one on a smaller interval and zero beyond a larger one. Choose the usual flat profiles so that the square roots of \(\chi_i\) and \(-\chi_i'\) are smooth. Put

$$
\theta_s=f_s/\delta_s^2,\qquad
\theta_u=f_u/\delta_u^2,\qquad
a=\chi_s(\theta_s)\chi_u(\theta_u).
\tag{6}
$$

Every transition of \(a\) lies inside the block where (5) holds. Define

$$
\begin{aligned}
j_{\rm out}
&=\chi_s(\theta_s)\bigl[-\chi_u'(\theta_u)\bigr]
\frac{V_{\log r}f_u}{\delta_u^2},\\
j_{\rm in}
&=\chi_u(\theta_u)\bigl[-\chi_s'(\theta_s)\bigr]
\frac{-V_{\log r}f_s}{\delta_s^2}.
\end{aligned}
\tag{7}
$$

Both functions are smooth and nonnegative. Their signs are actual flow signs. Equations (4)–(7) give

$$
V_{\log r}a=j_{\rm in}-j_{\rm out},
\qquad
(\partial_t+H_{K_t})a
=\frac{j_{\rm out}-j_{\rm in}}t.
\tag{8}
$$

The widths may be anisotropic, but they are fixed. Constants in the quantum estimates below depend on their symbol seminorms. No uniform statement for arbitrary \(h\)-dependent shrinking widths is made.

The actual operator has the real shift \(\lambda=\zeta h^{4/3}\). Its root satisfies \(k_\lambda-k_0=O(\lambda r^{-2})\), so its scalar generator differs from (3) by a normalized symbol of size \(O(\lambda)\). Acting on the fixed-width face symbol, the tangential transport difference is \(O(\lambda r^{-3})=O(\lambda t^3)\). For bounded \(\zeta\) and fixed \(T_0\), this is bounded by \(Cht^2\) on \(0<t\le T_0\). Below the positive face symbols remain the zero-energy symbols (7), and this actual spectral-shift contribution is included in \(\mathcal E_t\). No strict invariant-face assertion on a nonzero energy level is assumed.

## Positive quantum current

Use proper selfadjoint tangential quantizations in the same full section space as the one-way factorization. Let \(C_a(t)\) have principal symbol \(\sqrt a\), and define

$$
A_t=C_a(t)^*C_a(t).
\tag{9}
$$

Thus \(A_t\ge0\), \(\|A_t\|\le C\), and its principal symbol is \(a\), not \(a^2\). Define scalar principal face operators by

$$
J_{\rm out}(t)=\operatorname{Op}\bigl(\sqrt{j_{\rm out}}\bigr),
\qquad
J_{\rm in}(t)=\operatorname{Op}\bigl(\sqrt{j_{\rm in}}\bigr).
\tag{10}
$$

They act as the identity on the complete internal fiber at principal order. The positive currents are their exact squared norms. No positivity of a general Weyl quantization is assumed.

With

$$
\nabla_tA_t=\partial_tA_t+\frac ih[K_t,A_t],
\tag{11}
$$

the actual generator satisfies

$$
\boxed{
\nabla_tA_t
=\frac1t
\left(J_{\rm out}^*J_{\rm out}
-J_{\rm in}^*J_{\rm in}\right)
+\mathcal E_t,
\qquad
\|\mathcal E_t\|\le C\frac{\varepsilon(t)}t
\le Cht^2.
}
\tag{12}
$$

The bound includes the properly padded realization errors. It is uniform for \(0<t\le T_0\), once the block and its padding have been fixed.

To see the scale, on a shell \(r\asymp R\) use

$$
z=RZ,\qquad
\xi=R^2\Xi,\qquad
\eta=R^3H,
\qquad \varepsilon_R=h/R^3.
\tag{13}
$$

Both the thirty-eight ordinary tangential directions and the six angular directions use the same effective parameter \(\varepsilon_R\). The scalar principal part of \(K_t\) has size \(R^4\). Its commutator divided by \(h\) has principal scale

$$
\frac{R^4}{h}\varepsilon_R\asymp t^{-1}.
\tag{14}
$$

The normalized symbol identity at this order is exactly (8). The first unmatched quantization terms have one additional factor \(\varepsilon_R\). Time differentiation of the normalized quantizer has the same bound, since \(\partial_t\varepsilon=3\varepsilon/t\).

The actual matrix correction in the root is of relative order \(\varepsilon_R\). Its ordinary matrix commutator with the scalar principal symbol \(aI\) is zero. Its remaining pseudodifferential commutator is therefore also of size \(\varepsilon_R/t\). This retains the full Clifford coefficient and does not select an instantaneous eigenspace.

Finally, replacing the nonnegative scalar face symbols by the exact products in (10) changes the operator by at most the same order. Uniform proper shell calculus gives (12). A finite angular coordinate partition can be chosen as a partition of unity; its principal derivatives cancel. It creates no additional physical face.

Any genuine extra phase or aperture cutoff is different. Its derivative must be included as an additional oriented port, or retained as an explicit source if its sign is not known. It cannot be hidden among the realization errors in (12).

## Current balance and error size

Let \(w\) be the actual wide-cone one-way coordinate from the preceding factorization, and set

$$
m(t)=\|C_a(t)w(t)\|^2,
$$

$$
\mathfrak j_{\rm out}(t)
=\frac1t\|J_{\rm out}(t)w(t)\|^2,\qquad
\mathfrak j_{\rm in}(t)
=\frac1t\|J_{\rm in}(t)w(t)\|^2.
\tag{15}
$$

For the equation

$$
(-ih\partial_t+K_t)w=f,
\tag{16}
$$

the exact differentiated quadratic form has the structure

$$
m'
=\mathfrak j_{\rm out}-\mathfrak j_{\rm in}
+e_q+s_f,
\tag{17}
$$

where

$$
|e_q(t)|\le Cht^2\|w(t)\|^2,\qquad
|s_f(t)|\le\frac2h
\bigl|\langle C_a(t)f(t),C_a(t)w(t)\rangle\bigr|.
\tag{18}
$$

The second expression displays the coherent source pairing. Taking the norm of an angular cutoff commutator before forming (17) would lose its orientation.

The actual one-way map gives \(\|w\|_{L^2(dt)}\le C\|\psi\|\). Consequently,

$$
\boxed{
\int_0^{T_0}|e_q(t)|\,dt
\le ChT_0^2\|\psi\|^2,\qquad
\int_0^{T_0}t|e_q(t)|\,dt
\le ChT_0^3\|\psi\|^2.
}
\tag{19}
$$

No unidentified larger-packet mass has to be absorbed to obtain these bounds. The error is measured by the existing bounded full-operator map.

The actual domain statement is also already available. If \(\psi\in D(P_{\min})\) and its original padded side observation is finite, the localized one-way interaction vector has zero endpoint trace. The Hardy estimate gives \(w/t\in L^2(dt)\). Since the \(J_i\) are bounded, both currents in (15) are integrable. Proper compact-core approximation therefore justifies (17) up to the endpoint and gives

$$
m(0)=0.
\tag{20}
$$

This argument uses the actual localized domain theorem. It does not assert global weighted-core density of \(\psi\).

For reference, the two elementary integrated forms are

$$
\int_0^{T_0}\mathfrak j_{\rm out}\,dt
=m(T_0)+\int_0^{T_0}\mathfrak j_{\rm in}\,dt
-\int_0^{T_0}(e_q+s_f)\,dt,
\tag{21}
$$

$$
\begin{aligned}
\int_0^{T_0}m\,dt
+\int_0^{T_0}t\mathfrak j_{\rm out}\,dt
={}&T_0m(T_0)
+\int_0^{T_0}t\mathfrak j_{\rm in}\,dt\\
&-\int_0^{T_0}t(e_q+s_f)\,dt.
\end{aligned}
\tag{22}
$$

The companion signed-side note performs the source and Young-inequality assembly. Both identities keep the stable incoming current with its actual positive magnitude.

## Physical source and padding

Choose the wide physical localization so that the entire support of \(a\), \(j_{\rm in}\), \(j_{\rm out}\), and their quantum padding is strictly inside its angular plateau. All physical faces of the inner block are still present in (7). The angular transition of the wide cutoff is then separated from the tested current.

In the coherent pairing in (18), the wide angular commutator consequently contributes a properly supported separated-symbol error of arbitrarily high order. This is a statement about the paired operators, not a claim that the norm of that wide commutator is small. The shell coefficient retains its factor \(hr\); choosing a sufficiently high power of \(h/r^3\) makes the infinite shell sum uniform.

Radial-momentum cutoff transitions outside the negative root are elliptic. Their actual contribution is assigned to the physical residual through the elliptic parametrix, as in the source assembly. The fixed radial onset is placed below the interval under observation, or retained as its explicit finite interface. Neither transition is relabeled as a vanishing physical face.

The factorization remainder has physical norm \(O(h^2R_0^{-2})\). Its source pairing in (18), together with the bounded one-way map, is \(O(hT_0^2\|\psi\|^2)\); with the additional factor \(t\), it is \(O(hT_0^3\|\psi\|^2)\). It therefore fits the same budgets as (19).

These are the reasons the strong port balance can use the original physical residual and the listed incoming ports, without inserting the numerical value of the absolute \(h\mathcal Y_h\) source norm. Finiteness of the original side observation remains a domain hypothesis for the endpoint argument.

## Face domination and clock weight

Suppose a scalar face observation \(\gamma_{\rm face}\) is supported in the covered transitions and satisfies the classical bound

$$
\gamma_{\rm face}^2
\le C\bigl(j_{\rm out}+j_{\rm in}\bigr).
\tag{23}
$$

For example, put

$$
\omega_s=[-\chi_s'(\theta_s)]\theta_s\chi_u(\theta_u),
\qquad
\omega_u=[-\chi_u'(\theta_u)]\theta_u\chi_s(\theta_s).
$$

The actual constants in (5) give

$$
\delta_*\omega_s\le j_{\rm in}\le11\omega_s,
\qquad
\omega_u\le j_{\rm out}\le5\omega_u.
\tag{23a}
$$

Thus (23) holds for the corresponding transition profiles. If the observation is supported only on an unstable outgoing face, \(j_{\rm out}\) alone suffices. If an enlarged padding extends into a region where these currents vanish, (23) does not follow: that region must be assigned its own port or retained source.

Let \(\Gamma_{\rm face}(t)\) be the corresponding order-zero face observation in the one-way coordinate. Positive-symbol comparison and the same uniform calculus give

$$
\|\Gamma_{\rm face}w\|^2
\le C\left(
\|J_{\rm out}w\|^2+\|J_{\rm in}w\|^2
\right)
+C\varepsilon(t)\|w\|^2.
\tag{24}
$$

There is no division by a possibly vanishing glancing speed in (12). A strict lower speed is needed only for a domination claim such as (23).

The clock weights in this comparison matter. The face version of the physical \(r\)-weighted side observation corresponds, under the one-way normalization and its controlled source corrections, to

$$
\mathcal Y_{\rm face}^2
\asymp\int_0^{T_0}t^{-2}
\|\Gamma_{\rm face}(t)w(t)\|^2\,dt.
\tag{25}
$$

The ordinary oriented flux instead has one inverse power of \(t\), as in (15). Equations (24)–(25) therefore require

$$
\boxed{
\mathcal Y_{\rm face}^2
\le C\int_0^{T_0}
\frac{\mathfrak j_{\rm out}(t)+\mathfrak j_{\rm in}(t)}t\,dt
+ChT_0\|\psi\|^2,
}
\tag{26}
$$

with the same physical-normalization corrections retained when passing back to the original coordinate. Formula (26) is not a bound by the unweighted integral of the port currents.

Thus replacing the absolute \(h\mathcal Y_h^2\) term by a flux observation of the same strength requires an inverse-clock flux moment, a lower bound \(t\ge t_*>0\) on the observed crossing, or another estimate supplying that weight. Orientation by itself does not supply it. The strong unweighted port balance (21)–(22) avoids taking that absolute side-source norm in the first place; it does not prove the stronger weighted replacement.

The completed result is the full-matrix positive current identity (12), its uniform error budget (19), and the precise face-comparison criterion (23)–(26). Actual rest incoming flux and every uncovered port remain explicit.
