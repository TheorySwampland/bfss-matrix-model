# Coherent resolvent transport

A geometric mixture of coherent widths controls the complete symmetrized kinetic operator with coefficient \(H_\sigma(uI+\alpha H_\sigma)^{-1}\). This coefficient arises exactly when a finite pulled Hessian is conjugated back through its coordinate transport. The estimate retains every half-density connection and has the same rank scaling as the fixed-width coherent lemma.

The [entry](../ENTRY.md) was read in full. This note extends [coherent supercharge square](coherent-supercharge-square.md); it does not change that lemma. The statewise weighted kinetic budget is supplied by [coherent weighted supercharge](coherent-weighted-supercharge.md#statewise-extension).

## Resolvent coefficient

Use the full Cartesian boson–fermion space, \(D=9(N^2-1)\), \(T=|P|^2/(2N)\), and fixed-label Clifford matrices satisfying \(\{c_{A,\beta},c_{B,\beta}\}=\delta_{AB}\). Let

\[
0\le H_0(X)\le LI,
\qquad
H_\sigma=e^{\sigma^2\Delta/4}H_0,
\qquad \sigma>0,
\tag{1}
\]

where \(L>0\) and \(H_0\) is only required to be measurable. In this convention, a Gaussian displacement used in the convolution has covariance \(\sigma^2I/2\).

For any smooth real matrix field \(M\), define its complete symmetric kinetic operator

\[
K_{M,\beta}
=\frac1{2\sqrt N}\sum_{A,B}
c_{A,\beta}\{M_{AB},P_B\}.
\tag{2}
\]

The field \(M\) need not be symmetric for this definition or for the coherent CAR estimate: real coefficients make the linear Clifford symbol Hermitian.

Fix \(u>0\) and \(\alpha\ge0\). Set

\[
\begin{aligned}
F&=H_\sigma(uI+\alpha H_\sigma)^{-1},\\
b&=u+\alpha L,\qquad
q=\frac{\alpha L}{b},\qquad
C=I-\frac{H_\sigma}{L}.
\end{aligned}
\tag{3}
\]

Here \(0\le q<1\) and \(0\le C\le I\). The matrix resolvent has the uniformly convergent series

\[
\boxed{
F=\frac1b\sum_{k=0}^\infty q^kH_\sigma C^k
=\frac1u\sum_{k=0}^\infty p_kH_\sigma C^k,
\qquad
p_k=(1-q)q^k.
}
\tag{4}
\]

The weights \(p_k\) form a probability distribution with

\[
\sum_{k=0}^\infty p_k(k+1)
=\frac1{1-q}=\frac bu.
\tag{5}
\]

When \(\alpha=0\), only \(k=0\) contributes.

## Product as a Gaussian average

For each \(k\), take \(k+1\) independent Gaussian vectors \(Z_0,\ldots,Z_k\), each with covariance \(\sigma^2I/2\). Decompose them into their sample mean and centered residuals:

\[
\overline Z=\frac1{k+1}\sum_{j=0}^kZ_j,
\qquad
\delta_j=Z_j-\overline Z.
\tag{6}
\]

The mean is independent of the joint residual vector, with

\[
\operatorname{Cov}(\overline Z)
=\frac{\sigma^2}{2(k+1)}I,
\qquad
\operatorname{Cov}(\delta_i,\delta_j)
=\frac{\sigma^2}{2}
\left(\delta_{ij}-\frac1{k+1}\right)I.
\tag{7}
\]

Define the real matrix field

\[
M_k(Y)
=\mathbb E_\delta\left[
H_0(Y+\delta_0)
\prod_{j=1}^k
\left(I-\frac{H_0(Y+\delta_j)}L\right)
\right],
\tag{8}
\]

where the product is ordered by increasing \(j\). Every factor after the first has operator norm at most one. Therefore

\[
\|M_k(Y)\|_{\rm op}\le L.
\tag{9}
\]

Independence of the original \(Z_j\) first gives the product \(H_\sigma C^k\). Conditioning instead on their common sample mean gives

\[
\boxed{
H_\sigma C^k
=e^{\tau_k^2\Delta/4}M_k,
\qquad
\tau_k=\frac{\sigma}{\sqrt{k+1}}.
}
\tag{10}
\]

This identity is valid for bounded measurable \(H_0\). The residuals in (8) are correlated; their independence is neither assumed nor needed. Although \(M_k\) need not be symmetric, its norm bound suffices. It may also be replaced by \((M_k+M_k^{\mathsf T})/2\), since the left side of (10) is symmetric and this replacement preserves (9).

## Positive mixed-width quantization

Let \(V_{\tau_k}\) be the coherent isometry with Gaussian width \(\tau_k\), using the convention in the [fixed-width lemma](coherent-supercharge-square.md#ambient-formulation). The direct-sum transform

\[
\widetilde V\psi
=\bigl(\sqrt{p_k}\,V_{\tau_k}\psi\bigr)_{k\ge0}
\tag{11}
\]

is again an isometry. On its \(k\)-th phase-space component, use the Hermitian symbol

\[
A_{k,\beta}(x,p)
=\frac1{u\sqrt N}\,c_\beta\cdot M_k(x)p.
\tag{12}
\]

The CAR identity and (9) yield

\[
A_{k,\beta}(x,p)^2
=\frac{|M_k(x)p|^2}{2Nu^2}I
\le\frac{L^2|p|^2}{2Nu^2}I.
\tag{13}
\]

By (4), (10), and the exact first-order anti-Wick identity,

\[
\widetilde V^*M_A\widetilde V
=\frac1u\sum_{k=0}^\infty
p_kK_{H_\sigma C^k,\beta}
=K_{F,\beta}.
\tag{14}
\]

The coherent second-moment identity at width \(\tau_k\) is

\[
\int |p|^2\|V_{\tau_k}\psi\|^2\,d\mu
=\|P\psi\|^2+\frac{D(k+1)}{2\sigma^2}\|\psi\|^2.
\tag{15}
\]

Applying the isometry contraction to (14), then using (5), (13), and (15), proves

\[
\boxed{
\|K_{F,\beta}\psi\|^2
\le\frac{L^2}{u^2}
\left[
q_T[\psi]
+\frac bu\frac{D}{4N\sigma^2}\|\psi\|^2
\right],
\qquad \psi\in H^1.
}
\tag{16}
\]

Thus the finite resolvent only multiplies the coherent variance by \(b/u=1+\alpha L/u\). There is no extra factor of \(D\), and the constants remain continuous as \(\alpha\) tends to zero.

The operator identity (14) includes the entire divergence term in (2). Its domain justification does not require termwise estimates of derivatives of \(H_\sigma\). The fixed-width lemma and (10) imply

\[
\|K_{H_\sigma C^k,\beta}\psi\|
\le L\sqrt{k+1}
\left[q_T[\psi]
+\frac{D}{4N\sigma^2}\|\psi\|^2\right]^{1/2}.
\tag{17}
\]

Since \(\sum_kq^k\sqrt{k+1}<\infty\), the operator series in (14) converges in norm from \(H^1\) to \(L^2\). The coefficient series (4) converges uniformly. Pairing with compact smooth test vectors identifies its differential-operator limit distributionally as the full \(K_F\). Equivalently, the maximal multiplication operator for the direct-sum symbol in (12) has a closed positive square form whose domain contains \(\widetilde V H^1\), by (5) and (15). Its compression supplies the unbounded-symbol positive-map proof directly.

All claims in (14)–(17) are \(H^1\) square-form statements. No equality with a maximal differential-operator domain or essential-self-adjointness theorem is needed.

## Exact finite pullback

Suppose \(H_\sigma=DB_\sigma\), where \(B_\sigma\) is a smooth gradient field. Define

\[
S(X)=uX+\alpha B_\sigma(X),
\qquad
A(X)=DS(X)=uI+\alpha H_\sigma(X),
\qquad
R=S^{-1}.
\tag{18}
\]

Because \(uI\le A\le bI\), \(S\) is a global smooth diffeomorphism. Use the unitary convention of [smooth Moreau quantum transport](smooth-moreau-quantum-transport.md#physical-coordinate-unitary): \((U_F\psi)(F(X))=\det DF(X)^{-1/2}\psi(X)\). For the inverse map \(R=S^{-1}\), this convention gives

\[
(U_R\psi)(X)
=\det A(X)^{1/2}\psi(S(X)).
\tag{19}
\]

The general covariance of a half-density first-order operator is

\[
U_RK_M^{(Y)}U_R^{-1}
=K_{(M\circ S)A^{-\mathsf T}}^{(X)}.
\tag{20}
\]

This follows directly from the chain rule and the determinant factor in (19). In particular, the zeroth-order terms combine into one half of the divergence of the transformed row vector field; they are not discarded.

For the finite pulled field \(M(Y)=H_\sigma(R(Y))\), equation (20) becomes

\[
\boxed{
U_RK_{H_\sigma\circ R,\beta}^{(Y)}U_R^{-1}
=K_{H_\sigma A^{-1},\beta}^{(X)}
=K_{F,\beta}^{(X)}.
}
\tag{21}
\]

The last equality uses that \(A\) is a polynomial in the symmetric matrix \(H_\sigma\), so the two matrices commute. Combining (16) and (21) controls exactly this finite pulled kinetic coefficient after conjugation, with all Jacobian and symmetric-connection terms retained.

If the original field is gauge equivariant, then \(S\), its inverse, and \(U_R\) preserve the physical singlet space. The ambient estimate (16) consequently restricts to physical vectors.

## Weighted consequence

For every real multiplier \(g\) such that \(g\psi\in H^1\), equation (16) gives

\[
\boxed{
\|K_{F,\beta}(g\psi)\|^2
\le\frac{L^2}{u^2}
\left[
q_T[g\psi]
+\frac bu\frac{D}{4N\sigma^2}\|g\psi\|^2
\right].
}
\tag{22}
\]

For a positive density \(\varrho\), the same inequality holds after summing its vector decomposition, provided \(g\varrho g\) is trace class and has finite kinetic form. No stationarity of \(\varrho\) is required.

In particular, take \(\sigma^2=a/N\) and the exterior weight \(g_R=f_R/\sqrt W\) from [coherent weighted supercharge](coherent-weighted-supercharge.md), so that \(\|g_R\|_\infty\le1/(NR)\). Equation (22) yields

\[
\frac1{16}\sum_\beta
\|K_{F,\beta}g_R\|_\varrho^2
\le\frac{L^2}{u^2}
\left[
\operatorname{Tr}(\varrho g_RTg_R)
+\frac{9b}{4uaR^2}
\right].
\tag{23}
\]

The established statewise weighted kinetic budget therefore makes the right side at most

\[
C_{u,\alpha,L,\chi}
\left[
\frac{u_\varrho}{R^2}
+\frac1R
+\frac1{N^4R^4}
+\frac1{aR^2}
\right],
\qquad
u_\varrho=\frac{\operatorname{Tr}(\varrho H_s)}{N^2}.
\tag{24}
\]

The constant is uniform when \(u\) stays in a compact positive interval and \(\alpha,L\) stay bounded. For the finite target-side weight, conjugation replaces \(g(Y)\) by \(g(S(X))\); any comparison with \(g_R(X)\) must retain that change. Equations (21)–(24) settle the kinetic coefficient extension. The multiplication part of a finite transported supercharge and the chosen radial weight remain part of the full transport comparison.
