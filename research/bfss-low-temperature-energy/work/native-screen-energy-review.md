# Native screen energy review

This independently reviews all sixteen numbered equations and the boundary, covariance, and scope claims in [Native screen energy](native-screen-energy.md). The complete [entry](../ENTRY.md) was read. The proof was also derived independently before the source was written.

**Verdict: pass.** The source proves the vacuum estimate on every complex Hilbert–Schmidt subspace in its stated range, including the actual cross normal fiber. Its charged statement is a reduction with an explicitly unproved final hypothesis. No charged carrier estimate or complete BFSS recovery is established by this review.

## Geometry and normalization

Equations (1)–(2) define a bounded convex neighborhood of zero. Indeed, the input and output Hilbert–Schmidt norms agree, the operator norm is at most the Hilbert–Schmidt norm, and \(\|Z\|_{\rm HS}^2\le s\|Z\|_{\rm op}^2\). These facts prove both the contained unit Hilbert–Schmidt ball and the finite outer radius at \(a=1\). The determinant is positive precisely on the specified component and vanishes on its boundary; the proof never replaces that component by the larger set where the determinant alone is positive.

The real-gradient convention and physical coefficient \(1/(4M)\) are consistent with the cross-coordinate convention in the cited frame source. Under \(Y=aX\), normalized gradient energy scales by \(a^{-2}\). Consequently the prefactor and powers of \(a\) in (3)–(4) are correct.

## Determinant estimate

The block matrix used after (5) has determinant \(\det(1_s-Z^*Z)\), by the Schur complement. On its positive domain, the Hessian of minus its logarithmic determinant in a Hermitian affine direction \(B\) is
\[
\operatorname{Tr}\bigl(H^{-1}BH^{-1}B\bigr)
=\operatorname{Tr}\bigl(H^{-1/2}BH^{-1/2}\bigr)^2
\ge0.
\]
Thus the ambient real Hessian is positive semidefinite. An isometric subspace restriction traces that Hessian against an orthogonal projection, which cannot exceed its full trace.

Direct Wirtinger differentiation gives
\[
\frac14\Delta_Zu
=n\operatorname{Tr}R+
\operatorname{Tr}(Z^*ZR)\operatorname{Tr}R
=(n-s)\operatorname{Tr}R+(\operatorname{Tr}R)^2.
\]
Substituting \(\operatorname{Tr}R=s+T\) yields \(ns+(n+s)T+T^2\). Every term and the factor four in (6) therefore pass.

Radial differentiation gives \(D_Yu[Y]=2\operatorname{Tr}(Z^*ZR)=2T\). Cauchy–Schwarz and \(\|Y\|_{\rm HS}^2\le s\) prove (7), including when part of the ambient gradient is orthogonal to the image of \(V\).

The radial divergence has real dimension \(2nr\), so its integral gives \(p\mathbb E_0T=nr\). Integrating \(\operatorname{div}(e^{-pu}\nabla u)\) gives \(\mathbb E_0\Delta u=p\mathbb E_0|\nabla u|^2\). These identities establish (8) with its factor \(p/4\).

The lower bound in (7) implies
\[
\mathcal E_0\ge\frac{p^2}{s}\mathbb E_0T^2,
\qquad
p\mathbb E_0T^2\le\frac{s}{p}\mathcal E_0.
\]
Combining this with (6) and (8) proves exactly (9). Absorption is valid because \(p>s\). This independently verifies the complete proof of (3), followed by the substitution \(p=2s\) in (4).

## Boundary

The general-exponent proof covers the full range stated in the source. When \(s\ge2\), one has \(p>2\). Since the domain is bounded, its determinant polynomial and first two derivatives are bounded on the closure. The amplitude gradient contains \(g^{p/2-1}\), and the potentially most singular weighted second-derivative terms contain \(g^{p-2}\). Both exponents are nonnegative. In particular the amplitude has finite \(H^1\) norm and zero trace, while the density and its first derivative have zero boundary trace.

The inverse-matrix expressions cause no additional issue: \(R=\operatorname{adj}(1-Z^*Z)/g\), so all inverse-square expressions needed in (6)–(8), multiplied by \(g^p\), are bounded combinations of polynomial numerators times \(g^{p-2}\). The subspace restriction preserves this conclusion.

When \(s=1\), the hypotheses force \(r=1\). The isometry acts between full complex column spaces, and the domain is an ordinary ball. The radial boundary integrals reduce to the integrable exponent \(p-2>-1\). The first-derivative boundary flux is proportional to \(g^{p-1}\) and vanishes.

Thus the density integrations by parts have no omitted boundary contribution. The bounded convex domain is Lipschitz, and the zero-trace amplitude belongs to \(H_0^1\). At \(p=2s\), the polynomial amplitude \(g^s\) gives the particularly direct argument recorded in the source.

## Actual normal vacuum

Substituting \(r=8q\) and \(s=9q\) into (4) gives
\[
\frac{4n(9q)^2+2(n+9q)n(8q)}{4Ma^2}
=\frac{4n^2q+117nq^2}{Ma^2}.
\]
Since \(M\ge n\) and \(9q\le n\), this is at most \(17nq/a^2\), proving (10).

The determinant and fiber Lebesgue measure are invariant under the residual unitary actions stated in the source. The covariance of the actual frame therefore transports the normalized scalar state covariantly between the corresponding fibers. This is a statement relating different base points; it does not assert a new fixed-point color intertwiner for an arbitrary frame.

The full-normal completion additionally assumes a fixed regular spectator with scalar joint commutant, equivalently a positive adjoint gap on traceless matrices. Its spectator orbit map then has rank \(q^2-1\), so the spectator normal dimension is \(8(q^2-1)\). This hypothesis is vacuous at \(q=1\) and is unnecessary for the cross bound (10). The source correctly keeps spectator normal coordinates and relative scalar coordinates separate. Its subsequent tensor completion passes after reading the entire [Normal cutoff Gram](normal-cutoff-gram.md) source, including its equations (16)–(17). Each cross Hermitian block has operator norm equal to that of its rectangular cross matrix. The cross radius \(a/3\), together with spectator and relative scalar block norms strictly below \(a/3\), therefore gives strict total operator norm below \(a\). The three real dimensions add to \(16nq+8(q^2-1)+9\).

The spectator Gaussian and its cutoff contribute \(C(q^3+1)/(Ma^2)\), and the nine relative scalar coordinates contribute \(C/(Mqa^2)\), as stated in the cited construction. These factors are normalized and occupy orthogonal normal coordinates at the fixed base. The inequalities \(q^3/M\le q^3/n\le nq\), \(1/M\le nq\), and \(1/(Mq)\le nq\) verify the claimed total scale. Reducing the cross radius by three multiplies its kinetic estimate by nine and does not change that scale.

The source explicitly excludes derivatives of the moving normalized state or its normalization, the orbit connection, and the tube Jacobian. Tensoring with the physical fermion space introduces no unsupported kinetic or singlet assertion.

## Harmonic reduction

For a complex or fermion-valued harmonic polynomial, componentwise integration by parts gives
\[
\int|\nabla(wP)|^2=\int |P|^2|\nabla w|^2,
\qquad
\Delta|P|^2=2|\nabla P|^2.
\]
The cross term in the first identity cancels the entire weighted polynomial-gradient term; it is not discarded as positive. The second identity establishes the factor \(1/2\) in \(D_P\) in (11). For holomorphic scalar \(P\), the real squared gradient is twice the sum of squared holomorphic derivatives, exactly as stated.

Because \(|P|^2\) is radially homogeneous of degree \(2L\), radial divergence gives \(p\mathbb E_PT=nr+L\). Integrating \(\Delta(e^{-pu})\) against \(|P|^2\) then gives
\[
4\mathcal E_P-p\mathbb E_P\Delta u=2I_P^{-1}\int e^{-pu}|\nabla P|^2=4D_P.
\]
This verifies all three identities in (12). Applying the same radial Cauchy bound as in the vacuum case proves (13), with exactly the displayed coefficient multiplying \(D_P\). Vector-valued polynomials cause no change because all identities sum over their finite components.

## Averaged operator

For every \(v\in E\) and every flavor rotation \(g\), the polynomial \(P_gv\) remains harmonic and homogeneous of degree \(L\). Apply (13) to that polynomial and multiply by its unnormalized Gram integral before averaging. A polynomial that is identically zero contributes zero to both sides, so there is no singular division in this step.

Under \(Y=aX\), the Gram integral has scaling degree \(2nr+2L\), while each derivative integral has degree \(2nr+2L-2\). Hence (15) contains the unscaled form \(\mathsf D\) and exactly \(a^{-2}\mathsf G\) in its remaining term. Equations (14)–(15) therefore pass at arbitrary radius, not only at \(a=1\). Testing every vector proves a positive operator inequality, which remains valid after tensoring with an arbitrary external Hilbert space.

The sufficiency claim following (16) also passes. In the actual dimensions,
\[
pns+(n+s)(nr+L)
=8n^2q+234nq^2+(n+9q)L
\le34n^2q+4C_\lambda,
\]
using \(9q\le n\) and \(L\le2C_\lambda/n\). Dividing (15) by \(4M\), using \(p/(p-s)=2\), \(M\ge n\), and \(q\le n\), shows that the proposed bound on \(\mathsf D\) would imply the stated \(C(nq+C_\lambda/q)a^{-2}\mathsf G\) kinetic bound.

On the stated hard range \(C_\lambda\le32nq^2\), one has \(0\le nC_\lambda/q\le32n^2q\). Thus the two formulations of the missing weighted derivative estimate differ by at most the absolute factor \(33\). The added paragraph makes no inference from this elementary equivalence to validity of the estimate.

Equation (16) remains a sufficient hypothesis, not a proved inequality. The source does not reuse the untransported Schur inner product in the native weighted measure, does not infer control of Gram derivatives, and does not contradict the [charged arbitrary-frame obstruction](native-normal-frame-obstruction.md). The final scope statement accurately reflects the evidence.
