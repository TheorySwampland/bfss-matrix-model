# Seventy-seventh research batch

The relative $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ Hamiltonians now have a derived positive gap below their positive point spectra. The gaps are qualitative, fixed-rank results and remain pending independent review. They do not exclude all positive eigenvalues or decide the original increasing-rank finite-mass question. Physics Atlas #70 remains unresolved.

The key improvement is an estimate for the complete physical refinement current, including its normal, removed-band and scalar-patch terms. At rank two it gives curvature compression $O(E^{3/4})$ on the entire low spectral window. The actual rank-three point equation transfers that strict charge-scale rate to its proper children. Other routes supply reduced child inverses, quantitative packet width, conditional entropy and universal determinant endpoint information.

The exact [entry](../ENTRY.md) was reread in full, including after restoration. Work crossed into 2026-10-23 in the configured timezone. The forum remained closed and no partner unit was used. This is a substantive continuation of the original goal, with no change to its operator, domain, symmetry or spectral requirements.

## Physical threshold rate

The [physical form envelope](../work/physical-charge-form-envelope.md) proves, at each fixed rank,

$$
|M_{n,\alpha}[u,u]|
\le C_n\bigl(q_n[u]+\sqrt{q_n[u]}\,\|u\|\bigr).
$$

It includes the full zero kernel and extends to mixed forms and spectators. This is a bound on the signed weak curvature form. It does not assert the analogous absolute-multiplier bound, nor the false all-form little-oh estimate ruled out in the preceding batch.

Its new weighted allocation keeps the original analysis map fixed. A nonsquare dyadic partition and exact exterior-plateau equality permit the accepted floor estimate to be applied shell by shell. Finite output overlap and closure give

$$
\|(T_RF_R-F_RQ_n)u\|_{\rm rms}
\le \kappa_{n,R}\sqrt{q_n[u]}
+C_n\|(R+r)^{-1}u\|,
\qquad \kappa_{n,R}\longrightarrow0.
$$

No radial multiplier is commuted through the extraction. The original common band, density, gates and complete connection remain present.

The [normal-current theorem](../work/normal-curvature-threshold-error.md) removes the remaining leading inverse-radius loss in the physical current error. On the original hard fast tube, the quadratic normal term satisfies a fourth-power estimate paid by the oscillator form and an inverse-radius term. This removes the previous additive unit-norm cost from the normal kinetic-plus-potential budget. Weighted assembly of every error gives

$$
|\mathcal E_{n,R,\alpha}[u,u]|
\le C_{n,R}\bigl(q_n[u]+q_n[u]^{3/4}\|u\|^{1/2}\bigr),
\qquad u\perp\ker H_n.
$$

Consequently its compression to $P_{(0,E]}(H_n)$ is $O(E^{3/4})$. The proof includes normal and removed-band slow curvature, both fast polynomial terms, finite-rank feedback, the original fast tail, Euler-column contributions and both scalar patches. It uses the existing weighted Hardy bounds and the actual discard factorization.

Rank two has no interacting proper child. The bounded squeeze current is already $O(E^{5/6})$, the physical core is smaller than the charge scale, and the full ground cross block is $O(E^{3/2})$. Therefore

$$
\boxed{
\|P_{[0,E]}(H_2)M_{2,\alpha}P_{[0,E]}(H_2)\|
\le C_2E^{3/4}.
}
$$

The continuous spectrum and whole zero kernel are included. The exact point-state Ward value is $\sqrt E/3$, so sufficiently small positive rank-two point energies are impossible.

## Rank-three point gap and source transfer

The root's [source-compatible transfer](../work/source-compatible-curvature-transfer.md) makes precise how a canonical residual controls curvature insertion. If an actual coefficient has energy parameter $q$, norm at most one and residual norm $r$, its component above a fixed multiple of $q^2$ has both norm and energy controlled by $r$. The signed form envelope then bounds the insertion error by

$$
C\left(r+\frac{r^2}{q}\right).
$$

For actual point multiplets, the preceding wavelength theorem supplies $r=o(q)$. This is stronger than a small mean-energy statement, which alone would allow a harmful fixed-energy tail. An operator version uses a separated Sylvester equation; its ordinary canonical connection can still have charge-order size on a full low window, so it does not establish an all-rank strict rate.

The [rank-three gap proof](../work/point-rank-three-gap.md) uses one fixed actual root refinement. Every exterior interacting child has rank two, so its low part contributes $O(q^{3/2})$, and the source-driven high and cross pieces contribute $o(q)$. The complete physical error is $O(q^{3/2})$, and the compact core is $o(q)$. The bounded dilation-correction current vanishes exactly on the point multiplet. The physical Ward identity would therefore require $q=o(q)$, a contradiction.

An alternate proof uses only the weighted allocation above: at fixed floor $R$, the residual is at most $\kappa_Rq+o_R(q)$. First take the point energy to zero, then send $R$ to infinity. The child insertion constant is independent of $R$, which closes the same contradiction. Thus

$$
\boxed{
\exists\delta_2,\delta_3>0:\qquad
\sigma_{\rm pp}(H_n)\cap(0,\delta_n)=\varnothing,
\quad n=2,3.
}
$$

At higher rank the same argument would work if every proper child's full curvature compression were $o(\sqrt E)$. A point gap at rank three is not that continuous-spectrum assertion. No all-rank induction or useful rank dependence is claimed.

The [resonant input reduction](../work/stopped-resonant-input-reduction.md) also narrows the remaining weighted source. At critical weight one, the input may be restricted to its simultaneous resonant polarization with an error tending to zero. A fixed smooth high-stopped-energy input contributes negligibly to both the unweighted and half-position source budgets, using accepted total-radius conjugations of a separated charge inverse. A shrinking input cutoff is not substituted for that fixed cutoff. Between different canonical products, an exact Sylvester identity retains the marked charge-transfer defect, including the normal and inherited connections. Those terms still obstruct the critical and extra-weight source estimates.

## Binary boundary and weighted inverse

The [physical child inverse](../work/binary-weighted-child-inverse.md) uses a common-domain Fredholm family $T_a=\rho Q-a[Q,\rho]$. The exterior estimate controls both it and its adjoint. The accepted weighted distributional-kernel theorem identifies the complete kernel and cokernel, and the whole-zero-kernel moments pay each projection. The resulting closed spectral inverses satisfy

$$
\|\rho^aQ^{-1}P_+g\|\le C_{n,a}\|\rho^{a+1}g\|,
\quad 0\le a<\frac32,
$$

$$
\boxed{
\|H_n^{-\nu}P_+g\|\le C_{n,\nu}\|\rho^{2\nu}g\|,
\quad 1\le\nu<\frac54.
}
$$

The second estimate has exactly the displayed spatial weight. Its fractional step uses an ordered interpolation family and never commutes a projection through a weight. For a source compact in both child and nine-dimensional center coordinates, the complete response $(H_n-\Delta_C/2)^{-1}P_+g$ has every center moment below ten, including the ninth endpoint. The near-source region is paid by the actual joint spectral inverse.

The [forced boundary theorem](../work/binary-forced-boundary-moment.md) applies this to the combined raw physical inner-collar source. The exact normal realization uses a total physical cutoff with all fast and outer commutators retained. Its effective charge forcing is an orthogonal projection of the physical cutoff source, so it has an ordinary norm bound. The sixteen equations give a forced recurrence for adjusted massive-harmonic moments and isolate two contracted inverse-energy conditions. Compact support pays these conditions directly before any Schur terms are separated.

Thus the positive-child compact boundary response cannot change the leading amplitude operator. The child-zero boundary data, full Schur bulk correction and noncompact moving collar remain. The [physical collar packets](../work/binary-collar-scale-saturation.md) show that a raw commutator can have exact order $R^{-1}$ while its child inverse costs $R^{2\nu}$. These are genuine physical low-form packets, not exact zero-mode counterexamples. Geometric coverage and the inverse theorem alone cannot supply the missing collar cancellation or prove amplitude injectivity.

## Returned source entropy and heat

The [conditional-entropy theorem](../work/core-child-conditional-entropy.md) uses almost the entire actual returned source after a small scalar inner cutoff. A common finite Fock embedding accommodates continuous analysis labels without deleting cross-label covariance. The exact Yukawa moment bound gives

$$
S(\rho)\le S(\rho_{\mathcal R})
+\mathbb E_\rho[\log D_j]
-\frac{(w-\delta)_+^2}{2v_Nw},
\qquad v_N\le C\frac{L^2}{N^2}.
$$

The remaining factor $\mathcal R$ keeps every bosonic coordinate, sibling, spectator and label correlation. At fixed positive good mass the deficit is order $N^2/L^2$. The same bound applies to an actual restored heat subcovariance at the original mass time, with its explicit source Gram loss. No energy bound is assigned after a sharp fermion projection.

The [local heat theorem](../work/core-child-local-heat-bound.md) supplies an actual matrix-kernel bound by bounded-domain Feynman–Kac, a Brownian-bridge exponential moment and Dirichlet exhaustion. Positivity permits a shorter comparison time inside a pointwise bound while the original source time remains unchanged. Every returned child, including small siblings, meets the inherited time condition. The complete two-child and center trace is finite in the stated spectator-free case, preserving the original mask until the valid scalar enlargement.

Both the entropy and heat estimates leave a positive cost of order $N^2\log L$, exceeding the known deficit at $L=N^{1/6+\eta}$. The full fallback capacity remains uncontrolled. The exact tilted-heat formula and a supersymmetric oscillator example show why a small uniform Fock-rank fraction need not give small thermal mass: the heat can already be polarized into the selected negative-Yukawa sector. This is a limitation of that comparison, not a BFSS heat lower bound.

## Actual sea transfer and packet width

The [integrated kinetic theorem](../work/core-sea-integrated-kinetic-transfer.md) replaces the number-inverse reconstruction by an exact integration-by-parts completion. The complete force column controls the square term on the whole Fock module. A fast-pair derivative field has identically zero central–central divergence block and retains a positive vacuum scalar. Generalized CAR bounds allow $O(\sqrt d)$ fast excitations with arbitrary central occupations. Under the stated spatial gap and occupation hypotheses, a positive pair-metric cost transfers to the actual kinetic energy without a derivative estimate for the annihilator residual.

An intrinsic complete-color identity supplies a sufficient pair-cost condition on general gapped configurations. Those spectral and occupation hypotheses are still unproved on the actual packet's support; the transferred cost is also below the available kinetic budget.

The [packet-width theorem](../work/core-pauli-packet-width.md) establishes an independent actual obstruction. Native spatial uncertainty in the $7d$ spectator coordinates, followed by a finite Grassmann partition over all spatial two-planes, gives on the radius-two branch

$$
\boxed{\liminf\|\mathfrak d_2\psi_N\|^2\ge\frac{49}{32}.}
$$

It excludes shrinking neighborhoods of the entire color-and-spatial Pauli orbit and forces relative one-particle RMS width at least $7/16$. The accepted angular identity strengthens the squared-distance lower bound to $(173-\sqrt{4841})/64$. No fermion restriction is used. A useful packet construction or sea transfer must therefore work on an order-one spatial region.

## Universal determinant endpoint and remainder

The [gamma-channel theorem](../work/core-gamma-channel-remainder.md) proves for every Hermitian nine-tuple, and hence every actual adjoint tuple,

$$
\boxed{\operatorname{rank}M\ge\tfrac12\operatorname{rank}A^2.}
$$

Its proof combines a general curl/divergence kernel inequality with the unbalanced gamma compression. The full determinant deficit therefore has a nonnegative large-parameter logarithmic coefficient. An exact positive resolvent expression for the balanced channel remainder yields a kernel-sensitive lower bound with its exact logarithmic growth. The finite-parameter comparison remains open.

The [two-moment theorem](../work/core-spin-channel-moment-remainder.md) gives another computable Jensen lower bound. A scalar Hermite interpolant retains logarithmic singularity and is exact on two-point spectral measures. Together with the Gram gap it gives a sufficient determinant criterion, including the singular star example for every parameter. The stronger reduction-transpose bridge is proved for rank-one positive inputs only; its mixed-input extension remains missing.

The [flat-pencil theorem](../work/core-flat-pencil-determinant-boundary.md) proves nonnegative large-parameter determinant limit for semisimple flat relative pencils with an invertible Hermitian pivot, including indefinite-metric pencils with nonreal joint eigenvalues. An exact square-zero family obeys the comparison for every parameter by the existing rank-eight theorem. These auxiliary Hermitian families are not asserted to be full BFSS adjoint families. Exploratory finite searches supply no proof of the unrestricted comparison.

## Direction and provenance

The immediate analytic target is strict charge-scale curvature compression for higher-rank continuous low-energy windows, using the actual forced equation and complete connection. The new rank-three point gap removes one fixed-rank accumulation mechanism but supplies no useful large-rank constant. The weighted resonant source, original mass-window observation and core-capacity problems remain necessary.

The binary route should exploit the exact zero equations to cancel the noncompact collar through genuinely compatible extractions. The macro route needs control of the actual bosonic/environment entropy or tilted interacting heat, including fallback. The covariant route needs a broad-region spectral occupation theorem compatible with the proved spatial width. The determinant route needs the finite-parameter bridge, and even that would still require actual source capture.

Seven route leads and the root developed fifteen new derivation notes with targeted helpers. Root read each new note for synthesis. Unchanged arguments were not broadly re-audited. New analytic statements remain pending independent review. No AGENTS file was modified, `AGENTS2.md` was not read, and no other unit's content or parallel work was changed. Owner requested continued work until weekly quota falls to about 1%, followed by completion of the current natural batch, a goal pause and a check of all subagent activity. That instruction is retained for the eventual pause; this report does not claim completion of the research goal.

## Documentation and computation check

Scoped structural checks passed for sixteen complete new Markdown files and additions to ten existing files: 161 local links to 50 targets, 428 display pairs and 401 unique ordered equation tags. Raw control bytes were checked before normalizing only new prose. Display environments and delimiters, command escapes, terminal backslashes, fences, table columns, unfinished markers, final newlines and whitespace passed. The new boundary harmonic recurrence and angular constants were checked once by exact rational arithmetic through uv; unchanged certificates were not rerun. These are document and reproduction checks, not independent mathematical certification.

## Publication

Research commit [34f9178](https://github.com/TheorySwampland/bfss-matrix-model/commit/34f91785f409e0a7274290cbf7e6dc8fa73ac4d8) contains exactly twenty-six designated unit files and was pushed to origin/main. Staged and committed manifests and scoped whitespace checks passed. Other tasks' commits and parallel worktree changes were preserved. No forum publication occurred. The original existence goal remains active under Owner's quota-based stopping instruction.
