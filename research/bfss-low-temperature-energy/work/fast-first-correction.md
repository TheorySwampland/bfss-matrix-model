# Fast first correction

For a frozen two-block normal fiber, the first Yukawa correction has an exact norm of order \(N/r^{3/2}\) at fixed block fractions. Its formal second-order energy overcancels the Gaussian quartic. Nevertheless, optimizing every scalar additive first-correction trial gives only an \(O(N)\) energy gain and leaves the planar Gaussian quartic unchanged. These are exact finite-rank statements about the frozen flat fiber.

The [entry](../ENTRY.md), [problem](../input/problem.md), [normal-cloud energy calculation](normal-cloud-energy.md), and [root Yukawa coefficient](fermion-weighted-gap.md#root-coefficient) fix the conventions. Internal bosons are frozen at zero here; all internal and relative-center fermions remain. No physical Born–Oppenheimer cancellation or geometric kinetic estimate is inferred. The complete source passed an [independent review](fast-first-correction-review.md).

## Frozen model

Let \(N=n_1+n_2\), \(h=n_1n_2\), and let the two commuting block centers have separation \(rn\), where \(r>0\) and \(|n|=1\). The slow color space \(\mathfrak s\) consists of block-diagonal traceless Hermitian matrices; the fast color space \(\mathfrak f\) consists of off-block Hermitian matrices. Thus

\[
\dim_{\mathbb R}\mathfrak f=2h,
\qquad
[\mathfrak s,\mathfrak s]\subset i\mathfrak s,
\quad
[\mathfrak s,\mathfrak f]\subset i\mathfrak f,
\quad
[\mathfrak f,\mathfrak f]\subset i\mathfrak s.
\tag{1}
\]

The normal bosons satisfy \(n\cdot Z_{12}=0\). Choose eight real orthonormal vectors \(u\in n^\perp\) and an orthonormal Hermitian basis \(t\) of \(\mathfrak f\). There are \(d_{\rm b}=16h\) orthonormal real normal coordinates \(x_j\), all with oscillator frequency \(r\). Let \(\phi_r\) be their normalized scalar Gaussian, with variance \((2Nr)^{-1}\) per coordinate. Let \(\Omega_F\) be the full fast fermion sea, and let \(\mathcal H_{\rm s}\) retain the complete slow fermion space. Write

\[
J\chi=\phi_r\otimes\Omega_F\otimes\chi,
\qquad P=JJ^*,
\qquad \chi\in\mathcal H_{\rm s}.
\tag{2}
\]

The shifted fast Hamiltonian is

\[
H_0=r\sum_{j=1}^{d_{\rm b}}a_j^\dagger a_j+F_{\rm exc},
\qquad H_0J=0.
\tag{3}
\]

Every fast fermion excitation has energy \(r\), and every slow fermion has energy zero. The bosonic zero-point energy and the center fermion energy have already canceled.

By (1), the center-linear commutator is off block and \([Z_I,Z_J]\) is block diagonal. Their inner product is zero pointwise. Consequently the bosonic center–cross cubic vanishes identically, and the complete perturbation in this frozen fiber is

\[
H_{\rm fr}=H_0+F_1(Z)+V_4(Z),
\qquad
F_1(Z)=\sum_jx_jB_j,
\qquad
V_4(Z)=\frac N2\sum_{I<J}\|[Z_I,Z_J]\|_{\rm HS}^2.
\tag{4}
\]

This is a fiber model, not a trial vector with localized internal bosons in the complete physical Hilbert space.

## Exact Yukawa coefficient

For \(j=(t,u)\), put \(C_t(X)=i[t,X]\), a real skew operator on Hermitian color space. The exact coefficient is

\[
B_{t,u}=\frac i2\psi^{\mathsf T}
(\Gamma(u)\otimes C_t)\psi.
\tag{5}
\]

Because \(t\in\mathfrak f\), the color operator \(C_t\) only exchanges \(\mathfrak s\) and \(\mathfrak f\). Define \(D_t=C_t|_{\mathfrak s}:\mathfrak s\to\mathfrak f\). In (5) the two off-diagonal blocks combine to give a bilinear with one slow and one fast Majorana. Hence \(B_{t,u}\Omega_F\chi\) has exactly one fast fermion excitation, independently of \(\chi\).

The fast-vacuum covariance is

\[
\langle\psi_{\rm f}\psi_{\rm f}^{\mathsf T}\rangle
=\frac12(1-Q_{\rm f}),
\qquad
Q_{\rm f}=-\operatorname{sgn}(\Gamma(n)\otimes iC_q),
\tag{6}
\]

where \(q\) is the block-scalar color matrix whose eigenvalue difference is \(r\). The identity part of this covariance gives the scalar \(4\operatorname{Tr}(D_t^{\mathsf T}D_t)\) in \(P_FB_{t,u}^2P_F\): the spin trace is \(16\), and the two Majorana contractions supply a factor \(1/4\).

The part involving \(Q_{\rm f}\) is a slow quadratic Clifford operator. Its color coefficient, after summing over \(t\), is proportional to

\[
\sum_{t\in\mathfrak f}D_t^{\mathsf T}C_qD_t=0
\quad\hbox{on }\mathfrak s.
\tag{7}
\]

For a direct proof, \(C_q\) annihilates \(\mathfrak s\). The double-commutator identity reduces the left side of (7), up to a nonzero scalar factor, to the restriction of \(\sum_t[C_t,[C_q,C_t]]\) to \(\mathfrak s\). In the normalized real and imaginary root basis,

\[
\sum_{t\in\mathfrak f}[t,[q,t]]
=-2r\,\operatorname{diag}(n_2\,1_{n_1},-n_1\,1_{n_2}).
\tag{8}
\]

This matrix commutes with every element of \(\mathfrak s\), proving (7). The spin factor is the same for every \(t\); normality gives \(\Gamma(u)\Gamma(n)\Gamma(u)=-\Gamma(n)\). No assumption about the slow fermion state enters the cancellation.

The normalized color Casimir gives \(\operatorname{Tr}_{\mathfrak{su}(N)}C_t^{\mathsf T}C_t=2N\). Its two off-diagonal blocks have equal Hilbert–Schmidt norm, so

\[
\operatorname{Tr}D_t^{\mathsf T}D_t=N.
\tag{9}
\]

Summing over \(2h\) color directions and eight normal spatial directions proves the operator identity

\[
\boxed{
P_F\sum_{j=1}^{16h}B_j^2P_F=64Nh\,P_F.
}
\tag{10}
\]

Here and below \(P_F\) is the fast fermion vacuum projector tensored with the identity on \(\mathcal H_{\rm s}\). The identity retains every slow fermion label.

## Resolvent correction

Acting on the Gaussian, \(x_j\phi_r=(2Nr)^{-1/2}|1_j\rangle\), with orthonormal one-boson states. Each \(B_jP_F\) creates one fast fermion. Thus

\[
H_0F_1J=2rF_1J,
\qquad
J^*F_1^2J=\frac{32h}{r}\,1_{\mathcal H_{\rm s}}.
\tag{11}
\]

The reduced inverse of \(H_0\) is well defined on these vectors. It follows that

\[
\boxed{\begin{aligned}
\|H_0^{-1}F_1J\chi\|^2
&=\frac{8h}{r^3}\|\chi\|^2,\\
J^*F_1H_0^{-1}F_1J
&=\frac{16h}{r^2}\,1_{\mathcal H_{\rm s}}.
\end{aligned}}
\tag{12}
\]

The pure-cross Gaussian quartic is

\[
J^*V_4J=V_0\,1_{\mathcal H_{\rm s}},
\qquad
V_0=\frac{7h}{r^2}.
\tag{13}
\]

Indeed specialize the exact normal quartic contraction to the bipartite color graph. All spatial projectors coincide and have rank eight, so every path coefficient is \(8^2-8=56\). Its squared inverse-gap row sum gives

\[
V_0=\frac7{Nr^2}(n_1n_2^2+n_2n_1^2)=\frac{7h}{r^2}.
\tag{14}
\]

Consequently the full frozen second-order expression is

\[
\boxed{
J^*V_4J-J^*F_1H_0^{-1}F_1J
=-\frac{9h}{r^2}\,1_{\mathcal H_{\rm s}}.
}
\tag{15}
\]

For \(N=2\), this reads \(14/(Nr^2)-32/(Nr^2)=-18/(Nr^2)\). It is a negative frozen-fiber coefficient. It is not a vanishing physical static potential: the omitted geometric and slow-derivative terms matter at this order.

## Exact additive compression

The large norm in (12) is not the only obstacle to an additive correction. Its optimized energy can be computed exactly.

Let \(\Pi_1\) project onto the one-boson oscillator space, retaining all fermions. Then

\[
\boxed{
\Pi_1V_4\Pi_1
=\left(1+\frac4{d_{\rm b}}\right)V_0\,\Pi_1.
}
\tag{16}
\]

To prove this, write \(\sigma^2=(2Nr)^{-1}\). Gaussian integration by parts gives

\[
\langle1_j|V_4|1_k\rangle
=\delta_{jk}V_0+\sigma^2\mathbb E(\partial_j\partial_kV_4).
\tag{17}
\]

The symmetric matrix \(\mathbb E\nabla^2V_4\) is invariant under \(SO(8)\) on the normal spatial directions and under \(S(U(n_1)\times U(n_2))\) on the cross matrices. Its only invariant real symmetric quadratic form is a multiple of \(\sum_I\operatorname{Tr}Z_I^2\): spatial invariance forces a Kronecker delta, and left and right block-unitary invariance forces the Hilbert–Schmidt form on each rectangular block. The scalar coefficient follows from quartic homogeneity:

\[
\sigma^2\mathbb E\Delta V_4
=\mathbb E(x\cdot\nabla V_4)=4V_0.
\tag{18}
\]

Equations (17)–(18) prove (16).

Define the second isometry

\[
J_1=\sqrt{\frac r{32h}}\,F_1J.
\tag{19}
\]

It has range in the one-boson, one-fast-fermion sector and is orthogonal to \(J\). The compression to \(J\mathcal H_{\rm s}\oplus J_1\mathcal H_{\rm s}\) is exactly

\[
\boxed{
\begin{pmatrix}J^*\\J_1^*\end{pmatrix}
H_{\rm fr}
\begin{pmatrix}J&J_1\end{pmatrix}
=
\begin{pmatrix}
V_0&\sqrt{32h/r}\\
\sqrt{32h/r}&V_0+2r+7/(4r^2)
\end{pmatrix}
\otimes1_{\mathcal H_{\rm s}}.
}
\tag{20}
\]

The diagonal \(F_1\) matrix elements vanish by bosonic parity, as do the off-diagonal \(H_0,V_4\) elements. Equations (11), (16), and (19) give the remaining entries.

Put \(\delta=2r+7/(4r^2)\). Optimizing arbitrary normalized vectors in this complete two-copy compression, including different slow fermion labels in the two components, gives

\[
E_{\rm add}
=V_0+\frac\delta2
-\sqrt{\frac{\delta^2}{4}+\frac{32h}{r}},
\qquad
0\le V_0-E_{\rm add}\le\sqrt{\frac{32h}{r}}.
\tag{21}
\]

Thus if \(n_1/N\to f\in(0,1)\) at fixed \(r\),

\[
\boxed{
\lim_{N\to\infty}\frac{E_{\rm add}}{N^2}
=\frac{7f(1-f)}{r^2}.
}
\tag{22}
\]

This includes every scalar multiple of the first resolvent correction, even when that multiple depends on rank. It also allows different slow fermion vectors in the original and correction components. Additive first-order dressing cannot reduce this frozen planar quartic coefficient.

## Unitary first derivative

The same first derivative has a norm-preserving exponential realization. Let \(F_0\) be the unshifted center fermion Hamiltonian and define

\[
S(Z)=-\frac{[F_0,F_1(Z)]}{2r^2}.
\tag{23}
\]

This is anti-Hermitian and linear in the bosonic coordinates. On the one-particle fermion space, \(F_1\) connects only the zero-energy slow space to the fast eigenvalues \(+r,-r\). The quadratic Clifford commutator gives

\[
\operatorname{ad}_{F_0}^2F_1=r^2F_1,
\qquad
[F_0,S]=-\frac12F_1,
\qquad
SJ=-H_0^{-1}F_1J.
\tag{24}
\]

Multiplication by \(e^S\) therefore preserves the norm exactly while realizing the desired first derivative. For the uncut Gaussian, the coefficient of \(\varepsilon^2\) in \(\langle e^{-\varepsilon S}(H_0+\varepsilon F_1)e^{\varepsilon S}\rangle\) is \(-16h/r^2\). More explicitly, the center-fermion contribution is \(+8h/r^2\), the oscillator kinetic derivative contributes \(+8h/r^2\), and the Yukawa contribution is \(-32h/r^2\). The bosonic oscillator potential commutes with \(S\).

Every scalar multiplication expectation, including the complete quartic, regulator, and any scalar cutoff, is exactly unchanged by this pointwise fermion unitary. The [unitary fast-correction theorem](unitary-fast-correction.md) now bounds the full frozen exponential remainder uniformly in rank, with error \(O((N^2-1)r^{-5})\) in the energy compression. The physical geometric cost and internal bosonic motion remain separate requirements for a dressed-cloud construction; the frozen result does not establish their cancellation or a physical remainder bound.
