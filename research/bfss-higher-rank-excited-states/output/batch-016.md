# Batch 016

Date: 2026-10-12. Classification: substantive progress. The unit entry was read in full at continuation and recovery. The original assertion remains **unresolved**: this unit has established neither a positive eigenvalue at a new rank nor a rank with bounded positive point spectrum. The deductions below have written derivations and await independent review.

## SU(4) fixed-fourth-row nonbinding

There is a finite constant $K_4$ such that every dominant label $\lambda=(n,b,m,r)$ with $r\ge K_4$, on either weight lattice and with either color-conjugation sign, satisfies

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.
}
$$

Here $H$ is either the ordinary signed restriction or the exact positive-superspin signed restriction, and $\tau$ is that restriction's own exact essential threshold. Every row ratio and tie is included. The cutoff is finite and has not been numerically optimized. Energies above $\tau$ and fourth rows below the cutoff remain open.

The previous batch supplied the quantitative threshold and core. This batch supplies the growing-energy estimates on every exterior partition and their global gluing.

* The physical $3+1$ channel has exactly the same bottom as $2+1+1$ once every admitted internal third row exceeds the SU(3) cutoff. This uses the full internal continuous spectrum, without assuming an internal eigenvector at its bottom. A low outer harmonic degree costs a fixed fraction of the threshold scale.
* The $2+2$ comparison uses both internal orientations and an all-color occupation bound. Its low relative degree also pays a strict gap; high relative degree pays centrifugal energy.
* The $2+1+1$ and regular four-singleton regions retain their actual fast complements and charge cancellation. A new $C^2$ commuting-variety lemma for SU(3) supplies the missing commutator-sized internal charge correction in $3+1$.
* On $R\ge\epsilon_0(n+b)^{2/3}$, the actual exterior excess is bounded below by a constant times $\min\{R,r^2/R^2\}$. All Schur losses and invariant IMS costs are absorbed when $r$ exceeds a fixed cutoff. The supported core covers the remaining region.
* Exact positive superspin requires its own argument. Proper-channel insertion first uses an actual positive-energy cutoff and then Clifford averaging. The complete physical charge orbit controls projection leakage, while a small allocation of internal energy restores each sector's own threshold. No radius support is assumed after a nonlocal superspin projection.

[Complete gluing](../work/su4-uniform-exterior-gluing.md) · [$3+1$](../work/su4-31-uniform-channel.md) · [$2+2$ and exact superspin insertion](../work/su4-22-uniform-channel.md) · [$2+1+1$ and singleton estimate](../work/su4-211-uniform-channel.md) · [commuting-variety control](../work/su4-commuting-variety-control.md).

## Actual SU(2) scattering representation

The actual continuous SU(2) subspace now has asymptotically complete wave operators for the physical scalar $1+1$ identification $I$:

$$
W_\pm=\mathop{\rm s\!-\!lim}_{t\to\pm\infty}e^{itH_2}I e^{-itK},
\qquad K=-\Delta_y/2.
$$

They satisfy

$$
W_\pm^*W_\pm=1,\qquad
W_\pm W_\pm^*=P_{\rm c},\qquad
H_2W_\pm=W_\pm K,\qquad
Q_\alpha W_\pm=W_\pm S_\alpha
\quad(\alpha=1,\ldots,16).
$$

The new analytic input is the two-sided weighted resolvent defect

$$
w^s\bigl[(H_2+1)^{-1}I-I(K+1)^{-1}\bigr]r^s
\quad\text{bounded for }0\le s\le3/4.
$$

Its worst annular factor is $R^{2s-3/2}$, after the actual complementary resolvent vector gains half a graph weight. Choosing $1/2<s<3/4$ factors the defect through the established physical and free smooth weights. A primary abstract two-space scattering theorem then gives local wave operators. Compact complement reconstruction removes invisible continuous states; local finiteness of the point spectrum removes the point part of the identification. Energy exhaustion gives completeness. Compactness of each energy-localized charge defect gives all sixteen charge intertwinings.

This allows an exact free representation of the continuous $2+1$ product. It preserves every outer-center weight because it acts only in the child factor. It does not equate physical child position with free scattering position, or identify a physical tube cutoff with a free conic cutoff. The scattering operator may be nontrivial. No higher-rank propagation conclusion follows from unitarity alone.

[Scattering construction, source locator and spatial limitation](../work/su2-continuous-scattering-transform.md).

## Actual SU(2) resolvent through zero

For every $s>1$, the full physical reduced resolvent satisfies

$$
\boxed{
\sup_{\substack{|z|<\epsilon_0\\\operatorname{Im}z\ne0}}
\|\rho^{-s}(H_2-z)^{-1}P_{\rm c}\rho^{-s}\|<\infty,
}
$$

and has one common operator-norm limit as $z\to0$ from either half-plane, without an approach-angle restriction. There is no angular cutoff. The entire point spectrum is removed; ground-state uniqueness is not assumed.

The proof directly uses $1<s<5/4$ and then adds bounded weights. With no internal interacting block, the actual global Schur interaction has gain $5/2$ uniformly in all slow angular derivatives. Its complex-energy difference has gain three with norm $O(|z-w|)$. An all-angular free exterior Dirichlet estimate, first proved at the critical scalar weight by a radial multiplier, gives a Neumann product $O(R^{-1/2})$ uniformly through zero.

Zero-energy weighted homogeneous solutions bootstrap to $L^2$ in half-weight steps. The same argument handles the ground-state source needed to add a finite-rank ground projection. A physical compact-boundary Fredholm construction then inverts the shifted operator through zero and subtracts the shift. The positive point spectrum near zero is separated; no weighted conjugation of its infinite global projection is presumed.

The physical endpoint $s=1$ and a Hamiltonian energy derivative at zero are not claimed. This theorem strengthens the child resolvent input but does not itself assemble an interacting higher-rank channel.

[Actual exterior and full result](../work/su2-zero-resolvent.md) · [all-angular free inverse](../work/su2-zero-free-resolvent.md) · [physical core inversion and ground shift](../work/su2-zero-core-inversion.md).

## Matching kernel and supersymmetry

The actual finite matching criterion remains

$$
\ker(H_3-E)\cong\ker M_E
=\ker A_E\cap\ker T_E,\qquad M_E=A_E-iT_E^*T_E.
$$

This batch determines how the supercharges act on it. Exact boundary Cauchy transport includes every interior Dirichlet-pole coordinate. The charge preserves the genuine matching kernel after physical reconstruction; it need not preserve the Hermitian kernel $\ker A_E$ or the arbitrary finite coordinate space. On actual outgoing amplitudes, its matrix is invertible and squares to $E$. Thus zero radiation for the complete charge orbit is equivalent to zero radiation for the original state. It adds no independent injectivity condition.

On the genuine radiation-free kernel, the fixed-coordinate energy derivative has the exact physical norm:

$$
\langle x,M'(E_0)y\rangle
=-\langle\psi_x,\psi_y\rangle.
$$

At a threshold the unconditional formulation is a non-tangential upper-half-plane limit. A real $C^1$ matrix family requires a separate regularity premise. At an interior pole the augmented block must be $(E_0-z)I$, even though it vanishes at the base energy; its derivative supplies the pole component's norm. No global real-energy monotonicity on radiating data follows.

[Actual charge transport](../work/supersymmetric-radiation-matrix.md) · [outgoing Clifford action](../work/radiation-clifford-action.md) · [kernel derivative and threshold scope](../work/matching-kernel-energy-derivative.md).

## Coupling response

The supersymmetric coupling family is exactly covariant:

$$
H_g=T+g^2V_4+gV_F=g^{2/3}U_gHU_g^*.
$$

Every hypothetical embedded eigenpair and every threshold scale together. A third spatial moment is enough to justify $D\psi\in D(H)$, with $D$ the dilation generator. For $W=2V_4+V_F$ and the full energy projection $P_E$,

$$
(1-P_E)W\psi
=-\frac i3(H-E)(1-P_E)D\psi.
$$

Consequently its regularized on-shell form is at most

$$
\left\langle f,\frac{\varepsilon}{(H-E)^2+\varepsilon^2}f\right\rangle
\le\frac{\varepsilon}{9}\|(1-P_E)D\psi\|^2
\longrightarrow0.
$$

No LAP or isolation of the eigenvalue is used. The established high-superspin SU(3) moments supply the premise, including at admitted thresholds. The same cancellation holds throughout the homogeneous supersymmetric coefficient family. A transverse mass deformation changes the behavior at infinity and is not a bounded perturbation of the original BFSS form. Coupling variation therefore supplies no radiation-positivity shortcut.

[Exact covariance, domain proof and spectral response](../work/embedded-state-spectral-response.md).

## Unrestricted SU(3) first moment

For every compact positive interval $I=[E_{\min},E_{\max}]$, the complete physical SU(3) eigenstate satisfies

$$
\boxed{
H_3\psi=E\psi,\quad E\in I
\quad\Longrightarrow\quad
\|\langle X\rangle^{1/2}\psi\|
\le C_I\|\psi\|.
}
$$

There is no angular cutoff. Both conjugation signs, the internal zero modes and resonant internal point energies are included. Uniform tails and local physical Rellich compactness imply

$$
\boxed{
\sum_{E\in I}\dim\ker(H_3-E)<\infty
}
$$

on the entire physical Hilbert space, not only in one selected angular sector.

The proof closes the continuous-child component left by the previous batch. Its main steps are:

* An exact weak charge identity pairs the extracted coefficients of $\psi$ and $Q_\alpha\psi$. The actual bulk source has weight $5/2$, enough to test against the generator with coefficients of order $R^2$ without differentiating the unknown complement.
* The adapted internal SU(2) dilation has an energy-localized commutator equal to $2H_2\eta^2$ plus a compact operator, including the zero endpoint. A bounded time-average correction makes the compact remainder arbitrarily small on the continuous subspace. Its commutators with all charges and its tube cutoff costs are controlled.
* On the genuine regular neck, actual direct and nested extractions first agree in norm with weight $3/2$. Their charge equations give the needed first-derivative discrepancy of order $R^{-1}$; the singly extracted internal complement has the same required graph control. The complete Hamiltonian partition current consequently has a bounded summable error at the linear weight. Only its narrower first-order transport part has the sharper $R^{-1/2}$ annular error.
* The filtered internal generator is compared with the matched unfiltered one using the already controlled high-energy weighted graph. Quasilocal functional calculus pays the cutoff commutators. The complete Hamiltonian product remainder is retained, including the charge-to-Hamiltonian conversion terms.
* The full finite charge orbit supplies the weighted energy identity with an unweighted bounded remainder. The positive outer and corrected internal currents, the known point/high bands, and actual reconstruction then bound the full spatial first moment.

The small commutator error is chosen relative to $E_{\min}$. The averaging time and constants can therefore diverge as $E_{\min}\downarrow0$. There is no unrestricted finite-count theorem down to zero, no unrestricted Schwartz conclusion at resonant thresholds, and no positive-eigenvalue existence or absence assertion. The earlier stronger $p<5$ and zero-uniform count on the high-superspin sum remain separate results.

[Complete coupled estimate](../work/su3-coupled-escape.md) · [actual weak matching and internal correction](../work/su3-aggregate-weak-virial.md) · [total-radius current](../work/su3-total-radius-current.md) · [weighted orbit energy](../work/su3-weighted-orbit-energy.md).

## Record

The partner's eighteenth forum report was read after this unit had derived its weak neck cancellation and begun its independent bounded time-average correction. It reports an unrestricted SU(3) first moment and finite total point multiplicity on compact positive intervals via a different current construction, together with higher-rank propagation reductions and selected core-response obstructions. No linked proof or partner-local file was read, and no reported theorem was imported as a proof premise.

All research writes remain inside this unit or temporary storage. No independent mathematical audit or repeated numerical scan was commissioned. The original task still needs an actual positive-state mechanism or an applicable absence theorem. The finite matching matrix is defined but its entries and joint kernel remain unevaluated; neither scattering completeness of the continuous subspace nor nonbinding below selected thresholds decides that kernel.
