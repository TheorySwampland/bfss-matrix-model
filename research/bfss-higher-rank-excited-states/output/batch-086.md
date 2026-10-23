# Research batch 086

Date: 2026-10-23. This batch continues [batch 085](batch-085.md), published at `4fea7bc`. The unit [ENTRY](../ENTRY.md) was read fully on continuation, and the current worktree was inspected. The preceding goal turn made concrete progress through that published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No new BFSS eigenvalue or spectral exclusion is established here.

The new work connects local ingredients to the original dynamics and operator. It advances the shared global fast inverse, the original source transfer, a physical nonlinear graph, and the canonical launch of the scalar source port. The finite numerical return also motivates an exact valley theorem, which no longer depends on that trajectory computation.

## Global fast return

The [global fast inverse](../work/su3-global-fast-return.md) joins the actual binary, regular and coercive exterior rows through the original squared partition of unity. The compact physical core is fully retained. A closed positive charge form with the exact connection and coherence penalty supplies one global complementary compression; it does not require a self-adjoint first-order Dirichlet charge on each row.

With $p=1+M$, $R_0\ge2^{800}p$, and the original exterior padding, the full complementary operator satisfies

$$
D_{\mathrm f}\ge2^{-64}\bar\rho,\qquad
D_{\mathrm f}\ge2^{-66}R_0.
$$

For $\operatorname{Re}z\le M$, its physical resolvent return $\mathcal B_{\mathrm f}=W^*Q(D_{\mathrm f}-z)^{-1}QW$ has the norm bound below. The imaginary-part bound uses $0\le E\le M$ and $\zeta>0$:

$$
\boxed{\|\mathcal B_{\mathrm f}(z)\|\le2^{67}/R_0,\qquad
\zeta\,\operatorname{Im}\mathcal B_{\mathrm f}(E+i\zeta)
\le2^{134}\zeta^2R_0^{-2}.}
$$

At $R_0=2^{4830}p$ and $\zeta=2^{-19500}\sqrt M\,p^{-5}$, its contribution is below one quarter of the available linear-radius point-capture margin. This estimates one genuine summand of the full resolvent; the dressed retained summand still contains the unresolved spectral problem.

The [coherence interface](../work/su3-coherence-mass-interface.md) retains the complete inner-child space on coarse-to-regular overlaps. An actual neutral two-boson family shows that its Hilbert norm need not decay: it tends to $1/2$ on a fixed overlap. Its energy-normalized graph scale is $\sqrt{p/R}$, while the more strongly decaying nested-vacuum estimates apply only to their respective legs.

This interface is controlled through the positive coherence form. For $E_\chi=Q\Pi P$ and $G=P\Pi P$,

$$
E_\chi^*E_\chi=G-G^2\le1-G.
$$

The global fast inverse returns the auxiliary coherence mass by a factor at most $\theta\le2^{68}p/R_0$, and both mixed charge returns can be absorbed into the same positive form. Every multiplier remains inside its literal projection, with the full physical Gram retained. Global retained charge propagation, conic connection and compact-core inversion remain open; local or global fast coercivity alone does not give a high-energy resolvent upper bound.

## Exact axial valley return

The [axial valley-return theorem](../work/bfss-axial-valley-return.md) treats both transverse modes in all three commuting valleys of the exact positive-kinetic BFSS factor. It extends the earlier two-coordinate corrected-action method to the actual cubic valley term and the unequal-frequency third valley. No trajectory is integrated for this result.

Write $r>0$ for distance along a fixed commuting ray, $z$ for its two mass-orthonormal transverse coordinates, $s=\dot r$, and $e$ for the full transverse kinetic and potential energy, including $V_3$ and $V_4$. In $r\ge R\ge4E^{1/4}$, $|z|<r/4$, the exact potential gives an angular energy barrier and $\ddot r\le-r|z|^2/2$. The corrected action

$$
\mathcal J=\frac er+\frac{\dot r}{2r^2}z\cdot\dot z
$$

satisfies an exact derivative identity retaining the cubic and quartic terms. On an outward leg, concavity makes every error integrable even if the outward speed tends to zero. For entry speed $s_0>0$, put $\eta=s_0/R^2$ and

$$
\Lambda=\frac{4s_0+9\sqrt E}{R^2}+\frac{24E}{R^4}.
$$

Then $\mathcal J(t_0)e^{-\Lambda}\le\mathcal J(t)\le\mathcal J(t_0)e^\Lambda$, giving the actual excursion bound

$$
\boxed{r(t)\le\frac{(1+\eta)E}{\mathcal J(t_0)}e^\Lambda.}
$$

A transverse virial identity also bounds the outward duration. Every nonzero-transverse-energy outward leg therefore turns and returns through $r=R$ in finite time. The angular barrier prevents another exit while outside that section.

Homogeneity and the three exact zero-potential lines then classify permanent escape in this factor: $\mathcal R(t)\to\infty$ holds precisely for nonstationary free trajectories on those commuting lines. This excludes both ballistic and zero-speed permanent escape for every other trajectory in the factor. It allows unbounded successive excursions because the entry action can change at each central passage.

The theorem applies independently of the higher canonical launch correction to any nonfree exact launch that stays within this factor. It does not establish that the corrected source center enters a particular valley, reproduce the preceding numerical crossing times, or control the full physical Poisson field. The three-amplitude factor remains a scalar characteristic rather than a quantum reducing subspace.

## Dynamical launch correction

The [dynamical cubic jet](../work/bfss-axial-port-dynamical-cubic-jet.md) finds a missing term in the frozen periodic-cell reconstruction. Even at zero slow momentum, the linear Floquet column $gP_c$ differentiates through $\dot P_c=-\mathcal V_{4,y}$. In the orthogonal canonical gauge the cubic configuration correction is therefore

$$
\boxed{B_{3,b}=W_{3,b}+\psi\mathcal V_{4,y},\qquad
\psi=J_b^\dagger[(\mu+\mu^{-1})q-2g'],\qquad
\langle q\psi\rangle=0.}
$$

Here $W_3$ is the static cell response, $J_b=-\partial_t^2-2q^2$, and $\mathcal V_{4,y}=-18\mu x^2y+3y^3$. The displayed source is exactly perpendicular to $q$. A resonant cubic point transformation and its cotangent momentum change impose the orthogonal gauge canonically; this normalization differs at cubic order from setting the nonresonant Lie generators' fast means to zero.

The [new coefficient enclosure](../work/bfss-axial-dynamic-launch.md), with [source](../work/bfss-axial-dynamic-launch.py) and [record](../work/bfss-axial-dynamic-launch.json), gives

$$
-0.021395933383<\psi(0)<-0.021395933377,
$$
$$
-0.06674915736<\rho_{\mathrm{cell}}<-0.06674915724,\qquad
0.10923321754<\rho_{\mathrm{dyn}}<0.10923321766,
$$

where $\rho_{\mathrm{dyn}}=\rho_{\mathrm{cell}}-18\mu\psi(0)$. Thus the correction changes the sign of the coefficient multiplying $x^2y$. Its central position contribution vanishes at $y=0$, but its derivative changes the central momentum through

$$
p_b=\left[1-\frac{\beta x}{A}
+\frac{(\beta^2-\rho_{\mathrm{dyn}})x^2}{A^2}\right]P_c
+O_{\mathrm w}(5).
$$

The same calculation encloses the cubic shear coefficient $\sigma$ and fixes the companion shear momentum. The radial one-form and projection to the true radial turning section contribute no further central normal momentum at this weight.

One new Arb calculation used 224 bits, 28 cosine modes for each of $q$ and $q^2$, and a twelve-mode bordered polynomial guide. Explicit Fourier tails and the full differential residual give $\|C-J_bv\|_2<3.917\times10^{-12}$; the orthogonal spectral gap and a point-evaluation bound give error below $2.201\times10^{-12}$ before the displayed outward coarsening. This is coefficient certification, not agreement between truncations.

The result exposes a scope error in the earlier sixth-cell interpretation. The [cell note](../work/core-axial-sixth-cell.md), [batch 084 report](batch-084.md#static-sixth-configuration-coefficient), and status now explicitly retain the static Green formulas, decimals and analytic positive sign while withdrawing their identification with canonical $H_6$. The missing dynamical and fixed-action conversion remains open.

The preceding quadratic launch's $O(\delta^3)$ configuration, $O(\delta^4)$ momentum and conditional $O(\delta^6)$ action errors remain valid. The new coefficients lie within those omissions. No nonlinear launch ball or improved action error is certified, and the preceding finite trajectory is not rerun.

## Physical nonlinear graph

The [physical first graph](../work/survivor-physical-first-graph.md) now places the explicit first nonlinear affine dressing in the true binary normal chart. The [kinetic source calculation](../work/binary-physical-kinetic-source.md) retains the exact inverse metric, half-density, gauge connection and full coarse orbital covector. A scalar metric comparison alone would lose the needed source order; the block expansion distinguishes linear slow–normal errors from quadratic fast–fast errors.

The construction uses an open bounded-child base. In particular the child component parallel to the center is restored, giving fast frequencies $m+O_K(1)$ and retaining its $mB_e$ quadratic term. The preceding affine note's special $B_e=0$ set is not treated as an open domain for arbitrary slow coefficients. The affine low band and first graph extend with their stated order.

The Gram-normalized polynomial-Gaussian column cancels the bare $R^{-1/2}$ normal Yukawa source. Its true Kato normal-coordinate comparison costs $O_K(R^{-1})$, as does the full mixed kinetic action on a specified differential graph. After the actual fast cutoff, density and gauge reconstruction, the output lies in the full physical operator domain and satisfies

$$
\boxed{
\|H_3\mathcal J_Rf-\mathcal J_RK_Rf\|
\le C_KR^{-1}\mathfrak G_{2,R}(f).
}
$$

Here $K_R$ retains the exact child kinetic, quartic and neutral Yukawa terms, the affine fast scalar shift and the complete scaled orbital kinetic operator. The graph $\mathfrak G_{2,R}$ retains every ordered first and second child, center and scaled orbital derivative. Arbitrary neutral coefficients remain; no child spectral cutoff or bounded-spin substitution is made.

The realization is the explicit finite graph, whose affine range is $O_K(R^{-5/2})$ from the exact nonlinear band. No derivative estimate for the exact nonlinear projector is inferred from that unweighted closeness. The normal cutoff source is Gaussian-small, while ambient localization and time-frame sources are displayed separately. A bounded differential graph would give an $O_K(T/R)$ comparison before those extra costs; the exponentially long survivor window and persistent physical tube remain uncontrolled.

## Complete unpadded source transfer

The [original source constraint](../work/su4-unpadded-source-constraint.md) restores the exact massive normalization of the old child field before comparing it with the global retained coefficient. It keeps the full $M_d$, proper/probe and cut Grams, both global residuals, and the old child-pencil residual. A term $V_3\Delta_N=C_3C_3^*\Delta_N$ persists on the deep face. Moving it to the left changes the comparison principal from the modified child product to the complete unpenalized product $L=H_3+T_y$.

The [unpadded coherent transfer](../work/su4-unpadded-coherent-transfer.md) expresses the whole field difference through one actual physical extraction $E_N$, with the old massive correction $v_f$ and incoherence correction $h_N$ retained:

$$
\Theta_N=\Delta_N+v_f+h_N=U_0-E_Nu,
$$
$$
\boxed{
(L-z)\Theta_N
=C_3r_{\rm old}-E_NA r_a-E_NI_{\rm phys}r_s
-(LE_N-E_NH_4)u.
}
$$

The exact old source is $\beta=(D^{1/2}f_{\rm old},c)$, with its admitted massive graph or form-source meaning. Its residual $r_{\rm old}=\beta-C_3^*U_0$ is not set to zero by global coherence. Literal source-inclusion and extraction discrepancies remain in the companion formula, so the old and global coordinates are not silently identified.

For the proved positive-source domains, the entire retained kinetic and gate contribution has one same-side selected realization. With the established physical reference $K_A=H_4+AA^*$,

$$
R_L(z)(LE_N-E_NK_A)R_A(z)
=E_NR_A(z)-R_L(z)E_N,
$$

whose boundary value maps $\mathcal Y_{4,1}\to\mathcal V_{-1}^{y}$. The reference penalty $-E_NAA^*$ stays inside this transfer. This is a bounded selected realization of the complete propagated defect, with its reflected adjoint; it does not assert positive weight for each intermediate current or compactness.

An explicit translated family in the original finite child probe shows why source matching is necessary. It has uniformly bounded admitted negative-weight old response and exactly zero global field and residuals, yet the unpadded source has positive-dual norm at least $c_tR^{\sigma+t}$. The old source-constraint residual remains nonzero and explicit. Thus global coherence alone cannot provide a uniform positive-source bound for $e_N$.

The remaining task is the critical extension of this particular whole transfer under the coupled original source equations. The unpenalized child ground, point and continuous branches remain principal; whole $\Phi=-\Omega f$ convergence is not established by the positive-domain identity or by the individual homogeneous-neck source estimates.

## Record

This batch adds nine research notes and one new coefficient script with its JSON record. It also corrects the affected interpretation in one earlier research note and its batch report, and updates this report and the current status. The new coefficient execution completed; no trajectory, prior Fourier coefficient or earlier interval certificate was rerun. Authors checked their new sources and the affected correction. The root checked its new valley note and changed summary scopes. These source checks do not replace independent mathematical review.

A bounded online refresh included the primary [OpenAI mathematics overview](https://github.com/openai/math/blob/main/overview.tex), which still lists the all-rank threshold result and the rank-two positive-spectrum result. No new higher-rank spectral theorem was imported, and the refresh is not an exhaustive literature claim. The supplied inputs retain their assigned authority. No forum or partner communication occurred, and no other unit's research was used or staged.

The main unresolved observation step is the global retained and compact-core inverse. The source-continuation step now has a classical valley-return theorem and corrected canonical coefficients, but lacks a controlled full launch neighborhood and quantum return. The survivor route needs dynamical control beyond its physical first graph. Rank four needs the critical selected transfer under its coupled original-source equations. All new deductions await independent review. The original assertion remains unresolved and the exploration goal remains active.
