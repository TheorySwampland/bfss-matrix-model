# Spectator planar physical matching topology

Date: 2026-10-22. Batch: 079. Status: an actual finite-Poisson counterexample to unweighted trace control of the physical graph, and the resulting weighted interface obligation for global matching; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [finite quantum map](spectator-planar-finite-quantum-map.md), [Cartesian matching-source lower bound](spectator-planar-cartesian-matching-source.md), and [Poisson incoming admissibility](spectator-planar-poisson-incoming-admissibility.md). Their finite propagation, geometry and endpoint theorem are not reproved.

The operator remains \(P_{h,\zeta}=P_h-\zeta h^{4/3}\), with all forty-five coordinates, all forty-four section pairs, the complete Clifford coefficient and the actual moment identifications.

## Actual packet sequence

Fix \(h>0\) and a bounded real \(\zeta\). Use one accepted compact normalized planar-side-to-Cartesian flight and its complete finite Poisson germ. Its physical scale is \(R\), and

$$
\epsilon_R=h/R^3.
\tag{1}
$$

Choose an admissible unit physical-flux section vector \(e_R\) in the source plateau, using the unitary section dilation and the actual energy-dependent trace normalization. All its finite propagated traces have uniformly bounded norm. The construction can be made in the inherited physical trace image; no arbitrary unphysical Clifford vector is introduced.

Cut the actual Poisson wave off at both ends of the covered finite flight. Let \(\mathcal K_{h,R}^{\mathrm{cut}}\) denote this proper finite construction, with its real endpoint currents retained. For a scalar amplitude \(A_R\), set

$$
u_R=\mathcal K_{h,R}^{\mathrm{cut}}(A_Re_R).
\tag{2}
$$

The source construction has sufficiently many fixed transport orders. Proper compact phase localization makes each \(u_R\) a compact smooth physical vector, hence a vector of the original \(D(P_{\min})\).

The accepted bulk estimate gives

$$
\|u_R\|\le C R^{-1/2}|A_R|.
\tag{3}
$$

Every fixed finite positive-flux observation on this covered module, including the true side rows of its fixed face cover, obeys

$$
\|\mathcal O_{\mathrm{fin},R}u_R\|
\le C|A_R|+C_N\epsilon_R^N|A_R|.
\tag{4}
$$

For the side observation, the same conclusion follows directly from its shell bound \(J_{\mathrm{side},R}\le CR\|u_R\|^2\). Equation (4) includes the entrance and return traces; it does not erase either endpoint.

The actual Cartesian source collar is separated from the entrance collar in phase space. Its lower bound, together with the upper bounds on both endpoint currents, gives

$$
\boxed{
ch\sqrt R\,|A_R|
\le\|P_{h,\zeta}u_R\|
\le Ch\sqrt R\,|A_R|
}
\tag{5}
$$

for sufficiently large \(R\). The finite-order interior and realization errors are
\(O_N(h\sqrt R\,\epsilon_R^N)|A_R|\)
and are absorbed in (5). All lower-bound constants use the full Hermitian flux transport.

Now choose

$$
A_R=R^{-1/2}.
\tag{6}
$$

Equations (3)–(5) yield

$$
\boxed{
\|u_R\|=O(R^{-1})\longrightarrow0,\qquad
\|\mathcal O_{\mathrm{fin},R}u_R\|
=O(R^{-1/2})\longrightarrow0,
\qquad
ch\le\|P_{h,\zeta}u_R\|\le Ch.
}
\tag{7}
$$

Thus small physical mass and small complete ordinary flux traces do not imply a small physical graph norm. This is a sequence of genuine finite physical packets, each already in the minimal domain. It is not an example of a maximal-domain vector outside the minimal domain, nor a normalizable approximate eigenstate.

The mechanism is the actual \(h\sqrt R\) cost of an unfilled return current. Its phase gap from the occupied invariant manifold means that an occupied-only piece cannot remove the displayed source without an additional true Cartesian continuation.

## Spectral-scale version

Let \(h\downarrow0\), let \(R_h\to\infty\), and instead take

$$
A_h=h^{1/3}R_h^{-1/2}.
\tag{8}
$$

The same actual construction gives

$$
\|u_h\|=O(h^{1/3}R_h^{-1}),
\qquad
\|\mathcal O_{\mathrm{fin},R_h}u_h\|
=O(h^{1/3}R_h^{-1/2}),
\tag{9}
$$

but

$$
\boxed{
ch^{4/3}\le\|P_{h,\zeta}u_h\|\le Ch^{4/3}.
}
\tag{10}
$$

In particular, the ordinary mismatch amplitude in (9) is
\(o(h^{1/3}\log(1/h))\), yet the residual is not \(o(h^{4/3})\).
This is a physical correction field with vanishing Hilbert norm whose graph contribution remains at the target spectral scale. A global construction cannot discard it merely because its unweighted boundary amplitude is below the ordinary matching tolerance.

The example does not produce a near-kernel vector for the unconstructed complete exterior return operator. It identifies a necessary norm distinction for any attempted synthesis from such vectors.

## Actual interface row

For a realized finite Poisson-germ network, let \(d_e\) be the physical trace mismatch at interface \(e\), and let \(R_e\) be its homogeneous scale. The accepted local source theorem gives

$$
\mathcal R_e
=h\sqrt{R_e}\,\mathcal J_e d_e
+\text{controlled germ remainder},
\qquad
c\|d_e\|\le\|\mathcal J_ed_e\|\le C\|d_e\|.
\tag{11}
$$

Every genuine side, Cartesian and remaining interface is included. If another component has a source on the same collar, that source must also be included before estimating the total residual.

For a family of separated actual collars, the current images are orthogonal up to the retained proper realization error. On that family,

$$
\left\|\sum_e h\sqrt{R_e}\mathcal J_ed_e\right\|^2
\asymp h^2\sum_e R_e\|d_e\|^2.
\tag{12}
$$

Such separated families can be obtained for individual dilated Cartesian collars by taking compact normalized patches and disjoint physical radial supports. The statement does not assert that all collars of an arbitrary exterior network have this separation.

On a separated family, with the other actual source components controlled, a residual \(o(h^{4/3})\) therefore requires
\(\bigl(\sum_e R_e\|d_e\|^2\bigr)^{1/2}=o(h^{1/3})\).
An estimate only for \(\bigl(\sum_e\|d_e\|^2\bigr)^{1/2}\) does not provide that condition when the scales are unbounded.

For general bounded overlap, only the upper estimate follows automatically. The exact relevant form is instead

$$
\mathfrak q_h(d)
=\left\|\sum_e h\sqrt{R_e}\mathcal J_ed_e\right\|^2.
\tag{13}
$$

Its cross terms contain the actual phases and Clifford transports. Coherent cancellation on a common physical collar must not be replaced by an unjustified sum-of-squares lower bound.

For a true continuation, \(d_e=a_e-b_e\). Equation (11) controls this mismatch, not either amplitude separately. A matched return can have \(a_e=b_e\ne0\) and contribute no interface source. Keeping all continuation and rest ports is therefore essential even in the weighted row.

## Minimal-domain consequence

The [actual incoming-admissibility theorem](spectator-planar-poisson-incoming-admissibility.md) constructs a maximal-domain field from a complete finite-overlap Poisson-germ cover with the stated source and jump budgets. The accepted endpoint theorem then gives vanishing planar radial flux. Neither statement controls the graph norm of an arbitrary compact tail truncation.

For an abrupt truncation at scale \(R_j\), the newly exposed physical current has size

$$
h\sqrt{R_j}\,\|a_j\|.
\tag{14}
$$

The implication
\(\|a_j\|\to0\Rightarrow h\sqrt{R_j}\|a_j\|\to0\)
is false as a numerical implication. Equations (2)–(7) show the same scale distinction in actual physical packets; they do not assert that a particular slowly decreasing sequence is realizable as a homogeneous infinite tail.

More flexible cut profiles can succeed even when abrupt cuts do not. The new [minimal cutoff-capacity theorem](spectator-planar-minimal-cutoff-capacity.md) gives an actual sufficient condition: finite scalar profiles tending to one on every fixed cell and satisfying
\(\sum_e h^2R_e\|a_e\|^2|\chi_{v(e)}-\chi_{w(e)}|^2\to0\)
produce physical graph approximation, provided every real interface and the stated source tails are retained. Compact equivariant mollification then places the limit in \(D(P_{\min})\).

The separate [weighted port gain](spectator-planar-weighted-port-gain.md) supplies another route. A realized complete weighted outgoing observation and actual matching row give weighted radial control and an inverse-clock estimate directly on the raw maximal-domain class with finite incoming flux. Those stronger bounds make complete abrupt tails small. They are not inferred from the ordinary row of (15).

These are concrete sufficient conditions with different costs. The scalar capacity condition can allow a long taper even when the abrupt-cut quantity in (14) does not vanish. Neither result identifies minimal-domain membership with ordinary trace convergence or proves a converse for all possible compact-core approximations.

## Relation to the global row

The retained local construction leaves the original global matching row

$$
\mathcal G_\lambda=
\begin{pmatrix}
Q_\lambda\\ I-\mathcal W_\lambda T_\lambda
\end{pmatrix}.
\tag{15}
$$

Its ordinary positive-flux norms are appropriate for propagation and unitary matching. They do not, on their own, specify the physical graph norm of a reconstructed field over unbounded scales.

An actual realization of (15) must identify its row defects with the physical interface mismatches and other source components. On separated source collars this includes the weight in (12); with coherent overlap it requires the full form (13). It must also show that the proposed field lies in the original minimal domain, rather than only in the maximal graph class.

Consequently an ordinary-flux estimate
\(\|\mathcal G_\lambda y\|\ge\alpha_h\|y\|\)
and a graph-admissible reconstruction are distinct obligations. The packet sequence above rules out inferring the latter merely from small unweighted interface amplitudes. Conversely, the weighted current estimate does not establish an \(\alpha_h\) lower bound, since real continuation may cancel every local mismatch.

The useful new conclusion is a concrete physical obstruction to forgetting the scale weight in source matching. It retains the actual two finite normal returns, every still-unmatched continuation, and the possibility of subsequent global cancellation. No occupied reinjection, recurrent infinite itinerary, all-minimal-domain incoming estimate, or spectral conclusion is asserted.
