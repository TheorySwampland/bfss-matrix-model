# Parabolic core access time

Date: 2026-10-16. Batch: 053. Status: an exact lower bound on the time required for the same central outgoing family to revisit a shrinking breathing-core port. It separates a logarithmic coherent continuation from the polynomial classical time required for that port. The bound concerns the central invariant subsystem; it is not a confinement statement for transverse or anisotropic trajectories. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The exact central equations, the fixed departure section, and their connection to the selected compact source are given in [global central return](central-branch-global-return.md) and [finite central return response](finite-central-return-response.md). The smooth local Hamiltonian used below is the actual finite normal form in [exact periodic outgoing eikonal](exact-periodic-outgoing-eikonal.md), rather than a quartic truncation.

## Local clock

On a fixed compact positive-action interval, the exact central Hamiltonian in its periodic canonical chart is

$$
H(\theta,J,r,p)
=h_0(J)+\frac{p^2}{4}-\frac{r^4}{21}
+R_5(\theta,J,r,p),
\qquad w(r)=1,\quad w(p)=2.
\tag{1}
$$

The complete smooth remainder has weighted order at least five, uniformly with its fixed derivatives and uniformly in $J$. In particular, on the weighted ball $|r|\le s$, $|p|\le s^2$,

$$
|R_{5,p}|\le Cs^3,\qquad
|R_{5,r}|\le Cs^4,\qquad
|R_{5,\theta}|\le Cs^5.
\tag{2}
$$

These estimates hold on a ball, including $r=0$; they do not assume a radial cone $|p|\le Cr^2$. Smooth weighted Taylor vanishing is the relevant hypothesis. Define

$$
Q=r^4+p^2,\qquad \rho=Q^{1/4}.
\tag{3}
$$

For $Q>0$, Hamilton's equations and (2) give

$$
\begin{aligned}
\dot Q
&=4r^3\left(\frac p2+R_{5,p}\right)
+2p\left(\frac{4r^3}{21}-R_{5,r}\right),\\
|\dot Q|&\le C Q^{5/4},\qquad
|\dot\rho|\le C\rho^2,\qquad
\left|\frac{d}{dt}\rho^{-1}\right|\le C.
\end{aligned}
\tag{4}
$$

The constants depend on the fixed chart and action interval. No small constant, averaged trajectory, sign of $p$, or cancellation in $\dot Q$ is needed. If the trajectory reaches $Q=0$ at finite time, invariance and uniqueness force $r=p=0$ identically. Thus every nontrivial outgoing central trajectory has $Q>0$ whenever it is in this chart.

For comparison, if the fast action is also to be included, set $\widehat Q=Q+|J-J_0|$. Its almost-everywhere derivative obeys $|\dot{\widehat Q}|\le C\widehat Q^{5/4}$, because $\dot J=-R_{5,\theta}$. The radial estimate (4) is stronger for the access question: it requires only that $J$ remain in the fixed compact interval, rather than a prescribed $J-J_0$ scale.

## Exact energy and reentry

Fix the energy $E_0=h_0(J_0)>0$ of the selected outgoing graph. More generally, allow $|E-E_0|\le\delta_E$, with a fixed sufficiently small $\delta_E$. Since $h_0'(J)>0$, the exact energy equation in the local chart implies

$$
|J-J_0|\le C\bigl(|E-E_0|+\rho^4\bigr)
\tag{5}
$$

after the chart is reduced once. Consequently a sufficiently small fixed weighted neighborhood and this fixed energy interval keep $J$ strictly inside the action interval. A trajectory cannot enter that neighborhood through an artificial action-chart edge. This is why the use of (4) is valid even when the approach time grows. The principal spectral shift $E=E_0+\varepsilon^4x$ with fixed real $x$ satisfies the same condition for small $h$.

Choose a small fixed weighted radius $\rho_*>0$ inside this neighborhood and start the clock when the selected trajectory has departed through a larger fixed local outgoing section. Suppose it later reaches a point with

$$
|r(t)|\le A s,\qquad |p(t)|\le A s^2,
\qquad 0<s\ll\rho_*.
\tag{6}
$$

Let $t_0$ be its last inward crossing of $\rho=\rho_*$ before $t$. Its existence follows from the fixed departure and continuity. On $[t_0,t]$ the trajectory remains in the chart, so integrating (4) gives

$$
t-t_0
\ge \frac1C\left(\frac1{C_A s}-\frac1{\rho_*}\right),
\qquad C_A=(A^4+A^2)^{1/4}.
\tag{7}
$$

In particular, for sufficiently small $s$, every such revisit takes at least $c_A s^{-1}$ semiclassical Hamilton time after departure. Multiple preceding excursions only increase the available elapsed time. The argument imposes no bound on their height and does not assume a globally defined first-return map.

The same integration gives a useful local lower bound at any elapsed time $T$:

$$
\rho(T)\ge \frac{c}{1+T}
\tag{8}
$$

whenever the departing central trajectory has reentered the fixed local chart. Its Euclidean normal phase distance from the breathing family is at least $c\rho(T)^2$, since $|r|+|p|\ge c(r^4+p^2)^{1/2}$ there. The local canonical and physical phase charts have uniformly bounded inverses. Thus an actual central approach to the breathing orbit cannot be exponentially fast in this neighborhood.

## Consequence for the selected port

Keep $\varepsilon=h^{1/3}$ and the same source family as in [target-height compact core response](target-height-compact-core-response.md). The genuine normal incoming port has the radial phase scales $r=O(\varepsilon)$, $p=O(\varepsilon^2)$. Equation (7) requires

$$
T_{\mathrm{core}}\ge c\varepsilon^{-1}=ch^{-1/3}.
\tag{9}
$$

Even the enlarged entry shell used in that source construction has $s=r_0=\varepsilon L=h^{7/24}$, $L=h^{-1/24}$, and $p=O(r_0^2)$; reaching this radial phase tube after the fixed departure requires

$$
T_{\mathrm{entry}}\ge ch^{-7/24}.
\tag{10}
$$

These are statements about classical radial phase tubes. A configuration-support cutoff alone does not impose the momentum condition in (6). The full compact source has additional massive, flat, and Clifford variables; no claim that all its quantum tails obey (6) is made. In a comparison with a specified incoming extractor, its actual radial momentum localization must be retained.

For every fixed $c_0>0$, a time $T_h=c_0\log(1/h)$ is smaller than both (9) and (10). Therefore a controlled continuation of the selected central packet over logarithmic time cannot, by central propagation alone, supply its coherent reinjection into either of these shrinking radial ports. At such a time (8) instead gives a radial phase separation at least a constant times $(\log(1/h))^{-2}$ when the center is in the breathing chart. A shrinking quantum packet remains much narrower than this gap throughout any logarithmic interval on which its full moment estimates are valid.

The time conversion is also relevant. For $T_h^{\mathrm{op}}=\varepsilon^{-4}(P_h-1)$, classical semiclassical time $T$ corresponds to original operator time $\varepsilon T$. The true core-access scale (9) is therefore at least order one in original time; a logarithmic continuation uses only $O(\varepsilon\log(1/h))$ original time. A finite-height resolvent sums much longer histories. The local clock does not exclude such histories, late transverse departure, coherent cancellation, or an exact point eigenstate.

The obstruction is thus quantitative rather than a lack of another fixed transport order: logarithmic control of the full return is compatible with central access to the incoming quartic port only at a parametrically later time. Passing from that continuation to a real-axis reflection or radiation statement requires a method that reaches this later scale, or an actual conversion out of the central corridor.
