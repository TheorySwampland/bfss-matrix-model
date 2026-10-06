# Complete-block cross fermion review

## Verdict

All twenty numbered equations in [the complete-block cross fermion estimate](live-block-cross-fermion18.md) pass independent review. No correction is required. The review includes the final scope paragraph concerning the additional cross–cross Yukawa term for three or more blocks.

The complete [entry](../ENTRY.md), [physical problem](../input/problem.md), and [ordered-gap source](../work/ordered-gap-inertia-inverse.md) were read. The physical normalization was also checked directly against the Hamiltonian in the problem. A second independent checker verified the vacuum normalization, real and complex mode count, oscillator coefficient, heat product, and form-order extension. The source note was not edited during this review.

## Equation audit

| Equation | Result and verification |
| --- | --- |
| (1) | The weighted vacuum remainder and the two trace caps give exactly \(L^2r^{-1}\min\{8d_F,4N^2\}\). |
| (2)–(4) | The row cap, complete cross-space dimension, adjoint self-adjointness, and longitudinal gap are consistent. Both oriented rectangles belong to the complexification of the real Hermitian cross space. |
| (5)–(6) | Ordered block spectra make \(S\) a scalar sign on each invariant rectangle. Therefore \([S,D_\mu]=0\), \(\{J,V\}=0\), and \(\{J,M\}=2I\otimes e\). The eigenvector argument gives \(\lvert M\rvert\ge rI\) globally, without a transverse smallness assumption. |
| (7)–(9) | Left and right row caps give \(\sum_\mu D_\mu^2\le4L^2I\). Eight-term Cauchy–Schwarz yields \(\lVert V\rVert\le4\sqrt2L\). The spin trace gives \(\operatorname{Tr}V^2\le64d_FL^2\); the full matrix-space adjoint identity gives the independent bound \(32N^2L^2\). |
| (10)–(12) | The global trace remainder, Hilbert–Schmidt square identity, and zero first variation are exact. No commutativity of the color operators is used. |
| (13)–(14) | The physical vacuum is \(-\operatorname{Tr}\lvert M\rvert/4\), the axial zero point is \(4\operatorname{Tr}_F e\), and the weighted mismatch coefficient is exactly \(2\sum_\mu\operatorname{Tr}_F(D_\mu e^{-1}D_\mu)\). |
| (15) | The equal-block example obeys the row cap and global tracelessness. Clifford squaring gives the stated exact expression and leading coefficient \(8d_F\). |
| (16)–(17) | The complete Clifford module has \(16d_F\) real Majoranas, \(8d_F\) complex modes, and dimension \(2^{8d_F}\). Its positive excitation frequencies are the positive eigenvalues of \(M\), hence at least \(r\). The all-state occupation and trace inequalities follow. |
| (18)–(20) | The physical kinetic and potential coefficients give oscillator frequencies \(e_\ell\), exactly eight oscillators per real color, and total zero point \(E_0\). The exact frozen product and its \(\coth(\beta r/2)^{8d_F}\) upper bound are correct for \(\beta>0\). |

## Trace remainder

The noncommutative ordering in the trace remainder is valid. For \(T>0\), Hermitian \(X\), and a Hermitian unitary extension \(U\) of its sign,

\[
\begin{aligned}
\|T^{-1/2}X-T^{1/2}U\|_{\rm HS}^2
&=\operatorname{Tr}(XT^{-1}X)+\operatorname{Tr}(UTU)
-\operatorname{Tr}(XU)-\operatorname{Tr}(UX)\\
&=\operatorname{Tr}(XT^{-1}X)+\operatorname{Tr}T-2\operatorname{Tr}|X|.
\end{aligned}
\]

For \(T=|A|\), \(X=A+W\), the two linear traces both equal \(\operatorname{Tr}(\operatorname{sign}(A)W)\). Trace-norm duality gives the nonnegative remainder. The scalar choice \(A=1\), \(W=-2\) attains the upper bound, confirming the universal coefficient \(1/2\).

In the cross application, \(|M_0|=I_{16}\otimes e\), and \(\operatorname{tr}_{\rm spin}(\Gamma^\mu\Gamma^\nu)=16\delta_{\mu\nu}\). Multiplication by the physical vacuum factor \(1/4\) consequently gives the coefficient \(2\) in (14). The inverse is used only on the gapped cross space.

## Physical normalization

In a real trace-orthonormal Hermitian color basis, each \(D_I\) is purely imaginary and skew under transpose. The real symmetric gamma matrices preserve this property of \(M\), so its eigenvalues occur as \(\pm\lambda_j\). With \(\{\psi_i,\psi_j\}=\delta_{ij}\), the physical Yukawa quadratic has coefficient \(-1/2\) in front of \(\psi^{\mathsf T}M\psi\). Each Majorana pair therefore contributes \(\lambda_j(a_j^\dagger a_j-1/2)\) after choosing its polarization. This proves the vacuum coefficient and full complex-mode count without deleting states.

The physical quartic coefficient is \(-N/4\) times the sum over ordered spatial pairs. The two terms involving directions \(1\) and \(\mu\) give \(N\|[B_1,Y_\mu]\|_{\rm HS}^2/2\). Together with kinetic coefficient \(1/(2N)\), this gives frequency \(e_\ell\), with no remaining factor of \(N\). Although \(D_1Y_\mu\) is anti-Hermitian, its Hilbert–Schmidt norm is positive, and \(D_1^2\) is the real positive stiffness operator. Its positive square root preserves the real color space.

Since \(d_F=2\sum_{a<b}n_an_b\), every unordered cross matrix-entry pair supplies sixteen real bosonic coordinates and sixteen complex fermionic modes. Their equal counts explain the exponent in (20); equality of their individual frequencies is neither assumed nor required for the bound.

## Form and scope

The axial oscillator plus a fixed finite fermion matrix has a closed semibounded form and compact resolvent. Extension by zero embeds any open Dirichlet cap form domain into the full oscillator form domain, so min–max gives the stated heat-trace upper bound. A nonnegative addition preserves this ordering whenever it has the stated form realization on a subdomain; no commutation with the fermion matrix is needed. A finite spectator coefficient space multiplies the trace by its dimension.

The estimate is correctly limited to the frozen background \(B\). For three or more blocks, the elementary relation \([E_{ab},E_{bc}]=E_{ac}\) exhibits a cross component in the bracket of two cross colors. Thus a cross–cross fermion term linear in the cross coordinate may occur at \(B+Y\), and the present bound does not control it. The note also correctly leaves moving-polarization derivatives, slice density, slow derivatives, child comparison, and live heat factorization unresolved.
