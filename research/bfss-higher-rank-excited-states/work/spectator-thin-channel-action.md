# Spectator thin channel action

Date: 2026-10-20. Batch: 065. Status: a new quartic action-drift estimate, confinement and repeated section crossing for time of order \(r^{-2}\), and a quantitative full-system logarithmic shadow family; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the exact [tetrahedral subsystem](spectator-tetrahedral-channel-return.md), the [uniform thin return branch](spectator-uniform-thin-return-branch.md), and the accepted strict ellipticity of the scalar Lamé equation at parameter \(10/7\). No old coefficient calculation, Floquet certificate, or diagnostic is rerun.

## Result

Fix the total negative-factor energy in a compact interval \(0<E_-\le E\le E_+\). In the exact tetrahedral subsystem, a nonzero spin-three phase vector of initial size comparable to \(r\) stays of size comparable to \(r\) for

$$
|t|\le c r^{-2}.
\tag{1}
$$

The positive return section \(v=0,\ \dot v>0\) is crossed with uniformly bounded time gaps and crossing speed comparable to \(r\) throughout this interval. In particular, at \(r=h^{1/6}\) there are order \(\log(1/h)\) such returns during any fixed sufficiently small multiple of \(\log(1/h)\).

The proof uses a smooth positive Floquet metric evaluated at the actual radial-spin state. Its quadratic action has derivative of fourth order in the spin-three amplitude. The occupied spin energy differs from \(E\) by \(O(r^2)\), its phase drift is \(O(r^2|t|)\), and the diagonal shear orbit is unchanged.

Nonzero-perpendicular, exactly zero-charge and zero-energy full-system trajectories can shadow these flights for logarithmic times. Their sufficient initial perturbation width is \(O(r e^{-LT})\), with a fixed compact-neighborhood derivative bound \(L\). This is a narrowing family, not stability of a fixed full-normal neighborhood. No ellipticity of the remaining six spin-three modes, quantum propagation theorem, or prescribed outer-collar excursion is asserted.

## Positive periodic metric

Write

$$
x=(w,p_w),\qquad p_w=-\dot w,\qquad
H_w(x)=\frac12p_w^2+\frac k4w^4,\qquad
q=(v,\dot v),
\tag{2}
$$

with \(k=12\mu^2/25\) and \(g=12\mu^2/35\). The unperturbed radial vector field and the scalar spin-three equation are

$$
X_0=(-p_w,kw^3),\qquad
q'=A(x)q,\qquad
A(x)=
\begin{pmatrix}
0&1\\
-gw^2&0
\end{pmatrix}.
\tag{3}
$$

If \(w=Wq_*(\theta)\), where \(q_*''=-2q_*^3\) and \(\theta=W\sqrt{k/2}\,t\), the spin-three equation becomes

$$
\frac{d^2v}{d\theta^2}
+\frac{2g}{k}q_*(\theta)^2v=0,\qquad
\frac{2g}{k}=\frac{10}{7}.
\tag{4}
$$

The accepted scalar Lamé result places this parameter strictly inside an elliptic band. Thus its monodromy is conjugate over the reals to a rotation with angle different from zero and \(\pi\). In particular, it preserves a positive definite quadratic form.

For completeness, let \(\Phi_E(t)\) be a fundamental matrix along one radial orbit and \(M_E\) its monodromy. Choose a positive matrix \(P_E\) with \(M_E^{\mathsf T}P_EM_E=P_E\), and set

$$
G_E(t)=\Phi_E(t)^{-\mathsf T}P_E\Phi_E(t)^{-1}.
\tag{5}
$$

It is periodic. Quartic energy scaling supplies a smooth choice of these forms in the radial energy. The radial phase then identifies (5) with a smooth positive matrix \(G(x)\) on every compact positive-energy annulus. It satisfies

$$
X_0G+A^{\mathsf T}G+GA=0.
\tag{6}
$$

On a fixed such annulus there are constants \(0<m<M\) with

$$
mI_2\le G(x)\le MI_2,
\tag{7}
$$

and its needed derivatives are bounded. This construction uses the accepted elliptic conclusion; it does not recompute a discriminant or a monodromy.

## Exact quartic action drift

The actual nonlinear tetrahedral equations are

$$
\dot w=-p_w,\qquad
\dot p_w=kw^3+gwv^2,\qquad
q'=A(x)q.
\tag{8}
$$

The last equation remains exactly linear in \(q\) when the actual \(x(t)\) is inserted. The change in the radial vector field is exactly

$$
\delta X=(0,gwv^2).
\tag{9}
$$

Define the positive action

$$
I(t)=q(t)^{\mathsf T}G(x(t))q(t).
\tag{10}
$$

Equations (6), (8), and (9) give the exact identity

$$
\boxed{
\dot I
=gwv^2\,q^{\mathsf T}(\partial_{p_w}G)q,
\qquad
|\dot I|\le C I^2.
}
\tag{11}
$$

The final inequality holds while the radial state lies in the fixed annulus. It follows from \(|v|\le|q|\), bounded \(w\), bounded \(\partial_{p_w}G\), and (7). Evaluating \(G\) at the actual radial state is essential: comparison only with a fixed unperturbed orbit would introduce an accumulating phase error.

The conserved total negative-factor energy is

$$
E=H_w+\frac12\dot v^2+\frac g2w^2v^2.
\tag{12}
$$

For \(I(0)=I_0>0\), integration of (11) yields

$$
\frac{I_0}{1+CI_0|t|}
\le I(t)\le
\frac{I_0}{1-CI_0|t|}
\tag{13}
$$

on the corresponding comparison interval. The same bounds hold backward in time by applying the absolute derivative estimate. For \(|t|\le c/I_0\), with a sufficiently small fixed \(c\), this gives

$$
\frac12 I_0\le I(t)\le2I_0.
\tag{14}
$$

This estimate closes the annulus bootstrap. Indeed (12), the global bound on \(w\) from \(E\), and (7) give

$$
H_w(t)=E+O(I(t)).
\tag{15}
$$

For sufficiently small \(I_0\), (14) keeps \(H_w\) inside a fixed annulus bounded away from zero. Thus the metric and all constants used in (11) remain valid throughout the comparison interval.

When \(I_0\asymp r^2\), equations (7) and (14) prove

$$
|v(t)|+|p_v(t)|\asymp r,\qquad
H_w(t)=E+O(r^2),\qquad |t|\le c r^{-2}.
\tag{16}
$$

Here comparability of the phase norm is intended, not a separate lower bound for each coordinate. For the initial positive-crossing data \(v(0)=0,\ \dot v(0)=r\), the hypothesis \(I_0\asymp r^2\) follows directly from (7).

Let \(\phi\) be a radial phase advancing at frequency \(\omega(H_w)\) under \(X_0\). Equation (9) gives

$$
\dot\phi=\omega(H_w)+O(v^2)
=\omega(E)+O(r^2).
\tag{17}
$$

Hence the phase difference from the unperturbed energy-\(E\) orbit is \(O(r^2|t|)\). The shear is exactly uncoupled within this subsystem, so its energy, polarization, and shape do not drift.

## Uniform repeated crossing

The uniform crossing argument from the finite-time branch extends throughout (1). At any time in this interval, compare the actual radial-spin trajectory with the unperturbed radial orbit through its current \(x\). On a fixed-length time window, the forcing in (9) is \(O(r^2)\). Smooth finite-time dependence therefore makes the two \(w\)-trajectories, and the coefficients \(gw^2\) in their scalar \(v\)-equations, \(O(r^2)\)-close.

For the unperturbed coefficient, the Prüfer angle

$$
\theta'=\cos^2\theta+gw^2\sin^2\theta
\tag{18}
$$

has a uniformly positive advance over one coefficient period, uniformly in radial energy, radial phase, and initial Prüfer angle. Choose a fixed finite number of periods so that the advance is greater than \(2\pi\) by a fixed margin. The bounded-window comparison preserves that margin for sufficiently small \(r\). Every such window of the actual trajectory therefore contains a positive crossing.

Conversely, \(\theta'\) has a fixed upper bound, so successive positive crossings, which require a \(2\pi\) advance, have a fixed positive minimum separation. There are constants \(0<\tau_-<\tau_+<\infty\) such that every successive positive-crossing gap wholly inside the bootstrap interval lies in

$$
[\tau_-,\tau_+].
\tag{19}
$$

At a crossing \(v=0\),

$$
I=G_{22}(x)\dot v^2,
\tag{20}
$$

so (7) and (14) give \(|\dot v|\asymp r\). The crossings remain uniformly transverse after division of the normal variables by \(r\).

If \(N_+(T)\) counts positive crossings in \([0,T]\), then

$$
\frac{T}{\tau_+}-C
\le N_+(T)\le
\frac{T}{\tau_-}+C,
\qquad 0\le T\le c r^{-2}.
\tag{21}
$$

At \(r=h^{1/6}\), every fixed logarithmic time \(T=c_0\log(1/h)\) lies inside this interval for sufficiently small \(h\), and \(N_+(T)\asymp\log(1/h)\). Moreover the relative action change on that shorter interval is only \(O(h^{1/3}\log(1/h))\).

## Full-system logarithmic shadow

The preceding confinement theorem concerns the exact tetrahedral invariant subsystem. A separate finite-time argument produces nearby trajectories of the entire ninety-dimensional scalar system.

All reference flights in (16), with the chosen compact occupied parameter set, lie in one fixed compact region. Choose a slightly larger compact neighborhood and a constant \(L\) bounding the derivative of the full scalar Hamilton vector field there. Standard finite-time comparison gives

$$
|\Phi_t(y)-\Phi_t(x)|
\le C|y-x|e^{L|t|}
\tag{22}
$$

as long as the two trajectories remain in that neighborhood. The bound closes by a usual first-exit argument when its right side stays sufficiently small.

In particular, for \(0\le T\le c r^{-2}\), initial perturbations satisfying

$$
|y-x|\le C^{-1}\epsilon r e^{-LT}
\tag{23}
$$

remain within \(\epsilon r\) of the reference flight for \(0\le t\le T\). This controls every scalar coordinate, including the other six spin-three components. It uses only a compact finite-time derivative bound and makes no claim that those components are elliptic.

Exact zero-charge and zero-energy examples are supplied by the construction in the thin-return note. Set

$$
b=\delta B,\qquad p_b=\beta b,
\tag{24}
$$

with a generic rank-five \(6\times5\) matrix \(B\), keep the other initial symmetry restrictions, and correct the occupied radial energy by \(O(\delta^2)\). All physical moments remain zero. Choosing \(\delta\) sufficiently small to satisfy (23) gives a nonzero-perpendicular full trajectory shadowing the entire flight. The perpendicular phase pair cannot vanish at a later finite time, since the exact invariant set \(b=p_b=0\) and uniqueness would then force it to have vanished initially.

For fixed sufficiently small \(\epsilon>0\), the uniformly transverse reference crossings persist under this shadowing. Their times move by \(O(\epsilon)\), and at most a fixed number of crossings is lost at the endpoints of the time interval. Thus the perturbed full trajectory also has order \(T\) thin-section returns.

At the requested scale,

$$
r=h^{1/6},\qquad T=c_0\log(1/h),
$$

condition (23) is met by the polynomial initial width

$$
\delta\le C^{-1}\epsilon h^{1/6+Lc_0}.
\tag{25}
$$

The exponential dependence in (23) is a sufficient width restriction for this comparison argument, not a sharp necessary bound. It exhibits a narrowing shadow family. It does not establish that an entire fixed \(O(r)\) full-normal neighborhood remains thin for logarithmic time, and it is compatible with growth in the selected unstable perpendicular directions.

As a scale comparison only, if \(Lc_0<1/3\), then

$$
\sqrt h\,e^{LT}
=h^{1/2-Lc_0}=o(h^{1/6}).
\tag{26}
$$

Thus a full phase width initially of order \(\sqrt h\) is geometrically compatible with this logarithmic residence under the same derivative bound. Equation (26) is not a quantum propagation statement and does not address accumulated quantum remainders or the inherited sector.

## Scope

The positive action (10) belongs to the single tetrahedral spin-three pair. No positive invariant metric for the complete seven-coordinate spin-three block has been obtained. The full-system extension uses a shrinking initial neighborhood and a finite-time comparison, not stability of the remaining block.

Repeated thin-section crossings do not imply return of the full phase point to its initial value, perpetual recurrence of the perpendicular perturbation, or any prescribed outer-collar excursion. The selected hyperbolic directions may grow during all these crossings while remaining below the tube radius because their initial amplitudes were chosen sufficiently small.

The result supplies a controlled classical reference flight and a quantitative shadow width for a subsequent full-fiber analysis. It neither proves a quantum return bound nor changes the inherited minimal-domain problem.
