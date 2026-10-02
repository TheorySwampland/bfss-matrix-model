# Noncentral commuting curl heat review

The complete twenty-eight-equation [source](noncentral-commuting-curl-heat.md) passes this independent audit. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [central-gap curl theorem](central-gap-curl-heat.md), [ordered oblique kinetic source](ordered-oblique-block-kinetic.md), and [ordered scalar block source](ordered-scalar-block-energy.md) were read. The [charged heat passage](central-gap-curl-heat-review.md#charged-heat-domination) was also checked directly.

The source proves the stronger bosonic bound \(E_{\rm B}\ge8\operatorname{Tr}\sqrt S\) for arbitrary positive \(e\) and mutually commuting transverse differences. It does not assume \([e,D_j]=0\). The determinant argument, the noncentral fermion gap, all mode multiplicities, the closed charged form, and the exact vanishing of the physical curvature pairing pass. The heat theorem remains a coefficient-frozen statement.

## Curl and normalization

Let \(E=I_8\otimes e\) and \(D=(D_2,\ldots,D_9)^{\mathsf T}\), as in the source. Expanding the actual curl gives

\[
(K_0)_{ij}=\delta_{ij}S-D_jD_i,\qquad
K_0=I_8\otimes S-DD^*,\qquad
K_0D=E^2D.
\tag{1}
\]

The first identity uses Hermiticity; the second uses transverse mutual commutation. For the last identity, its \(i\)th component is \(SD_i-D_iT=e^2D_i\), because \(D_i\) commutes with \(T=\sum_jD_j^2\). This does not commute \(e\) through \(D_i\).

The positive curl expression also gives \(K_0\ge E^2\ge r^2I\). Since \(G\ge I\), the squared frequency matrix is at least \(r^2I\). Its complex dimension is \(8h\); realification doubles every eigenvalue. Thus the physical zero point is \(\operatorname{Tr}_{\mathcal H^8}\Omega\), and there are \(16h\) real oscillator frequencies, all at least \(r\). The physical kinetic and potential coefficients \(1/(2N)\) and \(N/2\) leave those frequencies unchanged.

## Direct determinant order

Use the source's \(A=zI+T\), \(R=zI+S\), and \(U=\sum_jD_jR^{-1}D_j\), with \(z>0\). Taking the adjoint of (1) and keeping the order of every factor gives

\[
zI+GK_0
=I_8\otimes R
+De^{-2}(D^*E^2-e^2D^*).
\tag{2}
\]

Here \(-DD^*=-De^{-2}e^2D^*\) is exact. The rectangular determinant identity reduces the correction to the color space. Its first compressed term is

\[
\begin{aligned}
(D^*E^2)(I_8\otimes R^{-1})D
&=\sum_jD_je^2R^{-1}D_j\\
&=\sum_jD_j(I-AR^{-1})D_j
=T-AU.
\end{aligned}
\tag{3}
\]

Only \([D_j,A]=0\) was used in the final step. The other compressed term is \(e^2U\). Therefore

\[
\det(zI+GK_0)
=\det(R)^8
\det\!\left[e^{-2}(S-RU)\right]
=\frac{\det(R)^8}{\det(e^2)}\det(S-RU).
\tag{4}
\]

This verifies source (6)–(7) without replacing \(RU\) by \(UR\), or replacing \(D_je^2R^{-1}D_j\) by an expression that commutes \(e\) through \(D_j\). Although \(GK_0\) need not be Hermitian, it is similar to the positive squared frequency matrix. The later positive factorization also justifies the determinant sign in (4).

## Averaging and logarithm

Each source Kraus operator is Hermitian, and

\[
L_0^2+\sum_jL_j^2
=zA^{-1}+\sum_jD_j^2A^{-1}
=I.
\tag{5}
\]

Consequently \(\Phi(Z)=\sum_\alpha L_\alpha ZL_\alpha\) is positive, unital, and trace preserving. The strict \(z>0\) removes any issue caused by a zero eigenvalue of \(T\).

Since \(R=A+e^2>A>0\),

\[
0<X=A^{1/2}R^{-1}A^{1/2}<I,\qquad
\Phi(X)=zR^{-1}+U,\qquad
S-RU=R\Phi(I-X).
\tag{6}
\]

For example, strict positivity of \(I-X\) follows by congruence from \(R^{-1}<A^{-1}\). A unital positive map sends a matrix bounded below by a strictly positive scalar to another such matrix, so \(\Phi(I-X)>0\). No commutation of \(R\), \(e\), and \(U\) is needed.

The logarithmic averaging inequality in the source has an elementary finite-dimensional proof. If \(\lambda_j\) and \(\mu_k\) are the input and output eigenvalues of a positive \(Z\), the stated eigenbasis coefficients obey

\[
p_{kj}\ge0,\qquad
\sum_jp_{kj}=1,\qquad
\sum_kp_{kj}=1,\qquad
\mu_k=\sum_jp_{kj}\lambda_j.
\tag{7}
\]

Scalar Jensen in each row, followed by the column sums, proves \(\sum_k\log\mu_k\ge\sum_j\log\lambda_j\). Thus source (11) requires no additional operator-concavity theorem or commutation hypothesis.

Applied to \(I-X\), this gives

\[
\det\Phi(I-X)\ge\det(I-X),\qquad
\det R\,\det(I-X)
=\det R\,\det(I-R^{-1}A)
=\det(e^2).
\tag{8}
\]

The second equality uses the rectangular determinant identity. Combining (4), (6), and (8) proves the source's pointwise determinant comparison for every positive \(z\).

There is also an independent resolvent check of the determinant order. Since \(K_0+zI=I_8\otimes R-DD^*>0\), its Schur complement gives \(I-U>0\). Woodbury inversion gives

\[
D^*(K_0+zI)^{-1}D=U(I-U)^{-1},
\]
\[
\det(zI+K_0^{1/2}GK_0^{1/2})
=\det(R)^8\det(I-U)\,
\frac{\det\!\left(S-zU(I-U)^{-1}\right)}{\det(e^2)}.
\tag{9}
\]

The noncommuting product must be taken in the following order:

\[
\left(S-zU(I-U)^{-1}\right)(I-U)
=S-(S+zI)U
=S-RU.
\tag{10}
\]

Equations (9)–(10) independently reproduce (4). This check does not assume \([S,U]=0\).

## Frequency and fermion

The scalar integral in source (14) has the correct constant:

\[
\frac1\pi\int_0^\infty
\log(1+\lambda/t^2)\,dt=\sqrt\lambda.
\tag{11}
\]

Indeed, differentiating for \(\lambda>0\) gives \(1/(2\sqrt\lambda)\); the integral vanishes as \(\lambda\downarrow0\). Its logarithmic behavior at zero and \(t^{-2}\) tail make it finite. The source compares matrices of the same dimension, divides the determinants by \(z^{8h}\), and then sets \(z=t^2\). Therefore the determinant inequality integrates with the claimed direction and proves \(E_{\rm B}\ge8\operatorname{Tr}\sqrt S\).

The inactive-mode statement is also exact. With \(m\) active transverse components, each remaining component has kinetic metric \(I\), potential matrix \(S\), and no off-diagonal coupling to the active components. It contributes \(\operatorname{Tr}\sqrt S\). The argument with \(m\) in place of eight thus still accounts for every physical fast mode.

For the complete noncentral Dirac operator, the first-gamma anticommutator gives

\[
\{\Gamma^1\otimes I,\mathscr D\}=2I_{16}\otimes e,
\qquad
\lambda\langle v,(\Gamma^1\otimes I)v\rangle
=\langle v,(I_{16}\otimes e)v\rangle\ge r
\tag{12}
\]

on a normalized eigenvector of eigenvalue \(\lambda\). Since the gamma expectation has absolute value at most one, every \(|\lambda|\ge r\). This proves the fermion gap without discarding the commutators \([e,D_j]\).

The transverse commutators vanish, while conjugation by \(\Gamma^1\otimes I\) reverses all remaining terms \(\Gamma^1\Gamma^j\otimes[e,D_j]\) in \(\mathscr D^2\). Averaging therefore gives \(I_{16}\otimes S\). The trace square-root inequality stated in the source proves

\[
\operatorname{Tr}|\mathscr D|
\le16\operatorname{Tr}\sqrt S,\qquad
\epsilon_{\rm f}=-\tfrac12\operatorname{Tr}|\mathscr D|,
\qquad
E_{\rm B}+\epsilon_{\rm f}\ge0.
\tag{13}
\]

The Hilbert--Schmidt proof of that trace inequality is valid for noncommuting positive matrices: the two cross terms in the expanded square both have trace \(\operatorname{Tr}\sqrt Q\), by cyclicity. The common comparison matrix used in the source is strictly positive.

There are \(16h\) complex fast fermion modes. Their normal-order constant is zero because \(\operatorname{Tr}\mathscr D=0\). Filling all negative eigenmodes consequently gives the exact ground energy in (13) and the complete product \(e^{-\beta\epsilon_{\rm f}}\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|})\). No excitation or Cartan coefficient factor is discarded or counted twice.

## Charged closed form

After realification, the coordinate matrices have real entries, so each component of \(DS^{-1}\ell\) is a real linear combination of finite Hermitian charge matrices. It is therefore a Hermitian connection coefficient even if the charge mixes the auxiliary and fast fermion factors.

Woodbury inversion gives both \(G^{-1}=I-DS^{-1}D^*\) and \(G^{-1}De^{-2}=DS^{-1}\). The exact pointwise completion is

\[
\|P_Yf\|^2+\|e^{-1}(\ell f-D^*P_Yf)\|^2
=\|G^{1/2}(P_Y-DS^{-1}\ell)f\|^2
+\|S^{-1/2}\ell f\|^2.
\tag{14}
\]

The residual term is positive as a squared norm, regardless of commutators among entries of \(\ell\).

For \(\mathcal B\) defined in source (21), the position commutator alone gives

\[
\frac1{2N}\mathcal B^*\mathcal B
=\frac1{2N}\Pi^*G\Pi
+\frac N2Y^*K_0Y
-\frac12\operatorname{Tr}_{\mathbb R}\Omega.
\tag{15}
\]

The cross-term trace is \(\operatorname{Tr}_{\mathbb R}(G^{1/2}\Omega G^{-1/2})=\operatorname{Tr}_{\mathbb R}\Omega\). No pair of momentum components is commuted. Combining (13)–(15) verifies source (22), with every term on its right nonnegative.

All background coefficients and charge matrices are constant on the full frozen cross space. The shifted derivative form has the usual oscillator form domain, because the shifts are bounded finite matrices. The positive confining quadratic potential gives compact resolvent, and the bounded fermion matrix preserves the form domain. Thus the compact-core completion extends to the same closed Friedrichs form. The result is not only a formal differential identity.

## Complete heat trace

For the scalar oscillator, each real frequency is at least \(r\), and its exact trace is \(e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}\prod_j(1-e^{-\beta\omega_j})^{-1}\). Equation (13) gives the claimed scalar bound with exponent \(16h\).

For the matrix oscillator \(H_A\), a constant real coordinate change makes the kinetic metric Euclidean. Each one-coordinate Hermitian connection is removed by a unitary exponential. Trotter multiplication with the scalar quadratic potential therefore gives kernel norm domination by the scalar oscillator. At the diagonal, the half-time semigroup identity also gives positivity. Consequently

\[
0\le K_A(\beta;Y,Y)
\le k_0(\beta;Y,Y)I_{\mathcal E}.
\tag{16}
\]

This reasoning does not require different connection matrices to commute. Multiplying this positive operator inequality by the positive finite matrix \(e^{-\beta(I_{\mathcal A}\otimes F_{\rm f})}\) and taking the finite trace is legitimate even when these two matrices do not commute.

Min--max first discards \(\ell^*S^{-1}\ell/(2N)\ge0\). Golden--Thompson then separates \(H_A\) from the bounded fermion matrix, and (16) gives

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

The finite spectral-compression justification cited in the source is valid: the second summand is bounded, the spectral subspaces of \(H_A\) exhaust its oscillator form domain, and min--max bounds the compressed eigenvalues below by oscillator eigenvalues minus a fixed matrix norm. This gives a summable heat majorant. Strong convergence of the bounded finite term and trace-norm convergence of the oscillator heat cutoff pass the Golden--Thompson right side to the limit.

The sole auxiliary multiplicity in (17) is \(\dim\mathcal A\). The entire fast Fock space is already represented by its product of \(16h\) factors. No charge norm, Casimir, or assumption that charge preserves fast occupations enters this estimate.

## Physical curvature

For rectangular differences,

\[
[D_i,D_j]=L_{[B_i^+,B_j^+]}-R_{[B_i^-,B_j^-]}.
\tag{18}
\]

If \(CZ=ZF\) for every rectangular \(Z\), testing matrix units makes \(C\) and \(F\) scalar with the same scalar value. Both matrices in (18) are commutators and individually traceless, so that scalar is zero. This proves both directions of source (27), including blocks of rank one.

On the axial slice \(Y_1=0\), each term of the quadratic curvature pairing vanishes: a term containing the first index has \([Y_1,Y_j]=0\), and a term with two transverse indices has \([B_i,B_j]=0\). Block parity also makes the cubic pairing of the linear cross commutator with the diagonal cross quartic vanish. Thus

\[
\mathcal R_{\rm curv}=0,\qquad
V(B+Y)=V_{\rm int}(B)+V_{\rm lin}(B,Y)+V_Y(Y),
\qquad V_Y\ge0.
\tag{19}
\]

This validates source (28) and identifies \(K_0\) with the actual frozen quadratic form on this slice. It does not set the internal commutators \([B_1,B_j]\) to zero.

## Equation audit

| Source equation | Verdict and decisive check |
| --- | --- |
| (1)–(4) | Pass: only transverse mutual commutation is assumed; the curl order, \(K_0D=E^2D\), real mode count, and bosonic gap are exact. |
| (5)–(7) | Pass: the rectangular determinant reduction retains every noncommuting factor in its required order. |
| (8)–(12) | Pass: Hermitian Kraus operators, unitality, trace preservation, strict positivity, doubly stochastic eigenvalue weights, and determinant normalization. |
| (13)–(15) | Pass: pointwise determinant comparison, square-root integral constant, equal dimensions, and every inactive transverse mode. |
| (16)–(19) | Pass: the noncentral anticommutator gap, the retained \([e,D_j]\) terms, exact fermion minimum, and complete excitation product. |
| (20)–(22) | Pass: oscillator form domain, exact \(e^{-2}\) kinetic coefficient, positive charge remainder, and annihilation identity without charge commutativity. |
| (23)–(26) | Pass: scalar and full Fock heat traces, positive diagonal-kernel domination, bounded-perturbation trace limit, and the sole auxiliary dimension factor. |
| (27)–(28) | Pass: rectangular commutation equivalence and exact curvature cancellation on \(Y_1=0\). |

No mathematical correction to the source was required. The commuting-transverse theorem includes arbitrary noncentral first differences and every fast excitation, but remains a fixed-background result. Exact transverse commutation need not define an open block domain; the moving kinetic term, cross-coordinate Yukawa mixing, and derivatives of the oscillator coefficients remain outside the comparison. No live child heat theorem or prescribed BFSS thermal limit is inferred.
