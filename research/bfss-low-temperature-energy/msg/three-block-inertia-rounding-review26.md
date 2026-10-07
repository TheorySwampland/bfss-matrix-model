# Three-block inertia rounding review

## Scope

Lacia read and audited the complete [source](three-block-inertia-rounding26.md), including all thirty-one numbered displays, every untagged formula, and every proof and scope paragraph. The entire updated source was read after the general-block corollary (31) was added. The audit includes that corollary, the embedded-manifold argument, and the shape estimate deduced from (26). The precise child-rounding hypotheses and displacement bound were checked directly against (3)–(7) of the [one-weak-inertia proof](one-weak-inertia-heat25.md).

The root supplied the cubic stationary cut and the normality transfer mechanism. The author derived the estimates and the polar/logarithm argument, and this reviewer independently checked both mechanisms and their numerical constants during development. The root subsequently read and checked the complete source. This document records the later full-source audit of that shared development; it does not claim discovery without prior knowledge of the construction.

Two final wording precisions were verified. The normal-bundle domain is a disjoint union over unordered-rank components, whose dimensions can differ. The nearby-competitor proof explicitly excludes the trivial case \(B'=B\), making its strict inequalities with right side proportional to \(d_1\) literal. Neither precision changes a mathematical bound.

## Verdict

The complete source passes. No further correction is requested. At \(\varepsilon\le g/(2^{20}N)\), its hypotheses force \(N\ge3\) and produce an actual nearest regular three-block base with squared displacement at most \(3N\varepsilon\), the stated third-inertia gap, and true normality. The uniform unordered normal tube has the claimed injectivity, smooth inverse, and shape bounds. The general-block tube corollary (31) also passes with constants independent of both block count and rank.

The conclusion is geometric. The source correctly makes no three-block frame, kinetic-form, full \(\lambda_3\)-region heat comparison, or thermodynamic-limit claim.

## Cubic cut

Equations (1)–(4) use the real traceless Hermitian color space, the full complex commutant, and the physical tuple norm consistently. The definition of \(\mathcal R_3\) requires three nonzero reducing projectors. All nearest-point assertions concern that entire locus, rather than only its regular part or one selected rank triple.

The actual two-dimensional slow spectral subspace is separated from its complement by (2). The cubic has a maximum on its unit circle, and oddness makes that maximum nonnegative. Stationarity gives \(\operatorname{Tr}t^2u=0\). Consequently the residual in (5) is orthogonal to the identity and the entire slow plane, although \(t\) need not be an inertia eigenvector. The restriction of \(L_X\) to this plane has norm at most \(\sqrt\varepsilon\), which proves all three inequalities in (6).

If \(M\ge2\Delta\), the scalar polynomial estimate is \(7M^2/16\), and comparison with (6) gives \(M\le48\sqrt r/7\). Together with \(M\ge4/\sqrt N\), this forces exactly \(r\ge49/(144N)\). Thus \(M<2\Delta\). The distance to the nearer root is at most twice the polynomial residual divided by \(\Delta\), giving (7).

The threshold in (2) gives \(d_0/\Delta\le3/512<1/4\) and \(Nd_0^2\le144/2^{20}<1\). Both root clusters are therefore occupied: a single occupied interval would contradict \(\operatorname{Tr}t^2=1\). Their spectral separation is at least \(\Delta/2\). Summing the actual cross-block commutator entries proves (8), including its final \(N\varepsilon\) bound. No division by the cubic coefficient occurs, so \(a=0\) causes no exceptional case.

## Normality transfer

The nearest reducible tuple exists by compact minimization over all proper Grassmannians. Equation (9) follows from (8) and \(\|L_Y\|\le2\rho\); the expression being squared is positive under (2). The third-inertia gap bounds the traceless commutant dimension by two. If that dimension is two, the full commutant has complex dimension three and is necessarily \(\mathbb C^3\), already supplying the required competitor.

In the other case the base has exactly two inequivalent irreducible blocks. Orthogonal projection makes \(Y\) cross-block, and stationarity under simultaneous conjugation gives (10). The cross inertia is the realification of a complex-linear self-adjoint operator, so each cross eigenvalue has even real multiplicity. In addition to the relative-scalar zero mode, a cross eigenvalue below \(\lambda_3(B)\) would occupy two more spectral positions below that value. This proves (11).

Block parity gives every term of the exact expansion (12). On complex Hilbert–Schmidt space, the commutator with a Hermitian matrix is self-adjoint. The Jacobi identity and (10) therefore identify the two mixed real pairings. If \(A=\sqrt{E_B(d)}\) and \(z=\|c\|\), each pairing has absolute value at most \(2\rho Az\). Thus

\[
E_X(d+c)\ge A^2+G_Bz^2-8\rho Az
\ge\left(1-\frac{32\rho^2}{G_B}\right)A^2+\frac{G_B}{2}z^2,
\]

which verifies (13), including its coefficient thirty-two.

On the slow plane, (13) bounds the cross projection by \((2\varepsilon/G_B)\|u\|^2\), so diagonal projection is injective. It also gives exactly the Rayleigh quotient in (14). The margins \(32\rho^2/G_B\le1/16384\) and \(2\varepsilon/G_B\le1/2^{19}\) make its denominator greater than one half. Min–max on the two-dimensional diagonal image therefore yields \(\lambda_2(B)\le2\varepsilon\).

In the regular case the only zero mode is the relative scalar. Hence this second eigenvalue is positive and simple. By (11) it belongs to one child's traceless color space; the next child eigenvalue is at least \(G_B\). The comparison in (15) has the stated factor-four margin, since

\[
2\varepsilon\le\frac{g}{2^{19}N}
\le\frac{g}{2^{19}n}
\le\frac14\frac{G_B}{65536n}.
\]

At \(N=2\), the regular two-block diagonal traceless space is one-dimensional, contradicting the injective image just obtained. The alternative commutant \(\mathbb C^3\) also requires at least three nonzero blocks. Thus the hypotheses are impossible at \(N=2\).

## Normal endpoint

The cited one-weak lemma requires a child lowest eigenvalue at most its second-eigenvalue gap divided by \(65536n\), and gives squared off-block displacement at most \(n\lambda_1^{\mathrm{child}}\). Equation (15) meets this hypothesis with margin. Subtracting and restoring the child center leaves all commutators and displacements unchanged and preserves the original global trace constraint.

The second split lies inside one child and is orthogonal to the first displacement. This proves every inequality in (16). The source correctly treats the resulting three-block tuple only as a competitor: its cumulative displacement has not yet been shown normal to the final three-block orbit.

Minimizing over the finite union of compact three-projector flag spaces gives the actual nearest \(B_3\). Equation (17) uses the displacement bound (16) with the original tuple's third eigenvalue, producing exactly \(1-\sqrt3/512\). The flag gives at least two traceless kernel directions, and the positive third eigenvalue excludes another one. The resulting commutant is exactly \(\mathbb C^3\), with three inequivalent irreducible blocks. Projection and orbit stationarity give both normality identities in (3). If \(\varepsilon=0\), the original tuple already has this commutant and the displacement vanishes.

## Projector alignment

For a nontrivial competitor within \(2\rho\), Weyl's singular-value inequality preserves a positive third inertia eigenvalue. Membership in \(\mathcal R_3\) therefore forces its commutant to be exactly \(\mathbb C^3\). Its three minimal projectors are legitimate inputs to the conditional expectation argument.

The individual gap estimate and the aggregate commutator identity in (18) are correct. The latter gives the useful factor two, rather than a sum of three separate worst-case bounds. Equation (19) is an exact expression for the distance to the rounded projection, followed by the scalar inequality \(\min(a,1-a)\le2a(1-a)\).

The small residual excludes a coefficient equal to one half. Column sums equal to one then make the rounded projectors pairwise disjoint. Each is nonzero because its Hilbert–Schmidt distance from a nonzero projector is less than one. Three nonzero disjoint projections in a three-atom algebra must be its three atoms, up to permutation. The resulting distance bound also guarantees matching ranks.

For (20)–(21), \(M\) intertwines both flags, and \(A=M^*M\) commutes with the original flag. The polar unitary therefore intertwines the flags as claimed. The formula \(A=\sum_iP_iP'_iP_i\le I\) makes \(M\) a contraction. The squared Hilbert–Schmidt identity for \(M-I\), together with (18)–(19), gives \(\delta\le\sqrt2d_1/\sqrt G<0.03\). Its singular values lie in \([1-\delta,1]\), proving the stated \(\|U-I\|\le2\delta\) estimate.

## Conjugation remainder

The right-column orthogonality in (22) is valid for each tuple component. It gives \(\|[B,M]\|\le\sqrt2d_1\) without any bound on \(\|B\|\). The divided-difference estimate for the inverse square root applies in Hilbert–Schmidt norm and hence also after summing over tuple components. Applying the product rule to the polar factor gives (23). At \(\delta<0.03\), its coefficient is less than \(3.01\).

The principal logarithm is Hermitian after multiplication by \(-i\). The phase-angle formula gives \(k\le2\arcsin\delta\le3d_1/\sqrt G\). Expanding the logarithm around the identity and commuting each power produces the geometric series factor in (24). Since \(3.01/(1-0.06)<4\), the displayed commutator bound follows. No off-diagonal condition on this logarithm is needed, and an overall scalar phase changes no conjugation or commutator.

The aligned tuple difference \(H\) is block diagonal, with norm less than \(5d_1\); the actual first orbit derivative \(v\) has norm less than \(4d_1\). The conjugation remainder is at most \(k\|v\|+2k\|H\|\), giving exactly forty-two in (25). This avoids estimating a second commutator by an unbounded base norm.

True normality annihilates both linear terms, including the orbit derivative of a logarithm with diagonal components. Thus the first line of (26) has coefficient forty-two and the squared-distance line has coefficient eighty-four. The latter coefficient leaves a positive lower bound when \(\rho<\sqrt G/100\). More distant competitors are strictly farther by the triangle estimate. The separately excluded case \(B'=B\) is trivial, so the conclusion includes \(\rho=0\). This proves uniqueness over all of \(\mathcal R_3\), not merely over nearby flags or one rank triple.

## Canonical tube

Equation (27) is the tangent space of each unordered-rank component. The block-diagonal variations are orthogonal to the cross orbit directions, and the gap makes the latter parametrization injective. A local flag section and the finite-dimensional rank theorem give a smooth embedded local branch. The projector alignment and the estimates for \(U,H\) place every sufficiently close \(\mathcal R_3\) tuple in that branch, excluding other local rank types or additional branches. This is a pointwise chart argument; no uniform chart size depending on a bound for the base radius is assumed.

The shape deduction from (26) is valid. Fix a nonzero normal \(Y\) in the allowed radius and a smooth branch curve with initial tangent \(v\). For sufficiently small parameter its displacement satisfies \(d_1\le2\rho\), so the pairing estimate applies. Dividing its Taylor expansion by the squared parameter gives

\[
\bigl|\langle Y,\mathrm{II}_B(v,v)\rangle\bigr|
\le\frac{84\|Y\|}{\sqrt G}\|v\|^2.
\]

Self-adjointness of the shape operator gives (28); \(Y=0\) follows directly or by continuity. Thus \(I-S_Y\) is invertible. In normal-connection coordinates the differential of the normal map has this tangent factor and the identity normal factor, proving the local diffeomorphism assertion.

Global injectivity follows separately from nearest-point uniqueness, not from the shape estimate alone. The local inverses consequently agree, their image is open, and invariance of the metric and locus proves gauge equivariance. Treating the domain as the disjoint union of the component normal bundles accommodates the different possible component dimensions. No global ordering of equal-rank or unequal-rank blocks is required.

Finally \(\sqrt6/1024<1/100\) and \(84\sqrt6/1024<1/4\), verifying every margin in (29). The base gap is also strict. Hence (30) includes the actual closed spectral band in the open canonical tube, with the original tuple and its true nearest normal decomposition throughout.

## General block count

The definition of \(\mathcal R_k\) in the added section is essential: the tuple must actually admit \(k\) nonzero mutually orthogonal reducing projectors summing to the identity. Their span is a \(k\)-dimensional commutative algebra inside the full commutant. Since \(\lambda_k(B)>0\) bounds the traceless kernel dimension by \(k-1\), the full complex commutant has dimension at most \(k\). It must therefore equal that projector algebra, namely \(\mathbb C^k\). The proof does not incorrectly infer commutativity from a dimension bound alone.

For a nearby competitor in \(\mathcal R_k\), the same singular-value perturbation preserves \(\lambda_k>0\), giving the same commutant conclusion. Summing over its complete orthogonal flag counts every off-block entry exactly twice, so

\[
\sum_{i=1}^k\|[D_I,P'_i]\|_{\mathrm{HS}}^2
=2\left\|D_I-\sum_{i=1}^kP'_iD_IP'_i\right\|_{\mathrm{HS}}^2.
\]

Consequently the aggregate residual bound remains \(2d_1^2/G\), independently of \(k\). The individual bounds again exclude half coefficients and zero rounded projections. There are now \(k\) nonzero pairwise disjoint rounded projections in a \(k\)-atom algebra, so they are exactly its minimal projectors up to permutation.

Both the half-sum identity for \(\|M-I\|_{\mathrm{HS}}^2\) and the right-column identity for \(\|[B,M]\|^2\) remain unchanged with \(k\) summands. Thus no factor \(k\) enters the polar unitary, its logarithm, the conjugation remainder, or the nearest-point inequality. The trivial competitor and zero-normal-vector cases are handled as in the preceding proof.

The local flag chart works on each unordered-rank component, and the shape deduction uses only the unchanged normal pairing estimate. This proves all of (31), including its open image, smooth equivariant inverse, radius \(\sqrt G/100\), and shape coefficient eighty-four, uniformly for \(2\le k\le N\). No part of this argument extends the two-slow-mode rounding mechanism to \(k>3\); the source explicitly preserves that distinction.

## Format and scope

The audited source has thirty-one consecutive numbered displays. Inline and display math delimiters and LaTeX environments are balanced, no doubled inline-delimiter artifact was found, and all local prose links resolve. The untagged phase-angle estimate and the Taylor expansion were checked directly, along with the tagged formulas. Source whitespace checks also pass.

The final scope is accurate: the three-block spectral rounding and the uniform general-block tube geometry alone do not provide a covariant charge-absorption frame or its derivative bounds. Nor do they supply the shrinking-threshold high branch needed for an IMS cover of all \(\lambda_3>g\). No additional spectral rounding for \(k>3\), heat comparison, or physical limiting statement is inferred.

Only this review file was written by this collaborator. No source, canonical result, status, journal, or commit was changed.
