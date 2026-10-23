# Interacting displacement and matrix curvature

The exact Yukawa displacement admits bounds governed by the one-particle matrix momentum norm, without the norm of its extensive fermion generator. This removes one rank loss in a prospective interacting remainder. It does not prove the required Taylor remainder: the resulting estimate still needs matrix operator-norm moments in actual interacting singlet Gibbs states. A direct global matrix-valued Brascamp–Lieb argument cannot provide those moments, because the natural exponential matrix weight fails its curvature hypothesis at every nonzero Yukawa coupling.

The [entry](../ENTRY.md) was read in full. The Hamiltonian and displacement normalization are those of [second physical interaction coefficient](free-physical-second-coefficient.md#mixed-displacement-identity). The deductions below concern the ordinary full singlet Hilbert space. No pointwise positivity of a fermionic path trace is assumed. These deductions await independent review.

## Exact displacement

Use canonical oscillator coordinates and momenta

\[
y_A=\sqrt N\,Y_A,\qquad p_A=-i\partial_{y_A},\qquad
b_A=\frac{B_A}{\sqrt N},\qquad
H_0=\frac12\sum_A(p_A^2+y_A^2),
\]

where \(A=(I,a)\), \(I=1,\ldots,9\), and \(a=1,\ldots,d\), \(d=N^2-1\). Thus

\[
H(h)=H_0+h\sum_A y_A b_A+h^2V(y),\qquad g=h^2,
\qquad
V(y)=-\frac1{4N}\sum_{I,J}\operatorname{Tr}[y_I,y_J]^2.
\tag{1}
\]

Put

\[
K(p)=\sum_Ap_Ab_A,\qquad U_h=e^{-ihK},\qquad
b_A(t)=U_tb_AU_t^\dagger,\qquad
A_A(h)=-\int_0^h b_A(t)\,dt.
\tag{2}
\]

The unitary is gauge invariant and preserves the simultaneous singlet space. In the momentum representation it is multiplication by a finite-dimensional fermion unitary. Differentiation on the Schwartz core gives the exact connection formula

\[
U_hy_AU_h^\dagger=y_A+A_A(h),\qquad U_hp_AU_h^\dagger=p_A.
\tag{3}
\]

Define the operator-valued row and scalar term

\[
C_A(h)=A_A(h)+h b_A(h),\qquad
W_h=\frac12\sum_AA_A(h)^2+
\frac h2\sum_A\{A_A(h),b_A(h)\}.
\]

Then

\[
U_h(H_0+hF)U_h^\dagger
=H_0+\frac12\sum_A\{y_A,C_A(h)\}+W_h.
\tag{4}
\]

Here \(F=\sum_Ay_Ab_A\). The anticommutators retain the momentum dependence of the connection; it is not a translation by commuting constants.

Let \(D=[C,C^\dagger]\), with the oscillator \(C=\sum_Aa_AB_A\) used in the coefficient note. The quadratic term of (4) is exactly

\[
\frac{h^2}{4}\sum_A\{y_A,b_A'(0)\}
-\frac{h^2}{2}\sum_A b_A^2
=-\frac{h^2}{2N}D.
\tag{5}
\]

In particular, this includes the orbital commutator part of \(D\). The full transformed Hamiltonian therefore satisfies

\[
\boxed{
U_hH(h)U_h^\dagger
=H_0+h^2\left(V-\frac D{2N}\right)+R_h
+h^2\int_0^h U_t[T,V]U_t^\dagger\,dt,
\qquad T=-iK.
}
\tag{6}
\]

This identity is used as a quadratic-form identity on the common core. No stability assertion for the truncated operator \(H_0+h^2(V-D/(2N))\) is needed or made.

## One-particle row bound

The [positive insertion bound](free-fermion-insertion.md#word-gram-bound) gives

\[
S_0:=\sum_A b_A^2\preceq s\,1,
\qquad s=240d.
\tag{7}
\]

Write the Hermitian quadratic current as \(J(M)=\frac i2\psi^{\mathsf T}M\psi\), where \(M\) is real antisymmetric. With \(M_A=\Gamma^I\otimes T_a\), the one-particle generator of \(K(p)\) is

\[
L(p)=\frac1{\sqrt N}\sum_Ap_AM_A,
\qquad
\lambda(p):=\|L(p)\|_{\mathrm{op}}
\le\frac2{\sqrt N}\sum_I\|p_I\|_{\mathrm{op}}.
\tag{8}
\]

The last inequality uses \(\|\operatorname{ad}_{p_I}\|\le2\|p_I\|_{\mathrm{op}}\). The norm of the many-body operator \(K(p)\) is not used.

For \(\lambda>0\), the real maps
\(R_\pm=(1\pm L/\lambda)/\sqrt2\) are contractions. Their unital completely positive Clifford maps act on quadratic currents by \(J(M)\mapsto J(R_\pm M R_\pm^{\mathsf T})\), so their difference acts as \(J(M)\mapsto J([L,M])/\lambda\). Kadison's inequality and the row triangle inequality consequently bound one commutator by \(2\lambda\) in row norm. Iterating, and using unitary conjugation at time \(t\), gives

\[
\boxed{
\sum_A\bigl(b_A^{(k)}(t)\bigr)^2
\preceq s(2\lambda)^{2k},\qquad k\ge0.
}
\tag{9}
\]

The statement is pointwise in momentum and also holds at \(\lambda=0\) by continuity. Thus it is a rank-independent estimate for the adjoint action on the entire row of currents.

Since \(C_A(h)=\int_0^h t b_A'(t)\,dt\), equation (9) implies

\[
\left\|\left(C_A(h)-\frac{h^2}{2}b_A'(0)\right)_A\right\|_{\mathrm{row}}
\le\frac43|h|^3\lambda^2\sqrt s.
\]

Similarly, using \(\|\int_0^h b(t)dt\|_{\mathrm{row}}\le|h|\sqrt s\),

\[
\left\|W_h+\frac{h^2}{2}S_0\right\|
\le4|h|^3\lambda s.
\]

For every density matrix \(\rho\) for which the displayed moments exist, the remainder in (6) therefore obeys

\[
\boxed{
|\operatorname{Tr}(\rho R_h)|
\le |h|^3\left[
\frac43\sqrt{s\,\langle y^2\rangle_\rho
\langle\lambda^4\rangle_\rho}
+4s\langle\lambda\rangle_\rho
\right].
}
\tag{10}
\]

Here \(y^2=\sum_Ay_A^2\). Equation (10) would have order \(|h|^3N^2\) if the state had \(\langle y^2\rangle=O(N^2)\) and \(\langle\lambda^4\rangle=O(1)\). A bound on total kinetic energy only gives \(\lambda^2\le36p^2/N\); it loses a power of rank at typical extensive kinetic energy.

The shift itself has a stronger matrix bound. The one-direction decomposition \(B_{Ia}=F^{(+)}_{Ia}-F^{(-)}_{Ia}\), together with the [fundamental-carrier current bound](half-casimir-charge.md#rank-linear-fusion-band), gives

\[
\left\|\sum_a t_a\otimes B_{Ia}\right\|\le9(N-1).
\]

Conjugation by \(U_t\) preserves this norm. Thus, as an operator on fundamental color tensored with the boson–fermion Hilbert space,

\[
\boxed{\|A_I(h)\|\le9|h|\sqrt N.}
\tag{11}
\]

This bounded shift does not by itself imply the required operator-norm moment estimates for the interacting Gibbs state or for displaced states.

## Quartic insertion

Set \(R_y^2=N^{-1}\sum_I\|y_I\|_{\mathrm{op}}^2\), a scalar function of the commuting coordinate variables. Direct differentiation of the quartic gives

\[
\|\nabla V(y)\|^2\le16R_y^2V(y),\qquad
[T,V]=-\sum_A b_A\partial_AV.
\]

Using (7) pointwise in the coordinates yields

\[
\boxed{|[T,V]|\le4\sqrt s\,(R_y^2V)^{1/2}.}
\tag{12}
\]

For the final term of (6), equation (12) must be applied in the states \(U_t^\dagger\rho U_t\). A bound \(\langle R_y^2V\rangle=O(N^2)\) in those states would provide the corresponding \(O(|h|^3N^2)\) expectation estimate. Total-energy control does not establish it. These conditional estimates also do not supply a sixth-order Taylor remainder in \(h\), which would be needed for a third-order remainder in \(g=h^2\).

## Curvature obstruction

There is a favorable exact current identity. Define \(Z_{Au}=\sum_v(M_A)_{uv}\psi_v\) and the positive operator block

\[
G_{AB}=\sum_u Z_{Au}Z_{Bu}.
\]

The CAR and \(\operatorname{Tr}(M_A^{\mathsf T}M_B)=32N\delta_{AB}\) give

\[
G_{AB}+G_{BA}=32N\delta_{AB},\qquad
[B_A,B_B]=G_{AB}-16N\delta_{AB}.
\]

Consequently, on the full tensor product of the coordinate index with fermion space,

\[
\boxed{\bigl([B_A,B_B]\bigr)_{A,B}\succeq-16N\,1.}
\tag{13}
\]

This controls entangled index–fermion vectors, not only product vectors. It gives a uniform normalized curvature bound at the origin of a linear current weight. It does not control that weight globally.

The [matrix-valued Brascamp–Lieb theorem of Cordero-Erausquin, Theorem 4 and Remark 5](https://arxiv.org/pdf/1801.04862#page=9), requires pointwise Nakano log-concavity. In its Hermitian formulation the normalized curvature in a single real direction is congruent to

\[
G^{-1/2}\left(G_{yy}-G_yG^{-1}G_y\right)G^{-1/2}.
\tag{14}
\]

For any finite Hermitian matrices \(A,B\), consider \(G(r,y)=e^{-rA-yB}\). Choose an eigenbasis \(A e_j=\alpha_j e_j\). Direct differentiation of the exponential gives the diagonal entry of (14) at \(y=0\):

\[
\boxed{
\sum_k |B_{jk}|^2\,
\frac{2\,[z_{kj}-\sinh z_{kj}]}{z_{kj}^2},
\qquad z_{kj}=r(\alpha_k-\alpha_j),
}
\tag{15}
\]

with the continuous value zero at \(z_{kj}=0\). For example, the two terms before subtraction are
\(2|B_{jk}|^2(e^{-z_{kj}}-1+z_{kj})/z_{kj}^2\) and
\(|B_{jk}|^2(e^{z_{kj}}+e^{-z_{kj}}-2)/z_{kj}^2\), respectively.

If \([A,B]\ne0\), select the largest \(A\)-eigenvalue in a nontrivial spectral component joined by the nonzero blocks of \(B\). Some vector in that eigenspace couples to a lower eigenvalue, and none couples to a higher eigenvalue outside the component. Every nonzero term in (15) is then positive for \(r>0\), and at least one grows exponentially in \(r\). Multiplying the metric by \(e^{-P(r,y)}\), for a scalar polynomial \(P\), subtracts only \(P_{yy}(r,0)\) from (14). It cannot remove this positive exponential growth.

The simplest explicit instance is

\[
G(x,y)=e^{-a(x^2+y^2)/2}e^{-h(x\sigma_z+y\sigma_x)}.
\]

At \((r,0)\), with \(z=hr\), the eigenvalues of its normalized \(yy\)-curvature are

\[
-a\ \pm\ h^2\frac{\sinh(2z)-2z}{2z^2}.
\tag{16}
\]

Thus the natural local matrix weight \(e^{-\tau(M+hF+h^2V)}\) cannot be globally Nakano log-concave at nonzero \(h\): the BFSS currents contain noncommuting pairs, while the scalar mass and quartic Hessians have only polynomial coordinate growth. This excludes the direct global application of that theorem. It does not exclude a localized argument, a different positive representation, or an interacting concentration theorem proved by another method.

## Remaining input

The operator approach now has two precise boundaries. The displacement can be estimated using one-particle matrix norms rather than the extensive many-body generator, but its actual interacting matrix-norm moments remain unproved. The direct global matrix-curvature route to those moments fails by (15), even though the origin bound (13) is rank uniform. Neither result is a rank-uniform interacting Taylor remainder, and neither extends the free-coefficient convergence to a positive-coupling BFSS pressure limit.
