# BFSS axial corrected aperture

Date: 2026-10-23. Batch: 089. The [entry](../ENTRY.md) was reread fully. This note gives one new validated finite-family flight from an explicitly chosen corrected canonical section map. It uses the accepted [dynamical launch coefficient enclosure](bfss-axial-dynamic-launch.md) and the exact [axial BFSS factor](bfss-axial-cubic-factor.md). No previous trajectory or coefficient calculation is rerun. The result awaits independent review.

Every exact energy-one launch in the four-dimensional section aperture defined below, with halfwidth \(10^{-10}\) in each physical canonical coordinate, crosses matrix radius 3 outward and then inward. The outward time lies in \([50.9174218749,50.9682031251]\); the inward time lies in \([59.3881249999,59.4877343751]\). Both crossings are transverse, and the whole validated flight has matrix radius below \(4.837116\). This is a finite return statement for the specified aperture. It does not bound the distance from an unspecified higher-order averaged chart to that aperture.

## Exact section convention

Use the factor coordinates \((r,s,b,p_r,p_s,p_b)\), with

$$
H=\frac{p_r^2}{12}+\frac{p_s^2+p_b^2}{2}
+3r^4+\frac{rs^3}{2\sqrt3}+\frac{s^4}{16}
+r^2b^2-\frac5{\sqrt3}rsb^2+\frac7{12}s^2b^2+\frac{b^4}{4}.
\tag{1}
$$

The section \(p_r=0,H=1\) has reduced symplectic form \(ds\wedge dp_s+db\wedge dp_b\). In the following explicit map, \(A=3^{-1/4}\) is a fixed parameter. Set

$$
\delta=\frac1{16},\qquad \eta=-\frac{93}{100},\qquad
x=\delta,\quad y=0,\quad P_s=\eta\delta^2,\quad
P_c=-\sqrt{\frac{\eta^2+\kappa/2}{\mu}}\,\delta^2.
\tag{2}
$$

One exact point map extending this central prescription is

$$
f_A(x,y)=\left(
x+\frac{\alpha x^2-\gamma y^2}{A}+\frac{\sigma x^3}{A^2},\quad
\left(1+\frac{\beta x}{A}+\frac{\rho x^2}{A^2}\right)y
\right),\qquad
\beta=\frac5{\sqrt3},\quad \gamma=\frac5{2\sqrt3}.
\tag{3}
$$

Together with the exact cotangent rule \((p_s,p_b)^{\mathsf T}=(Df_A)^{-{\mathsf T}}(P_s,P_c)^{\mathsf T}\), this is a local canonical section map. Its central Jacobian is diagonal and positive. Its coefficients \(\alpha,\sigma,\rho\) are precisely the certified dynamical values from the accepted launch note. Formula (3) deliberately specifies a finite map: its off-axis cubic coefficients multiplying \(xy^2\) and \(y^3\) are zero by definition. It is not asserted to be the full orthogonal normal-form reconstruction on an off-axis neighborhood.

At (2), define the exact central physical section coordinate by

$$
\begin{aligned}
s_*&=\delta+\frac{\alpha\delta^2}{A}+\frac{\sigma\delta^3}{A^2},&b_*&=0,\\
p_{s,*}&=\frac{P_s}{1+2\alpha\delta/A+3\sigma\delta^2/A^2},&
p_{b,*}&=\frac{P_c}{1+\beta\delta/A+\rho\delta^2/A^2}.
\end{aligned}
\tag{4}
$$

The certified interval inputs include the exact coefficients, and give

$$
\begin{aligned}
s_*&\simeq0.06551422652686793,\\
p_{s,*}&\simeq-0.003311430605855687,\\
p_{b,*}&\in[-0.005172203373953017,-0.005172203373882626].
\end{aligned}
\tag{5}
$$

The displayed decimal centers in (5) are explanatory; the complete outward intervals in the [certificate](bfss-axial-corrected-aperture.txt) define the computation.

For \(u=(u_1,u_2,u_3,u_4)\in[-10^{-10},10^{-10}]^4\), set

$$
(s,b,p_s,p_b)=(s_*+u_1,u_2,p_{s,*}+u_3,p_{b,*}+u_4),\qquad p_r=0,
\tag{6}
$$

and solve (1) exactly for its positive near-\(A\) root \(r\). The strict endpoint inequalities at \(r=0.7598,0.7599\), together with \(\partial_rH>0\), prove that this root exists uniquely for every input in (6). Interval Newton encloses all such roots in

$$
r\in[0.7598201678950532,0.7598201678954858].
\tag{7}
$$

The section coordinates in (6) are canonical. The radial root is solved using every term in the exact Hamiltonian (1); neither a radial-action substitution nor a truncated energy equation is used. The canonical fast phase and physical turning section need not coincide in an unspecified averaged chart. Here the physical section \(p_r=0\) is the exact defining convention, and no uncomputed phase projection is inserted.

## One validated family

The [new C++ source](bfss-axial-corrected-aperture.cpp) uses the accepted decimal coefficient enclosures, including their uncertainty, rather than replacing them by floating-point centers. It converts the section family to the exact mass coordinates

$$
a=r+\frac{s}{\sqrt{12}},\qquad c=r-\frac{2s}{\sqrt{12}},\qquad
\dot a=\frac{p_s}{\sqrt{12}},\qquad
\dot b=p_b,\qquad \dot c=-\frac{2p_s}{\sqrt{12}}.
\tag{8}
$$

It then propagates one containing six-dimensional interval product box under the exact factor vector field. That product box also contains points not satisfying the dependencies \(H=1,p_r=0\); enclosing this larger set encloses the exact constrained family (6). Its initial product-box energy lies in \([0.9999999997954963,1.0000000002045037]\). No energy correction is made during the evolution.

The run uses the existing CAPD build at commit `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`, MPFR precision 192 bits, order 22, a reorganizing `MpC0Rect2Set`, and adaptive step control with absolute and relative tolerance \(10^{-29}\). It terminates upon proving the inward crossing, after 867 steps. The source requests a solver maximum step of \(0.01\) before constructing `TimeMap`; this CAPD version's `TimeMap_template.h` replaces that maximum by the remaining horizon at each call. Thus the run used adaptive steps, and no \(0.01\) step bound is claimed or used.

For each step, `getLastEnclosure()` encloses the entire trajectory segment of the propagated set. Define

$$
\mathcal R^2=4a^2+b^2+2c^2,\qquad
\mathcal F=4a\dot a+b\dot b+2c\dot c=\mathcal R\dot{\mathcal R}.
\tag{9}
$$

The event assertions use strict signs of \(\mathcal R^2-9\) at the bracket endpoints and a strict sign of \(\mathcal F\) throughout every intervening step enclosure. Therefore every trajectory in the initial product box has exactly one crossing within each actual validated bracket. The assertions are not inferred from a sampled trajectory or from energy conservation diagnostics.

| Quantity | Certified outward enclosure | Certified inward enclosure |
| --- | --- | --- |
| Time | \([50.9174218749,50.9682031251]\) | \([59.3881249999,59.4877343751]\) |
| Radius at left endpoint | \([2.97197787583,2.97201078171]\) | \([3.04162011695,3.04806294235]\) |
| Radius at right endpoint | \([3.01209626117,3.01213068581]\) | \([2.94560714482,2.95274987750]\) |
| Flux throughout bracket | \([2.28689881860,2.44077589912]\) | \([-2.98165167850,-2.77211561320]\) |

Each tabulated interval is rounded outward from the full certificate, including a small decimal padding on the time endpoints. The sign and uniqueness assertions refer to the actual validated endpoint times stored in that certificate. At an exact event, \(\mathcal R=3\), so in particular

$$
\dot{\mathcal R}_{\rm out}>0.7622,\qquad
\dot{\mathcal R}_{\rm in}<-0.9240.
\tag{10}
$$

The full-step enclosure gives

$$
\boxed{\mathcal R(t)<4.837116\quad\text{for every enclosed trajectory and }0\le t\le t_*.}
\tag{11}
$$

Here \(t_*\) is the final validated endpoint time, contained in \((59.4877343749,59.4877343751)\).

The event boxes have \(c>2\), with \(|a|<0.245\) and \(|b|<0.061\). Thus this excursion is near the positive \(c\)-axis valley. The earlier quadratic representative's accepted floating-point flight instead visited an off-axis valley. The new result concerns a different exact launch and an interval family; it supplies no estimate identifying those two itineraries.

The [ambient return extension](bfss-axial-ambient-return.md) thickens this certified family to an explicit neighborhood in the full nine-matrix phase space, intersected with the exact Gauss, energy and zero spatial-charge constraints. It does not require the full trajectory to remain in the axial factor.

## Why a higher-jet bound is still separate

The completed [canonical sixth-order Hamiltonian](bfss-axial-sixth-momentum.md) and the orthogonal cubic reconstruction gauge do not fix a unique finite section map. This is an actual coordinate freedom, rather than an uncertainty that a sixth-order coefficient computation can remove.

For example, at fixed \(A\), compose any compatible chart with the exact cotangent lift

$$
\widetilde x=x+c\frac{x^5}{A^4},\qquad
\widetilde P_s=\frac{P_s}{1+5cx^4/A^4},\qquad
(\widetilde y,\widetilde P_c)=(y,P_c).
\tag{12}
$$

For \(c\ge0\), this is a local analytic, reversible canonical map. Its first configuration change has weight five and first momentum change weight six, where \(Q\) has weight one and \(P\) weight two. It preserves the complete accepted cubic configuration jet and all coefficients of \(H_4+H_6\): substituting (12) first changes \(H_4\) at weight eight. A full canonical extension with \(A=A(I)\) uses the corresponding fast-angle correction; it leaves \(I\) unchanged because its generator has no fast-angle dependence. Thus including fast action and phase does not eliminate this freedom.

Nevertheless, at the finite launch \(x=\delta\), (12) changes the configuration by \(c\delta^5/A^4\). Already \(c=1\) gives \(3/1048576\simeq2.8610\times10^{-6}\), far above the certified aperture's halfwidth. The known jets give no upper bound on \(c\). They therefore give no uniform numerical bound on the distance from every compatible higher chart to (4), nor do they prove that an unspecified averaged launch belongs to the aperture (6). One must specify a concrete finite higher canonical construction and bound its remainder, or define the source directly by a concrete physical section map such as (3)–(6).

The result established here is the latter: an exact canonical physical aperture with a validated return, together with a full classical constrained thickening. It does not establish that the previously unspecified normal-form source is inside this aperture, construct the full quantum returning Poisson field, or settle the positive-point-spectrum question.

## Reproduction

From the repository root, compile the new source against the already accepted CAPD installation:

```sh
clang++ -std=c++17 -O2 -frounding-math -D__HAVE_MPFR__ -D__USE_NATIVE__ \
    -I/tmp/spectator-capd-078/install/include -I/opt/homebrew/include \
    research/bfss-higher-rank-excited-states/work/bfss-axial-corrected-aperture.cpp \
    /tmp/spectator-capd-078/install/lib/libcapd.a \
    -L/opt/homebrew/lib -lmpfr -lgmp -o /tmp/bfss-axial-corrected-aperture-089
/tmp/bfss-axial-corrected-aperture-089
```

The [archived output](bfss-axial-corrected-aperture.txt) records the single successful bounded run. The companion [metadata extraction](bfss-axial-corrected-aperture.py) reads that output, verifies only its new strict inequalities and coefficient-box containment, and produces the [machine-readable summary](bfss-axial-corrected-aperture.json). It does not execute a trajectory or reevaluate an old coefficient.
