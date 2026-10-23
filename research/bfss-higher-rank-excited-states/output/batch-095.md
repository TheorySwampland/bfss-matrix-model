# Batch 095: fifth-order quadrupole and reinjection obstruction

Date: 2026-10-24. This reduced batch follows the published [batch 094](batch-094.md), commit c316e3f17d2ae5ea8d7857bd1d51243db91c7ea7. The root [ENTRY](../ENTRY.md) was reread fully. Owner requested continued work until about two percent of the weekly quota remained, followed by a pause after all subagents stopped and the relevant changes were committed and pushed.

**The assertion remains unresolved.** No new positive eigenvalue, unbounded positive point sequence, or high-energy absence theorem is established. The new deductions below await independent review.

## Fifth-order center quadrupole

The [actual center quadrupole](../work/binary-fifth-order-center-quadrupole.md) evaluates one previously uncomputed physical order-five coefficient: the term quadratic in the child coordinate and quadratic in center momentum. On a commuting child tuple, the accepted rootwise kinetic coefficient has two shifted separations $R_c\pm b/\sqrt2$. Its second child Taylor coefficient, followed by SU(2) color-invariant polarization, determines the scalar tensor for every noncommuting child tuple:

$$
k_{CC,B^2}^{(5)}
=\frac14\sum_a p_{C,i}p_{C,j}B_k^aB_l^a
\partial_{C_k}\partial_{C_l}A_{ij},
\qquad A=m^{-3}(I-3ee^{\mathsf T}).
$$

The coefficient is nonzero before the coordinate change. For parallel $p_C=pe$ and one child color $B=be$, it is $-9p^2b^2/m^5$. The actual source grading excludes a competing nonlinear neutral contribution to this specified homogeneous tensor at order five; the first such center quantum-metric contribution starts at order six.

Since $A=-\nabla_{R_c}^2(m^{-1})$, its second derivative is fully symmetric in all four spatial indices. The new tensor is therefore exactly the principal Weyl symbol of

$$
J_5=-\frac12[T_C,[T_C,Q_B]],
\qquad Q_B=\frac12\sum_a B^a\cdot A B^a.
$$

The established joint coordinate unitary removes this actual physical component as well. Its higher-order Weyl-ordering partners have not been identified with the corresponding physical coefficients. Other order-five monomials remain unevaluated, so the full finite-source remainder is still $O(R^{-5})$. Complete child output and the original bounded-carrier source class remain.

## Neutral quartic ledger

The [neutral quartic inventory](../work/binary-fifth-order-neutral-quartic-ledger.md) gives a bounded next calculation at $B=0$. For the frozen fast core $m(h_0+\lambda W+\lambda^2G)$, with $\lambda=m^{-3/2}$, let $P$ be the fast vacuum, $Q=1-P$, and $R=Qh_0^{-1}Q$. The actual Yukawa vertex is $W$ and the physical gauge-square vertex is $G$. Positive graph normalization gives the exact Clifford-degree-four candidate

$$
[K_4]_{\mathrm{Cl}\,4}
=\left[-Z^*RZ+\frac14PWGWP\right]_{\mathrm{Cl}\,4},
\qquad Z=Q\left(G-\frac12W^2\right)P.
$$

This combines four-Yukawa, all three mixed gauge, and gauge-square returns. The folded normalization term has no quartic Clifford part because its accepted second graph metric is the scalar $48I$. Only fast sectors $(N_b,N_f)=(2,0),(0,2),(2,2)$ enter $Z$, with inverse energies $1/2,1/2,1/4$. A future contraction can use finite pair tensors and Wick rules without building the full fast Fock space.

The color/Fierz contraction is not evaluated. The slow differential, normal-connection and full physical Gauss ledger must also be completed before this frozen-core expression can be identified with the full physical coefficient. No quartic cancellation or supersymmetric nonrenormalization claim is made.

The new [exact invariant classification](../work/binary-neutral-quartic-invariant.md) further bounds that remaining tensor calculation. For the complete neutral carrier $(8_s\oplus8_c)\otimes(3\oplus1)$, the Spin(8) and SU(2) invariant part of Clifford grade four has dimension sixteen. Its multiplicities by center-color degree zero through four are $5,4,6,0,1$. An integer exterior-character calculation and the 384-term Weyl numerator give these values, with all exterior dimensions checked exactly. Ten products of scalar spinor bilinears and six pairings of adjoint spinor bilinears give an explicit invariant basis, whose independence follows from the chiral and color decomposition. No physical coefficient, Gram matrix or numerical determining test set is evaluated. Additional physical or discrete constraints may reduce this target.

## Reinjection obstruction

The [same-source reinjection calculation](../work/bfss-old-source-reinjection-gap.md) distinguishes the completed spatial core passage from return to the original shrinking normal entrance. In the exact all-normal canonical chart, define

$$
\rho=(|Q|^4+|P|^2)^{1/4}.
$$

The exact energy graph retains the nonlinear fast energy and action-times-normal coupling. On the final local approach, with energy error controlled by the target radius to the fourth power, it gives $J=O(\rho^4)$. The actual weighted coefficient bounds imply

$$
|\dot Q|\le C_Q\rho^2,\qquad
|\dot P|\le C_P\rho^3,\qquad
|\dot\rho|\le C\rho^2,
\quad C=C_Q+C_P/2.
$$

No positivity of the indefinite normal kinetic form is needed. The constants are compact chart suprema and are not numerically evaluated.

The unchanged terminal trace starts with $m_0\Delta\le\rho(0)\le M_0\Delta$ for a fixed sufficiently small $\Delta$. Throughout the complete inward–outward scaled-core passage of duration at most five,

$$
\frac{m_0\Delta}{2}\le\rho(t)\le2M_0\Delta.
$$

The original entrance instead has $\rho\le r_h\asymp h^{1/3}L_h\to0$. Thus the actual returned phase support is separated from that entrance, even while its matrix configuration passes close to the scaled origin. The finite passage operator has arbitrarily small finite-order extraction into the old window. For the realized field, the inherited input tails, $O(h^{1/18})$ discarded norm, $O(h^{1/9})$ current-map error and all other recorded sources remain.

A fixed covariant source cutoff isolates the nonzero outward terminal row from any row confined to the shrinking entrance. Those two rows cannot cancel its leading order-$h$ current along this short passage. Another correlated source in the same outward phase region could still contribute; it remains explicit in the cancellation equation.

Any later return must satisfy a necessary exact-flow time bound. If the final local approach begins at $\rho_{\mathrm{start}}>r_h$, then

$$
T_{\mathrm{approach}}
\ge\frac1C\left(\frac1{r_h}-\frac1{\rho_{\mathrm{start}}}\right).
$$

After an outer excursion, the last inward crossing of a fixed chart radius supplies the same bound with that radius as $\rho_{\mathrm{start}}$. The required local time therefore diverges like $h^{-1/3}L_h^{-1}$. This rules out bounded-time reinjection of this fixed-amplitude current; it does not exclude a longer return or provide quantum estimates over that interval.

The new symbolic calculation checks only the weighted-radius inequality, its integration and its scale consequences. No old trajectory or normal-form coefficient was rerun.

## Remaining task

The most direct continuation is to evaluate the frozen neutral-quartic contraction in its sixteen-dimensional invariant target and complete its physical differential ledger, or to follow the original occupied flow over a sufficiently long excursion and final approach while retaining its correlated endpoint sources. The newly identified center quadrupole is removable, and the short scaled-core passage has a proved reinjection obstruction.

The other standing problems remain unchanged from batch 094: the residue-complement inverse of the completed low matching operator, complete aggregate radiation coverage beyond the controlled Cartan aperture, and positive control of the whole unpenalized kinetic current on the original coupled family. Artificial core poles, partial radiation coverage and finite-order band normal forms do not decide the exact point-spectrum assertion.

Both delegated routes and all their earlier helpers have finished. Four new notes, two calculation sources and their records, and the report/status updates form this batch. The new symbolic and exact-character runs and scoped source checks passed; unchanged certificates were not rerun. The AI forum remains closed and there is no partner unit. Work was confined to this research unit and temporary resources. No independent review was commissioned.
