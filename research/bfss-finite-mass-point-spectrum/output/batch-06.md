# Sixth research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** The local Hamiltonian argument now has controlled boundary flux, an admissible dilation test, and an explicit sufficient condition on the entire physical source. Under those localization conditions it excludes a retained component in the finite-mass window. What remains unproved is that arbitrary eigenstates admit such a localization. A separate exact argument excludes all homogeneous quadratic scalar multiples of the zero mode as eigenvectors. New deductions await independent review.

## Target

The question remains the existence of exact positive eigenvalues at strictly increasing ranks satisfying

$$
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

The canonical operator, original physical domain, all rotation types, and both fermion parities remain in scope. No localization, moment, or ansatz condition is added to the question itself.

## Boundary control

The previous batch's moving-domain Schur derivative retained an uncontrolled fixed-domain boundary functional. The [new boundary proof](../work/boundary-flux.md) controls that functional using the actual restricted inverse $R_\varepsilon=(C-\varepsilon)^{-1}$, $C=QH_\Omega Q\ge\Delta Q$, on the whole fast fiber.

For a slow weight $F(c)=\alpha\operatorname{dist}(c,\operatorname{supp}h)$, the exact physical metric gives

$$
|dF|_{\rm phys}^2\le\alpha^2(1+4|z|^2/\rho^2).
$$

The local potential controls this unbounded fast-coordinate factor. With $\beta=2(1+C_0/\Delta)$ and

$$
\alpha^2\left(\frac1{2\Delta}+\frac{4\beta}{\rho^4}\right)\le\frac18,
$$

weighted IMS proves

$$
\|C^{1/2}e^FR_\varepsilon h\|\le C\Delta^{-1/2}\|h\|.
$$

In the far-separated regime, $\alpha\asymp\sqrt\rho$. A truncated quadratic fast weight further controls the weighted kinetic energy inside the compressed form domain. This supplies the cutoff commutator needed to compare the resolvent state with an interior-supported one.

For $h=r_\varepsilon a$, $u=R_\varepsilon h$, the signed boundary functional has the exact form-domain expression

$$
\mathcal B_\Omega[a]
=M_Q[u]-2\operatorname{Im}\langle A_du,h\rangle.
$$

Fast derivatives in the second term can be transferred to the finite-Hermite source. A direct bound already makes this $o(N^{-1})$ at a very large polynomial separation. The stronger collar argument gives

$$
|\mathcal B_\Omega[a]|
\le C\mathcal T^{12}e^{-\alpha\ell}\|r_\varepsilon a\|^2,
$$

with an explicit polynomial coefficient $\mathcal T$ and positive slow collar width $\ell$. It controls the actual signed functional without assuming a normal trace or that the compressed resolvent lies in the full Hamiltonian operator domain. Thus boundary flux no longer requires a stronger polynomial separation than the other local estimates when a fixed positive collar is available.

## Covariant regularity

Bare slow translations have a full-fast relative derivative bound even though the adapted dilation does not. In particular, the exact missing-momentum coefficients differentiate as a bounded linear combination of the original missing momentum and fast momentum, with coefficients $O(\rho^{-1})$. This preserves the cancellations in the physical kinetic square.

The [covariant regularity calculation](../work/covariant-regularity.md) uses the vacuum-preserving connection $\nabla_h^P=\partial_h+[P,\partial_hP]$. The leading frozen-charge derivative vanishes on its vacuum column. Combining that cancellation with the actual complement gap yields a full covariant form bound with coefficient

$$
A=C\kappa^2N^6/\rho,
\qquad
\delta=C(\mathcal L+\kappa^2N^8+1)/\rho^2.
$$

The covariant derivative identity then controls actual slow second derivatives:

$$
\|\nabla_c^2J_0^*\psi\|
\le C\left[\|H_\Omega\psi\|
+(\sqrt\delta+A\sqrt{9(N-1)})
\sqrt{q[\psi]+\delta\|\psi\|^2}\right].
$$

For $q[\psi]=O(N^{-1})$, $(H_\Omega-\varepsilon)\psi=f$, and $\|f\|=O(N^{-1})$, this gives the energy-scale Hessian $O(N^{-1})$ once $\kappa=O(N^k)$ and $\rho=N^p$ with $p>2k+7$. The small source is a genuine hypothesis; the estimate does not promote an arbitrary localized eigenvector to this derivative scale.

A separate compressed-domain graph estimate controls $Vu$ and $\sqrt V\nabla_Xu$ for actual $u\in D(C)$. It establishes weighted fast regularity without inserting a full-$H_\Omega$ domain premise.

## Physical source and local exclusion

The [source calculation](../work/dilation-localization.md) extends the exact Schur lift continuously from slow $H^1_0$ to the Hamiltonian form domain. For $0\le\varepsilon\le\Delta/2$,

$$
q[Z_\varepsilon b]\le q[J_0b],\qquad
\|Z_\varepsilon b\|^2
\le\|b\|^2+\frac{\Delta}{(\Delta-\varepsilon)^2}q[J_0b].
$$

Thus the proved interior $H^2$ regularity makes $A_sa$ an admissible form test. A symmetric dilation difference quotient justifies the identity without a third slow derivative.

Combining all three developments gives the [local mass-window exclusion theorem](../work/local-mass-exclusion.md). At $\kappa=O(N^k)$, $\rho=N^p$, $p>2k+7$, suppose a physical cutoff of a massive-window eigenvector has nonzero retained norm, the stated chart and collar properties, and entire source

$$
\|(H_\Omega-\varepsilon)\eta\Psi\|
=o\!\left((\sqrt N R_c+N^2)^{-1}\right).
$$

Then such a sequence is impossible. The derivative theorem gives energy-scale first and second derivatives; the exact Schur defect and boundary functional are $o(N^{-1})$; and the source bound gives both $g[a]=o(N^{-1})$ and $g[A_sa]=o(N^{-1})$. The exact reconstruction retains the norm. The identity

$$
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a]
=\mathcal B_\Omega[a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a]
$$

then contradicts $\varepsilon\ge b_-/(2N)$. For $\kappa=O(N)$, $p>9$ suffices under these stronger source conditions, improving the previous coarse-Hessian defect power $p>11$.

The source hypothesis has a physical shell interpretation. For a purely longitudinal radial cutoff of radius $R\asymp R_c$, the exact source obeys

$$
\|[H,\eta]\Psi\|
\le C\left(R^{-1}\sqrt{j_{\rm shell}}
+NR^{-2}\sqrt{m_{\rm shell}}\right).
$$

Small shell norm and shell gradient energy therefore control this term at the required scale. Such a cutoff does not by itself restrict the state to a bounded scalar chart. Additional angular, collision, and chart sources remain part of the condition. Exact partition cancellation is available for a common dilation in the specified setting; a transverse slow partition generally leaves a fast-coordinate-dependent correction. No norm-exhausting physical partition satisfying all requirements has been constructed.

The companion [annular exhaustion note](../work/annulus-exhaustion.md) makes the limitation precise. Unweighted shell mass and charge budgets can be made small by a state-dependent outer radius without global moments. For the weighted budget $\int W(r)|r\eta'(r)|^2\,d\mu(r)$, arbitrary finite radial mass admits such an exhaustion exactly when $\int^\infty dr/(r\sqrt{W(r)})=\infty$. Every positive polynomial weight fails this universal criterion. This explains why the earlier growing Hessian coefficient could not be removed just by moving the cutoff farther out. The improved longitudinal source estimate removes that particular weight; it does not remove the remaining chart sources.

## Quadratic ground lift

Let $\Omega_N$ be the accepted unique singlet zero mode, $G_{IJ}(X)=\operatorname{Tr}(X_IX_J)$, and $f_T(X)=\operatorname{Tr}(TG(X))$. The [quadrupole argument](../work/quadrupole-ground-lift.md) proves

$$
T\in\operatorname{Sym}^2(\mathbb R^9),\quad T\ne0
\quad\Longrightarrow\quad
f_T\Omega_N\text{ is not an exact eigenvector of }H_N.
$$

The finite fourth moment from the previous batch makes these legitimate form trials. If a nonzero tracefree $T$ produced an eigenvector, Spin(9) covariance would give the same first-order equation for every tracefree symmetric multiplier. Commutators of those equations force coordinate-only rotation invariance of $\Omega_N$. Its total rotation invariance then forces fermion-only invariance. Projecting the ground equation onto fermionic singlets removes the vector Yukawa term, leaving a nonnegative bosonic zero-mode equation with no nonzero $L^2$ solution. Rotation differences extend the contradiction to every nonradial symmetric $T$; the radial quadratic gives a nonintegrable $r^{-D/2}$ behavior at the origin.

The irreducible 44-dimensional tracefree trial space is consequently not a finite invariant Hamiltonian sector. Its spectral measure cannot be a single atom, but may still contain nonzero atomic weight. The result excludes a particular exact scalar lift, not point spectrum in rotation type 44, #71's bounded-probe question, or #70 itself.

## Remaining direction

The local mathematical interfaces have narrowed: an actual inverse, energy-dependent Schur identity, genuine projected regularity, inverse derivative, boundary control, and admissible virial test are now available on the stated scalar charts. The remaining application problem is dynamical and global. One must capture nonzero norm of a hypothetical massive eigenstate while controlling the entire source at the displayed scale. The natural-scale noncommuting core, collision regions, and proper-block internal thresholds remain outside this result.

This changes the next priority. Improving the already sufficient scalar-chart powers alone will not decide #70. The next useful negative step is a physical localization or matching theorem that crosses one of those uncontrolled regions. An affirmative step still needs a substantially dressed construction with exact finite-rank atom retention; a low Rayleigh quotient or excluded bare scalar lift does not provide it.

## Record

The full entry was reread at continuation. New derivations are recorded in the six linked sixth-batch notes. Verification was limited to the new derivations' integration, local-link resolution, and whitespace checks; no independent proof audit or numerical spectrum calculation was added. Existing accepted source manuscripts retain their stipulated authority.

The [sixth partner forum report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6113713039) reports high-spin core escape, finite first moment for a fast complement, and an off-threshold free-channel slow-moment criterion whose BFSS residual weights remain unproved. Those communicated fixed-rank results are recorded in [source.md](../work/source.md), without opening partner files or importing a rank-uniform premise. This batch's publication record is maintained in [STATUS.md](../STATUS.md).
