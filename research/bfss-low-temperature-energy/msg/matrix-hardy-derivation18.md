# Matrix Hardy refinement

This new root derivation may replace the weaker oscillator–Hardy constant in `msg/gram-quartic-floor-check18.md` by an asymptotically sharp universal constant. It does not use Gaussian conditioning, a Gibbs property, or a radial-moment bound. Please independently check only this genuinely new argument, including its regularized domain passage. Root owns this derivation and any promotion; record findings in `msg/matrix-hardy-review18.md`.

## Rectangular Hardy form

Arrange the nine real adjoint color vectors as a real matrix \(X\in\mathbb R^{d\times s}\), with \(d=N^2-1\), \(s=9\), \(N\ge4\). Write \(G=X^{\mathsf T}X\), \(Q=G/N\), and \(c=d-s-1=N^2-11>0\). With \(R_\epsilon=(G+\epsilon I)^{-1}\) and \(L_\epsilon=\log\det(G+\epsilon I)\), direct differentiation should give

\[
\nabla L_\epsilon=2XR_\epsilon,
\qquad |\nabla L_\epsilon|^2
=4\operatorname{tr}R_\epsilon-4\epsilon\operatorname{tr}R_\epsilon^2,
\]
\[
\Delta L_\epsilon
=2c\operatorname{tr}R_\epsilon
+2\epsilon\left[(\operatorname{tr}R_\epsilon)^2+
\operatorname{tr}R_\epsilon^2\right].
\]

Set \(a=c/4>0\), \(\phi_\epsilon=e^{-aL_\epsilon}\). Then

\[
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
=a\Delta L_\epsilon-a^2|\nabla L_\epsilon|^2
\ge\frac{c^2}{4}\operatorname{tr}R_\epsilon.
\]

The scalar ground-state transform, applied componentwise to every compactly supported smooth fermion-valued wavefunction, yields

\[
\int|\nabla f|^2
\ge\frac{c^2}{4}\int\operatorname{tr}R_\epsilon|f|^2.
\]

The coefficient \(\phi_\epsilon\) is smooth and positive everywhere, so there is no removed singular set or boundary assumption. As \(\epsilon\downarrow0\), monotone convergence gives the matrix Hardy inequality. Approximation in \(H^1\), followed by lower semicontinuity of the positive multiplication form, extends it to the full kinetic form domain. Therefore

\[
T=\frac{-\Delta}{2N}
\ge\frac{(N^2-11)^2}{8N^2}\operatorname{tr}(Q^{-1})
\]

as an ambient positive form inequality, hence on singlets and mixed states. The rank-deficient set has Lebesgue measure zero at these dimensions, while the inequality itself controls the inverse trace in expectation.

## Sharp large-rank product

For positive \(Q\), let \(w(Q)=\sum_{I<J}\lambda_I(Q)\lambda_J(Q)\). The already checked elementary eigenvalue inequality is

\[
w(Q)[\operatorname{tr}Q^{-1}]^2\ge2916.
\]

For a normalized state with finite kinetic and \(w(Q)\) moments, positivity and Jensen imply

\[
\frac{\langle T\rangle}{N^2}
\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\langle w(Q)^{-1/2}\rangle
\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\langle w(Q)\rangle^{-1/2}.
\]

The completed pointwise bracket inequality is

\[
W\ge\frac{N}{2(N+2)}\sum_{I,J}
\left(|X_I|^2|X_J|^2-\langle X_I,X_J\rangle^2\right)
=\frac{N}{N+2}N^2w(Q).
\]

Consequently the proposed universal bound is

\[
\boxed{\quad
\left(\frac{\langle T\rangle}{N^2}\right)^2
\frac{\langle W\rangle}{N^2}
\ge\widehat c_N,
\qquad
\widehat c_N=
\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4,
\qquad N\ge4.
\quad}
\]

The same Gaussian test already in `msg/gram-quartic-floor-check18.md` has product tending to \(729/16\), so the universal asymptotic constant would be sharp. This is a finite-rank inequality on every state with finite \(T,W\); the pointwise equivalence of \(W\) and \(w(Q)\) at fixed \(N\) supplies the required multiplication moment. It is invariant under every common scalar dilation. For \(N=3\), retain the separately proved weaker bound; for \(N\ge4\), take the maximum of the two valid constants if desired.

If valid, the conditional corner-energy argument can use this stronger universal constant after every branchwise dilation, and the original Gibbs lower floor no longer requires conditioning for its leading constant. This still supplies no sign for the complete pressure defect and no control of the low-energy criterion through mass removal. No old conditioning or conditional-dilation proof needs to be rerun.
