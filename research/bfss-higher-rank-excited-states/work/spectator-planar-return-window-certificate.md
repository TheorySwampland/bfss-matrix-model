# Spectator planar return-window certificate

Date: 2026-10-23. Batch: 079. Status: one new bounded interval-family computation proves an invariant direction window with uniform amplitude growth and bounded flight time; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The starting datum is the frozen [actual second-port interval](spectator-planar-next-port-certificate.md). The new [left-return theorem](spectator-planar-left-return-branch.md) supplies its analytic branch. The earlier first and second flights are not rerun.

The single successful new execution is archived as [C++ source](spectator-planar-return-window-079.cpp), [complete interval output](spectator-planar-return-window-079.txt), [progress record](spectator-planar-return-window-079-progress.txt), and [compile record](spectator-planar-return-window-079-compile.txt). It covers a whole direction interval, rather than only the distinguished trajectory.

## Certified window

Normalize the already reached second port to

$$
x=1,\qquad z=0,\qquad
\dot x=\eta,\qquad
\dot z=\sqrt{\eta^2+\kappa/2}>0.
\tag{1}
$$

The actual incident direction \(\eta_2\in[-0.929875,-0.929824]\) lies inside

$$
I=\left[-\frac{24}{25},-\frac{37}{40}\right]
=[-0.96,-0.925].
\tag{2}
$$

The computation retains the entire accepted parameter box

$$
\begin{aligned}
\mu&\in[0.4569465810434636,0.4569465810454636],\\
\kappa&\in[0.7266024339374262,0.7266024339394262].
\end{aligned}
\tag{3}
$$

Let \(P_2\) denote the two successive new cubic-profile returns from (1). Its physical endpoint has \(x<0\), \(\dot x>0\), \(z=0\), and \(\dot z>0\). Define its amplitude, normalized direction, and elapsed time by

$$
A(\eta)=-x_{\rm out}>0,\qquad
g(\eta)=-\frac{\dot x_{\rm out}}{x_{\rm out}^2},
\qquad S(\eta)=t_{\rm out}-t_{\rm in}.
\tag{4}
$$

The negative sign in \(g\) reflects the shear pair \((x,p_x)\) to the positive-(x) normalization. The rigorous union of all terminal enclosures, rounded outward here, is

$$
\boxed{
\begin{aligned}
g(I)&\subset[-0.951541843,-0.9262248868]
\subset\operatorname{int}I,\\
A(I)&\subset[3.2128285795,3.2584889348],\\
S(I)&\subset[2.5857689076,2.6427199814].
\end{aligned}}
\tag{5}
$$

All crossings are transverse, and the step and event enclosures exclude skipped cubic zeros. These are two consecutive returns for every member of the interval family. The exact symplectic homogeneous identity gives, without another derivative integration,

$$
\boxed{
g'(\eta)=A(\eta)^{-3}
\in[0.0289035540,0.0301534728]
\subset(0,1/27).
}
\tag{6}
$$

The actual second-port direction therefore remains in this window under every normalized two-return iterate. This closes an infinite itinerary in the exact quartic invariant sector. Its global consequence and precise asymptotic profile are developed in [the oscillatory-channel theorem](spectator-planar-oscillatory-channel.md).

## Actual equation and branch

The integrated scalar equations are the complete equations on the exact invariant axial sector:

$$
\begin{aligned}
\ddot x&=-\kappa x^3+18\mu^2xz^2,\\
\ddot z&=3\mu^2z^3-18\mu^2x^2z,\\
H&=\frac12(\dot x^2-\dot z^2)
+\frac\kappa4x^4-9\mu^2x^2z^2+\frac{3\mu^2}{4}z^4.
\end{aligned}
\tag{7}
$$

The full physical profiles are \(s=x e_s\), \(c=\sqrt\mu\,z e\), \(a=b=0\), with the corresponding canonical momenta. Thus \(p_x=\dot x\) and the coefficient of \(p_c\) along \(e\) is \(-\dot z/\sqrt\mu\). Every initial datum in (1) has exact \(H=J=0\). The two-coordinate embedding is invariant in the full forty-five-coordinate scalar model; it is not obtained by dropping an adverse force term.

The analytic left-return theorem proves

$$
-0.92<\eta_{\rm esc}<0,
\qquad I\subset(-\infty,-0.92).
\tag{8}
$$

Every point of \(I\) therefore lies on one smooth next-port branch, crosses the shear axis exactly once, and reaches its first new cubic zero with \(x<0\). This excludes the finite-escape exception for the frozen second port without any numerical separation test. The new computation adds the second return and the trapping estimates (5).

The sector reflections

$$
R_x:(x,z,p_x,p_z)\mapsto(-x,z,-p_x,p_z),
\qquad
R_z:(x,z,p_x,p_z)\mapsto(x,-z,p_x,-p_z)
\tag{9}
$$

are canonical symmetries of (7). Their use below is confined to this invariant sector. In particular, \(R_x\) is not asserted to be a symmetry of the complete forty-five-coordinate Hamiltonian or its Clifford coefficient.

## One interval-cover computation

The source reuses the pinned multiprecision CAPD installation at commit `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`. It explicitly uses `MpInterval`, `MpIMap`, `MpIOdeSolver`, and `MpC0Rect2Set`, at 160-bit precision and Taylor order 22. The absolute and relative adaptive tolerances are \(10^{-24}\). As in the accepted method, these tolerances guide step selection; validated interval enclosures supply the proof.

The six state coordinates are \((x,z,u,v,\mu,\kappa)\), with \(u=\dot x\), \(v=\dot z\), and constant \(\mu,\kappa\). At each initial direction cell, the exact parameter map is

$$
(\eta,\mu,\kappa)\longmapsto
\left(1,0,\eta,\sqrt{\eta^2+\kappa/2},\mu,\kappa\right).
\tag{10}
$$

The map and its mean-value affine remainder initialize a doubleton enclosure. This retains inclusion of the correlated zero-energy family over the entire coefficient box. Rectangular enclosing sets may contain additional energies; no claim that every enclosure point has zero energy is needed.

The initial interval \(I\) is divided into 128 equal rational cells. The single execution subdivided one cell, numbered \(98/128\), because its first enclosure was too wide to prove strict image inclusion. Both of its halves were then certified. The final 129 closed cells cover all of \(I\); no incident direction is omitted. There were 130 cell attempts and 21,361 validated Taylor steps in total, including the unsuccessful coarse attempt. The source caps the cover and step budgets, and terminates with failure if they are exceeded. It did not start another parameter window or repeat an earlier flight.

A floating Runge–Kutta guide chooses convenient finite decimal pre-event times. Those numbers are used only as exact rational targets for the interval integrator. The guide supplies no error bound or accepted event. Every target and event must pass the independent interval checks described below; otherwise the same direction cell is subdivided.

## Successive return construction

Starting from (10), the first validated segment and event give

$$
x_1<0,\qquad u_1<0,\qquad v_1<0,\qquad z_1=0.
\tag{11}
$$

Put \(A_1=-x_1>0\) and \(\eta_+=-u_1/x_1^2>0\). Apply \(R_xR_z\) and quartic dilation by \(A_1^{-1}\). The normalized next initial datum again has \(x=1,z=0\), now with

$$
u=\eta_+>0,\qquad v=\sqrt{\eta_+^2+\kappa/2}>0.
\tag{12}
$$

The entire interval enclosure of \(\eta_+\) is used in this exact root map. Correlations with the first amplitude, time, and coefficients may be lost, which enlarges the set but preserves inclusion of every actual continuation.

The second validated normalized segment ends with

$$
x_2>0,\qquad u_2<0,\qquad v_2<0,\qquad z_2=0.
\tag{13}
$$

Undoing the first normalization gives the physical two-return signs stated before (4), and the exact formulas

$$
A=A_1x_2,\qquad
g=\frac{u_2}{x_2^2},\qquad
S=T_1+\frac{T_2}{A_1}.
\tag{14}
$$

Here \(T_1\) is the first elapsed time at the original normalization and \(T_2\) is the second elapsed time after setting its initial shear amplitude to one. The complete output retains both component amplitudes and times, in addition to their terminal combinations. Its useful outward coarsenings are

| Quantity | Uniform interval |
| --- | ---: |
| Intermediate direction \(\eta_+\) | \([0.2656370,0.2697640]\) |
| First amplitude \(A_1\) | \([4.5461746,4.5720405]\) |
| Second normalized amplitude \(x_2\) | \([0.7067103,0.7126991]\) |
| First elapsed time \(T_1\) | \([2.2209765,2.2780734]\) |
| Second normalized elapsed time \(T_2\) | \([1.6596478,1.6653383]\) |

These are enclosing intervals, not independent trajectory parameters. Their loss of correlation is retained in the reported bounds.

## Event and first-return proof

Each validated fixed-time step carries a continuous enclosure. Before an event, the program accepts a step only if its whole enclosure has \(z>0\), or if its cubic velocity has one strict sign and both endpoint boxes stay on the positive side. At an initial section point \(z=0\), the first endpoint is positive and the strict velocity condition certifies departure into that side. Thus a zero cannot be skipped between validated steps.

After a pre-event box \(X\), an elementary interval flowbox \(Y\) is constructed and checked to satisfy

$$
X+[0,d]F(Y)\subset\operatorname{int}Y
\tag{15}
$$

in the four active coordinates. The two coefficient coordinates remain constant. The program also verifies

$$
X_z>0,\qquad F_z(Y)<0,\qquad X_z+dF_z(Y)<0.
\tag{16}
$$

The first-exit argument for (15) proves existence throughout \([0,d]\). Equation (16) proves a unique transverse cubic zero in that flowbox. Its time and state are enclosed by

$$
\tau_{\rm hit}\in-\frac{X_z}{F_z(Y)}\subset(0,d),
\qquad
Z_{\rm hit}\in X+\tau_{\rm hit}F(Y),\qquad z_{\rm hit}=0.
\tag{17}
$$

Both normalized legs use these checks. Hence the two computed events are successive first returns on their respective branches for the entire family. The source also checks all endpoint momentum and position signs in (11) and (13), image inclusion, amplitude growth, and time bounds before accepting a cell.

## Full terminal enclosure

At the two-return physical endpoint, with the initial shear amplitude equal to one, exact energy and the definitions in (4) give

$$
\boxed{
x=-A,\qquad z=0,\qquad
u=-gA^2>0,\qquad
v=A^2\sqrt{g^2+\kappa/2}>0.
}
\tag{18}
$$

Using the complete terminal intervals in (5) and the unchanged coefficient box gives the following outward rectangular enclosure for every actual endpoint:

$$
\begin{aligned}
x&\in[-3.2584889348,-3.2128285795],\qquad z=0,\\
u&\in[9.560741,10.103234],\\
v&\in[11.406893,11.959628],\\
p_c\cdot e&=-v/\sqrt\mu
\in[-17.692326,-16.874646].
\end{aligned}
\tag{19}
$$

All other coordinates and momenta have their exact axial fixed-space values. Equation (18), rather than independent choices from this rectangle, records the actual terminal energy relation. The values in (19) are obtained by exact rational endpoint operations and outward square-root bounds from (5); they require no additional trajectory integration.

## Global mechanism

For fixed physical \(\mu,\kappa\), the finite-return map is smooth on a neighborhood of the compact interval \(I\). The canonical primitive \(\beta=\lambda-d(q\cdot p)/3\) is preserved at zero energy. On a signed axial port, \(\beta=-x^3d\eta/3\). The sector reflections in (9) are canonical, so the normalized two-return map satisfies exactly

$$
g'(\eta)=A(\eta)^{-3}.
\tag{20}
$$

Combining (5) and (20) proves that \(g\) maps \(I\) strictly into itself and is a contraction. It has one fixed direction \(\eta_*\), and every point of \(I\), including the actual frozen \(\eta_2\), converges to it under iteration.

Let \(R_n>0\) be the magnitude of the shear coordinate at these two-return cycle ports, and let \(\eta_n=g^n(\eta_2)\). Then

$$
R_{n+1}=R_nA(\eta_n),\qquad
t_{n+1}-t_n=\frac{S(\eta_n)}{R_n},\qquad
R_n>3^nR_0\quad(n\ge1).
\tag{21}
$$

The physical cycle times sum to a finite endpoint \(T\). In particular,

$$
\frac83<R_n(T-t_n)<\frac92.
\tag{22}
$$

Using the refined intervals in (5) gives the stronger outward bound

$$
3.730679<R_n(T-t_n)<3.836993.
\tag{23}
$$

Every normalized cycle has only its certified transverse cubic zeros, and its shear coordinate is nonzero at each such port; it cannot pass through the configuration origin. Compactness of the entire certified family gives a common positive minimum and finite maximum configuration norm along these normalized cycles. Together with (21)–(23), this yields \(|q(t)|\asymp(T-t)^{-1}\) and infinitely many cubic-profile sign changes before \(T\). Thus the conclusion is actual finite-time oscillatory escape, including repeated radial turns, in this quartic invariant sector.

The normalized two-return fixed direction gives a relative self-similarity involving \(R_x\). Since \(R_x^2=1\) within the invariant sector, the literal orbit repeats its normalized phase after four ports and dilation \(A_*^2\). The detailed profile, convergence rate, and factor-energy growth are proved in [the oscillatory-channel note](spectator-planar-oscillatory-channel.md). The [full-normal note](spectator-planar-oscillatory-normal-map.md) distinguishes this invariant-sector theorem from finite or infinite continuation of the other forty-three canonical pairs.

The result is a characteristic trajectory of the indefinite quartic normal Hamiltonian, not a positive-kinetic full-BFSS trajectory. It proves no occupied reinjection, ambient attracting channel, full transverse Floquet stability, or quantum endpoint domain.

## Reproduction and record

The archived source and output are byte-identical to those of the single executed certificate. Reuse the pinned multiprecision CAPD installation described in [the preceding certificate's build recipe](spectator-planar-next-port-certificate.md#reproduction); no earlier executable is invoked. From this note's directory the new commands are

```sh
clang++ -std=c++17 -O2 -frounding-math -D__HAVE_MPFR__ -D__USE_NATIVE__ \
    -I/tmp/spectator-capd-078/install/include -I/opt/homebrew/include \
    spectator-planar-return-window-079.cpp \
    /tmp/spectator-capd-078/install/lib/libcapd.a \
    -L/opt/homebrew/lib -lmpfr -lgmp -o /tmp/spectator-planar-return-window-079
/tmp/spectator-planar-return-window-079 \
    > /tmp/spectator-planar-return-window-079.txt \
    2> /tmp/spectator-planar-return-window-079-progress.txt
```

The complete archived output gives every accepted cell and the final union, including all terminal amplitude and time ranges. The progress record retains the single subdivision. The successful execution exited with code zero. No adjacent window, extra port sequence, or second validation execution was added after this result.
