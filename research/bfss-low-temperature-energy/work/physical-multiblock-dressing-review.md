# Physical multiblock dressing review

The complete [physical multiblock source](physical-multiblock-dressing.md), including its 26 numbered equations, passes this independent review. The result is an actual singlet quadratic-form compression for the specified nine-matrix slow Gaussian family, with error \(CK^2N^2(1+w^2+w^{-4})R^{-3}+o_{K,R,w}(N^2)\). It retains every invariant slow fermion label. The review does not infer a correlated-state gluing theorem, an improved entropy exponent, or any of the complete thermal limits.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read first. The review also read the complete [two-block physical proof](physical-block-dressing.md), [first-correction calculation](fast-first-correction.md), [unitary correction](unitary-fast-correction.md), [exact spectral geometry](dilute-geometry-review.md), [triangle derivation](multiblock-triangle-audit.md), and [rotation bound](multiblock-rotation-bound.md). The leading multiblock terms were rederived; their cancellation was not inferred from the two-block result. A separately delegated audit checked the geometric and scalar calculation, including an independent exact three-color computation.

## Coverage

| Source equation | Checked content | Result |
|---|---|---|
| (1)–(4) | Center normalization, Gaussian energy, uniformity and regulator | Pass |
| (5)–(8) | Conditional frequency, exact orbital metric, global chart and tails | Pass |
| (9)–(13) | Both rotations, exact resolvent action, complete column estimates and isometry | Pass |
| (14)–(16) | Restricted pair Casimir, all pair coefficients and excitation denominator | Pass |
| (17)–(20) | Triangle selection rule and all four coefficients | Pass |
| (21)–(23) | Quartic covariance and complete orbital covariance perturbation | Pass |
| (24) | Complete flat derivative remainder | Pass |
| (25)–(26) | Exact scalar split and dressed physical orbital remainder | Pass |

The unnumbered remainder, cutoff and domain arguments were checked as part of the result. Two necessary clarifications identified during review are present in the reviewed source: centered \(Y\) parity, rather than a two-block grading, removes the relevant first \(S\) commutators; inverse orbital-metric perturbations are paired against the full positive generator covariance matrix. The cutoff now explicitly has \(|\nabla\eta_R|\le C/R\).

## Coordinate and domain

The slice contains the entire block-diagonal traceless space in all nine spatial directions. In particular its relative scalar coordinates are not omitted. If a quotient-gauge tangent is \(t\in\mathfrak m\), the exact metric is

\[
\|dq+C_Yt\|^2+\|L_Dt\|^2,\qquad
C_Yt=(0,(i[t,A_I+Y_I])_{I=2}^9).
\tag{1}
\]

The first slice component is orthogonal to \(L_Dt=i[t,D]\). The Schur complement therefore gives the exact inverse-metric correction in source (7), with \(L_D^*L_D=\Omega^2\). It includes the projected derivative in every transverse slow and cross coordinate.

The partial Vandermonde \(h\) satisfies \(v_N=h\prod_a v_{n_a}\). Harmonicity of these Vandermondes, followed by the radial block Laplacian formula, proves \(\Delta_{\mathfrak s}h=0\). This Laplacian uses the inherited relative-center metric. Consequently multiplication by \(h^{-1}\) removes the scalar Jacobian form potential exactly. The orbital vector field does not differentiate \(h\), since its first matrix component is zero.

The ordered spectral projectors define a flag and hence a global associated-bundle chart on the support. The gap is at least \(3R/4\); no transverse-size restriction is required for this chart. Each pair sea is fixed by \(G_{\rm s}\), including its central torus, by the cancellation of the vacuum and filled-species determinant characters. The rotations are equivariant. Conditional Gaussian normalization and pointwise fermion unitarity therefore prove the exact physical singlet isometry.

At fixed rank, the conditional covariance is smooth and uniformly positive on the cutoff support. All displayed flat and orbital energies are finite. Smooth invariant approximation of the Lipschitz cutoff inside the gap, followed by compact cutoffs in the remaining Gaussian coordinates, converges in the complete physical form. Thus the result is a statement about physical form-domain vectors, rather than merely a formal frozen-fiber expansion.

## Uniform Gaussian bound

Orthogonal restriction to the slow or cross color space does not increase the variance of \(v^*X_Iv\). A sphere net gives a tail of the form

\[
\mathbb P\{\max_I\|A_I\|_{\rm op}>u\}
+\mathbb P\{\max_I\|Y_I\|_{\rm op}>v\mid A_1\}
\le C e^{N(C_0-cwu^2)}+C e^{N(C_0-cRv^2)}.
\tag{2}
\]

This is uniform over the block ranks and their number. Taking \(R_0(w)\ge C\max(1,w^{-1/2})\) makes the cutoff normalization bounded by a numerical constant. Its discarded mass and fixed polynomial moments are exponentially small in \(N\). The derivative bound \(C/R\), the polynomial rank dependence of the other factors, and unitary Duhamel estimates then give the stated uniform \(o_{K,R,w}(N^2)\).

The slow kinetic expectation is \(9d_{\rm s}w/4\). For one internal block,
\(\mathbb E\|[A_I,A_J]\|_{\rm HS}^2=n_a(n_a^2-1)/(2N^2w^2)\).
The 36 spatial pairs give precisely the second term in source (3). Every undressed internal Yukawa term has zero Gaussian mean.

## Rotation

The real symmetric contraction channel used in the rotation source is valid. In a real orthogonal Majorana basis, conjugation by \(c_i\) negates \(c_jc_k\) exactly when \(i\) is one of \(j,k\). Composing the mixed-unitary maps with weights \((1\pm\lambda_i)/2\) consequently sends \(q(b)\) to \(q(AbA)\). Kadison's inequality controls the complete derivative column.

The grade-one and grade-two maps are finite combinations of common unitary conjugations with total coefficient variation one. A grade-one coefficient has one fast leg and a grade-two coefficient has two. For \(S\), the additional coordinate damping gives

\[
\|(\partial_jS)_j\|_{\rm c}
\le \int_0^\infty
\left(e^{-2Ru}+e^{-3Ru}\right)\,du\,
\|(B_j)_j\|_{\rm c}
=\frac5{6R}\|(B_j)_j\|_{\rm c}.
\tag{3}
\]

Using \(\sum B_j^2\le240Nd\) proves the constant \(500/3\) in source (12). The operator-norm estimate uses only contraction of the Cauchy Schur multiplier, not an unjustified exponential contraction on the off-block operator-norm space; the one- and two-fast-leg integrals give \(\|s\|\le27y/R\).

The \(T\) estimate has a separate proof. Its coefficient preserves each cross pair and has only grades \(\pm2\). Its integral representation is

\[
t=-\int_0^\infty
e^{-u|k_0|}\mathcal J_2(k_{A,\rm f})e^{-u|k_0|}\,du.
\tag{4}
\]

The fast-projector channel extracts this coefficient family without increasing its column norm. Equation (4) supplies the factor \(1/(2R)\), hence the column-square bound \(60Nd/R^2\) and \(\|t\|\le9a/R\). On each pair it is exactly source (9). No sum of pairwise operator norms, and hence no hidden block-count factor, is needed.

On the sea, every active positive grade creates one or two fast excitations. Grade zero has neither a slow operator nor a scalar for these transverse cross coefficients, and negative grades annihilate the sea. The Laplace integral therefore gives exactly
\(S_jP_F=-(F_0-E_F+r_j)^{-1}B_jP_F\).
This identity retains arbitrary slow labels and all distinct excitation energies.

## Pair coefficient

For an edge \(ab\), the complete slow color Casimir restricted to its real cross space is \(n_a+n_b\). Its trace is \(2n_an_b(n_a+n_b)\); the total trace direction contributes zero. Thus every repeated-pair coefficient uses \(p_{ab}=n_an_b(n_a+n_b)/N\), not \(n_an_b\) unless there are only two blocks.

The mixed quartic and scalar orbital radius terms have coefficients \(7/4\) and \(1/4\) times \(\mathcal M_{ab}/r_{ab}\). The \(T\)-rotated fermion energy contributes \(-2\mathcal M_{ab}/r_{ab}\). First-order conditional-frequency corrections have zero \(A_1\) mean, and their second-order remainder is bounded by \(Cd\,a_1^2a^2/R^3\).

For the scalar orbital interference one must differentiate the slow Gaussian before averaging. The exact linear orbital term is

\[
\frac14\sum_I\operatorname{Tr}\!
\left[\Omega^{-2}C_{A_I}^*
(\Omega-2w+w^2\Omega^{-1})C_{A_I}\right].
\tag{5}
\]

Since \(\mathbb E\mathcal M_{ab}=8p_{ab}/w\), its middle part gives \(-4p_{ab}/r_{ab}^2\). Its last part is \(2p_{ab}w/r_{ab}^3\) at constant covariance and belongs to the controlled remainder.

The other coefficients are respectively \(7,1,8,4,-16\), from the repeated-pair quartic, conditional Gaussian derivative, \(T\) derivative, slow-fast orbital charge and complete slow-fast first correction. Their sum with \(-4\) is zero. The last coefficient includes the flat \(S\) derivative: a fermion excitation of energy \(e\) has total first-resolvent denominator \(r_j+e\), not \(e\).

The nonscalar slow-label residue vanishes edge by edge. Its color coefficient is \(\sum_{t\in\mathfrak m_{ab}}D_t^*J_{ab}D_t\). The double commutator \(\sum_t[t,[q,t]]\) is scalar on each endpoint block and commutes with every slow color, which makes this coefficient zero. This proves cancellation on the entire slow module, rather than only in its normalized trace.

## Triangle coefficient

For one ordered color triple, let \(\alpha,\beta,\gamma=\alpha+\beta\) be its gaps. The two short-edge Yukawa coefficients have fast-sea square \(16\) per transverse spatial direction, summed over their two normalized real generators. Their fast excitation energies are respectively \(\beta+\gamma\) and \(\alpha+\gamma\). The long-edge Yukawa coefficient has no sea-active fast-fast part. Including its one boson, either active transition has energy \(2\gamma\).

The corresponding orbital charge preserves the \(\Gamma^1\) eigenvalue, so the selection reverses: its fast-fast sea square is \(16\) on the long edge and zero on the short edges. These facts follow by inserting the normalized real and imaginary matrix units into the doubled-Majorana variance formula \(\tfrac12\operatorname{Tr}(P_+hP_-h)\).

The four coefficients for one color triple, before multiplication by \(n_an_bn_c\), are

\[
\frac{28}{N\alpha\beta},\qquad
-\frac{32}{N\alpha\beta},\qquad
\frac4{N\alpha\beta}-\frac8{N\gamma^2},\qquad
\frac8{N\gamma^2}.
\tag{6}
\]

The first is the quartic Wick contraction; the second is the complete fast-fast first correction. The third follows by applying the Gaussian quadratic-form variance to the cross-cross orbital derivative. A generator on an edge of gap \(r\) exchanges the other two root planes of gaps \(u,v\), and contributes \(2(u-v)^2/(Nr^2uv)\) after the spatial and real-root sums. The fourth is the orbital charge square. Their sum is zero.

Distinct endpoint-color choices have orthogonal Gaussian or excited fermion contractions. A color commutator changes only one endpoint, so no four-block contraction occurs at this order. The triangle has no slow fermion factor; mixed slow-fast and fast-fast squares have odd fast Majorana number and zero sea compression. These observations establish both the arbitrary-rank multiplicity and the absence of a slow-label residue.

The durable [symbolic checker](check-multiblock-triangle.py) was executed successfully with uv. It verifies the normalized three-color Yukawa selection, resolvent denominator, quartic Wick coefficient, scalar orbital coefficient, orbital Casimir and triangle cancellation. This finite check supports the coefficient calculation; the analytic remainder below is a separate part of the review.

## Complete remainder

The following list exhausts the terms of the physical form for this scalar amplitude times a pointwise fermion unitary.

* The fast oscillator and unrotated center sea cancel exactly at the conditional frequency. The internal scalar form is source (3). Mixed scalar terms with an odd cross degree vanish. Pair radius remainders are \(Cd\,\mathbb E(a_1^2a^2)/R^3\); the residual \(w^2\) orbital term is \(Cd\,w/R^3\).
* Conditional Gaussian differentiation and pure-cross quartic covariance changes cost \(Cd\,\mathbb Ea_1/R^3\). The quartic at constant covariance is exactly source (21); its repeated and distinct endpoint terms give the reviewed pair and triangle coefficients.
* The quadratic scalar orbital metric is a full positive covariance matrix. Define \(B_\Omega t=\Omega^{-1/2}[C_t^{\mathfrak m},\Omega]\Omega^{-1/2}/\sqrt8\). It is \(B_\Omega^*B_\Omega\). Hilbert–Schmidt comparison of these maps controls its trace-norm change, using \(\sum_t\|C_t\|_{\rm HS}^2\le2Nd\). Pairing the inverse-metric difference against the whole positive covariance gives the error \(CK^2d\,\mathbb Ea_1/R^3\). This reasoning does not replace the inverse metric by its diagonal.
* The flat derivatives have disjoint slow-transverse and cross coordinate families. Scalar-operator cross terms vanish because the scalar amplitude is real and logarithmic unitary derivatives are anti-Hermitian. Unitary Duhamel and the quadratic-family commutator bound give exactly source (24); they do not require a small Fock-space norm of \(T\) or \(S\).
* In the quadratic \(S\) energy, replacing the boson covariance costs \(CKd\,\mathbb Ea_1/R^3\). The estimate uses the column families \(B_j,S_j,[F_0,S_j]\) and a row-column inequality with the full covariance difference. Odd \(Y\) terms vanish conditionally. The higher center and Yukawa remainders are \(CKd\,\mathbb Ey^4/R^3=O(CKd/R^5)\).
* The \(T\) fermion expansion has remainder \(Cd\,\mathbb Ea^4/R^3\). The identity \([k_0,t]=-k_{A,\rm f}\) removes the center diameter in this particular expansion; transverse spin parity removes the odd sea expectations. The \(T\)-rotated residual has norm \(Ca^2/R\). Its first \(S\) commutator has zero conditional \(Y\) mean, and its next remainder is \(Cd\,\mathbb E(a^2y^2)/R^3\).
* The \(T\)-change in the cross Yukawa matrix has norm \(Cay/R\), zero undressed mean, and \(S\) cost \(Cd\,\mathbb E(ay^2)/R^2\). The longitudinal \(A_1\) term has zero \(T\)-induced mean by evenness and exact conditional normalization; its subsequent cost is \(Cd\,\mathbb E(a_1y^2)/R^2\). The slow internal Yukawa term commutes with \(T\), has zero undressed Gaussian mean, and has the analogous \(S\) cost. Thus all Yukawa components remain present.
* Finally, source (25) is an exact identity: the imaginary scalar derivative has zero real cross term with the Hermitian dressed charge, including the full real symmetric inverse metric. The coordinate map \(t\mapsto(C_t(A_I+Y_I))_I\) has norm \(C(a+y)\). Its composition with the complete derivative column, and conjugation of the adjoint charge family whose column square is at most \(72N^3\), yield source (26). Difference of squares and the inverse-metric perturbation then give \(Cd\,\mathbb E(a+a_1+y)/R^3+Cd\,\mathbb E(a+y)^2/R^4\).

Here the only use of the maximal center gap in an unremoved fermion Taylor remainder is \(\|k_0\|\le KR\). It contributes \(K\), already covered by the stated \(K^2\). All Gaussian moments in this list are controlled by source (8). With \(R\ge1\), their \(w\)-dependence is bounded by \(C(1+w^2+w^{-4})\). The estimates are uniform quadratic-form estimates in every unit slow-label vector; polarization gives the claimed compression operator norm.

## Regulator and scope

Writing \(p_a=n_a/N\), one has
\(\operatorname{Tr}q^2=NR^2\operatorname{Var}_{p}(a)\le N(K-1)^2R^2/4\).
The cutoff is even, so the center-slow radius cross term vanishes. The slow radius is \(O(N/w)\) and the conditional fast radius is \(O(N/R)\). Fermion rotations preserve this scalar density exactly, proving source (4).

The reviewed theorem is uniform in the positive block ranks at each fixed \(K,R,w\), with an explicit numerical \(CK^2\) estimate on the displayed remainder. It keeps the order of limits intact and adds no vacuum subtraction. It applies to the specified slow Gaussian family; an arbitrary correlated internal state has different derivatives and orbital interference. The Gaussian internal energy remains unchanged, so this result alone establishes neither a stronger low-energy entropy exponent nor the prescribed full-sequence BFSS thermal limit.
