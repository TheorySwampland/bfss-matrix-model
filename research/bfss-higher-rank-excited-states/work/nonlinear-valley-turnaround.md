# Valley turnaround after nonlinear orbital escape

Date: 2026-10-14. Batch: 035. Status: exact classical theorem with an explicit action bound; a numerical continuation illustrates the mechanism. Pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note continues the [local mixed-polarization instability](nonlinear-mixed-polarization.md), rather than repeating its quartic calculation.

The batch-036 [central return map](mixed-polarization-return-map.md) shows that the oscillator action can contract by a factor approaching $3-2\sqrt2$ across the center. Exact adjacent returning excursions can therefore grow by a factor approaching $3+2\sqrt2$. Whether one trajectory has unbounded successive heights remains unresolved because the present long-excursion phase estimate is not accurate modulo $2\pi$.

## Result and scope

Consider the exact constrained subsystem

\[
\ddot q=-2q^3-4qd^2,\qquad
\ddot d=-6q^2d,
\tag{1}
\]

with conserved energy

\[
E=3\dot q^2+2\dot d^2+3q^4+12q^2d^2.
\tag{2}
\]

**Theorem.** A finite-energy solution with \(q\not\equiv0\) cannot have \(d(t)\to+\infty\) or \(d(t)\to-\infty\) as \(t\to+\infty\). More strongly, every outward leg with \(d>0\), \(\dot d>0\) turns around in finite time and subsequently crosses \(d=0\); the reflected assertion holds for \(d<0\). Unless \(d\equiv0\), every solution with \(q\not\equiv0\) crosses \(d=0\) infinitely often in both time directions.

The theorem includes putative escape with \(\dot d\to0\); no positive limiting escape speed is assumed. The only trajectories with one-way unbounded \(d\) are the exact free-axis solutions \(q\equiv0\), \(d=d_0+vt\), \(v\ne0\).

This does **not** prove that \(\sup_t|d(t)|\) is finite for every mixed trajectory. A sequence of increasingly tall excursions, separated by returns through \(d=0\), is not excluded. The theorem separates the already established local orbital instability from irreversible valley escape. It supplies no quantum eigenvalue or decay conclusion.

## Positive transverse energy

Write \(s=\dot d\) and define

\[
e=\dot q^2+4d^2q^2+q^4
=\frac{E-2s^2}{3}.
\tag{3}
\]

For \(q\not\equiv0\), one has \(e(t)>0\) at every finite time: \(e=0\) would imply \(q=\dot q=0\), and uniqueness would put the entire trajectory on the free axis. On an outward leg \(d>0,s\geq0\),

\[
s'=-6q^2d\leq0,\qquad
e'=8dsq^2\geq0.
\tag{4}
\]

Thus the transverse energy grows as the valley coordinate moves outward. Energy alone gives

\[
e\leq\frac E3,\qquad
q^2\leq\frac{E}{12d^2},\qquad
|q\dot q|\leq\frac e{4d}.
\tag{5}
\]

The last inequality is the arithmetic-geometric mean bound for \(\dot q^2+4d^2q^2\). All finite-energy solutions are complete: \(q\), \(\dot q\), and \(s\) are bounded by energy, and \(d\) grows at most linearly on a finite time interval.

## Corrected oscillator action

The harmonic frequency of the transverse \(q\) motion in a large positive valley is \(2d\). A convenient normalization of its action, including the quartic self-energy, is

\[
I=\frac ed.
\]

It is proportional to the harmonic oscillator action when the \(q^4\) term is negligible. The following correction, rather than a merely heuristic adiabatic approximation, gives an exact differential identity:

\[
\boxed{\qquad
\mathcal K=\frac ed+\frac{s}{d^2}q\dot q.
\qquad}
\tag{6}
\]

Indeed,

\[
I'=-\frac{s}{d^2}
\left(\dot q^2-4d^2q^2+q^4\right),
\qquad
(q\dot q)'=\dot q^2-4d^2q^2-2q^4,
\]

so

\[
\boxed{\qquad
\mathcal K'
=\left(\frac{s'}{d^2}-\frac{2s^2}{d^3}\right)q\dot q
-\frac{3s}{d^2}q^4.
\qquad}
\tag{7}
\]

The oscillatory leading derivative of \(I\) has disappeared. This identity requires neither a sinusoidal approximation nor a prescribed asymptotic behavior for \(d\).

Suppose an outward leg enters \(d=D>0\) at time \(t_0\), with \(s_0=s(t_0)>0\), and choose the entry far enough out that

\[
\eta:=\frac{s_0}{4D^2}\leq\frac12.
\tag{8}
\]

Throughout the remaining outward leg, \(0\leq s\leq s_0\) and \(d\geq D\). Equations (5)–(6) give

\[
(1-\eta)I\leq\mathcal K\leq(1+\eta)I.
\tag{9}
\]

In particular \(\mathcal K>0\). Also

\[
q^4\leq\frac{E}{48d^3}I,
\]

and (7) gives

\[
|\mathcal K'|
\leq I\left(
\frac{-s'}{4d^2}+\frac{s^2}{2d^3}
+\frac{Es}{16d^5}\right).
\]

Using \(I\leq2\mathcal K\),

\[
|\partial_t\log\mathcal K|
\leq\frac{-s'}{2d^2}+\frac{s^2}{d^3}
+\frac{Es}{8d^5}.
\tag{10}
\]

Every term on the right has a finite integral over the entire outward leg, even if its duration or its proposed terminal height is infinite:

\[
\int\frac{-s'}{2d^2}\,dt\leq\frac{s_0}{2D^2},\qquad
\int\frac{s^2}{d^3}\,dt\leq\frac{s_0}{2D^2},\qquad
\int\frac{Es}{8d^5}\,dt\leq\frac{E}{32D^4}.
\]

The first uses monotonicity of \(s\); the other two use \(dd=s\,dt\), with \(s\leq s_0\). Therefore, with

\[
A=\frac{s_0}{D^2}+\frac{E}{32D^4},
\]

one has the exact finite-distortion bound

\[
\mathcal K(t_0)e^{-A}
\leq\mathcal K(t)\leq
\mathcal K(t_0)e^A.
\tag{11}
\]

Combining its lower bound with \(\mathcal K\leq(1+\eta)E/(3d)\) yields a quantitative upper bound for that outward excursion:

\[
\boxed{\qquad
d(t)\leq
\frac{(1+\eta)E}{3\mathcal K(t_0)}e^A.
\qquad}
\tag{12}
\]

Condition (8) can always be met on a hypothetical unbounded outward leg, since \(s\leq\sqrt{E/2}\). Equation (12) then contradicts unbounded height. Equivalently, bounded energy forces \(I\leq E/(3d)\to0\), whereas (9) and (11) keep the nonzero action bounded away from zero. The proof does not distinguish \(s(t)\to v>0\) from \(s(t)\to0\), so it excludes both ballistic and zero-speed asymptotic escape.

## Finite-time turnaround and return

It remains to rule out an outward leg lasting forever while approaching a finite positive height. Suppose \(d_0=d(t_0)>0\), \(s_0>0\), and that \(s(t)\geq0\) for every \(t\geq t_0\). The preceding action argument rules out unbounded \(d\), so let \(d(t)\leq L<\infty\). By (4),

\[
\int_{t_0}^t q^2\,du\leq\frac{s_0}{6d_0},
\qquad e(t)\geq e_0:=e(t_0)>0.
\tag{13}
\]

There is an exact virial identity

\[
e=(q\dot q)'+8d^2q^2+3q^4.
\tag{14}
\]

Using \(|q\dot q|\leq E/(12d_0)\) and \(q^2\leq E/(12d_0^2)\), it follows that

\[
\begin{aligned}
e_0(t-t_0)
&\leq\int_{t_0}^t e\,du\\
&\leq\frac{E}{6d_0}
+\left(8L^2+\frac{E}{4d_0^2}\right)
\frac{s_0}{6d_0}.
\end{aligned}
\tag{15}
\]

The right side is finite and independent of \(t\), a contradiction for large \(t\). Thus \(s\) reaches zero in finite time and becomes negative. Even if \(q=0\) at the turning instant, it cannot remain zero on an interval in a nonaxial solution, so integrating \(s'=-6q^2d\) makes \(s\) strictly negative immediately thereafter.

Once \(d>0\) and \(s<0\), concavity keeps \(s\) negative and nonincreasing until \(d\) crosses zero, which happens in finite time. An initially inward leg has the same immediate conclusion. Reflection \(d\mapsto-d\) proves the corresponding statement in the negative valley.

If \(d\not\equiv0\), its zeros are simple: a zero with \(s=0\) would imply \(d\equiv0\) by uniqueness for the second equation in (1). Each sign interval is therefore finite. Repeating the argument gives infinitely many crossings in forward time; applying time reversal gives infinitely many in backward time. Finite-time accumulation is excluded by smoothness and uniqueness. This proves the theorem.

The excursion bound depends on the action at entry. There is no positive lower bound for that entry action supplied uniformly over later passages through the central region \(d=0\), where (6) is singular and is not being used. Consequently this argument does not upgrade repeated return into a global bound on all excursion heights.

## Numerical continuation of the outgoing branch

The local instability note used the following exact constrained physical data, which approximate its outward normal-form cone:

\[
q(0)=1-\frac23\varepsilon^2,\quad\dot q(0)=0,
\qquad
d(0)=\frac{2}{\sqrt{21}}\varepsilon^2,
\quad\dot d(0)=-2\varepsilon.
\tag{16}
\]

These are explicit nearby trajectories, not a numerically certified parametrization of an exact invariant unstable manifold. Here one such profile, \(\varepsilon=0.004\), was continued beyond its previously studied small-neighborhood exit. Its energy is \(E=3.000000002633115\ldots\).

A positive excursion subsequently enters \(d=2\) moving outward, turns near \(d=4.79\), and returns through \(d=0\). Two DOP853 tolerances give:

| Relative tolerance | Outward \(d=2\) time | Turning time | Turning height | Return to \(d=0\) time |
| --- | --- | --- | --- | --- |
| \(2\times10^{-12}\) | 583.004732 | 588.960838 | 4.785424 | 596.805805 |
| \(5\times10^{-13}\) | 583.004493 | 588.963669 | 4.790489 | 596.814810 |

The absolute tolerance was one hundredth of the relative tolerance, and the maximum step was \(0.12\). These long continuations are sensitive to numerical error; the displayed extra digits identify the runs, not a certified common trajectory to that accuracy. The robust observation is the finite excursion near height 4.79 and return. Further exploratory continuation showed variable later excursion heights, so it is not used to infer boundedness or a statistical recurrence law.

For the finer run, the outward entry state at \(d=2\) is approximately

\[
(q,\dot q,d,s)
=(0.0582467668,-0.6175982080,2,0.9200092150).
\]

Along the outward part from this entry to the turn, the uncorrected action ranged over approximately \([0.19994,0.21786]\), while the corrected action ranged over \([0.20800,0.20994]\). Its maximum relative change from its entry value was approximately \(0.757\%\). Treating \(\mathcal K\) as constant gives the diagnostic prediction

\[
d_{\mathrm{turn}}\approx\frac{E}{3\mathcal K_{\mathrm{entry}}}
=4.77129\ldots,
\]

within about \(0.4\%\) of that run's turning height. This prediction is an approximation; the rigorous upper-height expression (12), evaluated on the same entry data, gives approximately \(6.38777\). The numerical values are floating-point evaluations rather than interval enclosures. The exact proof, not these integrations, establishes turnaround for every nonaxial outward leg.

The reported continuation and action diagnostic can be reproduced without another source file:

```sh
uv run --with numpy --with scipy python - <<'PY'
import numpy as np
from scipy.integrate import solve_ivp

eps = 0.004
initial = [1 - 2*eps**2/3, 0, 2*eps**2/np.sqrt(21), -2*eps]

def rhs(t, y):
    q, v, d, s = y
    return [v, -2*q**3 - 4*q*d*d, s, -6*q*q*d]

def energy(y):
    q, v, d, s = y
    return 3*v*v + 2*s*s + 3*q**4 + 12*q*q*d*d

def level(t, y):
    return y[2] - 2

def turn(t, y):
    return y[3]

def zero(t, y):
    return y[2]

E = energy(initial)
for tol in [2e-12, 5e-13]:
    sol = solve_ivp(
        rhs, [0, 600], initial, method='DOP853',
        rtol=tol, atol=tol/100, max_step=0.12,
        events=[level, turn, zero], dense_output=True,
    )
    te, ye = next(
        (t, y) for t, y in zip(sol.t_events[0], sol.y_events[0])
        if y[3] > 0
    )
    tt, yt = next(
        (t, y) for t, y in zip(sol.t_events[1], sol.y_events[1])
        if t > te
    )
    tz, yz = next(
        (t, y) for t, y in zip(sol.t_events[2], sol.y_events[2])
        if t > tt
    )
    q, v, d, s = sol.sol(np.linspace(te, tt, 20001))
    I = (v*v + 4*d*d*q*q + q**4) / d
    K = I + s*q*v/d**2
    D, s0 = ye[2], ye[3]
    eta = s0/(4*D**2)
    A = s0/D**2 + E/(32*D**4)
    upper_height = (1 + eta)*E*np.exp(A)/(3*K[0])
    print('event', tol, te, tt, yt[2], tz)
    print('action', I.min(), I.max(), K.min(), K.max())
    print('prediction', E/(3*K[0]), 'upper_bound', upper_height)
    print('max_relative_action_change', np.max(np.abs(K/K[0] - 1)))
PY
```

## Research consequence

The mixed polarization instability opens a route out of the breathing neighborhood, but its exact two-coordinate continuation has an action barrier against one-way nonaxial escape. Large valley coordinate increases the transverse oscillator frequency; the corrected nonzero action survives an outward leg, and the associated transverse energy exhausts the available total energy at a finite height. The trajectory then returns through the central region, where a new excursion can have a different action.

This supplies a concrete classical distinction between local orbital instability, repeated large excursions, and genuine scattering. It does not establish globally bounded dynamics, integrability, a quantum confinement theorem, a decay rate, or the presence or absence of exact BFSS excited eigenstates.
