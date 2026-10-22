# Spectator planar next-port certificate

Date: 2026-10-22. Batch: 078. Status: a new computer-assisted determination of the distinguished first-port parameter and its actual next finite crossing, uniform over the accepted physical coefficient interval; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The analytic inputs are the new [actual unstable initial enclosure](spectator-planar-axial-unstable-initial-box.md), the new [escape-exception sign](spectator-planar-escape-parameter-sign.md), and the accepted [next-port classification](spectator-planar-next-port-alternative.md). This calculation targets a previously uncomputed two-coordinate flight. No old attachment certificate, flight enclosure, or spectrum is rerun.

The successful new computation is preserved as [C++ source](spectator-planar-next-port-078.cpp), [full interval output](spectator-planar-next-port-078.txt), [progress record](spectator-planar-next-port-078-progress.txt), and [compile record](spectator-planar-next-port-078-compile.txt).

## Result

The actual distinguished positive axial unstable branch has

$$
\boxed{
0.2708457<\eta_u<0.2708463.
}
\tag{1}
$$

This is a rigorous interval enclosure of its normalized shear momentum at its first \(c=0\) crossing. It holds throughout

$$
\begin{aligned}
\mu&\in[0.4569465810434636,\ 0.4569465810454636],\\
\kappa&\in[0.7266024339374262,\ 0.7266024339394262].
\end{aligned}
\tag{2}
$$

The analytic sign theorem gives \(\eta_{\rm esc}<0\), while the accepted reversibility identity gives \(\eta_{\rm org}=-\eta_u<0\). Thus (1) separates the actual datum from both exceptions and decides that its next port is reached at finite physical time.

The same new computation directly validates that next crossing and its direction. Both crossings have positive axial shear position. If the first crossing is used as the scale, then

$$
\boxed{
\frac{x_2}{x_1}\in[0.7136545,\ 0.7136627],\qquad
\eta_2=\frac{p_{x,2}}{x_2^2}\in[-0.929875,\ -0.929824].
}
\tag{3}
$$

The first cubic velocity is negative and the second is positive. The second shear momentum is strictly negative. The program excludes any intervening cubic zero, so this is the next crossing, not merely a later intersection. The bound (3) is not a claim about a third crossing or a global cycle.

## Exact initialized family

Use the actual invariant-sector variables

$$
\begin{aligned}
\ddot x&=-\kappa x^3+18\mu^2xz^2,\\
\ddot z&=3\mu^2z^3-18\mu^2x^2z,\\
H&=\frac12(\dot x^2-\dot z^2)
+\frac\kappa4x^4-9\mu^2x^2z^2+\frac{3\mu^2}{4}z^4.
\end{aligned}
\tag{4}
$$

The original cubic coordinate is \(c=\sqrt\mu\,z e\), for the unit planar cubic \(e\), and its canonical momentum is \(p_c=-\dot z e/\sqrt\mu\). The shear momentum is \(p_x=\dot x\). All physical moments vanish on this exact fixed-space embedding of the full forty-five-coordinate model.

Let \(r_0=1/100\), \(h=\mu\sqrt{3/2}\), and initialize

$$
\boxed{
\begin{aligned}
x_0&=r_0,\qquad z_0=1,\qquad
f_0\in[3.000019,\ 3.000021],\\
\dot x_0&=h r_0f_0,\\
\dot z_0&=\sqrt{h^2[1+(f_0^2-12)r_0^2]
+\frac\kappa2r_0^4}>0.
\end{aligned}}
\tag{5}
$$

Every member of this parameterized family has exact energy zero. The unstable-initial-box theorem proves that it contains the actual positive strong-unstable branch for every coefficient pair in (2). Thus the initial family is a rigorous enclosing family, with the nonlinear graph error retained. Its proof uses the exact inward barriers \(3+0.19r^2\le a/(hr)\le3+0.21r^2\), where \(r=x/z\) and \(a=\dot x/z^2\); this is the invariant shape-variable statement used in (5).

The six integration coordinates are

$$
(x,z,u,v,\mu,\kappa),\qquad
u=\dot x,\quad v=\dot z,\quad \dot\mu=\dot\kappa=0.
\tag{6}
$$

In particular, the physical coefficients are interval-valued constant state coordinates; they are not replaced by their midpoints. The initial map from \((\mu,\kappa,f_0)\) to (6) is evaluated with MPFR interval arithmetic and enclosed by a mean-value affine doubleton:

$$
\mathcal I(m+\delta)
\in\mathcal I(m)+D\mathcal I(m)\delta
+[D\mathcal I(B)-D\mathcal I(m)]\delta,
\qquad m+\delta\in B.
\tag{7}
$$

The first term, Jacobian, and remainder in (7) are all intervals evaluated by the program. This preserves inclusion of the correlated zero-energy family without pretending that an enclosing rectangular box consists only of zero-energy points.

## Validated fixed-time segment

The program uses CAPD at pinned commit `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`, explicitly using `MpInterval`, `MpIMap`, `MpIOdeSolver`, and `MpC0Rect2Set`. The state precision is 160 bits, the Taylor order is 22, and the absolute and relative adaptive tolerances are \(10^{-24}\). These tolerances choose steps; the successful interval enclosures supply the error control.

The first segment is integrated to the exact decimal time

$$
t_{1,-}=1.68207
\tag{8}
$$

in 94 validated steps. At every step the continuous enclosure is checked to stay in \(z>0\). If that interval test alone is inconclusive, the program accepts the step only when the cubic velocity has one strict sign throughout the step and both endpoint boxes have positive \(z\). Monotonicity then excludes a zero between them. Thus no earlier cubic crossing is hidden by a fixed-time output.

At the first certified section event, the entire resulting rectangular box is restarted with exact coordinate \(z=0\). The second segment is integrated for

$$
t_{2,-}=0.1148
\tag{9}
$$

in 52 validated steps. The analogous continuous-enclosure or strict-monotonicity test keeps it in \(z<0\) after the initial event. The initial step may include \(z=0\), but its velocity is strictly negative and its endpoint is negative. These checks exclude any intervening return before the second event.

Restarting with the whole first-section box enlarges the family and loses parameter and energy correlations. This is harmless for the enclosure: the next flight is proved for that entire larger box. Exact energy identities below apply to the actual zero-energy trajectories contained in it, not to every point in the rectangular restart box.

## Explicit transverse event enclosure

Section events are proved by elementary interval flowboxes after the two fixed-time segments. Let \(X\) be the pre-event state box, \(F\) the complete polynomial vector field in (6), and \(d>0\) a proposed short duration. The program constructs a box \(Y\) and verifies

$$
X+[0,d]F(Y)\subset\operatorname{int}Y
\tag{10}
$$

in the four active coordinates. The two coefficient coordinates remain exactly constant. The standard first-exit argument gives existence and enclosure inside \(Y\) for the whole duration. The code also verifies a strict sign of \(F_z(Y)=v(Y)\), the pre-event side of \(X_z\), and the opposite side of \(X_z+dF_z(Y)\). Every trajectory therefore has exactly one transverse zero in this flowbox.

Its time and state satisfy

$$
\tau_{\rm hit}\in-\frac{X_z}{F_z(Y)}\subset(0,d),
\qquad
Z_{\rm hit}\in X+\tau_{\rm hit}F(Y),
\qquad z_{\rm hit}=0.
\tag{11}
$$

The division is valid because the whole velocity interval has one strict sign. The first and second event durations are respectively \(10^{-5}\) and \(3\cdot10^{-4}\). Both self-inclusions close after two box expansions. The full boxes and vector-field ranges are printed in the archived output, so the event proof is independent of a numerical root tolerance.

The resulting outward-rounded times are

$$
\begin{aligned}
t_1&\in[1.68207512830,\ 1.68207514359],\\
t_2-t_1&\in[0.11490239149,\ 0.11490247426].
\end{aligned}
\tag{12}
$$

Here the second interval is measured from the first section restart, with the full first-section uncertainty included.

## Port enclosure and transfer

The following convenient decimal intervals are rounded outward from the complete output. They use the initialization scale \(z_0=1\), before normalizing the first port.

| Quantity | First cubic zero | Second cubic zero |
| --- | ---: | ---: |
| \(x\) | \([14.4334087,14.4334113]\) | \([10.3004694,10.3005852]\) |
| \(p_x=\dot x\) | \([56.4234892,56.4235774]\) | \([-98.6593462,-98.6562791]\) |
| \(\dot z\) | \([-137.6604180,-137.6603565]\) | \([117.5692052,117.5751669]\) |
| \(\eta=p_x/x^2\) | \([0.2708457,0.2708463]\) | \([-0.929875,-0.929824]\) |
| Physical \(p_c\) coefficient | \([203.64613,203.64623]\) | \([-173.93337,-173.92454]\) |

In particular, both crossings are transverse with a large nonzero cubic momentum. Define \(A=x_2/x_1>0\), normalize the first shear position to one by quartic dilation, and denote the next normalized momentum by \(f(\eta_u)=\eta_2\). The new interval arithmetic gives

$$
\begin{aligned}
A&\in[0.7136545,0.7136627],\\
f'(\eta_u)=A^{-3}&\in[2.7511928,2.7512871],\\
\frac{H_{s,2}}{H_{s,1}}&\in[0.7294199,0.7294624],\\
\frac{p_{c,2}}{p_{c,1}}&\in[-0.8540961,-0.8540523],\\
x_1(t_2-t_1)&\in[1.6584331,1.6584347],\\
\frac{W_{12}}{x_1^3}
&\in[-0.2029428,-0.2029376].
\end{aligned}
\tag{13}
$$

The derivative identity in (13) uses the accepted exact symplectic and homogeneous section relation \(A^3f'=1\); it does not claim that a separate derivative integrator was run. Likewise the zero-energy action is the exact endpoint expression

$$
W_{12}=\frac{x_2p_{x,2}-x_1p_{x,1}}3.
\tag{14}
$$

At each exact zero-energy port,

$$
H_{s,j}=\frac12p_{x,j}^2+\frac\kappa4x_j^4
=\frac\mu2|p_{c,j}|^2.
\tag{15}
$$

Thus the actual second crossing reverses the cubic normal momentum and reduces its absolute magnitude to roughly \(85.4\%\) of its first value. The shear energy falls to roughly \(72.9\%\). This is a finite interaction and momentum transfer, not a transition to zero normal momentum. The [full normal return consequence](spectator-planar-certified-normal-return.md) retains the other forty-three transverse canonical pairs, the moment constraints, and the distinction from an occupied reinjection.

## Decision and scope

The parameter bound (1), the analytic inequality \(\eta_{\rm esc}<0\), and \(\eta_{\rm org}=-\eta_u\) close the concrete two-exception question for the distinguished trajectory. The direct second-event proof additionally supplies its finite output and the quantitative transfer (13). The normal momentum at the second port remains bounded away from zero in its normalized scale.

Both finite events persist for nearby full-coordinate constrained trajectories by the accepted canonical-map and strong-exit gluing results. Consequently sufficiently small suitably signed perturbations of the accepted launch in the occupied collar follow the established long planar passage and reach these two finite return-port neighborhoods. The actual launch has nonzero transverse data; this does not imply finite departure from, or entry into, an invariant occupied core.

The second parameter in (3) is negative. Its relation to the remaining negative escape parameter is not located here, so no third-port certificate or global repeating orbit is claimed. The computation and the analytic sign proof concern the scalar characteristic flow of the complete quartic normal Hamiltonian. They do not replace it with the full BFSS Hamiltonian, choose a Clifford eigenspace, establish a quantum reducing two-coordinate sector, or fix an endpoint operator domain.

## Reproduction

The successful archived source is byte-identical to the executed source. Build the pinned official CAPD source with multiprecision enabled and the local GMP/MPFR libraries. The installation used here was:

```sh
git clone https://github.com/CAPDGroup/CAPD /tmp/spectator-capd-078
git -C /tmp/spectator-capd-078 checkout 37057e5899bccaa6cd5701057b7e6ea5e232ef8b
uv run --with cmake cmake -S /tmp/spectator-capd-078 -B /tmp/spectator-capd-078/build \
    -DCAPD_ENABLE_MULTIPRECISION=ON -DCAPD_INTERVAL_TYPE=NATIVE \
    -DCMAKE_PREFIX_PATH=/opt/homebrew \
    -DCMAKE_CXX_FLAGS=-I/opt/homebrew/include \
    -DCMAKE_EXE_LINKER_FLAGS=-L/opt/homebrew/lib \
    -DCMAKE_INSTALL_PREFIX=/tmp/spectator-capd-078/install
uv run --with cmake cmake --build /tmp/spectator-capd-078/build -j2
uv run --with cmake cmake --install /tmp/spectator-capd-078/build
```

From this note's directory:

```sh
clang++ -std=c++17 -O2 -frounding-math -D__HAVE_MPFR__ -D__USE_NATIVE__ \
    -I/tmp/spectator-capd-078/install/include -I/opt/homebrew/include \
    spectator-planar-next-port-078.cpp \
    /tmp/spectator-capd-078/install/lib/libcapd.a \
    -L/opt/homebrew/lib -lmpfr -lgmp -o /tmp/spectator-planar-next-port-078
/tmp/spectator-planar-next-port-078 \
    > /tmp/spectator-planar-next-port-078.txt \
    2> /tmp/spectator-planar-next-port-078-progress.txt
```

The program exits with failure if any fixed-time enclosure, earlier-crossing exclusion, flowbox inclusion, event sign, or reported qualitative conclusion fails. The successful run used 146 validated fixed-time steps in total. Its state-box energy intervals in the output are labeled diagnostic: they reflect rectangular overestimation, while exact zero energy of the included physical family follows from (5) and conservation.
