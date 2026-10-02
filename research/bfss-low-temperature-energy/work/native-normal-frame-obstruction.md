# Native normal frame obstruction

A determinant cutoff imposed directly in a physical matrix operator-norm ball does not preserve the desired Casimir-linear kinetic bound under an arbitrary Hilbert–Schmidt isometry of the reference carrier. This failure remains after exact Gram normalization and occurs for neutral carrier labels inside the established charge cutoff, with \(q/n\to0\).

The complete [entry](../ENTRY.md) was read. The carrier and clipping conventions are those of [Adaptive partial screen](radial-screen-control.md), and the comparison scale is the exact [compact screen source](compact-screen-source.md). The counterexample is a coordinate isometry, not the actual [Sylvester normal frame](normal-screen-frame.md). It does not disprove the proposed BFSS recovery construction using that additional structure.

Equations (1)–(15) and the representation, Gram, and scope distinctions passed the [independent review](native-normal-frame-obstruction-review.md).

## Coordinate frame

Put \(M=n+q\), assume \(9q\le n\), and split the reference coordinates as

\[
Y=[Y_+,Y_-]\in M_{n,8q}(\mathbb C),
\qquad
Y_\pm\in M_{n,4q}(\mathbb C).
\tag{1}
\]

Choose integers \(d,k\ge1\) such that \(2d\le n\), \(d\le4q\), and \(d^2\le9q\). Let

\[
P_k(Y)=
\det(Y_+[1\!:\!d,1\!:\!d])^k\,
\overline{\det(Y_-[n-d+1\!:\!n,1\!:\!d])^k}.
\tag{2}
\]

The two blocks use disjoint coordinates. Thus \(P_k\) is harmonic and is an extremal vector in the Cartan factor with bosonic color weight

\[
\mu=(k^d,0,\ldots,0,-k^d),
\qquad
c_n(\mu)=2dk(k+n-d).
\tag{3}
\]

It has equal fundamental and antifundamental degrees \(dk\), hence zero relative charge. For the complexified row action \(G_{ij}=\sum_f(y_{if}\partial_{y_{jf}}-\bar y_{jf}\partial_{\bar y_{if}})\), it is the highest vector: a raising action on either determinant differentiates an absent row or produces a repeated row. Using geometric pullback can reverse highest and lowest; the self-dual Cartan factor and the displayed Casimir are unchanged.

Choose a complex Hilbert–Schmidt coordinate isometry

\[
V:M_{n,8q}(\mathbb C)\longrightarrow M_{n,9q}(\mathbb C)
\tag{4}
\]

which maps the \(d^2\) coordinates of the positive determinant into distinct entries of output row one and the \(d^2\) coordinates of the negative determinant into distinct entries of output row two. Extend this injection of coordinate basis vectors to all remaining input coordinates using distinct remaining output coordinates. This is possible because \(8nq\le9nq\). Its image is a coordinate subspace and is preserved by independent phase rotations of the output rows.

## Native cutoff

Write \(Z=VY\), fix \(a>0\), and take the native matrix-ball weight

\[
\Omega_V=\{Y:\|VY\|_{\rm op}<a\},
\qquad
w(Y)=
\det(I_n-ZZ^*/a^2)^{p/2}\mathbf1_{\Omega_V}(Y),
\tag{5}
\]

where \(p\) is an even integer at least two. The domain is a bounded convex open set in the input coordinates and contains the Hilbert–Schmidt ball of radius \(a\). The determinant is strictly positive in its interior. The zero extension of \(wP_k\) belongs to \(H_0^1(\Omega_V)\): inside the bounded domain it is a polynomial with bounded gradient, vanishes at the boundary, and extends continuously by zero. The same argument applies componentwise after tensoring with any fixed fermion vector.

Let \(\mathscr L_i\) be the real vector field for the phase rotation of output row \(i\), restricted to the coordinate image of \(V\). The determinant weight and the domain are invariant under these row phases. Consequently

\[
\mathscr L_1(wP_k)=idk\,wP_k,
\qquad
\mathscr L_2(wP_k)=-idk\,wP_k.
\tag{6}
\]

These are coordinate phase generators; they are not asserted to be physical color generators on the charged state.

Every output row has Euclidean norm at most \(\|Z\|_{\rm op}<a\). The pointwise Cauchy inequality in each row gives

\[
|\mathscr L_i f|^2
\le a^2|\nabla_{\mathrm{row}\ i}f|^2.
\tag{7}
\]

The two row-coordinate sets are orthogonal for the real Hilbert–Schmidt metric. Therefore the actual cross kinetic coefficient \(1/(4M)\) gives

\[
\boxed{\quad
\frac1{4M}
\frac{\int|\nabla(wP_k)|^2\,dY}
{\int|wP_k|^2\,dY}
\ge
\frac{d^2k^2}{2Ma^2}.
\quad}
\tag{8}
\]

No estimate on the size of the determinant Gram eigenvalue is used. In fact, the same lower bound holds for any nonzero \(H_0^1\) weight supported in \(\Omega_V\) and invariant under these two row phases.

## Gram normalization

Let \(E\) be the complete finite-dimensional Cartan factor containing the polynomial and, if applicable, its fixed fermion highest vector. Use any original invariant inner product on this factor. Multiplication by \(w\) defines an injective map \(A:E\to L^2(\Omega_V)\otimes\mathcal F\), since a nonzero polynomial cannot vanish on an open set. Let

\[
G=A^*A>0,
\qquad
\langle v,Kv\rangle
=\frac1{4M}\int|\nabla(Av)|^2\,dY.
\tag{9}
\]

The exact normalized embedding is \(AG^{-1/2}\). A scalar energy bound on every normalized vector in this embedding is equivalent to an operator-relative bound:

\[
G^{-1/2}KG^{-1/2}\le B I
\quad\Longleftrightarrow\quad
K\le BG.
\tag{10}
\]

Testing the latter on the original polynomial vector gives precisely the Rayleigh quotient in (8). Thus Gram inversion cannot remove this lower bound, regardless of whether \(G\) has small eigenvalues or mixes weight vectors. It is unnecessary for the original polynomial to remain an eigenvector of \(G\).

For the bosonic factor alone, as \(k\to\infty\), the ratio between (8) and the proposed scale \(a^{-2}(nq+c_n(\mu)/n)\) tends to \(nd/(4M)\). Allowing \(d\to\infty\) rules out an absolute uniform comparison constant. The next paragraph retains this failure within the actual clipped carrier.

## Clipped neutral carrier

For an integer \(u\ge3\), choose

\[
n=u^{10},\qquad q=u^8,\qquad
d=u^4,\qquad k=u^{11},\qquad
L=k+8q.
\tag{11}
\]

Then \(9q\le n\), \(d^2=q\), and all coordinate conditions above hold. The carrier label

\[
\lambda=(L^d,0,\ldots,0,-L^d)
\tag{12}
\]

has the exact clipped decomposition

\[
\mu=(k^d,0,\ldots,0,-k^d),
\qquad
\nu=((8q)^d,0,\ldots,0,-(8q)^d).
\tag{13}
\]

Choose the common creation-coordinate orientation in which the displayed polynomial is the highest vector. The positive fermion highest vector then fills all \(8q\) available fundamental flavors on each of the first \(d\) color rows, and the negative one fills all \(8q\) antifundamental flavors on each of the last \(d\) rows. Their tensor product has weight \(\nu\). Equivalently, under geometric pullback use the matching lowest fermion vector with the displayed lowest polynomial. Multiplying these matching extremal vectors gives the extremal vector of the actual Cartan carrier \(V_\lambda\). Both bosonic and fermionic fundamental and antifundamental degrees balance, so the total relative charge is zero. The fermion factor is unchanged by the scalar cutoff and is independent of the coordinate phases used in (6).

For \(u\ge3\), one has \(L\le2k\) and \(L+n-d\le3k\). Hence

\[
C_\lambda=2dL(L+n-d)
\le12dk^2
=12nq^2
<32nq^2.
\tag{14}
\]

Thus this label is allowed by the exact charge cutoff \(R=32nq^2\) used in the clipped-carrier construction. Moreover \(q/n=u^{-2}\to0\).

Since \(M\le2n\), the lower bound (8) and the comparison scale satisfy

\[
\begin{aligned}
T_{\rm native}
&\ge\frac{d^2k^2}{4na^2}
=\frac{u^{20}}{4a^2},\\
\frac1{a^2}\left(nq+\frac{C_\lambda}{n}\right)
&\le\frac1{a^2}\left(nq+\frac{C_\lambda}{q}\right)
\le\frac{13nq}{a^2}
=\frac{13u^{18}}{a^2}.
\end{aligned}
\tag{15}
\]

The ratio of the kinetic lower bound to either comparison scale is at least \(u^2/52\), which diverges. Thus the counterexample also defeats the weaker charge allowance \(C_\lambda/q\), including a factor \(n/q\) loss on the original Casimir term. The radius \(a\) may depend on \(u\); it cancels from these ratios. The example therefore excludes either uniform operator-relative kinetic estimate for arbitrary Hilbert–Schmidt frames even under the actual charge restriction and a vanishing spectator fraction.

## Scope

At a fixed generic corner, covariance of a moving frame does not make that frame an intertwiner for the full color group acting at the fixed point. In particular, it does not justify applying the original color-Casimir integration-by-parts identity to the native determinant weight. The explicit construction above shows why Hilbert–Schmidt isometry and exact Gram normalization alone cannot supply the missing bound.

No assertion is made that the coordinate image in (4) can occur as \(\ker L_{A,B}^*\) for the BFSS Sylvester operators. A successful native-normal construction may still use special algebraic or operator-space properties of that actual subspace and its frame. Nor does this example assign any weight to the displayed labels in the full Gibbs state. It is a limitation of a proposed uniform carrier inequality, not a thermal lower bound, a failure of the original compact reference source, or a disproof of the prescribed BFSS limits.

The counterexample concerns the fixed unrotated Schur carrier and its own Gram normalization. It does not rule out a flavor-averaged Gram matrix or channel. A general \(U(8q)\) flavor rotation spreads the active determinant columns, and the two-row phase eigenvector identity (6) need not survive. Whether such averaging restores a useful operator-relative energy estimate for the native weight remains open.
