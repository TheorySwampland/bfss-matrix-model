# Auxiliary bosonic frame for Pauli doubling

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md). This bounded test uses the physical map and common oscillator convention of [nonlocal singlet projection](../work/nonlocal-singlet-projection.md), the full-fermion distinction in [the image theorem](../work/polar-image.md), and the Pauli selection obstruction in [the interaction-cost calculation](polar-interaction-cost19.md), equations (1)–(18), with its completed auxiliary-fermion and coarse-projection statements. These established dependencies are not re-audited.

A fixed auxiliary bosonic state with exactly two quanta removes the entire source-selection cost of the discrete Klein projection. Its four gauge rotations are orthogonal, and the normalized projected map is an isometry on every source state. The full target singlet projection still has an unknown Gram kernel and interaction cost. Its polar map retains exact quadratic transport with shift \(31m/2\), and its image is nonzero. No pressure-recovery estimate is asserted.

## Character frame

Fix \(M=2n\), \(n\ge2\), \(m>0\), and the normalized Pauli color basis. Let \(\mathscr K=(\mathcal H_n^s)^{\widehat\otimes4}\). On the source put \(R_\mu=(-1)^{Q_\mu+N_\mu^F}\), and let \(S_i=R_jR_k\) for \(\{i,j,k\}=\{1,2,3\}\), together with \(S_e=I\). The target elements \(I_n\otimes i\sigma_i\) act through an adjoint Klein group \(K\) of order four; their central signs act trivially in the common oscillator/exterior representation. Denote the target implementation by \(\mathcal U(g)\), and set

\[
P_K=\frac14\sum_{g\in K}\mathcal U(g),\qquad
\Pi=\frac14\sum_{g\in K}S_g.
\tag{1}
\]

Choose one of the nine auxiliary spatial species. Let \(a_i^\dagger\), \(i=1,2,3\), be its normalized creation modes along \(I_n/\sqrt n\otimes s_i\), and let \(\Omega_{\rm aux}^B\) be the complete 27-mode auxiliary bosonic vacuum at frequency \(m\). Define

\[
\begin{aligned}
\phi_0&=\frac{(a_1^\dagger)^2}{\sqrt2}\Omega_{\rm aux}^B,
&\phi_1&=a_2^\dagger a_3^\dagger\Omega_{\rm aux}^B,\\
\phi_2&=a_1^\dagger a_3^\dagger\Omega_{\rm aux}^B,
&\phi_3&=a_1^\dagger a_2^\dagger\Omega_{\rm aux}^B,\\
\chi&=\frac{\phi_0+\phi_1+\phi_2+\phi_3}{2},
&Q_{\rm aux}^B\chi&=2\chi.
\end{aligned}
\tag{2}
\]

The four \(\phi_\alpha\) are orthonormal. The character of \(a_i^\dagger\) takes value \(+1\) on \(e,g_i\) and \(-1\) on the other two elements. Call it \(\gamma_i\), and put \(\gamma_0=1\). Since \(\gamma_j\gamma_k=\gamma_i\), the four states in (2) have exactly the four distinct characters \(\gamma_\alpha\). For the auxiliary bosonic action \(V(g)\), character orthogonality gives

\[
V(g)\phi_\alpha=\gamma_\alpha(g)\phi_\alpha,\qquad
\langle\chi,V(g)\chi\rangle=\frac14\sum_{\alpha=0}^3\gamma_\alpha(g)
=\delta_{g,e},\qquad
\langle V(g)\chi,V(h)\chi\rangle=\delta_{g,h}.
\tag{3}
\]

No fermion is deleted. All auxiliary fermions remain in the same exterior vacuum, which is invariant under this subgroup.

## Discrete projection

Let \(W_\chi:\mathscr K\to\mathcal H_M^{\rm ambient}\) be the canonical tensor-color isometry with auxiliary bosonic state \(\chi\) replacing its bosonic vacuum. For an auxiliary vector \(\eta\), write \(W_\eta\) for the same construction. Factorization under \(K\) gives

\[
\mathcal U(g)W_\chi=W_{V(g)\chi}S_g,\qquad
W_\chi^*W_\eta=\langle\chi,\eta\rangle I,\qquad
\boxed{W_\chi^*P_KW_\chi=\frac14 I.}
\tag{4}
\]

Consequently \(\mathcal V_K=2P_KW_\chi\) is an exact isometry on the entire physical source space. This statement holds at every occupation and for arbitrary source correlations. More explicitly, define the source character projections \(\Pi_\alpha=\frac14\sum_g\gamma_\alpha(g)S_g\). Suppressing the fixed auxiliary fermion vacuum and the common tensor-color identification,

\[
\mathcal V_K\psi=\sum_{\alpha=0}^3(\Pi_\alpha\psi)\otimes\phi_\alpha,\qquad
\mathcal V_K^*\mathcal V_K=I.
\tag{5}
\]

Thus all source characters survive, with their relative quantum coherences stored in the auxiliary state. For any source density matrix \(\rho\), the discrete projection succeeds with probability exactly \(1/4\), and its normalized output is \(\mathcal V_K\rho\mathcal V_K^*\), with the same entropy and spectrum as \(\rho\). This is a \(K\)-invariant state; it is not asserted to be a full target singlet.

Let \(P_M^s\) denote the full \(SU(M)\) singlet projection. Since \(P_M^sP_K=P_M^s\), the actual physical map and its polar decomposition are

\[
T_\chi=P_M^sW_\chi=\frac12P_M^s\mathcal V_K,\qquad
G_\chi=T_\chi^*T_\chi=\frac14\mathcal V_K^*P_M^s\mathcal V_K
\le\frac14I,\qquad
T_\chi=U_\chi G_\chi^{1/2},\quad
A_\chi=U_\chi^*U_\chi.
\tag{6}
\]

For the old bosonic vacuum, subgroup intertwining forced the source support into \(\Pi\). Equation (4) removes that deduction: discrete projection alone now removes no source vector. It does not establish that \(A_\chi=I\), nor exclude an additional selection imposed by the full group. In particular, no conclusion about full-singlet source Gibbs survival or reverse relative entropy follows from (4).

## Quadratic transport

The auxiliary excitation in (2) has a fixed number. With \(Q_\Sigma=\sum_{\mu=0}^3Q_\mu\), the exact oscillator identifications and the blockwise polar decomposition imply

\[
\begin{aligned}
Q_{M,m}^B W_\chi&=W_\chi(Q_\Sigma+2),&
Q_{M,m}^B U_\chi&=U_\chi(Q_\Sigma+2),\\
[A_\chi,Q_\Sigma]&=0,&
N_M^F U_\chi&=U_\chi\sum_{\mu=0}^3N_\mu^F.
\end{aligned}
\tag{7}
\]

Indeed, full gauge projection commutes with both numbers, and each source number block is finite dimensional. Thus \(T_\chi\) maps its bosonic number \(q\) block into target number \(q+2\); its Gram operator preserves \(q\), and the polar map has the same shift. Fermion number has no shift because the auxiliary exterior state is still the vacuum.

For \(H_r^0=T_r+\mathsf M_{r,m}=m[Q_{r,m}^B+\frac92(r^2-1)]\), it follows on the initial support, first on finite oscillator vectors and then as a quadratic-form identity, that

\[
\boxed{
U_\chi^*H_M^0U_\chi
=A_\chi\left[\sum_{\mu=0}^3H_n^{0,\mu}+\frac{31m}{2}\right]A_\chi,\qquad
\frac{31m/2}{M^2}=\frac{31m}{8n^2}.
}
\tag{8}
\]

The shift is the auxiliary zero-point energy \(27m/2\), plus the two excited quanta \(2m\). This preserves the sum of kinetic and regulator energy up to the stated constant; it does not claim separate preservation of the two terms. The same identity without \(A_\chi\) holds for the partial isometry \(\mathcal V_K\), because the partial projection also commutes with oscillator number.

## Nonzero physical image

Let \(d=M^2-1\), and let \(b_A^\dagger\), \(A=1,\ldots,d\), be all target color creation modes in the spatial species chosen in (2). Write \(\Omega_\Sigma\) for the full source oscillator/exterior vacuum and \(\Omega_M\) for the full target vacuum. The normalized target singlet

\[
\eta_M=\frac1{\sqrt{2d}}\sum_{A=1}^d(b_A^\dagger)^2\Omega_M
\tag{9}
\]

spans the invariant subspace with two bosons in this one spatial species and no fermions. This follows from the uniqueness of the invariant symmetric bilinear form on the simple adjoint representation. The overlap with \(W_\chi\Omega_\Sigma\) comes only from \(\phi_0/2\); its value is \(1/(2\sqrt d)\). The mixed auxiliary occupations \(\phi_1,\phi_2,\phi_3\) are orthogonal to every squared-mode term in (9). Therefore

\[
\boxed{
T_\chi\Omega_\Sigma=\frac1{2\sqrt d}\eta_M,\qquad
\|T_\chi\Omega_\Sigma\|^2=\frac1{4d},\qquad
G_\chi\Omega_\Sigma=\frac1{4d}\Omega_\Sigma,\qquad
U_\chi\Omega_\Sigma=\eta_M.
}
\tag{10}
\]

For the last two equalities, the source block with zero bosons and zero fermions is one dimensional, and \(G_\chi\) preserves both source numbers. This proves that the full physical map is nonzero, not merely that its partial subgroup projection is nonzero.

This repair changes the auxiliary bosonic-state hypothesis of the Pauli selection theorem. It removes that specific obstruction at a fixed quadratic cost \(2m\) beyond the original auxiliary vacuum. The full \(SU(M)\) Gram kernel, actual Gibbs selection cost, and transported quartic/Yukawa contribution are still unestimated. Equations (4)–(10) provide a concrete alternative map; they do not establish thermally extensive full-image survival, pressure recovery, any ordered limit, or the prescribed coefficient.
