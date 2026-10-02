# Central-gap curl heat review

The complete [central-gap curl heat source](central-gap-curl-heat.md), including all thirty-three numbered equations, passes this independent audit. A finite Clifford average and a trace monotonicity argument prove the principal comparison for a central gap and eight arbitrary Hermitian transverse operators. A Hermitian linearization gives a stronger bosonic bound when at most two transverse operators are active. All bosonic and fermionic excitation frequencies are at least the central gap. The charged heat bound remains valid when the finite orbital charge mixes the auxiliary and fast fermion spaces.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and relevant exact identities in the [oblique kinetic source](ordered-oblique-block-kinetic.md) were read. The distinction between the positive linear-commutator square and the actual quadratic Hessian was checked against [ordered scalar block energy](ordered-scalar-block-energy.md). This review concerns the stated frozen operator; it does not add a live or full-Hessian conclusion.

## Quadratic normalization

Let the complex color space have dimension \(h\), let \(D_1=rI\), and allow every transverse \(D_2,\ldots,D_9\) to be Hermitian and arbitrary. Expanding the linear-commutator square gives the axial entry \((K_0)_{ij}=\delta_{ij}S-D_jD_i\). The ordering is correct: the coefficient of \(Y_j\) in the \(i\)th component contains \(-D_jD_iY_j\). In particular,

\[
K_0\ge r^2I,\qquad
G=I+r^{-2}DD^*\ge I,\qquad
G^{1/2}K_0G^{1/2}\ge r^2G\ge r^2I.
\tag{1}
\]

Thus every eigenvalue of \(\Omega\) is at least \(r\). Realification doubles its complex multiplicity, so the physical bosonic zero point is \(\frac12\operatorname{Tr}_{\mathbb R}\Omega=\operatorname{Tr}_{\mathcal H^8}\Omega\). There are \(16h\) real bosonic coordinates. The mass coefficient \(N\) cancels between the kinetic and quadratic potential terms when computing frequencies.

## Clifford average

Choose a real orthogonal spin basis with \(\Gamma^1=\operatorname{diag}(I_8,-I_8)\). The other eight gamma matrices then have the form \(\begin{pmatrix}0&c_a\\c_a^{\mathsf T}&0\end{pmatrix}\). The Clifford identities give both left and right orthogonality relations for these real matrices. For each standard spin basis vector \(e_s\), the matrix \(U_s\) whose columns are \(c_a e_s\) is orthogonal. Consequently

\[
\Phi(X)=\frac18\sum_{s=1}^8
(U_s^{\mathsf T}\otimes I)X(U_s\otimes I)
\tag{2}
\]

is a unital trace-preserving average on the \(8h\)-dimensional space. This is an exact average of eight orthogonal conjugations.

The required trace identity is

\[
\frac18\operatorname{Tr}(c_a^{\mathsf T}c_i c_j^{\mathsf T}c_b)
=\delta_{ai}\delta_{jb}-\delta_{aj}\delta_{ib}
+\delta_{ab}\delta_{ij}.
\tag{3}
\]

The unnormalized lower chiral trace is eight times the displayed delta combination. The ordinary sixteen-dimensional four-gamma trace is sixteen times that combination. Their additional chiral term contains \(\Gamma^1\) and has zero trace: conjugation by a transverse gamma whose index is absent from the four factors changes its sign. Such an index always exists, also when some displayed indices coincide.

Put \(A_a=D_{a+1}\), \(F=\sum_a c_a\otimes A_a\), and \(Q=DD^*\). Substituting the trace identity gives, entry by entry,

\[
\Phi(r^2I+FF^*)_{ab}
=\delta_{ab}\left(r^2I+\sum_i A_i^2\right)
+A_aA_b-A_bA_a
=(K_0+Q)_{ab}.
\tag{4}
\]

The order and sign match the positive linear-commutator square. The identity would not give the actual full Hessian with its additional curvature pairing.

The central gap makes \(\mathscr D=\begin{pmatrix}rI&F\\F^*&-rI\end{pmatrix}\). Its square is block diagonal, and \(FF^*,F^*F\) have the same eigenvalues with multiplicity. Source (8) follows by expanding a Hilbert--Schmidt square, without requiring its two positive arguments to commute. Apply it to each conjugate of \(X=r^2I+FF^*\), with the common positive matrix \(R=\sqrt{\Phi(X)}\), and average. Trace invariance makes the left side unchanged, while the averaged right side is exactly \(\operatorname{Tr}\sqrt{\Phi(X)}\). Thus

\[
\frac12\operatorname{Tr}|\mathscr D|
=\operatorname{Tr}\sqrt{r^2I+FF^*}
\le\operatorname{Tr}\sqrt{K_0+Q}.
\tag{5}
\]

This verifies source (4)–(9), including the normalization of the finite average.

## Trace monotonicity

The second ingredient holds for any positive \(K\ge r^2I\), \(Q\ge0\). Write \(K=r^2A^2\), \(Q=r^2B\), so \(A\ge I\), \(B\ge0\). Define

\[
A_t=I+t(A-I),\qquad
M_t=A^2+A_tBA_t,\qquad
C_t=(A-I)A_t^{-1}\ge0.
\tag{6}
\]

The matrix \(C_t\) commutes with \(A\). Differentiating under the trace and using cyclicity gives

\[
\frac{d}{dt}\operatorname{Tr}\sqrt{M_t}
=\operatorname{Tr}C_t
\left(\sqrt{M_t}-A M_t^{-1/2}A\right)\ge0.
\tag{7}
\]

The sign does not require \(A\) to commute with \(M_t\). Since \(M_t\ge A^2\), square-root monotonicity and inverse monotonicity give \(A\le\sqrt{M_t}\) and \(M_t^{-1/2}\le A^{-1}\). Congruence then gives \(A M_t^{-1/2}A\le A\le\sqrt{M_t}\). The product of this positive difference with \(C_t\ge0\) has nonnegative trace.

At the endpoints, \(M_0=A^2+B\) and \(M_1=A(I+B)A\). Multiplying by \(r\) and using equality of the squared singular-value spectra proves

\[
\operatorname{Tr}\sqrt{K+Q}
\le\operatorname{Tr}\sqrt{K^{1/2}(I+Q/r^2)K^{1/2}}.
\tag{8}
\]

Taking \(K=K_0\), the right side is \(E_{\rm B}\). Together with the preceding Clifford average this verifies source (10)–(13) for all eight arbitrary transverse operators. No stronger operator-order inequality between the two endpoint matrices is asserted or needed.

## Hermitian linearization

For the separate stronger statement, now assume only \(D_2=a,D_3=b\) are nonzero among the transverse operators. The six inactive spatial components have zero coupling to the active components and frequency \(S^{1/2}\), directly from \(G,K_0\).

Set \(d=(a,b)^{\mathsf T}\), \(M=r^2I+dd^*\), and \(J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}\). Direct multiplication gives

\[
JMJ^*
=\begin{pmatrix}r^2I+b^2&-ba\\-ab&r^2I+a^2\end{pmatrix}
=K_{0,2},\qquad
G_2=M/r^2.
\tag{9}
\]

Since \(J^*=-J\), the matrix \(H_1=iM^{1/2}JM^{1/2}/r\) is Hermitian. Its square is exactly \(G_2^{1/2}K_{0,2}G_2^{1/2}\), with no commutation assumption. Consequently its trace norm is the active bosonic frequency trace.

The characteristic-polynomial sign can be checked independently. For \(A_\lambda=\lambda I-irJ\),

\[
A_\lambda^{-1}=\frac{\lambda I+irJ}{\lambda^2-r^2},\qquad
d^*Jd=[a,b],\qquad d^*d=a^2+b^2,
\]
\[
d^*A_\lambda^{-1}\frac{iJ}{r}d
=\frac{(i\lambda/r)[a,b]+a^2+b^2}{\lambda^2-r^2}.
\tag{10}
\]

The determinant lemma therefore gives

\[
\det(\lambda I-H_1)
=\det\left(\lambda^2I-\frac{i\lambda}{r}[a,b]-S\right).
\tag{11}
\]

The same polynomial follows from the lower-right Schur complement of
\(H_2=\begin{pmatrix}i[a,b]/r&S^{1/2}\\S^{1/2}&0\end{pmatrix}\).
Both calculations extend to their initially excluded values of \(\lambda\) by polynomial identity. No invertibility of \([a,b]\), \(a\), or \(b\) is needed. Both matrices are Hermitian and have the same characteristic polynomial, so they have the same eigenvalues with multiplicity and the same trace norm.

For the unitary involution \(Z=\operatorname{diag}(I,-I)\),

\[
\|H_1\|_1=\|H_2\|_1
\ge\frac12\|H_2-ZH_2Z\|_1
=2\operatorname{Tr}S^{1/2}.
\tag{12}
\]

Adding the six inactive components proves \(E_{\rm B}\ge8\operatorname{Tr}S^{1/2}\). This is an exact finite-dimensional argument. In particular, the conclusion uses neither a numerical experiment nor a small-commutator expansion.

## Fermion factor

Return to arbitrary eight transverse operators. The central-gap Clifford identity gives

\[
\mathscr D^2
=r^2I+\left(\sum_{j=2}^9\Gamma^j\otimes D_j\right)^2
\ge r^2I.
\tag{13}
\]

Thus every one-particle excitation has absolute frequency at least \(r\). Independently, applying source (8) to \(X=\mathscr D^2\) and \(R=I_{16}\otimes S^{1/2}\) gives \(\operatorname{Tr}|\mathscr D|\le16\operatorname{Tr}\sqrt S\), since every off-diagonal Clifford-curvature term has zero spin trace. The general cancellation follows from source (13), not from extending the stronger two-direction bosonic estimate to all eight directions.

The spin trace gives \(\operatorname{Tr}\mathscr D=0\). On the exterior algebra of its \(16h\) one-particle modes, filling the negative modes consequently gives \(\epsilon_{\rm f}=-\frac12\operatorname{Tr}|\mathscr D|\), with no further constant. The full fast fermion trace is

\[
\operatorname{Tr}_{\mathcal F_{\rm f}}e^{-\beta F_{\rm f}}
=e^{-\beta\epsilon_{\rm f}}
\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|}).
\tag{14}
\]

Together with the \(16h\) real bosonic modes and their frequencies \(\omega_j\ge r\), this verifies the multiplicities in source (23)–(25), (30), and (33). The zero-point comparison gives \(E_{\rm B}+\epsilon_{\rm f}\ge0\) for the entire general central-gap class.

## Charged positive form

Keep an arbitrary finite coefficient space \(\mathcal E=\mathcal A\otimes\mathcal F_{\rm f}\). All entries of \(\ell\) are Hermitian, but they need not commute with one another or preserve the two factors. The exact completion is a pointwise square identity in these coefficient vectors:

\[
\|P_Yf\|^2+r^{-2}\|\ell f-D^*P_Yf\|^2
=\|G^{1/2}(P_Y-DS^{-1}\ell)f\|^2
+\|S^{-1/2}\ell f\|^2.
\tag{15}
\]

The matrices \(D,S,G\) act on the real coordinate indices and commute with scalar multiplication by \(Y\). Therefore \([\Pi_i,Y_j]=-i\delta_{ij}I\) remains exact. Summing the individual annihilation squares uses these position commutators only; no momentum-pair commutator enters. This proves source (28), including its zero-point term and positive constant orbital matrix.

All four terms in that identity are nonnegative. Mixing the auxiliary and fermion spaces through \(\ell\) does not change the argument: the final fermion excitation term is a positive operator on the whole coefficient space, and no commutation with the annihilation term is used.

The oscillator form has the usual domain with one square-integrable derivative and square-integrable linear coordinate multiplication. Constant finite shifts do not change that domain. The bounded fermion matrix is a form-bounded perturbation there, and the positive confining quadratic potential gives compact resolvent. The compact smooth core, the completed expression, and their closed forms therefore define the same operator.

## Charged heat domination

Writing \(H_A\) for the covariant oscillator and \(C_\ell=\ell^*S^{-1}\ell/(2N)\), one has
\(H_{\rm fr}=H_A+C_\ell+I_{\mathcal A}\otimes F_{\rm f}\), with \(C_\ell\ge0\).
Min--max permits discarding \(C_\ell\) for an upper heat-trace bound. This step does not use operator monotonicity of the exponential.

For the remaining covariant oscillator, a constant real coordinate change reduces the kinetic metric to the Euclidean one. Each one-dimensional constant Hermitian connection has a scalar Gaussian heat kernel multiplied by a unitary matrix. Trotter products and scalar-potential multiplication bound the norm of the full matrix kernel by the corresponding scalar oscillator kernel, even when the different connection matrices do not commute. The diagonal kernel is positive by the half-time semigroup identity. Hence

\[
0\le K_A(\beta;Y,Y)\le k_0(\beta;Y,Y)I_{\mathcal E}.
\tag{16}
\]

All coefficients are smooth, the connection matrices are finite and constant, and the scalar potential is a confining quadratic. The kernels and their diagonal traces used here are therefore the ordinary oscillator-type heat kernels. The same domination also proves trace class without a bound on the norms of the connection matrices.

Golden--Thompson applies to \(H_A\) and the bounded finite matrix \(I_{\mathcal A}\otimes F_{\rm f}\). One way to justify the infinite-dimensional step is to compress to the increasing spectral subspaces of \(H_A\). The bounded second summand converges strongly after compression, the Galerkin forms converge on the oscillator form core, and their eigenvalues are bounded below by those of \(H_A\) minus the fixed matrix norm. Trace convergence follows from the oscillator heat majorant. The finite-dimensional Golden--Thompson inequalities then pass to the displayed limit.

Multiply (16) by the positive matrix \(e^{-\beta(I_{\mathcal A}\otimes F_{\rm f})}\), take its finite trace, and integrate. No commutation with \(K_A\) is required. This gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\rm fr}}
&\le(\dim\mathcal A)e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\frac{\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|})}
{\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})}\\
&\le(\dim\mathcal A)\coth(\beta r/2)^{16h}.
\end{aligned}
\tag{17}
\]

The dimension factor is exactly \(\dim\mathcal A\). The fast Fock dimension has already been counted by the product in (14); multiplying by it a second time would be incorrect. Source (31) retains arbitrary finite charge without any charge-norm or Casimir factor. Its scalar counterpart has \((1-e^{-\beta r})^{-16h}\), because the fermions there enter only through their minimum.

## Scope

Source (1)–(13) prove the general central-gap trace comparison; (14)–(22) give the stronger two-direction statement; (23)–(25) prove the complete fermion factor; (26)–(28) give the charged closed form; and (29)–(33) establish the scalar and full charged heat bounds. All thirty-three equations pass. A separate independent full read also verified the charged heat argument, including arbitrary mixing of the coefficient factors.

The main theorem allows all eight transverse operators to be arbitrary. The stronger bound \(E_{\rm B}\ge8\operatorname{Tr}\sqrt S\) retains its separate two-direction hypothesis, including cases reduced to that form by a fixed transverse orthogonal rotation. The trace interpolation does not cover a noncentral first difference. The full signed curvature pairing and the live derivative \(C_Y^*P_B\) are absent from the operator being bounded. Neither the trace inequality nor the charge-uniform heat estimate supplies their control. The source correctly leaves the complete live child comparison and every prescribed thermal limit unresolved.
