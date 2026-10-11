# Focused anisotropic search

Date: 2026-10-12. The root [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This batch sought a classical SU(3) configuration below the now-sharp breakup coefficient $F(\lambda_2,\lambda_3,\lambda_4)$, beyond the families excluded in [anisotropic-binding.md](anisotropic-binding.md). The search retained every start and final result. It is not a quantum eigenvalue calculation or a global numerical minimization.

## Result

No subthreshold configuration was found. The main resulting advance is analytic: [four-color-obstruction.md](four-color-obstruction.md) proves that **every paired orthogonal color four-frame** obeys $H\ge F(\lambda_2,\lambda_3,\lambda_4)$, for every angular anisotropy. Further searches confined to that ansatz cannot succeed.

The calculation also explored momentum within the coordinate span, which the paired ansatz omits and general SU(3) Gauss law permits. Three full-moment continuations returned to the known equal-four finite well. Two additional searches imposed Gauss law through an exact commutator-kernel construction; their in-plane momenta contracted toward zero and their energies remained above breakup. These latter outcomes are numerical evidence with unresolved local and singular-stratum limitations. The full-phase-space classical minimum remains unknown.

## Boundary candidate

The new analytic starting point was the finite-overlap channel instability derived in [channel-color-hessian.md](channel-color-hessian.md). In the reducible SU(2)$\oplus$U(1) frame, let the squared U(1) radius be $q_0=R^2$ and the three internal squared radii be $q_1,q_2,q_3$. The transverse color-shape Hessian develops eight negative non-gauge directions when

$$
R^2<q_1+q_2+q_3.
$$

One exact finite branch keeps two Cartan directions and mixes the real and imaginary root generators by unequal angles:

$$
B_1=\cos\theta\,S_{12}+\sin\theta\,S_{23},
\qquad
B_2=\cos\phi\,A_{12}+\sin\phi\,A_{23}.
$$

Unlike the previous exhausted family, $\theta$ and $\phi$ vary independently. At fixed root radii, its best angle split gives a potential change

$$
\Delta V=\frac34[z(q_0-q_1-q_2-q_3)+z^2],
\qquad 0\le z\le\min(q_1,q_2).
$$

This is a genuine nonlinear direction lowering the finite-radius channel configuration. It does not automatically beat the breakup infimum because the finite channel already pays orbital kinetic energy. The companion note proves a positive excess when the internal radii are frozen, and reduces full radius relaxation in this family to two bounded shape variables. The general four-color theorem subsequently excludes binding even after that relaxation.

## Paired search

The source [anisotropic_shape_probe.py](anisotropic_shape_probe.py) jointly minimizes the energy-to-threshold ratio over all 32 real coefficients of four trace-orthogonal SU(3) color matrices and the angular parameters

$$
\lambda=(1,1,t,u),\qquad .005\le u\le t\le1,\qquad t\ge.02.
$$

For this ansatz, setting $\lambda_1=\lambda_2$ loses no favorable ratio: decreasing the largest assigned angular value to the second-largest lowers kinetic energy and leaves the comparator unchanged. The search allows all color radii and orientations. Six exact orthogonality constraints and the ordering constraint are imposed by SLSQP with analytic gradients. Each real matrix coefficient is bounded in absolute value by 20; reaching this cap is recorded as escape, not as a finite unconstrained minimum.

The exact comparator $F(1,t,u)$ is evaluated by convex minimization in the logarithms of its three radii, with its envelope derivative used in the ratio gradient. No fitted threshold coefficient is used. The five initial shapes are specified by geometry, including the new unequal-angle instability, two distinct roots next to two Cartans, a real-root cycle, two complex root planes, and a continuation of the previously observed finite well.

| Start | Initial $(t,u)$ | Final ratio | Outcome |
| --- | --- | ---: | --- |
| Unequal root-angle instability | $(.65,.25)$ | $1.0003498870$ | Commuting radius reaches the coefficient cap |
| Two Cartans and distinct real roots | $(.15,.04)$ | $1.0003494550$ | Commuting radius reaches the coefficient cap |
| Real-root cycle | $(.5,.2)$ | $1.0741630064$ | Finite result |
| Two complex root planes | $(.6,.25)$ | $1.2114137286$ | Finite result |
| Finite-well continuation | $(.85,.55)$ | $1.0582673680$ | Returns to the known finite well |

All five endpoints have $(t,u)=(1,1)$ up to rounding. The largest orthogonality residual is $3.1\times10^{-12}$. Exact symmetric seeds can stay in invariant subsets of the color variables, so a finite convergence flag is not a guarantee that the optimizer explored every transverse direction. That local-search limitation is superseded here by the algebraic theorem, which applies to every paired color frame, including every unvisited one.

The complete [JSONL result](anisotropic-shape-result.jsonl) includes initial and final frames, radii, charge assignments, commutator norms, threshold data, and all optimizer flags. Reproduce it with:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/anisotropic_shape_probe.py --maxiter 1800 > research/bfss-higher-rank-excited-states/work/anisotropic-shape-result.jsonl
```

## Full moment continuation

The kinetic reduction in [moment-map-search.md](moment-map-search.md) eliminates all 72 momentum variables exactly at fixed coordinates, full angular tensor, and Gauss moment. The new source [anisotropic_moment_probe.py](anisotropic_moment_probe.py) combines that reduction with a variable angular spectrum

$$
\lambda=(a,1,t,tv),
\qquad 1\le a\le4,\qquad .025\le t,v\le1.
$$

Here $a$ is also optimized. Monotonicity in the largest angular value has not been proved for the full SU(3) moment-constrained problem, so the paired argument for fixing it cannot be reused. Uniform coordinate scale is still eliminated analytically.

The starts target in-plane momentum. For an orthonormal color four-frame $B_i$, the map

$$
\beta:\Lambda^2\mathbb R^4\longrightarrow\mathfrak{su}(3),
\qquad \beta(K)=\sum_{i,j}K_{ij}[B_i,B_j]
$$

can have a nonzero kernel. Four colors in the real symmetric traceless subspace give a three-dimensional kernel. The numerical equal-four finite frame has two commutator singular values near zero; its exact two-Cartan realization in [four-color-obstruction.md](four-color-obstruction.md) has kernel dimension two. These kernels permit angular motion within the coordinate span that survives Gauss projection.

Three starts used spatial graph deformations guided by these kernel directions, followed by a small deterministic-seed perturbation into the full-coordinate stratum. The perturbation has coefficient .025 and random seed 6904; it is part of the preserved initial data. The momentum constraints are imposed by the SVD solve at every objective evaluation, rather than assumed from the initial graph.

| Start | Initial angular spectrum | Final ratio | Iteration |
| --- | --- | ---: | ---: |
| Finite-well commutator kernel | $(1,1,.7,.3)$ | $1.0582682226$ | $1267$ |
| Real symmetric commutator kernel | $(1,1,.5,.2)$ | $1.0582682919$ | $1435$ |
| Strongly anisotropic real shape | $(1.3,1,.2,.04)$ | $1.0582684503$ | $1325$ |

Every run returned to angular spectrum $(1,1,1,1)$ and a coordinate configuration with four singular values near $.891$ and four much smaller ones. The largest full angular/Gauss residual is $4.9\times10^{-15}$. All runs have relative-objective convergence flags. The objective becomes ill-conditioned near the limiting rank-four stratum, so these flags do not establish exact stationary convergence. The recorded raw gradient also includes angular derivatives at active box constraints and is not a projected optimality residual.

The complete [JSONL result](anisotropic-moment-result.jsonl) retains the initial, final, and best evaluated configurations, their momenta, singular values, residuals, and optimizer status. Reproduce it with:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/anisotropic_moment_probe.py --maxiter 1800 --seed 6904 > research/bfss-higher-rank-excited-states/work/anisotropic-moment-result.jsonl
```

## Exact in-plane construction

To isolate the extra motion without a nearly singular momentum inverse, choose any orthonormal color four-frame $B$ and a real skew matrix $K\in\ker\beta$. Let $D=\operatorname{diag}(\sqrt{q_i})$ and let $l_i>0$ be four paired angular components. In the four odd and four even spatial directions, put

$$
X_{\mathrm{odd}}=DB,\qquad X_{\mathrm{even}}=0,
\qquad
P_{\mathrm{odd}}=D^{-1}KB,
\qquad
P_{\mathrm{even}}=D^{-1}\operatorname{diag}(l_i)B.
$$

The ninth coordinate and momentum are zero. Gauss law is exactly $\beta(K)=0$. The angular tensor on the first eight directions is

$$
L=\begin{pmatrix}
-DKD^{-1}-D^{-1}KD&\operatorname{diag}(l_i)\\
-\operatorname{diag}(l_i)&0
\end{pmatrix}.
$$

Its skew singular values, rather than the four $l_i$, determine the actual breakup comparator. The kinetic energy is

$$
T=\frac12\sum_i\frac{l_i^2}{q_i}
 +\frac12\sum_{i,j}\frac{K_{ij}^2}{q_i}.
$$

The source [inplane_moment_probe.py](inplane_moment_probe.py) uses the exact real symmetric frame $(T_3,S_{12},S_{13},S_{23})$, its three-dimensional commutator kernel, and arbitrary SO(4) frame rotations. It varies three radius ratios, three paired-component ratios, three kernel coefficients, and six frame-rotation parameters. The kernel is transformed with the frame, preserving Gauss law exactly. Uniform scale is eliminated; the full angular spectrum is computed directly from the displayed $L$.

Two focused starts gave:

| Start | Final ratio | Angular spectrum divided by its second value | In-plane kernel coefficient size |
| --- | ---: | --- | ---: |
| Moderate in-plane motion | $1.1080503471$ | Approximately $(1,1,1,1)$ | Less than $2.1\times10^{-9}$ |
| Larger in-plane motion with rotated frame | $1.1018116314$ | Approximately $(1,1,1,.83046)$ | Less than $2.1\times10^{-8}$ |

Gauss residuals are below $5\times10^{-23}$. The in-plane coefficients contracted toward zero, but the final angular eigenvalues are degenerate and finite-difference gradient norms are not small. These endpoints are retained finite results, not asserted local minima or an exclusion of the whole family.

The complete [JSONL result](inplane-moment-result.jsonl) retains every start, final point, best evaluated point, optimizer flag, and the exact coordinate/momentum arrays. Reproduce it with:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python research/bfss-higher-rank-excited-states/work/inplane_moment_probe.py --maxiter 800 > research/bfss-higher-rank-excited-states/work/inplane-moment-result.jsonl
```

## Consequence

The paired search is now closed analytically, rather than merely disfavored by numerical evidence. The exact quartic identity extends to up to eight orthogonal coordinate colors, but the three-radius kinetic reduction has only been proved for the paired ansatz. The explicit $K\in\ker\beta$ construction identifies the freedom that a general reduction must address.

No further broad scans were run after the four-color theorem. The subsequent [unpaired relative-equilibrium construction](unpaired-relative-equilibrium.md) gives exact stationary solutions with four positive angular values and nonzero in-plane momentum. Their ratio is still at least $2^{5/3}/3$ above breakup, but they demonstrate that stationarity alone does not force the paired ansatz. The remaining classical target is a reduction that additionally uses the global minimizing property, an angular kinetic bound that controls the in-plane commutator kernel, or a concrete unpaired configuration violating the proposed global breakup bound. A successful classical binding candidate would still need an exact-type quantum trial construction. No new normalizable BFSS state is established by this batch.
