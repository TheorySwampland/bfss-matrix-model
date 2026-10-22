# Spectator planar normal cocycle certificate

Date: 2026-10-23. Batch: 080. Status: a new complete interval Jacobi computation proves strict normalized contraction of all forty physical transverse pairs, uniformly over the accepted coefficient box; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the batch-079 [return window](spectator-planar-return-window-certificate.md), [oscillatory channel](spectator-planar-oscillatory-channel.md), and [full normal geometry](spectator-planar-oscillatory-normal-map.md). No earlier scalar certificate or trajectory is rerun.

The actual normalized two-port multipliers in the eighty-dimensional physical linear normal quotient all have modulus below \(7/8\). The true four-port multipliers therefore have modulus below \(49/64\). The complete normalized cocycle along the distinguished actual axial orbit contracts exponentially after a bounded transient factor. These are spectral and product-growth bounds, not an assertion that one fixed Euclidean matrix norm is below \(7/8\).

The balanced symplectic cocycle has thirty-six hyperbolic pairs and four elliptic pairs. Its hyperbolic growth stays below the physical dilation threshold, so it is compatible with normalized contraction. In particular, the result is not an everywhere elliptic normal Hamiltonian or a power bound for the balanced canonical dynamics.

## Actual finite target

The fixed normalized axial direction \(\eta_*\) is the unique fixed point of the accepted two-return map \(g\) on

$$
I=[-0.96,-0.925],\qquad 0<g'<1/27.
\tag{1}
$$

The base trajectory starts at

$$
(x,z,\dot x,\dot z)
=\left(1,0,\eta,\sqrt{\eta^2+\kappa/2}\right)
\tag{2}
$$

and obeys

$$
\ddot x=-\kappa x^3+18\mu^2xz^2,
\qquad
\ddot z=3\mu^2z^3-18\mu^2x^2z.
\tag{3}
$$

Its physical configuration is \(s=xe_s\), \(c=\sqrt\mu\,ze_c\), \(a=b=0\). At the second subsequent cubic zero, \(x=-A<0\), \(\dot x>0\), and \(\dot z>0\). The accepted certificate gives \(3<A<4\). The normal calculation retains the full accepted parameter box

$$
\begin{aligned}
\mu&\in[0.4569465810434636,0.4569465810454636],\\
\kappa&\in[0.7266024339374262,0.7266024339394262].
\end{aligned}
\tag{4}
$$

The new [scalar symmetry construction](spectator-planar-oscillatory-symmetry-map.md) identifies an exact full scalar canonical involution

$$
P_s:(s,p_s,c,p_c,a,p_a,b,p_b)
\longmapsto(-s,-p_s,c,p_c,a,p_a,b,p_b).
\tag{5}
$$

It follows from the accepted separate evenness of the complete scalar quartic in its four blocks. It extends the restricted shear reflection, preserves the invariant cubic port and amplitude, and commutes with the physical compact group. Thus the actual full four-port normal map at the fixed shape is the square of the normalized two-port derivative with the twist (5). No corresponding symmetry of the full Clifford coefficient is asserted.

## Complete block decomposition

Put \(m=\mu^2\). The new [occupied block derivation](spectator-planar-oscillatory-occupied-block.md) and [perpendicular block derivation](spectator-planar-oscillatory-perpendicular-block.md) give the complete transverse Jacobi equations. Use velocity coordinates in each scalar block,

$$
\ddot y=L_j(t)y,
\qquad
\Phi_j'=\begin{pmatrix}0&1\\L_j&0\end{pmatrix}\Phi_j,
\qquad \Phi_j(0)=I_2.
\tag{6}
$$

The scalar types and their physical multiplicities are

| Type | Acceleration coefficient \(L_j\) | Pair count | Two-port twist |
| --- | --- | ---: | ---: |
| \(b_0\) | \(-\kappa x^2+6mz^2/5\) | 6 | \(+1\) |
| \(b_1\) | \(-(1/6+3\kappa/8)x^2+3mz^2/5\) | 12 | \(+1\) |
| \(b_2\) | \(-2x^2/3-6mz^2/5\) | 12 | \(+1\) |
| \(s_2\) | \(-\kappa x^2\) | 2 | \(-1\) |
| \(c_1\) | \(-(18mx^2+3mz^2)/5\) | 2 | \(+1\) |
| \(c_0\) | \(-(36mx^2+12mz^2)/5\) | 1 | \(+1\) |
| \(a_E\) | \(-6mz^2/35\) | 2 | \(+1\) |
| \(a_0\) | \(-24mz^2/35\) | 1 | \(+1\) |

The remaining two physical pairs arise from two identical coupled two-coordinate blocks. In the rationally scaled coordinates of the occupied derivation, each has the equation

$$
\binom{U}{V}''=
\begin{pmatrix}
-\kappa x^2+9mz^2&9mxz\\
-18mxz&3mz^2
\end{pmatrix}
\binom{U}{V}.
\tag{7}
$$

Their velocity symplectic form uses the constant mass matrix \(\operatorname{diag}(3,-3/2)\). Thus this rational coordinate change does not replace the negative kinetic sign by a positive one. The full four-by-four velocity fundamental matrix \(\Phi_E\) is integrated before imposing the rotation constraint.

Each copy of (7) contains one of the two off-axis rotation and moment pairs. The third rotation pair is the cubic sine mode, whose exact equation is

$$
\ddot y=(3mz^2-18mx^2)y.
\tag{8}
$$

It is removed by its exact symmetry identity and need not be integrated. The scalar rows account for thirty-eight pairs; the two constrained quotients of (7) supply two more. All forty remaining pairs are therefore included. The full \(SO(6)\) residual quadratic moment condition remains; no additional pair is removed because of the stabilizer of the axial limit.

Every mode in (6)–(8) has zero first variation of the energy, radial cubic port coordinate, and shear amplitude at the axial base. Consequently the first-order event-time and amplitude variations vanish on these blocks. Their actual normal hitting derivatives are exactly the raw Jacobi matrices at the variable event time, followed by the endpoint dilation and the twist (5).

## Exact spectral decision

Write \(a=A(\eta_*)\) and \(d=a^{-3}\). For a scalar type, let \(\epsilon_j\) be the last table column. Its normalized two-port matrix is

$$
N_j=\epsilon_j
\begin{pmatrix}a^{-1}&0\\0&a^{-2}\end{pmatrix}
\Phi_j(S(\eta_*)),
\qquad \det N_j=d.
\tag{9}
$$

The determinant follows from the exact zero trace in (6). It does not rely on subtracting nearly equal numerical products. Since \(0<d<1\), the real quadratic characteristic polynomial gives the exact alternatives

$$
\begin{aligned}
|\operatorname{tr}N_j|<1+d
&\iff \rho(N_j)<1,\\
|\operatorname{tr}N_j|>1+d
&\iff \rho(N_j)>1.
\end{aligned}
\tag{10}
$$

For a complex conjugate pair the modulus is \(\sqrt d<1\); for real roots, their product is \(d\), and the crossings of the unit circle occur exactly at traces \(\pm(1+d)\). Thus (10) tests normalized growth, not merely hyperbolicity of the balanced symplectic matrix.

For the coupled block set

$$
N_E=
\operatorname{diag}(-1,1,-1,1)
\operatorname{diag}(a^{-1},a^{-1},a^{-2},a^{-2})
\Phi_E(S(\eta_*)).
\tag{11}
$$

The exact rotation solution in (7) is
\(r=(x,z,\dot x,\dot z)\). The conserved linear moment row is

$$
j=(-2\dot x,\dot z,2x,-z),
\qquad j(t)\Phi_E(t)=j(0).
\tag{12}
$$

At the fixed shape these identities give the forced characteristic factors \((\lambda-1)(\lambda-d)\). The surviving physical two-dimensional quotient therefore has characteristic polynomial

$$
\lambda^2-t_E\lambda+d,
\qquad
t_E=\operatorname{tr}N_E-1-d.
\tag{13}
$$

Apply (10) with \(t_E\) in place of the scalar trace. This avoids a configuration gauge that could become singular inside the flight. Equations (12)–(13) are fixed-shape spectral identities. Evaluating their right-hand sides over an enclosure containing \(\eta_*\) is valid; no forced eigenvalue one is assigned to an arbitrary map from \(\eta\) to a different \(g(\eta)\).

The actual four-port derivatives have the squared eigenvalues, because (5) is an involution and the twisted normalized two-port map squares to the actual four-port map. The balanced two-port matrix is \(a^{3/2}N\), so its expansion threshold is \(a^{3/2}\), as required by the batch-079 contact normalization.

## One bounded interval target

The new [C++ source](spectator-planar-normal-cocycle-080.cpp) integrates the base and all needed matrix entries together. The augmented dimension is

$$
6+8\cdot4+16=54.
\tag{14}
$$

The six base coordinates are \((x,z,\dot x,\dot z,\mu,\kappa)\), with constant parameters. Every fundamental matrix starts at its exact identity. The parameterized map (2) and its mean-value affine remainder initialize a CAPD multiprecision doubleton, retaining the correlated exact zero-energy base family.

The pinned CAPD installation is the one at commit `37057e5899bccaa6cd5701057b7e6ea5e232ef8b`. The new executable uses 160-bit `MpInterval`, Taylor order 22, and absolute and relative step-selection tolerances \(10^{-24}\). Inclusion is supplied by the validated interval solver, rather than by those tolerances. The declared target consists of two augmented passes, with an aggregate budget of 10,000 validated steps and 2,700 seconds. One failed event implementation and its targeted repair are retained below.

A bounded floating Runge–Kutta guide chooses one rational point \(c\in I\) and rational pre-event times. It is not an enclosure. The first augmented pass encloses all Jacobi matrices and the scalar residual \(g(c)-c\), retaining the full box (4). By (1) and the mean-value theorem, every actual coefficient pair has its fixed direction in

$$
\eta_*\in c+\frac{g(c)-c}{[26/27,1]}.
\tag{15}
$$

The second augmented pass starts over this complete fixed-shape enclosure and retains the same full parameter box. Thus the first pass locates the target of the genuinely new normal computation; it is not another validation of the old return window.

Both passes integrate directly through the actual first cubic crossing and stop at the second. Before and after the first crossing, continuous step enclosures exclude earlier zeros. If a tentative step loses the certified cubic sign, it is discarded and the preceding certified doubleton is retained. A short interval flowbox from that state proves the crossing's uniqueness and sign. The same construction can start from an earlier certified prebox suggested by the floating guide; the guide itself proves no event or sign.

For each crossing, the source constructs an augmented box \(Y\) from a pre-event box \(X\), checks

$$
X+[0,\Delta t]F(Y)\subset\operatorname{int}Y,
\tag{16}
$$

in all fifty-two nonconstant coordinates, and proves a strict cubic velocity sign and a crossing of the entire endpoint box. The first-exit argument gives existence over the whole flowbox; monotonicity gives one transverse zero. The interval event time and state are

$$
\tau\in-\frac{X_z}{F_z(Y)}\subset(0,\Delta t),
\qquad X_{\rm hit}\in X+\tau F(Y),
\qquad z_{\rm hit}=0.
\tag{17}
$$

The same enclosure includes every raw Jacobi entry at the true event. When useful, the source advances to nine tenths of the proved lower event-time bound and constructs a new flowbox. This fixed advance occurs before every possible crossing. It performs at most ten such refinements and retains the preceding proved box if a new numerical endpoint box loses its strict sign. Thus refinement follows the same forward flight and does not require a guessed crossing time.

After the first crossing the doubleton continues to the fixed post-event time whose existence and strict opposite cubic sign were proved by the flowbox. It preserves all Jacobi variables, with no independent restart from a rectangular first-return state. The absence of normal event-time corrections, established above, makes the final event's raw matrices the required normal matrices.

## Certified matrix

The center residual pass gives the following common enclosure of the actual fixed direction, rounded outward:

$$
\boxed{
\eta_*(\mu,\kappa)
\in[-0.93863858644724,-0.93863858638094].
}
\tag{18}
$$

The full fixed-shape Jacobi pass gives

$$
\boxed{
\begin{aligned}
a=A(\eta_*)&\in[3.23644691798,3.23644692040],\\
b=a^2&\in[10.47458865294,10.47458866853],\\
S(\eta_*)&\in[2.61988004294,2.61988004308],\\
d=a^{-3}&\in[0.02949813329,0.02949813337].
\end{aligned}}
\tag{19}
$$

The complete output contains every entry of the eight two-by-two matrices and the coupled four-by-four matrix. The trace intervals needed for the decision, rounded outward here, are

| Physical block | Normalized two-port trace | Pair count | Balanced type |
| --- | --- | ---: | --- |
| \(b_0\) | \([-0.907246133,-0.907246130]\) | 6 | Hyperbolic |
| \(b_1\) | \([-0.589352205,-0.589352203]\) | 12 | Hyperbolic |
| \(b_2\) | \([-0.538057234,-0.538057232]\) | 12 | Hyperbolic |
| \(s_2\) | \([0.710548052,0.710548055]\) | 2 | Hyperbolic |
| \(c_1\) | \([-0.613745046,-0.613745044]\) | 2 | Hyperbolic |
| \(c_0\) | \([0.091670134,0.091670136]\) | 1 | Elliptic |
| \(a_E\) | \([0.345770936,0.345770937]\) | 2 | Hyperbolic |
| \(a_0\) | \([0.185348989,0.185348990]\) | 1 | Elliptic |
| Coupled physical quotient | \([0.117216096,0.117216103]\) | 2 | Elliptic |

Every row has the exact determinant \(d\). In particular, every row satisfies

$$
\boxed{1+d-|t|>0.12225.}
\tag{20}
$$

The smallest margin occurs in \(b_0\). All nine decisions are strict throughout the full parameter and fixed-shape enclosure; there is no unresolved row or omitted physical multiplicity.

A useful uniform spectral rate follows without another integration or eigensolver. Set \(q=7/8\). The coarse bounds \(|t|<0.907247\) and \(0.02949<d<0.02950\) give

$$
|t|<q+\frac dq,
\qquad d<q^2.
$$

Applying (10) to the rescaled matrix \(N/q\) proves

$$
\boxed{
\rho(N_{2,\mathrm{red}})<\frac78,
\qquad
\rho(N_{4,\mathrm{red}})<\frac{49}{64}.
}
\tag{21}
$$

These inequalities are uniform and concern the entire eighty-dimensional quotient, not just its slowest scalar row.

For the balanced two-port matrix \(C=a^{3/2}N\), the hyperbolic/elliptic threshold is \(|t|=2\sqrt d\). The same enclosures give

$$
0.343<2\sqrt d<0.344.
\tag{22}
$$

The six hyperbolic types in the table have \(|t|>0.345\), while the three elliptic types have \(|t|<0.186\). Counting their physical multiplicities gives thirty-six hyperbolic pairs and four elliptic pairs, with strict separation from the balanced parabolic threshold. The actual four-port balanced matrix is the square of the two-port matrix and retains this classification. The balanced hyperbolic pairs make its powers unbounded; their expansion does not reach the normalized threshold in (10).

## Actual normal consequence

Let \(N_n\) be the normalized two-port normal map in smooth compatible physical quotient frames along the distinguished axial orbit, including the scalar involution (5). Its directions obey \(\eta_n=g^n(\eta_2)\). The finite event maps and quotient frames are smooth, and the accepted scalar contraction gives

$$
N_n=N_*+E_n,\qquad
\|E_n\|\le C_0 27^{-n}.
\tag{23}
$$

The fixed matrices form a compact continuous parameter family, and (21) puts their spectra strictly inside the circle of radius \(7/8\). Their powers therefore satisfy a common bound \(\|N_*^k\|\le M(7/8)^k\). The discrete variation-of-constants estimate proved in the symmetry note, applied to the summable errors in (23), yields

$$
\boxed{
\begin{aligned}
\|N_{n-1}\cdots N_0\|&\le C(7/8)^n,\\
\|N_{4,n-1}\cdots N_{4,0}\|&\le C(49/64)^n.
\end{aligned}}
\tag{24}
$$

The second line groups consecutive two-port factors into the actual four-port maps. The constant \(C\) allows transient growth and the chosen smooth frames. Equation (24) is not a claim that the Euclidean norm of each individual factor is below its spectral rate. The estimates are uniform over the coefficient box and compact positive initial-scale sets.

Thus the one-dimensional attraction established in batch 079 is now accompanied by actual exponential contraction of every remaining physical linear normal direction after the three forced rotation and moment pairs are removed. The residual \(SO(6)\) quadratic zero-moment cone is retained and preserved by the equivariant conformally symplectic transport. This is a linear cocycle conclusion; no new nonlinear basin or infinite quantum residence theorem is asserted here.

## Computation record

The first implementation required a strictly signed endpoint box at a guide-based pre-event time only \(10^{-7}\) before the floating crossing. Its positivity safeguard stopped the run with `unexcluded earlier cubic crossing`. The [failed source](spectator-planar-normal-cocycle-080-failed.cpp), [output](spectator-planar-normal-cocycle-080-failed.txt), [progress](spectator-planar-normal-cocycle-080-failed-progress.txt), [compile log](spectator-planar-normal-cocycle-080-failed-compile.txt), and [record](spectator-planar-normal-cocycle-080-failed-record.json) are preserved. The failed guard did not serialize its interval state, so no diagnosis of its interval width is claimed. It produced no fixed-shape or multiplier enclosure.

The repaired implementation uses the certified-state event construction in (16)–(17). It is the same unresolved normal target, with unchanged coefficients, parameter box, and two-pass design. Its remaining budget was 9,750 validated steps and 2,500 seconds, reserving more than the first attempt's at-most-175 steps and approximately 125.34 seconds.

The repaired execution completed successfully with exit code zero: 637 validated steps, 486.391 seconds, peak resident memory 148,799,488 bytes, and zero unresolved block decisions. Including the failed attempt, the target used at most 812 validated steps and approximately 612 seconds. The [complete output](spectator-planar-normal-cocycle-080.txt), [progress record](spectator-planar-normal-cocycle-080-progress.txt), and [compile record](spectator-planar-normal-cocycle-080-compile.txt) are archived with the exact executed source. All nine computational record files, including the failed attempt, are byte-identical copies of their temporary originals. No adjacent numerical target or subsequent integration was added.

From this note's directory, the successful source can be reproduced with the existing pinned multiprecision CAPD installation:

```sh
clang++ -std=c++17 -O2 -frounding-math -D__HAVE_MPFR__ -D__USE_NATIVE__ \
    -I/tmp/spectator-capd-078/install/include -I/opt/homebrew/include \
    spectator-planar-normal-cocycle-080.cpp \
    /tmp/spectator-capd-078/install/lib/libcapd.a \
    -L/opt/homebrew/lib -lmpfr -lgmp -o /tmp/spectator-planar-normal-cocycle-080
/tmp/spectator-planar-normal-cocycle-080 \
    > /tmp/spectator-planar-normal-cocycle-080.txt \
    2> /tmp/spectator-planar-normal-cocycle-080-progress.txt
```

These commands describe the archived new calculation; they do not invoke either of the earlier scalar return executables.

## Scope

The computation concerns the actual full scalar quartic Hessian along the oscillatory channel. It retains every transverse coordinate and removes only the three forced physical rotation and moment pairs. The perpendicular residual moment equation remains in the physical phase space, as described in the block note. The original finite-parameter \(SO(5)\) stratum is not replaced by a smooth quotient through the \(SO(6)\) axial limit.

The full Clifford coefficient, inherited physical covariance, and independent quantum trace components are not projected or discarded. A scalar normal verdict is not by itself a quantum endpoint-domain theorem or an approximate eigenstate. The large amplitudes belong to the homogeneous quartic normal model; they do not establish uniform validity of the original BFSS normal approximation at unbounded normal coordinates.
