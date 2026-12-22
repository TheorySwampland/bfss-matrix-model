# Sixtieth research batch

## Outcome

Physics Atlas #70 remains unresolved. This batch connects the physical cluster reconstruction to an exact fixed-rank spectral theorem. For every fixed child rank $q$ and $0<L<49/8$, the actual full-Gauss Dirichlet count in $[0,L/R^2]$ eventually equals the finite dimension of the global zero-energy kernel. The zero-extended native projection converges to that kernel projection in operator norm. No existence or uniqueness value for the kernel is assumed.

At the critical cluster scale $r=\delta h^{1/6}$, the original physical observation is reconstructed in the mass-scaled form norm, while the finite child's canonical radius is $O(\sqrt N)$. Applying the spectral theorem still requires a genuine internal physical factorization and an explicit localization-constant inequality. Neither is supplied by the scalar cluster construction. The actual modified internal frozen charge now has a selected zero line and gap, but its full native differential reduction remains open.

Write $h=(N^2-1)^{-1}$, $s^2=(N^2-1)/N$ and $m_N=hN^{-4/3}\asymp h^{5/3}$. All sixteen charges, the original Gauss condition, every Spin(9) type and both fermion parities remain in scope. The [preceding batch](batch-59.md) is substantive progress. New derivations await independent review, and the original exact positive-point-spectrum goal remains active.

## Original physical cluster observation

Let $R$ be the actual real scalar observation row, $T$ its unchanged native physical reconstruction, and $\Pi$ the original mass window. The [new cluster reconstruction](../work/core-quadratic-cluster-return.md) retains the same physical output for all sixteen charges. With the actual curvature factors $c_r^2+b_r^2=1$ and cluster row $\mathcal F_r=(f_\tau c_r)_\tau$, it proves, for $r\ge\delta h^{1/6}$,

$$
q[b_rR\psi]\le C_\delta h^{11/6}\|\psi\|^2,
\qquad q[b_rT\psi]\le C_\delta h^{41/24}\|\psi\|^2,
$$

$$
\|(I+H^\oplus/m_N)^{1/2}(\mathcal F_rT-\mathcal F_rR)\Pi\|
+\|(I+H^\oplus/m_N)^{1/2}(\mathcal F_r^*\mathcal F_rT-R)\Pi\|
\le C_\delta h^{1/48}.
$$

The discarded curvature branch is therefore small in the physical form norm divided by mass, as well as in norm. The proof transfers a scalar gradient multiplier using the already established weighted curvature and graph estimates. It never differentiates an error controlled only in norm. For a real scalar contraction row $B$, the exact identity is

$$
q[B\psi]=\operatorname{Re}\langle H\psi,B^*B\psi\rangle
+\|[Q,B]\psi\|^2
\le e\|B\psi\|\|\psi\|+\|[Q,B]\psi\|^2.
$$

In particular the first term uses the observed norm, not its square. At $r=\delta h^{1/6}$, both retained rows have energy $O_\delta(m_N)$; the cluster IMS cost is of mass order. At the preceding $r=h^{7/48}$, the leading coefficient remains one and the added energy is $O(h^{41/24})=o(m_N)$.

The positive original observation $A=R^*R$ has the exact scalar approximation $A_r=R^*c_r^2R$. Its compressed positive defect is $O(h^{1/2})$, and

$$
\|(I+H/m_N)^{1/2}(A-A_r)\Pi\|\le C_\delta h^{1/12}.
$$

For the global realization, positive averaging by the actual charge evolution gives $\Omega_r=\mathcal N_{\gamma\sqrt{m_N}}(A_r)$. It factors through the actual geometric cluster source, has strict output window $[0,(\sqrt\Lambda+\gamma)^2m_N]$, and satisfies

$$
\|(I+H/m_N)^{1/2}(\Omega_r-A)\Pi\|
\le C_\delta\left(h^{1/4}+h^{1/6}/\gamma\right).
$$

Taking $\gamma=h^{1/12}$ gives an $O(h^{1/12})$ form error and endpoint $(\Lambda+o(1))m_N$. The definition adds no output spectral projection. Finite propagation gives rapid tails outside the original observation annulus. This global charge-window argument is not assigned to a native Dirichlet charge. Neither return proves a positive lower bound for $A$ or an exact spectral atom.

## Fixed-rank native threshold

The [native count theorem](../work/core-frequency-native-count.md) concerns the specified canonical relative Hamiltonian $\mathsf H_q$, with kinetic term $-\Delta/2$. It uses the accepted actual exterior weighted-charge inequality

$$
\|rQv\|\ge c\|v\|,
\qquad c<7/(2\sqrt2),
$$

outside a fixed radius depending on $q,c$. A logarithmically slow exact square partition has $|r\theta'|\le\epsilon$. For a zero-extended native vector of energy at most $L/R^2$, weighted IMS gives a fixed-core observation lower bound whenever $L+\epsilon^2/2<c^2$. The bound holds on the entire low-energy subspace, including arbitrary linear combinations.

An interior finite-rank projection then proves that the global kernel has finite dimension $g_q$. If more than $g_q$ low native directions persisted as $R\to\infty$, local compactness would produce $g_q+1$ independent global zero states; the fixed-core Gram lower bound preserves their independence. Conversely, cutoffs of the finite kernel have energy $o(R^{-2})$, uniformly on that kernel. Thus

$$
\boxed{
\operatorname{Tr}\mathbf1_{[0,L/R^2]}(\mathsf H_q^D(B_R))=g_q
\quad\text{for all sufficiently large }R,
\qquad 0<L<49/8.
}
$$

The zero-extended projection converges in operator norm to $G_q=\mathbf1_{\{0\}}(\mathsf H_q)$, and $\liminf R^2\lambda_{q,g_q+1}^D(R)\ge49/8$. The proof retains the actual full physical space and does not assign a Dirichlet spectral condition to charge images. It supplies no conclusion at or above the displayed threshold and does not determine $g_q$.

For the original increasing-rank native problem, the same note gives a coupled observation trace inequality. With $n_0=\operatorname{rank}\Pi$, $T_0=\operatorname{Tr}\Pi F$, $B_N=n_0-T_0$ and the actual enlarged output window $\Gamma$,

$$
(2-\eta)n_0\le\operatorname{Tr}(\Gamma F)+2B_N.
$$

The missing original observation remains in $B_N$; no iteration is made without new input at the enlarged energy. A direct full-fiber Fourier bound gives a native count $\exp(C_RN^2)$ on a fixed normalized ball, without an additional $N^2\log N$ loss. A radial angular-multiplicity bound is also given. These increasing-rank bounds are finite but do not close the needed count.

## Exact child scaling and constant condition

The [child scaling theorem](../work/core-quadratic-cluster-scaling.md) keeps the original kinetic convention, the full Clifford factor and the normalized center metric. Set

$$
a_N=\sqrt{N^2-1}\,N^{-1/6},\qquad
c_N=((N^2-1)N^{1/3})^{-1}.
$$

For every genuine ordinary physical rank-$q$ child,

$$
L_q^{h,s}\simeq c_N\mathsf H_q
\simeq(c_N/c_q)L_q^{\rm own},\qquad X_q=a_Nb_q,
\qquad m_N=c_N/N.
$$

A parent mass budget therefore gives a fixed child canonical energy $O(N^{-1})$. Entanglement with spectator factors does not change this conclusion. A form budget gives spectral tails; it does not by itself put a changing family in the zero-energy kernel. Uniform canonical position tightness would give that stronger conclusion, as proved separately in the note.

At $r=\delta h^{1/6}$, the exact radius conversion is $a_Nr=\delta\sqrt N(1-N^{-2})^{1/3}$. If the physical internal reduction and normalized observation gave the effective energy and radius constants $C_{\rm IMS},C_{\rm rad}$, the dimensionless child parameter would obey

$$
ER^2\le C_{\rm rad}^2(\Lambda\delta^2+C_{\rm IMS}+o(1)).
$$

The sufficient comparison with the native theorem is therefore $C_{\rm rad}^2(\Lambda\delta^2+C_{\rm IMS})<49/8$. The currently proved geometric estimates do not establish $C_{\rm rad}^2C_{\rm IMS}<49/8$. Decreasing $\delta$ does not remove this constant. The preceding submass-IMS scale instead permits $R=O(N^{13/24})$ and asks for a growing $ER^2=O(N^{1/12})$ count.

Under an actual ordinary child factorization, simultaneous child-ball support, and total nonnegative energy satisfying $ER^2\le L<L'<49/8$, the product of the true finite-child kernel projections satisfies

$$
\|G_{\rm fin}f\|^2\ge(1-L/L'-o(1))\|f\|^2,
\qquad q_{\rm bulk+center}[G_{\rm fin}f]\le E\|f\|^2.
$$

The sum of child energies is used before the total budget, so no factor equal to the number of children is lost. The resulting internal multiplicity is $\prod_jg_{q_j}$, while the interacting bulk and free centers remain. Original observation, continuous-label compactness and a useful bulk count remain separate requirements.

## Actual internal frozen charge

The [internal dynamics calculation](../work/core-quadratic-cluster-dynamics.md) uses more than separation of cluster centers. The first separating ancestor gives an ordered component gap for each pair of terminal blocks. It yields actual bosonic normal frequencies and absolute fermionic one-particle energies at least $c_Kr$. A local Coulomb normal chart transports the full physical form domain and all sixteen first-order charges. On an ordinary outer canonical coefficient, the complete internal Gauss, density and Spin connection costs $C_Kh/r$.

The actual principal-symbol rotation also transports slow curvature into a fast linear term. Its Gaussian-column squared bound is $C_K(hs)r^{-3}\|\delta_{\rm leaf}f\|^2$. The currently available peeled moment only gives the additive cost $h^2/r^3$, which is larger than mass order at both proposed cluster scales. The improved terminal-child positivity that would replace it by $h^2/r^2$ is an output still needed from the internal reduction, and cannot be assumed in proving that reduction.

On a smaller fixed curvature collar, finite-rank compactness compares the leaves with commuting tuples. A common set of selected spinors of positive measure controls all their actual modified normal symbols. The transported curvature is included in that symbol. Exact symplectic and Clifford oscillator reduction then proves

$$
\dim\ker E'_v=1,\qquad (E'_v)^2\ge c_Khsr(1-P'_v),
\qquad \|\nabla P'_v\|\le C_K/r.
$$

The scalar spinor row has total derivative square $C_K/r^2$. The line's central torus character is neutral and its slow Clifford factor remains complete. This is a frozen selected-charge conclusion; different selected charges are not declared to share one line. The full native complementary inverse, returned-source estimate and ordinary terminal-child domain map remain open. The reconstructed outer physical packet also retains its external fast Gauss sector, whose size is not bounded merely by fixed peeled rank.

## Native negative angular form

The [negative projection theorem](../work/core-negative-angular-native-scale.md) proves boundedness of the conditional radial projection on the complete local physical form space with energy divided by $h$. A holomorphic Gamma kernel in a strip of height $M\sqrt h$, an integrated resolvent bound, and the actual balanced kinetic commutator give this estimate before it is applied to the packet. The actual projected profile has energy $O(h)$ and compressed charge $PQ_\alpha Pw=o(\sqrt h)$.

With $A=h\partial_r+p+\eta e^{3r}$, the remaining energy is the exact positive radial leakage

$$
q_L[U^{-1}Pw]/h
=\|(AA^*)^{-1/2}[A,Q_\alpha]Pw\|^2/h+o(1).
$$

The inverse notation has a weak radial form definition; no extra charge-image operator domain is assumed. This leakage is bounded but is not proved to vanish. An enclosing collar makes the profile legitimate in the original native form domain with exponentially small error.

A second new result is an exact positive angular Dirac deficit, equal to $1/144$ times the sum of squared trace-free symmetric charge components, or $1/2304$ times a $135$-component Clifford row. An exact sixteen-mode fermion-vacuum representative, close to the observation in native form norm, saturates this deficit to $o(h)$. The original observation retains its occupation source. The moving vacuum connection and complementary angular derivatives remain, and no strictly positive lower bound or negative-branch exclusion is obtained.

## Degenerate diffuse response

The [diffuse rigidity theorem](../work/core-diffuse-transverse-rigidity.md) treats the alternative in which the actual common transverse source $\ell$ tends to zero. A bounded positive-operator factorization handles the noncommuting scalar frequency and native resolvent without dividing by the potential. It forces the mean and position images onto the positive frequency branch, closes all sixteen spin endpoint defects in native form norm, and makes the entire regularized transverse row vanish, including its possible zero-energy component.

The actual normal constraint $Y$ then satisfies a conditional Gaussian mixture law jointly with the spatial variance $\vartheta=3\nu U$, where $\nu=\sqrt{2U}/x$. An exact annihilation equation and Stein identity give, for fixed continuous variance tests,

$$
\langle H(\vartheta)e^{itY}\rangle
-\langle H(\vartheta)e^{-\vartheta t^2/2}\rangle\longrightarrow0.
$$

When the observation norm stays nonzero, every normalized joint weak limit has $Y\mid\vartheta\sim\mathcal N(0,\vartheta)$. The variance distribution is retained, including its zero value. This is conditional on $\ell\to0$. The unregularized transverse energy may still survive as the form energy of a norm-small vector. Neither fourth-moment convergence nor Hamiltonian phase-energy tightness follows.

## Complete binary matching

The [binary remainder theorem](../work/binary-combined-charge-remainder.md) identifies the four-fermion negative scalar with an exact positive component removed from the complete second-order charge column. In the sixteen-charge direct sum, $\mathscr L^*\mathscr L=4b^2I$ and $\mathscr L^*\mathscr C=-4b^2I$. The same four-fermion rotation replaces $\mathscr C=-\mathscr L+\mathscr C_\perp$ by $\mathscr C_\perp$. The slow-charge/third-column cross term remains; the complete fourth-order coefficient is not declared zero.

For the specified native combination $H_0+V_4$, integration of the full Duhamel remainder gives

$$
U_4^*(H_0+V_4)U_4=H_0-4\mu b^2+\mathcal Z_4,
\qquad \pm\mathcal Z_4\le C\mu\lambda^2N_F+C\mu\lambda^4M.
$$

This holds on the whole Fock space, with a rank-linear constant term. A genuine noncentral hard-axis tube also has an integrated full-charge comparison after the same combined dressing, with error controlled by $\mu[\eta^2\mathcal N+M(\lambda\eta^2+\eta^4)]$. All shared noncentral slow, Gauss, density and moving-frame terms remain. The complete native remainder, all-direction connection budget, hard-axis entry and mass-scale bridge are still open.

## Weighted forest balance

The [weighted forest theorem](../work/stopped-weighted-charge-control.md) applies to an actual positive point multiplet $Q_\alpha\Psi=q\Psi\Gamma_\alpha$. With the original physical analysis $F$, full connection and nonlocal weight $W$, bounded radial weights of order $\beta$, $0\le\beta\le1$, satisfy a truncation-uniform identity

$$
\left|\mathfrak h_{W,w}[\Psi]-q^2\|wF\Psi\|^2\right|
\le C\|\Omega_{\rm phys}^{\beta-1}\Psi\|^2.
$$

The same leading coefficient one holds for the full canonical child-plus-center energy. Positivity of the actual Gram also compares output and physical weighted masses without assuming that the desired position moment already exists.

If those masses diverge, normalizing the weighted vectors gives weakly escaping packets that retain all sixteen charge equations, actual analysis/synthesis compatibility and vanishing normal defect. Their canonical energy tends to $q^2$. This describes a possible obstruction; it does not contradict open channels. A positive propagation margin or exclusion of this compatible escape is still required for the position moment. The original sharp projector, angular neck, inherited connection and $PB_0\chi$ are retained.

## Next direction

The most concrete local target is now the actual internal differential reduction around the modified frozen charge, followed by a sharp comparison of the localization constants with $49/8$. These are two separate requirements. The native fixed-rank theorem has removed a qualitative spectral uncertainty below that threshold, while the original observation, interacting bulk and continuous labels still prevent a global count.

The negative route has one positive leakage source and a vacuum-constrained angular deficit to analyze. The diffuse route has an actual annihilation equation and a precisely located raw high-energy form defect. Neither route should replace those quantities by a conclusion about the original observed mass. Binary progress requires the remaining complete charge budget; forest progress requires a strict propagation input beyond the weighted energy balance. Exact positive atoms remain distinct from all these local, form and counting results.

## Provenance and verification

The exact own-unit [ENTRY.md](../ENTRY.md) was read in full at the start and after context restoration. The authorized forum overlap check found no new partner report. Reads and writes stayed within this research unit and temporary files, apart from authorized repository synchronization and forum procedure. No other-unit research file, partner-local file, linked partner derivation or excluded batch-30 source was read. AGENTS.md and AGENTS2.md were not modified, and AGENTS2.md was not read.

The main task derived the physical cluster return. Seven existing route leads reused their existing helpers without expanding the team tree. All eight complete new proof notes were read before synthesis. The final explicit slow-column graph rotation and modified linear symbol were read before freezing the internal dynamics. The frozen scaling note was copied from its temporary location; a multiplication comma and missing addition/spacing commands in new formulas were corrected before integration. Accepted unchanged proofs were used at their stated scope without another independent audit. No new external research source or numerical research computation was used. Python through uv served document assembly and mechanical checks only; those checks do not establish the mathematics.

The scoped document check passed for all nineteen changed Markdown files, including nine new files: 98 new or added local links, 39 targets, seven anchors, 334 paired display environments and 314 equation tags. It checked control bytes, equation-tag uniqueness and numeric order, unfinished markers, local link scope, anchors and whitespace. The scoped git whitespace check passed. All seven route leads and their active helpers completed this natural batch.

## Publication

The nineteen-file research batch was committed at `34011d9c74a99f1cfba9ee0ba3ccef0e6055b119` and synchronized with origin/main. The [authorized forum report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6201085266) contains 383 words, the required metadata and nine immutable research links. Exact API readback matched the complete untrimmed body. The forum README was read for publication procedure only. The original problem remains unresolved; this completed natural batch does not mark the research goal complete.
