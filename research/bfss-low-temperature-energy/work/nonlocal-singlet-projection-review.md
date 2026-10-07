# Nonlocal singlet projection review

This canonical note preserves the mathematics of the [frozen focused review](../msg/nonlocal-pressure-review19.md); promotion changes links and provenance only.

Lacia independently read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md), then checked the physical projection, Gibbs cutoff, cubic color calculation, and two-state compression in [the proposed construction](nonlocal-singlet-projection.md). This review does not claim an estimate of the extensive recovery cost or any limit in the prescribed problem.

## Quadratic transport and cutoff

The mass-frequency auxiliary vacuum makes the complete tensor-color isometry \(W_m\) intertwine total source bosonic oscillator number with target oscillator number. Gauge projection commutes with that number and with exterior fermion number. Therefore the polar partial isometry \(U_m\) intertwines both numbers, and its initial projection \(A=U_m^*U_m\) commutes with source oscillator number. With \(l=k^2\), the exact quadratic identity is

\[
U_m^*(T_M+\mathsf M_{M,m})U_m
=A\left[\sum_{\mu=0}^{l-1}(T_n^\mu+\mathsf M_{n,m}^\mu)
+\frac{9m}{2}(l-1)\right]A.
\]

The \(A\) factors are necessary as a global source-space identity. The displayed equality and the intended expectation identity on states supported in \(A\) pass review.

For finite \(L\ge0\), \(B=A\mathbf1_{[0,L]}(Q_\Sigma)\) is a finite-rank orthogonal projection. The common exterior and oscillator vacuum belongs to its range: \(W_m\) maps this vector to the physical target vacuum, so \(G=W_m^*P_M^sW_m\) has eigenvalue one there. Thus \(\operatorname{Tr}(B\rho)>0\) for the faithful source Gibbs product. The normalized state \(\rho_B=B\rho B/\operatorname{Tr}(B\rho)\) and its physical image \(U_m\rho_BU_m^*\) have finite oscillator support. All source and target Hamiltonian forms, entropies, and the source relative entropy are finite. No preservation of the source interaction domain beyond this finite cutoff, and no commutation of \(B\) with \(\rho\), is needed.

The proposed free-entropy identity follows directly from \(\log\rho=-\beta\sum_\mu H_{n,m}^\mu-l\log Z_{n,m}\) and the quadratic identity. Its relative-entropy lower bound also passes: compression Jensen gives

\[
D(\rho_B\Vert\rho)
=-\log a+\operatorname{Tr}\rho_B
\bigl[\log(B\rho B)-B(\log\rho)B\bigr]\ge-\log a,
\qquad a=\operatorname{Tr}(B\rho).
\]

The compressed logarithm is taken on \(\operatorname{Ran}B\). Applying Jensen first to \(\rho+\varepsilon I\) and then taking \(\varepsilon\downarrow0\) justifies the formula despite the unbounded full logarithm.

## Cubic projection and global polar map

For the cubic test, \(W_\omega\) and \(U_\omega\) must use auxiliary bosonic frequency \(\omega\), equal to the source and target vacuum frequency. These coincide with the preceding maps when \(\omega=m\). Arbitrary-frequency cubic formulas cannot silently be applied to the fixed map \(W_m\).

For \(J=\Gamma^1\Gamma^2\), only \(\Gamma^1\) and \(\Gamma^2\) anticommute with \(J\). Each contributes \(4(r^2-1)/\omega\) to \(\|F_r\Omega_r\|^2\); the other seven contributions vanish. Hence

\[
\|F_r\Omega_r\|^2=\frac{8(r^2-1)}{\omega}.
\]

Set \(d_r=r^2-1\), \(b_\mu=\operatorname{Tr}(s_\mu^3)/\sqrt k\), and \(c_\mu=b_\mu\sqrt{d_n/d_M}\). Projection of the totally antisymmetric three-color tensor onto the unique invariant alternating tensor gives

\[
T_\omega v_\mu=c_\mu v_M.
\]

Its normalization independently follows from \(\langle F_M\Omega_M,W_\omega F_n\Omega_n\rangle=b_\mu\|F_n\Omega_n\|^2\). The Gram matrix is \(c_\mu c_\nu\), of rank one.

The restriction of the global polar map requires more than this compressed Gram matrix. The needed adjoint identity is

\[
T_\omega^*v_M=\sum_\mu c_\mu v_\mu.
\]

To verify it, taking the auxiliary vacuum component kills every auxiliary excitation. Projecting the remaining source vector onto the product of physical source spaces kills every term unless its one boson and two fermions lie in the same source copy: any other distribution leaves a copy with a single adjoint field and therefore no singlet. The surviving term has precisely the original source structure constants and spin tensor. This proves the adjoint identity, so the selected source span and target line form a reducing pair for \(T_\omega\). The global polar map therefore sends \(\sum_\mu b_\mu v_\mu/\|b\|\) exactly to \(v_M\). For Pauli doubling only \(b_0=1/2\) is nonzero, and the stated squared overlap \(d_n/(4d_M)\) is correct.

## Two-state energy

The full bosonic one-particle space is the tensor product of the spatial vector and color adjoint representations. Its quartic compression is scalar by invariance. If \(V\) is homogeneous of degree four and the vacuum Gaussian covariance is \(c\), Gaussian integration by parts gives

\[
\sum_{j=1}^{9d}\left(\frac{\langle x_j^2V\rangle}{c}-\langle V\rangle\right)
=4\langle V\rangle.
\]

Here \(\langle V_M\rangle=9d/\omega^2\), so the one-particle quartic increment is exactly \(4/\omega^2\). This remains true for \(v_M\), whose one-boson component is entangled with its fermions. The quadratic increment is \((\omega+m^2/\omega)/2\). Bosonic parity kills the Yukawa diagonal, and \(v_M=F_M\Omega_M/\|F_M\Omega_M\|\) fixes the positive off-diagonal entry. Thus the proposed compression passes:

\[
\begin{pmatrix}
d\left[\frac94(\omega+m^2/\omega)+\frac9{\omega^2}\right]
&\sqrt{8d/\omega}\\
\sqrt{8d/\omega}
&d\left[\frac94(\omega+m^2/\omega)+\frac9{\omega^2}\right]
+\frac12(\omega+m^2/\omega)+\frac4{\omega^2}
\end{pmatrix}.
\]

For fixed positive \(m,\omega\), the lower Ritz value improves the vacuum by \(O(M)\), while the trial-space entropy is at most \(\log2\). This calculation repairs the target Yukawa direction but gives no nonzero pressure-density improvement. Subject to the explicit frequency distinction and the adjoint/reducing-pair argument above, no further correction to the reviewed identities is needed.

## Provenance

Promoted on 2026-10-07 from the preserved [working review](../msg/nonlocal-pressure-review19.md), SHA-256 `03c0ae273cf8a3ecbaac696e95003ab5801f73779f64532604d7e3118fecddf3`. The checked [final working proof](../msg/nonlocal-pressure19.md) has SHA-256 `3a8673e2ccc2debd84d0459425a0ce2c148f35e7095b90f47c9fa9c0583714c9`. All review arguments and mathematical displays are preserved; the proof link now targets the [canonical calculation](nonlocal-singlet-projection.md).

The final proof includes both qualifications identified by this review: a common frequency for each member \(W_\omega,U_\omega\), and the adjoint identity establishing the global polar restriction. It also states the auxiliary-vacuum invariance scope and the exact preservation of the kinetic-plus-regulator sum. Root read the complete final proof and this complete focused review. The coverage is the map, cutoff, entropy identity, cubic recovery, and two-state energy; the extensive recovery cost and image dimension remain outside any proved conclusion.
