# Physical character positivity review

Lacia read the complete [source](physical-character-positivity28.md), including every paragraph, all fifteen numbered displays, the exact certificate code, and the final scope. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and earlier [rank-two large-mass character proof](../work/twisted-character-positivity.md) were also reread. The durable [certificate](physical-character-positivity-certificate28.py) was read in full and checked against the displayed code.

**Verdict: accepted.** No mathematical correction is required. The actual rank-two Yukawa family has smooth closed paths with a nonreal ordinary full-fermion trace, and other such paths with strictly negative real part. The latter also give a negative parity-paired contribution. The integrated twisted character is real, while its positivity and the proposed integrated character-majorization inequality remain unresolved.

This is the sole complete source review by the same focused collaborator who participated in developing the examples. Lacia independently computed the pulse coefficient and the Gaussian-integer determinant before this full-source audit; the author independently reproduced both calculations using separate implementations. The root also reported a complete source check and successful execution of the durable certificate. These are recorded development and verification steps, without a claim of blind discovery.

## Physical convention

The Fourier coefficient in (1) is the charged multiplicity heat trace, with no inserted carrier dimension. The conditional implication from a nonnegative integrated character to \(Z_\lambda/d_\lambda\le Z_s\) follows by Haar projection and the character bound. The source correctly distinguishes that pointwise hypothesis from nonnegative Fourier coefficients.

Expanding the original Yukawa term with \(\gamma=\sqrt2\psi\) gives precisely the factor \(i/4\) in (2). The matrix multiplying that factor is real antisymmetric. All \(16d\) Majoranas and the full \(2^{8d}\)-dimensional ordinary fermion space remain present.

For the explicit antiunitary, put \(P=\gamma_2\gamma_4\cdots\gamma_{2n}\), with \(n=8d\). Conjugation by \(P\) fixes every odd Majorana and negates every even one. Coordinate conjugation also negates the imaginary even Majoranas and fixes the real odd ones, so the two sign changes cancel. Therefore \(C_F=PK\) fixes them all. Since \(n\) is divisible by eight, \(P\overline P=1\), giving \(C_F^2=1\). Real quadratic generators preserve the fermion gauge action. These observations verify every relation in (3).

Coordinate parity restores the sign of the Yukawa multiplier and preserves the kinetic, quartic, and mass forms. It also commutes with the orbital gauge action. The compact core and its regulated form closure are preserved, so the antiunitary trace argument is legitimate for the actual heat operator. Antiunitary conjugation preserves product order, proving the path identity in (4) without reversing time. It establishes integrated reality, without a positivity conclusion.

## Pulse and spin trace

The nine matrices in (5) are real symmetric Clifford matrices. Their pairwise relations, squares, and volume product \(+I_{16}\) were checked exactly. The factor \(1/\sqrt2\) in the pulse configuration cancels the \(\sqrt2\) in the rank-two structure constants. Consequently (6) is an actual prescribed BFSS Yukawa operator, rather than an arbitrary matrix potential.

The CAR give \([F_j,\gamma]=-iA_j\gamma\). Acting on the column of basis operators reverses the numerical matrix order under successive conjugations. Thus the displayed \(S=e^{-t_1F_1}\cdots e^{-t_9F_9}\) has exactly the reversed one-particle product in (7), and chronological pulse order \(9,8,\ldots,1\). Reversal of the whole chronological order conjugates its ordinary trace, preserving its real part.

Forty-eight Majoranas give twenty-four complex modes. The full spin character therefore has the normalization \(2^{-24}\) in (8). The reciprocal-eigenvalue formula proves its squared determinant identity; the logarithmic equality is used in its analytic neighborhood of the identity. No choice of a chiral or graded trace is involved, and no global choice of a square-root sign is used in the negative-real certificate.

## Exact coefficient

The decreasing color product in (9), its factor \((-1)^{s(s-1)/2}\), and the inversion count in (10) agree with the reversed product convention. The recursion multiplies squarefree polynomials with the correct Clifford permutation sign. Its complete trace row is

\[
(-1,-8,54,276,360,144,0,0,0).
\]

The rational logarithmic sum is \(5/16\). Multiplication by \(\tfrac12\operatorname{Tr}_{16}(\Gamma^1\cdots\Gamma^9)=8\), and by \(i^9=i\), gives exactly \(5i/2\) in (11). Independent subset calculations and the executed source code reproduce this result.

Complex conjugation negates all pulse areas, so imaginary coefficients have odd total degree. Any odd product of fewer than nine spatial gamma matrices has zero spinor trace after Clifford reduction. At degree nine, only the term containing all nine indices once can contribute. Thus exponentiating the logarithm introduces no additional imaginary term at that degree, and parity excludes degree ten. This verifies (12), including its \(O(t^{11})\) remainder and the existence of nonreal weights for sufficiently small positive equal pulse areas.

## Negative real certificate

For (13), each reciprocal eigenvalue pair contributes \(-i(\lambda^r+\lambda^{-r})\) to \(\det(iI-O^r)\). There are twenty-four pairs and \((-i)^{24}=1\). The lift sign disappears under an even power. The identity extends from regular elements by analyticity, so it has no logarithm or square-root branch ambiguity.

The relation \(A_j^3=-A_j\) and \(\cosh(\log2)=5/4\), \(\sinh(\log2)=3/4\) give exactly the factors in (14). Clearing their denominators makes \(Q_{\mathbb Z}\) and \(M\) Gaussian-integer matrices. Since

\[
M=4^{90}(iI_{48}-O^{10}),
\]

the determinant denominator is \(4^{90\cdot48}=4^{4320}\), as in (15). Normalizing the full trace would divide by the further positive factor \(2^{24}\), which does not change the sign.

Lacia's exact Gaussian-integer Bareiss calculation checked every real and imaginary division remainder. It reproduced a negative real integer and a positive imaginary integer, each with 2796 decimal digits, the displayed prefixes, and both complete signed-decimal hashes. These agree with the author's independently computed exact-domain determinant. The source's extracted certificate also completed successfully, including its table, rational coefficient, Clifford, sign, digit-count, and hash assertions.

The final durable script is byte-for-byte equal to the displayed Python block with its final newline. Its only subsequent code change clarified that the negative quantity is the real part of the trace; that output statement is accurate. The root independently executed this durable version successfully. Neither the proof nor the sign test depends on a numerical determinant or a Pfaffian-positivity assertion.

## Continuum path and scope

Disjoint smooth bumps with the stated areas produce the operator factors exactly: within each bump the Yukawa operator is a scalar function times one fixed \(F_j\). The order \(9,8,\ldots,1\) gives \(S\), and twenty repeated patterns give \(S^{20}\). All bumps fit inside any fixed positive time interval. Their vanishing near the endpoints makes a smooth closed path, and their finite derivatives give finite kinetic action.

At most one spatial matrix is nonzero at each time, so the original quartic potential vanishes identically. The scalar mass term remains finite and supplies a positive factor. These are actual regulated continuum paths, with no Trotter approximation or fermion truncation.

The finite-dimensional fermion evolution is continuous in a bounded path under the uniform norm. Scalar oscillator bridges have full support on continuous paths with the prescribed endpoints; the corresponding integrated loop measure also assigns positive mass to neighborhoods of the constructed loop. Hence strict negativity of the real part persists on a set of positive path measure. The quartic scalar weight remains positive on these bounded neighborhoods. Parity preserves the scalar measure and action while conjugating the fermion trace, so the paired contribution is twice that negative real part.

The source draws the correct conclusion from this obstruction. It rules out nonnegative raw and elementary parity-paired path weights as a proof of the proposed integrated comparison. It neither produces a negative integrated character nor disproves \(Z_\lambda/d_\lambda\le Z_s\) or a subextensive high-charge comparison. The earlier rank-two large-mass integrated positivity remains compatible with the examples. No prescribed rank, mass-removal, or low-temperature limit is inferred.

## Verification record

The complete source has fifteen consecutive display tags, balanced mathematical delimiters and environments, closed code fences, resolving local links, and no trailing whitespace. Its final provenance paragraph was reread after the review link was added. The final reviewed source SHA256 is `ce8497985dc4dd17aa41e02dfc373823d552bb0e2a0b50b0152e6d6a4b3e91af`. The durable certificate SHA256 is `e63122411dd27c284789d28435a5a45abc334894eb7956474a75a9ef01dab776`.
