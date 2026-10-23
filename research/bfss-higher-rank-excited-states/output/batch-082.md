# Research batch 082

Date: 2026-10-23. This batch continues [batch 081](batch-081.md), published at `680140c`. The unit [ENTRY](../ENTRY.md) was read fully on continuation. The previous turn made concrete progress through that published batch. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** No eigenvalue or spectral exclusion is established here.

The new work tests three obstacles left by the preceding batch: whether incoming oscillatory flux can repair the minimal domain, whether a central fermion calculation can neglect the actual quantum normal interaction, and whether the observation route can address all sufficiently high energies. The rank-four work continues the selected interface realization through its fine opening.

## Bidirectional endpoint obstruction

The [reversed phase calculation](../work/spectator-planar-reversed-phase-separation.md) proves that the complete outgoing and incoming oscillatory cycles have a uniform normalized phase gap, even after all actual physical canonical identifications and positive quartic dilation. Their maximal scalar futures distinguish them: the outgoing orbit blows up in finite forward time, whereas its reversal has a global forward future tending to zero. An intersection would contradict uniqueness of the polynomial Hamiltonian flow.

A nonzero incoming physical seed is constructed in the unchanged representation and sign sector by reversing its scalar preparation phase while retaining the complete coefficient intertwiner. Its subsequent Clifford transport solves the original Hermitian matrix equation along the incoming branch. No Clifford antiunitary or full quantum time-reversal symmetry is assumed.

The [bidirectional endpoint form](../work/spectator-planar-bidirectional-endpoint-form.md) then constructs the actual incoming maximal-domain class and computes its complete cross Green matrix with the outgoing class:

$$
\mathfrak B(U(v_+,v_-),U(w_+,w_-))
=ih\bigl(\langle v_+,G_+w_+\rangle
-\langle v_-,G_-w_-\rangle\bigr),
\qquad G_\pm>0.
$$

The cross entries vanish by full phase separation and the controlled physical current remainders. Testing against each maximal-domain class separately forces both coefficients to vanish for a vector in the original minimal domain. Thus a standing combination with zero self current, or a reflection rule $S^*G_-S=G_+$, does not repair the endpoint. Such a rule makes only the observed finite block isotropic; it does not give zero pairing against the whole maximal domain.

Actual Green pairing with these tails defines graph-continuous observed traces $\Gamma_\pm$ on every maximal-domain vector. They vanish on the minimal domain and give a uniform lower bound for the scaled graph distance of a nonzero constructed class from that domain. An arbitrary additional continuation must cancel both observed traces separately. No complete classification of all endpoint data is claimed.

The two genuine terminal differential sources also have a positive combined Gram. Their cross source pairing tends to zero, while each diagonal stays positive. After bulk normalization, a finite bidirectional truncation still has terminal residual at least $c h\sqrt{R_0R_n}$. Cancellation of signed current cannot cancel this source norm. All conclusions retain the homogeneous quartic normal-model scope and the unproved uniform comparison to BFSS at unbounded normal scales.

## Actual normal Yukawa interaction

The [normal Yukawa variance](../work/survivor-normal-yukawa-variance.md) supplies a concrete coefficient in the nonlinear defect left by the coherent fermion theorem. At the leading binary fast fiber, with physical fast frequency $m$, it proves for every neutral fermion vector $\xi$

$$
\|V_Y(\Omega_B\otimes\Omega_F\otimes\xi)\|^2
=\frac{192}{m}\|\xi\|^2.
$$

The variance is an operator identity on the complete neutral Fock space, so no neutral polarization removes it. The finite color calculation gives the neutral adjoint-square eigenvalues $(2,2,2,6)$ and an exactly vanishing polarized contraction. Eight transverse spatial directions, sixteen spin components, the fast covariance and the Gaussian variance then fix the coefficient. The new [symbolic calculation](../work/survivor-normal-yukawa-variance.py) and [execution output](../work/survivor-normal-yukawa-variance.txt) record those exact color identities without allocating the full Fock space.

The interaction creates one fast boson and one charged fermion excitation, of total leading energy $2m$. Its first massive dressing has squared norm $48/m^3$. The isolated Yukawa Schur term is $-96/m^2$, while the purely fast bosonic quartic expectation is $42/m^2$. Neither that isolated term nor their incomplete sum is an effective potential: the same-order kinetic, density and gauge contributions remain outside this calculation.

Bounded child motion and the actual horizontal fast slice preserve the leading variance as $192/m+O(m^{-2})$. On the survivor's odd window, $m\asymp n$ and the duration is $\asymp\gamma_n^{-1}$, so the omitted normal Yukawa term has absolute source budget $\asymp(\sqrt n\gamma_n)^{-1}$ on this instantaneous product family. The classical central perturbation instead has budget $O(\gamma_n/\sqrt n)$.

This proves that the central perturbation cannot represent quantum normal fluctuations in a small absolute Duhamel estimate. It does not prove secular transition growth: fast oscillation and the small but necessary massive dressing can cancel Hamiltonian action. The next comparison must retain the complete coupled bosonic/fermionic dynamics through the long window, with every same-order term and the full state-dependent defect. No interacting finite-energy tube is constructed.

## High energy observation scale

The [high-energy return scale](../work/su3-high-energy-return-scale.md) extracts the actual derivative coefficient of order $R^{-3/2}$ from the accepted regular charge lift. It yields a unit physical packet of energy centered at $3M/4$ and support inside $B_R$, with

$$
\|(Q-\sqrt{3M/4})u_{M,R}\|\le2^{28}/R,
\qquad R\ge\max\{2^{68},M\}.
$$

The complete charge, density, fast cutoff and gauge reconstruction remain. The estimate avoids the extra $\sqrt M$ factor in the coarser graph bound; it does not assume an $L^2$ Hamiltonian residual after a second charge application.

The accepted full point capture has the admissible energy-dependent parameters

$$
R_M=2^{6015}(1+M)^4,
\qquad \kappa_M=2^{-18022}(1+M)^{-12}
$$

on $[M/2,M]$. The actual packet forces every passing localized full-resolvent norm test, or full-band residence test respectively, to satisfy

$$
\zeta_M<2^{-24004}\sqrt M(1+M)^{-16},
\qquad
T_M>2^{24003}(1+M)^{16}/\sqrt M.
$$

Under the exact core dilation $h=M^{-3/4}$, the observation radius is of order $h^{-5}$, capture of order $h^{16}$, necessary relative height at most order $h^{22}$, and required core observation time at least order $h^{-21}$. A point-capture theorem at radius $R\asymp M$ would instead yield the much smaller necessary scales $O(\kappa h^2)$ and $\Omega(h^{-1}/\kappa)$. Such a capture theorem has not been proved.

The note states one full dyadic norm criterion over every band $[2^{j-1}M_0,2^jM_0]$. Establishing its strict upper bounds would exclude the entire positive point tail at rank three and therefore give a negative answer to the original assertion. No finite collection of band estimates substitutes for that quantifier; the required upper bound remains unproved.

The independent [core resolvent floor](../work/high-energy-core-resolvent-floor.md) retains the accepted compact squeezed quasimodes in their exact physical symmetry sector. Their actual residual $Ch^{4/3}$ gives

$$
\|\chi(P_h-1-i\eta)^{-1}\chi\|
\ge(C^2h^{8/3}+\eta^2)^{-1/2}.
$$

Thus a nontrapping $h^{-1}$ loss, or any $o(h^{-4/3})$ loss, cannot extend down to relative height of order $h^{4/3}$ along the accepted sequence. In original BFSS units this is an order-one resolvent floor at a fixed absolute height, with only order-one guaranteed physical residence time. It neither establishes exact eigenstates nor rules out finer spectral resolution. Any high-energy upper estimate must retain both this core obstruction and the remote regular-packet obstruction.

## Uniform selected interface

The [positive Born threshold inverse](../work/su4-positive-born-threshold-inverse.md) proves a uniformly bounded coefficient inverse through the fine opening under the recorded conic angle bounds alone. The angle is bounded and smooth, with $|\nabla\theta|\le C\rho^{-1}$ and $|\Delta\theta|\le C\rho^{-2}$. Its derivative strength may be large, and it need not become an exact angular function outside a sphere.

The proof uses annular compactness of the rescaled actual angle, positivity and the eighteen-dimensional Hardy inequality at the scaled origin, and the specified primary exterior positive-eigenvalue absence theorem at unit energy. It gives strong and reflected continuity of the inverse through zero. The exact-zero inverse also preserves coefficient weights $|a|<8$; that stronger weight statement is not assigned to nearby positive-energy radiation.

The [nonhomogeneous interface border](../work/su4-nonhomogeneous-interface-border.md) combines this input with a new derivative-return estimate

$$
\|\mathbf1_{\rho>2R}D R_T(\zeta)w\|
\le C\bigl(|\operatorname{Re}\zeta|^{1/2}+R^{-1}\bigr).
$$

It makes the massive derivative rows norm continuous at the opening. The exact free two-slot matrix is a rotated nonnegative kinetic form plus the existing positive source mass. Hardy coercivity excludes its zero selected kernel, giving a uniform complete free comparator.

The accepted compact difference from the actual full-$H_3$ return then produces a norm-continuous preconditioned Fredholm family. One fixed reflected finite physical border gives a locally uniform selected inverse through the opening, retaining both forcing rows, every source cross term and the untouched unpenalized fine sector. This upgrades the batch-081 pointwise result without the eventual angular-homogeneity premise of the older exterior comparator.

The finite selected obstruction remains. Its coarse component has not been proved square integrable, the border is not an orthogonal physical eigenprojection, and the original global $H_4$ source network has not been placed in this realization. The full source Gram, all unpenalized kinetic incidence, both residual legs and complete $\Phi=-\Omega f$ convergence remain necessary.

## Record

The batch contains seven new research notes, one new symbolic script, its execution record, and two summary documents. The new finite color calculation completed in one short execution using `uv run --with sympy`; its exact adjoint-square and polarized-contraction assertions passed. No old trajectory, coefficient certificate or numerical computation was rerun. The additional fast quartic coefficient follows analytically from the same color trace and the Gaussian covariance.

All research notes retain their authors' scoped source checks. The root note and new script received their own format/link and syntax checks; its added quartic paragraph was checked only at the changed scope. The two rank-four notes record the primary theorem and the exterior-regularity hypothesis used in their new comparison. The new report and changed status text receive scoped source checks. These checks are not an independent mathematical audit; the new deductions await independent review.

All six delegated agents, including their three supporting descendants, have finished. No computational process remains. Only this unit and temporary locations were used for research writes. Concurrent changes in other units are excluded from this batch; no forum or partner input was used.

The strongest next targets are an actual upper estimate with the full high-energy quantifier or a substantially improved point-capture radius, a complete bosonic/fermionic dynamical dressing on the long survivor window, and the global physical source/kernel identification for the selected interface. The simple reflected repair of the oscillatory endpoint is now excluded. The original assertion remains unresolved and the exploration goal remains active.
