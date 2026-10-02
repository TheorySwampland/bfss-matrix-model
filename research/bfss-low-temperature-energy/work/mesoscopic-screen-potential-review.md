# Mesoscopic screen potential review

This is an independent full-source review of [Mesoscopic screen potential](mesoscopic-screen-potential.md), including all seventeen numbered equations, the exact normalized-state comparison, the original-corner energy assumption, and the final scale statement. The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, and common-precision construction in [Mesoscopic screen cutoff](mesoscopic-screen-cutoff.md) were read. The normalization and earlier block calculation were also checked against [Block charge recovery](block-charge-recovery.md).

The verdict is **pass**, with the input corner marginal and the identity action on the original corner fermion factor stated explicitly. The result controls only the multiplication part of the complete physical Hamiltonian. It provides no bound for a derivative of the cutoff, moving carrier, Gram normalization, or geometric embedding.

## Block expansion

Equations (1)–(2) use the physical tracelessness constraint correctly. Since the original corner matrices are traceless, the upper scalar shift must be \(u_I=-\operatorname{Tr}C_I/n\), even when the bottom block contains its own scalar center. Consequently \(|u_I|\le qb/n\). No independence or commutativity between the blocks is required.

For equations (6)–(8), independently expanding each commutator gives diagonal blocks
\[
[A'_I,A'_J]+Z_IZ_J^*-Z_JZ_I^*,
\qquad
[C_I,C_J]+Z_I^*Z_J-Z_J^*Z_I,
\]
and upper-right block
\[
A'_IZ_J-A'_JZ_I+Z_IC_J-Z_JC_I.
\]
The lower-left block is the negative adjoint of the upper-right block. Thus its squared Hilbert–Schmidt norm has a factor two. Applying the prescribed quartic coefficient \(M/4\) to the ordered-pair sum gives exactly equation (7).

For the upper diagonal interference, cyclicity of trace gives
\[
\sum_{I,J}\operatorname{Re}
\langle[A'_I,A'_J],Z_IZ_J^*-Z_JZ_I^*\rangle_{\rm HS}
=
2\left\|\sum_I A'_IZ_I\right\|_{\rm HS}^2
-2\sum_{I,J}\operatorname{Re}
\langle A'_IZ_J,A'_JZ_I\rangle_{\rm HS}.
\]
The first term is at most \(18U_{A'}\), and the absolute value of the second term is at most \(2U_{A'}\). The same argument with the rectangular matrices \(Z_I^*\) and Hermitian matrices \(C_I\) gives \(20U_C\) for the lower block. This calculation is valid for noncommuting matrices and for diagonal blocks with nonzero trace.

The two separate groups in the off-diagonal expression have ordered-pair squared-norm sums at most \(4U_{A'}\) and \(4U_C\). The two-term square inequality therefore bounds the last line of equation (7) by \(4M(U_{A'}+U_C)\). The diagonal interference costs at most \(10M(U_{A'}+U_C)\). Their sum is \(14M(U_{A'}+U_C)\), so the displayed \(16M\) allowance in equation (8) is valid. Scalar shifts commute with every upper block, giving the exact factor \(V_M(A')=(M/n)V_n(A)\), with no enlargement of this term.

Equation (9) follows from the separate block support, rather than from a stronger unassumed concatenated support:
\[
\sum_J Z_JZ_J^*\le9a^2 1_n,
\qquad
\mathcal R_Z\le9qa^2.
\]
In particular,
\[
U_{A'}
=\operatorname{Tr}\!\left[
\left(\sum_I(A'_I)^2\right)
\left(\sum_JZ_JZ_J^*\right)\right]
\le9a^2\sum_I\operatorname{Tr}(A'_I)^2.
\]
The trace of the linear scalar-shift term vanishes. The remaining shift term is at most \(9q^2b^2/n\), as stated. Also \(U_C\le9b^2\mathcal R_Z\le81qa^2b^2\). Therefore the mixed allowance is at most
\[
144Ma^2R_A^2
+1296M\left(\frac{q^2}{n}+q\right)a^2b^2
\le144Ma^2R_A^2+2592Mqa^2b^2.
\]

The spectator estimate uses thirty-six unordered pairs and \(\|[C_I,C_J]\|_{\rm HS}^2\le4qb^4\), yielding \(72Mqb^4\). For equation (10), the ordered-pair estimate gives
\[
\frac M4\sum_{I,J}\|[Y_I,Y_J]\|_{\rm HS}^2
\le Ma^2\sum_{I,J}\|Y_J\|_{\rm HS}^2
=18Ma^2\mathcal R_Z
\le162Mqa^4.
\]
Keeping the vanishing diagonal pairs would permit an improvement of this constant, but is unnecessary. These calculations prove equation (3) with every displayed coefficient.

## Mass and complete fermion operator

The radius identity in equation (11) is exact: the two off-diagonal entries contribute \(2\mathcal R_Z\), and the scalar upper shift is orthogonal in trace to \(A_I\). The bounds
\[
n|u|^2\le9q^2b^2/n,\qquad
\sum_I\operatorname{Tr}C_I^2\le9qb^2,\qquad
2\mathcal R_Z\le18qa^2
\]
give the stated \(18q(a^2+b^2)\) remainder when \(q\le n\). Multiplication by \(Mm^2/2\) proves equation (4), with the exact factor \(M/n\) on the original corner mass.

For equation (12), reduce the real antisymmetric one-body matrix into two-dimensional blocks. With Majoranas normalized by \(\{\gamma_a,\gamma_b\}=2\delta_{ab}\), each block contributes its singular value divided by two to the maximum absolute Fock energy. Since each singular value appears twice in \(\operatorname{tr}|ih|\), this gives the factor \(1/4\). For a single Hermitian color matrix \(W_I\), its adjoint eigenvalues are the pair differences of its eigenvalues. Their absolute sum is at most \(2M\|W_I\|_1\). The sixteen spin components and the factor \(1/4\) therefore give \(8M\|W_I\|_1\), and the triangle inequality gives equation (12).

The adjoint action of \(\operatorname{diag}(A_I,0)\) preserves the internal corner, cross, and remaining color summands. Its remaining-color action is zero. The cross real color space has dimension \(2nq\); including spin gives dimension \(32nq\). Spin trace orthogonality and \(\operatorname{Tr}A_I=0\) give the squared Hilbert–Schmidt norm \(32qR_A^2\) of this one-body block. The trace-norm Cauchy inequality, followed by the factor \(1/4\), proves the allowance \(8q\sqrt n\,R_A\).

For the two remaining tuples,
\[
\|\operatorname{diag}(u_I1_n,C_I)\|_1
\le n|u_I|+qb\le2qb,\qquad
\left\|\begin{pmatrix}0&Z_I\\Z_I^*&0\end{pmatrix}\right\|_1
=2\|Z_I\|_1\le2qa.
\]
Equation (12) and the nine species therefore give \(144Mq(a+b)\). This proves equation (5) on the whole physical fermion Fock space. No fermion parity, gauge-charge sector, product-state condition, or zero-expectation assertion is used. An additional independent calculation of this fermion normalization gave the same constants.

## Exact normalized state

Equations (13)–(14) use the common full-normal construction in equations (20)–(25) of the cutoff source. Its reference coordinates include all \(16nq+8(q^2-1)+9\) real normal directions. The cross physical metric is twice the rectangular Hilbert–Schmidt metric, so the common physical Gaussian restricts to the claimed cross Gaussian. The full cutoff controls each cross block by compression; no concatenated cross-norm assumption is introduced into the potential proof.

The normalization is a single operator Gram on the whole retained screen space. Its exact isometry identity gives a multiplication intertwining identity after tensoring with the original corner fermion factor. Explicitly, for \(\widehat{\mathcal I}_A=1_{\mathcal F_n}\otimes\mathcal I_A\),
\[
\widehat{\mathcal I}_A^*
\bigl(B(A)\otimes1\bigr)
\widehat{\mathcal I}_A
=B(A)\otimes1.
\]
Here \(B(A)\) acts on the original corner fermions. The corner Yukawa operator is even in the Majoranas, so it acts in precisely this tensor form also under the graded fermion factorization. The Gram can depend on \(A\) and act nontrivially on the screen carrier; neither fact changes this identity.

The statement remains valid for arbitrary correlations with the screen and external factors. It preserves the diagonal position/fermion marginal, without claiming preservation of off-diagonal corner density kernels or kinetic energy. The paired reference state must have the prescribed corner marginal \(\rho_A\), as supplied by the stated singlet-pair construction, for the later comparison with \(\rho_A\) to follow. A general isometry which also acts on original corner fermions would require a separate intertwining proof.

The tube half-density factors cancel the corresponding measure in a multiplication expectation, while the color-orbit lift conjugates the physical coordinates and fermions together. Gauge invariance therefore preserves the complete multiplication energy. This does not control derivatives of those factors. Bounded truncation justifies positive unbounded multiplication expectations; the stated radial support directly bounds the original corner Yukawa.

## Physical support and scale

Equation (15) includes the scaled spectator, trace-compensating translation, and full normal bottom block. Compression of the normal support gives \(\|Y_{BB,I}\|_{\rm op}\le a\), and \(|t_I|\le T_0\Lambda\), so \(b=(B_0+T_0)\Lambda+a\) is valid. The top normal block is scalar, and total tracelessness fixes its total shift as in equation (1). No center or spectator normal coordinate is omitted.

The positive corner-energy allowance in equation (16) follows independently from
\[
\|F_n(A)\|
\le8n\sum_I\|A_I\|_1
\le24n\sqrt n\,R_A
\le24\sqrt K\,n^2.
\]
Since \(T_n,V_n,\mathsf M_{n,m}\) are positive, the input energy bound gives
\(\langle V_n+\mathsf M_{n,m}\rangle\le(E_0+24\sqrt K)n^2\).
The rank-factor error is exactly \(q/n\) times this positive corner expectation. Applying equations (3)–(5), the radial support, and the exact corner marginal yields every term of equation (16).

For equation (17), \(a^2\le C_0\kappa^2\Lambda^2q/n\), \(q\le n\), and \(\kappa\le1\) imply \(a,b\le C\Lambda\). The apparently larger mixed term satisfies
\[
144KMna^2\le144KC_0\kappa^2\Lambda^2Mq
\le288KC_0\Lambda^2nq.
\]
All other allowances have the form \(nq\) times a polynomial in \(\Lambda\) of degree at most four, with fixed mass and support constants. Since \(\Lambda\ge1\), their sum is at most \(C\Lambda^4nq\). Consequently fixed \(A_0,\Lambda,\kappa\) and \(q^2\le A_0n\) give a multiplication-energy error \(o(n^2)\). This conclusion does not require changing the normalized cutoff state, replacing its moments by uncut Gaussian moments, or introducing independence.

The full kinetic comparison, exact physical recovery with the required coefficient, and prescribed thermal limits remain open. None follows from this multiplication-energy estimate.
