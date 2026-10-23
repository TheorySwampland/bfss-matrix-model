# SU(3) complete angular exclusion

Date: 2026-10-23. Batch: 090. The numerical first-row exclusion now holds in every ordinary Spin(9) sector, including the low-third-row sectors. For a point eigenpair of the full physical SU(3) operator with \(M/2\le E\le M\), \(M\ge1\), its ordinary label obeys

\[
\boxed{
\lambda_1<96+2^{7260}(1+M)^{3/2}.
}
\]

The proof combines the accepted complete linear-radius capture with two actual radial IMS estimates and the full Clifford spin norm. It uses neither a conormal-source radiation bound nor an exterior inverse. The earlier [energy-scale angular exclusion](energy-scale-angular-exclusion.md) had the same energy exponent under \(\lambda_3>4\); the present point-state conclusion has no lower-row restriction and supplies a numerical coefficient. It does not supply that earlier theorem's weighted resolvent estimate.

The research [entry](../ENTRY.md) was read fully. The complete capture in [linear energy capture](su3-linear-energy-capture.md) and the physical Yukawa bound are used as accepted inputs; their proofs and certificates are not rerun. The new work is the full-label centrifugal estimate and its two-collar contradiction. These deductions await independent review.

## Complete physical statement

Let \(H=H_3^{\rm phys}\) be the specified gauge-singlet operator, with the entire fermion module and both fermion parities. Let \(\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_4)\) be any ordinary Spin(9) label on either weight lattice, and retain either color-conjugation sign when it is prescribed. Put

\[
p=1+M,
\qquad
R=2^{4835}p,
\qquad
\kappa=2^{-14672}p^{-4},
\qquad M\ge1.
\tag{1}
\]

The accepted complete physical capture says

\[
H\psi=E\psi,
\quad M/2\le E\le M,
\quad\|\psi\|=1
\quad\Longrightarrow\quad
\|\mathbf1_{\{\rho\le R\}}\psi\|^2\ge\kappa,
\qquad \rho=|X|.
\tag{2}
\]

Every normalized vector in a physical eigenspace is covered by (2). In particular it applies after projection onto any nonzero ordinary isotypic component and normalization. No internal child point projection, angular truncation or continuum deletion is an input to (2).

The new conclusion is

\[
\boxed{
\lambda_1\ge96+2^{7260}p^{3/2}
\quad\Longrightarrow\quad
\sigma_{\rm p}(H|_{\lambda,\chi})\cap[M/2,M]=\varnothing.
}
\tag{3}
\]

There is no assumption on \(\lambda_2,\lambda_3,\lambda_4\). The magnetic dimension and the number of copies of the ordinary representation do not appear in its constants.

## Full Clifford spin bound

Normalize the ordinary spatial generators by

\[
J_{IJ}=L_{IJ}+S_{IJ},
\qquad
L_{IJ}=-i\sum_{a=1}^{8}
(x_I^a\partial_{x_J^a}-x_J^a\partial_{x_I^a}),
\qquad 1\le I<J\le9.
\tag{4}
\]

With this convention, the quadratic Casimir on the ordinary label is

\[
c_2(\lambda)
=\lambda_1(\lambda_1+7)
+\lambda_2(\lambda_2+5)
+\lambda_3(\lambda_3+3)
+\lambda_4(\lambda_4+1)
\ge\lambda_1^2.
\tag{5}
\]

For one color, the sixteen real fermions obey \(\{\psi_\alpha,\psi_\beta\}=\delta_{\alpha\beta}\). In an \(IJ\) rotation plane the spin generator is

\[
S_{IJ}^{(a)}
=-\frac i4\sum_{\alpha,\beta}
\psi_\alpha^a(\Gamma^{IJ})_{\alpha\beta}\psi_\beta^a,
\qquad
\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J].
\tag{6}
\]

The real skew matrix \(\Gamma^{IJ}\) has eight orthogonal two-dimensional blocks with singular value one. In each block the contribution in (6) is \(-i\psi_1\psi_2/2\), with eigenvalues \(\pm1/4\). The eight blocks commute, so \(\|S_{IJ}^{(a)}\|\le2\). Summing the eight color copies gives \(\|S_{IJ}\|\le16\), and hence

\[
\boxed{
\left(\sum_{I<J}\|S_{IJ}u\|^2\right)^{1/2}
\le96\|u\|.
}
\tag{7}
\]

This is an ambient bound on the entire \(2^{64}\)-dimensional Clifford module. Restriction to gauge singlets, either parity or either conjugation sign cannot increase it. No preferred fermion state or chosen supersymmetry charge is used.

## Compact centrifugal form

For scalar covectors \(v^a\in\mathbb C^9\), the triangle and Cauchy--Schwarz inequalities give

\[
\left|\sum_a x^a\wedge v^a\right|^2
\le\left(\sum_a|x^a|^2\right)
\left(\sum_a|v^a|^2\right).
\tag{8}
\]

Apply (8) to derivatives of each Clifford component and sum. For a compactly supported physical vector,

\[
\sum_{I<J}\|L_{IJ}u\|^2
\le\int\rho^2|\nabla u|^2\,dX.
\tag{9}
\]

Suppose \(u\) lies in the entire ordinary \(\lambda\)-isotype, and set \(n=(\lambda_1-96)_+\). The triangle inequality in the direct sum of the 36 generator spaces, followed by (5) and (7), proves

\[
n\|u\|
\le\left(\sum_{I<J}\|L_{IJ}u\|^2\right)^{1/2}.
\tag{10}
\]

Consequently, if \(\operatorname{supp}u\subset\{\rho\le3R\}\), then

\[
\|\nabla u\|^2\ge\frac{n^2}{9R^2}\|u\|^2.
\tag{11}
\]

The literal physical Hamiltonian has kinetic part \(-\Delta/2\), nonnegative quartic potential and the accepted whole-fiber bound \(V_F\ge-28\rho\). Thus, for \(E\le M\),

\[
q_{H-E}[u]
\ge\left(\frac{n^2}{18R^2}-84R-M\right)\|u\|^2.
\tag{12}
\]

Only the compactly localized vector has been placed in the unweighted kinetic form domain. No global kinetic expectation of the original eigenstate is assumed.

Under the angular hypothesis in (3),

\[
\frac{n^2}{36R^2}
\ge\frac{2^{15}}{36}R
>85R
\ge84R+M.
\tag{13}
\]

Here \(R=2^{4835}p\), and \(M\le R\). Combining (12)--(13) proves the numerical core coercivity

\[
\boxed{
q_{H-E}[u]\ge a\|u\|^2,
\qquad
a=\frac{n^2}{36R^2},
\qquad \operatorname{supp}u\subset\{\rho\le3R\}.
}
\tag{14}
\]

All inequalities hold on the full isotypic subspace, including arbitrary degenerate and magnetic superpositions. Radial multipliers preserve this subspace and the physical Gauss constraint.

## Two actual IMS collars

Assume for contradiction that \(\psi\) is a normalized physical eigenvector in the sector and band of (3). Choose radial cutoffs \(\chi_1,\chi_2\) with

\[
\begin{array}{c|c|c|c}
 &\text{equal to one}&\text{zero outside}&|d\chi_j|\\ \hline
\chi_1&\rho\le R&\rho<2R&\le2/R\\
\chi_2&\rho\le2R&\rho<3R&\le2/R
\end{array}
\tag{15}
\]

One may use Lipschitz radial cutoffs and their physical form approximation. Local elliptic regularity and the eigenvalue equation give the exact IMS identity

\[
q_{H-E}[\chi_j\psi]
=\tfrac12\int|d\chi_j|^2|\psi|^2\,dX.
\tag{16}
\]

Both cutoff vectors obey (14). Write \(m(r)=\|\mathbf1_{\{\rho\le r\}}\psi\|^2\). Equations (14)--(16), with the actual transition supports kept, give the two successive bounds

\[
m(R)\le\frac{72}{n^2}m(2R),
\qquad
m(2R)\le\frac{72}{n^2}m(3R).
\tag{17}
\]

Since \(m(3R)\le1\),

\[
\boxed{
m(R)\le\left(\frac{72}{n^2}\right)^2
<2^{14}n^{-4}
\le2^{-29026}p^{-6}
<2^{-14672}p^{-4}=\kappa.
}
\tag{18}
\]

This contradicts the complete capture (2) and proves (3). The second collar is essential to this energy exponent: its additional factor \(n^{-2}\) makes the upper bound decay as \(p^{-6}\), below the actual capture margin \(p^{-4}\). Neither step uses an exterior outgoing condition or a boundary source projected onto a child channel.

## Point-space consequence

For a physical eigenvalue \(E\ge1\), choose \(M=E\) in (3). Every ordinary type present in that entire eigenspace satisfies

\[
\lambda_1<96+2^{7260}(1+E)^{3/2}.
\tag{19}
\]

More generally, if \(\Pi_{<L}\) is the ordinary projection onto all labels with \(\lambda_1<L\), and \(P_{\mathrm{pt},[M/2,M]}\) is the full physical point-spectral projection in that band, then

\[
\boxed{
P_{\mathrm{pt},[M/2,M]}
=\Pi_{<96+2^{7260}p^{3/2}}
P_{\mathrm{pt},[M/2,M]}.
}
\tag{20}
\]

Indeed every nonzero ordinary projection of an eigenvector is another eigenvector at the same energy, and can be normalized before applying (2). The projection in (20) retains finitely many ordinary representation labels, although each retained label still has an infinite-dimensional physical multiplicity space.

The accepted [positive-energy Clifford factorization](ordinary-superspin-threshold-relation.md) gives an exact-superspin version without a lower-row hypothesis. Every ordinary constituent of \(F_{256}\otimes V_\kappa\) has \(\lambda_1\ge\kappa_1-2\). Therefore a positive point state in the same band must satisfy

\[
\boxed{
\kappa_1<98+2^{7260}p^{3/2},
}
\tag{21}
\]

for either canonical conjugation sign and with no condition on \(\kappa_3\). This uses the exact representation decomposition of the positive eigenspace; a localized vector is not assigned an exact superspin label.

## Remaining high-energy problem

Equation (3) removes the high-first-row possibility in the low-third-row sectors as well as the sectors previously covered by the angular outgoing theorem. It is a genuine exclusion statement for the full physical point spectrum. It bypasses the own-energy conormal blindness because it uses invariant local mass and centrifugal coercivity directly.

The conclusion is narrower than a limiting absorption theorem. It gives no uniform boundary inverse or arbitrary-source resolvent estimate in the excluded sectors, and does not assert that their continuous spectrum is absent. Finitely many ordinary labels in a finite energy band do not imply finitely many point eigenvalues near inherited child thresholds, finite total point multiplicity, or control of all child channels within one parent label.

Every fixed ordinary label remains below (19) at sufficiently large energy. The complete binary child and the low-third-row continuum remain in the retained matching problem for those labels. Thus this batch narrows the full angular range of the unresolved problem but does not settle unbounded positive point spectrum at SU(3), much less at every higher rank.
