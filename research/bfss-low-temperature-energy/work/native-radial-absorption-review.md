# Native radial absorption review

The complete [native radial absorption](native-radial-absorption.md), equations (1)–(15), passes this independent mathematical review. The complete [entry](../ENTRY.md), [native screen energy](native-screen-energy.md), and [adaptive partial screen](radial-screen-control.md) were read. The argument correctly absorbs the radial polynomial derivative on the hard-charge range and leaves the full angular derivative as the remaining estimate at the desired scale. A second radial identity proves the weaker universal bound \(\mathsf K\le81nq^2a^{-2}\mathsf G\), with an extra factor \(q\).

## Harmonic identity

The input has complex dimension \(D_0=nr\) and real dimension \(2D_0\). The isometry and native matrix-ball domain in source equation (1) agree with the native-energy source, including the physical coefficient \(1/(4M)\).

For a harmonic polynomial, expansion of the full gradient gives

\[
\int|\nabla(wP)|^2
=\int|P|^2|\nabla w|^2
+\operatorname{Re}\int\nabla P\cdot\nabla(w^2\overline P).
\]

The last term vanishes by integration by parts and \(\Delta P=0\). The calculation is componentwise for fermion-valued polynomials. Since \(\nabla w=-(p/2)w\nabla u\) in the interior, this proves source equation (3), with exactly the factor \(p^2/4\).

At \(p=2s\), the interior amplitude is the \(s\)-th power of the determinant polynomial. It has zero trace on the bounded convex native domain. The relevant products and first derivatives vanish at the boundary, and the inverse-square barrier insertions are integrable by the native-energy domain argument. Thus this calculation does not impose an additional regularity assumption on the charged state.

## Hardy estimate

In real dimension \(2D_0\), the field \(F=Y/\rho^2\) has divergence \((2D_0-2)/\rho^2\). Homogeneity of \(P\) gives

\[
Y\cdot\nabla|P|^2=2L|P|^2.
\]

Applying the divergence theorem to \(Fw^2|P|^2\) therefore yields

\[
2(D_0+L-1)\langle\rho^{-2}\rangle_P
=p\langle F\cdot\nabla u\rangle_P,
\]

which is source equation (4). The sign and the factor two both follow from differentiating the density \(w^2=e^{-pu}\), rather than the amplitude.

Set \(A=D_0+L-1>0\) and \(x=\langle\rho^{-2}\rangle_P\). Since \(|F|^2=\rho^{-2}\), Cauchy–Schwarz and the harmonic identity give

\[
2Ax\le p\sqrt{x\langle|\nabla u|^2\rangle_P}
=2\sqrt{x\mathcal E_P}.
\]

For a nonzero polynomial, \(x>0\), so division and squaring give \(x\le\mathcal E_P/A^2\). This verifies source equation (5). Both sides scale as \(a^{-2}\), and no choice \(a=1\) is required.

Near zero, homogeneity gives a radial integrand proportional to \(\rho^{2D_0+2L-3}\) for the inverse-radius moment. The condition \(D_0+L>1\) makes it integrable. The excluded-sphere flux is \(O(\epsilon^{2D_0+2L-2})\), which vanishes under the same condition. The native domain contains the Hilbert–Schmidt ball of radius \(a\), so its outer boundary stays away from zero. The stated interior approximation therefore handles both boundaries without a residual flux.

## Radial split

Euler homogeneity gives \(\partial_\rho P=LP/\rho\). The vector \((LY/\rho^2)P\) is the orthogonal radial projection of the real gradient, including for complex or fermion-valued \(P\). Consequently

\[
|\nabla P|^2=\frac{L^2}{\rho^2}|P|^2+|\nabla_{\rm ang}P|^2
\]

away from the origin. Combining this identity with the factor \(1/2\) in the polynomial-gradient form and the Hardy estimate proves source equation (6).

The charge cutoff and actual bosonic degree bound imply

\[
L\le64q^2,
\qquad
D_0=8nq\ge72q^2.
\]

Thus \(D_0-L\ge8q^2\ge8\) for every integer \(q\ge1\). In particular \(L\le D_0-1\), so

\[
\frac{L^2}{2(D_0+L-1)^2}\le\frac18.
\]

This verifies source equations (7)–(8), including \(q=1\) and the vacuum degree \(L=0\). There is no low-dimensional endpoint issue in the physical rank range.

## Operator absorption

All polynomials in the carrier have the same degree \(L\). Hence every evaluation \(P_gv\) is harmonic and homogeneous of that degree, and the constants in the scalar estimate are independent of \(v\) and \(g\). For a zero evaluation the corresponding unnormalized inequality holds trivially.

Multiplying source equation (5) by its norm integral, applying it to \(P_gv\), and averaging proves

\[
\mathsf H\le\frac{\mathsf E}{(D_0+L-1)^2}.
\]

The radial and tangential projections also give the exact form decomposition \(\mathsf D=\mathsf D_{\rm rad}+\mathsf D_{\rm ang}\). With \(\mathsf E=4M\mathsf K\), the hard-charge estimate is \(\mathsf D_{\rm rad}\le\mathsf E/8\). This proves source equations (9)–(10) as quadratic-form inequalities on the whole carrier. Tensoring with an external Hilbert space preserves them.

For \(p=2s\), the native-energy reduction is

\[
\mathsf E\le2(\mathsf D+Q_a\mathsf G).
\]

Substitution gives

\[
\mathsf E\le\frac14\mathsf E
+2(\mathsf D_{\rm ang}+Q_a\mathsf G).
\]

After absorption, \(\mathsf E\le(8/3)(\mathsf D_{\rm ang}+Q_a\mathsf G)\). Dividing by \(4M\) gives the coefficient \(2/(3M)\) in source equation (11). Thus neither the real-gradient convention nor the physical kinetic normalization introduces a missing factor.

## Barrier moment

Use the definitions \(R=(I_s-Z^*Z/a^2)^{-1}\), \(T=\operatorname{Tr}(R-I_s)\), \(U=\operatorname{Tr}((R-I_s)R)\), and \(N=D_0+L\) from the appended source section. The radial barrier identities are

\[
Y\cdot\nabla u=2T,
\qquad
Y\cdot\nabla T=2U.
\]

The first divergence calculation, with vector field \(Y\), gives \(p\langle T\rangle_P=N\). The second, with vector field \(YT\), gives

\[
0=2N\langle T\rangle_P+2\langle U\rangle_P
-2p\langle T^2\rangle_P.
\]

Substitution of the mean identity therefore gives exactly

\[
\langle U\rangle_P
=p\langle T^2\rangle_P-\frac{N^2}{p}
=p\operatorname{Var}_P(T),
\]

as stated in source equation (12). The polynomial density contributes \(2L\) to each radial divergence; omitting that contribution would give the wrong effective dimension.

All eigenvalues of \(R-I_s\) are nonnegative, so \(U\le T^2+T\). Consequently

\[
\langle U\rangle_P
\le\frac{\langle U\rangle_P}{p}
+\frac{N^2}{p^2}+\frac Np.
\]

Since \(p=2s>1\), absorption proves the first bound in source equation (13), with denominator \(p(p-1)\).

The real ambient gradient, identified with a complex matrix, is \(2ZR/a^2\). Its squared norm is

\[
\frac4{a^4}\operatorname{Tr}(RZ^*ZR)
=\frac4{a^2}\operatorname{Tr}((R-I_s)R)
=\frac{4U}{a^2}.
\]

The input gradient is its orthogonal projection onto the isometric image, so its norm cannot increase. Combining this inequality with source equation (3) gives \(\mathcal E_P\le p^2\langle U\rangle_P/a^2\), which proves the second bound in source equation (13). The factor four in the real gradient cancels the factor \(1/4\) in that harmonic identity.

The additional integrations have the asserted domain justification. For the determinant polynomial \(g\), the adjugate formula expresses \(T\) with denominator \(g\) and \(U\) with denominator \(g^2\). Thus \(g^pT^2\) and \(g^pU\) have bounded polynomial numerators multiplied by \(g^{p-2}\). This is integrable even at the endpoint \(p=2\). The vector density \(YTg^p|P|^2\) has a factor \(g^{p-1}\), so it has zero outer boundary trace. Near the origin \(T=O(\rho^2)\), and there is no inverse-radius singularity. These facts justify the mean and variance identities without a boundary contribution.

## Universal operator estimate

On a carrier of the same fixed degree \(L\), the number \(N=D_0+L\) is common to every polynomial evaluation. Multiplying the scalar bound in source equation (13) by its norm integral gives, for each \(v\) and each flavor rotation separately,

\[
\frac1{4M}\int|\nabla(wP_gv)|^2
\le\frac{pN(N+p)}{4M(p-1)a^2}
\int w^2|P_gv|^2.
\]

Averaging proves source equation (14) as an operator-relative inequality. Haar averaging is not used to prove the estimate for an individual branch. The form inequality remains valid for arbitrary external correlations and after congruence by the exact averaged Gram inverse square root. No comparison with an unweighted norm or lower bound for a Gram eigenvalue is needed.

For the physical hard-charge range, \(L\le64q^2\le8nq\), hence \(N\le16nq\). Also \(p=18q\le2nq\) because \(n\ge9\), so \(N+p\le18nq\). Finally \(p/(p-1)\le9/8\) and \(M\ge n\). Therefore

\[
\frac{pN(N+p)}{4M(p-1)a^2}
\le\frac{(9/8)(16nq)(18nq)}{4na^2}
=\frac{81nq^2}{a^2}.
\]

This checks the numerical constant and the rank dependence in source equation (15). The proof uses only complex Hilbert–Schmidt isometry and the stated same-degree harmonic carrier, so it applies to the actual Sylvester frame at each fixed base as well as to arbitrary such frames.

## Scope

The argument uses no Gram lower bound and no choice of a density matrix. A subsequent congruence by \(\mathsf G^{-1/2}\), when defining the normalized finite carrier, preserves the inequalities.

The angular derivative is the tangential derivative on the full Euclidean sphere. Right flavor rotations preserve the input matrix column space, whereas this tangential derivative also includes directions changing that space. Therefore a compact flavor Casimir identity alone does not supply the missing angular estimate.

Fixed homogeneous degree is required for the Euler identities and their common operator coefficients in both arguments. The source correctly avoids extending either result automatically to different-degree sums with possible off-diagonal Gram terms. The complete universal vertical estimate has size \(nq^2/a^2\); it does not reach the requested \(nq/a^2\) scale for growing \(q\). In particular, the reduction leaves \(\mathsf D_{\rm ang}\le Cn^2q\,a^{-2}\mathsf G\) unproved and establishes no corner-derivative, entropy, interacting-energy, or thermal-limit statement.
