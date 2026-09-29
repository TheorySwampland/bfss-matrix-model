# Euclidean sign

This note gives the exact gauge-holonomy/Brownian representation of the full-singlet trace in [the problem](../input/problem.md), then proves that its conventional fermion factor can be complex. The counterexample uses explicit traceless Hermitian matrices at \(N=5\), an exact finite-dimensional spin character with its branch fixed at the identity, and independently verified integer certificates. It does not assert a thermodynamic phase penalty, replace the full trace by a phase-quenched integral, or rule out a different positive representation.

The entry and complete problem were read. Write \(d=N^2-1\), \(D=9d\), and \(H_{N,m}=T+V+F+M\), where \(V\) is the nonnegative bosonic quartic, \(F\) the prescribed Yukawa term, and \(M=Nm^2r^2/2\). The operator convention and fermion action are the ones audited in [operator-audit.md](operator-audit.md).

## Euclidean representation

There is a separate, exact obstruction to applying a positive classical matrix-integral theorem directly to the usual Euclidean expression: its fermion weight is genuinely complex already at finite rank. The following formula and counterexample concern the Hamiltonian in the problem, rather than a lattice artifact or a replacement ensemble.

Let \(R_gx=gxg^{-1}\) componentwise, and let \(\rho_F(g)\) be the specified fermion representation, so \(\rho_F(g)F(x)\rho_F(g)^{-1}=F(R_gx)\). With probability Haar measure and Brownian bridges of covariance \(1/N\), the exact full-singlet trace is

\[
\begin{aligned}
Z_{N,m}(\beta)
={}&\int_{SU(N)}dg\int_{\mathbb R^D}dx\,
k_{\beta,N}(R_g^{-1}x,x)\\
&\quad\times\mathbb E_{x\to R_g^{-1}x}^{\beta,N}
\left[
e^{-\int_0^\beta[V(B_s)+M(B_s)]\,ds}
\operatorname{Tr}_{\mathcal F}\left(
\rho_F(g)\,\mathcal T e^{-\int_0^\beta F(B_s)\,ds}
\right)\right],
\end{aligned}
\tag{1}
\]

where

\[
k_{\beta,N}(y,x)=\left(\frac N{2\pi\beta}\right)^{D/2}
e^{-N|y-x|^2/(2\beta)}.
\]

Indeed, the total gauge action is \(U(g)\Psi(x)=\rho_F(g)\Psi(R_g^{-1}x)\), and its Haar integral is the singlet projection. Apply the matrix-valued Feynman–Kac formula to the kernel of \(e^{-\beta H}\), then take the diagonal of \(U(g)e^{-\beta H}\). The matrix-potential approximation is justified at fixed \(N,m,\beta\) by \(V\ge0\), \(M=Nm^2r^2/2\), and \(\|F(x)\|\le\sqrt{32Nd}\,r\); completing the scalar square supplies an integrable confining domination. Time ordering in (1) and the holonomy insertion are both required.

### Exact complex weight

Use \(N=5\), \(S_{ab}=E_{ab}+E_{ba}\), and \(H_a=E_{aa}-E_{55}\). Choose the traceless Hermitian matrices

\[
A=S_{45},\qquad
(X_1,\ldots,X_9)
=(H_4,S_{24},S_{13},H_2,S_{34},S_{12},S_{14},H_1,S_{15}).
\tag{2}
\]

On the complexified adjoint representation write

\[
D(Y)=Y\otimes I_5-I_5\otimes Y^{\mathsf T},\qquad
\mathcal K=iD(A)\otimes I_{16}+\sum_{j=1}^9D(X_j)\otimes\Gamma^j.
\]

The tensor order is color followed by spin. The displayed matrix-unit formula for \(D\) is a convenient basis of the complexified adjoint; in the orthonormal Hermitian basis used for the Majoranas, \(D\) is skew under transpose, and traces and determinants are unchanged by the basis change. The central color direction is annihilated, so traces of positive powers can equivalently be taken on all \(5\times5\) matrices. At \(\beta=1\), the path

\[
g_s=e^{is\varepsilon A},\qquad
B_j(s)=g_s^{-1}(\varepsilon X_j)g_s
\tag{3}
\]

has precisely the endpoint twist required in (1). Passing to its rotating frame shows that its fermion factor is the spin character of \(e^{-\varepsilon\mathcal K}\). The branch is fixed at the identity, giving

\[
w(\varepsilon)=2^{192}
\exp\left[\frac12\operatorname{Tr}\log\cosh(\varepsilon\mathcal K/2)\right].
\tag{4}
\]

This is the standard finite-dimensional Clifford character identity, continued analytically from \(\varepsilon=0\), where the trace is \(2^{8(5^2-1)}\). It does not select a Pfaffian square-root sign after evaluating a determinant.

The sign in \(\mathcal K\) follows directly from the specified Hamiltonian. In an orthonormal Hermitian color basis, \(D(X)_{bc}=-if^{abc}x^a\), so

\[
F(X)=-\frac12\psi^{\mathsf T}
\left(\sum_jD(X_j)\otimes\Gamma^j\right)\psi,\qquad
[F(X),\psi]=\left(\sum_jD(X_j)\otimes\Gamma^j\right)\psi.
\]

The exterior gauge representation satisfies \(\rho_F(g)\psi\rho_F(g)^{-1}=\operatorname{Ad}(g)^{-1}\psi\); this is consistent with \(\rho_F(g)F(X)\rho_F(g)^{-1}=F(gXg^{-1})\). Write \(G=\frac{d}{ds}\rho_F(g_s)|_{s=0}\), so \([G,\psi]=-i\varepsilon D(A)\psi\). If \(W_s=\mathcal T e^{-\int_0^sF(B_v)\,dv}\), the rotating-frame product \(U_s=\rho_F(g_s)W_s\) solves

\[
\partial_sU_s=(G-\varepsilon F(X))U_s,\qquad
[G-\varepsilon F(X),\psi]=-\varepsilon\mathcal K\psi.
\]

This verifies the plus sign between the gauge and scalar terms in \(\mathcal K\) for the actual ordinary-trace convention. For an antisymmetric one-particle generator, the spin character squared is \(\det(1+e^{-\varepsilon\mathcal K})\). Since \(\operatorname{Tr}\mathcal K=0\), the analytic square root fixed at \(2^{192}\) is exactly (4).

Fix the Clifford orientation \(\Gamma^1\cdots\Gamma^9=I\). An exact integer invariant of (2) is

\[
\mathcal O_{10}
=\operatorname{Tr}\left[
D(A)\sum_{\pi\in S_9}\operatorname{sgn}(\pi)
D(X_{\pi(1)})\cdots D(X_{\pi(9)})
\right]=-2000.
\tag{5}
\]

The coefficient of \(z^{10}\) in \(\log\cosh(z/2)\) is \(31/14515200\). Lower even powers of \(\mathcal K\) have no imaginary trace: an imaginary contribution needs an odd number of \(iD(A)\) factors and hence an odd number of gamma factors, whose spin trace vanishes below degree nine. At degree ten the surviving imaginary trace is \(10\cdot16\,i\mathcal O_{10}\). Therefore

\[
\operatorname{Im}\log\frac{w(\varepsilon)}{2^{192}}
=-\frac{775}{2268}\varepsilon^{10}+O(\varepsilon^{12}).
\tag{6}
\]

Reversing Clifford orientation reverses this phase without removing it.

For completeness, (6) certifies a particular nonreal weight, rather than only an unspecified sufficiently small parameter. Each matrix in (2) has norm one, so \(\|\mathcal K\|\le20\). For \(|z|\le1/20\), the power series for the matrix logarithm gives

\[
\left|\frac12\operatorname{Tr}\log\cosh(z\mathcal K/2)\right|<28.
\]

For example, use \(\|\cosh(z\mathcal K/2)-I\|\le\cosh(1/2)-1\) and trace dimension at most 400. Cauchy's coefficient estimate and evenness bound the remainder at \(\varepsilon=10^{-12}\) by

\[
|R_{12}(\varepsilon)|
\le\frac{28(20\varepsilon)^{12}}{1-(20\varepsilon)^2}
<1.15\times10^{-127}.
\]

The displayed leading imaginary term in (6) has magnitude greater than \(3.4\times10^{-121}\), so it cannot be canceled. The phase is much smaller than \(\pi\), and \(w(10^{-12})\) is nonreal. Scaling \(A,X_j\) in (3) by \(1/\beta\), and using \(g_s=e^{is\varepsilon A/\beta}\), gives the same example at every \(\beta>0\). The scalar mass only changes the positive bosonic factor. Continuity supplies an open neighborhood of paths and holonomies with nonreal weights, not merely an isolated exceptional path.

### Integer certificate

Equation (5) was checked independently in the \(25\times25\) adjoint representation and by expanding the adjoint trace into \(5\times5\) fundamental traces. A third direct reproduction returned the same integer. Both calculations, together with the exact rational coefficient and remainder comparison, are preserved in [check-euclidean-sign.py](check-euclidean-sign.py). Run `uv run research/bfss-low-temperature-energy/work/check-euclidean-sign.py` from the repository root.

For a subset \(J\subset\{1,\ldots,9\}\), let \(W_J\) be the alternating product of its \(X_j\), in increasing-index convention. The subset recurrence is

\[
W_\varnothing=I,\qquad
W_J=\sum_{j\in J}(-1)^{\operatorname{pos}(j,J)}X_jW_{J\setminus\{j\}},
\]

where the position starts at zero. The adjoint certificate applies this recurrence to \(D(X_j)\). The independent fundamental certificate gives \(W_{[9]}=20S_{45}\), \(\operatorname{Tr}(AW_{[9]})=40\). Expanding the adjoint left and right actions, and using that all matrices in (2) are real symmetric and traceless, gives

\[
\mathcal O_{10}=2N\operatorname{Tr}(AW_{[9]})
-12\sum_{|J|=4}\epsilon(J,J^c)
\operatorname{Tr}(AW_J)\operatorname{Tr}(W_{J^c}).
\tag{7}
\]

Here \(\epsilon(J,J^c)\) is the sign of the permutation listing \(J\) first and \(J^c\) second, each in increasing order. In the left/right expansion, traces of even alternating products vanish by cyclicity, traces of degrees three and seven vanish by transpose symmetry, and traces of degree one vanish by tracelessness. The surviving split has lengths four and five. Its signed interleaving multiplicity is six, and placing \(A\) on either side gives the coefficient \(-12\).

Only the following six subsets contribute:

| \(J\) | \(\epsilon(J,J^c)\) | \(\operatorname{Tr}(AW_J)\) | \(\operatorname{Tr}(W_{J^c})\) |
| --- | ---: | ---: | ---: |
| 1359 | 1 | -4 | -10 |
| 3459 | -1 | 2 | -10 |
| 1479 | -1 | -2 | 10 |
| 3589 | -1 | -4 | 10 |
| 1789 | -1 | 6 | -10 |
| 4789 | 1 | 2 | 10 |

Their signed-product sum is \(200\). Thus (7) gives \(10\cdot40-12\cdot200=-2000\), agreeing with the adjoint computation.

There is no integer-overflow approximation: at subset size \(k\le9\), the operator norm of its alternating sum is at most \(k!2^k<2^{28}\), and the trace after multiplication by \(D(A)\) is bounded by \(25\cdot2\cdot9!2^9<2^{34}\). Individual multiplication accumulations are also far below the signed 64-bit range.

The order-ten pseudoscalar mechanism is also discussed in [Batra–Lin–Tang, *An effective field theory approach to the sign problem in BFSS*, Section 2.2](https://arxiv.org/abs/2606.18396). Equations (2)–(6) are an independent finite-dimensional character calculation; no claim about the large-\(N\) size of the average phase or the accuracy of that paper's thermodynamic expansion is used. A static background at trivial holonomy has the strictly positive ordinary factor \(\operatorname{Tr}_{\mathcal F}e^{-\beta F(X)}\); any apparently negative static ungauged Pfaffian would require a separate branch/convention audit.

## Planar implication

Taking the modulus of the fermion factor in (1) defines a different integral. A positive-measure large-deviation result for that integral would still require a separate estimate of the average phase on the \(N^2\) scale before it could imply the prescribed pressure. The finite-rank witness proves the failure of pointwise positivity; it does not prove an extensive phase penalty or rule out another positive representation. The identity \(Z_{N,m}=\|P_{\mathrm{singlet}}e^{-\beta H_{N,m}/2}\|_{\mathrm{HS}}^2\), for example, is manifestly positive, but does not supply an applicable classical matrix large-deviation theorem.

The separate [Galerkin pressure theorem](planar-variational-route.md) supplies a positive finite-dimensional quantum route without replacing this fermion factor. It proves a uniform oscillator-cutoff approximation, but leaves the rank limit of the compressed singlet Gibbs problem open.
