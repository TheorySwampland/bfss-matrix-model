# Multiblock rotation bound review

This is an independent audit of all twenty-five numbered equations and the surrounding claims in [multiblock fermion rotation bound](multiblock-rotation-bound.md). The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The normalization and coefficient estimate were checked against [unitary fast correction](unitary-fast-correction.md#one-particle-realization), [normal fiber completion](normal-fiber-completion.md#complete-fermion-comparison), and the underlying [color Casimir proof](gram-entropy.md#color-casimir-bound).

**Verdict.** Equations (1)–(25) pass. The exact sea correction, one-particle estimate, complete derivative column estimate, and added block-diagonal transverse rotation are valid with their stated fixed-center scope. The final unnumbered diameter sentence was clarified during review to require adjacent spacing \(R\); this resolves the only issue found. No physical energy estimate or thermal conclusion is supplied by this lemma.

## Equation audit

| Source equation | Verdict and checked scope |
| --- | --- |
| (1) | Pass. The normalization \(c=\sqrt2\psi\) gives \(c_i^2=1\); the skew coefficient makes \(q(b)=\frac12\sum_{i<j}b_{ij}c_ic_j\). |
| (2) | Pass. The CAR give the stated Lie homomorphism and adjoint identity, including their signs. No scalar commutator term occurs. |
| (3) | Pass. A Hermitian skew-transpose \(k_0\) has paired eigenvalues \(\pm\varepsilon\). The definitions give \(C^{\mathsf T}=-C\), and real symmetric \(H,P_0\). |
| (4) | Pass as an explicit hypothesis for the sea identity. The norm estimates do not require it. |
| (5) | Pass. A channel on the represented fermion algebra realizes the quadratic compression for every real symmetric contraction. |
| (6) | Pass. This is a mixed-unitary construction, including negative eigenvalues and odd-dimensional Majorana representations. |
| (7) | Pass. UCP Schwarz and norm contractivity control the whole column family. This is a norm statement, not a comparison against the original family Gram in operator order. |
| (8) | Pass. The multipliers on grades \(0,\pm1,\pm2\) are exactly those claimed. |
| (9) | Pass. The one-particle and lifted fermion maps are individually completely contractive on the relevant quadratic subspace. |
| (10) | Pass. Both active grades decay exponentially in \(t\). The integral is real antisymmetric; its quadratic lift is anti-Hermitian. |
| (11) | Pass. On the slow space the matrix is the identity; on each fast eigenvector its eigenvalue is \(e^{-t(\varepsilon-R)}\in[0,1]\). |
| (12) | Pass. Grade one has one fast endpoint and grade two has two fast endpoints. This accounts for the exact exponential factors. |
| (13) | Pass. The two integrals are \(1/(2R)\) and \(1/(3R)\), giving \(5/(6R)\). Coordinate damping is used in the column norm, where the scalar coefficient estimate is valid. |
| (14) | Pass. Squaring (13) and inserting \(240Nd\) gives \(240(5/6)^2=500/3\). The result holds on the complete fermion space. |
| (15) | Pass. The vacuum scalar is \(-\operatorname{Tr}(Cb)/4\), and the surviving slow term is exactly \(q(P_0bP_0)\). |
| (16) | Pass under (4). Each positive-grade matrix element is damped by its actual excitation energy; negative grades annihilate the sea. |
| (17) | Pass. Laplace integration gives the displayed resolvent with the actual \(r_j\). Unequal fast frequencies and all slow fermion labels are retained. |
| (18) | Pass. Both real coordinates belonging to a color pair receive the same scalar \(e^{-tr_{ab}}\). |
| (19) | Pass. The Cauchy Fourier transform gives \(e^{-t|q_a-q_b|}\). This is a UCP map on the complete color matrix algebra. |
| (20) | Pass. The one-particle integral uses \(1/R+1/(2R)\), without asserting an additional operator-norm exponential for the off-diagonal Schur multiplier. |
| (21) | Pass. The two-block color grading permits only fast-to-slow terms, so the construction reduces to the reviewed negative commutator with denominator \(2r^2\). |
| (22) | Pass. Commuting color adjoints and anticommuting transverse gamma matrices imply the displayed relations. Fast compression excludes grade zero. |
| (23) | Pass. There is no coordinate damping here, and the two fast endpoints alone give integrability. |
| (24) | Pass. The common compressed coefficient family obeys the same \(240Nd\) bound. Integration gives \(1/(2R)\), hence the constants \(9\) and \(60\). |
| (25) | Pass on each fast block pair. The frequency is constant on that pair, giving the commutator denominator \(4r_{ab}^2\) and the sea action with denominator \(2r_{ab}\). |

## Clifford normalization and channel

The identity \([q(b),c_i]=-\sum_jb_{ij}c_j\), followed by another use of the CAR, gives \([q(b),q(e)]=q([b,e])\). Taking adjoints gives \(q(b)^*=q(b^*)\). In particular, no factor of two is missing in the lifted adjoint actions.

For the diagonalization in (6), conjugation by \(d_i\) changes the sign of \(d_jd_k\) precisely when exactly one of \(j,k\) equals \(i\). The two conjugation maps associated with distinct Majoranas commute: the anticommutation sign between the implementing unitaries disappears in their inner automorphisms. Therefore the composition multiplies \(d_jd_k\) by \(\lambda_j\lambda_k\), exactly as required by \(AbA\). Every weight in (6) is nonnegative. The vanishing diagonal of a skew-transpose coefficient removes any possible scalar issue.

This proof works directly in an odd-dimensional irreducible representation. A doubled-Clifford conditional-expectation proof would need more care: its channel on the full universal odd Clifford algebra need not descend to a chosen central-volume quotient. Its restriction to the even algebra does descend. The mixed-unitary proof in the source avoids that issue altogether.

For a UCP map, the Schwarz inequality gives

\[
\sum_j\Phi(T_j)^*\Phi(T_j)
\le\Phi\!\left(\sum_jT_j^*T_j\right).
\]

Taking norms proves (7). A linear combination of common unitary conjugations with total coefficient variation at most one contracts the column norm by the triangle inequality. The same statements hold for row norms. Neither argument asserts joint contractivity of the pair \((\mathcal J_1,\mathcal J_2)\); the proof of (13) correctly uses the sum of their separate bounds.

## Grade and derivative

For a \(C\)-matrix element from eigenvalue \(\mu\) to eigenvalue \(\lambda\), the grade is \(l=\lambda-\mu\). The multipliers of the two maps are

\[
\begin{array}{c|rrrrr}
l&-2&-1&0&1&2\\ \hline
\mathcal J_1&0&-1&0&1&0\\
\mathcal J_2&-1&0&0&0&1
\end{array}.
\]

The sine representation is a difference of two unitary conjugations divided by \(2i\). The extra factor in \(\mathcal J_2\) is the average of the identity and conjugation by \(e^{i\pi C}\). The lifted maps have these same representations using \(q(C)\), because (2) intertwines every power and exponential of the adjoint actions. Their use requires the five-grade description only on quadratic operators; the full fermion operator algebra may have other grades.

Transpose preserves each skew-transpose grade component, while adjoint exchanges \(l\) and \(-l\). It follows that \(\mathcal J(b)\) is skew-transpose and anti-Hermitian for Hermitian \(b\), hence is real antisymmetric. Multiplication on both sides by the real symmetric \(A_t\) preserves this property.

Let \(M_B=\|(B_j)_j\|_{\rm c}\). Since every \(B_j\) is Hermitian,

\[
\sum_je^{-2tr_j}B_j^2
\le e^{-2Rt}\sum_jB_j^2.
\]

Applying first the grade bound and then the common channel \(\Phi_{\widetilde A_t}\) gives, for \(p=1,2\),

\[
\left\|\left(
e^{-tr_j}q(A_t\mathcal J_p(b_j)A_t)
\right)_j\right\|_{\rm c}
\le e^{-(p+1)Rt}M_B.
\]

Integrating and adding proves (13). This derivation does not commute different Yukawa coefficients. The inherited complete coefficient bound is also correctly normalized: each spatial direction gives \((80/3)Nd\) by the two four-species color Casimir bounds, and summing nine directions gives \(240Nd\). Orthogonal restriction of the real boson coordinate family can only decrease its positive sum of coefficient squares.

## Exact sea action

Choose the elementary pair \(k_0=\begin{psmallmatrix}0&i\varepsilon\\-i\varepsilon&0\end{psmallmatrix}\), and set \(a=(c_1+ic_2)/2\). Then

\[
q(k_0)=\varepsilon(a^*a-\tfrac12),
\qquad
q(C)=a^*a-\tfrac12.
\]

Thus the sea is the zero-occupation vector, its energy is \(-\varepsilon/2\), and summing pairs gives \(-\operatorname{Tr}H/4\). Its fast covariance is \(\langle c_ic_j\rangle=\delta_{ij}+C_{ij}\). Contracting with \(b_{ij}/4\) gives \(-\operatorname{Tr}(Cb)/4\), fixing the sign in (15).

The zero-grade fast quadratic terms are number conserving. Their nonconstant part annihilates the vacuum; the grade-zero slow part remains \(q(P_0bP_0)\). This proves the operator identity (15), with the identity on every slow label. The two assumptions in (4) remove exactly these two pieces.

For a positive-grade component with one-particle endpoints \(\varepsilon_\lambda,\varepsilon_\mu\), its excitation energy is \(\varepsilon_\lambda-\varepsilon_\mu=|\varepsilon_\lambda|+|\varepsilon_\mu|\): one endpoint is zero for grade one, and the signs are opposite for grade two. Multiplication by \(A_t\) on both sides therefore produces the same exponential as \(e^{-t(F_0-E_{\rm sea})}\) on its sea action. Negative-grade components annihilate the sea. This proves (16) even when distinct fast frequencies occur in one coefficient.

Including \(e^{-tr_j}\) and integrating gives (17). The full fermion resolvent exists because \(F_0-E_{\rm sea}\ge0\) and \(r_j>0\). Its negative sign comes from the definition of \(s\), not from a vacuum convention. No averaging or restriction of the slow fermion state was used.

## BFSS application

For the prescribed gamma normalization, the one-particle Yukawa matrix has the form \(\pm\sum_I\Gamma^I\otimes\operatorname{ad}_{X_I}\) in the orthonormal color basis, with the consistent common sign fixed by the physical Hamiltonian. Consequently its norm is bounded by \(2\sum_I\|X_I\|_{\rm op}\). The source's convenient bound \(18a\) is valid, including when only eight transverse terms are present.

The kernel of the center color adjoint is exactly the block-diagonal color space. An off-diagonal \(Y_I\) sends a block-diagonal color matrix to an off-diagonal commutator, which proves \(P_0k_YP_0=0\). The other condition in (4) follows from \(\operatorname{Tr}(\Gamma^1\Gamma^I)=0\) for \(I=2,\ldots,9\). The center one-particle fast eigenvalues have absolute values \(r_{ab}\).

The Schur multiplier in (19) is an average of conjugations by \(e^{iuQ}\), with a positive probability density. It preserves the off-diagonal color subspace and gives \(\|D_tY_I\|_{\rm op}\le\|Y_I\|_{\rm op}\). Therefore \(\sup_t\|b_t(Y)\|\le18a(Y)\). Integrating the separate grade endpoint bounds proves (20). An operator-norm estimate \(\|D_tY\|\le e^{-Rt}\|Y\|\) on that subspace has not been proved or used.

For two blocks, the color adjoint of an off-diagonal matrix exchanges the slow and fast subspaces. Only grades \(\pm1\) occur, \(H=r\) on the fast space, and \(b_t=e^{-rt}k_Y\). These facts give (21), with the same sign as the resolvent action (17). The functional calculus and coordinate maps commute with the residual block action, so the construction is an equivariant dressing of the reference sea and arbitrary slow labels.

## Block-diagonal transverse rotation

The projector \(P_{\rm f}\) is real symmetric. Applying \(\Phi_{P_{\rm f}}\) to the complete Yukawa coefficient family produces exactly its fast quadratic compression. UCP Schwarz followed by orthogonal coordinate restriction therefore preserves the upper bound \(240Nd\).

For block-diagonal \(A_I\), the color adjoints of \(Q\) and \(A_I\) commute. Their gamma factors anticommute for \(I\ne1\), proving \(\{k_0,k_{A,{\rm f}}\}=0\). This also gives commutation with \(k_0^2\) and hence with \(H\). On the fast space, anticommutation with \(C\) leaves only grades \(\pm2\), proving all of (22).

In (23), the grade-two endpoint factor is \(e^{-2Ru}\), and there is no coordinate oscillator factor. Its integral is \(1/(2R)\). Thus

\[
\|t(A)\|\le\frac{18a(A)}{2R},
\qquad
\|(\partial_{A_j}T)_j\|_{\rm c}
\le\frac{\sqrt{240Nd}}{2R},
\]

which proves both parts of (24). Since \(k_A\) preserves each fast color block pair, one may use \(H=r_{ab}\) on that pair. There \(\mathcal J_2=\operatorname{ad}_C/2\), and the integral gives precisely (25). Its positive-grade sea action is \(-q(k_{A,{\rm f}})P/(2r_{ab})\); the slow-only quadratic operator is excluded and remains unchanged in the internal Hamiltonian.

## Scope

The estimates concern fixed centers, derivatives in the specified real \(Y\) or \(A\) coordinate families, and the complete finite fermion space. They do not estimate derivatives with respect to changing centers, physical orbit kinetic terms, or a full dressed Hamiltonian remainder. In particular, smallness of the one-particle generator does not imply smallness of its extensive quadratic lift on the complete Fock space.

The source correctly requires the actual center diameter in a direct Taylor estimate involving \(k_0\). The final equally spaced specialization now explicitly fixes the adjacent spacing to \(R\): then \(\|k_0\|=(K-1)R\le KR\). If the adjacent spacing is \(L>R\), the correct diameter is \((K-1)L\). The author made this clarification during the audit, and the corrected source sentence was reread.

The conclusions provide valid ingredients for the separate [physical multiblock construction](physical-multiblock-dressing.md). Its metric, orbit, center-derivative, and complete energy estimates require their own audit. No ordered thermal limit, \(14/5\) law, or prescribed coefficient is established here.
