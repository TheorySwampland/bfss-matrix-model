# Harmonic CP generator review

This independent audit covers the complete [harmonic-cp-generator.md](harmonic-cp-generator.md), equations (1)–(31). The complete [entry](../ENTRY.md), [harmonic adaptive generator](harmonic-adaptive-generator.md), [adaptive quadratic generator](adaptive-quadratic-generator.md), and [normal screen moment](normal-screen.md) were read. All thirty-one equations pass. The exact joint passive and pair covariance formulas also pass the finite symbolic check in [check-harmonic-cp-generator.py](check-harmonic-cp-generator.py).

The new result keeps the actual color CP-map norms, replaces separate passive-orientation bounds by an exact harmonic identity, and retains the combined one-body coefficient. It is an algebraic result on the original carrier. It does not estimate these quantities for a particular adaptive BFSS construction.

## Independent derivation

Let \(H_j=A_j\otimes1+\sum_{v>0}C_{jv}\otimes f_v\) be one of the Hermitian families. Orthogonality of the flavor basis gives
\[
\operatorname{Tr}_{\mathrm F}\sum_jH_j(Z\otimes1)H_j
=r\sum_jA_jZA_j+\sum_{j,v>0}C_{jv}ZC_{jv}.
\]
This verifies both expressions for \(\Psi\) in source equation (3). Changing the real orthonormal traceless Hermitian flavor basis mixes the \(C_{jv}\) by an orthogonal matrix and leaves \(\Psi\), \(B\), and \(E\) unchanged. Every coefficient \(C_{jv}\) is Hermitian, so \(\Psi\) is completely positive and self-adjoint in the Hilbert–Schmidt inner product. Its real symmetric matrix on Hermitian matrices has the same norm \(\lambda\) as its complex-linear action on all matrices.

The color completeness identities are
\[
\sum_u\operatorname{Tr}(t_uX)t_u=X,\qquad
\sum_ut_uXt_u=\operatorname{Tr}(X)1,\qquad
\sum_ut_u^2=n1.
\]
They imply the exact contraction
\[
\sum_{u,v}\operatorname{Tr}(t_u\Psi(t_v))t_ut_v
=\sum_{\xi,v}C_\xi t_vC_\xi t_v
=\sum_\xi\operatorname{Tr}(C_\xi)C_\xi=E.
\]
In particular the lower-order term is the matrix \(E\), not a multiple of the identity unless the particular coefficients make it so.

For one bosonic orientation, let \(T_u=d\Gamma(t_u\otimes1_r)\). Applying the first Haar covariance in source equation (15) to two distinct particles gives
\[
\frac1\Delta\left[
\sum_{u,v}F_{uv}T_uT_v
-d\Gamma(E\otimes1_r)
-\frac1r\sum_\xi d\Gamma(C_\xi\otimes1_r)^2
+\frac1r d\Gamma(B\otimes1_r)
\right].
\]
The one-particle term before normal ordering is \(d\Gamma((B/r)\otimes1_r)\). Since \(1/r+1/(r\Delta)=r/\Delta\), these terms combine to
\[
\frac1\Delta\left[
\sum_{u,v}F_{uv}T_uT_v
-\frac1r\sum_\xi d\Gamma(C_\xi\otimes1_r)^2
+d\Gamma((rB-E)\otimes1_r)
\right].
\]
This proves the exact marginal formula (16), including its sign and coefficient.

For the second orientation use \(T_u^b=d\Gamma_b(t_u^{\mathsf T}\otimes1_r)\). The matrix \(F\) is symmetric, so
\[
\sum_{u,v}F_{uv}t_u^{\mathsf T}t_v^{\mathsf T}
=\left(\sum_{u,v}F_{uv}t_ut_v\right)^{\mathsf T}
=E^{\mathsf T}.
\]
This verifies that the negative-orientation one-body coefficient is exactly \((rB-E)^{\mathsf T}\).

## Joint covariance

The mixed Haar covariance is
\[
\int (g^*f_vg)\otimes(g^*f_wg)^{\mathsf T}\,dg
=\frac{\delta_{vw}}{\Delta}
\left(|\Omega\rangle\langle\Omega|-\frac1r1\right).
\]
Its first contraction in the two number operators is
\[
\sum_{\xi,i,k,j,l}(C_\xi)_{ik}(C_\xi)_{lj}
\left(\sum_f a_{if}^\dagger b_{jf}^\dagger\right)
\left(\sum_h a_{kh}b_{lh}\right)
=\sum_{\xi,i,k,j,l}(C_\xi)_{ik}(C_\xi)_{lj}
Q_{ij}^*Q_{kl}.
\]
Every rightmost \(Q_{kl}\) annihilates the harmonic carrier. Thus the mixed term is exactly
\[
-\frac1{r\Delta}\sum_\xi
\mathsf T_a(C_\xi)\mathsf T_b(C_\xi)
\]
after compression. This is an operator-form conclusion on the common kernel and makes no independence assumption about the two orientations.

The passive generator contains their difference. Adding the two marginal squared norms and subtracting twice the mixed covariance gives
\[
-\frac1{r\Delta}\sum_\xi
\left[\mathsf T_a(C_\xi)-\mathsf T_b(C_\xi)\right]^2
\]
for the entire negative-square contribution. This verifies the improvement over a squared triangle inequality between orientations. The flavor mean of the traceless generator is zero, so its cross term with the mean generator vanishes exactly. Adding the separate positive mean form \(\mathcal M_K\) gives source equation (19).

For the pair operator \(\mathsf P(S^{\mathsf T})\), use the same Hermitian color basis on both orientations. The first Haar contraction has coefficient
\[
\sum_\xi (C_\xi)_{ij}(C_\xi)_{lk}
=\sum_{u,v}F_{uv}(t_u)_{ik}(t_v^{\mathsf T})_{jl}.
\]
The equality follows directly by applying the color completeness identities to \(F_{uv}=\operatorname{Tr}(t_u\Psi(t_v))\). Hence the surviving pair numerator is precisely \(\mathcal Q_S^{ab}\), with the transpose placed in \(T^b\) as in the source. The subtracted Haar term and the mean pair annihilator vanish on the harmonic kernel.

The pair creator contributes the same annihilation norm plus the commutator. Direct normal ordering gives the trace \(D\) and the two one-body matrices \(S_j^2\), \((S_j^2)^{\mathsf T}\). Their flavor averages are \(T_S\otimes1_r\), \(T_S^{\mathsf T}\otimes1_r\). Therefore the full pair contribution is exactly
\[
D+\mathsf L(T_S)+2\mathcal Q_S^{ab}/\Delta.
\]
The passive, pair-annihilation, and pair-creation outputs have different bidegrees. Adding their squared norms introduces no further cross term or triangle factor. This independently proves the full compressed identity (8).

## Norm and one-body audit

Real orthogonal diagonalization of \(F^K\) gives
\[
\mathcal Q_K^{aa}\le\lambda_K c_\alpha,\qquad
\mathcal Q_K^{bb}\le\lambda_K c_\beta.
\]
No positivity of \(F^K\) is assumed: its eigenvalues lie in \([-\lambda_K,\lambda_K]\), and the transformed generators are Hermitian. For the pair term, Cauchy applied to the vectors \((T_u^a\psi)_u\), \((T_u^b\psi)_u\) gives
\[
|\langle\mathcal Q_S^{ab}\rangle|
\le\lambda_S\sqrt{c_\alpha c_\beta}\,\|\psi\|^2.
\]
This retains the geometric mean and is valid with arbitrary correlations. The contribution correctly vanishes when either orientation has zero degree.

For a positive color matrix \(Z\), the elementary degree bound is \(d\Gamma(Z\otimes1_r)\le p_\alpha\|Z\|_{\mathrm op}\). Independently, expanding \(Z=\sum_u z_ut_u\) and applying Cauchy to \(\sum_u z_uT_u\psi\) gives
\[
\|d\Gamma(Z\otimes1_r)\psi\|^2
\le\|Z\|_{\mathrm{HS}}^2
\sum_u\|T_u\psi\|^2
=c_\alpha\|Z\|_{\mathrm{HS}}^2\|\psi\|^2.
\]
Replacing a Hermitian \(Z\) by \(Z_+\) gives an upper bound, and the minimum of these two estimates can be taken separately in the two sectors. This is exactly \(\mathfrak h_{\alpha,\beta}(Z)\) in source equation (9). The combined matrix \(R\) is allowed to be indefinite; retaining it before taking a positive part is valid and preserves possible cancellation.

Dropping the negative mixed square in (8) and applying these bounds proves (10). The separate mean form is bounded by \(b_Kc_\mu\) under the mixed-Casimir hypothesis or by \(2b_KC\) without it. The CP norm only involves traceless flavor coefficients and cannot replace this mean term.

## Coarse audit

The original row/column bound implies
\[
\sum_j(S_j^2+(iK_j)^2)\le a1,\qquad
T_S+T_K\le a1,\qquad B_X\le ra1.
\]
The last inequality gives the coarse CP norm bound \(\lambda_X\le ra\): the map has Schatten-infinity norm at most \(ra\), its adjoint has the same norm, and interpolation controls the Hilbert–Schmidt norm.

The exact contraction \(E_K=\sum_{u,v}F_{uv}^Kt_ut_v\), together with real orthogonal diagonalization and \(\sum_ut_u^2=n1\), gives
\[
-n\lambda_K1\le E_K\le n\lambda_K1.
\]
Since \(T_K=\sum_j(A_j^K)^2+B_K/r\), both \(T_S+B_K/r\le a1\) and \(B_K/r\le a1\) hold. Thus
\[
R=T_S+B_K/r+(B_K/r-E_K)/\Delta
\le(1+\Delta^{-1})a1+n\lambda_K1/\Delta.
\]
This proves source equation (23). Inserting it in the exact form identity, and using \(2\sqrt{c_\alpha c_\beta}\le C\), gives (24). The further inequalities \(1+\Delta^{-1}\le4/3\) and \(n\ell\le2C\) prove (25) in its stated row range. Equation (26) is the exact substitution \(\lambda_X=r\kappa_X\), without changing a normalization.

Finally, \(T_S\ge0\), \(T_S\le a1\), and \(\operatorname{Tr}T_S=D/r\) give \(\operatorname{Tr}T_S^2\le aD/r\). Applying the preceding two one-body estimates yields exactly (27). This controls that positive Hermitian one-body part; the full combined \(R\) and the mean passive form remain separate objects.

## Off-diagonal audit

For \(C_\xi=\left(\begin{smallmatrix}0&A_\xi\\A_\xi^*&0\end{smallmatrix}\right)\), the Hilbert–Schmidt space is the orthogonal sum of its diagonal and off-diagonal color-block subspaces. On the diagonal subspace \(\Psi\) acts as the self-adjoint exchanged-block operator built from
\[
F(Z)=\sum_\xi A_\xi ZA_\xi^*,
\qquad
F^*(Y)=\sum_\xi A_\xi^*YA_\xi.
\]
Its norm is exactly \(\|F\|_{\mathrm{HS}\to\mathrm{HS}}\). The completely positive map \(F\) has \(\|F\|_{\infty\to\infty}=b_P\), and trace duality gives \(\|F\|_{1\to1}=\|F^*\|_{\infty\to\infty}=b_Q\). Schatten interpolation therefore gives \(\|F\|_{2\to2}\le\sqrt{b_Pb_Q}\).

On the off-diagonal subspace the exchanged maps are \(G(Z)=\sum_\xi A_\xi ZA_\xi\) and its Hilbert–Schmidt adjoint. For \(A_\xi:P\leftarrow Q\), take \(Y:P\leftarrow Q\) and \(Z:Q\leftarrow P\). The scalar pairing can be grouped in either of two ways:
\[
\operatorname{Tr}Y^*A_\xi ZA_\xi
=\langle A_\xi^*Y,ZA_\xi\rangle_{\mathrm{HS}}
=\langle YA_\xi^*,A_\xi Z\rangle_{\mathrm{HS}}.
\]
Cauchy after summing over \(\xi\) bounds the first grouping by \(b_P\|Y\|_{\mathrm{HS}}\|Z\|_{\mathrm{HS}}\), and the second by \(b_Q\|Y\|_{\mathrm{HS}}\|Z\|_{\mathrm{HS}}\). Thus \(\|G\|_{2\to2}\le\min(b_P,b_Q)\). Combining the two orthogonal invariant subspaces proves (29). If either square sum is zero, every \(A_\xi\) is zero, so the zero case also satisfies the result.

Each off-diagonal \(C_\xi\) has zero trace, and its square is diagonal with blocks \(A_\xi A_\xi^*\), \(A_\xi^*A_\xi\). This gives \(E=0\) exactly and the \(B\) formula in (31). The squared Hilbert–Schmidt bound is the sum of the two elementary estimates \(\operatorname{Tr}B_P^2\le d_Pb_P^2\), \(\operatorname{Tr}B_Q^2\le d_Qb_Q^2\). The stated \(b_P\le Ln\), \(b_Q\le L\) example and the addition of disjoint Kraus subfamilies follow directly. Decomposing a single Kraus matrix into parts would introduce cross terms; the source correctly restricts its final addition statement to disjoint subfamilies.

## Symbolic check

The executable [check-harmonic-cp-generator.py](check-harmonic-cp-generator.py) uses \(n=r=2\), the trace-orthonormal identity and Pauli color basis, and two nonreal Hermitian coefficients
\[
C_1=\begin{pmatrix}2&1+2i\\1-2i&-1\end{pmatrix},
\qquad
C_2=\begin{pmatrix}0&2-i\\2+i&3\end{pmatrix}.
\]
It works on the full sixteen-dimensional bidegree-\((1,1)\) space and constructs the projector onto the twelve-dimensional common kernel of all four \(Q_{ij}\). The adjoint-flavor Haar average is evaluated exactly as the sum over the three orthonormal traceless Hermitian flavor directions divided by \(r^2-1=3\).

The check proves entrywise equality on that complete harmonic kernel for both the joint passive-square formula and the pair-annihilation formula. It also confirms that each proposed compressed equality fails without the harmonic projection. A separate entrywise assertion checks \(\sum_{u,v}F_{uv}t_ut_v=\sum_\xi\operatorname{Tr}(C_\xi)C_\xi\).

An additional exact example takes \(d_P=1,d_Q=2\), \(A_1=(1,0)\), and \(A_2=(0,1)\). Here \(b_P=2,b_Q=1\). The squared CP superoperator has eigenvalues \(2,1,0\), with multiplicities \(2,4,3\), respectively. Thus \(\lambda=\sqrt2=\sqrt{b_Pb_Q}\), whereas \(\|\Psi(1)\|_{\mathrm op}=2\). This checks a strict improvement over the row-square bound and saturation of the new estimate. The script also confirms \(E=0\), \(B=\operatorname{diag}(2,1,1)\), and \(\|B\|_{\mathrm{HS}}^2=6\).

The command was run successfully:

    uv run --with sympy research/bfss-low-temperature-energy/work/check-harmonic-cp-generator.py

This finite exact calculation checks the signs, transposes, contraction normalization, and necessity of harmonic compression. The general proof above establishes the arbitrary-rank assertions.

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The common color-pair kernel is invariant under the conjugate flavor action. |
| (2) | Pass | Expansion in a Hermitian flavor basis gives Hermitian color coefficients. |
| (3) | Pass | Partial flavor trace gives the exact Kraus representation and its normalization. |
| (4) | Pass | These are the exact matrix contractions and vacuum trace. |
| (5) | Pass | The pair and passive one-body contributions combine to precisely \(R\). |
| (6) | Pass | The transpose implements the conjugate orientation and fixes the passive mean. |
| (7) | Pass | \(F^X\) is real symmetric; the transpose is consistently placed in \(T^b\). |
| (8) | Pass | The exact harmonic pair and joint passive identities add with orthogonal output bidegrees. |
| (9) | Pass | The degree and Casimir bounds can be minimized separately for each orientation. |
| (10) | Pass | Discarding the negative square and applying the stated matrix norms gives this bound. |
| (11) | Pass | The mean coefficient Gram bound controls the mixed color Casimir. |
| (12) | Pass | Harmonicity removes both mean pair contractions and leaves the stated cross CP form. |
| (13) | Pass | Direct normal ordering gives the trace and both one-body matrices. |
| (14) | Pass | Pair creation adds the exact commutator and a second annihilation norm. |
| (15) | Pass | Haar adjoint covariance gives the swap and its partial transpose with denominator \(\Delta\). |
| (16) | Pass | Marginal normal ordering gives the negative square and \(rB_K-E_K\). |
| (17) | Pass | Color completeness gives exactly \(E=\sum_\xi\operatorname{Tr}(C_\xi)C_\xi\). |
| (18) | Pass | The first mixed contraction contains a rightmost harmonic annihilator. |
| (19) | Pass | The mixed covariance completes the negative square of the difference of orientations. |
| (20) | Pass | Real diagonalization and operator-vector Cauchy give the three actual CP-norm bounds. |
| (21) | Pass | Degree and fixed-sector Casimir independently bound the one-body operator. |
| (22) | Pass | These are the additional row/column hypotheses only for the coarse specialization. |
| (23) | Pass | The common square budget and \(-E_K\le n\lambda_K1\) give the stated scalar upper bound. |
| (24) | Pass | Substitution of (23) gives every displayed occupation and Casimir coefficient. |
| (25) | Pass | The row range gives \(n\ell\le2C\), and \(\Delta\ge3\). |
| (26) | Pass | The normalization \(\kappa_X=\lambda_X/r\) is substituted exactly. |
| (27) | Pass | Positivity and the exact trace of \(T_S\) bound its Hilbert–Schmidt norm. |
| (28) | Pass | These are the precise common off-diagonal color-support and square-sum hypotheses. |
| (29) | Pass | The diagonal and off-diagonal invariant matrix subspaces both have norm at most \(\sqrt{b_Pb_Q}\). |
| (30) | Pass | The two rectangular Hilbert–Schmidt pairings yield \(b_P\) and \(b_Q\) separately. |
| (31) | Pass | Off-diagonal traces vanish, and the two diagonal square blocks give the Hilbert–Schmidt estimate. |

## Domain and scope audit

The compressed identities first hold on fixed finite bosonic sectors; the pair generators map to other finite sectors when computing their norms. All arguments use operator identities, compressed quadratic forms, and Cauchy on vectors of operators. Tensoring with an identity therefore preserves them for arbitrary external correlations, and linearity handles mixed states. Measurable parameter dependence and finite-form hypotheses are sufficient for their stated pointwise integration.

No fixed-sector or harmonic identity is assigned to a squeezed output. The actual derivative is pulled back to the original carrier. The source correctly leaves the input section derivative, mean passive form, actual CP norms, exact vacuum coefficient, and one-body matrix as quantities that require separate control in an application. No global connection, physical recovery, or thermal-limit claim follows from this algebra alone.
