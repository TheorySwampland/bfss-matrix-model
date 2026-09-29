# Normal cloud energy review

The complete [normal-cloud energy calculation](normal-cloud-energy.md), equations (1)–(23), passes independent review. This includes the full-direction fermion sea and its stabilizer character, the exact finite-rank coefficients, the spatially correlated normal covariances, the complete pure-cross quartic contraction, and the elementary operator-norm cutoff estimate. It is a flat normal-fiber calculation; the physical upper bound additionally uses the separate orbit-tube and geometric kinetic results.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The review below checks the Hamiltonian coefficients directly, rather than treating a formal transverse oscillator as a physical singlet trial by itself.

## Covariance and fast cancellation

With a normalized Hermitian basis, a raw complex cross entry is the sum of its two orthonormal real coordinates divided by \(\sqrt2\). A real coordinate of an oscillator with mass \(N\) and frequency \(r\) has variance \(1/(2Nr)\). Thus the proper complex covariance on a normal root is exactly

\[
\mathbb E(z_I\overline z_J)=\frac{P_{IJ}}{2Nr},
\qquad
P=1-\widehat\Delta\widehat\Delta^{\mathsf T}.
\]

There are eight complex normal directions, or sixteen real directions, per cross color pair. Their kinetic energy is \(4r\), and their center-quadratic potential energy is \(4r\), with the prescribed coefficient \(N/2\) on unordered spatial commutator pairs. The fermion one-particle matrix \(\Gamma\cdot\Delta\) has eight eigenvalues of each sign. Filling the negative eigenspace contributes \(-8r\). The cancellation is therefore exact for every cross color pair.

The fermion character argument also passes. The sixteen oriented complex cross modes, obtained from thirty-two real Majoranas per positive color root, have phase generator occupation minus eight. The cross ground state has zero relative phase charge. Filling eight complete spin copies of the color Hom representation cancels the inverse eighth determinant character of its vacuum. The semisimple block factors have no residual character. The stabilizer \(S(\prod_iU(n_i))\) is connected, so vanishing infinitesimal character gives a genuinely fixed line. The internal exterior-adjoint vacua are fixed by the internal gauge action. No common spin complex structure for the different directions \(\Delta_{ij}\) is needed.

## Internal and mixed coefficient

The complete block-diagonal Gaussian has \(d_B=\sum_i n_i^2-1\) real coordinates per spatial matrix. Its kinetic expectation is \(9wd_B/4\). The relative centers commute with each block, leaving the standard internal quartic expectation

\[
\frac{9}{Nw^2}\sum_i n_i(n_i^2-1).
\]

For a direct covariance check of the mixed term, start with independent full block GUE matrices of variance \(v=(2Nw)^{-1}\) and subtract the total scalar trace divided by \(N\). The resulting moments are

\[
\mathbb EA_i^2=v(n_i-N^{-1})1,
\qquad
\mathbb E(A_iZA_j)=-vN^{-1}Z.
\]

Consequently

\[
\mathbb E_A\|A_iZ-ZA_j\|_{\mathrm{HS}}^2
=v(n_i+n_j)\|Z\|_{\mathrm{HS}}^2.
\]

The two terms of \([A_I,Z_J]-[A_J,Z_I]\) have zero cross expectation for \(I\ne J\), because the two block-diagonal spatial matrices are independent. Summing over unordered spatial pairs counts each diagonal covariance \(P_{II}\) eight times; \(\operatorname{Tr}P=8\). Including both Hermitian orientations of each cross entry and the potential coefficient \(N/2\) gives precisely

\[
\mathbb EV_{A,Z}
=\frac{16}{Nw}\sum_{i<j}
\frac{n_in_j(n_i+n_j)}{r_{ij}}.
\]

For example, two rank-one blocks give \(32/(Nwr)\), which also follows immediately from the variance \(1/(Nw)\) of their relative-center difference. The source retains this relative-center variance correctly.

All discarded interference expectations vanish for stated reasons: odd terms by Gaussian parity, terms linear in \(A\) by centering, and the internal-commutator interference by \(\mathbb E[A_I,A_J]=0\). The Yukawa expectation beyond the fixed center term vanishes by bosonic parity. These cancellations use the uncut Gaussian; the later cutoff comparison controls their changes. An even cutoff also preserves the total odd-parity cancellations exactly.

## Pure cross contraction

For two independent proper complex root vectors with covariances proportional to \(P,Q\), the squared wedge contraction is proportional to

\[
\operatorname{Tr}P\,\operatorname{Tr}Q-\operatorname{Tr}(PQ).
\]

For the rank-eight spatial projectors here,

\[
\operatorname{Tr}(PQ)=7+(\widehat\Delta\cdot\widehat\Delta')^2.
\]

Thus the distinct-path coefficient lies between \(56\) and \(57\). A backtracking path contributes \(8^2-8=56\). The coefficient \(1/(8N)\) in source equation (15) includes the complex-coordinate normalization, the two color orientations, and the BFSS potential coefficient. As a direct normalization check, at \(N=2\) with only one cross root,

\[
[Z_I,Z_J]
=\operatorname{diag}\left(
z_I\overline z_J-z_J\overline z_I,\,
-z_I\overline z_J+z_J\overline z_I
\right),
\]

whose expectation gives \(14/(Nr^2)\). Equation (15) gives the same value from its two ordered backtracking terms.

Distinct unmatched paths have zero Gaussian expectation. Replacing every coefficient by \(57\) and restoring the diagonal of the squared row sum bounds the complete contraction by

\[
\frac{57}{8N}\sum_c
\left(\sum_{a\ne c}\varrho_{ca}\right)^2
=\frac{57}{8}N^2\sum_i f_iR_i^2.
\]

This retains three-block paths and does not require independence of spatial components within a single root vector. It proves the source's \(57/8\) bound.

## Mass, normalization, and limit

The center is not pointwise orthogonal to relative-center fluctuations in the block-diagonal normal fiber. The source correctly uses centering to remove their regulator cross term. Cross-block variables are orthogonal to all block-diagonal variables. Counting the remaining covariances gives

\[
\langle M_m\rangle
=\frac{N^2m^2}{2}Q_2
+\frac{9m^2}{4w}\left(\sum_i n_i^2-1\right)
+4m^2\sum_{i<j}\frac{n_in_j}{r_{ij}}.
\]

Together with the preceding terms, this verifies every term of the exact finite-rank expression (18). In its normalized form, the identities

\[
\frac1{N^3}\sum_i n_i(n_i^2-1)
=\sum_i f_i^3-N^{-2},
\qquad
\sum_{i<j}\frac{f_if_j(f_i+f_j)}{r_{ij}}
=\sum_i f_i^2R_i
\]

check the finite-rank subtractions and the mixed coefficient. At fixed \(K\), \(f_i\to1/K\) and \(w=2K^{-1/3}\) give the stated coefficients \(27/4\), \(8\), and \(57/8\), with all regulator terms retained.

Finally, the complete Euclidean covariance is bounded by \((2N\nu)^{-1}\). A quadratic form \(v^\dagger Y_Iv\) is represented by the normal projection of a rank-one Hermitian matrix of Hilbert–Schmidt norm one, so the same scalar variance bound applies. A \(1/4\)-net of the complex sphere has cardinality at most \(9^{2N}\), and the operator norm is at most twice the maximum absolute quadratic form on that net. Gaussian tails therefore give exactly

\[
\mathbb P\{\max_I\|Y_I\|_{\mathrm{op}}>a\}
\le18\exp(2N\log9-N\nu a^2/4).
\]

At \(a=\rho/128\) and \(\nu=w\), the source's threshold \(w\rho^2/65536-2\log9>0\) is correct. The cutoff gradient is bounded at fixed cloud parameters; Gaussian polynomial moments and Cauchy–Schwarz make all deleted flat-form terms and normalization errors a polynomial in \(N\) times an exponential tail. This gives \(o(N^2)\) along the full rank sequence at fixed cloud parameters. It does not itself estimate horizontal or Jacobian derivatives; those remain explicitly assigned to the geometric companion note.

No mathematical correction remains necessary.
