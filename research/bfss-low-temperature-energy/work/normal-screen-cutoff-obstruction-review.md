# Normal screen cutoff review

The complete [normal screen cutoff obstruction](normal-screen-cutoff-obstruction.md), equations (1)–(17), passes an independent mathematical audit. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The audit also inspected the carrier, clipping, Casimir, and oscillator conventions in [Adaptive partial screen](radial-screen-control.md), the construction in [Normal screen frame](normal-screen-frame.md), the scalar specialization of [Normal screen moment](normal-screen.md), and the expander hypothesis in [Spectator rotor](spectator-rotor.md#expander-background). No mathematical correction to the source is required.

## Base and gap

Equation (1) is exactly the rank-uniform expander hypothesis already established in the spectator source. Its use here requires no new assertion about a random tuple. Subtracting a scalar identity from a matrix leaves its commutators unchanged, so the gap applies to \(P_v-q^{-1}1_q\). Its squared Hilbert–Schmidt norm is \(1-q^{-1}\). Direct multiplication of the rank-one projector gives

\[
\|[B_I,P_v]\|_{\rm HS}^2
=2\bigl(\langle v,B_I^2v\rangle-|\langle v,B_Iv\rangle|^2\bigr).
\]

This proves equation (2). Discarding the nonnegative squared expectation and using \(q\ge2\) gives
\(\langle v,\sum_I B_I^2v\rangle\ge\Lambda^2\gamma/4\). At \(A=0\), the cross operator is right multiplication by this positive matrix, proving equation (3). The base has the required trace and radial properties.

The stated reach radius is
\(\sqrt{\min\{\Lambda^2\gamma/4,\Lambda^2\gamma\}}/48
=\Lambda\sqrt\gamma/96\).
The proposed smaller radius \(\kappa\Lambda\sqrt{q/n}\) lies strictly inside it under the source's restriction on \(\kappa\). This is a legitimate base for the already proved tube theorem; the counterexample does not use a gap-closing configuration.

At this base the entire imaginary-coordinate path, including its Gram inverse, projection, Kato generator, propagator, and endpoint, acts identically on the color factor. Its restriction is therefore the exact tensor isometry in equation (4). In particular it preserves each row norm, rather than merely the full Hilbert–Schmidt norm. The adaptive matrix specializes to \(\omega_0^2 1\), so its coordinate dilation is precisely the scalar frequency change claimed in the source.

## Carrier and radial distribution

For equation (5), the quadratic part of the trace-normalized Casimir is \(2L^2\), and the linear part is \(2(n-1)L\). The weight is decreasing, integral, zero-sum, center-neutral, and self-conjugate.

Clipping at width \(8q\) leaves the two bosonic partitions \((K)\), \(K=L-8q\), and two fermionic partitions \((8q)\). Thus the actual exterior construction fills all \(8q\) fundamental flavors in row \(1\) and all \(8q\) antifundamental flavors in row \(n\). Their highest weights add to the desired \(\lambda^{(L)}\). The creation operators in equation (6) act in independent modes; each contributes a norm squared \(K!\), so division by \(K!\) normalizes their product. The two bosonic flavor choices are allowed by the original disjoint flavor allocation. Equal total positive and negative occupation establishes zero relative \(U(1)\) charge.

In complex coordinates, the frequency-\(\omega\) oscillator is
\(-\Delta/(4M)+M\omega^2\|Z\|_{\rm HS}^2\). Its vacuum amplitude is proportional to \(\exp(-M\omega\|Z\|_{\rm HS}^2)\), so the position density has rate \(2M\omega\), as used in equation (7). In row \(1\), the highest vector is a homogeneous polynomial of degree \(K\) times this Gaussian; row \(n\) has the opposite complex orientation. They occupy different row variables, so no contraction produces a lower-degree Hermite term.

Writing a row as \(z=\rho\theta\in\mathbb C^r\), its radial density is proportional to
\(\rho^{2K+2r-1}e^{-2M\omega\rho^2}\,d\rho\). Therefore \(2M\omega\rho^2\) has Gamma shape \(K+r=L\). The two extreme rows are independent. A common coordinate flavor rotation changes their angular polynomials but preserves each degree and the factorization by row, so the same joint radial law holds for every rotation, not only after averaging.

Equation (8) follows because the actual frame preserves the concatenated row norm and
\(\|e_i^*Z_I\|\le\|Z_I\|_{\rm op}\le\|Y_I\|_{\rm op}\).
Summing over nine species gives the factor nine. Adding scalar or spectator normal components does not invalidate this necessary bound on the cross block.

## Gram and asymptotic estimate

At \(A=0\), the full corner \(SU(n)\) preserves the normal fiber. The scalar dilation and the specified flavor rotation commute with its action. For a color-invariant cutoff, the compressed operator \(J_g^*\chi^2J_g\) is thus an intertwiner on one irreducible carrier. Schur's lemma proves equation (9), including when a fixed color-trivial normal state is tensored onto the carrier.

Evaluating that scalar on the highest vector, the support condition requires both independent Gamma variables to be at most \(18M\omega a^2\). Since \(0\le\chi^2\le1\), this proves the squared probability bound (10). The bound is uniform in the flavor rotation, so mixing those rotations cannot improve it. As a scalar operator estimate it also applies to states entangled with an external system. Without cutoff invariance, the same highest-vector calculation still disproves a uniform positive lower operator bound, although it no longer proves that the compression is scalar.

For equation (11), Markov's inequality applied to \(e^{-tG}\), \(G\sim\operatorname{Gamma}(L,1)\), gives \(e^{tx}(1+t)^{-L}\). Its minimum for \(x<L\) occurs at \(t=L/x-1\), giving the displayed exponent with the correct sign.

The sequence in equation (12) is permitted. Indeed,
\[
C_{\lambda^{(L_n)}}\le2nq_n^2+2n^{3/2}q_n,
\]
and the second term is at most \(30nq_n^2\) for all sufficiently large \(n\) at fixed positive \(\zeta\). Also \(L_n>8q_n\) eventually, and both bosonic partitions have one row. The hard cutoff parameter \(R_n=32nq_n^2\) makes the required ceiling condition on \(q_n\) exact. The restrictions \(9q_n\le n\) and \(8q_n\le n/4\) follow from the stronger stated bound \(q_n\le n/32\).

For the radius used in equation (13),
\[
\frac{x_n}{L_n}
=\frac{18(1+q_n/n)\omega\kappa^2\Lambda^2}{\sqrt n}\,(1+o(1)).
\]
Thus \(\log(L_n/x_n)=\tfrac12\log n+O(1)\). Squaring the Gamma tail doubles its exponent and gives
\(-L_n\log n+O(L_n)\), exactly as stated. For a zero Gram eigenvalue the logarithmic bound has the usual extended-real interpretation. A fixed positive radius different from the displayed one still gives \(x_n=O(n)\) and \(L_n\asymp n^{3/2}\), so the final sentence of that section is also valid.

The added continuity paragraph also passes. Identify nearby normal fibers by their smooth exact frames with one fixed Euclidean reference space. At each fixed rank the positive gap persists on a neighborhood, the finite carrier's coordinate dilations are strongly continuous, and a smooth bounded cutoff pulls back to bounded pointwise-continuous multiplication operators. The triangle inequality and dominated convergence give continuity of every Gram matrix entry. Finite carrier dimension then gives operator-norm continuity. A strict upper bound at \(A=0\) persists on an open neighborhood; averaging over the compact flavor group preserves continuity as well. This reasoning establishes neither a rank-uniform neighborhood radius nor any actual Gibbs mass there.

## Frequency and kinetic normalization

If \(g_{\lambda,g}\ge\delta>0\), equation (10) implies that the Gamma lower-tail probability is at least \(\sqrt\delta\). When \(x<L\), the two-sided Chebyshev bound is \(L/(L-x)^2\). Consequently
\(L-x\le\delta^{-1/4}\sqrt L\), proving equation (14). If \(x\ge L\), the same lower bound on \(\omega\) is automatic. No converse or sufficient frequency criterion is claimed.

There are \(nr\) complex oscillator coordinates and total bosonic occupation \(2K\). The total oscillator energy is \(\omega(nr+2K)\). Compression of kinetic energy to a fixed oscillator-number space is one half of this scalar: the remaining creation and annihilation pair terms change total occupation by two. Therefore equation (15) is exact, and its lower bound is \(nr\omega/2=4nq_n\omega\). At fixed \(\zeta\), the necessary frequency is of order at least \(\sqrt n/\Lambda^2\), so this particular uncut isotropic construction has a superplanar kinetic lower bound. The source correctly distinguishes that statement from the kinetic energy of a normalized cutoff state or a new confined carrier.

## Angular lower bound

The diagonal generator \(H\) in the source has Hilbert–Schmidt norm squared one and extreme eigenvalues \(\pm1/\sqrt2\). The total highest weight is \(\sqrt2L\). Each of the \(8q\) fundamental exterior flavors can contribute at most \(1/\sqrt2\) to its \(H\)-charge, and the same is true for each antifundamental flavor. Thus the maximal charge of the complete cross-fermion Fock space is \(8\sqrt2q\). The normal-order scalar shift vanishes because the one-particle charge has zero trace.

On a total highest vector, \(J_{H,\rm b}=\sqrt2L-J_{H,\rm f}\). The spectrum of the right side is bounded below by \(\sqrt2(L-8q)>0\), proving equation (16). This argument retains every cross-fermion occupation sector.

At the color-factorized base, the infinitesimal color action is tangent to the actual normal fiber. In its complex Euclidean metric the vector field has squared norm
\((R_1^2+R_n^2)/2\le9a^2\).
Pointwise Cauchy–Schwarz gives
\(\|J_{H,\rm b}\psi\|^2\le9a^2\|\nabla\psi\|^2\).
The full Hermitian cross-block metric is twice the complex Hilbert–Schmidt metric, so the physical kinetic coefficient is \(1/(4M)\). Combining these facts yields the denominator \(18Ma^2\) in equation (17).

The compact-support proof has no boundary term. On the same support the vector field is bounded, so the estimate extends continuously in the kinetic form norm. For a finite-dimensional exact equivariant carrier contained in that form domain, the compressed invariant kinetic form is scalar by polarization and Schur's lemma; its highest-vector lower bound therefore holds on the whole carrier.

Finally, \(L_n^2\asymp q_n^2n\), \(M\asymp n\), and \(a_n^2=\kappa^2\Lambda^2q_n/n\) make this angular lower bound of order \(\zeta n^2/\Lambda^2\). This is compatible with vanishing normalized cost as \(\zeta\) decreases, unlike the isotropic-frequency repair. Charged corner fermions used in a different construction would require their own additional charge allowance.

## Scope

The proven conclusion is failure of a rank-uniform positive cutoff Gram bound for the specified Gaussian carrier under the stated hard charge cutoff. It uses the genuine Kato frame at a genuine positive-gap base, rather than an arbitrary replacement map. It is not a conclusion about the charge distribution or position distribution of the actual Gibbs state. A charged corner section may have small or vanishing density at the symmetric base \(A=0\); no contrary claim is needed or supported.

The row argument need not survive an arbitrary color/flavor-mixing isometry or contraction, which can redistribute a highly occupied mode among rows. Here its preservation follows from the exact tensor structure at \(A=0\). The source also makes no claim that a new compactly supported carrier is impossible, that its angular cost is superplanar, or that the prescribed BFSS limit fails.

Conclusion: **PASS** for equations (1)–(17), their stated extensions, and their stated scope.
