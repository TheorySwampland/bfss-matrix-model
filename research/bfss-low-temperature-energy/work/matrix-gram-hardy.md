# Matrix Gram Hardy bound

A regularized determinant ground-state transform gives a matrix Hardy inequality on the complete ambient kinetic form domain. It yields an asymptotically sharp, dilation-invariant product bound between kinetic energy and the bracket quartic. The state need not be Gibbs or gauge invariant, and no radial-moment assumption or Gaussian conditioning is needed. All fifteen numbered displays and the complete domain argument passed the [independent review](matrix-gram-hardy-review.md).

The [problem](../input/problem.md) fixes the physical normalization. The bracket quartic below is the retained multiplication operator in the existing rank comparison; its elementary pointwise commutator estimate is also recorded in the [Gram-floor audit](../msg/gram-quartic-floor-check18.md). The new derivation is in [matrix Hardy refinement](../msg/matrix-hardy-derivation18.md). This result does not control the signed Yukawa energy or the complete rank free-entropy defect.

## Regularized rectangular form

Let \(X\in\mathbb R^{d\times s}\), with \(d>s+1\), and let the Laplacian and gradient act on all its real entries. Set

\[
G=X^{\mathsf T}X,\qquad c=d-s-1>0,\qquad
R_\epsilon=(G+\epsilon I_s)^{-1},\qquad
L_\epsilon=\log\det(G+\epsilon I_s),\quad \epsilon>0.
\tag{1}
\]

Matrix differentiation gives

\[
\nabla L_\epsilon=2XR_\epsilon,\qquad
|\nabla L_\epsilon|^2
=4\operatorname{tr}(GR_\epsilon^2)
=4\operatorname{tr}R_\epsilon-4\epsilon\operatorname{tr}R_\epsilon^2.
\tag{2}
\]

To take the divergence, use \(\partial R=-R(\partial G)R\). The three contractions in \(\Delta L\) are

\[
\begin{aligned}
\Delta L_\epsilon
&=2d\operatorname{tr}R_\epsilon
-2\operatorname{tr}(GR_\epsilon)\operatorname{tr}R_\epsilon
-2\operatorname{tr}(GR_\epsilon^2)\\
&=2c\operatorname{tr}R_\epsilon
+2\epsilon\left[(\operatorname{tr}R_\epsilon)^2+
\operatorname{tr}R_\epsilon^2\right].
\end{aligned}
\tag{3}
\]

Here \(\operatorname{tr}(GR_\epsilon)=s-\epsilon\operatorname{tr}R_\epsilon\). Define \(a=c/4\) and \(\phi_\epsilon=e^{-aL_\epsilon}\). This function is smooth and strictly positive everywhere. Equations (2)–(3) imply

\[
\begin{aligned}
-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}
&=a\Delta L_\epsilon-a^2|\nabla L_\epsilon|^2\\
&=\frac{c^2}{4}\operatorname{tr}R_\epsilon
+2a\epsilon(\operatorname{tr}R_\epsilon)^2
+(2a+4a^2)\epsilon\operatorname{tr}R_\epsilon^2\\
&\ge\frac{c^2}{4}\operatorname{tr}R_\epsilon.
\end{aligned}
\tag{4}
\]

For every compactly supported smooth function with values in any finite Hilbert space, the scalar ground-state identity holds componentwise:

\[
\int|\nabla f|^2
=\int\phi_\epsilon^2\left|\nabla(f/\phi_\epsilon)\right|^2
+\int\left(-\frac{\Delta\phi_\epsilon}{\phi_\epsilon}\right)|f|^2
\ge\frac{c^2}{4}\int\operatorname{tr}R_\epsilon|f|^2.
\tag{5}
\]

There is no singular set removed from this integration by parts. Letting \(\epsilon\downarrow0\) by monotone convergence, then using approximation in \(H^1\) and lower semicontinuity of the positive multiplication form, gives

\[
\boxed{\quad
-\Delta_X\ge\frac{(d-s-1)^2}{4}
\operatorname{tr}\bigl[(X^{\mathsf T}X)^{-1}\bigr]
\quad}
\tag{6}
\]

on the full kinetic form domain. The rank-deficient set has Lebesgue measure zero; its assigned multiplication value is immaterial. In particular, every vector of finite kinetic form has finite expectation of the inverse trace. The proof applies to arbitrary finite fermion factors and to mixed states by nonnegative spectral summation.

## Physical Gram product

Now take \(s=9\), \(d=N^2-1\), and \(N\ge4\). The columns of \(X\) are the real coordinates of the nine traceless Hermitian physical matrices in the basis of the problem. Define

\[
Q_{IJ}=\frac1N\operatorname{Tr}(X_I X_J),\qquad
w(Q)=\frac12\left[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)\right].
\tag{7}
\]

Here \(\operatorname{Tr}\) is the physical color trace, whereas \(\operatorname{tr}\) in (7) is the nine-dimensional flavor trace. Since \(G=NQ\), equation (6) becomes

\[
\boxed{\quad
T_N=\frac{-\Delta_X}{2N}
\ge\frac{(N^2-11)^2}{8N^2}\operatorname{tr}(Q^{-1}).
\quad}
\tag{8}
\]

For positive eigenvalues \(z_1,\ldots,z_9\) of \(Q\), set \(S=\sum_i z_i^{-1}\). Cauchy–Schwarz on the thirty-six unordered pairs and the inequality \(\sum_i z_i^{-2}\ge S^2/9\) give

\[
w(Q)\sum_{i<j}(z_i z_j)^{-1}\ge36^2,
\qquad
\sum_{i<j}(z_i z_j)^{-1}\le\frac49S^2,
\]
\[
w(Q)[\operatorname{tr}(Q^{-1})]^2\ge2916.
\tag{9}
\]

Let \(\rho\) be any normalized state with finite kinetic energy and finite positive \(w(Q)\) moment, and write \(\langle\cdot\rangle=\operatorname{Tr}(\rho\,\cdot)\). The zero set of \(w(Q)\) has Lebesgue measure zero. Equations (8)–(9) and Jensen's inequality give

\[
\begin{aligned}
\frac{\langle T_N\rangle}{N^2}
&\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\langle w(Q)^{-1/2}\rangle\\
&\ge\frac{27}{4}\left(1-\frac{11}{N^2}\right)^2
\langle w(Q)\rangle^{-1/2}.
\end{aligned}
\tag{10}
\]

The first line also proves the needed integrability of the inverse square root. The second uses its convexity on the positive half-line. No estimate on a conditional mean of \(Q\) is substituted for this pointwise argument.

## Bracket quartic

Use the original ordered-pair convention

\[
V_N=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\qquad
\mathcal G=\sum_{I,J}\left(|X_I|^2|X_J|^2-
\langle X_I,X_J\rangle^2\right)=2N^2w(Q),
\]
\[
W_N=\frac{N^2\mathcal G-4V_N}{2(N^2-4)}.
\tag{11}
\]

For Hermitian \(A,B\), orthogonally remove the component of \(B\) parallel to \(A\). In a basis diagonalizing \(A\), each squared eigenvalue gap is at most \(2|A|^2\). Thus

\[
\|[A,B]\|_{\rm HS}^2\le2\left(|A|^2|B|^2-\langle A,B\rangle^2\right),
\qquad V_N\le\frac N2\mathcal G.
\]
\[
\frac{N}{N+2}N^2w(Q)
\le W_N\le\frac{N^2}{N^2-4}N^2w(Q).
\tag{12}
\]

Consequently, finite \(\langle W_N\rangle\) is equivalent to finite \(\langle w(Q)\rangle\) at every fixed rank in question. Combining (10) and (12) proves the universal bound

\[
\boxed{\quad
\left(\frac{\langle T_N\rangle}{N^2}\right)^2
\frac{\langle W_N\rangle}{N^2}
\ge\widehat c_N,
\qquad
\widehat c_N=
\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4,
\qquad N\ge4.
\quad}
\tag{13}
\]

All statements hold before gauge restriction and hence on the physical singlet subspace. They also hold for arbitrary finite fermion factors and arbitrary correlations. Neither finite mass energy nor a finite radial moment is an additional hypothesis. A state with infinite kinetic or quartic expectation is outside the finite-product assertion.

## Sharpness and scope

The invariant scalar Gaussian proportional to \(e^{-N\omega\sum_I\operatorname{Tr}X_I^2/2}\), with fixed \(\omega>0\), can be tensored with a fermion singlet vacuum. Its elementary Wick contractions give

\[
\frac{\langle T_N\rangle}{N^2}\longrightarrow\frac{9\omega}{4},
\qquad
\frac{\langle W_N\rangle}{N^2}\longrightarrow\frac9{\omega^2},
\qquad
\left(\frac{\langle T_N\rangle}{N^2}\right)^2
\frac{\langle W_N\rangle}{N^2}\longrightarrow\frac{729}{16}.
\tag{14}
\]

Together with \(\widehat c_N\to729/16\), this proves sharpness of the leading universal constant. It does not claim the best finite-rank constant. At small ranks the separate oscillator–Hardy bound in the [Gram-floor audit](../msg/gram-quartic-floor-check18.md) can be stronger and also covers \(N=3\).

Under any common physical scalar dilation, \(T\mapsto s^{-2}T\) and \(W\mapsto s^4W\). The product in (13) is therefore unchanged. The theorem can be used separately in every conditional branch, including after branch-dependent scalar optimization, without a uniform branch radial bound. In particular, for any family with \(\langle T_N\rangle/N^2\le C_T<\infty\),

\[
\liminf_{N\to\infty}\frac{\langle W_N\rangle}{N^2}
\ge\frac{729}{16C_T^2}.
\tag{15}
\]

Uniform versions follow when the same kinetic bound holds over the whole stated family. For the actual fixed-mass Gibbs state, this recovers the leading bracket floor without a conditioning error or a separate quartic-moment constant. The kinetic bound has not been proved uniform through the prescribed mass-removal and low-temperature limits. The signed Yukawa cancellation and the carrier, charged heat, and output-relative-entropy terms of the rank comparison remain uncontrolled by this positive product alone. No prescribed thermal limit or strict negation follows.
