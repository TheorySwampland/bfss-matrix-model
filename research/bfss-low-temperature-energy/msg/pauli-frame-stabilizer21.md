# Residual gauge constraint of the two-boson frame

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md). This bounded follow-up uses the actual [two-boson auxiliary frame](pauli-bosonic-frame20.md), [physical nonlocal map](../work/nonlocal-singlet-projection.md), and established [Pauli selection calculation](../work/pauli-polar-selection.md). It does not re-audit their finite-energy or scalar heat bounds.

The fixed real frame removes the original Klein-group selection but retains another exact target gauge symmetry: simultaneous reversal of all three Pauli channels followed by exchange of channels 2 and 3. This is a physical source involution. Full target singlet projection forces its positive eigenspace, where the sum of the three Pauli Yukawa operators has zero compression. The previous extensive relative-entropy lower bound therefore returns, with \(\log2\) in place of \(\log4\). The result is specific to the stated frame and does not bound the combined polar interaction cost.

All ten displayed identities and their stated scope pass one [focused independent review](pauli-frame-stabilizer-review21.md). No mathematical correction was required.

## Degree-two insertion

Keep \(M=2n\), the common frequency \(m\), and all auxiliary fermions initially in their exterior vacuum. Write \(W\) for the original auxiliary-vacuum isometry and \(W_\chi\) for the changed map. In the auxiliary spatial species used by the frame, define

\[
C_\chi^\dagger
=\frac{(a_1^\dagger)^2}{2\sqrt2}
+\frac{a_2^\dagger a_3^\dagger+a_1^\dagger a_3^\dagger+a_1^\dagger a_2^\dagger}{2}.
\qquad
W_\chi=C_\chi^\dagger W,\quad
T_\chi=P_M^sC_\chi^\dagger W,\quad
T_\chi^*=W^*C_\chi P_M^s.
\tag{1}
\]

These are exact identities on finite oscillator sectors. In Bargmann variables, the final adjoint consists of second differentiation in auxiliary variables, followed by auxiliary-vacuum restriction and the independent source singlet projection. The insertion is not \(SU(M)\)-invariant, so it cannot be moved across \(P_M^s\). Equation (1) alone gives no equality or finite-codimension comparison between the new and old kernels. The interaction constraint below instead comes from an actual symmetry of this particular insertion.

## Retained target rotation

Take the genuine target gauge element

\[
h=I_n\otimes\frac{i(\sigma_2-\sigma_3)}{\sqrt2}\in SU(2n).
\qquad
\operatorname{Ad}_h\big|_{\operatorname{span}\{s_1,s_2,s_3\}}
=
\begin{pmatrix}
-1&0&0\\
0&0&-1\\
0&-1&0
\end{pmatrix}
=-P_{23}.
\tag{2}
\]

It is the rotation by \(\pi\) about \((0,1,-1)/\sqrt2\). In particular, \(a_1^\dagger\mapsto-a_1^\dagger\), \(a_2^\dagger\mapsto-a_3^\dagger\), and \(a_3^\dagger\mapsto-a_2^\dagger\). For the four frame vectors,

\[
V(h)\phi_0=\phi_0,\quad V(h)\phi_1=\phi_1,\quad
V(h)\phi_2=\phi_3,\quad V(h)\phi_3=\phi_2,\qquad
V(h)\chi=\chi.
\tag{3}
\]

Every other auxiliary bosonic mode is in its invariant vacuum, as are the auxiliary fermions. Thus the entire auxiliary state is fixed, with no residual phase.

On the source, let \(\mathsf S_{23}\) be the graded Fock swap of physical copies 2 and 3, and put \(R_\mu=(-1)^{Q_\mu+N_\mu^F}\). Bosonic factors have the ordinary swap; the exterior factors have the sign required by exchanging occupied fermionic modes. Define

\[
\mathscr D=R_1R_2R_3\,\mathsf S_{23},\qquad
\mathscr D^*=\mathscr D,\quad\mathscr D^2=I,\qquad
\mathcal U_M(h)W_\chi=W_\chi\mathscr D.
\tag{4}
\]

This signed permutation preserves the independent \(SU(n)^4\) singlet tensor space. The reversals preserve each physical copy, and the swap merely relabels two identical singlet factors. The product \(R_1R_2R_3\) commutes with the swap, proving the involution statement. This is not an assertion that arbitrary continuous rotations of the three copies preserve that source space.

Let \(T_\chi=U_\chi G_\chi^{1/2}\), \(A_\chi=U_\chi^*U_\chi\), and \(\Pi_{\mathscr D}=(I+\mathscr D)/2\). Gauge invariance of \(P_M^s\) gives

\[
\boxed{
T_\chi\mathscr D=T_\chi,\qquad
A_\chi\le\Pi_{\mathscr D},\qquad
A_\chi F_n^1A_\chi=0,\qquad
A_\chi(F_n^2+F_n^3)A_\chi=0.
}
\tag{5}
\]

Indeed, the simultaneous reversal of a copy's bosons and fermions changes the sign of its cubic Yukawa operator. Conjugation by \(\mathscr D\) sends \(F_n^1\) to \(-F_n^1\) and exchanges \(F_n^2,F_n^3\) with minus signs. All these operators are fermion-even, so the graded swap introduces no additional sign in their conjugation. Equation (5) need not annihilate \(F_n^2\) and \(F_n^3\) separately.

Writing \(B_n=T_n+V_n+\mathsf M_{n,m}\), \(H_{n,m}=B_n+F_n\), and \(H_\Sigma=\sum_{\mu=0}^3H_{n,m}^\mu\), we consequently have the exact form compression

\[
\boxed{
A_\chi H_\Sigma A_\chi=A_\chi K A_\chi,\qquad
K=H_{n,m}^{(0)}+\sum_{\mu=1}^3B_n^\mu.
}
\tag{6}
\]

Here the superscript \((0)\) denotes source copy zero. The identities hold on finite oscillator vectors and in finite expectations under the inherited separate-energy bounds. They do not assert that \(A_\chi\) preserves the complete quartic form domain.

## Actual Gibbs replacement

Use the full physical partition functions \(Z_H,Z_B\) and states \(\rho_H,\gamma_B\) from the canonical Pauli selection theorem, and set

\[
\rho=\rho_H^{\otimes4},\qquad
\tau=\rho_H\otimes\gamma_B^{\otimes3},\qquad
[\tau,\mathscr D]=0,\qquad
\operatorname{Tr}(\tau\mathscr D)=0,\qquad
\tau_{\mathscr D}=2\Pi_{\mathscr D}\tau\Pi_{\mathscr D}.
\tag{7}
\]

The trace zero follows without evaluating a graded-swap trace: the expression factors into the copy-1 factor \(\operatorname{Tr}(\gamma_BR_1)=0\), times a finite trace on copies 2 and 3, and the normalized copy-0 trace. The vanishing single-copy factor is the established physical supercharacter identity \(\det(1-\operatorname{Ad}_g)^8=0\) under Haar integration. Also, \(\gamma_B\) commutes with \(R\), and the two swapped comparator states are identical. Thus \(\tau\) commutes with \(\mathscr D\), \(\operatorname{Tr}(\tau\Pi_{\mathscr D})=1/2\), and \(\tau_{\mathscr D}\) is normalized.

For every density matrix \(\sigma=A_\chi\sigma A_\chi\) with finite entropy and source energy, the exact Gibbs logarithms, (6), and (7) give

\[
\boxed{
D(\sigma\Vert\rho)
=D(\sigma\Vert\tau_{\mathscr D})
+3(\log Z_H-\log Z_B)+\log2.
}
\tag{8}
\]

The first reference change uses only the zero expectation of \(F_n^1+F_n^2+F_n^3\). The final term comes from conditioning the commuting reference \(\tau\) to a projection of weight \(1/2\).

Inheriting exactly the positive constant \(c_b\), \(\varepsilon(m)=96m^{2/5}\log(1/m)\), and rank-uniform bounds of the canonical theorem yields

\[
\boxed{
\begin{aligned}
D(\sigma\Vert\rho)
&\ge3n^2\!\left[\beta(c_b-\varepsilon(m))-8\log2\right]+\log2,\\
0<m\le e^{-1},\quad
\varepsilon(m)\le c_b/4,\quad
\beta\ge32c_b^{-1}\log2
&\quad\Longrightarrow\quad
D(\sigma\Vert\rho)\ge\frac38\beta c_bM^2+\log2.
\end{aligned}}
\tag{9}
\]

The first line uses the inherited range \(\beta\ge c_b^{-1}\); the second line implies that range. This applies to the actual source Gibbs state conditioned by \(A_\chi\mathbf1_{[0,L]}(Q_\Sigma)\), whenever normalized. The two-boson frame's nonzero vacuum image guarantees normalization for every integer \(L\ge0\). The estimate is not limited to low occupation or an exact shell; it remains valid in windows of order \(n^2\) and larger.

Allowing the full 24-mode auxiliary fermionic Fock space does not remove this constraint. If \(V_F(h)\) is its actual exterior implementation, then

\[
\widetilde{\mathscr D}=\mathscr D\otimes V_F(h),\qquad
\widetilde A_\chi\le\frac{I+\widetilde{\mathscr D}}2,\qquad
\widetilde\rho=\rho\otimes\frac{I_{\rm aux}}{2^{24}},\qquad
\widetilde\tau=\tau\otimes\frac{I_{\rm aux}}{2^{24}}.
\tag{10}
\]

The Pauli Yukawa sum tensored with the auxiliary identity is still odd, the comparator projection still has weight \(1/2\) because \(\operatorname{Tr}(\tau\mathscr D)=0\), and the same auxiliary logarithmic dimensions cancel in the reference replacement. Thus (8)–(9) hold with these enlarged quantities.

## Scope of the obstruction

This is an exact interaction constraint on the fixed real \(\chi\), not a theorem that bounded auxiliary number is inadequate. For example, replacing its four coefficients by \(1,e^{i\alpha},e^{i\beta},e^{i\gamma}\), each divided by two, preserves the Klein Gram operator \(I/4\). If \(e^{i\beta}\ne e^{i\gamma}\), the particular rotation (2) no longer fixes the frame, so the deduction in (4)–(9) no longer applies. No statement about the full projection of that changed frame is made here.

The tempting continuous-spin restriction also stops short of a source-support theorem. A two-boson auxiliary state carries only finitely many ambient \(SU(2)\) spins, but arbitrary rotations mix the three source copies and do not preserve the independent physical singlet tensor space. The subsequent source singlet projection need not commute with ambient spin projectors. The valid argument above uses only a signed permutation that demonstrably preserves the source.

Finally, the physical recovery cost is still \(D(\sigma\Vert\rho)+\beta\operatorname{Tr}(\sigma\Delta\mathcal I_\chi)\), with the new polar interaction and the already proved quadratic shift \(31m/2\). Its interaction term can compensate for (9). This note establishes an unavoidable extensive selection relative entropy for the specified real frame; it does not establish a positive combined cost, a pressure-recovery failure, an obstruction for generic frames, or any of the prescribed limits.
