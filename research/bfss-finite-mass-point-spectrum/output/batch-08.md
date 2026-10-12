# Eighth research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch closes the eigenstate virial argument for an actual exterior-cone Dirichlet operator, transfers internal form energy through a moving spectral tree, proves a selected-charge fast gap for ordered noncommuting blocks, and identifies the boundary defect in a supersymmetric core count. The restricted-domain result does not impose a boundary condition on the original BFSS question. New deductions await independent review.

## Target

The unchanged question asks for strictly increasing ranks and exact positive eigenvalues satisfying

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

Neither a positive spectral atom with this scaling nor global uniform exclusion has been established. All physical rotation types and both fermion parities remain in scope.

## Cone eigenstate

The preceding batch proved a continuous corrected dilation form $M$ on an unbounded separated scalar cone and the actual-eigenstate identity

$$
M[\psi]=2\varepsilon+o(N^{-1}).
$$

It did not justify the opposite one-sided virial inequality at the inner Dirichlet boundary. The [new cone proof](../work/cone-virial.md) supplies that missing step:

$$
H_{\Omega_R}\psi=\varepsilon\psi
\quad\Longrightarrow\quad M[\psi]\le0.
$$

The argument does not require a radial moment or global membership of $\psi$ in the dilation-generator domain. Put $r^2=|c|^2+|z|^2$ and $w_T=\chi(r/T)\psi$. Every missing-momentum vector field in the exact gauge-fixed kinetic metric annihilates $r$. Hence the cutoff has its ordinary flat radial commutator. Writing $\psi=J_0a+v$, the established cone estimates give $a\in H^1_0$ and finite kinetic energy for $v=Q\psi$. The vacuum dilation identity cancels its otherwise uncontrolled oscillator derivative and gives

$$
\|(H-\varepsilon)w_T\|\le CT^{-1}e_T+C_NT^{-2},
\qquad
\|A_dw_T\|\le CTe+C_N,
\qquad e_T\longrightarrow0.
$$

Both the Hamiltonian and generator domains are proved for $w_T$. For the outward isometric semigroup $V_t=e^{-itA_d}$, positivity gives

$$
q[V_tw_T]-q[w_T]-2\operatorname{Re}\langle Hw_T,(V_t-I)w_T\rangle
=q[(V_t-I)w_T]\ge0.
$$

Its derivative bounds $M[w_T]$ by twice the source-generator pairing. That pairing tends to zero, while $w_T\to\psi$ in the actual form norm. Continuity of $M$ proves the inequality. This uses no unproved normal-trace estimate or claim that $A_dw_T$ is a form test.

Combining the two signs excludes every fixed mass window $[b_-/(2N),b_+/(2N)]$, $b_->0$, for the stated exterior-cone Dirichlet family. The inherited sufficient separation is

$$
\kappa=O(N^k),\qquad R=N^p,
\qquad p>\max\left\{k+\frac{13}{3},\frac{6k+19}{5}\right\}.
$$

At $\kappa=O(N)$, $p>16/3$ suffices. These conditions concern the specified near-collinear bounded-shape cone. A localized full BFSS eigenvector has a physical source and is not automatically an eigenvector of this restricted operator.

A further Hardy estimate removes the positive lower energy endpoint. Zero extension of the slow amplitude gives

$$
\|\rho^{-1}a\|\le\frac{2\kappa\sqrt{N-1}}{9(N-1)-2}\|D_sa\|.
$$

The pointwise zeroth-order column bounds can therefore be absorbed relative to slow kinetic energy. The exact Schur error and dilation defect become $e_R\|D_sa\|^2$ and $d_R\|D_sa\|^2$, with $e_R,d_R\to0$ at fixed $N,\kappa$ and fixed upper energy. Consequently

$$
\sigma_{\mathrm p}(H_{\Omega_R})\cap[0,b/(2N)]=\varnothing
$$

for a sufficiently large radius $R(N,\kappa,b)$. The note gives explicit sufficient coefficient conditions. This endpoint extension is not assigned the same rank power as the preceding fixed-window result.

The same note obtains an additional fast-coordinate-weighted kinetic moment directly from the eigenvalue equation. With $s=|z|$,

$$
\int\rho s^2|\psi|^2<\infty,
\qquad
sp_c\psi,\ sp_z\psi,\ s\mathcal M\psi,\ V^{1/2}s\psi\in L^2.
$$

The multiplier is $\min(s,L)$, so no slow first moment is introduced. These estimates give a second cutoff implementation that retains each full fast fiber.

## Moving internal block

The earlier spectral tree preserved every color and localized an existing exterior part of a physical eigenvector with small total form cost. Its fixed-block energy estimate could not be applied directly to the moving block projectors. The [new transfer](../work/moving-block.md), using the [tree frame geometry](../work/tree-frame.md), controls that missing connection.

Let $\Pi_h(X)$ project onto the direct sum of the traceless leaf algebras, $P=I_9\otimes\Pi_h$, and $D=9(N^2-1)$. The internal distribution is affine on each fixed tree branch:

$$
D_VP=0\qquad(V\in\operatorname{Ran}P).
$$

The correct projected kinetic charge is symmetric,

$$
D_{h,\alpha}=\frac12\{c_\alpha(Pe_\mu),p_\mu\}.
$$

Allocate the entire internal-fermion component of the full curvature to $A_\alpha=D_{h,\alpha}+\Pi_h B_\alpha$, and put $R_\alpha=Q_\alpha-A_\alpha$. The averaged squares then retain two nonnegative terms. This placement avoids an error proportional to the internal radius squared times the off-block displacement squared. The remaining errors are the mixed Yukawa term and explicit derivatives of the moving projector. The latter include genuine first-order derivatives; the Gauss constraint does not simply remove them.

Those errors are controlled by the physical weighted estimate

$$
\int r^{-1}\bigl(|\nabla\phi|^2+\delta(X)^2|\phi|^2\bigr)
\le C R^{-1}q_N[\phi]+CB_N\|\phi\|^2+CR^{-3}\|\phi\|^2,
$$

for physical $\phi$ supported in $r\ge R$. Here $\delta^2$ is the quartic commutator norm and $B_N=4\sqrt{2N(N^2-1)}$. Thus no finite unweighted kinetic or radius moment is imposed.

The off-block displacement $t$ has a controlled second moment on the actual near-commuting tree partition. A bounded cutoff in $t$ retains its norm with small physical IMS cost, while the mixed Yukawa and quartic-curvature terms are bounded by that same moment. Summing every branch counts the full energy once. For a normalized massive-window eigenstate, one obtains

$$
\sum_{\text{retained branch}}q_{\mathrm{internal}}[\phi_j]
\le\varepsilon M+o(N^{-1}),
\qquad
M=\sum_j\|\phi_j\|^2,
$$

at the conservative sufficient exterior scale

$$
R\gg\tau^{-2}N^{23/2}+\tau^{-4}N^{17/2}.
$$

The retained mass differs from the already selected exterior mass by $o(1)$. This is a conditional exterior statement: no estimate here proves that a full eigenstate has mass beyond this radius.

The internal form has an exact canonical interpretation. In affine leaf coordinates $dx=J(y,z)\,dy\,dz$, the symmetric charge contains $\partial_y+\frac12\partial_y\log J$. Multiplication by $J^{1/2}$ and a leafwise constant fermion rotation turn it into the ordinary direct-sum internal BFSS charge. This statement retains all internal coordinates and fermions. Conditional internal amplitudes need not be separately gauge invariant: full gauge invariance also acts on the complementary variables. Substitution of physical internal spectral thresholds therefore requires an additional Gauss-law or channel argument.

There is an exact low-energy obstruction to recovering that constraint from energy alone. At every fixed internal rank $n\ge2$, take a physical scalar-channel packet $\Phi_L$ with energy $O_n(L^{-2})$ and axis gaps at least $cL$. If $P_a(X_e)$ are its ordered spectral projectors, put $\Xi=\sum_a h_aP_a$, with $\sum_a h_a=0$ and $\sum_a h_a^2=1$. Its real adjoint components satisfy

$$
\sum_A\Xi_A^2=1,\qquad
\sum_A|\nabla\Xi_A|^2\le\frac{2n}{c^2L^2}.
$$

The exact averaged-charge IMS identity then gives low energy for $\Xi_A\Phi_L$. Gauge covariance and Schur's lemma normalize each component into a pure adjoint gauge type with energy $O_n(L^{-2})$ and exactly zero physical gauge projection. These are actual vectors of the internal kinematic operator. They are not physical positive eigenvectors, but they show why the new internal energy estimate cannot by itself enforce the missing Gauss constraint.

## Ordered fast line

The [new frozen-charge theorem](../work/block-fast-line.md) provides a possible way to restore the block Gauss constraint after the preceding comparison. Suppose a proper block partition has spectra ordered in one axis $e$, with cross-child operator gaps at least $s>0$. Choose $u\perp e$ and a real unit spinor satisfying $\gamma^uv=v$. The exact linear fast charge, including the missing slice momentum, has a unique even Gaussian line and satisfies

$$
E_v(b)^2\ge\frac{s}{3+4\beta^2}(1-P_v(b)),
\qquad
\beta=\|\operatorname{ad}(b_u)|_{\rm off}\|/s.
$$

The blocks may be noncommuting and arbitrarily large relative to $s$. The proof uses a Spin(7) component of the actual phase-space symbol. On an oriented complex cross-block space it has the form

$$
\mathcal M=\Delta_e\otimes I_7+\sum_{a=1}^7\Delta_a\otimes J_a,
\qquad
\frac{\mathcal M+\mathcal M^*}{2}=\Delta_e\otimes I_7\ge sI,
$$

where the $\Delta_a$ are Hermitian and the $J_a$ are real skew matrices. Accretivity and an orthogonal-projection inversion formula bound the full symbol. Exact symplectic and Clifford diagonalization then give its Gaussian kernel and the gap.

The line is neutral under the central block torus and admits a smooth equivariant section. Factoring a physical slice vector through that section leaves the ordinary slow block-gauge equivariance, with no extra scalar character. This is a statement about one chosen charge; it does not create a common kernel of all sixteen charges on noncommuting backgrounds.

At an individual spectral-tree vertex, $s\asymp\tau r/N^{3/2}$ and $\|\operatorname{ad}b_u\|\le2r$ give a frozen gap at least $c\tau^3r/N^{9/2}$. Different tree vertices can use different axes, so this is not one simultaneous fast line for all terminal leaves. The first root split already supplies a proper partition with a common ordering axis. Derivatives of its moving projector and the full charge remainder still need estimates before actual eigenstate norm can be placed on this line.

## Core boundary

The [local 256th-level criterion](../work/core-separation.md) would force massive-window eigenstates out of a natural-scale core if the required ordinary Dirichlet count were known. The [new boundary calculation](../work/core-count.md) proves why a direct supersymmetric completion does not supply that count.

For any real unit charge on a physical ball, set $A=Q_{\min}$, with domain $H^1_0(B_R)^{SU(N)}$. Then

$$
H_D=A^*A>0,
\qquad
\dim\ker A^*=\infty,
\qquad
AA^*=0_{\ker A^*}\oplus VH_DV^*.
$$

The infinite kernel survives the gauge constraint. The proof applies the ambient elliptic Calderón projection to high tangential-frequency, gauge-equivariant data supported over a regular $PSU(N)$ slice. Its principal symbol has positive rank on horizontal covectors, so its physical boundary range is infinite dimensional. Those traces extend to physical maximal-domain charge solutions on the ball.

Thus the partner heat operator is not trace class. Removing finitely many zero modes leaves the defect infinite; removing the whole kernel recovers exactly the unknown positive Dirichlet count. This does not show that the desired 256th-level bound is false.

For an actual Dirichlet eigenvector, the exact boundary trace is

$$
\gamma(Q_\alpha u)=-ic_\alpha(\nu)\partial_\nu u,
\qquad
\|\gamma(Q_\alpha u)\|^2=\frac12\|\partial_\nu u\|^2.
$$

No nonzero Dirichlet eigenvector has a superpartner in the same Dirichlet form domain. Green's identity makes the resulting spectral defect explicit:

$$
(E_i-E_j)\langle u_i,Q_\alpha u_j\rangle
=\frac i2\int_{\partial B_R}
(\partial_\nu u_i)^*c_\alpha(\nu)\partial_\nu u_j\,dS.
$$

The available pointwise Yukawa bound and Rellich identity bound the normalized partner trace by $2/R+3B_N/E$, where $B_N=4\sqrt{2N(N^2-1)}$. This upper bound grows as $N^{5/2}$ in the massive window. Boundary suppression requires further dynamical information.

Averaging over a natural-width radius interval improves the pressure for any fixed number $J$ of already low Dirichlet levels. There is one radius, common to all sixteen charges, with

$$
\sum_{j\le J}\|\partial_\nu u_j(R)\|^2
\le\frac{2J\lambda_J(R_0)}{R_1-R_0}.
$$

An inhomogeneous Rellich estimate for the high-energy Dirichlet resolvent then controls the entire ultraviolet norm tail. If $\lambda_J(R_0)\le b/(2N)$, retain only the selected-radius levels at least $a/(2N)$, and take $R_0,R_1\asymp s_N$. For $0<\delta\le2$, their normalized superpartners have total squared norm above $N^{1/3+\delta}$ bounded by $O(N^{-\delta}+N^{-2\delta})$. The proof uses trace duality and no finite cutoff on the number of high levels.

This estimate does not reach neighboring $1/N$ levels. Moreover every nonzero Dirichlet superpartner has the exact divergence

$$
\sum_k\lambda_k|\langle u_k,Q_\alpha u_j\rangle|^2=\infty,
$$

because it leaves the Dirichlet form domain. Small ultraviolet norm and finite first Dirichlet-energy moment are different requirements here.

## Remaining direction

The conic virial proof removes an actual analytic obstruction from the negative route. The moving-tree estimate separately supplies the previously missing total internal form comparison, with its connection and coordinate-localization costs retained. The ordered-block fast line gives a concrete next step toward physical internal channels: control its moving projection and the actual charge remainder, then use its gap. The unresolved global task is still to retain norm across the noncommuting natural-scale core, collision region, and proper-block channels while controlling physical sources, the internal Gauss constraint, and internal spectral thresholds. None of these exterior results supplies a positive amount of far-exterior norm.

The affirmative route still requires exact spectral-atom retention at each selected finite rank. The preceding batch's ground-response sum rule remains valid, but neither its total response nor a finite-resolution peak proves an atom.

## Record

The full entry was reread after continuation. Work remains inside this research unit, with partner exchange only through the authorized forum. Verification is limited to integration, local-link checks, and whitespace checks; no separate proof audit or numerical spectral calculation is added. Publication details are recorded in [STATUS.md](../STATUS.md) and [source.md](../work/source.md).
