# SU(4) resolvent current compression

Date: 2026-10-16. Batch: 053. Status: an arbitrary-vector resolvent estimate for the actual fast complement, and a compact comparison of the balanced geometric current with its complete cluster currents. This is an operator estimate, independent of the eigenstate source improvement used for the first moment. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Statement

Write $H=H_4$, $\mathcal V=D((H+1)^{1/2})$, and $R_H=(H+1)^{-1}$. Use the actual finite hierarchy and the same compact fast sections as in [cluster-compatible deformation](su4-cluster-compatible-deformation.md). Refine its spatial partition by a squared dyadic partition. On one enlarged physical chart annulus let

$$
u=R_H\xi,\qquad
u_{a,R}=\chi_{a,R}u,\qquad
f_{a,R}=J_a^*u_{a,R},\qquad
g_{a,R}=(1-J_aJ_a^*)u_{a,R}.
\tag{1}
$$

The section includes the exact physical density. Its slow variables and the entire retained child are unchanged. All local norms below include one fixed positive shift. There is a constant independent of $\xi$ such that

$$
\boxed{
\sum_{a,R}\left(
\|f_{a,R}\|_{\mathcal V_{K_a}}^2
+R\|g_{a,R}\|_{\mathcal V_{Q_a}}^2
+R^2\|g_{a,R}\|^2
\right)\le C\|\xi\|^2.
}
\tag{2}
$$

Here $K_a$ is respectively $H_3+T_9$, $H_2\otimes1+1\otimes H_2+T_9$, $H_2+T_{18}$, or $T_{27}$. The same estimate holds on the finitely many padded charts. It gives a complementary **form-graph** tail, rather than only a small complementary Hilbert norm.

Let $V=\partial_s\Phi_s^{(4)}|_{s=0}$ be the balanced vector field, and let $G=\frac12(V\cdot p+p\cdot V)$ denote its physical transport generator. Set $B_G=i[H,G]$ as a form. If $F$ is a real smooth compact spectral factor, then

$$
F(H)B_GF(H)
=\sum_a (L_aF(H))^* B_a(L_aF(H))+\mathcal K_F,
\qquad \mathcal K_F\text{ compact},
\tag{3}
$$

where $L_a=J_a^*\chi_a$ and $B_a=i[K_a,G_a]$ is the complete product current. In a $31$ chart, $G_a=G_3+a_y$; in $22$ it is $G_2^{(1)}+G_2^{(2)}+a_y$; in $211$ it is $G_2+a_{18}$; in the regular chart it is $a_{27}$. No child spectral subspace is discarded in (2) or (3).

The compact error has actual annular truncations with a power-decaying norm tail. Its compactly supported pieces have polynomial local graph bounds. These quantitative statements are available for finite-time child averaging and local Dini transfer; an abstract compactness assertion alone would be insufficient there.

## Local form input

On a fixed annulus, the actual form splitting has the following bounds:

$$
\begin{aligned}
q_{Q_a}[w]&\ge cR\|w\|^2,\\
|q_H[w,J_af]|+|q_H[J_af,w]|
&\le CR^{-1}\|w\|_{\mathcal V_{Q_a}}
\|f\|_{\mathcal V_{K_a}},\\
\|J_af\|_{\mathcal V}+\|J_a^*v\|_{\mathcal V_{K_a}}
&\le C\bigl(\|f\|_{\mathcal V_{K_a}}+\|v\|_{\mathcal V}\bigr).
\end{aligned}
\tag{4}
$$

For the binary cases these are equations (27)--(31) of [three-plus-one reduction](su4-three-plus-one-reduction.md) and (41)--(45) of [two-child reduction](su4-two-child-binary-reduction.md). For $211$ they are the complement estimate and equation (47) of [double-singleton form](su4-double-singleton-form.md); for the regular chart they are equations (26) and (32) of [regular normal form](su4-regular-normal-form.md). In particular, the second line is a Hamiltonian mixed **form** estimate. It is stronger than simply reading a mixed charge as a mixed Hamiltonian.

The original real Hamiltonian is unchanged at $s=0$ on every overlap. Thus its complementary equation uses (4), even where the derivative of the global deformation is a blend. No distorted mixed error is substituted into that real equation.

Unweighted localization, the form-domain bounds in (4), and the actual IMS identity already give

$$
\sum_{a,R}\left(
\|f_{a,R}\|_{\mathcal V_{K_a}}^2
+\|g_{a,R}\|_{\mathcal V_{Q_a}}^2
+\|u_{a,R,+}\|_{\mathcal V}^2
\right)\le C\|\xi\|^2.
\tag{5}
$$

The plus sign denotes a fixed padding, not a differentiated source. Finite overlap makes its contribution summable.

## Weighted complement equation

Test $(H+1)u=\xi$ with a local complementary vector $w$. The exact localized weak equation is

$$
q_{Q_a}[g,w]+\langle g,w\rangle
=\langle\chi_{a,R}\xi,w\rangle
-q_H[J_af,w]+\mathfrak c_{a,R}[u,w],
\tag{6}
$$

where $\mathfrak c_{a,R}$ is the ordinary localization commutator. The identity holds on the actual local form domain; it does not compress a supercharge to a presumed self-adjoint Dirichlet operator.

The needed commutator bound is

$$
|\mathfrak c_{a,R}[u,w]|
\le CR^{-1/2}\|u_{a,R,+}\|_{\mathcal V}
\|w\|_{\mathcal V_{Q_a}}.
\tag{7}
$$

For a slow cutoff, $|d\chi|=O(R^{-1})$. The weighted physical kinetic bound gives $\|\nabla u_{+}\|\le CR^{1/2}\|u_{+}\|_{\mathcal V}$, while the complementary gap absorbs the Yukawa shift and controls the uncancelled kinetic energy of $w$. The exact first-order form commutator therefore has (7), with room to spare.

A fixed fast cutoff is different: its derivative is bounded rather than $O(R^{-1})$. Its support is in the coercive collar $V_4\ge cR^2$, placed outside the support of the extracting bra. There $\|u_{+}\|\le CR^{-1}\|u_{+}\|_{\mathcal V}$ and the separate kinetic form is controlled. In the term with a derivative on $u$, use $\|w\|\le CR^{-1/2}\|w\|_{\mathcal V_{Q_a}}$ from (4). In the term with a derivative on $w$, use the coercive bound on $u$. Both give (7). This accounts for the fixed fast boundary without using eigenfunction exponential localization.

Put $w=Rg$ in (6), initially with finite radial truncation. The source term obeys

$$
R|\langle\chi\xi,g\rangle|
\le\varepsilon R\|g\|_{\mathcal V_Q}^2
+C_\varepsilon\|\chi\xi\|^2,
\tag{8}
$$

because $R\|g\|^2\le C\|g\|_{\mathcal V_Q}^2$. The mixed term and the cutoff term satisfy

$$
\begin{aligned}
R|q_H[Jf,g]|
&\le\varepsilon R\|g\|_{\mathcal V_Q}^2
+C_\varepsilon R^{-1}\|f\|_{\mathcal V_K}^2,\\
R|\mathfrak c[u,g]|
&\le\varepsilon R\|g\|_{\mathcal V_Q}^2
+C_\varepsilon\|u_+\|_{\mathcal V}^2.
\end{aligned}
\tag{9}
$$

Absorb three sufficiently small fixed $\varepsilon$ terms, sum, and use (5). Removing the finite radial truncation proves (2). There is no use of $(H-E)u=0$.

The same test with a coercive localized vector in place of $g$ proves

$$
\sum_R R\|\chi_{\mathrm c,R}R_H\xi\|_{\mathcal V}^2
\le C\|\xi\|^2.
\tag{10}
$$

Here the stronger gap $cR^2$ absorbs the source; the fixed-width and slow commutators are treated exactly as above with slightly enlarged coercive collars. This supplies the missing exterior form tail on the nonchannel part of the cover.

For any smooth compact $F$, write $F(H)=R_H\widetilde F(H)$, with $\widetilde F(\lambda)=(1+\lambda)F(\lambda)$ bounded. Consequently (2) and (10) apply to every $F(H)v$, uniformly in $v$.

## Retained current

The global charge-graph theorem for the balanced deformation gives

$$
|B_G[v,w]|\le C\|v\|_{\mathcal V}\|w\|_{\mathcal V}.
\tag{11}
$$

This is its first derivative at zero. It does not require identifying the given analytic family with the flow of $V$ at nonzero parameter. With the pullback convention of the deformation note, $B_G=-\partial_sq_s|_0$.

In a fixed splitting consider the actual holomorphic retained defect

$$
E_{a,R}(s)[f,h]
=q_s[J_af,J_ah]-k_{a,s}[f,h].
\tag{12}
$$

The existing fixed-vacuum transport estimates and the aligned-overlap estimates make this defect $O(R^{-1/2})$ on a fixed real interval, uniformly bounded on a fixed complex disk. The two-constants estimate used in the local Schur proofs makes it $O(R^{-\gamma})$ on a smaller circle about zero, for some fixed $\gamma>0$. Cauchy's formula therefore gives

$$
\left|B_G[J_af,J_ah]-B_a[f,h]\right|
\le CR^{-\gamma}\|f\|_{\mathcal V_{K_a}}
\|h\|_{\mathcal V_{K_a}}.
\tag{13}
$$

The same argument applies to the actual globally blended map, by its arbitrary-vector overlap form estimate. It compares with the direct finest chart on a refinement collar. It retains the given child map, including its bounded nonhomogeneous correction. Agreement of zero sections alone is not used to infer (13).

For the remaining terms expand $u_{a,R}=J_af_{a,R}+g_{a,R}$ and use (11). On the exterior $R>L$, (2) gives

$$
\sum_{a,R>L}\|g_{a,R}\|_{\mathcal V_Q}^2
\le CL^{-1}\|\xi\|^2.
\tag{14}
$$

Thus the mixed current has norm tail $O(L^{-1/2})$ after $R_H$ on both sides, and the complementary current has tail $O(L^{-1})$. In particular the negative balanced-fast term is small in the energy graph; a Hilbert-norm estimate by itself would not have justified that assertion.

## Partition and compactness

The principal second-order coefficient of $B_G$ is bounded, since $DV$ is bounded. Its IMS correction is therefore bounded by $C\sum|d\chi_a|^2|u|^2$. Slow transition terms have size $O(R^{-2})$. Fixed fast transition terms are supported in the coercive collar and have the tail supplied by (10). The derivative of the physical density is already part of the exact form. Consequently the signed partition identity introduces only a compact error after smooth energy factors.

For a finite physical-radius truncation, every slot of every displayed error has compact physical support, after fixed padding. The error is a form of differential order at most one in each slot, with the compact fast kernels retained. Smooth compact functions of $H$ provide arbitrary local elliptic regularity. Rellich compactness therefore makes each truncated, spectrally sandwiched error compact. Combining (10), (13), and (14) proves (3), with

$$
\|\mathcal K_F-\mathcal K_{F,L}\|
\le C L^{-\epsilon},\qquad
\epsilon=\min(\gamma,1/2)>0.
\tag{15}
$$

All required finite local coefficient and section derivatives grow at most polynomially on a radius-$L$ truncation. Elliptic localization therefore gives polynomial graph and first-position bounds for $\mathcal K_{F,L}$ and its adjoint. Optimization between those bounds and (15) gives the two-sided power tails used in the finite-time averaging construction.

## Smooth energy insertion

The same real form splitting gives the standard actual model-energy comparison without projecting out a child continuum. In the resolvent equation retain the exact $J_a$, the source commutator, and both mixed form terms. The retained form defect tends to zero, (2) controls the complementary input in the form graph, and (7) controls the slow cutoff. For fixed nonreal parameters this proves an exterior power tail for

$$
(K_a-z)^{-1}L_a-L_a(H-z)^{-1}
\tag{16}
$$

between the appropriate form graphs. The constants grow only polynomially in $|\operatorname{Im}z|^{-1}$ on a fixed bounded real spectral range. The almost-analytic formula then yields the corresponding compact, power-tailed difference

$$
f(K_a)L_aF(H)-L_af(H)F(H)
\tag{17}
$$

for smooth compact $f,F$. Local truncations again have polynomial graph bounds. Spectral factors need not preserve the physical cone: every cutoff is kept on its original physical slot during the resolvent identity. Equation (17) is the insertion estimate, not a support-preservation claim.

The argument also applies at ranks two and three, using their already established physical chart splittings. In particular it supplies the balanced-geometric version of the SU(3) compact current comparison with complete SU(2) children. It does not assert that a geometric generator differs by a bounded operator from a vacuum-extracted generator.

The domain and second-commutator construction for $G$, the bounded child corrections, and the final nonthreshold Mourre inequality are separate inputs. Equations (2)--(17) provide their actual arbitrary-vector current comparison. They do not by themselves give a limiting absorption principle at a child point threshold.
