# Fixed-rank vacuum geometry

Date: 2026-10-16. Batch: 048, focused follow-up. Status: an actual retained kinetic, connection and Gauss calculation, and a sharpened real retained form bound for every fixed partition. The [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review. Earlier frozen deformation, Schur and eigenvector notes are unchanged.

## Result and fixed frame

Fix a proper partition of $N$ and the complete separated narrow child cone of [multi-child ungauged normal form](multi-child-ungauged-normal-form.md). Write $b=C+\bigoplus_aB_a$, let $r=|C|\asymp R$ on the annulus, and use a fixed sufficiently small fast width. Let $Jf=\chi_bf$ be the normalized real-parameter vacuum embedding of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), with its invariant even fast cutoff and positive-overlap fermion phase. Put $\kappa=\sum_a\kappa_a$, where $\kappa_a^2$ is the sum of squared commutators in the complete $a$th child.

Let $q_0$ be the actual undeformed physical form in exact density-flattened normal coordinates, and let
$k_0=\sum_aq_{n_a}^{\rm phys}+t_C$ be the complete physical child-plus-center form. Then

$$
\boxed{\qquad
|q_0[Jf,Jg]-k_0[f,g]|
\le CR^{-2}
\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\qquad}
\tag{1}
$$

All child energies, angular modes, and positions inside the relative cone are retained. This statement is at zero deformation, where the actual global and direct coordinate families have the same Hamiltonian. It does not assert a whole-cone comparison for a nonzero global deformation.

Use a fixed body Clifford frame with color splitting $\mathfrak g=\mathfrak k\oplus\mathfrak n$ and fixed spatial gamma matrices. The moving normal isometry rotates bosonic normal coordinates; it need not rotate this Clifford frame. Coarse gauge-frame variation is retained in the actual orbit covector. In a different moving Clifford frame, its connection and the derivative of the transformed vacuum combine to the same expressions below; a frame connection is not discarded.

## Berry coefficient on the complete child space

Write the cut vacuum as $\chi=\chi_B\chi_F$, with $\chi_B$ real, positive before the radial cutoff, even in the fast variable, and normalized. Let $\Gamma_j$ be the skew normal connection matrix in an orthonormal normal frame. Its momentum correction is a rotation generator $\Gamma_jy\cdot p_y$. Therefore

$$
\langle\chi_B,p_j\chi_B\rangle=0,
\qquad
\langle\chi_B,\Gamma_jy\cdot p_y\chi_B\rangle=0.
\tag{2}
$$

The first identity differentiates the real normalization; the second integrates the divergence-free skew rotation against $\chi_B^2$. The invariant radial cutoff preserves both identities exactly. The only Berry coefficient is consequently

$$
\mathcal A_j(b)=-i\langle\chi_F(b),\partial_j\chi_F(b)\rangle.
\tag{3}
$$

It vanishes at every tuple where all children commute. To prove this directly for an arbitrary partition, fix one constant simultaneous diagonalizer of those children at the point. Each oriented external color root then has one-particle Hamiltonian $\lambda\cdot\gamma$, a real symmetric matrix, with eight occupied and eight empty modes. Its occupied determinant line has a real unit section. On the small external cone its overlap with the scalar-center reference is nonzero and real positive. Thus the chosen positive-overlap phase agrees with this real root product along diagonal child and center variations, and (3) is zero in those directions.

For an off-diagonal child variation, the stabilizing maximal torus acts with a nontrivial weight on that variation. It fixes the vacuum: each external root has eight filled modes, cancelling its normal-ordering charge. Exact covariance makes (3) an invariant scalar covector, so its off-diagonal component is zero. This remains valid at repeated child eigenvalues, since the full diagonal torus still stabilizes the tuple. It applies simultaneously to every child.

Homogeneity gives $\mathcal A(\lambda C,\lambda B)=\lambda^{-1}\mathcal A(C,B)$. Its dimensionless coefficients have uniformly bounded two derivatives in all normalized child variables; these use only finite derivatives of the gapped fermion projection and its positive-overlap section. Apply [commuting curvature induction](commuting-curvature-induction.md) to the entire direct sum of child algebras. The result is

$$
\boxed{\qquad
|\mathcal A(b)|\le C\kappa/r^3.
\qquad}
\tag{4}
$$

A globally zero Berry connection away from commuting tuples is neither assumed nor needed.

Put $p_h=p_b-C_t^*p_y$, where $C_t$ is the normal connection. On $\chi f$,

$$
p_h(\chi f)=\chi p_bf+\alpha_bf,
\qquad
\|\alpha_b\|_{\mathrm{osc}}\le C/r,\qquad
\langle\chi,\alpha_b\rangle=\mathcal A(b).
\tag{5}
$$

Here the oscillator norm includes any fixed finite moments needed below. Both terms on the right are even in $y$. Consequently the horizontal kinetic difference is bounded by

$$
C\int\left(r^{-3}\kappa|f||\nabla_bf|
+r^{-2}|f|^2\right)\,db .
\tag{6}
$$

The second term includes the complete Born–Huang square, with no sign assumption.

## Actual coarse Gauss and metric

Use the exact covector formula of the normal-form note:

$$
\begin{aligned}
\xi_t&=p_y,\\
\xi_\ell&=\mathsf H^{-*}
(\eta-\mathcal A_0^*p_h-\mathsf D_Y^*p_y),\\
\xi_s&=p_h-C_\ell^*\xi_\ell,\\
\mathsf H&=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0 .
\end{aligned}
\tag{7}
$$

The coefficients $\mathcal A_0,\mathsf D_Y,\mathcal A_\ell$ are linear in $Y$ and $O(|Y|)$; $C_\ell$ is linear in $Y$ and $O(|Y|/r)$. On the complete ungauged space $\eta$ is an unbounded coarse orbital covector. Only now, on the actual physical space, impose the full parent Gauss constraint. In the body frame the coarse derivative acts as its finite total Clifford gauge generator. Its norm on the fixed-rank Clifford module is bounded. The residual child orbital action is retained in the child graph; no bound on an arbitrary child angular representation is introduced.

The normal oscillator moments give
$\|Y\chi\|\le Cr^{-1/2}$ and
$\|Yp_y\chi\|_{\mathrm{osc}}\le C$.
Together with (5) and $\|\mathsf H^{-1}\|\le C/r$, they imply

$$
\|\xi_\ell(\chi f)\|_{\mathrm{fast}}
\le C\left(r^{-1}|f|+r^{-3/2}|\nabla_bf|\right).
\tag{8}
$$

Thus the entire coarse-orbit square is bounded by
$C(r^{-2}|f|^2+r^{-3}|\nabla_bf|^2)$, including its Clifford, bosonic rotation and mixed terms.

For the slow metric cross, first replace $\mathsf H^{-*}$ by $S^{-1/2}$. The two expressions

$$
C_\ell^*S^{-1/2}\eta(\chi f),
\qquad
C_\ell^*S^{-1/2}\mathsf D_Y^*p_y(\chi f)
\tag{9}
$$

are odd in $y$. The first has one $Y$; the second has two $Y$ factors and one fast derivative. Their inner products with the even vector $p_h(\chi f)$ vanish exactly. This includes the triangular $\mathsf D_Y$ term present with three or more coarse blocks.

The remaining leading expression
$C_\ell^*S^{-1/2}\mathcal A_0^*p_h(\chi f)$
has coefficient $O(|Y|^2/r^2)$. Its vacuum average is $O(r^{-3})$, giving a contribution bounded by
$Cr^{-3}|\nabla_bf|^2+Cr^{-2}|f|^2$.
There is no term linear in $Y$ left to estimate by its absolute first moment.

Finally,

$$
\mathsf H^{-*}-S^{-1/2}=O(|Y|/r^2)
\tag{10}
$$

on the fixed tube. Inserting (10) in the cross term adds a second fast factor before the orbit generator, or a third before $p_y$, and hence gives only smaller Gaussian moments. The square
$\|C_\ell^*\xi_\ell(\chi f)\|^2$
is smaller as well. These estimates prove

$$
\left|
\tfrac12\|\xi_s(\chi f)\|^2+
\tfrac12\|\xi_\ell(\chi f)\|^2-
\tfrac12\|p_h(\chi f)\|^2
\right|
\le C\int\left(
r^{-3}|\nabla_bf|^2+r^{-2}|f|^2\right)\,db .
\tag{11}
$$

The fast covector $\xi_t=p_y$ is exact, so its leading square already belongs to the frozen external Hamiltonian. The exact half-density potential is $O(r^{-2})$ by the determinant and metric calculation in the normal-form note. It therefore contributes at the same order as the second term in (11); no orbit-density derivative is omitted.

Combining (6) and (11) gives the complete geometric retained estimate

$$
\boxed{\quad
|\mathcal E_{\rm geom}[f]|
\le C\int\left[
r^{-3}|\nabla_bf|^2+
r^{-3}\kappa|f||\nabla_bf|+
r^{-2}|f|^2
\right]\,db .
\quad}
\tag{12}
$$

In particular there is no additional geometric scalar term of size $\kappa/r$.

## Frozen curvature and the full child graph

The companion [normal vacuum curvature contraction](normal-vacuum-curvature-contraction.md) gives the missing actual frozen contractions. The averaged frozen charge energy is $O(\kappa^2/r^3)$. The physical frozen fermion discrepancy has vacuum expectation of that same order, by its exact quadratic-curvature trace formula. The bosonic curvature term has expectation $O(\kappa^2/r^3)$ because only the antisymmetric spatial covariance contributes, and that covariance is $O(\kappa/r^3)$.

The remaining cubic potential and the $Y$-linear Yukawa term have zero diagonal by the even bosonic vacuum. The quartic potential contributes $O(r^{-2})$. The normalized fixed cutoff changes these bounds by arbitrary inverse powers of $r$. Therefore the physical potential and frozen external contribution together are bounded by

$$
C\int\left(r^{-3}\kappa^2+r^{-2}\right)|f|^2\,db .
\tag{13}
$$

No cancellation between an unbounded child kinetic and child potential expectation is discarded. In fact the complete child charge identity, with the other factors as spectators, gives

$$
\int r^{-3}\left(
\sum_aT_{B_a}+\kappa^2
\right)[f]
\le CR^{-3}\sum_aq_{n_a}^{\rm phys}[f]
+C_\epsilon R^{-2}\|f\|^2 .
\tag{14}
$$

The center derivative contributes $CR^{-3}t_C[f]$. Apply Cauchy–Schwarz to the middle term of (12), using (14) for both $\kappa f$ and the child derivative; the center derivative is already in $t_C$. Equations (12)–(14) prove
$|q_0[Jf]-k_0[f]|\le CR^{-2}(k_0[f]+\|f\|^2)$.
Polarization proves (1) on the complete retained form domain.

This is a stronger real retained form estimate. It supplies no improved individual charge intertwiner, no weighted retained source estimate, and no interacting child-neck bound. Those conclusions would require their own coefficient calculations.

