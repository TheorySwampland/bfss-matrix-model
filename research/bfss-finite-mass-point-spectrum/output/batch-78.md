# Seventy-eighth research batch

The universal averaged BFSS determinant and oscillator-pressure comparisons are now proved internally, including all nine spatial directions and arbitrary Hermitian color tuples. The proof supplies a strict quantitative deficit for every noncommuting tuple. This closes the local pressure inequality pursued in the preceding batches. Its application to the actual local Hamiltonian is also explicit, while a leading localization cost still prevents the proposed small-ball global assembly.

Physics Atlas #70 remains unresolved. The result does not construct the required positive eigenvalue sequence or exclude the original increasing-rank mass window. The new proofs are pending independent review. The exact [entry](../ENTRY.md) was reread in full, the forum stayed closed, and no partner or other research unit was used. This batch follows the published fixed-rank point-gap results of [batch 77](batch-77.md).

## Universal determinant and pressure

The [universal fractional theorem](../work/core-universal-fractional-determinant.md) proves a stronger positive-matrix statement. For every $X\ge0$ on $\mathbb C^d\otimes\mathcal R$, define

$$
\mathscr R(X)=I_d\otimes\operatorname{Tr}_{\mathbb C^d}X-X^\tau,
\qquad M=\mathscr R(X),\qquad H=M+X.
$$

The reduction map is completely positive. For every positive Stieltjes mixture $f(s)=as+\int s/(s+t)\,d\mu(t)$ with $f(0)=0$,

$$
\boxed{\operatorname{Tr}f(M)\ge\frac{d-1}{d}\operatorname{Tr}f(H).}
$$

This includes the logarithm, square root and oscillator log-cosh function. It does not include all ordinary concave cap functions, so the earlier actual-adjoint capped-function counterexample remains valid.

The decisive new identity uses the gamma compression $Q$ and its normalized trace adjoint $T=(s/d)Q^*$, both unital and completely positive:

$$
QT=\frac{\mathscr R+\operatorname{id}}d.
$$

Inverse Jensen, paired with a positive input, gives

$$
\operatorname{Tr}X(H+t)^{-1}
\le\frac1d\operatorname{Tr}H(H+t)^{-1}.
$$

Integrating this weighted resolvent inequality and using contraction Jensen proves the fractional comparison. Every support inverse and zero mode is retained.

For $d=9$, an actual Hermitian tuple has $X=DD^*$, $M=L^*L$ and $Q(A^2)=H$, where $A=\sum_i\gamma_i\otimes D_i$. Thus

$$
\boxed{
\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge\frac{28}{9}\frac{u^2\mathcal C}{(1+uK^2)^2},
}
$$

with $\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2$ and $K=\|A\|$. The strict coefficient follows from the exact unbalanced gamma-channel variance $7\mathcal C$.

The positive cosh product and its zero-temperature limit give

$$
\mathcal P_c\le-\frac79c^4f_0(cK)\mathcal C,
\qquad
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac79\frac{\mathcal C}{K^3},
$$

where $f_0(x)=(\tanh x-x\operatorname{sech}^2x)/x^3$ and $f_0(0)=2/3$. Both are strict for noncommuting tuples. The zero tuple is treated separately. No numerical scan or representation classification is a premise.

## Actual heat interface and localization cost

The root's [actual heat interface](../work/core-universal-pressure-heat-interface.md) inserts the theorem into the existing native translated-tube comparison. With $d=N^2-1$, $\beta=td$, $c=t\sqrt{d/N}$ and $\tau(y)\le M_0/\sqrt N$, exact adjoint normalization gives

$$
\boxed{
\frac{\mathcal P_c(y)}d
\le-\frac{28}{9}t^4f_0(6tM_0)U(y).
}
$$

The original local heat estimate therefore applies at every center with its full affine, quartic, Yukawa and stiffness errors. The former distance-to-a-special-family term is gone. On a noncommuting capped region, the guaranteed negative rate is extensive and rank uniform.

Creating that local source is still costly. A normalized translation window supported in a Hilbert--Schmidt ball of radius $\eta$ in $9d$ dimensions satisfies the exact uncertainty bound

$$
h^2\|\nabla w\|^2\ge\frac{81}{4\eta^2},\qquad h=d^{-1}.
$$

This contributes at leading order in the heat exponent. The note proves that the new numerical pressure certificate, combined with this particular shrinking-window IMS assembly, cannot give a negative global exponent. This is a limitation of the stated comparison, not a lower bound for the true heat or a universal obstruction to other source constructions. The original native observation and fallback problems remain.

## Complete first-cut curvature

The [paired first-cut theorem](../work/paired-first-cut-curvature.md) removes redundant dyadic decoration from the actual retained child form. For its real unit polar column $N_0$, write $\eta=N_0\chi+\delta$ with $N_0^*\delta=0$. Identical child multiplication forms on the decoration copies give the exact identity

$$
M_{\rm dec}[\eta,\eta]
=M_{\rm cut}[\chi,\chi]+M_{\rm dec}[\delta,\delta].
$$

Both cross terms vanish before estimation. Weighted physical allocation and the signed form envelope bound the last term by $Cq[u]$, hence by $CE$ on the full positive low-energy interval. Actual fast-coordinate transport gives an additional Gram loss $O(E^2)$. The corresponding decoration source has right radius order $5/2$ and is also $O(E)$ on that interval.

The remaining equation retains the original local extraction residual and the grouped first-cut source. In the rank-three two-block geometry, the individual internal $\lambda/r$ terms cancel in the paired decoration sum, with a whole-kernel ground-column refinement. Different first cuts and different axes still have their actual fast kernels and connections. The remaining ground/high-child row is $P_{0,c}\Gamma_c C^r_{cd}\Gamma_d^*P_{+,d}$; the fixed-product scalar comparison does not control its leading $L^{-1}P_{0,c}\Gamma_c\Gamma_d^*P_{+,d}$ overlap. No full rank-three continuous compression rate is inferred.

The root's [spectral-moment criterion](../work/spectral-moment-curvature-descent.md) gives a separate precise target. If a complete canonical coefficient has $\|\mathscr H^a\eta\|\le C\epsilon^a$, $a>1/2$, and proper-child compression is $O(t^\gamma)$, $\gamma>1/2$, dyadic control of every spectral cross block yields $O(\epsilon^{\min(a,\gamma)})$, with a logarithm at equality. If $a>\gamma$, the child exponent is preserved. An ordered fractional source graph bound suffices through a separated Sylvester equation. The actual higher graph premise is still unproved; the ordinary first form moment is not promoted to it.

## Quadratic point probe in the mass window

The [quadratic probe theorem](../work/point-quadratic-probe-transfer.md) gives a rank-varying consequence on the original physical operator. For a primitive point multiplet with $q_N^2\in[a/(2N),b/(2N)]$, normalize $v_N=\rho^2\Psi_N/\|\rho^2\Psi_N\|$. Its exact multiplication residual and the accepted whole-window inverse radius bound imply

$$
\|\mathcal I_{N,\delta}^{\rm ph}\mathscr P_N^{\rm ph}v_N\|^2
\ge1-C_{a,b}(16+\delta^{-2})N^{-2/3}.
$$

Here the first projection is the relative charge shell and the second is the full simultaneous physical polarization. The shell may shrink provided $\delta_NN^{1/3}\to\infty$. No upper positive position-moment bound is required.

At fixed rank, the weighted all-form allocation also transfers the normalized primitive into the actual exterior canonical resonant space, with the sequence limit taken before the root-floor limit. Every inherited connection stays in the source. This does not transfer the Ward source itself: its double spectral zero annihilates the whole physical energy atom, and the primitive's mass outside that atom is uncontrolled. Adding a multiple of the eigenvector leaves the Ward source unchanged, making that remaining distinction exact.

## Full rank-two zero-mode reconstruction

The [rank-two reconstruction](../work/binary-rank-two-collar-transfer.md) upgrades the extracted coefficient asymptotic to the complete physical state. Actual shell capture and exact chart/density/fast-map comparison give a normal remainder smaller by $R^{-3/2}$. Weighted summation first improves whole-state moments below five to moments below eight, and then to every moment below nine. The normal component has every moment below twelve.

Consequently the full zero state has

$$
\Omega_2=E[A_2r^{-9}Y_*]+\mathcal R_q,
\qquad \mathcal R_q\in L^2(\rho^q),\quad 9<q<19/2,
$$

uniformly on the complete fixed-rank zero kernel. Its amplitude vanishes exactly when the full physical ninth moment is finite, equivalently when some moment above nine is finite. If the amplitude is zero, the exact singlet radial equation and actual negative-Sobolev shell source permit repeated three-moment gains, so the full state has every finite polynomial position moment. This still does not prove vanishing: the actual closed normal Schur response retains its complete inner-boundary forcing.

The improved child tail pays a concrete actual rank-three collar mismatch. The coarse first-jet and full three-center Gaussian columns can differ in fast charge by order $\delta^2\sqrt R$, even at a commuting collinear background. Actual child analysis followed by three-center synthesis retains that mismatch, its physical graph norm and every cutoff. The quadratic collar pairing is summable when $p_0+2s>12$, which the parent moments below five and new child norm weights below $9/2$ satisfy. This controls that raw physical pairing, without commuting weights through the full nonlocal Schur inverse or asserting a common fast kernel on noncommuting children.

## Broad sea occupation constraint

The [actual sea-offset theorem](../work/core-sea-offset-occupation.md) keeps the scalar ground-energy offset. The small-$B$ relation is $B=b_0+E$, with $E\ge0$ the full Yukawa excitation energy. It controls $E-(b_0)_-$, rather than forcing $E$ small everywhere.

Combining exact second/fourth frequency moments, spatial Gram bounds and the actual packet-width theorem gives, on the radius-two branch,

$$
\|[e_*(Z)-E]_+\psi\|\to0,
\qquad
e_*(z)=\left[\frac{16}{\sqrt{z+\kappa_*}}-8\right]_+,
\quad \kappa_* =\frac{331+\sqrt{4841}}{112}.
$$

Here $Z$ is the quadratic color anisotropy. Native scalar localization makes this a local actual constraint. A near-ground sea requires $Z\ge0.423417\ldots$ in probability; a quadratic-isotropic packet requires excitation energy at least $0.460301\ldots$, forcing extensive occupation above a fixed normalized frequency after paying the full soft-band capacity. No one-particle gap or shrinking Pauli neighborhood is assumed.

A smooth near-zero-offset observation has vanishing excitation density with explicit native cost, but its capture and smooth spectral-gap hypotheses remain open. The high-anisotropy and extensively excited branches both survive.

## Joint quartic Gibbs bound

The [joint Gibbs theorem](../work/core-child-quartic-gibbs.md) estimates child bosonic and fermionic entropy together, using complete supersymmetric energy. For an arbitrary correlated child/environment state,

$$
S(\rho)-S(\rho_{\mathcal R})
\le8d\log2+\log Z_B(t)+t\langle H\rangle
+\frac{8t^2\langle r^2\rangle}{d}.
$$

The exact uniform Fock moment function enters once through relative entropy. It is not counted again as an independent rank decrement. A single auxiliary mixture covers both returned children, finite rank types and continuous labels while retaining actual covariance and fallback.

The bosonic partition satisfies both

$$
Z_{B,k}(t)\le A_k(d_k/t)^{27d_k/4},
\qquad
Z_{B,k}(t)\le(\sqrt\pi k)^9(d_k/t)^{27d_k/2}.
$$

The first retains exact quartic scaling. The normalized classical integral $A_k$ is finite at every rank by the cited primary convergence theorem, but its uniform free energy is not established here. The second estimate is explicit and uniform in rank, from oscillator allocation and a trace-normalized Weyl integral.

At the actual returned support, the quartic branch halves the preceding coefficient of $\log L$, with $\log A_m+\log A_n$ kept explicit. Smooth scalar restoration of the depleted mass-time heat subcovariance has a fresh mass-order energy bound, so the entropy theorem applies there without assigning energy after a sharp fermion observation. Neither branch gives a negative complete capacity exponent; actual environment/fallback entropy remains.

The focused [coherent regulator calculation](../work/core-quartic-coherent-regulator.md) tests whether the explicit quantum partition bound supplies that missing classical constant. Its genuine lower-trace comparison retains exact Gaussian quartic corrections. Even after time/width optimization it leaves the ordinary regulator power $\varepsilon^{-9d/2}$, no better than dropping the quartic term. Removing the regulator requires a uniform integrated classical radius estimate, identified exactly. No reverse Golden–Thompson inference is used.

## Direction and provenance

The pressure inequality is no longer the missing finite-dimensional premise. The strongest next core target is a native source-to-local-heat comparison avoiding the quantified small-ball energy debit, or a direct correlated entropy bound controlling the remaining bosonic and fallback factors. The point route now has an actual finite first-cut form and a quantitative physical mass-window probe, but still needs the retained continuous-child connection or higher graph moment. The binary route has a full rank-two asymptotic and one summable collar mismatch; general-rank nonlocal forcing and amplitude injectivity remain.

Six continuing route leads, the root and focused helpers developed nine new derivation notes. Root read every new note for synthesis. The universal proof is analytic; temporary searches are not premises and no old certificate was rerun. The quartic partition note cites the primary convergence theorem at its actual fixed-rank scope. All new mathematical conclusions remain pending independent review. No AGENTS file was modified, AGENTS2.md was not read, and parallel worktree changes and commits were preserved.

Owner instructed Lacia to continue until weekly quota reached about 1%, finish the current natural batch, pause the goal and check all subagents. This batch is being completed under that instruction. The resource pause does not certify completion of the original research goal.

## Documentation check

Scoped structural checks passed for ten complete new Markdown files and additions to twelve existing files: 101 local links to 49 targets, four explicit heading anchors, 237 display pairs and 214 unique ordered equation tags. Raw control bytes were checked before normalizing only new prose. Display environments and delimiters, command escapes, terminal backslashes, fences, table columns, unfinished markers, final newlines and whitespace passed. No prior certificate or spectral computation was rerun. These are document checks, not independent mathematical certification.

## Requested resource stop

The account quota monitor reached 99% used in the weekly window, leaving about 1%, before batch closure. Owner requested that this natural batch be finished and the goal then paused. The complete agent tree was checked: every subagent and descendant had completed, with no running research branch. The original existence question remains unresolved; this is a resource stop, not a completion claim.

## Publication

Research commit [f17988a](https://github.com/TheorySwampland/bfss-matrix-model/commit/f17988a78964d74daa818df9394fa2add27e777d) contains exactly twenty-two designated unit files and was pushed to origin/main. Staged and committed manifests and scoped whitespace checks passed. Other tasks' commits and parallel worktree changes were preserved. No forum publication occurred. The weekly quota had reached about 1% remaining, and all subagents had completed; this natural batch closes under Owner's requested resource pause. The original existence question remains unresolved.
