# BFSS old source classical tube

Date: 2026-10-23. Batch: 092. The [entry](../ENTRY.md) and current status were reread. The accepted [finite BFSS averaging](spectator-finite-bfss-normal-scale.md), [complete fifth-weight incidence](core-weight-five-charge-incidence.md), and [full nonlinear quartic tube](spectator-planar-nonlinear-attracting-tube.md) are inputs. This note supplies a classical continuation of the old slow entrance data to a fixed sufficiently small normal amplitude, with the actual scalar remainder included in the dynamics. No coefficient, trajectory, or earlier certificate is reevaluated. The new argument awaits independent review.

The exact energy equation makes the centered fast action order four on each normal annulus. Consequently the allowed fast-action times quadratic-normal term is order six there. The complete normalized slow return differs from the quartic return by \(O(\delta^2)\), uniformly in the fast phase. These errors are summable along the geometrically growing itinerary. This proves a classical support statement for the original entrance; it does not identify a quantum continuation, a terminal fast phase, or the separately prepared fixed aperture.

## Actual scalar normal form

Write \((\theta,I)\) for the breathing angle and its canonical action, set \(J=I-I_0\), and put

$$
E_0=h_0(I_0),\qquad \omega_0=h_0'(I_0)>0,
\qquad Z=(Q,P),\qquad
\mathcal D_\delta(q,p)=(\delta q,\delta^2p).
\tag{1}
$$

Retain all forty-five normal pairs. The complete bosonic group moment is zero at this scalar principal level. It is the actual Noether moment, including normal orbital terms, rather than a bare body covector. The scalar normal construction is equivariant and can be made in the smooth ambient slice bundle before intersecting its residual moment cone. A smooth quotient of that cone is unnecessary.

Use the same finite canonical gauge as the accepted averaging. At \(J=0\), its scalar Hamiltonian is \(E_0+H_4(Z)+R_6(\theta,Z)\), where \(H_4\) is the complete homogeneous quartic Hamiltonian and \(R_6\) has normal weighted order at least six. This follows from the full cubic cancellation, finite fourth-weight averaging, and removal of the oscillatory fifth-weight scalar term. The fifth-weight average vanishes for every normal block. No axial sixth-order calculation is used.

For nearby actions the exact scalar Hamiltonian in this chart can therefore be written

$$
\boxed{
H(\theta,I_0+J,Z)
=h_0(I_0+J)+H_4(Z)+R_6(\theta,Z)
+J A(\theta,J,Z).
}
\tag{2}
$$

Here \(A\) has normal weighted order at least two, with smooth coefficients. Indeed the chart and its finite transformations preserve the breathing orbit, and the [quartic symmetry calculation](weighted-quartic-core-operator.md#symmetry-and-scalar-term) excludes an invariant scalar linear normal coordinate or momentum. Subtract the restriction at \(J=0\) and apply the ordinary integral Taylor formula in \(J\). This gives (2) without requiring an extra action-family normalization or changing the old gauge. In particular \(J A\) retains all allowed \(JQ^2\) terms. Before energy reduction those terms have weight five under the earlier convention \(w(J)=3\); they must not be included in a claimed pure sixth-weight remainder.

The finite smooth transformations give the bounds, on a fixed compact normalized flight tube and \(|J|\le C_J\delta^4\),

$$
\begin{aligned}
\bigl|\partial_\theta^a\partial_q^\alpha\partial_p^\beta
R_6(\theta,\mathcal D_\delta(q,p))\bigr|&\le C_{a\alpha\beta}\delta^6,\\
\bigl|\partial_\theta^a\partial_q^\alpha\partial_p^\beta
A(\theta,J,\mathcal D_\delta(q,p))\bigr|&\le C_{a\alpha\beta}\delta^2.
\end{aligned}
\tag{3}
$$

The required finite \(J\)-derivatives are bounded as well, with the same normal vanishing for derivatives of \(A\). Constants are uniform over the compact fast phase and group base. Equation (3) is a weighted Taylor consequence of the accepted finite construction, not a long-time estimate. Terms proportional to nonzero complete group moment would require additional bounds; the present classical statement is on its exact zero level. Full Clifford and fixed-representation quantum contributions are subprincipal and are not included in (2).

## Exact energy graph

Choose the actual scalar energy

$$
E=E_0+\epsilon_E,\qquad
|\epsilon_E|\le C_E\delta_{\mathrm{in}}^4.
\tag{4}
$$

Consider any later annulus of scale \(\delta\ge\delta_{\mathrm{in}}\). The positive \(I\)-derivative in (2) gives a unique smooth solution

$$
I=I_E(\theta,Z),\qquad H(\theta,I_E(\theta,Z),Z)=E.
\tag{5}
$$

Taylor expansion and the implicit function theorem, uniformly on the normalized compact tube, give

$$
\boxed{
I_E-I_0
=\frac{\epsilon_E-H_4(Z)}{\omega_0}+O(\delta^6)
=O(\delta^4),
\qquad
H_I(\theta,I_E,Z)=\omega_0+O(\delta^2)>0.
}
\tag{6}
$$

The \(O(\delta^6)\) error has the rescaled derivative bounds in (3). The terms explaining its size are \(R_6=O(\delta^6)\), \(J A=O(\delta^6)\), and the quadratic fast-energy correction \(O(J^2)=O(\delta^8)\). Thus the bootstrap \(|J|\le C_J\delta^4\) closes by choosing \(C_J\) larger than a fixed compact-tube bound and then taking \(\delta\) small. It is not an assumption that the action is conserved.

The allowed \(JQ^2\) coupling is visible after substitution: its leading contribution is

$$
\frac{\epsilon_E-H_4(Z)}{\omega_0}A_2(\theta,Q),
\tag{7}
$$

of size \(\delta^6\). Here \(A_2\) denotes its quadratic-coordinate part; all other terms in (2) remain. Dropping (7) would not be a valid description of the exact reduced dynamics.

The angle is a monotone clock on (5). Restricting the canonical one-form \(I\,d\theta+P\,dQ\) to this energy graph shows that the exact reduced Hamiltonian for \(Z\), with independent variable \(\theta\), is

$$
K_E(\theta,Z)=-I_E(\theta,Z).
\tag{8}
$$

Equivalently \(\partial_ZK_E=H_Z/H_I\), which gives directly the original slow Hamilton equations divided by \(\dot\theta=H_I\).

## Uniform one-cycle comparison

At an incoming port of amplitude \(\delta\), use the normalized variables \(z=(q,p)=\mathcal D_\delta^{-1}Z\) and the time

$$
\sigma=\frac{\delta}{\omega_0}(\theta-\theta_{\mathrm{in}}).
\tag{9}
$$

Since \(\mathcal D_\delta^*(dP\wedge dQ)=\delta^3dp\wedge dq\), the exact normalized Hamiltonian is

$$
\begin{aligned}
\mathscr H_{\delta,E}(\sigma,z)
&=\omega_0\delta^{-4}
\left[
-I_E\!\left(\theta_{\mathrm{in}}+\frac{\omega_0\sigma}{\delta},
\mathcal D_\delta z\right)
+I_0+\frac{\epsilon_E}{\omega_0}
\right]\\
&=H_4(z)+\delta^2
r_{\delta,E}\!\left(\theta_{\mathrm{in}}+\frac{\omega_0\sigma}{\delta},z\right).
\end{aligned}
\tag{10}
$$

Every required fixed \(z\)-derivative of \(r_{\delta,E}\) is uniformly bounded. Consequently

$$
\frac{dz}{d\sigma}
=X_{H_4}(z)+\delta^2
f_{\delta,E}\!\left(\theta_{\mathrm{in}}+\frac{\omega_0\sigma}{\delta},z\right),
\qquad |f_{\delta,E}|\le C.
\tag{11}
$$

This is the exact scalar equation on the energy graph. The rapid phase has not been frozen or averaged a second time.

Compare its solution to the autonomous quartic solution with the same initial \(z\). On the compact enlarged four-flight tube let \(L\) be a Lipschitz constant for \(X_{H_4}\). Up to the first possible exit from that enlargement, (11) gives

$$
|z(\sigma)-z_4(\sigma)|
\le C\delta^2\int_0^\sigma e^{L(\sigma-s)}\,ds
\le C_1\delta^2.
\tag{12}
$$

The normalized flight duration is bounded. The strict compact-domain padding closes this continuation argument for small \(\delta\). This estimate uses no derivative of the exact solution with respect to the incoming fast angle, and no bound on the derivative of the outgoing fast phase.

Each of the four accepted return events is transverse in the normalized variables. Its nonzero flux persists by (11)–(12), and its event time changes by \(O(\delta^2)\). Endpoint normalization is smooth, with its amplitude bounded away from zero. Thus the actual projected return and amplitude multiplier obey

$$
\boxed{
F_{\delta,\theta_{\mathrm{in}},E}(\zeta)
=F_0(\zeta)+O(\delta^2),\qquad
\mathcal B_{\delta,\theta_{\mathrm{in}},E}(\zeta)
=\mathcal B_0(\zeta)+O(\delta^2),
}
\tag{13}
$$

uniformly in \(\theta_{\mathrm{in}}\) and the full compact shape tube. Here \(F_0\) is the enlarged quartic map including the normalized slow energy \(e=H_4(Z)/\delta^4\). The exact BFSS flow need not preserve \(H_4\), so the zero-energy shape map alone would be insufficient. The accepted enlarged map has eighty-five stable directions and three neutral orientation directions. It is defined in the ambient normal variables before imposing the residual moment equation.

The physical elapsed time on a cycle is bounded between \(c/\delta\) and \(C/\delta\). This follows from (9), bounded normalized event times, and \(H_I=\omega_0+O(\delta^2)\). The outgoing fast angle still has a contribution of order \(\delta^{-1}\). Equation (13) is a projected \(C^0\) estimate, not a uniform estimate for the full fast-angle return map.

## Summable tube perturbation

Use the accepted smooth quartic support coordinates \((\mathcal A,\pi,v)\) on the enlarged tube. They satisfy

$$
\mathcal A=\delta\ell(\zeta),\qquad
\mathcal A\circ P_0=b\mathcal A,\qquad
\pi\circ F_0=\pi,\qquad
\|v\circ F_0\|\le q\|v\|,
\quad q=\frac78,
\tag{14}
$$

where \(\pi\) takes values in the compact orientation orbit, \(\ell\) is smooth positive, and \(9<b<16\). Equation (13), smoothness of these coordinates, and compactness imply for the actual successive ports

$$
\begin{aligned}
\|v_{j+1}\|&\le q\|v_j\|+C\delta_j^2,\\
d(\pi_{j+1},\pi_j)&\le C\delta_j^2,\\
\left|\log\frac{\mathcal A_{j+1}}{b\mathcal A_j}\right|
&\le C\delta_j^2,\\
8<\frac{\delta_{j+1}}{\delta_j}&<17.
\end{aligned}
\tag{15}
$$

The relaxed scale bounds follow from the strict accepted bounds \(9<\mathcal B_0<16\). All constants and the allowed fixed outer radius can be chosen uniformly in the fast phase.

Let \(\Delta>0\) be sufficiently small, independent of the entrance scale, and stop at the first port \(N\) with \(\delta_N\ge\Delta\). Then

$$
\Delta\le\delta_N<17\Delta,\qquad
\sum_{j=0}^{N-1}\delta_j^2\le C\Delta^2,
\tag{16}
$$

and iteration gives

$$
\begin{aligned}
\|v_j\|&\le q^j\|v_0\|+C'\delta_j^2,\\
d(\pi_j,\pi_0)&\le C'\Delta^2,\\
\left|\log\frac{\mathcal A_j}{b^j\mathcal A_0}\right|
&\le C'\Delta^2.
\end{aligned}
\tag{17}
$$

For the first inequality, \(\delta_i\le8^{-(j-i)}\delta_j\) bounds its forcing sum by \(C\delta_j^2/(64-q)\). For the other two, sum (15). Choose the initial support strictly inside the accepted stable tube and its compact corrected-amplitude interval. Taking \(\Delta\) small enough makes the added terms smaller than the fixed geometric padding. The entire finite sequence, including every intermediate flight, therefore exists in the actual normal chart. This closes the induction without requiring a derivative estimate for the fast-angle map.

The number of cycles grows logarithmically as \(\delta_{\mathrm{in}}\to0\), while their total physical duration satisfies

$$
\frac c{\delta_{\mathrm{in}}}
\le T_N\le\frac C{\delta_{\mathrm{in}}}
\tag{18}
$$

when at least one complete cycle is traversed. Exact equivariance preserves the complete zero moment and its residual constraint throughout. The compact group base is retained in the physical reconstruction. The theorem concerns a fixed small local amplitude band; it does not assert indefinite escape for the positive-kinetic BFSS Hamiltonian.

## Old entrance and scope

The accepted distinguished quartic entrance reaches the attracting tube after a fixed finite prefix. Its finitely many transverse maps have compact enlargements, so the same argument (12) applies to that prefix. Pulling the smaller tube back through it gives a neighborhood of the original slow entrance data. No later packet or new axial trajectory is chosen.

For the old controlled terminal scale \(\delta_{\mathrm{in}}=h^{1/3}L_h\), with \(L_h\to\infty\), a bounded scalar energy shift \(\epsilon_E=\zeta h^{4/3}\) has

$$
\frac{|\epsilon_E|}{\delta_{\mathrm{in}}^4}
\le\frac C{L_h^4}\longrightarrow0.
\tag{19}
$$

It lies in the enlarged energy tube. A fixed sufficiently large \(L_h\) also suffices for the geometric smallness, although it gives no vanishing normal semiclassical parameter. Thus the previous shrinking comparison radius is not a classical obstruction to reaching a fixed sufficiently small normal amplitude.

Keeping an entire slow point \(Z\) and solving (5) instead changes its fast covector. If its old quartic datum had \(I=I_0\) and \(H_4(Z)=\epsilon_E\), that correction would be

$$
I_E-I_0=O(\delta_{\mathrm{in}}^6).
\tag{20}
$$

This is useful for representing the energy graph during evolution, but it is not the correct entrance prescription when the complete old phase is anchored on a slow return port: \(\theta\) is tangent to that port, so its covector \(I\) must then be retained.

For that anchored entrance, keep all original tangential covectors, including \(I=I_0\). Choose a local slow coordinate \(Q_\nu\) defining the accepted transverse port and let \(P_\nu\) be its conjugate normal momentum. Normalized transversality gives \(|\partial_{P_\nu}H|\ge c\delta_{\mathrm{in}}^2\), uniformly on its smaller compact aperture. The old quartic datum has exact scalar energy defect \(O(\delta_{\mathrm{in}}^6)\). The implicit energy equation therefore determines a unique correction

$$
\boxed{
\Delta P_\nu=O(\delta_{\mathrm{in}}^4),\qquad
\Delta(P_\nu/\delta_{\mathrm{in}}^2)=O(\delta_{\mathrm{in}}^2),
\qquad \Delta I=0.
}
\tag{21}
$$

It lies in the same padded full tube and preserves the complete boundary phase. A scalar generating phase anchored to zero on that port has precisely this changed normal derivative. The graph (5) is then used to describe the subsequent evolution, without treating \(I=I_0\) as invariant. This establishes the classical entrance incidence needed for an anchored phase construction; its quantum amplitude, full coefficient and source matching remain separate. Alternatively, an already specified full physical phase point can be continued without alteration by choosing \(E\) equal to its exact Hamiltonian value.

The actual stable displacement at the terminal port is generally only bounded by \(O(\Delta^2)\), and the terminal fast phase is unrestricted. Existing shrinking reference cutoffs are therefore not automatically valid cutoffs for this continued flow. They must follow its actual support, with their resulting symbol, phase, Clifford, fast-complement and source estimates supplied separately. No uniform quantum transfer, new aperture containment, occupied reinjection, or spectral conclusion follows from (13)–(21).
