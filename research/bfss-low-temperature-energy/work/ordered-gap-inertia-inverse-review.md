# Ordered-gap inertia inverse review

All twelve equations in [ordered-gap inertia inverse](ordered-gap-inertia-inverse.md), including the added fast Dirac-gap corollary, pass this independent mathematical review. A separated spectral interval in one spatial direction gives sharp, rank-independent completely bounded estimates for the joint rectangular inertia resolvent, its negative powers, and its heat semigroup. It also gives the fast fermion gap. No bound on the other spatial amplitudes or commutators is required.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. This review checks the finite-dimensional algebra and amplification argument directly. It does not infer an estimate for a mixed Riesz map, a normal projection, or a physical tube from an estimate for the inertia alone.

## Maximum principle

Let \(D_I Z=A_IZ-ZB_I\), \(G=\sum_I D_I^2\), and suppose \(A_1\ge(a+r/2)I\), \(B_1\le(a-r/2)I\). Normalize a nonzero rectangular matrix to \(\|Z\|_{\rm op}=1\), and choose top singular vectors with \(Zv=u\) and \(Z^*u=v\). For any Hermitian pair \(A,B\), direct multiplication gives

\[
\begin{aligned}
\operatorname{Re}\langle u,(A^2Z-2AZB+ZB^2)v\rangle
&=\|Au\|^2+\|Bv\|^2
-2\operatorname{Re}\langle Au,ZBv\rangle\\
&\ge(\|Au\|-\|Bv\|)^2\ge0.
\end{aligned}
\tag{1}
\]

The identities in the first line use both singular-vector equations. The inequality only uses that \(Z\) is a contraction. In particular every unordered direction is nonnegative at the *same* chosen pair; selecting a different pair for each direction would not suffice.

For the ordered direction put \(P=A_1-(a+r/2)I\ge0\), \(Q=(a-r/2)I-B_1\ge0\). Since \(D_1=rI+L_P+R_Q\), the stronger calculation is

\[
\begin{aligned}
\operatorname{Re}\langle u,D_1^2Zv\rangle
={}&r^2+2r\bigl(\langle u,Pu\rangle+\langle v,Qv\rangle\bigr)\\
&+\|Pu\|^2+\|Qv\|^2
+2\operatorname{Re}\langle Pu,ZQv\rangle\\
\ge{}&r^2+2r\bigl(\langle u,Pu\rangle+\langle v,Qv\rangle\bigr)
+(\|Pu\|-\|Qv\|)^2\ge r^2.
\end{aligned}
\tag{2}
\]

Thus the potentially negative last cross term is controlled without an amplitude estimate. This verifies the main point of source (5)–(6), including the plus sign in the ordered cross term.

For arbitrary \(Z\), restore its norm and use \(\langle u,Zv\rangle=\|Z\|_{\rm op}\). For every complex \(z\) with nonnegative real part,

\[
\|(G+zI)Z\|_{\rm op}
\ge\operatorname{Re}\langle u,(G+zI)Zv\rangle
\ge(r^2+\operatorname{Re}z)\|Z\|_{\rm op}.
\tag{3}
\]

The finite-dimensional domain and range of \(G+zI\) coincide. Its injectivity therefore gives invertibility and the claimed ordinary resolvent norm bound. This proof does not assume that the rectangular linear map is positive in any matrix ordering.

## Amplification

At matrix level \(k\), the amplified map is the same sum of squared left-right differences with coefficients \(I_k\otimes A_I\) and \(I_k\otimes B_I\), after a tensor-factor identification. Their ordered gap remains \(r\). Equations (1)–(3) apply to every \(kp\times kq\) matrix with the same constant, so

\[
\sup_{k\ge1}
\|\operatorname{id}_{M_k}\otimes(G+zI)^{-1}\|_{{\rm op}\to{\rm op}}
\le(r^2+\operatorname{Re}z)^{-1}.
\tag{4}
\]

Amplification commutes with inversion because it is a finite-dimensional algebra homomorphism. This checks the completely bounded claim on the rectangular operator space, rather than merely on the unamplified Hilbert–Schmidt space.

## Functional calculus

Every \(D_I\) is self-adjoint for the rectangular Hilbert–Schmidt inner product. The ordered interval implies \(D_1\ge rI\), and therefore \(G\ge D_1^2\ge r^2I\) in that Hilbert space. The source consequently uses a well-defined positive spectral functional calculus.

For \(0<\alpha<1\), the scalar spectral identity and the resolvent bound give, at every amplification,

\[
\begin{aligned}
G^{-\alpha}
&=\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty t^{-\alpha}(G+tI)^{-1}\,dt,\\
\|G^{-\alpha}\|_{\rm cb}
&\le\frac{\sin(\pi\alpha)}{\pi}
\int_0^\infty\frac{t^{-\alpha}}{r^2+t}\,dt
=r^{-2\alpha}.
\end{aligned}
\tag{5}
\]

The integral converges at zero because \(\alpha<1\), and at infinity because \(\alpha>0\). Its scalar majorant is uniform in the amplification. No interchange of an uncontrolled supremum and a limit is needed. Integer powers follow from submultiplicativity of the completely bounded norm, and multiplying an integer power by a fractional one proves the estimate for every \(\alpha\ge0\), including the identity at zero.

For the heat semigroup, use the positive real resolvent parameter at each matrix level:

\[
\|(I+tG/j)^{-j}\|_{{\rm op}\to{\rm op}}
\le(1+tr^2/j)^{-j}
\longrightarrow e^{-tr^2}.
\tag{6}
\]

The finite-dimensional exponential formula converges in operator norm at every fixed amplification. Its limit is the amplified \(e^{-tG}\), so taking the supremum afterward proves the stated completely bounded semigroup estimate. Uniform convergence in the amplification is not needed. The case \(t=0\) is the identity map.

## Fast Dirac gap

The amended source was reread in full. Its new equation (11) has a direct Hilbert-space proof independent of the inertia functional calculus. Let \(J=\Gamma^1\otimes I\), so \(J\) is a self-adjoint unitary. Self-adjointness of \(\mathscr D=\sum_I\Gamma^I\otimes D_I\) and the Clifford anticommutator give

\[
\operatorname{Re}\langle J\psi,\mathscr D\psi\rangle
=\frac12\langle\psi,(J\mathscr D+\mathscr DJ)\psi\rangle
=\langle\psi,(I\otimes D_1)\psi\rangle
\ge r\|\psi\|^2.
\tag{7}
\]

Cauchy–Schwarz and \(\|J\psi\|=\|\psi\|\) imply \(\|\mathscr D\psi\|\ge r\|\psi\|\), hence \(\mathscr D^2\ge r^2I\) and \(|\mathscr D|\ge rI\). No commutator term was estimated or omitted: anticommuting with \(J\) cancels every other spatial direction before any square is taken. On the reversed rectangular orientation, \(D_1\le-rI\) and the identical argument uses \(-J\). Thus both orientations of the adjoint cross space have the stated gap. The norm in this argument is the spinor Hilbert–Schmidt norm; this does not assert a mixed Riesz estimate in matrix operator norm.

## Sharpness and scope

For scalar centers \(A_1=(a+r/2)I\), \(B_1=(a-r/2)I\), with all other directions zero, one has \(G=r^2I\) and \(\mathscr D=r\Gamma^1\otimes I\). This saturates the inverse, power, semigroup, and Dirac-gap estimates, and the real-positive resolvent bound. Thus the constants cannot be decreased.

An orthogonal rotation in the real spatial index leaves \(\sum_I D_I^2\) unchanged, even when the \(D_I\) do not commute: the cross coefficients cancel by orthogonality. The same result therefore holds for separated spectra in any one real unit spatial projection.

The final limitation in source (12) is necessary to the interpretation. The functional-calculus proof supplies no norm bound for a factor \(D_I\) placed before or after a function of \(G\), and Hilbert–Schmidt self-adjointness does not move such a factor through an operator-norm estimate. The separate Dirac gap does not imply any such bound either. Normal-projection operator norms, their moving derivatives, coordinate injectivity, and physical heat counting remain separate questions. The source also correctly avoids identifying matrix operator norms with Schatten-\(4\) norms. All mathematical claims made in the source pass; no global thermal conclusion is obtained here.
