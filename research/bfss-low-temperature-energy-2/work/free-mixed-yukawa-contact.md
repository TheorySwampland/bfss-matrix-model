# Free mixed Yukawa contact

The contact term from the mixed two-Yukawa, one-quartic trace derivative is of order \(N^2\) in the exact free singlet state. More precisely, for \(d=N^2-1\) and \(0\le q\le1/4\),

\[
\left|\left\langle[T,[T,V]]\right\rangle_0
-\frac{1536}{5}d\right|\le Cq\,d,
\tag{1}
\]

with a constant independent of rank. The proof uses conditional bosonic Gaussian contraction and Hilbert–Schmidt bounds for exact fermion insertions. It requires only the established pair inverse-cosine second moment. It does not assume positivity of a twisted fermion trace.

The [entry](../ENTRY.md) was read in full. The oscillator, physical singlet state and Yukawa conventions are those of the [first interaction coefficient](free-interaction-coefficient.md). The [free holonomy antipodal moment](free-holonomy-antipodal-moment.md) and [free fermion Casimir](free-fermion-casimir.md) supply the two uniform inputs used below. The Markdown style skill was applied. The deductions have not undergone independent review.

## Contact operator

Write \(A=(I,a)\), with \(1\le I\le9\) and \(1\le a\le d\). Let

\[
C=\sum_A a_AB_A,\qquad
T=\frac{C^\dagger-C}{\sqrt{2N}}
=-\frac1N\sum_A B_A\partial_A,
\qquad
B_{Ia}=J(\Gamma^I\otimes T_a),
\qquad
J(M)=\frac i2\psi^{\mathsf T}M\psi.
\tag{2}
\]

Here \((T_a)_{bc}=f_{abc}\) is real antisymmetric, whereas the displacement generator \(T\) is an operator on the full boson–fermion space. The oscillator has mass \(N\), frequency one, and coordinate \(x_A=(a_A+a_A^\dagger)/\sqrt{2N}\). Thus \(T\) is anti-Hermitian on the common polynomial core and \([T,H_0]=-F\).

The actual bosonic quartic \(V\) is a scalar multiplication operator. Put \(V_A=\partial_AV\) and \(V_{AB}=\partial_A\partial_BV\). Direct differentiation gives

\[
\begin{aligned}
[T,V]&=-\frac1N\sum_A B_AV_A,\\
B_V:=[T,[T,V]]
&=\frac1{N^2}\sum_{A,B}
\left(B_AB_BV_{AB}+[B_A,B_B]V_B\partial_A\right).
\end{aligned}
\tag{3}
\]

All identities below can be read on the Schwartz core and then in the free thermal trace. The insertions are finite polynomials in coordinates and derivatives, with finite-dimensional fermion coefficients, so their finite-rank oscillator traces exist. No conjugation by an unbounded exponential is needed. The symmetry of \(V_{AB}\) and antisymmetry of \([B_A,B_B]\) also give \(\sum_{A,B}[B_A,B_B]V_{AB}=0\), as required for the formal adjoint of the second term in (3).

## Conditional covariance

The free physical expectation is the normalized trace with the singlet projection and occupation weight \(q^Q\). Its positive Haar law is

\[
d\mu_{N,q}(U)
=\mathcal D_N(q)^{-1}
\det(1+R)^8\det(1-qR)^{-9}\,dU.
\tag{4}
\]

Use the inverse-action convention \(\widehat U_B^{-1}a\widehat U_B=Ra\) and \(\widehat U_F^{-1}\psi\widehat U_F=R\psi\) on color indices. This fixes all transposes below. It is obtained from the other usual adjoint convention by replacing the Haar variable \(U\) with \(U^{-1}\), which leaves (4) and all actual expectations unchanged. The matrix \(R\) is real orthogonal in the real adjoint basis.

For one bosonic spatial flavor, define

\[
M=qR(1-qR)^{-1},\qquad
K=1+M+M^{\mathsf T}
=(1-q^2)(1-qR)^{-1}(1-qR^{\mathsf T})^{-1},
\qquad
k=\frac{1+q}{1-q}.
\tag{5}
\]

Normalized twisted boson contractions are

\[
\begin{aligned}
\langle a_a a_b^\dagger\rangle_{B,U}&=(1+M)_{ab},&
\langle a_a^\dagger a_b\rangle_{B,U}&=(M^{\mathsf T})_{ab},\\
\langle x_ax_b\rangle_{B,U}&=\frac{K_{ab}}{2N},&
E_{ca}:=\langle x_c\partial_a\rangle_{B,U}
&=-\frac12\delta_{ca}+A_{ca},\qquad
A=\frac{M^{\mathsf T}-M}{2}.
\end{aligned}
\tag{6}
\]

Different spatial flavors are independent in this conditional Gaussian calculation. The position covariance is positive, and

\[
0\prec K\preceq k1,\qquad
\|K-1\|\le\frac{2q}{1-q},\qquad
A^{\mathsf T}=-A,\qquad
\|A\|\le\frac{q}{1-q}.
\tag{7}
\]

For the fermions, away from the zero set of their character, put

\[
W=(1+R)^{-1},\qquad
\langle\psi_\alpha^a\psi_\beta^b\rangle_{F,U}
=\delta_{\alpha\beta}W_{ab},\qquad
W+W^{\mathsf T}=1.
\tag{8}
\]

This conditional fermion functional need not be positive. The real matrix \(W\) is normal, and its transpose is its Hilbert-space adjoint in the real adjoint basis. Let \(C_2\ge1\) be a uniform constant from the [pair moment theorem](free-holonomy-antipodal-moment.md#uniform-moment-and-sharp-threshold). The neutral and root eigenvalues of \(R\) give

\[
\begin{aligned}
\|W\|_{\mathrm{HS}}^2
&=\frac14\left[(N-1)+\sum_{i\ne j}
\sec^2\frac{\theta_i-\theta_j}{2}\right],\\
\mathbb E_\mu\|W\|_{\mathrm{HS}}^2
&\le\frac{dC_2}{4},\qquad
\mathbb E_\mu\|W\|_{\mathrm{HS}}
\le\frac12\sqrt{dC_2}.
\end{aligned}
\tag{9}
\]

The singular set in (8) has zero Haar measure. The original unnormalized insertion traces extend across it; (9) justifies the absolute estimates used here after integration.

## Bosonic Hessian

For each fixed \(I\), direct differentiation of

\[
V=\frac N2\sum_{I<J}
\sum_{a,b,a',b',c}
f_{abc}f_{a'b'c}
x_I^ax_I^{a'}x_J^bx_J^{b'}
\tag{10}
\]

and Gaussian contraction give

\[
\langle V_{Ia,Jb}\rangle_{B,U}=\delta_{IJ}H_{ab},
\qquad
H=4\Lambda(K),
\qquad
\Lambda(K)_{ab}
=\sum_{c,e,r}f_{acr}f_{ber}K_{ce}.
\tag{11}
\]

For \(I=J\), the eight other spatial flavors give \(8N\) times their covariance \(K/(2N)\), producing the factor four. For \(I\ne J\), the remaining position product uses distinct centered spatial flavors and has zero expectation.

The map \(\Lambda\) is positive on real symmetric matrices and \(\Lambda(1)=2N1\), by the color normalization \(\sum_{c,r}f_{acr}f_{bcr}=2N\delta_{ab}\). Thus \(H\) is real symmetric and

\[
\|H\|\le8Nk,\qquad
\|H-8N1\|\le8N\|K-1\|
\le\frac{16Nq}{1-q}.
\tag{12}
\]

The same Gaussian Wick rule, with the derivative placed on the right as in (3), gives the exact additional identity

\[
\langle V_{Ib}\partial_{Ia}\rangle_{B,U}
=\sum_c\langle V_{Ib,Ic}\rangle_{B,U}
\langle x_{Ic}\partial_{Ia}\rangle_{B,U}
=(HE)_{ba}.
\tag{13}
\]

Indeed, the derivative contracts with one of the three position factors in the cubic polynomial \(V_{Ib}\); the sum of those three choices is its derivative \(V_{Ib,Ic}\).

## Hessian contact

For antisymmetric one-particle matrices \(P,Q\), fermion Wick contraction with zero bilinear means gives

\[
\langle J(P)J(Q)\rangle_{F,U}
=-\frac12\operatorname{tr}
\left[P(1_{16}\otimes W)Q(1_{16}\otimes W^{\mathsf T})\right].
\tag{14}
\]

The means of the \(B_{Ia}\) vanish because \(\operatorname{tr}\Gamma^I=0\). Since \(\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\), their spatial sum is the color matrix

\[
F_{ab}(U):=\sum_I\langle B_{Ia}B_{Ib}\rangle_{F,U}
=-72\operatorname{tr}(T_aWT_bW^{\mathsf T}).
\tag{15}
\]

No positivity of \(F(U)\) is used. To bound its trace norm, observe that

\[
-\operatorname{tr}(T_aWT_bW^{\mathsf T})
=\langle T_aW,WT_b\rangle_{\mathrm{HS}},
\qquad
\sum_aT_a^*T_a=2N1.
\tag{16}
\]

Both families on the right have summed squared Hilbert–Schmidt norm \(2N\|W\|_{\mathrm{HS}}^2\). The trace-norm bound for a product of two Hilbert–Schmidt maps therefore gives

\[
\|F(U)\|_1\le144N\|W\|_{\mathrm{HS}}^2.
\tag{17}
\]

Let \(B_V^{\mathrm H}\) be the first summand in (3). Equations (11), (12) and (17) imply

\[
\begin{aligned}
|\langle B_V^{\mathrm H}\rangle_U|
&\le1152k\|W\|_{\mathrm{HS}}^2,\\
|\langle B_V^{\mathrm H}\rangle_0|
&\le288kC_2d.
\end{aligned}
\tag{18}
\]

The absolute value is taken after the conditional fermion trace; the final integration uses the positive law (4).

## Derivative contact

The exact bilinear commutator from the first-coefficient source is

\[
[B_{Ia},B_{Jb}]
=-i\delta_{IJ}f_{abc}G_c
+iJ(\Gamma^{IJ}\otimes\{T_a,T_b\}),
\qquad G_c=J(1_{16}\otimes T_c).
\tag{19}
\]

The second term has zero conditional fermion mean, since \(\operatorname{tr}\Gamma^{IJ}=0\). Define

\[
g_c(U)=\langle G_c\rangle_{F,U}
=-8i\operatorname{tr}(T_cW),
\qquad
j_c(U)=\sum_{I,a,b}f_{abc}
\langle V_{Ib}\partial_{Ia}\rangle_{B,U}.
\tag{20}
\]

The orthogonality \(\operatorname{tr}(T_c^*T_e)=2N\delta_{ce}\) and Bessel's inequality give

\[
\|g\|_2\le8\sqrt{2N}\|W\|_{\mathrm{HS}}.
\tag{21}
\]

By (13), \(j_c=9\operatorname{tr}(T_cHE)\). The term \(-H/2\) in \(HE\) is symmetric, so its contraction with the antisymmetric \(T_c\) vanishes. Consequently

\[
\begin{aligned}
j_c&=9\operatorname{tr}(T_cHA),\\
\|j\|_2
&\le9\sqrt{2N}\|HA\|_{\mathrm{HS}}
\le72N\sqrt{2Nd}\,k\frac{q}{1-q}.
\end{aligned}
\tag{22}
\]

Let \(B_V^{\mathrm D}\) be the second summand in (3). Its conditional expectation is \(-iN^{-2}\sum_cg_cj_c\), and hence

\[
\begin{aligned}
|\langle B_V^{\mathrm D}\rangle_U|
&\le1152\sqrt d\,k\frac{q}{1-q}\|W\|_{\mathrm{HS}},\\
|\langle B_V^{\mathrm D}\rangle_0|
&\le576k\frac{q}{1-q}\sqrt{C_2}\,d.
\end{aligned}
\tag{23}
\]

This is an actual projected-trace estimate. The quantities in (20) can be complex, and no pointwise positive fermion density is asserted.

## Uniform vacuum limit

Combining (18) and (23) first gives the direct bound

\[
\boxed{
|\langle B_V\rangle_0|
\le d\left[288kC_2
+576k\frac{q}{1-q}\sqrt{C_2}\right].
}
\tag{24}
\]

For the stronger claim (1), split \(H=8N1+(H-8N1)\) in the Hessian contribution. The constant part is exactly \((8/N)\langle S\rangle_0\), where \(S=\sum_{I,a}B_{Ia}^2\). The [flavor identity and free charge bound](free-fermion-casimir.md) state

\[
\langle S\rangle_0
=\frac{192}{5}Nd-\frac35\langle C_{\mathrm F}\rangle_0,
\qquad
0\le\langle C_{\mathrm F}\rangle_0
\le18Nd\frac{q}{(1-q)^2}.
\tag{25}
\]

Thus the baseline differs from \(1536d/5\) by at most \((432/5)dq/(1-q)^2\). Equations (12), (17) and (9) bound the remaining Hessian contribution by \(576C_2dq/(1-q)\). Adding (23) proves the explicit estimate

\[
\boxed{
\left|\langle B_V\rangle_0-\frac{1536}{5}d\right|
\le qd\left[
\frac{432}{5(1-q)^2}
+\frac{576C_2}{1-q}
+\frac{576(1+q)\sqrt{C_2}}{(1-q)^2}
\right].
}
\tag{26}
\]

For \(q\le1/4\), the bracket is at most \(768/5+768C_2+1280\sqrt{C_2}\), proving (1). At \(q=0\), \(K=1\), \(H=8N1\), \(A=0\), and the fermion state is the maximally mixed singlet state. Hence the exact endpoint value is

\[
\boxed{\langle B_V\rangle_{q=0}=\frac{1536}{5}(N^2-1).}
\tag{27}
\]

The estimate concerns this free contact expectation. It does not bound the interacting remainder or establish a full-sequence limit of the coefficient after division by \(N^2\). The accompanying [physical second-coefficient calculation](free-physical-second-coefficient.md) uses this contact together with the remaining connected covariances.
