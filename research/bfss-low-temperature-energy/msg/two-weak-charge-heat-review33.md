# Two-weak charge-heat review

**Verdict: accepted.** Lacia freshly read every paragraph and all 37 numbered displays of the complete [source](two-weak-charge-heat33.md), then read the complete source again after its statement and notation clarifications. The accepted source SHA-256 is c002e6e9907be513946d8f206f4a1536450738cb8e3fe51b1ff112f5cafd18f9. The final provenance-only replacement was read and reverse-hashed to the complete-read version; all 37 displays and every other paragraph were unchanged. No mathematical correction is required. The opening now explicitly specifies an irreducible carrier, matching the cited tube theorem.

This is the sole full-file review. The reviewer contributed the horizontal circle-bundle Hardy argument and independently checked the concentrated-plane geometry during development. This records shared development followed by a complete audit, without claiming blind discovery. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread. The complete [growing three-block input](growing-three-block-charge-heat33.md), including all 21 displays, and the complete [shrinking-gap input](shrinking-gap-charge-heat31.md), including all 21 displays, were freshly read. The low-spectrum contraction, one-weak rounding, three-block projector alignment, and actual charge-length premises were also checked.

## Statement and weak-plane identity

Displays (1)–(3) use the original kinetic coefficient, full fermion fiber, mass, and ordinary Dirichlet multiplicity trace. The singlet denominator has the original rank and final temperature. The trivial carrier is covered directly. The parameters have \(K\varepsilon/g=O_g(N^{-1/4})\), so every stated fixed numerical smallness condition holds for sufficiently large rank. There is no claim of uniformity as the fixed third gap tends to zero.

The separated rank-two projection is smooth through internal eigenvalue crossings and zero eigenvalues. Its induced metric connection is defined without a global frame or orientation. Under a local \(O(2)\) frame change, the quantities in (4) transform by orthogonal conjugation. The strong operator in \(D\) acts on the complementary spectral space.

For (5), the first covariant derivative is \(V^*(\partial_\alpha\mathcal I_X)V\). Differentiating it once covariantly introduces exactly the two displayed \(Z_\alpha\) terms. Differentiating \(\mathcal I_XV=VH\) and projecting onto the complement gives \(Q(\partial_\alpha\mathcal I_X)V=Z_\alpha H-\mathcal I_XZ_\alpha\). Substitution proves the anticommutator and its sign. No omitted second derivative of a selected eigenvector is needed.

For each low eigenvector, the strong contraction and the factor \(16/15\) give \(D_{aa}\le128N/25\). Positivity bounds \(D\) by its two-dimensional trace, and \(D\ge gC\) gives (6). Repetition of a low or strong eigenvalue does not affect this pointwise calculation.

The lower bound for the anticommutator in (7) is \(-2\|C\|\|H\|I_2\), not zero. Its cost is \(32N/25\), yielding \(356N/25\). The two gradient estimates follow directly from the commutator derivative for an arbitrary unit vector in the plane; being an inertia eigenvector is unnecessary. The regularized logarithm consequently has Laplacian at least \(10N/(E+\delta)\). On the stated operator-norm subset its squared gradient is at most \(256/[K(E+\delta)]\). The exponent \(5NK/256\) gives precisely the coefficient \(25N^2K/256\) in (9).

The bundle measure is the original Euclidean base measure times normalized metric circle measure. In a local orthonormal frame, each horizontal lift is \(\partial_\alpha-a_\alpha(X)\partial_\theta\), which has zero divergence. Frame rotations and orientation reversals preserve the fiber measure. Thus the formal adjoint is its negative and the ground-state identity is globally valid. The proof never commutes horizontal derivatives, so connection curvature introduces no extra term. It introduces neither a vertical kinetic form nor an auxiliary circle heat trace.

## Normalized lift and domain

The minimum in (10) is attained on the compact unit circle, but no minimizing direction is differentiated. A unit-circle arc of angular radius \(K^{-1/2}\) moves its ambient vector by Hilbert–Schmidt distance at most \(K^{-1/2}\). On the bad branch, the whole such arc about a minimizer has operator norm below \(3/\sqrt K\). Its normalized measure is \(1/(\pi\sqrt K)\), proving (11).

Parallel measure permits differentiation under the fiber integral. The normalization gives \(\int wD_\alpha w=0\), and differentiating \(w=\chi/\sqrt A\) gives the exact negative Fisher term in (12). The raw cutoff row is at most \(1024NK/(25g)\). Dividing by the lower bound for \(A\) gives \(1024\pi NK^{3/2}/(25g)\); no second factor \(A^{-1}\) is lost. The cross term in the energy of \(wf\) vanishes for arbitrary complex coefficient vectors, including all fermion and carrier components.

Multiplication by \(1/(2N)\) gives the lift error \(512\pi K^{3/2}/(25g)\). On the support of the lift, \(E\le2\varepsilon\). The regularized ground-state lower bound is therefore

\[
\frac{25NK}{512(2\varepsilon+\delta)}\|f\|^2.
\]

Letting \(\delta\) decrease to zero proves exactly (14). Its positive term has order \(N^{25/12}\), whereas the lift error has order \(N^{5/8}\).

The ordinary Dirichlet passage is valid. On a compact base support, the full circle fiber is compact, \(A\) is bounded below, and \(w\) is locally Lipschitz in bundle charts. Hence \(wf\) is an admissible compactly supported horizontal form vector. For each fixed \(\delta>0\), \(\phi_\delta\) is smooth and positive on that compact set, including at \(E=0\). The ground-state identity extends to this Lipschitz vector by weak integration by parts or local \(H^1\) approximation. Its pointwise lower bound is required only on the support of \(wf\).

The lift is independent of the regularizer. Monotone convergence applies to the nonnegative inverse-energy integral; for the constant floor alone, the preceding displayed lower bound already suffices. Neither argument removes zero-energy fibers or zero inertia configurations. Ordinary compact-source approximation then extends the unlifted inequality to \(H_0^1(\mathcal D_{\rm bad})\). These operations add no physical boundary at a crossing or at \(\lambda_1=0\).

Display (15) also holds without a differentiable minimizer. Parallel transport identifies the entire unit circles along a base path. For a horizontal unit vector and base velocity \(h\), its ambient motion is \(Z(h)v=\sum_\alpha h_\alpha Z_\alpha v\), with

\[
\|Z(h)v\|_{\rm HS}^2
\le |h|^2\langle v,Cv\rangle
\le |h|^2\|C\|.
\]

The operator norm is one-Lipschitz in Hilbert–Schmidt norm. Taking the infimum over the transported circles in both directions gives the same local Lipschitz bound for \(\mu\). Almost-everywhere differentiation gives the asserted weak-gradient row. This also proves that the branch domains are open and supplies exactly the regularity required by their scalar IMS cutoffs.

## Concentrated-plane geometry

Cubic stationarity gives \(P_{S_X}(t^2)=at\). Since the inertia preserves \(S_X\) and annihilates the identity, expansion of the residual energy gives the exact equality in (16). The product rule bounds \(\mathcal E_X(t^2)\) by \(4M^2\mathcal E_X(t)\), and the strong gap applies to the residual. This verifies the use of the one-weak two-root calculation even though the cubic maximizer need not be an eigenvector.

The condition \(K\lambda/g\le2^{-50}\) is stronger than every numerical smallness requirement in that calculation. The contradiction when \(M\ge2\Delta\), total assignment error, occupation of both roots, and block-scalar gap give (17). In particular, the total error is not multiplied by the ambient rank. The first cut supplies a displacement bound; its ranks need not match those of a nearest reducible tuple.

A minimizing two-block flag exists and supplies both normality conditions in (18). Singular-value perturbation gives the stated third gap. The complex commutant has dimension two or three, hence is respectively \(\mathbb C^2\) or \(\mathbb C^3\). Every cross inertia eigenvalue has even real multiplicity; together with a central zero mode, this places the whole cross spectrum above or at \(G_B\).

Normality makes the two real mixed energy sums equal. Their stated bound and completion of the square give (19) in either commutant case. The diagonal projection of \(S_X\) is injective. With \(a_0\ge3/4\) and \(2\lambda/G_B\le1/4\), its Rayleigh quotient is at most \(16\lambda/9<2\lambda\), proving (20). The resulting entire two-dimensional low space of \(B\) is block diagonal.

The cross and strong diagonal errors sum to at most \(4\lambda/G_B\). Equality of the plane dimensions transfers this bound in the reverse direction. Normalizing a projected unit vector costs at most \(\sqrt2\) times its orthogonal error, giving the \(4\sqrt{\lambda/g}\) distance in (21). The operator norm is one-Lipschitz, so concentration transfers on the scale \(\sqrt{\lambda/g}\). The displacement scale \(\sqrt{K\lambda/g}\) is not substituted here.

For a three-dimensional commutant, the exact central cut isolating the second-largest block forces its rank to be at most \(4K\); the two smaller ranks therefore sum to at most \(8K\). For a two-dimensional commutant, its relative scalar directly forces the smaller nearest-base rank to be at most \(4K\), proving (22) without any first-flag rank matching.

The remaining weak eigenvalue is positive, simple, and belongs to one child. Its next child eigenvalue is at least \(G_B\), giving (23). The child parameter \(4K\) satisfies the earlier smallness hypothesis because

\[
\frac{K_{\rm child}\lambda_1^{\rm child}}{G_B}
\le16\,\frac{K\lambda}{g}\le2^{-46}.
\]

Its smaller cut has rank at most \(128K\) and displacement squared at most \(512K\lambda\). The two displacements are orthogonal. This gives \(576K\lambda\) and the smaller-rank total \(132K\) in (24). If the already small child is split, its entire rank is the smaller total. If the larger child is split, \(N\ge512K\) makes the remaining large block uniquely largest.

Both the three-block competitor and the final nearest three-block tuple retain a third gap above \(g/2\). Their distance is at most twice the displayed displacement. The aggregate conditional-expectation error is at most \(16(576K\lambda)/g<1/4\). Rounding therefore produces three nonzero pairwise orthogonal minimal projections; each is within Hilbert–Schmidt distance less than one of its original projector, so its rank is unchanged. Normality of the competitor is unnecessary for this alignment argument. Stationarity at the final minimizer supplies the true normality in (25).

Finally, \(132K=(132/256)N^{5/12}<N^{5/12}\) and \(576K(2\varepsilon)=(9/2)N^{-1/4}\) tends to zero. This places the entire concentrated branch strictly inside the specified canonical tube for large rank. The base gap, radius, unordered rank cap, and ordinary Dirichlet domain in (26) match the complete growing three-block input. Global tube uniqueness removes any need to differentiate the preliminary choices.

## Further shrinking-gap specialization

The complete shrinking-gap source was checked before using its pre-specialization bounds. Its spectral contraction, rounding, kinetic transfer, original multiplication comparison, frame row, and label estimates expose their gap dependence. In particular the radial error is \(NK_1/(g_1\eta_1)\), not an untracked higher inverse power of the gap.

The choices in (27) give \(a_1/\sqrt{g_1}=N^{-1/36}\to0\), so the translated radius stays in the canonical two-block cone. The actual transported gap is \(N^{-17/18}/64\). Both frame Young parameters tend to zero. The two inequalities in (28) retain the signed original Hamiltonian through its established positive coercivity shift.

Every exponent in (29) was recomputed, including an exact rational arithmetic check. The bad floor is \(N^{19/9}\), which dominates the ambient \(O(N^2)\) heat allowance. The IMS cost is \(N^{8/9}\), the geometric Young cost is \(N^{23/12}\), the high-frame allowance is \(N^{35/18}\sqrt{L_N}\), and the transported-frame allowance is \(N^{71/36}\sqrt{L_N}\). The relative radial coefficient also costs \(N^{71/36}\) when multiplied by \(N^2\). The omitted smaller terms, including \(a_1N^{3/2}\), lie below these bounds.

The new gaps are fixed powers of rank, so the explicit shell parameter still has logarithm \(O(L_N+j)\). Its full label heat sum and expected energy remain controlled. No gap-dependent entropy is discarded. The radial and shell domain extensions hold separately at each finite rank; they need no uniform capacity constant. The unchanged full-singlet energy bound restores the original temperature after variational min–max. These facts establish (30) from the displayed uniform estimates, rather than from an unjustified substitution into an earlier fixed-gap conclusion.

The complete growing three-block source was freshly read and its frozen hash checked against its sole review. Its canonical union has exactly the base gap and rank cap needed in (26), with one isometry and no rank label. Applying it at the fixed value \(g/2\) gives (31), including the complete moving connection, cycle Jacobian, physical interactions, and original coefficient fiber.

## Global heat and actual charge law

Displays (32)–(33) define exactly three invariant cutoffs. The weak plane is used only on the separated low support, and the low products extend by zero smoothly in the scalar spectral factor and locally Lipschitz overall. The angular cancellation gives the displayed sum of squared gradients. The eigenvalue and \(\mu\) rows yield the physical allowance \(32/(N\varepsilon)+(512/25)K/g=O_g(N^{5/12})\).

For a compact source test, positive cutoff truncation gives compact support in the appropriate open branch. The bounded weak-gradient row and the vanishing gradient almost everywhere on a zero set give convergence in kinetic form. Multiplication forms converge by domination; source approximation and gauge averaging give the full ordinary Dirichlet branch membership. No boundary regularity of the third-gap domain, plane cutoff, or canonical base is assumed.

The coercivity bound splits as \(\tfrac12(T+M_m)+\tfrac12T-B_N\) after discarding the nonnegative quartic term. Inserting the actual Dirichlet floor leaves the oscillator and full coefficient multiplicity in (34). Its heat factor is \([2\sinh(\beta m/4)]^{-9d}\). The original singlet trial then gives the stated negative \(N^{25/12}\) exponent. This is a heat estimate, not a moment or presumed Gibbs localization statement.

The geometric and upper-branch inclusions permit ordinary zero extension and give (35). The three-cutoff map is isometric, and its form error is exactly the physical IMS multiplier. Variational min–max gives (36). The exponent \(71/36\) exceeds \(47/24\) and remains below two; the final normalized rate is \(N^{-1/36}\sqrt{L_N}\). There is no sum over plane directions, cubic cuts, flags, or rank types.

For arbitrary degree, the ambient oscillator bound contributes \(q_E\log d\) in addition to \(O(N^2)\). The assumed second moment gives tail probability at most \(C_q/B^2\) and tail mean degree at most \(C_qN/B\). These are exactly the two tail terms in (37). The limits are taken in the stated order, and a uniform moment gives uniformity on the compact temperature interval.

The complete charge-length source was reread. Its root-lattice realization supplies some adjoint degree at most the charge length, for the representation or its conjugate. Its actual deleted-corner second moment is \(O_{m,I}(k^2N_{\rm original}^2)\); for fixed deleted rank and corner rank at least half the original rank, this is \(O_{m,I,k}(N_{\rm corner}^2)\). Thus the stated application retains the actual charge law and imposes no hard degree cutoff.

The scope is accurate. The theorem treats the entire ordinary Dirichlet region with fixed positive third inertia gap, including both weak directions, their crossings, and zero eigenvalues. It keeps the original full fermion space, mass, signed Hamiltonian, and final temperature. It proves no weight estimate for this region, no control of its complement, and no resolution of the remaining leading rank defect or prescribed planar, mass-removal, and low-temperature limits.
