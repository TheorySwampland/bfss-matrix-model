# Adaptive quadratic generator review

This independent audit covers the complete [adaptive-quadratic-generator.md](adaptive-quadratic-generator.md), equations (1)–(26). The unit entry and the complete supporting [normal-screen.md](normal-screen.md) were read. Every displayed equation passes. In particular the dilation derivative acts on the original, fixed Schur sector, its pair terms are retained, and no fixed-degree estimate is applied to the squeezed output.

The conclusion is the stated algebraic quadratic-form estimate, with the hypotheses and scope in the source. It does not establish the row/column and directional bounds for the logarithmic derivative of a particular adaptive matrix.

## Coordinate audit

Let the total number of complex coordinates be \(m=nr\). For a complex-linear vector field \(z\mapsto Jz\), its real divergence is \(2\operatorname{Re}\operatorname{Tr}J\). Thus the scalar in source equation (5) is the correct half divergence for an anti-self-adjoint coordinate generator.

In the oscillator convention of equation (7), expanding the first coordinate term gives

\[
\frac12\sum_{\mu,\nu}J_{\mu\nu}
(a_\nu+b_\nu^\dagger)(b_\mu-a_\mu^\dagger).
\]

The conjugate-coordinate term gives the same expression with the conjugate matrix and the exchanged oscillator families. Normal ordering their number-preserving terms produces

\[
-\frac12d\Gamma_a(J)+\frac12d\Gamma_a(J^*)
+\frac12d\Gamma_b(J^{\mathsf T})
-\frac12d\Gamma_b(\overline J)
-\operatorname{Re}\operatorname{Tr}J.
\]

The last scalar cancels the half divergence. Their annihilation coefficient is
\((J^{\mathsf T}+\overline J)/2=S^{\mathsf T}\), and the creation term is its negative adjoint. This proves source equation (8), including its signs and transposes. The reference frequency cancels completely.

The real-coordinate Jacobian of \(B\) is \(|\det_{\mathbb C}B|^2\), so the factor in \(U_B\) is its square root. Differentiating first and then substituting \(z\mapsto B^{-1}z\) gives the vector field
\((\partial_jB)B^{-1}z\). The determinant derivative is
\(\operatorname{Re}\operatorname{Tr}(B^{-1}\partial_jB)\), which equals the required half divergence by cyclicity. The order in source equation (9) is therefore correct even when \(B\) and its derivative do not commute.

The number-preserving, pair-annihilation, and pair-creation terms map bidegree \((|\alpha|,|\beta|)\) into three different bidegrees. Their output spaces are orthogonal. This eliminates their mixed squared-norm terms without a factor from the triangle inequality; only the two number-preserving summands require that inequality.

## Pair audit

The Hermitian color basis satisfies
\(\sum_u\overline{(t_u)_{ij}}(t_u)_{kl}=\delta_{ik}\delta_{jl}\). It follows directly that the mean-part expression in source equation (14) contracts to
\(\sum_{f,h}E^a_{fh}E^b_{fh}\). Expanding this expression in a Hermitian flavor basis inserts transposition on one of the two generator families. Transposition is an orthogonal transformation of that real basis. Cauchy applied to the two operator-valued vectors therefore bounds it by half the sum of the flavor Casimirs.

The color-flavor identity is
\(\mathcal C_r=\mathcal C_n+(r-n)Q\). It gives source equation (15), and \(r\le n\) is precisely what permits its final upper bound by \(C/2\). Neither joint positive/negative independence nor a color average is needed.

For the traceless part, the coefficient transformation is \(g^{\mathsf T}H\overline g\). Replacing \(g\) by \(\overline g\) in Haar measure turns this into the usual conjugation action. The conjugated covariance in source equation (16) has first term \(\delta_{gt}\delta_{fh}\). This pairs equal flavor indices within each number-preserving family and gives \(\mathcal A\) in equations (17)–(18). Its second term is the explicitly subtracted positive operator.

The delicate color coefficient in equation (19) can be checked without an operator convention. For one Hermitian matrix \(C_\xi\), expansion in the orthonormal tensor basis yields

\[
\begin{aligned}
F_{uv}
&=\sum_{i,j,k,l}
\overline{(t_u)_{ik}}\,
\overline{(t_v)_{jl}}\,
\overline{(C_\xi)_{ij}}(C_\xi)_{kl}\\
&=\operatorname{Tr}
\bigl(t_u C_\xi^{\mathsf T}t_v^{\mathsf T}C_\xi^{\mathsf T}\bigr)
=\operatorname{Tr}\bigl(t_u^{\mathsf T}C_\xi t_vC_\xi\bigr).
\end{aligned}
\]

Summing this identity over \(\xi\) gives exactly
\(F_{uv}=\operatorname{Tr}(t_u^{\mathsf T}\Psi(t_v))\). In particular this is a transposed coefficient of the completely positive map; it is not a claim that partial transposition preserves positivity.

Because \(\sum_\xi C_\xi^2\le ra1\), the completely positive map has operator norm at most \(ra\) on Schatten infinity. Its Hilbert–Schmidt adjoint is itself, so its Schatten-one norm has the same bound. Interpolation gives the Hilbert–Schmidt bound \(ra\). Composition with transposition is an isometry on the real Hilbert space of Hermitian matrices. Thus the real matrix \(F\), whether or not symmetric, has operator norm at most \(ra\).

For any state vector, the expectation of the resulting cross contraction is bounded by
\[
ra
\left(\sum_u\|d\Gamma_a(t_u)\psi\|^2\right)^{1/2}
\left(\sum_v\|d\Gamma_b(t_v)\psi\|^2\right)^{1/2}
\le\frac{ra}{2}(c_\alpha+c_\beta)\|\psi\|^2.
\]
This is valid with arbitrary external tensor factors and establishes equation (19). Combining it with the mean part proves equation (11).

An additional exact symbolic check used the normalized \(2\times2\) identity and Pauli matrices as the color basis, with
\[
C_1=\begin{pmatrix}2&1+2i\\1-2i&-1\end{pmatrix},
\qquad
C_2=\begin{pmatrix}0&2-i\\2+i&3\end{pmatrix}.
\]
SymPy verified entry by entry that
\[
\left(\sum_\xi\overline{(C_\xi)_{ij}}(C_\xi)_{kl}\right)_{(i,j),(k,l)}
=\sum_{u,v}
\operatorname{Tr}\left(t_u^{\mathsf T}\sum_\xi C_\xi t_vC_\xi\right)
t_u\otimes t_v.
\]
The same example rejects the formula obtained by omitting \(t_u^{\mathsf T}\). This finite check supplements the preceding general proof.

For an arbitrary coefficient matrix \(H\), direct canonical commutation gives precisely the three terms in source equation (20). In particular the positive-family one-body matrix is \((HH^*)^{\mathsf T}\), while the negative-family matrix is \(H^*H\). For Hermitian \(H_j\), their family sums are bounded by \(a\) in both sectors. The pair creator and annihilator contribute twice the annihilation norm plus this commutator, proving equation (21) with the exact vacuum term \(\sum_j\operatorname{Tr}H_j^2\).

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The common coordinate flavor action is unitary and gives the required conjugate action on the second family. |
| (2) | Pass | These are the ordinary fixed-sector degrees and \(U(n)\) color Casimirs. |
| (3) | Pass | The two matrix square bounds and the real directional Hilbert–Schmidt bound are distinct explicit hypotheses. |
| (4) | Pass | The Hermitian and anti-Hermitian decomposition, \(b=d/r\), and exact vacuum coefficient are consistent. |
| (5) | Pass | The scalar equals half the real divergence. |
| (6) | Pass | It follows from (24) with the constants checked below. |
| (7) | Pass | The complex derivatives have the canonical coordinate commutators and the stated oscillator normalization. |
| (8) | Pass | Direct normal ordering gives all signs, transposes, and the scalar cancellation. |
| (9) | Pass | Applying \(U_B^*\) after differentiation gives \((\partial_jB)B^{-1}\). |
| (10) | Pass | These are sufficient hypotheses for the pair estimate, without a color average. |
| (11) | Pass | The mean contraction and the traceless CP/transposition bound give the displayed coefficient. |
| (12) | Pass | Hermitian tensor-basis coefficients \(C_{jv}\) are Hermitian color matrices. |
| (13) | Pass | Taking the flavor trace of the square removes cross terms and gives the stated identity and positive upper bound. |
| (14) | Pass | The real coefficient Gram bound implies the operator sum-of-squares comparison. |
| (15) | Pass | Cauchy and the exact color-flavor Casimir identity apply, followed by \(r\le n\). |
| (16) | Pass | The conjugated Haar covariance has the displayed Kronecker indices and normalization. |
| (17) | Pass | Substitution of (16) gives its positive subtracted term. |
| (18) | Pass | Its four color indices agree with direct contraction of the pair norms. |
| (19) | Pass | The transpose of the CP-map coefficient has operator norm at most \(ra\); operator Cauchy gives the claimed Casimir bound. |
| (20) | Pass | Canonical commutation yields the trace and both one-body terms, including their differing transposes. |
| (21) | Pass | Pair output degrees are orthogonal; adding the commutator gives exactly one vacuum term. |
| (22) | Pass | Expanding both Hermitian squares gives the symmetrized row/column sum. |
| (23) | Pass | The fixed-degree number estimate is applied separately to both families and multiplied by two. |
| (24) | Pass | Adding the pair estimate to (23) gives all displayed coefficients. |
| (25) | Pass | The row restriction gives \(C\ge n\ell/2\); inserting it in (6) gives \(12bC+14aC/r\) besides \(D\). |
| (26) | Pass | Differentiating \(\Omega=B^2\) and using cyclicity proves the identity without a commutativity assumption. |

## Constant and domain audit

Hermitian projection and anti-Hermitian projection are contractions for the real Hilbert–Schmidt norm. Normalized partial trace has norm \(r^{-1/2}\). Hence the directional hypothesis gives \(b=d/r\) for both Hermitian families in equation (22), including the required transposed family.

In equation (24), the coefficient of \(C\) obeys
\[
3b+\frac{3ra}{r^2-1}\le4b+\frac{4a}{r},
\qquad r\ge2.
\]
The remaining occupation coefficient obeys
\[
3a+\frac{2ran+2a}{r^2-1}
\le\frac{11}{3}a+\frac{8an}{3r}
\le4a+\frac{4an}{r}.
\]
The additional \(4bn\ell\) in equation (6) is nonnegative. Thus (24) implies the exact stated right side of (6). Taking the trace of \(\sum_jS_j^2\le a1\) gives \(D\le nra\).

If the two partitions have at most \(r\le n/4\) rows, each term of their Casimir formulas is at least \((n+1-2r)\) times its row length. Consequently \(C\ge n\ell/2\). The contribution \(4a\ell\) in (6) is at most \(2aC/r\), and \(C+n\ell\le3C\). This gives \(D+12bC+14aC/r\), which is bounded by the right side of (25).

For (26), \(B\) and \(dB\) are Hermitian, and the symmetric part of \((dB)B^{-1}\) is
\[
2S=(dB)B^{-1}+B^{-1}(dB)
=B^{-1}(d\Omega)B^{-1}.
\]
Squaring and cyclically moving the two outer factors gives the claimed trace. A direct normalized complex-Gaussian check gives the same coefficient: its centered logarithmic derivative is
\(\tfrac12\operatorname{Tr}(\Omega^{-1}d\Omega)-M z^*(d\Omega)z\), and its covariance is \((2M\Omega)^{-1}\). The variance is therefore \(\tfrac14\operatorname{Tr}(\Omega^{-1}d\Omega\Omega^{-1}d\Omega)\). This independently checks the vacuum normalization.

The fixed bidegree spaces here are finite dimensional in their bosonic factors. The derived bounds consequently extend from their oscillator vectors to arbitrary external Hilbert-space tensor factors and mixed states, by the corresponding positive quadratic forms. Pointwise parameter-dependent application requires the measurability and finite-form assumptions stated in the source. A varying section also has its ordinary input derivative, which is handled by the product rule and the squared triangle inequality; it is not absorbed into (6).

The complete algebraic claim passes independently. Particular adaptive-matrix derivative estimates, normal-tube support, tube geometry, and the full physical Hamiltonian remain outside this result.

## Mean hypothesis audit

The subsequently added paragraph following source equation (6) also passes independently. The full directional Hilbert–Schmidt bound is used only to derive bounds on the normalized mean-color families of \(S_j\) and \(iK_j\). It is not otherwise used in the proof.

Keeping the two row/column bounds retains equation (22), so both Hermitian families still satisfy their square bound by \(a1\). The number-preserving estimate uses the mean-color Gram bound for \(iK_j\), and the pair estimate uses the corresponding bound for \(S_j\). The transposes in equation (8) introduce no further hypothesis, since
\[
\frac1r\operatorname{Tr}_{\mathrm F}(H^{\mathsf T})
=\left(\frac1r\operatorname{Tr}_{\mathrm F}H\right)^{\mathsf T},
\]
and transposition preserves the real Hilbert–Schmidt Gram bound. The negative flavor action is conjugate Haar, which yields the same marginal estimate.

Consequently directly assuming a common bound \(b\) on these two mean-color families gives equations (23)–(25) with that \(b\); neither the full directional matrix norm nor \(b=d/r\) is required. When both mean-color families vanish, \(b=0\) is valid. The row/column constant \(a\) and the exact vacuum term \(D\) remain in the result.
