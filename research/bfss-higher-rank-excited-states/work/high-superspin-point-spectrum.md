# High-superspin point spectrum

Date: 2026-10-12. Status: a new local-finiteness consequence of the high-superspin first-moment theorem, obtained by making its energy dependence explicit and using compactness. The derivation has not been independently reviewed. It concerns only point spectrum in one fixed sector.

Batch-011 update: [unprojected complementary reconstruction](threshold-complement-reconstruction.md#uniform-high-superspin-sum) and [threshold-uniform division](threshold-channel-decay.md#uniform-first-moment-and-point-spectrum) remove the threshold exception and make the first-moment bound uniform on the entire specified high-superspin reducing sum. It has only finitely many positive point eigenvalues, counting multiplicity, below every finite energy ceiling. The fixed-sector result below is the earlier intermediate theorem.

## Result

Fix an exact SU(3) superspin/color-conjugation sector $(\kappa,\chi)$ with $\kappa_3\ge13$. Let

$$
\Sigma_9=\sigma(H_2|_{\operatorname{Ran}\Pi_9}),
$$

where $\Pi_9$ is the original physical internal projection onto ordinary types $\mu_2\ge9$. As established in [high-superspin-first-moment.md](high-superspin-first-moment.md), this internal operator has compact resolvent and is bounded below by $4$.

For every compact set

$$
I\subset(0,\infty)\setminus\Sigma_9,
$$

the physical Hamiltonian in this fixed sector has only finitely many point eigenvalues in $I$, counting their full eigenspace multiplicities:

$$
\boxed{\quad
\sum_{E\in I}\dim\ker(H_{3,\kappa,\chi}-E)<\infty.
\quad}
\tag{1}
$$

The set $I$ need not be an interval. Only its point eigenspaces enter (1); no statement about continuous spectral subspaces is included.

## Uniform first moment

The empty set is trivial. Otherwise put

$$
e_-=\min I>0,\qquad e_+=\max I<\infty,\qquad
\eta=\operatorname{dist}(I,\Sigma_9)>0,
\qquad \rho(X)=\sqrt{1+|X|^2}.
$$

The first-moment proof gives the following bound with one constant for all actual eigenvectors in the fixed sector at energies in $I$:

$$
\boxed{\quad
H_3\psi=E\psi,\quad E\in I
\quad\Longrightarrow\quad
\|\rho^{1/2}\psi\|\le C_{I,\kappa,\chi}\|\psi\|.
\quad}
\tag{2}
$$

Here is the constant bookkeeping that upgrades the individual moment conclusion to (2).

For each energy define $\Gamma_\alpha=E^{-1/2}Q_\alpha$ on its eigenspace. Every normalized charge word $\zeta_J=\Gamma_J\psi$ has norm $\|\psi\|$ and remains in the same sector. The Clifford algebra gives a fixed spanning family of at most $2^{16}$ words. Moreover,

$$
q_3[\zeta_J]=E\|\psi\|^2\le e_+\|\psi\|^2,\qquad
\|Q_\alpha\zeta_J\|\le\sqrt{e_+}\|\psi\|.
\tag{3}
$$

Thus the source norms and every finite-orbit sum used in the extraction estimates are bounded uniformly in $E$.

Fix the conic geometry, cutoff, and covariant fast line once. Their constants, the charge-domain extraction bound, internal coercivity, and the weighted fast-complement bound are independent of the eigenvalue except through (3). The exact target projector is fixed by $(\kappa,\chi)$ and does not depend on $E$. The dual regularizers

$$
J_0=(1+K)^{-1}P,\qquad
J_1=S_\alpha(1+K)^{-1}P
$$

are likewise independent of $E$. Their center-weight and internal-coercivity constants are those of [high-type-channel-coercivity.md](high-type-channel-coercivity.md).

For the normalized-charge projection error, the exact mismatch operator is

$$
\mathcal M_\sigma(E)
=(1-\sigma\,\operatorname{sgn}S_\alpha)
\bigl(K^{1/2}+\sqrt E\bigr)^{-1}.
$$

Its first-weight bound in [weighted-normalized-charge-transfer.md](weighted-normalized-charge-transfer.md) is uniform because $\sqrt E\ge\sqrt{e_-}$. Alternatively, all source coefficients and their defects lie in the internal spectral subspace $H_2\ge4$; the gapped multiplier proof in [all-weight-channel-regularizer.md](all-weight-channel-regularizer.md) gives the same uniformity directly. Finite-word telescoping and Haar integration introduce only the fixed orbit size and the fixed-sector projection constant.

Consequently, with the single global extraction $L$, $f=L\psi$, $v=Pf$, and

$$
g_E=\bigl[1-(1+E)(1+K)^{-1}\bigr]v,
$$

the already proved residual and projection estimates have uniform norm bounds

$$
\|\langle y\rangle^{3/2}g_E\|
+\|\langle y\rangle(P-1)f\|
\le C_{I,\kappa,\chi}\|\psi\|.
\tag{4}
$$

The second charge in the residual is $Q_\alpha\psi=\sqrt E\,\Gamma_\alpha\psi$, so it adds only the factor bounded in (3). The discarded fast component, retained internal first moment, actual tube boundary terms, regular singleton component, and noncommuting component have the same uniform source bounds. No constants from a varying geometric neighborhood are needed at this fixed first-moment order.

## Uniform channel division

Only the nonthreshold division constant remains to be tracked. Set $A=H_2|_{\Pi_9}$. It has only finitely many eigenvalues $a_j\le e_+$. For an open channel $a_j<E$, the momentum shell has radius

$$
R_j(E)=\sqrt{2(E-a_j)},\qquad
\sqrt{2\eta}\le R_j(E)\le\sqrt{2e_+}.
\tag{5}
$$

Choose one finite angular atlas on the unit sphere. In each angular chart $\omega=\omega(z)$ use

$$
p=\sqrt{R_j(E)^2+2t}\,\omega(z),
\qquad |t|<\eta/4,
\qquad t=a_j+\frac{|p|^2}{2}-E.
$$

The chart maps, their inverses, their Jacobians, and the finitely many derivatives used for $H^{3/2}$ and $H^{1/2}$ are bounded uniformly over the radius range (5). Fixed smooth angular and $t$ cutoffs therefore give uniformly bounded localization, coordinate change, and pullback maps. The flat trace-zero division estimate

$$
\|G/t\|_{H^{1/2}}\le2\|G\|_{H^{3/2}}
$$

has an energy-independent constant. As before, the required zero trace follows from the original $L^2$ eigenvector coefficient. Away from the shell, the cut-off multiplier

$$
\frac{1+a_j+|p|^2/2}{a_j+|p|^2/2-E}
=1+\frac{1+E}{a_j+|p|^2/2-E}
$$

has uniformly bounded derivatives through order two on the chosen complement of the shell neighborhood.

On the closed internal spectral subspace at energy $E$, one has $A-E\ge\eta$. The resolvent and its center-momentum derivatives are therefore uniformly bounded using the denominator $\eta+|p|^2/2$ and $E\le e_+$. Summing the finitely many possible open channels and the closed complement gives

$$
\|\langle y\rangle^{1/2}v\|
\le C_I\|\langle y\rangle^{3/2}g_E\|,
\qquad E\in I.
\tag{6}
$$

This is the energy-uniform version of [all-order-channel-division.md](all-order-channel-division.md) at output order $1/2$. For disconnected $I$, split open and closed channels separately at each $E$; all splitting projections commute with the center weight and have norm one. The estimates use the same finite channel family, $\eta$, and $e_+$, so no continuity of a splitting in $E$ is required.

Combine (4), (6), the uniformly bounded projection error, and the physical reconstruction from the first-moment theorem. This proves (2).

## Compactness

Let $\mathcal E_I$ be the set of normalized eigenvectors in the fixed sector whose energies lie in $I$. Equation (2) gives uniform spatial tightness:

$$
\sup_{\psi\in\mathcal E_I}
\int_{|X|>R}|\psi(X)|^2\,dX
\le \frac{C_{I,\kappa,\chi}^2}{\sqrt{1+R^2}}
\longrightarrow0.
\tag{7}
$$

There is also uniform compactness on each fixed ball. The gauge-averaging argument in the [Schwartz corollary](high-superspin-polynomial-moment.md#schwartz-regularity) shows that every physical eigenvector satisfies the ambient distributional equation

$$
\Delta\psi=2(V_4I+V_F-EI)\psi.
$$

On $B_{R+1}$ the polynomial matrix coefficient is bounded uniformly for $E\in I$. The interior Laplacian estimate consequently gives

$$
\|\psi\|_{H^2(B_R)}
\le C_{R,e_+}\|\psi\|_{L^2(B_{R+1})}
\le C_{R,e_+}
\quad(\psi\in\mathcal E_I).
\tag{8}
$$

The ambient fermion fiber is finite dimensional, so Rellich compactness applies componentwise. Any sequence in $\mathcal E_I$ has a subsequence converging in $L^2$ on every fixed ball, by a diagonal choice. The uniform tails (7) make that subsequence Cauchy in the full $L^2$ norm. Thus $\mathcal E_I$ is relatively compact in $L^2$.

If the sum in (1) were infinite, self-adjointness would supply an infinite orthonormal sequence of actual eigenvectors with energies in $I$: choose orthogonal vectors inside each eigenspace and use orthogonality between distinct energies. All belong to $\mathcal E_I$, but their pairwise distances are $\sqrt2$, contradicting its relative compactness. This proves (1). No estimate on linear combinations with different eigenvalues is needed.

## Scope

The sector $(\kappa,\chi)$ is fixed throughout. No uniformity in growing $\kappa$ or finiteness after summing all sectors is asserted. The statement concerns local finiteness of point spectrum away from $\Sigma_9$, not compact resolvent of the full sector Hamiltonian. It leaves continuous spectrum, threshold energies, and possible sequences escaping to high energy unresolved. In particular it proves neither absence of positive eigenvalues nor boundedness of their energies.
