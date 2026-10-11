# Exploration batch 007

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion remains unresolved.** No positive eigenvalue at a new rank, or bounded positive point spectrum at any rank, is established. The new deductions below have not been independently reviewed; the supplied papers retain their stipulated authority.

## Global high-spin energy

The full SU(3) quantum spectral bottom now has the same leading coefficient as breakup. For dominant ordinary Spin(9) weights with

$$
\lambda^{(k)}/k\longrightarrow\Lambda,
\qquad \Lambda_3>0,
$$

the actual specified Hamiltonian satisfies

$$
\boxed{
\lim_{k\to\infty}k^{-4/3}\inf\sigma(h_{3,\lambda^{(k)}})
=\lim_{k\to\infty}k^{-4/3}\inf\sigma_{\mathrm{ess}}(h_{3,\lambda^{(k)}})
=F(\Lambda_2,\Lambda_3,\Lambda_4).
}
\tag{1}
$$

Here the already determined internal classical minimum is

$$
F(u_1,u_2,u_3)=
\inf_{q_i>0}\left[
\sum_{i=1}^3\frac{u_i^2}{2q_i}+
\sum_{i<j}q_iq_j
\right].
$$

The new lower bound concerns the global operator, including the region that escaped the preceding coherent-state and vacuum-extraction estimates. See [global-high-spin-bottom.md](../work/global-high-spin-bottom.md).

On an annulus of physical radius $L$, use the exact scalar-center principal charges $Q^0_\alpha=\sqrt L E_\alpha(c)+S_\alpha$. Averaging their sixteen squares cancels the internal Gauss terms and gives the nonnegative ungauged SU(2) form. The remaining slow/fast cross term is linear in fast coordinate and momentum. Pairing creation and annihilation terms gives a form bound involving $\mathcal N_b^{1/2}$ without a vacuum constant. Consequently

$$
q_0\ge q_2^{\rm ung}+q_{\rm center}
+(1-\epsilon)L\langle H_f\rangle
-C\epsilon^{-1}L^{-2}\|\psi\|^2.
\tag{2}
$$

This estimate is uniform in occupation. The [principal square note](../work/principal-slow-fast-square.md) retains the frame convention and the nonzero cross term explicitly.

For the actual charge, first impose a scalar fast-coordinate cutoff $|t|\lesssim\sqrt M$, with $M=A(1+\overline E/L)$ and $\overline E=Ck^{4/3}$. This controls the exact moving-slice and longitudinal remainders. Only after (2) is applied is a covariant occupation projection inserted into $q_2^{\rm ung}$. It commutes with that internal form, which is nonnegative on the discarded component. No occupation projection is commuted through the full charge.

At $L\ge rk^{1/3}$, the retained angular and color shifts are $O(M)$ and $M/k\le A/k+CA/r$. The established charged internal estimate therefore retains the coefficient $F$. In the intermediate range $L\le\sqrt A\,\overline E$, the charge errors in units of $\sqrt{\overline E}$ are bounded by

$$
C\left(A^{-1/4}+\delta A^{1/4}+\sqrt A/r^2+o_k(1)\right).
$$

For larger $L$, the existing vacuum extraction is uniform. The regular three-singleton region has the exact covariant occupation constraint $\mathcal N\ge(\lambda_3-16)_+$, and the region away from commutation has a quartic lower bound. See [regular-singleton-occupation.md](../work/regular-singleton-occupation.md). Choose $A$ large, then $\delta$ small, then $r$ large enough also for $A/r\ll1$, and finally $k$ large. Invariant dyadic IMS localization combines these estimates with the completed core bound to prove (1).

## Prescribed superspin and conjugation

The sharp coefficient also holds for every prescribed exact positive superspin and canonical color-conjugation sign:

$$
\boxed{
\lim_{k\to\infty}k^{-4/3}\inf\sigma(h^+_{3,\kappa^{(k)},\chi_k})
=\lim_{k\to\infty}k^{-4/3}\tau^W_{\kappa^{(k)},\chi_k}
=F(\Lambda_2,\Lambda_3,\Lambda_4),
\qquad \chi_k\in\{\pm1\}.
}
\tag{3}
$$

The assumptions are $\kappa^{(k)}/k\to\Lambda$ and $\Lambda_3>0$; integral and half-integral sequences, and signs varying with $k$, are included. The ordinary global lower bound transfers through the exact finite Clifford factor, whose ordinary highest weights make only bounded shifts. The missing threshold upper bound is supplied by [superspin-threshold-asymptotic.md](../work/superspin-threshold-asymptotic.md).

The upper construction keeps the internal SU(2) weight within a bounded displacement of $(\kappa_2,\kappa_3,\kappa_4,0)$ and preserves the required conjugation sign. Constant gauge-singlet fermion highest vectors of weights $(2,1,1,1)$, $(3,1,0,0)$, and $(3/2,1/2,1/2,1/2)$ provide useful shifts. Their multiplicities are each one, with an exact [character certificate](../work/fermion-seed-character.py). The proposed smaller four-form seed $(1,1,1,1)$ is absent and is not used. See [superspin-parity-seed.md](../work/superspin-parity-seed.md).

When the common Spin(8) constituent has nonzero fourth coordinate, the antipodal normalizer exchanges the two constituents with opposite fourth coordinates. The pair supplies both harmonic parities. At integral fourth coordinate zero, scalar and $(3,1,0,0)$ seeds supply opposite parities. This resolves a parity restriction that ungraded common branching alone does not address. Constant seed multiplication leaves the scalar trial's leading kinetic estimate unchanged. A separately proved linear spinor multiplier provides an alternative half-integral trial, with exact pointwise norm $|Y|^2/2$.

Equations (1) and (3) imply that any high-spin subthreshold binding gap is $o(k^{4/3})$. The previously proved [eigenstate escape](../work/high-spin-eigenstate-escape.md) now applies automatically to every such superspin/conjugation subthreshold sequence: for every fixed $R,M$,

$$
\|\mathbf1_{\{|X|\le Rk^{1/3}\}}\psi_k\|
\le C_{R,M}k^{-M}.
\tag{4}
$$

These results allow a smaller binding gap and give neither its sign nor eigenstate existence. There is no uniform error rate or rate for growing $R$.

## Finite-label lower bound

The full internal SU(2) Hamiltonian now obeys the explicit bound

$$
\boxed{\mu_2\ge9\quad\Longrightarrow\quad e_2(\mu)\ge4.}
\tag{5}
$$

The [proof](../work/su2-global-occupation-bound.md) combines the exact principal-axis density, fermion occupation completion, angular Hardy term, and an invariant two-piece localization. The complementary region is bounded using its actual quartic and Yukawa terms. It does not replace an interacting complementary inverse by its unperturbed value. The [rational certificate](../work/su2_global_occupation_bound.py) checks the explicit localization and polynomial inequalities.

For the already constructed eight-charge trial's exact labels, this improves the rigorous interval to

$$
\boxed{
4\le\tau^W_{(9,9,9,0),+}
\le\frac{51534881}{1043076}
=49.4066405516\ldots.
}
\tag{6}
$$

The upper certificate remains the admitted internal $(9,9,3,0)$ three-state trial. The new lower method has a ceiling below $29.572$ even with zero localization cost and formally vanishing cone width. This is a limitation of that scalar comparison, not an upper bound on the physical threshold. A favorable SU(3) trial against a proved lower threshold remains missing.

## Weighted exact channel

The covariant fast-line extraction now has an actual weighted charge defect estimate. On a fixed intrinsic SU(3) $2+1$ tube, let $L_R$ be the dyadically localized extraction, $S_\alpha$ the physical internal-plus-free-center charge, and

$$
F_{\alpha,R}\phi=(S_\alpha L_R-L_RQ_\alpha)\phi.
$$

For a physical charge-domain vector,

$$
\boxed{
\sum_R\|\langle y\rangle F_{\alpha,R}\phi\|^2
\le C\bigl(q_3[\phi]+\|\phi\|^2\bigr).
}
\tag{7}
$$

The [derivation](../work/weighted-covariant-charge-defect.md) includes the leading noncommuting fast defect, the moving-slice remainder, derivatives of the extracting bra, cutoff commutators, and the domain extension. The large internal bracket multiplier cancels against the even extracting bra. The remaining leading error is controlled by the actual quartic potential through the inverse-radius form bound. This is a statement about the full charge, not a frozen fast approximation.

The estimate holds on the finite normalized-charge orbit of an actual positive eigenfunction. It yields one full radius power in $L^2$ for the regularized form residual. An analogous estimate holds on regular singleton charts with fixed separation constants.

The [weighted normalized-charge transfer](../work/weighted-normalized-charge-transfer.md) then proves that the extracted coefficient can be projected onto its exact slow superspin/conjugation label with errors $e_R$ satisfying both

$$
\sum_R R^2\|e_R\|^2<\infty,
\qquad
\sum_R\|\rho e_R\|^2<\infty,
\tag{8}
$$

where $\rho$ is the actual slow radius. The second estimate is necessary because normalized charges and exact superspin projection are nonlocal. It follows from free-center Fourier Hardy estimates and internal radial commutators; it is not inferred from the original annular support. Dyadic interpolation and summation give a finite first moment for the reconstructed projection error.

The fast complement and this projection error therefore cannot cause first-moment divergence. One radius power alone is insufficient for the retained coefficient. The additional argument below closes that issue at sufficiently high fixed superspin and away from a discrete threshold set. These estimates are fixed rank and fixed energy, with no high-label or rank-uniform constant claimed.

The required source weight can be sharpened when only a first center moment is sought. For $K=A-\Delta_y/2$, assume that the internal spectrum below $E+\delta$ consists of finitely many isolated eigenspaces and that $E$ is not one of those thresholds. The [fractional channel criterion](../work/fractional-channel-moment.md) proves

$$
\langle y\rangle^{3/2}(1+K)^{-1}(K-E)u\in L^2
\quad\Longrightarrow\quad
\langle y\rangle^{1/2}u\in L^2.
\tag{9}
$$

Near each open-channel energy sphere, $L^2$ integrability forces the Fourier source trace to vanish. Division by its normal coordinate maps $H^{3/2}$ to $H^{1/2}$, with no epsilon loss, by integrating the normal derivative along dilations. The closed internal complement has a uniformly smooth multiplier. This improves the previous two-power sufficient condition. It does not cover an internal threshold energy.

## Actual high-superspin moment

Let $\Pi_9$ denote the original physical internal SU(2) projection onto the full sum of ordinary types $\mu_2\ge9$, and put

$$
\Sigma_9=\sigma(H_2|_{\operatorname{Ran}\Pi_9}).
$$

The new [full-space theorem](../work/high-superspin-first-moment.md) proves

$$
\boxed{
H_3\psi=E\psi,\quad\psi\in\mathcal H^+_{3,\kappa,\chi},\quad
\kappa_3\ge13,\quad E>0,\quad E\notin\Sigma_9
\quad\Longrightarrow\quad
\int\langle X\rangle|\psi(X)|^2\,dX<\infty.
}
\tag{10}
$$

Both conjugation signs are covered. The exceptional set is discrete with finite multiplicities and no finite accumulation point. It is a sufficient conservative exclusion: some of its values need not be admitted thresholds of the chosen superspin sector.

The [internal coercivity proof](../work/high-type-channel-coercivity.md) gives closed-form inequalities

$$
T_{\rm int}+V_{4,\rm int}\le33H_2,
\qquad |B_{\rm int}|\le2\sqrt2 H_2
\quad\text{on }\operatorname{Ran}\Pi_9.
\tag{11}
$$

Together with (5), these give an internal gap of $4$ and compact resolvent on the entire reducing sum. Exact superspin $\kappa$ has ordinary total constituents with third coordinate at least $\kappa_3-2$; ordinary channel branching then forces physical internal $\mu_2\ge\kappa_3-4$. Thus the unprojected extraction and the exact slow projection lie in $\Pi_9$ when $\kappa_3\ge13$. This physical support statement is distinct from the sharper recoupled multiplicity labels used to determine thresholds.

The proof assembles one physical extraction $L$ using the exact dilation covariance of the fast section. A dyadic partition is used only for estimates. It cancels before the exact nonlocal superspin projection $P$ is applied. Applying weighted normalized-charge transfer directly to $L$ gives $\rho(P-1)L\psi\in L^2$, without commuting $P$ through a spatial cutoff.

For $K=H_2-\Delta_y/2$, set $J_0=(1+K)^{-1}P$ and $J_1=S_\alpha(1+K)^{-1}P$. Gapped projection calculus and center Fourier multiplier estimates through two derivatives show that these maps preserve the needed positive and negative center weights in internal energy graph norms. Equation (11) then controls an internal commutator or slow derivative acting on the full regularized dual test. This absorbs the leading $|y|^{-3/2}[B,B]$ fast-line defect without requiring a commutator moment of the source's discarded fast component.

The retained nondifferential defect vanishes at scalar internal blocks. Its actual moving-slice compression is therefore $O(|B_{\rm int}|/|y|^2+|y|^{-5/2})$. Its squared $3/2$-weighted norm is paid for by the internal first moment already supplied by (11). The same moment controls the slow-tube cutoff boundary $|B_{\rm int}|\asymp\delta|y|$. The discarded fast component has its previously proved first moment; on the fast cutoff boundary the quartic potential is of order $|y|^4$. Slow derivative terms are integrated onto the regularized dual test. These bounds include the actual cutoff sources and give

$$
\boxed{\langle y\rangle^{3/2}(1+K)^{-1}(K-E)PL\psi\in L^2.}
\tag{12}
$$

Applying (9) to $H_2|_{\Pi_9}$ proves the retained first center moment. Internal coercivity and the global projection error give the full slow moment. On the regular three-singleton region, ordinary rotation support forces the scalar fast-vacuum coefficient to vanish; its entire contribution is a fast complement with finite first moment. The remaining cone is controlled by its quartic lower bound. This proves (10) for the actual full eigenfunction.

The [moment equivalence](../work/eigenfunction-moment.md) and [matching identity](../work/global-matching-identity.md) now apply without an extra moment assumption in the scope of (10): separate kinetic, quartic and absolute Yukawa expectations are finite, with $\langle V_4\rangle>E/9$ and $\langle T\rangle>4E/9$. None of these conclusions proves absence or existence. Threshold energies $E\in\Sigma_9$, lower superspin, and extension to other ranks remain open.

## Positive trial evaluation

The full eight-charge trial still has no resolved finite-scale energy quotient. This batch instead supplies a nonnegative reconstruction that avoids the earlier ordered-Wick phase cancellation. For a Haar orthonormal $k$-frame $Q$ in $\mathbb C^{64}$ and a grade-$k$ fermion vector $F_k$,

$$
\mathbb E\!\left[\binom{64}{k}|\langle Q_1\wedge\cdots\wedge Q_k,F_k\rangle|^2\right]
=\|F_k\|^2.
$$

The conditional relative variance of the full norm estimator is at most $448/65$. Any one of the isotropic charges used in the trial annihilates it, so its energy numerator is half the squared norm of the adjoint charge image. That positive estimator has conditional relative variance at most $99/13$. These bounds concern fermion sampling at fixed bosonic coordinates, not total quadrature error. See [eight-charge-positive-evaluation.md](../work/eight-charge-positive-evaluation.md) and [the reconstruction proof](../work/eight-charge-slater-batch007.md).

After pairing opposite bosonic directions, a common ten-node positive Gauss–Laguerre rule integrates the norm and energy radius exactly. A usable evaluation still requires a deterministic scalar amplitude for every exterior grade, including the ninth-charge state. Squaring a noisy inner amplitude introduces bias and is not justified.

The [normal-order reduction](../work/eight-charge-normal-order.md) gives the entire finite-coupling grade-eight amplitude as one determinant, because the creator coefficients are holomorphic and their barred-coordinate derivatives vanish. Grade six has exactly one annihilator; its coefficient is at most linear in barred coordinates, giving an exact sum of six-dimensional determinants with only first coefficient derivatives. Grades four, two, zero and the full ninth-charge action remain to be implemented and integrated.

The algebraic reductions retain the actual derivatives. The first middle charge preserves a pure Gaussian, but the second can have a nonzero Plücker defect; [the exact closure certificate](../work/eight-charge-gaussian-closure.md) gives $144g^6$ in the physical SU(3) normalization. The connected cubic derivative tensor also survives, including on gauge-invariant states. It factors through a 128-component gamma-traceless vector-spinor current; the [exact certificate](../work/eight-charge-cubic-obstruction.md) verifies the identity on all 560 basis triples. Neither termwise omission supplies a valid full evaluator.

The [whole-family polynomial bound](../work/eight-charge-polynomial-bound.md) proves

$$
\langle T\rangle>13\omega,
\qquad \langle r^2\rangle<72/\omega,
\qquad \langle V\rangle>104/(3\omega^2).
$$

Together with the Yukawa norm bound, any Gaussian width beating the upper comparator in (6) must lie in $1/4<\omega<10$. The interior is unresolved. Once the missing exact integrated coefficients are available, the comparison reduces to a univariate polynomial of degree at most 24. No full-family exclusion or binding claim follows from the presently known coefficients.

## Direction and boundary

The global quantum leading coefficient (1)–(3) moves the high-spin existence question to a subleading channel effect. The finite-label threshold improvement and positive scalar-amplitude formulation provide another route, but have not produced an eigenstate. The actual first-moment theorem (10) closes the weighted source and global reconstruction problem at high SU(3) superspin away from the specified thresholds. It makes the separate-energy identities unconditional in that scope, while leaving threshold analysis and the point-spectrum question open.

The original quantifier remains every fixed $N\ge3$ and arbitrarily large exact positive eigenvalues. Even one SU(3) eigenvalue would be only an internal milestone. Noncompactness, the leading asymptotic, approximate channels, and a positive statistical estimator do not prove or refute that assertion.
