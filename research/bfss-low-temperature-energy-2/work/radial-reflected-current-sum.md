# Radial reflected current sum

The sum of the actual current and its reflection by the band-limited radial Majorana has a mass-integrable bound after rank is taken first. This is a signed algebraic estimate, beyond the positive Clifford budget. It retains the entire Gibbs reflection difference as an explicit Duhamel term and a contraction-defect insertion; neither of those remaining terms is discarded.

The [entry](../ENTRY.md) was read in full. The inputs are [radius-weighted Clifford control](radius-weighted-clifford-budget.md), [sharp radius transport through the energy band](band-limited-radius-transport.md), and the [ordinary supercharge Ward identity](supercharge-mass-response.md). The Markdown style skill is applied. The new deduction has not undergone independent review.

## Operator convention

Fix one spinor index and use the original physical Hamiltonian and ordinary Gibbs state at positive squared mass:

\[
H=H_s=Q^2+sM^2,\qquad
M=\sqrt W,\qquad C=MU,\qquad
U^2=1,\qquad [Q,M]=-\frac i2U.
\tag{1}
\]

Let \(B=f_RU\) be the exterior cutoff, \(Z=\mathcal G_b(B)\) the positive time average with exact actual energy bandwidth \(b\), and put

\[
A=\frac12\{M,Z\},\qquad
J_A=i[Q,A],\qquad
D=1-Z^2\succeq0,
\]

\[
K=[M,Z],\qquad P=\frac12\{Q,Z\},\qquad
A_{\rm def}=A-ZAZ.
\tag{2}
\]

Both \(A\) and \(A_{\rm def}\) are Hermitian. The contraction \(Z\) is independent of inverse temperature. Throughout a compact positive interval \(I\), choose \(b\le\min(1,\beta_{\max}^{-1})\), so the thermal multiplication bounds for banded operators have uniform constants.

Write

\[
u=\frac{\langle H\rangle}{N^2},\qquad
v=\frac{\langle V\rangle}{N^2},\qquad
w=\frac{\langle M^2\rangle}{N^2},
\]

\[
p=\frac{\|P\|_\rho^2}{N^2},\qquad
d_M=\frac{\langle MDM\rangle}{N^2},\qquad
k_M=\frac{\|K\|_\rho}{N},\qquad
\nu_N=\frac{(N^2-1)^{1/3}}{N^2}.
\tag{3}
\]

The existing actual estimates are

\[
\boxed{
\begin{aligned}
p&\le \frac{C_I}{N^2}+C\frac{s}{b^2}(u+\nu_N),\\
d_M&\le C\left[R^2+b^{-2}
\left(u+v+\nu_N+N^{-4}R^{-2}\right)\right],\\
k_M&\le\frac{C}{Nb\sqrt\beta},\qquad sw\le u.
\end{aligned}}
\tag{4}
\]

No smallness of the unweighted expectation \(\langle D\rangle\) is assumed.

## Exact reflected identity

The failure of \(Z\) to be an involution enters through

\[
\boxed{A_{\rm def}=\frac12(ZMD+DMZ).}
\tag{5}
\]

Using \(ZQ=2P-QZ\) and \(QZ=2P-ZQ\) gives

\[
J_A+ZJ_AZ=i[Q,A_{\rm def}]+2i(PAZ-ZAP).
\tag{6}
\]

The two source products are exactly

\[
AZ=M-MD-\frac12KZ,\qquad
ZA=M-DM+\frac12ZK.
\]

Finally

\[
2i[P,M]=-i\{Q,K\}+\frac12\{U,Z\}.
\]

Substitution into (6) proves

\[
\boxed{
\begin{aligned}
J_A+ZJ_AZ={}&\frac12\{U,Z\}+i[Q,A_{\rm def}]
-i\{Q,K\}\\
&-2i(PMD-DMP)-i(PKZ+ZKP).
\end{aligned}}
\tag{7}
\]

Every term on the right is Hermitian. In particular, the radius-weighted defect appears together with the controlled radial anticommutator \(P\), not multiplied by an arbitrary unbounded supercharge.

## Thermal estimate

Since \(D^2\le D\),

\[
\|DM\|_\rho\le\sqrt{\langle MDM\rangle}.
\]

Moreover

\[
[M,D]=-KZ-ZK.
\tag{8}
\]

Right multiplication by the bounded banded operator \(Z\) is bounded in the Gibbs norm, with a constant uniform for \(\beta b\le1\). Thus (8) gives

\[
\|MD\|_\rho\le
\sqrt{\langle MDM\rangle}+C\|K\|_\rho.
\]

Apply the same band multiplication bound to \(DMZ\) in (5), and ordinary left multiplication to \(ZMD\). This proves

\[
\boxed{\frac{\|A_{\rm def}\|_\rho}{N}
\le C(\sqrt{d_M}+k_M).}
\tag{9}
\]

The actual weak Ward identity and Duhamel Cauchy–Schwarz now imply

\[
\frac{|\langle i[Q,A_{\rm def}]\rangle|}{N^2}
\le C\beta s\sqrt w\,(\sqrt{d_M}+k_M).
\tag{10}
\]

The other terms in (7) obey

\[
\frac{|\langle\{Q,K\}\rangle|}{N^2}
\le2\sqrt u\,k_M,
\]

\[
\frac{|\langle PMD-DMP\rangle|}{N^2}
\le C\sqrt p\,(\sqrt{d_M}+k_M),
\]

\[
\frac{|\langle PKZ+ZKP\rangle|}{N^2}
\le C\sqrt p\,k_M.
\tag{11}
\]

For the middle line, \(DMP=(PMD)^\dagger\), so its expectation is controlled by twice the modulus of \(\langle PMD\rangle\). Cauchy–Schwarz uses \(\|P\|_\rho\|MD\|_\rho\), with the latter already justified above. The last line uses the band bound for \(KZ\); it does not assume that right multiplication by an arbitrary contraction preserves the Gibbs norm.

Because \(\|\{U,Z\}/2\|\le1\), equations (7)–(11) give the finite-rank estimate

\[
\boxed{
\begin{aligned}
\frac{|\langle J_A+ZJ_AZ\rangle|}{N^2}
\le{}&\frac1{N^2}
+C(\beta s\sqrt w+\sqrt p)\sqrt{d_M}\\
&+C(\beta s\sqrt w+\sqrt u+\sqrt p)k_M.
\end{aligned}}
\tag{12}
\]

The explicit \(N^{-2}\) contact is not asserted to have a mass-integrable quotient at fixed rank. It disappears in the required first rank limit.

## Integrable rank-first consequence

Use the actual bounds

\[
u\le C_I\ell(s),\qquad
v\le C_Is^{-1/2}\ell(s)^{1/2},\qquad
\ell(s)=\log(e/s),\qquad 0<s\le1.
\tag{13}
\]

At each fixed positive \(s\), all terms containing \(k_M\), the explicit contact, and the \(N^{-2}\) part of \(p\) vanish as rank tends to infinity. The remaining bound in (12), divided by \(s\), is at most

\[
C_I\frac{\sqrt{\ell(s)}}{b\sqrt s}
\left[R+b^{-1}\sqrt{\ell(s)+s^{-1/2}\ell(s)^{1/2}}\right].
\tag{14}
\]

Here \(b\le1\) allows the \(\sqrt w\) term to be absorbed into the displayed factor. Choose

\[
R^2=s^{-\delta},\qquad b^2=b_I^2s^\kappa,
\qquad b_I\le\min(1,\beta_{\max}^{-1}),
\]

\[
\boxed{
0<\kappa<\frac\delta2,\qquad
\delta+\kappa<1,\qquad
\kappa<\frac14.}
\tag{15}
\]

These inequalities retain the exterior-Clifford window while ensuring integrability of all three terms below:

\[
\boxed{
\begin{aligned}
&\limsup_{N\to\infty}\sup_{\beta\in I}
\frac{|\langle J_A+ZJ_AZ\rangle|}{sN^2}\\
&\quad\le C_{I,\chi,g}\left[
s^{-(1+\delta+\kappa)/2}\ell(s)^{1/2}
+s^{-1/2-\kappa}\ell(s)
+s^{-3/4-\kappa}\ell(s)^{3/4}
\right].
\end{aligned}}
\tag{16}
\]

For example, \(\delta=1/2\) and \(\kappa=1/8\) give the simpler integrable upper bound \(C_I s^{-7/8}\ell(s)\). Thus the reflected current sum, normalized by \(N^2\), tends to zero in the rank-first mass limit. The same envelope bounds its difference at two temperatures by the sum of the endpoint bounds. Averaging over all sixteen spinor indices preserves the conclusion.

This is an envelope for the first rank limit. Equation (16) alone does not exchange the rank limit with a mass integral whose lower endpoint is already zero at finite rank.

## Exact remaining Gibbs difference

Let \(\mathcal L=\operatorname{ad}_H\), and use the bilinear Duhamel pairing in the ordinary KMS identity

\[
\langle[F,G]\rangle=-\beta\mathscr D_\beta(\mathcal LF,G).
\]

Applying it to \(F=Z\), \(G=J_AZ\) gives

\[
\langle ZJ_AZ\rangle-\langle J_AZ^2\rangle
=-\beta\mathscr D_\beta(\mathcal LZ,J_AZ).
\]

Consequently the complete identity is

\[
\boxed{
2\langle J_A\rangle
=\langle J_A+ZJ_AZ\rangle
+\langle J_AD\rangle
+\beta\mathscr D_\beta(\mathcal LZ,J_AZ).}
\tag{17}
\]

The last two terms have a real sum, even though they need not separately be real in this ordering. Define that real residual by

\[
\mathcal R_N(\beta,s)
=\frac1{N^2}\operatorname{Re}\left[
\langle J_AD\rangle
+\beta\mathscr D_\beta(\mathcal LZ,J_AZ)\right].
\tag{18}
\]

Then the difference of \(2\langle J_A\rangle/N^2\) between two temperatures equals the difference of \(\mathcal R_N\) plus the already controlled reflected sum. The full source current transfers to \(J_A\) with the integrable error recorded in [global radial source transport](global-radial-source-transport.md#complete-current-error).

Equation (18) retains an energy-inserted angular correlation. The operator bound \(\|\mathcal LZ\|\le Cb\) does not control it by an integrable mass envelope: a direct bound on \(J_AZ\) retains the growing radius and energy. Nor does (4) bound the unbounded insertion \(\langle J_AD\rangle\) merely by a small mean defect. The new estimate closes the algebraic reflected sum, while the signed two-temperature difference of (18) remains the required additional input.

## Domain

The algebra is first read on the physical form core and then through finite-energy compressions. At positive mass, \(M H^{-1/2}\) and \(QH^{-1/2}\) are bounded. An exact-band bounded \(Z\) preserves the corresponding energy form domain, so \(AH^{-1/2}\) is bounded at each fixed \(N,s,b\). Hence \(J_A\) is an \(H\)-bounded quadratic form, and the ordinary Gibbs trace has the moments needed for its insertions by \(Z\) and \(D\).

The norms in (9)–(11) directly justify the limiting products used in (7). For (10), the physical commutator \([H,Q]=isC\) and the finite thermal norms of \(C\) and \(A_{\rm def}\) give the weak Ward functional by energy truncation. The KMS identity in (17) follows from the same finite-energy spectral pairing; the bounded exact-band \(\mathcal LZ\) and the energy-form bound on \(J_AZ\) make the pairing finite. No cyclic trace manipulation involving a massless Gibbs operator is used.
