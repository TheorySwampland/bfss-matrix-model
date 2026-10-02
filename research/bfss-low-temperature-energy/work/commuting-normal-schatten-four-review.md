# Commuting normal Schatten four review

This independent review covers the complete [commuting normal projection source](commuting-normal-schatten-four.md), equations (1)–(18). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The sign identity, equal-label correction, fourth-norm estimate, rectangular embedding, spherical representation, and all three tuple-norm bounds were independently reconstructed before the final source was read.

All eighteen equations pass. The theorem gives rank-independent Schatten \(4\) control of the exact normal projection for commuting background tuples. Its statement correctly separates that result from an operator-norm estimate, a noncommuting extension, and a physical heat comparison.

## Sign identity

For real labels, write \(s_{ab}=\operatorname{sgn}(\lambda_a-\lambda_b)\). The coefficient identity underlying source equation (5) is
\[
s_{ab}s_{bc}
=s_{ac}(s_{ab}+s_{bc})-1
+1_{\{\lambda_a=\lambda_b=\lambda_c\}}.
\]
If the two differences have the same nonzero sign, both sides equal \(1\). If they have opposite nonzero signs, the sign sum vanishes and both sides equal \(-1\), including equal outer labels. If exactly one difference vanishes, both sides are zero. When both vanish, the final indicator cancels the constant \(-1\). Thus the equal-label conditional expectation gives exactly the necessary correction, with no omitted degeneracy case.

Multiplication by \(X_{ab}Z_{bc}\) and summation proves the identity without changing the order of the factors. Consequently it also holds for arbitrary finite matrix blocks as entries. The relation \(\mathcal H(X^*)=-\mathcal H(X)^*\) gives precisely the minus sign in source equation (7).

Let \(U=XX^*\) and \(V=\mathcal E(X)\mathcal E(X)^*\). The conditional expectation is the orthogonal Hilbert–Schmidt projection onto the equal-label blocks, and
\[
\mathcal E(U)\ge V,\qquad \mathcal E(V)=V.
\]
Indeed, every diagonal block of \(\mathcal E(U)-V\) is a sum of products \(X_{ab}X_{ab}^*\) with \(a,b\) in distinct label blocks. Therefore
\[
\operatorname{Tr}(UV)
=\operatorname{Tr}(\mathcal E(U)V)
\ge\operatorname{Tr}(V^2).
\]
It follows that
\[
\|U-V\|_2^2
=\operatorname{Tr}(U^2)-2\operatorname{Tr}(UV)
+\operatorname{Tr}(V^2)
\le\operatorname{Tr}(U^2)-\operatorname{Tr}(V^2)
\le\|X\|_4^4.
\]
No positivity of \(U-V\) is needed or asserted.

The entrywise coefficients of \(\mathcal H\) have absolute value at most one, so it contracts \(S_2\), including at every finite amplification. Applying this fact and Schatten Hölder to equation (7), with \(a=\|\mathcal H(X)\|_4\) and \(b=\|X\|_4\), gives
\[
a^2\le b^2+2ab.
\]
For \(b>0\), the nonnegative ratio \(a/b\) is at most \(1+\sqrt2\); the zero case is immediate. This proves the stated \(c_4=1+\sqrt2\).

For a rectangular matrix, the upper-right embedding
\[
X\longmapsto
\begin{pmatrix}0&X\\0&0\end{pmatrix}
\]
has exactly the same nonzero singular values. Taking the square label list to be the concatenation of the row and column lists produces the desired rectangular sign multiplier in that same block. Repeated labels handle arbitrary finite matrix amplifications, so the source's amplification claim follows from the same finite-dimensional calculation. It is not a claim about the operator norm.

## Angular representation

Separate simultaneous diagonalizations of the two commuting tuples are legitimate and preserve the Schatten, row, and column norms. On a rectangular matrix unit, the operator \(D_I\) acts by \((v_{ab})_I\), where \(v_{ab}=x_a-y_b\). Thus \(G\) acts by \(|v_{ab}|^2\), and the exact Hilbert–Schmidt orthogonal projection has components
\[
(PY)_I=Y_I-\mathcal R_I\sum_J\mathcal R_JY_J,
\qquad
(\mathcal R_IZ)_{ab}
=\frac{(v_{ab})_I}{|v_{ab}|}Z_{ab}.
\]

For a nonzero vector \(v\), rotational invariance makes the spherical integral of \(u\,\operatorname{sgn}(u\cdot v)\) parallel to \(v\). Its component along \(v/|v|\) is the mean of \(|u_1|\). On \(S^8\), the first-coordinate density and mean are
\[
\frac{35}{32}(1-s^2)^3,\qquad
2\frac{35}{32}\int_0^1s(1-s^2)^3\,ds
=\frac{35}{128}=\kappa_9.
\]
The density integrates to one. Hence the source's angular formula is exact.

For each \(u\), the multiplier with coefficients \(\operatorname{sgn}(u\cdot(x_a-y_b))\) is a rectangular sign multiplier and has \(S_4\) norm at most \(c_4\). Minkowski's inequality and \(\int|u_I|\,d\sigma=\kappa_9\) yield
\[
\|\mathcal R_IZ\|_4\le c_4\|Z\|_4.
\]
The factor \(\kappa_9^{-1}\) cancels for one component. Summing the nine component bounds gives
\[
\|\mathcal RZ\|_{\ell^2(S_4)}\le3c_4\|Z\|_4,\qquad
\left\|\sum_I\mathcal R_IY_I\right\|_4
\le3c_4\|Y\|_{\ell^2(S_4)}.
\]
Applying these two inequalities successively to \(P=1-\mathcal R\delta\) gives
\[
\|P\|_{\ell^2(S_4)\to\ell^2(S_4)}
\le1+9c_4^2=28+18\sqrt2.
\]

## Row and column audit

For a real unit vector \(u\), both block-matrix norms of the tuple \((u_IZ)_I\) equal \(\|Z\|_4\). Also
\[
\left(\sum_Iu_IY_I\right)^*
\left(\sum_Ju_JY_J\right)
\le\sum_IY_I^*Y_I,
\]
by ordinary Hilbert-space Cauchy–Schwarz applied to each vector. Taking adjoints gives the corresponding row inequality. If \(0\le L\le Q\), then
\[
\operatorname{Tr}(Q^2-L^2)
=\operatorname{Tr}((Q-L)(Q+L))\ge0,
\]
so those positive-operator inequalities imply the claimed Schatten \(4\) bounds even though squaring need not preserve operator order.

The tuple angular integral and Minkowski give both estimates
\[
\|\mathcal RZ\|_{\mathrm C4},
\ \|\mathcal RZ\|_{\mathrm R4}
\le\frac{c_4}{\kappa_9}\|Z\|_4.
\]
For the divergence, interchange the finite sum and integral, then apply the sign bound to \(\sum_Iu_IY_I\). This yields
\[
\|\delta Y\|_4
\le\frac{c_4}{\kappa_9}
\min\{\|Y\|_{\mathrm C4},\|Y\|_{\mathrm R4}\}.
\]
For the output column norm, choose the input column norm in this minimum; choose the row norm for the output row norm. Each projection estimate then has constant
\[
C_{\mathrm{rc}}
=1+\frac{(1+\sqrt2)^2}{(35/128)^2}<79.
\]
No comparison of the input row and column norms is needed. A purely rational verification of the strict numerical bound uses \(\sqrt2<99/70\), which gives
\[
C_{\mathrm{rc}}
<1+\frac{204}{35}\frac{16384}{1225}<79.
\]

For the Hermitian off-diagonal embedding, \(Z_I(Y)^2\) has diagonal blocks \(Y_IY_I^*\) and \(Y_I^*Y_I\). Summing the trace of \(Z_I(Y)^2Z_J(Y)^2\) over \(I,J\) therefore gives exactly
\[
\operatorname{Tr}\!\left[\left(\sum_IY_IY_I^*\right)^2\right]
+\operatorname{Tr}\!\left[\left(\sum_IY_I^*Y_I\right)^2\right].
\]
This is the sum of the fourth powers of the row and column norms. Applying the two separate projection bounds proves the quartic consequence with \(C_{\mathrm{rc}}^4\).

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The cross differences are self-adjoint and commuting on Hilbert–Schmidt space; \(P\) is the exact orthogonal normal projection. |
| (2) | Pass | All three norms use unnormalized Schatten traces, with the correct left and right block dimensions. |
| (3) | Pass | The angular bounds give the stated three rank-independent constants, including finite Schatten amplification. |
| (4) | Pass | Equal labels define a trace-preserving block conditional expectation; the sign on a tie is zero. |
| (5) | Pass | The finite coefficient identity gives the exact conditional-expectation correction without commuting matrix entries. |
| (6) | Pass | The scalar identity includes opposite signs, equal outer labels, and all tie cases. |
| (7) | Pass | Applying the identity to \(X,X^*\) gives the stated sign and factor order. |
| (8) | Pass | \(\mathcal E(U)\ge V\) and Hilbert–Schmidt orthogonality imply the norm bound without asserting \(U-V\ge0\). |
| (9) | Pass | The quadratic inequality has positive root \(1+\sqrt2\). |
| (10) | Pass | Upper-right rectangular embedding preserves singular values and allows different row and column labels. |
| (11) | Pass | Separate simultaneous diagonalization gives the actual Riesz multiplier. |
| (12) | Pass | The commuting multipliers factor \(DG^{-1}D^*\) exactly. |
| (13) | Pass | Rotational invariance and the normalized first-coordinate density give \(\kappa_9=35/128\). |
| (14) | Pass | The component angular weight has absolute integral \(\kappa_9\), canceling the normalization. |
| (15) | Pass | Nine components give the gradient and divergence factors \(3c_4\). |
| (16) | Pass | Block Cauchy–Schwarz and monotonicity of the trace of the square give both tuple inequalities. |
| (17) | Pass | Tuple-valued angular integration gives both row and column bounds, and the divergence uses the smaller input norm. |
| (18) | Pass | The Hermitian block square gives exactly the sum of row and column fourth moments. |

The source and review passed checks for control bytes, trailing whitespace, balanced math delimiters, equation tags, and local links. Exact rational checks independently verified \(\kappa_9=35/128\) and the strict bound \(C_{\mathrm{rc}}<79\). The final notation clarification placing the squared positive matrices explicitly inside each trace was also checked.

## Scope

The Hilbert–Schmidt orthogonal projection remains a contraction in its Hilbert–Schmidt tuple norm. The estimates proved here concern the three specified Schatten \(4\) tuple norms, and do not imply a rank-independent operator-tuple bound. The latter can grow while every displayed fourth-norm bound remains valid.

For noncommuting backgrounds, the scalar joint-spectrum formula for the Riesz multipliers is unavailable. The source therefore correctly limits the theorem to commuting tuples. The optional Moore–Penrose extension is also valid: at a coincident pair the sign average vanishes, so setting all Riesz coefficients to zero gives the orthogonal projection with that convention.

The result controls the particular quartic moment in equation (18). It does not estimate background derivatives, construct a physical normal carrier, compare an actual Hamiltonian or heat trace, or establish any of the prescribed thermal limits. No mathematical correction was needed in the complete eighteen-equation source.
