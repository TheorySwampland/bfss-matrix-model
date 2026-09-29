# Unitary momentum trial

This note constructs a full nine-matrix singlet trial family that preserves the complete initial fermion-singlet entropy exactly. A momentum-dependent fermion unitary leaves the kinetic energy unchanged, gives a negative Yukawa term linear in its parameter, and changes the regulator and quartic energies only quadratically to leading order. Explicit constants give a strict mixed-state energy improvement at a fixed parameter independent of rank.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The physical Hamiltonian, scalar regulator, ordinary singlet space, and energy zero are unchanged. The separate [quartic calculation](unitary-quartic-control.md) supplies the required quartic bound. This trial family does not establish a full thermal limit or the target low-temperature law.

The complete construction, Clifford coefficient, Yukawa remainder, quartic estimate, and entropy/energy consequences passed an [independent audit](unitary-momentum-review.md).

## Construction and domain

Write \(d=N^2-1\), \(D=9d\), and \(F(X)=\sum_jx_jB_j\), where \(j=(I,a)\). In momentum representation, \(X_j=i\partial_{p_j}\). For \(\omega>0\), define

\[
\widehat\phi_\omega(P)
=(\pi N\omega)^{-D/4}e^{-|P|^2/(2N\omega)},
\qquad
U_\tau(P)=\exp\left(\frac{i\tau F(P)}{N\omega}\right),
\qquad \alpha=\frac{\tau}{N\omega}.
\tag{1}
\]

For a fermion vector \(\chi\), put \(J_\tau\chi=\widehat\phi_\omega U_\tau\chi\). Pointwise unitarity proves \(J_\tau^*J_\tau=1\). Gauge covariance of \(F(P)\) makes \(J_\tau\) an intertwiner. Thus it maps fermion singlets to genuine full gauge singlets.

Let \(P_s\) be the fermion-singlet projection, \(M_N=\operatorname{rank}P_s\), and

\[
\rho_*=P_s/M_N,
\qquad \rho_\tau=J_\tau\rho_*J_\tau^*.
\tag{2}
\]

Every nonzero eigenvalue of \(\rho_\tau\) equals \(1/M_N\), for every real \(\tau\). Consequently

\[
S(\rho_\tau)=\log M_N,
\qquad \|\rho_\tau\|_{\rm op}=M_N^{-1}.
\tag{3}
\]

There is no Gram normalization loss. At fixed rank, every momentum derivative of \(U_\tau\) is bounded by finite products of the fixed matrices \(B_j\), through unitary Duhamel formulas. Therefore \(J_\tau\chi\) is a Schwartz vector. Fourier transformation preserves this property, and invariant compact spatial cutoffs approximate it in the physical quadratic-form domain. All following differentiations and integrations by parts are legitimate on these vectors.

## Initial quadratic coefficient

For one real adjoint fermion flavor \(r\), let

\[
Q_r^a=\frac i2\sum_{b,c}f^{abc}\psi_r^b\psi_r^c.
\]

A common sign convention for all gauge generators has no effect below. The exact single-flavor Casimir is

\[
\sum_a(Q_r^a)^2=\frac{Nd}{4}\,1.
\tag{4}
\]

To verify it, expand the four Majoranas using the CAR. The scalar contraction gives \(\sum_{a,b,c}(f^{abc})^2/8=Nd/4\). The degree-two component vanishes by symmetry of its coefficient, and the degree-four component vanishes by the Jacobi identity, equivalently the fully antisymmetrized contraction of the two structure constants.

The density \(\rho_*\) is invariant under rotations of the sixteen real flavors: their Clifford implementation commutes with the total gauge generators \(G_a=\sum_{r=1}^{16}Q_r^a\). Thus

\[
\sum_a\operatorname{Tr}(\rho_*Q_r^aQ_s^a)=c
\quad(r\ne s)
\]

is independent of the distinct flavors. Since \(G_a\rho_*=0\), summing over all flavors gives

\[
0=16\frac{Nd}{4}+16\cdot15\,c,
\qquad c=-\frac{Nd}{60}.
\tag{5}
\]

Diagonalizing a gamma matrix by a real flavor rotation gives eight signs \(+1\) and eight signs \(-1\), with \(B_{Ia}=\sum_r\epsilon_rQ_r^a\). Equations (4)–(5) imply

\[
\sum_a\operatorname{Tr}(\rho_*B_{Ia}^2)
=4Nd+\frac{16Nd}{60}
=\frac{64}{15}Nd,
\qquad
S_0:=\sum_j\operatorname{Tr}(\rho_*B_j^2)
=\frac{192}{5}Nd.
\tag{6}
\]

Only (6), rather than a scalar operator identity for \(\sum_jB_j^2\), is asserted for the mixture. The full-space upper bound used below is the already proved [color Casimir bound](gram-entropy.md#color-casimir-bound)

\[
R_B^2:=\left\|\sum_jB_j^2\right\|\le240Nd.
\tag{7}
\]

## Kinetic and regulator term

Multiplication by \(U_\tau(P)\) commutes with the physical kinetic operator \(|P|^2/(2N)\). Hence

\[
\langle T\rangle_{\rho_\tau}=\frac{9d\omega}{4}.
\tag{8}
\]

Put

\[
D_j(s)=e^{-is\alpha F(P)}B_je^{is\alpha F(P)},
\qquad
C_j=-iU_\tau^*\partial_jU_\tau
=\alpha\int_0^1D_j(s)\,ds.
\tag{9}
\]

Each \(C_j\) is Hermitian, and \(U_\tau^*X_jU_\tau=X_j-C_j\). The row and column norms of \((D_j(s))_j\) equal those of \((B_j)_j\), so

\[
\left\|\sum_jC_j^2\right\|\le\alpha^2R_B^2.
\]

The Gaussian derivative is real. Its cross term with \(-C_j\) in the squared norm of \(i\partial_j(\widehat\phi_\omega U_\tau\chi)\) has zero real part. This gives the exact nonnegative radius increment and its bound:

\[
0\le\langle M\rangle_{\rho_\tau}
-\frac{9dm^2}{4\omega}
=\frac{Nm^2}{2}\mathbb E_\omega
\sum_j\operatorname{Tr}(\rho_*C_j^2)
\le\frac{120m^2d\tau^2}{\omega^2}.
\tag{10}
\]

## Quadratic commutator bound

Let \(F(P)=q(h(P))\) in the Majorana convention of [normalized quartic control](normalized-quartic-control.md#quadratic-clifford-conjugation), and put \(H(P)=\|h(P)\|\). On the homogeneous quadratic Clifford subspace, including arbitrary matrix-valued row and column coefficients,

\[
\|i[F(P),\,\cdot\,]\|_{\rm cb}\le2H(P).
\tag{11}
\]

Here the norm bounds the restricted map; it is not a norm bound for commutation on the entire fermion algebra. To prove (11), conjugation by a quadratic fermion unitary induces a real orthogonal Majorana transformation with a real skew generator \(K\) of norm \(H(P)\). For a real linear map \(A\), its degree-two Clifford map \(\Lambda^2A\) has completely bounded norm at most \(\|A\|^2\). This follows by an orthogonal dilation and normalized auxiliary trace for contractions, followed by scaling, as in the cited proof.

For \(H(P)>0\), the derivative of the degree-two action is

\[
\mathcal L_K
=\frac{H(P)}2
\left[\Lambda^2(1+K/H(P))
-\Lambda^2(1-K/H(P))\right].
\]

Because \(K\) is real skew, \(\|1\pm K/H(P)\|^2\le2\). The triangle inequality proves (11); the zero-generator case is immediate. Iteration gives

\[
\|\partial_\alpha^k D(s)\|_{\rm row},\quad
\|\partial_\alpha^k D(s)\|_{\rm col}
\le(2sH(P))^kR_B,
\qquad k=0,1,2.
\tag{12}
\]

These estimates hold at every real \(\alpha\), since unitary conjugation preserves the starting row and column norms.

## Finite Yukawa gain

The physical Yukawa operator is \(F(X)=\sum_jX_jB_j\), with no change to its ordering. Direct Gaussian integration by parts, using \(\partial_jD_j(1)=i[D_j(1),C_j]\), gives

\[
\begin{aligned}
\langle F(X)\rangle_{\rho_\tau}
&=-\frac12\mathbb E_\omega\sum_j
\operatorname{Tr}\rho_*\{D_j(1),C_j\}\\
&=-\alpha\int_0^1\mathbb E_\omega
\sum_j\operatorname{Re}\operatorname{Tr}
\bigl(\rho_*D_j(1)D_j(s)\bigr)\,ds.
\end{aligned}
\tag{13}
\]

This formula does not assume that \(\rho_*\) commutes with \(F(P)\). For example, before the integration by parts the integrand is \(-D_j(1)C_j+iD_j(1)\partial_j\log\widehat\phi_\omega\); the derivative term contributes one half of the commutator and leaves exactly the anticommutator in (13).

For fixed \(P,s\), let the summed real trace in (13) be \(g_s(\alpha,P)\). Equation (12) and row-column Cauchy–Schwarz imply

\[
|\partial_\alpha^2g_s(\alpha,P)|
\le4(1+s)^2H(P)^2R_B^2.
\tag{14}
\]

At zero, \(g_s(0,P)=S_0\). Its first derivative is linear in \(P\), so its centered Gaussian expectation vanishes. Taylor's theorem with the uniform second-derivative bound, followed by \(\int_0^1(1+s)^2ds=7/3\), gives

\[
\left|\langle F\rangle_{\rho_\tau}+\alpha S_0\right|
\le\frac{14}{3}|\alpha|^3R_B^2
\mathbb E_\omega H(P)^2.
\tag{15}
\]

The Gaussian net estimate in [correlated control](correlated-control.md#uniform-yukawa-gain), applied to \(P/N\), whose coordinate variance is \(\omega/(2N)\), gives

\[
\mathbb E_\omega H(P)^2\le13284N^2\omega.
\]

Equations (6)–(7) therefore prove the fully normalized estimate

\[
\boxed{\quad
\left|\langle F\rangle_{\rho_\tau}
+\frac{192d\tau}{5\omega}\right|
\le\frac{14878080d|\tau|^3}{\omega^2}.
\quad}
\tag{16}
\]

It holds for every real \(\tau\). In particular the first energy derivative is strictly negative and extensive, with a uniform finite-parameter remainder.

## Total energy and spectral count

The [quartic theorem](unitary-quartic-control.md) holds for every initial fermion density and every real parameter:

\[
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9d}{\omega^2}\right|
\le(28800+3600\sqrt2)\frac{d\tau^2}{\omega^3}
+1440000\frac{d\tau^4}{\omega^4}.
\tag{17}
\]

Combining (8), (10), (16), and (17), for \(\tau\ge0\), gives

\[
\begin{aligned}
\frac{\langle H_{N,m}\rangle_{\rho_\tau}}d
\le{}&\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac9{\omega^2}-\frac{192\tau}{5\omega}
+\frac{120m^2\tau^2}{\omega^2}\\
&+(28800+3600\sqrt2)\frac{\tau^2}{\omega^3}
+14878080\frac{\tau^3}{\omega^2}
+1440000\frac{\tau^4}{\omega^4}.
\end{aligned}
\tag{18}
\]

The fixed choices \(\omega=2\), \(\tau=10^{-3}\), and \(0\le m\le1\) imply

\[
\boxed{\quad
S(\rho_\tau)=\log M_N,
\qquad
\langle H_{N,m}\rangle_{\rho_\tau}
\le d\left(\frac{27}{4}+\frac{9m^2}{8}-\frac1{100}\right).
\quad}
\tag{19}
\]

For an entirely rational check, using \(\sqrt2<3/2\), the correction in (18) relative to \(27/4+9m^2/8\) is at most \(-1117539/10^8<-1/100\). No parameter depends on rank.

Let \(b_m=27/4+9m^2/8-1/100\). For positive mass, Gibbs variation and positivity of the unshifted Hamiltonian yield respectively

\[
p_{N,m}(\beta)\ge\frac{\log M_N}{N^2}
-\beta\frac d{N^2}b_m,
\tag{20}
\]

\[
\boxed{\quad
\operatorname{rank}\mathbf1_{[0,du]}(H_{N,m})
\ge\left(1-\frac{b_m}{u}\right)M_N,
\qquad u>b_m.
\quad}
\tag{21}
\]

For (21), Markov's inequality gives weight at least \(1-b_m/u\) in the indicated spectral interval, and (3) bounds that weight by the spectral rank divided by \(M_N\). The trial estimate is an average-energy bound, not a claim that its entire \(M_N\)-dimensional range has the energy bound (19).

With the [reference entropy limit](cutoff-rank-comparison.md), (20) gives a rank-first lower pressure envelope \(s_F-\beta b_m\). This improves the undressed Gaussian entropy-energy pair by a definite energy amount while preserving its entropy. The threshold is still positive; no new vanishing-energy exponent, upper thermal bound, rank-limit existence, or ordered mass-removal theorem is inferred.
