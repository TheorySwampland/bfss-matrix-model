# BFSS fast angle factorization

Date: 2026-10-23. Batch: 093. The [entry](../ENTRY.md) and newest current status were reread. Inputs are the fixed proper [physical quantum chart](squeezed-quantum-core.md), its [finite periodic averaging](spectator-finite-bfss-normal-scale.md), the [actual scalar energy graph](bfss-old-source-classical-tube.md), and the [anchored old phase](bfss-old-source-scalar-phase.md). No old computation is rerun. The new local factorization and its bounds await independent review.

The positive scalar fast velocity permits a flux-normalized first-order equation in the fast angle, with the complete fast-action response retained on a fixed action neighborhood. Its first two Weyl coefficients give an actual operator identity modulo a bounded \(h^2\) remainder. On one normal annulus this remainder has relative source cost \(O(h/\delta)\). This local statement needs \(h/\delta^3\ll1\) for slow localization, but does not need \(h\ll\delta^4\). It neither enforces physical fast-circle compatibility nor supplies the old slow-port trace-to-trace map.

## Full chart and scalar division

Factor out the original action carrier and write \(J=I-I_0\), represented by \(hD_\theta\), where \(D_\theta=-i\partial_\theta\). In the fixed proper chart the actual stationary operator has the full symbol and bounded remainder

$$
P_h-E
=\operatorname{Op}_h^{\mathrm W}(p_0+h p_1)+h^2R_h^{\mathrm{old}},
\qquad
p_0=H(\theta,I_0+J,Z)-E,
\qquad \|R_h^{\mathrm{old}}\|\le C.
\tag{1}
$$

The principal symbol is scalar. The full \(p_1\) is Hermitian and retains its normal momenta, fast action, connection, complete physical angular moment and Clifford dependence. This is the smooth full symbol before right-ordering a fast derivative onto the old kernel. The kernel-specific remainder estimate in the earlier transfer is not used as an operator identity on arbitrary fast components. The original graph transfer and the finitely many exact periodic unitaries preserve a fixed-chart expansion of the form (1), with a bounded order-two remainder. No physical propagation is involved in that statement.

Choose a fixed sufficiently small action neighborhood \(|J|<j_*\), independent of \(\delta\) and \(h\), on which \(H_I\ge c>0\). Let

$$
j_E(\theta,Z)=I_E(\theta,Z)-I_0,
\qquad
b_0=J-j_E(\theta,Z).
\tag{2}
$$

The exact scalar division is

$$
\begin{aligned}
p_0&=a(\theta,J,Z)b_0,\\
a&=\int_0^1
H_I\bigl(\theta,I_0+j_E+t(J-j_E),Z\bigr)\,dt
\ge c.
\end{aligned}
\tag{3}
$$

Every coefficient is smooth on a fixed neighborhood. There is no cutoff \(\chi(J/\delta^4)\), and no division by an individual fast Fourier eigenvalue. All fast components inside this chart remain in (3). Outputs beyond its fixed proper boundary belong to the original complementary output and cutoff source; the factorization does not discard them.

The exact Hamiltonian used in (3) is

$$
H=h_0(I_0+J)+H_4(Z)+R_6(\theta,Z)+J A(\theta,J,Z),
\qquad R_6=O_{\mathrm w}(6),\quad A=O_{\mathrm w}(2).
\tag{4}
$$

On \(Z=(\delta q,\delta^2p)\), with the admitted energy shift, \(j_E=O(\delta^4)\). Both \(h_0''J^2/2\) and \(JA_2\) remain in the exact root and in \(a\). For example, writing \(d=E-E_0-H_4\), the contribution of \(JA_2\) to that root starts with \(-dA_2/\omega_0^2\), of order \(\delta^6\). The pure fast-curvature contribution starts with \(-h_0''(I_0)d^2/(2\omega_0^3)\), of order \(\delta^8\); other terms of that order are retained by (3) rather than declared absent. In the divided difference itself the fast curvature begins with \(h_0''(I_0)(J+j_E)/2\), whose \(J\)-derivatives are uniformly bounded. A narrow action cutoff is unnecessary for any of these operations.

## Symmetric Weyl factor

Set \(q_0=\sqrt a\). Define the Hermitian matrix coefficient

$$
c_1(\theta,Z)
=\frac{p_1(\theta,j_E(\theta,Z),Z)}
{H_I(\theta,I_E(\theta,Z),Z)}.
\tag{5}
$$

The numerator in the following expression vanishes at \(J=j_E\), so its quotient is smooth:

$$
q_1(\theta,J,Z)
=\frac{p_1(\theta,J,Z)-a(\theta,J,Z)c_1(\theta,Z)}
{2q_0(\theta,J,Z)[J-j_E(\theta,Z)]}.
\tag{6}
$$

It is Hermitian; division in (6) is by a scalar. Extend the coefficients with fixed proper cutoffs, preserving \(q_0\ge c_0>0\), and take

$$
Q_h=\operatorname{Op}_h^{\mathrm W}(q_0+h q_1),
\qquad
L_h=hD_\theta-\operatorname{Op}_{h,Z}^{\mathrm W}j_E
+h\operatorname{Op}_{h,Z}^{\mathrm W}c_1.
\tag{7}
$$

These operators are selfadjoint in their proper half-density frames. The notation \(\operatorname{Op}_{h,Z}^{\mathrm W}\) means Weyl quantization in the slow variables at fixed \(\theta\). The factor \(Q_h\), by contrast, retains its full \(J\)-dependence. It is elliptic and has a uniformly bounded local inverse, with fixed proper enlargements understood.

The first Weyl bracket cancels in the symmetric scalar product:

$$
q_0\mathbin\# b_0\mathbin\#q_0
=q_0^2b_0
+\frac h{2i}
\bigl(\{q_0,b_0\}q_0+q_0\{b_0,q_0\}\bigr)
+O(h^2)
=p_0+O(h^2).
\tag{8}
$$

The bracket here includes both the fast and slow pairs. Equations (5)–(6) give the complete order-one coefficient:

$$
a c_1+2q_0q_1b_0=p_1.
\tag{9}
$$

Consequently the new factorization is

$$
\boxed{
P_h-E=Q_hL_hQ_h+h^2R_h,
\qquad \|R_h\|\le C,
}
\tag{10}
$$

microlocally on the stated fixed proper chart. All symbols used in this calculation have bounded derivatives on that chart before an annular cutoff is applied. The second and higher Weyl terms, the noncommuting subprincipal corrections and the original graph error are contained in the bounded \(R_h\). This proves an operator identity with a displayed remainder; it is not an exact zero-remainder factorization. Further symbolic orders could be constructed by the same division, but are not needed for the bound below.

For a solution or a source, put \(v=Q_hu\). The factor \(q_0\) restricts at the characteristic root to \(\sqrt{H_I}\), which is the positive fast flux normalization. It is not a unitary change of the stationary Hilbert norm. The transformed source and remainder are \(Q_h^{-1}f\) and \(-h^2Q_h^{-1}R_hQ_h^{-1}v\), with their actual order retained. The operator factors, including their action derivatives, must also be kept in any entrance matching.

## Slow annular scale

After the accepted orbit scalar and full Clifford transport, the complete first subprincipal coefficient on the characteristic root has the form

$$
c_1(\theta,\delta q,\delta^2p)
=\delta C_1(q,p)+\delta^2C_{2,\delta}(\theta,q,p),
\tag{11}
$$

with uniformly bounded fixed slow derivatives. The leading \(C_1\) is the accepted full weight-one coefficient divided by \(\omega_0\). The remainder in (11) includes the actual order-two moment and connection terms, not just finite Clifford multiplication. Terms due to \(j_E=O(\delta^4)\) fit this bound. No bosonic quantum moment is set to zero: the fixed physical representation supplies its complete quantum generator and the corresponding terms of \(p_1\).

Use the unitary slow dilation, and let

$$
\varepsilon=\frac h{\delta^3},\qquad
\sigma=\frac{\delta}{\omega_0}(\theta-\theta_{\mathrm{in}}).
\tag{12}
$$

Multiplying \(L_h\) by \(\omega_0\delta^{-4}\) gives the slow equation

$$
\begin{aligned}
\mathscr L_{\delta,h}
={}&\varepsilon D_\sigma
+\operatorname{Op}_{\varepsilon,z}^{\mathrm W}
\left[
H_4(z)-\frac{E-E_0}{\delta^4}
+\delta^2r_\delta\!\left(\theta_{\mathrm{in}}+
\frac{\omega_0\sigma}{\delta},z\right)
\right]\\
&+\varepsilon\operatorname{Op}_{\varepsilon,z}^{\mathrm W}B_1(z)
+\varepsilon\delta\operatorname{Op}_{\varepsilon,z}^{\mathrm W}
B_{2,\delta}\!\left(\theta_{\mathrm{in}}+
\frac{\omega_0\sigma}{\delta},z\right).
\end{aligned}
\tag{13}
$$

Here the scalar \(r_\delta\) is the exact energy-graph remainder, including \(JA_2\); the full matrices and connections are retained in \(B_1,B_{2,\delta}\). The normalized version of the bounded remainder in (10) has size

$$
\boxed{
\frac{h^2}{\delta^4}=\varepsilon^2\delta^2.
}
\tag{14}
$$

All required fixed \(z\)-derivatives in (13) are uniform. Its coefficients can oscillate on the \(\sigma\)-scale \(\delta\), so their time derivatives need not be uniform. Local evolution of the displayed selfadjoint family does not require expanding those rapid time derivatives: retain the actual time dependence in its propagator. The slow Weyl products use \(z\)-derivatives and the parameter \(\varepsilon\), not \(h/\delta^4\). In particular applying a standard symbol theorem that also treats \(\sigma\) and its frequency as a uniformly bounded pair, without keeping this distinction, would introduce an unsupported hypothesis.

On a fixed proper slow extension, (7) has exact unitary Cauchy evolution in \(\theta\) and preserves the complete coefficient space. Its normalized flight length in \(\sigma\) is \(O(1)\). If the continued local field has unit entrance fast flux, its \(L^2\) norm on an angle interval of length \(T_\theta=O(\delta^{-1})\) is \(O(\sqrt{T_\theta})\). The bounded remainder in (10) then produces a source of norm at most \(Ch^2\sqrt{T_\theta}\). The first-order energy estimate, or Cauchy–Schwarz followed by Duhamel, bounds its relative trace effect by

$$
\boxed{
\frac1h\sqrt{T_\theta}
\bigl(Ch^2\sqrt{T_\theta}\bigr)
\le C\frac h\delta
=C\varepsilon\delta^2.
}
\tag{15}
$$

This estimate remains valid for a bounded remainder nonlocal in \(\theta\); it only uses its space-time \(L^2\) norm. Endpoint cutoffs have their own current and source and are not included in (15). The estimate controls the displayed factorization source for the local evolved field. It does not construct a global inverse of the original stationary operator.

Proper slow phase-space cutoffs require \(\varepsilon\ll1\). A cutoff on \(J/\delta^4\) would instead need control of \(h/\delta^4\); no such cutoff occurs in (2)–(15). Thus a possible inequality \(h\gtrsim\delta^4\) is not an obstruction to this local angle-time equation.

There is also an overlap where both calculi are available. Starting the new full-action construction at \(\delta_0=h^{2/9}\) gives

$$
\frac{\delta_0^5}{h}
=\frac h{\delta_0^4}=h^{1/9},
\qquad
\frac h{\delta_0^3}=h^{1/3},
\qquad
\frac h{\delta_0}=h^{7/9}.
\tag{16}
$$

The old direct comparison can reach that scale with vanishing relative error, while a subsequent full-action cutoff calculus has small parameter \(h/\delta^4\) throughout its growing annuli. Equation (16) is a compatible scale choice, not an already proved uniform slow-port transfer. Geometric growth sums the factorization errors in (15) to \(O(h/\delta_0)\).

## Local observable calculus

There is a direct uniform slow calculation for the exact first-order factor. Write its selfadjoint normalized generator as \(K_\delta=\operatorname{Op}_\varepsilon^{\mathrm W}k_\delta+\varepsilon\operatorname{Op}_\varepsilon^{\mathrm W}B_\delta\), where \(k_\delta\) is the scalar part of (13) and \(B_\delta\) is its complete Hermitian coefficient. For a properly supported matrix observable solve

$$
\partial_\sigma a+X_{k_\delta}a+i[B_\delta,a]=0.
\tag{17}
$$

The scalar flow and its fixed slow derivatives are uniformly bounded over the fixed normalized interval. Matrix transport along it is unitary. Differentiating (17) only in \(z\), and using finite-time Gronwall for the resulting equations, bounds every required fixed \(z\)-derivative of \(a\) uniformly. This uses the bounded \(z\)-derivatives of \(k_\delta,B_\delta\), not bounds on their rapid time derivatives.

Let \(U_\delta\) be the exact first-order propagator. Differentiate \(U_\delta^*\operatorname{Op}_\varepsilon^{\mathrm W}(a)U_\delta\). Its leading Weyl coefficient is zero by (17). The next slow matrix Weyl term is bounded by \(C\varepsilon\); the scalar Weyl commutator has its usual smaller next term. Unitarity and integration over a bounded \(\sigma\)-interval therefore give

$$
\boxed{
\left\|
U_\delta(\sigma,0)^*
\operatorname{Op}_\varepsilon^{\mathrm W}(a(\sigma))
U_\delta(\sigma,0)
-\operatorname{Op}_\varepsilon^{\mathrm W}(a(0))
\right\|
\le C\varepsilon.
}
\tag{18}
$$

The entire matrix observable is retained; no initially chosen Clifford coefficient is projected out. Proper support outside the local flight is accounted for by its usual cutoff and complementary source, which (18) does not erase. Combining this local observable error with the factorization source (15) gives a per-annulus bound \(C(\varepsilon+h/\delta)\). Along geometrically growing scales its sum is bounded by \(C(h/\delta_0^3+h/\delta_0)\), equal to \(O(h^{1/3}+h^{7/9})\) for (16). This is a calculation for the angle Cauchy propagator and its full slow observables. Moving from fixed angle slices to the original slow event ports still requires their trace and current calculation.

## Physical fast-circle condition

The local equation in (7) is a Cauchy problem on a lifted angle interval. The physical problem also has its inherited action, Maslov, conjugation and half-return gluing. Let \(\mathcal T\) denote the corresponding unitary gluing on a full angle period \(T_\theta^{\mathrm{per}}\); use the actual bundle transition when a smaller fundamental domain is chosen. The periodic coefficients make (10) compatible with this transition. They do not make arbitrary Cauchy data compatible with it.

For the homogeneous first-order factor, let \(U_E(\theta,0)\) be its complete propagator. A physical section must satisfy

$$
\boxed{
\bigl(U_E(T_\theta^{\mathrm{per}},0)-\mathcal T\bigr)v(0)=0.
}
\tag{19}
$$

For an inhomogeneous field, the right side is its actual propagated source integral, including the factorization and cutoff sources. No fast Fourier mode is projected away in (19). The old fast-kernel datum satisfies its old leading gluing, but that does not prove the exact equation (19) after the full slow generator and all sources are included.

Even the scalar example \(hD_\theta-c\delta^4\) on a \(2\pi\)-circle has positive fast velocity one and unitary local evolution. Its nonzero periodic homogeneous solutions require \(c\delta^4/h\in\mathbb Z\). For \(0<c\delta^4<h\), none exists. This example identifies the logical distinction; it is not a claim about the spectrum of the BFSS normal operator.

The original source is prescribed on a slow port, where \(\theta\) and \(I\) are tangential variables. Its anchored continuation keeps those tangential data and solves for the slow normal root. Replacing that trace by an arbitrary \(\theta=0\) Cauchy state would change the source. Passing from (10) to a physical transfer between the old slow ports therefore still requires the actual slow normal factorization, its positive current normalization, all source work, the periodic compatibility, and every complementary output. The local bounded remainder and the full unitary angle evolution provide concrete pieces of that construction, rather than its conclusion.
