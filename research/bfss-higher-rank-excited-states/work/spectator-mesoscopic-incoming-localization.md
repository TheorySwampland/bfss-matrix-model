# Spectator mesoscopic incoming localization

Date: 2026-10-20. Batch: 066. Status: an actual full-normal exterior excursion requirement for selected-face recycling, with a refinement identifying the incoming logarithmic face weight. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [strict selected return cone](spectator-selected-return-cone.md), [selected boundary flux](spectator-selected-boundary-flux.md), and [full-fiber logarithmic return leakage](spectator-logarithmic-return-leakage.md). No unchanged coefficient or certificate is recomputed.

The result concerns the complete scalar principal Hamiltonian underlying

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3},
\qquad \zeta\in\mathbb R.
\tag{1}
$$

All 45 configuration variables remain present. Its quantum use retains the full Clifford and intertwiner fiber and the actual minimal graph domain. A scalar dynamical statement below does not introduce a reducing quantum sector.

## Result

Fix a compact occupied set inside the accepted open region on a fixed positive energy band. Let \(r=\epsilon h^{1/6}\), with fixed sufficiently small \(\epsilon>0\), and retain all normal phase variables

$$
y=(\zeta_b,\gamma),\qquad
\zeta_b=(b,p_b)\in\mathbb R^{60},\qquad
\gamma=(c,p_c)\in\mathbb R^{14}.
\tag{2}
$$

The symbol \(\zeta_b\) in (2) is a perpendicular phase vector, distinct from the real spectral parameter in (1).

There are fixed constants \(C,\eta,\beta,\Lambda>0\) and a smooth quadratic form \(q_\rho(z,\zeta_b)\) such that the following holds.

Start on an actual selected outgoing face

$$
|X|\ge c_Xr,\qquad
|\Xi|^2+|Z|^2\le C_Fr^2,\qquad
|y|\le Cr,
\tag{3}
$$

over the compact occupied set. Here \((X,\Xi)\) are the eighteen selected pairs and \(Z\) contains the remaining twenty-four perpendicular phase coordinates. The constants in (3) are fixed, and no complementary component is required to vanish. Put

$$
\ell_h=\log(1/h),\qquad
R_h=\frac{\eta}{\sqrt{\ell_h}}.
\tag{4}
$$

For all sufficiently small \(h\), the actual trajectory reaches the full normal radius \(R_h\) before its occupied invariant cutoff can leave the certified occupied neighborhood. If \(\tau_h\) is that first radius-\(R_h\) exit, then

$$
\frac1\Lambda\log\frac{R_h}{Cr}
\le \tau_h
\le
\frac1\beta\log\left(C\frac{R_h}{r}\right)
=O(\ell_h).
\tag{5}
$$

Until that exit, it cannot reach an incoming face satisfying

$$
|\Xi|\ge c_\Xi r,\qquad |X|\le d_\rho r,
\tag{6}
$$

where \(d_\rho>0\) is a fixed constant. The remaining perpendicular coordinates in (6) are arbitrary within the normal region. The same prohibition applies to any target with \(q_\rho\) smaller than its initial positive value.

Consequently, any actual recycling from (3) to (6), even after arbitrarily many spin-three returns, must first make an excursion from radius \(O(h^{1/6})\) to radius comparable to \((\log(1/h))^{-1/2}\). The ratio of these radii tends to infinity. This is a statement about a larger actual exterior region; it is not a restatement of a fixed-factor thin-return separation.

## A form adapted to the complete outgoing face

The accepted perpendicular cocycle over the occupied flow has the smooth splitting

$$
\mathbb R^{60}=E^u_z\oplus F_z,\qquad
F_z=E^s_z\oplus E^0_z,\qquad
\dim E^u=18.
\tag{7}
$$

Let \(\Pi_u,\Pi_F\) be its projections, and use the accepted shift \(\sigma=1/200\). With the same finite \(T_*\) as in the strict-cone construction, set

$$
\begin{aligned}
q_u(z,\xi)
&=\int_{-T_*}^{0}
 \left|e^{-\sigma\Omega(z)t}\Phi_z(t)\Pi_u(z)\xi\right|^2\,dt,\\
q_F(z,\xi)
&=\int_{0}^{T_*}
 \left|e^{-\sigma\Omega(z)t}\Phi_z(t)\Pi_F(z)\xi\right|^2\,dt.
\end{aligned}
\tag{8}
$$

Both forms are positive definite on their indicated subspaces. For a fixed \(0<\rho\le1\), define

$$
q_\rho=q_u-\rho q_F
=\xi^{\mathsf T}Q_\rho(z)\xi.
\tag{9}
$$

Changing the negative weight does not change the invariant splitting. The shifted linear-flow identity now gives

$$
\begin{aligned}
X_\Sigma Q_\rho
&+(A_b-\sigma\Omega I)^{\mathsf T}Q_\rho
 +Q_\rho(A_b-\sigma\Omega I)\\
&\ge
\frac34\bigl(\Pi_u^{\mathsf T}\Pi_u
 +\rho\Pi_F^{\mathsf T}\Pi_F\bigr)
\ge \frac{3\rho}{8}I.
\end{aligned}
\tag{10}
$$

The last inequality uses \(\Pi_u+\Pi_F=I\), without assuming orthogonality.

In uniformly bounded linear adapted coordinates, there are fixed \(0<m<M\) such that

$$
\begin{aligned}
m|X|^2&\le q_u\le M|X|^2,\\
m(|\Xi|^2+|Z|^2)&\le q_F\le M(|\Xi|^2+|Z|^2).
\end{aligned}
\tag{11}
$$

Choose

$$
0<\rho\le
\min\left(1,\frac{m c_X^2}{2M C_F}\right).
\tag{12}
$$

Then every point in (3) satisfies

$$
q_\rho\ge a r^2,\qquad a=\frac{m c_X^2}{2}>0.
\tag{13}
$$

Thus the positive cone contains the entire bounded selected outgoing face, including its stable and middle perpendicular components. This avoids adding a small-middle hypothesis merely to invoke the balanced cone from batch 065.

Conversely, choose \(d_\rho>0\) with

$$
M d_\rho^2\le \frac{\rho m c_\Xi^2}{2}.
\tag{14}
$$

Every point in (6) then has

$$
q_\rho\le -a_\rho r^2,\qquad
a_\rho=\frac{\rho m c_\Xi^2}{2}>0.
\tag{15}
$$

The contribution of \(Z\) only strengthens this negative inequality. The accepted nonlinear canonical normal coordinates differ from these linear bundle coordinates at higher normal order. On the radius-\(Cr\) faces their contribution to (13) and (15) is \(O(r^4)\), so the strict inequalities persist after reducing the displayed fixed margins.

## Actual full-normal inequality

Separate perpendicular and spin-three parity gives the accepted exact structure

$$
\dot z=X_\Sigma(z)+R_z(z,y),\qquad
\dot\zeta_b=[A_b(z)+R_b(z,y)]\zeta_b,
\tag{16}
$$

with

$$
|R_z|\le C|y|^2,\qquad
\|R_b\|\le C|y|^2.
\tag{17}
$$

There is no additive perpendicular forcing. In particular, all complementary spin-three directions are included in (17).

The additional derivative of (9) is

$$
DQ_\rho[R_z]+R_b^{\mathsf T}Q_\rho+Q_\rho R_b.
\tag{18}
$$

Its norm is at most \(C_\rho|y|^2\) on a fixed compact occupied neighborhood. Choose a fixed radius \(r_{0,\rho}>0\) so that (18) is bounded by \(3\rho/16\) whenever \(|y|\le r_{0,\rho}\). Then the actual full flow satisfies

$$
\dot q_\rho
\ge 2\sigma\Omega(z)q_\rho
 +\delta_\rho|\zeta_b|^2,\qquad
\delta_\rho=\frac{3\rho}{16}.
\tag{19}
$$

Writing \(M_\rho=\sup\|Q_\rho\|\) and taking the minimum \(\Omega_->0\) over that compact occupied neighborhood, define

$$
\beta=\sigma\Omega_-+\frac{\delta_\rho}{2M_\rho}>0.
\tag{20}
$$

The cone \(q_\rho\ge0\), away from \(\zeta_b=0\), is strictly forward invariant. Inside it,

$$
q_\rho(t)\ge q_\rho(0)e^{2\beta t}.
\tag{21}
$$

These statements retain the complete scalar flow. They do not require the complementary spin-three flow to be stable or periodic.

## Occupied retention on the larger excursion

Let \(0\le\chi_{\mathrm{occ}}\le1\) be an accepted smooth occupied invariant cutoff, equal to one on the initial compact set, with compact support strictly inside the certified occupied region. It satisfies

$$
X_\Sigma\chi_{\mathrm{occ}}=0,\qquad
\left|\frac d{dt}\chi_{\mathrm{occ}}(z(t))\right|
\le C_\chi |y(t)|^2.
\tag{22}
$$

Take the working occupied neighborhood to contain \(\{\chi_{\mathrm{occ}}\ge1/2\}\). While \(|y|\le R\le r_{0,\rho}\) and the occupied point stays in that neighborhood, (13), (21), and \(q_\rho\le M_\rho|y|^2\) imply a residence time bound

$$
T_R=\frac1\beta
\log\left(\sqrt{\frac{M_\rho}{a}}\,\frac Rr\right).
\tag{23}
$$

More precisely, remaining strictly inside radius \(R\) for longer than \(T_R\) contradicts (21).

Choose \(R=R_h\) from (4). Then

$$
R_h^2T_{R_h}
=\frac{\eta^2}{6\beta}+o(1).
\tag{24}
$$

Fix \(\eta>0\) so small that \(C_\chi\eta^2/(6\beta)<1/4\). For sufficiently small \(h\), (22) cannot lower the occupied cutoff from one to \(1/2\) before \(T_{R_h}\). A first-exit argument therefore proves that the radius-\(R_h\) exit occurs first and gives the upper bound in (5).

This argument controls occupied energy, angular momentum, and polarization through their invariant neighborhood. It does not compare the actual occupied motion with one phase-synchronized reference orbit. In particular, an accumulated occupied phase error is not substituted for the cutoff estimate (22).

The exact normal fixed set and smoothness also give

$$
|\dot y|\le\Lambda |y|
\tag{25}
$$

uniformly in the same compact region. Integrating (25) from \(|y(0)|\le Cr\) to the first value \(R_h\) proves the lower bound in (5). Thus a return through the necessary larger exterior cannot occur after only a uniformly bounded flight time.

The argument permits all physical zero-charge initial data in the indicated faces. The actual Hamiltonian conserves those charges; no extra charge condition is imposed during the excursion.

## Which incoming face weight is covered

The actual logarithmic selected-face calculation uses

$$
w(t)=\frac1L\log\frac{t+K^2r^2}{t+h},\qquad
L=\log(K^2r^2/h),\qquad 0\le w\le1.
\tag{26}
$$

On a selected incoming face \(|\Xi|\asymp r\), its weight is \(w(|X|^2)\). For \(|X|\ge d_\rho r\), one has the exact upper bound

$$
w(|X|^2)\le\frac{A_\rho}{L},\qquad
A_\rho=\log\left(1+\frac{K^2}{d_\rho^2}\right).
\tag{27}
$$

Therefore every incoming point carrying weight greater than \(A_\rho/L\) lies in the negative cone (15), after choosing slightly nested face cutoffs to preserve a strict margin. Such incoming flux cannot be supplied by a trajectory from the outgoing face (3) which remains inside the radius-\(R_h\) region.

The incoming portion not covered by that cone has only \(O(1/L)\) logarithmic weight. This term is retained: its size is comparable to the scale of the interior logarithmic positivity, so it cannot simply be absorbed or deleted. In quantum form it is bounded by \(C h/L\) times an enlarged incoming-corner norm, plus the already established face-ordering error.

In particular, an incoming face component with \(|X|=O(\sqrt h)\) is in the negative cone for all sufficiently small \(h\). More generally, any fixed positive lower bound on \(w(|X|^2)\) forces \(|X|/r\to0\). The conclusion covers the part of the logarithmic incoming flux most concentrated toward the selected stable direction.

## Matching consequence and limitation

The actual first-return source identity contains \(EUF^2b\), where \(E^2+F^2=I\), \(b\) is the full incoming flux trace, and \(U\) is the actual full-fiber return. It must not be replaced by zero. The companion [incoming flux calculation](spectator-incoming-flux-gain.md) improves the response to that genuine discarded input: if \(M=EUE\), \(N=EUF\), and \(R=(I-M)^{-1}\), then

$$
NN^*\le I-MM^*,\qquad
RNN^*R^*\le R+R^*-I.
\tag{28}
$$

The accepted \(\|R\|\le CL\) consequently gives a response of size \(C\sqrt L\) to the discarded flux vector \(Fb\), rather than the \(CL\) bound for an arbitrary source. The finite-preimage section construction in that note applies (28) to actual incoming data. Its reverse-row argument gives the same bound in terms of complete wider outgoing flux, without assuming that the discarded part itself recurs.

That calculation also removes a separated occupied transition as an order-one source for an inner retained output. If \(\Pi_0\) is an inner output cutoff and \(J_{\mathrm{occ}}\) is supported across a fixed occupied-invariant separation, the actual one-flight invariant drift and the complete row give

$$
\|\Pi_0 R N J_{\mathrm{occ}}\|
\le C L^{3/2}(r^2+h/r^2)
=o(1).
\tag{29}
$$

This is a quantitative incoming estimate. It uses a fixed occupied separator, not an assumption that every occupied cutoff commutator vanishes. Physical residuals still enter with \(CL/h\), and uncovered normal or branch input remains explicit.

The present geometric result identifies where one important part of that discarded input must originate. Recycling from the selected outgoing face into the incoming portion above (27) must pass through the larger normal exterior (4). The rest-only boundary remains different: it can inject data with small selected amplitude, and neither (19) nor (28) bounds all such data by a vanishing quantity.

No long-time Egorov estimate is inferred from the classical logarithmic residence interval. The companion [quantum cone barrier](spectator-mesoscopic-quantum-cone-barrier.md) instead quantizes a bounded monotone function of \(q_\rho/|\zeta_b|^2\) and \(q_\rho/r^2\). It proves the actual full-operator local inequality

$$
\frac ih[P_{h,\zeta},B_h]\ge-C\theta I,\qquad
\theta=h/r^2,
\tag{30}
$$

with all complementary normal directions present. Through the inherited Poisson/Green current, an actual retained excursion \(\mathcal T_h\) assembled from uniformly controlled finite pieces with total time \(T_h\le C\ell_h\) obeys

$$
\|\Pi_-\mathcal T_h\Pi_+\|
\le C\sqrt{\theta(1+T_h)}
=O(h^{1/3}\sqrt{\ell_h}).
\tag{31}
$$

Here \(\Pi_+\) and \(\Pi_-\) are the positive outgoing and negative incoming cutoffs described above. Its inhomogeneous version retains the complete effective source with coefficient \(C\sqrt{1+T_h}/h\). In particular, nontransported outer, rest, and occupied cutoff sources are not assigned the size of the physical residual.

Since \(L\sqrt{\theta(1+T_h)}\to0\), a feedback term with an established factorization through this retained selected excursion is perturbative after the \(O(L)\) return inverse. This is a quantitative suppression of that actual component of incoming recycling. It does not assert that every term in \(EUF^2b\) has this factorization. The full Clifford transport and minimal graph-domain source terms remain in the construction.

There are also two distinct actual exterior mechanisms. The [rest-action bottleneck](spectator-rest-action-bottleneck.md) proves an \(r^{-2}\) lower bound for inward passage across a fixed tetrahedral action annulus under a stated \(O(r^2)\) occupied-alignment condition, retaining all normal modes; its exact selected-perpendicular subsystem is a nonempty example. At larger radii, the [planar spin-three escape](spectator-planar-c-escape.md) and [nonlinear free-spin-three escape](spectator-free-c-nonlinear-escape.md) construct actual no-return subsets. No connection from all radius-\(R_h\) selected exits into those subsets has been proved.

Accordingly these results do not determine the complete real approximate spectrum. They strengthen the actual incoming matching problem by locating selected recycling beyond every fixed multiple of the original thin radius and by identifying the incoming logarithmic corner that must still be paid for.
