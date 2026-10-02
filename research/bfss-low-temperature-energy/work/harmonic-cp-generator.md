# Harmonic CP generator

The harmonic quadratic-generator estimate can retain the actual Hilbert–Schmidt operator norms of its color completely positive maps. They need not be replaced by the larger row/column square bound. A joint treatment of the two bosonic orientations also removes the factor two in the passive Casimir term. The exact one-body matrix is retained and admits an alternative bound using its Hilbert–Schmidt norm and the square root of the color Casimir.

The complete [entry](../ENTRY.md), [harmonic adaptive generator](harmonic-adaptive-generator.md), and [adaptive quadratic generator](adaptive-quadratic-generator.md) were read. The statements below concern the original carrier after common flavor averaging, with arbitrary external correlations. They do not evaluate these matrix norms for any particular adaptive BFSS frame.

All thirty-one equations pass the complete [independent review](harmonic-cp-generator-review.md). The [exact finite check](check-harmonic-cp-generator.py) independently verifies the joint passive and pair covariances on the entire tested harmonic kernel, rejects their unrestricted versions, and verifies a sharp instance of the off-diagonal color norm improvement.

## Coefficient

Use two boson families on \(\mathbb C^n\otimes\mathbb C^r\), \(r\ge2\), in fixed color Schur sectors \(\alpha,\beta\). Write \(p_\alpha=|\alpha|\), \(p_\beta=|\beta|\), \(\ell=p_\alpha+p_\beta\), and \(C=c_\alpha+c_\beta\), with the Casimir normalization of the preceding sources. The common flavor action is \(\Gamma_{\mathrm s}(1\otimes g)_a\otimes\Gamma_{\mathrm s}(1\otimes\overline g)_b\); denote its average by \(\mathcal T_r\). Work on a subspace \(\mathcal E\), possibly correlated with any external Hilbert space, satisfying
\[
Q_{ik}\psi=0,\qquad
Q_{ik}=\sum_{f=1}^r a_{if}b_{kf},
\qquad \psi\in\mathcal E.
\tag{1}
\]
The original clipped carrier satisfies (1), and common flavor averaging preserves it.

For a finite family of complex matrices \(J_j\), put \(S_j=(J_j+J_j^*)/2\), \(K_j=(J_j-J_j^*)/2\). Define two Hermitian families \(H_j^S=S_j\) and \(H_j^K=iK_j\). In a trace-orthonormal traceless Hermitian flavor basis \((f_v)_{v>0}\), write
\[
H_j^X=A_j^X\otimes1_r+\sum_{v>0}C_{jv}^X\otimes f_v,
\qquad
A_j^X=\frac1r\operatorname{Tr}_{\mathrm F}H_j^X,
\qquad X\in\{S,K\}.
\tag{2}
\]
All \(A_j^X,C_{jv}^X\) are Hermitian color matrices. Introduce the basis-independent completely positive maps
\[
\begin{aligned}
\Psi_X(Z)
&=\sum_{j,v>0}C_{jv}^X Z C_{jv}^X\\
&=\operatorname{Tr}_{\mathrm F}\sum_j
H_j^X(Z\otimes1_r)H_j^X
-r\sum_j A_j^X Z A_j^X,
\qquad
\lambda_X=\|\Psi_X\|_{\mathrm{HS}\to\mathrm{HS}}.
\end{aligned}
\tag{3}
\]
The difference in the second line is completely positive because the first line is its exact Kraus representation. The maps are self-adjoint for the Hilbert–Schmidt inner product. In particular their real matrices on Hermitian color matrices are symmetric.

Keep the following actual color matrices and vacuum coefficient:
\[
\begin{gathered}
B_X=\Psi_X(1_n)=\sum_{j,v>0}(C_{jv}^X)^2,\qquad
E_X=\sum_{j,v>0}\operatorname{Tr}(C_{jv}^X)C_{jv}^X,\\
T_X=\frac1r\operatorname{Tr}_{\mathrm F}\sum_j(H_j^X)^2
=\sum_j(A_j^X)^2+\frac{B_X}{r},\qquad
D=\sum_j\operatorname{Tr}S_j^2,\qquad
\Delta=r^2-1.
\end{gathered}
\tag{4}
\]
The exact combined one-body coefficient will be
\[
R=T_S+\frac{rB_K-E_K}{\Delta}.
\tag{5}
\]
It is Hermitian but need not be positive. No estimate on the directional Gram matrix of \(A_j^S\) is required.

For a Hermitian color matrix \(Z\), define
\[
\begin{aligned}
\mathsf T_a(Z)&=d\Gamma_a(Z\otimes1_r),&
\mathsf T_b(Z)&=d\Gamma_b(Z^{\mathsf T}\otimes1_r),\\
\mathsf M(Z)&=\mathsf T_a(Z)-\mathsf T_b(Z),&
\mathsf L(Z)&=\mathsf T_a(Z)+\mathsf T_b(Z),&
\mathcal M_K&=\sum_j\mathsf M(A_j^K)^2.
\end{aligned}
\tag{6}
\]
Let \((t_u)_{u=1}^{n^2}\) be a trace-orthonormal Hermitian color basis, let \(T_u^a=\mathsf T_a(t_u)\), \(T_u^b=\mathsf T_b(t_u)\), and let
\[
F_{uv}^X=\operatorname{Tr}\bigl(t_u\Psi_X(t_v)\bigr),\qquad
\mathcal Q_X^{ab}=\sum_{u,v}F_{uv}^X T_u^aT_v^b,\qquad
\mathcal Q_X^{aa}=\sum_{u,v}F_{uv}^X T_u^aT_v^a
\tag{7}
\]
with the analogous definition of \(\mathcal Q_X^{bb}\). This convention places the transpose in \(T_u^b\); no partial-transpose positivity assertion is used.

## Exact identity

Use the coordinate generator
\(\mathsf D(J)=-d\Gamma_a(K)+d\Gamma_b(K^{\mathsf T})+\mathsf P(S^{\mathsf T})-\mathsf P(S^{\mathsf T})^*\), where \(\mathsf P(H)=a^{\mathsf T}Hb\). On the harmonic subspace (1), the exact compressed form identity is
\[
\boxed{
\begin{aligned}
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
={}&D+\mathcal M_K+\mathsf L(R)\\
&+\frac1{\Delta}\left[
\mathcal Q_K^{aa}+\mathcal Q_K^{bb}
+2\mathcal Q_S^{ab}
-\frac1r\sum_{j,v>0}\mathsf M(C_{jv}^K)^2
\right].
\end{aligned}
}
\tag{8}
\]
The equalities on \(\mathcal E\) mean compression of quadratic forms, not equality of the unrestricted Fock-space operators. In particular the negative mixed-color square in (8) is retained exactly. The common flavor mean \(\mathcal M_K\) is a separate positive term and has not been estimated by a CP norm.

For a Hermitian matrix \(Z\), put
\[
\mathfrak h_{\alpha,\beta}(Z)
=\min\{p_\alpha\|Z_+\|_{\mathrm{op}},
          \sqrt{c_\alpha}\|Z_+\|_{\mathrm{HS}}\}
+\min\{p_\beta\|Z_+\|_{\mathrm{op}},
          \sqrt{c_\beta}\|Z_+\|_{\mathrm{HS}}\}.
\tag{9}
\]
Here \(Z_+\) is its positive part. Dropping only the negative square in (8) gives
\[
\boxed{
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le D+\mathcal M_K
+\frac{\lambda_K C+2\lambda_S\sqrt{c_\alpha c_\beta}}{\Delta}
+\mathfrak h_{\alpha,\beta}(R).
}
\tag{10}
\]
One may replace \(2\sqrt{c_\alpha c_\beta}\) by \(C\). Keeping the displayed geometric mean is stronger if one orientation has much smaller degree.

If the mixed color Casimir is scalar \(c_\mu\) and
\[
\left\|\sum_jx_jA_j^K\right\|_{\mathrm{HS}}^2
\le b_K\sum_jx_j^2
\quad\text{for every real family }(x_j),
\qquad
\sum_u\mathsf M(t_u)^2=c_\mu1,
\tag{11}
\]
then \(\mathcal M_K\le b_Kc_\mu\). Without a fixed mixed color component, \(\mathcal M_K\le2b_KC\) follows by estimating its two orientations separately. For the original clipped bosonic Cartan component, \(c_\mu=C\le C_\lambda\). These estimates can be used in (10), but retaining the actual \(\mathcal M_K\) is permitted and may be stronger.

## Pair contraction

Condition (1) kills every mean pair annihilator \(\mathsf P(Z\otimes1_r)\), for any complex color matrix \(Z\). Expand \(S_j^{\mathsf T}\) using (2). The conjugate Haar covariance gives
\[
\mathcal T_r^*\left(
\sum_j\mathsf P(S_j^{\mathsf T})^*\mathsf P(S_j^{\mathsf T})
\right)
=\frac{\mathcal Q_S^{ab}}{\Delta}
\quad\text{on }\mathcal E.
\tag{12}
\]
The first covariance contraction has color coefficient
\(\sum_{j,v}(C_{jv}^S)_{ik}(C_{jv}^S)_{lj}\), with \(T^b\) using the transpose convention in (6). Its Hermitian-basis coefficient is \(F_{uv}^S\) in (7). The subtracted Haar term is a sum of \(\mathsf P((C_{jv}^S)^{\mathsf T}\otimes1_r)^*\mathsf P((C_{jv}^S)^{\mathsf T}\otimes1_r)\), and vanishes by (1).

Normal ordering gives
\[
[\mathsf P(H),\mathsf P(H)^*]
=\operatorname{Tr}(HH^*)
+d\Gamma_a((HH^*)^{\mathsf T})
+d\Gamma_b(H^*H).
\tag{13}
\]
For \(H=S_j^{\mathsf T}\), the one-body matrices are \(S_j^2\) and \((S_j^2)^{\mathsf T}\). Their flavor averages are \(T_S\otimes1_r\) and \(T_S^{\mathsf T}\otimes1_r\). Since creation and annihilation land in different bidegrees, their squared norms add. Thus the exact pair contribution is
\[
D+\mathsf L(T_S)+\frac{2\mathcal Q_S^{ab}}{\Delta}.
\tag{14}
\]
This keeps both the exact vacuum trace and the exact averaged one-body coefficient. No row/column estimate was used.

## Passive contraction

Write \(H_j=H_j^K=iK_j\). Its mean contributes \(i\mathsf M(A_j^K)\) to the number generator. The flavor mean of its remaining part is zero, so the mean–traceless cross term vanishes. It remains to compute the traceless joint square.

For one Hermitian coefficient \(C\) paired with a traceless flavor coefficient \(f\), the Haar contractions used below are
\[
\begin{aligned}
\int (g^*f_vg)\otimes(g^*f_wg)\,dg
&=\frac{\delta_{vw}}{\Delta}
\left(S_{\mathrm F}-\frac1r1\right),\\
\int (g^*f_vg)\otimes(g^*f_wg)^{\mathsf T}\,dg
&=\frac{\delta_{vw}}{\Delta}
\left(|\Omega\rangle\langle\Omega|-\frac1r1\right),
\qquad
\Omega=\sum_{f=1}^r e_f\otimes e_f.
\end{aligned}
\tag{15}
\]
In the first line the flavor swap equals the color swap on a bosonic pair. Normal ordering the resulting ordered distinct-particle lift gives the exact marginal formula
\[
\mathcal T_r^*\left(\sum_jd\Gamma_a(H_j-A_j^K\otimes1_r)^2\right)
=\frac1{\Delta}
\left[
\mathcal Q_K^{aa}
-\frac1r\sum_{j,v>0}\mathsf T_a(C_{jv}^K)^2
+\mathsf T_a(rB_K-E_K)
\right].
\tag{16}
\]
There is the same formula for the negative orientation, with \(\mathsf T_b\) and \(\mathcal Q_K^{bb}\).

Here is the contraction that fixes its lower-order term. For any Hermitian Kraus family \((C_\xi)\), with \(\Psi(Z)=\sum_\xi C_\xi ZC_\xi\),
\[
\begin{aligned}
\sum_{u,v}\operatorname{Tr}(t_u\Psi(t_v))t_ut_v
&=\sum_{\xi,v}C_\xi t_vC_\xi t_v
=\sum_\xi\operatorname{Tr}(C_\xi)C_\xi=E,\\
\sum_vt_vC_\xi t_v&=\operatorname{Tr}(C_\xi)1_n.
\end{aligned}
\tag{17}
\]
The positive one-body term before this normal ordering is \(\mathsf T_a(B_K/r)\); the correction from the subtracted distinct-particle lift contributes \(\mathsf T_a(B_K/(r\Delta))\). Together they give \(\mathsf T_a(rB_K/\Delta)\), explaining the coefficient in (16).

For the mixed positive–negative contraction, the second line of (15) gives
\[
\begin{aligned}
&\mathcal T_r^*\left(
\sum_jd\Gamma_a(H_j-A_j^K\otimes1_r)
d\Gamma_b((H_j-A_j^K\otimes1_r)^{\mathsf T})
\right)\\
&\qquad=
\frac1{\Delta}\sum_{\xi,i,k,j,l}
(C_\xi)_{ik}(C_\xi)_{lj}Q_{ij}^*Q_{kl}
-\frac1{r\Delta}\sum_\xi
\mathsf T_a(C_\xi)\mathsf T_b(C_\xi)\\
&\qquad=
-\frac1{r\Delta}\sum_\xi
\mathsf T_a(C_\xi)\mathsf T_b(C_\xi)
\quad\text{on }\mathcal E,
\qquad \xi=(j,v),\quad C_\xi=C_{jv}^K.
\end{aligned}
\tag{18}
\]
The color indices in the first sum are dummy indices independent of the derivative label bundled into \(\xi\). Each rightmost \(Q_{kl}\) kills \(\mathcal E\). The two orientations commute, so adding the two marginal squares and subtracting twice (18) combines their negative terms into
\(-r^{-1}\sum_\xi\mathsf M(C_\xi)^2\). Hence the exact full passive contribution is
\[
\mathcal M_K+\frac1{\Delta}
\left[
\mathcal Q_K^{aa}+\mathcal Q_K^{bb}
-\frac1r\sum_\xi\mathsf M(C_\xi)^2
+\mathsf L(rB_K-E_K)
\right].
\tag{19}
\]
This proves the claimed joint improvement. Applying a triangle inequality between orientations before taking the mixed covariance would lose it. Finally, the passive term, pair annihilator, and pair creator have orthogonal output bidegrees. Combining (14) and (19) proves (8).

## Norm bound

The real symmetric matrix \(F^X\) represents the self-adjoint map \(\Psi_X\) on Hermitian color matrices, so its operator norm is \(\lambda_X\). Diagonalizing it and using the fixed-sector Casimir identities gives
\[
\mathcal Q_K^{aa}\le\lambda_K c_\alpha,\qquad
\mathcal Q_K^{bb}\le\lambda_K c_\beta,\qquad
\left|\langle\mathcal Q_S^{ab}\rangle_\psi\right|
\le\lambda_S\sqrt{c_\alpha c_\beta}\,\|\psi\|^2.
\tag{20}
\]
For the last inequality, apply Cauchy to the two vectors \((T_u^a\psi)_u\) and \((T_u^b\psi)_u\), with the real matrix \(F^S\) between them. No factorization of the state is needed.

For a positive color matrix \(Z\), the one-body operator on a fixed Schur sector has both bounds
\[
0\le d\Gamma(Z\otimes1_r)
\le p_\alpha\|Z\|_{\mathrm{op}}1,
\qquad
\|d\Gamma(Z\otimes1_r)\|
\le\sqrt{c_\alpha}\|Z\|_{\mathrm{HS}}.
\tag{21}
\]
The second follows by expanding \(Z\) in the Hermitian color basis and applying Cauchy to the vector of generators, whose squared norm is \(c_\alpha\). For a Hermitian \(Z\), replace it by \(Z_+\) for an upper bound, and treat the two orientations separately. This gives \(\mathsf L(Z)\le\mathfrak h_{\alpha,\beta}(Z)\) and proves (10). In particular one may keep separate terms \(\mathfrak h(T_S)+\mathfrak h((rB_K-E_K)/\Delta)\), but the combined \(R\) retains any cancellation and is a valid additional bound.

## Coarse specialization

Suppose additionally that the original family has both row/column bounds
\[
\sum_jJ_j^*J_j\le a1,\qquad
\sum_jJ_jJ_j^*\le a1.
\tag{22}
\]
Then \(\sum_j(S_j^2+(iK_j)^2)\le a1\), \(T_S+T_K\le a1\), and \(B_X\le ra1\). In particular \(\lambda_X\le ra\), but that last bound need not be substituted.

Equation (17), together with \(-\lambda_K1\le F^K\le\lambda_K1\) and \(\sum_ut_u^2=n1_n\), gives \(-n\lambda_K1\le E_K\le n\lambda_K1\). Since \(T_K=\sum_j(A_j^K)^2+B_K/r\), the exact coefficient (5) consequently satisfies
\[
\begin{aligned}
R
&=T_S+\frac{B_K}{r}
+\frac{B_K/r-E_K}{\Delta}\\
&\le
\left(1+\frac1{\Delta}\right)a1
+\frac{n\lambda_K}{\Delta}1.
\end{aligned}
\tag{23}
\]
Thus (10), or directly (8), has the useful fallback
\[
\boxed{
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le D+\mathcal M_K
+\left(1+\frac1{\Delta}\right)a\ell
+\frac{(\lambda_S+\lambda_K)C+n\lambda_K\ell}{\Delta}.
}
\tag{24}
\]
This separates the coarse linear occupation allowance from the actual CP norms in the Casimir terms.

If both partitions have at most \(r\) rows and \(r\le n/4\), then \(C\ge n\ell/2\). In that range, (24) implies
\[
\boxed{
\mathcal T_r^*\left(\sum_j\mathsf D(J_j)^*\mathsf D(J_j)\right)
\le D+\mathcal M_K+\frac43a\ell
+\frac{\lambda_S+3\lambda_K}{r^2-1}C.
}
\tag{25}
\]
One may again use \(\mathcal M_K\le b_Kc_\mu\) when (11) holds. If the exact one-body Hilbert–Schmidt bounds are better than \(a\ell\), use (10) instead of this specialization.

For applications it is useful to specify the normalization of the CP map. Defining \(\kappa_X=\lambda_X/r\), its coarse bound is \(\kappa_X\le a\), and the Casimir term in (25) is
\[
\frac{r}{r^2-1}(\kappa_S+3\kappa_K)C.
\tag{26}
\]
An improvement in \(\kappa_X\) over \(a\) is therefore retained without weakening the vacuum coefficient or replacing the one-body matrix by total occupation. Such an improvement must be proved from the actual derivative family; it does not follow from harmonicity alone.

There is also a direct relation between the vacuum trace and the Hermitian one-body term. Since \(0\le T_S\le a1\) and \(\operatorname{Tr}T_S=D/r\),
\[
\|T_S\|_{\mathrm{HS}}\le\sqrt{\frac{aD}{r}},\qquad
\mathsf L(T_S)\le
\min\left\{a\ell,\,
\sqrt{\frac{aD}{r}}\bigl(\sqrt{c_\alpha}+\sqrt{c_\beta}\bigr)\right\}.
\tag{27}
\]
The actual matrix estimate in (9) may be better. Equation (27) is a convenient option when \(D\) is already known and estimating \(a\ell\) alone loses a power of rank.

## Off-diagonal color

An abstract color-support criterion gives a CP norm smaller than its row-square bound. Suppose a Hermitian Kraus family has a common color decomposition \(\mathbb C^n=P\oplus Q\), of dimensions \(d_P,d_Q\), and
\[
C_\xi=
\begin{pmatrix}0&A_\xi\\A_\xi^*&0\end{pmatrix},
\qquad
b_P=\left\|\sum_\xi A_\xi A_\xi^*\right\|_{\mathrm{op}},
\qquad
b_Q=\left\|\sum_\xi A_\xi^* A_\xi\right\|_{\mathrm{op}}.
\tag{28}
\]
Then its map \(\Psi(Z)=\sum_\xi C_\xi ZC_\xi\) satisfies
\[
\boxed{\quad
\|\Psi\|_{\mathrm{HS}\to\mathrm{HS}}
\le\sqrt{b_Pb_Q}.
\quad}
\tag{29}
\]
In contrast, the direct square bound is \(\|\Psi(1_n)\|_{\mathrm{op}}=\max\{b_P,b_Q\}\).

For proof, \(\Psi\) preserves the orthogonal decomposition of matrix space into diagonal and off-diagonal color blocks. On diagonal blocks it exchanges the rectangular completely positive map \(F(Z)=\sum_\xi A_\xi Z A_\xi^*\) and its Hilbert–Schmidt adjoint. Their Schatten-infinity and Schatten-one operator norms are \(b_P,b_Q\), respectively, so interpolation gives \(\|F\|_{\mathrm{HS}\to\mathrm{HS}}\le\sqrt{b_Pb_Q}\). On off-diagonal blocks it exchanges \(G(Z)=\sum_\xi A_\xi Z A_\xi\) and its Hilbert–Schmidt adjoint. For compatible rectangular test matrices \(Y,Z\), two Hilbert–Schmidt Cauchy inequalities give
\[
\begin{aligned}
|\operatorname{Tr}Y^*G(Z)|
&\le
\left(\sum_\xi\|A_\xi^*Y\|_{\mathrm{HS}}^2\right)^{1/2}
\left(\sum_\xi\|ZA_\xi\|_{\mathrm{HS}}^2\right)^{1/2}
\le b_P\|Y\|_{\mathrm{HS}}\|Z\|_{\mathrm{HS}},\\
|\operatorname{Tr}Y^*G(Z)|
&\le
\left(\sum_\xi\|Y A_\xi^*\|_{\mathrm{HS}}^2\right)^{1/2}
\left(\sum_\xi\|A_\xi Z\|_{\mathrm{HS}}^2\right)^{1/2}
\le b_Q\|Y\|_{\mathrm{HS}}\|Z\|_{\mathrm{HS}}.
\end{aligned}
\tag{30}
\]
Thus \(\|G\|_{\mathrm{HS}\to\mathrm{HS}}\le\min\{b_P,b_Q\}\le\sqrt{b_Pb_Q}\). The two orthogonal block decompositions prove (29), including the case where one \(b\) is zero.

This support condition also fixes the lower-order coefficient and bounds its size:
\[
E=\sum_\xi\operatorname{Tr}(C_\xi)C_\xi=0,\qquad
B=\begin{pmatrix}
\sum_\xi A_\xi A_\xi^*&0\\
0&\sum_\xi A_\xi^* A_\xi
\end{pmatrix},\qquad
\|B\|_{\mathrm{HS}}\le
\sqrt{d_Pb_P^2+d_Qb_Q^2}.
\tag{31}
\]
For example, if \(d_P\) stays bounded, \(d_Q\le n\), \(b_P\le L n\), and \(b_Q\le L\), then \(\lambda\le L\sqrt n\) and \(\|B\|_{\mathrm{HS}}\le L\sqrt{d_Pn^2+n}\). These are conditional algebraic consequences, not evaluations for an adaptive frame. If a Kraus family splits into disjoint subfamilies, their CP maps add and their Hilbert–Schmidt operator norms can be summed. This permits separate treatment of a family satisfying (28) and a separately controlled remainder.

## Domain and scope

The formulas are exact on the finite oscillator core and are compressed to the harmonic fixed bidegree subspace only where stated. Tensoring with an identity gives arbitrary external correlations, and linearity gives mixed states. Their fixed bosonic sectors are finite dimensional. Pointwise measurable parameter-dependent families can be integrated under the usual finite-form hypotheses. A varying input section still contributes its own derivative.

The result retains separate evidence requirements: \(D\), the mean passive quadratic form \(\mathcal M_K\), the CP norms \(\lambda_S,\lambda_K\), and the one-body coefficient \(R\). The mean passive form cannot be replaced by a traceless-flavor CP norm. No particular adaptive-frame scaling, globally controlled connection, tube support, full physical Hamiltonian comparison, or BFSS thermal limit is established here.
