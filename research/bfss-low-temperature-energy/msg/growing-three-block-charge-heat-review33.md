# Growing three-block charge-heat review

**Verdict: pass.** Lacia read every paragraph and checked all 21 numbered displays of [the source](growing-three-block-charge-heat33.md), including the full rank union, weighted weak inertia, complete connection and cycle Jacobian, form-domain closure, original interaction, uniform coefficient, heat assembly, and scope. No mathematical correction is required.

The frozen source SHA-256 is 66f200a35728613328084a863d794ae09492f27571693dcaba9771b13bdc5d3e. The final provenance paragraph was read back after the complete mathematical audit, and the complete final source was read again before this review was written.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread for this continuation. The same focused collaborator checked the weighted gap, growing-rank factors, and canonical union during development, then performed this separate full-file audit. This records an audit of shared development and does not claim blind discovery. The relevant three-block geometry, radial transfer, word-frame, and shrinking-gap premises were also checked.

## Domain and weighted gap

Displays (1)–(3) specify the canonical unordered rank union with \(k=p+q\le N^{5/12}\). For \(N\ge8\), this implies \(k<N/2\), so the largest projector is intrinsic. The two smaller projectors remain unordered, including when their ranks agree. The cited global tube theorem applies because \(2r_0<\sqrt g/100\); it supplies a unique nearest base on the entire enlarged union. All block-diagonal tangent variations remain present, and no matrix cap is imposed.

The numerator is the ordinary Dirichlet multiplicity trace with the original full fermion fiber and Hamiltonian. The denominator is the unrestricted original full-singlet trace at the same rank, mass, and final temperature. There is no carrier factor or carrier normalization. The trivial carrier and empty-domain cases are handled correctly.

The parameters satisfy

\[
a_k=\sqrt{k}\,N^{-1/4}\le N^{-1/24},
\qquad
\frac{a_k^2}{4k}=\frac14N^{-1/2}.
\]

Thus the image radius tends uniformly to zero, while the frame threshold and its Young parameter are common to all components.

For (4), true normality removes the base cross term on block scalars. The mixed-column bound spends half of \(Q\) and at most \(8\rho^2\) of the strong block, leaving \(g/4\). Both eigenvalues of \(Q/2\) are below that retained strong value, so the eigenvalue ordering used in min–max is valid. The exact trace coefficient of an edge is \(1/n_i+1/n_j\). Every edge has an endpoint of rank at most \(k\), yielding \(\operatorname{Tr}Q\ge\rho^2/k\) and hence \(\lambda_2\ge\rho^2/(4k)\). No first-eigenvalue floor is inferred from this trace alone.

Display (5) uses the correct weighted trace-zero norm of a block scalar. Keeping only the two edges joining the largest block to the smaller blocks gives \(Q_F>a_k^2I/k\) away from the omitted edge origins. The Schur estimate at the actual translated tuple then gives the full inertia floor \(N^{-1/2}/2\). The retained strong block exceeds this value for sufficiently large rank. Closure restores the omitted origins without changing the target support condition.

## Canonical union and cutoff

At fixed rank the allowed unordered rank types are finite and relatively open and closed in the regular gapped base. Smooth minimal-projector ranks are locally constant, making \(k\) and \(a_k\) locally constant. The canonical inverse transports this decomposition to the open tube. A compact core splits among these components, and the complete ordinary Dirichlet form is their direct sum. There is no interior interface in the gapped tube and no derivative of a rank parameter.

Display (6) uses \(|\nabla\rho|=1\) for the actual normal distance. The outer nonzero support has \(\rho>2a_k\), which gives the strict threshold \(\lambda_2>N^{-1/2}\). The physical IMS allowance is at most \(1/(2k\sqrt N)\), uniformly \(O(N^{-1/2})\). Positive cutoff truncation and source approximation place both products in their ordinary branch domains. The outer branch extends by zero into the previously proved shrinking-gap domain.

## Growing-rank geometry

In (7), the real cross-generator dimension is \(2S\), the normal dimension is \(16S\), and \(S=(N-k)k+pq\le Nk\). Thus \(\mathcal R\le2Nk/g\). The complete shape retains both mixed blocks and the orbit-orbit cycle block. True normality makes \(C_Y\) self-adjoint. Two mixed copies and one cycle copy of the color-completeness estimate give \(\operatorname{Tr}S_Z^2\le6N|Z|^2/g\), without a new factor of \(k\). An edgewise \(\Gamma\)-eigenbasis gives block-diagonal diagonal orbit accelerations and proves minimality. The stated cone keeps the shape norm below \(1/4\).

The Schur determinant in (8) has the required sign \(P_Y=\Gamma+C_Y-D_Y^*D_Y\). Extending \(C_Y\) by its symmetric part gives the displayed free derivatives with factors \(O_B+O_Y/2\) and \(O_B/2-P_{\rm diag}O_Y\). Their normalized norms remain bounded independently of the base norm and ranks. The trace-gradient contraction bounds the complete derivative functionals by \(C\sqrt{N\mathcal R}\).

For (9), the cycle term is essential to the actual normal-parallel derivative

\[
\widehat Y'=O_B\Gamma^{-1}O_Y^*H-\Pi[K,Y].
\]

Its two terms have the stated \(2\rho/\sqrt g\) bounds. The resulting full horizontal row has square \(O_g(N^2k)\). Linearity of the shape and minimality give the normal Laplacian and gradient bounds. With \(D\le16Nk\), the physical factor \(1/N\) yields \(|V_J|\le C_gNk\). No tangent count or hidden \(k^2\) enters either Jacobian drift.

Display (10) is the exact original kinetic form after flattening only the normal Jacobian. It retains the induced base measure and all coefficient directions. Each nonnegative term is controlled by \(T+C_gNk\), which is the correct source allowance used later.

## Edgewise connection and closure

Display (11) is an exact radial half-density isometry on all three actual normal edge fibers. Its displacement norm is \(\sqrt3a_k\), its inverse derivative is a contraction, and its product determinant includes each real dimension \(D_e=16n_in_j\). The radial identity preserves the radial derivative and decreases the angular and nonnegative centrifugal terms. This proves the complete flat normal kinetic contraction for arbitrary full-Fock and carrier coefficients.

Block-diagonal base transport preserves each edge metric and commutes with the transformation. The cross-orbit connection mixes the three edges and is retained in (12). With the displayed horizontal convention, exact half-density conjugation gives the minus sign and the entire operator \(v_l\cdot\nabla+\operatorname{div}v_l/2\). The inverse derivative in \(v_l\) is essential. The complete map from an orthonormal orbit coefficient vector to \(v_l\) has norm at most \(2(|F_k|+\rho)/\sqrt g\); its adjoint controls the entire first-order row without an orbit count.

For (13), the change-of-variables divergence identity gives the radial weight \((D_e-1)a_k/[r_e(r_e+a_k)]\). Its amplitude row is one scalar Hilbert–Schmidt functional of the generator, so the bound contains no extra color or rank count. Fiberwise Hardy gives

\[
\frac{4(D_e-1)^2}{(D_e-2)^2}\le\frac{225}{49}
\qquad(D_e\ge16).
\]

The edge-dimension weights therefore cancel uniformly. There are exactly three edges throughout the rank union. Both parts of the complete connection error have squared physical form bound \(C_g\sigma_k^2T_{\rm vert}\) on the inner branch. This integrated estimate remains valid near an edge origin.

The complete shape comparison costs \(C_ga_k\). Applying Young's inequality to the source horizontal square, connection error, and two Jacobian drifts gives every term in the first line of (14). Conversion from (10) adds the stated scalar \(\sigma_k^2Nk/\eta\). Choosing \(\eta=a_k\) proves the second line with constants uniform over all permitted ranks.

At each fixed rank the finite union of edge origins has zero \(H^1\) capacity. Compact cores may omit it; the radial identity supplies zero trace at every translated inner boundary. The full form bound then extends the map through ordinary Dirichlet closure. Compact-base exhaustion, gauge averaging, and source approximation handle the unbounded base and all source boundaries. The target radius stays strictly inside the original ambient tube. No rank-uniform capacity constant is needed.

Permuting the smaller projectors permutes the edge factors and dimensions without changing the map. Global uniqueness of the base keeps the images of distinct rank types disjoint. Their maps therefore combine into one isometry with no rank label, derivative cost, or target overlap. The full inertia threshold on its image is common to every component.

## Original Hamiltonian and frame

Display (15) applies the original multiplication estimates to the actual displacement norm. The quartic estimate does not require a common radial direction. The mass estimate retains \(B\perp\Delta\), and the Yukawa bound acts on the entire prescribed fermion fiber. The exact radius change is \(2a_k\sum_er_e+3a_k^2=O(a_k^2)\). Half-density transport preserves multiplication expectations exactly; neither the physical Hamiltonian nor mass is rescaled.

For (16), coercivity of \(H+B_N\) pays the positive kinetic, quartic, and mass errors. The scalar terms \(Nb_k^3\) and the mass remainder fit inside the stated allowance. The rank powers are

\[
a_kN^2\le N^{47/24},
\qquad
Nk/a_k\le N^{35/24},
\qquad
a_kN^{3/2}=N^{5/4}\sqrt k.
\]

Uniformization correctly increases the coefficient on the nonnegative form \(H+B_N\), adding \(O(a_*B_N)\). It does not assume that the signed Hamiltonian is nonnegative. Direct sums of the source forms and disjoint target supports give the one all-input inequality on the inner union.

Displays (17)–(18) retain the complete carrier row, total Casimir bound, and gap-independent sampling constants. The frame uses the actual tuple and common threshold, with no nearest-base rank dependence. At \(h=N^{-1/2}/4\), shell label logarithms are \(O(N(L_N+j))\). The shell derivative contributes \(C/N\), the mixed term vanishes, and the stated label energies make the entire ancillary heat sum at most one for \(\nu\ge\beta_-/2\). Mass coercivity and the transported radius bound pay the full expected label energy.

The physical frame row is \(O(N^{3/2}L_N)\). With the common \(\epsilon_0=N^{-1/4}\sqrt{L_N}\), its Young cost and coercivity shift are \(O(N^{7/4}\sqrt{L_N})\). Combining this with (16) gives exactly (19); any coefficient increase is again covered by positive-form coercivity. The target includes every ancillary multiplicity. Uniform derivative and mass bounds, edge capacity, and locally finite shells extend the composed isometry to the complete source Hamiltonian domain. Its isometry preserves the nonzero spectrum and any defined entropy of a source density operator.

## Heat and scope

Display (20) uses isometric variational min–max with \(u=\beta/(1+\alpha_N)\). For large rank, \(u\ge\beta_-/2\), so the ancillary heat bound applies. The original full-singlet energy estimate on \([\beta_-/2,\beta_+]\) restores the original temperature at cost \(O(\alpha_NN^2)\), which lies in the displayed inner allowance.

For (21), the entire outer union is one ordinary Dirichlet subregion of the shrinking-gap domain. Zero extension gives one numerator comparison, without a sum over rank types. The two-cutoff isometry then adds the single uniform physical IMS allowance. The outer rate \(N^{47/24}\sqrt{L_N}\) dominates the inner rate and proves (2) against the original same-temperature singlet trace. Both comparisons use variational min–max rather than operator monotonicity of the exponential.

The stated scope is exact: the complete canonical unordered three-block tube union with smaller total rank at most \(N^{5/12}\), fixed positive strong base gap, and adjoint degree \(O(N)\). All edge origins, original fermion directions, full connection, and cycle Jacobian are retained. The source does not claim coverage of the entire \(\lambda_3>g\) region, larger smaller-block totals, actual Gibbs or deleted-corner localization, other weak-direction counts, or the remaining leading rank defect. No prescribed planar, mass-removal, or low-temperature limit is inferred.
