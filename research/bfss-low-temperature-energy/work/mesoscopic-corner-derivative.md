# Mesoscopic corner derivative

The common-Gram compact Gaussian carrier in [Mesoscopic screen cutoff](mesoscopic-screen-cutoff.md) has a controlled corner derivative after a common right flavor average. The normalization is applied separately to each flavor branch, so every branch is an exact isometry. Its exponentially small Gram distortion can be estimated against the worst finite-occupation derivative bound, while the leading derivative retains the sharper flavor-averaged charge bound.

The complete [entry](../ENTRY.md) was read. The normal frame is the one in [Normal screen frame](normal-screen-frame.md); its fixed-frequency flavor estimate is proved in [Normal screen moment](normal-screen.md). The full normal Gaussian and single full normal cutoff are those of equations (20)–(25) of the cutoff source. This note estimates the corner component of the connection derivative. The orbit component and the physical tube metric are separate.

Equations (1)–(18), the full direct-sum estimates, the noncommuting Gram derivative, and the same-state form-domain statements pass the complete [independent review](mesoscopic-corner-derivative-review.md).

## Common state

Assume \(9q\le n\), \(M=n+q\), a fixed spectator \(B\) with positive adjoint gap on traceless spectator matrices, and a corner region with rectangular gap \(L_A^*L_A\ge cI\), where \(c>0\) is fixed. The spectator gap condition is vacuous for \(q=1\). These are both regularity hypotheses of the fixed-spectator base. Let

\[
N_A=N_{D(A)}\mathcal M_B,
\qquad
D_{\rm N}=16nq+8(q^2-1)+9,
\qquad
\mathscr V_A:\mathbb R^{D_{\rm N}}\longrightarrow N_A
\tag{1}
\]

be the real isometry consisting of the complex cross frame and the fixed spectator-normal and relative-center frames. These are physical Hilbert–Schmidt coordinates; the cross contribution to the squared norm is twice the complex Hilbert–Schmidt norm. Write \(E\) for the direct sum of the selected charged screen carriers, including their physical fermion factors, with

\[
C_E|_{E_\lambda}=C_\lambda I,
\qquad
C_\lambda\le C_*:=32nq^2,
\qquad
L_\lambda\le 2C_\lambda/n\le L_*:=64q^2.
\tag{2}
\]

The space \(E\) contains only the abstract screen carriers, with their cross-fermion factors. The original corner fermion space is a separate external factor; every fiber map below acts as its identity. All reference carriers use the common full normal Gaussian of the cutoff source. Its frequency, the radius \(a\), and \(L_*\) are constant on the corner region. For \(g\in U(8q)\), rotate the cross coordinates on the right and call the resulting uncut fiber isometry
\(J_g(A):E\to L^2(N_A)\otimes\mathcal F\).
The remaining normal factors are Gaussian vacua of the same physical precision. The complete fermion coefficient space is retained; \(J_g\) changes no fermion frame with \(A\).

Put

\[
\begin{aligned}
\chi_A(Y)&=\vartheta\!\left(\max_I\|Y_I\|_{\rm op}/a\right),
&|\vartheta'|&\le3,\\
G_g(A)&=J_g(A)^*\chi_A^2J_g(A),
&N_g(A)&=G_g(A)^{-1/2},\\
I_g(A)&=\chi_AJ_g(A)N_g(A),
&\varepsilon&=e^{-2n},\qquad s_0=1-\varepsilon.
\end{aligned}
\tag{3}
\]

Here \(\vartheta=1\) on \([0,1/2]\) and vanishes on \([1,\infty)\). The full normal Gaussian tail theorem applies to every occupation-band vector, before and after any \(g\). It gives

\[
s_0I\le G_g\le I,
\qquad
I_g^*I_g=I,
\qquad
\|N_g-I\|\le\gamma:=s_0^{-1/2}-1
\le\varepsilon/s_0.
\tag{4}
\]

This uses one common matrix \(G_g\) for all retained charges in that branch. There is no scalar normalization of individual charge vectors.

## Uncut derivative

Let \(\nabla_j^N\) be the metric-compatible normal-bundle connection in a real trace-orthonormal corner direction. In the fixed reference normal coordinates its cross connection is \(V_A^*\partial_jV_A\); the other normal frames are independent of \(A\). A skew normal-coordinate generator annihilates the common Gaussian exactly. Thus

\[
B_{j,g}:=\nabla_j^N J_g
\tag{5}
\]

acts only on the finite-degree polynomial. Compression of the tensor derivative in the frame source bounds this intrinsic derivative. There is an absolute \(C\) such that

\[
\boxed{\quad
\int_{U(8q)}\sum_j B_{j,g}^*B_{j,g}\,dg
\le C\frac{n}{qc}\,C_E,
\qquad
\sum_jB_{j,g}^*B_{j,g}
\le C\frac nc L_*^2 I=:B_*I.
\quad}
\tag{6}
\]

For clarity, the first estimate holds on the whole direct sum in (2), including coherent superpositions and external correlations. In the proof of the flavor estimate, keep the positive and negative bosonic color Casimirs as operators instead of replacing them by their scalar eigenvalues. All inequalities remain quadratic-form inequalities on their Fock spaces. On the selected carrier their sum is \(c_n(\mu)\le C_E\), and the total number operator obeys the required Casimir comparison. Each positive or negative partition has at most \(4q\) rows, so

\[
c_n(\alpha)\ge(n+1-8q)|\alpha|
\ge\frac n9|\alpha|,
\qquad
c_n(\beta)\ge\frac n9|\beta|.
\tag{7}
\]

Insert these in the exact general flavor inequality of the moment source, with \(r=8q\), summed connection bound \(C_0n/c\), and mean-color coefficient \(144\pi^2q/(rc)\). Since \(r\le n\), all terms are bounded by the first expression in (6), with an absolute constant. This proves it throughout \(9q\le n\), rather than requiring the more restrictive sufficient rank range used in one corollary of that source. The second inequality in (6) is the elementary degree-squared tensor bound, with both conjugate orientations included. Neither estimate invokes an adaptive dilation.

## Gram derivative

Differentiate \(G_g\) in fixed reference coordinates. The uncut polynomial-Gaussian map is then independent of \(A\), so only the pulled-back cutoff is differentiated. On the transition shell, the actual normal vector has every block operator norm at most \(a\). In particular

\[
2\sum_{I=1}^9\|Y_{AB,I}\|_{\rm HS}^2
\le18qa^2.
\tag{8}
\]

The frame column estimate and \(\operatorname{Lip}\chi\le3/a\) therefore give

\[
\sum_j|\partial_j\chi_A(\mathscr V_A\eta)|^2
\le B_0:=162C_0\frac{nq}{c}
\tag{9}
\]

almost everywhere, and these derivatives vanish on the plateau and off the shell. The same estimate holds after every right rotation.

The occupation-band tail bound supplies two factors of \(\varepsilon\) in the Gram derivative. More explicitly, let \(W=\mathbf1_{\rm bad}\chi J_g\) and \(Z_j=(\partial_j\chi)J_g\), all in reference coordinates. Then \(W^*W\le\varepsilon I\), \(\sum_jZ_j^*Z_j\le B_0\varepsilon I\), and \(\partial_jG_g=2W^*Z_j\). The cutoff is real, so this last operator is self-adjoint. Consequently

\[
\sum_j(\partial_jG_g)^2
\le4B_0\varepsilon^2 I,
\qquad
\sum_j(\partial_jN_g)^*(\partial_jN_g)
\le\frac{B_0\varepsilon^2}{s_0^3}I.
\tag{10}
\]

For the second estimate, use
\(D(G^{-1/2})[H]=-(1/\pi)\int_0^\infty t^{-1/2}(G+t)^{-1}H(G+t)^{-1}\,dt\)
and the column-operator triangle inequality. The integral of \(t^{-1/2}(s_0+t)^{-2}/\pi\) is \(1/(2s_0^{3/2})\). Thus (10) is valid for noncommuting Gram derivatives; no scalar derivative rule is used.

## Horizontal cutoff

Assume the support lies in the established normal cone with \(\|S_Y\|\le\kappa<1/2\). Under normal parallel transport along a unit tangent vector \(\xi\), the ambient derivative of \(Y\) is \(-S_Y\xi\). The function \(\max_I\|Y_I\|_{\rm op}\) is one-Lipschitz for the full physical Hilbert–Schmidt norm. Hence the connection-horizontal cutoff derivative obeys the dimension-free estimate

\[
\sum_i|\nabla_i^N\chi_A|^2
\le B_h:=\frac{9\kappa^2}{a^2},
\tag{11}
\]

where the sum may be over the whole orthonormal tangent frame. In particular (11) holds for its corner subframe. This derivative is distinct from the fixed-reference derivative in (9); the latter also differentiates the chosen frame coordinates. Both vanish outside the transition shell.

## Normalized derivative

The exact product rule is

\[
\nabla_j^N I_g
=(\nabla_j^N\chi)J_gN_g
+\chi B_{j,g}N_g
+\chi J_g\partial_jN_g.
\tag{12}
\]

The cutoff term has squared sum at most \(B_h\varepsilon/s_0\). Equation (10) bounds the third term. For the middle term, the \(g\)-dependence of \(N_g\) cannot be passed through the Haar average. Instead write \(N_g=I+(N_g-I)\), and use both estimates in (6):

\[
\int\sum_j\|\chi B_{j,g}N_gv\|^2\,dg
\le
2C\frac{n}{qc}\langle v,C_Ev\rangle
+2B_*\gamma^2\|v\|^2.
\tag{13}
\]

Combining the three terms in (12) gives the explicit operator bound

\[
\boxed{\quad
\int\sum_j(\nabla_j^NI_g)^*(\nabla_j^NI_g)\,dg
\le
C\frac{n}{qc}C_E
+3\left[
2B_*\gamma^2+
\frac{B_0\varepsilon^2}{s_0^3}
+\frac{B_h\varepsilon}{s_0}
\right]I
=:\mathcal B.
\quad}
\tag{14}
\]

The absolute constant in the first term has absorbed the harmless factor six. This is a derivative estimate for the actual normalized compact state in (3), not for the uncut carrier substituted into a new Gram metric.

For any sufficiently regular input section \(\Psi(A)\), any external Hilbert factor, and any \(\eta>0\), the exact pointwise isometry and Young's inequality imply

\[
\boxed{\quad
\frac1{2M}\int_g\int_A
\sum_j\|\nabla_j^N(I_g\Psi)\|^2
\le
(1+\eta)\frac1{2M}\int_A|\nabla_A\Psi|^2
+\frac{1+\eta^{-1}}{2M}
\int_A\langle\Psi,\mathcal B\Psi\rangle.
\quad}
\tag{15}
\]

The right side keeps the original corner derivative with coefficient tending to one. The bound first holds on compactly supported smooth input sections in the positive-gap region. The frame is smooth there; the cutoff and Gram maps are locally Lipschitz, and (14) bounds their weak derivatives. The operator norm cutoff may be smoothed at separated radii or treated by its weak product rule. These estimates give the extension to the input kinetic form domain by approximation, with no extra boundary term.

## Channel and scale

Each controlled map \(\Psi(A)\mapsto I_g(A)\Psi(A)\) is an exact isometry. The common right flavor rotations commute with retained corner color and relative phase, so each branch preserves residual equivariance. Averaging these branches defines a trace-preserving quantum channel. Entropy concavity gives

\[
S\!\left(\int I_g\rho I_g^*\,dg\right)\ge S(\rho)
\tag{16}
\]

whenever the entropies are finite. This statement follows from separate branch isometries; it does not infer singlet support from covariance of an averaged density matrix alone. The diagonal corner position and corner-fermion marginal is unchanged in every branch, because \(I_g(A)^*I_g(A)=I\). Subsequent exact geometric isometries preserve this assertion for the corresponding pulled-back corner observables.

For the mesoscopic regime \(q^2\le A_0n\), with fixed \(A_0\), take a translated expander gap and tube radius of the form

\[
c\ge c_0\Lambda^2q/n,
\qquad
h:=\min(c,g)\ge h_0\Lambda^2q/n,
\qquad
a=\kappa\sqrt h/24,
\tag{17}
\]

with fixed positive \(c_0,h_0\). The reach estimate ensures \(\|S_Y\|\le\kappa\) on this support. Equations (2), (6), and (9) give

\[
\frac1{2M}C\frac{nC_*}{qc}
\le C\frac{n^2}{\Lambda^2},
\qquad
\frac{B_*+B_0}{M}
\le C_{A_0}\frac{n^3+n^2}{\Lambda^2q},
\qquad
\frac{B_h}{M}\le\frac{C}{\Lambda^2q}.
\tag{18}
\]

Thus the Gram and cutoff errors in (14) are exponentially small times a polynomial in rank, while the leading corner derivative allowance in (15) is \(C(1+\eta^{-1})n^2/\Lambda^2\). The fixed-frequency vertical bound has the compatible size \(C_{A_0}n^2/(\kappa^2\Lambda^2)\). Constants may depend on the fixed mesoscopic parameter \(A_0\), and the factor \(1+q^2/n\) is not dropped outside that regime.

This source closes the corner derivative and Gram normalization for this common full-normal state. The orbit connection, scalar geometric density factors, full interaction comparison, charge-screening entropy loss, and translation localization must still be assembled with their own established estimates. No rank-pressure limit or fixed-positive-\(q/n\) recovery statement follows from (15) alone.
