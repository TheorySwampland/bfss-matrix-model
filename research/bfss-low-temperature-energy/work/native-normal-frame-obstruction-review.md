# Native normal frame obstruction review

The complete [native normal frame obstruction](native-normal-frame-obstruction.md), equations (1)–(15), passes this independent mathematical review. The complete [entry](../ENTRY.md), [adaptive partial screen](radial-screen-control.md), [compact screen source](compact-screen-source.md), and [normal screen frame](normal-screen-frame.md) were read. The obstruction applies to arbitrary complex Hilbert–Schmidt coordinate isometries with the fixed unrotated carrier and its own Gram normalization. It establishes neither a counterexample for an actual BFSS Sylvester normal frame nor a counterexample for a flavor-averaged Gram matrix or channel.

The review identified an omitted antiholomorphic dual term in the initial row-generator formula. The source now includes that term and consistently matches the bosonic and fermionic extremal-vector conventions. No further correction to the final source is required.

## Representation

Write the complex coordinates and their conjugates as formally independent variables when differentiating. The real Euclidean Laplacian is

\[
\Delta=4\sum_{i,f}\partial_{y_{if}}\partial_{\bar y_{if}}.
\]

The polynomial in source equation (2) uses holomorphic coordinates only in the positive block and antiholomorphic coordinates only in the disjoint negative block. Every summand of its Laplacian therefore vanishes. Its two degrees are both \(dk\), so the common coordinate phase has zero total charge.

For the complexified row generators

\[
G_{ij}=\sum_f\left(y_{if}\partial_{y_{jf}}-\bar y_{jf}\partial_{\bar y_{if}}\right),
\]

the upper-triangular generators \(i<j\) annihilate the polynomial. On the positive minor, a nonzero derivative replaces one of the first \(d\) rows by another row already present. On the conjugate negative minor, a nonzero derivative replaces a row in the last \(d\) rows by another row already present. The diagonal weights are \(k\) on the first \(d\) rows and \(-k\) on the last \(d\) rows. Thus this nonzero vector generates the Cartan irreducible factor with weight \(\mu\) in source equation (3).

For trace-orthonormal Hermitian generators, the highest-weight Casimir formula gives

\[
c_n(\mu)=\sum_i\mu_i^2+\sum_i(n+1-2i)\mu_i
=2dk^2+2dk(n-d).
\]

This is exactly source equation (3), with the normalization \(C_{\rm ad}=2n\) used by the clipped carrier. Since the central weight is zero, passing to the traceless algebra does not change the result. Under geometric pullback the displayed polynomial can instead be the lowest vector. The self-dual representation type is unchanged, but its fermionic partner must use the matching convention, as the final source explicitly requires.

## Coordinate frame

Each active determinant contains \(d^2\) distinct coordinate variables. The condition \(d^2\le9q\) permits their placement in one output row, and the two active sets are disjoint. Mapping every remaining input coordinate basis vector to a distinct unused output coordinate basis vector completes the map because the total output dimension exceeds the input dimension. This proves the complex Hilbert–Schmidt isometry in source equation (4).

Its image is a coordinate subspace. Multiplication of an output row by a phase preserves that subspace and induces a unitary transformation of the input coordinates. This remains true if some inactive variables are assigned to the first two output rows: the polynomial does not depend on them. Thus the completion introduces no missing invariance assumption.

## Domain

The preimage \(\Omega_V\) of the open operator-norm ball is convex and open. It contains \(\{\|Y\|_{\rm HS}<a\}\), since \(\|VY\|_{\rm op}\le\|VY\|_{\rm HS}=\|Y\|_{\rm HS}\). It is bounded because

\[
\|Y\|_{\rm HS}^2=\|VY\|_{\rm HS}^2
\le\min(n,9q)a^2
\]

on its closure. The determinant in source equation (5) is positive in the interior and vanishes on the boundary.

For even \(p\ge2\), the interior expression \(wP_k\) is a polynomial with bounded gradient on the closure. It vanishes on the boundary. Its zero extension is Lipschitz: for a segment from an interior point to an exterior point, compare the interior value to the first boundary point. A bounded convex domain containing a ball is a Lipschitz domain, so the zero trace implies \(wP_k\in H_0^1(\Omega_V)\). This also justifies all subsequent weak-gradient statements and their componentwise extension to a fixed fermion vector.

## Kinetic estimate

Output row phases conjugate \(ZZ^*\) by diagonal unitaries. They preserve both the native weight and its domain. Every monomial of the first determinant power has degree \(dk\) in the coordinates assigned to output row one; the conjugate determinant has degree \(dk\) in the coordinates assigned to output row two. This proves the two phase eigenvalue identities in source equation (6).

In the real Hilbert–Schmidt metric, the tangent field for row \(i\) has squared norm equal to that output row's squared Euclidean norm. This norm is at most \(\|Z\|_{\rm op}^2<a^2\). Cauchy–Schwarz therefore gives source equation (7). The two row-coordinate groups are orthogonal, so their lower bounds can be added without an extra factor:

\[
\int|\nabla(wP_k)|^2
\ge\frac{2d^2k^2}{a^2}\int|wP_k|^2.
\]

Multiplication by the actual cross-coordinate coefficient \(1/(4M)\) gives exactly source equation (8). The denominator is positive. This derivation uses coordinate phases and does not identify them with the original color generators after the frame is applied. It is independent of the determinant exponent once the function belongs to the stated Sobolev space.

## Gram normalization

The full Cartan factor in source equation (9) is the finite-dimensional polynomial-valued representation generated by the matching extremal vector. In the fermionic case, its other vectors can have several fermion components; the test vector itself has the fixed fermion factor. Multiplication by \(w\) is injective because the weight is positive on an open set and a polynomial vector vanishing there has every component identically zero. Thus \(G>0\).

The two inequalities in source equation (10) are equivalent by congruence with \(G^{1/2}\). More explicitly, for the coefficient vector \(v\) of the displayed test polynomial, the normalized vector

\[
u=\frac{G^{1/2}v}{\sqrt{\langle v,Gv\rangle}}
\]

has kinetic Rayleigh quotient

\[
\langle u,G^{-1/2}KG^{-1/2}u\rangle
=\frac{\langle v,Kv\rangle}{\langle v,Gv\rangle}.
\]

Consequently Gram normalization cannot remove the lower bound. No commutation of \(G\) with the color action or the kinetic matrix is required. For the bosonic factor, dividing source equation (8) by its proposed comparison scale and sending \(k\to\infty\) gives \(nd/(4M)\), as stated.

## Clipping sequence

For the integer sequence in source equation (11), \(n/q=u^2\ge9\), \(d^2=q\), \(2d\le n\), and \(d\le4q\). Clipping each nonzero entry of \(\lambda\) at width \(8q\) gives precisely the two weights in source equation (13).

The fermionic filling uses distinct physical modes: all \(8q\) flavors on each selected positive or negative color row. It is therefore Pauli compatible. The positive filling and the negative filling are their exterior highest vectors in the chosen common convention. Their Cartan weight is \(\nu\), and their tensor with the bosonic highest vector has weight \(\mu+\nu=\lambda\). Using matching lowest vectors yields the same Cartan factor under geometric pullback. Both orientations have equal total boson occupation and equal total fermion occupation, so the relative charge is zero. The fixed fermion factor contributes no coordinate derivative to the test state.

Since \(8u^8\le u^{11}\) for \(u\ge3\), one has \(L\le2k\). Also \(n\le k\), so \(L+n-d\le3k\). Hence

\[
C_\lambda\le12dk^2=12u^{26}=12nq^2<32nq^2,
\]

which verifies source equation (14). The exact cutoff choice \(R=32nq^2\) also satisfies the radial screen's ceiling condition \(q=\lceil\sqrt{R/(32n)}\rceil\).

Finally \(M=n+q\le2n\) gives \(T_{\rm native}\ge u^{20}/(4a^2)\). Since \(q\le n\) and \(C_\lambda\le12nq^2\), both proposed comparison scales satisfy

\[
\frac{nq+C_\lambda/n}{a^2}
\le\frac{nq+C_\lambda/q}{a^2}
\le\frac{13nq}{a^2}
=\frac{13u^{18}}{a^2}.
\]

This verifies the strengthened final version of source equation (15). The kinetic-to-comparison ratio is at least \(u^2/52\) for either scale, so even the weaker allowance \(C_\lambda/q\) fails under the stated hypotheses. Also \(q/n\to0\). The common factor \(a^{-2}\) cancels even for a rank-dependent radius.

## Scope

The construction refutes uniform kinetic estimates of both sizes \(a^{-2}(nq+C_\lambda/n)\) and \(a^{-2}(nq+C_\lambda/q)\) when the only frame hypothesis is complex Hilbert–Schmidt isometry, with the stated native weight and fixed unrotated carrier. It leaves the compact reference-space theorem intact. Joint covariance of a frame family does not make its fixed value a full color intertwiner at a generic base point, so covariance alone supplies no missing integration-by-parts identity.

The proof does not show that the coordinate image is a BFSS Sylvester kernel. It gives no Gibbs probability for the selected labels and no thermal lower bound. Thus it changes none of the prescribed BFSS limit claims.

The restriction to the unrotated carrier is essential. A general common \(U(8q)\) flavor rotation mixes active columns with inactive ones. The resulting polynomial need not have the two output-row phase eigenvalues used in source equation (6). A lower bound for the fixed unrotated map therefore does not establish the corresponding obstruction for an averaged Gram matrix or channel. Whether flavor averaging or the actual Sylvester structure provides the desired native-weight estimate remains open.
