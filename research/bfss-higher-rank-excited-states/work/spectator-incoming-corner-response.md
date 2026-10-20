# Spectator incoming corner response

Date: 2026-10-20. Batch: 067. Status: a uniform response bound for actual discarded incoming data with a fixed classical selected expanding amplitude; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [actual complete incoming flux row](spectator-incoming-flux-gain.md), [retained return inverse](spectator-logarithmic-return-leakage.md), and [weighted full-normal cone](spectator-mesoscopic-incoming-localization.md). No unchanged coefficient or certificate is recomputed.

The result removes the logarithmic amplification from one specified part of the discarded input. It does not show that this input is small, and it does not control the rest-only input with small selected expanding coordinate.

## Result

Keep the actual full operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3}
\tag{1}
$$

on the inherited minimal graph domain, with all 45 configuration variables and the full Clifford and intertwiner fiber. On the common positive \(c\)-crossing section, use the actual complete local flux transfer \(U\), its retained/discarded partition, and the accepted inverse:

$$
E^2+F^2=I,\qquad
M=EUE,\qquad N=EUF,\qquad
\mathscr R=(I-M)^{-1},\qquad
\|\mathscr R\|\le CL.
\tag{2}
$$

Here

$$
r=\epsilon h^{1/6},\qquad
\theta=h/r^2,\qquad
L=\log(K_0^2r^2/h).
\tag{3}
$$

The complete transfer is the covered wider branch from [incoming flux gain](spectator-incoming-flux-gain.md#actual-wider-section). Its whole flight and every subsequent retained flight stay in a fixed full-normal tube \(|y|\le C_2r\) inside the certified occupied neighborhood. Their flight durations have a fixed positive lower bound \(\tau_-\) and a fixed finite upper bound.

Fix any \(d>0\). Let \(\Pi_d\) be a bounded smooth section cutoff supported inside the domain of that actual complete branch, with slightly enlarged support satisfying

$$
|X|\ge dr,\qquad |y|\le C_1r.
\tag{4}
$$

All stable, middle, and spin-three components allowed by this cap are retained. There is a constant \(C_d<\infty\), independent of \(h\), such that

$$
\boxed{
\|\mathscr R N\Pi_d\|\le C_d.
}
\tag{5}
$$

Thus the response to this actual discarded flux is uniformly bounded, improving the \(C\sqrt L\) bound for arbitrary complete incoming flux. No uniformity is asserted as \(d\downarrow0\).

More precisely, there is an integer \(J_d\), independent of \(h\), for which

$$
\boxed{
\|M^{J_d}N\Pi_d\|=O(\theta^\infty).
}
\tag{6}
$$

This estimate concerns a fixed number of actual full-fiber returns. It uses no propagation theorem over a time increasing with \(h^{-1}\).

## A cone covering the incoming corner

Let

$$
\xi_b=(b,p_b)=X\oplus\Xi\oplus Z
\tag{7}
$$

be the complete perpendicular phase vector in uniformly bounded linear adapted coordinates. The accepted finite-time Lyapunov forms obey

$$
\begin{aligned}
m|X|^2&\le q_u\le M_0|X|^2,\\
m(|\Xi|^2+|Z|^2)&\le q_F
\le M_0(|\Xi|^2+|Z|^2).
\end{aligned}
\tag{8}
$$

Choose a new fixed negative weight

$$
0<\rho_d\le
\min\left(1,\frac{m d^2}{2M_0 C_F}\right),
\qquad
|\Xi|^2+|Z|^2\le C_Fr^2
\tag{9}
$$

on the enlarged input cap. Set \(q_d=q_u-\rho_dq_F\). Then every input in (4) satisfies

$$
q_d\ge a_dr^2,\qquad a_d=\frac{m d^2}{2}>0.
\tag{10}
$$

This is a second choice of weight, adapted to the corner cutoff. It need not equal the weight used previously to identify the negative high-weight incoming cone.

The weighted-cone proof applies to every fixed \(\rho_d>0\). After reducing the fixed normal radius, it gives

$$
H_pq_d\ge2\sigma\Omega q_d+\delta_d|\xi_b|^2,
\qquad \delta_d>0,
\tag{11}
$$

for the complete actual nonlinear scalar flow. No complementary normal variable is set to zero. With \(M_d=\sup\|Q_d\|\) and the occupied energy-band lower rate \(\Omega_->0\), put

$$
\beta_d=\sigma\Omega_-+\frac{\delta_d}{2M_d}>0.
\tag{12}
$$

As long as the trajectory stays in the region of (11),

$$
q_d(t)\ge a_dr^2e^{2\beta_dt}.
\tag{13}
$$

The nonlinear normal coordinates used in the actual section cutoff differ from the linear bundle coordinates at higher normal order. On a radius-\(C_1r\) input cap this changes (10) by \(O(r^4)\). A fixed reduction of \(a_d\) preserves (10) for small \(h\).

## A fixed maximum number of retained returns

Every completely retained chain lies in \(|y|\le C_2r\), so at every intermediate time

$$
q_d(t)\le M_d|\xi_b(t)|^2
\le M_dC_2^2r^2.
\tag{14}
$$

Combining (13) and (14) gives the fixed residence bound

$$
T\le T_d
=\frac1{2\beta_d}
\log\frac{M_dC_2^2}{a_d}.
\tag{15}
$$

Enlarge the harmless constants if the displayed logarithm is nonpositive. Both \(T_d\) and the resulting return count may be large, but they are independent of \(h\).

Choose an integer \(J_d\) such that the initial complete transfer followed by \(J_d\) retained transfers has minimum total duration strictly greater than \(T_d\):

$$
(J_d+1)\tau_->T_d.
\tag{16}
$$

There is no actual scalar trajectory in the canonical relation of

$$
M^{J_d}N\Pi_d.
\tag{17}
$$

Indeed, each nonzero cutoff factor requires its intermediate phase point to lie in the retained patch, and the definition of the actual branch requires the whole intervening flight to lie in the prescribed full-normal tube. Equations (13)–(16) then contradict each other. This uses the whole-flight requirement; endpoint localization alone would not suffice.

All factors in (17) are actual finite-time local Fourier integral operators and smooth section cutoffs. Their number is fixed. Slightly nested supports preserve the strict geometric separation in (16). The uniform radius-\(r\) calculus, with parameter \(\theta=h/r^2\), therefore gives (6) by finite composition and nonstationary phase. The full Hermitian Clifford transport remains in the amplitude and does not alter the empty canonical relation.

The occupied neighborhood does not create a hidden logarithmic-time assumption here. The total time in (16) is fixed. Its actual invariant-cutoff drift is \(O(r^2T_d)\to0\), so a fixed occupied buffer suffices for small \(h\). The conclusion also holds in every inherited physical sector because the scalar cutoffs and cone construction preserve the accepted covariance.

## Exact response identity

The inverse identity

$$
\mathscr R
=\sum_{j=0}^{J_d-1}M^j+\mathscr R M^{J_d}
\tag{18}
$$

gives

$$
\mathscr R N\Pi_d
=\sum_{j=0}^{J_d-1}M^jN\Pi_d
+\mathscr R M^{J_d}N\Pi_d.
\tag{19}
$$

The finite sum has uniformly bounded norm, since the complete local transfer and its smooth compressions are bounded in the full flux norm. The final term is \(O(L\theta^A)\) for arbitrary \(A\), by (2) and (6). It tends to zero, proving (5).

For incoming flux \(y_-\) and the physical propagation source \(g\), the actual retained trace obeys

$$
x=\mathscr R Ny_-+\mathscr R Eg.
\tag{20}
$$

Choose the corner cutoff as part of an exact smooth two-channel partition, \(\Pi_d^2+\widehat\Pi_d^{\,2}=I\), with the enlarged microsupport of \(\Pi_d\) still satisfying (4). Inserting this partition in (20), the estimates give

$$
\boxed{
\|x\|
\le C_d\|\Pi_dy_-\|
+C\sqrt L\,\|\widehat\Pi_dy_-\|
+CL\,\|g\|,
}
\tag{21}
$$

after the usual harmless cutoff enlargement. These are smooth contractions, not orthogonal sharp projections. Formula (21) does not bound either incoming vector by the residual.

The propagation source \(g\) retains the physical residual, uncovered preimages, and any nontransported lateral commutator exactly as in the complete-flux construction. No boundary condition at infinity is introduced. The statement is first a bounded operator estimate on the full flux trace space; applying it to a properly localized minimal-domain vector uses the accepted graph-continuous Poisson/Green construction.

## Relation to the logarithmic incoming corner

On the selected incoming face, the component previously called the weak corner has

$$
|\Xi|\asymp r,\qquad |X|\ge d_\rho r,
\tag{22}
$$

and logarithmic weight at most \(A_\rho/L\). Its actual finite Poisson transfer into the common section preserves a positive \(q_d\) margin after choosing \(\rho_d\) for this fixed lower expanding amplitude. If that transfer lies in the covered complete branch, (5) applies. Thus this covered weak-corner input has a uniform response bound; it need not be paid with the general \(\sqrt L\) amplification.

A selected-face point is not automatically a point of the common \(c\)-section. The actual transfer and its domain must be specified. If it exits the covered branch or crosses an unaccounted interface before reaching the section, its flux remains an additional source.

The uncovered alternative is concrete. Data may have \(|X|=O(\sqrt h)\) while stable and middle perpendicular components have size \(r\). Then (4) fails for every fixed \(d>0\). The incoming logarithmic weight can be of order one, and the total selected oscillator number need not be bounded. Neither the corner result nor the \(\log(1+N_{\mathrm{sel}})/L\) rest-boundary estimate makes such input small.

The result therefore improves one actual source column of the return problem. It does not remove the complete rest boundary or construct a global approximate eigenfamily.
