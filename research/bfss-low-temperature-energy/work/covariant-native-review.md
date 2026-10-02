# Covariant native review

This is an independent full-source review of [Covariant native obstruction](covariant-native-obstruction.md), including all 18 numbered equations, the principal-orbit construction, the unnumbered orbital Casimir estimate, and the final quantifiers. The verdict is **pass**. The complete [entry](../ENTRY.md), source, [fixed native obstruction](native-normal-frame-obstruction.md), and [native screen energy](native-screen-energy.md) were read. The proof establishes the stated coupled covariance-only obstruction under its explicit limitations.

## Equation coverage

| Source equation | Independent check | Verdict |
| --- | --- | --- |
| (1)–(3) | Coordinate capacity, neutral irreducible carrier, native physical-coordinate seed, positive Gram, and Sobolev domain | Pass |
| (4)–(6) | Real-volume scaling, common polynomial degree, radius-independent unit input, and the exact bad normalized state | Pass |
| (7) | Casimir, hard charge range, and comparison scale | Pass |
| (8)–(9) | Principal orbit, open product tube, invariant volume density, and scalar normalization | Pass |
| (10)–(11) | Smooth frame covariance, constant slice seed, carrier convention, center descent, and exact Gram covariance | Pass |
| (12)–(14) | Smooth normalized singlet, one contragredient corner copy, Schur normalization, and finite input kinetic independent of radius | Pass |
| (15)–(16) | Exact cancellation of the carrier rotations and preservation of the vertical quotient after integration | Pass |
| (17)–(18) | Order of choices, strict inequality, uniform-in-radius scope, and the smaller charge allowance | Pass |

## Seed and scale

The choices \(n=u^{10}\), \(q=u^8\), \(d=u^4\), and \(k=u^{11}\), with \(u\ge3\), satisfy \(9q\le n\), \(2d\le n\), \(d\le4q\), and \(d^2=q\le9q\). Thus the two determinant blocks and their placement into two distinct output rows are available. The finite-dimensional carrier contains the displayed polynomial tensored with the matching fermionic extremal vector.

The bosonic positive and negative degrees are each \(dk\), so the total polynomial degree is \(L_{\rm pol}=2dk\). This is distinct from the highest-weight width \(h=k+8q\). Color rotations preserve this total degree on the entire irreducible carrier, including all its fermion-valued components.

The coordinate map \(V_0\) preserves real Euclidean measure on its image. Its complex dimension is \(D=8nq\), hence its real dimension is \(2D\). Under \(Z=aZ'\), the measure contributes \(a^{2D}\), the polynomial Gram integrand contributes \(a^{2L_{\rm pol}}\), and the determinant weight becomes exactly the unit-radius weight. This proves the matrix identity
\[
\mathsf G_{0,a}=a^{2D+2L_{\rm pol}}\mathsf G_{0,1}.
\]
Strict positivity follows from polynomial injectivity on an open set. The weight exponent \(p=18q\) is an even integer, so the boundary and finite-gradient arguments of the fixed native source apply.

Let \(N_v=\|\mathsf G_{0,1}^{1/2}v\|>0\). Direct substitution gives
\[
\mathcal J_{0,a}x_0
=a^{-D-L_{\rm pol}}\frac{\mathcal A_{0,a}v}{N_v}
=\frac{\mathcal A_{0,a}v}{\|\mathcal A_{0,a}v\|}.
\]
Thus no eigenvector condition on \(v\) or commutation condition on the Gram is needed. In particular, \(x_0\) is one fixed unit vector for every \(a>0\).

The two independent row-phase eigenvalues of the native polynomial are \(dk\) and \(-dk\). The row-vector fields have pointwise length at most \(a\) on the native ball, and their coordinate sets are orthogonal. Their combined real gradient estimate, with coefficient \(1/(4M)\), therefore gives \(d^2k^2/(2Ma^2)\). Since \(M\le2n\), this is at least \(u^{20}/(4a^2)\).

The source's Casimir bound follows from \(h\le2k\) and \(h+n-d\le3k\):
\[
C_\lambda=2dh(h+n-d)\le12dk^2=12nq^2<32nq^2.
\]
It also gives \(B_u=nq+C_\lambda/q\le13nq=13u^{18}\). The charge restriction is therefore satisfied throughout the example.

## Principal tube

A diagonal Hermitian matrix with distinct eigenvalues has only diagonal unitary matrices in its commutant. Requiring a second Hermitian matrix with every off-diagonal entry nonzero forces all those diagonal phases to agree. The simultaneous stabilizer is precisely the center, so its orbit is a free \(PU(n)\) orbit. Tracelessness is compatible with both choices, and a positive scalar rescaling preserves the stabilizer while placing the tuple strictly inside any fixed positive radial core.

The derivative of the orbit-and-normal map at \((1,0)\) is invertible: its orbit part is injective and its normal part is the orthogonal complement. Equivariance gives the same local property at every point of the compact orbit, uniformly for sufficiently small normal displacement. To check global uniqueness, a sequence of collisions with displacements tending to zero can be translated so one group element is the identity. A convergent subsequence of the other group elements must stabilize \(A_0\), hence converge to the identity in \(PU(n)\). The local inverse at \((1,0)\) then excludes that collision. After shrinking the normal ball, the map is consequently an injective local diffeomorphism, and hence a diffeomorphism onto an open invariant neighborhood.

The normal bundle has no nontrivial stabilizer action after passing to \(PU(n)\), so the product used in source (8) is legitimate. This construction uses a separate principal tuple; it does not assume that an exactly block-diagonal tuple from another construction is principal.

Conjugation is an isometry and acts by left translation on the group coordinate while fixing the slice coordinate. The Euclidean volume density in the tube therefore has the form \(j(s)\,dg\,ds\), with \(j\) smooth and positive and Haar measure normalized to one. The source retains this density in the normalization of \(\chi\). Compact support strictly inside the slice, together with compactness of the group, makes the extension of the corner input by zero a smooth compactly supported function on the full corner space.

## Covariance

The seed frame is fixed on the entire slice. This condition matters: covariance alone would relate a general point to its slice representative, whose seed could otherwise vary with \(s\). Here the fixed polynomial evaluation map and determinant weight depend only on that fixed frame and the radius, so the complete seed map is independent of \(s\).

For \(A=\Phi(g,s)\) and \(Z\in\mathcal N_A\), the frame adjoint obeys
\[
V_A^*Z=gV_0^*(g^*Z).
\]
With the stated carrier convention,
\[
P_x(gY)=U_{\rm F}(g)P_{\rho(g)^*x}(Y),
\]
and left invariance of the determinant weight, substitution into the actual native seed gives
\[
\mathcal A_{A,a}
=\mathcal U_g\mathcal A_{0,a}\rho(g)^*.
\]
Taking its Hilbert adjoint yields the displayed Gram conjugation. Functional calculus of a positive finite-dimensional matrix then yields the covariance of the normalized map. Thus source (11) follows from the native definition and is not an independently imposed choice of Gram.

The lift issue is checked at both levels. A scalar lift acts on the input and output coordinate spaces by the same scalar, which cancels in \(L_gV_0L_g^*\). On the output function, the bosonic degrees \(dk\) and \(dk\), and the fermionic occupations \(8qd\) and \(8qd\), separately balance. Hence the seed is fixed by the common scalar phase, and in particular \(\mathcal U_z\mathcal A_{0,a}=\mathcal A_{0,a}\) for every \(z\in Z_n\). The carrier also has trivial center. These facts make the frame, Gram, normalized embedding, and chosen section independent of all lifts.

## Singlet pair

For the standard pullback action on corner functions,
\[
\rho(h)\Psi_{\rm in}(h^*Ah)
=\rho(h)\chi(s)\rho(h^*g)x_0
=\Psi_{\rm in}(A).
\]
This proves actual singlet invariance, rather than only invariance of its norm. Differentiating the smooth equality gives the simultaneous Ward identity with the same convention.

Writing \(d_E=\dim E\), Schur orthogonality gives
\[
\int_{PU(n)}
\rho(g)|x_0\rangle\langle x_0|\rho(g)^*\,dg
=\frac1{d_E}1_E.
\]
The exact slice normalization therefore gives \(\langle f_i,f_j\rangle=\delta_{ij}\) for source (13). Under the corner pullback action, their coefficient matrix is the conjugate of \(\rho\), so they span one irreducible contragredient copy. The expansion
\[
\Psi_{\rm in}=d_E^{-1/2}\sum_i f_i\otimes e_i
\]
is the normalized canonical singlet pair in that copy tensored with \(E\). Its partial corner trace is exactly the invariant density stated in the source, and its corner Casimir is \(C_\lambda\).

The full adjoint corner fermion Fock space contains an invariant vacuum, so tensoring with that vector does not change the construction. This observation does not identify the resulting corner state with any conditioned Gibbs state.

For each fixed \(u\), the input is smooth with compact support, so \(K_u<\infty\). The tube, cutoff, and vector \(x_0\) have all been chosen independently of \(a\); thus this kinetic number is independent of \(a\) as well. No uniform estimate on its growth with \(u\) follows.

The separate orbital estimate is also correct. In a trace-orthonormal basis of traceless anti-Hermitian generators, let \(\Gamma\) be the orbit inertia and let \(Q\) be the positive real Gram matrix of the vectors \(d\rho(K_\alpha)x_0\). The orbit kinetic density is \(\operatorname{Tr}(\Gamma^{-1}Q)\). If \(\Gamma\ge g_A1\), then
\[
\operatorname{Tr}(\Gamma^{-1}Q)
\le g_A^{-1}\operatorname{Tr}Q
=C_\lambda/g_A.
\]
Haar integration preserves this bound. It is an estimate on the indicated orbit and does not supply a uniform bound on the full cutoff kinetic \(K_u\).

## Energy and quantifier

Pointwise multiplication of the input by the normalized embedding cancels the carrier rotations:
\[
\mathcal J_{A,a}\Psi_{\rm in}(A)
=\chi(s)\mathcal U_g\mathcal J_{0,a}x_0.
\]
The map is an isometry on the direct integral over the constructed tube because its Gram is the identity at every base point. This statement remains valid with an external tensor factor and requires no independence between the corner and carrier.

The coordinate rotation and fermion rotation are unitary, and the coordinate rotation preserves the real vertical metric. Consequently the vertical kinetic density is \(|\chi(s)|^2\) times one constant fiber quotient. Integrating with \(j(s)\,dg\,ds\) gives exactly source (16).

Although the reduced abstract-screen state is \(1_E/d_E\), its conditional direction is correlated with the base point. The normalized embedding varies by the same color rotations. Replacing this correlated calculation by an independent trace average would remove that dependence incorrectly; the exact cancellation above is why the bad quotient survives.

Fix a finite comparison constant \(C\ge0\) and \(\eta>0\). First choose \(u\ge3\) with \(u^2>52C\). Then
\[
\delta_u=\frac{u^{20}}4-CB_u>0.
\]
Construct and fix the resulting finite input, with its finite kinetic \(K_u\). Only after this step choose
\[
0<a^2<\frac{\delta_u}{(1+\eta)K_u+1}.
\]
This can be combined with any prescribed positive upper radius. It implies
\[
\frac{u^{20}}{4a^2}
>(1+\eta)K_u+\frac{CB_u}{a^2},
\]
with a strict positive margin. This proves (18) and, since \(q\le n\), also defeats the smaller allowance using \(C_\lambda/n\).

## Scope

The quantified conclusion excludes a comparison constant uniform in rank and all admissible positive radii for these covariant unaveraged native frames. It does not construct a family with \(K_u=O(n^2)\), prove failure at a fixed radius prescribed independently of \(K_u\), or attach positive Gibbs probability to the input.

The output energy used here is the direct-integral vertical form with coefficient \(1/(4M)\). The source supplies neither an actual BFSS Sylvester normal space for the constructed frame nor a complete physical tube metric and Jacobian. Adding a nonnegative form to this particular left side preserves the strict inequality, but identifying such a sum with a different physical kinetic operator would require a separate argument.

Finally, the color-orbit integral is part of the correlated singlet construction, not a right flavor average of the Gram or channel. The source correctly leaves flavor averaging, special properties of the actual Sylvester/Kato frame, actual Gibbs control, and the full BFSS limits open.
