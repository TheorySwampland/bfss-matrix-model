# Quartic corner spike check

**Verdict: PASS.** The [spike source](quartic-corner-spike18.md), equations (1)–(20), proves a pointwise adjacent-corner variance asymptotic and a genuine nongibbs physical-singlet obstruction to a variance estimate based only on the stated scalar moment scales. Its smoothed-state conclusion is a lower limit at least two after normalization by \(N^3\), together with an upper bound of that order. It does not identify the smoothed limit with two and does not disprove the actual-Gibbs target.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [corner variance task](quartic-corner-variance-task18.md), [corner coupling flow](../work/corner-coupling-flow.md), and source. The exact response expansion and its remainder were checked against the [variance derivation](quartic-corner-variance-derivation18.md) and [independent projector check](quartic-corner-poincare-check18.md). The Gaussian smoothing coefficients and quartic second-moment estimate also received an independent calculation from a separate agent. This review writes only a new file and makes no change to the completed potential-pin scope.

## Configuration

Write \(s=\sqrt N\), \(D_{12}=E_{11}-E_{22}\), and retain the source definitions of \(D_1,D_2,B,J\). The useful elementary products are
\[
[D_1,B]=J,\qquad [D_1,J]=B,\qquad
[D_2,J]=-B,\qquad [B,J]=-2D_{12},
\qquad B^2=E_{11}+E_{22}.
\tag{C1}
\]
Consequently the only nonzero ambient commutator is \([\mu_1,\mu_2]=sJ\), with squared Hilbert–Schmidt norm \(2N\). The ordered-pair normalization gives \(V(\mu)=(N/2)(2N)=N^2\). Also
\[
\operatorname{Tr}\mu_1^2=2N,\quad
\operatorname{Tr}\mu_2^2=2N+2,\quad
\operatorname{Tr}\mu_1\mu_2=N,
\]
so \(R^2=4N+2\) and \(G=2[2N(2N+2)-N^2]=6N^2+8N\). Source (1)–(2) pass, including tracelessness and the ambient coefficient.

The positive potential gradient is \(F_I=N\sum_J[X_J,[X_J,X_I]]\). Equation (C1) gives
\[
F_1=N^2B+2N^{3/2}D_{12},\qquad F_2=N^2B,
\qquad F_I=0\quad(I\ge3).
\tag{C2}
\]
The anticommutators use \(\{D_1,B\}=\{D_2,B\}=B\) and \(\{D_1,D_{12}\}=2E_{11}\). Thus
\[
K=N^{5/2}B+N^2(3E_{11}+E_{22}),\qquad
\operatorname{Tr}K=4N^2,
\]
\[
\operatorname{Tr}K^2=2N^5+10N^4,
\qquad \operatorname{Tr}K_0^2=2N^5+10N^4-16N^3.
\tag{C3}
\]
The cross term in \(\operatorname{Tr}K^2\) vanishes because one matrix is off diagonal and the other diagonal. This independently verifies source (3)–(4); the \(N^5\) term is retained.

## Haar asymptotic

The four-projector trace expansion has one-projector coefficient \(-\operatorname{Tr}(QK)\), so for \(Q=uu^*\) it gives the exact source (5). Its remaining terms contain at least two occurrences of \(Q\). Splitting each trace at these occurrences gives products of entries \(u^*Wu\). For a block of length at least two,
\[
\|u^*Wu\|_{L^p}\le (p!)^{1/p}\frac{\|W\|_1}{N}
\le (p!)^{1/p}\frac{\prod\|X_I\|_{\rm HS}}{N}.
\]
For a length-one block, ambient tracelessness removes all singleton cycles in the uniform-vector moment formula, giving the same bound with \(\|X_I\|_{\rm HS}\) in place of \(\|W\|_1\). Hölder with \(p\le8\), the finite number of insertion choices, and the prefactor \(N\) yield \(\|\mathcal R_P\|_2\le C R^4/N\). In particular the bound is valid for the stated low-rank spike.

The exact complex-sphere second moment is
\[
\operatorname{Var}(u^*Ku)
=\frac{\operatorname{Tr}K^2-(\operatorname{Tr}K)^2/N}{N(N+1)}.
\tag{C4}
\]
Its numerator is (C3). The centered remainder is \(O(N)\), while the standard deviation in (C4) divided by \(N^{3/2}\) tends to \(\sqrt2\). The reverse triangle inequality therefore proves source (7):
\[
\frac{\mathcal V_V(\mu)}{N^3}\longrightarrow2.
\tag{C5}
\]
Since \((V^2+R^8)/N^2=O(N^2)\) on this configuration, the asserted failure of a rank-independent pointwise bound by that expression follows. The optional description using scaled Haar coordinates agrees with (C3)–(C4) and is unnecessary for this conclusion.

## Physical state and domain

The orbit mixture \(p_N\) is a normalized, positive, gauge-invariant scalar probability density. Pairing the sixteen real adjoint fermion species into eight complex species gives the complete exterior Fock representation; its vacuum is gauge invariant. Hence \(\sqrt{p_N}\otimes\Omega_{\rm F}\) is a normalized vector in the prescribed full singlet Hilbert space. This construction does not replace the wavefunction by a mixed density matrix or discard fermion modes.

For completeness, smoothness and rapid decay hold at every fixed rank. If \(Z=U\mu U^*\), then \(\|Z\|=\|\mu\|\), and every derivative of \(g_N(X-Z)\), divided by that positive Gaussian, is a polynomial in \(X-Z\). Its absolute value is bounded uniformly over the compact orbit by a polynomial in \(\|X\|\). Integrating shows that \(|\partial^a p_N|/p_N\) has polynomial growth. The chain rule then gives polynomial bounds on \(|\partial^a\sqrt{p_N}|/\sqrt{p_N}\). Finally
\[
p_N(X)\le \left(\frac N{2\pi}\right)^{D/2}
\exp\left[-\frac N2(\|X\|-\|\mu\|)^2\right]
\quad\text{for }\|X\|\ge\|\mu\|.
\]
Thus \(\sqrt{p_N}\) is Schwartz. Invariant smooth radial cutoffs converge in the graph norm of the differential Hamiltonian, since its multiplication coefficients are polynomials of degree at most four. This places the state in the prescribed operator domain and in the domains of the individual \(T,V,M,F\). In particular \(\langle H^2\rangle\) below means \(\|H\Psi_N\|^2\), which only requires the domain of \(H\).

The orbit can be removed from the expectation of any gauge-invariant scalar multiplication observable by conjugating the Gaussian noise. This proves source (9), including its use for the Haar variance function.

## Moment estimate

The Gaussian radial formula with \(D=9(N^2-1)\) gives all source (10) scales. For the quartic estimate, a fixed traceless Hermitian \(A\) obeys
\[
\mathbb E\|[A,\eta]\|_{\rm HS}^2=2\operatorname{Tr}A^2,
\qquad
\mathbb E\|[A,\eta]\|_{\rm HS}^4
\le12(\operatorname{Tr}A^2)^2.
\tag{C6}
\]
The second inequality is the fourth-moment bound for a real Gaussian vector in a Hilbert space. Conditioning on one of two independent flavors gives
\[
\mathbb E\|[\eta_I,\eta_J]\|_{\rm HS}^4
\le \frac{12d(d+2)}{N^2}=O(N^2),\qquad d=N^2-1.
\tag{C7}
\]
The deterministic spike commutator also has fourth power of its Hilbert–Schmidt norm equal to \(4N^2\). Expanding each perturbed commutator, applying the fourth-power triangle inequality, and summing the fixed number of spatial pairs proves \(\langle V^2\rangle=O(N^4)\). No operator-norm assumption on the spike is made.

The posterior derivative identities in source (13) are exact. Put \(Y=\mathbb E(\|\eta\|^2\mid X)\) and \(z=\|\mathbb E(\eta\mid X)\|^2\), so \(0\le z\le Y\). They imply
\[
\left|\frac{\Delta\sqrt{p_N}}{\sqrt{p_N}}\right|
\le\frac{ND}{2}+\frac{N^2Y}{2},
\qquad
\mathbb E Y^2\le\frac{D(D+2)}{N^2}.
\tag{C8}
\]
Using \((a+b)^2\le2(a^2+b^2)\) and \(T=-\Delta/(2N)\) gives exactly the conservative bound in source (14), \(\langle T^2\rangle\le(D^2+D)/4\). The score also gives \(\langle T\rangle\le D/8\).

At fixed positive mass, \(\langle M^2\rangle=(Nm^2/2)^2\langle R^4\rangle=O_m(N^4)\). The established full fermion inequality \(F^2\le32NdR^2I\) gives \(\langle F^2\rangle=O(N^4)\). Since all four operator images exist, the vector inequality \(\|\sum_{a=1}^4v_a\|^2\le4\sum_a\|v_a\|^2\) proves source (15). There is no squaring of a form lower bound. Finally Cauchy–Schwarz yields \(\langle R^2V\rangle=O(N^3)\), so the checked force inequality gives \(\langle\|\nabla V\|^2\rangle=O(N^4)\). Source (10)–(15) pass.

## Gaussian corner average

For a fixed corner, orthogonal projection onto the embedded traceless \(\mathfrak{su}(n)\) coordinates preserves Gaussian covariance \(1/N\). If \(A\) is a traceless corner matrix, completeness in the corner basis gives
\[
\mathbb E\|[A,\eta_A]\|_{\rm HS}^2
=\frac{2n}{N}\operatorname{Tr}A^2,
\qquad
\mathbb E\|[\eta_{A,I},\eta_{A,J}]\|_{\rm HS}^2
=\frac{2n(n^2-1)}{N^2}\quad(I\ne J).
\tag{C9}
\]
In each unordered pair, the two linear terms contribute \((2n/N)(\|A_I\|^2+\|A_J\|^2)\). There are eight partners per flavor and 36 unordered pairs. Multiplication by the unordered coefficient \(N/2\) proves
\[
\mathbb E_\eta V_A^P(\mu+\eta)
=V_A^P(\mu)+8nR_A^2(\mu)+\frac{36n(n^2-1)}N.
\tag{C10}
\]
Every omitted mixed term has zero mean by centering and independence of flavors. This independently verifies every constant in source (16).

## Surviving variance

Source (17) follows by expanding \(P=I-uu^*\) in the squared compression and subtracting its corner trace. It can be checked quantitatively by setting \(S=\sum_I\mu_I^2\):
\[
S=(N+1)(E_{11}+E_{22})+2NE_{33}+\sqrt N B,
\qquad \operatorname{Tr}S^2=6N^2+6N+2.
\tag{C11}
\]
Equation (C4) applied to \(S\) gives \(\|u^*Su-\mathbb Eu^*Su\|_2=O(1)\). The fourth uniform-vector moment for traceless \(\mu_I\) gives
\[
\|(u^*\mu_Iu)^2\|_2
\le\sqrt{24}\,\frac{\|\mu_I\|_{\rm HS}^2}{N^2}
=O(N^{-1}).
\]
Thus \(\|R_A^2-\mathbb ER_A^2\|_2=O(1)\), as claimed. The additional centered term in (C10) has norm \(O(N)\). Together with (C5), this proves the exact limit two in source (18) for the variance of the Gaussian-averaged function.

Centering in the projector variable is a bounded linear map on \(L^2\). Jensen therefore proves source (19), with the stated direction. Combining it with orbit invariance yields
\[
\liminf_{N\to\infty}
\frac{\langle\mathcal V_V\rangle_{\Psi_N}}{N^3}\ge2.
\tag{C12}
\]
The source correctly retains a lower limit here. Finally \(\langle R^4V\rangle\le\langle R^8\rangle^{1/2}\langle V^2\rangle^{1/2}=O(N^4)\), so the response bound \(\operatorname{Tr}K_0^2\le16NR^4V\) and the projector remainder give \(\langle\mathcal V_V\rangle=O(N^3)\). Its order is therefore exactly \(N^3\) in the stated asymptotic sense.

## Scope

The source establishes an obstruction for arbitrary physical singlets satisfying the displayed \(H^2,V^2,R^8\) and force scales. Neither the configuration example nor its smooth singlet realization estimates the actual Gibbs probability of such a spike. No higher spectral-moment statement is needed or claimed. The desired actual-Gibbs tensor correlation, potential-pin transport, and all thermodynamic conclusions remain open. Subject to this explicit scope, all mathematical claims in source (1)–(20) pass the independent check.
