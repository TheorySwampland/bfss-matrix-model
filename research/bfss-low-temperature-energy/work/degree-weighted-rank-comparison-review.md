# Degree weighted rank comparison review

This is an independent audit of the complete [degree weighted rank comparison](degree-weighted-rank-comparison.md), equations (1)–(22), on 2026-10-02. The complete [entry](../ENTRY.md) and prescribed [problem](../input/problem.md) were read during this continuation. The review concerns the actual full-singlet Gibbs state at fixed \(m>0\) and \(\beta\) in a compact positive interval, with all nine bosonic and sixteen real fermionic species retained.

**Verdict: all twenty-two equations and their stated entropy and pressure scope pass.** The entropy proof, countable charge sum, pressure substitution, and physical three-form test were rederived. A second reviewer read the complete source and independently checked its CAR and center-of-mass argument, the three-form calculation, and the cited primary entropy reference. The energy identity was checked against the established Haar coefficients; the accompanying [corner coupling flow](corner-coupling-flow.md) supplies its separate calculation and physical energy-defect example.

## Equation audit

| Source equation | Check |
| --- | --- |
| (1) | The domain \(N>n\ge2\) implies \(N\ge3\); both coverage factors are positive, and the later denominator \(N^2-4\) is nonzero. |
| (2) | \(Q_N\) is the nonnegative total number operator for nine frequency-one, mass-\(N\) bosonic oscillators per real color; the vacuum subtraction and entropy constant are correct. |
| (3) | Both inequalities follow from conditional exact-cover Shearer and the Cartan comparison, with the stated uniform constants. |
| (4) | Gauge invariance gives the isotypic decomposition with normalized carrier density; the charge entropy contains two copies of the carrier logarithm. |
| (5) | The quartic single-trace, double-trace, and Yukawa coefficients agree with the dilated Haar energy difference. |
| (6) | The Gibbs variational substitution has the positive sign on the energy difference and retains the representation-dimension denominator. |
| (7) | Adjoint isotropy gives the exact dimension ratio, and \(N^2/(N^2-1)\le4/3\) gives the displayed bound. |
| (8) | Bosonic thermal entropy plus the finite fermion dimension gives \(\Lambda b\), including for non-coordinate color subspaces. |
| (9) | The conditional cover has coverage \(\gamma\); strong subadditivity permits discarding the complementary Cartan conditioning. |
| (10) | Chain rule and strong subadditivity have the stated orientation, and exact coverage accommodates negative conditional entropies. |
| (11) | The appended vacuum leaves total entropy unchanged; diagonal subset coverage is \(n/N\), followed by subadditivity. |
| (12) | Orthogonal decomposition of the trace direction gives the coefficients \(\sqrt{x}\), \(\sqrt{1-x}\), with vanishing vacuum cross expectations. |
| (13) | Substitution has the correct negative Cartan term; its coefficient and entropy are nonnegative. |
| (14) | Both rational identities hold and convert the coverage coefficient into the color-dimension coefficient. |
| (15) | The position dilation \(x^{-1/2}\) exactly matches the kinetic and mass terms and gives Yukawa factor \(\sqrt{x}\). |
| (16) | The direct-sum entropy formula is unchanged by the gauge-commuting dilation. |
| (17) | Sector Gibbs variationality applies on the multiplicity spaces, and all countable sums are finite as detailed below. |
| (18) | Division by \(d\) converts \(\alpha^{-1}\) into \(1/d_n\); both physical parameters remain fixed. |
| (19) | The squared norm of the unordered invariant three-form is \(Nd/3\), giving the stated normalization. |
| (20) | The \(AAA\) and \(ABB\) weights are \(nd_n/(Nd)\) and \(3kd_n/(Nd)\); the remaining weight is nonnegative. |
| (21) | Only the trivial and adjoint corner charges occur; the adjoint multiplicity is pure and the trivial multiplicity has the stated binary entropy. |
| (22) | At \(N=4,n=3\), the three probabilities and \(\frac15\log(27/256)<0\) are exact, while the full state is pure. |

## Finite entropy and CAR restriction

For every real color subspace \(L\), the color covariance of the oscillator number matrix is scalar because the adjoint representation is irreducible. Summing over the nine bosonic species gives

\[
\langle Q_L\rangle
=\frac{\dim L}{N^2-1}\langle Q_N\rangle.
\]

This uses only gauge invariance and finite occupation. For \(b=\dim L>0\), the bosonic maximum-entropy estimate is \(9b\,g(\langle Q_L\rangle/(9b))\); the \(8b\) complex fermionic modes contribute at most \(8b\log2\). Hence every color marginal used in the proof has finite entropy. The zero-dimensional subspace has zero entropy. Neither singlet support nor a cutoff is needed for this estimate.

The CAR issue is treated correctly. An arbitrary noncontiguous physical CAR restriction need not coincide with the usual partial trace in one fixed Jordan–Wigner ordering, even for an even state. For each particular entropy submodularity inequality, separately order the disjoint regions as \(I\setminus J\), \(I\cap J\), \(J\setminus I\), and then the exterior. Each of \(I,J,I\cup J,I\cap J\) is an interval in this ordering.

The global state is even, so every odd local expectation vanishes. On an even local operator supported in an interval, the prefix parity factors cancel. The physical restriction therefore agrees with the ordinary tensor restriction for each of the four regions in that chosen ordering. Bosonic factors commute with the fermionic algebra and can be attached to the same regions. Ordinary strong subadditivity then proves the desired mixed boson/CAR inequality. A separate two-region ordering proves subadditivity.

This argument also applies after the pure auxiliary factor is appended. All entropies remain finite, so the finite-entropy versions of the inequalities apply directly; alternatively one can pass through local finite occupation approximations. Moriya's [primary source](https://arxiv.org/pdf/math-ph/0405042), §1, sketches the commuting-square proof of CAR strong subadditivity for all states, and its Theorem 6 gives the triangle inequality for even states. The source's use requires only even states.

## Exact cover and Cartan mode

Each off-diagonal color direction occurs in exactly \(\binom{N-2}{n-2}\) of the \(\binom Nn\) principal subsets. Its coverage is consequently \(\gamma=n(n-1)/(N(N-1))\), rather than \(\alpha=d_n/d\). Conditional chain rule gives the exact-cover estimate even when individual conditional entropies are negative. Conditioning on all of \(D\) before applying this estimate is essential to the sharper remainder.

For a chosen subset \(S\), strong subadditivity in the orthogonal decomposition \(D=D_S\oplus(D\ominus D_S)\) gives

\[
\gamma\,[S_N-S_D]\le S_A-S_{D_S}.
\]

The state is invariant under all matrix-index permutations: multiplying a permutation matrix by a scalar makes it special unitary without changing its conjugation action. Hence the corner and Cartan entropies on the right do not depend on \(S\).

The pure auxiliary identity color has the same bosonic oscillator mass as the original Cartan colors. Orthogonal color rotation therefore preserves the oscillator vacuum and number-operator conventions. The enlarged diagonal state is permutation invariant and even. Its exact diagonal cover has coverage \(x=n/N\), giving

\[
S_D\le\frac Nn(S_{D_S}+S_{t_S}).
\]

Writing \(t_S=\sqrt{x}\,t_{\rm COM}+\sqrt{1-x}\,h_S\) gives

\[
\langle Q_{t_S}\rangle
=(1-x)\frac{\langle Q_N\rangle}{d},
\qquad
S_{t_S}\le\Lambda.
\]

The occupation identity uses the decoupled vacuum; it would not follow from an arbitrary auxiliary state. Combining the two entropy estimates leaves the negative term

\[
-\left(\gamma^{-1}-\frac Nn\right)S_{D_S},
\qquad
\gamma^{-1}-\frac Nn
=\frac{Nk}{n(n-1)}\ge0.
\]

Discarding it proves the first inequality in source (3). The second follows from \(S_A\le\Lambda d_n\) and source (14). For \(n\ge x_0N\), the remainder is at most \(\Lambda(1+k/x_0)\), hence \(O_{m,I,x_0}(k+1)\). At a fixed positive rank ratio it is \(O(N)\), so its pressure-density contribution vanishes. At \(n=N\), the exact comparison is the identity. No auxiliary color remains in either conclusion.

## Energy and charge sum

The bosonic dilation is unitary and commutes with the corner gauge action. It preserves the charge probabilities and all multiplicity entropies, while changing output coordinates by \(x^{-1/2}\) and momenta by \(x^{1/2}\). From the established Haar coefficients, its corner energy divided by \(\alpha\) is

\[
\begin{aligned}
T_N+M_N
&+\left[x-\frac{2(1-x)}{N^2-4}\right]V_N
+\frac{(1-x)N^2}{2(N^2-4)}G
+\sqrt{x}\,F_N
\end{aligned}
\]

in the expectation of the invariant state. Subtracting the original energy and using \(\sqrt{x}-1=-(1-x)/(1+\sqrt{x})\) gives source (5) and (15). In particular, no temperature or mass rescaling is hidden in the comparison. The bound \(0\le G\le r^4\), the actual Gibbs fourth radial moment, finite kinetic energy, and the linear Yukawa form bound justify every expectation.

Write \(s_\lambda=S(\widehat\sigma_\lambda)\), \(E_\lambda=\operatorname{Tr}(\widehat\sigma_\lambda H_{n,m,\lambda})\), and \(D_\lambda=\log d_\lambda\) on the charges with \(p_\lambda>0\). The entropy formula gives separately finite nonnegative quantities

\[
H(p),\qquad
\sum_\lambda p_\lambda D_\lambda,\qquad
\sum_\lambda p_\lambda s_\lambda,
\]

because their sum is \(S_A<\infty\). It follows immediately that \(0\le\chi_A\le2S_A\). The ambient Hamiltonian has a common finite lower bound at the fixed rank and finite expectation in the dilated corner state. Therefore the conditional energies are finite almost surely and \(\sum_\lambda p_\lambda|E_\lambda|<\infty\). No positivity assumption on a charged sector is necessary for this conclusion.

Set \(L_\lambda=\log(Z^{\rm mult}_{n,m,\lambda}/d_\lambda)\). The finite ambient heat trace bounds its positive part:

\[
L_\lambda
\le\log Z^{\rm ambient}_{n,m}.
\]

The sectorwise variational principle supplies the lower bound

\[
L_\lambda
\ge s_\lambda-\beta E_\lambda-D_\lambda
\ge-\beta E_\lambda-D_\lambda.
\]

Thus \(L_\lambda^-\le\beta|E_\lambda|+D_\lambda\), and both parts of \(L_\lambda\) are integrable against the actual charge distribution. One may now sum the sectorwise variational inequalities, or take finite charge truncations, without subtracting infinite terms. This verifies source (16)–(17) for countably many charges.

Finally,

\[
\begin{aligned}
\log Z^s_{N,m}
&=S_N-\beta E_N\\
&\le
\alpha^{-1}(S_A-\beta\widehat E_A)
+\beta(\alpha^{-1}\widehat E_A-E_N)
+\Lambda\left(1+\frac{Nk}{n}\right).
\end{aligned}
\]

The preceding variational bound gives source (6), and division by \(d\) gives source (18). The charge entropy \(\chi_A\) is separate from the representation-dimension denominator and cannot be omitted by rearranging it. The prescribed pressure normalization remains \(N^{-2}\): since \(\log Z^s_{N,m}=O_{m,I}(N^2)\), its difference from the color-dimension normalization in (18) is \(\log Z^s_{N,m}/[N^2(N^2-1)]=O_{m,I}(N^{-2})\), and the same calculation applies at rank \(n\).

The conditional rank-envelope criterion also passes. For every \(N\ge n\ge2\), \(n+N(N-n)=N^2-n(N-1)\le N^2-1\), so the explicit entropy remainder in (18) is at most \(\Lambda/n\), uniformly over all larger ranks. Put \(\Pi_N=\log Z^s_{N,m}/(N^2-1)\), and let \(B_{Nn}=[\sum_\lambda p_\lambda a_\lambda+\chi_A]/d_n+\beta(1-n/N)\langle\mathcal D_{N,n/N}\rangle/d\) for \(N>n\), with \(B_{nn}=0\). If \(b_n=\sup_{N\ge n}(B_{Nn})_+\to0\), then (18), together with the identity case \(N=n\), gives \(\sup_{N\ge n}\Pi_N\le\Pi_n+b_n+\Lambda/n\). Choose \(n\) along a subsequence realizing the finite \(\liminf\Pi_n\). The left side tends to \(\limsup\Pi_N\), proving equality of the two limits and full-sequence convergence. The established pressure bounds give \(\sup_{N\ge n}|\Pi_N-p_N|=O_{m,I}(n^{-2})\), so the prescribed \(p_N=\log Z^s_{N,m}/N^2\) has the same limit and its corresponding envelope inequality has only an additional \(O_{m,I}(n^{-2})\) error. This is a sufficient conditional statement about the combined signed defect; it does not prove \(b_n\to0\) or require the separate defects to vanish individually.

## Physical charge test

With the prescribed orthonormal Hermitian generators, \(f^{abc}\) is real and totally antisymmetric, and

\[
\sum_{a,b,c}(f^{abc})^2=2N(N^2-1).
\]

Each unordered triple occurs six times, so the norm in source (19) is one. The invariant three-form and the fermion vacuum are both gauge invariant. An isotropic bosonic Gaussian is a product across orthogonal color factors and is a gauge singlet. The resulting vector is therefore a physical pure singlet in the form domain. Its odd fermion parity does not obstruct evenness of its density matrix.

Because \(A=\mathfrak{su}(n)\) is a Lie subalgebra and \(B\perp A\), the \(AAB\) structure constants vanish. For \(a,a'\in A\), subtraction of the internal adjoint contraction from the full one gives

\[
\sum_{b,c\in B}f^{abc}f^{a'bc}
=2(N-n)\delta_{aa'},
\qquad
\sum_{b<c\in B}f^{abc}f^{a'bc}
=k\delta_{aa'}.
\]

The internal \(AAA\) squared norm is \(nd_n/3\), while the \(ABB\) squared norm is \(kd_n\). Multiplication by \(3/(Nd)\) proves source (20). The second displayed contraction makes the normalized \(ABB\) vector maximally entangled over the corner adjoint carrier. Its multiplicity is pure because its corner support has exactly one fermion in one fixed species.

The \(AAA\), \(ABB\), and \(BBB\) components have respectively zero, two, and three boundary fermions. Their cross terms vanish on restriction to the corner. The two trivial-charge corner vectors, vacuum and the internal three-form, are orthogonal, giving the binary multiplicity entropy in source (21). Substitution of \(N=4,n=3\) then yields source (22).

This example disproves replacing \(S_A\) by the charged multiplicity entropy in a bare dimension-weighted Shearer inequality. It does not disprove the actual Gibbs comparison, establish an extensive charge defect, or exclude compensation involving energy. The source states these distinctions correctly.

## Scope

The result is a global comparison for the actual same-\((\beta,m)\) pressure, retaining the physical quartic and Yukawa terms and the charged multiplicity denominator. Its explicit entropy remainder is subplanar at fixed rank ratio. The proof does not show subplanar charge entropy, a small weighted charged excess, or a small positive energy defect in the actual Gibbs state. A further Gibbs-specific bound or a quantitative compensation between the defects is needed for the proposed pressure application; no planar limit, mass-removal limit, or low-temperature coefficient follows here.

No existing research source was edited in this audit.
