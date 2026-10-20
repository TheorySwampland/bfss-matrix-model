# SU(3) complete-band continuum localization

Date: 2026-10-20. Batch: 067. Status: the actual SU(3) critical resolvent estimate now covers a complete bounded child-energy band, including zero, after removal of its actual finite point spectrum. It gives a child-weighted tensor estimate and correlated localization for a complete continuous child with arbitrary independent spectator energy. A resulting deep-region uncertainty inequality is also proved. These are inputs to higher-rank matching; they do not construct the global higher-rank matching operator. The new deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The new input is the all-fixed-rank [physical zero-energy estimate](fixed-rank-physical-current-regularity.md), equation (21). The positive-energy input is the unrestricted [SU(3) critical threshold estimate](su3-positive-threshold-endpoint.md), equation (2). Their combination fills the zero-child-energy hole in that note's correlated localization estimate. The [complete product free division](complete-product-radiation-free-division.md) already supplies a different estimate with outer-center weights; it is not being reproved here.

## Complete child band

Write \(H=H_3\ge0\), \(\rho=\langle X_3\rangle\), and fix \(M>0\). Choose a fixed \(b>0\). Let

$$
\Pi_M=\sum_{\substack{e\in\sigma_{\rm pp}(H)\\0\le e\le M+2b}}\Pi_e,
\qquad Q_M=1-\Pi_M.
\tag{1}
$$

The sum has finite total rank. The ground space is finite dimensional, the zero-energy estimate excludes positive atoms sufficiently close to zero, and the already established point-spectrum finiteness applies to the remaining compact positive interval. The precise upper endpoint in (1) has no significance; its purpose is to leave a fixed neighborhood around the band used below.

For a finite constant \(C_M\),

$$
\boxed{
\sup_{\substack{-b\le\lambda\le M+b\\0<|\mu|\le1}}
\bigl\|\rho^{-1}Q_M(H-\lambda-i\mu)^{-1}Q_M\rho^{-1}\bigr\|
\le C_M.
}
\tag{2}
$$

To prove (2), first use the zero-energy theorem in a fixed neighborhood of zero on \(1-\Pi_0\). It precludes a positive eigenvalue in the interior of that neighborhood: an eigenvector has a nonzero pairing with some vector in the dense range of \(\rho^{-1}\), and its positive resolvent pole would violate the asserted uniform bound. Removing the further finitely many projections in (1) changes that local weighted resolvent by bounded finite pole terms, because their energies are separated from the smaller neighborhood.

On a compact positive subinterval away from zero, use the positive critical theorem after removal of all actual parent atoms in a slightly larger local window. Such local windows can be chosen inside \((0,M+2b)\). Passing to \(Q_M\) again subtracts only finitely many pole terms whose denominators are uniformly separated from that smaller local window. A finite cover proves the estimate on the positive portion. The remaining negative interval is at positive distance from the nonnegative spectrum. This proves (2). The proof uses actual full-space resolvents and all angular types.

For \(\lambda<-b\), nonnegativity gives the ordinary bound \(1/b\); for \(|\mu|>1\), the ordinary bound is at most one. Thus (2) also implies the useful half-plane estimate

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\le M+b\\\operatorname{Im}z\ne0}}
\bigl\|\rho^{-1}Q_M(H-z)^{-1}Q_M\rho^{-1}\bigr\|
\le \widetilde C_M.
}
\tag{2a}
$$

The constants depend on \(M,b\) and the actual low-rank inverses. No assertion about their growth with \(M\) is made.

## Spectral factor without weight commutation

Let \(\omega\in C_c^\infty(\mathbb R)\) have support in \((-b,M+b)\), and set \(f=|\omega|^2\). Values on the negative half-line are harmless because \(H\ge0\). Then

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\bigl\|\rho^{-1}Q_M\overline{\omega}(H)
(H-z)^{-1}\omega(H)Q_M\rho^{-1}\bigr\|
\le C_{M,\omega}.
}
\tag{3}
$$

Here and below the conjugate on a scalar spectral factor means its adjoint. There is no commutation of \(\omega(H)\) with \(\rho\) in (3).

Indeed, for \(z=\lambda+i\mu\), the spectral theorem gives the exact identity

$$
f(H)(H-z)^{-1}
=f(\lambda)(H-z)^{-1}
+\frac{f(H)-f(\lambda)}{H-\lambda-i\mu}.
\tag{4}
$$

The ordinary norm of the last operator is at most \(\|f'\|_\infty\), because

$$
\left|\frac{f(t)-f(\lambda)}{t-\lambda-i\mu}\right|
\le\|f'\|_\infty.
\tag{5}
$$

For \(|\mu|\le1\), the first term contributes only when \(\lambda\) lies in the fixed interval covered by (2). Since \(\|\rho^{-1}\|\le1\) and \(\|Q_M\|\le1\), the second term remains bounded after the two weight insertions. For \(|\mu|>1\), the ordinary resolvent bound suffices. This proves (3), uniformly also for real parts outside the child band.

Let \(S\ge0\) be any self-adjoint operator on an independent spectator Hilbert space, with arbitrary spectral multiplicity, and put \(K=H\otimes1+1\otimes S\). The direct integral over \(S\) shifts \(z\) to \(z-t\) in (3). Consequently

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\bigl\|(\rho^{-1}\otimes1)Q_M\overline{\omega}(H)
(K-z)^{-1}\omega(H)Q_M(\rho^{-1}\otimes1)\bigr\|
\le C_{M,\omega}.
}
\tag{6}
$$

All child factors in (6) are tensored with the spectator identity. The estimate has child weights at both ends. The spectator can be a free center, a complete additional child, or their sum. No finite-dimensional replacement of the child continuum or spectator is used. The same direct-integral proof for (6) actually permits arbitrary self-adjoint \(S\); nonnegativity is the application of interest.

At bounded total real energy there is a stronger statement with no child spectral factor. Since \(S\ge0\), every shifted fiber parameter in (2a) still has real part at most \(M+b\). Consequently

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\le M+b\\\operatorname{Im}z\ne0}}
\bigl\|(\rho^{-1}\otimes1)Q_M
(H+S-z)^{-1}Q_M(\rho^{-1}\otimes1)\bigr\|
\le\widetilde C_M.
}
\tag{6a}
$$

Equation (6a) retains the entire child Hamiltonian. Its higher child energies, including point energies above the projection window, are separated from the allowed total real energy and are not deleted. Only the actual finite point space in (1) is removed. This one-sided parameter estimate is specific to the nonnegative spectator.

If the spectator includes a free center with \(r=\langle y\rangle\), and \(m\) is any multiplication operator of norm at most one supported in \(\rho\le\epsilon r\), equation (6a) gives the deep-region return estimate

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\le M+b\\\operatorname{Im}z\ne0}}
\bigl\|r^{-1}mQ_M(K-z)^{-1}Q_Mm^*r^{-1}\bigr\|
\le\widetilde C_M\epsilon^2.
}
\tag{6b}
$$

Indeed, the two exterior factors multiplying the sandwiched operator in (6a) are \(r^{-1}m\rho\) and its adjoint, each of norm at most \(\epsilon\). The same argument gives a critical estimate with any complete product position weight \(\varrho^{-1}\) satisfying \(\varrho\ge\rho\), by multiplication with \(\rho/\varrho\). These are exact spatial-weight comparisons; no spectral projection is moved past \(m\). Derivatives of a deep cutoff, if required in a source identity, still have to be estimated separately.

Equation (6) asserts boundedness at the critical weight. It does not assert norm continuity of the critical boundary resolvent, nor compactness in the complete product space.

## Correlated localization at zero included

The spatial consequence allows a bounded Borel factor \(\omega\), with \(\|\omega\|_\infty\le1\) and spectral support in \([0,M]\); smoothness is not needed here. Let \(\chi_L\) be any child multiplication operator of norm at most one supported in \(\rho\le L\), with \(L\ge1\). For \(0<a<b/2\), every real \(E\), and every independent \(S\ge0\),

$$
\boxed{
\bigl\|(\chi_L\otimes1)Q_M\omega(H)
\mathbf1_{\{|K-E|\le a\}}\bigr\|
\le \sqrt{2C_Ma}\,L.
}
\tag{7}
$$

For the child interval \(J_{e,a}=[e-a,e+a]\), positivity of the imaginary resolvent gives

$$
Q_M\mathbf1_{J_{e,a}}(H)Q_M
\le
2a\,Q_M\operatorname{Im}(H-e-ia)^{-1}Q_M.
\tag{8}
$$

If \(J_{e,a}\) meets \([0,M]\), its center belongs to the range of (2). Sandwiching (8) by \(\chi_L,\chi_L^*\) and using \(\|\chi_L\rho\|\le L\) proves

$$
\|\chi_LQ_M\mathbf1_{J_{e,a}}(H)\|^2
\le2C_MaL^2.
\tag{9}
$$

The contraction \(\omega(H)\) commutes with \(Q_M\) and the interval projection, so inserting it cannot increase this norm. If the interval misses its support, the filtered fiber is zero. In the spectral representation of \(S\), take \(e=E-t\) and the essential supremum of (9). This proves (7), retaining arbitrary correlations between child and spectator energy. In particular, the argument includes \(e=0\) and intervals crossing zero.

Now suppose the spectator contains a free center \(y\), and \(r=\langle y\rangle\). Let \(m_{R,\epsilon}(X_3,y)\) be any multiplication operator of norm at most one supported where

$$
R\le r\le2R,\qquad \rho\le\epsilon r.
\tag{10}
$$

It need not factor into a child cutoff and a center cutoff. Its support lies in \(\rho\le2\epsilon R\); hence it factors through a norm-one child cutoff with that support, or through an arbitrarily slightly larger smooth cutoff. Taking \(a=cR^{-2}<b/2\) and \(2\epsilon R\ge1\) in (7) yields

$$
\boxed{
\bigl\|m_{R,\epsilon}Q_M\omega(H)
\mathbf1_{\{|H+S-E|\le cR^{-2}\}}\bigr\|
\le 2\sqrt{2C_Mc}\,\epsilon.
}
\tag{11}
$$

The estimate is uniform in \(R,E\) and in the complete spectator spectral multiplicity. It holds with the displayed order of factors. No commutation of the deep spatial cutoff with the child projection or the correlated total-energy projection is asserted.

For \(E\le M-b\) and \(a<b/2\), nonnegativity of \(H,S\) implies that the total-energy interval already has child spectral support in \([0,M]\). Taking \(\omega=\mathbf1_{[0,M]}\) therefore gives the untruncated version

$$
\boxed{
\bigl\|m_{R,\epsilon}Q_M
\mathbf1_{\{|H+S-E|\le cR^{-2}\}}\bigr\|
\le2\sqrt{2C_Mc}\,\epsilon,
\qquad E\le M-b.
}
\tag{11a}
$$

This order is compatible with a normalized physical embedding placed to the left: any actual embedding of norm at most a fixed constant preserves (11), up to that constant. Moving either spectral factor through such an embedding or through \(m_{R,\epsilon}\) requires its own transport identity.

## Deep continuous-child uncertainty

Equation (11) gives a useful quasimode estimate without assuming an exact support property for a projected vector. Set

$$
B_M=Q_M\mathbf1_{[0,M]}(H),\qquad
\kappa=2\sqrt{2C_Mc}\,\epsilon,
\qquad a=cR^{-2}.
\tag{12}
$$

Take \(0\le m_{R,\epsilon}\le1\) as in (10). For every \(u\in D(K)\) satisfying \(B_Mu=u\), split \(u\) into the two total-energy spectral parts for \(|K-E|\le a\) and its complement. The latter satisfies

$$
\|\mathbf1_{\{|K-E|>a\}}u\|
\le a^{-1}\|(K-E)u\|.
\tag{13}
$$

Using (11) on the first part gives

$$
\|m_{R,\epsilon}u\|
\le\kappa\|u\|+a^{-1}\|(K-E)u\|.
\tag{14}
$$

Thus, whenever the fixed cone aperture and \(c\) are chosen so that \(\kappa\le1/2\),

$$
\boxed{
\|u\|
\le2\|(1-m_{R,\epsilon})u\|
+\frac{2R^2}{c}\|(K-E)u\|.
}
\tag{15}
$$

The first term is the actual spatial leakage of the spectral vector. It cannot be discarded merely because the unprojected vector had deep-cone support. In particular, a normalized sequence in this complete continuous child band cannot have both vanishing leakage and residual \(o(R^{-2})\).

If \(E\le M-b\), equation (11a) proves (14)--(15) for every \(u\in D(K)\) with \(Q_Mu=u\), with no upper child-energy restriction on \(u\). The high total-energy component is paid for by (13).

The finite point space removed in (1) is essential. A tensor of a localized true child eigenvector with a spectrally narrow outer packet need not satisfy the small bound (11). Those actual child point channels must remain in the higher-rank matching problem.

## Scope for higher rank

The complete SU(3) continuum previously lacked a critical localization bound at child energy zero. Equations (2), (7), and (11) close that specific gap. They retain all bounded continuous child energies, including inherited lower-child thresholds, while keeping the actual finite child point channels separate. Equation (6a) also controls the untruncated complete child plus any nonnegative spectator at bounded total energy, with the child weight at both ends.

The remaining higher-rank task is to prove one physical matching identity in which the deep complete-child extraction and the comparable fine-channel extraction have their actual coherent transport and source terms. A raw cutoff current or an unproved spatial leakage estimate is not removed by (11). The present result does not promote the separate local estimates to a global positive-threshold limiting absorption theorem, and does not settle the existence of higher-rank positive normalizable eigenstates.
