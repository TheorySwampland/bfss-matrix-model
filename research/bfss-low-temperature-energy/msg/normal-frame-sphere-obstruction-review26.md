# Normal frame sphere obstruction review

Lacia read the full current [entry](../ENTRY.md) and [prescribed problem](../input/problem.md), then independently audited every paragraph and all nineteen numbered displays of [the sphere-obstruction source](normal-frame-sphere-obstruction26.md). This is a focused audit of a construction developed through the documented collaboration between the author and root; it is not a claim of blind independent discovery. The [normal word derivative](unitary-word-normal-derivative25.md) and [polynomial sampled frame](polynomial-word-charge-heat25.md) were read for the precise Lie, Berry, sampling, and parameter inputs. The [one-weak-inertia source](one-weak-inertia-heat25.md) supplies the previously established two-block and Hardy setting, which this review does not replace with a new heat theorem.

All nineteen displays pass. The universal conclusion is the total-derivative lower bound (11). The normal-component lower bound (17) additionally uses the established Berry upper bound, and therefore applies to the specified population and sampled word frames and their adjoint restrictions. The manuscript consistently retains this distinction. No substantive mathematical correction was needed. The author added the explicit notation \(M=L/2\) before (14); the final readback includes it.

## Base spectrum

The explicit raising and lowering formulas give the stated Hermitian spin matrices, commutator normalization, Casimir, tracelessness, and operator norm in (1). The case \(r=1\) is the zero spin representation and causes no exception. With \(p=n\), \(q=n+1\), and \(N=2n+1\), the largest base operator norm is \((q-1)/2=(N-1)/4\). The physical squared radius is

\[
\sum_I\operatorname{Tr}B_I^2
=\frac{p(p^2-1)+q(q^2-1)}4
=\frac{N(N^2-1)}{16}.
\]

Thus the radius clarification after (2) is exact, and the later \(N^{3/2}\) radius qualification is necessary and correct.

On a diagonal block, \(\operatorname{End}\mathbb C^r\) decomposes into spins \(0,1,\ldots,r-1\). On an upper cross block, the tensor product of spins \((n-1)/2\) and \(n/2\) decomposes into spins \(1/2,3/2,\ldots,n-1/2\). Their dimensions sum to \(n(n+1)=pq\), so no cross mode is missing. The dual lower cross block has the same spectrum. The lowest cross Casimir is \((1/2)(3/2)=3/4\); every nontrivial diagonal Casimir is at least two. The only zero modes before removing the total scalar are the two block scalars. This proves the exact kernel and \(\lambda_2(B)=G=3/4\) in (3), including \(N=3\).

The displayed \(t\) has zero trace and Hilbert–Schmidt norm one. Its block eigenvalue difference is \(\kappa=\sqrt{N/(pq)}\), with \(\kappa^2\le2\). The inertia acts on traceless complex matrices as the complexification of its Hermitian real restriction, so these eigenvalues use exactly the problem's trace-orthonormal normalization.

## Physical normal space

At this regular two-block tuple, the tangent space consists of arbitrary block-diagonal variations, subject to the original total-trace constraints, together with cross gauge-orbit variations. For upper cross blocks define the complex-linear orbit map

\[
\mathcal D:K\longmapsto(B_I^{(p)}K-KB_I^{(q)})_{I=1}^9.
\]

Its square \(\mathcal D^*\mathcal D\) is the cross inertia and is at least \(G\). Therefore \(\mathcal D\) is injective and its adjoint is surjective onto a complex space of dimension \(pq\). The normal condition in (4) is precisely \(\mathcal D^*Z=0\), up to the irrelevant factor \(i\) in the real gauge tangent. Hence the normal dimension is \(9pq-pq=8pq\) complex, or \(16pq\) real, as in (5).

This uses all nine spatial directions. The six zero base matrices contribute six unrestricted complex cross blocks to the normal space; they cannot be discarded. The Hermitian lower blocks are determined by the upper blocks, and \(\rho^2=2\sum_I\|Z_I\|_{\rm HS}^2\) accounts for the resulting metric factor. The final introductory wording correctly assigns the common circle character to the complex normal coordinates, not to individual real coordinate lines.

The argument only needs the normal space at this fixed base. It does not require that \(B\) be the unique nearest reducible tuple for every \(B+Y\) at the stated radius. In particular, no larger tubular-neighborhood theorem is silently inferred from the earlier, smaller-radius tube construction.

## Entire-sphere inertia estimate

The operator bound \(\|L_Y\|\le2\rho\) follows by summing \(\|[Y_I,u]\|\le2\|Y_I\|_{\rm op}\|u\|\) and using \(\sum_I\|Y_I\|_{\rm op}^2\le\rho^2\). Since \([B_I,t]=0\), Jacobi and the normal constraint give

\[
\sum_I[B_I,[Y_I,t]]
=\left[\sum_I[B_I,Y_I],t\right]=0.
\]

Thus \(\mathcal I_Xt=\mathcal I_Yt\), the Rayleigh value is exactly \(a_\rho=\kappa^2\rho^2\), and the off-diagonal block of the inertia relative to \(\mathbb Ct\oplus t^\perp\) has norm at most \(2\kappa\rho^2\). These are the three statements in (7).

On \(t^\perp\), the triangle inequality gives compression at least \(d_\rho=(\sqrt G-2\rho)^2\). At \(\rho\le\sqrt G/8\), this is actually at least \(9G/16\); the proof's weaker \(G/4\) bound is sufficient. Young's inequality with half of this compression gives the first line of (8). The coefficient loss is controlled by

\[
\frac{8\kappa^2\rho^4}{d_\rho}
\le\frac{\kappa^2\rho^2}{2},
\qquad
a_\rho\le\frac G{32}\le d_\rho.
\]

The second line of (8), and therefore \(\lambda_1(X)\ge a_\rho/2\), follows. Testing the unit vector \(t\) yields the upper bound \(\lambda_1(X)\le a_\rho\). Singular-value perturbation of \(L_B\) gives \(\sqrt{\lambda_2(X)}\ge\sqrt G-2\rho\ge3\sqrt G/4\), proving the remaining bound in (6).

All these estimates are uniform over the full normal sphere. They imply irreducibility at every nonzero point on it and exactly one weak inertia eigenvalue. The strict cap \(\max_I\|X_I\|_{\rm op}<N\) is also valid. With \(g_{\rm w}=a_\rho/4\), the lower inertia bound is \(\lambda_1\ge2g_{\rm w}>g_{\rm w}\). Thus the entire compact sphere has a neighborhood inside the word-frame region; existence and smoothness are not asserted only on a favorable subset of its directions.

## Covariance and Poincaré

The generator \(t/\kappa\) has block values \(q/N\) and \(-p/N\), so the determinant of \(h_\phi\) in (9) is one. At \(2\pi\) both block phases coincide, giving a central element. Its adjoint action has period \(2\pi\) and multiplies every upper cross block by \(e^{i\phi}\). The fixed normal space is preserved by this action.

For a fixed complex unit upper cross vector \(\zeta\), covariance (10) gives \(f(e^{i\phi}Y)=e^{-i\phi}f(Y)\), while isometry gives \(\|f(Y)\|=1\). Rotation invariance of surface measure forces the sphere mean to vanish. The sphere is of intrinsic dimension \(16pq-1\), in a real Euclidean space of dimension \(16pq\). Its first positive scalar Laplace eigenvalue is therefore \((16pq-1)/\rho^2\), exactly as used in (11). The author's final ambient-dimension wording removes any ambiguity in that convention.

Applying scalar Poincaré to Hilbert-space components and summing proves the Hilbert-valued inequality. The intrinsic tangent derivative is an orthogonal compression of the derivative in the fixed normal space, itself an orthogonal compression of the full physical Cartesian derivative. These comparisons introduce no dimension or metric factor. Countably many labels are handled by finite-component approximation whenever the displayed energy is finite.

This part applies to every smooth covariant pointwise isometry into scalar labels on a neighborhood of the entire sphere. It does not by itself give a lower bound on the target-range-normal derivative. The decomposition (12) is exact because \(W\) is isometric and \(W^*D_\alpha=0\). A Berry upper bound is indispensable for subtracting its first term.

## Word Lie and Berry bound

The parameters in (13) are consistent with both referenced word constructions. The sphere lies strictly inside \(\Omega_{R,g_{\rm w}}\), and the same population family or single successful sampled list is used at every point. A list chosen uniformly on the whole open region has smooth raw columns and a uniformly positive Gram there, so its normalized frame is smooth near the sphere. No position-dependent reselection is used. The final sentence defining \(M=L/2\) matches the referenced finite Lie coefficient.

The lazy channel is self-adjoint with spectrum in \([0,1]\), and has a positive gap on the traceless space. Writing \(C_M=(I-\Phi^M)(I-\Phi)^{-1}\mu\), the established \(\mu\mu^*\le(I-\Phi)/(36R^2)\) implies

\[
C_MC_M^*
\le\frac{(I-\Phi^M)^2}{36R^2(I-\Phi)}
\le\frac{(I-\Phi)^{-1}}{36R^2}.
\]

On the cap, spectral differences of \(X_I/R\) have absolute value at most two. The scalar inequality \(1-\cos u\ge\sin^2(1)u^2/2\) on this interval gives \(I-\Phi\ge\sin^2(1)\mathcal I_X/(36R^2)\). Inverse order then proves (14), without assuming that \(\Phi\) and \(\mathcal I_X\) commute.

The coefficient inequality transfers to the commutator row by contraction with its positive Gram matrix. For a Hilbert–Schmidt unit Hermitian \(t_1\), \(\|\operatorname{ad}_{t_1}\|^2\le2\). The trace-orthonormal completeness identity gives \(\sum_a\|[t_a,\zeta]\|^2=2N\) for a unit traceless complex \(\zeta\). Separating the weakest eigenvalue therefore gives exactly the middle bound in (15).

The numerical simplification is correct:

\[
\frac2{\lambda_1}\le\frac{4pq}{N\rho^2}\le\frac N{\rho^2},
\qquad
\frac{2N}{\lambda_2}\le\frac{32N}{9G}\le\frac{N}{18\rho^2},
\qquad
\frac1{\sin^2(1)}\le\frac{36}{25}.
\]

Their product is \((1+1/18)(36/25)=38/25\), yielding (15). The population residual has row norm at most \(e\le2P^{-6}\). The sampled connection has the same Lie part and residual row norm at most \(e+P^{-80}\), by the uniform sampled-connection estimate. Both are below one. Twice the two squared contributions gives \((76/25)N/\rho^2+2\), and \(N\ge3\), \(\rho^2<1\) make this at most \(4N/\rho^2\). Thus (16), including its constants, passes.

The final adjoint-restriction clarification is also correct. If \(Q\) is the source projection onto traceless matrices, restricting the full matrix frame replaces its connection by \(QA_\alpha Q\), decreasing its norm on traceless inputs. Its target range becomes smaller. For such an input, the restricted normal component is the orthogonal sum of the original normal component and the discarded scalar-source range component. Its squared norm can only increase. Hence both the Berry allowance and the resulting normal lower bound apply to the adjoint restriction.

## Normal obstruction and logarithmic contradiction

Subtracting the pointwise Berry allowance from the averaged total-derivative bound gives

\[
\int\sum_\alpha\|D_\alpha\zeta\|^2\,d\sigma
\ge\frac{16pq-1-4N}{\rho^2}
=\frac{4N^2-4N-5}{\rho^2}
\ge\frac{2N^2}{\rho^2}.
\]

The last inequality already holds at \(N=3\). This proves (17) for every fixed unit cross vector. Continuity on the compact sphere gives a point attaining at least the average lower bound. Since \(\lambda_1\) is uniformly comparable to \(\rho^2/N\), the displayed lower-bound scale is \(N/\lambda_1\). The manuscript does not infer that all arbitrary isometries have this normal lower bound.

For fixed positive \(\rho\), the explicit parameter formula is

\[
\frac P{100}
=3+2N+\frac1N+\frac{N\rho^2}{N^2-1}
+\frac{N^2-1}{N\rho^2}.
\]

It satisfies the stated \(200N\le P\le100(4+\rho^{-2})N\) for \(N\ge3\) and the allowed radii. Thus \(\log P=\log N+O_\rho(1)\). Under the proposed operator-row bound (18), test the fixed unit cross vector, average, and use

\[
\frac1{\lambda_1(X)}
\le\frac{2pq}{N\rho^2}
\le\frac{N}{2\rho^2}.
\]

Comparison with (17), followed by multiplication by \(\rho^2/N\), gives exactly (19). Any fixed nonnegative powers of \(\log N\) are \(o(N)\), so the contradiction follows along the odd ranks. The finite constant could even depend on the fixed radius; it still cannot repair this asymptotic failure. One weak direction suffices to refute an estimate claimed uniformly over one or two weak directions.

## Scope and final check

The result is a pointwise frame obstruction in the original nine-matrix physical coordinates. Tensoring the frame with the full fermion identity preserves the derivative operators and their inequalities; testing a tensor-product unit fiber vector does not remove any fermion mode. The sphere's irreducible configurations impose no noncentral stabilizer restriction on those fiber values.

The base radius is of order \(N^{3/2}\), and neither the sphere argument nor its pointwise derivative lower bound supplies a thermal probability estimate. No Gibbs heat lower bound or failure of charged-to-singlet comparison follows. The codimension \(16pq\) is also the dimension entering the established two-block Hardy inequality, so this singular pointwise obstruction is consistent with Hardy form absorption. It leaves the alternative seed factorization, radial mass allowances, localization, higher-block route, and all limits in the prescribed problem open.

The source was read back after the author incorporated the complex-charge wording, exact radius, ambient sphere-dimension wording, adjoint-restriction observation, and explicit \(M=L/2\). Coverage is complete:

| Source display | Reviewed content | Result |
| --- | --- | --- |
| (1)–(3) | Explicit spin convention, physical base and radius, full block spectrum, kernel, and gap | Pass |
| (4)–(5) | Actual tangent orthogonality, all nine cross-block coordinates, complex and real normal dimensions | Pass |
| (6)–(8) | Uniform whole-sphere weak eigenvalue bounds, off-diagonal coupling, Young inequality, and strong gap | Pass |
| (9)–(12) | Circle action, scalar-label covariance, Hilbert-valued Poincaré, and total/normal decomposition | Pass |
| (13)–(16) | Entire-sphere frame existence, fixed sample, inverse-order Lie bound, numerical constants, and Berry allowance | Pass |
| (17)–(19) | Restricted normal lower bound, fixed-radius parameter growth, and finite polynomial-logarithmic contradiction | Pass |

All prose hypotheses and final scope qualifications pass as well. This is the sole focused review of the shared-development construction. No source, canonical record, status, journal, or commit was modified by the reviewer.

The final complete source readback also includes its introductory link to this sole review. The reviewed source SHA-256 is `be4eb8d5c4059b04903980a0fe95498fbdd417e885078e5a36e0367a120aba6a`. The review was read back in full before this provenance line was added, and this final line was then checked. The review is complete.
