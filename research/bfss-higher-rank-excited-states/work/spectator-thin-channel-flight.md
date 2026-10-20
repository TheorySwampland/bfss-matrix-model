# Spectator thin channel flight

Date: 2026-10-20. Batch: 064. Status: an exact symmetric flight from a thin normal collar, through a larger collar, and back to the same thin radius, including a fixed gain in the energy-normalized phase metric; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The accepted input is the [tetrahedral invariant subsystem and its physical normalization](spectator-tetrahedral-channel-return.md#exact-invariant-subsystem). The only new computation encloses a first-flight coefficient; it does not rerun an old quartic or Lamé certificate.

## Result

Fix any negative-factor energy \(E>0\), and set

$$
k=\frac{12\mu^2}{25},\qquad
g=\frac{12\mu^2}{35},\qquad
A=(4E/k)^{1/4}.
$$

On the exact tetrahedral subsystem, use the energy-normalized spin-three phase radius

$$
\rho_E(c,p_c)
=\left(E^{-1/2}|c|^2+E^{-1}|p_c|^2\right)^{1/2}.
\tag{1}
$$

For every sufficiently small \(r>0\), there is an actual scalar trajectory with \(H=J=0\) and two times \(t_-<0<t_+\) such that

$$
\begin{aligned}
c(t_-)=c(t_+)&=0,\\
|p_c(t_-)|=|p_c(t_+)|&=rE^{1/2},\\
\rho_E(c(0),p_c(0))&>\frac{26}{25}r.
\end{aligned}
\tag{2}
$$

The smallness threshold for \(r\) is independent of \(E\) under the exact quartic scaling. Both endpoint momenta are nonzero and have opposite signs on the tetrahedral line. The flight time is

$$
t_+-t_-
=\frac{2T_{\rm turn}+O(r^2)}{(4kE)^{1/4}},
\qquad
\frac{149}{64}<T_{\rm turn}<\frac{151}{64}.
\tag{3}
$$

Thus this is a finite nonlinear excursion beyond the initial normal radius, followed by return to exactly that radius. It uses a fixed positive energy and a fixed factor \(26/25>1\), rather than recurrence alone or a change of energy to enlarge a physical coordinate ratio. It does not give unbounded amplification as \(r\to0\) at a fixed \(E\).

Choosing an independent diagonal-shear circle of energy \(E\) makes the trajectory lie in the full scalar zero-energy, zero-charge surface. At both endpoints its distance from the occupied characteristic core, in the corresponding energy-normalized full phase metric, is \(r+O(r^2)\). After an arbitrarily small reduction of the launch radius, (2) also gives an initial and final distance at most \(r\) from that core and an intermediate distance greater than \(51r/50\).

The construction stays inside a proper invariant scalar subsystem. It does not assert return along a selected unstable fiber, conversion to its stable partner, ambient positive measure, or a quantum reducing space.

## Symmetric apex

The exact negative factor is

$$
H_-=\frac12(\dot w^2+\dot v^2)+\frac k4w^4+\frac g2w^2v^2,
\qquad
\ddot w=-kw^3-gwv^2,\quad
\ddot v=-gw^2v,
\tag{4}
$$

with physical spin-three position and momentum

$$
c=\sqrt\mu\,v e,\qquad
p_c=-\frac{\dot v}{\sqrt\mu}\,e.
\tag{5}
$$

Here \(e\) is the fixed unit tetrahedral cubic. Normalize by

$$
w=A W,\qquad v=A V,\qquad \tau=A\sqrt k\,t,\qquad
\alpha=g/k=\frac57.
$$

Then

$$
W''=-W^3-\alpha WV^2,\qquad
V''=-\alpha W^2V,\qquad
\frac12(W'^2+V'^2)+\frac14W^4+\frac\alpha2W^2V^2=\frac14.
\tag{6}
$$

Primes in (6) and below denote \(\tau\)-derivatives. For \(\epsilon>0\), launch at the simultaneous turning point

$$
V(0)=\epsilon,\quad V'(0)=W'(0)=0,\quad
W(0)=
\left(\sqrt{1+\alpha^2\epsilon^4}-\alpha\epsilon^2\right)^{1/2}.
\tag{7}
$$

These data have the exact energy in (6), and
\(W(0)=1-\alpha\epsilon^2/2+O(\epsilon^4)\). Both \(W\) and \(V\) are even in \(\tau\). While \(V>0\) for \(\tau>0\), its derivative is nonincreasing and becomes strictly negative immediately. Once negative, it stays bounded above by a negative constant until a finite zero crossing. Consequently there is a finite first zero \(T_\epsilon>0\), with

$$
V(-T_\epsilon)=V(T_\epsilon)=0,\qquad
V'(-T_\epsilon)=-V'(T_\epsilon)>0.
\tag{8}
$$

The endpoints therefore have exactly equal \(|p_c|\), without an approximate matching or a measure-theoretic selection. On this interval \(V\) increases to its apex at zero and then decreases.

There is also a useful exact physical-coordinate bound. Energy gives \(w^2\le A^2\), and on the decreasing half-flight

$$
\frac{d}{dt}\left(\dot v^2+gA^2v^2\right)
=2g(A^2-w^2)v\dot v\le0.
$$

Writing \(\eta=|p_c(t_\pm)|\), this yields

$$
\frac{|c(0)|}{\eta}
\ge\frac{\mu}{A\sqrt g}
=\frac1A\sqrt{\frac{35}{12}}.
\tag{9}
$$

For any prescribed physical-coordinate gain \(B\), one may choose a fixed positive \(E\) with \(A<\sqrt{35/12}/B\). Equation (9) then gives that gain at the same endpoint momentum radius. This observation alone does not give an arbitrarily large gain in the normalized metric (1): multiplying (9) by \(E^{1/4}\) cancels the factor \(A^{-1}\).

## First-flight expansion

Let \(W_0\) be the unperturbed quartic oscillator and \(F\) its transverse variation:

$$
\begin{aligned}
W_0''&=-W_0^3,& W_0(0)&=1,& W_0'(0)&=0,\\
F''&=-\frac57W_0^2F,& F(0)&=1,& F'(0)&=0.
\end{aligned}
\tag{10}
$$

The time convention is fixed by (10). In particular, the first zero of \(W_0\) occurs at

$$
Q=\sqrt2\int_0^1\frac{dx}{\sqrt{1-x^4}},
$$

and the alternative oscillator \(q_*''=-2q_*^3\) uses time \(\tau/\sqrt2\), not \(\sqrt2\tau\). No discriminant is recomputed.

Let \(T_{\rm turn}\) be the first positive zero of \(F\), and let

$$
d_{\rm turn}=-F'(T_{\rm turn})>0.
\tag{11}
$$

The new enclosure below proves

$$
\frac{149}{64}<T_{\rm turn}<\frac{151}{64},
\qquad
\frac12<d_{\rm turn}<\frac{27}{50}.
\tag{12}
$$

Smooth dependence of the polynomial ODE, together with the parity \(V\mapsto-V\), gives on a fixed interval containing this first zero

$$
\begin{aligned}
(W,W')&=(W_0,W_0')+O(\epsilon^2),\\
(V,V')&=\epsilon(F,F')+O(\epsilon^3).
\end{aligned}
\tag{13}
$$

The zero is transverse. Applying the implicit-function theorem to \(V/\epsilon\), which is smooth and even in \(\epsilon\), yields

$$
T_\epsilon=T_{\rm turn}+O(\epsilon^2),\qquad
-V'(T_\epsilon)
=d_{\rm turn}\epsilon+O(\epsilon^3).
\tag{14}
$$

Positivity of \(F\) before its first zero, positivity of \(V\) near the apex, and transversality show that the zero in (14) is the first positive zero of \(V\).

Equations (5) and (14) give the physical endpoint momentum and apex position:

$$
\eta
=\frac{A^2\sqrt k}{\sqrt\mu}
\left(d_{\rm turn}\epsilon+O(\epsilon^3)\right),
\qquad
|c(0)|=\sqrt\mu A\epsilon.
\tag{15}
$$

The endpoint map has a positive derivative at \(\epsilon=0\), so any sufficiently small prescribed \(\eta>0\) is obtained uniquely on this branch. At a fixed \(E>0\),

$$
t_\pm
=\pm\frac{T_{\rm turn}+O_E(\eta^2)}{A\sqrt k},
\qquad
|c(0)|
=\frac{\mu}{A\sqrt k\,d_{\rm turn}}\eta+O_E(\eta^3).
\tag{16}
$$

The occupied \(w\)-motion differs from the same-energy reference oscillator by \(O_E(\eta^2)\) in position and momentum throughout the fixed flight interval. The shear motion can be chosen identical in the actual flight and the reference. These are the finite-time bounds needed to compare an additional variational equation along the two trajectories; they do not themselves assert any stable/unstable conversion.

## New first-flight enclosure

The [new script](spectator-thin-flight-certificate.py) encloses only the solution of (10), represented as

$$
W'=P,\qquad P'=-W^3,\qquad F'=D,\qquad
D'=-(5/7)W^2F,
\qquad (W,P,F,D)(0)=(1,0,1,0).
\tag{17}
$$

It uses a step \(1/64\) and Taylor order ten. Every basic binary64 operation is widened outward by one adjacent representable number. The rational coefficient \(5/7\) is enclosed by interval division. At every step, a box enlarged by \(1/16\) in each coordinate satisfies
\(y_n+[0,h]X(B)\subset\operatorname{int}B\), which proves a local flow enclosure. Taylor coefficients at \(y_n\) give terms through degree nine; the tenth coefficient evaluated on the flow box bounds the Taylor remainder. Evaluating the same polynomial on \([0,h]\) encloses the whole step.

The [retained output](spectator-thin-flight-certificate.txt) records all 151 successful flow enclosures, positivity of \(F\) on all first 149 whole steps, and

| Quantity | Outward enclosure |
| --- | --- |
| \(F(149/64)\) | \([0.00705766684654,\ 0.00705766684671]\) |
| \(F(151/64)\) | \([-0.00961140430828,\ -0.00961140430811]\) |
| \(F'([149/64,151/64])\) | \([-0.533417299688,\ -0.533404592614]\) |

These enclosures prove that the root in the displayed interval is the first root, is unique there, and has the bounds (12). The proof uses neither a sampled local error estimate nor a floating-point location returned by an unvalidated event finder.

The executed command was:

```text
uv run python research/bfss-higher-rank-excited-states/work/spectator-thin-flight-certificate.py
```

This is a new coefficient for the flight in (7), with a complete retained calculation. The previously accepted quartic constants and transverse Lamé classification were not recalculated.

## Normalized gain

Since \(E=kA^4/4\), equations (1) and (15) give

$$
\rho_E(t_\pm)
=\frac2{\sqrt\mu}
\left(d_{\rm turn}\epsilon+O(\epsilon^3)\right),
\qquad
\rho_E(0)
=\frac{\sqrt\mu}{(k/4)^{1/4}}\epsilon.
\tag{18}
$$

The limiting apex-to-endpoint ratio is therefore

$$
\mathcal G
=\frac{\mu}{(4k)^{1/4}d_{\rm turn}},
\qquad
\mathcal G^2
=\frac{5\mu}{4\sqrt3\,d_{\rm turn}^2}.
\tag{19}
$$

Use only the coarse consequence \(\mu>9/20\) of the accepted \(\mu\)-interval, together with (12) and \(\sqrt3<7/4\). Then

$$
\mathcal G^2
>
\frac{5(9/20)}{4(7/4)(27/50)^2}
=\frac{625}{567}
>\left(\frac{26}{25}\right)^2.
\tag{20}
$$

Thus, for all sufficiently small \(\epsilon>0\), the exact nonlinear ratio exceeds \(26/25\). The map \(\epsilon\mapsto\rho_E(t_\pm)\) is invertible near zero, and its normalized expression in (18) is independent of \(A\). This proves (2), uniformly under energy scaling, and (14) gives (3).

This normalized result depends on the simultaneous-turning apex (7). A different symmetric apex with \(W(0)=0\), \(W'(0)=1/\sqrt2\), \(V(0)>0\), \(V'(0)=0\) also gives exact equal endpoint momenta and the physical bound (9), but (9) alone does not establish a normalized gain. The first-flight coefficient in (12) belongs specifically to (7).

## Occupied characteristic core

Add the diagonal-shear circle with energy \(H_s=E\). Its constant squared momentum is

$$
|p_s|^2=\frac{4E}{3}.
$$

All physical angular momenta vanish on this invariant subsystem, and \(H_s-H_-=0\) throughout. At an endpoint, removing \(c,p_c\) leaves an occupied energy excess \(\mu\eta^2/2\). Keeping the shear position and the spin-one position and momentum fixed, replace

$$
p_s\longmapsto
\left(1-\frac{3\mu\eta^2}{4E}\right)^{1/2}p_s.
\tag{21}
$$

For small \(\eta/E^{1/2}\), this gives a point of the exact zero-energy occupied core and keeps \(J=0\). The change of normalized shear momentum is \(O(\eta^2/E)=O(r^2)\). The endpoint normal radius is exactly \(r\), proving the claimed \(r+O(r^2)\) distance estimate. The correction also stays in the near-circular, exact-Cartan occupied region.

If a collar is defined by full distance to that characteristic core, choose the endpoint normal radius slightly below its designated radius \(r\). The \(O(r^2)\) correction can then be absorbed while preserving a smaller fixed gain \(51/50\), because \(51/50<26/25\).

The flight gives a concrete trajectory through both boundaries of a normal collar at fixed energy. Its constants do not imply an excursion through an arbitrarily wide normalized collar, return from a prescribed selected hyperbolic outgoing cone, a global return law, or a quantum residual estimate. Those require further information about the full dynamics and its variational transport.
