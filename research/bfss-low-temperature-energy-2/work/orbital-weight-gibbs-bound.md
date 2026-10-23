# Orbital weight Gibbs bound

Status: an exact positive bound for the first transverse highest-weight moment in a localized actual Gibbs density, and an explicit rank-linear bound on the Hamiltonian change under a rank-one transverse rotation. The first estimate improves the elementary square-root Casimir bound at small angular energy, but it still has a \(\sqrt N\) loss at the known \(N^2\) kinetic-energy scale. The rotation estimate does not by itself give a physical Gibbs character estimate.

The [entry](../ENTRY.md) was reread in full. This is a focused complement to [mixed orbit bandwidth](mixed-orbit-bandwidth.md). The AI forum is closed and no partner unit is used.

## Sharp dominance estimate

Use \(C_2(\mathrm{ad})=2N\). For a dominant zero-sum weight \(\lambda\), set \(L=\|\lambda\|_\infty\). Then

\[
\boxed{
c(\lambda)=(\lambda,\lambda+2\rho)
\ge NL+\frac{N}{N-1}L^2.
}
\tag{1}
\]

If \(\lambda_1=L\), Cauchy–Schwarz on the other \(N-1\) coordinates gives \(\sum_i\lambda_i^2\ge NL^2/(N-1)\). Also

\[
2\rho\cdot\lambda
=\sum_{i<j}(\lambda_i-\lambda_j)
\ge\sum_{j>1}(\lambda_1-\lambda_j)=NL.
\]

If \(L=-\lambda_N\), apply the same argument to the dual dominant weight \((-\lambda_N,\ldots,-\lambda_1)\), whose Casimir is unchanged. Equality in (1) occurs for a multiple of the first or last fundamental weight, so its two coefficients cannot be improved on all dominant weights.

For the transverse orbital operators \(C_{\rm B}\) and \(\mathcal L_{\rm B}\) of the preceding note, joint isotypic calculus therefore gives

\[
\mathcal L_{\rm B}
\le h_N(C_{\rm B}),\qquad
h_N(c)=\frac{N-1}{2}
\left(\sqrt{1+\frac{4c}{N(N-1)}}-1\right).
\tag{2}
\]

The function \(h_N\) is increasing and concave.

## Localized actual density

Let \(\rho_{\beta,s}\) be the actual positive-mass physical Gibbs state. Let \(\chi\) be a real smooth gauge-invariant multiplier which also commutes with the transverse color action, and suppose its support lies in

\[
\mathcal A^2:=\left\|\sum_{r=2}^9X_r^2\right\|_{\rm op}\le A_*^2.
\]

For \(p_\chi=\operatorname{Tr}(\chi\rho_{\beta,s}\chi)>0\), define

\[
\rho_\chi=\frac{\chi\rho_{\beta,s}\chi}{p_\chi},\qquad
t_\chi=\operatorname{Tr}(\rho_\chi T_\perp).
\tag{3}
\]

This is the localized actual density; it is not replaced by a Gibbs state of a local comparison Hamiltonian. The kinetic expectation includes derivatives of \(\chi\). At fixed rank and positive mass, compact cutoffs are admissible by the [weighted Gibbs estimate](gibbs-inertia-transport.md).

For a color generator \(Z\), the transverse inertia satisfies

\[
\sum_{r=2}^9\|[X_r,Z]\|_{\rm HS}^2
\le4\mathcal A^2\|Z\|_{\rm HS}^2.
\]

Taking the norm of the resulting first-order orbital vector-field map gives the quadratic-form estimate

\[
\operatorname{Tr}(\rho_\chi C_{\rm B})
\le8NA_*^2t_\chi.
\tag{4}
\]

Applying scalar Jensen to the positive Casimir spectral measure of \(\rho_\chi\), followed by (2) and (4), proves

\[
\boxed{
\frac{\operatorname{Tr}(\rho_\chi\mathcal L_{\rm B})}{N}
\le\frac{N-1}{2N}
\left[
\sqrt{1+\frac{32A_*^2t_\chi}{N-1}}-1
\right].
}
\tag{5}
\]

No commutation between \(\rho_\chi\) and \(C_{\rm B}\) is needed. Additional nonnegative weights depending only on gauge-invariant functions of \(X_1\) can be included in \(\chi^2\), subject to the same domain conditions.

Equation (5) is a positive actual-state estimate. It is uniformly bounded if the localized kinetic expectation is \(O(N)\) and \(A_*\) is fixed. The established \(O(N^2)\) kinetic scale instead leaves an \(O(\sqrt N)\) bound. Thus (5) does not remove the first-weight moment from the mixed-current estimate or prove its required uniform mass integrability.

## Rank-one rotation cost

There is a separate estimate at the rank scale needed for a possible angular character argument. Let \(P=|u\rangle\langle u|\) be a rank-one color projector, \(U_\theta=e^{i\theta P}\), and

\[
d_\theta=|e^{i\theta}-1|\le2.
\]

Rotate the eight transverse matrices by \(X_r\mapsto U_\theta X_rU_\theta^\dagger\), leaving \(X_1\) and the fermions fixed. This orthogonal change of bosonic coordinates preserves the kinetic energy, scalar mass, and purely transverse quartic potential. The remaining changes are bounded pointwise on the tube

\[
\|X_1\|_{\rm op}\le a,\qquad \mathcal A\le A.
\]

For the mixed quartic potential \(V_{1\perp}=(N/2)\sum_{r>1}\|[X_1,X_r]\|_{\rm HS}^2\),

\[
\boxed{|\Delta V_{1\perp}|\le6N d_\theta a^2A^2.}
\tag{6}
\]

To prove this, move the rotation onto \(Y=U_\theta^\dagger X_1U_\theta\). Put \(S=\sum_{r>1}X_r^2\) and \(\Phi(B)=\sum_{r>1}X_rBX_r\). The unscaled squared-commutator sum is

\[
q(Y)=2\operatorname{Tr}(Y^2S)-2\operatorname{Tr}(Y\Phi(Y)).
\]

Rank one gives \(\|Y-X_1\|_1\le2d_\theta a\) and \(\|Y^2-X_1^2\|_1\le2d_\theta a^2\). Positivity of \(\Phi\) gives \(\|\Phi(Y)\|_{\rm op},\|\Phi(X_1)\|_{\rm op}\le aA^2\). The two differences in \(q\) are consequently bounded by \(4d_\theta a^2A^2\) and \(8d_\theta a^2A^2\), proving (6).

The one-direction Yukawa operator obeys

\[
\|F_r(B)\|
=8\sum_{i<j}|b_i-b_j|
\le8(N-1)\|B\|_1,
\tag{7}
\]

where \(b_i\) are the eigenvalues of the Hermitian matrix \(B\). Diagonalizing \(\Gamma^r\) and the color matrix gives the first equality from the sixteen real fermion species. The trace part of \(B\) acts trivially. For \(\delta X_r=U_\theta X_rU_\theta^\dagger-X_r\), the two nonzero singular values both equal \(d_\theta\|(1-P)X_ru\|\). Hence

\[
\sum_{r>1}\|\delta X_r\|_1
\le2d_\theta\sqrt8
\left(\sum_{r>1}\|(1-P)X_ru\|^2\right)^{1/2}
\le4\sqrt2\,d_\theta A.
\]

The full multiplication-potential change therefore satisfies

\[
\boxed{
\|\Delta(V+F+sW)\|
\le d_\theta\left[6Na^2A^2+32\sqrt2(N-1)A\right].
}
\tag{8}
\]

The tube is invariant under this coordinate rotation, so the same bound applies to the full Hamiltonian difference on the corresponding unconstrained Dirichlet space. This is an \(O(N)\) perturbation estimate, with every Yukawa term retained.

For comparison, put \(Z=P-I/N\) and \(v_{Z,r}=-i[Z,X_r]\), so \(G^{\rm B}(Z)=\sum_{r>1}v_{Z,r}\cdot P_r\) in the unit's generator convention. Here \(P_r\) is canonical momentum. Completing the square gives the exact form identity

\[
T_\perp-\eta G^{\rm B}(Z)
=\frac1{2N}\sum_{r>1}
\|P_r-N\eta v_{Z,r}\|^2
-\frac{N\eta^2}{2}\sum_{r>1}\|[Z,X_r]\|_{\rm HS}^2.
\tag{9}
\]

The negative last term has magnitude at most \(2N\eta^2A^2\) on the tube. The divergence of the rotation vector field is zero, so no ordering term is omitted.

Neither (8) nor (9) is a physical Gibbs character comparison: a fixed transverse rotation and \(G^{\rm B}(Z)\) do not preserve the singlet Hilbert space. Relative entropy of a rotated singlet density against the original singlet Gibbs density is generally infinite because of its changed support. An unconstrained scalar diamagnetic estimate also does not establish the same-trace comparison with the full fermionic potential. A comparison overcoming these issues would be additional input. The proved actual result here is (5), with its remaining rank loss stated above.
