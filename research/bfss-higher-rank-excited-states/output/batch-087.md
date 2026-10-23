# Research batch 087

Date: 2026-10-23. This batch continues [batch 086](batch-086.md), published at c45e9f4. The unit [ENTRY](../ENTRY.md) was read fully on continuation, and the current unit tree was clean. The preceding goal turn made concrete progress through that published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or point-spectrum exclusion is established here.

## Global retained charge feedback

The [global charge return](../work/su3-global-charge-return.md) now estimates the actual complete retained-to-fast-to-retained kernel, rather than only its inverse factor. Its [fixed-collar input](../work/su3-fixed-collar-graph.md) uses the real coercive support of the bounded fast and potential cutoff derivatives. Localization by a smooth enlarged collar gives

$$
\|\rho\eta v\|\le2^{53}\|S_3v\|+2^{110}\|v\|,
$$

so the full physical partition connection satisfies

$$
\|\Lambda v\|\le\frac{2^{175}}{R_0}
\bigl(\|v\|^2+\|\operatorname{diag}(S_3)v\|^2\bigr)^{1/2}.
$$

The fixed-gradient coefficient itself does not decay pointwise. An actual complete-child family on the potential collar proves that this inverse-radius graph power cannot be improved by the same graph alone.

Let $p=1+M$, $R_0\ge2^{800}p$, and let $q_P$ be the actual global retained charge form, including its conic connection and the fully retained compact core. In the graph $\|f\|_p^2=\|f\|^2+p^{-1}q_P[f]$, the full kernel $\mathcal K_\chi=b_\chi^*R_{\mathrm f}b_\chi$ has

$$
\boxed{
\|\mathcal K_\chi(z)\|_{p\to p^*}\le2^{370}pR_0^{-2},
\qquad
\|\partial_z\mathcal K_\chi(z)\|_{p\to p^*}
\le2^{440}pR_0^{-3}.
}
$$

These hold on one global domain for $\operatorname{Re}z\le M$, without a restriction on its imaginary part. The complete complementary Hilbert source returns with bound $2^{220}\sqrt p\,R_0^{-3/2}$; form sources retain their distinct bound. Every child branch, original source and physical Gram remains.

Combining this charge estimate with the earlier positive coherence identity yields an actual global Schur-form comparison for real $E\le M$, with $\gamma=2p$ and $G=P\Pi_\chi P$:

$$
\boxed{
\mathcal S(E)[f]\ge
\left(1-\frac{2^{372}}{R_0^2}\right)q_P[f]
-\left(E+\frac{2^{372}p}{R_0^2}\right)\|f\|^2
+\frac{\gamma}{2}\langle f,(1-G)f\rangle.
}
$$

The compact core has $P_c=1$ throughout. Thus the unresolved high-energy upper estimate now concerns the explicit coupled retained principal and its small return perturbation. The comparison does not invert that principal through its continuous spectrum or unknown positive point branches.

## Canonical sixth coefficient

The [canonical sixth calculation](../work/bfss-axial-canonical-sixth.md) completes the dynamical conversion of the static cell on the axial zero-momentum configuration plane. The [explicit action incidence](../work/bfss-axial-pure-cubic-action-incidence.md) keeps the radial and normal contributions to the canonical one-form. They contain a nonzero fourth-order action term before the higher radial compensation, so freezing the physical radial action would give an incorrect reduction.

The exact identity

$$
H_{\mathrm{can}}-\omega I
=-\langle L(X,X_t)\rangle
+\frac12\langle\|\Pi-MX_t\|_{M^{-1}}^2\rangle
$$

performs the required fixed-action subtraction. The previously missing slow-acceleration shape and the momentum defect both contribute at weight six. In the orthogonal dynamical gauge their full zero-momentum conversion is

$$
H_{6,A}(x,y,0,0)
=A^{-2}\left[
\mathcal V_{6,\mathrm{cell}}(x,y)
+\Delta\bigl(\partial_y\mathcal V_4(x,y)\bigr)^2
\right],
$$

where $\Delta=\tfrac12(\langle g^2\rangle-\langle C,J_b^\dagger C\rangle)$. This gives all four pure-configuration coefficient transformations; the old mixed-cell decimals retain their uncertified status.

On the pure cubic axis all old Green pairings cancel, leaving the new closed coefficient

$$
\boxed{
d_{\mathrm{can}}=3-\frac9\mu\langle W^2\rangle,\qquad
\frac32<d_{\mathrm{can}}<3,\qquad W'=q^2-\mu.
}
$$

A new direct positive-series calculation gives

$$
2.575222039228<d_{\mathrm{can}}<2.575222039232.
$$

The [script](../work/bfss-axial-canonical-sixth.py) and [record](../work/bfss-axial-canonical-sixth.json) use Arb at 224 bits, twelve terms for $\langle W^2\rangle$ with an explicit geometric tail, and the accepted $\mu$ enclosure. No old Green solver or trajectory is rerun. The static value near $0.1037090954$ remains a separate variational coefficient, and its note now links the new conversion.

The complete momentum-dependent sixth symbol remains uncomputed. On the actual outgoing phase port its $Q^2P^2$ terms have the same weight as this configuration term. Positive $d_{\mathrm{can}}$ supplies no turning theorem with the negative cubic kinetic term, and neither a finite launch ball nor the full quantum germ follows.

## Second physical nonlinear graph

The [weighted exact band](../work/nonlinear-affine-weighted-band.md) removes the derivative and normal-moment gap between the nonlinear affine spectral band and a true physical reconstruction. After normal dilation, the full matrix potential has a uniform quadratic lower bound and retains its positive quartic. Weighted energy identities, elliptic bootstrap and a fixed contour around the entire neutral-rank band give every fixed normal Schwartz moment and finite slow derivative. No internal neutral gap or finite oscillator cutoff is imposed.

The [second physical graph](../work/survivor-physical-second-graph.md) uses the exact band column $I$ and its actual cutoff normalization. It retains the entire physical band compression

$$
K_1=I_c^*\widetilde H I_c,
$$

including the complete child, metric, density, gauge, orbital and band-connection terms. The complementary part of the previous $R^{-1}$ source is canceled coefficient by coefficient with the nonlinear fast Sylvester inverse. Its differential reconstruction correction has size $R^{-2}$, and

$$
\boxed{
\|H_3\mathcal J_2f-\mathcal J_2K_1f\|
\le C_KR^{-2}\mathfrak G_{4,R}(f).
}
$$

Here the fourth graph retains all ordered slow and scaled orbital derivatives. The reconstruction is controlled on that graph; it is not an unrestricted bounded isometry. The child remains a quantum coordinate and kinetic operator.

Matched physical and coefficient moving frames satisfy the exact identity

$$
H_tJ_t-J_tK_t-i\dot J_t
=V_t^*(H_3\mathcal J_2-\mathcal J_2K_1)W_t.
$$

All frame generators are retained. Independently chosen localization adds its explicit commutator and moving-boundary source. Even with a bounded fourth graph, the resulting absolute majorant $r(t)^{-2}$ is not integrable along $r(t)\asymp\log t$. This identifies the next cancellation requirement without asserting that the actual residual has a nonzero lower bound.

## Coupled critical source

The [old-source graph completion](../work/su4-old-source-graph-completion.md) uses the full original pencil residual before estimating its massive proper and finite probe coordinates. The admitted physical old response, normalized fine coefficient and full source residual control $\beta_{\mathrm o}=(\mathsf D^{1/2}f_{\mathrm o},c)$ in its critical mixed Hilbert source space. After subtracting the literal residual response, the proper coefficient has two derivatives and the probe has one. No probe block is inverted and no extra spatial weight is claimed.

The [coupled fast-source gain](../work/su4-coupled-fast-source-gain.md) then uses both global source constraints:

$$
(H_4-z)u=F=A r_a+I_{\mathrm{phys}}r_s,
\qquad
u\in\mathcal D_{4,-1},\quad F\in\mathcal Y_{4,\sigma},
\quad \frac12<\sigma<1.
$$

The actual coherent fast component is the whole sum

$$
g=QUu=-R_Q^AB_A^*f+R_Q^Ad\xi-Q\eta.
$$

An a priori estimate from its physical equation gives $g\in\mathscr V_0\cap\mathcal H_{1/2}$. Neither of its two reference terms receives this gain separately. Thus its original homogeneous-neck fast current lies in $\mathcal Y_{4,3/2}$.

The original bounded-gradient kinetic gate pieces are also retained. A two-leg form-source cutoff estimate gains one weight even on these coercive supports, and nested coercive localization gives their currents weight $1+\sigma>3/2$. This includes the physical fast-cutoff and potential-gate derivative pieces; it does not include the separate nonlocal source-inclusion or cut-Gram mismatch.

These fast, kinetic gate and corresponding scalar/core source legs are compact into $\mathcal Y_{4,1}$ on the actual coupled critical graph. Their same-side strict-reference propagation, and the extracted complete-product propagation, consequently converge strongly for bounded weakly converging critical families. All source cross entries and both residuals remain.

The homogeneous retained kinetic current and its retained scalar companions remain principal. The old/global comparison and nonlocal source-inclusion mismatch also remain in the exact unpadded equation. The result removes a source-coordinate domain gap and gives compact positive propagation of specified complete legs; it does not place or select the entire $e_N$ or prove whole $\Phi=-\Omega f$ convergence.

## Original source hierarchy

The [all-order nonclosure result](../work/binary-source-all-order-nonclosure.md) treats every finite truncation of the original scalar-reference Taylor observation system. It does not add another isolated Hermite row. The exact constraints have rows

$$
\langle q_n,d\rangle+\langle r_n,c_5\rangle
=\langle g,R_{n+1}\rangle,\qquad
q_n=P_{7,n}^*g,\qquad d=Ac_5+180h^2c_7.
$$

All original cutoff derivatives, ordered potential words and complete forcing combinations remain. On the actual Gaussian plateau, $q_n/g$ is rational and has unique highest growth term

$$
\left(-\frac{h^2}{2\sigma^4}\right)^nR^{2n}.
$$

Every word containing an actual potential multiplier loses at least five growth degrees. Rational identity continuation therefore proves that $q_0,\ldots,q_N$ are independent for every finite $N$.

Consequently any finite set of constraints admits arbitrary smooth $c_5$ after choosing $d$ and $c_7$. No finite legal scalar combination can eliminate $d$ and isolate a nonzero shape observation of $c_5$. Allowing tangential differential coefficients would change the original observation algebra and introduce the actual preparation and Hamiltonian commutators; a Noetherian finite-generation argument in that enlarged algebra does not close the original source.

The infinite completion remains separate. Independence defines $T_0q_n=r_n$, but does not prove this particular operator closable or exclude vertical vectors in the completed graph. Nor do the finite constructions converge to a smooth scalar solution or a physical invisible eigenfield. The result rules out a finite algebraic shortcut while leaving the full coupled infinite hierarchy and physical forcing as the actual obligation.

## Leading radial interaction

The [one-loop radial symbol](../work/survivor-one-loop-radial-symbol.md) evaluates the primary on-shell interaction tensor on the actual two-Pauli child, including relative radial velocity. It uses the published finite-color symmetrized interaction formula at its stated first-loop scope. It does not promote an abelian nonrenormalization theorem to the noncommuting child.

For $B_3=v\sigma_3$, $B_4=d\sigma_1$, $a=\dot v$, $b=\dot d$, $s=\dot m$ and $H_{\mathrm c}=a^2+b^2+4v^2d^2$, the new exact color contraction gives

$$
\mathcal V_1=-\frac{15}{16m^7}
\bigl(\mathcal I_{\mathrm c}+4H_{\mathrm c}s^2+2s^4\bigr),
$$
$$
\mathcal I_{\mathrm c}
=2(a^4+b^4)+\frac43a^2b^2
-\frac{16}{3}v^2d^2(a^2+b^2)+32v^4d^4.
$$

Exact positive decompositions give the sharp pointwise bounds

$$
\boxed{\frac{10}{21}H_{\mathrm c}^2
\le\mathcal I_{\mathrm c}\le2H_{\mathrm c}^2.}
$$

The periodic symmetric child has $\langle\mathcal I_{\mathrm c}\rangle=10H_{\mathrm c}^2/9$. This identifies the known static Floquet coefficient within the complete leading interaction and adds its velocity incidence. The new [script](../work/survivor-one-loop-radial-symbol.py) and [record](../work/survivor-one-loop-radial-symbol.json) establish the finite polynomial identities; no earlier Floquet expansion is executed.

This is a bosonic prescribed-background coefficient. Neutral-fermion terms at the same order, higher loops, the actual nonzero survivor coupling and a uniform physical dynamical remainder remain. Its scalar positivity is not a full Clifford operator inequality. Even the formal radial backreaction differs from the prescribed exponentially slow classical center, so the coefficient cannot be used as a force theorem without the missing comparison.

## Record

This batch adds ten research notes, two new calculation scripts and their JSON records, and two summary documents. One earlier static-cell note receives a narrow forward update linking the separately derived canonical conversion; its static formulas and values are unchanged. The new Arb coefficient enclosure and exact finite-color polynomial identities completed successfully. No earlier Green solver, Floquet expansion, trajectory or interval certificate was rerun.

Authors checked their new derivations' source structure, links and calculation records. The root read all new notes, checked its own new source, and checked the changed summary scopes. These checks do not replace independent mathematical review. The primary literature used for the leading effective action and the scope of nonrenormalization is linked in the radial-symbol note; no new external higher-rank spectral theorem is assumed. No forum or partner communication occurred, and no other unit's research was used or staged.

The main observation obligation is now the outgoing and compact-core inverse of the explicit coupled retained principal. The quantum survivor still needs a source estimate that works on its actual long time scale and a persistent physical tube. Canonical momentum-dependent sixth terms or a controlled full return neighborhood remain concrete source-continuation targets. Rank four still needs the homogeneous retained transfer and nonlocal original-source matching on the coupled critical domain. All new deductions await independent review. The assertion remains unresolved and the exploration goal remains active.
