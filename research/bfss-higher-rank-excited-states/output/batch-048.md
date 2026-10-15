# Batch 048: source mass and physical response

Date: 2026-10-16. The assertion that the exact positive point spectrum is unbounded at every fixed rank $N\ge3$ remains unresolved. This batch proves positive spectral-window mass for an original compact-frame coupling, strengthens the full physical threshold response after subtracting its actual eigenprojection, and removes the divergent first time moment from the existing binary preparation. It also advances the nonlinear normal excursion and separates compact-region control from the remaining escape problem. None of these results establishes a new parent eigenvalue or excludes all such eigenvalues.

The unit [ENTRY](../ENTRY.md) was read in full. The preceding goal turn made substantive progress and was published as [batch 047](batch-047.md). The present work uses the accepted supplied source authority and preserves the distinction between complete physical objects, exact auxiliary operators, and conditional estimates.

## Original compact source

For the actual complete frame $J_h$, let $Q_h=I-J_hJ_h^*$ and let $B_E$ be the positive physical form restricted to its complement. Choose an original normalized odd column $f_h$, with $m_h=Ea_h^2$, and retain its actual old coupling

$$
F_h=Q_hH_Ef_h=(H_E-m_h)f_h,
\qquad E=h^{-4/3}.
\tag{1}
$$

Two new compact comparison vectors, transferred separately from fixed normal profiles, give $F_h=g_h+O(E^{-1/4})$, $\|g_h\|^2=\sigma^2+O(E^{-1/4})$, and

$$
\|(B_E-x_h)g_h\|^2=\sigma^2\tau^2+O(E^{-1/4}),
\qquad x_h=m_h+\beta,
\quad \sigma,\tau>0.
\tag{2}
$$

The constants are explicit finite compact normal integrals. Exact occupation and matrix-unit orthogonality justify removal of the whole frame. Compact noncharacteristic uniqueness excludes a quadratic annihilator and proves $\tau>0$. The argument never applies the Hamiltonian to an old uncontrolled transfer error or assumes convergence of the old fourth centered moment.

For the actual source measure $\mu_h(\Omega)=\langle F_h,\mathbf1_\Omega(B_E)F_h\rangle$, the new lower bounds include

$$
\boxed{
\mu_h([x_h-2\tau,x_h+2\tau])\ge\tfrac34\sigma^2-O(E^{-1/4}),
\qquad
\operatorname{Im}\langle F_h,(B_E-x_h-i\tau)^{-1}F_h\rangle
\ge\frac{\sigma^2}{2\tau}-O(E^{-1/4}).
}
\tag{3}
$$

The normalized positive Gaussian average at width $\tau$ is at least $\sigma^2/(\tau\sqrt{2\pi e})-O(E^{-1/4})$. Combining this with the prior finite-propagation certificate gives an analytic positive lower bound for its actual finite compact-domain spectral sum, including explicit boundary and truncation errors. No individual compact eigenvalue has been numerically evaluated. For every $0<\delta\le\tau$, some center within $2\tau$ of $x_h$ has a positive Gaussian average bounded below independently of $\delta$; this includes $\delta=E^{-1/2}$.

The fixed-width Gaussian packet also has order-one norm outside the completed high-child observation. Its high-child extraction is exponentially small by the existing interacting wave estimate. This is an identity for the norm of an observed packet; the observation need not commute with $B_E$. It therefore does not decompose a single-energy density into channel fluxes. The existential narrow-window center need not be a conservative center, and an atom can supply its positive mass.

Derivation: [old-source window lower bound](../work/compact-source-window-lower-bound.md).

The global physical source inverse now has a complementary finite-data estimate. Gaussian sums for the full $H$ control $J^*[(H-x)^2+\eta^2]^{-1}J$, hence the norm of $(H-x-i\eta)^{-1}J$ and the derivative of its source pairing. A dyadic sum keeps every positive atom. An energy average of width $\Delta$ uses comparison radius determined by $\Delta$, independently of a smaller height $\eta$; the inverse norm still retains its necessary $\eta^{-1}$ factor. Local conormal estimates then control the actual source-coupled global matching product, rather than an unsupported naked inverse matrix.

For an actual domain-compatible source $F_E=(H-E)e$, the exact identity $P_\lambda F_E=(\lambda-E)P_\lambda e$ gives an inverse-square residue sum and a vertical response error at most $\eta\|e^*(I-P_E)e\|$. A cutoff of a genuine global eigenfield has the additional established tail gain. A local homogeneous field with nonzero boundary trace cannot be treated as a global domain vector after discarding its interface source.

Derivation: [global source average](../work/global-compact-source-average.md) and [matching-source cancellation](../work/matching-source-pole-cancellation.md).

## Threshold and eigenvector response

In a fixed finite ordinary SU(3) reducing sum with third rows greater than four, let $\tau>0$ be an admitted child threshold and $P_\tau$ the true physical eigenprojection. For every $2<q<5/2$, the complete pole-subtracted resolvent

$$
\boxed{
\mathcal R_{\rm reg}(z)=(I-P_\tau)(H-z)^{-1}(I-P_\tau)
}
\tag{4}
$$

now has a norm-continuous first derivative from $\mathcal H_q$ to $\mathcal H_{-q}$ on each closed physical half-neighborhood. The corrected-source identity upgrades the four-weight exterior estimate to these weighted operator spaces. A compact elliptic boundary parametrix transfers it through the full Dirichlet-to-Neumann map, high-boundary elimination, frozen interior window and exact finite matching construction. The physical kernel columns have $q<5/2$ moments, so the exact regular pole-subtraction formula can be differentiated without differentiating the pole itself.

For a fixed compact source column $S$, the local spectral measure is its actual atom at $\tau$ plus a continuous part with $C^1$ density $W_S$. In particular,

$$
\operatorname{Im}S^*(H-\tau-i\eta)^{-1}S
=\frac{S^*P_\tau S}{\eta}+\pi W_S(\tau)+O(\eta\|S\|_q^2).
\tag{5}
$$

Neither positive term is evaluated. The derivative constant retains the full matching inverse and physical Gram matrix and has no new uniform growing-energy bound. This is a full physical fixed-window improvement over the prior continuous regular remainder, not merely a derivative of the exterior equation.

Derivation: [full physical threshold derivative](../work/positive-threshold-full-response-c1.md).

At every fixed rank, the untruncated original fast complement of a bounded-energy eigenvector gains $3/2$ powers in norm and one power in its charge graph from any already available moment. For moments up to $3/2$, all remaining ambient localization is therefore reduced to the original retained center component. A uniform first half-moment of that component would imply finite point count below a ceiling by compactness. The required retained-source gain remains open. Proper-child point bands factor exactly into products of child atoms. Their bounded $3/2$ moments suffice for a $5/2$ gain on conic point-child cutoff commutators; this is unconditional for the SU(4) proper-child collection using the established SU(2) and SU(3) results, including nested thresholds.

The exact full internal operator $B$ in a free multi-child channel requires no gap or discrete spectral restriction for its threshold derivative. With $K=B-\Delta_C/2$, center dimension at least nine and center weight $\langle C\rangle^{-q}$, $q>2$, weighted free propagation has an integrable first time moment. Tensoring with $e^{-itB}$ preserves its norm. Thus the weighted free resolvent is uniformly $C^1$ across every internal threshold, independently of internal multiplicity or spacing. Transferring this result to the interacting higher-rank retained problem still requires adequate interaction decay and an actual inverse.

Finally, the charge-form induction proves on the entire bounded-energy physical spectral subspace

$$
\|(1+V_4/\rho)^{p/2}\mathbf1_{[0,\Lambda]}(H_N)\|
\le C_{N,p}(1+\Lambda)^{p/2}
\qquad(p\ge0).
\tag{6}
$$

This gives arbitrary-power semiclassical suppression in fixed noncommuting exterior cones. The multiplier stays small on the commuting valley scale, so it supplies no missing slow radial moment there.

Derivation: [eigenvector complement](../work/fixed-rank-eigenvector-complement.md), [threshold eigenvector source](../work/fixed-rank-threshold-eigenvector-source.md), [multi-child free response](../work/multi-child-threshold-response.md), and [noncommuting energy moment](../work/noncommuting-energy-moment.md).

A further calculation removes the coarse half-power loss in the actual real retained form for every fixed partition. The frozen fermion discrepancy has an exact nonnegative quadratic-curvature trace, and the bosonic covariance contracts only its curvature-dependent antisymmetric spatial part. Both vacuum expectations are $O(\kappa^2/r^3)$, although their mixed-block vector norms can still be $O(\kappa/r)$. The full geometric compression retains the coarse Gauss spin, orbit metric, half-density and Berry coefficient. The Berry coefficient vanishes on every commuting child tuple and is bounded by $C\kappa/r^3$ on the complete relative cone. Child charge forms then give

$$
|q_N[Jf,Jg]-k_{\mathcal P}[f,g]|
\le CR^{-2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\tag{6a}
$$

This is a zero-deformation full retained form bound, without a child angular or energy truncation. It does not improve the mixed vector estimate, the nonzero-deformation comparison, or the missing $5/2$-weight retained source.

Derivation: [vacuum curvature contraction](../work/normal-vacuum-curvature-contraction.md) and [full vacuum geometry](../work/fixed-rank-vacuum-geometry.md).

## Binary comparison

The fifth-order binary preparation now has an actual complete residual with integrable first time moment. A uniform common-form capture estimate improves every discarded birth and physical collar. Replacing only the terminal reconstruction $F_4u_4$ by the independently constructed exact channel map $W_hu_4$ leaves both the initial physical preparation and the complete outgoing coefficient unchanged. Its exact terminal source becomes $(F_4-W_h)b_4$. Forward capture from each birth and the coarse future Cook estimate give

$$
\boxed{
\|\mathcal F_h^\sharp(t)\|\le Ch^6(1+t)^{-3},
\qquad
\int_0^\infty(1+t)\|\mathcal F_h^\sharp(t)\|\,dt\le Ch^6.
}
\tag{7}
$$

Thus the same $O(h^5)$ comparison error has an operator-valued time-modulation derivative $O(h^4)$. This removes the previous first-moment obstruction. Modulation of a fixed residual is not automatically differentiation along the physical/comparison energy diagonal.

On a strictly open exact-child window, the identity $D'(E)=D(E)^{-1}$ permits integration by parts in the stationary tail derivative. It divides by normal momenta bounded away from zero, without dividing by differences of child energies. The formula retains the extra commutator between ordered insertions. Exact external momentum conjugation also gives the actual captured-source estimate $[T_K,r_i]=O(h^3R_t^{-2})$ and controls all four retained coefficient histories in the time-operator graph.

The remaining physical term is explicit: one still needs the integrated graph of $T_KW_h^*\mathcal F_h^\sharp$, including the high-output and capture pieces. The moving covariant spectral filter is not a filter of the laboratory Hamiltonian. Its boost/Kato commutator contains an actual off-diagonal derivative; widening scalar energy windows alone does not annihilate it to arbitrary order. A proved $L^2_E$ derivative $O(h^4)$, together with the existing $L^2_E$ error $O(h^5)$, would give pointwise coefficient error $O(h^{9/2})=o(h^{13/3})$. That conclusion remains conditional on this graph bound and the complete physical Cauchy identification.

The sharp-energy point part has a separate exact resolution once a compatible differentiated stationary residual exists. Physical weighted charge pairing gives $P_\lambda r(e)=(\lambda-e)a_\lambda(e)$. Orthogonal spectral integration, over all point energies in a window of width $w$ and with exterior margin $d$, yields

$$
\begin{aligned}
\|A_{\rm p}\|&\le d^{-1}N_0+N_1+wN_2,\\
\|A_{\rm p}'\|&\le d^{-2}N_0+d^{-1}N_1+\tfrac12N_2+\tfrac12wN_3.
\end{aligned}
\tag{8}
$$

Here $N_j=\sup\|r^{(j)}\|$. There is no point-spacing or multiplicity loss. The orders $w,d\asymp h$ and $N_j=O(h^{6-j})$ give $O(h^5)$ and $O(h^4)$. The necessary stationary $C^3$ residual has not been built. At an atom, the removable correction includes $-P_\lambda r'(\lambda)$; a frozen-source vertical limit omits that finite eigencomponent. The fifth-order prepared state nevertheless has unconditional point-spectral probability $O(h^{10})$ because its comparison range is absolutely continuous.

The exact strictly open Green kernel controls both comparison Cauchy rows without a generic trace loss. A normalized-difference factorization retains the small residual through every source-normalization derivative. A local analytic right inverse is available on an $O(h)$ interval, but its generic physical trace loses $h^{-1/2}$ and does not identify the global scattering branch. The full incoming map and return problem remain unevaluated.

Derivation: [capture moment](../work/binary-capture-time-moment.md), [terminal completion](../work/binary-terminal-channel-completion.md), [on-shell derivative](../work/binary-on-shell-tail-derivative.md), [stationary error criterion](../work/stationary-comparison-energy-derivative.md), [physical pole cancellation](../work/actual-comparison-pole-cancellation.md), and [point-window estimate](../work/stationary-residual-point-window.md).

## Nonlinear core excursion

The exact unexpanded outgoing cone has original flight time $O(L^{-1})$ from $r_0=h^{1/3}L$ to a fixed small physical section. Fixed original imaginary energy therefore causes only $\exp[-O(\eta/L)]$ attenuation along that classical flight. The exact transverse variational equation has a uniformly bounded forward evolution in its adapted massive and flat coordinates. All perturbations of the leading logarithmic-time cocycle are integrable down to $r_0=0$.

An exact involution excludes every scalar cubic made entirely from the ten odd transverse variables. The 22 even massive directions retain width $\sqrt{h/r}$; the odd massive directions can be displaced by the seven flat ones and cannot all be assigned that width. One interaction correction to the exact quadratic and full central Clifford transport cancels the mixed cubic force. In unit-flux stationary normalization its remaining transverse defect is

$$
O\!\left(L^{-1/2}\sqrt{\log(\delta/r_0)}+L^{-1/2}+L^{-1}+\sqrt{h^{1/3}\delta}\right)=o(1)
\tag{9}
$$

at the existing choice $L=h^{-1/30}$. This treats the exact central excursion and Hessian; increasing a finite central Taylor truncation would not give the same fixed-section control.

The exact central periodic eikonal is now established. After a weighted radial blow-up and one shear, the inverse Poincaré map has jet $(r-\beta r^2,q+5\beta rq)$. Its checked parabolic invariant-manifold theorem gives a genuine smooth outgoing graph for the complete nonlinear map. The invariant energy surface is Lagrangian and retains fast action $J_0$, hence

$$
S=J_0\theta+\frac{2r^3}{3\sqrt{21}}+s(\theta,r),
\qquad s=O(r^4),\quad s_r=O(r^3),\quad s_\theta=O(r^5),
\tag{9a}
$$

with every fixed finite derivative uniformly controlled as the entry radius tends to zero. The phase correction is small at the existing growing entry shell. This closes the central eikonal requirement without assuming convergence of a formal series.

The full stationary operator realization, differentiated entry comparison and Green transfer remain open. The exact transverse cocycle bound alone does not control the longitudinal second-derivative remainder; its oscillatory fast-angle coefficient requires a further periodic quadratic transport correction. The resulting fixed-section response lower bound is still conditional. Even that bound would not determine the later turnaround, reflection, net channel escape or real-axis width.

Derivation: [exact periodic eikonal](../work/exact-periodic-outgoing-eikonal.md) and [nonlinear transverse transport](../work/nonlinear-transverse-flux-transport.md).

A separate phase-space escape observable retains the full kinetic signature, exact quartic polynomial and Clifford term. Its fixed compact quantization is smoothing, so exponentiation preserves every closed normal realization between the minimal and maximal domains and acts identically on the boundary quotient. It supplies an actual bounded physical similarity at each fixed cutoff, including an option that fixes specified source columns exactly. It cannot select a new boundary condition. A compact cutoff of the outgoing classical escape function has a negative terminal commutator contribution. Expanding the cutoff gives an exponentially growing condition number in the cube of its radius, including in the actual high-angular sector; no uniform distorted inverse follows.

Derivation: [phase-space escape](../work/quartic-phase-space-escape.md) and [compact-weight domain](../work/quartic-compact-weight-domain.md).

## Normal graph and remaining decision

Compact position cutoffs are now compact maps from the actual full quartic minimal graph domain into $L^2$. A bounded-time averaged phase-space symbol exploits the invertible kinetic matrix, including its negative directions; exact polynomial quantization controls the complete Clifford remainder. Its high-frequency mass estimate is uniform on graph-bounded families. Consequently every normalized real approximate-eigenvector sequence either has a nonzero local minimal-domain eigenfunction limit or loses all mass from every bounded configuration region. This is local compactness, without a global graph-compactness or eigenvalue-absence conclusion.

Every compact approximate sequence also has graph-equivalent equivariant representatives with momentum cutoff $R^{2+o(1)}$ in support radius $R$. A positive high-frequency commutator and dyadic recurrence remove arbitrary higher-frequency graph noise. The remaining natural-scale characteristic transport remains unresolved. An exact quadratic localization identity shows why a direct unbounded multiplier is insufficient: actual graph-small perturbations have positive localized derivative energy tending to $C_*>0$, canceled by boundary stress tending to $-C_*$. Scalar IMS errors and signed net current are small, but that stress is not uniformly continuous in graph norm. Bounded mass observables remain stable.

Derivation: [local graph compactness](../work/quartic-graph-local-compactness.md), [graph regularization](../work/quartic-graph-regularization.md), and [quadratic boundary stress](../work/quartic-quadratic-localization.md).

The next work must decide exact parent eigenvectors. The new old-source mass bound directs attention to the complete complement of the high-child observation, while retaining atoms and the unknown conservative center. The physical threshold theorem separates an atom from a regular density but evaluates neither. The binary bridge now has a concrete wave-operator graph obligation. The normal route requires the actual stationary physical transfer and subsequent return, or a global real-spectrum argument on the minimal domain. Higher-rank threshold eigenvectors still require the retained-source moment gain. More local coefficients, unevaluated finite spectral sums or qualitative inverse continuity do not settle these questions.

## Publication record

All research writes are confined to this unit and temporary locations. The supplied authority remains unchanged, and the partner's local work was not used. All delegated branches finished. No unchanged numerical certificate was rerun. All 25 changed Markdown artifacts passed checks for local links and anchors, equation tags, display and environment balance, control characters, final newlines and whitespace. The final two summary edits received a targeted check with the other artifact hashes held fixed. The source-format checks do not constitute mathematical review; the new deductions await independent review beyond the focused checks recorded in their notes. The assertion remains unresolved and the exploration goal remains active.
