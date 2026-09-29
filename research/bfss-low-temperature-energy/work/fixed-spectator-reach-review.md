# Fixed spectator reach review

The 17-equation [Fixed spectator reach](fixed-spectator-reach.md) passes independent review. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The new chord estimate has constant \(12/\sqrt{\min(c,g)}\), with no spectator-norm term. Its geometric consequences use the embedded-base result already checked in [Fixed spectator tube review](fixed-spectator-tube-review.md). The conditional scale calculation does not establish the physical energy of a normal screening state.

## Global chord

Write \(h=\min(c,g)\). Only a scalar phase on the spectator columns of the competitor unitary is needed; it makes \(\tau=q^{-1}\operatorname{Tr}T\) real and nonnegative while leaving \(U(A'\oplus B)U^*\) unchanged. The two relevant blocks of \(W=DU-U(A'\oplus B)\) give

\[
Q=\|W\|_{\rm HS}^2\ge cs+gv\ge h(s+v).
\]

This uses only the original corner–spectator gap and the fixed spectator adjoint gap. The competitor need not have a gap or bounded norm.

For \(N=U^*E_B-E_B\), unitarity gives the particularly direct identity

\[
\|N\|_{\rm HS}^2
=s+\|T-1\|_{\rm HS}^2
=2q(1-\tau)
\le2q(1-\tau^2)
=2(s+v)\le2Q/h.
\]

There is no missing cross-block factor: \(s=\|U_{AB}\|_{\rm HS}^2=\|U_{BA}\|_{\rm HS}^2\).

Normality under internal corner variations implies \(Y_{AA,I}=y_I1_n\). Subtracting \(y_I1_M\) preserves the pairing with the traceless chord. With

\[
R_I=Y_{AB,I},\qquad Z_I=Y_{BB,I}-y_I1_q,\qquad
C_I=\begin{pmatrix}2R_I\\Z_I\end{pmatrix},
\]

the full real pairing is exactly the spectator-column pairing

\[
\langle Y,D'-D\rangle
=\operatorname{Re}\sum_I
\operatorname{Tr}\bigl(C_I^*(D'_I-D_I)E_B\bigr).
\]

The factor two accounts for the conjugate pair of off-block terms. Moreover \(\|C_I\|_{\rm op}\le2\sqrt2\,a(Y)\), because \(\|R_I\|_{\rm op}\le a(Y)\) and \(\|Z_I\|_{\rm op}\le2a(Y)\).

The linear column term vanishes as a complex number, not merely after taking its real part:

\[
\begin{aligned}
\sum_I\operatorname{Tr}(C_I^*W_IE_B)
={}&2\operatorname{Tr}\left[
\left(\sum_I(A_IR_I-R_IB_I)\right)^*U_{AB}\right]\\
&+\operatorname{Tr}\left[\left(\sum_I[Z_I,B_I]\right)T\right]
=0.
\end{aligned}
\]

Both zero sums are separate blocks of the orbit-normality equation. Since \((D'-D)E_B=-WE_B-WN\), only the quadratic remainder survives. Rectangular Schatten Hölder is valid in the form

\[
|\operatorname{Tr}(C_I^*W_IN)|
\le\|C_I\|_{\rm op}\|W_I\|_{\rm HS}\|N\|_{\rm HS}.
\]

For example, this follows by pairing \(W_I\) with \(NC_I^*\), whose Hilbert–Schmidt norm is at most \(\|N\|_{\rm HS}\|C_I\|_{\rm op}\). Summing the nine spatial terms gives

\[
|\langle Y,D'-D\rangle|
\le2\sqrt2\,a(Y)\sqrt{2Q/h}\,3\sqrt Q
=\frac{12a(Y)}{\sqrt h}Q.
\]

This verifies the constant, the complex cancellations, and the absence of a corner-displacement or spectator-norm estimate.

## Local shape

There is also a stronger local shape estimate than the one obtained by differentiating the global chord:

\[
\boxed{\quad
\|S_Y\|_{\rm op}\le\frac{4\sqrt3\,a(Y)}{\sqrt{\min(c,g)}}.
\quad}
\]

To verify it, represent a tangent vector as \(\xi=H+V\), where \(H=\delta A\oplus0\), \(V=[K,D]\), and \(K\) is anti-Hermitian with zero \(AA\) block and traceless \(BB\) block. These are complementary tangent representatives. The tuple \(V\) has only cross and spectator blocks, so \(H\perp V\).

Put \(v=\|V\|_{\rm HS}\) and \(t=\|H\|_{\rm HS}\). The cross contribution to \(\|K\|_{\rm HS}^2\) is \(2\|K_{AB}\|_{\rm HS}^2\), and its contribution to \(\|V\|_{\rm HS}^2\) is \(2\|L_{A,B}K_{AB}\|_{\rm HS}^2\). The spectator contribution is controlled by \(g\). Thus \(\|K\|_{\rm HS}\le v/\sqrt h\), with no normalization loss.

The curve \(e^{sK}(D+sH)e^{-sK}\) lies in the base locally and has acceleration \([K,V]+2[K,H]\). Consequently

\[
\begin{aligned}
|\langle Y,\mathrm{II}(\xi,\xi)\rangle|
&=|\langle [Y,K],V+2H\rangle|\\
&\le6a(Y)\|K\|_{\rm HS}\sqrt{v^2+4t^2}\\
&\le\frac{4\sqrt3\,a(Y)}{\sqrt h}(v^2+t^2).
\end{aligned}
\]

Here the tuple commutator norm is bounded by \(2\sqrt9\,a(Y)\|K\|_{\rm HS}\). The final scalar optimization is exact:

\[
v^2(v^2+4t^2)\le\frac43(v^2+t^2)^2,
\]

whose difference is \((v^2-2t^2)^2/3\). The constant \(4\sqrt3\) is the optimized constant from these inequalities; no claim of globally optimal curvature constant is needed. The source's weaker local consequence \(24a(Y)/\sqrt h\) remains valid.

## Geometric and scale consequence

Squared-distance expansion yields the coefficient \(1-24a(Y)/\sqrt h\). Therefore nearest-point uniqueness holds for \(a(Y)<\sqrt h/24\), and the stated cone \(a(Y)<\sqrt h/48\) has coefficient greater than one half. Comparing two points with the same closed competitor set gives the global two-Lipschitz projection. The shape bound and the earlier embeddedness argument then give a smooth injective normal map onto an open gauge-invariant image.

The exact Hilbert-space isometry is on this restricted cone, with the induced base measure and normal Jacobian. The base determinant, full residual \(U(n)\times U(1)\) equivariance, complete fermion space, and separate Hamiltonian form-domain requirements remain necessary. Positivity of a Jacobian is not a bound on its derivatives.

For available translated gaps \(g\asymp\Lambda^2\) and \(c\asymp\Lambda^2\zeta\), the guaranteed width is proportional to \(\Lambda\sqrt\zeta\). The two conditional costs \(\Lambda^{-2}\) and \(\zeta\Lambda^4\) both have size \(\zeta^{1/3}\) at \(\Lambda=\zeta^{-1/6}\). This algebra is correct. It does not establish a charged state in the eight-complex-direction cross normal fiber, the energy cost of imposing that normal constraint, or bounds on the interacting Hamiltonian after the singlet isometry.

## Numerical check

A separate NumPy calculation used seed \(130930\) and 48 random backgrounds across \((n,q)=(1,2),(2,2),(3,2),(2,3)\). Normal vectors were obtained by orthogonal projection against the full tangent basis. Competitor corner scales ranged between \(10^{-3}\) and \(10^3\), and the competitor unitary was phase-aligned only on its spectator columns.

The maximum relative residual in the exact complex linear cancellation was \(4.1\times10^{-16}\); the chord remainder identity had residual \(1.2\times10^{-14}\). The independently constructed real cross Gram matrix reproduced the complex squared gap within \(2.7\times10^{-15}\). The sampled dimensionless global and local ratios were below \(0.317\) and \(0.897\), respectively, against the proved constants \(12\) and \(4\sqrt3\). These are implementation and normalization checks; the algebra above proves the bounds.
