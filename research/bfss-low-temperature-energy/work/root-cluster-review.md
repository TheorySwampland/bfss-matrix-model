# Root-cluster review

The complete [root-cluster entropy construction](root-cluster-entropy.md) passes independent review, including its actual singlet comparison, finite-rank cluster correction, prescribed-budget entropy supremum, and quantitative correlated-path corollary. A second reviewer independently checked partial-kinetic uncertainty, complex covariance, and the torus-character argument. The final cluster source, equations (1)–(34), was inspected after its extension from the independent-root special case.

The [entry](../ENTRY.md), [problem](../input/problem.md), and preceding [slow Gaussian review](slow-gaussian-review.md) fix the physical convention. The extension concerns a single shared pure bosonic field, factored over independent torus-invariant root clusters and an independent centered Cartan factor. Internal bosonic entanglement in a cluster is allowed. Arbitrary slow–fermion density matrices are retained.

## Partial uncertainty

For a root \(e\) inside a normalized cluster wavefunction, define its kinetic energy using derivatives in its sixteen real coordinates alone:

\[
t_e=\frac1{2N}\int|\nabla_{q_e}u_C|^2.
\]

All other cluster variables are integrated. The usual coordinate-momentum uncertainty inequality still holds on this joint state, or equivalently on its possibly mixed root marginal. Finite normalization excludes \(t_e=0\).

Torus invariance of the cluster makes the root marginal phase invariant: every root character maps the torus onto the circle, and integrating the other rotated coordinates preserves their measure. Hence each root is centered and has vanishing complex pseudocovariance. Its ordinary complex covariance need not be real.

For a real coefficient vector \(v\),

\[
\operatorname{Var}(v\cdot q_e)\operatorname{Var}(v\cdot p_e)
\ge|v|^4/4,
\qquad
\operatorname{Var}(v\cdot p_e)\le2Nt_e|v|^2.
\]

Thus the real position covariance is at least \(1/(8Nt_e)\) times the identity. In the physical normalization \(z_e=(q_e^{\rm R}+i q_e^{\rm I})/\sqrt2\), the real and imaginary parts of \(w^*z_e\) each have coefficient-vector norm \(|w|/\sqrt2\). Adding their variance bounds gives

\[
C_e=\mathbb E(z_ez_e^*)\ge\frac1{8Nt_e}1_8.
\]

For a general transverse root plane this reads \(C_e\ge P_e/(8Nt_e)\). Reverse orientation replaces \(C_e\) by \(\overline{C_e}=C_e^{\mathsf T}\); the same Loewner bound holds because \(P_e\) is real.

Summing the sixteen coordinate uncertainty inequalities and using Cauchy–Schwarz gives

\[
\langle|q_e|^2\rangle\langle|p_e|^2\rangle\ge64,
\qquad
t_eV_{{\rm quad},e}\ge16\omega_e^2.
\]

No purity or independence of the individual root marginal is used. Consequently its bosonic kinetic plus background quadratic plus fermion energy obeys

\[
t+\frac{16\omega^2}{t}-8\omega+\omega n
\ge\frac{t}{16}n,\qquad 0\le n\le16.
\]

For \(n\le8\), minimizing after division by \(t\) gives \(n(16-n)/64\ge n/8\); for \(n\ge8\), the minimum is one, at least \(n/16\). The background ground energy has not been subtracted.

## Clean path and torus charge

For two roots in different clusters, their coordinate vectors are independent even though each may be entangled with other roots in its own cluster. The exterior-product expectation depends only on their Hermitian covariance matrices:

\[
\mathbb E\|z\wedge w\|^2
=\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD).
\]

The expression is separately increasing in the positive semidefinite order because \((\operatorname{Tr}D)1-D\ge0\). Therefore the root covariance bounds give at least \(56/(64N^2t_et_f)\) for a clean two-edge path. The coefficient \(56=8^2-8\) does not require a Gaussian law or real covariance.

Fix an off-diagonal output \(a\ne b\). Distinct intermediates \(c,d\notin\{a,b\}\) give four distinct vertices. The signed root characters in the cross expectation are, up to common reversal,

\[
e_a-e_c,\quad e_c-e_b,\quad e_b-e_d,\quad e_d-e_a.
\]

They form a directed simple four-cycle. Every proper nonempty subset has nonzero total weight: a proper edge subset has a nonzero boundary at some vertex. This remains a nontrivial character on the \(SU(N)\) torus. Every root weight has coordinate sum zero, so a nonzero subset sum cannot be a nonzero constant vector that vanishes only upon restriction to the trace-free torus.

Independence splits the expectation into factors belonging to the root clusters. Invariance of each cluster forces its factor to vanish unless its total character is zero. Thus a cross term can survive only if all four edges lie in one cluster. If either path is clean, its two edges belong to different clusters, so this condition is impossible.

Every clean path is consequently orthogonal to every other path. The full off-diagonal expectation splits into the sum of clean squared norms and the squared norm of the sum of dirty paths. The latter is nonnegative and may be discarded as a whole. Discarding dirty path cross terms individually would not be justified.

The entire diagonal-output contribution is also discarded as a nonnegative squared norm. This is essential: nonreal root covariances can give nonzero backtracking means, and those diagonal paths need not be pairwise orthogonal.

## Lost-path count

For a fixed partition of the positive roots into clusters, let \(d_C(c)\) be the number of root edges in cluster \(C\) incident to color vertex \(c\). Then

\[
W_N=\sum_C\sum_c d_C(c)(d_C(c)-1)
\]

counts exactly the ordered dirty paths with distinct endpoints. Put \(r_{ab}=\min\{t_{ab}^{-1},L\}\), \(s_a=\sum_{b\ne a}r_{ab}\), and \(A_L=N^{-2}\sum_{a<b}r_{ab}\). The physical coefficient of the clean-path bound is

\[
\frac N2\frac{56}{(8N)^2}=\frac7{16N}.
\]

The sum over all off-diagonal paths is \(\sum_a s_a^2-\sum_{a,b}r_{ab}^2\), and the missing dirty sum is at most \(L^2W_N\). Since \(\sum_a s_a=2N^2A_L\) and \(\sum_{a,b}r_{ab}^2\le2LN^2A_L\), the exact nonnegative quartic expectation satisfies

\[
\frac{W_b}{N^2}
\ge\frac74A_L^2-\frac{7L}{8N}A_L
-\frac{7L^2W_N}{16N^3}.
\]

The lower polynomial may be negative. The actual comparison operator must retain \(W_b\ge0\), rather than replace it by that polynomial as a purported positive summand.

The total cluster incidence is \(\sum_{C,c}d_C(c)=N(N-1)\). Thus a maximum within-cluster vertex degree \(\delta_N=o(N)\) implies \(W_N\le(\delta_N-1)N(N-1)=o(N^3)\). A maximum cluster size \(o(N)\), where size means number of root edges, is a sufficient stronger condition.

## Physical compression and trace

For a real normalized common field, \(\langle b_\lambda,\partial b_\lambda\rangle=0\). The exact flattened slow kinetic form therefore retains the full scalar oscillator \(L_m\). Torus invariance makes the same spectral-coordinate map an exact singlet isometry. Local Schwartz regularity on the regular chamber supplies a dense finite-energy core; the pulled-back form closure is handled exactly as in the reviewed slow Gaussian construction.

The conditional transverse Yukawa expectation vanishes by centering and independence from the fermion value. The independent centered Cartan factor adds nonnegative quartic variance. Actual single-\(X_1\) coordinates have no cubic background potential among these transverse roots. In contrast, a general commuting nine-matrix frozen background may have nonzero cubic expectation in a cluster with a triangle moment; the full physical conclusion does not follow there from the quartic argument alone.

With fixed root number operators in the ordered frame, the actual comparison is

\[
H_b\ge L_m\otimes1+\frac1{16}K_t(\lambda)+W_b(\lambda)\,1
\ge L_m\otimes1.
\]

The number operators commute and preserve the torus-fixed fermion space. For the pointwise comparison trace, set \(L=e\beta\log2/16\). Then

\[
\log(1+e^{-\beta t/16})
\le\frac{16}{e\beta}\min\{t^{-1},L\}.
\]

The sixteen root modes and the quartic lower bound give a quadratic optimization in \(A_L\). Its product-case part is

\[
\frac{N^2}{7\beta}
\left(\frac{256}{e\beta}+\frac{7\beta L}{8N}\right)^2
=\frac{65536N^2}{7e^2\beta^3}
+4N\log2+\frac{7e^2\beta^3(\log2)^2}{16384}.
\]

The cluster loss adds exactly

\[
\frac{7\beta L^2W_N}{16N}
=\frac{7e^2\beta^3(\log2)^2W_N}{4096N}.
\]

The full bound also contains the Cartan fermion term \(8(N-1)\log2\) and the scalar oscillator logarithm \(-(N-1)\log(2\sinh(\beta m/2))\).

The fixed occupation basis reduces the comparison heat operator to finitely many scalar nonnegative potentials. Scalar Feynman–Kac and closed-path Jensen, or form Golden–Thompson, convert the uniform fiber bound into the complete comparison trace. Positive-potential approximation and the confining oscillator justify unbounded coefficients. Min–max then bounds the compressed heat trace. No claim of operator monotonicity for the exponential is required.

## Entropy and scope

The finite comparison trace and finite physical energy imply finite entropy for an arbitrary reduced density matrix, including one of infinite rank. The exact singlet isometry preserves that entropy. Optimizing the leading expression \(\beta u+65536/(7e^2\beta^3)\) gives

\[
C_Su^{3/4},
\qquad
C_S=\frac{64}{3^{3/4}7^{1/4}\sqrt e}.
\]

At each fixed \(u,m>0\), the optimizing inverse temperature is independent of rank. The extra cluster correction divided by \(N^2\) is proportional to \(\beta^3W_N/N^3\), so it vanishes for \(W_N=o(N^3)\). The unchanged retained oscillator gives the earlier \(O(N\log N)\) slow-marginal entropy bound. The mass correction again has size \(\log(1/m)/N\), making the rank-first order necessary.

A supremum taken separately at each rank must impose a prescribed uniform budget \(W_N\le w_N\) with \(w_N/N^3\to0\). Merely requiring that each chosen partition can be embedded in some sequence with \(W_N=o(N^3)\) would impose no useful restriction at a single rank. A sequencewise statement avoids that issue, but is different from an unrestricted per-rank supremum.

The final quantitative corollary also checks. If \(\limsup w_N/N^3\le w\), the ordered entropy is bounded by the infimum of \(\beta u+A\beta^{-3}+B\beta^3\), with \(A=C_P\) and \(B=4C_Rw\). At its minimum,

\[
A\beta^{-3}=u\beta/3+B\beta^3,\qquad
\beta\le(3A/u)^{1/4},\qquad B\beta^6\le A.
\]

The value is therefore at most \(C_Su^{3/4}+2\sqrt{AB}\). Since \(4C_PC_R=16(\log2)^2\), the extra term is exactly \(8\log2\,\sqrt w\). Rearranging gives the stated necessary lower bound on the correlated-path density for an entropy excess. The result still counts no entropy from mixed cluster bosons or additional transverse labels.

The result permits entanglement inside each root cluster and arbitrary slow–fermion entanglement. It still uses one shared pure bosonic field and independence between clusters, and it excludes fermion dependence on transverse coordinates. It is an obstruction for that trial class, not an upper bound on unrestricted BFSS entropy.

The final source retains the entire dirty-path squared norm until discarding it as a nonnegative quantity, includes the additional finite-rank trace term, distinguishes the general frozen quartic observation from a complete energy comparison, and imposes a prescribed budget for the per-rank supremum. These were the necessary qualifications identified during review. No unresolved mathematical defect remains in the stated theorem.
