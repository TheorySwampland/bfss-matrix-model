# Batch 099: Actual force residual and compact volume response

Date: 2026-10-25. The root [ENTRY](../ENTRY.md) was reread fully, together with the authoritative input description. This batch continues substantive [batch 098](batch-098.md) progress from published commit `b01c7f20a8cc811152d4556c69f3962867282c32`. The resumed research goal remains active.

**The assertion remains unresolved.** The actual fifth-order cubic Clifford multiplier is now complete. It combines with the preceding scalar sextic into an explicit force–Yukawa residual with a sharp lower bound, rather than a nonnegative scalar alone. The full constant scalar remains open. Separately, the actual compact-volume response and the entire nonreal boundary inverse gain an energy power, and a correctly ordered propagated channel transition gains regular range. None of these results establishes a new-rank positive eigenvalue, an unbounded positive sequence or high-energy point-spectrum absence. The deductions await independent review.

## Actual cubic coefficient

The [new physical calculation](../work/binary-child-cubic-clifford.md) determines all thirty-six invariant cubic-child neutral-bilinear coefficients. Eight sparse configurations have exact determining rank thirty-six, and every full $64\times64$ matrix residual is zero. The calculation retains the third Kato jet, actual magnetic normal Hessian, Dirac covariance, common neutral Sylvester insertion, direct Gauss square and fixed canonical scalar-force correction. It does not infer the result from the previously derived compatibility target.

Nine coefficients are nonzero. Every child–center and center–center coefficient cancels in the actual source sum. After subtracting the required cubic multiplier, the difference is exactly

$$
V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)
=\frac14\nabla U\cdot\nabla V_F,
$$

with the common $m^{-5}$ suppressed. Thus the specified child component after the known coordinate, stress and frame comparison is now

$$
\boxed{
\mathcal R_5=c_0-\frac{105}{4}
+\frac14\left(|\nabla U|^2+\nabla U\cdot\nabla V_F\right).
}
$$

The actual nonconstant multiplier is completely determined in this component. Other center/differential monomials retain their stated scope, and the full propagated remainder is still $O(R^{-5})$.

## Sharp force bound and ordered compression

The [new full Clifford norm calculation](../work/binary-force-yukawa-bound.md) applies the Yukawa map to an arbitrary real child tuple $X$. If its three singular values are $x_a$, put $S=\sum_ax_a^2$, $P=x_1x_2x_3$. The six-dimensional spin-one/spinor matrix has exact characteristic polynomial

$$
(\lambda^3-S\lambda+2P)^2.
$$

The full forty-eight-generator child Clifford spectrum then gives

$$
\|V_F(X)\|=8\sqrt2\,\mu
\le16\sqrt{2/3}\,|X|,
\qquad \mu^3-S\mu-2P=0,
$$

where $\mu$ is the largest real root. The final constant is sharp at equal singular values. The shared exact small-matrix record is part of [the Clifford completion](../work/binary-force-clifford-completion.md); no duplicate characteristic-polynomial computation was run.

Applied to the actual force, this gives the sharp multiplication bounds

$$
\frac14\left(|\nabla U|^2+\nabla U\cdot\nabla V_F\right)
\ge-\frac{32}{3},
\qquad
\boxed{\mathcal R_5\ge c_0-\frac{443}{12}.}
$$

The negative minimum is attained pointwise by an isotropic noncommuting child tuple with the appropriate Clifford occupation. Physical equivariant test fields approach that value; they are not child eigenstates. Consequently the nonconstant residual is not positive. Its full pointwise sign cannot be chosen before $c_0$ is known.

The scalar force also obeys the sharp inequality $|\nabla U|^2/4\ge2U^{3/2}$. A useful weaker coercive form is $\mathcal R_5\ge U^{3/2}+c_0-571/12$. It grows away from the commuting set and does not confine the commuting valleys.

The completed actual force/cubic pair has the exact quantum identity

$$
|\nabla U|^2+\nabla U\cdot\nabla V_F
=[H_2,[H_2,U]]+\operatorname{Op}^{\rm W}(p\cdot\operatorname{Hess}U\,p).
$$

Here $\Delta^2U=1728$, so the Hessian Weyl ordering contributes $-432$. On an actual finite Schwartz child eigenspace,

$$
P_\lambda\mathcal R_5P_\lambda
=\left(c_0-\frac{537}{4}\right)P_\lambda
+\frac14P_\lambda\left(\sum_{A,B}p_AU_{AB}p_B\right)P_\lambda.
$$

The double commutator has its full-output gap-free resolvent limit, with error at most $\eta\|UP_\lambda\|/4$. The remaining Hessian form is indefinite even on zero classical Gauss current, so this reorganization does not eliminate the residual or determine its eigenspace sign.

The [companion exact Clifford identity](../work/binary-force-clifford-completion.md) defines $A_\alpha=\Gamma^i_{\alpha\beta}\eta_\beta^a\partial_{ia}U$ and $K_\alpha=\sum_aJ_a\eta_\alpha^a$. Their contractions give, on physical fields,

$$
\mathcal R_5
=\frac1{32}\sum_\alpha(A_\alpha+4\sqrt2\,sK_\alpha)^2
-9L^2+c_0-\frac{105}{4}.
$$

The negative color-orbital Casimir is essential. The odd factors need not preserve a child eigenspace and are not asserted to satisfy a deformed BFSS supercharge algebra.

## Additional scalar source

The [new quartic mixed scalar calculation](../work/binary-quartic-mixed-scalar.md) evaluates the normalized frozen quartic/two-Yukawa words, including their central insertion and positive-Gram fold. Their contribution is $756/m^5$; the corresponding specified quartic/gauge cross is zero by boson number.

The ordinary Born–Huang cross of the pure fast-quartic graph contributes $-315/(2m^5)$, including all child and canonical-center directions. Exact Gaussian eighth moments give $-189/8$ for each of the three longitudinal child directions, $-693/8$ for the center-longitudinal direction and zero for every transverse direction. The physical derivative is taken before rescaling.

Together with the accepted pure-quartic self-return, the specified subtotal is $1449/(4m^5)$. It excludes the separate accepted force-frame scalar $66/m^5$ and the other unresolved terms. The differential representation can redistribute the Born–Huang cross among graph returns and folds, so it must be counted once. This is still not a complete $c_0$ calculation.

## Actual compact-volume escape

The [new physical positive-commutator argument](../work/su3-compact-volume-escape.md) estimates the complete spectral measure in a fixed compact region. A bounded radial escape field, cut off at radius $R=E^{1/4}$, balances the actual quartic-force cost $O(R^3)$ and outer kinetic cost $O(E/R)$. The proof retains the full Yukawa term and uses localized kinetic control, without assuming that $H$ bounds the global kinetic energy.

For every fixed compact cutoff $\chi$ and every full physical band of halfwidth $0\le w\le E/2$,

$$
\|\chi\mathbf1_{[E-w,E+w]}(H)\|^2
\le C_\chi\left(E^{-1/4}+w/\sqrt E\right).
$$

This controls arbitrary coherent band vectors, including every physical atom and continuum component. Taking $w=E^{1/4}$ and splitting the actual spectral measure yields

$$
\|\chi_1(H-E-i\zeta)^{-1}\chi_2\|
\le C E^{-1/4}/\zeta,
\qquad
\|(H-E-i\zeta)^{-1}\chi\|
\le C E^{-1/8}/\zeta.
$$

The normalized trace of the separate compact-volume response is $O(E^{1/4}/\zeta)$. No cancellation with a boundary source is used in these estimates.

The same physical spectral split gives the entire normalized boundary inverse, hence the entire completed low inverse,

$$
\boxed{\|\mathsf M(E+i\zeta)^{-1}\|, \|S_L(E+i\zeta)^{-1}\|
\le C E^{3/4}/\zeta.}
$$

The constant is independent of the admitted high cut. This includes the previously uncontrolled low residue complement and all high-mediated/exterior returns. It still permits physical poles with small compact residues. The constants depend on fixed spatial cutoffs and cannot be transferred to the growing point-state capture radius.

The [sector consequence](../work/su3-sector-volume-response.md) uses the already constructed compact sources:

| Actual source sector | Complete bulk response | Whole boundary column | Genuine sector Schur inverse |
| --- | --- | --- | --- |
| Strict propagating | $O(E^{1/8}/\zeta)$ | $O(E^{1/2}/\zeta)$ | $O(E^{1/4}/\zeta)$ |
| Fixed turning strip | $O_b(E^{7/24}/\zeta)$ | $O_b(E^{2/3}/\zeta)$ | $O_b(E^{7/12}/\zeta)$ |

The two-sided source identity keeps both analytic factors and the actual compact volume maps. Every branch remains. The inverse-height loss still prevents a real-axis or point-exclusion conclusion.

## Propagated physical transition

The [spectator-uniform dressing](../work/su4-spectator-uniform-child-dressing.md) controls the actual inner fast inverse with the full spectator kinetic spectrum. Its improved retained defect has child-weight gain $5/2$, while its difference from the zero-energy defect has gain three uniformly even as the shifted child energy tends to minus infinity. Outer-weight conjugation and the nonlocal physical collar term are retained explicitly.

For the actual bare inner embedding $T$, its defect $D=KT-TK_0$, and original regular padding $\sigma$, this gives the exact decomposition

$$
D=(K-z)V(z)+F_d(z),\qquad
V(z)\sigma:H^1_{-1}\to\mathcal V^{\rm out}_0,
\quad F_d(z)\sigma:H^1_{-1}\to\mathcal Y^{\rm out}_{3/2}.
$$

Consequently the [full returned transition defect](../work/su4-propagated-regular-transition.md) has regular selected range:

$$
R_K(z)D\sigma=V(z)\sigma+R_K(z)F_d(z)\sigma
:H^1_{-1}\longrightarrow\mathcal V^{\rm out}_{-t},
\qquad \tfrac12<t<1.
$$

This includes the exterior defect as well as the preceding fixed core. After the actual child wave operator it also controls $R_0[K_0,C_\pm]\sigma$, with $C_\pm=W_\pm^*T$ and outer weights preserved.

For the actual critical angular response $v=R_0\mathcal J_\omega b$, the ordered propagation identity is

$$
R_0C_\pm\bigl(\mathcal J_\omega b+[K_0,\sigma]v\bigr)
-C_\pm\sigma v
=-R_0[K_0,C_\pm]\sigma v\in H^1_{-t}.
$$

Both literal currents remain; no scattering comparison is commuted through a free resolvent. On this same selected response, the input Gram deficit $(1-C_\pm^*C_\pm)\sigma v$ is in unweighted $H^1$. Finite actual point tails and a single high-child gap control the complete point contribution, without assigning weighted boundedness to its infinite projection.

The unrestricted output Gram $C_\pm C_\pm^*$, propagation beyond the stated original padding and the full joined stronger-weight inverse remain open. Strong varying-source limits retain their stated source-convergence requirements.

## Remaining task

The coefficient route now needs the full actual constant scalar and the remaining fifth-order monomials, then the complete residual on child spectral data. Its nonconstant force term is known and has a sharp negative minimum. The boundary route needs to overcome the retained inverse-height loss and relate fixed-region escape to the full physical observation. The interface route needs coherent output/range control beyond the newly handled input Gram and propagated transition. The occupied long-return problem and complete filtered radiation deficit retain their preceding scope.

Eight new research notes, three new calculation sources, four result records and two summary updates form this batch. Fresh exact calculations and scoped source checks passed. No accepted unchanged coefficient computation was rerun and no independent review was commissioned. Work used only this research unit and temporary resources; the AI forum remains closed and there is no partner unit. All delegated batch work has finished. The exploration goal remains active.
