# Growing charge Gibbs energy

At fixed positive scalar mass and on a compact positive inverse-temperature interval, the actual charged BFSS Gibbs state has kinetic, quartic, scalar-mass, and absolute Yukawa means bounded by \(C_{B,m,I}n^2\), uniformly over every irreducible external representation occurring in at most \(Bn\) adjoint tensor factors. The trace retains every original fermion mode and is the charged multiplicity trace, without an external dimension factor. The proof supplies a physical trial of energy \(O(n^2)\), then uses the actual interacting heat trace and convexity.

The main algebraic input is a quartic oscillator-form bound \(V\le1000\omega^{-2}(n^2+Q^2/n)\). A Jacobi identity is essential: estimating the annihilation pair by its unrestricted tensor norm loses a factor of \(n\). Combined with the existing logarithmic-length word construction, the improved bound controls a charged trial with \(Q=O(n\log n)\). Separately, the type-A theorem of Berenstein and Zelevinsky puts every charge of adjoint tensor degree at most \(8(n-1)\) directly in the original fermion space, yielding a trial with no bosonic excitation.

The [entry](../ENTRY.md), [problem](../input/problem.md), [operator audit](../work/operator-audit.md), [radial core reduction](../work/radial-core-reduction.md), [creation polar screen](creation-polar-screen29.md), and its [complete review](creation-polar-screen-review29.md) were read. The oscillator current and Jacobi calculation received an independent message-level algebra check before this source was assembled. The same existing reviewer subsequently read the entire source and its relevant dependencies and accepted the [sole complete review](growing-charge-gibbs-energy-review30.md), including the three charge-budget corollaries. Root also read the complete source. This is shared development followed by complete verification, not blind independent rediscovery of the earlier word construction.

## Actual charged space

Fix \(n\ge2\), \(d=n^2-1\), \(m>0\), \(B>0\), and \(I\Subset(0,\infty)\). Let \(E\) be irreducible, with \(E^*\subset\mathrm{ad}^{\otimes q}\) for an integer \(0\le q\le Bn\). Since the adjoint tensor power is self-dual, this occurrence condition is equivalent with \(E\) in place of \(E^*\). Put

\[
\begin{gathered}
\mathcal H_E=
\left[L^2(\mathbb R^{9d})\otimes\mathcal F_n\otimes E\right]^{SU(n)},
\qquad \mathcal F_n=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_n),\\
H_E=\left.(T+V+F+M)\otimes I_E\right|_{\mathcal H_E},
\quad T=-\frac{\Delta}{2n},
\quad V=-\frac n4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,
\quad M=\frac{nm^2}{2}R^2,\\
Z_E(\beta)=\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E},
\qquad \rho_E(\beta)=e^{-\beta H_E}/Z_E(\beta),
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\end{gathered}
\tag{1}
\]

The forms and the complete Yukawa multiplication operator \(F\) are the prescribed ones. The external \(E\) has no Hamiltonian of its own. The result is

\[
\boxed{
\sup_{\substack{n\ge2,\;0\le q\le Bn\\E^*\subset\mathrm{ad}^{\otimes q},\;\beta\in I}}
\frac1{n^2}
\operatorname{Tr}\rho_E(\beta)
\left(T+V+M+|F|\right)<\infty.
}
\tag{2}
\]

Here \(|F|\) is the pointwise positive absolute value of the original Hermitian fermion matrix. Constants may depend on \(B,m,I\); no mass-uniform conclusion is asserted.

## Oscillator current

Use a trace-orthonormal Hermitian basis, with \([t_a,t_b]=if_{abc}t_c\), and fix an auxiliary oscillator frequency \(\omega>0\). Thus

\[
\begin{gathered}
\sum_{a,b}f_{abc}f_{abe}=2n\delta_{ce},
\qquad
x_I^a=\frac{a_{Ia}+a_{Ia}^\dagger}{\sqrt{2n\omega}},\\
Q=\sum_{I,a}a_{Ia}^\dagger a_{Ia},
\qquad
T+\frac{n\omega^2}{2}R^2
=\omega\left(Q+\frac{9d}{2}\right).
\end{gathered}
\tag{3}
\]

All following operator identities initially hold on the finite-particle core, tensored with arbitrary fermion and external vectors. Put \((T_c)_{ab}=-if_{abc}\), the Hermitian adjoint generators. For a unit flavor vector \(u\in\mathbb C^9\), write \(a_{ua}=\sum_Iu_Ia_{Ia}\), and define its color current by

\[
J_c(u)=\sum_{a,b}a_{ua}^\dagger(T_c)_{ab}a_{ub}.
\tag{4}
\]

On the \(k\)-particle space of this one canonical flavor mode, the color representation is \(\operatorname{Sym}^k(\mathrm{ad})\subset\mathrm{ad}^{\otimes k}\). Every constituent has dominant highest weight \(\mu\le k\theta\), where \(\theta\) is the highest root. With roots of squared length two, the Casimir is \(C_2(\mu)=(\mu,\mu+2\rho)\). Dominance gives

\[
\begin{gathered}
C_2(k\theta)-C_2(\mu)
=(k\theta-\mu,k\theta+\mu+2\rho)\ge0,
\qquad C_2(k\theta)=2k(n-1+k),\\
\sum_cJ_c(u)^2\le 2Q(n-1+Q),
\qquad
\left.\sum_cJ_c(u)^2\right|_{Q\le L}
\le2L(n+L).
\end{gathered}
\tag{5}
\]

The first inequality follows by expanding \(k\theta-\mu\) into nonnegative simple roots and pairing with the strictly dominant second factor. A unitary change of the nine flavor modes makes \(u\) a coordinate mode, so its occupation is at most \(Q\). The other modes, original fermions, and external carrier may be arbitrarily entangled; they do not change this operator bound.

Fix distinct spatial indices \(I,J\), and define

\[
A_c=\sum_{a,b}f_{abc}a_{Ia}a_{Jb},
\qquad B_c=\sum_{a,b}a_{Ia}^\dagger(T_c)_{ab}a_{Jb},
\qquad J_{I,c}=J_c(e_I).
\tag{6}
\]

For \(u_\pm=(e_I\pm e_J)/\sqrt2\) and \(v_\pm=(e_I\pm i e_J)/\sqrt2\), polarization gives

\[
B_c=\frac12\left[J_c(u_+)-J_c(u_-)
-iJ_c(v_+)+iJ_c(v_-)\right].
\qquad
\sum_c\|B_c\psi\|^2\le8L(n+L)\|\psi\|^2
\quad(\psi=\mathbf1_{[0,L]}(Q)\psi).
\tag{7}
\]

The same bound holds for \(B_c^\dagger\), by interchanging \(I,J\).

## Jacobi improvement

The exact identity that improves the annihilation-pair estimate is

\[
\boxed{
\sum_cA_c^\dagger A_c
=\sum_cB_c^\dagger B_c-2nQ_J
-\sum_cJ_{I,c}J_{J,c},
\qquad Q_J=\sum_a a_{Ja}^\dagger a_{Ja}.
}
\tag{8}
\]

For a direct sign check, write every quartic monomial as \(a_{Ia}^\dagger a_{Jb}^\dagger a_{Id}a_{Je}\). The coefficients of the three quartic expressions \(\sum A_c^\dagger A_c\), \(\sum B_c^\dagger B_c-2nQ_J\), and \(\sum J_{I,c}J_{J,c}\) are respectively \(\sum_cf_{abc}f_{dec}\), \(-\sum_cf_{bdc}f_{aec}\), and \(-\sum_cf_{adc}f_{bec}\). Jacobi says \(\sum_cf_{abc}f_{dec}=\sum_c(f_{adc}f_{bec}-f_{aec}f_{bdc})\), which proves (8). The \(2nQ_J\) term is the single normal-order contraction in \(B_c^\dagger B_c\).

Since the two flavor currents commute, positivity of \(\sum_c(J_{I,c}+J_{J,c})^2\) and (5)–(8) imply

\[
\begin{aligned}
\sum_c\|A_c\psi\|^2
&\le\sum_c\|B_c\psi\|^2
+\frac12\sum_c\left(\|J_{I,c}\psi\|^2+\|J_{J,c}\psi\|^2\right)
\le10L(n+L)\|\psi\|^2,\\
\sum_c[A_c,A_c^\dagger]
&=2n(Q_I+Q_J+d),\\
\sum_c\|A_c^\dagger\psi\|^2
&\le\left[10L(n+L)+2n(L+d)\right]\|\psi\|^2
\qquad (\psi=\mathbf1_{[0,L]}(Q)\psi).
\end{aligned}
\tag{9}
\]

The commutator is another direct CCR calculation: its two single contractions give \(2nQ_I,2nQ_J\), and its double contraction gives \(2nd\). This estimate depends on the actual bosonic Fock structure, not just the norm of the bracket map on two independent adjoint tensor factors.

For each of the 72 ordered pairs \(I\ne J\), the bracket multiplication in oscillator variables is \(A_c+A_c^\dagger+iB_c-iB_c^\dagger\). Hence the original normalization of \(V\), followed by four-term Cauchy–Schwarz and (7), (9), gives

\[
\begin{aligned}
\langle V\rangle_\psi
&=\frac1{16n\omega^2}\sum_{I\ne J,c}
\left\|\bigl(A_c+A_c^\dagger+iB_c-iB_c^\dagger\bigr)\psi\right\|^2\\
&\le\frac{72}{\omega^2}
\left[\frac{9L^2}{n}+\frac{19L}{2}+\frac d2\right]\|\psi\|^2
=\frac{36d+684L+648L^2/n}{\omega^2}\|\psi\|^2\\
&\le\frac{1000}{\omega^2}\left(n^2+\frac{L^2}{n}\right)\|\psi\|^2.
\end{aligned}
\tag{10}
\]

For the last inequality use \(684L\le342(L^2/n+n)\), followed by \(36d+342n\le207n^2\) for \(n\ge2\). The preceding steps also hold with the scalar cutoff bounds replaced by the corresponding expectations of \(Q,Q^2\). Thus, more generally,

\[
\boxed{
\langle\psi,V\psi\rangle
\le\frac{1000}{\omega^2}
\left(n^2\|\psi\|^2+\frac1n\|Q\psi\|^2\right),
\qquad \psi\in D(Q).
}
\tag{11}
\]

Finite-number truncations converge in the graph norm of \(Q\). Equation (11) makes their differences Cauchy in the quartic form norm, so closedness of the positive multiplication form extends the estimate to \(D(Q)\). No assertion that \(V\) preserves a number cutoff is used. The complete fermion and external factors are spectators throughout this calculation.

## Universal physical trial

The word construction in [creation polar screen, (2)–(3)](creation-polar-screen29.md) gives a nonzero homogeneous covariant into any constituent of \(\mathrm{ad}^{\otimes q}\), of some degree

\[
0\le\ell\le L_{n,q}:=q(2\lfloor\log_2n\rfloor+1).
\tag{12}
\]

To recall why existence has no spectral or conditioning assumption, take the five traceless complex matrices consisting of the downward and upward binary-tree shifts and \(E_{11}-I/n\). Every matrix unit is a linear combination of two words of degree at most \(2\lfloor\log_2n\rfloor+1\). Their traceless projections span \(\mathfrak{sl}_n\) at this tuple. Tensor \(q\) such homogeneous covariants and apply an equivariant surjection onto \(E\). At least one resulting homogeneous \(E\)-valued polynomial is nonzero. Its component functions, with the pullback action on polynomials, contain \(E^*\). The complex tuple is only an algebraic nonvanishing witness for Bargmann polynomials.

Realize this nonzero copy of \(E^*\) in the oscillator eigenspace \(Q=\ell\), and pair it with \(E\) using a normalized invariant tensor. Tensor with the original invariant fermion vacuum. This yields a normalized \(\Psi_E\in\mathcal H_E\) supported exactly at number \(\ell\). Equivalently, apply the homogeneous creation polynomial to the oscillator vacuum and normalize its nonzero norm. For \(q=0\), take the ordinary complete vacuum. Number orthogonality and (10) give

\[
\begin{gathered}
\langle T+M\rangle_{\Psi_E}
=\frac12\left(\omega+\frac{m^2}{\omega}\right)
\left(\ell+\frac{9d}{2}\right),
\qquad \langle F\rangle_{\Psi_E}=0,\\
\langle H_E\rangle_{\Psi_E}
\le\frac12\left(\omega+\frac{m^2}{\omega}\right)
\left(L_{n,q}+\frac{9d}{2}\right)
+\frac{1000}{\omega^2}\left(n^2+\frac{L_{n,q}^2}{n}\right).
\end{gathered}
\tag{13}
\]

The quadratic expectation follows because the \(aa\) and \(a^\dagger a^\dagger\) terms change total number by two. The Yukawa expectation vanishes by bosonic parity: every component has parity \((-1)^\ell\), while \(F\) is linear in \(X\). It also vanishes in the chosen invariant fermion vacuum. These polynomial-Gaussian vectors are Schwartz and lie in the original interacting form domain; invariant compact cutoffs give approximation by its physical core.

Fixing, for example, \(\omega=1\), and using \(q\le Bn\),

\[
L_{n,q}=O_B(n\log n),
\qquad \frac{L_{n,q}^2}{n}=O_B(n\log^2n)=O_B(n^2),
\qquad
\boxed{\langle H_E\rangle_{\Psi_E}\le C_{B,m}n^2.}
\tag{14}
\]

The constants are uniform for all \(n\ge2\), since \(\sup_{n\ge2}\log^2n/n<\infty\). This is one physical vector and pays no \(\log\dim E\) penalty in its energy or in the spectral Jensen lower bound. It is not a transport estimate on an arbitrary charged state.

## Fermion-only charge trial

Berenstein and Zelevinsky prove in **Theorem 6, printed page 14** of *Triple Multiplicities for sl(r+1) and the Spectrum of the Exterior Algebra of the Adjoint Representation*, Journal of Algebraic Combinatorics **1** (1992), 7–22, that for \(\mathfrak g=\mathfrak{sl}_{r+1}\) and a dominant integral highest weight \(\lambda\),

\[
V_\lambda\subset\Lambda^*\mathfrak g
\quad\Longleftrightarrow\quad
2\rho-\lambda\in\sum_{j=1}^{r}\mathbb Z_{\ge0}\alpha_j.
\tag{15}
\]

The statement was checked in the [author-hosted original PDF](https://pages.uoregon.edu/arkadiy/triple.pdf); the [journal DOI is 10.1023/A:1022429213282](https://doi.org/10.1023/A:1022429213282). This is the proved type-A occurrence theorem, beyond the separate general character identity \(\Lambda^*\mathfrak g\cong(V_\rho\otimes V_\rho)^{\oplus2^r}\).

For \(\mathfrak{sl}_n\), \(\theta=\sum_{j=1}^{n-1}\alpha_j\) and \(2\rho=\sum_{j=1}^{n-1}j(n-j)\alpha_j\). Therefore

\[
q\le n-1\quad\Longrightarrow\quad
q\theta\le2\rho,
\qquad
V_\lambda\subset\mathrm{ad}^{\otimes q}
\quad\Longrightarrow\quad\lambda\le q\theta\le2\rho
\quad\Longrightarrow\quad V_\lambda\subset\Lambda^*\mathfrak{sl}_n.
\tag{16}
\]

If \(q\le8(n-1)\), split \(q=q_1+\cdots+q_8\) with \(0\le q_j\le n-1\). Decompose each \(\mathrm{ad}^{\otimes q_j}\) into irreducibles. Any chosen constituent \(E^*\subset\mathrm{ad}^{\otimes q}\) occurs in a tensor product of eight such irreducibles; by (16), one copy of each of those eight factors occurs in its corresponding original exterior species. Thus

\[
q\le8(n-1)\quad\Longrightarrow\quad
E^*\subset(\Lambda^*\mathfrak{sl}_n)^{\otimes8}
\cong\mathcal F_n.
\tag{17}
\]

No multiplicity-preserving embedding of the whole adjoint tensor power is required. Write \(d_E=\dim E\). If \(\eta_1,\ldots,\eta_{d_E}\) are an orthonormal copy of \(E^*\) in \(\mathcal F_n\), and \(e_1,\ldots,e_{d_E}\) is its dual orthonormal basis in \(E\), the normalized invariant vector is \(\zeta_E=d_E^{-1/2}\sum_j\eta_j\otimes e_j\). With the normalized scalar Gaussian \(\phi_\omega\propto e^{-n\omega R^2/2}\), the vector \(\phi_\omega\zeta_E\in\mathcal H_E\) has

\[
\boxed{
\langle H_E\rangle_{\phi_\omega\zeta_E}
=\frac{9d}{4}\left(\omega+\frac{m^2}{\omega}\right)
+\frac{9d}{\omega^2}.
}
\tag{18}
\]

The original Gaussian quartic mean is \(9d/\omega^2\), with 72 ordered spatial pairs and color contraction \(2nd\). The Yukawa mean is zero because the bosonic density is even and \(F(X)\) is odd, regardless of entanglement between the fermion carrier and \(E\). This is a trial in the complete fermion space, not a truncation of its thermal trace. Equation (17) is only needed for this stronger explicit trial; the universal result (14) already covers every fixed \(B\).

## Actual Gibbs bound

The established ambient estimate \(\|F(X)\|\le\sqrt{32nd}\,R\) gives the pointwise matrix and form bounds

\[
|F|\le\frac M2+\mathcal B_n,
\qquad
H_E+\mathcal B_n\ge T+V+\frac M2,
\qquad
\mathcal B_n=\frac{32d}{m^2}.
\tag{19}
\]

Dropping \(V\ge0\) leaves an oscillator of frequency \(\Omega=m/\sqrt2\). Min–max and enlargement to the ambient external tensor product prove compact resolvent, heat-trace finiteness, and

\[
\begin{aligned}
Z_E(\beta)
&\le(\dim E)\,2^{8d}e^{\beta\mathcal B_n}
\left[2\sinh(\beta\Omega/2)\right]^{-9d},\\
Z_E(\beta)
&\ge \exp[-\beta\langle H_E\rangle_{\Psi_E}]
\ge e^{-\beta C_{B,m}n^2},
\qquad
\log\dim E\le q\log d\le Bn\log(n^2-1).
\end{aligned}
\tag{20}
\]

The upper dimension factor comes solely from the ambient enlargement. The second line uses scalar Jensen in a single normalized physical trial. It is not a claim that the trace definition contains that factor. Consequently \(|\log Z_E(\beta)|\le C_{B,m,J}n^2\) on every compact positive interval \(J\), uniformly over the stated charges.

For \(f_E(\beta)=\log Z_E(\beta)\), convexity and the bounds at \(\beta,\beta/2\) imply

\[
\langle H_E\rangle_{\rho_E}
=-f_E'(\beta)
\le\frac2\beta\left[f_E(\beta/2)-f_E(\beta)\right]
\le C_{B,m,I}n^2.
\tag{21}
\]

Differentiation follows from nearby-temperature heat-trace finiteness after the scalar shift \(\mathcal B_n\). No assumption on positivity of an externally charged massless Hamiltonian is required for this argument. Combining (19), (21) gives

\[
\begin{aligned}
\operatorname{Tr}\rho_E\left(T+V+\frac M2\right)
&\le\langle H_E\rangle_{\rho_E}+\mathcal B_n
\le C_{B,m,I}n^2,\\
\operatorname{Tr}\rho_E(T+V+M+|F|)
&\le3\langle H_E\rangle_{\rho_E}+4\mathcal B_n
\le C'_{B,m,I}n^2.
\end{aligned}
\tag{22}
\]

This proves (2) for the original interacting Gibbs state, including the complete signed Yukawa interaction in its defining Hamiltonian.

The same argument permits a larger charge budget. If a family obeys \(L_{n,q}=q(2\lfloor\log_2n\rfloor+1)\le Cn^{3/2}\), then (13) still gives a trial mean \(O_{C,m}(n^2)\), while \(\log\dim E\le q\log d=O_C(n^{3/2})\) in (20). Thus (2), (21), and (22) hold uniformly for this family, with constants depending on \(C,m,I\). In particular, one may allow \(q=O(n^{3/2}/\log n)\). This follows from the same actual trial and heat bounds; it assumes no additional representation-occurrence theorem.

More quantitatively, put \(s_n=2\lfloor\log_2n\rfloor+1\). For every integer \(q\ge0\) and every \(E^*\subset\mathrm{ad}^{\otimes q}\), the explicit trial in (13), the bound \(\log\dim E\le q\log d\le Cqs_n\), and the same secant argument prove \(\operatorname{Tr}\rho_E(T+V+M+|F|)\le C_{m,I}(n^2+qs_n+q^2s_n^2/n)\). The constant is independent of \(q,E,n\).

Consequently, any probability law \(p_E\) with assigned occurrence degrees \(E^*\subset\mathrm{ad}^{\otimes q_E}\) and \(\sum_Ep_Eq_E^2\le Kn^2\) satisfies \(\sum_Ep_E\operatorname{Tr}\rho_E(T+V+M+|F|)\le C_{K,m,I}n^2\). Indeed, \(\sum_Ep_Eq_E\le\sqrt K\,n\), and \(ns_n^2=O(n^2)\). The law may depend on \(n,\beta\); the second-moment constant must be uniform. This is an average of the actual sector Gibbs means at the same mass and temperature. It does not replace a conditional corner state by its sector Gibbs state or identify the occurrence degree with a separately defined charge statistic.

This applies to the actual corner charge law obtained by deleting a fixed number \(k\) of colors from the rank-\(N=n+k\) singlet Gibbs state, with \(n\ge\max\{2,k\}\). The established [screening control, (10)–(13)](../work/screening-control.md) defines \(\ell(\lambda)=\frac12\sum_i|\lambda_i|\), proves \(\sum_\lambda p_\lambda\ell(\lambda)^2=O_{m,I}(k^2N^2)\), and supplies an adjoint occurrence degree \(q_\lambda\le\ell(\lambda)\) for the conjugate corner charge. Hence \(\sum_\lambda p_\lambda\operatorname{Tr}\rho_{E_\lambda}(T+V+M+|F|)=O_{k,m,I}(n^2)\), with no charge cutoff. Here each \(\rho_{E_\lambda}\) is the unpinned canonical rank-\(n\) sector Gibbs reference at the same original \(m,\beta\); only its weight \(p_\lambda\) comes from the rank-\(N\) state. The assertion does not bound the energy of the actual conditional corner states by replacing them with those Gibbs references.

## Spectral localization consequence

The [full-inertia Hardy bound](full-inertia-logdet-hardy27.md) is an ambient form inequality and permits the full coefficient space \(\mathcal F_n\otimes E\). Order the \(d\) collective-inertia eigenvalues as \(\lambda_1\le\cdots\le\lambda_d\), and put \(c_H=11-6\sqrt2\). If \(C_T=C_T(B,m,I)\) bounds the kinetic mean in (22), then for \(1\le k<d\),

\[
\Pr_{\rho_E}\{\lambda_{k+1}<2g\}
\le\frac{2g}{k+1}
\left\langle\operatorname{Tr}_{\mathrm{ad}}\mathcal I_X^{-1}\right\rangle_{\rho_E}
\le\frac{2C_Tn^2g}{c_H(k+1)}.
\tag{23}
\]

The proof of [adjoint Gibbs spectral localization, (11)–(16)](adjoint-gibbs-spectral-localization27.md) then applies with \(E\) replacing the adjoint: its invariant scalar cutoffs, Dirichlet form approximation, binary entropy inequality, and IMS bound do not depend on the carrier dimension. For any fixed \(0<a_{B,m,I}\le c_H/(4C_T)\), set \(g_{n,k}=a_{B,m,I}(k+1)/n^2\). The actual charged Dirichlet trace satisfies

\[
\boxed{
\sup_{\substack{\beta\in I,\;E^*\subset\mathrm{ad}^{\otimes q}\\0\le q\le Bn}}
\log\frac{Z_E^{\mathrm{full}}(\beta)}
{Z_E^{\{\lambda_{k+1}>g_{n,k}\}}(\beta)}
\le C_{B,m,I}\left(1+\frac n{k+1}\right).
}
\tag{24}
\]

In particular, the complementary trace is bounded by this same unrestricted \(Z_E\), so its weighted logarithm cancels in the entropy argument. No replacement by singlet typicality or an unnormalized ambient tail is involved.

## Scope

The result supplies actual Gibbs energy control and an actual spectral localization for every fixed linear adjoint-degree budget. It does not bound the quartic or Yukawa change under the creation polar map on a general interacting state. The estimate (11) requires a second oscillator-number moment; (22) supplies a first quadratic-energy moment and the original interaction means, not a uniform transported \(Q^2\) estimate. A conditional corner state also need not equal \(\rho_E\); any relative-entropy correction for such a state remains to be retained separately.

No comparison of these charged traces to the full singlet trace, complete rank-defect estimate, rank amplification, full-sequence rank limit, mass-removal limit, or low-temperature coefficient follows from (2) alone. Those remain separate parts of the stated research problem. This source changes no canonical result or status record.
