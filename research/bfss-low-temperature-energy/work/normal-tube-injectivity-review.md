# Global normal-tube injectivity review

The [global injectivity theorem](normal-tube-injectivity.md) passes independent root review. The entire proof, including its gap and IMS corollary, was read and rederived against the previously established [normal metric](normal-tube-metric-review.md) and [regular-tube heat theorem](regular-tube-heat.md). It supplies global injectivity on the explicit cone \(a(Y)<2^{-17}\rho(C)\); it does not assume that the complete valley is covered by this cone.

## Multiplier and chord

The two parts of the Schur multiplier estimate have complementary convergence ranges. Gaussian diagonal-unitary conjugation gives the small-time bound \((\pi t)^{-1/2}\), which is integrable at zero. Separation and disjoint-ball counting give a row square-sum bound \(\rho A_9e^{-t\rho^2}\) for \(t\ge\rho^{-2}\), which is integrable at infinity. The factorization \(K_{ab}=\langle v_a,e_b\rangle\) realizes entrywise multiplication as \(V^*(A\otimes1)W\), so the row bound controls the operator norm without a factor depending on matrix size. Integrating the two bounds gives \(C_9/\rho\).

The explicit bound \(C_9<2048\) uses only elementary inequalities. In particular, the tail ratio is less than \(1/32\) for \(k\ge2\), and the first tail term is at most \(9\cdot7^9/64\). These estimates give \(A_9<4096\); using \(e>5/2\) then gives the stated bound on \(C_9\). A separate numerical sum gave \(C_9\approx1087.054459\), but no numerical input is needed for the proof. This constant is local to the multiplier theorem and is unrelated to the entropy lower bound also denoted \(C_9\) in older notes.

For a normal vector at a diagonal commuting tuple, the off-diagonal constraint is \(z_{ab}\cdot Y_{ab}=0\), so \(L_D^*L_DY=\Omega^2Y\). Hence \(A=L_D\Omega^{-2}Y\) satisfies \(L_D^*A=Y\). For any other commuting tuple, including a singular one in another basis, \(\delta=C'-D\) satisfies the exact equation \(L_D\delta=-Q(\delta)\). No eigenvalue matching or small-displacement expansion is used.

The trace-norm commutator estimate and the nine-component pair sum give

\[
|\langle Y,C'-C\rangle|
\le\frac{16C_9a(Y)}{\rho(C)}|C'-C|^2.
\]

Thus the squared-distance comparison has coefficient \(1-32C_9a(Y)/\rho(C)\), which exceeds \(1/2\) on the stated cone. This proves that the base is the unique global nearest commuting tuple. Applying the chord estimate at both bases gives the global \(2\)-Lipschitz bound for the recovered base. These arguments do not infer global uniqueness from local curvature.

## Smooth inverse and cutoff

The previously proved shape bound is \(\|S_Y\|\le10a(Y)/\rho(C)<1\). It gives local nonsingularity of the full normal addition map. Global injectivity then makes that local diffeomorphism a diffeomorphism onto its open image. The statement concerns actual commuting tuples, so the torus and Weyl redundancies have already been identified. Gauge equivariance follows from uniqueness and invariance of the defining norms.

The distance from a regular commuting tuple to the commuting collision set is exactly \(\rho/\sqrt2\). For the nontrivial lower bound, projection onto two orthonormal vectors in a repeated joint eigenspace produces weights in \([0,1]\) summing to two. Their weighted sum of \(|d_a-q|^2\) is at least the sum of the two smallest entries, and that sum is at least \(\rho^2/2\). This argument also permits a different eigenbasis at the collision tuple and preserves the trace constraint in the matching upper construction.

The recovered gap is therefore \(2\sqrt2\)-Lipschitz, the normal residual is \(3\)-Lipschitz, and the ratio \(a(Y)/\rho\) has weak gradient less than \(4/\rho\). The two scalar cutoff factors have the stated derivative bounds. Their support has a strict cone margin and a positive gap. A bounded sequence in the support has bounded base and normal parts because \(|C+Y|^2=|C|^2+|Y|^2\); it cannot converge to the boundary of the normal image. Consequently zero extension introduces no boundary jump.

For \(\chi_1=\sin(\pi\sigma/2)\) and \(\chi_0=\cos(\pi\sigma/2)\), the sum of squared gradients is exactly \(\pi^2|\nabla\sigma|^2/4\). Multiplication by the physical kinetic coefficient \(1/(2N)\) yields

\[
\frac1{2N}\sum_j|\nabla\chi_j|^2
\le\frac{\pi^2}{8N\rho_0^2}
\left(2\sqrt2+\frac{16}{2^{-17}}\right)^2.
\]

The gauge-invariant cutoffs preserve the singlet space. The regular cutoff can touch \(\rho=\rho_0\) in its support closure, but vanishes there; approximating it by \((\chi_1-\delta)_+\) and then smoothing proves membership in the relevant Dirichlet form domain. Thus the IMS conclusion is a genuine physical localization with an explicit rank-independent constant, rather than a formal coordinate partition.

## Scope

The complete regular-tube heat and packing bounds apply to the whole image of the smaller cone with \(\rho>\rho_0\), without a further injectivity or chart-count hypothesis. Neither injectivity of the larger \(1/32\) cone nor an upper heat bound for the complementary IMS piece is proved. Collisions, shrinking gaps, and the full valley trace remain open. This result does not change the completion status of the prescribed thermal limits or low-temperature coefficient.
