# Unitary word adjoint heat comparison

A covariant family of unitary words gives an exact isometry from the original adjoint multiplicity space into finitely many copies of the original same-rank singlet space on a region with bounded matrix operator norms and positive collective color inertia. All bosonic multiplication terms and the complete Yukawa operator are preserved. The derivative estimate below supplies a genuine Dirichlet heat comparison, normalized by the full original singlet partition function at the same temperature.

At fixed positive mass, fixed operator-norm cap, and fixed positive inertia bound, the logarithm of this heat ratio is at most order \(N\log N\). No Gibbs localization or estimate for the small-inertia complement is proved. In particular, this local theorem does not establish the unrestricted charged-to-singlet comparison or any of the limits in the [problem](../input/problem.md).

The complete [entry](../ENTRY.md), problem, and current journal were read. The root proposed the random-unitary construction and its normalized local heat consequence. Lacia independently derived the mixing, frame, derivative, covariance, form-domain, and heat estimates. The same existing collaborator independently checked the derivative factors before the complete-source review; no further review tree was opened. The existing full-singlet energy bound is [interacting rank control, equation (4)](../work/interacting-rank-control.md#gibbs-moment), and the required ambient kinetic form bound is in the [operator audit](../work/operator-audit.md#confinement-estimate). Those results are reused without another derivation.

The [complete focused review](unitary-word-adjoint-heat-review23.md) passes all seventeen displays, every proof paragraph, and the domain and scope statements. The root also read the entire proof and review, independently recomputing the derivative factors, physical covariance, form comparison, and normalized heat rates.

## Domain and trace

Let \(N\ge2\), \(d=N^2-1\), and let \(\mathcal F_N\) be the full fermion fiber of dimension \(2^{8d}\). Equip \(\mathcal M_N=M_N(\mathbb C)\) with its unnormalized Hilbert–Schmidt inner product \(\langle A,B\rangle=\operatorname{Tr}(A^*B)\), and write \(\mathcal M_N^0\) for its traceless part. For parameters \(R,g>0\), define

\[
\mathcal I_X A=\sum_{I=1}^9[X_I,[X_I,A]],
\qquad
\Omega_{N,R,g}
=\left\{X:\max_I\|X_I\|_{\rm op}<R,
\quad\mathcal I_X|_{\mathcal M_N^0}>gI\right\}.
\tag{1}
\]

This is an invariant open set. It is bounded at each fixed rank because \(\sum_I\operatorname{Tr}X_I^2<9NR^2\). The inertia in (1) has no kinetic coefficient \(1/N\). Its quadratic form is \(\langle A,\mathcal I_XA\rangle=\sum_I\|[X_I,A]\|_{\rm HS}^2\). A lower bound on real traceless Hermitian matrices extends to \(\mathcal M_N^0\) by complexification.

Let \(H_s^\Omega\) be the original Dirichlet Hamiltonian on \([L^2(\Omega)\otimes\mathcal F_N]^{SU(N)}\). Let \(H_{\rm adj}^\Omega\) be that same componentwise Hamiltonian on
\([L^2(\Omega)\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}\), with the external adjoint action included. Its trace is the adjoint **multiplicity** trace, rather than the ambient adjoint isotypic trace multiplied by \(d\). Write

\[
Z_s^\Omega(\beta)=\operatorname{Tr}e^{-\beta H_s^\Omega},
\qquad
Z_{\rm adj}^\Omega(\beta)=\operatorname{Tr}e^{-\beta H_{\rm adj}^\Omega},
\qquad
Z_s(\beta)=\operatorname{Tr}_{s}e^{-\beta H_{N,m}}.
\tag{2}
\]

The mass and all couplings in these operators are unchanged. If \(\Omega\) is empty, its heat traces vanish and the comparison is immediate. Otherwise \(\mathcal I_X\le36R^2I\) implies \(g<36R^2\). Fix

\[
\delta=\frac{\sin^2(1)}{36}\frac g{R^2}\in(0,1),
\qquad
L=1+\left\lceil\delta^{-1}\log(4N^4)\right\rceil,
\qquad K=19^L.
\tag{3}
\]

The parameters \(R,g,L\) remain fixed when coordinates are differentiated.

## Random-unitary mixing

Put \(U_I(X)=e^{iX_I/R}\), and define a unital, trace-preserving map on \(\mathcal M_N\) by

\[
\Phi_X=\frac12\operatorname{Id}
+\frac1{36}\sum_{I=1}^9
\left(\operatorname{Ad}_{U_I}+\operatorname{Ad}_{U_I^*}\right),
\qquad \operatorname{Ad}_U(A)=UAU^*.
\tag{4}
\]

The map is self-adjoint in Hilbert–Schmidt inner product. Its second summand has norm at most one half, so laziness places its entire spectrum in \([0,1]\). Moreover,

\[
\begin{aligned}
\langle A,(I-\Phi_X)A\rangle
&=\frac1{36}\sum_I\|[U_I,A]\|_{\rm HS}^2\\
&\ge\frac{\sin^2(1)}{36R^2}
\sum_I\|[X_I,A]\|_{\rm HS}^2
\ge\delta\|A\|_{\rm HS}^2,
\qquad A\in\mathcal M_N^0.
\end{aligned}
\tag{5}
\]

Indeed, in an eigenbasis of one \(X_I\), each eigenvalue difference divided by \(R\) has absolute value at most two, and \(|e^{it}-1|\ge\sin(1)|t|\) on that interval. Let \(P_0(A)=\operatorname{Tr}(A)I/N\), \(E_X=\Phi_X-P_0\), and \(r=1-\delta\). Then \(\|E_X\|_{2\to2}\le r\), where this norm is induced by Hilbert–Schmidt norm, and \(\Phi_X^L-P_0=E_X^L\).

Use the nineteen letters \(0,(I,+),(I,-)\), with matrices \(I,U_I,U_I^*\) and probabilities \(1/2,1/36,1/36\), respectively. A word \(w\) of length \(L\) has product matrix \(U_w\) and product probability \(p_w\); the probabilities sum to one. Define

\[
B_Xe_w=\sqrt{p_w}\,U_w,
\qquad
S_X=B_XB_X^*
=\sum_w p_w\,|U_w\rangle\!\rangle
\langle\!\langle U_w|,
\qquad
W_X=B_X^*S_X^{-1/2}.
\tag{6}
\]

Here vectorization is unnormalized: \(\|U_w\|_{\rm HS}^2=N\). The matrix \(S_X\) is the Choi matrix of \(\Phi_X^L\); the Choi matrix of \(P_0\) is \(I_{\mathcal M_N}/N\). Reshuffling preserves Hilbert–Schmidt norm, and a linear map on the \(N^2\)-dimensional space obeys \(\|\mathcal E\|_{\rm HS}\le N\|\mathcal E\|_{2\to2}\). Hence

\[
\left\|S_X-\frac1N I\right\|_{\rm op}
\le N r^L\le\frac1{4N^3},
\qquad
\frac1{2N}I\le S_X\le\frac3{2N}I,
\qquad W_X^*W_X=I_{\mathcal M_N}.
\tag{7}
\]

The Choi reshuffling loss \(N\) is retained in (7). No smallest singular value of a selected spectral eigenvector frame is used.

## Complete derivative estimate

Coordinates \(x_I^a\) use the original orthonormal traceless Hermitian basis \(t^a\), and \(\partial_\alpha\) runs through all \(9d\) real coordinates. For every \(\zeta\in\mathcal M_N\), including after tensoring with an arbitrary auxiliary fiber, one has

\[
\sum_\alpha\|(\partial_\alpha B_X^*)\zeta\|^2
\le\frac{L^2}{R^2}\|\zeta\|^2.
\tag{8}
\]

To prove it, differentiate a word into at most \(L\) insertions and use Cauchy–Schwarz over their positions. A derivative of an exponential has the Duhamel form
\(R^{-1}\int_0^1 A_s t^a C_s\,ds\), up to a factor of modulus one, with \(A_s,C_s\) unitary. Traceless Hilbert–Schmidt completeness gives \(\sum_a|\operatorname{Tr}[(A_st^aC_s)^*\zeta]|^2\le\|\zeta\|^2\). Jensen for the integral, followed by the sum over word probabilities, proves (8). Each insertion belongs to one spatial index; summing the nine spatial coordinate sets introduces no extra factor nine. Applying completeness componentwise proves the auxiliary-fiber version.

For the normalization derivative, \(\|t^a\|_{\rm op}\le1\) and the same Duhamel formula give

\[
\|\partial_\alpha\Phi_X\|_{2\to2}\le\frac1{9R},
\qquad
\sum_\alpha\|\partial_\alpha\Phi_X\|_{2\to2}^2
\le\frac d{9R^2},
\]

\[
\partial_\alpha\Phi_X^L
=\sum_{j=0}^{L-1}E_X^j
(\partial_\alpha\Phi_X)E_X^{L-1-j},
\qquad
\sum_\alpha\|\partial_\alpha S_X\|_{\rm op}^2
\le\frac{N^2d}{9R^2}L^2r^{2L-2}.
\tag{9}
\]

In the sum with exponent zero, \(E_X^0\) can be read as identity. Every differentiated map annihilates the scalar matrix and has traceless output, because \(\Phi_X\) is unital and trace preserving for every \(X\). Thus all products in (9) genuinely contract on the fixed traceless subspace; there is no undamped scalar component. The final inequality includes the Choi reshuffling factor \(N\) once more.

The inverse square-root resolvent formula and (7) imply

\[
\|D(S_X^{-1/2})[A]\|_{\rm op}
\le\frac12(2N)^{3/2}\|A\|_{\rm op}
=\sqrt2N^{3/2}\|A\|_{\rm op}.
\tag{10}
\]

Indeed its derivative is minus \(\pi^{-1}\int_0^\infty t^{-1/2}(S_X+t)^{-1}A(S_X+t)^{-1}dt\), whose scalar norm integral is \(\tfrac12\lambda_{\min}(S_X)^{-3/2}\). There is no differentiation of the chosen gap lower bound \(g\).

The two pieces of \(\partial W=(\partial B^*)S^{-1/2}+B^*\partial S^{-1/2}\) satisfy

\[
\begin{aligned}
\sum_\alpha\|(\partial_\alpha B^*)S^{-1/2}\zeta\|^2
&\le\frac{2NL^2}{R^2}\|\zeta\|^2,\\
\sum_\alpha\|B^*(\partial_\alpha S^{-1/2})\zeta\|^2
&\le\frac{N^4d}{3R^2}L^2r^{2L-2}\|\zeta\|^2
\le\frac{dL^2}{48N^4R^2}\|\zeta\|^2.
\end{aligned}
\]

\[
\boxed{
\sum_\alpha\|(\partial_\alpha W_X)\zeta\|^2
\le\left(4N+\frac d{24N^4}\right)
\frac{L^2}{R^2}\|\zeta\|^2
\le\frac{8NL^2}{R^2}\|\zeta\|^2.
}
\tag{11}
\]

The second line uses \(\|B^*\|^2\le3/(2N)\), (9)–(10), and \(r^{L-1}\le1/(4N^4)\). The final combination uses the two-term squared-norm bound. Every estimate is pointwise and uniform on \(\Omega\).

## Physical isometry and form domain

View an external-adjoint wavefunction as a traceless matrix with values in \(\mathcal F_N\). Under simultaneous gauge conjugation by \(V\), its matrix factor transforms by \(\operatorname{Ad}_V\), while its fermion factor transforms by the full physical \(\rho_F(V)\). Each word obeys \(U_w(VXV^*)=VU_w(X)V^*\), and \(S_{VXV^*}=\operatorname{Ad}_V S_X\operatorname{Ad}_{V^*}\). Therefore

\[
(W\Psi)_w(X)
=\sqrt{p_w}\,
\operatorname{Tr}_{\rm color}
\left[U_w(X)^*S_X^{-1/2}\Psi(X)\right]
\tag{12}
\]

is an ordinary full singlet for each word. Formula (7) makes \(W\) an exact Hilbert-space isometry into \(K\) such copies. It is defined first on all of \(\mathcal M_N\) and then restricted to traceless inputs; it does not require \(S_X^{-1/2}\) to preserve the traceless subspace separately.

The frame acts only on the external matrix factor. It commutes pointwise with the complete Yukawa operator on \(\mathcal F_N\), and with the scalar quartic and mass potentials. Thus all their quadratic-form expectations are exactly preserved, including the signed Yukawa contribution.

At each fixed rank the potential matrices are bounded on \(\Omega\), and the Dirichlet form domain is \(H_0^1(\Omega)\) with the indicated finite fibers and equivariance. All words and \(S_X^{-1/2}\) are smooth on \(\Omega\). They map the compact smooth equivariant core to compact smooth singlet components. Equations (7) and (11) give a uniform first-derivative bound, so this map extends to the full Dirichlet form domain by core approximation. Haar averaging gives equivariant core approximants because the domain is invariant and the group is compact. No regularity of the boundary of \(\Omega\) and no extension of the frame across that boundary are assumed. Boundedness of \(\Omega\) gives compact Dirichlet resolvent by zero extension and Rellich compactness.

For any \(\varepsilon>0\), the product rule, the isometry, and (11) give the actual kinetic and full-form comparisons

\[
\begin{aligned}
q_T[W\Psi]
&\le(1+\varepsilon)q_T[\Psi]
+4(1+\varepsilon^{-1})\frac{L^2}{R^2}\|\Psi\|^2,\\
q_{H_s^{\Omega,\oplus K}}[W\Psi]
&\le q_{H_{\rm adj}^\Omega}[\Psi]
+\varepsilon q_T[\Psi]
+4(1+\varepsilon^{-1})\frac{L^2}{R^2}\|\Psi\|^2\\
&\le(1+\varepsilon)q_{H_{\rm adj}^\Omega}[\Psi]
+a\|\Psi\|^2,\\
a&=\frac{32\varepsilon d}{m^2}
+4(1+\varepsilon^{-1})\frac{L^2}{R^2}.
\end{aligned}
\tag{13}
\]

The last line uses the established ambient inequality \(H_{N,m}\ge T-32d/m^2\), which remains valid with the external adjoint factor and after Dirichlet restriction. No adjoint Dirichlet Gibbs kinetic estimate is assumed. All coordinate derivatives, including the physical angular connection contained in the equivariant wavefunction, remain in (13).

## Normalized heat comparison

Put \(\vartheta=\beta/(1+\varepsilon)\). Applying min–max to the form isometry in (13), and then ordinary Dirichlet domain monotonicity, proves

\[
\boxed{
Z_{\rm adj}^\Omega(\beta)
\le K e^{\vartheta a}Z_s^\Omega(\vartheta)
\le K e^{\vartheta a}Z_s(\vartheta).
}
\tag{14}
\]

Explicitly, if the target is the direct sum of \(K\) singlet copies, its indexed eigenvalues satisfy \(\lambda_j^{\rm target}\le(1+\varepsilon)\lambda_j^{\rm source}+a\). Summing their exponentials gives (14). This does not exponentiate an operator-order inequality. No extra factor \(d\) occurs because the source is the invariant external-adjoint realization of the multiplicity space.

Fix \(I=[\beta_-,\beta_+]\Subset(0,\infty)\) and define the finite original-singlet energy constant

\[
\mathcal E_{m,I}
=\sup_{N\ge2}\sup_{u\in[\beta_-/2,\beta_+]}
\frac{\operatorname{Tr}_s(H_{N,m}e^{-uH_{N,m}})}
{N^2Z_s(u)}<\infty.
\]

For \(0<\varepsilon\le1\), integration of the original full-singlet energy gives \(\log Z_s(\vartheta)-\log Z_s(\beta)\le\mathcal E_{m,I}N^2(\beta-\vartheta)\). Hence (14) has the same-temperature normalization

\[
\boxed{
\log\frac{Z_{\rm adj}^\Omega(\beta)}{Z_s(\beta)}
\le L\log19+
\frac{\beta}{1+\varepsilon}
\left[
\left(\frac{32d}{m^2}+\mathcal E_{m,I}N^2\right)\varepsilon
+4(1+\varepsilon^{-1})\frac{L^2}{R^2}
\right],
\qquad\beta\in I.
}
\tag{15}
\]

The convention \(\log0=-\infty\) handles an empty source. The denominator in (15) is the full prescribed same-rank singlet partition function, at the original mass and inverse temperature.

For fixed \(R,g>0\), (3) gives \(L=O_{R,g}(\log N)\). For sufficiently large rank choose \(\varepsilon=L/(RN)\le1\). More explicitly, (15) is then bounded above by

\[
L\log19+\beta_+\left[
\left(\frac{32}{m^2}+\mathcal E_{m,I}+4\right)\frac{NL}{R}
+\frac{4L^2}{R^2}\right].
\]

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\Omega_{N,R,g}}(\beta)}{Z_s(\beta)}
\le C_{m,I,R,g}N\log N=o(N^2).
}
\tag{16}
\]

The word multiplicity itself has logarithm \(L\log19=O_{R,g}(\log N)\). If instead \(R^2=K_0N\) with fixed \(K_0,g>0\), then \(L=O_{K_0,g}(N\log N)\), the same choice of \(\varepsilon\) tends to zero, and (15) gives

\[
\sup_{\beta\in I}
\log\frac{Z_{\rm adj}^{\Omega_{N,\sqrt{K_0N},g}}(\beta)}{Z_s(\beta)}
\le C_{m,I,K_0,g}N^{3/2}\log N=o(N^2).
\tag{17}
\]

By Dirichlet monotonicity the latter also applies to the smaller domain with \(\sum_I\operatorname{Tr}X_I^2<K_0N\) and the same inertia lower bound. The operator-norm version of (1) itself imposes no such stronger radial condition.

## Scope

This is an actual local adjoint multiplicity heat upper bound with the original full-singlet denominator. It is insensitive to repeated eigenvalues of any individual \(X_I\); only the collective inertia and the stated operator-norm cap enter the frame. Every fermion mode and every original multiplication interaction remain intact, and the kinetic normalization and connection costs are explicit.

The theorem does not show that either the singlet or adjoint Gibbs state places most of its heat in this Dirichlet region. No estimate on the small-inertia complement, operator-norm localization, unrestricted adjoint heat ratio, or higher external representation is supplied. The constants depend on positive mass through the original full-singlet energy and kinetic bounds. Accordingly no mass-uniform comparison, full-sequence pressure or energy limit, regulator-removal limit, or low-temperature coefficient is concluded here.
