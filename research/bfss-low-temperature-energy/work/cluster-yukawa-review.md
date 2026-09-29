# Cluster Yukawa review

This is an independent audit of the fast fiber, connecting Yukawa estimate, localized Hamiltonian comparison, full trace estimate, quartic obstruction, and capped commutator bound in [cluster trace upper route](cluster-trace-upper.md), equations (6)–(24). The [entry](../ENTRY.md), [complete problem](../input/problem.md), and relevant [Casimir proof](gram-entropy.md#color-casimir-bound) were read. The IMS construction has a separate [geometry review](cluster-ims-review.md).

**Verdict.** The audited claims pass with their stated scope. They are estimates for arbitrary states, not assumptions that the fast sector occupies its vacuum. They do not prove a product bound for independent BFSS block traces or a regulator-uniform thermal bound.

## Fiber normalization

Assume ordered spectral blocks of \(D=X_1\), with every cross gap \(\delta_{ab}\ge r>0\). There are sixteen real transverse bosonic oscillators and sixteen complex cross-fermion modes per unordered cross color pair. Their respective minima are \(8\Omega_{ab}\) and \(-8\delta_{ab}\), where \(\Omega_{ab}=\sqrt{\delta_{ab}^2+m^2}\). Thus

\[
H_{\rm fast}=N_b+F_{\rm exc}+8\sum_{a<b\ {\rm cross}}(\Omega_{ab}-\delta_{ab}),
\qquad F_{\rm exc}\ge r\mathcal N_f.
\]

The scalar residual is nonnegative. Internal Yukawa terms are excluded from this definition. The oscillator trace and fermionic trace multiply to the sixteenth power of the cosh/sinh ratio in (7), with no missing factor of two. Using \(p_c\le N^2/2\) and \(\log\coth(x/2)\le2e^{-x}/(1-e^{-x})\) proves (8).

## Cross-coordinate completion

For a real normalized oscillator coordinate \(q_j=(a_j+a_j^\dagger)/\sqrt{2N\Omega_j}\), the identity

\[
\varepsilon\Omega_j a_j^\dagger a_j+q_jB_j+
\frac{B_j^2}{2\varepsilon N\Omega_j^2}
=\left(\sqrt{\varepsilon\Omega_j}a_j+
\frac{B_j}{\sqrt{2\varepsilon N\Omega_j^2}}\right)^\dagger
\left(\sqrt{\varepsilon\Omega_j}a_j+
\frac{B_j}{\sqrt{2\varepsilon N\Omega_j^2}}\right)
\]

is exact. Each \(B_j\) commutes with the bosonic operators; commutation between distinct \(B_j\)'s is unnecessary. The per-spatial-index Casimir estimate is \(\sum_a B_{Ia}^2\le(80/3)N(N^2-1)\). Restricting the color sum and summing eight transverse indices therefore gives the constant \(320/3\) in (11). Orthogonal oscillator diagonalization preserves the sum of squares. The proof is fiberwise in \(D\) and differentiates no longitudinal coordinate.

## Cross-fermion pairing

On each ordered pair of blocks, multiplication by \(i\) on the rectangular complex matrix space defines \(J_{\rm or}\). A block-diagonal color generator preserves that pair and commutes with \(J_{\rm or}\). This includes relative scalar centers and does not require a transverse block matrix to commute with \(D\).

The balanced vacuum complex structure is \(Q=\pm\Gamma^1\otimes J_{\rm or}\). The real antisymmetric coefficient \(\mathsf A\) of the transverse block-diagonal Yukawa on cross fermions anticommutes with \(Q\), because \(\Gamma^I\) anticommutes with \(\Gamma^1\) for \(I\ge2\). The term is consequently pure pairing, with no scalar or number-conserving part. This conclusion requires the sign of the longitudinal gap to be constant within a block pair; an interlaced spectral decomposition would not satisfy the argument.

Takagi reduction preserves \(\mathcal N_f\). For one pair with coefficient \(\lambda\), the even-parity two-mode matrix has lowest eigenvalue \(s-\sqrt{s^2+\lambda^2}\ge-\lambda^2/(2s)\); the odd-parity eigenvalues are \(s\). With the stipulated Majorana CAR, its real antisymmetric coefficient has squared Hilbert–Schmidt norm \(4\lambda^2\). Thus

\[
\|F_{A,c}\Omega\|^2=\frac14\|\mathsf A\|_{\rm HS}^2
\le8N\sum_{I=2}^9\operatorname{Tr}A_I^2.
\]

Here gamma orthogonality and \(\|C_A\|_{\rm HS}^2=2N\operatorname{Tr}A^2\) give the full coefficient norm \(32N\sum_I\operatorname{Tr}A_I^2\); restriction to cross colors decreases it. Taking \(s=\varepsilon r\) gives the factor \(4N/(\varepsilon r)\) in (14). The argument applies to any number of ordered blocks.

## Combined comparison and trace

Equation (11) spends \(\varepsilon N_b\), and (14) spends \(\varepsilon F_{\rm exc}\). Their combination therefore loses only one fraction \(\varepsilon\) of \(H_{\rm fast}\). The regulated scalar residual only improves this comparison. The condition \(r\ge16/(\varepsilon m^2)\) leaves half of the transverse block-diagonal mass potential after absorbing the remaining pairing error.

The Hamiltonian decomposition in (17) accounts for all terms. Orthogonality splits the \(D\)-commutator potential into internal and cross parts; block-diagonal bosons preserve the internal and cross fermion color spaces; all remaining transverse cross-coordinate Yukawa terms are in \(F_Z\). The coefficient \(N/2\) of the sum over unordered matrix pairs agrees with the original Hamiltonian. The partial-Vandermonde coordinate identity supplies the radial kinetic form and the nonnegative orbit form used here.

At fixed \(D,A\), the connecting operator has compact resolvent on the transverse cross bosons tensored with the finite complete fermion space. Min–max applied to (15), followed by summing eigenvalue exponentials, proves (18). The comparison acts trivially on the \(16d_0\) internal and relative Majoranas, giving the factor \(2^{8d_0}\). Adding the nonnegative transverse quartic preserves this ordinary full-trace upper bound by the same variational argument. No operator monotonicity of the exponential or operator-valued partial-trace inequality is being asserted.

## Quartic witness

The commuting rank-one projectors in (19) have noncommuting \(2\times2\) compressions: direct multiplication gives the displayed entries \(\mp1/6\) and squared commutator norm \(1/18\). For two blocks, \([Z_X,Z_Y]\) is block diagonal and cancels this internal commutator. The original wording calling it a cross part was corrected in the audited note.

Scaling the transverse matrices by \(L\) gives an internal quartic of order \(L^4\), while the complete transverse quartic remains zero and the separated longitudinal quadratic potential grows only as \(r^2L^2\). Hence the full transverse quartic does not dominate the internal block quartic, and a fixed fraction of the fast quadratic potential plus a constant cannot repair that pointwise comparison.

## Capped commutator

Equations (20)–(24) also pass. Diagonalizing a Hermitian matrix proves \(\|[U,V]\|_{\rm HS}^2\le2\|U\|_{\rm HS}^2\|V\|_{\rm HS}^2\). Summing this estimate shows that the norm of the block-diagonal commutator vector of the cross matrices is at most \(s=\sum_I\|Z_I\|_{\rm HS}^2\). The direct-sum triangle inequality then gives \(V_\perp\ge N(C-s)_+^2/2\).

Subtracting \(N\kappa^2s/2\), with \(0<\kappa^2<r^2\), changes the fast oscillator frequency to \(\sqrt{\delta^2+m^2-\kappa^2}\). Rationalizing its possible negative difference from \(\delta\) proves the denominator and factor eight in (21). Reserving a fraction \(\sigma\) of this inequality gives \(q=\sigma\kappa^2\) and the exact scalar minimum

\[
\min_{s\ge0}\{(C-s)_+^2+qs\}
=\begin{cases}C^2,&C\le q/2,\\qC-q^2/4,&C\ge q/2.\end{cases}
\]

The constant \(3/4\) in (24) is valid and attained in the comparison with \(\min(C^2,qC)\) at \(C=q\). Using \(p_c\le N^2/2\) bounds the additional energy-density error by \(4q/r\).

This is a genuine internal commutator lower bound, but it depends on the aggregate norm across all blocks and becomes linear in that norm. It neither reproduces the original internal BFSS quartics nor proves the internal valley cancellation needed for regulator-uniform control. Those limitations, as well as the remaining \(D\)-dependence of the fast sector, are correctly retained in the main note.
