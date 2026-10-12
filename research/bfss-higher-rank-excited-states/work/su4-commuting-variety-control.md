# Smooth control by the commutator

Date: 2026-10-12. Status: new finite-dimensional derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note supplies the commuting-variety estimate needed to extend the SU(2) internal fast-line argument to an SU(3) block. Its constants may depend on the fixed matrix size and number of matrices; it makes no dimension-free assertion.

## Result

Let $\mathcal V_{d,s}$ be the Euclidean space of $s$ Hermitian $d\times d$ matrices, with the Hilbert–Schmidt tuple norm, and let $\mathcal Z_{d,s}$ be its commuting subset. Write

$$
\kappa(A)=\left(\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2\right)^{1/2}.
\tag{1}
$$

Suppose that $f$ is a $C^2$ map from the ball $\|A\|<4\rho$ to a Banach space, that $f=0$ on every commuting tuple in this ball, and that $\|D^2f\|\le M$ there. Then

$$
\boxed{\|f(A)\|\le C_{d,s}M\kappa(A),\qquad \|A\|\le\rho.}
\tag{2}
$$

The result also holds on traceless Hermitian tuples and on a fixed direct sum of such matrix algebras. For a direct sum, the right side may be replaced by the sum of the commutator norms of its summands. No regularity assumption on the nearest commuting tuple is needed: repeated joint eigenvalues, the scalar tuple, and every collision stratum are included.

This is stronger than applying a first-derivative bound to the distance from the commuting locus. The latter gives only a square-root commutator estimate. The additional derivative cancellation in the proof is what restores a full power of $\kappa$.

## Distance estimate

For fixed $d,s$, one has

$$
\boxed{\operatorname{dist}(A,\mathcal Z_{d,s})^2\le C_{d,s}\kappa(A).}
\tag{3}
$$

Here is an elementary proof that also fixes its scope. Set $\epsilon=\kappa(A)>0$ and $\delta=\sqrt\epsilon$. Induct on $d$, the case $d=1$ being exact.

If the spectral diameter of each $A_i$ is at most $(d-1)\delta$, replacing each matrix by its scalar mean gives a commuting tuple at distance at most $C_{d,s}\delta$.

Otherwise diagonalize a matrix $A_p$ with spectral diameter greater than $(d-1)\delta$. Divide its ordered eigenvalues into maximal consecutive clusters whose adjacent gaps are at most $\delta$. There are at least two clusters, each of dimension less than $d$, and every gap between different clusters exceeds $\delta$. Let $P_a$ be their spectral projections and set

$$
A_i'=\sum_aP_aA_iP_a.
$$

For every off-block matrix element, the eigenvalue difference of $A_p$ has absolute value greater than $\delta$. Hence

$$
\sum_i\|A_i-A_i'\|_{\rm HS}^2
\le\delta^{-2}\sum_i\|[A_p,A_i]\|_{\rm HS}^2
\le\epsilon.
\tag{4}
$$

For a fixed cluster projection $P$, the compressed commutator satisfies

$$
[PA_iP,PA_jP]
=P[A_i,A_j]P-PA_i(1-P)A_jP+PA_j(1-P)A_iP.
\tag{5}
$$

Its tuple norm is at most $C_{d,s}\epsilon$, because the off-block factors in the last two terms each have Hilbert–Schmidt norm at most $\sqrt\epsilon$ by (4). Apply the induction hypothesis to all compressed matrices in each proper block. It produces commuting tuples in those blocks at total distance at most $C_{d,s}\sqrt\epsilon$. Their direct sum commutes, and (4) proves (3). The construction preserves the trace of every matrix, so the same proof applies to traceless tuples.

The case $\epsilon=0$ is immediate. No matrix-norm normalization entered the argument. In particular (3) has the correct homogeneous scaling under $A\mapsto tA$.

For context, almost commutativity and approximate joint diagonalization are related in the primary paper [Glashoff–Bronstein, *Almost-commuting matrices are almost jointly diagonalizable*](https://arxiv.org/abs/1305.2135). The fixed-dimension estimate used here is supplied by (3)–(5), rather than by importing a dimension-uniform theorem.

## Nearest commuting tuple

Choose a nearest commuting tuple $C$ and write $A=C+Z$. The set $\mathcal Z_{d,s}$ is closed, so a minimizer exists. Since the zero tuple is available, $\|Z\|\le\|A\|$ and $\|C\|\le2\|A\|$. A simultaneous unitary conjugation puts

$$
C_i=\operatorname{diag}(c_{1i},\ldots,c_{di}),\qquad
c_a=(c_{a1},\ldots,c_{as})\in\mathbb R^s.
$$

Differentiating the squared distance along diagonal commuting variations shows that the diagonal entries of $Z$ vanish. Differentiating along the unitary orbit of $C$ gives, for every $a\ne b$,

$$
\sum_i(c_{ai}-c_{bi})Z_{i,ab}=0.
\tag{6}
$$

These statements remain valid at singular tuples; they use actual commuting paths, not a smooth-manifold description of the entire commuting variety. On traceless tuples the diagonal variations are trace zero; since $Z$ is itself trace zero, the same conclusion follows.

Define $L_CZ$ by

$$
(L_CZ)_{ij}=[C_i,Z_j]+[Z_i,C_j].
$$

Writing $d_{ab}=c_a-c_b$ and $Z_{ab}=(Z_{1,ab},\ldots,Z_{s,ab})$, the elementary exterior-product identity and (6) give

$$
\sum_{i<j}|d_{ab,i}Z_{j,ab}-d_{ab,j}Z_{i,ab}|^2
=|d_{ab}|^2|Z_{ab}|^2.
\tag{7}
$$

Thus the sum of $|d_{ab}|\,|Z_{ab}|$ is bounded by a fixed constant times $\|L_CZ\|$. Also,

$$
[A,A]=L_CZ+[Z,Z],\qquad
\|L_CZ\|\le\kappa(A)+C\|Z\|^2\le C\kappa(A),
\tag{8}
$$

where the last step is (3).

## Derivative cancellation at an eigenvalue collision

For each pair $a,b$, let $C^{ab}$ be obtained from $C$ by replacing $c_a,c_b$ by their common mean. It remains commuting and traceless when appropriate, and

$$
\|C-C^{ab}\|\le C|d_{ab}|.
\tag{9}
$$

At $C^{ab}$, the derivative $Df(C^{ab})$ annihilates the entire off-diagonal $ab$ tuple space. To see this, decompose an arbitrary Hermitian $ab$ perturbation into its real and imaginary root directions. Each component has the form $(u_iH)_i$ for one fixed Hermitian root matrix $H$ supported in the $ab$ block. Every tuple $C^{ab}+t(u_iH)_i$ commutes, because $C^{ab}$ is scalar on that block. The derivative of $f$ along each such path is therefore zero. Linearity gives the claim for their sum.

The Hessian bound and (9) consequently give

$$
\|Df(C)[Z_{ab}]\|\le CM|d_{ab}|\,|Z_{ab}|.
\tag{10}
$$

The derivative also annihilates all diagonal variations, since those paths commute. Summing (10) and using (7)–(8) yields

$$
\|Df(C)[Z]\|\le CM\|L_CZ\|\le CM\kappa(A).
\tag{11}
$$

The line segments used above stay inside the ball of radius $4\rho$: $\|C\|\le2\rho$, pair averaging does not increase its norm, and $\|Z\|\le\rho$. Taylor's theorem at $C$, together with $f(C)=0$, (3), and (11), proves

$$
\|f(A)\|\le\|Df(C)[Z]\|+\tfrac12M\|Z\|^2
\le C_{d,s}M\kappa(A),
$$

which is (2).

For a direct sum of matrix algebras, choose nearest commuting tuples independently in each factor and repeat the same argument. Cross terms in the Taylor remainder are bounded by the sum of the squared distances. All constants remain finite because the ranks are fixed.

## Application to a fast line

Fix a compact family of normalized scalar block centers with positive minimum gap. Suppose a smooth, equivariant even fast line $P_{\rm cov}(c+W)$ has uniformly bounded finite oscillator moments and two parameter derivatives. Its frozen charge defect

$$
f_\alpha(W)=E_\alpha(c+W)P_{\rm cov}(c+W)
$$

is a Banach-valued $C^2$ map after fixing the required oscillator Sobolev order. If the line equals the common root-product vacuum on every commuting internal tuple, then $f_\alpha=0$ there. Equation (2) gives

$$
\|E_\alpha(c+W)P_{\rm cov}(c+W)\|
\le C\left(\sum_{i<j}\|[W_i,W_j]\|^2\right)^{1/2}.
\tag{12}
$$

The same conclusion applies to the complete leading retained charge coefficient $\mathcal A_\alpha(c+W)$ once its commuting-locus cancellation has been established. The latter is an algebraic and geometric hypothesis, separate from the lemma; individual Berry, orbit-spin, density, and moving-frame terms need not vanish separately.

In physical variables $W=B/R$, (12) gives a frozen off-diagonal charge defect $CR^{-3/2}\|[B,B]\|$, and the analogous retained coefficient contributes $CR^{-3}\|[B,B]\|$. This is exactly the power used in the SU(3) retained-channel argument. The lemma therefore removes the additional analytic loss caused by replacing a rank-one SU(2) commuting locus by an SU(3) commuting variety. The actual fast projection, its covariance, and commuting-locus cancellation must still be supplied by the corresponding channel construction.
