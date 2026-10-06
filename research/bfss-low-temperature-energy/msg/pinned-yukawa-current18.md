# Yukawa current and commutator bound

Lacia read the complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and [Yukawa instrument task](pinned-yukawa-instrument-task18.md). This branch owns only this message. The exact current has a rank-uniform summed-square bound of order \(N^3\). A separate finite-frequency argument gives a summed commutator bound of order \(N^3R^2\), which is stronger than using the many-body norm of \(F\). Together with the independently checked [exact kinetic channel](pinned-yukawa-kinetic18.md), it yields an \(O(\sqrt N)\) bound for the surviving kinetic connection work at the original fixed-mass Gibbs state. No scalar IMS cancellation is assumed.

## Current normalization

Let \(d=N^2-1\), \([t^a,t^b]=if^{abc}t^c\), and \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). Then \(f^{abc}\) is real and totally antisymmetric, and \(f^{acd}f^{bcd}=2N\delta_{ab}\). Expanding the prescribed color trace gives

\[
\begin{aligned}
F
&=-\frac12\operatorname{Tr}
\sum_{I,\alpha,\beta}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]
=\frac i2\sum_{I,a,b,c,\alpha,\beta}
x_I^af^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,\\
J_I^a:=\partial_{x_I^a}F
&=\frac i2f^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,
\qquad F=\sum_{I,a}x_I^aJ_I^a.
\end{aligned}
\tag{1}
\]

The positive sign follows from \(\operatorname{Tr}(t^b[t^a,t^c])=-if^{abc}\). Each current is a coordinate-independent Hermitian quadratic Clifford operator on the full fermion factor. These finite-rank operators have no bosonic domain issue.

Fix \(I\). The real symmetric \(\Gamma^I\) has eight eigenvalues of each sign, since any other gamma matrix conjugates it to its negative. After a real orthogonal spinor change, define the two standard color charges

\[
Q_\pm^a=-\frac i2f^{abc}\sum_{r=1}^8
\chi_{\pm,r}^b\chi_{\pm,r}^c,
\qquad
J_I^a=Q_-^a-Q_+^a,
\qquad
Q_F^a=Q_+^a+Q_-^a.
\tag{2}
\]

The CAR give \([Q_\pm^a,Q_\pm^b]=if^{abc}Q_\pm^c\), and the even charges in the two sectors commute. The total charge is \(Q_F^a=-(i/2)f^{abc}\sum_\alpha\psi_\alpha^b\psi_\alpha^c\), independent of \(I\). No fermionic sector is assumed to be a singlet.

Pair the eight real species in one sector into four complex adjoint fermions, \(c_p^a=(\chi_{2p-1}^a+i\chi_{2p}^a)/\sqrt2\). Normal ordering introduces no scalar because \(f^{abb}=0\), and

\[
Q^a=-if^{abc}\sum_{p=1}^4c_p^{b\dagger}c_p^c,
\qquad
\mathcal F_8\simeq
\Lambda^\bullet(\mathfrak{sl}_N(\mathbb C)\otimes\mathbb C^4).
\tag{3}
\]

This is the standard exterior realization of the finite Clifford module; the construction by pairing the real modes is explicit here. The two sectors have dimensions \(2^{4d}\) each and together retain the original \(2^{8d}\) fermion dimension. The general exterior/spin construction is also recorded in [Panyushev, section 2](https://arxiv.org/abs/math/0001161); no decomposition theorem from that paper is needed below.

## Sector Casimir

Use positive roots \(e_i-e_j\), \(i<j\), of squared length two, and \(\rho=\tfrac12\sum_{\alpha>0}\alpha\). Every weight of one adjoint exterior factor is \(\sum_{\alpha>0}s_\alpha\alpha\), with \(s_\alpha\in\{-1,0,1\}\). In four factors the coefficients lie between \(-4\) and \(4\). Thus every irreducible highest weight \(\lambda\) of (3) satisfies

\[
8\rho-\lambda\in
\sum_{\alpha>0}\mathbb Z_{\ge0}\alpha.
\tag{4}
\]

In the stated trace normalization the Casimir is \(C(\lambda)=(\lambda,\lambda+2\rho)\), without a factor \(1/2\). This follows directly by using the two root generators \((E_{ij}+E_{ji})/\sqrt2\) and \(i(E_{ji}-E_{ij})/\sqrt2\): their contribution on a highest-weight vector is \((\lambda,e_i-e_j)\), in addition to the Cartan square. In particular \(C_{\rm adj}=2N\), agreeing with the structure-constant normalization.

Since \(\lambda\) and \(8\rho\) are dominant, (4) gives \(C(\lambda)\le C(8\rho)\). The Euclidean Cartan coordinates \(\rho_i=(N+1-2i)/2\) give

\[
\|\rho\|^2=\frac{N(N^2-1)}{12},
\qquad
\sum_a(Q^a)^2
\le(8\rho,10\rho)I
=\frac{20}{3}N(N^2-1)I.
\tag{5}
\]

Finite-dimensional unitarity makes this an operator inequality on every irreducible summand and hence on the entire sector. Write \(C_F=\sum_a(Q_F^a)^2\). At the fixed spatial index, the exact identity is

\[
\sum_a(J_I^a)^2
=2\sum_a\bigl[(Q_+^a)^2+(Q_-^a)^2\bigr]-C_F
\le\frac{80}{3}N(N^2-1)I-C_F.
\tag{6}
\]

Summing nine valid inequalities, without simultaneously diagonalizing the gamma matrices, proves

\[
\boxed{
\sum_{I,a}(J_I^a)^2+9C_F
\le\Lambda_N I,
\qquad
\Lambda_N:=240N(N^2-1).
}
\tag{7}
\]

In particular \(\sum_{I,a}(J_I^a)^2\le240N^3I\) for every \(N\ge2\). The inequality is ambient and therefore holds in physical form expectations. The physical Gauss constraint does not set \(Q_F\) to zero separately from the bosonic charge. The independent [Casimir check](pinned-yukawa-current-casimir-check18.md) derives all constants and signs separately and also verifies that the single-direction bound in (6), after dropping \(C_F\), is sharp. No sharpness is claimed for the nine-direction constant.

## Quadratic Clifford frequency

Let \(D^a_{bc}=f^{abc}\), \(D_X=x^aD^a\), and introduce the real skew matrices on the \(16d\)-dimensional one-particle space

\[
M(X)=\sum_I\Gamma^I\otimes D_{X_I},
\qquad M_{Ia}=\Gamma^I\otimes D^a,
\qquad
\mathcal L(B)=\frac i2\psi^{\mathsf T}B\psi.
\tag{8}
\]

Then \(F=\mathcal L(M)\), \(J_I^a=\mathcal L(M_{Ia})\). Direct Clifford commutation gives

\[
[\mathcal L(B),\psi]=-iB\psi,
\qquad
[\mathcal L(B),\mathcal L(C)]=i\mathcal L([B,C]).
\tag{9}
\]

For example the color matrices obey \([D^a,D^b]=-f^{abc}D^c\), consistent with the minus sign between \(\mathcal L(I\otimes D^a)\) and the standard charge \(Q_F^a\).

The one-particle norm is much smaller than the generic many-body norm of \(F\). The eigenvalues of the Hermitian adjoint action of \(X\) are color eigenvalue differences, so

\[
\|D_X\|_{\rm op}
=\max_{r,s}|\lambda_r(X)-\lambda_s(X)|
\le\sqrt{2\operatorname{Tr}X^2},
\qquad
\|M(X)\|_{\rm op}\le3\sqrt2\,R.
\tag{10}
\]

Here \(R^2=\sum_I\operatorname{Tr}X_I^2\), and the last bound uses Cauchy–Schwarz over the nine flavors. At fixed \(X\), put \(U_t=e^{-itF(X)}\). Equation (9) implies

\[
U_t\psi U_t^*=e^{-tM}\psi,
\qquad
J_i(t):=U_tJ_iU_t^*
=\mathcal L(e^{tM}M_i e^{-tM}),
\tag{11}
\]

where \(i=(I,a)\). Each entry is a finite exponential sum with real frequencies of magnitude at most
\(\Omega_X:=2\|M(X)\|_{\rm op}\le6\sqrt2 R\).
The frequencies are differences of one-particle eigenfrequencies; no many-body spectral width is inserted.

Form the column operator \(\mathcal J_X(t):\mathcal H_F\to\mathcal H_F^{\oplus9d}\), \(v\mapsto(J_i(t)v)_i\). For every real \(t\),

\[
\|\mathcal J_X(t)\|^2
=\left\|\sum_iJ_i(t)^2\right\|
\le\Lambda_N,
\qquad
\mathcal J_X'(0)=\bigl(-i[F,J_i]\bigr)_i.
\tag{12}
\]

The bound follows by unitary conjugation of (7), rather than bounding the individual Fourier coefficients.

## Dimension-independent derivative bound

The required finite-frequency inequality has an elementary absolutely convergent formula. Define

\[
c_k=\frac{4(-1)^k}{\pi^2(2k+1)^2},
\qquad
t_k=\frac{(2k+1)\pi}{2\Omega},
\qquad k\in\mathbb Z.
\tag{13}
\]

For \(-1\le x\le1\), the half-integer Fourier series of \(ix\) is

\[
ix=\sum_{k\in\mathbb Z}c_k
e^{i(2k+1)\pi x/2},
\qquad
\sum_k|c_k|=1.
\tag{14}
\]

Indeed its coefficient is
\(\tfrac12\int_{-1}^1ix\,e^{-i(k+1/2)\pi x}\,dx
=4(-1)^k/[\pi^2(2k+1)^2]\).
The anti-periodic extension of \(ix\) is continuous at the interval endpoints. The coefficient series is absolutely summable, so it represents that continuous function uniformly, including the endpoints. Finally \(\sum_{k\in\mathbb Z}(2k+1)^{-2}=\pi^2/4\), giving the stated unit total variation.

For any finite operator-valued exponential sum \(B(t)\) with frequencies in \([-\Omega,\Omega]\), substituting each frequency into (14) gives the exact operator-norm convergent identity

\[
B'(0)=\Omega\sum_{k\in\mathbb Z}c_k B(t_k),
\qquad
\|B'(0)\|\le\Omega\sup_{t\in\mathbb R}\|B(t)\|.
\tag{15}
\]

The finite frequency sum can be interchanged with the absolutely summable series. This proves the derivative bound without a dimension factor or any appeal to an unbounded-generator norm. If \(\Omega=0\), the function is constant and the assertion is immediate.

Apply (15) to the column (12), then use (10). Since the square of its derivative norm is the operator norm of the positive commutator sum,

\[
\boxed{
\begin{aligned}
\sum_{I,a}[F,J_I^a]^*[F,J_I^a]
&\le4\|M(X)\|_{\rm op}^2\Lambda_N I\\
&\le72\Lambda_NR^2I
=17280N(N^2-1)R^2I.
\end{aligned}
}
\tag{16}
\]

This holds pointwise for every bosonic configuration and on the entire fermion factor. It therefore gives a multiplication-operator form bound on the full physical space as well. It is \(O(N^3R^2)\), not the stronger \(O(N^2R^2)\) bound that would suffice for \(O(1)\) total work.

## Consequence for the connection

The exact kinetic branch uses \(\tau=1/(8N^2)\) and the unital Gaussian dephasing map \(\Phi_s=e^{-s\operatorname{ad}_F^2}\). If its Hermitian averaged connection is written with the convention

\[
a_i=-i\frac{1-e^{-\tau\operatorname{ad}_F^2}}
{\operatorname{ad}_F}J_i
=\tau\int_0^1\Phi_{u\tau}(-i[F,J_i])\,du,
\tag{17}
\]

the removable zero-eigenvalue quotient is understood by its continuous extension. Kadison's inequality and Jensen for the integral give

\[
\begin{aligned}
\sum_i a_i^2
&\le\tau^2\int_0^1
\Phi_{u\tau}\!\left(\sum_i[F,J_i]^*[F,J_i]\right)du\\
&\le72\Lambda_N\tau^2R^2I
=\frac{270(N^2-1)}{N^3}R^2I.
\end{aligned}
\tag{18}
\]

The last step is valid inside every dephased expectation because \(R^2\) is a scalar multiplication operator commuting with \(F\). No commutation of the actual Gibbs density with \(F\) is assumed.

For any finite-energy state, the momentum cross term associated with (17) consequently obeys

\[
\left|\frac1{2N}\sum_i\langle\{P_i,a_i\}\rangle\right|
\le\sqrt{\frac{2\langle T\rangle}{N}
\sum_i\langle a_i^2\rangle}
\le\sqrt{\frac{540(N^2-1)}{N^4}
\langle T\rangle\langle R^2\rangle}.
\tag{19}
\]

The bracket is the corresponding form expectation, justified by this Cauchy–Schwarz bound. The established actual moments \(\langle T\rangle\le C_TN^2\) and \(\langle R^2\rangle\le C_RN\) give \(O_{m,I}(\sqrt N)\). The current bound (7) also gives at most \(\Lambda_N/(8N^3)=30(N^2-1)/N^2\) for the positive derivative-square kinetic contribution under the stated Gaussian normalization. The exact channel calculation must retain both terms; (19) does not replace the connection by zero.

## Independent check and boundary

The complete [Casimir audit](pinned-yukawa-current-casimir-check18.md) was read and rederived, including its total-charge remainder and single-direction sharpness statement. Equations (1)–(7) pass that independent check. The parent independently read and passed all nineteen equations and their supporting paragraphs. The exact kinetic author independently checked (9)–(19), including the half-integer coefficient integral, anti-periodic endpoint continuity, absolute coefficient sum, and constants \(17280,270,540\). The complete [physical connection check](pinned-yukawa-current-connection-check18.md) was also read and rederived here: its exact \(50NF\) double-current contraction, radial connection identity, and stabilizer-fixed \(SU(2)\) example pass. Its direct \(O(N)\) work allowance is the valid baseline improved by the finite-frequency estimate above. The final current audit is complete.

This message proves the actual current and commutator operator bounds. It does not yet assert the complete instrument theorem, label entropy, or finite branch-energy result, which belong to the exact kinetic and instrument assembly. In particular the \(O(1)\) total-work premise remains unproved. The controlled \(O(\sqrt N)\) connection estimate is a quantitative improvement, not a scalar IMS argument or a no-go statement for a sharper instrument.
