# Research batch 050

Date: 2026-10-16. The assertion that the positive point spectrum is unbounded at every fixed rank $N\ge3$ remains **unresolved**. This batch extends a compact-core physical response to shrinking positive heights, proves critical-weight threshold localization, and gives an explicit weighted point-band budget in the complete high-superspin SU(3) sum. It also establishes a full-operator local quantum gap near the recurrent torus and determines the actual central branch's returning classical geometry. None of these results produces a new parent eigenvalue or excludes every such eigenvalue. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The preceding goal turn made substantive progress and was published as [batch 049](batch-049.md). The supplied source authority and complete physical Clifford spaces remain unchanged. Each section uses the scaling convention of its linked derivation; the core and binary parameters are not implicitly identified.

## Compact response at shrinking height

In the compact-core convention, put $\varepsilon=h^{1/3}$, $E=\varepsilon^{-4}$ and $T_h=E(P_h-1)$. The exact physical identity

$$
(T_h-x)U_h=J_{\delta,h}+G_h+e_h,
\qquad \operatorname{Im}\langle J_{\delta,h},U_h\rangle\le-b<0
\tag{1}
$$

has a useful source correlation. For $R_h=(T_h-x-i\eta)^{-1}$, the negative term $-\eta\|R_hJ_{\delta,h}\|^2$ absorbs the error pairing and gives

$$
\operatorname{Im}\langle J_{\delta,h},R_hG_h\rangle
\le-b+\frac{(\eta\|U_h\|+\|e_h\|)^2}{4\eta}.
\tag{2}
$$

Thus the source error need only be $o(\sqrt\eta)$. A new terminal integral corrects the actual outgoing normal packet by one inverse radial power, without changing its positive flux or choosing a normal self-adjoint extension. For $f_x=(K-x)u_x$, it gives tails $\|1_{\rho>R}f_x\|=O(R^{-3/2})$ and $\|1_{\rho>R}Kf_x\|=O(R^{-1/2})$. The compact truncation therefore has a bounded centered graph norm. The transfer retains the full Clifford transport and every actual finite selection.

Choose source radius $R=h^{-1/48}$ and tube-entry radius $L=h^{-1/24}$. The resulting normalized physical source $g_h(x)$ is independent of $\eta$, has $\|T_hg_h\|\le C$, and remains microlocal at the shrinking core. The physical gluing error is bounded by

$$
C\left[L^{-1/2}\sqrt{1+\log(\delta/(\varepsilon L))}
\varepsilon L^{15/2}+\sqrt\varepsilon+R^{-3/2}\right].
\tag{3}
$$

Equations (1)--(3) prove, for every fixed $0<\beta<1/24$,

$$
\boxed{
\|D_{\delta,h}(T_h-x-ih^\beta)^{-1}g_h(x)\|
\ge ch^{1/6},\qquad
\|D_{\delta,h}(B_h-x-ih^\beta)^{-1}\mathbf F_h\|
\ge ch^{\beta+1/6}.
}
\tag{4}
$$

Here the second estimate concerns the actual background of the complete balanced parity/carrier frame. It follows from the full matrix Schur identity and the frame's negligible direct detector overlap; its single extra factor of $\eta$ is retained.

The exactly completed source $(T_h-x)U_h-J_{\delta,h}$ has the physical detector bound at every sufficiently small positive height, including $h^{2/3}=E^{-1/2}$. That different source contains bulk forcing through the fixed detector collar. Neither its uniform centered graph norm nor negligible direct detector overlap is proved. It therefore does not extend the compact-frame assertion (4) to that height. The present compact-source error budget has supremal exponent $1/24$, and gives no real-axis width.

Derivation: [shrinking-height correlated source](../work/shrinking-height-correlated-source.md).

## Critical threshold localization

Fix one finite sum of high ordinary SU(3) sectors with third row greater than four. At a positive admitted child threshold $\tau$, let $P_\tau$ be the true physical eigenprojection, $Q_\tau=1-P_\tau$, and $\rho=\langle X\rangle$. The actual complete pole-subtracted resolvent now satisfies

$$
\boxed{
\sup_{|z-\tau|<d,\ \operatorname{Im}z\ne0}
\|\rho^{-1}Q_\tau(H_3-z)^{-1}Q_\tau\rho^{-1}\|\le C.
}
\tag{5}
$$

The free radial kernel bound $|G(r,t)|\le2\min(r,t)$ gives an endpoint operator norm at most eight by a weighted Schur test, although its Hilbert--Schmidt integral diverges. The actual interaction then bootstraps the established stricter-weight inverse to the endpoint. Complete physical matching and the exact eigenprojection subtraction preserve this bound. No endpoint norm continuity or endpoint energy derivative is asserted.

Spectral positivity converts (5) into the spatial uncertainty estimate

$$
\boxed{
\|\chi_{\rho\le L}Q_\tau
\mathbf1_{[\tau-a,\tau+a]}(H_3)\|
\le \sqrt{2Ca}\,L.
}
\tag{6}
$$

For the exact product $K=H_3+T_y$, put $\Omega_{E,\tau}=\omega((T_y-(E-\tau))/d_0)$ with a fixed sufficiently small $d_0$. Direct integration of (5) over the outer spectrum also gives

$$
\|\chi_{\rho\le\delta R}Q_\tau\Omega_{E,\tau}
\mathbf1_{\{|K-E|\le cR^{-2}\}}\|
\le C\sqrt c\,\delta.
\tag{7}
$$

This permits arbitrary child/outer spectral correlations. The constants remain those of a fixed high ordinary child neighborhood; the estimate does not cover unrestricted low rows or give a growing-energy matching budget.

For the unrestricted SU(3) child near zero, the already established actual zero resolvent yields the analogous total-energy estimate after removing the child ground projection, with the outer energy localized near $E$. On the deep $3+1$ cone, the complete real outer interaction also satisfies

$$
\boxed{
|q_4[J\chi_{\delta,R_0}u]-k[\chi_{\delta,R_0}u]|
\le C(\delta^2+R_0^{-3})k[u],
\qquad u\perp\ker H_3.
}
\tag{8}
$$

The cutoff derivative's apparent inverse-cone-width loss is cancelled by the actual ground-reduced Hardy estimate. The right side is the full input form $k[u]$, and spatial multiplication need not preserve ground orthogonality. These results treat the entire zero-child branch and a specified positive-child branch; the full unfiltered parent source and unrestricted positive-child problem remain.

Derivation: [positive-threshold endpoint](../work/positive-threshold-endpoint-localization.md) and [deep zero-child localization](../work/deep-zero-child-localization.md).

## High-superspin point budget

On the complete positive-energy superspin sum $P_{\rm hi}=\sum_{\kappa_3>6,\chi=\pm1}P^W_{\kappa,\chi}$, every normalized charge partner has ordinary third row greater than four. Its actual $2+1$ extraction admits only SU(2) child second rows greater than two, where the child is coercive and has compact resolvent. The continuous-child coefficient vanishes exactly on this complete charge orbit. A single high ordinary vector without that orbit hypothesis would not suffice.

A threshold-uniform Fourier division estimate for every fixed $q<5/2$, the energy-adapted regularizer $(1+\Lambda+K)^{-1}$, and actual complementary reconstruction give

$$
\boxed{
\begin{aligned}
\|\rho^q\psi_E\|&\le C_q(1+E)^{q+3/2}\|\psi_E\|,\\
\operatorname{rank}P_{\rm hi}P_{\rm p}\mathbf1_{(0,\Lambda]}(H_3)
&\le C(1+\Lambda)^{180},\\
\|\rho^qP_{\rm hi}P_{\rm p}\mathbf1_{(0,\Lambda]}(H_3)\|
&\le C_q(1+\Lambda)^{q+183/2}.
\end{aligned}}
\tag{9}
$$

The count includes the entire infinite angular sum, not a preselected finite set of labels. No internal threshold spacing or positive lower energy gap is used. Under the specified dilation $X=\ell x$, $\Lambda\lesssim\ell=h^{-2/3}$, the scaled weighted projection costs at most $h^{-61}$. This is a concrete, coarse polynomial budget; it is too large to close the existing fifth-order stationary comparison by itself.

Separately, the unrestricted actual SU(2) continuous current on a fixed zero-energy strip has time-average norm $O(T^{-1/(4s+1)})$ for every $s>1$. A second result gives a finite compact-source certificate on any fixed positive window:

$$
\|\mathcal T_T(P_WP_cK_\eta P_cP_W)\|
\le\epsilon_{\rm core}
+S_F\sqrt{U(\delta)+4/(T^2\delta^2)}.
\tag{10}
$$

Here $U$ requires actual source spectral concentrations, certified using compact-domain sums and separately supplied true point weights. Those data have not been evaluated. Neither result supplies a polynomial growing-energy rate for the unrestricted continuous-child average; the exact high-superspin admission makes that rate unnecessary only for (9).

Derivation: [high-superspin budget](../work/high-superspin-point-band-budget.md), [zero current average](../work/su2-zero-current-average.md), and [current window certificate](../work/su2-current-window-certificate.md).

## Actual filtered background

Real filtering of the same complete compact frame gives an explicit distinction between a compressed-background pole and physical point spectrum. For an old normalized odd column $g$, mean $m$ and variance $s^2>0$, the new odd column $f=(H-m)g/s$ has an actual background satisfying

$$
B_{\rm new}g=mg,\qquad
\langle g,F_{\rm new}\rangle=s.
\tag{11}
$$

The old column is orthogonal to the entire filtered frame. Thus this is a compact source-visible background eigenvector, while the local physical Hamiltonian $H$ is unchanged. If $a=\|P_H(\{m\})g\|^2<1$, the exact new source atom has weight $s^2/(1-a)$. In the actual two-vector-complement $C$, the remaining source measure obeys

$$
\mu_C(\{m\})=\frac{s^2a}{1-a},\qquad
a\le\frac{\|v\|^2}{s^2+\|v\|^2}.
\tag{12}
$$

The newly higher-prepared family has a controlled normal limit for this bound; no fourth centered moment is assigned to the earlier unmodified preparation.

For the general real filter $f_t=(H-t)g/\sqrt{s^2+(m-t)^2}$, spectral calculus evaluates the actual Feshbach function at the filter energy:

$$
\mathcal F_t(t+i0)=\frac{s^2+(m-t)^2}{m-t}
\quad(t\ne m).
\tag{13}
$$

The limiting absorption there is zero and the conservative part is nonzero. Choosing $t=m+1$ preserves the accepted fixed-height physical and background response, yet gives exactly $\mathcal F_t(t+i0)=-(s^2+1)$. Choosing $t=m$ produces the background pole instead. Both parity poles and the exact cancellation in the original background are retained. These actual BFSS profile choices rule out inferring a radiating conservative zero from fixed-height brightness or a polynomial filter sign change.

Derivation: [real filter background pole](../work/real-filter-background-pole.md).

## Binary response at positive height

The same fifth-order preparation, four captured histories, original outgoing coefficient and completed defect remain fixed. Full physical finite wave propagation gives resolvent escape $C\eta^{-1}e^{-c\eta d/h}$, including closed and high components and the actual Dirichlet conormal version. Exact intertwining treats the noncompact terminal term through its future Cook comparison. The early time interval and the prepared endpoint remain explicit. In particular the entire completed source obeys

$$
\int_0^\infty\|\chi_c(H-E-i\eta)^{-1}\mathcal F^\sharp(t)\|dt
\le Ch^6\eta^{-1},\qquad
\int_0^\infty\|\chi_c\partial_E(H-E-i\eta)^{-1}\mathcal F^\sharp(t)\|dt
\le Ch^6\eta^{-2}.
\tag{14}
$$

The centered terminal birth also has the improved bound $\|(W^*F_4-I)(T_K-t)b_4\|\le Ch^6R_t^{-3}$. The companion commutator $[T_K,W^*F_4]b_4$ is still uncontrolled.

For an actual separated captured source with its momentum filter applied after its position prefilter, the free core-facing row has the sum denominator $p_r+\sqrt{2(z-b)}$, uniformly away from zero even in threshold and closed fibers. The spherical Dirichlet correction retains every angular mode. Its conormal and $h\partial_E$ graph have arbitrary prescribed powers of $h$ at every fixed polynomial height. The physical Feshbach formula still contains the full repeated-interaction term. Finite factor commutators do not prove that its unknown field stays in this outgoing class. At a retained threshold the full free inverse costs $h^{-2}$, so a global $h^{-1}$ contraction cannot be assigned to it.

A separate complete physical comparison uses the correlated global field $U_\gamma=f-(H-E-i\gamma)^{-1}r$, where $f=\chi P_5(E)$ and the same residual $r=\chi(H-E)P_5(E)$ is $O(h^6)$. Its source is $j_\chi-i\gamma f$, with the whole collar retained. The full physical trace estimate and the original incoming-coefficient normalization give

$$
\boxed{
\|\mathcal C_\Sigma(\widehat U_\gamma-\widehat f)\|
\le Ch^{11/2}/\gamma=O(h^{9/2})=o(h^{13/3})
\quad(\gamma\asymp h).
}
\tag{15}
$$

This includes all global returns and also compares to the selected exact local realization. Its real-energy residual remains $O(h^6)$; it is not the homogeneous real incoming scattering field. The real-axis normalized comparison and the integrated full wave-operator energy graph remain open.

Derivation: [finite-height escape](../work/binary-finite-height-escape.md), [outgoing free core trace](../work/binary-outgoing-free-core-trace.md), and [normalized height comparison](../work/stationary-normalized-height-comparison.md).

## Actual central continuation

The fixed-section detector's central branch lies in the exact constrained scalar subsystem

$$
H=\frac{p_x^2}{12}+\frac{p_d^2}{8}+3x^4+12x^2d^2.
\tag{16}
$$

Its true nonaxial outgoing manifold obeys the existing exact turnaround theorem: every outward signed-$d$ excursion turns and returns through $d=0$. Its large-$|d|$ commuting geometry is equilateral three-body separation, so it does not approach a binary channel within this symmetry family. The full transverse packet may leave that family; this is not a quantum confinement result.

A focused new shooting calculation selects the same outgoing-manifold section as its initial radius decreases. At energy three, the first selected excursion beyond $|d|=1$ turns near $d=-1.00751806$ and returns near time $28.8167164$. Its Weber inverse-action coordinate is approximately $5.49925$, compared with $0.48632$ at the breathing endpoint. These floating-point data are preserved and are not interval-certified. They give a branch-specific finite bridge toward smaller action, but no connection to the previously constructed unbounded-return set.

An exact equal-spin invariant extension has Hamiltonian (16) plus $3\ell^2/(4x^2)+m^2/(8d^2)$. For $\ell\ne0$, $|d|\le H/(6|\ell|)$, with an explicit return-time bound when $m=0$. Fixed original quantum labels correspond to scaled angular momenta of order $h$, so this bound is nonuniform in the high-energy limit. A second exact diagonal periodic orbit has full-period unstable multiplier

$$
\Lambda=(m_0+\sqrt{m_0^2-1})^2\simeq17.4018258914,
\qquad m_0=\sqrt2\cosh(\pi\sqrt{15}/12).
\tag{17}
$$

Its full stable section graph supplies a concrete heteroclinic test, not an established intersection. Neither the returning central trajectory nor this bounded hyperbolic target supplies an already proved radiation path.

Derivation: [central global return](../work/central-branch-global-return.md), [equal-spin reduction](../work/rotating-equal-spin-reduction.md), and [diagonal hyperbolic gate](../work/diagonal-hyperbolic-gate.md), with the new [continuation script](../work/central-branch-continuation.py) and [recorded data](../work/central-branch-continuation.json).

## Quantum gap near the recurrent torus

The exact zero-charge recurrent torus has at least five physical hyperbolic pairs. A self-adjoint twisted Hill operator, its exact Fourier Schur complement, and a positive infinite-tail bound prove Morse index two with no kernel in each unused-spatial copy. The real symplectic determinant sign then forces one simple positive reciprocal pair per copy. The physical moment constraint and its full variational lift are retained. The earlier numerical multiplier catalog is not used as a proof or rerun.

On the full 45-variable quartic operator, an invariant phase-space tube around the symmetry-saturated recurrent torus retains all ten longitudinal and 35 normal canonical pairs. A fixed Floquet frame isolates the five proved hyperbolic pairs. The bounded radial logarithmic observable on those pairs has a strictly positive uncertainty commutator; its heat representation controls the full cubic remainder and Clifford subprincipal without long-time propagation. This gives

$$
\boxed{
\|P_{h,R}v_h\|\ge\frac{ch}{\log(1/h)}\|v_h\|,
\qquad \rho_h=\varepsilon h^{1/4},\quad h=R^{-3},
}
\tag{18}
$$

for profiles confined to that phase-space tube with negligible microlocal tails, with sufficiently small fixed $\varepsilon$. In original variables the lower bound is $cR/\log R$. For arbitrary candidates in the inherited minimal domain, direct scalar Weyl cutoffs in the original variables give the precise collar alternative

$$
\boxed{
\|\chi_{\rho,h}u\|
\le C\frac{\log(1/h)}h\|P_{h,R}u\|
+C\log(1/h)\|\Gamma_{\rho,h}u\|+o(1)\|u\|.
}
\tag{19}
$$

An original residual $o(1)$ and positive inner-tube mass therefore force collar norm at least $c/\log(1/h)$. This excludes the specified tightly concentrated candidates despite their recurrent classical support. Slower concentration, the required collar mass, and distribution over many radii remain possible; no global approximate-spectrum gap is proved.

Derivation: [analytic torus instability](../work/recurrent-torus-instability.md) and [local quantum gap](../work/recurrent-torus-quantum-gap.md).

## Hybrid child row and current

A new compact local correction lifts the complete fine product $H_2+T_x+T_y$ into the actual coarse product $H_3+T_y$. On an inner annulus $L$, with spectator support $|y|\lesssim L$, its charge defect is $O(L^{-5/2})$, its form norm is $O(L^{-1})$, and its norm is $O(L^{-3/2})$. The inverse used here is a closed-range inverse of the minimal compressed charge. An interior graph lemma and finitely nested fast collars control its cokernel and trim the correction; no self-adjoint Dirichlet charge is assumed.

Assembling these corrections only where $L\gtrsim r=\langle y\rangle$, and matching the actual extractions on the comparable collar, constructs a hybrid coarse coefficient $u_o$. It agrees with the original complete $H_3$ coefficient in the deep region and satisfies

$$
\boxed{
\|r^{5/2}[(S_o-q)u_o-N_{\rm lat}]\|
\le C_M\|\psi\|,
\qquad q=\pm\sqrt E,
}
\tag{20}
$$

uniformly in the inner-to-outer scale ratio. The original radial extraction cutoffs are placed where their hybrid multipliers vanish, so $N_{\rm lat}$ retains the actual lateral collision and child-cone sources. Those sources have not been silently included in the bulk bound.

For an exact product with any complete nonnegative internal Hamiltonian and free center dimension at least nine, the actual two-column charge equation now gives

$$
\boxed{
\sum_I\bigl(\|r^{1/2}f_I\|^2+
\|r^{3/2}\nabla_yf_I\|^2\bigr)
\le C_M\sum_I\bigl(\|\langle r\rangle^{5/2}F_I\|^2
+\|f_I\|_{D(K^{1/2})}^2\bigr).
}
\tag{21}
$$

The bounded radial regularization $a_N=r^4/(1+r/N)^4$ preserves the positive centrifugal current. Its exact charge-source identity avoids differentiating $F_I$, and the whole child Hamiltonian commutes with the outer current. All child continua and thresholds remain, without an inverse threshold-distance factor. This pays the actual bulk contribution in the deep $3+1$ region.

On a common fine collar, the actual graph mismatch costs an arbitrarily small multiple of this positive cubic current plus a summable annular mass. Retaining the sign of the IMS term cancels its artificial common cutoff contribution. These local improvements still require a globally compatible principal field and the complete family of lateral and projection-switch terms before proving an SU(4) first moment.

The attempted convex Graf construction now has an explicit limitation. Smooth convex degree-five approximations of $\max(|x|^5,|y|^5)/5$ on $\mathbb R^9\oplus\mathbb R^9$ can retain exact coarse plateaus while having a negative quantum current on a compact switching-layer test. Convexity controls the Hessian but not the accompanying fourth-derivative term. An exact angular form criterion identifies the additional positivity estimate a successful plateau field must satisfy. This excludes the proposed generic smooth-maximum shortcut, not every possible matched current.

Derivation: [local coarse charge lift](../work/su4-local-coarse-charge-lift.md), [hybrid threshold row](../work/su4-hybrid-threshold-row.md), [exact-child outer current](../work/exact-child-outer-current.md), and [Graf switching obstruction](../work/graf-current-switching-obstruction.md).

## Remaining decision

The compact source now reaches some shrinking heights with a valid complete-frame graph budget, while the exact filtered examples prevent interpreting that response alone as a real conservative zero. A source-specific real response, reflected amplitude and global return still matter. The central trajectory's symmetry class is returning; a radiation argument must control the physical coupling out of it.

The high-superspin point projection has a concrete polynomial budget, and critical-weight child estimates control selected deep spectral windows. They do not yet assemble the unrestricted higher-rank first moment or decide physical point states at inherited thresholds. The binary route still needs the actual all-history outgoing propagation and real incoming normalization. The normal-domain route now has a useful quantum obstruction at the exact recurrent set, with its shrinking-tube and collar limitations explicit.

## Publication record

All research writes are confined to this unit and temporary locations. The supplied authority remains unchanged, and the partner's local work was not used. The new central-branch computation and exact coefficient evaluations are distinguished from analytic results. No unchanged numerical certificate was rerun. All delegated branches finished. All 23 changed artifacts passed publication source checks: 21 Markdown files, one new diagnostic Python source, and its recorded JSON data. Checks covered local links and anchors, equation tags, display and environment pairing, Python and JSON syntax, control characters, final newlines, and whitespace. The final summary edit received a targeted check with all other artifact hashes held fixed. These checks do not constitute mathematical review. The assertion remains unresolved and the exploration goal remains active.
