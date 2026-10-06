# Complete block squeeze check

This independent calculation addresses the squeeze and connection part of the [complete block charge task](complete-block-charge-task18.md). It uses the [entry](../ENTRY.md), [problem](../input/problem.md), and the actual residual group, axial base, and fixed fast cap of the [complete block axial theorem](../work/complete-block-axial-heat.md). The coefficient-one form obstruction below concerns that theorem's reduced comparison operator after squeezing; it is not a counterexample to the original physical Hamiltonian or to every possible projected heat comparison.

## Result

The actual positive Sylvester family admits a smooth, residual-equivariant squeeze without an axial upper bound. Its connection has the full bosonic Fock estimate

\[
\sum_h\|\mathcal A_h\psi\|^2
\le\frac{27N}{4r^2}\langle Q_b^2\rangle_\psi
+\frac{3NM}{8r^2}\|\psi\|^2,
\qquad M=8d_f.
\tag{1}
\]

The exact vacuum expression and its bound are given in (13). The estimate includes arbitrary occupation superpositions. It may use the total boson-plus-fermion number in place of \(Q_b\), since the connection acts only on bosons.

An actual compact-core residual-singlet family makes the mixed slow derivative arbitrarily negative relative to the flat slow kinetic form. Thus this connection cannot be removed by a coefficient-one form inequality with any fixed occupation-only error. The projected heat calculation in (17) retains the precise additional factor that would have to be controlled. A sufficient separate-commutation condition gives the exact charged sum (19), but does not hold for general internal axial matrices.

## Sylvester derivative

Put \(\mathfrak s=\bigoplus_a\operatorname{Herm}(n_a)\cap\{\operatorname{Tr}=0\}\), and let \(\mathfrak f\) be the real cross-color space, of dimension \(d_f=N^2-\sum_a n_a^2\). On the complex pair \(a<b\), viewed with its physical real Hilbert–Schmidt metric, write

\[
\Omega_{ab}(B)Z=ZB_1^b-B_1^aZ>rZ,
\qquad S=\sqrt\Omega,
\qquad H_h=D_h\Omega,
\qquad X_h=D_hS.
\tag{2}
\]

Here \(h\) ranges over a real orthonormal basis of the axial slow algebra \(\mathfrak s\); every other slow derivative of \(S\) is zero. The matrices \(H_h\) and \(X_h\) are real self-adjoint. Functional calculus, including at internal spectral collisions, gives

\[
SX_h+X_hS=H_h,
\qquad
X_h=\int_0^\infty e^{-tS}H_he^{-tS}\,dt,
\qquad
E_h=X_hS^{-1}.
\tag{3}
\]

The common trace direction omitted from \(\mathfrak s\) has zero derivative. Completeness of a full Hermitian basis in each block therefore gives, exactly on each cross pair,

\[
\sum_hH_h^2=(n_a+n_b)I_{ab}\le NI_{ab}.
\tag{4}
\]

For example, the right-multiplication contribution is \(n_bI\), the left-multiplication contribution is \(n_aI\), and the block basis vectors are independent before removal of the null common trace. Minkowski's inequality for operator rows and columns in (3), with \(S\ge\sqrt r\), yields

\[
\left\|\sum_hE_h^*E_h\right\|^{1/2},\quad
\left\|\sum_hE_hE_h^*\right\|^{1/2}
\le\sqrt N\int_0^\infty
e^{-2t\sqrt r}r^{-1/2}\,dt
=\frac{\sqrt N}{2r}.
\tag{5}
\]

These estimates are on the actual full slow metric, including relative centers. They require only the lower gap.

There is a stronger estimate on the map indexed by \(h\), which is needed to avoid an unnecessary \(d_fQ_b\) term. Let \(F_h=\operatorname{sym}E_h\). The Sylvester equation gives the exact simplification

\[
F_h=\frac12S^{-1}H_hS^{-1},
\qquad
\|H_h\|_{\mathrm{HS}(\mathfrak f)}^2
\le2N\|h\|_{\mathrm{HS}}^2.
\tag{6}
\]

For the second assertion, diagonalize the individual blocks of \(h\). Its left side is the sum of \((\eta_j-\eta_i)^2\) over cross ordered indices, and is bounded by the sum over all ordered indices. Because \(\operatorname{Tr}h=0\), that full sum is exactly \(2N\operatorname{Tr}h^2\). The same computation proves the statement for every linear combination of the basis vectors, rather than only for each basis vector separately.

Lift all matrices to the eight-species one-particle space \(W=\mathbb R^8\otimes\mathfrak f\), of dimension \(M=8d_f\), and retain the same letters for the lifts. Equations (5)–(6) imply

\[
\alpha=\frac N{4r^2},\qquad
C_F=\sum_hF_h^2,\qquad
C_K=\sum_hK_h^*K_h,\qquad K_h=\operatorname{skew}E_h,
\qquad C_F+C_K\le\alpha I_W,
\qquad
\|h\mapsto F_h\|_{\mathfrak s\to\mathrm{HS}(W)}^2
\le g^2:=\frac{4N}{r^2}=16\alpha.
\tag{7}
\]

Indeed \(C_F+C_K=\frac12\sum_h(E_h^*E_h+E_hE_h^*)\). The factor eight in the last estimate comes from the eight species, rather than from a sum over slow directions.

## Full Fock estimate

Let \(A=S/\sqrt r\) on color space and use its eightfold lift in the following unitary:

\[
(U_Bf)(z)=\det(A^{\oplus8})^{-1/2}
f((A^{\oplus8})^{-1}z),
\qquad
U_B\partial_hU_B^{-1}
=\partial_h+\mathcal A_h,
\qquad
\mathcal A_h=(E_hz)\cdot\nabla_z+\frac12\operatorname{Tr}_W E_h.
\tag{8}
\]

The determinant exponent and sign follow by differentiating \(U_B^{-1}\) at fixed original fast coordinate. This unitary sends the oscillator vacuum with precision \(N\Omega\) to the one with precision \(NrI\). On the full Euclidean fast fiber, \(\mathcal A_h\) is essentially skew-adjoint on \(C_c^\infty\). On the compact core inside a bounded transformed cap its restriction is only asserted to be skew-symmetric. For the fixed-frequency creation and annihilation operators
\(a_i=(\sqrt{Nr}\,z_i+(Nr)^{-1/2}\partial_{z_i})/\sqrt2\), one obtains

\[
Q_b=\sum_i a_i^\dagger a_i,\qquad
P_h=\sum_{i,j}(F_h)_{ij}a_i a_j,
\qquad
\mathcal A_h=\frac12(P_h-P_h^\dagger)-d\Gamma(K_h).
\tag{9}
\]

In particular, omitting the skew part of \(E_h\) would omit a number-preserving connection term. The coefficient-map estimate (7), applied to the Hilbert-valued array \((a_i a_j\psi)_{ij}\), gives

\[
\begin{split}
\sum_h\|P_h\psi\|^2
&\le g^2\langle Q_b(Q_b-1)\rangle_\psi,\\
\sum_h\|P_h^\dagger\psi\|^2
&\le g^2\langle Q_b(Q_b-1)\rangle_\psi
+4\alpha\langle Q_b\rangle_\psi
+2M\alpha\|\psi\|^2,\\
\sum_h\|d\Gamma(K_h)\psi\|^2
&\le\alpha\langle Q_b^2\rangle_\psi.
\end{split}
\tag{10}
\]

The second line uses \([P_h,P_h^\dagger]=4d\Gamma(F_h^2)+2\operatorname{Tr}F_h^2\). The last line follows by writing \(d\Gamma(K_h)\) as a sum over the \(q\) one-particle slots and applying Cauchy–Schwarz, giving \(q\,d\Gamma(C_K)\) on the \(q\)-particle sector. The coefficient-map norm remains the same after complexification and tensoring with a Hilbert space. Orthogonal outputs from distinct number sectors justify all three inequalities for arbitrary finite-particle superpositions.

Three-way Cauchy–Schwarz in (9) now gives

\[
\begin{split}
\sum_h\|\mathcal A_h\psi\|^2
&\le3\alpha\langle Q_b^2+Q_b\rangle_\psi
+\frac32g^2\langle Q_b(Q_b-1)\rangle_\psi
+\frac32M\alpha\|\psi\|^2\\
&\le\alpha\left\langle
27Q_b^2-21Q_b+\frac32M\right\rangle_\psi.
\end{split}
\tag{11}
\]

Dropping the negative linear term proves (1). Finite-particle approximation extends the operator column continuously from \(D(Q_b)\) with its graph norm to \(\bigoplus_h\mathscr F_b\). The same estimate holds on \(D(Q_b)\) tensored with every slow and fast fermion state. It makes no fermion vacuum restriction.

For comparison, row and column bounds alone give the valid but weaker estimate

\[
\sum_h\|\mathcal A_h\psi\|^2
\le2\alpha\langle Q_b^2+M(Q_b+1)\rangle_\psi.
\tag{12}
\]

To verify (12) without the coefficient-map hypothesis, use the annihilation row \((w_i)_i\mapsto\sum_i a_iw_i\). For \(q\ge2\), its squared norm from the column of \((q-1)\)-particle spaces to the \((q-2)\)-particle space is \(q+M-2\). Hence \(\sum_h\|P_h\psi_q\|^2\le(q+M-2)\langle d\Gamma(C_F)\rangle_{\psi_q}\); the same bound is immediate for \(q=0,1\). The creation commutator in (10), the bound \(\sum_h\|d\Gamma(K_h)\psi_q\|^2\le q\langle d\Gamma(C_K)\rangle_{\psi_q}\), and two applications of \(\|x+y\|^2\le2\|x\|^2+2\|y\|^2\) to (9) give the upper bound \(2\langle Q_b\,d\Gamma(C_F+C_K)+M\,d\Gamma(C_F)\rangle_\psi+2\operatorname{Tr}(C_F)\|\psi\|^2\). Equation (7) bounds this by the right side of (12). Orthogonality of the individual number shifts justifies summation over arbitrary input sectors before the two Cauchy inequalities.

The physical Gram-map estimate (6) is what removes the \(MQ_b\) term. A generic scalar-dilation example can force that term under row and column assumptions alone, but need not satisfy (6), and consequently does not contradict (1).

The normalized fixed vacuum obeys the sharper exact formula

\[
\begin{split}
\sum_h\|\mathcal A_h|0\rangle\|^2
&=\frac12\operatorname{Tr}_W C_F
=4\sum_h\operatorname{Tr}_{\mathfrak f}(\operatorname{sym}E_h)^2\\
&=\sum_h\operatorname{Tr}_{\mathfrak f}
\bigl(\Omega^{-1}H_h\Omega^{-1}H_h\bigr)\\
&\le\frac1{r^2}\sum_{a<b}2n_an_b(n_a+n_b)
\le\frac{Nd_f}{r^2}.
\end{split}
\tag{13}
\]

The physical kinetic coefficient \(1/(2N)\) therefore makes the vacuum connection energy at most \(d_f/(2r^2)\). The connection has zero vacuum expectation, so its mixed derivative vanishes on scalar sections of the fixed vacuum line. This restricted statement does not hold on full Fock space.

## Domain and mixed derivative

The squeeze is smooth in the entire open positive-gap base, including internal collisions, and transforms under the residual group by \(U_{hB}=R_f(h)U_BR_f(h)^{-1}\). Thus its decomposable action commutes with the joint residual representation. The fixed cap \(\mathcal C_\tau\) becomes the moving cap \(A_B^{\oplus8}\mathcal C_\tau\). Differentiation in (8) is legitimate on the transformed compact Dirichlet core; zero extension into the full fast space may be used when comparing forms. It does not turn that moving cap into a fixed one.

Estimate (1) requires \(Q_b\psi\in L^2\). The natural linear fast-energy form supplies only \(Q_b^{1/2}\psi\in L^2\). Consequently (1) alone does not prove that the full transformed natural form domain has a separate flat slow derivative, or that a \(Q_b^2\) error is absorbable by a linear excitation gap. These are genuine domain and coercivity distinctions.

For \(0<\delta<1\), Young's inequality gives on the common core

\[
\begin{split}
\frac1{2N}\sum_h\|\partial_h\psi+\mathcal A_h\psi\|^2
\ge{}&\frac{1-\delta}{2N}\sum_h\|\partial_h\psi\|^2\\
&-(\delta^{-1}-1)\left[
\frac{27}{8r^2}\langle Q_b^2\rangle_\psi
+\frac{3M}{16r^2}\|\psi\|^2\right].
\end{split}
\tag{14}
\]

The coefficient loss cannot be removed from a direct comparison of this kind. To see this inside the actual residual-invariant compact core, choose a block-scalar axial point \(B_*\), with all gaps strictly above \(r\), and vanishing transverse slow matrices. Choose an orthonormal relative-center direction \(h\) with unequal scalars on some pair \(a<b\). At \(B_*\), the corresponding \(E_h\) on that pair is the nonzero scalar \(\kappa=(h_b-h_a)/(2(c_b-c_a))\). Choose a smooth residual-invariant fast vector \(v\) of compact support in a small ball about zero, with phase \(\exp(it|z_{ab}|^2)\), where \(t\ne0\). Its bosonic amplitude can be chosen real and invariant. Tensor it with invariant slow and fast fermion vectors. Such vectors exist in the complete Clifford modules; this choice of a test vector is not a restriction of the thermal trace. Then

\[
\langle v,\mathcal A_h(B_*)v\rangle
=ia_*,\qquad
a_*=2t\kappa\int |z_{ab}|^2|v(z)|^2\,dz\ne0.
\tag{15}
\]

The real part vanishes by skew-symmetry on the compact core. Select a real smooth invariant slow envelope \(\chi\) near \(B_*\) on which \(a(B)=-i\langle v,\mathcal A_h(B)v\rangle\) has constant nonzero sign. The fast support lies in every transformed cap over this neighborhood. Set \(x_h=\langle h,B_1\rangle\) and \(\psi_k=e^{ikx_h}\chi(B)v(z)\). These are genuine residual-singlet compact-core sections. Their occupation moments and all multiplication expectations are independent of \(k\), whereas

\[
\frac1{2N}\sum_j
\left(\|\partial_j\psi_k+\mathcal A_j\psi_k\|^2
-\|\partial_j\psi_k\|^2\right)
=\frac{k}{N}\int a(B)|\chi(B)|^2\,dB+O(1).
\tag{16}
\]

Choosing the sign of \(k\) makes this tend to minus infinity. The same construction can already use two singleton blocks. Thus no finite scalar or occupation-only error removes the actual mixed first-order term while retaining the flat slow coefficient one. This proves a limitation of that form-comparison route, rather than an impossibility theorem for joint heat estimates.

The positive orbital complement in the [exact axial metric](live-block-axial-geometry18.md), equation (9), is also independent of this phase. Its slice-orbit coupling \(C_p\) has first matrix component zero, while \(dx_h\) is supported in that component, so \(C_p^*dx_h=0\). The reconstructed center phase is gauge invariant, so the orbital derivative, including its fermionic charge, gains no phase derivative either. Thus the complement has the same expectation on \(\psi_k\) and \(\psi_0\); it does not supply a hidden compensating term for this particular attempted connection removal. This observation does not exclude a different physical comparison.

## Projected heat criterion

There is an exact way to display the remaining heat issue on the enlarged full fast space. Let \(A\) be the complete slow operator, with its continuous interior matrix heat kernel \(K_A\), let \(\widetilde A=U(A\otimes I)U^{-1}\), and let \(Q=Q_b+Q_f\) be the fixed full excitation number, invariant under the fast residual representation. The actual Dirichlet Schrödinger operator has this interior kernel because its matrix potential is smooth locally; an arbitrary measurable kernel representative would not suffice for the twisted evaluations below. Assume the closed sum with \(\gamma Q\), \(\gamma>0\), is defined on a dense common form domain. Its invariant compact core supplies this condition in the usual positive-mass comparison. Both terms commute with the joint residual action. Projected closed-form Golden–Thompson gives, with \(s=\beta\gamma\),

\[
\begin{split}
\operatorname{Tr}_{\rm inv}e^{-\beta(\widetilde A\dotplus\gamma Q)}
&\le\operatorname{Tr}\bigl[P_H e^{-\beta\widetilde A}e^{-sQ}\bigr]\\
&=\int_Hdh\int_{\mathcal B}dB\;
\operatorname{tr}_{\mathcal F_s}
\bigl[R_s^{\rm fer}(h)K_A(\beta;h^{-1}B,B)\bigr]\,
w_s(B,h),
\end{split}
\tag{17}
\]

where the trace in the first line means the corresponding positive sandwich, and

\[
w_s(B,h)=\operatorname{Tr}_{f}
\bigl[R_f(h)U_B^{-1}e^{-sQ}U_B\bigr].
\tag{18}
\]

The identity follows from the exact transformed kernel \(U_B[K_A(B,B')\otimes I]U_{B'}^{-1}\), covariance, and trace cyclicity. The unprojected sandwich has finite trace \((\operatorname{Tr}e^{-\beta A})(\operatorname{Tr}e^{-sQ})\), so Haar insertion is justified by trace-class bounds. The slow factor in (17) is a complete matrix heat kernel; no pointwise positivity is asserted.

A sufficient condition for the desired factorization is separate fast commutation \([U_B,R_f(h)]=0\) for every \(B,h\). It makes (18) independent of \(B\) and equal to the fixed Fock character. Peter–Weyl decomposition then gives the coefficient-one charged bound

\[
\operatorname{Tr}_{\rm inv}e^{-\beta(\widetilde A\dotplus\gamma Q)}
\le\sum_{\lambda\in\widehat H}
Z_{s,\lambda}^{\rm mult}(\beta)
Z_{f,\lambda^*}^{\rm mult}(s).
\tag{19}
\]

These are multiplicity traces, so no additional representation dimension occurs in each pairing. The slow space includes all \(9(k-1)\) relative-center bosons and \(8(k-1)\) complex center fermions. The fast number has \(8d_f\) bosonic modes and \(8d_f\) complex fermionic modes. In particular its ordinary trace is \(\coth(s/2)^{8d_f}\); no center or slow Clifford factor is hidden in it.

Scalar block-pair frequencies satisfy the separate-commutation criterion. A general Sylvester operator formed from noncentral internal matrices does not: covariance under simultaneous transformation of \(B\) and the fast coordinate is weaker than commutation at fixed \(B\). Therefore (19) is a sufficient-case theorem, not the charged theorem on the whole actual axial base. Equations (17)–(18) identify the missing coherent estimate without assuming positivity for a fermion path or for a slow twisted character.

## Frozen bosonic character

The bosonic part of (18) does satisfy a useful scalar comparison. For any real positive precision \(G\), real orthogonal \(R\), and \(0\le q<1\), Gaussian integration of the Mehler kernel for the number operator \(Q_G\) gives

\[
\chi_G(q,R):=\operatorname{Tr}\bigl[Rq^{Q_G}\bigr]
=\sqrt{\frac{\det G}{\det M_G}},
\qquad
M_G=\frac12\left[
(I-qR)^{\mathsf T}G(I-qR)
+(R-qI)^{\mathsf T}G(R-qI)
\right].
\tag{20}
\]

At \(q=0\), the operator \(q^{Q_G}\) means the vacuum projection. In deriving (20), the Mehler prefactor is \(\sqrt{\det G}/[\pi(1-q^2)]^{M/2}\), and the diagonal twisted exponent is \(-z^{\mathsf T}M_Gz/(1-q^2)\), so no additional determinant or vacuum-energy factor remains.

Put \(X=(I-qR)^{\mathsf T}G(I-qR)\) and \(Y=(R-qI)^{\mathsf T}G(R-qI)\). Orthogonality gives \(|\det(R-qI)|=\det(I-qR)>0\), hence log-determinant concavity yields

\[
\det M_G\ge\sqrt{\det X\det Y}
=\det G\,\det(I-qR)^2,
\qquad
0<\chi_G(q,R)\le\frac1{\det(I-qR)}.
\tag{21}
\]

The right side is the isotropic bosonic Fock character, with equality when \(G\) commutes with \(R\). This is a valid pointwise twisted bosonic trace inequality without an upper-frequency hypothesis. Multiplying (21) by the generally sign-indefinite complete slow kernel in (17) does not preserve order. It therefore does not by itself prove the desired projected heat comparison.

## Prior comparison and validation

The earlier [charge control](../work/cluster-charge-control.md) uses a residual-invariant center-frequency reference, whose charge degree and Casimir bounds are compatible with the separate internal representation decomposition. Its oscillator comparison costs an axial amplitude-dependent quadratic error, or uses a regulator to absorb that error. The present derivative bounds require no axial amplitude or upper-frequency bound, but their direct kinetic consequence (14) loses slow kinetic coefficient and introduces \(Q_b^2\).

The [charge-amplitude theorem](../work/charge-amplitude-control.md) controls the actual external-representation force \(|A_I^aT_a|\) using complete supercharges. It absorbs a charge-aligned linear multiplication term with a Casimir-dependent error. The mixed momentum term in (16) is not such a multiplication term, so that theorem does not remove it. The [bounded charge-singlet comparison](../work/bounded-charge-singlet.md) proves a charged-to-singlet comparison on bounded internal domains with an amplitude-dependent cost. It supplies neither separate commutation in (18) nor an all-amplitude estimate for the present base.

The root derivative, row and column estimates, full-adjoint Hilbert–Schmidt estimate, connection sign, eight-species factors, and residual compact-core example were checked independently here. A separately delegated Fock calculation verified (9)–(13) for arbitrary number superpositions and independently supplied the simplification in (6). Its initial generic row/column estimate was (12); after checking the actual extra Hilbert–Schmidt map bound, it also passed the stronger (1). That reader then audited the complete 21-display file, including the invariant fermion test vector, moving-cap core, Haar order, and Mehler determinant. Its two precision suggestions, essential skew-adjointness on the core and use of the continuous interior heat kernel, are incorporated. No frozen source was edited. The useful advance is the gap-only full-state connection estimate and the explicit location of the projected heat obstruction. A coefficient-one charged heat bound on the whole actual base, a child-singlet replacement, a global cover, and the prescribed thermal limits remain unproved.

A complete transcription audit of [the squeeze source](complete-block-charge-squeeze18.md) passes all 22 displays, including its exact phase identity (18) and the following angular-complement argument. Its two notation repairs, a distinct bosonic mode count \(M_b\) and an explicit lower rectangular-block convention, were checked after application. The [assembled boson source](complete-block-charge-boson18.md), equations (20)–(28), also passes the connection, vacuum, compact-core phase, and exact angular-complement checks. No conclusion about its earlier charge-escape construction is included in this particular section audit.
