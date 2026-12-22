# Ninety-second research batch

Physics Atlas #70 remains unresolved. The unit entry was reread in full, the published batch-91 state was inspected, and the own-unit worktree was clean at continuation. This batch removes a matrix-cap dependence from the thermal gauge estimate, combines actual orbit displacement with thermal mixedness, connects intrinsic rank calibration to a genuine growing-core heat capacity, and identifies more explicit physical observables for the point and binary routes. It neither constructs an exact positive spectral atom nor excludes every original finite-mass sequence. New mathematical conclusions await independent review.

## Thermal mixedness at the actual radius

The [mixedness theorem](../work/core-thermal-mixedness-character.md) retains the orientation of a Gaussian covariance $K$ relative to the Majorana rotation $O$. With $S=I+K^2$, the exact squared spin trace and a positive determinant comparison give

$$
|\operatorname{Tr}(\rho_KU_O)|
\le
\det\!\left[I-\frac14(I-O)^TS(I-O)\right]^{1/4}
\le
\exp\!\left[-\frac1{16}\operatorname{Tr}\{S(2I-O-O^T)\}\right].
$$

No covariance/rotation commutation is assumed. For the actual gauge action $I_{16}\otimes\operatorname{Ad}_g$, an explicit group-gradient and Bochner estimate turns this into

$$
\int_{SU(N)}|\operatorname{Tr}(\rho_KU_g)|\,dg
\le e^{-\operatorname{Tr}(I+K^2)/128}.
$$

The exact native Yukawa frequency moment then gives, at the unchanged interaction time $\beta=t(N^2-1)$,

$$
\operatorname{Tr}(I+K_y^2)
\ge16(N^2-1)\operatorname{sech}^2(\sqrt2\,t|y|).
$$

Thus the original physical scalar/Yukawa phase receives the pointwise saving

$$
\exp\!\left[-\frac{N^2-1}{8}
\operatorname{sech}^2(\sqrt2\,t|y|)\right].
$$

Only a radius bound is needed for a uniform positive rate. Nearly pure frequency outliers are allowed; no maximum matrix norm is substituted for the actual total mixedness. An explicit Weyl-dimension estimate also gives extensive low-Casimir suppression for the same thermal density on a bounded radius domain.

The full physical heat application retains the original quartic and fermion times, including the complete scalar compensation for an optional harmonic reference. A proper color compression is handled by ordinary form restriction before using the full Gaussian density. The saving still decays at large $t|y|$, and its positivity does not settle the complete heat exponent.

## Joint orbit displacement and the full phase

The [displacement theorem](../work/core-orbit-displacement-phase.md) keeps the actual orbital distance in the same gauge integral. For an irreducible tuple with inertia gap $\lambda_y$, the spatial and worst-covariance factors combine as

$$
\mathcal G_{t,\ell}(y)\le J_N(2a_y+b_y),
\qquad
b_y=\frac{\ell(N^2-1)\lambda_y}{4tN\sinh\ell},
\qquad
J_N(\gamma)=\int e^{-\gamma(N^2-|\operatorname{Tr}g|^2)}\,dg.
$$

The note supplies an exact finite-rank Bessel integral, elementary finite-rank upper bounds, and the complete large-rank rate

$$
-N^{-2}\log J_N(\gamma)\longrightarrow
\mathscr I(\gamma)=
\begin{cases}
\gamma,&0\le\gamma\le1,\\
\gamma-s_\gamma/2+\tfrac12\log s_\gamma+\tfrac12,&\gamma>1,
\end{cases}
\qquad
s_\gamma=\gamma+\sqrt{\gamma(\gamma-1)}.
$$

The rate continues growing beyond the earlier moment-bound regime. Its large-coefficient growth is only logarithmic, consistent with removing one gauge-orbit dimension from the short-time spatial entropy.

The total-mixedness theorem also combines with this displacement through Hölder applied solely to the group variable:

$$
\mathcal G_{t,\ell}(y)
\le
e^{-T_y/(128p)}J_N(p'b_y)^{1/p'},
\qquad
T_y=\operatorname{Tr}(I+K_y^2),\quad p>1,\quad p'=\frac p{p-1}.
$$

There is no enlarged Yukawa time in this estimate. For fixed $0<b_y<1$, the choice $p=1/(1-b_y)$ gives the normalized lower deficit

$$
b_y+(1-b_y)\operatorname{sech}^2(\sqrt2\,t|y|)/8
$$

up to the stated large-rank error. This is a proved joint estimate; separately averaged gauge savings are not multiplied.

The genuine Gaussian well has a spectator commutant. Its exact projection correction is retained, yielding a factor $e^{4bmk}$ for active rank $m$ and spectator rank $k$. A global chord inequality extends that estimate to a tube of fixed Cartesian width about the actual orbit. This remains valid when nearby generic tuples develop arbitrarily small new inertia eigenvalues. It gives a definite gain on that specified neighborhood without claiming a global cover or an adequate total capacity.

## The actual Pauli orbit

The [Pauli displacement calculation](../work/core-pauli-displacement-correlation.md) keeps the true nonnegative ground Slater overlap and bosonic displacement in one integral. Stabilizer packing and finite Haar-volume bounds prove matching logarithmic displacement coefficients $3/8$ per $N^2$, half the dimension of the actual Pauli orbit after normalization. This replaces the earlier linear displacement debit for that concrete pointwise contribution.

There is also a useful upper comparison for the capacity problem. Positivity, exact stabilizer support and the norm of the same physical diagonal prove

$$
0\le A(y)\le k_{\rm diag}(y)J_y(s)P_H.
$$

Consequently the displacement factor $J_y(s)$ multiplies the actual thermal stabilizer trace in a justified upper bound, including a constant full-color Casimir compression and retaining the original interaction time. The lower bound remains uncompressed and pointwise. Neither a neighborhood integral nor a physical heat lower bound is inferred.

## Intrinsic calibration as a physical core capacity

The [core-resolvent bridge](../work/core-resolvent-calibration.md) makes the interior Hardy bottleneck a definite spectral observable. For a certified exterior radius $R$, put $B_R=\zeta_R\langle r\rangle^{-1}$ and remove the entire global zero projection $P_0$. Then

$$
\kappa_R
=\sup_{z>0}\|B_R(1-P_0)(H+z)^{-1}(1-P_0)B_R\|
=\left\|\int_0^\infty B_R(e^{-tH}-P_0)B_R\,dt\right\|,
$$

and a displayed IMS calculation gives

$$
\kappa_R\le a_n^{-1}
\le\gamma^{-1}+C_{\gamma,R}\kappa_R.
$$

Here $a_n$ is the actual reduced Hardy constant, and $C_{\gamma,R}$ is uniformly bounded for $R\ge1$. The needed input is an inverse-energy spectral integral or an integrable large-time heat tail.

Finite propagation then compares this global observation with the true physical Dirichlet operator on a growing ball. The relevant finite-core capacity is

$$
\mathfrak C_{R,L}(t)
=\operatorname{Tr}\left[
B_RJ_Le^{-tH_L^D}J_L^*B_R-B_RP_0B_R
\right]_+.
$$

The positive part is taken after subtracting the whole local zero operator. An explicit choice $L(t)=3R+O(\sqrt{t\log t})$ makes the propagation error integrable. The resulting theorem bounds $a_n^{-1}$ by a short-time term, $\int_T^\infty\mathfrak C_{R,L(t)}(t)\,dt$, and the complete boundary error. A single heat time or a fixed-window count does not establish this integral.

An alternative compact Birman--Schwinger operator has eigenvalue one exactly on the whole-zero channel. If its next eigenvalue has gap $g_R$, the actual whole-zero angle correction and exterior moment estimate give $a_n^{-1}\le CR^2/g_R$. Neither favorable rank growth of this gap nor a quantitative exterior onset is proved.

Finally, the original forest's all-form source gives explicit charge- and Hamiltonian-resolvent comparison errors at each positive scale. The mass term is $\alpha_N/\sigma$: it vanishes at the massive charge scale under the existing floor, but is not uniform as $\sigma\downarrow0$ at a fixed floor. The new bridge therefore connects the two physical routes without silently turning a mass-window source bound into a zero-resolvent bound.

## A multiplication source for the point response

The [point-source reduction](../work/point-resonant-multiplication-source.md) replaces the quadratic-position response by an explicit multiplication input. It consists of physical fermion bilinears and the cubic tensor $\tau_{ijk}=\langle[X_i,X_j],X_k\rangle$. Averaging the exact mixed charge/coordinate anticommutators removes the total-rotation term only after applying the complement of the whole energy atom.

For the complete sixteen-charge resonant projection $\mathscr P$, point energy $q^2$, and the explicit self-adjoint column multiplier $\mathcal V$, the result is

$$
\mathscr P(I-P_{q^2})\mathcal V\Psi
=(\sqrt H-q)^2\mathscr P(r^2/2)\Psi,
\qquad
X_{q,\delta}
=\frac{\sqrt H+q}{3q}\,
\chi_\delta(H/q^2)\mathscr P(I-P_{q^2})\mathcal V\Psi.
$$

No Spin(9)-singlet premise is made. The note retains every charge-sign sector, the separate zero-energy block and the nonzero terms that cancel at the whole point atom.

The fermion multiplication part has norm at most $96(N^2-1)/5$. The cubic part is bounded pointwise by $(\sqrt{56}/5)r\sqrt{V_B}$. This gives a specified physical weighted-potential budget, rather than an unspecified constant. The near-energy off-atom projection still permits cancellation between those terms. Its actual norm and outside-core mass remain unbounded in the required sense.

## Global capacity for the binary residue

The [binary capacity theorem](../work/binary-global-zero-capacity.md) removes the unknown finite-ball pole frame from the leading observation. If $\mathcal J_R$ restricts the entire true zero kernel and $D_R$ is the genuine physical Dirichlet operator, define

$$
\mathsf A_R=(\mathcal J_R^*D_R^{-1}\mathcal J_R)^{-1}.
$$

This is exactly the minimum charge energy of a global vector orthogonal to the whole zero kernel and equal to a prescribed zero vector outside the ball. It has a positive extension excess, an exact constrained inverse decomposition, a Dirichlet-to-Neumann curvature formula, and an explicit radial trial comparison retaining the whole matrix-valued zero density.

The complete low-pole cluster identifies this capacity with relative error $O(R^{-9})$. Consequently the energy-normalized extension excess tends to zero on that cluster: its positivity cannot supply an order-one strict pole contraction. A separate negative-energy Dirichlet-to-Neumann comparison is strict at each fixed radius, but supplies no uniform margin.

The leading invisible residue now obeys

$$
\frac{\mathcal S_R^{\rm inv}}{\sqrt R}
=k^2R^{1/2}
\|\mathsf A_R^{-1/2}\mathsf T_R^*f_R\|^2
+O(R^{-3/4}).
$$

Leading cancellation therefore requires the actual capacity observation on the right, without $k^2$, to approach $1/k$. A strict upper limit below that value would exclude cancellation. The theorem identifies this quantity without estimating its limiting coefficient. The complete source, tangential charge boundary term and raw/intrinsic lift correction remain; the existing source-error precision also remains too coarse for final matching.

## Remaining target

The thermal and orbital gains must still control the full spatial phase on every retained source patch. Their joint form and specified fixed-width neighborhoods are useful new inputs, but a strict sum of capacities below $256$ is not established.

The rank route now requires a genuine all-time, whole-zero-subtracted growing-core capacity bound or a quantitative compact spectral gap, together with exterior onset control. The point route requires the filtered multiplication response and its exterior occupation. The binary route requires a strict coefficient for the global capacity-normalized trace direction.

These are substantive physical estimates. None follows merely from document checks, a finite truncation, or positivity of an auxiliary expression. The original exact-eigenstate target, all Spin(9) sectors, both fermion parities and canonical domains remain unchanged.

## Provenance

The root and four route leads developed six derivation notes with focused helpers; every route lead and helper completed. The new external inputs are the product Gaussian spin-trace formula in [Klich, arXiv:1403.7824v2, §IV, equations (37)--(39)](https://arxiv.org/html/1403.7824#S4), and the unitary-integral normalization and free energies in [Okuyama, arXiv:1705.06542v1, equations (2.3)--(2.7) and (7.3), (7.6)--(7.8)](https://arxiv.org/pdf/1705.06542). Their exact primary-source statements were read. The new Gaussian inequality, group concentration application, BFSS phase comparison, and required Haar variational limit are derived in the linked notes.

Root read the completed derivation notes for synthesis. Only affected earlier interfaces receive forward notices. No AGENTS file was modified, AGENTS2.md was not read, and no other research unit or forum was consulted. Focused finite-Clifford algebra checks support the new formulas but are not spectral certificates or independent mathematical certification.

## Documentation check

Scoped checks passed for seven complete new Markdown files and additions to eight existing files: 63 local links to 28 targets, eighteen explicit heading anchors, 161 display pairs and 146 unique ordered equation tags. Raw UTF-8 bytes and final newlines were checked before normalizing only new prose joins. Scoped whitespace, inline/display delimiters, braces, nested environments, paired delimiter commands, table structure and command escapes passed. A missing addition sign in the core-calibration IMS estimate and a missing command escape in the binary boundary-form notation were corrected before the final pass. Every route lead and helper completed. These are document-integrity checks, not a spectral certificate or independent mathematical review; unchanged proofs were not broadly re-audited.

## Publication

Research commit [adb1752](https://github.com/TheorySwampland/bfss-matrix-model/commit/adb17520e078af466b6aee2a023f3765d4c3caa9) contains exactly fifteen designated unit files. Its staged and committed manifests and scoped whitespace checks passed. It was pushed to origin/main and verified as an ancestor of the freshly fetched remote branch; the own-unit worktree was clean before this publication record. All route leads and helpers completed. Parallel changes were preserved, and no forum publication occurred. Publication metadata is checked separately. The original existence question remains unresolved and the research goal remains active.
