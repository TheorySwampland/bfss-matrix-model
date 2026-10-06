# Corner Gram pin transport review

## Verdict

PASS. The complete [corner Gram pin transport source](corner-gram-pin-transport.md), including all 27 numbered equations and its unnumbered estimates, was read and independently checked. The Haar constant \(32\), retained factor \(1-n/N\), Gram polarization, actual transported pin, separated physical reference, full-resolution divergence bound, same-rank pressure sandwich, and complete charged reference replacement are correct. No mathematical correction is required.

The source keeps the true marginal of the physically constrained full-rank reference distinct from the canonical lower-rank pinned Gibbs factor. Its results are fixed-mass bounds and do not close the original rank comparison or establish a mass-removal or low-temperature limit.

## Input and normalization

Equations (1)–(3) correctly use the completed [Gaussian construction](gaussian-gram-conditioning.md) and [pinned Gibbs comparison](gaussian-pinned-gibbs.md). The actual instrument, full-singlet support, complete bin law, and all original fermion modes are retained. The bin centers remain the raw Frobenius-coordinate lattice centers; no positive-cone projection is silently inserted.

The normalization factor is
\[
c=\frac{\alpha}{x^2}
=\frac{1-n^{-2}}{1-N^{-2}},
\qquad \frac34\le c\le1.
\]
Both inequalities follow from \(N>n\ge2\). The positive Gram inequality \((\operatorname{tr}Q)^2\le9\|Q\|_{\mathrm F}^2\) supplies exactly the final moment bound in (1).

The completed Gaussian identities apply at every \(0<\epsilon\le1\). They supply finite moments and entropies on each positive-weight branch, with the required finite averages. The source does not infer uniform bounds on individual rare branches from these ensemble estimates. Preservation of multiplication expectations includes the positive quartic functions subsequently used for the pin split; Tonelli justifies their complete averages.

## Haar calculation

Equations (4)–(8) pass. The projection is a Hermitian projection onto a complex subspace, so the unitary Schur–Weyl formula is the appropriate one. Scalar unitary phases act trivially by conjugation, giving the same law under \(SU(N)\). Averaging the orthogonal projector onto the embedded \(su(n)\) space in the irreducible real adjoint representation gives the mean \(\alpha\operatorname{Tr}X^2\).

For an independent check of the fourth moment, let the three extra permutations be \(\sigma_1=(12)(34)\), \(\sigma_2=(12)\), and \(\sigma_3=1\). Define
\[
T^{\nu}_{\lambda,i}
=\sum_{\pi\in S_4}\chi_\lambda(\pi)
\mathbf1_{\{\operatorname{type}(\pi\sigma_i)=\nu\}},
\qquad \nu\in\{(2,2),(4)\}.
\]
Direct enumeration of the 24 permutations gives the following integer triples, in the order \(i=1,2,3\):

| \(\lambda\) | \((T^{22}_{\lambda,1},T^{22}_{\lambda,2},T^{22}_{\lambda,3})\) | \((T^4_{\lambda,1},T^4_{\lambda,2},T^4_{\lambda,3})\) |
| --- | --- | --- |
| \((4)\) | \((3,3,3)\) | \((6,6,6)\) |
| \((3,1)\) | \((1,-1,-3)\) | \((2,-2,-6)\) |
| \((2,2)\) | \((6,0,6)\) | \((0,0,0)\) |
| \((2,1,1)\) | \((1,1,-3)\) | \((-2,-2,6)\) |
| \((1,1,1,1)\) | \((3,-3,3)\) | \((-6,6,-6)\) |

Applying the weights \(1,-2/n,1/n^2\) reproduces both columns of the source's contraction table. The coefficient of \((\operatorname{Tr}X^2)^2\) in the variance is
\[
\sum_{\lambda\vdash4}
\frac{f^\lambda h_\lambda(n)}{24h_\lambda(N)}K_{\lambda,22}
-\alpha^2,
\]
and the coefficient of \(\operatorname{Tr}X^4\) has the same sum with \(K_{\lambda,4}\), without the mean subtraction. Exact rational simplification gives precisely \(A_{N,n}\) and \(B_{N,n}\) in (6). The hook polynomials and all factors of \(24\) are correct. For \(n=2,3\), nonexistent numerator representations contribute zero; all denominators remain nonzero when \(N\ge4\).

The uniform coefficient estimates also pass. The polynomial \(P_B\) is nonnegative, so replacing \(\operatorname{Tr}X^4\) by \((\operatorname{Tr}X^2)^2\) has the required direction even when \(A\) is negative. The displayed bound \(P_A/(N^5n)\le4553/2048<3\) follows by dropping only negative terms. Substituting the stated denominator bounds gives
\[
\frac A{\alpha^2}\le\frac{512(1-x)}{21n^2},
\qquad
\frac B{\alpha^2}\le\frac{1024(1-x)}{63n}.
\]
Using \(n\ge2\) then yields \(1792(1-x)/(63n)<32(1-x)/n\). Thus the factor \(1-x\) is retained throughout, including near a full corner.

The exceptional pair \((N,n)=(3,2)\) is handled correctly by the bounded-variable variance estimate in (8). As an additional independent check, the valid four-partition contraction gives
\[
\mathbb E f_P(X)^2
=\frac7{48}(\operatorname{Tr}X^2)^2
+\frac1{12}\operatorname{Tr}X^4.
\]
For traceless three-dimensional matrices, \(\operatorname{Tr}X^4=(\operatorname{Tr}X^2)^2/2\), giving exact variance \(3(\operatorname{Tr}X^2)^2/64\). This is consistent with the looser estimate used in the source and requires no substitution into a singular fourth-moment denominator.

## Gram transport

Equations (9)–(12) have the correct dilation and both rank normalizations:
\(Y=x^{-1/2}X_A\), \(Q^{(n)}=x^{-2}Q_A\), and \(c=\alpha/x^2\).

The polarization argument introduces no extra flavor factor. For orthogonal \(X,Y\), inversely rescale them to \(X',Y'\) with both squared norms equal to \(\sqrt{ab}\), where \(a=\|X\|_{\mathrm{HS}}^2\), \(b=\|Y\|_{\mathrm{HS}}^2\). This preserves their bilinear compression. If \(g_P\) is the centered quadratic form and \(K=32\alpha^2(1-x)/n\), then
\[
\begin{aligned}
\mathbb E\left|\frac{g_P(X'+Y')-g_P(X'-Y')}{4}\right|^2
&\le\frac K8\left(\|X'+Y'\|^4+\|X'-Y'\|^4\right)\\
&=Kab.
\end{aligned}
\]
Diagonalizing the flavor Gram matrix at each fixed configuration supplies this orthogonality. The diagonal entries use the scalar estimate, and the ordered off-diagonal entries use the displayed polarization bound. Their sum is \(K(\sum_I\|X_I\|^2)^2\). Frobenius invariance then removes the temporary rotation. Zero eigenvalues cause no problem, and no regularity of a chosen diagonalizing basis is needed.

For the actual branch average, gauge invariance of each position law permits Haar averaging at fixed bin. Both \(Q\) and \(C_j\) are fixed by that action, while \(\mathbb E Q_A=\alpha Q\). Thus the cross term in (11) is zero exactly. Combining the remaining variance and bin-distance terms gives the stated coefficient \(225/2\), without a Cauchy–Schwarz enlargement. Finally, \(n^2/d_n\le4/3\) gives (12). Its allowance is uniformly \(O(1/n)\) at both resolutions used in the source.

## Separated physical reference

The pointwise square-completion identity in (13) is exact. Its additional potential is nonnegative and independent of the center. Equation (10) gives
\[
\overline{\mathcal V}_{\rm sep}
\le\frac{32\kappa\alpha N^2(1-x)}{n(1-\alpha)}
\langle(\operatorname{tr}Q)^2\rangle_\rho
=32\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\]
This verifies (14), including its uniform \(O(n)\) bound and the coefficient \(288\kappa C_Q\). The factor \(1-\alpha\) in the denominator is canceled correctly when \(n\) approaches \(N\).

The operator construction in (15) uses the correct physical Hilbert space. After shifting the original form by a lower-bound constant, the original form and the added multiplication form are closed and nonnegative. Their sum on the intersection domain is closed. Compactly supported smooth physical vectors make that intersection dense in the original singlet Hilbert space. Form ordering therefore gives the stated self-adjoint realization, compact resolvent, and min–max heat-trace comparison. The normalized Gibbs state is faithful on that whole physical space. An ambient multiplication operator need not preserve the singlet space for this restricted form construction to be valid.

The countable identities (16)–(17) are identities between finite quantities. If \(E_j^{\rm sep}\) denotes the branch separated form energy, the common lower bound and the finite averages of both added positive potentials give
\(\sum_jp_j|E_j^{\rm sep}|<\infty\).
Gibbs variation yields the explicit useful bound
\[
\sum_jp_j|\log Z_j^{\rm sep}|
\le(\log Z_N^s)_+
+\beta\sum_jp_j(E_j^{\rm sep})_+<\infty.
\]
Both heat-trace sums are finite and strictly positive. Together with the finite label and branch entropies, this proves the required integrability of the new label logarithms and every branch divergence.

The recorded identity in (16) consequently follows by subtracting the two finite Gibbs identities. Its sign is correct because \(\mathcal Z_{\rm sep}\le\mathcal Z_{\rm pin}\). If the original label law is retained instead, the exact difference is
\[
\beta\overline{\mathcal V}_{\rm sep}
+\sum_jp_j\log\frac{Z_j^{\rm sep}}{Z_j^{\rm pin}},
\]
whose second term is finite and nonpositive. This proves (17) without identifying the two reference label laws. The resulting reference is a Gibbs state of the restricted full physical form, rather than a product of independently projected corner and boundary Gibbs factors.

## Full-rank resolution

Equations (18)–(21) pass. At \(\epsilon=1/N\), the exact instrument energy is at most \(5C_R/2\), the original pin energy is at most \(225\kappa/2\), and the lattice constant has the displayed rank-independent value. The logarithmic label entropy cancels in the completed recorded pinned estimate, so it does not enter \(C_{\rm pin}\).

For the separated reference, the sharp normalization in (19) uses
\[
\frac{n-n^{-1}}{d_n}=\frac1n.
\]
Thus the stated \(O(1/n)\) estimate is uniform over every \(N>n\), including arbitrarily small \(n/N\). Data processing applies to the same channel on the actual branch and its true physical reference. It leaves the selected label law untouched. The variant with the original law follows from (17), not from an equality of label distributions.

The pressure sandwich in (20) has the correct lower direction. In the exact recorded identity the subtracted quantities \(\Delta_N\) and \(H_J-\chi_N\) are nonnegative. Therefore nonnegativity of \(\mathfrak D_{\rm sep}\) gives
\[
\log\frac{\mathcal Z_{\rm sep}}{Z_N^s}
\ge-\beta\left(e_{1/N}+\overline U
+\overline{\mathcal V}_{\rm sep}\right).
\]
Substitution of the three upper bounds gives (20); the upper direction follows from the heat-trace sum comparison. Division by \(d=N^2-1\) gives \(O(n/N^2)\), since \(n\ge2\). Both partition functions in this statement have full rank \(N\).

Finally,
\[
\frac{\kappa N^2}{\alpha}x^4
=\frac{\kappa}{c}n^2,
\qquad \kappa\le\frac\kappa c\le\frac43\kappa,
\]
verifies the exact transported coefficient in (21). This normalization statement does not factor the constrained reference.

## Complete charged replacement

Equations (22)–(27) pass with the actual probabilities, carrier pairs, charge coherence, and bin-owned conditional boundary states retained. Natural corner dilation commutes with the embedded \(SU(n)\) action, so the joint branch still has the embedded singlet support used in (22). Its corner marginal can carry charge.

The nonnegative corner pin is gauge invariant, so its positive form addition is well defined in each multiplicity sector. Compact gauge projection of a smooth invariantly supported core supplies a dense domain in each nonempty sector. Min–max gives a finite, nonzero heat trace, and the new Gibbs factor is faithful on that same sector. No commutation between the corner Hamiltonian and its pin is required.

In the joint reference, each actual diagonal charge block is supported on the support of its own conditional boundary state. Positivity of the complete density matrix extends this support statement to all off-diagonal charge blocks. Replacing the corner Gibbs factor by another faithful factor therefore preserves the support condition for \(D(\mu_j\Vert\mathcal T^A_j)\). Its modular expectation is block diagonal, while the entropy subtracted from it is the entropy of the full coherent \(\mu_j\).

The sector and joint Gibbs logarithm changes are both
\[
\beta\langle U^A_j\rangle_j
+\sum_\lambda s_{\lambda|j}
\log\frac{Z^A_{\lambda,j}}{Z_\lambda}.
\]
For the joint reference the boundary and probability logarithms cancel within each fixed bin because the reference change preserves those objects. The two coefficients in \(R_\theta\) sum to one. The charged heat change is the same partition-logarithm sum minus \(\log(Z^A_{s,j}/Z_n^s)\). Their subtraction gives exactly (26), including the sign of the singlet correction. A scalar pin provides a simple sign check: both normalized Gibbs factors then remain unchanged, and its energy shift cancels its singlet heat shift.

The countable finiteness argument also passes. With joint weights \(w_{j\lambda}=p_js_{\lambda|j}\), the common ambient lower bound and finite average corner pin energy imply
\(\sum_{j,\lambda}w_{j\lambda}|E^A_{j\lambda}|<\infty\).
Sector Gibbs variation and ambient heat domination give
\[
-\beta E^A_{j\lambda}
\le\log Z^A_{\lambda,j}
\le\log Z_n^{\rm amb}.
\]
Hence the new charged partition logarithms are absolutely summable against \(w\). The original conditional boundary, corner, charge, and global entropy terms are already integrable. These bounds make both new reference cross entropies finite before their entropies are subtracted or their changes averaged.

The Gaussian trial assertion for the new singlet logarithm can be checked explicitly. Put \(R_n^2=\sum_I\operatorname{Tr}Y_I^2\) and use the normalized wave function proportional to \(\exp(-nR_n^2/2)\) tensored with the full fermion vacuum. The exterior-algebra vacuum is gauge invariant; choosing it as one trial vector removes no fermion mode from either heat trace. Its scalar coordinates have variance \(1/(2n)\), and Wick contraction gives
\[
\left\langle\|Q^{(n)}\|_{\mathrm F}^2\right\rangle_{\rm trial}
=\frac{9d_n(d_n+10)}{4n^4}=O(1).
\]
Its canonical energy is
\[
\langle H_{n,m}\rangle_{\rm trial}
=d_n\left(\frac94+9+\frac{9m^2}{4}\right)=O_m(n^2).
\]
The Yukawa expectation vanishes by scalar centering. Since \(c\le1\), the pinned trial energy is at most \(C_{m,\kappa_A}n^2(1+\|C_j\|^2)\). Gibbs variation gives the source's lower heat-trace bound uniformly for \(\beta\in I\).

The raw-center second moment is uniformly controlled at both stated resolutions. For example, (2) gives the sufficient bound
\[
\sum_jp_j\|C_j\|^2
\le2\langle\|Q\|^2\rangle_\rho+225\epsilon^2.
\]
Together with \(Z^A_{s,j}\le Z_n^s\), this proves absolute summability of the new singlet logarithms. Carrier integrability is unchanged. Therefore the complete old and new charged expressions are integrable, and the cancellation in (25)–(26) involves no undefined difference of divergent sums.

Applying (12) to the exact equality (26), then discarding its nonpositive singlet correction, proves (27) with the stated coefficient and direction. This controls the change of the whole charged expression. It does not require a separate estimate of charged heat excesses or a thermal interpretation of the actual corner.

## Scope and verification

The source's final scope is accurate. The extra coupling created by the Gram pin has vanishing normalized cost, and the complete canonical charged reference can be changed at that cost. The original commutator and Yukawa interactions and the full physical constraint remain. The true reference marginal in (19) has not been identified with the canonical reference in (23), and their leading mean-force difference remains unbounded here.

The finer instrument's \(H_J=O(\log N)\) is not silently inserted into the earlier stronger absolute rank-transfer estimate. The source explicitly assigns its one-sided rank-transfer issue to the companion argument; that argument is not needed to prove the transport theorem audited here.

The exact coefficient audit used independent permutation enumeration and symbolic rational simplification; both coefficient differences vanished identically. Exact rational checks additionally matched 3,080 rank pairs through \(N=80\) and verified the uniform inequalities for 12,560 pairs through \(N=160\). These completed checks were compared against the assembled source's full table and formulas. The exceptional rank pair and every all-rank bound have the analytic proofs described above, so finite enumeration is not the justification for uniformity.

The complete source and this review were read back. The final structural check covers equation numbering, math delimiters, braces, environments, local links, control characters, and trailing whitespace. No source formula, frozen proof, canonical document, or commit was changed by this review.
