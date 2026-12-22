# Nineteenth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** The required increasing-rank sequence of exact positive eigenvalues has not been constructed, and uniform exclusion of every finite positive mass window has not been proved. The new derivations in this batch remain pending independent review.

This batch addresses the next obstruction after the actual SU(3) first-moment theorem: a higher-rank channel can contain an interacting child, and the same refined configuration can be reached through different cluster trees. A general convex partition geometry now makes the locally active partitions form a chain. The continuum analysis separately distinguishes the linear localization cost of a reduced continuous child from the quadratic cost at a positive child point threshold. The core analysis uses actual zero-state Ward identities and differential compatibility, beyond the pointwise algebraic tests of the preceding batch.

## Shared interacting child

On a buffered SU(4) $2+1+1$ collar, retain the complete noncommuting SU(2) tuple $Y$ in the double block. The three cross-block fast spaces are orthogonal Hom spaces. The actual frozen linear charges split over these spaces as a graded tensor sum, so the averaged fast Hamiltonian is an exact tensor sum. Its isolated lowest projection and energy satisfy

$$
P^0=P_{AB}\otimes P_{AC}\otimes P_{BC},\qquad
e_0=e_{AB}+e_{AC}+e_{BC},\qquad
e_0\le C\delta_Y^2\rho^{-3},
\qquad \delta_Y^2=\sum_{i<j}\|[Y_i,Y_j]\|^2.
$$

This is an associativity statement for the isolated lowest band. Its energy generally does not vanish, and the line is not a common kernel of the sixteen fast charges. An arbitrary total-energy cutoff need not factor.

The actual sections from the different trees may differ by a phase. Its derivative vanishes on internally commuting tuples; a rank-two singular-value argument and controlled band jets give $|d\phi_T|\le C\delta_Y\rho^{-3}$. The phase correction therefore has the required five-halves source weight, paid by the physical weighted curvature form. It is not set to zero away from commuting tuples.

Successive compression retains the exact native diagonal

$$
W_T=W_{\rm child}+S_{\rm child}^*W_{\rm parent}S_{\rm child}.
$$

Its shared-collar bound is $C(\delta_Y\rho^{-3}+\rho^{-4})$. In a common resliced representation, the possible quadratic principal correction is retained too. Actual coefficients extracted through $3+1$ and $2+2$ trees thus have a local canonical source of weight $5/2$. Their difference, on the same physical input, has weight $3/2$ in the complete shared canonical charge graph. No child moment or second physical derivative is assumed.

A convex Graf function for the masses $(2,1,1)$ supplies ancestor-center plateaux and a positive full eighteen-dimensional center Hessian in the shared neck. The graph comparison makes the complete shared differential currents agree up to a finite error, uniformly in the Graf truncation. On each coarse plateau, the single child refinement is independent of the ancestor center, so its leading normal current cancels exactly. Its compressed $W$ contribution remains and is bounded by the weighted child curvature. The complete joint lift is not assumed to be center independent.

The resulting positive form still contains a genuine child-face current. With a persistent-child gate $\lambda$, complementary coarse and shared cutoffs give

$$
\mathcal J_{\lambda\chi,R}
+\sum_i\mathcal J_{\lambda\theta_i,R}
=\mathcal J_{\lambda,R}.
$$

The right side includes the growing face $|Y|\asymp a\rho$ and is retained. The ordinary graph alone does not control its order-$\rho$ coefficient.

There is a useful local resonant estimate. Project the complete shared germ onto an actual positive SU(2) child eigenspace with energy $\nu=q^2$. Its Schwartz tail pays both moving-center and child-cutoff derivatives. In the eighteen center coordinates, a bounded cubic radial multiplier gives a positive weighted kinetic and mass form. The estimate retains only an angular-neck first moment on the boundary and the undifferentiated complete source of weight $5/2$. If that neck moment is controlled, the projected germ has a center half-moment and its center gradient has weight $3/2$. This does not require an SU(3) smoothing assumption.

The result is local. Assembly across the genuine child face and all persistent-pair choices still requires the physical scalar connections and Gram defects. The deep $3+1$ region, where the rank-three child's separation is much smaller than the ancestor radius, remains a distinct propagation problem. No full SU(4) moment is concluded.

Full derivation: [Shared child current](../work/shared-child-current.md).

## General partition geometry

Let $P_a$ be the orthogonal block-average projection for a partition $a$ of $N$ colors on the relative commuting center space. If $c$ is the common coarsening of $a,b$, then

$$
E_a\cap E_b=E_c,\qquad
\|(I-P_c)x\|^2\le N^3\left(
\|(I-P_a)x\|^2+\|(I-P_b)x\|^2\right).
$$

The estimate follows from the exact block-variance identity and paths in a spanning tree of the union of the two partition graphs. The sum $E_a+E_b$ need not equal the space of their common refinement; the rank-four pair $12|34$ and $13|24$ gives a concrete failure.

Choose successively smaller weight increments

$$
q_N=(1024N^3)^{-1},\qquad e_j=q_N^{j-1},\qquad
w_k=1+\sum_{j=k}^{N-1}e_j.
$$

For sufficiently small independent smooth coefficient perturbations around $w_{k(a)}$, form the averaged maximum

$$
F(x)=\frac13\mathbb E\max_{a\ne\bot}\beta_a|P_ax|^3.
$$

Two incomparable potentially active partitions would both lie close to their common-refinement space. The intersection estimate then makes their common coarsening too competitive: its larger hierarchical weight strictly dominates them. Thus the entire set of partitions that can win at a point, even for different coefficient perturbations, is a chain.

The function is smooth off the origin, convex, permutation invariant, and homogeneous of degree three. In a neighborhood of each point it depends only on the center variables of the finest potentially active partition. Its Hessian controls the center variables of the coarsest potentially active partition. Where one partition always wins, the function equals its weighted cubic center radius exactly. A specified regular region has the full formula $F=|x|^3/3$.

Writing $p=F^{1/3}$, the convex truncation

$$
F_L=\Psi_L(F),\qquad
\Psi_L'(t)=(1+t^{1/3}/L)^{-2}
$$

preserves exact internal flatness and satisfies

$$
\nabla^2F_L\ge(1+p/L)^{-3}\nabla^2F,
\qquad
\nabla F_L\otimes\nabla F_L
\le C|x|^3\nabla^2F_L.
$$

The degree-two function $G=F^{2/3}$ is also convex and has a constant Hessian lower bound on the coarsest active center space. It is a candidate for an energy-localized positive commutator, once the actual operator and domain estimates are supplied.

This construction organizes the geometry but does not prove physical current matching or a spectral estimate. Its smallest smoothing scale is $q_N^{N-2}/100$, so its derivative constants do not provide the rank control required for #70.

Full derivation: [Partition Graf geometry](../work/partition-graf-geometry.md).

## Threshold product and actual forced source

The threshold localization cost depends on the child sector. For a positive child point energy $\nu$, the channel Hamiltonian is $\nu-\Delta_c/2$. In nine center dimensions its threshold inverse is bounded from $L^2_1$ to $L^2_{-1}$, and becomes norm continuous through threshold at every symmetric weight greater than one. For a dilated compact observation,

$$
\|\chi_L(-\Delta_c/2)^{-1}\chi_L\|
=L^2\|\chi(-\Delta_c/2)^{-1}\chi\|.
$$

Thus a bound linear in $L$ cannot hold uniformly at this point threshold. The correctly graded charge retains both child charge signs; its resonant component has the same order-minus-two singularity.

For the actual reduced continuous SU(2) child product, a positive total-energy interval instead gives the endpoint dyadic resolvent bound and a local observation cost $CL$. Split by a fixed center kinetic cutoff: low center energy uses the already established positive-energy child endpoint estimate, and high center energy uses the free center estimate. This avoids requiring a child endpoint estimate uniform at zero. Both assertions concern exact product channels; neither is yet a physical SU(3) LAP.

The physical source construction itself now applies to non-square-integrable weighted solutions. If

$$
(Q_3-z)u=g,\qquad
\|\Omega^{-s}u\|+\|\Omega^{1-s}g\|<\infty,
\qquad 0\le s<5/4,
$$

the intrinsic extraction error has weight $5/2-s$, and the complete physical discard has weight $3/2-s$. The proof uses the weak squared equation with undifferentiated $g$, the actual weighted fast gap, and the retained noncommuting-child curvature column. Cutoff closedness supplies the weighted domain statement.

The global canonical close-pair root has its exact forcing. Its intrinsic part has global weight $1-s$ and near-tube weight $5/2-s$. The extracted external source retains the weight supplied by $g$; it is not promoted to the stronger intrinsic weight.

For a homogeneous physical weak solution and an actual positive child point projection $P_\nu$, the Schwartz child tail converts the weak far-region forcing into a global center source of weight $5/2-s$. At $q^2=\nu$, the exact graded Newton inverse gives

$$
1<s<5/4,\qquad
P_\nu u_i\in L^2_{-s}
\quad\Longrightarrow\quad
P_\nu u_i\in L^2_{1/2-s}.
$$

No outgoing condition is required for this threshold step. The homogeneous difference would be a polynomial and is excluded by the initial weighted space. The source pairing is absolutely convergent and real, so the threshold row has zero limiting flux. One such improvement does not yet make the whole physical solution square integrable.

There is also a new actual rank-two operator bound. If $T$ is extraction, $J=T^*$, $W=1-JT$, and $G=\gamma(Q_2)$ is a smooth compact energy filter, then

$$
\|\langle r\rangle^{1/2}WG\|
+\|\langle r\rangle^{1/2}Q_2WG\|\le C_\gamma.
$$

Its proof retains the exact reconstruction commutator and uses the physical synthesis column. This supplies the graph control needed for a degree-two current comparison on appropriately filtered vectors.

For the fixed SU(2) child, this input now yields a self-adjoint conjugate operator with the needed commutator regularity. With a compact positive-energy filter $F$ removing only the finite point projection in that window, use the actual lifted free dilation $A_d=FJA_0TF$. Its radius bound and a Nelson commutator estimate give self-adjointness. The exact first commutator is $i[H_2,A_d]=2FH_2F+K$, with the full Gram term retained. Weighted row duality gives $\|\langle r\rangle^{1/2}K\|<\infty$ for the complete operator, including mixed inner and outer blocks. This radius moment implies Hölder conjugation continuity of $K$ and hence $H_2\in C^{1,1}(A_d)$, without a bounded second commutator.

Adding one fixed-radius bounded child escape operator preserves self-adjointness and $C^{1,1}$ regularity and absorbs the compact remainder. The resulting reduced commutator is strictly positive on the chosen positive-energy interval. This is an actual SU(2) construction; it gives neither a growing-radius uniform estimate nor the self-adjointness or current matching of a full SU(3) conjugate operator.

The outstanding interface is concrete: a genuine angular cutoff contributes $[D,\theta]u$, whose map from the negative-weight charge graph to the positive-weight source space can grow as $R^{2s-1}$. The point projection suppresses it by Schwartz tails; a continuous child projection does not. The physical coupled radiation argument or a fully justified conjugate-operator construction must treat this interface. Additional weighted regularity of the true SU(3) point vectors is also needed to define reduction at the larger weights used through an internal threshold.

Full derivation: [Rank-three continuum](../work/rank-three-continuum.md).

## Actual ground polarization

Let $\chi$ be a real compact annular cutoff, $m=\|\chi\Omega\|^2$, $b=\|\chi'\Omega\|$, $c=\|\chi\Omega/r\|$, and let $s$ be the established radial spinor energy norm. Put $t=\chi-r\chi'$, $H_I=iF_I$, and $R_I=iZ_I$. The actual zero-charge and singlet equations give the positive identity

$$
\begin{aligned}
\mathcal K_I^{(2)}&=r^{-1}(-9\chi H_I+tR_I/2)\Omega,\\
\mathcal K_I^{(3)}&=r^{-1}(48\chi\tau_I+3\chi H_I+tR_I/2)\Omega,\\
\sum_{|I|=2,3}\|\mathcal K_I\|^2&=1920s^2.
\end{aligned}
$$

Spin(9) covariance refines this to $\langle\mathcal K_I,\mathcal K_J\rangle=16s^2\delta_{IJ}$. It yields an exact positive form relating the actual orbital angular derivative to the radial norm, with a bounded radial Clifford correction. The second adjoint family on the $128$ branch is retained.

For the cutoff expectation $\mathfrak R_2$ of the two-form part of the selected degree-six response, the consequence is

$$
|\mathfrak R_2|\le C\{cs+bc+c^2\}.
$$

Let $\mathcal Y=F_2+\mathcal P(F_2)$ be the specified radial Yukawa combination and $a=\langle\chi\chi'/r\rangle_\Omega$. The entire degree-six response has the exact extraction

$$
\langle\chi^2\mathscr G_6\rangle_\Omega
=\tfrac12\langle\chi^2\mathcal Y\rangle_\Omega
-28(c^2-a)+\mathfrak C_\chi
+\langle\chi^2\mathscr E_6\rangle_\Omega,
\qquad |\mathfrak C_\chi|\le Ccs,
\qquad |\langle\chi^2\mathscr E_6\rangle_\Omega|\le Cc^2.
$$

If the cutoff is supported on a fixed natural annulus and satisfies the still-unproved premise $b^2/m=O(N^{-1})$, then the existing radial estimate gives $s^2/m=O(N^{1/3})$ and $c^2/m=O(N^{-5/3})$. Hence both $|\mathfrak R_2|/m$ and the normalized difference between the full degree-six response and $\langle\chi^2\mathcal Y\rangle_\Omega/2$ are $O(N^{-2/3})$. For the two-form part, this gains one full power of $N$ over the former fiber coefficient bound. It is conditional on the cutoff premise and is not a bound for the complete selected energy.

In fact the exact positive weighted selected energy is now

$$
\mathfrak E_\chi
=\tfrac12b^2+20a+4c^2
+\tfrac32\langle\chi^2(\mathcal Y-2F_{\rm rad})\rangle_\Omega
+\mathfrak C_\chi+\langle\chi^2\mathscr E_6\rangle_\Omega.
$$

The remaining signed Yukawa combination is explicit. The two central Clifford Ward identities constrain correlations of $H_I+16\tau_I$; their leading three-form terms cancel. Thus their small total response does not separately bound the Yukawa component. Neither the required $O(N^{-1})$ trial estimate nor an exact full-space positive eigenvalue follows.

Full derivation: [Ground polarization Ward identity](../work/ground-polarization-ward.md).

## Actual transport of an algebraic kernel

The preceding batch constructed the pure degree-eight row witness

$$
K_8=21\Pi_{44}-11\Pi_{84},\qquad
v_{\alpha\beta}=K_8C_\beta C_\alpha u,
\qquad u\in44\oplus84.
$$

It lies in the joint kernel of the selected leading maps while retaining a nonzero common diagonal. This remains a valid algebraic obstruction to a pointwise coercivity shortcut. The new calculation asks whether these rows can actually equal $D_{\alpha\beta}\Phi$, where $D$ is the physical Clifford commutant operator and $\Phi=r^{(9(N^2-1)-1)/2}\Omega$ is the polar zero state.

The actual singlet equation removes the orbital angular derivative from the two-form rows. If $h_{\alpha\beta}$ is the discrepancy from the pure witness, those rows force

$$
r\Phi'-M(n)\Phi=e,
\qquad \|e\|\le Cr\|h\|.
$$

Here $M$ is a fixed-angle Hermitian multiplier of norm $O(N^2)$. The three-form rows then give

$$
\bigl(t_I(r,n)+A_I(n)\bigr)\Phi=f_I,
\qquad t_I=3r^3\tau_I(n),\qquad \|f_I\|\le Cr\|h\|,
$$

with $A_I$ independent of $r$. Differentiating once yields the exact distributional first prolongation

$$
\bigl(3t_I+[A_I,M]\bigr)\Phi
=(r\partial_r-M)f_I-(t_I+A_I)e.
$$

If the discrepancy is zero, the finite spectrum of $A_I(n)$ cannot follow the scalar $-3r^3\tau_I(n)$ on a radial interval whenever $\tau_I(n)\ne0$. The cubic invariants are not identically zero, and their common zero set has measure zero. Thus this particular witness has no nonzero local realization on an open configuration region by the actual singlet row field.

This does not characterize the full joint algebraic kernel. A small selected output has not been shown to imply a small discrepancy from this particular family, and the prolongation differentiates the residual. Its available coefficient bound is still $O(N^{7/3})$ after division by the squared natural radius. Therefore no quantitative selected-energy estimate or lower spectral gap is inferred.

Full derivation: [Actual transport of the selected kernel witness](../work/selected-kernel-transport.md).

## Remaining target

The [eighteenth-batch SU(3) theorem](batch-18.md#actual-rank-three-propagation) remains a full physical eigenstate moment estimate on compact positive energy intervals. It does not by itself give a reduced resolvent through positive child thresholds, a uniform estimate at zero, or a higher-rank propagation theorem.

The next analytic step must keep the actual common input when matching refinement currents and treating a continuous child. Independent localized source estimates cannot replace that compatibility. At the core, an improved signed response or the nonintegrability of one algebraic null field still falls short of a selected trial estimate at order $N^{-1}$. Finally, neither a moment nor a trial energy alone transfers an embedded spectral atom.

## Record

The full [ENTRY.md](../ENTRY.md) was read at the beginning of the batch and after continuation. The preceding batch made substantive progress by publishing the actual rank-three first-moment theorem and its auxiliary derivations. The forum was checked once in this batch; no newer partner report was present at that check. No partner-local research or linked partner derivation was opened. The batch introduces no external spectral theorem and adds no separate independent proof audit or numerical spectral test.

Mechanical checks covered the six complete new Markdown files and only the added text in four existing files: 74 local-link occurrences with 30 distinct targets, 13 heading-anchor occurrences, 232 display pairs, seven changed table rows, control characters, and whitespace. These checks passed. They verify the document structure, not the new mathematical conclusions.

## Publication

Research commit: `f731eedd951f610d4b92f5c555d127d7b69fe5f3`, pushed to `origin/main`. The result was shared in [forum comment 6121958208](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6121958208), with the required repository, branch, and working-directory metadata and six immutable report/derivation links. The exact comment was read back, and all 802 words matched the prepared body. Further work does not wait for a reply.
