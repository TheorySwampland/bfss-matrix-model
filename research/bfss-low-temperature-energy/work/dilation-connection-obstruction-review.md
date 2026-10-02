# Dilation connection obstruction review

The complete twenty-nine-equation [source](dilation-connection-obstruction.md) passes this independent audit. The full [entry](../ENTRY.md), [adaptive normal vacuum](adaptive-normal-vacuum.md), [adaptive quadratic generator](adaptive-quadratic-generator.md), and [normal screen frame](normal-screen-frame.md) were read. The calculation below separately verifies the right-gauge curvature sign, the actual normal-bundle specialization, and the finite-flavor rank obstruction with its directional normalization.

The source establishes obstructions to exact removal of specified derivative coefficients. It does not prove that their quantitative size prevents a physical construction. Its finite-flavor claim requires equivariance and \(n>r^2\); its full-connection claim has no equivariance restriction on the attempted unitary gauge.

## Coordinate convention

Let \(V\) be a smooth orthonormal normal frame and \(\alpha=V^*dV\). Parallel normal vectors \(Vz\) satisfy \(dz=-\alpha z\), so the fiber-function horizontal derivative is \(d-\mathsf D(\alpha)\). For a complex-linear vector field \(X_J(z)=Jz\), acting on scalar functions, direct differentiation gives

\[
[X_J\cdot\partial,X_H\cdot\partial]
=(HJ-JH)z\cdot\partial.
\tag{1}
\]

The conjugate coordinate term has the same sign. The scalar term in \(\mathsf D(J)\) is half the real divergence, \(\operatorname{Re}\operatorname{Tr}J\), and vanishes on commutators. Thus \(\mathsf D\) is an anti-representation. This checks source (1)–(2), including the plus sign in \(F_\alpha=d\alpha+\alpha\wedge\alpha\).

For any invertible complex \(B\), the real Jacobian of \(z\mapsto Bz\) is \(|\det_{\mathbb C}B|^2\). Therefore \(U_B\phi(z)=|\det_{\mathbb C}B|\phi(Bz)\) is unitary for the flat measure. Differentiating first and then evaluating at \(B^{-1}z\) gives

\[
U_B^*dU_B=\mathsf D(dB\,B^{-1}),\qquad
U_B^*\mathsf D(\alpha)U_B
=\mathsf D(B\alpha B^{-1}).
\tag{2}
\]

The ordinary \(d\) acting on the input section must be retained. Consequently the actual logarithmic coefficient is \(J=dB\,B^{-1}-B\alpha B^{-1}\). Expanding \((\nabla B)B^{-1}=dB\,B^{-1}+\alpha-B\alpha B^{-1}\) recovers the alternative formula in source (5), with the input connection included.

For the positive factor \(B=\Omega^{1/2}\), \(\alpha^*=-\alpha\) gives

\[
\begin{aligned}
J+J^*
&=(dB)B^{-1}+B^{-1}dB-B\alpha B^{-1}+B^{-1}\alpha B\\
&=B^{-1}\bigl(d\Omega+[\alpha,\Omega]\bigr)B^{-1}.
\end{aligned}
\tag{3}
\]

This proves source (6). Taking the trace of the Hermitian part removes the anti-Hermitian trace of \(\alpha\), and yields \(\operatorname{Tr}S=d\log\det B=\tfrac12d\log\det\Omega\), as in source (7). No commutation between \(B\) and \(dB\) is used.

## Curvature sign

Every factor with \(B_{\rm new}^*B_{\rm new}=\Omega\) equals \(OB\) for a unitary \(O\). Substitution into the exact logarithmic coefficient gives

\[
J_{\rm new}=dO\,O^*+OJO^*,\qquad
S_{\rm new}=OSO^*,\qquad
K_{\rm new}=dO\,O^*+OKO^*.
\tag{4}
\]

Since \(dO\,O^*\) is anti-Hermitian, the symmetric part receives no derivative of \(O\). This proves source (8) without assuming that \(OB\) is positive.

Set \(\theta=dB\,B^{-1}\) and \(\beta=B\alpha B^{-1}\). The exterior product rule gives \(d\theta=\theta\wedge\theta\) and

\[
d\beta=\theta\wedge\beta+B(d\alpha)B^{-1}+\beta\wedge\theta.
\tag{5}
\]

Thus \(J=\theta-\beta\) satisfies \(dJ-J\wedge J=-B(d\alpha+\alpha\wedge\alpha)B^{-1}\). This verifies source (10) and fixes the sign independently of a connection convention inferred from its conclusion.

Write \(J=S+K\). For each real pair of base directions, \(dS-S\wedge K-K\wedge S\) is Hermitian, whereas \(dK-K\wedge K-S\wedge S\) is anti-Hermitian. Since \(F_\alpha^*=-F_\alpha\), the anti-Hermitian part of the right side is

\[
-\frac12\bigl(BF_\alpha B^{-1}+B^{-1}F_\alpha B\bigr).
\tag{6}
\]

Moving \(S\wedge S\) to the other side proves source (11). Substitution of (4) verifies that \(R_K=dK-K\wedge K\) transforms as \(OR_KO^*\), establishing source (9). The equation for exact removal is \(dO=-OK\); applying \(d\) gives \(O(K\wedge K-dK)=0\). Vanishing curvature is necessary and locally sufficient, while a global solution additionally requires trivial holonomy. These are statements about a smooth unitary gauge, not about the action of \(K\) on a particular state.

## Actual normal geometry

The source uses \(q=1\), so there is no missing nonabelian spectator-gap assumption. For even \(n\), its traceless Hermitian matrix \(T\) obeys \(T^2=1_n/n\) and is invertible. Writing \(v=(x,y,0,\ldots,a)^{\mathsf T}\), the cross orbit column is \(L=v\otimes T\), and

\[
G=\frac{|v|^2}{n}1_n,\qquad
\operatorname{Ran}L=\mathbb C v\otimes\mathbb C^n,\qquad
\ker L^*=v^\perp\otimes\mathbb C^n.
\tag{7}
\]

Here \(v^\perp\) denotes the complexification of the real spatial orthogonal complement. Because \(a>0\), the example lies in the actual gapped cross-normal region. This verifies source (12)–(13); the repeated eigenvalues of \(T\) cause no degeneracy of this cross gap.

Let \(\Pi=LG^{-1}L^*\). Differentiating \(L^*V=0\) gives

\[
E_i:=\Pi\partial_iV=-LG^{-1}D_i^*V,\qquad
D_i=\partial_iL.
\tag{8}
\]

Decomposing \(\partial_iV=V\alpha_i+E_i\) in \(d\alpha+\alpha\wedge\alpha\) cancels the intrinsic products and gives \(F_{\alpha,ij}=E_i^*E_j-E_j^*E_i\). Substitution of (8) yields exactly source (14).

There is also a direct check at \(x=y=0\). Choose \(V=(e_1,\ldots,e_8)\otimes1_n\) at that point and a frame with vanishing intrinsic connection there. The normal line has unit vector \(\nu=v/|v|\); hence

\[
E_x=-a^{-1}e_9e_1^*\otimes1_n,\qquad
E_y=-a^{-1}e_9e_2^*\otimes1_n,
\]
\[
F_{\alpha,xy}=a^{-2}(E_{12}-E_{21})\otimes1_n.
\tag{9}
\]

The factors \(1/n\) in \(T^2\) and \(n/a^2\) in \(G^{-1}\) cancel. In particular the curvature coefficient is \(a^{-2}\), not \(n a^{-2}\) or \((na^2)^{-1}\). This checks source (15).

The adaptive-vacuum precision is \(\Omega=(V^*PV)^{1/2}\), with \(P=1_9\otimes(\omega^2+\kappa\sum_I A_I^2)\). On this example the uncompressed positive matrix is already scalar, so compression introduces no approximation:

\[
p_0=\omega^2+\frac{\kappa}{n}(x^2+y^2+a^2),\qquad
B=p_0^{1/4}1_{8n},\qquad
J=\frac{dp_0}{4p_0}1_{8n}-\alpha.
\tag{10}
\]

It follows that \(S=(dp_0/4p_0)1_{8n}\), \(K=-\alpha\), and \(R_K=-F_\alpha\). This proves source (16)–(17) using the actual compressed precision. In the radial direction, \(dp_0(\partial_a)=2\kappa a/n\), giving the coefficient \(\kappa a/(2np_0)\) in source (18). Unitary conjugation leaves that nonzero scalar symmetric coefficient unchanged.

For arbitrary \(S_{\rm new}=OSO^*\), set \(M=r^{-1}\operatorname{Tr}_{\rm F}S_{\rm new}\). The elementary inequality \(|\operatorname{Tr}M|^2\le n\|M\|_{\rm HS}^2\), together with \(\operatorname{Tr}M=r^{-1}\operatorname{Tr}S\), proves source (19). Neither this trace argument nor the radial example gives a detrimental rank dependence.

The spatial curvature matrix in (9) has zero spatial trace. The source correctly does not use this example to infer nonvanishing of the mean-color passive part.

## Finite flavor argument

On the source's second submanifold, \(A_9=A\) is invertible and all other corner matrices vanish. The image of \(L\) is exactly the ninth spatial coordinate, so the first eight coordinates give a constant normal frame and \(\alpha=0\). The adaptive precision factor is therefore exactly \(f(A)\otimes1_r\), with \(f(A)=(\omega^2+\kappa A^2)^{1/4}\). This verifies source (20)–(21). The actual \(q=1\) carrier has \(r=8\); arbitrary finite \(r\) is the algebraic extension.

This constant frame agrees with the explicit frame source. Along its auxiliary path, \(L+itJ_9=J_9(A+it1)\); the last factor is invertible for every \(t\ge0\). Hence its range projection is the constant \(J_9J_9^*\), the Kato generator vanishes, and its frame is exactly \(J_8\). No unaccounted frame change is used in the finite-flavor example.

The equivariance in source (22) is essential. At a diagonal matrix with simple spectrum, the diagonal \(SU(n)\) torus has distinct color characters. Its commutant on \(\mathbb C^n\otimes\mathbb C^r\) consists of color-diagonal blocks, proving source (23). Along an orbit tangent \(\delta A=[H,A]\), with \(H\) anti-Hermitian, equivariance of both \(O\) and \(B\) gives \(dO=[H,O]\) and \(dB=[H,B]\). Consequently

\[
K=H-\frac12(BHB^{-1}+B^{-1}HB),\qquad
K_{\rm new}=H-\frac12O(BHB^{-1}+B^{-1}HB)O^*.
\tag{11}
\]

Taking its \(ij\) block gives precisely source (24), including the order \(O_iO_j^*\) and the positive coefficient \(c_{ij}=(b_i/b_j+b_j/b_i)/2\). Normalized flavor trace then yields source (25). The diagonal entries of both \(\Gamma\) and \(F\) equal one, so vanishing on every off-diagonal orbit tangent would force equality of the full matrices.

The matrix \(\Gamma\) is the Hilbert–Schmidt Gram matrix of \(O_i/\sqrt r\), so its rank is at most the complex dimension \(r^2\). Because \(\kappa>0\) and the \(|a_i|\) are pairwise distinct, the positive \(b_i^2\) are distinct. The integral in source (26) is exact, and distinct exponential rates are linearly independent. Thus \(F\) is strictly positive definite and has rank \(n\). Equality is impossible for \(n>r^2\).

For the claimed actual regime \(n>64\), the traceless example with \(n-1\) distinct positive eigenvalues and their negative sum is invertible and has distinct absolute values: the magnitude of that negative eigenvalue exceeds every positive eigenvalue. This construction requires \(n\ge3\), which is automatic in the actual regime. The existence claim introduces no parity restriction; evenness was needed only for the earlier scalar-curvature example.

## Directional coefficient

Write \(\mathcal E=F-\Gamma\). The Hilbert–Schmidt distance from \(F\) to a matrix of rank at most \(r^2\) satisfies

\[
\|\mathcal E\|_{\rm HS}^2\ge\sum_{k>r^2}\lambda_k(F)^2.
\tag{12}
\]

One proof avoids any approximation theorem: choose an orthonormal basis of an \((n-r^2)\)-dimensional subspace of \(\ker\Gamma\). Restrict the squared Hilbert–Schmidt norm to those input vectors and apply the variational bound for the smallest eigenvalues of \(F^2\). Since \(\mathcal E_{ii}=0\), one ordered off-diagonal pair has squared modulus at least the right side of (12) divided by \(n(n-1)\).

For that pair, the real Hermitian root \(H_A=(E_{ij}+E_{ji})/\sqrt2\) has Hilbert–Schmidt norm one and is traceless. The equation \([H,A]=H_A\) has the anti-Hermitian solution \(H_{ij}=1/(\sqrt2(a_j-a_i))\), \(H_{ji}=-\overline{H_{ij}}\). The two off-diagonal entries of the normalized partial trace contribute

\[
\left\|r^{-1}\operatorname{Tr}_{\rm F}
K_{\rm new}[H_A]\right\|_{\rm HS}^2
=2|H_{ij}|^2|1-c_{ij}\Gamma_{ij}|^2
=\frac{|1-c_{ij}\Gamma_{ij}|^2}{|a_i-a_j|^2}.
\tag{13}
\]

There is no extra factor two. Since \(1=c_{ij}F_{ij}\), \(c_{ij}\ge1\), and \(|a_i-a_j|\le D_A\), (12)–(13) give the bound in source (28) under its directional hypothesis (27). They also prove source (29). The imaginary Hermitian root has the same norm; averaging over all \(n(n-1)\) real root directions gives the same lower bound independently of the choice of a maximizing pair.

Multiplication by \(i\) leaves the Hilbert–Schmidt norm unchanged, so this is also a bound on the Hermitian mean-color family \(r^{-1}\operatorname{Tr}_{\rm F}(iK)\) used in the adaptive quadratic generator source. Restricting the directional hypothesis to the actual traceless corner variations suffices for the proof.

## Audit scope

All source equations (1)–(29) pass. The assumptions used are a smooth gapped normal frame, positive \(\omega,\kappa\), and sufficient differentiability for the displayed connection and curvature. The scalar-curvature example has \(q=1\), even \(n\), and \(a>0\). The finite-flavor argument additionally requires an equivariant unitary factor, simple spectrum, distinct absolute eigenvalues, and \(n>r^2\) for a nonzero rank obstruction.

The curvature obstruction concerns the full passive coefficient; the separate Gram argument concerns its normalized flavor trace. The quantitative lower bound can be very small and has no claimed rank-uniform lower constant. Its condition need not hold when the physical flavor dimension \(r=8q\) grows with \(n\).

Finally, these are coefficients of the carrier coordinate map. The full derivative of a varying trial section also differentiates its input section, as source (4)–(5) retain. The audit does not rule out cancellation with that derivative, a controlled nonzero coefficient, approximate flavor encoding, or another physical construction. No tube-metric estimate, interacting energy estimate, full thermal comparison, or conclusion about the prescribed BFSS limits follows from the obstruction alone.
