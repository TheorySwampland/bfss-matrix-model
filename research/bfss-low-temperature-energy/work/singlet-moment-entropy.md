# Singlet moment and entropy

Fixed polynomial moment data do not determine the ordinary density-matrix entropy density, even inside the exact bosonic-vacuum singlet sector of the prescribed BFSS Hilbert space. A maximally mixed reference and a sequence of parity-even pure singlets have asymptotically identical expectations for every fixed ordered polynomial color-trace observable, including momentum and fermions. Their entropy densities differ by the strictly positive fermion-singlet entropy \(s_F\). Their expectations of the physical Hamiltonian agree exactly at every rank.

This is a diagnostic for a proposed moment-based variational route. The entropy witness concerns reference states and leaves the actual interacting Gibbs entropy open. It does not disprove a microstate or free-entropy variational principle or establish failure of any limit in [the problem](../input/problem.md). A second exact calculation below applies to states with finite quadratic moments, including the regulated Gibbs states, and shows that the unsymmetrized joint position–momentum law remains nontracial at the physical planar scaling. The complete [entry](../ENTRY.md) and problem were read. The complete seventeen-equation source passes an [independent review](singlet-moment-entropy-review.md), including the polynomial norm, parity, countable-family argument, energy normalization, form-domain extension, and radial-phase witness.

## Statement

Write \(d=N^2-1\). Let \(v_N\) be the normalized mass-\(N\), frequency-one bosonic oscillator vacuum in all \(9d\) modes. Let \(F_N\) be the orthogonal projection onto

\[
\mathcal F_N^s
=\left[\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C)\right]^{SU(N)},
\qquad M_N=\operatorname{rank}F_N.
\tag{1}
\]

The [reference entropy theorem](cutoff-rank-comparison.md#exact-result) gives

\[
\lim_{N\to\infty}\frac{\log M_N}{N^2}=s_F,
\qquad
\frac{13149642707}{3273098400}\le s_F\le8\log2-1.
\tag{2}
\]

Define the projection onto this singlet subspace and its density matrix

\[
R_N=|v_N\rangle\langle v_N|\otimes F_N,
\qquad \rho_N=R_N/M_N.
\tag{3}
\]

A fixed trace monomial means an ordered product of finitely many fundamental color traces of words in the finite alphabet \(X_I,P_I,\psi_\alpha\). All lengths and species labels are independent of \(N\). Products retain their specified operator ordering; no cyclic rearrangement of fermionic or momentum entries is assumed.

**Theorem.** There is a sequence of normalized parity-even singlets \(u_N\in\operatorname{Ran}R_N\), with \(\sigma_N=|u_N\rangle\langle u_N|\), such that for every fixed trace monomial \(A_N\) and every fixed real \(q\),

\[
N^q\operatorname{Tr}\bigl[(\sigma_N-\rho_N)A_N\bigr]\longrightarrow0.
\tag{4}
\]

The same assertion holds for every finite linear combination with fixed coefficients. It therefore includes normalized color traces, words in \(P_I/N\), fixed fermion rescalings, and arbitrary fixed products of these observables. Nevertheless,

\[
S(\sigma_N)=0,
\qquad S(\rho_N)=\log M_N,
\qquad
\operatorname{Tr}(\sigma_N H_{N,m})
=\operatorname{Tr}(\rho_N H_{N,m})
=d\,\frac{45+9m^2}{4}.
\tag{5}
\]

The energy equality holds for every \(N\ge2\) and \(m>0\), with no subtraction.

## Polynomial norm

Let \(A_N\) contain \(\ell\) matrix factors in \(r\) color traces. Expand each matrix in the orthonormal Hermitian basis \(t^a\). There are at most \(d^\ell\) component monomials, and each product of color-trace coefficients has absolute value at most \(N^r\), because \(\|t^a\|_{\mathrm{op}}\le\|t^a\|_{\mathrm{HS}}=1\).

Starting from \(v_N\), a component monomial passes only through bosonic occupations at most \(\ell\). With the usual oscillator operators,

\[
x_I^a=\frac{a_I^a+a_I^{a\dagger}}{\sqrt{2N}},
\qquad
p_I^a=-i\sqrt{\frac N2}\,(a_I^a-a_I^{a\dagger}),
\qquad
\|\psi_\alpha^a\|=2^{-1/2}.
\tag{6}
\]

The creation and annihilation norms on these occupation sectors are bounded by \(\sqrt{\ell+1}\). Thus each bosonic factor costs at most \(C_\ell\sqrt N\), a bound that deliberately also covers the smaller coordinate factor. It follows that

\[
\|A_NR_N\|\le C_A N^{r+5\ell/2},
\qquad
\|R_NA_NR_N\|\le C_A N^{r+5\ell/2}.
\tag{7}
\]

This proof retains arbitrary momentum ordering and all fermionic factors. Every vector in \(\operatorname{Ran}R_N\) lies in the domain of each fixed polynomial, so the compression and its expectations are unambiguous. Any smaller fermion subspace obeys the same bound.

## Parity

Let \(\Gamma=(-1)^F\), and put \(F_N^+=F_N(1+\Gamma)/2\). Every \(g\in SU(N)\) fixes at least \(N-1\) complex directions in its adjoint representation. Its action on the one-particle space \(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C\) therefore has a fixed subspace of complex dimension \(h\ge8(N-1)\).

Decompose the fermion Fock space into that fixed subspace and its invariant orthogonal complement. The exterior gauge action is the identity on the first factor. The chirality trace of a Clifford polynomial of degree strictly below \(2h\) on the first factor vanishes: in an orthonormal Clifford-monomial basis, only the full product of all \(2h\) generators can have nonzero trace after multiplication by chirality. Expanding a polynomial across the two factors preserves its total degree. Consequently, for a fermion polynomial \(B\) of degree \(f<16(N-1)\), Haar projection gives

\[
\operatorname{Tr}_{\mathcal F_N}(\Gamma F_N B)
=\int_{SU(N)}\operatorname{Tr}_{\mathcal F_N}(\Gamma U(g)B)\,dg=0.
\tag{8}
\]

In particular, \(M_N^+:=\operatorname{rank}F_N^+=M_N/2\) exactly. With

\[
R_N^+=|v_N\rangle\langle v_N|\otimes F_N^+,
\qquad \rho_N^+=R_N^+/M_N^+,
\tag{9}
\]

equation (8), applied after taking the bosonic vacuum matrix element, shows \(\operatorname{Tr}(\rho_N^+A_N)=\operatorname{Tr}(\rho_NA_N)\) for every fixed trace monomial once \(N\) is large enough. This argument uses fermion degree, not bosonic degree. It also shows why a parity-even pure sequence can be compared with the reference retaining both fermion parities.

## Simultaneous approximation

For a Haar-uniform unit vector \(u\) in an \(M\)-dimensional complex Hilbert space and any matrix \(B\), the second moment identity is

\[
\mathbb E\left|\langle u,Bu\rangle-\frac{\operatorname{Tr}B}{M}\right|^2
=\frac{\operatorname{Tr}(BB^*)-|\operatorname{Tr}B|^2/M}{M(M+1)}
\le\frac{\|B\|^2}{M+1}.
\tag{10}
\]

Choose any \(0<s_0<s_F\). Equation (2) implies \(M_N^+\ge e^{s_0N^2}\) for all sufficiently large \(N\). Choose \(u_N\) with Haar law on the unit sphere of \(\operatorname{Ran}R_N^+\). For each fixed \(A_N\), equations (7), (10), and Chebyshev's inequality give

\[
\mathbb P\left(
\left|\langle u_N,A_Nu_N\rangle-\operatorname{Tr}(\rho_N^+A_N)\right|
>e^{-s_0N^2/4}\right)
\le C_A^2 N^{2r+5\ell}e^{-s_0N^2/2}.
\tag{11}
\]

The right side is summable over all ranks. Borel–Cantelli therefore gives eventual exponential accuracy for this monomial with probability one. There are only countably many ordered trace monomials in the finite alphabet. Intersecting their probability-one events produces one sequence with this property for every fixed monomial. Fix one such realization; it is now a deterministic sequence defined at every rank. Equations (8)–(9) replace \(\rho_N^+\) by \(\rho_N\), and exponential accuracy implies (4) for every fixed real \(q\). Finite linear combinations follow directly.

## Physical energy

The bosonic vacuum compression is scalar on the entire fermion space. Its kinetic, regulator, and quartic contributions are respectively

\[
\langle T\rangle=\frac{9d}{4},
\qquad
\langle M\rangle=\frac{9dm^2}{4},
\qquad
\langle V\rangle=9d.
\tag{12}
\]

For the last identity, each ordered pair \(I\ne J\) has \(\langle-\operatorname{Tr}[X_I,X_J]^2\rangle=d/(2N)\); multiplying by \(N/4\) and summing the 72 pairs gives \(9d\). The Yukawa compression vanishes because it is linear in the bosonic coordinates. These are the same coefficients as the exact small-window calculation in [cutoff rank comparison](cutoff-rank-comparison.md#hamiltonian-comparison). Hence

\[
R_NH_{N,m}R_N=d\,\frac{45+9m^2}{4}R_N,
\tag{13}
\]

which proves the energy assertion in (5). This is a compression identity; the subspace need not be invariant under \(H_{N,m}\).

## Tracial obstruction

For a physical state \(\omega_N\), extend its density matrix by zero to the ambient boson–fermion Hilbert space and define

\[
\Pi_I=P_I/N,\qquad \Psi_\alpha=\psi_\alpha/\sqrt N,
\qquad
\tau_{N,\omega}(A)=\frac1N\operatorname{Tr}_{\mathcal H_N}
\bigl(\omega_N\operatorname{Tr}_{\mathrm{color}}A\bigr).
\tag{14}
\]

For quadratic mixed products, this expression is interpreted as the corresponding form pairing. Finite total kinetic and radius moments suffice: the products are absolutely controlled by Cauchy–Schwarz. On the Schwartz core, \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) and the canonical commutation relations give

\[
\operatorname{Tr}_{\mathrm{color}}[X_I,\Pi_J]
=\frac1N\sum_{a=1}^d[x_I^a,p_J^a]
=i\delta_{IJ}\frac dN\,1,
\qquad
\tau_{N,\omega}([X_I,\Pi_J])
=i\delta_{IJ}\left(1-\frac1{N^2}\right).
\tag{15}
\]

The first equality is an identity after taking the color trace; the full operator-valued matrix commutator need not be scalar. Density of the core in the oscillator form norm extends this identity to vectors with finite kinetic and radius forms. Summing a spectral decomposition of a density matrix, with Cauchy–Schwarz for the mixed pairings, gives the stated expectation identity. Thus (15) applies to the reference states above and to every positive-mass Gibbs state with the established finite quadratic moments.

The scaling is the one that writes the actual intensive energy as a fixed polynomial expectation:

\[
\begin{aligned}
\frac{\operatorname{Tr}(\omega_NH_{N,m})}{N^2}
=\tau_{N,\omega}\Bigg(&
\frac12\sum_I\Pi_I^2
-\frac14\sum_{I,J}[X_I,X_J]^2\\
&-\frac12\sum_{I,\alpha,\beta}
\Psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\Psi_\beta]
+\frac{m^2}{2}\sum_I X_I^2
\Bigg).
\end{aligned}
\tag{16}
\]

Equation (16) requires finite physical form energy, or separate finiteness of its displayed terms; finite quadratic moments alone are not asserted to control the quartic term. Whenever the two degree-two moments in (15) have finite limits, their difference tends to \(i\) for \(I=J\). A tracial functional on the joint polynomial algebra would assign zero to this commutator. Therefore a tracial law cannot represent these limiting unsymmetrized joint moments. This conclusion uses the actual degree-two form pairings and does not assume cyclicity for arbitrary unbounded operator products.

The coordinate-only color law remains exactly tracial whenever its moments exist, since all coordinate entries commute. It cannot by itself fix kinetic energy. For an explicit example, choose any fixed normalized fermion singlet \(f_N\), let \(r^2=\sum_{I,a}(x_I^a)^2\), and set

\[
w_{N,c}=e^{icNr^2/2}v_N\otimes f_N,
\qquad c\in\mathbb R.
\tag{17}
\]

Every coordinate expectation agrees exactly with that in \(v_N\otimes f_N\), while the kinetic expectation increases by \(9c^2d/4\). Indeed, conjugation shifts each momentum by \(cNx_I^a\), the vacuum current vanishes, and \(\langle r^2\rangle=9d/(2N)\). All multiplication terms, including the Yukawa term, have unchanged expectations. The radial phase preserves singlet support. Thus the complete physical energy changes on the \(N^2\) scale without changing any coordinate moment.

These observations do not preclude free-probability constructions that retain derivative, conjugate-variable, path, or other quantum information. They exclude a direct identification of the full Hamiltonian state with a tracial position–momentum law, and show separately why coordinate moments alone omit essential information.

## Variational scope

The two sequences lie in the same asymptotic polynomial-moment equivalence class while their entropy densities tend to \(0\) and \(s_F>0\). Every convergent normalized moment subsequence is therefore shared. The theorem does not assert that all reference moments have a full-sequence limit. It rules out assigning the ordinary entropy density to every state sequence using only this equivalence class. Fixed-rank informational completeness is unaffected: the degrees needed to recover a density matrix may grow with rank.

A legitimate limiting entropy functional can instead maximize entropy over compatible approximations. This example does not obstruct that construction; it shows why the maximization cannot be omitted. Such a route still needs a full-sequence lower approximation or recovery theorem for the entropy-maximizing states, and control of the interacting energy. The present states are references rather than interacting Gibbs states, and the [positive pressure gap](cutoff-rank-comparison.md#exact-result) already shows that this vacuum sector misses the required full pressure.

The standard free-pressure duality does not supply the missing rank assertion by definition. [Hiai, *Free analog of pressure and its Legendre transform*, Definition 2.2](https://arxiv.org/pdf/math/0403210) defines multivariable pressure with a rank limsup; Proposition 7.2(2) explicitly assumes the full pressure limit when relating all entropy limit points to equilibrium tracial states. This is a classical matrix-integral construction, distinct from the present quantum singlet trace. Its variational duality cannot be used to silently identify the two rank envelopes left open by the [uniform finite-compression theorem](planar-variational-route.md).
