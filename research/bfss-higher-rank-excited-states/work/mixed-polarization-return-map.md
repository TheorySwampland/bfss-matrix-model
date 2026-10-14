# Action transfer between large mixed-polarization excursions

Date: 2026-10-14. Batch: 036. Status: an analytic central-passage map with a controlled small-action error, an outer-excursion asymptotic, and new numerical illustrations; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This continues the [turnaround theorem](nonlinear-valley-turnaround.md); it does not repeat its proof or infer a quantum spectral conclusion.

Batch 037 continuation: the [nested-return construction](mixed-polarization-nested-return.md) uses the uniform continuous estimates below to select one exact trajectory with infinitely many geometrically growing, alternating excursions. A fixed central section and nested compact intervals resolve the deterministic phase issue; no quantum conclusion follows.

## Result

For the exact constrained system

\[
\ddot q=-2q^3-4qd^2,\qquad
\ddot d=-6q^2d,
\qquad
E=3\dot q^2+2\dot d^2+3q^4+12q^2d^2,
\tag{1}
\]

a central crossing can reduce the transverse oscillator action. In suitable incoming and outgoing WKB quadrature axes its leading transfer matrix is exactly

\[
S=\operatorname{diag}(\sqrt2+1,\sqrt2-1).
\tag{2}
\]

Writing the incoming action and phase as \((J,\phi)\), this gives

\[
\boxed{\qquad
J_+=J\left[3+2\sqrt2\cos(2\phi)+O(J^{2/5})\right].
\qquad}
\tag{3}
\]

The error is uniform in phase and on a compact positive-energy interval, for the matching convention specified below. It retains the \(q^4\) term and the longitudinal backreaction. The action multiplier ranges from \(3-2\sqrt2\) to \(3+2\sqrt2\); a crossing therefore has both contracting and expanding action sectors.

An excursion with small outgoing action \(J_+\) has

\[
d_{\max}=\frac{E}{2J_+}\,[1+O(J_+^{2/5})],
\qquad
T_{\mathrm{exc}}=\frac{4\sqrt{E/2}}{J_+}\,[1+O(J_+^{2/5})],
\tag{4}
\]

and its large oscillator phase is

\[
\Theta_E(J_+)
=\frac{4\sqrt2}{3}\frac{E^{3/2}}{J_+^2}
[1+O(J_+^{2/5})].
\tag{5}
\]

Consequently there are exact appropriately phased trajectories whose next large excursion is taller than the preceding one by a factor tending to \(3+2\sqrt2\approx5.8284\). The preceding action barrier does not impose a nondecreasing action across central crossings.

Equations (3)–(5) do **not** yet prove that one exact trajectory has excursion heights tending to infinity. The relative phase error in (5) is an absolute error of order \(J_+^{-8/5}\), which is large modulo \(2\pi\). Repeated contracting phases require an actual dynamical selection argument, not independent choices of phase at successive crossings. The present result gives the action-transfer mechanism and identifies this precise remaining gap.

## Action convention and matching scale

Fix \(E\) in a compact subset of \((0,\infty)\), and put

\[
v=\sqrt{E/2}.
\]

For \(r=|d|>0\), define

\[
e=\dot q^2+4r^2q^2+q^4,
\qquad
\mathcal J=\frac32\left(\frac er+
\frac{\dot r}{r^2}q\dot q\right).
\tag{6}
\]

This is the corrected action from the turnaround note, multiplied by \(3/2\). Its leading harmonic part is the canonical oscillator action

\[
J_h=\frac{3(\dot q^2+4r^2q^2)}{2r}
=\frac{E_{q,\mathrm{harmonic}}}{2r}.
\]

For small incoming action \(J\), match the central and outer regions at

\[
r=D=J^{-1/5}.
\tag{7}
\]

The normalization in (7) is convenient on a fixed energy interval; dimensional rescaling changes only constants. Incoming and outgoing actions remain comparable by constants independent of \(J\), so one common matching level can be used across each passage. The scale separation is

\[
1\ll D\ll J^{-1},\qquad
D^{-2}=J^{2/5},\qquad JD^3=J^{2/5}.
\]

At these sections the harmonic and corrected actions differ relatively by \(O(D^{-2})\). The matching action and phase below use the corrected action and the WKB phase referred to the actual central crossing. They are smooth local coordinates for nonzero small action; no claim that (6) alone is an exact global canonical coordinate is needed.

## Exact Weber transfer

On the central crossing scale, a small-action trajectory has \(d(t)=vt+o(1)\), after choosing its crossing time as \(t=0\). The leading transverse equation is

\[
\ddot q+4v^2t^2q=0.
\tag{8}
\]

This approximation is used only for the leading transfer; its error in the full equations is estimated in the next section. A real even/odd basis for (8) is proportional to

\[
f_e(t)=\sqrt{|t|}\,J_{-1/4}(vt^2),\qquad
f_o(t)=\operatorname{sgn}(t)\sqrt{|t|}\,J_{1/4}(vt^2).
\tag{9}
\]

Their values at zero are interpreted by their regular limits. Substitution in (8) verifies the Bessel equation directly. The large-argument expansion gives the respective oscillatory factors

\[
\cos(vt^2-\pi/8),\qquad
\operatorname{sgn}(t)\cos(vt^2-3\pi/8).
\]

Use the monotonically increasing WKB phase

\[
\theta(t)=\operatorname{sgn}(t)vt^2,
\]

and normalize the real quadratures by

\[
q\sim\frac{Q\cos\theta+P\sin\theta}{\sqrt{12|d|}},
\qquad
p_q=6\dot q\sim
\sqrt{12|d|}(-Q\sin\theta+P\cos\theta).
\tag{10}
\]

Then \(J=(Q^2+P^2)/2\). Absorb the constant amplitudes of the two solutions in (9) into coefficients \((a,b)\). With \(c=\cos(\pi/8)\), \(s=\sin(\pi/8)\), their incoming and outgoing quadratures satisfy

\[
\begin{pmatrix}Q_-\\P_-\end{pmatrix}
=\begin{pmatrix}c&-s\\-s&c\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix},
\qquad
\begin{pmatrix}Q_+\\P_+\end{pmatrix}
=\begin{pmatrix}c&s\\s&c\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
\]

Therefore

\[
\begin{pmatrix}Q_+\\P_+\end{pmatrix}
=\begin{pmatrix}\sqrt2&1\\1&\sqrt2\end{pmatrix}
\begin{pmatrix}Q_-\\P_-\end{pmatrix}.
\tag{11}
\]

Its determinant is one. A common canonical rotation through \(\pi/4\) diagonalizes it to (2). In these rotated axes,

\[
f(\phi)=3+2\sqrt2\cos(2\phi),
\qquad
F(\phi)=\arg\left((\sqrt2+1)\cos\phi
+i(\sqrt2-1)\sin\phi\right)
\tag{12}
\]

are the leading action multiplier and phase map. The continuous phase lift of \(F\) has degree one. Equivalently, the complex Bogoliubov coefficients have magnitudes \(|\alpha|=\sqrt2\), \(|\beta|=1\). These numbers are derived from (9)–(11), rather than assumed from an analogy with particle production.

## Error from the exact central passage

Here is a coarse uniform estimate sufficient for (3). For incoming action comparable to \(J\), the Weber solutions obey the weighted bounds

\[
|q(t)|\leq C\sqrt J(1+|t|)^{-1/2},\qquad
|\dot q(t)|\leq C\sqrt J(1+|t|)^{1/2}.
\tag{13}
\]

These hold for the exact passage as well by a bootstrap and variation of constants on \(|t|\leq CD\). First, the crossing energy gives \(\dot d(0)=v+O(J)\). Under (13), the exact longitudinal equation gives

\[
|\ddot d|\leq CJ,
\qquad
d(t)=vt+O\bigl(J(|t|+t^2)\bigr).
\tag{14}
\]

The coefficient perturbation relative to (8) is

\[
\delta a(t)=4(d(t)^2-v^2t^2)+2q(t)^2.
\]

In the Weber amplitude norm, variation of constants is controlled by

\[
\int_{-CD}^{CD}\frac{|\delta a(t)|}{1+|t|}\,dt
\leq CJD^3.
\tag{15}
\]

The \(2q^2\) term, which comes from the retained \(q^4\) potential, contributes only \(O(J)\) to this integral. The longitudinal backreaction gives the larger \(O(JD^3)\) term. Since \(JD^3\to0\), the resulting Gronwall estimate closes the bounds (13). It also guarantees positive longitudinal velocity across the matching window: its change is \(O(JD)\), while \(v\) is bounded away from zero.

The Weber large-argument remainder at \(|d|=D\) is \(O(D^{-2})\). The shift between the actual matching times and \(\pm D/v\), including its phase effect, is covered by \(O(JD^3)\). Thus the normalized quadrature transfer in the exact system is

\[
z_+=S z_-+O\!\left((D^{-2}+JD^3)|z_-|\right),
\tag{16}
\]

uniformly in incoming direction \(z_-/|z_-|\). With (7), this proves

\[
J_+=J f(\phi)+O(J^{7/5}),\qquad
\phi_+=F(\phi)+O(J^{2/5}).
\tag{17}
\]

These are estimates for each passage; differentiable error bounds strong enough for an infinite-return shadowing argument are not asserted here. In particular, small error in the passage action is not automatically small error in the phase accumulated during the following long excursion.

## Outer excursion with full energy

Consider the positive valley, with outgoing action \(J_0=\mathcal J\) at \(d=D\). The finite-distortion estimate of the turnaround note applies on both the outward and inward parts of the same excursion. On either part, integrating absolute values of \(\dot d\) gives

\[
\mathcal J(t)=J_0[1+O(D^{-2})]
\quad\text{while }d\geq D.
\tag{18}
\]

One can derive the leading longitudinal trajectory without assuming that \(\mathcal J\) is exactly conserved. Define a corrected longitudinal velocity

\[
W=\dot d-\frac{3q\dot q}{4d}.
\]

The exact equations and definition (6) give

\[
\boxed{\qquad
W'=-\frac{\mathcal J}{2}
+\frac{3\dot d}{2d^2}q\dot q
+\frac{9q^4}{4d}.
\qquad}
\tag{19}
\]

Using \(|q\dot q|\leq e/(4d)\), \(q^2\leq e/(4d^2)\), and (18),

\[
W'=-\frac{J_0}{2}[1+O(D^{-2})],
\qquad
W-\dot d=O(J_0/D).
\tag{20}
\]

The \(q^4\) contribution in (19) is smaller still, of size \(O(J_0^2/d^3)\). Conservation of the full energy gives the initial longitudinal velocity

\[
\dot d_{\mathrm{entry}}=v+O(J_0D).
\]

In the scaled time \(u=J_0(t-t_{\mathrm{entry}})\), (20) yields, uniformly over the outgoing and returning leg,

\[
W=v-\frac u2+O(D^{-2}+J_0D),
\qquad
J_0d=J_0D+vu-\frac{u^2}{4}
+O(D^{-2}+J_0D).
\tag{21}
\]

The leading parabola returns to its entry height at \(u=4v\), with nonzero return slope; its maximum occurs at \(u=2v\). Equations (4) follow because \(J_0D=O(J_0^{4/5})\) is smaller than \(D^{-2}=O(J_0^{2/5})\). At the actual turn, there is also the exact relation

\[
d_{\max}=\frac{E}{2\mathcal J_{\mathrm{turn}}},
\]

since \(\dot d=0\) makes the correction in (6) vanish.

Integrating the leading parabola gives

\[
\int 2d\,dt
=\frac{2}{J_0^2}\int_0^{4v}
\left(vu-\frac{u^2}{4}\right)du
\,[1+O(J_0^{2/5})]
=\frac{16v^3}{3J_0^2}[1+O(J_0^{2/5})].
\tag{22}
\]

This is (5). The small central pieces removed by the matching sections contribute the usual matching phases \(2D^2/v\), which are lower order in (22), but must be retained when specifying a phase modulo \(2\pi\).

For an angle map with a small absolute remainder, retain the **actual** phase integral of that outer trajectory:

\[
\Phi_E(J_0,\psi;D)
=\int_{\mathrm{outward}\ d=D}^{\mathrm{inward}\ d=D}
2d(t)\,dt+\frac{2D^2}{v}.
\tag{23}
\]

The starting phase \(\psi\) is included because the exact trajectory depends on it. The elementary oscillator-angle equation has a correction proportional to \((\dot d/d)\sin(2\theta)\) and a quartic correction of size \(O(J_0/d^2)\). Integration by parts in the first term, using \(\dot\theta\asymp d\), and (20) for the second, bounds the integrated correction by

\[
O(D^{-2}+J_0/D)=O(J_0^{2/5}).
\]

For example, the integration-by-parts bound uses \(\int\dot d^2/d^3\,dt=O(D^{-2})\), \(\int J_0/d^2\,dt=O(J_0/D)\), and the endpoint term \(O(D^{-2})\). Thus the angle transfer differs from rotation by the actual (23) by a small absolute error. Replacing (23) by its leading term (22), however, gives only a large absolute error bound.

## Return-map statement and its limit

Label incoming central crossings by \(n\). They alternate between the positive and negative valleys, which have identical equations after reflection. In the quadrature convention (10), oscillator evolution rotates the coefficient angle with a minus sign. With matching actions and phases as above, the map has the form

\[
\begin{aligned}
J_{n+1}
&=J_n f(\phi_n)+O(J_n^{7/5}),\\
\phi_{n+1}
&=F(\phi_n)
-\Phi_E(J_n f(\phi_n)+O(J_n^{7/5}),\,
F(\phi_n)+O(J_n^{2/5});D)
+O(J_n^{2/5})
\pmod{2\pi}.
\end{aligned}
\tag{24}
\]

The action change during the outer excursion is included in the first remainder. A shorter leading expression for a continuous phase lift is

\[
\phi_{n+1}
=F(\phi_n)
-\frac{4\sqrt2E^{3/2}}{3[J_nf(\phi_n)]^2}
+O(J_n^{-8/5}).
\tag{25}
\]

Equation (25) describes the large phase scale; its remainder is not small on the phase circle. This distinction prevents treating the displayed leading map as a proved infinite-time approximation.

There are nevertheless exact consequences already at this order:

* The action contracts on an open phase sector near \(\phi=\pi/2\), where \(f<1\). At its center \(f=3-2\sqrt2\). For small enough \(J\), the error in (17) preserves any strict contraction bound chosen inside that sector.
* Follow such incoming data backward to the preceding large turn and forward to the next large turn. Both are exact finite excursions by the turnaround theorem. Their heights obey

    \[
    \frac{|d_{\max,\mathrm{next}}|}{|d_{\max,\mathrm{previous}}|}
    =\frac1{f(\phi)}[1+O(J^{2/5})].
    \]

    In particular the ratio tends to \(3+2\sqrt2\) at the contracting phase. The same construction with expanding phase decreases the next height.
* Taking \(J\to0\) produces arbitrarily high but returning excursions at fixed total energy. There is no energy-only upper bound on excursion height and no action monotonicity across the center.

A formal iteration that repeatedly lands in a contracting phase sector has \(J_n\to0\) and heights tending to infinity, consistently with infinitely many central returns. The leading return map has a rapidly increasing twist proportional to \(J^{-2}\), so such symbolic itineraries are a plausible next target. The present estimates do not prove that one exact orbit realizes an infinite contracting itinerary. Conversely, they provide no global lower bound on the actions of an individual orbit. A proof in either direction needs control of the deterministic return phases, for example sufficiently strong differentiable estimates for a validated covering or shadowing construction. Randomly or independently selecting the phase would be an additional assumption.

## New central-passage calculation

A new calculation checked the exact matrix identity (11) symbolically and integrated the full equations (1), including \(q^4\) and energy-conserving longitudinal initial velocity, across the shrinking-action passage. It does not integrate long outer excursions or scan the global dynamics.

Choose the contracting incoming Weber quadrature \((Q_-,P_-)=(\sqrt J,-\sqrt J)\) in the unrotated convention (11). Center data \((q(0),\dot q(0))\) follow from the regular Bessel limits in (9); \(\dot d(0)>0\) is then chosen from the full energy \(E=3\). Integrate forward and backward until \(d=\pm D\), with \(D=J^{-1/5}\), and measure the corrected actions (6). DOP853 with relative tolerance \(2\times10^{-12}\), absolute tolerance \(2\times10^{-14}\), and maximum step \(0.05\) gave:

| Nominal Weber action \(J\) | Matching \(D\) | Measured \(\mathcal J_+/\mathcal J_-\) |
| --- | --- | --- |
| \(10^{-2}\) | 2.511886 | 0.170874820 |
| \(10^{-3}\) | 3.981072 | 0.171770883 |
| \(10^{-4}\) | 6.309573 | 0.171610291 |
| \(10^{-5}\) | 10 | 0.171572766 |

The exact limiting multiplier is \(3-2\sqrt2=0.1715728752538\ldots\). Oscillatory finite-section corrections need not approach it monotonically. These floating-point results illustrate the analytic transfer; they are not interval bounds.

The calculation can be reproduced without writing another source file:

```sh
uv run --with numpy --with scipy python - <<'PY'
import numpy as np
from scipy.special import gamma
from scipy.integrate import solve_ivp

E = 3.0
v = np.sqrt(E/2)
c, s = np.cos(np.pi/8), np.sin(np.pi/8)
norm = np.sqrt(24/np.pi)
ce = gamma(0.75)*(v/2)**0.25
co = gamma(1.25)*(2/v)**0.25

def rhs(t, y):
    q, p, d, w = y
    return [p, -2*q**3 - 4*q*d*d, w, -6*q*q*d]

for J in [1e-2, 1e-3, 1e-4, 1e-5]:
    a = np.sqrt(J)/(c+s)
    q0, p0 = a/(norm*ce), -a/(norm*co)
    w0 = np.sqrt((E - 3*p0*p0 - 3*q0**4)/2)
    initial = [q0, p0, 0, w0]
    D = J**(-0.2)
    actions = []
    for side in [-1, 1]:
        def hit(t, y):
            return y[2] - side*D
        hit.terminal = True
        sol = solve_ivp(
            rhs, [0, side*3*D/v], initial,
            method='DOP853', rtol=2e-12, atol=2e-14,
            events=hit, max_step=0.05,
        )
        q, p, d, w = sol.y_events[0][0]
        e = p*p + 4*d*d*q*q + q**4
        actions.append(1.5*(e/D + side*w*q*p/D**2))
    print(J, D, actions[0], actions[1], actions[1]/actions[0])
print('limit', 3 - 2*np.sqrt(2))
PY
```

## Research consequence

The oscillator action protects a nonaxial trajectory from one-way valley escape during each excursion, but the central crossing can lower that action substantially. Adjacent exact excursions can consequently grow by a definite factor, and arbitrarily large returning excursions exist at fixed energy. This removes a possible monotone-action argument for a uniform global confinement bound.

Whether one orbit has unbounded successive heights remains unresolved by the present return-map accuracy. Even such an orbit would return through the center infinitely often, rather than scatter one-way down the valley. The classical one-way escape route remains excluded in this subsystem, and no conclusion about exact BFSS excited-state point spectrum follows.
