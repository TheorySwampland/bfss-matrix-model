# Research batch 051

Date: 2026-10-16. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch reaches the compact-core target height, proves unrestricted SU(3) nonthreshold physical boundary values, and advances the actual binary source at the real axis and the SU(4) current assembly. It also widens the local quantum gap near the recurrent torus and excludes concentration at its quantum core for arbitrary target-residual candidates. None of these statements constructs a new parent eigenvalue or excludes every such eigenvalue. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The preceding goal turn made substantive progress and was published as [batch 050](batch-050.md). The supplied source authority, full physical Clifford spaces and research boundary remain unchanged. The core, binary and quartic parameters below retain the separate scaling conventions of their derivations.

## Compact response at target height

In the compact-core convention, put $\varepsilon=h^{1/3}$, $E=\varepsilon^{-4}$ and $T_h=E(P_h-1)$. A new height-independent compact source $g_h(x)$ has unit norm, a uniform centered graph bound $\|T_hg_h\|\le C$, and shrinking canonical support of radius $O(h^{7/24})$. At the previously unresolved height $\eta=h^{2/3}=E^{-1/2}$ it satisfies

$$
\boxed{
\|D_{\delta,h}(T_h-x-ih^{2/3})^{-1}g_h(x)\|
\ge ch^{1/6},\qquad
\|D_{\delta,h}(B_h-x-ih^{2/3})^{-1}\mathbf F_h\|
\ge ch^{5/6}.
}
$$

The second bound uses the actual complete balanced frame and retains its single extra factor of $\eta$. More generally this same family works at every fixed $\eta=h^\beta$, $0<\beta<3/4$, giving the background bound $ch^{\beta+1/6}$. It does not transfer the estimate to an older source by norm proximity.

The finite construction addresses a concrete obstruction. A freely transported fast-angle entry transient makes naive repeated radial inversion grow by $h/r_0^5$, so the earlier one-step argument cannot simply be iterated. The new inner construction instead inverts the complementary fast-angle operator locally and transports its angular mean. Twenty-four finite corrections on an explicitly finite moment ladder give an inner residual $o(h^{1/3})$. Four outer root factorizations, a finite fluctuation Taylor polynomial and eight Duhamel corrections give the complete physical bulk residual $O(h^{3/8})$.

All pieces use the same exact weight-four and weight-five chart. The inner collar includes the complete first terminal normal coefficient, two ordered cubic interactions and unshifted micromotion; its covariant derivative bounds supply the compact source's centered graph estimate. The inner/outer overlap has the required outgoing radial localization and finite moments. The source is the exact compact difference $(T_h-x)p_h-J_{\rm in,h}$ and is separated from the fixed detector; it contains no outer bulk forcing. The signed correlated resolvent identity then absorbs the residual because $h^{3/8}=o(\sqrt\eta)$ at the stated heights.

This closes the compact-source target-height problem from batch 050. It remains a forced response at a fixed outgoing section. Subsequent reflection, a real conservative center and its on-shell radiation are still undetermined.

Derivation: [target-height compact response](../work/target-height-compact-core-response.md), [finite terminal packet](../work/finite-terminal-normal-packet.md), [radial recursion obstruction](../work/fast-angular-radial-recursion-obstruction.md), [prepared inner transport](../work/prepared-inner-finite-transport.md), [outgoing root transport](../work/finite-outgoing-root-transport.md), [source absorption](../work/core-supported-source-absorption.md), [entry source graph](../work/resummed-entry-source-graph.md), and [prepared compact source](../work/well-prepared-entry-core-source.md).

## Unrestricted nonthreshold resolvent

Let $H=H_3$, $\rho=\langle X\rangle$, and $\Sigma_2^+=\sigma_{\mathrm p}(H_2)\cap(0,\infty)$. For a compact $I\subset(0,\infty)\setminus\Sigma_2^+$, remove the finitely many actual parent eigenprojections in a slightly larger neighborhood, writing the remaining projection as $Q_I$. For every $s>1/2$ the actual full physical resolvent satisfies

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}Q_I(H-\lambda-i\mu)^{-1}Q_I\rho^{-s}\|<\infty.
}
\tag{1}
$$

Its two boundary values exist and are norm continuous. This has no angular restriction and retains the complete continuous child. It also gives

$$
\sigma_{\mathrm{sc}}(H_3)\cap(0,\infty)=\varnothing,
\tag{2}
$$

because the remaining child threshold set is countable. Equation (2) does not itself bound the resolvent at those thresholds.

The new ingredient is a bounded correction to the actual assembled child current. Remove the finite child point space under the chosen energy ceiling, retain the compact remainder $K_\eta$ entirely in the child continuum, and set

$$
d_T=\int_0^T(1-t/T)e^{itH_2}K_\eta e^{-itH_2}\,dt,
\qquad
i[H_2,d_T]=\overline K_T-K_\eta.
\tag{3}
$$

The continuous compact average $\overline K_T$ tends to zero in norm. A finite $T$ suffices at each fixed positive nonthreshold window. The actual charge intertwiner transfers this bounded correction with compact errors; the signed neck calculation and Dini regularity survive. Known all-label parent moments allow the exact finite point subtraction and conversion to the physical weight in (1). No rate in the energy ceiling is inferred from qualitative averaging.

For the exact product $K=H_3+T_y$, the same estimate yields, on a fixed child nonthreshold window and for $1/2<s<1$,

$$
\|\chi_{\rho\le\delta R}Q_I\omega(H_3)
\mathbf1_{\{|K-E|\le cR^{-2}\}}\|
\le C\sqrt c\,R^{-1}\langle\delta R\rangle^s\longrightarrow0.
\tag{4}
$$

Arbitrary child/outer spectral correlations are allowed. Positive child threshold neighborhoods and growing-energy constants require further work.

Derivation: [nonthreshold continuous resolvent](../work/su3-nonthreshold-continuous-resolvent.md).

## Positive threshold opening

At a fixed positive child eigenvalue $\tau$, an actual fast-only exterior inverse dresses the complete finite Schwartz child eigenspace. The physical output cutoff, true inner interface and unrestricted slow output are retained. Its exact left-source identity is

$$
(H-z)J_d(z)=I_\tau(K_\tau-z)+\mathcal E_\tau(z),
\qquad I_\tau^*J_d(z)=1.
$$

The source gains $r^{-5/2}$ in the full mixed form graph. One further finite charge-graph coefficient improves this to $r^{-3}$ behind a smooth cutoff on the full nine-dimensional opening momentum. All intermediate child words stay unprojected. Fast reflection removes the possible fifth retained charge jet; the additional normal coefficient cancels the sixth normal source. Comparison with the exact fast inverse converts that finite source calculation to the actual mixed estimate.

A bounded positive physical penalty shifts the opening threshold to $\tau+\gamma$. Its added current is compact and Dini under the original parent filter. The actual reference spectral insertion and shifted positivity now give a compact Mourre estimate. A finite-rank adjustment removes an auxiliary reference atom at $\tau$ without assigning that auxiliary eigenvector an unproved current domain: at most the rank of the adjustment many real parameter values retain that atom. This completes a full physical regular reference inverse near $\tau$, with norm-continuous boundary values at every weight above $1/2$.

The exact symmetric return identity isolates the nine-dimensional zero-energy opening operator, retaining the inner Gram factor and every finite-rank return coordinate. Conditional on exact high-momentum elimination and the corresponding Fredholm construction, the three-power source gain lets the opening kernel cross into a positive spatial weight. It does not alone make the regular reconstructed component square integrable. Zero outgoing flux and a merely Dini boundary value do not imply that conclusion. A source-specific vertical response difference $O(\eta)$ would suffice by the positive resolvent identity, but is unproved. High-momentum Fredholm closure and this regular radiation-free gain are the two remaining steps; no unrestricted positive-threshold physical LAP is claimed.

Derivation: [opening fast dressing](../work/opening-threshold-fast-dressing.md), [opening penalty commutator](../work/su3-opening-penalty-commutator.md), [physical penalty reference](../work/positive-threshold-penalty-reference.md), and [mixed threshold return](../work/mixed-positive-threshold-reference.md).

## Same-source point graph

The unchanged fifth-order binary preparation gives source-specific point estimates without the coarse whole-band counting loss. For its actual captured parameter family, the point part of the preparation error has fixed normalized-energy graph size $O(h^5)$, and its parameter derivative has size $O(h^4)$. The exact joint-parameter coboundary and its source-pair derivative retain the same physical residual. These parameter derivatives are not derivatives in the sharp output spectral variable.

The compatible stationary point correction has the same complete charge-graph bounds. Writing its equation and derivative as

$$
HA=eA+P_{\mathrm p}r,
\qquad HA'=eA'+A+P_{\mathrm p}r',
\tag{5}
$$

keeps the original compatible source rather than paying for an arbitrary weighted point projection. A second formulation uses a source family $f(e)$ in the form dual and the finite Fourier moments

$$
M_j=\int |t|^j\|\widehat f(t)\|\,dt,
\qquad j=0,1,2.
\tag{6}
$$

Exact divided differences bound the compatible point correction and its derivative by $M_1$ and $M_2/2$, independently of atom counts and spacings. A width-$h$, size-$h^6$ source gives $h^5,h^4$. The terminal $t^{-3}$ decay is still borderline for the second absolute time moment. Neither formulation proves the missing complete $T_KW^*$ graph for that terminal source.

Derivation: [prepared point graph](../work/prepared-point-energy-graph.md), [stationary charge graph](../work/stationary-point-charge-graph.md), and [Fourier source graph](../work/compatible-source-fourier-graph.md).

## Actual stationary diagonal

Extend the same fifth-order stationary preparation smoothly in its input energy, retaining the full original incoming normalization $B(e)$. The normalized residual $a(e)=\psi_h(e)r(e)B(e)^{-1}$ has width $O(h)$ and every prescribed finite input jet $\|\partial_e^ja\|\le C_jh^{6-j}$. In one fixed spectral representation of the full physical $H$, define

$$
(\mathcal F_Hb)(\lambda)
=(\mathcal F_Ha(\lambda))(\lambda).
\tag{7}
$$

Input-parameter Sobolev evaluation gives $\|b\|\le Ch^6$, including every atom. The exact normalized collar source has diagonal $-b$. For the positive energy-averaged response,

$$
\mathcal Q_\eta[a]
=\frac1\pi\int\operatorname{Im}
[a(e)^*(H-e-i\eta)^{-1}a(e)]\,de,
$$

$$
\boxed{
\|\mathcal Q_\eta[a]-b^*b\|\le C\eta h^{11},
\qquad \|\mathcal Q_\eta[a]\|\le Ch^{12}
\quad(0<\eta\le h).
}
\tag{8}
$$

For the complete collar source $c=(H-e)F-a$, positivity gives $\|\mathcal Q_\eta[c]\|^{1/2}\le C(h^6+\sqrt{\eta h})$. Its averaged response is therefore $O(h^{12})$ down to and below $\eta\asymp h^{11}$.

The exact division

$$
a(e)=(H-e)u(e)+\vartheta((H-e)/h)b,
\qquad \|u\|\le Ch^5,quad \|u'\|\le Ch^4
\tag{9}
$$

separates a genuinely controlled regular contribution. Its fully normalized complete Cauchy pair converges to the real limit in the operator norm from the original source space to $L^2$ in energy, at rate $Ch^{9/2}\sqrt\eta$. This is not an integral of pointwise operator norms. At an eigenvalue its pointwise regular limit uses $(1-P_e)u(e)$.

Finite propagation of the full charge and the Fourier representation of (7) also prove

$$
\|\langle x\rangle^s b\|+
\|\langle x\rangle^s\vartheta((H-e)/h)b\|
\le C_sh^6
\tag{10}
$$

for every fixed $s$, in scaled coordinates $x=X/h^{-2/3}$. In the original coordinate the bound is $C_sh^{6-2s/3}$. The remaining normalized response retains the full resolvent acting on the diagonal term in (9), together with the original incoming inverse. Neither its fixed-energy spectral density nor that inverse follows from (10). In particular the true point poles have not been discarded.

Derivation: [stationary diagonal source limit](../work/stationary-diagonal-source-limit.md).

## Late exterior return

For the existing finite captured outgoing birth class, the actual exterior response now has a real-axis bound through every retained threshold. For each prescribed finite $N$, choose a finite resolvent prefix and then a polynomial auxiliary radius $R_0(h)$. For births at $R\ge C_*R_0(h)$,

$$
\boxed{
\sup_{E\in J}
\|(h\partial_E)^aN_e\mathscr R_e^+(E)Q_R\|
\le C_Nh^NR^{7/4},\qquad a=0,1.
}
\tag{11}
$$

The source graph, exact complementary inverse, smooth energy elimination, normal-form congruence, physical reconstruction and Dirichlet correction remain present. Invariant radial phase cutoffs preserve the fixed ordinary sector. Each fixed prefix retains an outward representative; weighted contraction controls the exact remainder. Asymmetric free derivative bounds and explicit summable differentiated words handle the real-axis first derivative without differentiating the interacting inverse on an insufficient weighted scale. No new physical reconstruction column is introduced.

Equation (11) integrates represented birth terms of grade $h^6R^{-3}$. It leaves the enlarged early interval, the compact terminal term of grade $h^5R^{-2}$, the noncompact terminal wave-operator source, an additional Fourier time moment, and amplification by interior matching. Thus it does not yet prove the original complete binary graph or sharp-energy detector comparison.

Derivation: [late birth exterior return](../work/binary-late-birth-exterior-return.md).

## Complete source boundary

The full unchanged binary defect, including the noncompact terminal $-Wb_4$, has a fractional physical moment after a genuine global energy filter:

$$
\|\langle x\rangle^\theta\chi(H_h)\mathcal F_h^\sharp(t)\|
\le C_\theta h^6(1+t)^{\theta-3},
\qquad 0\le\theta<1.
$$

The terminal estimate follows from its exact future Cook representation, linear position growth at fixed global energy, and dyadic interpolation. The complete half-Fourier source and its first input-energy derivative therefore have positive spatial weights. Applying (1), with the actual dilation and true point subtraction, gives a continuous physical resolvent boundary for that full source on each fixed scaled nonthreshold window. Its high-energy complement is retained as a spectrally regular term.

The weighted spectral jump also gives a direct almost-everywhere estimate for the same actual outgoing coefficient error, without differentiating $W^*$ in energy:

$$
\boxed{
\operatorname*{ess\,sup}_{E\in I}\|e_0(E)\|
\le C_\theta C_{\rm LAP}(h,I,\theta)^{1/2}h^5.
}
$$

Here $C_{\rm LAP}$ uses the scaled Hamiltonian and scaled physical weight. A bound $C_{\rm LAP}=O(h^{-\beta})$ with $\beta<4/3$ would make this error $o(h^{13/3})$, smaller than the established observation scale. No such global rate is proved. The qualitative unscaled theorem is applied at the growing window $h^{-2/3}I$ and cannot supply it by itself. This result retains the early source as well as the terminal one, but gives neither a prescribed-point channel value nor the full wave-operator time graph.

Derivation: [completed source real boundary](../work/binary-completed-source-real-boundary.md).

## Original frame at real energy

New auxiliary trials control the original unmodified compact frame without assigning it an unproved fourth centered moment. If $J_h$ is that original normalized frame, the actual normal variance and next Jacobi coefficients give a fixed $c_0>0$ with

$$
\sup_e\|J_h^*P_eJ_h\|
\le(1+c_0)^{-1}+O(h^{1/3}).
\tag{12}
$$

Thus no physical eigenspace captures the entire original frame. The exact source-specific Schur calculation also identifies the residue of an artificial background pole at a regular zero of the physical frame resolvent. In the common parity system a regular simultaneous conservative zero is excluded; a visible true physical pole is a different case. A bound on the remaining source atom persists, but its existence and the original radial-bump outgoing pairing remain undetermined. These are statements about the original frame, not another filtered replacement.

Derivation: [unmodified frame real response](../work/unmodified-frame-real-response.md).

## SU(4) current assembly

The retained lateral incidence is now realized on a common finest physical space along $31\prec211\prec1111$ and $22\prec211\prec1111$, including all child continua. Padded actual charge equations improve the retained comparison to $O(R^{-3/2})$ in the complete fine graph. A finite row-index connection makes the common partition parallel. It gives an actual $R^{-5/2}$ lateral charge source and cancels the signed IMS term exactly on the coherent row range. The remaining cubic-current mismatch is quadratic and summable.

The physical projection switch is a separate calculation. Source-specific outer ellipticity and both charge columns give $p_yg=O(R^{-3/2})$ for the actual coarse complement. Its complete cutoff-current identity reduces to the controlled outer current and an $O(R^{-5/2})$ source. This closes that transition with an absorbable positive-energy term and a summable remainder, while retaining the full coarse child.

There are two new positivity constructions. First, flattening the inner fifth power in a separable two-vector potential gives exact coarse plateaus with positive quantum remainder. Its bounded-coefficient family also has uniform positivity and the full two-column source estimate; it proves the required product first moment without an internal threshold gap. Second, one common sum of cluster-tree weights satisfies an exact Laplacian identity. A logarithmic-slope flattening, combined with uniform cancellation of all deep internal singularities in incompatible trees, produces one global convex homogeneous field with every sufficiently deep $31$ and $22$ plateau:

$$
\mathcal R_w[\Phi_{\rm bin}]\ge5\rho,
\qquad
\langle u,i[T_Z,A_{\Phi_{\rm bin}}]u\rangle
\ge5\int\rho|u|^2.
\tag{13}
$$

The common tree weight stays positive throughout the broad transitions, not just at their endpoints. The remaining principal-field problem is the nested $211$ direction inside such a transition. The new global logarithmic field also still needs its own uniform bounded-coefficient regularization; the separable proof does not automatically transfer. No unrestricted global SU(4) first-moment conclusion is asserted.

Derivation: [lateral assembly](../work/su4-lateral-refinement-assembly.md), [matrix current](../work/su4-common-refinement-matrix-current.md), [physical projection switch](../work/su4-projection-switch-current.md), [positive plateau](../work/positive-cluster-plateau-current.md), [bounded plateau](../work/bounded-plateau-current.md), [common tree weight](../work/common-cluster-tree-weight.md), and [logarithmic flattening](../work/logarithmic-cluster-flattening.md).

## Recurrent quantum core

A finite cubic normal form uses the actual stable/unstable flow to remove the unbalanced cubic terms. The exponentially convergent homological integrals require no nonresonance assumption; balanced resonances and all unclassified modes remain. The transformation retains all 45 variables, the complete Clifford matrix and inherited holonomy. The resulting quartic remainder permits the local full-operator gap

$$
\|P_hu\|\ge\frac{ch}{\log(1/h)}\|u\|
\tag{14}
$$

in a tube of radius $\varepsilon h^{1/6}$, wider than the preceding $\varepsilon h^{1/4}$ tube. Constants refer to the specified actual recurrent system and amplitude.

A separate nested-annulus argument works for arbitrary normalized minimal-domain candidates, without a collar-tail assumption. If $\|P_hu_h\|=o(h^{4/3})$, corresponding to the original target residual $o(1)$, its positive full-fiber phase-space measure satisfies

$$
\limsup_{h\to0}\mu_h\{
\operatorname{dist}(\cdot,\Lambda)\le h^{1/2-\delta}\}
\le C\delta^\kappa.
\tag{15}
$$

Consequently every $h^{1/2-o(1)}$ quantum core has vanishing mass, including $\sqrt h\log(1/h)^A$ for fixed $A$. This annular argument retains its earlier outer radius $\varepsilon h^{1/4}$. Slower concentration and the global approximate spectrum remain unresolved.

Derivation: [cubic normal form](../work/recurrent-torus-cubic-normal-form.md), [wider tube](../work/recurrent-torus-wider-tube.md), and [annular mass](../work/recurrent-torus-annular-mass.md).

## Research implication

The separate advances reduce several concrete losses: the compact source can use a prepared fast-angle boundary, continuous-child averaging gives a full nonthreshold physical boundary value, and compatible sources avoid whole-band point counting. The real-energy obstruction is still the actual physical return and incoming normalization, including any true atom. Local outgoing flux, a positive energy average, and a finite-height response do not imply a parent eigenvalue or a nonzero radiating conservative center.

For SU(4), the retained lateral and physical projection comparisons now isolate a more specific geometric task: a positive bounded current with the required nested inactive directions. For the quartic route, quantum-scale concentration at the recurrent torus is excluded under the target residual, but broader concentration must still be controlled. These remain distinct routes to the original exact point-spectrum question.

## Record and validation

The central-branch numerical record from batch 050 received a provenance-only consolidation of its original command and data description. Its saved continuation arrays were unchanged, and the calculation was not rerun. The analytic work in this batch did not require a new numerical diagnostic. Unchanged certificates and trajectories were not rerun.

All delegated branches finished. The 34 changed artifacts passed publication source checks: 33 Markdown files and one JSON record. Checks covered local links and anchors, display delimiters, equation tags, mathematical environment pairing, control characters, whitespace, terminal newlines and JSON syntax. One malformed LaTeX fraction containing a control character was repaired and checked separately; the other artifact hashes were held fixed. The final report and status edits were likewise checked separately against the fixed inventory. These structural checks do not constitute mathematical review. The original assertion remains unresolved and the exploration goal remains active.
