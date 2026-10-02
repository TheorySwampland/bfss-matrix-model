# Compact screen source review

The complete [compact screen source](compact-screen-source.md), equations (1)–(16), passes an independent mathematical audit. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read, together with the relevant carrier, clipping, and kinetic convention in [Adaptive partial screen](radial-screen-control.md). The scale discussion was checked against the actual sufficient condition in [Normal cutoff Gram](normal-cutoff-gram.md).

The audit independently derives the key moment identity by a weighted-gradient and Laplacian argument, checks the source's two integrations by parts directly, and verifies the tensor-product replacement of the actual mixed carrier. A second independent check of the separated positive and negative factors gives the same kinetic constants.

## Exact inner product

The Casimir in equation (1) has the stated trace normalization; in particular the defining \(U(n)\) representation has Casimir \(n\). The holomorphic Cauchy factor is irreducible under \(U(n)\times U(r)\). The weight in equation (2) and complex Lebesgue measure are invariant under both groups. Its weighted inner product is positive definite because a nonzero polynomial cannot vanish on the open matrix ball. Schur's lemma therefore gives a strictly positive scalar relative to the original invariant inner product.

Normalizing this scalar defines an exact isometry on the whole Schur factor. It is not a normalization chosen separately for individual vectors, and it remains exact when a vector is entangled with an external system. The construction does not require a lower bound on the mass of a Gaussian restricted to the ball.

The physical cross kinetic coefficient is \(1/(4M)\) in complex coordinates, as in the source. Spatial scaling \(Z=aW\) changes the normalized real-gradient form by exactly \(a^{-2}\); scalar normalization of the polynomial cancels in this ratio.

## Independent moment derivation

Set \(a=1\), \(C=1-Z^*Z\), \(R=C^{-1}\), and \(h=\det C^p\). Write \(I=\int h|P|^2\), and define

\[
D=\frac1I\int h\sum_{i,b}|\partial_{z_{ib}}P|^2.
\]

The elementary divergence identity

\[
\sum_a\partial_{\bar z_{ia}}(hC_{ab})
=-(p+r)h z_{ib}
\]

follows by differentiating the determinant and \(C\) separately. Integrating it against \((\partial_{z_{ib}}P)\overline P\), summing \(i,b\), and using holomorphicity gives

\[
\frac1I\int h\sum_{i,a,b}
C_{ab}(\partial_{z_{ib}}P)
\overline{\partial_{z_{ia}}P}
=(p+r)\ell.
\]

Expanding \(C=1-Z^*Z\), the left side is
\(D-I^{-1}\sum_{i,j}\int h|G_{ij}P|^2\).
On this holomorphic Schur factor the invariant weighted inner product makes the compact \(U(n)\) action unitary. The matrix-unit generator adjoints are \(G_{ij}^*=G_{ji}\), and their summed quadratic form is the Casimir. Consequently

\[
D=c_n(\alpha)+(p+r)\ell.
\]

This step uses the holomorphic factor itself. It would not justify treating a separate positive-color generator as self-adjoint in a weighted mixed-polynomial space; the source avoids that invalid extension by using two independent factors.

Direct differentiation of the determinant also gives

\[
\frac{\Delta h}{4h}
=p^2\operatorname{Tr}(R^2-R)
-p\left[(n-r)\operatorname{Tr}R+
(\operatorname{Tr}R)^2\right].
\]

Since \(\Delta|P|^2=4\sum_{i,b}|\partial_{z_{ib}}P|^2\), two integrations by parts yield

\[
p^2\mathbb E_P\operatorname{Tr}(R^2-R)
=D+p\mathbb E_P\left[(n-r)\operatorname{Tr}R+
(\operatorname{Tr}R)^2\right].
\]

Now put \(T=\operatorname{Tr}K=\operatorname{Tr}R-r\) and \(U=\operatorname{Tr}K^2\), so \(\operatorname{Tr}(R^2-R)=U+T\). The Euler integration gives \(p\mathbb E_PT=nr+\ell\). Substituting this and the displayed formula for \(D\) proves independently

\[
p^2\mathbb E_P U
=p(n+r)\mathbb E_P T
+p\mathbb E_P T^2+r\ell+c_n(\alpha),
\]

which is exactly equation (10) of the source.

## Direct identity check

The source's matrix differentiation conventions also pass independently. Acting with \(G_{ij}\) changes \(Z\) by \(E_{ji}Z\) while leaving \(\overline Z\) fixed. It therefore gives
\(G_{ij}\det C^p=-pK_{ij}\det C^p\) and
\(G_{ij}K=E_{ji}K+KE_{ji}K\), including the transpose in equation (5).

The complex divergence of this vector field is \(r\delta_{ij}\). Holomorphicity makes \(G_{ij}\overline P=0\), proving equation (6). Euler homogeneity proves equation (7). In the \((j,i)\) matrix entry, summing the two terms of \(G_{ij}K\) gives respectively \(n\operatorname{Tr}K\) and \((\operatorname{Tr}K)^2\), proving equation (8).

Both identities in equation (9) are algebraic identities on the indicated polynomial representation. A second use of equation (6), with the reversed generator indices, therefore yields equation (10), agreeing with the independent Laplacian derivation.

Since \(K\) is positive and has rank at most \(r\), \((\operatorname{Tr}K)^2\le r\operatorname{Tr}K^2\). Rearranging equation (10) and inserting equation (7) gives exactly the numerator and denominator of equation (11):
\(nr(n+r)+(n+2r)\ell+c_n(\alpha)\) over \(p(p-r)\).

## Kinetic form and boundary

Every holomorphic polynomial is harmonic in the real Euclidean metric. Expanding \(|\nabla(wP)|^2\), the non-weight-gradient terms are the real part of
\(\nabla P\cdot\nabla(w^2\overline P)\). Their integral vanishes by harmonicity. This proves equation (12) for complex-valued polynomials with the real-gradient convention.

The real gradient of \(\log\det(1-Z^*Z)\) is \(-2Z(1-Z^*Z)^{-1}\). Because the amplitude exponent is \(p/2\), its squared norm in equation (13) is precisely \(p^2\operatorname{Tr}[Z^*Z(1-Z^*Z)^{-2}]\). Its eigenvalue identity with \(\operatorname{Tr}K^2+\operatorname{Tr}K\) is exact.

At \(p=2r\), equations (7), (11), and (13) give

\[
\mathbb E_P|\nabla w|^2/w^2
\le 2nr(n+2r)+(2n+6r)\ell+2c_n(\alpha).
\]

Dividing by \(4M\) and restoring \(a^{-2}\) proves equation (3), including its constants.

The boundary justification is valid for the source's \(p>r\) and \(p>1\). When \(r\ge2\), these assumptions imply \(p>2\). Multiplying any displayed inverse-square insertion by \(\det C^p\) then leaves nonnegative boundary exponents; adjugate formulas show that these expressions are bounded on the matrix ball. The weight has zero trace and square-integrable gradient. When \(r=1\), the ball is an ordinary Euclidean complex ball and the only possible singular exponent is \(p-2>-1\), giving the claimed integrability directly.

The matrix ball is a bounded convex domain. The weighted polynomial has zero Sobolev trace and lies in \(H_0^1\). Approximating by cutoffs away from the boundary gives the stated integrations by parts: the density and its first derivative vanish there, and the cutoff errors tend to zero by the same exponents. At the only exponent needed for the final theorem, \(p=2r\), the amplitude \(\det C^r\) is polynomial inside the ball and has zero boundary trace. This also gives a direct elementary verification, including \(r=1\).

## Mixed carrier

The actual clipped carrier uses disjoint positive and negative coordinate sets, each of size \(r_0=4q\). Its position polynomial is holomorphic in one set and antiholomorphic in the other, with no lower-degree Hermite contraction between those independent sets. Complex conjugation preserves the single-factor proof and its kinetic constant.

For each factor the scalar Gram normalization is performed on the entire \(U(n)\times U(r_0)\) Schur representation. Their tensor product is therefore an exact equivariant isometry on the full tensor product, and restricting it to the original color Cartan component remains isometric. Tensoring with the unchanged cross fermions and selecting the original final Cartan component does not change this conclusion.

With each matrix-ball radius \(a/\sqrt2\), one has
\(Z_+Z_+^*\le a^2 1/2\) and \(Z_-Z_-^*\le a^2 1/2\). Their sum proves equation (14) deterministically. It does not use an expectation estimate or a Gaussian tail.

For one factor at radius \(b\), equation (3) is

\[
T_{\rm one}\le
\frac{nr_0(n+2r_0)+(n+3r_0)\ell+c_n(\alpha)}
{2Mb^2}.
\]

Set \(b^2=a^2/2\), add the positive and negative bounds, and use \(r=2r_0\). This gives exactly equation (15):

\[
T_{\rm ref}\le
\frac{nr(n+r)+(n+3r/2)L_{\rm b}
+c_n(\alpha)+c_n(\beta)}{Ma^2}.
\]

The source uses density exponent \(2r_0\), equivalently amplitude exponent \(r_0\); these two conventions have not been confused. The partial-screen Casimir identity gives
\(c_n(\alpha)+c_n(\beta)\le C_\lambda\), and its degree bound is
\(L_{\rm b}\le2C_\lambda/n\). With \(r=8q\le n\) and \(M\ge n\), these imply equation (16) with an absolute constant.

Each factor's determinant weight is invariant under its common coordinate phase, in fact under its entire right unitary group. Thus the relative \(U(1)\) charge is unchanged. The retained color representation and the actual fermion occupations are unchanged as well. Distinct final charge types are orthogonal, so the selected direct sum remains isometric and preserves entropy.

A common right \(U(8q)\) coordinate rotation preserves the concatenated matrix operator norm and the Euclidean kinetic form. It need not preserve the unrotated product domain for the support statement or kinetic bound to hold. Every rotated map is isometric, and mixing them cannot decrease entropy. These statements do not reapply a fixed oscillator-occupation estimate to the new state.

## Scale and limitation

Before normal transport, equation (16) has normalized vacuum term of order
\((q/n)/a^2\). Substituting \(a^2\asymp\kappa^2\Lambda^2q/n\) gives
\(1/(\kappa^2\Lambda^2)\), exactly as the source states. Its normalized mean-charge term is
\(C\overline C/(n^3a^2)\).

The sufficient condition in the cutoff Gram theorem requires the source radius squared to lose an additional factor \(q/n\) at bounded coordinate-map norm. Substituting that smaller radius changes the normalized vacuum term to
\(1/(\kappa^2\Lambda^2(q/n))\). This cannot be made small together with the spectator cost \((q/n)\Lambda^4\) as \(q/n\) tends to zero.

The compact source is consequently a proven replacement for the reference Gaussian carrier, with exact charge and kinetic control. It does not prove that a general moving Kato frame preserves its operator-norm support, and it does not bound the derivative of that transported compact state. The source correctly leaves the physical tube recovery, complete covariant derivative, and full interacting energy comparison open.

Conclusion: **PASS** for equations (1)–(16), their domain statements, and their stated scope.
