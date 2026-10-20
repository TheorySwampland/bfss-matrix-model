# Spectator planar finite flight

Date: 2026-10-20. Batch: 069. Status: a computer-assisted classical attachment theorem for the actual averaged scalar Hamiltonian. A validated shooting family, two independent endpoint enclosures, and the quantified exact tail graph prove that a zero-energy, zero-charge launch with nonzero transverse \(b,c\) data reaches a finite-time planar \(c\) blowup.

The unit [ENTRY](../ENTRY.md) was reread fully. This note concerns the actual twelve-dimensional invariant fixed system from [the outgoing-map construction](spectator-fixed-section-outgoing-map.md#concrete-reduced-attachment-system), with the complete quartic potential in [planar shear matching](spectator-planar-shear-matching.md#actual-axial-equation). The previous [candidate](spectator-planar-attachment-candidate.md) only supplies a choice of literal initial data. Its floating-point trajectory is not used as an enclosure.

## Exact shooting family

Write \(q=(A,P,z,b,r,h)\), with mass matrix

$$
M=\operatorname{diag}\left(1,1,-\frac2{3\mu},2,-\frac1\mu,-\frac1\mu\right),
\qquad
H=\frac12\dot q^{\,T}M\dot q+V(q).
\tag{1}
$$

The equations are the actual polynomial system \(\ddot q=-M^{-1}\nabla V(q)\). All numerical constants in the generated vector field are initialized as exact rational numbers or square roots evaluated by MPFR intervals; the vector field contains no rounded binary64 model coefficients.

The broad flight box is

$$
\begin{aligned}
\theta&\in[\theta_-,\theta_+]
=[2.869537940285809,\ 2.869537960285809],\\
\mu&\in[0.4569465810434636,\ 0.4569465810454636],\\
\kappa&\in[0.7266024339374262,\ 0.7266024339394262].
\end{aligned}
\tag{2}
$$

The [refined physical coefficient enclosure](spectator-coefficient-refinement.md) is contained strictly in the last two intervals. At every input point set

$$
(A,P,\dot A,\dot P)
=(\cos\theta,\sin\theta,-\sqrt\kappa\sin\theta,\sqrt\kappa\cos\theta),
\qquad \dot z=0,
\tag{3}
$$

and fix the following exact decimal velocities and coordinates:

$$
\begin{aligned}
b&=0.008490199947299744,&
\dot b&=0.005283607182112562,\\
r&=0.00021590978325867893,&
h&=0.00036592247805495776,\\
\dot r&=-0.0008258162339923141,&
\dot h&=0.00037082509788586404.
\end{aligned}
\tag{4}
$$

These are literal initial data, independent of any numerical procedure that originally suggested them. Define \(E_{\rm other}=H|_{z=\dot z=0}\) using (1), and put

$$
D=\frac{8\mu}{25}b^2+\frac8{35}r^2+\frac8{175}h^2,\qquad
z=\sqrt{\frac{75}{8}\left(-D+\sqrt{D^2+\frac{16}{75}E_{\rm other}}\right)}.
\tag{5}
$$

Since \(H=E_{\rm other}-Dz^2-4z^4/75\), this gives exact \(H=0\). The initial square roots are well-defined throughout (2), as enclosed by the validated initial map. The fixed-space embedding gives exact total angular charge \(J=0\), preserved by the actual flow. The initial occupied shear energy is \(H_s=3\kappa/4\). The transverse \(b\) and \(c\) data are both nonzero.

A new [Arb evaluation](spectator-planar-launch-cone.py), with its [output](spectator-planar-launch-cone.json), applies the already accepted finite \(Q\) coefficient array only to this new launch box. For the unit seed in coordinates \((b,\dot b/\sqrt\kappa)\), it gives

$$
v_b^TQ(\theta,0)v_b>5.331,\qquad
\frac{v_b^TQ(\theta,0)v_b}{|v_b|^2}>4.824.
\tag{6}
$$

This establishes the positive reference cone. It does not verify the separate, much narrower sufficient \(c\)-width hypothesis of the earlier nonlinear outgoing-map theorem, nor does it place the launch on an exact unstable fiber.

## Validated common flight

The [CAPD program](spectator-capd-parameter-flight-069.cpp) integrates the twelve physical state variables together with \(\mu,\kappa,\theta\), whose derivatives are zero. The exact initial map and vector field are in the [generated header](spectator-capd-parameter-model-069.hpp); the [generator](spectator-capd-generate-069.py) imports only the accepted symbolic potential.

The calculation uses CAPD 6.1.0 at commit `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`, MPFR interval arithmetic with 160-bit precision, Taylor order 22, and a \(C^0\) doubleton set. Both tolerances are \(10^{-24}\); the minimum adaptive step parameter is \(10^{-20}\). Tolerances guide the step choice; the successful validated enclosure, not a tolerance interpreted as an error bound, supplies the proof. The native interval backend selected while building CAPD is not used for the state arithmetic: the program explicitly uses `MpInterval`, `MpIMap`, `MpIOdeSolver`, and `MpC0Rect2Set`.

The run completed 3,474 validated steps with exit status zero, reaching the same exact physical time

$$
t_*=54.1323
\tag{7}
$$

for the entire box (2). The [full interval output](spectator-capd-small-parameter-box-069.txt) and [step log](spectator-capd-small-parameter-box-069-progress.txt) are preserved. This proves existence and continuous dependence through \([0,t_*]\) for every member of the exact shooting family. It is a fixed-time result; no assertion about a first section crossing is needed.

At \(t_*\), every member has \(r<-317.60\). Apply the exact parity \((r,h,\dot r,\dot h)\mapsto(-r,-h,-\dot r,-\dot h)\), and use the constant reference remaining time

$$
u_0=0.00380280115.
\tag{8}
$$

The adapted tail coordinates are those in [the quantified graph note](spectator-planar-tail-graph-bound.md#adapted-coordinate). An exact rational postprocessing of the raw state intervals gives

$$
d<0.004970,\qquad
|U_r|<0.00009931,\qquad
|U_a|<0.005371.
\tag{9}
$$

These bounds imply the continuous-family radial criterion \(d\le0.005\), \(|U_r|\le0.0001\), \(|U_a|\le0.0054\). Thus the exact radial equation has a unique solution \(|\ell_*|<0.001\), continuously over the entire shooting family and parameter box. The companion proof gives \(F_\ell>1.198\) and endpoint radial margins exceeding \(0.000695\).

The postprocessing combines repeated linear terms before interval evaluation. For example, after the parity,

$$
U_r=\frac{u_0^2\dot r+3u_0r-4r_*}{5},\qquad
U_a=\frac{u_0^2\dot A+4u_0A}{7},\qquad
\sigma=\frac{3u_0A-u_0^2\dot A}{7},
\quad r_*=\sqrt{\frac2{3\mu}}.
\tag{10}
$$

The [checker](spectator-planar-flight-check.py) first expands every printed raw endpoint by \(10^{-30}\). All raw values are smaller than \(10^9\) and were printed with 42 significant digits, so this exceeds their possible formatting error. Subsequent operations use exact rational interval arithmetic. Square roots are enclosed using integer square roots and denominator \(10^{40}\). The printed intermediate tail values in the C++ log are looser because they reuse some interval variables; the checker evaluates the algebraically identical expressions (10).

## Endpoint calculation

The broad flight alone does not prove endpoint signs. The original doubleton labels are preserved by disabling reorganization, but the common affine remainder is too wide to separate the two endpoint images. Restricting those labels gives valid enclosures whose axial intervals contain both signs. The [unsuccessful label check](temp/spectator-planar-flight-label-check.json), with its [checker snapshot](temp/spectator-planar-flight-label-check.py), is retained and is not used as a sign certificate.

For completeness, label preservation follows pointwise: for each fixed original input label \(\xi\), \(z_n(\xi)\in x_n+C_n\xi+B_nr_n\). The initial mean-value remainder has this property. CAPD's [doubleton update](https://github.com/CAPDGroup/CAPD/blob/37057e5899bccaa6cd5701057b7e6ea5e232ef8b/capdDynSys/include/capd/dynset/C0DoubletonSet.hpp) replaces \(C\) by \(JC\), moves its interval remainder into the common error, and leaves \(r_0\) unchanged when reorganization is disabled. The QR operation changes the error basis only. The failure is quantitative wrapping, not a missing parameter-label argument.

Two independent fixed-phase runs use the [endpoint program](spectator-capd-endpoint-flight-069.cpp), with reorganization enabled because no label restriction is needed. Their phases are exactly \(\theta_-\) and \(\theta_+\). Their parameter centers and radii are

$$
\begin{aligned}
\mu_c&=0.45694658104446362537496662254768333661175,&
\delta\mu&=5\times10^{-41},\\
\kappa_c&=0.72660243393842621844956179007820217171005,&
\delta\kappa&=5\times10^{-41}.
\end{aligned}
\tag{11}
$$

These closed rational boxes contain the full refined physical coefficient enclosure. Both runs reached \(t_*\) with exit status zero: 3,444 validated steps at \(\theta_-\), and 3,422 at \(\theta_+\). Their raw interval outputs and progress logs are retained:

* [Negative phase endpoint output](spectator-capd-endpoint-minus-069.txt) and [progress](spectator-capd-endpoint-minus-069-progress.txt).
* [Positive phase endpoint output](spectator-capd-endpoint-plus-069.txt) and [progress](spectator-capd-endpoint-plus-069-progress.txt).

The following decimal bounds are rounded outward from the exact rational postprocessing:

| Phase | \(U_r\) enclosure | \(U_a\) enclosure | Stable norm |
| --- | --- | --- | --- |
| \(\theta_-\) | \([0.00001863249945,\ 0.00001863249946]\) | \([0.0020661214826,\ 0.0020661214828]\) | \(d<0.001871780\) |
| \(\theta_+\) | \([-0.00002126433930,\ -0.00002126433929]\) | \([-0.0020673552349,\ -0.0020673552347]\) | \(d<0.001871780\) |

All thirteen comparisons in the [final check output](spectator-planar-flight-check.json) passed: the whole-family radial-phase hypotheses, both endpoint inner-chart and sign hypotheses, and inclusion of the physical coefficients in both the broad and narrow parameter boxes. This uses the independent endpoint outputs, not the unsuccessful restricted-label enclosures.

## Actual attachment

Fix any parameter pair in (11), including the actual physical coefficients. The exact shooting family is continuous and exists through \(t_*\) by the broad validated flight. Its unique radial phase \(\ell_*(\theta)\) and exact axial residual
\(D(\theta)=U_a(\ell_*(\theta))-g_a(Y(\ell_*(\theta)))\)
are continuous by the continuous-family criterion in the tail note. The independently validated endpoints satisfy the original inner sign criterion. Consequently

$$
D(\theta_-)>0.0016,\qquad D(\theta_+)<-0.0016.
\tag{12}
$$

The intermediate value theorem gives at least one
\(\theta_*\in(\theta_-,\theta_+)\)
with \(D(\theta_*)=0\). Its radial residual is already zero by construction. Thus its physical state at \(t_*\), after the exact negative-\(c\) parity, lies on the full exact local stable graph. Uniqueness of the physical ODE attaches the validated finite flight to that graph's actual tail.

For this trajectory there is a finite time

$$
T=t_*+u_0e^{\ell_*(\theta_*)}
\in\left(t_*+u_0e^{-0.001},\ t_*+u_0e^{0.001}\right),
\qquad
r(t)\sim-\frac{1}{T-t}\sqrt{\frac2{3\mu}}.
\tag{13}
$$

The other rescaled coordinates tend to zero, so the configuration approaches the negative planar \(c\) direction while its norm diverges. Throughout the maximal interval before \(T\), the orbit is an exact trajectory of the full invariant fixed system, embedded in the full averaged scalar phase space, with \(H=J=0\). Its launch has occupied shear energy \(3\kappa/4\), the nonzero data (4), and the positive reference-cone property (6).

Quartic homogeneity gives further exact trajectories \(q_\lambda(t)=\lambda q(\lambda t)\), with velocities scaled by \(\lambda^2\), blowup time \(T/\lambda\), zero energy and charge, and initial occupied shear energy \(3\kappa\lambda^4/4\). Hence this construction has a dilation at every positive occupied shear energy.

The result certifies existence, not uniqueness or transversality of the shooting intersection. It does not establish the earlier outgoing-map theorem's narrower sufficient \(c\)-width hypothesis or an exact unstable-fiber origin. It supplies no open escape basin in the full phase space, quantum exterior subspace \(W\), quantum boundary condition, or normalizable zero eigenstate.

## Reproduction

The main C++ source and generated header are byte-identical to the executed files. The generator has only path substitutions to use neighboring files; its original executed version remains in [the temporary record](temp/spectator-capd-generate-069-original.py). The full [build output](temp/spectator-capd-069-build.txt) and [installation output](temp/spectator-capd-069-install.txt) are preserved. The toolchain was Apple Clang 21.0.0, GMP 6.3.0, and MPFR 4.2.2 on arm64 macOS.

Build the pinned official [CAPD source](https://github.com/CAPDGroup/CAPD/tree/37057e5899bccaa6cd5701057b7e6ea5e232ef8b) with `CAPD_ENABLE_MULTIPRECISION=ON`, `CAPD_INTERVAL_TYPE=NATIVE`, and local GMP/MPFR include and library paths. The actual local configuration was:

```sh
git clone https://github.com/CAPDGroup/CAPD /tmp/spectator-capd-069
git -C /tmp/spectator-capd-069 checkout 37057e5899bccaa6cd5701057b7e6ea5e232ef8b
uv run --with cmake cmake -S /tmp/spectator-capd-069 -B /tmp/spectator-capd-069/build \
    -DCAPD_ENABLE_MULTIPRECISION=ON -DCAPD_INTERVAL_TYPE=NATIVE \
    -DCMAKE_PREFIX_PATH=/opt/homebrew \
    -DCMAKE_CXX_FLAGS=-I/opt/homebrew/include \
    -DCMAKE_EXE_LINKER_FLAGS=-L/opt/homebrew/lib \
    -DCMAKE_INSTALL_PREFIX=/tmp/spectator-capd-069/install
uv run --with cmake cmake --build /tmp/spectator-capd-069/build -j2
uv run --with cmake cmake --install /tmp/spectator-capd-069/build
```

From this `work` directory, compile either source with:

```sh
clang++ -std=c++17 -O2 -frounding-math -D__HAVE_MPFR__ -D__USE_NATIVE__ \
    -I/tmp/spectator-capd-069/install/include -I/opt/homebrew/include \
    spectator-capd-parameter-flight-069.cpp \
    /tmp/spectator-capd-069/install/lib/libcapd.a \
    -L/opt/homebrew/lib -lmpfr -lgmp -o /tmp/spectator-capd-parameter-flight-069
```

Replace the source and output basename by `spectator-capd-endpoint-flight-069` for the independent endpoint program. The whole-family invocation is:

```sh
/tmp/spectator-capd-parameter-flight-069 \
    2.869537950285809 0.00000001 \
    0.4569465810444636 0.000000000001 \
    0.7266024339384262 0.000000000001
```

The two endpoint invocations use:

```sh
/tmp/spectator-capd-endpoint-flight-069 \
    2.869537940285809 0 \
    0.45694658104446362537496662254768333661175 5e-41 \
    0.72660243393842621844956179007820217171005 5e-41
/tmp/spectator-capd-endpoint-flight-069 \
    2.869537960285809 0 \
    0.45694658104446362537496662254768333661175 5e-41 \
    0.72660243393842621844956179007820217171005 5e-41
```

The optional symbolic regeneration command is `uv run --with sympy --with numpy --with scipy python spectator-capd-generate-069.py`. No previous certificate or trajectory is rerun by importing the symbolic potential.

The final comparison command, run once after both endpoint calculations completed, is:

```sh
uv run python spectator-planar-flight-check.py \
    spectator-capd-small-parameter-box-069.txt \
    --minus spectator-capd-endpoint-minus-069.txt \
    --plus spectator-capd-endpoint-plus-069.txt \
    --output spectator-planar-flight-check.json
```

Two earlier computations are retained as method records. A 192-bit, order-30 pilot with an overly restrictive tolerance reached a minimum-step enclosure failure near \(t=10.4385\); its [output](temp/spectator-capd-center-069.txt) and [error log](temp/spectator-capd-center-069-progress.txt) contain no certificate of the requested flight. A point-coefficient, reorganization-enabled [baseline](temp/spectator-capd-phase-box-069.txt) did finish in 3,244 steps, but its coefficients and endpoint information are insufficient for the physical attachment claim. Neither substitutes for the broad physical flight and independent physical endpoint boxes.
