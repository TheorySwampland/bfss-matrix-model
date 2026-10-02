# Native mixed screen review

The complete [Native mixed screen](native-mixed-screen.md), equations (1)–(24) and its unnumbered argument, passes this independent review. The short proof establishes its sufficient derivative and kinetic bounds. The separate exact-norm argument proves the stated refinement. The actual scalar-corner specialization and its constants also pass.

The complete [entry](../ENTRY.md) was read. The carrier assumptions and physical normalization were checked against [Adaptive partial screen](radial-screen-control.md), [Normal screen frame](normal-screen-frame.md), and [Native screen energy](native-screen-energy.md). The conclusion concerns a fixed scalar-corner normal fiber. It does not establish a positive-measure corner construction, a moving-frame derivative estimate, or any prescribed thermal limit.

## Equation audit

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(4) | Signed-weight Casimir, mixed trace-free coefficient realization, and both differential contraction kernels. | Pass |
| (5)–(7) | Real-gradient convention, short derivative bound, radius scaling, and physical kinetic coefficient. | Pass |
| (8) | Wick contractions and both Specht hook factors, including arbitrary coefficient tensors. | Pass |
| (9)–(11) | Gram-map density, Haar block measure, Schur orthogonality, and scalar norm ratio. | Pass |
| (12)–(13) | Weyl cross factor, monotonicity, and removal of a corner box. | Pass |
| (14)–(15) | Preservation of mixed traces, matching derivative branches, orthogonality, and total derivative weight. | Pass |
| (16)–(18) | Normal-ordered Casimir identity, content-weighted sum, and exact-norm derivative refinement. | Pass |
| (19)–(21) | Determinant Laplacian, harmonic cancellation, radial identity, and absorption at \(p>r\). | Pass |
| (22)–(23) | Actual cross-normal kernel, row factorization, isometry, operator norm, and determinant. | Pass |
| (24) | Clipped-carrier inclusion, fermionic coupling, constants, and hard-charge implication. | Pass |

## Short derivative proof

The primary argument uses one explicit coefficient in the irreducible joint carrier. Its positive and negative flavor supports are disjoint. If
\[
P_*=A(Y_+)\overline{B(Y_-)},
\qquad Q_*=A(Y_+)B(Y_-),
\]
then both their squared moduli and their real-gradient squared norms agree pointwise. Differentiation in a positive variable acts only on \(A\), and differentiation in a negative variable acts only on the corresponding \(B\) factor; taking its complex conjugate preserves the squared derivative norm. This verifies the required identity for this coefficient. It does not require a holomorphic replacement of an arbitrary vector.

At unit radius, write \(C=I-Y^*Y\) and \(f=\det(C)^p\). Direct differentiation gives
\[
\sum_a\partial_{\bar y_{ia}}(fC_{ab})
=-(p+r)f\,y_{ib}.
\]
The determinant derivative contributes \(-pfy_{ib}\). Differentiating \(C_{ab}\) and summing its column index contributes \(-rfy_{ib}\). Integrating against \(\overline Q\,\partial_{y_{ib}}Q\) yields
\[
\frac{\int f\sum_{i,b}|\partial_{y_{ib}}Q|^2}
     {\int f|Q|^2}
=(p+r)L+
\frac{\sum_{i,j}\int f|E_{ij}Q|^2}
     {\int f|Q|^2}.
\]
The subtracted \(Y^*Y\) term on the integrated left side is exactly the sum of squared color generators, with no rank factor.

On holomorphic polynomials, color invariance of this full matrix-ball measure gives \(E_{ij}^*=E_{ji}\). The last term is consequently the color Casimir. The product representation containing \(Q_*\) has
\[
C_{\mathrm{total}}\le
2\bigl(c_n(\alpha)+c_n(\beta)\bigr)I.
\]
This is first the elementary squared-generator estimate in a unitary tensor-product realization. It bounds the Casimir eigenvalues on every irreducible constituent. Those eigenvalues give the same upper bound for every invariant positive inner product on the representation. Thus changing from the tensor-product inner product to the matrix-ball inner product is legitimate.

Both quadratic forms on the mixed carrier are invariant under the full \(U(n)\times U(r)\). Its coefficient map has irreducible domain for that product group and has a nonzero displayed coefficient. Its image is therefore the full irreducible joint type. Schur's lemma extends the estimate from \(P_*\) to every vector. Applying the scalar bound to every fermion component establishes the same result after a finite fermion tensor factor or restriction to the selected Cartan subspace. Polarization gives the operator inequality used for external correlations.

The conversion between complex and real derivatives is
\[
\frac12|\nabla P|^2
=\sum_{i,f}\left(
|\partial_{y_{if}}P|^2+
|\partial_{\bar y_{if}}P|^2\right).
\]
For \(Q_*\), only the first sum remains. This verifies the factor in source equation (6), including its \(a^{-2}\) scaling.

## Exact norm refinement

The coefficient definition explicitly uses mixed trace-free tensors at both ends. Padding these tensors by zeros from dimensions \(n\) and \(r\) into dimension \(t=n+r+p\) preserves every positive-negative contraction and their Hilbert norms. Both padded spaces therefore lie in the same mixed trace-free \(U(t)\) constituent. The polynomial evaluated on the top block of a Haar unitary is an ordinary matrix coefficient in that constituent.

For the block density, the map \(B\mapsto B^*B\), with \(B\in M_{m,r}(\mathbb C)\), has a locally finite density on the positive cone. Under \(B\mapsto BC\), its domain measure scales by \(|\det C|^{2m}\), while the Hermitian Gram-coordinate measure scales by \(|\det C|^{2r}\). Congruence transitivity therefore forces the density to be a constant times \(\det(H)^{m-r}\). Coarea on the Stiefel level has a constant invariant factor. With \(m=t-n\), this proves the determinant exponent \(p=t-n-r\) used in the source.

For the Gaussian norm, harmonicity removes contractions internal to one polynomial. The remaining positive and negative Wick permutations are independent. In a fixed unit Specht multiplicity vector, symmetric-group orthogonality sums their squared coefficients to \(A!/\dim[\alpha]\) and \(B!/\dim[\beta]\). These are exactly \(h_\alpha\) and \(h_\beta\). Applying the argument by polarization gives
\[
\|P\|_{\mathrm F}^2=h_\alpha h_\beta\,\mathcal T(P).
\]
Haar Schur orthogonality gives \(\|P\|_{\nu_p}^2=\mathcal T(P)/\dim_t(\alpha,\beta)\). Their quotient proves equation (11) on arbitrary coefficient tensors and on every fixed right-multiplicity subspace.

The Weyl comparison was also derived independently. A root joining positive row \(i\) to negative row \(j\) contributes
\[
\frac{u+\alpha_i+\beta_j}{u},
\qquad u=t+1-i-j,
\]
whereas the two separate positive-partition formulas contribute \((u+\alpha_i)(u+\beta_j)/u^2\). Their quotient is the source's cross factor. Its logarithmic derivative with respect to \(\alpha_i\) is
\[
\frac1{u+\alpha_i+\beta_j}-\frac1{u+\alpha_i}\le0.
\]
Zero rows may be retained in the product, so this argument includes the disappearance of a row when its last box is removed. The hook-content quotient then gives equation (13), with a positive \(t+\text{content}\).

## Derivative refinement

A derivative removes a positive tensor index at each end. Contractions among the remaining indices still vanish. Restriction from \(S_A\) to \(S_{A-1}\) gives one summand for each removable corner. The common permutation intertwiner at the two ends matches their remaining shapes; there are no unmatched row-column branch pairs. This proves the inclusion in equation (14) for the directly defined coefficient carrier. No classification of arbitrary scalar-harmonic polynomials is used.

Fischer orthogonality gives \(\sum_{\alpha'}W_{\alpha'}=A\). An independent normal-ordering calculation gives
\[
C_h=nN_h+Q_2,
\qquad
\sum_j y_jC_h\partial_j
=(N_h-2)C_h+nN_h.
\]
Here \(Q_2\) has two creation and two differentiation factors, and \(j\) runs over all matrix entries. Taking the source inner product therefore gives
\[
\sum_{\alpha'}c_n(\alpha')W_{\alpha'}
=(A-2)c_n(\alpha)+nA.
\]
Since removing a box of content \(c\) changes the Casimir by \(n+2c\), the weighted content sum is
\[
\sum_{\alpha'}c\,W_{\alpha'}=c_n(\alpha)-nA.
\]
The negative derivative calculation is identical. Combining these two weighted sums with the exact ball norms and their removal ratios proves
\[
D_{p,a}(P)\le
\frac{c_n(\mu)+(p+r)L}{a^2}.
\]
All derivative branches remain within the required length range.

As an independent algebraic check, exact rational arithmetic verified 520 Weyl/hook factorizations for \(\alpha,\beta\) in \(\{\varnothing,(1),(2),(1,1),(3),(2,1),(2,2),(3,1)\}\), at each admissible integer \(2\le t\le10\), together with every positive-box ratio. These finite checks supplement the general proof.

The mixed example \(\alpha=\beta=(1)\) gives \(k=1/(t^2-1)\), which agrees with the Haar norm of \(y_{11}\bar y_{22}\). Its exact weighted derivative value is \(2t-2/t\). The genuinely branched case \(\alpha=(2,1)\), \(\beta=(1)\) has \(k=1/[t^2(t^2-4)]\); the two positive removal weights are both \(3/2\), and the exact derivative value is \(4t-6t/(t^2-1)\). Both lie below the claimed refined bounds.

## Kinetic closure

An independent derivation uses \(K=Y(I-Y^*Y)^{-1}Y^*\), with expectation in the density \(f|P|^2\). Radial homogeneity and the determinant Laplacian give
\[
p\,\mathbb E\operatorname{Tr}K=nr+L,
\]
\[
D_{p,1}(P)
=p^2\mathbb E\operatorname{Tr}K^2
+p(p-n-r)\mathbb E\operatorname{Tr}K
-pnr-p\,\mathbb E(\operatorname{Tr}K)^2.
\]
Using \((\operatorname{Tr}K)^2\le r\operatorname{Tr}K^2\) gives
\[
p(p-r)\mathbb E\operatorname{Tr}K^2
\le D_{p,1}(P)+nr(n+r)+(n+r-p)L.
\]
Harmonic integration by parts gives
\[
\mathcal E=p^2\mathbb E\left(
\operatorname{Tr}K^2+\operatorname{Tr}K\right).
\]
Combining these identities and inserting the primary derivative bound reproduces source equation (7) exactly. Inserting the refined derivative bound replaces its \(2c_n(\mu)\) by \(c_n(\mu)\).

The source's \(R,S,J\) calculation is equivalent: \(S=r+\operatorname{Tr}K\) and \(J=\operatorname{Tr}K^2+\operatorname{Tr}K\). Its absorption coefficient is \(r/p\), so the hypothesis \(p>r\) is sufficient.

The integer hypothesis ensures \(p\ge2\). The weight has a bounded interior gradient, vanishes at the Lipschitz boundary, and has zero Sobolev trace. Adjugate formulas turn every weighted inverse-square expression into a bounded polynomial numerator times \(\det(I-Y^*Y)^{p-2}\). The density and its first derivative vanish at the boundary. Interior approximation therefore justifies the integrations and the \(H_0^1\) zero extension, including \(r=1,p=2\).

## Physical specialization

At \(A_I=0\), the normal constraint is
\[
\sum_I Z_IB_I=Z\mathcal B^*=0.
\]
If the columns of \(v_B\) span \(\ker\mathcal B\), then \(Z=Yv_B^*\) satisfies exactly this equation. The assumed cross gap makes \(\mathcal B\) surjective. The frame has the full normal dimension \(8nq\) over \(\mathbb C\). Since \(v_B^*v_B=I\), one has \(ZZ^*=YY^*\), proving both the operator-norm statement and the determinant identity.

The normal-screen construction also factorizes at this corner: every \(L_I\) is a common right multiplication on each color row, and its projection path and transport preserve that row factorization. Thus the source uses an actual permitted normal frame.

The selected positive and negative bosonic flavor supports are disjoint and each has at most \(4q\) rows. Their fixed flavor vector is mixed trace-free, so the original color Cartan carrier is a fixed-right-multiplicity subspace of the coefficient space with \(r=8q\). The unchanged fermion factor can be coupled afterward. The established inequalities \(c_n(\mu)\le C_\lambda\) and \(L\le2C_\lambda/n\) apply to this carrier.

With \(p=18q\), \(M=n+q\), and \(9q\le n\), the constants satisfy
\[
\frac p{p-r}=\frac95,\qquad
nr(n+p)\le24n^2q,
\]
\[
(n+p+r)L+2c_n(\mu)
\le\frac{88}{9}C_\lambda.
\]
Equation (7) therefore gives the intermediate bound
\[
T_{\mathrm{cross}}\le
\frac1{a^2}\left(
\frac{54}{5}nq+\frac{22}{5}\frac{C_\lambda}{n}\right).
\]
The primary derivative coefficient is at most \(70/9<8\). These calculations verify equation (24). The refined coefficient is at most \(61/9<7\), and its kinetic charge coefficient is at most \(79/20<4\), verifying the two stated improvements.

Finally, \(C_\lambda\le32nq^2\) and \(q\le n/9\) imply the asserted weaker \(Cn^2q\,a^{-2}\mathsf G\) estimate from the proven Casimir-linear one. The scalar Gram normalization is exact, common phase invariance preserves relative charge, and the form bounds survive flavor averaging and external correlations.

The restrictions in the final scope paragraph are necessary and correctly stated. The argument supplies no control on a neighborhood of the scalar corner or on derivatives of the frame, Gram, or tube density. It therefore does not supply the physical recovery state needed for the full BFSS problem.

