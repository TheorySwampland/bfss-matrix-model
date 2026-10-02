# Normal cutoff Gram review

This is an independent analytic review of all nineteen numbered equations in [Normal cutoff Gram](normal-cutoff-gram.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The geometric inputs were checked against [Fixed spectator reach](fixed-spectator-reach.md) and [Spectator horizontal Jacobian](spectator-horizontal-jacobian.md).

The conditional operator Gram result, entropy estimate, and strengthened derivative bound pass. The additional normal factors have the stated support and kinetic cost when \(1\le q\le n\). For the application of the scale estimate, the tube radius must use a uniform positive gap lower bound on the corner support, and the two cutoff radii must be fixed positive fractions of that radius. These conditions are part of the application, not consequences of Haar averaging.

## Gaussian comparison

The norm \(t\) in the source is the operator norm between the Hilbert–Schmidt matrix spaces. The complex Gaussian convention is \(\mathbb E|G_{ij}|^2=1/r\). These two conventions are necessary for the stated covariance and exponential constants.

For the polar decomposition \(G=gP\), square complex Gaussian invariance makes \(g\) Haar, independent of \(P\), with \(\mathbb EP=\alpha I\). Wick contraction gives

\[
\frac1r\mathbb E\operatorname{Tr}(G^*G)=1,
\qquad
\frac1r\mathbb E\operatorname{Tr}(G^*G)^2=2.
\]

Indeed, the two Wick pairings in the fourth moment each contribute one after the \(1/r\) normalized trace and the entry variances are included. Treating a singular value sampled uniformly over the spectrum and Gaussian probability space as one nonnegative random variable \(S\), Hölder gives

\[
\mathbb ES^2
\le(\mathbb ES)^{2/3}(\mathbb ES^4)^{1/3}.
\]

Thus \(\alpha\ge2^{-1/2}\), including \(r=1\). For fixed \(g\), the function of \(P\) given by the exponential of a nonnegative multiple of \(\|T(YgP)\|_{\rm op}^2\) is convex. Jensen at \(\mathbb EP=\alpha I\) gives

\[
\exp\{\theta\|T(Yg)\|_{\rm op}^2\}
\le
\mathbb E_P\exp\{\theta\alpha^{-2}\|T(YgP)\|_{\rm op}^2\}.
\]

Integrating over \(g\) and using \(\alpha^{-2}\le2\) proves source equation (3).

The map \(G\mapsto YG\) has Hilbert–Schmidt operator norm at most \(b\). Therefore the proper complex Gaussian vector \(X=T(YG)\) has covariance at most \(b^2t^2/r\). Complex linearity of \(T\) preserves properness; real linearity alone would require a different scalar moment-generating estimate.

The complex unit spheres have real dimensions \(2n\) and \(2s\). Euclidean \(1/4\)-nets with cardinalities at most \(9^{2n}\) and \(9^{2s}\) suffice. Approximation in the two variables gives

\[
\|X\|_{\rm op}\le
\max_{u,v}|u^*Xv|+\frac12\|X\|_{\rm op}.
\]

For each pair, \(u^*Xv\) is a proper complex Gaussian of variance at most \(\sigma^2=b^2t^2/r\), and its squared-modulus exponential moment at \(1/(2\sigma^2)\) is at most two. Bounding a maximum by a sum proves source equation (4). Combining that equation with \(\theta=1/(16\sigma^2)\) in the polar comparison gives exactly the exponent and prefactor in source equation (1). The case of identically zero covariance is immediate without division by \(\sigma\).

## Gram and entropy

The compact support hypothesis is an operator hypothesis on the entire range of \(Q\). For every vector in that range, and pointwise on its support, the Haar measure of the cutoff failure set is at most \(\varepsilon\). Multiplication by the squared cutoff, Haar averaging, and compression by the fixed isometry \(Q\) consequently give source equations (6) and (7). The proof survives tensoring with any external Hilbert space; it does not first choose a density matrix.

For a general rectangular map \(T\), the tail estimate does not itself define an isometry between Lebesgue \(L^2\) spaces of different dimensions. The source separately requires the injective map onto the actual normal fiber, equipped with its induced volume and exact coordinate determinant. Under that hypothesis \(J_g^*J_g=I\), which is precisely what the following channel argument uses.

Writing \(\mathsf G=\int K_g^*K_g\,dg\), the normalized Kraus family obeys

\[
\int \widetilde K_g^*\widetilde K_g\,dg=I.
\]

Furthermore, \(\mathsf G^{-1}\le s_0^{-1}I\), \(J_gJ_g^*\le I\), and \(0\le\chi\le1\), so

\[
\Phi(I)\le s_0^{-1}I.
\]

This verifies source equations (8) and (9). Neither equation makes an individual Kraus map isometric. The direct-integral dilation retains a mathematical label which is discarded in the physical mixed state.

For a finite source dimension \(d\), data processing against \(I/d\) gives

\[
D\bigl(\Phi(\rho)\,\|\,\Phi(I/d)\bigr)
\le\log d-S(\rho).
\]

Since \(\Phi(I/d)\le I/(d s_0)\), its left side is at least \(-S(\Phi(\rho))+\log(d s_0)\) when the output entropy is finite. This proves source equation (10); infinite output entropy makes the assertion automatic. No extension to arbitrary infinite-rank input follows from continuity of entropy in trace norm, and the source correctly avoids that inference.

The source now imposes the intertwining identity for each \(g\), not only covariance of the averaged channel. This is the right condition for preserving residual equivariance of wavefunctions and the resulting singlet subspace. An invariant density can have support in nontrivial representations, so covariance of a channel by itself would have been insufficient.

## Derivative

The derivative computation requires that \(Q\) and its compact support are fixed as \(A\) varies. The exact pullback then puts all \(A\)-dependence of the Gram matrix inside the scalar multiplier. Derivatives of the actual coordinate embedding still contribute to the output kinetic energy; the pullback identity removes them only from this Gram calculation.

Let the bad set be \(\|T_A(Yg)\|_{\rm op}>a_0\). The cutoff plateau implies that every \(\partial_j\chi_{A,g}\) vanishes outside this set. With the direct-integral operators \(W_{\rm bad},Z_j\) defined in the source,

\[
W_{\rm bad}^*W_{\rm bad}\le\varepsilon I,
\qquad
\sum_j Z_j^*Z_j\le B_A\varepsilon I,
\qquad
\partial_j\mathsf G=2W_{\rm bad}^*Z_j.
\]

Each derivative is self-adjoint, so

\[
\sum_j(\partial_j\mathsf G)^2
=4\sum_j Z_j^*W_{\rm bad}W_{\rm bad}^*Z_j
\le4B_A\varepsilon^2 I.
\]

This proves the strengthened source equation (12). Both occurrences of \(\varepsilon\) are justified by the uniform pointwise bad-set probability; a tail estimate for just one chosen state would not prove this operator statement.

For \(R_u=(\mathsf G+u)^{-1}\), the row bound implies

\[
\left(\sum_j\|R_u(\partial_j\mathsf G)R_uv\|^2\right)^{1/2}
\le
\frac{2\sqrt{B_A}\,\varepsilon}{(s_0+u)^2}\|v\|.
\]

Minkowski in the inverse-square-root resolvent integral, followed by

\[
\frac1\pi\int_0^\infty
\frac{u^{-1/2}}{(s_0+u)^2}\,du
=\frac1{2s_0^{3/2}},
\]

proves source equation (13). This argument does not assume that \(\mathsf G\) commutes with its derivatives.

The sufficient condition in source equation (14) follows by the chain rule and

\[
\sum_j\|(D_jT_A)(Yg)\|_{\rm HS}^2
\le d_A\|Y\|_{\rm HS}^2\le d_A r b^2.
\]

A smooth cutoff gives the classical derivative statement; Lipschitz cutoffs give its weak-derivative version. If the radii themselves vary with \(A\), their derivatives must be added to this bound.

The contribution in source equation (15) has no omitted inverse-Gram factor: averaging its squared norm gives \(\langle v,\mathsf Gv\rangle\le\|v\|^2\), where \(v=(\partial_j\mathsf G^{-1/2})\psi\). The other differentiated factor still acts on \(\mathsf G^{-1/2}\psi\), as stated in the source.

## Normal support

At a fixed block representative, the cross normal space has real dimension \(16nq\), the traceless spectator normal space has dimension \(8(q^2-1)\), and the relative center has dimension nine. The last two spaces depend on the fixed spectator \(B\), but not on the variable corner \(A\). Their fixed normalized scalar factors therefore leave the pulled-back Gram matrix and its corner derivative unchanged.

The concatenated cross-matrix operator norm bounds the operator norm of each spatial cross block. The full Hermitian off-diagonal block has the same operator norm as that cross block. Adding the three pieces with individual bounds below \(a/3\) proves source equation (16).

For source equation (17), put a Euclidean Gaussian of precision \(\gamma=Cq/a^2\) on the spectator normal space. Its covariance is the ambient isotropic covariance compressed to that linear subspace. For every spatial index \(I\) and complex unit vector \(v\), the real Gaussian variable \(v^*Y_Iv\) consequently has variance bounded by a constant times \(\gamma^{-1}\). A complex \(1/4\)-sphere net, together with a union bound over nine spatial components, gives an exponentially small tail beyond a fixed fraction of \(a\) when \(C\) is large. The Gaussian normalization retained by a smooth cutoff is then bounded below independently of rank.

The Gaussian kinetic norm is \(O(\gamma q^2)\), and a cutoff with gradient \(O(a^{-1})\) adds \(O(a^{-2})\). Including the physical coefficient \(1/(2M)\) gives \(O((q^3+1)/(Ma^2))\). This argument remains valid when the normal projection couples different spatial components; only covariance domination was used.

For the center, the displayed generator has Hilbert–Schmidt norm one. If \(1\le q\le n\), its operator norm is

\[
\sqrt{\frac{n}{q(n+q)}}\le q^{-1/2}.
\]

A smooth normalized function on its nine real coefficients with radius a fixed small multiple of \(a\sqrt q\) has the required support and kinetic cost \(O((Mqa^2)^{-1})\). This verifies the other term in source equation (17). When \(q=1\), the traceless spectator normal block is absent.

## Geometry and limitation

The existing reach theorem gives \(\|S_Y\|\le24a/\sqrt h\). Taking \(a=\kappa\sqrt h/24\), with \(0<\kappa<1/2\), therefore yields both source equation (18) and support strictly inside the established injective cone. Here a single cutoff on a corner patch uses a uniform lower bound \(h>0\) for the two orbit gaps.

Choose the inner and outer cutoff radii as fixed fractions of \(a\). With \(r=8q\), \(s=9q\), and \(q/n=\zeta\le1\), the negative term in the tail exponent dominates the two-net entropy whenever

\[
b^2t^2\le C_*\frac{r}{n+s}a^2.
\]

Since \(r/(n+s)\) is comparable to \(\zeta\), and \(a^2\) is comparable to \(\kappa^2\Lambda^2\zeta\), this is source equation (19). Inserting the stated localization scale \(qn/b^2\) and fixed \(t\) gives normalized cost proportional to \(1/(\kappa^2\Lambda^2\zeta)\). Vanishing of that quantity would require \(\Lambda^2\zeta\to\infty\), whereas vanishing of \(\zeta\Lambda^4\) requires \(\Lambda^2\zeta^{1/2}\to0\). They are incompatible as \(\zeta\to0\). The source correctly identifies a limitation of this generic sufficient estimate, without claiming a no-go theorem for more structured carriers.

The quoted horizontal scalar allowance and bare kinetic coefficient agree with the parameter refinement in the reviewed horizontal-Jacobian source. Combining them with the present conditional Gram theorem still requires an appropriate charged compact source, its complete covariant derivative estimate, and the interacting energy comparison. None of the three full-sequence limits or the low-temperature coefficient in the problem follows from this result.
