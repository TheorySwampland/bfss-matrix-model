# Spectator planar attachment candidate

Date: 2026-10-20. Batch: 068. Status: a new reproducible numerical candidate connecting selected occupied outgoing data to the planar-c exterior, together with a concrete two-endpoint target for a future validated argument. This is not an attachment theorem. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [twelve-dimensional fixed system](spectator-fixed-section-outgoing-map.md#concrete-reduced-attachment-system), the [local planar escape family](spectator-planar-c-escape.md), and the new [analytic shear matching calculation](spectator-planar-shear-matching.md). No old certificate or diagnostic was rerun.

The actual polynomial flow has a narrowly located phase for which one continuous numerical trajectory reaches successively larger exterior sections while its rescaled coordinates approach the negative planar ray. Two nearby phases have opposite computed axial mismatches. The intervening finite flight, the signs, and the local graph remainder have not been enclosed by interval bounds. The sufficient c-width assumption of the earlier fixed-section outgoing theorem has also not been established for this launch.

## Exact model and fixed seed

Use the six configuration coordinates

$$
q=(A,P,z,b,r,h)
$$

from the companion [matching note, equations (1)–(3)](spectator-planar-shear-matching.md#actual-axial-equation). Their complete quartic potential includes the reciprocal perpendicular and cubic-shape forces. In velocity coordinates,

$$
\ddot q=-G\nabla V(q),\qquad
G=\operatorname{diag}\left(1,1,-\frac{3\mu}{2},
\frac12,-\mu,-\mu\right),
\tag{1}
$$

and

$$
H(q,\dot q)=\frac12\dot q^{\mathsf T}G^{-1}\dot q+V(q).
\tag{2}
$$

The [model source](spectator-planar-attachment-model.py) constructs this potential by direct substitution in the accepted tensors and differentiates it symbolically. Thus the numerical vector field is the actual twelve-dimensional restriction, including nonzero \(b,r,h\), rather than a planar-ray truncation. The fixed-space symmetries give all physical moments \(J=0\) identically. The actual Hamiltonian flow preserves (2).

The diagnostic uses the recorded decimal coefficients

$$
\mu=0.4569465810444636,\qquad
\kappa=0.7266024339384262.
\tag{3}
$$

No enclosure in these coefficients is part of the numerical result. Put

$$
\Omega=\sqrt\kappa,\qquad E=\frac{3\kappa}{4},\qquad
Z=\left(\frac{75E}{4}\right)^{1/4}.
\tag{4}
$$

The unperturbed shear circle is initialized at

$$
(A,P,\dot A,\dot P)
=(\cos\theta,\sin\theta,-\Omega\sin\theta,\Omega\cos\theta).
\tag{5}
$$

The spin-one phase is its positive turning point, initially \(z=Z\), \(\dot z=0\). Fix the following seed vectors once and for all:

$$
v_b=
\begin{pmatrix}
0.8490199947299744\\
0.5283607182112562
\end{pmatrix},
\qquad
v_c=
\begin{pmatrix}
0.21590978325867893\\
0.36592247805495776\\
-0.8258162339923141\\
0.37082509788586404
\end{pmatrix}.
\tag{6}
$$

Set

$$
(b,\dot b)=10^{-2}v_b,\qquad
(r,h,\dot r,\dot h)=10^{-3}v_c.
\tag{7}
$$

The vectors were found during a new exploratory preparation of the occupied linear equations. Their numerical preparation is not an assumption in the final family: (6) fixes literal decimal vectors, and only \(\theta\) varies in the shooting curve. In particular, the reproducible family does not silently change its seed direction at each phase.

Restore \(H=0\) by replacing \(z\) by \(sZ\). More generally, the source scales a spin profile as \(z\mapsto sz\), \(\dot z\mapsto s^2\dot z\). For the present turning-point launch, let \(E_{\mathrm{other}}\) be (2) after setting \(z=\dot z=0\), and let

$$
C=Z^2\left(-\frac{8\mu}{25}b^2
-\frac8{35}r^2-\frac8{175}h^2\right).
\tag{8}
$$

The exact positive solution is

$$
s^2=\frac{C+\sqrt{C^2+4EE_{\mathrm{other}}}}{2E},
\qquad
H=E_{\mathrm{other}}+Cs^2-Es^4=0.
\tag{9}
$$

This is an algebraic constraint prescription. Its floating-point evaluation has the small energy residual recorded below.

The amplitudes in (7) are velocity-coordinate amplitudes. Their canonical momenta are

$$
p_A=\dot A,\quad p_P=\dot P,\quad
p_z=-\frac{2\dot z}{3\mu},\quad
p_b=2\dot b,\quad
p_r=-\frac{\dot r}{\mu},\quad
p_h=-\frac{\dot h}{\mu}.
\tag{10}
$$

They should not be identified numerically with the canonical phase radii in earlier tube statements.

## Selected initial direction

At \(\theta\simeq2.8695379503\) and spin phase zero, the existing Cartan form \(Q(\theta,0)\), evaluated only at this new seed, gives

$$
\frac{X^{\mathsf T}QX}{|X|^2}\simeq4.82458>0,
\qquad
X=\left((v_b)_1,\frac{(v_b)_2}{\Omega}\right).
\tag{11}
$$

Its unnormalized value is approximately \(5.33135\). This evaluation uses the accepted [finite coefficient array](spectator-cartan-cone-certificate.json); it is not a revalidation of the certificate. It places the seed well inside its positive selected cone at the occupied reference.

Equation (11) does not establish all hypotheses of the [fixed-section outgoing theorem](spectator-fixed-section-outgoing-map.md#actual-outgoing-branch). That theorem requires a quantitatively much narrower c ball of the form

$$
|\gamma(0)|<\epsilon r_*
\left(\frac{\rho}{r_*}\right)^p,
\tag{12}
$$

with constants fixed by its proof. Neither those constants nor inclusion of (7) in that sufficient ball has been established here. A positive reference-cone value and small unscaled coordinates do not replace this check. The candidate therefore begins in concrete selected local outgoing geometry, but is not proved to lie in that theorem's particular guaranteed input branch.

## Exterior residual

For a physical exterior state, first apply exact c parity when its planar coordinate \(r\) is negative:

$$
(r,h,\dot r,\dot h)\longmapsto(-r,-h,-\dot r,-\dot h).
\tag{13}
$$

For \(u=T-t>0\), use the rescaled positions and velocities

$$
\bar q=uq,\qquad \bar q'=u^2\dot q-uq.
\tag{14}
$$

The positive planar equilibrium has \(\bar r=r_*^{\mathrm{pl}}=\sqrt{2/(3\mu)}\). The companion [tail helper](spectator-planar-shear-tail.py) computes the ten stable coordinates \(Y\), the quadratic radial graph \(g_{r,2}\), and the complete axial terms \(g_{a,2},g_{a,3}\). The probe solves the local radial phase equation

$$
U_r(u)-g_{r,2}(Y(u))=0
\tag{15}
$$

and then evaluates

$$
\mathscr R_{\mathrm{axial}}
=U_a-g_{a,2}(Y)-g_{a,3}(Y).
\tag{16}
$$

For the exact local escape graph, the analytic result is

$$
\mathscr R_{\mathrm{axial}}=O(|Y|^4).
\tag{17}
$$

The finite constant and the allowed graph radius have not been made numerical. Thus setting (16) to zero is a finite Taylor approximation to the escape condition, not an exact membership test. The radial phase choice is essential: using only \(u=r_*^{\mathrm{pl}}/|c|\) would omit lower-order corrections.

## One continuous flight

The final single-state diagnostic fixes

$$
\theta_{\mathrm{diag}}=2.869537950285809
\tag{18}
$$

as an input decimal, not as a certified root. DOP853 with relative tolerance \(2\times10^{-13}\) and absolute tolerance \(2\times10^{-15}\) integrates that one initial state continuously until its first outward crossing of

$$
|q|=320.
\tag{19}
$$

The smaller section events below are recorded in the same integration. Here \(R=|q|\) is the six-coordinate configuration norm. It is not the full canonical phase radius and not exactly \(|c|\). The reported c fraction makes the latter distinction explicit.

| \(R\) | Crossing time | \(|c|/|q|\) | \(|Y|\) | \(t+u\) |
| --- | --- | --- | --- | --- |
| 10 | 54.0144030270 | 0.991041087 | 0.319132213 | 54.1361030018 |
| 20 | 54.0756459094 | 0.998924379 | 0.107202823 | 54.1361028131 |
| 40 | 54.1059002593 | 0.999823171 | 0.038791179 | 54.1361028018 |
| 80 | 54.1210038354 | 0.999965932 | 0.016289692 | 54.1361028012 |
| 160 | 54.1285535414 | 0.999993847 | 0.007062778 | 54.1361028011 |
| 320 | 54.1323281908 | 0.999998955 | 0.002929124 | 54.1361028011 |

All entries are numerical evidence. In particular, convergence of the estimates \(t+u\) is not a proof of an actual blowup time.

The launch energy residual is \(-2.22\times10^{-16}\). At these six crossings,

$$
\frac{|H|}{1+|H_{\mathrm{kin}}|+|V|}
<1.4\times10^{-13}.
\tag{20}
$$

This is a useful diagnostic in the indefinite-energy system, where the separate terms grow rapidly and cancel. It is not an interval error bound. The complete initial state, crossing states, energies, residuals, and rescaled coordinates are in the [single-flight output](spectator-planar-attachment-candidate.json).

The finite-section continuation uses a separate phase root for each section, whereas the table above uses one fixed phase throughout. These are distinct computations. For example, at \(R=40\) the fixed-seed continuation gives

$$
\begin{array}{c|c}
\text{relative tolerance}&\text{phase root of (16)}\\ \hline
2\times10^{-12}&2.8695379503163\\
2\times10^{-13}&2.8695379502858
\end{array}
\tag{21}
$$

The difference is approximately \(3.1\times10^{-11}\). The earlier exploratory tolerance \(2\times10^{-10}\) shifted the phase by order \(10^{-9}\). Consequently the long decimal in (18) records the literal reproducible input; no certification of those digits is claimed. The [continuation output](spectator-planar-attachment-continuation.json) preserves both fixed-seed tolerance runs and all finite-section states.

## Concrete endpoint bracket

Two additional finite flights use exactly the same fixed seed family, at

$$
\theta_-=\theta_{\mathrm{diag}}-10^{-8},
\qquad
\theta_+=\theta_{\mathrm{diag}}+10^{-8}.
\tag{22}
$$

At their first outward \(R=320\) crossings, the computed values are:

| Phase | \(\mathscr R_{\mathrm{axial}}\) | \(|Y|\) |
| --- | --- | --- |
| \(\theta_-\) | \(+0.00209774125\) | \(0.00292913111\) |
| \(\theta_+\) | \(-0.00209771049\) | \(0.00292913149\) |

The rescaled axial positions are respectively \(+0.00209774105\) and \(-0.00209771019\). The other rescaled positions remain small; the planar cubic coordinate is approximately \(-1.207874516\) in both physical states. The [endpoint output](spectator-planar-attachment-bracket.json) contains their full data.

This is a concrete target for a validated intermediate-value argument. Opposite floating-point signs alone do not establish it. In particular, neither endpoint has been enclosed, and the continuous family between them has not been validated through the entire finite flight.

## Finite obligation for an attachment theorem

The new candidate reduces further work to specified objects rather than an unrestricted search:

* Enclose the actual flow for the fixed launch interval \([\theta_-,\theta_+]\), retaining the algebraic \(H=0\) prescription and the relevant coefficient uncertainty. Prove that every parameter reaches one common transverse exterior section and remains in the domain of one planar chart.
* Give an explicit local stable-graph radius and a numerical remainder bound for (17), including the radial phase correction. A coarse graph bound sufficient to separate the two endpoint signs would also suffice. The existing smooth graph theorem supplies neither constant.
* Combine those two bounds to prove opposite signs of the exact axial defining function and apply continuity. The resulting intersection would establish one actual twelve-dimensional attachment; it would not establish transversality of the occupied shooting curve unless an additional derivative bound is supplied.
* Separately compare the validated launch or an earlier crossing with the sufficient input ball (12), if attachment specifically from the guaranteed batch067 branch is desired.

For scale only, a hypothetical bound \(|\mathrm{remainder}|\le C_4|Y|^4\) on \(|Y|\le0.005\) would contribute less than \(0.002\) if \(C_4<3.2\times10^6\). This inequality is a target for a new bound, not a bound proved here. Finite-flight numerical error must also fit inside the sign margins.

No broad scan or repeated old validation is needed to formulate these obligations. The new two-endpoint target is sufficient to start a finite validation problem. It is not sufficient to announce its success.

## Reproduction and scope

The [probe source](spectator-planar-attachment-probe.py) loads the adjacent exact model and tail helper. From the repository root:

```sh
uv run --with sympy --with scipy python research/bfss-higher-rank-excited-states/work/spectator-planar-attachment-probe.py candidate 2e-13
uv run --with sympy --with scipy python research/bfss-higher-rank-excited-states/work/spectator-planar-attachment-probe.py shoot 2e-13
uv run --with sympy --with scipy python research/bfss-higher-rank-excited-states/work/spectator-planar-attachment-probe.py bracket 2e-13
```

`candidate` is one continuous flight. `shoot` varies the initial phase separately at each finite section. `bracket` evaluates the two fixed phases (22). Each output identifies itself as an unvalidated diagnostic.

The complete scalar system contains this fixed-space flow exactly, so an eventual validated orbit here would be a physical scalar characteristic with all moments zero. It would still lie in a special twelve-dimensional invariant subsystem. The planar escape family has codimension one there, after blowup time is varied, and codimension three in the full system. This candidate proves no open basin of escape, no incoming or returning channel, no unrestricted quantum exterior map, and no boundary condition at infinity. The positive-spin obstruction for the different constructed free-c family remains unchanged.
