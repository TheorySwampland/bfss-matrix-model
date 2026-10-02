# Mesoscopic corner derivative review

The complete [mesoscopic corner derivative](mesoscopic-corner-derivative.md), equations (1)–(18), passes this independent mathematical review. The complete [entry](../ENTRY.md), [mesoscopic screen cutoff](mesoscopic-screen-cutoff.md), [normal screen moment](normal-screen.md), and the cited normal-frame estimates were read. The result controls the corner connection derivative of the actual compact state with its common matrix normalization. It does not establish the remaining orbit derivative or the full tube energy comparison.

## Common carrier

The full normal dimension and the physical factor two in the complex cross norm agree with the cutoff construction. The fixed spectator has a positive adjoint gap on traceless spectator matrices, in addition to the rectangular gap on the corner region; the former condition is vacuous at \(q=1\). These two explicit regularity assumptions justify the stated fixed-spectator normal bundle and its dimension. The occupation bound is uniform on the selected direct sum, and the common isotropic Gaussian has fixed physical precision on the corner region. The full normal cutoff therefore has the same occupation-band tail estimate for every right flavor rotation and every vector in the direct sum. This gives the operator inequalities in source equations (3)–(4), including the common matrix inverse square root and the exact branch isometry.

In the chosen coordinates, the intrinsic cross connection is the skew-Hermitian matrix \(V_A^*\partial_jV_A\). Its real action is skew with respect to the full physical normal norm, so it annihilates the common Gaussian. The fixed spectator and relative-center frames add no corner connection term. The uncut derivative consequently acts on the polynomial carrier without changing its total occupation. Keeping the complete physical cross-fermion coefficient space introduces no moving fermion frame. The space \(E\) consists only of the screen carriers; the original corner fermion factor is external, and every displayed fiber map acts as its identity.

## Flavor estimate

The proof of equation (3) in the moment source is an operator proof before restricting the color Casimir and number operators to eigenvalues. Its mean-color quadratic form is bounded by the color Casimir operator. Its two-particle term has the same operator bound, and the remaining terms depend only on the number operator. Thus these inequalities hold simultaneously on the direct sum, including coherent superpositions between retained charge sectors. No assertion that the Casimir-weighted norm is invariant under an arbitrary connection matrix is needed.

For each selected carrier, the positive and negative bosonic color Casimirs sum to \(c_n(\mu)\le C_\lambda\). Their partitions have at most \(4q\) rows. Directly from the Casimir formula,

\[
c_n(\alpha)\ge(n+1-8q)|\alpha|\ge\frac n9|\alpha|,
\qquad
c_n(\beta)\ge\frac n9|\beta|
\]

throughout \(n\ge9q\). This verifies source equation (7) without using the more restrictive rank hypothesis of a sufficient corollary in the moment source.

Substituting \(r=8q\), \(a=C_0n/c\), and \(b=144\pi^2q/(rc)\) into the general flavor inequality bounds every term by a constant times \(nC_E/(qc)\). For example, the number terms use \(n\ell\le9c_n(\alpha)\), while \(r/(r^2-1)\le C/r\). The positive and negative orientations use the two Haar marginal actions of one common right rotation; the squared triangle inequality does not require their independence. Compression from the tensor-frame derivative to the intrinsic connection derivative can only decrease the squared norm. This proves the first estimate in source equation (6) on the whole retained direct sum and after tensoring with any external system.

The unaveraged bound follows by the degree-squared tensor estimate and the summed frame column bound. Both orientations together cost an absolute constant times \((n/c)L_*^2\). This also holds across the occupation band and supplies the second estimate in (6).

## Gram derivative

In fixed reference coordinates the uncut polynomial-Gaussian evaluation map is constant in \(A\). Only the pulled-back cutoff differentiates. On its transition shell, each full matrix block has operator norm at most \(a\). Its cross block has rank at most \(q\), so

\[
2\sum_{I=1}^9\|Y_{AB,I}\|_{\rm HS}^2\le18qa^2.
\]

Combining the frame column estimate with the cutoff Lipschitz constant \(3/a\) gives exactly \(B_0=162C_0nq/c\). This verifies source equations (8)–(9), including the physical norm convention. The derivative vanishes on the plateau and outside the transition shell.

For the operators \(W\) and \(Z_j\) in the source, the tail estimate gives \(W^*W\le\varepsilon I\) and \(\sum_jZ_j^*Z_j\le B_0\varepsilon I\). The multiplication functions are real, so \(W^*Z_j\) is self-adjoint and \(\partial_jG_g=2W^*Z_j\). Consequently

\[
\sum_j(\partial_jG_g)^2
=4\sum_jZ_j^*WW^*Z_j
\le4B_0\varepsilon^2I.
\]

The two factors of \(\varepsilon\) are therefore justified by two separate tail bounds; they do not arise from a scalar approximation to the Gram matrix.

The resolvent derivative formula for the inverse square root is valid for positive matrices with spectrum at least \(s_0\). Applied as a column operator, its norm is at most

\[
\frac1\pi\int_0^\infty
\frac{t^{-1/2}}{(s_0+t)^2}\,dt
\left\|(\partial_jG_g)_j\right\|
=\frac1{2s_0^{3/2}}
\left\|(\partial_jG_g)_j\right\|.
\]

Squaring gives \(\sum_j(\partial_jN_g)^*(\partial_jN_g)\le B_0\varepsilon^2/s_0^3\), as in source equation (10). The proof allows noncommuting derivatives.

## Horizontal derivative

Normal parallel transport has ambient normal-vector derivative \(-S_Y\xi\). The block operator-norm maximum is one-Lipschitz for the full physical Hilbert–Schmidt norm. At each differentiability point its ambient differential has norm at most one; composing with \(S_Y\) therefore gives a tangent covector of norm at most \(\kappa\). Summing its squared components over an orthonormal tangent frame costs no tangent-dimension factor. Multiplication by the cutoff derivative gives \(B_h=9\kappa^2/a^2\), verifying source equation (11).

This connection-horizontal derivative is distinct from the fixed-reference derivative used for the Gram matrix. The exact product rule (12) uses the former on the cutoff, the intrinsic derivative on \(J_g\), and the ordinary derivative on the coefficient matrix \(N_g\). These choices are compatible and introduce no duplicate frame term.

The cutoff contribution is bounded by \(B_h\varepsilon/s_0\). The last product-rule term is bounded using (10). For the middle term, writing \(N_g=I+(N_g-I)\) gives a leading term controlled by the averaged charge estimate and an error controlled by \(B_*\gamma^2\). This proves equation (13) without passing the flavor-dependent normalization through the Haar average. The squared three-term triangle inequality then gives exactly the displayed scalar error in (14); the leading coefficient absorbs the factor six.

## Section and channel

The branch identity \(I_g(A)^*I_g(A)=I\), the weak product rule, and Young's inequality give source equation (15), with coefficient \(1+\eta\) on the original corner kinetic form and \((1+\eta^{-1})/(2M)\) on the connection allowance. The estimate holds for arbitrary external correlations. On the positive-gap region the frame is smooth and the cutoff and Gram maps are locally Lipschitz. The displayed derivative bound gives the required form-domain extension from compactly supported smooth sections. The nonsmooth operator-norm maximum can be treated by its weak derivative or by smooth approximation at separated cutoff radii; no added boundary term occurs.

Each flavor branch is an exact controlled isometry. Right flavor rotation commutes with retained corner color and relative phase, so branchwise residual equivariance survives the common Gram normalization. The channel and entropy claim therefore use actual equivariant branch isometries. For finite entropies, concavity gives equation (16). The source makes no additional infinite-entropy assertion.

At each corner position, the branch isometry acts on the screen carrier and leaves the external corner-fermion factor unchanged. Thus diagonal corner position and corner-fermion observables have the stated preserved marginal. The assertion is only for these pulled-back observables after subsequent geometric isometries; it does not assert preservation of an entire off-diagonal corner density matrix.

## Scale and scope

With \(c\ge c_0\Lambda^2q/n\), the leading charged term obeys

\[
\frac{nC_*}{Mqc}\le C\frac{n^2}{\Lambda^2}.
\]

The occupation error satisfies \(B_*/M\le Cq^4/c\le Cnq^3/\Lambda^2\). The mesoscopic hypothesis \(q^2\le A_0n\) gives \(q^4\le A_0^2n^2\), hence this is at most \(C_{A_0}n^3/(\Lambda^2q)\). Also \(B_0/M\le Cq/c\le Cn/\Lambda^2\le Cn^2/(\Lambda^2q)\). Finally, \(a^2=\kappa^2h/576\) gives \(B_h=5184/h\), and therefore \(B_h/M\le C/(\Lambda^2q)\). These checks verify every scale in source equation (18).

The cutoff and Gram contributions are consequently exponentially small times rank polynomials, while the leading corner allowance is \(C(1+\eta^{-1})n^2/\Lambda^2\). The quoted fixed-frequency vertical estimate has the compatible scale \(C_{A_0}n^2/(\kappa^2\Lambda^2)\). Dependence on \(A_0\) remains explicit, and no estimate is extended by discarding \(1+q^2/n\) outside the mesoscopic regime.

The source closes its stated corner derivative and matrix normalization task. Its stated exclusions remain necessary: orbit connection, scalar geometric density, full interaction, charge-screening entropy loss, translation localization, and the thermal limit are not consequences of this lemma alone.
