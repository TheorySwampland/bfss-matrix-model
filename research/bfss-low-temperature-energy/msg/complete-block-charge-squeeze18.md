# Complete block boson squeeze and connection

## Result and boundary

The actual Sylvester oscillator admits a smooth residual-equivariant squeeze to one fixed isotropic vacuum, without an upper axial frequency or an internal spectral simplicity assumption. Its full connection has a gap-only estimate on the complete bosonic Fock space. The physical adjoint structure improves that estimate to a quadratic occupation error plus an \(O(N^2/r^2)\) scalar kinetic allowance, without an extra dimension times occupation term.

The connection cannot, however, be removed by a direct form comparison that retains the ordinary slow kinetic coefficient exactly one and pays only a scalar or occupation-dependent error. An explicit compactly supported residual-singlet family proves this assertion on the actual axial domain. It is a different obstruction from assigning the anisotropic vacuum a fixed internal charge. Neither obstruction excludes an indirect projected heat estimate.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [charge task](complete-block-charge-task18.md), and its three required prior charge sources were read. The [axial theorem](../work/complete-block-axial-heat.md) and all prior batches remain frozen. The formulas below have an [independent derivation and review](complete-block-charge-squeeze-check18.md). The parent assembles the bosonic conclusions separately.

## Actual oscillator and equivariant squeeze

Use the actual complete-block axial base, residual group
\(H=S(\prod_aU(n_a))\), and cross-color space \(\mathfrak f\). Set
\(d_f=N^2-\sum_an_a^2\), and let \(W=\mathbb R^8\otimes\mathfrak f\), of real dimension \(M_b=8d_f\). The eight copies correspond to directions \(2,\ldots,9\). On the complex \(ab\) block pair, use the lower-block convention \(Z\in\operatorname{Hom}(\mathbb C^{n_a},\mathbb C^{n_b})\) and set

\[
\Omega_{ab}(B_1)Z=B_1^bZ-ZB_1^a,\qquad
\Omega=\bigoplus_{a<b}\operatorname{Real}(\Omega_{ab})\ge rI_{\mathfrak f}.
\tag{1}
\]

The realification uses the physical cross-Hermitian metric. The ordering of the block spectra makes this positive family linear in \(B_1\), including when eigenvalues inside a block coincide. Write \(\widehat\Omega=I_8\otimes\Omega\). On the full fast Euclidean fiber, the bosonic oscillator and its actual zero point are

\[
H_b(B)=\frac{|P_Y|^2}{2N}
+\frac N2\langle Y,\widehat\Omega^2Y\rangle,\qquad
E_0(B)=\frac12\operatorname{Tr}_W\widehat\Omega.
\tag{2}
\]

Put \(S=\Omega^{1/2}\), \(A=S/\sqrt r\), and \(\widehat A=I_8\otimes A\). Define the unitary dilation

\[
(U_Bf)(z)=\det(\widehat A)^{-1/2}f(\widehat A^{-1}z).
\tag{3}
\]

The determinant factor is required by \(dY=\det(\widehat A)^{-1}dz\). It maps the normalized Gaussian with precision \(N\widehat\Omega\) to the normalized Gaussian with precision \(NrI_W\). With the latter Gaussian as vacuum, set
\[
a_i=\frac{\sqrt{Nr}\,z_i+(Nr)^{-1/2}\partial_{z_i}}{\sqrt2},
\qquad Q_b=\sum_i a_i^\dagger a_i.
\]
Direct substitution gives the exact full-state identity

\[
\boxed{
U_B(H_b(B)-E_0(B))U_B^{-1}
=d\Gamma(\widehat\Omega(B_1))\ge rQ_b.
}
\tag{4}
\]

Equation (4) is not the false inequality comparing the original anisotropic vacuum directly with a fixed-width number operator. Its unitary depends on the actual background.

For the real orthogonal cross representation \(R_f(h)\), functional calculus gives
\(A_{hB}=R_f(h)A_BR_f(h)^{-1}\). Thus the decomposable unitary \(\mathcal U\) defined by (3) commutes with the **joint** residual action on base and fast variables. It preserves the actual residual-singlet space. In general \(U_B\) does not commute with the fast action at a fixed noncentral \(B_1\).

The actual cap is also transported. The fixed Gram cap \(\mathcal C_\tau\) becomes the moving set \(\widehat A_B\mathcal C_\tau\); it does not become a fixed isotropic cap. Compact Dirichlet cores transform smoothly, and zero extension into the full fast fiber may be used at the legitimate domain-enlargement step. All occupation formulas in this note use the full fiber, with any original cap state first zero extended.

## Exact derivative

Let \(h\) run through a physical orthonormal basis of the complete slow block algebra \(\mathfrak s\), including its relative centers, in the first spatial direction. Write

\[
D_h=\partial_h\Omega,\qquad X_h=\partial_hS,\qquad E_h=X_hS^{-1}.
\]
\[
SX_h+X_hS=D_h,\qquad
X_h=\int_0^\infty e^{-tS}D_he^{-tS}\,dt,\qquad
\operatorname{sym}E_h=\frac12S^{-1}D_hS^{-1}.
\tag{5}
\]

The last identity follows by multiplying the Sylvester equation on the left and right by \(S^{-1}\). Every slow derivative in spatial directions \(2,\ldots,9\) is zero. Smooth functional calculus on the positive cone makes these formulas valid at internal collisions.

Differentiating \(U_B^{-1}\) at fixed original coordinate gives

\[
\boxed{
\mathcal U\,\partial_h\,\mathcal U^{-1}
=\partial_h+\mathcal A_h,\qquad
\mathcal A_h=(\widehat E_hz)\cdot\nabla_z
+\frac12\operatorname{Tr}_W\widehat E_h,\qquad
\widehat E_h=I_8\otimes E_h.
}
\tag{6}
\]

The sign and the positive half-divergence are fixed by this differentiation. On the full Euclidean fast fiber, \(\mathcal A_h\) is essentially skew-adjoint on \(C_c^\infty\). Its restriction to the compact core inside a bounded transformed cap is skew-symmetric; no essential skew-adjointness on that cap is asserted. It includes both the symmetric squeeze and the antisymmetric rotation of the one-particle coordinates. The connection is pure gauge, but it does not preserve \(Q_b\).

For the complete slow operator \(A_{\rm slow}=T_B+V_s(B)+F_s(B)+M_s(B)\), all its multiplication terms commute with the scalar bosonic squeeze. The exact transformed slow form is therefore

\[
\mathcal U(A_{\rm slow}\otimes I)\mathcal U^{-1}
=-\frac1{2N}\sum_j(\partial_j+\mathcal A_j)^2
+V_s(B)+F_s(B)+M_s(B).
\tag{7}
\]

Equation (7) retains slow coefficient one as a covariant form. Replacing it by the ordinary flat slow Hamiltonian would be a further comparison, not a consequence of unitary equivalence.

## Gap-only contraction

Completeness of the block-Hermitian basis gives, exactly on each real cross pair,

\[
\sum_hD_h^2\big|_{\mathfrak f_{ab}}
=(n_a+n_b)I_{\mathfrak f_{ab}}\le NI_{\mathfrak f_{ab}},
\qquad
\|D_h\|_{\mathrm{HS}(\mathfrak f)}^2\le2N|h|_{\rm HS}^2.
\tag{8}
\]

The omitted common-trace direction acts trivially. The second estimate holds for every linear combination of the basis vectors: after diagonalizing \(h\) within its blocks, the cross sum is bounded by the full ordered sum
\(\sum_{i,j}(\eta_i-\eta_j)^2=2N\operatorname{Tr}h^2\).

The integral in (5), followed by the common right factor \(S^{-1}\), yields both row and column estimates

\[
\left\|\sum_hE_h^*E_h\right\|,
\quad
\left\|\sum_hE_hE_h^*\right\|
\le\frac{N}{4r^2}.
\tag{9}
\]

Indeed the respective row or column norm is at most
\(\sqrt N\int_0^\infty e^{-2t\sqrt r}r^{-1/2}dt=\sqrt N/(2r)\).
This proof uses no largest frequency.

On \(W\), write \(F_h=\operatorname{sym}\widehat E_h\),
\(K_h=\operatorname{skew}\widehat E_h\), and put
\(\alpha=N/(4r^2)\), \(g^2=4N/r^2\). Then

\[
\sum_h(F_h^2+K_h^*K_h)
=\frac12\sum_h(\widehat E_h^*\widehat E_h+
\widehat E_h\widehat E_h^*)\le\alpha I_W,\qquad
\|h\mapsto F_h\|_{\mathfrak s\to\mathrm{HS}(W)}^2\le g^2.
\tag{10}
\]

For the last estimate, (5) contracts the Hilbert–Schmidt norm by at most \(1/(2r)\), (8) supplies \(2N\), and the eight species supply the factor eight. This coefficient-map estimate is stronger than a separate estimate for every derivative direction.

## Full Fock connection

Define \(P_h=\sum_{i,j}(F_h)_{ij}a_i a_j\). Expansion of (6) gives

\[
\boxed{\quad
\mathcal A_h=\frac12(P_h-P_h^\dagger)-d\Gamma(K_h).
\quad}
\tag{11}
\]

In particular the number-preserving term cannot be omitted when \(\Omega\) and its derivative do not commute. The coefficient-map estimate and the canonical commutation relations give

\[
\begin{aligned}
\sum_h\|P_h\psi\|^2
&\le g^2\langle Q_b(Q_b-1)\rangle_\psi,\\
\sum_h\|P_h^\dagger\psi\|^2
&\le g^2\langle Q_b(Q_b-1)\rangle_\psi
+4\alpha\langle Q_b\rangle_\psi+2M_b\alpha\|\psi\|^2,\\
\sum_h\|d\Gamma(K_h)\psi\|^2
&\le\alpha\langle Q_b^2\rangle_\psi .
\end{aligned}
\tag{12}
\]

The first line contracts the Hilbert-valued coefficient array \((a_i a_j\psi)_{ij}\), whose squared norm is \(\langle Q_b(Q_b-1)\rangle\). The second uses
\([P_h,P_h^\dagger]=4d\Gamma(F_h^2)+2\operatorname{Tr}F_h^2\).
For the last line, write \(d\Gamma(K_h)\) as the sum over the one-particle slots on a fixed number sector. These three estimates extend to arbitrary finite-particle superpositions by orthogonality of the corresponding output sectors.

Three-way Cauchy–Schwarz in (11), now allowing interference between the three number shifts, proves

\[
\begin{aligned}
\sum_h\|\mathcal A_h\psi\|^2
&\le3\alpha\langle Q_b^2+Q_b\rangle_\psi
+\frac32g^2\langle Q_b(Q_b-1)\rangle_\psi
+\frac32M_b\alpha\|\psi\|^2\\
&\le
\boxed{\frac{27N}{4r^2}\langle Q_b^2\rangle_\psi
+\frac{3NM_b}{8r^2}\|\psi\|^2}.
\end{aligned}
\tag{13}
\]

Finite-particle approximation extends this column to \(D(Q_b)\) with its graph norm. It acts trivially on all fermions, so it may be tensored with arbitrary complete slow and fast Clifford states. No fast-vacuum projection occurs.

On the fixed normalized vacuum the exact expression is better:

\[
\begin{aligned}
\sum_h\|\mathcal A_h|0\rangle\|^2
&=\frac12\sum_h\operatorname{Tr}_WF_h^2
=\sum_h\operatorname{Tr}_{\mathfrak f}
(\Omega^{-1}D_h\Omega^{-1}D_h)\\
&\le\frac1{r^2}\sum_{a<b}2n_an_b(n_a+n_b)
\le\frac{Nd_f}{r^2}.
\end{aligned}
\tag{14}
\]

Thus the vacuum connection kinetic cost is at most \(d_f/(2r^2)\). Its vacuum expectation is zero, so scalar sections of that vacuum line have no mixed derivative term. The full-state bound (13) is different: after multiplication by \(1/(2N)\), it contains \(27Q_b^2/(8r^2)\), not a linear number penalty.

For \(0<\delta<1\), the resulting direct lower estimate is only

\[
\begin{aligned}
\frac1{2N}\sum_h\|\partial_h\psi+\mathcal A_h\psi\|^2
\ge{}&\frac{1-\delta}{2N}\sum_h\|\partial_h\psi\|^2\\
&-(\delta^{-1}-1)
\left[\frac{27}{8r^2}\langle Q_b^2\rangle_\psi
+\frac{3M_b}{16r^2}\|\psi\|^2\right].
\end{aligned}
\tag{15}
\]

The natural fast-energy form controls \(Q_b^{1/2}\), whereas (13) requires \(Q_b\). In particular (15) does not justify extending an artificial \(Q_b^2\) comparison to the entire natural form domain, and \(rQ_b\) cannot absorb its quadratic error on all occupations.

## Actual invariant phase witness

The failure of coefficient-one connection removal is already visible on an actual compact core. Choose a strictly separated block-scalar point
\(B_1^*=\operatorname{diag}(c_aI_{n_a})\), with vanishing transverse slow matrices. Choose a normalized relative-center tangent
\(h=\operatorname{diag}(\nu_aI_{n_a})\in\mathfrak s\) such that
\(\nu_b-\nu_a\ne0\) on one pair \(a<b\). At \(B^*\),

\[
x(B)=\langle h,B_1\rangle,\qquad
E_h\big|_{\mathfrak f_{ab}}
=\frac{\nu_b-\nu_a}{2(c_b-c_a)}I_{\mathfrak f_{ab}}
=:\epsilon_{ab}I_{\mathfrak f_{ab}} .
\tag{16}
\]

Choose a normalized real \(H\)-invariant \(b\in C_c^\infty(W)\), supported in
\(|z|_{\rm HS}<\tau\), with a nonzero second moment on pair \(ab\).
Let \(z_{ab}\) include all eight spatial copies of that pair and take
\[
v(z)=b(z)e^{i\gamma|z_{ab}|^2},\qquad \gamma\ne0.
\]
Because \(\|\widehat A_B^{-1}\|\le1\), this small Hilbert–Schmidt support lies inside every transformed Gram cap: \(\rho(Y)\le|Y|_{\rm HS}\le|z|_{\rm HS}<\tau\).
Skew-symmetry on the compact core cancels the real amplitude contribution, leaving

\[
\langle v,\mathcal A_h(B^*)v\rangle=ia_*,
\qquad
a_*=2\gamma\epsilon_{ab}\int|z_{ab}|^2b(z)^2\,dz\ne0 .
\tag{17}
\]

The expectation \(a(B)=-i\langle v,\mathcal A_h(B)v\rangle\) is a smooth real \(H\)-invariant function. Choose a real compact smooth \(H\)-invariant slow envelope \(\chi\) near \(B^*\), supported inside the actual base caps, on which \(a\) has one nonzero sign. Tensor with fixed \(H\)-invariant slow and fast fermion vectors; the adjoint slow vacuum and the balanced axial fast sea supply such vectors. This choice supplies test states and makes no restriction on the thermal Hilbert space.

The sections \(u_\ell(B,z)=\chi(B)e^{i\ell x(B)}v(z)\), with those fermion factors, belong to the actual transformed residual-singlet Dirichlet core. In a slow orthonormal basis containing \(h\), direct expansion gives the exact difference

\[
\boxed{
q_{\rm cov}[u_\ell]-q_{\rm flat}[u_\ell]
=\frac{\ell}{N}\int a(B)\chi(B)^2\,dB
+\frac1{2N}\int\chi(B)^2\sum_j
\|\mathcal A_j(B)v\|^2\,dB .
}
\tag{18}
\]

The cross term with \(\partial_j\chi\) vanishes because \(\chi\) is real and
\(\langle v,\mathcal A_jv\rangle\) is purely imaginary. Every fixed occupation moment and every multiplication expectation is independent of \(\ell\). Choosing the sign of \(\ell\) and sending its magnitude to infinity therefore rules out
\(q_{\rm cov}\ge q_{\rm flat}-R(Q_b)\) for any fixed occupation-only remainder finite on \(v\), including a scalar remainder. A retained linear fast excitation on either side does not change this conclusion.

This is an actual variable-background connection witness. It does not use an arbitrarily selected oscillatory density or a frozen anisotropic-vacuum charge calculation.

The nonnegative axial orbital complement does not hide a compensating phase term. In the exact metric of the axial theorem, the orbital-slice vector \(C_p\theta\) has first matrix component zero. The phase \(x(B)\) varies only \(B_1\), so \(C_p^*dx=0\). Equivalently \(x\) reconstructs to a gauge-invariant spectral-cluster-center function and every orbital generator annihilates it. The complete Gauss complement, including its fermionic charge, has the same expectation on \(e^{i\ell x}u_0\) as on \(u_0\). All additional multiplication terms are likewise unchanged. This justifies the witness within the actual axial core when examining this particular coefficient-one removal of the squeeze connection. It does not disprove a different form comparison or a projected physical heat bound.

## Exact projected heat interface

The remaining issue can be stated without estimating the connection by a scalar. Let \(A_{\rm slow}\) be the complete slow Dirichlet operator with matrix kernel \(K_A\), and let \(Q=Q_b+Q_f\) be the fixed excitation number, with the balanced axial fermion polarization. There are \(8d_f\) bosonic and \(8d_f\) complex fermionic modes. Assume the actual coherent comparison and closed-domain inclusion supply
\(\widetilde A+gQ\), where
\(\widetilde A=\mathcal U(A_{\rm slow}\otimes I)\mathcal U^{-1}\) and \(g>0\).
This paragraph is a conditional heat interface, not a claim that the needed comparison has already been established.

The joint residual projector \(P_H\) commutes with both terms. Projected Golden–Thompson, interpreted by its positive sandwich and with \(s=\beta g\), gives

\[
\begin{aligned}
\operatorname{Tr}_{\rm inv}e^{-\beta(\widetilde A\dotplus gQ)}
&\le \operatorname{Tr}\!\left[P_H e^{-\beta\widetilde A}e^{-sQ}\right]\\
&=\int_Hdh\int_{\mathcal B}dB\
\operatorname{tr}_{\mathcal F_s}
\!\left[R_s(h)K_A(\beta;h^{-1}B,B)\right]\,w_s(B,h),\\
w_s(B,h)
&=\operatorname{Tr}_{f}
\!\left[R_f(h)U_B^{-1}e^{-sQ}U_B\right].
\end{aligned}
\tag{19}
\]

The transformed slow kernel is
\(U_B[K_A(B,B')\otimes I]U_{B'}^{-1}\). Covariance and the positive-sandwich trace give (19), retaining both endpoint factors. At positive mass, the unprojected sandwich has trace
\((\operatorname{Tr}e^{-\beta A_{\rm slow}})(\operatorname{Tr}e^{-sQ})\), which supplies the trace-class bound for Haar insertion. The unsymmetrized product in (19) denotes this sandwich trace; no separate trace-class assertion about that product is required. For evaluating \(K_A(\beta;h^{-1}B,B)\), use the actual continuous interior heat kernel of this smooth elliptic slow operator. An arbitrary merely measurable representative cannot be evaluated on that graph.

If \(U_B\) commuted separately with the fast \(H\)-action, the last factor would become the fixed Fock character and Peter–Weyl decomposition would give

\[
\operatorname{Tr}_{\rm inv}e^{-\beta(\widetilde A\dotplus gQ)}
\le \sum_{\lambda\in\widehat H}
Z_{s,\lambda}^{\rm mult}(\beta)\,
Z_{f,\lambda^*}^{\rm mult}(s).
\tag{20}
\]

There is no representation-dimension factor in an invariant pairing. The slow multiplicity spaces retain all relative-center variables, including \(9(k-1)\) bosons and \(8(k-1)\) complex center fermions. The ordinary full fast number trace is
\(\coth(s/2)^{8d_f}\), with no slow Clifford factor included.
Scalar block-pair frequencies satisfy this separate-commutation condition; the actual noncentral Sylvester family generally does not. Its joint covariance is insufficient to remove the \(B\)-dependence in (19).

There is nevertheless a useful exact bosonic scalar estimate. For a positive real shape \(G\), an orthogonal action \(R\) on the real fast space, and \(q=e^{-s}\in[0,1)\), Mehler integration gives

\[
\begin{aligned}
\operatorname{Tr}\!\left[R\,e^{-sQ_G}\right]
&=\left(\frac{\det G}{\det M_{G,R,q}}\right)^{1/2},\\
M_{G,R,q}
&=\frac12\left[
(I-qR)^{\mathsf T}G(I-qR)
+(R-qI)^{\mathsf T}G(R-qI)\right].
\end{aligned}
\tag{21}
\]

Here \(Q_G\) is the number operator with Gaussian shape \(G\), and \(R\) in the trace denotes its coordinate representation. In the present application \(G=\widehat\Omega/r\). The determinants of the two positive summands before averaging agree, since
\(|\det(R-qI)|=\det(I-qR)>0\). Concavity of the logarithmic determinant therefore proves

\[
\boxed{
0<\operatorname{Tr}\!\left[R\,e^{-sQ_G}\right]
\le\frac1{\det(I-qR)}.
}
\tag{22}
\]

The right side is the fixed isotropic boson character. This estimate is uniform in the largest eigenvalue of \(G\). It is not the projected charged heat comparison: the slow factor in (19) is a complete matrix-valued twisted heat kernel and need not be pointwise nonnegative. Thus a scalar inequality for its other factor cannot simply be integrated as an ordering. A proof of the required integrated or operator inequality in (19), with the actual slow BFSS kernel, is the remaining interface.

## Comparison with prior result

The [cluster charge theorem](../work/cluster-charge-control.md) supplies a genuine invariant reference number and its degree/Casimir penalty by replacing actual frequencies with center frequencies. Its full-state comparison assumes bounded internal axial amplitude \(M\) and \(r\ge16M\), paying at most \(6N^2M^2/r\), or absorbing the corresponding quadratic term into a portion of the regulator. The present squeeze removes that amplitude hypothesis for the exact unitary and derivative calculation, but its direct kinetic estimate (15) neither preserves the flat slow coefficient one nor closes on linear occupation energy. It therefore does not supersede the earlier charged heat theorem.

The [charge-amplitude theorem](../work/charge-amplitude-control.md) controls a charge-aligned linear multiplication operator \(A_I^aT_a\) using the complete BFSS supercharges. Its error and degree absorption concern that multiplication term. The mixed momentum term in (18) is not of that form.

The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) compares actual charged multiplicity traces with singlet traces on parity-symmetric bounded internal domains, with cost \(72\beta M(n^2-1)\). The unbounded axial block variables here do not satisfy its amplitude hypothesis, and it gives neither separate commutation in (19) nor positivity of the interacting slow twisted kernel.

The established advance is the complete equivariant squeeze, its no-upper-gap full-state connection estimate, its exact vacuum cost, and the compact physical-core obstruction to direct coefficient-one removal. The projected heat question, replacement of charged child traces by singlet traces, global coverage, and the prescribed thermal limits remain open.

## Independent check

The [independent squeeze review](complete-block-charge-squeeze-check18.md) verifies the derivative sign, the Sylvester derivative, both row and column estimates, the physical Hilbert–Schmidt coefficient-map bound, all eight-species factors, the full-Fock estimate, and the invariant phase witness. It also verifies the projected sandwich and separately passes the Mehler determinant bound (21)–(22). A complete transcription readback passed all 22 displays, including the exact phase identity (18) and the angular-complement check. Its notation suggestions are incorporated: the boson mode count is \(M_b\), distinct from a block rank, and the rectangular-block convention in (1) is explicit. No frozen source, status, journal, or commit was edited.
