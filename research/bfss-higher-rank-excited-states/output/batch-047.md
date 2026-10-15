# Real threshold hierarchy and growing physical response

Date: 2026-10-16. Research unit: [higher-rank normalizable excited states](../ENTRY.md). The entry was reread in full before this batch. The goal remains active. **The assertion that the positive point spectrum is unbounded at every fixed $N\ge3$ remains unresolved.** This batch establishes no new-rank positive eigenvalue. The deductions below await independent mathematical review.

## Real threshold hierarchy

The actual fixed-rank deformation now has an unshifted spectral wedge. For one sufficiently small angle admissible simultaneously through a fixed rank $N$, every complete physical child spectrum satisfies

$$
\sigma(H_n(i\theta))\subset\{x+e^{-2i\theta}y:x,y\ge0\},
\qquad n\le N.
\tag{1}
$$

This is a spectral conclusion from the completed Fredholm theorem, proper-child induction and the Gaussian-tested physical resolvent identity. No unshifted numerical-range inequality is assumed. The same already fixed deformation is used at every induction step.

Write $P_n=\sigma_{\rm p}(H_n)\cap(0,\infty)$ for the genuine physical point-energy set and $T_N=\sigma_{\rm ess,F}(H_N(i\theta))\cap[0,\infty)$. The wedge prevents cancellation of nonreal child energies in a real sum. Recursive expansion of child thresholds therefore gives the exact angle-independent formula

$$
\boxed{
T_N=\{0\}\cup
\bigcup_{\substack{\ell\ge1,\ 2\le r_j<N\\\sum_jr_j\le N}}
(P_{r_1}+\cdots+P_{r_\ell}),
\qquad
\sigma(H_N(i\theta))\cap[0,\infty)=T_N\cup P_N.
}
\tag{2}
$$

No closure is appended and no normalizable zero mode is required. Singleton zero thresholds fill unused rank. Physical child eigenvalues that themselves lie at inherited thresholds are included without assigning them finite distorted Riesz spaces.

The previously established full SU(2) and SU(3) finite point counts substantially sharpen the accumulation bound. Their positive point sets are finite below every finite ceiling. Giving an atom of rank $r$ complexity $\max(r-3,0)$, every proper replacement of a varying higher-rank atom reduces total complexity by at least one. The zero-complexity sums are locally finite. Consequently $T_4$ is finite below every ceiling, and, for $N\ge4$,

$$
T_N^{(N-3)}=\varnothing,
\qquad
\bigl(T_N\cup P_N\bigr)^{(N-2)}=\varnothing,
\tag{3}
$$

where the superscript denotes successive finite real accumulation sets. This does not make every higher-rank threshold set locally finite. It does locate every possible finite accumulation in a terminating hierarchy of actual lower-rank point energies. An older two-child warning about possible SU(2) accumulation at zero is superseded by the available stronger SU(2) theorem.

The exact criterion $T_N$ bounded if and only if every proper-rank $P_m$ is bounded makes the accepted unbounded SU(2) point spectrum an unbounded threshold set at every higher rank. It supplies no normalizable parent eigenvector. The parent question still has two parts: real poles away from $T_N$, and possible physical eigenvectors on $T_N$, where the distorted operator is already non-Fredholm. Excluding off-threshold real poles alone would not settle the atlas assertion.

There is also a sufficient ordinary-sector admission theorem at inherited child thresholds. The actual tensor-product Gaussian identity makes a physical internal spectral atom survive as a distorted spectral point in its compact Spin(9) and exchange type. A compatible fixed center-angular intertwiner and the actual vacuum lift then admit its rotated ray in the parent ordinary sector. This avoids assuming a distorted child eigenvector at an essential threshold. Exact superspin still needs its separate normalized-charge transfer and continued projector.

Derivation: [physical wedge](../work/fixed-rank-physical-wedge.md), [positive threshold](../work/fixed-rank-positive-threshold.md), [threshold admission](../work/fixed-rank-threshold-admission.md), and [point-spectrum reduction](../work/positive-point-threshold-reduction.md).

## Growing normal response

The forced normal response now transfers to an explicit growing physical probe, rather than only to each fixed normal profile. Keep $E=h^{-4/3}$, $T_h=E(P_h-1)$ and a fixed nonreal original-energy offset $z$. For the outgoing maximal-domain packet, use bounded probes $a_L=\chi_Lu$, $b_L=\chi_L(K-\overline z)u$ and shell source $j_L=[K,\chi_L]u$. The latter has norm of order $\sqrt L$.

The new weighted seminorm calculation and actual graph transfer prove operator errors bounded by $C h^{1/3}(1+L^{15/2})$ for the two bounded probes, and $C h^{1/3}(1+L^{17/2})$ for the shell probe. Thus $L=h^{-\alpha}$ works for $\alpha<2/45$ in the response argument, or $\alpha<2/51$ when all three intertwining errors must vanish. At the concrete choice $L=h^{-1/30}$ the errors are $O(h^{1/12})$ and $O(h^{1/20})$.

Comparison with one fixed large detector uses only the normal $L^2$ tail and the physical resolvent norm. It requires no rate of convergence to a selected generalized normal resolvent. The exact physical conclusion is

$$
\boxed{
\|\Pi_{h,L}(T_h-z)^{-1}\widehat f_h\|
\ge c h^{1/60}=cE^{-1/80},
\qquad L=h^{-1/30}=E^{1/40}.
}
\tag{4}
$$

Here $\widehat f_h$ is the prescribed normalized compact forcing source and $\Pi_{h,L}$ projects onto the transferred shell probe. The estimate also holds uniformly under the actual finite, possibly $h$-dependent occupation/superspin/carrier selection. It concerns a physical projection, without claiming sharp configuration-annulus support after a graph-FIO transfer.

The unit-energy phase coordinates remain $Q=O(h^{3/10})$, $P_s=O(h^{3/5})$. Reaching a fixed nonzero phase-space excursion requires $L\asymp h^{-1/3}$, where the available finite normal expansion is not small. At that scale a weighted-degree-$m$ Taylor remainder has the same absolute majorant order $\epsilon^{-7/2}$ for every fixed $m>4$, with $\epsilon=h^{1/3}$. Increasing a fixed truncation order alone therefore does not provide that passage. The reflected component, real-axis width and old compact frame column remain unevaluated.

Derivation: [growing physical detector](../work/quartic-growing-physical-detector.md), [probe seminorm](../work/quartic-growing-probe-seminorm.md), and [growing profile transfer](../work/growing-tube-profile-transfer.md).

## Normal contour

A sign-adapted constant normal contour has a genuine local gain. Rotate the positive-kinetic coordinates $(s,b)$ by $e^{i\theta}$ and the negative-kinetic coordinates $(c,a)$ by $e^{-i\theta}$. Exact scalar parity splits the quartic into pure positive, pure negative and mixed degree-two parts; the mixed part remains real. On a full cone about the perpendicular minimum orbit, the resulting imaginary part satisfies

$$
-\operatorname{Im}\langle u,K_\theta u\rangle
\ge c\theta\bigl(\|D_yu\|^2+\|r^2u\|^2\bigr)
-C\theta\|u\|^2.
\tag{4a}
$$

Every normal derivative and the full Clifford matrix are retained. This is a supported normal-expression estimate, without a global transition, physical inverse or boundary-domain conclusion.

An exact turning-point construction obstructs realizing this contour through the existing physical configuration maps. At the breathing turning point, the $b$ normal position is a pure physical momentum variation: $\delta X_b=0$, $\delta P_b=-2Ab$. The energy-corrected family $X_i=x_\epsilon T_i$, $P_\alpha=-2A\epsilon b_\alpha$, with $x_\epsilon^4=A^4-2A^2\epsilon^2|b|^2/3$, has the original exact energy and zero physical gauge and rotation momenta. Its position lies exactly in the original orbit's configuration projection, while its weighted normal coordinates stay bounded and tend to nonzero $b$.

Every physical configuration map identical near that projection fixes these phase points and their cotangent fibers. Even an arbitrarily shrinking identity collar therefore cannot give uniform convergence to the proposed nontrivial normal rotation outside a fixed normal source radius. This rules out that map class, while leaving physical phase-space contours or matching at a diverging normal radius available. A controlled actual distorted inverse remains an additional requirement.

Derivation: [compact deformation obstruction](../work/quartic-compact-deformation-obstruction.md).

## Growing exterior window

The actual child window now has polynomial coordinate and derivative budgets on the entire compact-resolvent sum $\mu_2>2$. For the complete cutoff $P_\Lambda$ and $L=1+\Lambda$,

$$
\|\langle B\rangle^qP_\Lambda\|\le C_qL^q,
\qquad
\|\langle B\rangle^q\nabla_B^mP_\Lambda\|
\le C_{q,m}L^{q+2m}.
\tag{5}
$$

These are operator-norm estimates, including intermediate unprojected words. They carry no factor from the number of retained eigenstates. A complete buffered cutoff supplies high-child separation independently of spacings between retained thresholds.

The source-word bounds make the actual complementary-gap onset, smooth energy elimination and global four-weight interaction constants polynomial in the energy, complete window, designed gap and chosen exterior radius. The compact normal-form transition collar is included; its four-weight constant is not incorrectly treated as uniformly small when that collar moves. Smallness still comes from the original $5/2$ gain at a sufficiently large radius.

The free radial derivative has a uniform pointwise bound

$$
|\partial_\zeta G_\nu(\zeta;r,t)|
\le\frac4{\sqrt6}\min(r,t)^2\max(r,t),
\qquad \nu=\ell+\tfrac72,
\tag{5a}
$$

and hence a weighted $L^2$ norm at most $4R_0^{4-2q}/\sqrt{6(2q-3)(2q-4)}$ for $q>2$. There is no energy, angular-order or threshold-spacing factor in this kernel bound. The form lift has an explicit polynomial energy cost; the smoothed corrected source permits use of the sharper $L^2$ version as well.

Combining the actual inverse, reflected source derivatives, complementary source term, and four-weight interaction gives a full product budget $C_{\rm ht}$. For fixed parent angular data, a complete window $\Lambda=E_*+O(1)$, polynomially large onset and polynomially normalized compact source data, $C_{\rm ht}\le C(1+E_*)^K$ for a fixed finite $K$. The actual physical-side response obeys

$$
\sup_{0\le x\le E_*}
\|\mathcal B(x\pm i\eta)-\mathcal B^\pm(x)\|
\le C_{\rm ht}\eta.
\tag{5b}
$$

Thus any height with polynomial exponent greater than both $1/2$ and $K+\beta$ gives error $O(E_*^{-\beta})$ below the mesh scale. This does not give a small error at the particular height $cE_*^{-1/2}$: that would require a much smaller total growth budget. The source-radius dependence is real; an exactly dilated free compact source at an opening has response derivative proportional to $R_0^4$. These estimates concern the regular exterior response, before inversion of the global core matching matrix.

Derivation: [child word bound](../work/growing-child-window-word-bound.md), [uniform free derivative](../work/uniform-free-radial-derivative.md), [smooth elimination](../work/growing-energy-smooth-elimination.md), [physical source budget](../work/growing-compact-source-budget.md), and [exterior height](../work/growing-energy-exterior-height.md).

## Real spectral average

The actual interacting high-child extraction now obeys a real-energy smooth spectral-amplitude bound. For the positive compressed background $B_E$, compact complete-frame source $F_E$, exact channel extraction $\mathcal C_E$, $x\asymp E$, and a fixed smooth compactly supported window $\psi$,

$$
\left\|\mathcal C_E\psi\!\left(\frac{B_E-x}{\Delta}\right)F_E\right\|
\le C_{\psi,M}\left[e^{-cE^{3/2}}+(1+\Delta\sqrt E)^{-M}\right]\|F_E\|.
\tag{6}
$$

Every intervening lower-channel and fast-complement excursion remains in $B_E$. Finite physical wave propagation and the genuine high-child inner barrier give a wave observation delay of order $E$; Fourier decay of the energy window then proves (6). Fixed physical windows have arbitrary algebraic suppression. A Gaussian wave-frequency window improves that bound to $C(e^{-cE^{3/2}}+e^{-c\Delta^2E})\|F_E\|$.

This is a coherent spectral amplitude, not a positive channel density. The positive integrated observation is instead a long-time Abel average of the actual Schrödinger evolution. An explicit free propagation calculation gives a nonzero positive boundary intensity despite an arbitrarily long wave delay, and shows the loss of suppression at $\Delta$ or imaginary height of order $E^{-1/2}$. Thus propagation alone does not resolve the actual mesh-scale width.

The actual positive source measure has a separate discrete certificate that does reach and pass the mesh scale. Restrict the background form to vectors already in its exact selected sector and supported in a ball of radius $R$, using the Hilbert closure of that form domain. This defines a positive compact-resolvent operator $B_{E,R}$. No radial cutoff is asserted to commute with the nonlocal exact-superspin projector. The full and restricted source waves agree until the propagation front reaches the boundary.

For the positive wave-frequency Gaussian $g_{x,\Delta}$ with energy normalization $Z_{x,\Delta}\asymp\Delta$, the actual source average and discrete comparison satisfy

$$
\left\|\frac{F_E^*g_{x,\Delta}(B_E)F_E}{Z_{x,\Delta}}
-\frac{F_{E,R}^*g_{x,\Delta}(B_{E,R})F_{E,R}}{Z_{x,\Delta}}\right\|
\le\frac{4\|F_E\|^2}{Z_{x,\Delta}}
\operatorname{erfc}\!\left(\frac{\Delta(R-r_E)}{2\sqrt x}\right).
\tag{6a}
$$

Truncating the discrete sum to a specified finite Gaussian window adds an explicit positive tail bounded by $2e^{-L^2/2}F_E^*F_E/Z_{x,\Delta}$. This gives a two-sided matrix enclosure for the actual positive measure, retaining all atoms and lower channels. At resolution $\Delta=E^{-m}$, radius $R-r_E=O(E^{m+1/2}\sqrt{\log E})$ and window parameter $L=O(\sqrt{\log E})$ give any prescribed algebraic absolute accuracy. The mesh $m=1/2$ requires radius $O(E\sqrt{\log E})$.

No discrete spectral sum has been numerically evaluated. The enclosure therefore does not yet prove smallness, positivity at a prescribed energy, absence of an atom, or a nonzero decay width. It replaces an unknown exterior error with an explicit one while keeping the actual compact-domain spectral data to be determined.

Derivation: [boundary spectral average](../work/high-child-boundary-spectral-average.md) and [positive source certificate](../work/compact-source-spectral-window-certificate.md).

## Global matching

The new local-to-global work tests actual incoming channels and complete boundary returns. It does not refine the already nonzero local coefficient as a substitute for choosing the global homogeneous branch. The remaining finite test for the published local preparation is still its full Cauchy defect against the actual scattering/eigenfield range, followed by its incoming-channel component.

The actual source and channel dimensions rule out a simple shortage-of-channels argument. In the original fixed physical sector the finite preparation has dimension at most $Ch^{-2}$, while a six-shape child min–max construction gives at least $ch^{-3}$ open channels. This proves neither full rank nor failure of the actual coefficient map.

The complete physical impedance construction gives an actual unitary core return $R_i$ and an exterior contraction $R_e$ with

$$
(I-R_eR_i)a_-=T_{\rm in}\alpha,
\qquad
I-R_e^*R_e=T_{\rm out}^*T_{\rm out},
\qquad \|R_eR_i\|=1.
\tag{7}
$$

The radiation map has finite rank at fixed energy, so infinitely many complete boundary directions have unit return. A strictly contractive full-space Neumann argument cannot sum the returning histories. This does not obstruct the established finite high-boundary elimination: the actual high symbols are $R_e=R_i=-i$, so $I-R_eR_i$ has symbol $2$. The original incoming coefficient is the original extractor applied to the full solution of (7), still unevaluated.

There is a sign distinction in reversing the known local higher-pair passage. Backward evaluation of a positive-normal detector preserves that positive physical momentum. A genuine wave incoming from the same binary end has negative normal momentum and directly reaches the opposite original Cauchy row. Prescribing an outgoing amplitude instead retains the unknown global returns in (7). The selected $P004$ scalar trajectory does escape through binary ends in both time directions under the fixed lobe choice, but intermediate contact occupations below four have compact energy surfaces and need further transitions. The whole geometric and matrix history cannot be replaced by the one computed coefficient.

The packet-to-energy conversion now has a precise target. An energy-$L^2$ comparison error $C_hh^5$ and Lipschitz error constant $M_h$ give a prescribed-energy bound through a window $\delta$ only if $C_h^2h^{4/3}\ll\delta$ and $M_h\delta=o(h^{13/3})$. Equivalently, the available interval must be wide enough and $C_h^2M_h=o(h^3)$. For bounded $C_h$, an actual error derivative $O(h^4)$ would suffice, giving error $O(h^{14/3})$ at $\delta\asymp h^{2/3}$. The existing exterior response derivative, even with the new growing-window constants, is not a derivative of that comparison error. The Cook residual's first time moment diverges under the established majorant, so the time-dependent estimate does not supply it. Exact radial uncertainty also requires $\delta\gtrsim h$ for a normalized outgoing packet kept in the old bounded-spread capture class; postfiltering retains a separate spectral-mass normalization cost.

A separate exact two-energy identity closes a potential frozen-source shortcut. For the actual local field at $E_0$ and an actual scattering field at $E$, the complete closed-cut Green row equals $i(E-E_0)\langle\mathbf1_\Omega U_0,\Psi_E\rangle/h$. Its frozen boundary distribution is therefore $-i(H-E_0)\mathbf1_\Omega U_0/h$. Its positive scattering-channel spectral Gram retains a factor $(E-E_0)^2/h^2$, while its energy-diagonal closed-cut row is identically zero. Nonzero frozen averaged mass cannot by itself establish the desired moving original-cap row. That cap row has an exact decomposition into the other-cap current, original Cauchy defect and different-energy volume term, all still present in the global question.

Derivation: [source and channel dimension](../work/stationary-source-channel-dimension.md), [reverse binary geometry](../work/stationary-reverse-binary-geometry.md), [complete return](../work/stationary-reverse-port-return.md), [sharp-energy capture](../work/sharp-energy-capture-obstruction.md), and [two-energy contact row](../work/stationary-two-energy-contact-row.md).

## Tetrahedral localization

One smooth Morse–Bott multiplier now removes the internal boundary between the tetrahedral core and part of its intermediate region. With $r\asymp R$, critical-cone distance $d\le D_*\le\delta R$, and the other 35 coordinates bounded by $X\le\varepsilon R^{1/4}$, the full operator satisfies

$$
\|Du\|+R\|du\|+\sqrt R\|u\|
\le C(D_*+X+R^{-1/2})\|(K-\lambda)u\|.
\tag{8}
$$

All 45 derivatives and the full Clifford term remain. Taking $D_*=R^\beta$, $1/4<\beta<1/2$, gives a growing gap $cR^{1/2-\beta}$ with no cutoff at the old quarter-power interface. An exterior form of the same multiplier requires no upper radial cutoff. Applied to an arbitrary candidate, it forces explicit derivative mass on the outer distance, transverse or radial collars when the inner tetrahedral mass stays positive. These remaining collars are not absorbed.

The exact quartic polynomial also permits a terminating symbol-composition parametrix for high frequencies separated from the kinetic null cone. At $M\gg R^2$, the cutoff flux is bounded by $C[(\ell M)^{-1}\|(K-\lambda)u\|+R^3(\ell M^2)^{-1}\|u\|]$, with no assumed collar derivative. Potential-balanced momenta and high characteristic momenta remain.

In the latter region, exact radial Helmholtz factors in the positive $s$ and negative $c$ kinetic blocks cancel their large kinetic energies. They produce smooth compact inherited-sector perturbations with norm and full residual tending to zero but nonzero invariant cutoff flux. The full quartic and Clifford terms are controlled in the construction, rather than omitted. At collar scale $\ell=\varepsilon R^{1/4}$, the flux can grow like $R^{1/4}$ while the perturbation still tends to zero in graph norm. An invariant angular cutoff keeps the construction inside the shrinking tetrahedral angular tube at the same scale; its gradient is orthogonal to the large radial momentum, so the added commutator cost is $O(D^{-2})$ and preserves the conclusion for the actual transverse collar. These are perturbations, not normalized Weyl sequences. They prevent a universal absorption argument using only global residual, collar mass and ordinary mass defect measures.

Derivation: [localization absorption](../work/tetrahedral-localization-absorption.md) and [microlocal flux](../work/tetrahedral-microlocal-flux.md).

## Next decision

The remaining task is still to establish or exclude exact parent eigenvectors. The new results make the following directions more precise.

* Evaluate actual source data in the positive compact-domain certificate, or derive a source-specific bound that survives the complete global matching inverse. The regular exterior height budget is now available; the inverse at a conservative center is not.
* Continue the forced normal response from its explicit growing neighborhood toward a fixed physical excursion, or construct a justified phase-space contour and control its actual inverse. Existing configuration deformations cannot implement the proposed fixed-normal-radius rotation.
* Evaluate the original incoming coefficient through the actual full return, or prove the sharper stationary comparison-error derivative and trace normalization needed to reach it. More local coefficient orders, dimension counting and a frozen boundary spectral mass do not determine the chosen homogeneous branch.
* Treat threshold eigenvectors as well as off-threshold real poles. The threshold hierarchy and its finite accumulation depth are now known; unbounded inherited thresholds are not a binding mechanism.

## Publication record

All research writes are confined to this unit and temporary locations. The supplied source authority remains unchanged. The partner's local work was not used. No old numerical certificate or classical trajectory was rerun. All delegated branches finished. All 25 changed Markdown artifacts passed checks for local links and anchors, equation tags, display and environment balance, control characters, final newlines and whitespace. The final two summary edits received a targeted check with the remaining artifact hashes held fixed. This batch adds analytic derivations; source-format checks do not constitute independent mathematical review. The original assertion remains unresolved and the exploration goal remains active.
