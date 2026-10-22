# Quantum transport by the nearest commuting flow

The coordinate half-density map for the nearest commuting flow preserves the spectrum of a density matrix, hence its von Neumann entropy. Its kinetic energy contains a Jacobian connection. A lower bound on the derivative of the coordinate map does not control that connection.

For the actual \(SU(2)\) nearest commuting projection, the unregularized anisotropic flow with \(t>u\) sends the positive-mass Gibbs density to a state of infinite kinetic energy. The obstruction occurs at the boundary of its proper image: transported smooth wavefunctions vanish there only as the square root of distance. Thus this is a concrete obstruction to applying the quantum Gibbs variational principle to that flow without additional regularization and a controlled kinetic cost.

## Conditional quantum comparison

Let \(D=9(N^2-1)\), let \(C(X)\) be the nearest commuting field, and put
\[
E(X)=X-C(X),\qquad
S(X)=tC(X)+uE(X)=uX+(t-u)C(X),
\qquad t\ge u>0.
\tag{1}
\]
The [projection note](nearest-commuting-projection.md) gives \(C=\nabla\Phi\) almost everywhere for a convex scalar \(\Phi\). On a smooth regular branch,
\[
A(X)=DS(X)=uI+(t-u)DC(X)\ge uI,\qquad
J(X)=\det A(X)>0.
\tag{2}
\]

Suppose \(S\) is almost everywhere injective and its change-of-variables formula holds on a full-measure regular set, with image \(\Omega\). Define
\[
(U\psi)(S(X))=J(X)^{-1/2}\psi(X),\qquad
U\psi=0\ \text{outside }\Omega.
\tag{3}
\]
Then \(U^\dagger U=1\), although \(UU^\dagger\) need not be the identity. Gauge equivariance of \(S\) and invariance of \(J\) make \(U\) intertwine the physical gauge action. It therefore restricts to an isometry on the singlet Hilbert space.

For a density matrix \(\rho\), the state
\(\rho'=U\rho U^\dagger\)
has precisely the same nonzero eigenvalues. Consequently,
\[
\boxed{S_{\rm vN}(\rho')=S_{\rm vN}(\rho).}
\tag{4}
\]
There is no additional \(\mathbb E\log J\) in (4). Such a term concerns the differential entropy of a classical position density, not the quantum entropy used in the Gibbs variational principle.

Let \(\rho=e^{-\beta H}/Z_H\) be the actual Gibbs density. For another target Hamiltonian \(\widetilde H\), assume that \(U\rho U^\dagger\) has finite target form energy, and that the displayed entropies and traces are finite. Then
\[
\boxed{
D(U\rho U^\dagger\|\rho_{\widetilde H})
=
\beta\left[\operatorname{Tr}(\rho\,U^\dagger\widetilde H U)
-\operatorname{Tr}(\rho H)\right]
+\log Z_{\widetilde H}-\log Z_H.}
\tag{5}
\]
Here the pulled-back energy is interpreted by quadratic forms. Since relative entropy is nonnegative,
\[
\log Z_{\widetilde H}-\log Z_H
\ge-\beta\left\langle U^\dagger\widetilde H U-H\right\rangle_\rho.
\tag{6}
\]
The finite-energy assumption is essential. Equation (6) supplies no useful pressure bound if the transported kinetic energy is infinite.

## Exact kinetic form

For a smooth branch, set
\[
b=\nabla_X\log J.
\]
The chain rule gives
\[
\nabla_y(U\psi)(S(X))
=J(X)^{-1/2}A(X)^{-{\mathsf T}}
\left(\nabla_X\psi-\frac12b\psi\right).
\]
Provided the zero extension in (3) belongs to the kinetic form domain,
\[
\boxed{
q_T[U\psi]
=\frac1{2N}\int
\left|A^{-{\mathsf T}}
\left(\nabla\psi-\frac12b\psi\right)\right|^2\,dX.}
\tag{7}
\]
For a proper image, this condition includes the boundary behavior at \(\partial\Omega\). A branchwise chain rule alone does not prove that the zero extension is in \(H^1\).

For every \(\eta>0\), (2) and (7) imply the useful sufficient bound
\[
\boxed{
q_T[U\psi]
\le\frac{1+\eta}{u^2}q_T[\psi]
+\frac{1+\eta^{-1}}{8N}
\int|A^{-{\mathsf T}}\nabla\log J|^2|\psi|^2\,dX.}
\tag{8}
\]
After summing over the actual Gibbs spectral decomposition, the last integral is the corresponding actual position expectation. Thus a controlled transport comparison needs boundary admissibility and a bound on
\[
\left\langle|A^{-{\mathsf T}}\nabla\log J|^2\right\rangle_\rho.
\tag{9}
\]
An almost-everywhere positive Hessian, an integrable divergence, or the inverse bound \(\|A^{-1}\|\le1/u\) does not itself supply (9).

## Actual \(SU(2)\) nearest projection

At \(N=2\), write the nine matrices in the orthonormal Pauli basis. Their coefficient array is a real \(9\times3\) matrix \(M\), with its Frobenius metric. The tuple commutes exactly when \(M\) has rank at most one. Thus nearest commuting projection is exactly the best rank-one approximation.

On the regular set with singular values
\[
\sigma_1>\sigma_2>\sigma_3>0,
\]
the map (1) leaves the singular frames unchanged and acts by
\[
(\sigma_1,\sigma_2,\sigma_3)
\longmapsto(t\sigma_1,u\sigma_2,u\sigma_3).
\tag{10}
\]
For \(t>u\), its regular image is the proper open region
\[
\Omega=\{Y:\sigma_1(Y)>(t/u)\sigma_2(Y)\},
\tag{11}
\]
up to irrelevant lower-dimensional strata.

The Jacobian is exactly
\[
\boxed{
J(M)=t^7u^{16}
\prod_{j=2}^3
\frac{t^2\sigma_1^2-u^2\sigma_j^2}
{\sigma_1^2-\sigma_j^2}.}
\tag{12}
\]
For a direct derivation, at a diagonal singular frame the derivative of the rank-one projection has eigenvalue one in seven directions and zero in sixteen directions. For each \(j=2,3\), its remaining two eigenvalues are
\[
\frac{\sigma_1}{\sigma_1-\sigma_j},
\qquad
\frac{\sigma_1}{\sigma_1+\sigma_j}.
\]
Consequently the two corresponding eigenvalues of \(DS\) are
\[
\frac{t\sigma_1-u\sigma_j}{\sigma_1-\sigma_j},
\qquad
\frac{t\sigma_1+u\sigma_j}{\sigma_1+\sigma_j}.
\]
Their product, together with the seven factors \(t\) and sixteen factors \(u\), gives (12). At \(t=u\), it correctly reduces to the uniform-dilation determinant \(u^{27}\).

## Image-boundary singularity

Approach a cut point with
\[
\sigma_1=\sigma_2=a>\sigma_3=b>0.
\]
On a compact patch around this point, for \(t>u\),
\[
J(M)\asymp(\sigma_1-\sigma_2)^{-1}.
\tag{13}
\]
The corresponding output boundary has distinct singular values
\((ta,ua,ub)\), so its singular frames are smooth. A defining coordinate for that boundary is
\[
d(Y)=\sigma_1(Y)-(t/u)\sigma_2(Y)
=t(\sigma_1(M)-\sigma_2(M)).
\tag{14}
\]
Its gradient is nonzero there.

The input tie of two real singular values has codimension two: it is the repeated-eigenvalue stratum of the real symmetric Gram matrix. At that tie the nearest rank-one direction can rotate through a one-dimensional projective circle. Resolving that extra direction under the anisotropic map produces the codimension-one output boundary in (14). Thus an input null set does not make the output boundary harmless for kinetic energy.

The inverse map, expressed in the output singular frame by dividing the first singular value by \(t\) and the other two by \(u\), extends smoothly to this boundary patch. Therefore, if a smooth wavefunction \(\psi\) is nonzero at the associated input cut point, (3) and (12) give
\[
(U\psi)(Y)=d(Y)^{1/2}h(Y),
\tag{15}
\]
where \(h\) extends smoothly to the boundary and is nonzero there. Its normal derivative has size \(d^{-1/2}\). On a smaller patch where \(|h|\) is bounded below,
\[
\int_{\Omega}|\nabla(U\psi)|^2\,dY
\ \ge\ c\int_0^\epsilon\frac{dd}{d}
=\infty.
\tag{16}
\]
The transformed function has zero boundary value, but that alone is insufficient for finite kinetic energy. The square-root vanishing is exactly too weak.

This failure is caused by the actual nearest commuting projection. It is not an example involving an unrelated coordinate map.

## Consequence for the actual Gibbs state

For the stipulated \(SU(2)\) BFSS Hamiltonian at any \(\beta,s>0\), physical eigenfunctions are smooth and the positive-mass resolvent is compact. At a regular full-rank cut point of the kind above, at least one physical eigenfunction is nonzero.

One way to see the last assertion is to choose a smooth compactly supported gauge-invariant scalar function nonzero at that point and multiply it by a fixed color-singlet fermion vector. Such a vector exists by pairing the sixteen real spinor components into eight complex adjoint fermions and taking their gauge-invariant Fock vacuum. This gives a physical smooth core vector nonzero at the point. Its spectral partial sums converge locally in sufficiently high Sobolev norm, hence pointwise, by elliptic regularity applied to powers of the Hamiltonian. If every eigenfunction vanished at the point, the core vector would also vanish there, a contradiction.

Every positive-temperature Gibbs weight of that eigenfunction is strictly positive. Equation (16) therefore proves
\[
\boxed{
\operatorname{Tr}(U\rho_{2,\beta,s}U^\dagger T)=\infty
\qquad(t>u>0,\ \beta,s>0).}
\tag{17}
\]
The nearest-point orthogonality gives
\[
|S(X)|^2=t^2|C(X)|^2+u^2|E(X)|^2\le t^2|X|^2.
\]
Thus the original finite polynomial Gibbs moments still control the transported multiplication potential and Yukawa expectations. Those finite terms cannot cancel the infinite kinetic contribution in (17). The transported state fails the finite-energy hypothesis of (5).

The case \(t=u\) is an ordinary global dilation: \(J\) is constant, the image is the whole space, and (7) has no Jacobian connection. The obstruction is specific to anisotropic nearest-flow transport.

For a smooth convex convolution \(\Phi_\delta\), the map \(S_\delta(X)=uX+(t-u)\nabla\Phi_\delta(X)\) has derivative bounded below by \(uI\); its strong monotonicity and properness give a global smooth diffeomorphism. This removes the proper-image boundary, but \(\nabla\Phi_\delta\) need not be commuting valued. Such a modification must therefore control its actual Jacobian-connection energy while tracking the loss of exact nearest-flow potential scaling. No uniform bound or rate as \(\delta\downarrow0\) is established here. The projection contact and combined hypervirial estimates already available do not provide that control. No pressure inequality for the unregularized anisotropic flow follows by adding a classical Jacobian entropy term.
