# Ordered curl curvature defect review

The complete [ordered curl curvature defect source](ordered-curl-curvature-defect.md), equations (1)–(32), passes independent review. The nine-coordinate supersquare proves the raw spectral inequality for arbitrary block backgrounds. The trace norm comparison then controls the actual axial oscillator by a background-curvature defect. The physical rank coefficient, full finite-charge heat bound, and exact Pauli example are correct. The conclusion remains a frozen-background theorem.

The review checked the supercharge normalization against the [operator audit](operator-audit.md#positivity), the axial kinetic metric against [ordered oblique block kinetic form](ordered-oblique-block-kinetic.md#physical-kinetic-form), and the heat argument against [noncentral commuting curl heat](noncentral-commuting-curl-heat.md#frozen-heat). The [ordered scalar block energy](ordered-scalar-block-energy.md) fixes the distinction between the linear-curl potential and the full Hessian. The source was read in full after its final equation renumbering.

## Restricted supercharge

Source equations (1)–(11) retain all nine real cross coordinates and all \(32pq\) fast Majoranas. The cross color space is not a Lie subalgebra; the argument does not require that it be one. The fixed background lies in the block color space, its bracket with a cross coordinate is cross, and the explicit derivative of the linear commutator is sufficient for the mixed calculation.

For the normalization \(\{\psi_\beta^a,\psi_\gamma^b\}=\delta_{ab}\delta_{\beta\gamma}\), commuting scalar coefficients within each square give

\[
\frac1{16}\sum_\alpha K_\alpha^2=T_9,
\qquad
\frac1{16}\sum_\alpha W_\alpha^2
=\frac N2\sum_{I<J,a\in\mathfrak m}(\mathcal L_{IJ}^a)^2
=V_{{\rm lin},9}.
\tag{1}
\]

The derivative coefficient in the mixed anticommutator contains a Majorana anticommutator and therefore the spin trace \(\operatorname{tr}(\Gamma^K\Gamma^{IJ})=0\). It vanishes before any Gauss restriction. The remaining term differentiates the linear coefficient. Source equation (9) has the correct sign, and contraction of the unordered spatial pairs gives

\[
\sum_{\alpha}\{K_\alpha,W_\alpha\}
=-8i\sum_{a,b\in\mathfrak m,c\in\mathfrak k,J,\beta,\gamma}
f^{bac}B_J^c\Gamma^J_{\beta\gamma}\psi_\beta^a\psi_\gamma^b
=16F_{\rm f}.
\tag{2}
\]

The factor eight counts the spatial partners of each fixed \(J\). Replacing \(f^{bac}\) by \(-f^{abc}\) gives the Yukawa sign in source equation (6). Thus the full compact-core identity in source equation (11) is exact. The coefficients are real and the Majoranas Hermitian, so each displayed supercharge is symmetric on that core. At fixed background, the summed form is the ordinary semibounded quadratic oscillator form plus a bounded fermion matrix. Its closure preserves the identity and positivity.

## Raw spectral normalization

Source equations (12)–(15) use the complex rectangular Hilbert space of dimension \(h=pq\). A complex oscillator coordinate represents two real coordinates. Consequently its zero-point contribution is one frequency, rather than one half of a frequency. The full real adjoint fast Dirac matrix contains both opposite rectangular orientations, giving

\[
\inf(T_9+V_{{\rm lin},9})
=\operatorname{Tr}_{\mathcal H^9}\sqrt{K_9},
\qquad
\inf F_{\rm f}
=-\frac12\operatorname{Tr}_{\mathbb C^{16}\otimes\mathcal H}|\mathscr D|.
\tag{3}
\]

At fixed background these operators act on different tensor factors. The infimum of their sum is the sum of their infima. Zero eigenvalues of \(K_9\) contribute free coordinates with infimum zero; broad packets establish the upper approximation in these directions. A normalizable ground state in every raw coordinate is unnecessary. The positive supersquare therefore proves the stated raw spectral inequality, while furnishing no finite raw heat trace when a free direction occurs.

## Axial trace comparison

The curl block decomposition in source equations (16)–(20) is consistent with \(D:\mathcal H\to\mathcal H^8\), \(e=D_1\), and the actual frozen metric \(G=I+De^{-2}D^*\). In particular,

\[
\begin{aligned}
[C,CDe^{-1}][C,CDe^{-1}]^*&=CGC^*,\\
CDe^{-1}+b&=
\left([D_I,D_J]e^{-1}\right)_{I<J}.
\end{aligned}
\tag{4}
\]

The second identity includes \([e,D_j]e^{-1}\) in each \(1j\) component. This checks both the sign of the raw first column and the ordering of the right inverse. The first identity identifies the nonzero singular spectrum with the square root of \(G^{1/2}C^*CG^{1/2}\).

The two enlarged curl matrices have the same shape and differ by exactly \([0,\mathcal R]\). Column permutation and a sign give the raw trace norm. Hence

\[
E_{\rm B}
=\|[C,CDe^{-1}]\|_1
\ge \|[C,-b]\|_1-\|\mathcal R\|_1
=E_9-\Delta_{\rm curl}
\ge-\epsilon_{\rm f}-\Delta_{\rm curl}.
\tag{5}
\]

This proves source equation (21) without an ordering of \(E_{\rm B}\) and \(E_9\). It retains all eight axial components and the full oblique metric. There is no perturbative expansion or bound on transverse block amplitude.

## Physical defect coefficient

The trace norm to Hilbert–Schmidt comparison uses the domain dimension \(h\) of the curvature column, independently of its larger target dimension. With \(e\ge rI\), source equation (22) therefore has the factor \(\sqrt{pq}/r\).

For rectangular left and right multiplication, the mixed Hilbert–Schmidt trace is \(\overline{\operatorname{Tr}A}\operatorname{Tr}B\). Both physical commutators have zero trace. Also, right multiplication reverses composition order, so the commutator of the block differences is \(L_{F^+}-R_{F^-}\), with the sign used in the source. Thus

\[
\begin{aligned}
\sum_{I<J}\|[D_I,D_J]\|_{\rm HS}^2
&=q\sum_{I<J}\|F^+_{IJ}\|_{\rm HS}^2
+p\sum_{I<J}\|F^-_{IJ}\|_{\rm HS}^2,\\
\Delta_{\rm curl}^2
&\le\frac{2pq\max(p,q)}{Nr^2}V_{\rm int}.
\end{aligned}
\tag{6}
\]

Applying \(a\sqrt v\le\delta v+a^2/(4\delta)\) gives the precise source remainder

\[
E_{\rm B}+\epsilon_{\rm f}
\ge-\delta V_{\rm int}
-\frac{pq\max(p,q)}{2N\delta r^2}
\ge-\delta V_{\rm int}-\frac{N^2}{8\delta r^2}.
\tag{7}
\]

The last inequality uses \(N=p+q\). These coefficients also cover either rank-one block. The retained loss is a fraction of the internal quartic multiplication operator. No comparison with a fraction of a complete supersymmetric child Hamiltonian follows from (7).

## Complete frozen charge and heat

Source equations (26)–(29) permit any finite Hermitian charge tuple, including components which fail to commute with one another or with \(F_{\rm f}\). Since the background is frozen, all scalar matrices and charge matrices are independent of \(Y\). Completing the kinetic square gives

\[
\begin{aligned}
\Pi&=P_Y-DS^{-1}\ell,\\
|P_Y|^2+|e^{-1}(\ell-D^*P_Y)|^2
&=\Pi^*G\Pi+\ell^*S^{-1}\ell.
\end{aligned}
\tag{8}
\]

The annihilation sum in source equation (28) uses only \([\Pi_a,Y_b]=-i\delta_{ab}\). No commutator \([\Pi_a,\Pi_b]\) enters that sum. The real-coordinate trace of \(\Omega\) is twice its complex-coordinate trace, giving the constant \(E_{\rm B}\) after the factor \(1/(2N)\). The resulting identity is valid on the compact core and extends to the oscillator form domain. Finite constant shifts preserve that domain. The quadratic potential is positive definite, so the associated frozen operator has compact resolvent.

The bosonic and fermionic gaps both follow solely from ordering. The first is \(G^{1/2}K_0G^{1/2}\ge r^2I\). For a normalized Dirac eigenvector with eigenvalue \(\lambda\), the second follows from

\[
\lambda\langle\Gamma^1\rangle=\langle e\rangle\ge r,
\qquad |\langle\Gamma^1\rangle|\le1,
\qquad |\lambda|\ge r.
\tag{9}
\]

For the heat trace, dropping the positive charge remainder is justified by min–max. The remaining constant matrix connection is unitary. After a real linear change of coordinates to constant Euclidean metric, its heat kernel is norm dominated by the scalar harmonic-oscillator kernel. The diagonal kernel is a positive matrix, since it is the integral of the half-time kernel times its adjoint. Thus diagonal norm domination implies the positive matrix inequality needed under the fermion trace. This step does not require charge commutation.

Golden–Thompson separates the bounded matrix \(F_{\rm f}\). The result is

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\rm fr}}
&\le(\dim\mathcal A)e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\frac{\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|})}
{\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})}\\
&\le(\dim\mathcal A)e^{\beta\Delta_{\rm curl}}
\coth(\beta r/2)^{16h}.
\end{aligned}
\tag{10}
\]

There are \(16h\) real bosonic oscillator frequencies and \(16h\) fermion excitation frequencies. Each complex bosonic eigenfrequency is repeated twice in the real list. All frequencies are at least \(r\), so the product estimate has the stated exponent. The scalar version correctly specifies \(\ell=0\), a one-dimensional coefficient space, and the exact fermion minimum; its product then has only the bosonic denominator. No charge norm enters either bound.

## Exact counterexample check

The background in source equation (30) is an admissible \(p=2,q=1\) block background. Independent symbolic multiplication gives

\[
\begin{aligned}
\det(\lambda I-K_{9,{\rm active}})
&=(\lambda-1)^2
\bigl[\lambda^2-(1+4t^2)\lambda+4t^4\bigr]^2,\\
\det(\lambda I-G_{\rm active}K_{0,{\rm active}})
&=(\lambda-1)^2
\bigl[\lambda-(1+2t^2)^2\bigr]^2.
\end{aligned}
\tag{11}
\]

Thus the four axial active frequencies and six inactive transverse contributions in the source are correct. The raw quadratic roots are positive for \(t>0\), and their square-root sum is \(\sqrt{1+8t^2}\). In addition,

\[
\mathcal R^*\mathcal R=4t^4I_2,
\qquad
\Delta_{\rm curl}=4t^2,
\qquad
\left.(E_9-E_{\rm B})\right|_{t=1/2}=2\sqrt3-3>0.
\tag{12}
\]

These identities were also reproduced by a direct SymPy computation through uv run. They disprove the intermediate ordering \(E_{\rm B}\ge E_9\), while remaining consistent with the curvature defect bound. The final source correctly states that the central-gap theorem supplies a zero-defect lower bound here; it does not assert equality of the bosonic and fermionic minima.

## Scope

The reviewed theorem controls the complete finite-charge frozen heat trace for every ordered block background. Its defect depends on the background commutators and is distinct from the signed \(Y\)-dependent curvature pairing in the full potential. The full physical problem also contains the live block derivative in \(C_Y^*P_B\), slow/fast Yukawa mixing, and the complete Hessian. The source leaves all three outside the frozen theorem and does not use the internal-quartic loss as a canonical child-energy loss. No local live heat theorem, mass-uniform global heat bound, or thermal limit is claimed.
