# Gaussian pointer normalization check

This independently owned continuation-18 message audits only the Gaussian pointer normalization, its entropy bound, and the Shannon entropy of the countable cube label in [the working construction](rank-response18.md), under [the instrument review assignment](gaussian-instrument-response18.md). The complete entry and problem were read in the preceding assignment; the two current messages were read in full. No Hamiltonian form-domain or rank-transfer conclusion is audited here. No other message, work source, canonical file, or commit is changed.

**Verdict.** The stated phase covariance, pointer second moments, optimized oscillator entropy bound, and coefficient \(45\) in the label bound are correct. The required finiteness can be proved before every entropy subtraction. The unmeasured pointer entropy and the Shannon entropy of its binned position outcome require separate arguments; one is not generally an upper bound for the other. A binned branch must remain the integral of continuum Kraus outputs used in the working construction.

## Normalization

Write \(D=45\), use Hilbert–Schmidt orthonormal coordinates on \(\operatorname{Sym}_9\), and set

\[
g_\epsilon(z)=(2\pi\epsilon^2)^{-D/4}
e^{-|z|^2/(4\epsilon^2)},
\qquad p_z=-i\nabla_z.
\tag{1}
\]

The pointer Hilbert space is \(L^2(\mathbb R^D)\), with \(D\) canonical coordinate–momentum pairs and \(\hbar=1\). Direct Gaussian integration gives

\[
\|g_\epsilon\|_2=1,
\quad \langle z_a\rangle=\langle p_{z,a}\rangle=0,
\quad \langle z_az_b\rangle=\epsilon^2\delta_{ab},
\quad \langle p_{z,a}p_{z,b}\rangle
=\frac{\delta_{ab}}{4\epsilon^2}.
\tag{2}
\]

In particular the covariance of the position outcome is \(\epsilon^2 I_D\), whereas the covariance of the random phase is \(I_D/(4\epsilon^2)\). These are different Gaussian distributions.

Let \(A=(A_1,\ldots,A_D)\) be the commuting multiplication operators \(Q_L\) for a fixed color cut. The unitary controlled translation is defined directly by joint spectral calculus:

\[
U_A=e^{-iA\cdot p_z},
\qquad
(U_A\Psi)(X,z)=\Psi(X,z-A(X)).
\tag{3}
\]

Its definition needs no boundedness of \(A\). With initial pointer vector \(g_\epsilon\), tracing out the pointer multiplies a system matrix element between joint spectral values \(a,a'\) by

\[
\int_{\mathbb R^D}g_\epsilon(y-a)g_\epsilon(y-a')\,dy
=e^{-|a-a'|^2/(8\epsilon^2)}.
\tag{4}
\]

This is the characteristic function of a centered Gaussian \(\xi\) with covariance \(I_D/(4\epsilon^2)\). Therefore the forgotten channel is exactly

\[
\mathcal G_{A,\epsilon}(\sigma)
=\int e^{i\xi\cdot A}\sigma e^{-i\xi\cdot A}\,
d\nu_\epsilon(\xi),
\qquad \operatorname{Cov}(\nu_\epsilon)=\frac{I_D}{4\epsilon^2}.
\tag{5}
\]

The sign of \(\xi\) is immaterial because the Gaussian is centered and symmetric. Hilbert–Schmidt orthonormal coordinates are essential to the identity covariance in (2) and (5); unweighted upper-triangular matrix entries would not give these constants.

For the full Gram observable, the spectral position-outcome law is instead

\[
Y=Q+G,
\qquad G\sim\mathcal N(0,\epsilon^2I_D),
\tag{6}
\]

where this statement means convolution of the joint spectral probability law of \(Q\) in the input state with the independent classical Gaussian. No simultaneous measurement of noncommuting system observables is being assumed.

## Pointer moment

Let \(\eta_L\) be the final pointer state obtained from \(\rho_L\otimes|g_\epsilon\rangle\langle g_\epsilon|\) using (3). It is the mixture of translated pure Gaussian vectors with mixing law equal to the joint spectral law of \(Q_L\). Thus

\[
\begin{aligned}
\operatorname{Tr}\eta_L|z|^2
&=D\epsilon^2+\operatorname{Tr}\rho_L|Q_L|^2
\le D\epsilon^2+C_Q,\\
\operatorname{Tr}\eta_L|p_z|^2
&=\frac{D}{4\epsilon^2}.
\end{aligned}
\tag{7}
\]

The first line includes no cross term because the initial pointer is independent of the system and has zero position mean. The second line is exact because translations commute with pointer momentum. The assumed second moment of \(Q_L\) justifies these identities as quadratic-form expectations. No system momentum moment or higher Gram moment is needed for (7).

The same \(C_Q\) works for every orthogonal color cut. Pointwise \(0\le Q_L\le Q\), and

\[
\operatorname{tr}(Q^2)-\operatorname{tr}(Q_L^2)
=\operatorname{tr}[(Q-Q_L)(Q+Q_L)]\ge0.
\tag{8}
\]

The last inequality uses positivity of the trace of a product of two positive semidefinite matrices, not commutativity of the two matrices. Hence the full Gram second-moment bound already controls \(\langle|Q_L|^2\rangle\). The stronger radial second-moment bound supplied in the working setup also suffices.

## Entropy finiteness

A useful countable elementary lemma avoids every premature subtraction. If \(r=(r_i)\) and \(q=(q_i)\) are probability laws on a countable set, every \(q_i>0\), and

\[
\sum_i r_i(-\log q_i)<\infty,
\tag{9}
\]

then \(H(r)<\infty\) and \(H(r)\le\sum_i r_i(-\log q_i)\). To prove it, choose increasing finite sets exhausting the index set and replace their complements by one tail atom. The ordinary finite-dimensional Gibbs inequality bounds the entropy of each such coarse law by its coarse cross entropy. The latter is at most the full expression in (9), since \(q_{\rm tail}\ge q_i\) for every index in the tail. The coarse entropies tend to \(H(r)\); equivalently, their explicit tail term tends to zero and the finite partial entropy sums increase to the countable entropy. This proves finiteness without writing a countable relative entropy as a difference of two possibly infinite series.

For \(\omega>0\), let

\[
\mathsf N_\omega
=\frac{|p_z|^2+\omega^2|z|^2}{2\omega}-\frac D2.
\tag{10}
\]

This is the total occupation of \(D\) ordinary oscillators. Equation (7) gives finite \(\operatorname{Tr}\eta_L\mathsf N_\omega\). Dephase \(\eta_L\) in the oscillator number basis, with diagonal distribution \(r_{\boldsymbol\ell}\), \(\boldsymbol\ell\in\mathbb N_0^D\). Against the reference

\[
q_{\boldsymbol\ell}=(1-e^{-s})^D e^{-s|\boldsymbol\ell|},
\qquad s>0,
\tag{11}
\]

the cross entropy is

\[
s\operatorname{Tr}\eta_L\mathsf N_\omega
-D\log(1-e^{-s})<\infty.
\tag{12}
\]

The lemma establishes finite \(H(r)\). Moreover \(S(\eta_L)\le H(r)\), also as an extended-entropy inequality: apply concavity of \(-u\log u\) to each diagonal matrix element in a spectral decomposition and sum the resulting nonnegative terms. Consequently \(S(\eta_L)\) is finite before optimizing (12) or subtracting any entropy.

Optimizing in \(s\) gives the usual occupation bound

\[
S(\eta_L)\le
Dg\!\left(\frac{\operatorname{Tr}\eta_L\mathsf N_\omega}{D}\right),
\qquad g(u)=(1+u)\log(1+u)-u\log u.
\tag{13}
\]

The zero-occupation case follows by support in the oscillator vacuum, or by taking \(s\to\infty\). Put \(A_0=D\epsilon^2+C_Q\), \(B_0=D/(4\epsilon^2)\), and choose \(\omega=\sqrt{B_0/A_0}\). Then

\[
\operatorname{Tr}\eta_L\mathsf N_\omega
\le\sqrt{A_0B_0}-\frac D2
=\frac D2\left(\sqrt{1+\frac{C_Q}{D\epsilon^2}}-1\right).
\tag{14}
\]

Since \(g\) is increasing, this proves exactly the proposed bound

\[
\boxed{
S(\eta_L)\le E_\epsilon
:=45g\!\left(
\frac{\sqrt{1+C_Q/(45\epsilon^2)}-1}{2}
\right).}
\tag{15}
\]

No Gaussianity of the final pointer state is assumed. The oscillator occupation bound applies to every state with the moments in (7). For \(0<\epsilon\le1\), the elementary inequality \(g(u)\le1+\log(1+u)\) gives, for example,

\[
E_\epsilon\le D\log(1/\epsilon)
+D\left[1+\log\frac{1+\sqrt{1+C_Q/D}}2\right].
\tag{16}
\]

## Countable label

Let \(J\in\mathbb Z^D\) be the half-open-cube label specified in the working construction. Then \(Y\in\epsilon(J+[-1/2,1/2)^D)\), so

\[
|\epsilon J-Y|\le\frac{\sqrt D\epsilon}{2},
\qquad
\epsilon^2\mathbb E|J|^2
\le2\mathbb E|Y|^2+\frac D2\epsilon^2
\le2C_Q+\frac{5D}{2}\epsilon^2.
\tag{17}
\]

Here \(\mathbb E|Y|^2=\langle|Q|^2\rangle+D\epsilon^2\), by (6). Thus the classical label has a finite second moment at each positive \(\epsilon\).

Use the strictly positive lattice reference

\[
r_j^{(\epsilon)}
=\frac{e^{-\epsilon^2|j|^2}}{\mathcal Z_\epsilon},
\qquad
\mathcal Z_\epsilon
=\left(\sum_{k\in\mathbb Z}e^{-\epsilon^2k^2}\right)^D.
\tag{18}
\]

Monotonicity of the Gaussian on the positive half-line gives

\[
\sum_{k\in\mathbb Z}e^{-\epsilon^2k^2}
\le1+\frac{\sqrt\pi}{\epsilon}
\le\frac{1+\sqrt\pi}{\epsilon}
\qquad(0<\epsilon\le1).
\tag{19}
\]

Apply the countable lemma to \(p_j=\mathbb P(J=j)\) and the reference (18). Equations (17)–(19) first establish finite \(H(p)\), then give the explicit bound

\[
\boxed{
H(p)\le D\log(1/\epsilon)
+2C_Q+\frac{5D}{2}+D\log(1+\sqrt\pi).}
\tag{20}
\]

In particular the coefficient is exactly \(D=45\), independent of rank and of the color-cut dimension. The displayed additive constant is deliberately coarse and uniform on \(0<\epsilon\le1\). This proof uses no differential entropy, no finite-label surrogate, and no assumption that \(H(p)\) was finite.

## Continuum and bin distinction

The following distinctions are necessary for the later entropy bookkeeping.

* The final pointer state is unmeasured when (7)–(15) are applied; it is generally mixed. A pointer position measurement can create classical outcome entropy even from a pure pointer; therefore \(H(p)\le S(\eta_L)\) is not a valid general claim. The independent lattice argument above is needed.
* Measuring the continuous pointer gives continuum Kraus density \(K_y=g_\epsilon(y-Q)\). Forgetting its outcome gives the random-phase channel (5). Binning and then forgetting gives exactly the same channel because the cubes partition pointer space.
* A retained bin gives \(\omega_j=\int_{C_j}K_y\rho K_y\,dy\). Replacing this integral by \(\sqrt{\int_{C_j}K_y^2dy}\,\rho\,\sqrt{\int_{C_j}K_y^2dy}\) generally changes the channel. The finite-entropy conclusions here apply to the integral instrument as written.
* The global bin law \(p_j\) is the law of \(Q+G\). The auxiliary pointer used for a marginal on \(L\) instead has the spectral law of \(Q_L+G\). Its purpose is to realize the reduced forgotten channel. It need not reproduce the original retained global bins on that marginal.

For completeness, the numerical bounds also allow all output entropies to be proved finite before subtraction. The input cut entropy \(S(\rho_L)\) is finite by its established oscillator occupation bound. Purify \(\rho_L\) by a reference \(R\), append the pure pointer, and apply (3). The resulting reference–system–pointer state is pure, and therefore

\[
S(\bar\rho_L)=S(R\text{ pointer})
\le S(R)+S(\eta_L)
=S(\rho_L)+S(\eta_L)<\infty.
\tag{21}
\]

This proves finiteness without first subtracting \(S(\rho_L)\). The phase representation (5) then gives entropy increase under the forgotten channel. One direct finite-entropy justification is to average \(D(U_\xi\rho_LU_\xi^*\Vert\bar\rho_L)\ge0\): Tonelli applies to the nonnegative cross-entropy operator \(-\log\bar\rho_L\), and its averaged expectation is \(S(\bar\rho_L)<\infty\). Hence

\[
0\le\Delta_L:=S(\bar\rho_L)-S(\rho_L)\le E_\epsilon.
\tag{22}
\]

Across a color cut, \(Q=Q_L+Q_{L^\perp}\) makes every phase a product of the corresponding local bosonic unitaries. Tracing out the other side therefore gives exactly (5) on \(\rho_L\), even when the original cut is correlated. This use of the auxiliary pointer leaves the original fermion factor intact.

Finally let \(\sigma_j=(\rho_j)_L\). Since \(\bar\rho_L=\sum_jp_j\sigma_j\) has finite entropy, extended concavity gives

\[
\sum_jp_jS(\sigma_j)\le S(\bar\rho_L)<\infty.
\tag{23}
\]

Every positive-weight branch entropy is therefore finite. The finite label entropy (20) now yields the countable Holevo bound. More explicitly, \(\bar\rho_L\ge p_j\sigma_j\) gives \(D(\sigma_j\Vert\bar\rho_L)\le-\log p_j\), and finite cross entropies justify averaging the identity:

\[
0\le\chi_L:=S(\bar\rho_L)-\sum_jp_jS(\sigma_j)
=\sum_jp_jD(\sigma_j\Vert\bar\rho_L)
\le H(p).
\tag{24}
\]

Thus the average retained-branch entropy change is the distinct quantity

\[
\delta S_L=\Delta_L-\chi_L,
\qquad -H(p)\le\delta S_L\le E_\epsilon.
\tag{25}
\]

Equations (21)–(25) show the finiteness order explicitly. No claim about individual continuum-output entropy is required for this countable-bin argument, and no finite Shannon entropy is assigned to an exact real-valued outcome.
