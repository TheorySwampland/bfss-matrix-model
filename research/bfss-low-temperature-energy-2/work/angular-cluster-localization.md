# Angular cluster localization and rank budget

Two estimates avoid a minimum-gap hypothesis. First, the entire low-energy spectral subspace of the actual angular Hamiltonian injects into a shrinking tube around the full commuting set, including all collision strata. Second, a fixed-axis spectral forest with retained buffer colors controls the aggregate cross-block commutator cost and charges each matrix-coordinate sector only once. Neither estimate replaces the coupled heat trace by normal oscillators.

The [entry](../ENTRY.md) was read in full. The actual angular operator and its lower bound are those of [radial angular pressure](radial-angular-pressure.md). The rank-uniform finite-matrix approximation is the recorded theorem in the earlier unit's [valley commuting approximation](../../bfss-low-temperature-energy/work/valley-commuting-approximation.md), used through [commuting probe reduction](commuting-probe-reduction.md). The angular Gibbs consequence additionally uses the constructed [uniform angular ground trial](uniform-angular-ground-trial.md). The simple random spectral-bin estimate itself is already in the earlier unit and is not claimed as a new result here.

## Low-energy localization including collision strata

Write

\[
B_N(y)=\frac{-\Delta_S+\kappa_n}{4N^2y^2}+V_y+\mathcal F_y,
\qquad \|\mathcal F_y\|\le8N^2y,
\qquad B_N(y)\succeq-b_N,
\]

where \(b_N=C_0(N^2-1)^{1/3}\) is the established global angular lower-bound remainder. Let \(\mathcal M\) be the cone of commuting traceless Hermitian nine-tuples, and define on the unit sphere

\[
d_{\mathcal M}(\omega)=\operatorname{dist}(\omega,\mathcal M).
\]

This function is gauge invariant and one-Lipschitz. At physical radius \(X=\sqrt{2N}\,y\omega\), its square is

\[
d_{\mathcal M}(\omega)^2
=\frac{\operatorname{dist}(X,\mathcal M)^2}{2Ny^2}.
\]

Set \(a=1/13122\). The existing matrix approximation theorem gives the pointwise inequality

\[
d_{\mathcal M}(\omega)^2
\le4096\left(\frac{V_y(\omega)}{N^2y^4}\right)^a.
\tag{1}
\]

Fix \(e\ge0\), and let \(P_e=\mathbf1_{(-\infty,N^2e]}(B_N(y))\). Every normalized vector \(\Psi\) in this complete spectral subspace satisfies

\[
\langle V_y\rangle_\Psi
\le N^2e+8N^2y,
\]

since the angular kinetic term is nonnegative. Concavity in (1) therefore proves

\[
\boxed{
P_e d_{\mathcal M}^2P_e
\preceq4096\Lambda(e,y)^aP_e,
\qquad
\Lambda(e,y)=\frac e{y^4}+\frac8{y^3}.
}
\tag{2}
\]

This is an operator compression bound valid on all linear combinations of low-energy eigenvectors. It is stronger than a statement about one chosen angular Gibbs density.

Let \(\epsilon>0\), and suppose

\[
\eta=\frac{4096\Lambda(e,y)^a}{\epsilon^2}<1.
\]

Choose a Lipschitz scalar cutoff \(\chi\), equal to one on \(d_{\mathcal M}\le\epsilon\), zero on \(d_{\mathcal M}\ge3\epsilon/2\), together with a complementary cutoff \(\chi_c\) satisfying \(\chi^2+\chi_c^2=1\) and \(|\nabla_S\chi|^2+|\nabla_S\chi_c|^2\le C/\epsilon^2\). Then

\[
\|\chi\Psi\|^2\ge1-\eta
\qquad(\Psi\in\operatorname{ran}P_e,\ \|\Psi\|=1).
\tag{3}
\]

The exact angular IMS identity retains the original potential and Yukawa terms. Using \(B_N\ge-b_N\), it gives

\[
\langle\chi\Psi,B_N\chi\Psi\rangle
\le N^2e+\eta b_N+\frac{C}{N^2y^2\epsilon^2}.
\tag{4}
\]

Let \(\mathcal U_{2\epsilon}=\{\omega:d_{\mathcal M}(\omega)<2\epsilon\}\), and let \(B_{N,\mathcal U_{2\epsilon}}^D(y)\) be the physical angular Dirichlet form restriction to that open tube. The cutoff has support strictly inside this tube. Equations (3)–(4), followed by min-max on the injective map \(\Psi\mapsto\chi\Psi\), prove

\[
\boxed{
\operatorname{Tr}\mathbf1_{(-\infty,N^2e]}(B_N(y))
\le
\operatorname{Tr}\mathbf1_{(-\infty,E']}\!\left(B_{N,\mathcal U_{2\epsilon}}^D(y)\right),
\quad
E'=\frac{N^2e+\eta b_N+C/(N^2y^2\epsilon^2)}{1-\eta}.
}
\tag{5}
\]

The Dirichlet restriction has compact resolvent, even if the tube boundary is not smooth, because its form domain is a closed subspace of the compact-sphere \(H^1\) form domain. Lipschitz multipliers suffice for IMS; smooth invariant approximants give the same form limit.

For example, when \(\Lambda<1\), take \(\eta=\Lambda^{a/2}\) and \(\epsilon=64\Lambda^{a/4}\). As \(y\to\infty\) with \(e\) bounded, the tube radius and the relative energy loss both tend to zero uniformly in rank. The normalized cutoff error is \(C/(N^4y^2\epsilon^2)\), while \(b_N/N^2=O(N^{-4/3})\). No minimum pair gap, regular-stratum tube, or transverse ground-state assumption enters (5). The remaining restricted operator still contains every singular cluster and every interaction.

## Actual angular Gibbs concentration

The uniform angular ground trial and its recorded heat bound give, for \(y\ge1\) and \(\beta\) in a compact positive interval \(I\),

\[
\frac{\langle B_N(y)\rangle_{\beta,B}}{N^2}
\le C_I\log(e+y).
\]

Consequently

\[
\frac{\langle V_y\rangle_{\beta,B}}{N^2y^4}
\le\frac{C_I\log(e+y)+8y}{y^4}
\le C_Iy^{-3}.
\]

Using (1) and Jensen gives the actual angular estimate

\[
\boxed{
\langle d_{\mathcal M}^2\rangle_{\beta,B}
\le C_Iy^{-1/4374},
\qquad
\Pr_{\beta,B}\{d_{\mathcal M}>\epsilon\}
\le C_I\epsilon^{-2}y^{-1/4374}.
}
\tag{6}
\]

The small exponent is inherited from the existing finite-matrix theorem and is not claimed optimal. This controls distance to the full commuting cone, not distance to a separated regular stratum.

## Retained-buffer spectral forest

The following finite-dimensional construction applies pointwise to any Hermitian tuple. Fix one Hermitian matrix \(A\), for example one fixed spatial combination of the nine matrices. Every projection in the construction is spectral for this same \(A\).

At a node \(v\), let \(P_v\) have rank \(n_v\). Partition the spectrum of \(A\) on its range into shifted bins of width \(\ell_v\). In each bin reserve a collar of width \(b_v<\ell_v/2\) at each endpoint. Let \(Q_v\) project onto all collar eigenvalues in the node, and let \(P_{v,j}\) project onto the remaining bin cores. Retire \(Q_v\), keeping all matrix coordinates incident to it, and refine only the core children. Thus

\[
P_v=Q_v+\sum_jP_{v,j},\qquad
q_v=\operatorname{rank}Q_v,\qquad
\sum_jn_{v,j}=n_v-q_v.
\]

The buffer is not treated as an independent block: its couplings to every other color remain among the retained coordinates.

For one Hermitian matrix, define the buffer-incident and core-cross dimensions

\[
\mathsf B_v=2q_vn_v-q_v^2,
\qquad
\mathsf F_v=(n_v-q_v)^2-\sum_jn_{v,j}^2.
\]

The first quantity includes the full buffer block and both off-diagonal directions connecting it to the node's core. For any finite forest, the exact dimension identity is

\[
\boxed{
\sum_v(\mathsf B_v+\mathsf F_v)
+\sum_{\text{terminal core }l}n_l^2=N^2.
}
\tag{7}
\]

It follows by summing \(\mathsf B_v+\mathsf F_v=n_v^2-\sum_jn_{v,j}^2\). Hence even an arbitrarily unbalanced forest cannot accumulate a cubic-rank coordinate cost. The full tuple and fermion dimensions multiply these counts only by fixed factors. Global trace constraints can only reduce the dimension.

Define the actual core-cross part of a matrix \(X_I\) by

\[
F_{v,I}=\sum_{j\ne k}P_{v,j}X_IP_{v,k}.
\]

Different sibling cores have a genuine spectral distance at least \(2b_v\). Each matrix entry is separated at most once in the forest, so the pieces \(F_{v,I}\), and their commutators with \(A\), are mutually orthogonal in Hilbert–Schmidt norm. Therefore

\[
\boxed{
\sum_v4b_v^2\|F_{v,I}\|_{\mathrm{HS}}^2
\le\|[A,X_I]\|_{\mathrm{HS}}^2.
}
\tag{8}
\]

There is no depth factor. The identity uses \([A_v,P_vX_IP_v]=P_v[A,X_I]P_v\), which holds because every \(P_v\) is spectral for the same \(A\). Rechoosing a different matrix direction inside a child would create compression-commutator terms; that extension is not asserted here.

## Averaged buffer budget

Average each bin origin uniformly, conditionally on the earlier choices. Suppose \(b_v/\ell_v\le\varepsilon_k\) at depth \(k\), and put \(\varepsilon_{\rm tot}=\sum_k\varepsilon_k\). For any fixed positive matrix \(S\), the conditional expectation of a node's buffer projection is \((2b_v/\ell_v)P_v\). Node projections at a fixed depth are orthogonal. Thus, with \(Q_{\rm tot}=\sum_vQ_v\),

\[
\boxed{
\mathbb E_{\rm shift}\operatorname{Tr}(Q_{\rm tot}S)
\le2\varepsilon_{\rm tot}\operatorname{Tr}S,
\qquad
\mathbb E_{\rm shift}\operatorname{rank}Q_{\rm tot}
\le2\varepsilon_{\rm tot}N,
\qquad
\mathbb E_{\rm shift}\sum_v\mathsf B_v
\le4\varepsilon_{\rm tot}N^2.
}
\tag{9}
\]

The last inequality uses \(\mathsf B_v\le2Nq_v\). For \(S=\sum_IX_I^2\), all buffer-incident coordinates have the bound

\[
\begin{aligned}
\sum_I\|X_I-(1-Q_{\rm tot})X_I(1-Q_{\rm tot})\|_{\mathrm{HS}}^2
&\le2\operatorname{Tr}(Q_{\rm tot}S),\\
\mathbb E_{\rm shift}\sum_I\|X_I-(1-Q_{\rm tot})X_I(1-Q_{\rm tot})\|_{\mathrm{HS}}^2
&\le4\varepsilon_{\rm tot}\sum_I\operatorname{Tr}X_I^2.
\end{aligned}
\tag{10}
\]

This weighted statement handles rare large-radius colors directly. It does not infer radius control from rank fraction alone. The buffer coordinates remain in the decomposition; (10) is their norm budget, not permission to discard their heat contribution.

For \(A=X_1\), summing (8) over the other matrices gives

\[
\sum_{v,I}4b_v^2\|F_{v,I}\|_{\mathrm{HS}}^2
\le\frac{2V(X)}N.
\tag{11}
\]

If \(2b_v\ge g>0\) at every actual split, the angular Gibbs estimate preceding (6) consequently implies

\[
\boxed{
\mathbb E_{\beta,B}\frac{\sum_{v,I}\|F_{v,I}\|_{\mathrm{HS}}^2}{2Ny^2}
\le\frac{C_I}{g^2y},\qquad y\ge1.
}
\tag{12}
\]

This is an aggregate actual-state estimate. It allows densely crowded spectra because collar colors and unresolved core blocks are retained. It does not guarantee that a given choice of widths produces a nontrivial rank split.

## Quantitative target for heat induction

The geometric accounting identifies which local costs could survive arbitrary singular cluster depth. For an unbuffered rank split \(n\to(n_1,\ldots,n_k)\), put \(\Delta=n^2-\sum_i n_i^2\). Along any complete split tree,

\[
\sum_v\Delta_v\le N^2,
\qquad
\sum_v(k_v-1)\le N-1,
\qquad
\prod_v\frac{n_v!}{\prod_i n_{v,i}!}
=\frac{N!}{\prod_{\rm leaf}n_l!}.
\tag{13}
\]

Thus an exponential cost \(e^{C\Delta_v}\) per step accumulates to at most \(e^{CN^2}\), center-coordinate powers \((1+y)^{9(k_v-1)}\) accumulate to at most the Cartan-sized power \((1+y)^{9(N-1)}\), and label assignments cost at most \(e^{O(N\log N)}\). By contrast, charging \(e^{Cn_v^2}\) at every node can produce an unwanted cubic-rank exponent along an unbalanced chain.

The block-coupling rescaling has a compatible bound:

\[
\boxed{
\sum_i n_i^2\log\frac n{n_i}
\le n^2-\sum_i n_i^2.
}
\tag{14}
\]

Indeed, \(\log x\le x-1\) applies to each ratio. A thermal rescaling cost proportional to \(n_i^2\log(n/n_i)\) is therefore also chargeable to the same rank defect. Formula (7) supplies its retained-buffer analogue at the coordinate-counting level.

There is also a possible buffer budget for ordinary polynomial counting: choosing \(\varepsilon_{\rm tot}=O(1/\log(e+y))\) makes the expected buffer-incident dimension \(O(N^2/\log(e+y))\). A cost proportional to that dimension times \(\log(e+y)\) would then be only extensive. A common choice with both the dimension and radius budgets follows by applying the averaging argument to their positive sum. This does not bound the exponential moment of the dimension, nor does it construct a smooth quantum localization partition.

The precise missing quantum lemma is a physical tube or chart comparison that charges transverse counting and localization losses to the rank defects in (7), while bounding the retained buffer-star sector with its full couplings. Its fast part must control the entire ordinary positive spectrum, and its slow part must preserve the inherited block coupling and gauge constraint. The pointwise forest is not such a comparison: its selectors can be discontinuous, changing spectral axes adds commutator terms, and a buffer star is not an independent \(SU(q)\) system. Equations (5), (7)–(12), and (14) provide a collision-compatible localization and cost architecture, while leaving that specific operator estimate open.
