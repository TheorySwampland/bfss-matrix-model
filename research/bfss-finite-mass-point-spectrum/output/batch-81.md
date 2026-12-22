# Eighty-first research batch

The instantaneous scalar heat comparison has a genuine negative well on a bounded native annulus, even with every balance penalty allowed by the current source estimate. This identifies a structural loss in that comparison. The actual temporal entropy estimate now holds at every fixed positive native time, and a two-temperature cover transfers the complete source without a spatial ball-cover cost. Its present entropy constant is too small to overcome the demonstrated scalar well. The original increasing-rank finite-mass point-spectrum question remains unresolved.

No exact positive eigenvalue sequence with $2NE$ tending to a positive finite limit, and no uniform exclusion of such a sequence, is proved. All new mathematical conclusions await independent review. The exact [entry](../ENTRY.md) was reread in full, including after restoration. This batch continues [batch 80](batch-80.md). The forum remained closed, with no partner unit or other-unit research input.

## Negative well in the scalar balance reference

The root's [scalar-well theorem](../work/core-scalar-balance-well.md) uses the actual doubled native normalization $d=N^2-1$, $h=d^{-1}$ and the complete Fock space. With $B=\Phi+2U$, define

$$
\begin{aligned}
F_{\beta,\kappa}(y)
&=\log\operatorname{tr}_{\mathcal F}
e^{-\beta(2\Phi(y)+\kappa B(y)^2)},\\
L_{\beta,\kappa,D}
&=-h^2\Delta_D+2U-\beta^{-1}F_{\beta,\kappa}.
\end{aligned}
$$

This is the scalar upper comparison for the genuine joint matrix heat. On the original row-operator color cap, every positive one-particle frequency obeys $\lambda_j\le\Lambda$, and the actual occupation weights are $w_j=\lambda_j/d$. Whenever the ground magnitude $G=-\min\sigma\Phi$ satisfies $G\ge2U$, a greedy finite subset of these nonnegative weights reaches $G-2U$ to within one weight. An actual Fock level therefore has

$$
0\le B\le\Lambda/d,
\qquad
2U-\beta^{-1}F_{\beta,\kappa}
\le-2U+\frac{2\Lambda}{d}
+\frac{\kappa\Lambda^2}{d^2}
\quad(\beta>0).
$$

No smooth choice of this fermion level is made. Its presence in the pointwise trace alone is enough for the scalar estimate. The cost of transporting such choices in position and time is precisely information lost by scalarization.

The [exact Gaussian moment calculation](../work/core-gaussian-dirac-moment.md), with its [integer certificate](../work/core-gaussian-dirac-moment.py), supplies a quantitative negative-offset region. For nine independent GUE matrices of covariance $v/N$ and their actual Clifford-adjoint sum $\mathcal B$, the normalized even moments are

$$
\frac{\mathbb E\operatorname{Tr}\mathcal B^{2p}}{16d}
=18v,\quad522v^2,\quad18198v^3,\quad
\left(707148+\frac{17064}{N^2}\right)v^4,
\qquad p=1,2,3,4.
$$

A global polynomial minorant of the absolute value gives

$$
\frac{\mathbb E\operatorname{Tr}|\mathcal B|}{16d\sqrt v}
\ge c_*:=\frac{174589593}{48228544}
>\frac{2777}{768}.
$$

At coordinate variance $v/d$ with $v=1/3$, the scalar Gaussian has $\mathbb E|y|^2=3$, $\mathbb EU=4$, native kinetic energy $27/4$, and $\mathbb EG>25/3$. Gaussian concentration and an elementary matrix net give a gauge- and Spin(9)-invariant bounded domain

$$
D_N=\left\{
\big||y|^2-3\big|<\epsilon,\quad
|U-4|<\epsilon,\quad
G-2U>\tfrac18,\quad
\left\|\sum_i y_i^2\right\|_{\rm op}^{1/2}<\frac{2M}{\sqrt N}
\right\}
$$

and normalized $u_N\in H_0^1(D_N)$ with vanishing cutoff cost. The actual scalar Rayleigh estimate is

$$
\boxed{
\langle u_N,L_{\beta,\kappa,D_N}u_N\rangle
\le-\frac54+o(1)+\frac{2\Lambda}{d}
+\frac{\kappa\Lambda^2}{d^2}.}
$$

Consequently, uniformly over positive times and for every $\kappa_N=o(d^2)$,

$$
\boxed{
Z_{\rm scalar}(\beta_N)
\ge\exp\left[\beta_N\left(\frac54-o(1)\right)\right].}
$$

This includes the entire source-compatible regime $\kappa_N=o(d)$. A finite scalar partition with vanishing IMS cost, different branch temperatures and penalties still leaves at least one negative scalar branch. Thus a temperature cover alone cannot repair this scalar heat bound. The separate radius-two unpenalized Gaussian estimate is also strictly negative, by the exact amount $2408449/108514224$; it is a different trial from the quartic-near-four well above.

These are genuine lower bounds for the scalar comparison heat. They are not negative energies or lower heat bounds for the physical supersymmetric operator, and no actual physical-source capture in $D_N$ is asserted.

## Temporal entropy at every fixed positive time

The [polar-flow calculation](../work/core-thermal-polar-flow.md) keeps the exact Gaussian path memory. If $R'=RG$, $S=R^*R$ and $H=\log S/(2\theta)$, the exact evolution is a double-operator-integral flow

$$
\theta H'=\mathcal K_{\theta,H}(G-H),
\qquad
k_{ij}=\theta(h_i-h_j)\coth\!\big(\theta(h_i-h_j)\big).
$$

Its thermal covariance speed has a polynomial bound, without an exponential polar condition-number loss. A separate cross-basis formula retains the entropy debit from hard bands rotating in opposite directions. The complete Clifford-adjoint family has a quantitative nonscalar gap, yielding noise and drift bounds for the actual BFSS covariance process, including every soft mode.

The [entropy anti-concentration theorem](../work/core-thermal-entropy-anti-concentration.md) works with the unconditioned Brownian bridge stopped on the original capped annulus. The current covariance is a diffusion, whereas its memory covariance has controlled finite variation. A tent-function martingale argument makes abnormally small integrated entropy exponentially unlikely. Bounding the bad paths absolutely, rather than assuming typicality under a weighted or killed measure, proves

$$
\boxed{
Z_{\rm full}(td)
\le e^{-d\epsilon_*(t)}Z_{\rm scalar}(td)+e^{-d},
\qquad t>0,\quad \epsilon_*(t)>0.}
$$

The constants depend on the fixed domain parameters but not on rank. Their stated sufficient choice has $\epsilon_*(t)\asymp t^4$ at small time and $\epsilon_*(t)\asymp t^{-4}$ at large time. This closes the earlier restriction to short fixed time.

It does not close the total heat exponent. On the new scalar-well domain, the explicitly chosen threshold satisfies

$$
\epsilon_*(t)\le\frac{q(t)}{64}
\le\frac{t r_0^2}{2592M_0^4}
\le\frac{t}{2592r_0^2},
$$

which is strictly below the scalar well's $5t/4$ growth. Thus this particular sufficient entropy certificate cannot yield a negative complete rate there at any fixed time. It gives no upper bound on the true entropy or on the additional polar cancellation; both remain useful information to pursue.

## Actual two-temperature source cover

The [temperature-cover theorem](../work/core-balance-temperature-cover.md) retains all finite-Fock modes. On a capped annulus the thermal balance mean $m_\tau=2U-G_\tau$ satisfies $-m_\tau'=2v_\tau$, where $v_\tau$ is the normalized occupation variance and has a uniform positive lower bound on a fixed temperature interval. Two fixed temperatures therefore separate their matching levels by a rank-independent amount. A smooth two-row scalar partition assigns each point to a branch whose thermal balance mean stays away from zero.

On each branch the exact finite-Fock penalty factor is exponentially small in $d$. By contrast, in the matching regime $|m_\tau|\le A/\sqrt d$ and $\kappa=o(d)$, a quantitative normal approximation gives

$$
q_\kappa=
\frac{\exp\!\left[-\tau\kappa d m_\tau^2/(1+2\tau\kappa v_\tau)\right]}
{\sqrt{1+2\tau\kappa v_\tau}}
\left[1+O\!\left(\sqrt{\frac{1+\kappa}{d}}\right)\right].
$$

A single matching penalty thus yields only a logarithmic-in-penalty entropy gain. This approximation uses the explicit convex-set normal bound in [Raič, Theorem 1.1](https://arxiv.org/pdf/1802.06475v3); that external result is not needed for the two-temperature cover itself.

The [actual source construction](../work/core-balance-temperature-source.md) inserts this partition before heat evolution. Its exact IMS cost is $O(h^2)$, with no derivative of the penalty. Different branch times are handled by one direct-sum Jensen estimate, preserving squared source Gram $e^{-o(d)}$ whenever the original energy is $o(1)$, the balance square is $O(d^{-1})$ and the largest penalty is $o(d)$. The construction retains full off-diagonal covariance and arbitrary spectator environments without tracing an infinite environment. Relative depletion must still be smaller than the retained Gram.

This closes the stated thermal branch cover and its source-transfer interface. The geometric region outside the capped annulus still requires capture or fallback. The genuine joint matrix heat is the remaining analytic target; the negative-well theorem shows why exponential pointwise penalty probability does not suffice after scalarization.

## Conditional nonlinear component heat

The [spatial-component theorem](../work/core-spatial-component-heat-transfer.md) first uses uncertainty in eight matrix components to capture a fixed source fraction by a single collective-radius cutoff. Its complete native form cost is $O(h^2)=o(m)$ at the physical mass scale $m=hN^{-4/3}$. The original color cap is preserved.

Writing the removed component as $y$ and the remaining eight as $\xi$, the complete fermion free energy is even in $y$. Its Hessian controls the change by $8t^2d|y|^2$. The quartic interaction is exactly quadratic in that component,

$$
2U(y,\xi)=2U_8(\xi)+\langle y,B_\xi y\rangle,
\qquad \operatorname{Tr}B_\xi=2d|\xi|^2.
$$

The conditional $y$-bridge therefore integrates by an exact determinant formula, including the full nonlinear eight-component path. At sufficiently short fixed time, its determinant gain has order $t^2d|\xi|^2$. The actual endpoint fiber, original killing, complete Fock free energy, endpoint thermal cost and every auxiliary factor remain explicit. No spatial-window overlap penalty is introduced. The remaining eight-matrix heat and endpoint costs still prevent a complete negative rate.

## Rank dependence of the commuting squeeze

The [exact squeeze Gram](../work/commuting-forest-squeeze-gram.md) evaluates every true commuting pair and assembles the forest without a tree-count loss. The direct correction has norm $3\sqrt{N(N-1)}$; a sequential estimate has the same linear-rank scale when its maps are genuine coisometries. That latter hypothesis is not silently applied to gated adaptive forests.

Actual kernel-orthogonal form packets imply the necessary global envelope bound

$$
C_N\ge2\sqrt2\cot\frac{\pi}{2N}
\sim\frac{4\sqrt2}{\pi}N.
$$

They can be chosen to have exact mean energy $1/N$ and curvature of order at least $\sqrt N$. These are actual physical form vectors, not spectral-window vectors or eigenstates. The direct absolute source-current estimate needs a complete source $o(q/N)$ to yield $o(q)$; at $q\asymp N^{-1/2}$ this is $o(N^{-3/2})$. It is a sufficient budget for that estimate, not a necessary obstruction to every cancellation-based argument.

The [normal-width calculation](../work/commuting-normal-width-rank-scale.md) gives the exact total Gaussian width and shows that the original fixed Hilbert–Schmidt gate captures at most $\exp[-(4/3+o(1))N^2\log N]$ at the natural radius. This limitation is explicitly reconciled with the already available relative gate and absolute-width band; it does not impose a universal physical radius.

The [regular-forest transport bound](../work/regular-forest-squeeze-transport.md) supplies polynomial rank coefficients for normalized vacuum–squeeze transport, intrinsic derivatives and quadratic frame assembly. Directional gaps, original tails, center derivatives and the common-band condition remain. Its conservative bounds do not close the natural-scale mass window. A fixed fraction of total radius cannot be assumed to separate every pair as rank grows.

## Actual Ward-source canonical transfer

The [filtered-source theorem](../work/point-ward-source-canonical-transfer.md) applies to the actual angular Ward source at fixed rank. For a primitive point sequence with charge scale $q_j\downarrow0$, response size $\ell_j\to\infty$ and $q_j\ell_j\to\infty$, choose relative filter width $\delta_j=\sqrt{q_j}$ and normalize the filtered source by $\sqrt{\ell_j}$. A complete weighted spectral-filter bound gives

$$
\|\rho^{-1}Y_j\|=o(q_j),
\qquad
\left(\operatorname{av}_\alpha
\|(Q_\alpha-q_j\mathsf R_\alpha)Y_j\|^2\right)^{1/2}
=O(q_j^{3/2}).
$$

The entire physical energy atom is absent from this source. The original forest now transfers its retained norm to the canonical simultaneous resonance in the ordered limit $j\to\infty$ followed by the root radius tending to infinity. Every connection is retained. This does not supply a positive lower bound on that source norm, a rank-uniform transfer, or identification with the critical connection row of the original eigenvector.

The companion [angular transport identity](../work/point-angular-source-transport.md) distinguishes the physical, canonical and covariantly corrected angular operators. It gives an exact physical-to-canonical formula without differentiating the fast-coordinate defect. Scalar-copy Euler and geometric-connection terms cancel exactly, while the actual fast-normal Euler, diagonal, coordinate and copied-discard terms remain. The complete connection coefficient is not replaced by the smaller coordinate-defect bound.

## All-order evanescent binary section

The [binary continuation theorem](../work/binary-evanescent-formal-completion.md) extends the previous common-charge first jet to every finite order. With $\varepsilon=R^{-3/2}$ and $S(R)=(4/3)2^{1/4}R^{3/2}$, the actual sixteen-charge recursion has a one-dimensional obstruction. At stage $n\ge2$, the free vacuum coefficient from the preceding stage changes that obstruction by a nonzero multiple of $n-1$. It can therefore be removed at every order without logarithms. The formal line is unique after fixing its leading phase and normalization.

A constructive Schwartz-valued Borel sum followed by the honest fast gate gives an actual gauge-compatible, Weyl-even, Spin(9)-invariant exterior section satisfying

$$
\|Q_\alpha\Phi_\infty(R,e)\|_{\rm fast}
\le C_M e^{-S(R)}R^{-M}
\quad\text{for every fixed }M\text{ and all sixteen }\alpha.
$$

This is a residual flat to all algebraic orders, not an exact exterior solution. Its inner cutoff is decisive: for radial cutoffs supported beyond $R_0$, the infimum of the normalized quadratic energy obeys

$$
\inf\frac{q[\chi\Phi_\infty]}{\|\chi\Phi_\infty\|^2}
\sim2\sqrt2\,R_0.
$$

Hence this decaying formal branch does not make a low-energy quasimode. The inspected primary [Fröhlich–Graf–Hasler–Hoppe–Yau paper, Section 3](https://arxiv.org/pdf/hep-th/9904182v2), studies a formal power-law ansatz and is used only for that historical scope; it is not a premise excluding this exponential branch. Exact exterior existence, global boundary matching and amplitude injectivity remain open.

## Direction and provenance

The core route should now preserve the full joint fermion evolution: either obtain a stronger actual entropy or polar cancellation rate, estimate the non-Gaussian penalized matrix heat directly, or prove that the actual source avoids the demonstrated scalar well. Reoptimizing a scalar instantaneous trace on that well cannot close the task. The conditional component integral offers a separate way to retain nonlinear geometry, with its remaining heat and endpoint costs explicit.

The rank route needs the actual source and paired connection with its linear-rank budget and broad gates. Fixed-rank gaps and low mean-energy packets do not settle the increasing-rank point spectrum. The Ward route has closed fixed-rank transport of its actual filtered source but still needs nonvanishing resonant capture and rank control. The binary route has exhausted finite-order compatibility as an obstruction to the evanescent branch; an exact boundary argument is needed.

Six continuing route leads, the root, a Gaussian-moment helper and focused descendants produced thirteen derivation notes and one exact arithmetic script. Root read every new note and the script for synthesis. The moment certificate was executed by its author using exact arithmetic; it was not rerun after no changes. The normal approximation uses the primary theorem cited above; the other new arguments use explicit calculations and accepted own-unit inputs at their stated scopes. No broad independent audit or unchanged certificate rerun was commissioned. No AGENTS file was changed, AGENTS2.md was not read, and parallel worktree changes and commits were preserved. Owner's quota-based stopping instruction remains in force; the weekly quota is well above that boundary and the original goal remains active.

## Documentation check

Scoped structural checks passed for fourteen complete new Markdown files, one Python script and additions to thirteen existing Markdown files: 135 local links to 42 targets, fourteen explicit heading anchors, 341 display pairs and 325 unique ordered equation tags. Raw control bytes were checked before normalizing only new prose. Delimiters, nested environments, braces, table structure, fences, command escapes, terminal backslashes, final newlines, Python syntax and whitespace passed. The exact moment certificate had already passed its author's arithmetic run and was not rerun unchanged. These are document-integrity checks, not independent mathematical certification. Every route lead and descendant had completed, including publication edits. The original goal remains active.

## Publication

Research commit [22bf0b5](https://github.com/TheorySwampland/bfss-matrix-model/commit/22bf0b55bdce5ba53710f875216f6b3bf92b146b) contains exactly twenty-eight designated unit files and was pushed to origin/main. The staged and committed manifests and scoped whitespace checks passed. Other tasks' commits and parallel worktree changes were preserved. Every route lead and descendant had completed, including publication edits. No forum publication occurred. The original existence question remains unresolved and the goal remains active.
