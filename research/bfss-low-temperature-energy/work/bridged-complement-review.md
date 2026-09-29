# Bridged complement review

This independent audit read [bridged complement pressure](bridged-complement-pressure.md) completely, against the [entry](../ENTRY.md), [problem](../input/problem.md), exact [macroscopic block trial](multi-block-entropy.md), and actual [block normal heat theorem](block-normal-heat.md). A separate reviewer independently checked the arbitrary-precision quadratic and quartic formulas and their cutoff errors. The parent collaborator independently checked the fermionic and bosonic angular bounds, including generators in moving spectral bases.

**Result: pass.** The source constructs an exponentially large actual singlet trial space in the stated open uncovered region, including outside every fixed normalized Hilbert–Schmidt ball. Its lower pressure bound follows in the prescribed rank-then-mass order. Positive lower Dirichlet pressure is not identified with a positive limiting probability in the full Gibbs state.

## Geometric exclusion

For any proposed block decomposition of a point in \(\mathcal U_N\), pinching gives \(\|B_I\|_{\rm op}<1/8\) for \(I>1\). Hence the sum of the eight transverse intertwiner squares is at most \(1/2\). The full intertwiner gap implies

\[
(B_1^p\,\cdot-\,\cdot\,B_1^s)^2\ge r^2-\tfrac12,
\]

so eigenvalues carrying different block labels are separated by at least \(g_r=\sqrt{r^2-1/2}\). Some adjacent pair in the combined ordered spectrum has different labels. Weyl's inequality, the defining adjacent-gap condition, and \(\|Y_1\|\le r/8\) would bound that gap by \(1+r/4\le3r/4<g_r\) for \(r\ge2\), a contradiction.

This proof allows arbitrary internal amplitudes and block subspaces. It also covers spatially rotated versions of the existing tube cone: Cauchy–Schwarz bounds any rotated component of \(Y\) by \(3r/(64\sqrt2)<r/8\), while the intertwiner sum of squares is invariant. Thus the exclusion concerns the actual admissible tubes rather than one chosen clustering algorithm.

## Singlet and support

The half-integer grid contains exactly \(s=(4R-1)(K-1)\) added rank-one colors. At fixed \(K,R\), this number is fixed before the rank limit. The balanced macroscopic ranks satisfy \(n_i/N\to1/K\). Subtraction of the common weighted mean changes no spectral gap.

The exact partial spectral isometry applies with rank-one blocks included. Their internal Vandermonde is one, and the harmonic partial-Vandermonde identity continues to use every orthonormal relative-center coordinate. The reduced boson factor is invariant under the residual block group. Each cross fermion sea has four filled species in each orientation, so the two determinant characters cancel, including the relative \(U(1)\) characters. The internal singlets and fixed relative vacuum are also invariant. There is no omitted residual Gauss constraint.

All cutoffs multiply the same boson factor independently of its fermion label. Common normalization therefore preserves exactly the orthogonality and dimension \(\prod_iM_{n_i}\), including arbitrary superpositions. The exact entropy limit gives

\[
N^{-2}\log\prod_iM_{n_i}\longrightarrow s_F/K.
\]

With \(a_0=1/64\), every intersector gap exceeds \(1/2-3a_0>3/8\), whereas every adjacent eigenvalue gap is below \(1/2+3a_0<1\). Inside a macroscopic block its whole spectral diameter is at most \(2a_0\). Thus the distinguished-matrix support has the required strict margin without an assumption about typical internal eigenvalue spacings.

The transverse cutoff needs the separate large bridge precision \(\theta\). A Gaussian bridge column with precision equal to a small spectral gap would have order-one norm; finite bridge rank alone would not suffice. The source correctly treats the entire core-to-bridge rectangle at common precision \(\theta\). For each fixed bridge number, its bilinear net has logarithmic size \(O(N+s)\), so one sufficiently large absolute \(\theta\) gives the needed small norm. Internal block tails are controlled by choosing an absolute \(K_0\), and macroscopic cross tails by subsequently increasing \(R\). Relative-center and bridge-to-bridge fluctuations have exponentially small fixed-threshold tails.

The smooth conjugation-invariant transverse cutoff has a fixed Hilbert–Schmidt gradient bound and equals one with probability \(1-O(e^{-cN})\). It is even in every complete transverse matrix. Consequently its normalization and flat kinetic and polynomial potential errors are \(o(N^2)\), uniformly over all retained fermion labels. Its exact gauge invariance gives \(Q_B(t)\chi=0\); its real boson factor has zero angular charge mean. It therefore adds no angular derivative or boson–fermion angular interference. Transverse Yukawa compression remains exactly zero by parity, and the independent even longitudinal internal cutoff preserves the analogous internal cancellation.

The fixed intersector gap and strict physical support margins justify zero extension and smooth invariant approximation in the actual Dirichlet form domain. This uses the exact spectral chart, not a normal-tube kinetic approximation.

## Complete energy

For a root joining sectors \(i,j\), the eight transverse bosonic contributions and fixed sea give \(4\alpha_{ij}+4\mathbb E\delta^2/\alpha_{ij}-8\mathbb E\delta\). Summing roots, using the symmetric center packet and the traceless internal matrices, yields precisely source equation (18), including the scalar mass term. Its leading mismatch is

\[
4n_in_j\frac{(\alpha_{ij}-d_{ij})^2}{\alpha_{ij}}.
\]

It vanishes for macroscopic pairs. For pairs touching a bridge, their multiplicity is \(O(N)\), every precision and target separation is fixed, and each remaining longitudinal moment contributes at most \(O(N)\). The complete bridge quadratic and fermion remainder is therefore \(O_{K,R,\theta,m}(N)\).

The arbitrary-precision Wick formula (19) is also exact before the negligible transverse cutoff. Write \(w_{ij}=(2N\alpha_{ij})^{-1}\), \(v_i=(2N\omega_i)^{-1}\), and \(v_0=(2N)^{-1}\). For one unordered transverse spatial pair the mixed contraction is

\[
4\sum_{i<j}w_{ij}
\bigl[v_i n_j(n_i^2-1)+v_j n_i(n_j^2-1)+v_0(n_i+n_j)\bigr],
\]

and its purely cross contraction is \(2\sum_i n_i(\sum_{j\ne i}n_jw_{ij})^2\). Multiplication by the 28 unordered transverse pairs and the physical coefficient \(N/2\) gives exactly the coefficients \(14/N\) and \(7/N\) in (19). Rank-one internal terms vanish. The row square retains all triangle contributions; none are discarded by treating each interface independently.

For a macroscopic row its old inner sum is \(O(N)\), and the bridge addition is \(s/\theta=O(1)\). Its row-square increment, including the mixed product, is \(O(N)\) after the prefactor in (19). Each bridge row likewise contributes \(N^{-1}O(N^2)=O(N)\). The mixed sum touching a bridge is also \(O(N)\). This proves the claimed subplanar bound for every bridge quartic effect.

The angular split is essential. Macroscopic generators retain gaps at least \(R\), so the full Casimir estimate gives planar error \(O_K(R^{-1}+R^{-2})\). A single bridge generator instead has bosonic charge square at most \(2\kappa N\) and fermionic charge square at most \(16N\). There are at most \(2sN\) real bridge generators; the inverse metric coefficient is \(1/(2N\delta^2)\), with \(\delta>3/8\). Their entire angular energy is thus \(O_{K,R,\theta}(N)\). These individual estimates hold for every normalized generator in the relevant cross space, so diagonalizing the internal longitudinal matrices introduces no hidden fixed-basis assumption.

The internal energy limit \(27/(4K^{4/3})+(9/8)m^2K^{-2/3}\) follows from the actual frequencies \(2(n_i/N)^{1/3}\). Relative kinetic energy, bridge center masses, and transverse relative modes have the stated subplanar bounds. The only remaining planar mass cost is bounded by \(C_{K,R}m^2\). Together these estimates cover all terms of the original unshifted Hamiltonian and justify the uniform compression bound (20).

## Exterior support and ordered limit

The weighted target-center variance converges to \(R^2(K^2-1)/3\). A packet of fixed radius in orthonormal center coordinates changes the normalized center radius by only \(O(N^{-1/2})\). Traceless internal and cross directions add nonnegative squared norm. Hence a fixed sufficiently large \(R\) puts the whole trial support outside the chosen normalized ball, with a strict margin.

The parameter order is valid: fix \(K,L_0,\varepsilon\); choose finite \(R\) for exterior support, the transverse tail, and interface error; this fixes \(s\); then restrict the positive mass so its planar cost is small; finally take \(N\to\infty\). Taking the outer mass lower limit and then letting \(\varepsilon\downarrow0\) gives (6). The final supremum is over fixed finite \(K\), and \(K_\beta\) indeed yields \(s_F/(4K_\beta)>0\). No growing bridge count is passed through the inner rank limit.

Min–max is valid for the complete retained label space in the actual Dirichlet domain. The final multiplication-weighted heat comparison (22) also passes: apply scalar spectral Jensen to each zero-extended Dirichlet eigenvector and sum. This is not an operator-exponential ordering assertion, and it does not bound the normalized full Gibbs probability away from zero.

## Finite check

A direct normalized Hermitian-basis contraction checked equation (19) for ranks \((3,2,1,1)\), \((2,2,1,1)\), \((3,3,1)\), and \((2,1,1)\), with unequal macroscopic precisions and independent bridge precision 11. The calculation summed \(\sum_{a,b}v_av_b\|[T_a,T_b]\|_{\rm HS}^2\), including the complete relative-center covariance. Its largest relative discrepancy from (19) was below \(2.2\times10^{-14}\).

Separately, the parent checked normalized color bases for \(N=2,\ldots,8\) and every bridge size, verifying the cross structure-constant contraction \(\sum_{h,m}(f^{thm})^2=N\), with residual below \(1.8\times10^{-15}\). These finite checks support the explicit proofs; they do not replace the fixed-parameter estimates or the domain argument.
