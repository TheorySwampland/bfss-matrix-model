# Uniform Gaussian inertia gap review

Lacia freshly read the entire completed [source](uniform-gaussian-inertia-gap32.md), including every paragraph, all 25 numbered displays, the statement, scope, and provenance. The accepted source has SHA256 35a6c077654c60468bbeaa6bffc902bdc97725aae2d41ceef189ab9fa6680a8d. Its final three paragraph changes were checked against the complete-read version: the inverse convention, journal anchor, and provenance were clarified, with every display unchanged. This is the sole full-file review. The reviewer contributed the complex-cone covering proof and the weighted good-scale selection during development, then independently checked the assembled argument. This is shared development followed by complete verification, not blind independent discovery.

**Verdict: accepted.** No mathematical correction is required. The bound in (3) holds for every \(N\ge2\), every deterministic traceless Hermitian background, and every positive noise variance in the stated original coordinate normalization.

## Spectral filter check

The median can be chosen so that both strict positive parts have rank at most \(\lfloor N/2\rfloor\). Tracelessness gives (4), including its \(N\mu^2\) term, and guarantees the chosen part has squared norm at least \(1/2\). The commutator contraction is a Hilbert--Schmidt statement: after diagonalizing \(t\), each matrix entry is multiplied by an eigenvalue difference. No operator-Lipschitz assertion is required.

Each ramp difference in (6) is the length of an interval intersection. Disjointness gives the sum-of-squares inequality with constant one, even across zero and the endpoints. The geometric series defining \(Q\) converges, and (7) has the correct factor \(1/(\beta^2-1)\). Shifting the summation index is justified by this convergence. The bad-scale inequality removes at most \(3Q/4\), proving (8).

Centering loses at most half the squared norm because every support has size at most \(N/2\). The plateau contribution and the lower bound for \(\|h\|^2\) give exactly the second line of (9). With \(\beta^2=3/2\), its final constant is

\[
\frac{5/2-\sqrt6}{12}>\frac1{256}.
\]

The weighted-average selection is valid for the countable family: its nonnegative energies sum to at most the original energy, while its selected squared norms have finite sum bounded below as displayed. Zero-energy input is handled separately in the source. Actual support rank can be smaller than \(n_j\), which only strengthens the plateau fraction. Equations (10)--(11), including \(k\ge r/2\) and both bounds on the normalized height \(b\), therefore hold without a logarithmic loss.

## Algebraic covering check

The determinantal cone has complex dimension \(m_r=2Nr-r^2\). The factorial product in (14) agrees with the cited dimension and degree formulas; regrouping the factors gives the stated binomial product and \(D_r\le2^{2Nr}\).

The projection center \([I]\) is outside the projective determinantal variety for \(r<N\). Consequently the projective image is closed. After fixing a nonzero traceless representative \(z\), each fiber representative is \(z+aI\). Its determinant is a monic polynomial of degree \(N\), so every fiber is finite. Dimension is preserved. Pullback of a generic complementary linear section gives the degree bound; there is no base locus on the determinantal variety. The affine image is the cone over that projective image, including its vertex.

The graph map is injective and complex linear, preserving dimension and degree while identifying its Euclidean distance with (12). Its coefficients can be arbitrarily large. They do not enter the degree or volume estimates.

For the first line of (15), the Hopf fiber has length \(2\pi\), and projective volume equals degree times the volume of projective space. Radial integration gives exactly \(D_X\omega_{2m_r}R^{2m_r}\). The regular-point lower bound follows from complex-volume monotonicity and the Euclidean tangent-plane density. At a singular center, approaching through regular points and taking smaller contained balls gives the same lower bound. Lacia checked the relevant monotonicity in the original Lelong paper, Theorem 11 and Corollary 3, printed pages 260--261.

The packing balls are disjoint in the ambient complex space. Their intersections with the cone each have the stated lower volume, and their union lies in the larger centered ball. Division cancels the dimension-dependent unit-ball volume exactly. This proves (13) without an ambient-dimension, condition-number, or background-norm factor. A maximal finite separated set is an internal net even when the constrained subset is not closed.

## Gaussian and constant check

In the trace-orthonormal real coordinate convention, an off-diagonal Hermitian coordinate of each \(Y_I\) has variance \(1/N\). Multiplication by the plateau--zero eigenvalue difference gives variance \(b^2/N\). The two real coordinates for distinct unordered pairs and the nine flavors are independent. The trace constraint affects only diagonal coordinates. Thus (16) counts exactly \(18k(N-r)\) independent real coordinates, and an arbitrary fixed background changes only their means.

The density maximum and the Euclidean ball-volume estimate in (17) give the displayed bound. Since \(K\ge(9/2)Nr\), the factor \(\sqrt{eNr/K}\) is at most \(\sqrt{2e/9}<1\). The passage to the smaller exponent uses \(a\le1\).

The complex unit-sphere net has real dimension \(2N\), yielding the factor \(9^{2N}\) in (18). Its quadratic-form variance is exactly \((1-1/N)/N\). The noise bound satisfies \(18e^{-8N}\le e^{-6N}\) for \(N\ge2\). Summing the nine commutator bounds gives \(60\), and the graph-norm Cauchy--Schwarz constant is \(\sqrt{3601}<61\).

The filtered candidate in (20) lies in the deterministic set \(S_{r,X}\). Every internal net center retains the required positivity, rank, normalization, and plateau properties, so (17) applies at each center. No independence among centers is needed. The radius \(62\), mesh \(a_*/61\), and bound \(1+7564/a_*\le7565/a_*\) prove (21). The exponent surplus is

\[
9r(N-r)-(4Nr-2r^2)=5Nr-7r^2\ge\frac32Nr.
\]

Together with \(11\log2+4\log7565<44\) and \(\log a_*=-40\), this proves (22). The geometric sum in (24) and the noise complement give the asserted failure bound, including \(N=2\).

## Quantifier and scope check

The proof chooses its nets from the fixed background \(X\) alone. The event defined by the smallest inertia eigenvalue is Borel because that eigenvalue is continuous in \((X,Y)\). No measurable choice of a minimizing eigenvector, median, selected scale, or net as \(X\) varies is needed: those choices prove a pointwise probability bound for every fixed \(X\). The probability kernel is measurable, so the conditional and averaged assertions in (25) follow for any independent original law.

Scaling by \(\sqrt\gamma\) multiplies the inertia by \(\gamma\) and leaves the arbitrary-background quantifier intact. The theorem therefore gives precisely the constant and normalization in (2)--(3). The inverse-trace estimate in (25) is confined to the good event and is explicitly defined as zero outside it. The source correctly leaves an untruncated inverse moment, physical displacement cost, singlet realization, and charged heat-trace comparison to separate work.
