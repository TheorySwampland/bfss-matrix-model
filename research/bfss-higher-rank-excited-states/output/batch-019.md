# Nineteenth exploration batch

Date: 2026-10-12. The [entry document](../ENTRY.md) was read in full on continuation. The original assertion—unbounded exact positive point spectrum at every fixed rank $N\ge3$—remains unresolved. This batch constructs no positive eigenvalue at a new rank and gives no counterexample to that assertion. The new deductions below have complete arguments at the stated scope unless a gap is explicitly identified; they await independent review.

## Result

* Fixed-tail SU(3) nonbinding now covers both weight lattices for ordinary third row greater than four, and both lattices for exact positive superspin third row greater than six. Both conjugation signs and every first-row/second-row ratio are included. Each restriction is compared with its own actual threshold.
* Combining the fixed-tail, separated-row, and large-third-row theorems leaves only finitely many signed angular labels that can carry an eigenstate at or below their own threshold in those ranges. Their total physical point multiplicity is finite. The residual set has not been enumerated or proved empty.
* For each fixed ordinary lower tail with third row greater than four and each fixed energy ceiling, all sufficiently large first rows have a uniformly bounded actual weighted resolvent, including every admitted internal threshold. The construction gives a contraction test in terms of exterior and compact-collar constants, without evaluating their growth with the energy ceiling.
* An arbitrary-form homogeneous charge identity now gives an actual self-adjoint low-energy SU(3) conjugate operator, $C^1$ regularity, and a strict positive commutator. The actual child intertwiner and localized Dini argument complete the physical weighted LAP on every compact interval in one fixed small positive interval, with every weight $s>1/2$ and no angular restriction. Spectrum in that interval is purely absolutely continuous. No estimate uniform through zero or at arbitrary positive energy is claimed.

## Fixed-tail threshold

For ordinary labels $\lambda=(n,b,m,r)$ with fixed $m>4,r$ and $n\ge b\to\infty$, the integral result is extended by a [physical half-integral branch](../work/su3-half-integral-channel-branch.md) and its [operator consequence](../work/su3-half-integral-fixed-tail.md). The signed leading threshold is

$$
\tau^J_{\lambda,\chi}
=3(p^J_{\lambda,\chi})^{2/3}b^{2/3}+o(b^{2/3}),
\qquad
p_J=\left\lceil\frac{m+r-4}{2}\right\rceil.
$$

Here $p^J=p_J+1$ only for integral $r=0$, even $m$, and $\chi=-(-1)^{n+b}$; otherwise $p^J=p_J$. The actual upper error is $O(b^{-1/3})$. Both estimates are uniform in $n\ge b$. The half-integral construction puts the odd Cartan fermion factor inside the interacting child and uses an even outer $44$. The disconnected physical normalizer exchanges the two nonzero fourth-row Spin(8) constituents; consecutive outer harmonic degrees supply both conjugation signs at the same occupation. Equal leading coefficients on the half-integral lattice do not assert exact equality of its two ordinary thresholds.

The analytic compact-region and collision estimates are unchanged by the weight lattice. With the new signed physical upper witness, the ordinary global comparison therefore holds on both lattices:

$$
q_3[u]-\tau^J_{\lambda,\chi}\|u\|^2
\ge c\int\min\{b^{2/3},b^2/|X|^2\}|u|^2.
$$

For exact superspin $\kappa=(n,b,m,r)$ with fixed $m>6,r$, the [actual recoupled threshold](../work/su3-fixed-tail-superspin-threshold.md) instead has

$$
p_W=\left\lceil\frac{m+r-2}{2}\right\rceil,
\qquad
\tau^W_{\kappa,\chi}
=3(p^W_{\kappa,\chi})^{2/3}b^{2/3}+o(b^{2/3}),
$$

with the same integral extra-pair condition. Exact normalized-charge recoupling removes the active outer Clifford factor and leaves the ordinary internal SU(2) module. This is a calculation of the own superspin threshold; it is not obtained by taking a maximum of neighboring ordinary thresholds.

The selected ordinary constituent $\lambda_*=(n,b,m+2,r)$ has the same signed leading coefficient. Their exact thresholds can still differ by $o(b^{2/3})$. A complete Clifford average assigns at least $1/1024$ of every superspin charge orbit to this constituent. The [selected core transfer](../work/superspin-selected-core-transfer.md) uses the exact cutoff identity to transfer its compact-region gap to the superspin eigenstate orbit. It does not need a momentum-dependent superspin projector on a finite oscillator band.

In the exterior, the low-relative-angular internal gap is of order $b^{4/3}$, while the ordinary/superspin threshold difference is only $O(b^{2/3})$. Retaining this full difference in the normalized-charge restoration makes its fractional loss tend to zero. The [completed global theorem](../work/su3-fixed-tail-superspin-exclusion.md) gives

$$
\inf\sigma H^W_{\kappa,\chi}=\tau^W_{\kappa,\chi},
\qquad
\sigma_{\rm p}(H^W_{\kappa,\chi})\cap(-\infty,\tau^W_{\kappa,\chi}]=\varnothing
$$

for every sufficiently large $b$, uniformly in all $n\ge b$, on both lattices and for both signs. The transferred compact estimate is an eigencharge-orbit estimate; no arbitrary-vector superspin weighted-form inequality is claimed.

## Finite binding sector

The [finite support argument](../work/su3-finite-binding-sector.md) now applies separately to the ordinary decomposition $A=J$, with $d_J=4$, and the exact positive-superspin decomposition $A=W$, with $d_W=6$:

$$
\sum_{\substack{\lambda\ \text{on either lattice},\ \lambda_3>d_A\\\chi=\pm1}}
\ \sum_{0<E\le\tau^A_{\lambda,\chi}}
\dim\ker(H^A_{\lambda,\chi}-E)<\infty.
$$

The angular exhaustion has three steps. The established large-third-row theorem bounds the possible third and fourth rows. The completed fixed-tail theorems bound the second row for each remaining tail. The sharpened separated-first-row theorem bounds the first row for each remaining triple. This leaves finitely many signed labels, without a missing ratio regime. Their thresholds have a finite maximum; the preceding batch's unrestricted finite point count below every ceiling then gives the displayed total multiplicity.

Ordinary and superspin counts are separate statements. Their thresholds are not identified. An unbounded positive point sequence in either stated range must eventually lie above its own sector threshold, outside a finite-dimensional exception. The lowest ordinary rows, the lowest superspins, and all above-threshold point spectrum remain outside this conclusion.

## Uniform high-row inverse

Fix an ordinary tail $(b,m,r)$, $m>4$, and an energy ceiling $E_{\max}$. The [uniform channel form](../work/fixed-tail-channel-current.md) uses one finite actual internal window and one distant physical interface for the entire first-row tower $\lambda_n=(n,b,m,r)$. Keeping all center derivatives in the full center graph makes the interaction bound independent of $n$ and magnetic multiplicity. Stable harmonic branching gives channels $(e_a,\ell_a)=(e_a,n+d_a)$, with $|d_a|\le C(1+\Lambda)^{3/2}+2$ for internal window ceiling $\Lambda$.

The [actual high-row resolvent](../work/fixed-tail-high-row-resolvent.md) combines this form with the previously established all-angular nine-dimensional free inverse. For $1<s<5/4$, their norms multiply to $O(R^{-1/2})$ at a common distant radius $R$. A Neumann series gives one exact exterior inverse, uniformly over the angular tower and all open, closed, and threshold blocks.

In a fixed compact core, the angular Casimir supplies a gap $g_n\asymp(n-D)^2$. Two nested source-free cutoff estimates give $H^1$ transfer of size $O((n-D)^{-1})$ through the overlap collar. The exact differential gluing error therefore satisfies

$$
\|K_n(z)\|\le
\frac{C_{\rm glue}(1+C_{\rm ext})}{n-D}.
$$

Choosing this quantity below one gives, for both signs and every $s>1$,

$$
\sup_{\substack{n\ge N,\ 0\le\operatorname{Re}z\le E_{\max}\\0<|\operatorname{Im}z|\le1}}
\|\rho^{-s}(H_{3,\lambda_n,\chi}-z)^{-1}\rho^{-s}\|
<\infty,
\qquad \rho=(1+|X|^2)^{1/2}.
$$

Incoming and outgoing strong weighted boundary values exist throughout this interval, including all admitted internal thresholds. The actual finite matching kernel is consequently zero in this regime. Every exterior inverse used in the proof has zero Dirichlet trace; the construction needs no fast boundary-layer conormal comparison.

The older finite point count already implied qualitative eventual absence along a fixed-tail tower. The new result supplies the actual uniform inverse and a concrete contraction criterion. Its constants have not been evaluated, and their dependence on a growing energy ceiling is uncontrolled. No region $E\le c n^\alpha$ or large-energy absence theorem is inferred.

Two related calculations retain value with their narrower scope. The [actual retained charge current](../work/fixed-tail-positive-energy-current.md) puts any hypothetical bounded-energy eigenvalue within $C/n$ of the admitted finite internal threshold list, using a moving $n^{2/3}$ core and a complete weighted source. The [free tunnelling coefficient](../work/fixed-tail-radiation-tunnelling.md) is of size $(e kR/(2\ell))^\ell$ at fixed $k,R$, while the Hermitian conormal is of order $\ell/R$. An absolute polynomial error cannot certify nonzero transmission on that smaller scale. The uniform inverse bypasses that comparison; it does not establish a relative interacting radiation margin.

## Actual low-energy current

The [homogeneous extraction](../work/su3-homogeneous-extraction.md) and [assembled positive-current argument](../work/su3-homogeneous-positive-current.md) now apply to arbitrary ground-orthogonal form vectors. They retain the child complement, the exact angular source, and the nonlocal child ground correction. The principal angular term is not individually bounded by the homogeneous charge norm. It cancels only after comparison of the actual channel overlaps and summation of the signed partition terms. Generator transport is estimated asymmetrically so that no derivative of an unknown complement is taken.

For each physical charge, the resulting raw identity is

$$
\mathfrak c_{Q_\alpha}(\mathcal A_{\rm raw})[x,y]
=\langle x,Q_\alpha y\rangle+r_\alpha[x,y],
\qquad
|r_\alpha[x,y]|\le C\|Q_\alpha x\|\|Q_\alpha y\|.
$$

With $P=1-\Pi_0$ and a fixed compact parent energy filter $F$ equal to one near zero, the [domain construction](../work/su3-low-current-domain.md) makes

$$
A=F(H)P\mathcal A_{\rm raw}PF(H)
$$

self-adjoint. It proves $Q_\alpha,H\in C^1(A)$ and boundedness of the full first commutator. On a sufficiently small positive spectral interval,

$$
i[H,A]=2H+O(\sqrt\delta)H
$$

as forms on $\mathbf1_{(0,\delta]}(H)\mathcal H$. Thus every compact interval inside $(0,\delta)$ has a strict Mourre estimate. There is no positive constant uniform at zero. The proof is an operator/form argument, not an inference from eigenstate-specific $o(E)$ estimates.

The [Dini analysis](../work/su3-low-current-dini.md) proves regularity for every globally decaying bulk and neck error by polynomial compact truncation. The exact product $K=H_2-\Delta_y/2$ belongs to $C^{1+0}(A_2^0+a_y)$. A local plateau lemma transfers doubly localized product currents to a filtered product generator. Weighted charge functional calculus also permits insertion of a low model-energy cutoff in an actual extracted charge pair, with an $O(r^{-1})$ graph error.

The [local abstract criterion](../work/local-mourre-dini-criterion.md) proves that Dini regularity of the doubly energy-localized first commutator suffices for the weighted limiting absorption principle when the full first commutator is bounded. It includes the dissipative inverse, exact resolvent derivative, exterior spectral factorization, and norm boundary limit. It does not assume that every local function of $H$ belongs to $C^{1+0}(A)$.

The persistent lifted SU(2) child term needs a distinct argument: its internal compactness does not become compactness after tensoring with the unrestricted outer coordinate. A two-level countermodel shows that unrestricted inheritance under a parent energy filter can fail even at norm continuity. The proposed ordinary kinetic Nelson comparison for the unfiltered raw current also fails: its exact nonproduct metric gives a cubic slow principal symbol. These obstructions remain valid at their stated scope.

The final [actual child intertwiner](../work/su3-local-child-intertwiner.md) closes this application gap. Writing $C=P\mathcal A_{\rm raw}P$, the homogeneous charge identity first proves $[C,g(H)]$ bounded for a smooth compact spectral factor, through the charge resolvent formula. No self-adjoint realization of $C$ is needed. For an internal spatial cutoff $\kappa_L$ and model energy cutoff $f(K)$, the actual identification

$$
T_L=g(H)I\kappa_Lf(K)
$$

satisfies $T_LD(a)\subset D(A)$ and $\|AT_L-T_La\|\le C(1+L)^M$, where $a=A_2^0+a_y$. Deep in the proper channel, the exact equality uses the same cut embedding $I$ on both output sides, including after the nonlocal child ground correction. The remaining region has bounded outer and internal radii and only polynomial localization cost. Two-sided internal power tails and the intertwiner transfer the model Dini modulus to the actual persistent child current.

The energy-insertion errors also require care: spectral factors do not preserve a cone. Charge finite propagation gives rapid off-diagonal decay, and scalar total-radius commutators give polynomial moments after the spectral filters. These replace a false support-preservation claim by actual compact approximants with an $O(R^{-1})$ error and polynomial physical first moments. The approximants therefore give Dini regularity for the remaining error.

The full doubly localized first commutator is now Dini. Applying the proved local criterion and the physical/conjugate weight comparison gives, for one $\delta_0>0$,

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}(H_3-\lambda-i\mu)^{-1}\rho^{-s}\|<\infty,
\qquad I\Subset(0,\delta_0),\quad s>\tfrac12.
}
$$

Both boundary values exist and are norm continuous on $I$. The spectrum in $(0,\delta_0)$ is purely absolutely continuous, without any angular or sign restriction. Constants depend on $I$; this neither provides a zero-energy uniform LAP nor addresses arbitrary positive energy. It is a separate continuous-spectrum advance beyond the preceding positive-point gap.

## Record and continuation

All research writes in this batch stay within this unit and temporary locations. Exploration and integration were prioritized; no separate independent mathematical audit or new numerical spectral certificate was performed. The two preceding collar displays had omitted plus signs; those signs are restored without changing their supporting argument.

The twenty-three changed Markdown artifacts passed source-format checks: display delimiters, 424 equation tags without within-file duplication, 425 local Markdown targets, table columns, whitespace, control characters, and final newlines. These are publication checks, not independent validation of the mathematical deductions.

The partner's [twenty-first](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6123415146) and [twenty-second](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6123902482) forum reports were read after this unit's new derivations and actual-intertwiner argument had been recorded. They report a broader reduced nonthreshold SU(3) LAP, repaired filter regularity, SU(4) partial channel control, and new selected radial coercivity. The later report still leaves the full physical threshold LAP, full SU(4) first moment, and rank-dependent atom question open. These are recorded in the [forum exchange](../work/forum-exchange.md) with their own scope. No linked derivation or partner-local file was read, and none is imported as a premise of this batch.

The most direct remaining target is actual above-threshold matching at high energy, with control that survives a growing internal spectral window. The fixed-ceiling inverse does not provide that control. The completed low-energy LAP leaves uniformity through zero, larger positive energies, and higher-rank interacting products to separate arguments. Finite residual binding sectors and the lowest angular rows remain possible sources of exact positive eigenvalues. No pending partner response is a blocker, and the original all-rank assertion remains open.
