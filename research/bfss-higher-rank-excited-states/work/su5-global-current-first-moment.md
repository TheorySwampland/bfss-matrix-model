# SU(5) global current and first moment

Date: 2026-10-20. Batch: 059. Status: assembly of a bounded weak current at rank five, including every inherited threshold, from the new protected cluster potential and the actual hybrid charge source. The resulting first spatial moment is uniform on every bounded positive energy set. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Let $H_5$ be the physical SU(5) BFSS Hamiltonian and let $\rho_5=\langle X\rangle$. For each finite $M>0$ there is a finite $C_M$ such that

$$
\boxed{
H_5\psi=E\psi,\qquad 0<E\le M
\quad\Longrightarrow\quad
\|\rho_5^{1/2}\psi\|^2\le C_M\|\psi\|^2.
}
\tag{1}
$$

The estimate includes arbitrary angular type, superspin, and child spectral behavior. In particular, it includes rank-five eigenvalues equal to a positive SU(4) child eigenvalue or to a sum of lower child eigenvalues. No distance from a cluster threshold occurs in its constant.

Consequently,

$$
\boxed{
\sum_{0<E\le M}\dim\ker(H_5-E)<\infty.
}
\tag{2}
$$

This is finiteness of the total point multiplicity, with all angular sectors included. It excludes positive point accumulation at zero and at every finite positive energy. It neither proves nor disproves existence of a positive eigenvalue.

The [rank-five nonthreshold current](su5-complete-child-current.md) is not an input for (1). Its strict-current margin degenerates at the thresholds addressed here. The present argument instead extends the bounded weak current of [SU(4) global first moment](su4-global-current-first-moment.md), using the two new constructions identified below.

## Principal potential

On the 36-dimensional five-center space, put

$$
w_5(Z)=\sum_T w_T(Z),
\qquad
w_T=\rho^{-5}\prod_{\substack{C\text{ internal node of }T\\ C\ne\{1,\ldots,5\}}}
\rho_C^{-9/2}.
\tag{3}
$$

The sum runs over the rooted binary cluster trees with equal coefficient one. This choice makes every compatible-tree contraction factor into the complete internal tree factor and the inherited macro tree sum.

The [rank-five cluster plateau construction](su5-cluster-plateau-geometry.md) supplies one smooth convex homogeneous degree-five potential $\Phi_5$ with protected plateaus in this order:

* Its binary $41$ and $32$ plateaus are independent of the full internal center coordinates.
* Its three-block $311$ and $221$ plateaus are independent of the complete 18-dimensional internal center coordinate.
* Its four-block $2111$ plateaus are independent of the selected 9-dimensional pair coordinate.

The order matters. Two different three-block modification tubes can overlap only in a protected binary region. Two pair modification tubes can overlap only in a protected $311$ or $221$ region. Every radius inflation stays inside the relevant earlier plateau. The nonzero corrections within each stage therefore have disjoint supports. This supplies a global convex assembly without adding a partition to the principal field.

The new normal calculation is needed particularly for $221$. Its compatible weight has

$$
A(x)=|x_1|^{-9/2}|x_2|^{-9/2},
\qquad
B(y,|x_1|^2,|x_2|^2),
\tag{4}
$$

so the smooth factor is generally anisotropic in the aggregate normal radius. The quadratic anisotropy cannot be treated as an arbitrary small fourth-derivative perturbation. The plateau note proves its exact cancellation in the weighted current and controls the remaining term by the slow radius-floor profile. For $311$, the complete internal factor

$$
A(x)=s^{-9/2}\sum_{p\subset\{1,2,3\}}\rho_p^{-9/2},
\qquad s=\rho_{\{1,2,3\}},
\tag{5}
$$

retains every nested pair singularity. Its favorable internal remainder controls the normal transition without treating those singularities as regular angular coefficients.

Set

$$
\begin{aligned}
q_5&=(5\Phi_5)^{1/5},
&
h_N&=(1+q_5/N)^{-4},
\\
\Psi_N'(u)&=u^4(1+u/N)^{-4},
&
U_N&=\Psi_N(q_5),
\\
A_N&=\tfrac12(\nabla U_N\cdot p+p\cdot\nabla U_N).
\end{aligned}
\tag{6}
$$

The plateau construction proves, with one fixed $c>0$,

$$
\operatorname{Hess}U_N\ge0,
\qquad
\mathcal R_{w_5}[U_N]\ge c h_N\rho,
\qquad N>0,
\tag{7}
$$

including all three transition stages. The proof of (7) retains the finite-$N$ composition derivatives. Positivity of the unbounded potential alone is not used to infer it.

## Actual chart current

Choose the fixed physical cover after fixing the plateau widths. Every comparison collar lies inside a principal plateau for its retained coarse partition. This is permitted by the [fixed-rank cluster cover](fixed-rank-cluster-cover.md), with its padded direct refinements. The complete model operators are

$$
\begin{array}{c|c|c}
\text{partition}&K_a&\text{active center dimension}\\ \hline
41&H_4+T_9&9\\
32&H_3\widehat\otimes1+1\widehat\otimes H_2+T_9&9\\
311&H_3+T_{18}&18\\
221&H_2\widehat\otimes1+1\widehat\otimes H_2+T_{18}&18\\
2111&H_2+T_{27}&27\\
11111&T_{36}&36.
\end{array}
\tag{8}
$$

For each proper partition, take the restriction of the same $U_N$ to its exact plateau as the macro potential. Extend that function independently of all matrix variables of the retained children. This defines the physical current even on noncommuting child configurations. In particular, every $H_4$, $H_3$, and $H_2$ in (8) remains the complete physical operator.

On a common refinement collar, the newly resolved center directions are inactive. The two principal fields agree exactly after the orthogonal mass-normalized Jacobi and Clifford identification. The contracted mass lists are included in the plateau construction, and equal-block exchanges preserve the resulting field.

Let $S_a^2=K_a$, and let $\mathcal E_{a,N}$ be the positive weighted current form of this macro potential. On the exterior,

$$
\begin{aligned}
\mathcal E_{a,N}[f]
&\ge c\|h_{a,N}^{1/2}R_a^{1/2}f\|^2,
\\
\|R_a^{-5/2}A_{a,N}f\|^2
+\|R_a^{-5/2}i[S_a,A_{a,N}]f\|^2
&\le C\mathcal E_{a,N}[f].
\end{aligned}
\tag{9}
$$

The constants are independent of $N$. Here $R_a$ is the full macro radius, comparable to the physical radius on the fixed chart. A fixed inner modification adds only a bounded complete-product form error.

The source estimate in (9) has a direct geometric control. Every proper cluster has size two, three, or four. If its radius is below a sufficiently small fixed fraction of the total radius, it lies in a protected $2111$, $311$, or $41$ plateau, and the corresponding blocks of the gradient and Hessian vanish. Outside those plateaus its radius has a fixed lower bound relative to the total radius. Applying this alternative to each tree factor controls the complete weight gradient uniformly over all nested scales. No positive lower bound on a child energy is used.

## Complete charge source

For a finite normalized-charge orbit $(\zeta_I)_I$ of an energy-$E$ eigenvector,

$$
H_5\zeta_I=E\zeta_I,
\qquad
\sum_I\|\zeta_I\|^2\le C\|\psi\|^2.
\tag{10}
$$

Each normalized supercharge is an isometry on the positive-energy eigenspace. The normalization therefore introduces no inverse-energy estimate: every unnormalized charge partner that enters the source has a factor $\sqrt E\le\sqrt M$.

For the corrected lift, fix one physical charge and split each input into its $q=\pm\sqrt E$ components. Those projections are orthogonal contractions. Use the $q$-dependent lift separately on each component; its matched partner is $h=qf$. Combining the two physical outputs costs at most a factor two in a squared weighted norm. This does not require a simultaneous eigenbasis for different supercharges.

The [all-rank bulk source](fixed-rank-bulk-threshold-source.md), combined with the new [rank-five hybrid source](su5-hybrid-weighted-source.md), gives actual padded coefficients satisfying

$$
\begin{aligned}
S_af_{a,I}&=h_{a,I}+B_{a,I}+N_{a,I},
\\
S_ah_{a,I}&=Ef_{a,I}+B'_{a,I}+N'_{a,I},
\qquad
h_{a,I}=q_I f_{a,I},\quad q_I\in\{-\sqrt E,\sqrt E\}.
\end{aligned}
\tag{11}
$$

The bulk and corrected refinement columns satisfy

$$
\sum_{a,I,R}R^5
\left(\|B_{a,I,R}\|^2+\|B'_{a,I,R}\|^2\right)
\le C_M\|\psi\|^2.
\tag{12}
$$

The ordinary geometric cutoff columns $N,N'$ are retained separately. They are not assigned the norm in (12).

The hybrid step is essential already inside the $41$ channel. If an internal SU(4) separation scale $L$ is much smaller than the outer scale $R$, the whole $H_4$ remains in the exact coarse model. Its internal interaction is not treated as a source with an outer weight. A corrected refinement lift is used only where its padded support has $R\le CL$. There its actual residual $O(L^{-5/2})$ has the required outer $5/2$ norm. The same rule applies to every further internal refinement.

The corrected lift has complete graph size $O(L^{-1})$, Hilbert size $O(L^{-3/2})$, and retained charge residual $O(L^{-5/2})$. Its inverse is taken only on the actual fast complementary gap. The parameter is a charge value $q$ with $|q|\le\sqrt M$, and no $q^{-1}$ or child spectral inverse appears. The refinement construction uses direct simultaneous refinements, including every product child and skip incidence; associativity of successive corrected lifts is unnecessary.

There is a bounded-overlap annular control sequence with

$$
\sum_R n_R^2\le C_M\|\psi\|^2.
\tag{13}
$$

The actual exterior fast complement has Hilbert norm $O(R^{-3/2})n_R$. Fast-boundary and potential-gate terms have every finite weight by [transverse eigenfunction localization](transverse-eigenfunction-localization.md), uniformly for $E\le M$. All these are estimates in the complete child Hilbert spaces.

## Projection switch

On a common collar let $T$ be the actual inner retained embedding, $P=TT^*$, and $g=(1-P)f$. The active macro coordinates are independent of this inner projection. Exact plateau compatibility gives

$$
[A_{a,N},P]=0,
\qquad
[i[S_a,A_{a,N}],P]=0.
\tag{14}
$$

The free macro dimension can now be 9, 18, or 27. The high-macro-momentum argument of [SU(4) projection switch](su4-projection-switch-current.md) uses only

$$
S_a^2=H_{\mathrm{int}}+T_{\mathrm{macro}}\ge T_{\mathrm{macro}},
\tag{15}
$$

the separated momentum cutoff, and three nested padded charge equations. Choose the high cutoff above $2\sqrt{2M+1}$. The same argument in each of these finitely many dimensions gives

$$
\|g_R\|+\|p_{\mathrm{macro}}g_R\|
\le C_M R^{-3/2}n_R.
\tag{16}
$$

Only the free macro derivative is improved in (16). It is not a bound of this size on the full child graph.

The final field has $|\partial^j\nabla U_N|\le C_jR^{4-j}$ for $j\le3$, uniformly in $N$. Therefore

$$
\left|\langle g_R,i[K_a,A_{a,N}]g_R\rangle\right|
\le C\left(R^3\|p_{\mathrm{macro}}g_R\|^2+R\|g_R\|^2\right)
\le C_M n_R^2.
\tag{17}
$$

The retained charge and cutoff-symbol defects have size $O(R^{-5/2})n_R$. Pairing those defects by (9), with both charge columns, leaves an arbitrarily small multiple of the positive current plus $C_{\epsilon,M}n_R^2$. The exact projection argument applies equally to a single inner child, a product of two inner children, or a direct simultaneous inner refinement.

## Ordinary partition

The hybrid source note provides the actual common refinement row. On a padded common fine patch, first apply the same inner retained adjoint to each coarse coefficient. The resulting retained representatives and the direct fine coefficient lie in one complete fine graph; their difference is $O(R^{-3/2})n_R$ and their charge defect is $O(R^{-5/2})n_R$. The graph estimate follows by subtracting their actual charge equations, after the Gaussian and phase comparison has supplied the Hilbert estimate. The corrected coarse lift has the exact retained left inverse, so it preserves this retained-row comparison.

This does not assign an $O(R^{-3/2})$ full-graph bound to a physical coarse complementary vector or to the lift correction. Those terms have only the $O(R^{-1})$ full-graph estimate. Their current is handled separately by the improved macro derivative in (16)–(17).

For a real squared partition $\sum_a\theta_a^2=1$, set

$$
P_\theta=\theta\theta^T,
\qquad
\Gamma_j=[P_\theta,\partial_jP_\theta],
\qquad
\nabla^\Gamma(\theta f)=\theta\nabla f.
\tag{18}
$$

On this common row, the signed IMS and partition-derivative terms cancel before taking the positive-current estimate. The common source has the norm (12). The off-row graph error costs at most

$$
CR^3(R^{-3/2}n_R)^2=Cn_R^2.
\tag{19}
$$

The row curvature annihilates the common row, and its remaining terms have the same bound. Projection changes contribute (17). Summing the finite incidence family and the bounded-overlap annuli gives

$$
|\text{assembled ordinary-current error}|
\le\epsilon\mathcal E_N+C_{\epsilon,M}\|\psi\|^2.
\tag{20}
$$

Here $\mathcal E_N$ is the positive principal form after the signed cancellation. It is not an unsigned sum of independently localized currents. Exact agreement of the principal fields on the physical comparison supports is provided by the ordered plateau construction, so the row identity uses the field in (6).

## Weak current and absorption

For an inner product conjugate-linear in its first slot, put $F=B+N$, $G=B'+N'$, and $D_{a,N}=i[S_a,A_{a,N}]$. The exact two-column weak identity is

$$
\begin{aligned}
\mathcal C_{a,N}[f_{a,I}]
={}&2\operatorname{Re}i\left(
\langle G_{a,I},A_{a,N}f_{a,I}\rangle
-\langle A_{a,N}h_{a,I},F_{a,I}\rangle
\right)
\\
&+2\operatorname{Re}
\langle F_{a,I},D_{a,N}f_{a,I}\rangle.
\end{aligned}
\tag{21}
$$

Both ordinary cutoff columns remain in (21) until the signed calculation (20). For the bulk columns, (9), (10), (12), and Young's inequality give

$$
|\text{bulk source pairing}|
\le\epsilon\mathcal E_N+C_{\epsilon,M}\|\psi\|^2.
\tag{22}
$$

For each fixed $N$, the first-order coefficients are bounded. Product resolvent regularization and an auxiliary compact cutoff therefore justify (21) from the unweighted charge graphs. The compact cutoff is removed first, with constants permitted to depend on fixed $N$. The same compact approximants carry the covariant row identity (18). This procedure does not presume a first spatial moment or differentiate a source.

Choose $\epsilon$ small enough to absorb (20) and (22). The result is

$$
\boxed{\mathcal E_N\le C_M\|\psi\|^2,\qquad N>0.}
\tag{23}
$$

The constant is uniform for every $0<E\le M$. The potential and all plateau margins are fixed geometrically; the fast inverse uses a fixed exterior radius depending on $M$; the charge partners are bounded by $\sqrt M$; and the momentum split uses only $M$. There is no Hamiltonian time average or strict child-current gap in this argument.

## Reconstruction

The retained mass in (9) controls the physical state on the cover. The complementary mass is summable since

$$
\sum_R R\,(R^{-3/2}n_R)^2
\le C\sum_R n_R^2.
\tag{24}
$$

The retained comparison differences obey the same bound. The compact core and the coercive transverse pieces were already accounted for before projection. Since every chart radius is comparable to $\rho_5$, (23) implies

$$
\int \rho_5
\left(1+\frac{C\rho_5}{N}\right)^{-4}
|\psi|^2
\le C_M\|\psi\|^2.
\tag{25}
$$

The weight increases to $\rho_5$. Monotone convergence proves (1).

For normalized positive eigenvectors with $E\le M$, (1) gives

$$
\|\mathbf 1_{\rho_5>R}\psi\|^2\le C_M/R.
\tag{26}
$$

On each fixed physical ball, the eigen-equation and bounded local polynomial coefficients give a uniform ordinary local $H^1$ bound. Rellich compactness and (26) make the family precompact in $L^2$. An orthonormal family of eigenvectors, including bases in repeated eigenspaces, cannot be precompact if its cardinality is infinite. This proves (2).

The first moment also yields separate kinetic, quartic, and absolute Yukawa expectations by the established cutoff localization argument. It supplies the bounded-energy point-finiteness input needed by a subsequent rank induction. The proof above is a fixed-rank-five eigenstate theorem; it does not assert a threshold limiting absorption principle, higher spatial moments, or an all-rank current construction.
