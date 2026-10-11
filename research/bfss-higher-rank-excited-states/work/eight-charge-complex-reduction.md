# Complex-charge reduction

Date: 2026-10-12. Status: new algebraic reduction, pending independent review. This supplements the [eight-charge trial](superspin-eight-charge-trial.md). It evaluates neither the full norm polynomial nor a binding energy.

## Result

Order the eight positive-$h$ charges with the six $h=1/2$ charges on the left and the two $h=3/2$ charges $q_0,q_1$ on the right. A change from another fixed order affects only the common phase. Write $q_t=K_t+gV_t$ and let $s$ be the seed vacuum. With the conventions below,

$$
\boxed{
q_0q_1\bigl(f(r^2)s\bigr)
=6igW(Z)f'(r^2)s+g^2f(r^2)\,u_0\wedge u_1.
}
\tag{1}
$$

Here $f'$ differentiates the single scalar argument, $Z_j=X_{2j-1}+iX_{2j}$ for $j=1,2,3$, and

$$
W(Z)=\operatorname{Tr}\bigl(Z_1[Z_2,Z_3]_{\mathbb R}\bigr),
\qquad
[A,B]_{\mathbb R}=(AB-BA)/i,
\tag{2}
$$

with this real Lie bracket extended complex-linearly. The two creation vectors are

$$
u_t=-\sum_{1\leq i<j\leq3}\sum_A
[Z_i,Z_j]_{\mathbb R}^A\,\eta_{ij,t}^A.
\tag{3}
$$

The orthonormal one-particle states $\eta_{ij,t}^A$ have first-three spinor bits equal to one precisely at $i,j$, fourth bit $t$, and color $A$. Thus $u_t$ is the gradient of the cubic superpotential, after identifying $\Lambda^2\mathbb C^3$ with the dual three-dimensional space. The wedge in (1) is in the seed's fermion Fock representation.

In particular, for $A_\omega=e^{-\omega r^2/2}$,

$$
\boxed{
q_0q_1(A_\omega s)
=A_\omega\bigl(-3i\omega gW\,s+g^2u_0\wedge u_1\bigr).
}
\tag{4}
$$

The coefficient $-3i$ uses Hermitian-orthonormal charge spinors and the source normalization $\{\theta_r,\theta_s\}=\delta_{rs}$. There is no additional $\sqrt2$ factor. Multiplying charge spinors by phases multiplies both terms of (4) by their common product phase.

## Normalization

Take the Jordan–Wigner spinor basis $e_b$, $b\in\{0,1\}^4$, with

$$
\gamma^{2j-1}=\sigma_z^{\otimes(j-1)}\otimes\sigma_x\otimes I^{\otimes(4-j)},
\qquad
\gamma^{2j}=\sigma_z^{\otimes(j-1)}\otimes\sigma_y\otimes I^{\otimes(4-j)}.
$$

The symmetric invariant bilinear metric in this complex basis is

$$
C=\gamma^2\gamma^4\gamma^6\gamma^8,
\qquad C^t=C,\quad C^2=I,\quad
(\gamma^I)^tC=C\gamma^I.
\tag{5}
$$

It is compatible with the unit Hermitian norm. The fermionic linear forms obey $\{\theta(v),\theta(w)\}=v^tCw$, and $\theta(v)^*=\theta(C\bar v)$. The same adjoint operation holds for the charge parameter. For a unit basis vector $v=e_b$,

$$
v^tC(C\bar v)=1,
\qquad \{D_v,D_v^*\}=2H.
\tag{6}
$$

Positive-$h$ coefficient spinors have at most one bit equal to one among the first three bits and are seed annihilators. The top charge parameters are $v_t=e_{000t}$. Their bilinear self-pairings and mutual pairing vanish. The lower-spinor coefficient vectors in (3) are creation operators of unit norm.

Equivalently, a unitary frame $B$ in a real gamma representation satisfies $B^tB=C$. Then $Bv_t$ are Hermitian-orthonormal complex parameters for the original real charges. The [bounded identity check](eight-charge-complex-check.py) constructs exactly this frame from `gamma_matrix()` in the existing Yukawa probe, so the normalization is also matched directly to that implementation.

## Pair calculation

Every $\gamma^Iv_t$ is a positive-$h$ seed annihilator. Consequently

$$
K_t\bigl(a(X)s\bigr)=0
\tag{7}
$$

for every scalar amplitude $a$. The creation projection of $V_ts$ comes only from gamma products that flip two of the first three bits. Expanding the odd and even coordinates combines their coefficients into $[Z_i,Z_j]_{\mathbb R}$, giving exactly $u_t$.

Only $gK_0V_1$ and $g^2V_0V_1$ can survive in the pair acting on a scalar seed. When the kinetic derivative hits a bracket coefficient, its color contraction contains a repeated index in an antisymmetric structure constant and is zero. The remaining mixed contraction is

$$
\sum_{I,A}X_I^A
\left\langle s,\theta(\gamma^Iv_0)\,
\theta\!\left(-\sum_{J<K}\gamma^{JK}v_1
[X_J,X_K]_{\mathbb R}^A\right)s\right\rangle
=-3W.
\tag{8}
$$

The three nonzero cyclic contractions supply the Euler factor three of the cubic $W$. Combining (8) with $-i\partial_{IA}f(r^2)=-2iX_I^Af'(r^2)$ gives the first term of (1).

The two-potential product has the two-creation component $u_0\wedge u_1$. Its possible scalar component pairs a bracket $[Z_i,Z_j]$ with a bracket $[Z_k,Y]$, where $Y$ is one of $X_7,X_8,X_9$. Up to a common spinor coefficient it is

$$
\sum_{\mathrm{cyclic}\ (i,j,k)}
\operatorname{Tr}\bigl([Z_k,Y]_{\mathbb R}[Z_i,Z_j]_{\mathbb R}\bigr)=0.
\tag{9}
$$

Trace invariance and the Jacobi identity give the last equality. This proves (1), including absence of any $g^2$ scalar term.

This reduction is not a scalar similarity between free and interacting charges. Conjugating $K_t$ by a scalar multiplication operator preserves its purely annihilating fermion coefficient, whereas $V_t$ has the nonzero creation part (3). The remaining six charges still act on both summands of (4); their derivative and contraction terms cannot be discarded.

## Leading interaction coefficient

Use the scaled variables of the trial note, so $\omega=1$ inside the Gaussian and $g=\omega_{\mathrm{physical}}^{-3/2}$. Let $K_1,\ldots,K_6$ now denote the six middle free charges in the chosen order. Equation (4) gives

$$
\Phi_1:=e^{-|Y|^2/2}F_1(Y)
=-\frac{3i}{16}
K_1\cdots K_6\left(W(Y)e^{-|Y|^2/2}s\right).
\tag{10}
$$

Thus $F_0=0$ but **$F_1\ne0$**. Indeed its degree-nine, six-created-fermion component is $W$ times the wedge of the six linear free-charge creation vectors, with the nonzero common coefficient in (10). At the embedded SU(2) configuration $Y_1=T_1,Y_3=T_2,Y_5=T_3$, with an orthonormal color triple, the six-vector Gram matrix is $2I_6$, whose determinant is $64$. Also $W=\operatorname{Tr}(T_1[T_2,T_3]_{\mathbb R})\ne0$. Derivatives hitting $W$ or another coefficient lower polynomial degree; fermion contractions lower exterior degree. Neither can cancel this component. Therefore $\deg F_1=9$, and the minimum interaction order is exactly one.

The parity statement already proved in the trial note implies

$$
N_0(g)=g^2\|\Phi_1\|^2+O(g^4),
\qquad \|\Phi_1\|^2>0.
\tag{11}
$$

There is also an exact kinetic coefficient. The cubic $W$ is homogeneous and harmonic, so its Fourier transform against the unit Gaussian is a constant phase times $W(P)e^{-|P|^2/2}$. The six free charges become six Clifford factors linear in $P$. Hence $\widehat\Phi_1(P)$ is a homogeneous degree-nine spinor polynomial times $e^{-|P|^2/2}$. Radial integration in $D=72$ coordinates gives

$$
\boxed{
\frac{\tfrac12\|\nabla\Phi_1\|^2}{\|\Phi_1\|^2}
=\frac{D+18}{4}=\frac{45}{2}.
}
\tag{12}
$$

Consequently the full eight-charge Gaussian quotient obeys

$$
\mathcal E(\omega)=\frac{45}{2}\omega+O(\omega^{-2})
\qquad(\omega\to\infty).
\tag{13}
$$

This is only the narrow-Gaussian asymptotic. The interaction coefficients and finite-scale minimum are still required for an energy comparison. The coefficient $\Phi_1$ alone is a coefficient in a coupling expansion; no exact positive-coupling superspin claim is made for it by itself.

## Fourier boundary

The pair reduction also gives a useful starting point for a coefficient calculation in momentum coordinates. Use the Fourier convention with kernel $e^{-iP\cdot X}$ and the unit Gaussian $A$. Both $W$ and $u_0\wedge u_1$ are holomorphic in $Z$, hence harmonic, with degrees three and four respectively. Therefore

$$
\widehat{q_0q_1(As)}(P)
=A(P)\left(3gW(P)s+g^2u_0(P)\wedge u_1(P)\right).
\tag{14}
$$

The remaining six charges become

$$
\widehat D_v
=\sum_{I,A}\theta^A(\gamma^Iv)P_I^A
+g\sum_{I<J,A,B,C}f_{BCA}\theta^A(\gamma^{IJ}v)
\partial_{P_I^B}\partial_{P_J^C}.
\tag{15}
$$

After removing $A(P)$, replace each derivative in the second term by $\partial_P-P$. The two spatial indices are distinct, so this replacement introduces no derivative of the other displayed coordinate factor. In this representation all free charge factors are multiplication operators. Only interaction factors introduce derivative branches. Equation (14) is consequently a natural boundary for an expansion by interaction order; it is not an already evaluated full-energy algorithm.

At each real momentum the two vectors $u_0,u_1$ are orthogonal and have equal squared norm

$$
S(P)=\sum_{i<j}\|[Z_i,Z_j]_{\mathbb R}\|^2.
$$

Thus the boundary has the positive norm

$$
\left\|3gW s+g^2u_0\wedge u_1\right\|^2
=9g^2|W|^2+g^4S^2.
\tag{16}
$$

It is a pure even fermionic Gaussian state: where $W\ne0$ it is a scalar times $\exp[g^2u_0\wedge u_1/(3gW)]s$, with the exponential terminating after its linear term. The decomposable two-particle state at $W=0$ is its limiting Gaussian chart. Applying the remaining differential charges still requires their full derivative terms.

## Conditional leading norm

The positive leading-norm computation in [eight_charge_leading_norm.py](eight_charge_leading_norm.py) samples the free six-charge norm. There is a further exact conditional integration that reduces its random dimension. Write $P=(Z,Y)$, where $Z\in\mathbb C^{3\times8}$ combines the first six spatial rows and $Y\in\mathbb R^{3\times8}$ contains the remaining rows. For the six free charge symbols $L_i(P)$, let $c_i$ be their seed creation vectors and let

$$
Q_{ij}=\langle c_i,c_j\rangle,
\qquad A_{ij}=\langle s,L_i(P)L_j(P)s\rangle.
$$

The matrix $Q$ depends only on $Z$. The antisymmetric matrix $A$ is linear in $Y$: a seed annihilator can contract a middle creation vector only through a transverse-coordinate term. Diagonalize $Q$ by a unitary change of the six charge labels, with eigenvalues $q_1,\ldots,q_6\ge0$, and transform $A$ by the same change of labels. The absolute square of the charge-product determinant is one, so this change preserves its norm. Normal ordering then gives

$$
\boxed{
\|L_1\cdots L_6s\|^2
=\sum_{\substack{S\subset\{1,\ldots,6\}\\|S|\ \mathrm{even}}}
|\operatorname{Pf}(A[S])|^2\prod_{i\notin S}q_i.
}
\tag{17}
$$

There are only $32$ terms. Distinct surviving creation subsets are orthogonal in this basis, which proves (17). Keeping only the empty subset would give $\det Q$ and is incorrect: the same-side contraction matrix $A$ is generally nonzero.

For independent transverse variables $Y_\alpha\sim N(0,1/2)$, the needed Pfaffians have degrees zero, one, two, and three. Write a linear Pfaffian as $a\cdot Y$, a quadratic one as $Y^tBY$ with $B$ symmetric, and the cubic one as $T:Y^{\otimes3}$ with $T$ fully symmetric. Exact Gaussian integration gives

$$
\begin{aligned}
\mathbb E|a\cdot Y|^2&=\tfrac12\|a\|^2,\\
\mathbb E|Y^tBY|^2&=\tfrac14\left(|\operatorname{tr}B|^2+2\|B\|_F^2\right),\\
\mathbb E|T:Y^{\otimes3}|^2&=\tfrac18\left(6\|T\|_F^2+9\|\operatorname{tr}_2T\|^2\right),
\qquad (\operatorname{tr}_2T)_\alpha=\sum_\beta T_{\alpha\beta\beta}.
\end{aligned}
\tag{18}
$$

Thus conditional integration requires fifteen linear forms, fifteen quadratic forms, and one symmetric cubic tensor in twenty-four real variables. Every contribution is nonnegative. This supplies an exact positive estimator sampling only $Z$; no implementation or numerical evaluation of (17)–(18) was completed in this batch.

A reduction of the conditional answer to the Hermitian Gram matrix $G=ZZ^\dagger$ alone remains unproved. In particular, if $C_{ia}=\sum_A Z_i^AY_a^A$, then $\mathbb E(C_{ia}C_{jb}\mid Z)=\delta_{ab}(ZZ^t)_{ij}/2$ as well as $\mathbb E(C_{ia}\overline{C_{jb}}\mid Z)=\delta_{ab}G_{ij}/2$. The pseudo-covariance must not be silently discarded. If a $G$-only Schur-polynomial reduction is subsequently established, the exact Wishart identity

$$
\mathbb E\left[\det G\,s_\lambda(G)\right]
=336\,s_\lambda(1,1,1)\,(9)_{\lambda_1}(8)_{\lambda_2}(7)_{\lambda_3}
\tag{19}
$$

applies to standard complex $3\times8$ Gaussian $Z$. Here $(a)_k$ is the rising factorial. Equation (19) follows by multiplying the complex Wishart density with $\det G$: it becomes $336$ times the density with nine columns. This identity alone does not evaluate the leading coefficient.

## Computation

The deterministic bounded check uses the existing real gamma matrices and trace-orthonormal SU(3) structure constants at eight Gaussian-generated coordinate points. It checks the creator projection in (3), the coefficient $-3$ in (8), the scalar cancellation (9), and the free six-vector Gram matrix. Its largest absolute discrepancy was $1.12\times10^{-13}$; the exact identities above supply the derivation, while this check fixes implementation and phase conventions.

Run from the unit root:

```sh
uv run --with numpy==2.5.4 --with scipy==1.18.1 python work/eight-charge-complex-check.py
```
