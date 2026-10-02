# Flavor native charge cost review

The complete [flavor native charge cost](flavor-native-charge-cost.md), equations (1)–(13), passes this independent mathematical audit. The complete [entry](../ENTRY.md), [adaptive partial screen](radial-screen-control.md), [compact screen source](compact-screen-source.md), and [native normal frame obstruction](native-normal-frame-obstruction.md) were read. The harmonic-polynomial, fermionic matching, domain, and kinetic conventions also agree with the [independent native-frame review](native-normal-frame-obstruction-review.md).

Packing complete input color-row spaces into physical output columns preserves the phase lower bound under every flavor rotation. The resulting test survives normalization by the averaged Gram matrix. For unrestricted labels it excludes a uniform comparison at the reference charge scale. Inside the stated charge cutoff, the surviving lower bound does not refute either complete candidate upper bound.

## Coordinate frame

The first and last \(d\) input rows are disjoint by \(2d\le n\). Each contains \(dr\) coordinate variables, and each selected output column has \(n\) slots. Thus \(dr\le n\) is precisely the capacity condition for the specified assignments. After these assignments, the difference between the remaining output and input dimensions is still \(n(s-r)=nq\ge0\). The coordinate injection therefore extends to a complex Hilbert–Schmidt isometry on the entire input space.

The image is a coordinate subspace, so independent output column phases preserve it. A phase in column one multiplies every coordinate in the first \(d\) input rows by the same phase. A phase in column two does the same for the last \(d\) input rows. Extra coordinates placed in unused slots of these columns cause no difficulty because the test polynomial, including all its flavor rotations, does not depend on input rows outside these two blocks.

The weight in source equation (3) is invariant under these phases: right multiplication of \(Z=VY\) by a diagonal unitary leaves \(ZZ^*\) unchanged. Its domain and Sobolev properties follow from the bounded convex matrix-ball preimage and the polynomial zero-boundary extension already checked in the native-frame review. In particular, even \(p\ge2\) suffices, independently of \(k\).

## Flavor rotation

For \(g\in U(r)\), every entry of \(Yg\) in a selected input row is a linear combination of entries of that same row. Therefore the holomorphic factor of \(P_k(Yg)\) uses only the first \(d\) input rows and has degree \(dk\) there. The antiholomorphic factor uses only the last \(d\) rows and has degree \(dk\) there. This statement remains valid when \(g\) mixes the original positive and negative flavor sets.

It follows that the two output-column phases have charges \(dk\) and \(-dk\) on every \(w(Y)P_k(Yg)\), proving source equation (4). This is the reason complete row-space packing succeeds where packing only the original determinant entries need not survive flavor averaging.

For the real Hilbert–Schmidt gradient, the column phase field has squared length \(\|(VY)e_i\|^2\le a^2\). The two selected column-coordinate groups are orthogonal. Applying Cauchy–Schwarz separately and adding gives

\[
\int\left|\nabla\bigl(wP_k(\cdot g)\bigr)\right|^2
\ge\frac{2d^2k^2}{a^2}\int\left|wP_k(\cdot g)\right|^2.
\]

The physical coefficient \(1/(4M)\) produces source equation (5), with

\[
\beta=\frac{d^2k^2}{2Ma^2}.
\]

Tensoring with the same coordinate-independent fermion vector changes neither phase derivative nor Rayleigh quotient. No identification with the physical color generators is needed.

## Averaged Gram

All maps \(A_g\) have the same abstract finite-dimensional carrier as their domain. A right flavor rotation can move its chosen multiplicity embedding, but it commutes with the color representation and still defines a linear map from that same domain. Each \(A_g\) is injective because the weight is positive on an open set and a nonzero polynomial vector cannot vanish there. Consequently the averaged Gram matrix in source equation (6) is strictly positive.

The dependence on \(g\) is continuous on a compact group, with a fixed finite polynomial degree and bounded support. The norm and kinetic integrals are finite, so averaging the individual inequality for the displayed coefficient vector \(v_k\) gives source equation (7).

Writing

\[
u_k=\frac{\overline G^{1/2}v_k}
{\sqrt{\langle v_k,\overline Gv_k\rangle}},
\]

the common normalized Kraus family satisfies

\[
\int(A_g\overline G^{-1/2})^*(A_g\overline G^{-1/2})\,dg=I_E.
\]

For the normalized input \(u_k\), its output density matrix is

\[
\rho_{\rm out}
=\frac{\int|A_gv_k\rangle\langle A_gv_k|\,dg}
{\langle v_k,\overline Gv_k\rangle}.
\]

The kinetic expectation of this generally mixed output is exactly the quotient in source equation (7), hence is at least \(\beta\). This proof uses the common averaged Gram inverse; no assertion about separately normalized branches is required.

The conclusion is a test-vector lower bound for the normalized compression. It is not an operator lower bound \(\overline K\ge\beta\overline G\) on every vector of the carrier. The source states this distinction correctly.

## Unrestricted label

The positive and negative bosonic partitions both have height \(d\le4q\), and the clipped fermionic partitions both have width \(8q\). Matching extremal vectors realize their Cartan sum with the label in source equation (8). All occupations balance between fundamental and antifundamental orientations. This explicit physical flavor realization remains available for the displayed labels even when \(k\) exceeds the sufficient global charge cutoff.

At fixed \(n,q,d\), \(C_\lambda=2dk^2+O(k)\), since \(L=k+8q\). Dividing the kinetic lower bound by each proposed charge scale gives exactly source equation (9).

The dimension restrictions permit the claimed divergence. For example, take \(n=8u^5\), \(q=u^4\), and \(d=u\) from source equation (10), but leave \(k\) free. Then \(dr=n\), \(d\le4q\), and

\[
\frac{nd}{4M}=\frac{2u^2}{8u+1}\longrightarrow\infty,
\qquad
\frac{qd}{4M}=\frac{u}{4(8u+1)}\longrightarrow\frac1{32}.
\]

For each fixed \(u\), first send \(k\to\infty\), or choose a sufficiently large finite \(k\) to approach these limits. This supplies an admissible dimension sequence refuting a uniform unrestricted bound of size \(a^{-2}(nq+C_\lambda/n)\). It forces an \(n/q\) loss in the charge coefficient at these dimensions. It does not refute a bound of size \(a^{-2}(nq+C_\lambda/q)\), and it does not prove that such an upper bound holds.

## Clipped sequence

For source equation (10), \(u\ge8\) gives \(9q\le n\), \(d\le4q\), \(2d\le n\), and \(dr=n\). Also \(8q\le k\) and \(n\le k\), so \(L\le2k\) and \(L+n-d\le3k\). The exact Casimir consequently obeys

\[
2u^{13}=2dk^2\le C_\lambda\le12dk^2=12u^{13}
<256u^{13}=32nq^2.
\]

The upper inequalities are source equation (11); the lower inequality also confirms that \(C_\lambda/q\) is comparable to \(u^9\). The cutoff choice \(R=32nq^2\) satisfies the original ceiling condition exactly. The fermion construction uses the existing \(8q\) flavors on each selected color row and introduces no additional modes.

Since \(M\le9u^5\), the averaged normalized output for \(u_k\) obeys

\[
T_{\rm native}\ge\beta\ge\frac{u^9}{18a^2}
\ge\frac{C_\lambda}{216qa^2}.
\]

This verifies source equation (12). The displayed lower bound has the same scale as \(nq/a^2=8u^9/a^2\). These statements are lower bounds; no matching upper bound for the actual output energy is established. Also \(q/n=1/(8u)\to0\).

For every label satisfying \(C_\lambda\le32nq^2\) with \(q\le n\),

\[
nq\le nq+C_\lambda/n\le nq+C_\lambda/q\le33nq.
\]

Thus source equation (13) is exact, and the two full candidate targets are uniformly comparable on the clipped label set. The clipped sequence cannot establish necessity of the \(n/q\) loss in the complete additive bound. The unrestricted obstruction and the clipped surviving lower bound must remain separate conclusions.

## Scope

The result retains the full \(U(8q)\) Haar average and normalization by the averaged Gram matrix. It concerns arbitrary coordinate isometries, and no step realizes the chosen image as an actual BFSS Sylvester normal space. It assigns no Gibbs probability to these labels, supplies no upper bound for the sought averaged estimate, and proves no thermal limit. The final source preserves these limitations.
