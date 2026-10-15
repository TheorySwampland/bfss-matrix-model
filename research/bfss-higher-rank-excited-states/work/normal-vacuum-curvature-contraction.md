# Normal vacuum curvature contraction

Date: 2026-10-16. Status: exact finite-matrix contractions remove the apparent linear-curvature contribution to the true-normal fast-vacuum diagonal for every fixed partition. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full. The previously saved vacuum and reduction notes are unchanged.

## Result

Use the real skew external color matrices $K_i$, $S=-\sum_iK_i^2\asymp\rho^2$, and the true-normal Gaussian/fermion line from [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md). Put

$$
C_{ij}=[K_i,K_j],\qquad
\mathcal C=\sum_{i<j}C_{ij}\otimes\gamma^{ij},\qquad
\|C_{ij}\|+\|\mathcal C\|\le C\kappa.
\tag{1}
$$

The external color dimension is fixed; constants depend on it and on the fixed gap margins. The real gamma matrices obey $\{\gamma^i,\gamma^j\}=2\delta_{ij}$, and $\gamma^{ij}=\gamma^i\gamma^j$ for $i<j$. Define

$$
\mathcal D=\sum_iK_i\otimes\gamma^i,\qquad
W=S^{1/2}\otimes I_{16},\qquad
F=|\mathcal D|,\qquad
X=F-W,\qquad J=\mathcal D F^{-1}.
\tag{2}
$$

Here $W,F\asymp\rho$ and $\|X\|\le C\kappa/\rho$. The actual fermion discrepancy is

$$
\Delta M_N=\widetilde M_N-V_{F,f}
=-\frac{i}{16}\theta_f^T
\operatorname{skew}\!\left(\mathcal D W^{-2}\mathcal C\right)\theta_f.
\tag{3}
$$

For the normalized product vacuum $\chi=\chi_B\psi_F$,

$$
\boxed{
\langle\Delta M_N\rangle_\chi
=\frac1{32}\operatorname{Tr}_{f}
\left(W^{-1}X^2+W^{-2}XFX\right)
\ge0,
\qquad
\langle\Delta M_N\rangle_\chi\le C\frac{\kappa^2}{\rho^3}.
}
\tag{4}
$$

The two traces in (4) are nonnegative. The formula is exact, not just a first-order expansion. The separate actual bosonic child-curvature term also has the improved diagonal bound

$$
\boxed{
|\langle\mathcal C_B(Y)\rangle_\chi|
\le C\frac{\kappa^2}{\rho^3}.
}
\tag{5}
$$

Consequently the entire actual frozen quadratic part satisfies

$$
\boxed{
H_{{\rm actual},f}=H_{\rm ext}+\mathcal C_B-\Delta M_N,
\qquad
|\langle\chi,H_{{\rm actual},f}\chi\rangle|
\le C\frac{\kappa^2}{\rho^3}.
}
\tag{6}
$$

The assertion concerns vacuum compression. The vector norms $\|\Delta M_N\chi\|$, $\|\mathcal C_B\chi\|$, and $\|H_{{\rm actual},f}\chi\|$ may still be of order $\kappa/\rho$. No improved mixed-block norm follows from (4)--(6).

## Fermion covariance and exact trace

Use the canonical normalization $\{\theta_a,\theta_b\}=\delta_{ab}$. The annihilation equation

$$
\theta_f\cdot(ia-Ja)\psi_F=0
\tag{7}
$$

gives

$$
\langle\theta_a\theta_b\rangle_{\psi_F}
=\tfrac12(\delta_{ab}-iJ_{ab}),\qquad
\langle\theta_f^TA\theta_f\rangle_{\psi_F}
=\tfrac i2\operatorname{Tr}_f(AJ)
\tag{8}
$$

for a real skew matrix $A$. This follows by putting the orthogonal complex structure into two-dimensional canonical planes and applying (7) and the CAR in each plane. Its sign can also be checked against the physical fast Yukawa energy:

$$
V_{F,f}=-\tfrac i2\theta_f^T\mathcal D\theta_f,
\qquad
\langle V_{F,f}\rangle=-\tfrac14\operatorname{Tr}_fF.
\tag{9}
$$

Only the skew part in (3) contributes, and $\operatorname{Tr}(\operatorname{skew}(A)J)=\operatorname{Tr}(AJ)$. Since $\mathcal D$ commutes with $F$ and $\mathcal D^2=-F^2$, cyclicity gives

$$
\begin{aligned}
\langle\Delta M_N\rangle
&=\frac1{32}\operatorname{Tr}_f(\mathcal D W^{-2}\mathcal C J)\\
&=-\frac1{32}\operatorname{Tr}_f(W^{-2}\mathcal C F).
\end{aligned}
\tag{10}
$$

The Clifford square is $F^2=W^2-\mathcal C$. The prospective linear-curvature contraction vanishes exactly:

$$
\operatorname{Tr}_f(W^{-2}\mathcal C W)
=\operatorname{Tr}_f(W^{-1}\mathcal C)=0,
\tag{11}
$$

because $W^{-1}=S^{-1/2}\otimes I_{16}$ and every $\gamma^{ij}$ has spinor trace zero. Thus (10) equals $-\operatorname{Tr}(W^{-2}\mathcal C X)/32$. Substitute
$\mathcal C=-WX-XW-X^2$ and combine the last two terms:

$$
-\operatorname{Tr}(W^{-2}\mathcal C X)
=\operatorname{Tr}(W^{-1}X^2)
+\operatorname{Tr}(W^{-2}X(W+X)X).
\tag{12}
$$

This is (4), since $W+X=F>0$. Its quantitative version is

$$
0\le\langle\Delta M_N\rangle
\le\frac1{32}
\bigl(\|W^{-1}\|+\|W^{-2}\|\,\|F\|\bigr)\|X\|_{\rm HS}^2.
\tag{13}
$$

The Sylvester identity $FX+XW=-\mathcal C$ supplies $\|X\|\le C\kappa/\rho$, proving the asserted order with the exact normalization factor in (13). No assumption that the actual fast line is a supersymmetric kernel enters this contraction.

## Leading quadratic coefficient

Let $\mathcal L_W(Y)=WY+YW$. The identity
$\mathcal L_W(X)=-\mathcal C-X^2$ gives

$$
\begin{aligned}
X&=-\mathcal L_W^{-1}\mathcal C+O(\kappa^2/\rho^3),\\
\langle\Delta M_N\rangle
&=\frac1{32}\operatorname{Tr}_f
\left(W^{-2}\mathcal C\,\mathcal L_W^{-1}\mathcal C\right)
+O(\kappa^3/\rho^5).
\end{aligned}
\tag{14}
$$

This expansion is valid for the small relative curvature already assumed in the separated cone. If $w_a$ are the eigenvalues of $S^{1/2}$ in a real orthonormal color basis, spinor trace orthogonality gives the explicit leading coefficient

$$
\frac12\sum_{a,b}\sum_{i<j}
\frac{|(C_{ij})_{ab}|^2}{w_a^2(w_a+w_b)}.
\tag{15}
$$

For a scalar-frequency color block $S^{1/2}=\omega I$, this reduces to
$\frac1{4\omega^3}\sum_{i<j}\|C_{ij}\|_{\rm HS}^2$.
Equation (15) is nonnegative and generally nonzero. The improvement is cancellation of the linear term, not vanishing of the frozen discrepancy itself.

## Constrained bosonic covariance

Return to the spatial color space $\mathbb R^9\otimes\mathfrak n$. Write

$$
Lw=(K_iw)_i,\qquad
\Pi=I-LS^{-1}L^*,\qquad
N_b=\ker L^*,\qquad
W_b=I_9\otimes S^{1/2},\qquad
\Omega=(\Pi W_b\Pi)|_{N_b}.
\tag{16}
$$

Define $U=S^{-1/2}$, $G=L^*(I_9\otimes U)L=-\sum_iK_iUK_i$, and extend the inverse frequency from $N_b$ by zero:

$$
A=\Pi\Omega^{-1}\Pi.
\tag{17}
$$

The exact constrained-inverse formula is

$$
\begin{aligned}
A&=W_b^{-1}-W_b^{-1}LG^{-1}L^*W_b^{-1},\\
A_{ij}&=\delta_{ij}U+UK_iG^{-1}K_jU.
\end{aligned}
\tag{18}
$$

Indeed the first expression is symmetric, is annihilated by $L^*$, and satisfies $AW_bv=v$ for $v\in N_b$. It is therefore precisely the inverse of the compressed positive frequency. The plus sign in its second line comes from $L_j^*=-K_j$.

For the normalized Gaussian with exponent $-Y^T\Omega Y/2$, one has
$\langle Y_iY_j^T\rangle=A_{ij}/2$. The actual child-curvature potential, in the real invariant trace metric, is

$$
\mathcal C_B(Y)
=\sum_{i<j}\langle F_{ij},[Y_i,Y_j]_{\mathbb R}\rangle
=\sum_{i<j}\langle C_{ij}Y_i,Y_j\rangle.
\tag{19}
$$

Here $\operatorname{ad}_{F_{ij}}|_{\mathfrak n}=C_{ij}$. Since $A_{ji}=A_{ij}^T$ and $C_{ij}$ is skew, its vacuum contraction is exactly

$$
\boxed{
\langle\mathcal C_B\rangle
=\frac14\sum_{i<j}
\operatorname{Tr}_{\mathfrak n}
\left[C_{ij}(A_{ij}-A_{ji})\right].
}
\tag{20}
$$

In particular the sign in (20) follows from $\mathcal C_B=\langle C_{ij}Y_i,Y_j\rangle$; it would reverse if that curvature potential were defined with the opposite bracket convention.

## Bosonic quadratic order

The finite gap bounds imply $U=O(\rho^{-1})$, $G\asymp\rho$, and $G^{-1}=O(\rho^{-1})$. Moreover,

$$
[K_i,U]=O(\kappa/\rho^2),\qquad
[K_i,G]=O(\kappa),\qquad
[K_i,G^{-1}]=O(\kappa/\rho^2).
\tag{21}
$$

For the first estimate, use the Sylvester equation for $[K_i,S^{1/2}]$ and $[K_i,S]=O(\rho\kappa)$, then multiply by $U$ on both sides. For the second, differentiate $G=-\sum_jK_jUK_j$ by the commutator with $K_i$ and use the first estimate. The inverse commutator proves the third.

Equation (18) consequently gives the exact antisymmetric-block identity

$$
\begin{aligned}
A_{ij}-A_{ji}
&=U\bigl(K_iG^{-1}K_j-K_jG^{-1}K_i\bigr)U\\
&=U\left(G^{-1}C_{ij}
+[K_i,G^{-1}]K_j-[K_j,G^{-1}]K_i\right)U\\
&=O(\kappa/\rho^3).
\end{aligned}
\tag{22}
$$

Contracting (22) with the remaining $C_{ij}$ in (20) proves (5). This is a separate bosonic cancellation: its Gaussian covariance is symmetric in the spatial indices to zeroth curvature order. No sign for (20) is required or asserted.

## Entire frozen diagonal

The explicit normal-charge defect in the vacuum construction gives

$$
\langle\chi,H_{\rm ext}\chi\rangle
=\frac1{16}\sum_\alpha\|E_\alpha\chi\|^2
\le C\kappa^2/\rho^3.
\tag{23}
$$

Combining (23) with the exact identity in (6), (4), and (5) proves the actual frozen diagonal estimate. This combination does not identify the Gaussian as an exact eigenline of the actual frozen quadratic operator or give a sign for its expectation.

For a fixed even fast cutoff and renormalization, the fermionic contraction (4) is unchanged exactly. The bosonic covariance and (23) change only by polynomial factors times an exponentially small Gaussian tail, hence by $O_M(\rho^{-M})$ for any prescribed $M$ on the fixed relative cone. The same cutoff keeps the actual triangle cubic and linear fast Yukawa terms odd in $Y$, so

$$
P V_3P=P V_F(Y)P=0,\qquad
|\langle V_Y\rangle|\le C\rho^{-2}.
\tag{24}
$$

These statements retain every external triangle and every child; the fixed finite partition changes only constants.

The displayed formulas are smooth on the gapped cone. If $\dot K$ is a parameter variation and $\dot C$ the actual variation of the collection $[K_i,K_j]$, differentiating the two new contractions gives the useful first-variation bound

$$
|\partial\langle\Delta M_N\rangle|
+|\partial\langle\mathcal C_B\rangle|
\le C\left(
\frac{\kappa\|\dot C\|}{\rho^3}
+\frac{\kappa^2\|\dot K\|}{\rho^4}\right).
\tag{25}
$$

One way to see this is to express $X$ by its positive Sylvester inverse and each commutator in (21) by its corresponding Sylvester or inverse identity. Both contractions are then quadratic in the curvature matrices with smooth gapped coefficients homogeneous of degree $-3$ in $K$. Differentiating those coefficients costs one inverse radius. Curvature derivatives must be retained; (25) does not assert a bound obtained by differentiating $\kappa^2/\rho^3$ while treating $\kappa$ as constant.

The result improves the frozen scalar compression used in a real retained block. The finite-$Y$ metric, affine Gauss-spin term, density, slow-fast connection, and the interaction generated by complementary elimination are separate contributions. Their vacuum contractions and weighted operator estimates are not supplied by (6). In particular an arbitrary-rank four-weight interaction or full interacting threshold $C^1$ response does not follow from this calculation alone.
