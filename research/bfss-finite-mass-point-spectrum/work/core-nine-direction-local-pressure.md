# Nine-direction oscillator pressure near a commuting tuple

The complete nine-direction oscillator pressure has nonpositive quadratic variation at every commuting tuple, with a strict deficit whenever the linearized commutator is nonzero. A dimension-independent Taylor estimate turns this infinitesimal statement into an explicit neighborhood theorem at every prescribed positive time. For actual BFSS adjoint operators, a regular commuting color configuration has such a neighborhood on its Coulomb normal slice, with a quantitative negative curvature term. The radius depends on the joint color gap and time; it is not a uniform large-rank capture theorem.

This is a seventy-first-batch derivation, pending independent review. It uses the proved spatial-rank-at-most-eight comparison in [the triality note](core-triality-oscillator-majorization.md), equations (18)–(19), and the positive cosh product already sourced there. The proof below treats full-nine perturbations. A separate [exact compression obstruction](core-nine-direction-compression-obstruction.md) rules out one stronger pointwise-in-spinor majorization conjecture for general self-adjoint color tuples, without refuting the pressure comparison or its actual-adjoint version. The increasing-rank positive-point question remains unresolved.

## Statement

Let nine self-adjoint operators D on an n-dimensional complex space define

$$
A_D=\sum_{i=1}^9\gamma_i\otimes D_i,
\qquad (L_Dw)_{ij}=D_iw_j-D_jw_i\quad(i<j),
\qquad M_D=L_D^*L_D.
\tag{1}
$$

Keep all zero modes and define, for c>0,

$$
\mathcal P_c(D)=\tfrac12\operatorname{Tr}\log\cosh(cA_D)
-\operatorname{Tr}\log\cosh(c\sqrt{M_D}).
\tag{2}
$$

Let the base tuple $D^0$ commute. In a simultaneous orthonormal eigenbasis write its joint eigenvalues as $d^a\in\mathbb R^9$, and set

$$
K_0=\max_a|d^a|,
\qquad \kappa_0=\frac{c^4}{6}\operatorname{sech}^4(cK_0),
\qquad \mathcal C_0(Z)=\sum_{i<j}\|[D_i^0,Z_j]+[Z_i,D_j^0]\|_{\rm HS}^2.
\tag{3}
$$

For arbitrary self-adjoint Z, the first derivative vanishes, and

$$
\boxed{\quad
\frac12\left.\frac{d^2}{dt^2}\right|_{t=0}\mathcal P_c(D^0+tZ)
\le-\kappa_0\mathcal C_0(Z).
\quad}
\tag{4}
$$

With $z_{\rm op}^2=\sum_i\|Z_i\|^2$ and $z_{\rm HS}^2=\sum_i\|Z_i\|_{\rm HS}^2$, the following explicit finite-perturbation bound holds:

$$
\boxed{\quad
c z_{\rm op}\le\frac\pi{48}
\quad\Longrightarrow\quad
\mathcal P_c(D^0+Z)
\le-\kappa_0\mathcal C_0(Z)+216c^3z_{\rm op}z_{\rm HS}^2.
\quad}
\tag{5}
$$

There is no restriction on the spatial rank of $D^0+Z$ in either conclusion.

## Quadratic reduction to a color pair

For a scalar joint eigenvalue d, $A_d^2=|d|^2I_{16}$ and $M_d=|d|^2I_9-dd^{\mathsf T}$. Their pressure is zero, including d=0. Thus every commuting tuple has zero pressure.

The trace Hessian at a block-diagonal color operator is a sum of closed color paths of length two. Consequently, its diagonal-color contribution depends only on $Z_i^{aa}$, and every other contribution involves just one unordered pair a,b, with no cross term between distinct pairs. This can be seen either from the resolvent expansion used below or from divided differences of the analytic trace functions. The linear trace contains only diagonal-color perturbations. Those remain commuting, so its derivative and the diagonal part of the Hessian vanish.

For a fixed pair a,b, restrict to that two-dimensional color space and retain only the off-diagonal entries of Z. The nine matrices have the form

$$
D_i^{ab}(t)=\alpha_i I+\beta_i\sigma_3
+t\bigl(\operatorname{Re}Z_i^{ab}\,\sigma_1
-\operatorname{Im}Z_i^{ab}\,\sigma_2\bigr).
\tag{6}
$$

Their real spatial span has dimension at most four. The accepted triality theorem therefore applies for every real t and every c>0:

$$
\mathcal P_c(D^{ab}(t))
\le-\frac{c^4}{6}\operatorname{sech}^4(c\|A_{D^{ab}(t)}\|)
\sum_{i<j}\|[D_i^{ab}(t),D_j^{ab}(t)]\|_{\rm HS}^2.
\tag{7}
$$

Divide by $t^2$ and let t tend to zero. The norm at zero is at most $K_0$, and the commutator has linear term $[D_i^0,Z_j]+[Z_i,D_j^0]$ restricted to this pair. Summing the pair contributions proves (4). This argument also covers repeated joint eigenvalues; it makes no assumption about their separation.

## Uniform Taylor remainder

The positive cosh product gives

$$
\log\cosh(c\sqrt s)=\sum_{j=0}^{\infty}\log(1+a_j^2s),
\qquad a_j=\frac{2c}{\pi(2j+1)}.
\tag{8}
$$

Its coefficient sum satisfies

$$
\sum_{j\ge0}a_j^3=\frac{7\zeta(3)}{\pi^3}c^3<\frac{c^3}{3}.
\tag{9}
$$

Write $A_0=A_{D^0}$, $A_1=A_Z$, $L_0=L_{D^0}$ and $L_1=L_Z$. Clifford orthogonality and the wedge definition give

$$
\begin{aligned}
\|A_1\|&\le3z_{\rm op},&\quad \|A_1\|_{\rm HS}^2&=16z_{\rm HS}^2,\\
\|L_1\|&\le\sqrt2z_{\rm op},&\quad \|L_1\|_{\rm HS}^2&=8z_{\rm HS}^2.
\end{aligned}
\tag{10}
$$

Put $r=\max(\|A_1\|,\|L_1\|)$. The hypothesis in (5) implies $a_jr\le1/8$ for every j.

For the fermion contribution of one product factor,

$$
\tfrac12\log\det(I+a^2(A_0+tA_1)^2)
=\operatorname{Re}\log\det(I+ia(A_0+tA_1)).
\tag{11}
$$

Factoring the right side introduces $K=(I+iaA_0)^{-1}iaA_1$. Its norm is at most $a\|A_1\|$, and its Hilbert–Schmidt norm at most $a\|A_1\|_{\rm HS}$. The convergent logarithm series and $|\operatorname{Tr}K^m|\le\|K\|^{m-2}\|K\|_{\rm HS}^2$ show that, at t=1, the remainder after degree two has modulus at most

$$
a^3\|A_1\|\|A_1\|_{\rm HS}^2.
\tag{12}
$$

For the boson contribution set $R=(I+a^2L_0^*L_0)^{-1}$ and factor the positive determinant by congruence:

$$
\begin{aligned}
E_1&=a^2R^{1/2}(L_0^*L_1+L_1^*L_0)R^{1/2},\\
E_2&=a^2R^{1/2}L_1^*L_1R^{1/2},\\
\log\det(I+a^2(L_0+tL_1)^*(L_0+tL_1))
&=\log\det R^{-1}+\operatorname{Tr}\log(I+tE_1+t^2E_2).
\end{aligned}
\tag{13}
$$

Let $q=a\|L_1\|\le1/8$. The bound $\|aL_0R^{1/2}\|\le1$ implies

$$
\begin{aligned}
\|E_1\|&\le2q,& \|E_2\|&\le q^2,\\
\|E_1\|_{\rm HS}&\le2a\|L_1\|_{\rm HS},&
\|E_2\|_{\rm HS}&\le aq\|L_1\|_{\rm HS}.
\end{aligned}
\tag{14}
$$

Subtracting $\operatorname{Tr}E_1+\operatorname{Tr}E_2-\tfrac12\operatorname{Tr}E_1^2$ leaves the two quadratic-log cross terms and the logarithm series starting at degree three in $E=E_1+E_2$. Their respective bounds, in units $a^3\|L_1\|\|L_1\|_{\rm HS}^2$, are

$$
2,\qquad q/2,\qquad
\frac{(2+q)^3}{3(1-2q-q^2)}.
\tag{15}
$$

The sum is less than seven when $q\le1/8$. Hence the boson Taylor remainder has modulus at most $7a^3\|L_1\|\|L_1\|_{\rm HS}^2$. Combining with (9) and (12) gives

$$
|\mathcal R_3|
\le3c^3r\bigl(\|A_1\|_{\rm HS}^2+\|L_1\|_{\rm HS}^2\bigr)
\le216c^3z_{\rm op}z_{\rm HS}^2.
\tag{16}
$$

All sums are legitimate in finite dimension. For large j, the real first coefficient in (11) is of order $a_j^2$; the second coefficient and the boson coefficients are also of order $a_j^2$, with constants depending only on the fixed base and perturbation. Their sums converge, while (16) gives an absolutely summable remainder independent of the base norm. Equations (4) and (16) prove (5).

## Normal slice

Suppose first that the joint color spectrum of $D^0$ is simple, with

$$
\rho=\min_{a\ne b}|d^a-d^b|>0.
\tag{17}
$$

Take a perturbation satisfying the linear normal conditions

$$
Z_i^{aa}=0,
\qquad \sum_i(d_i^a-d_i^b)Z_i^{ab}=0\quad(a\ne b).
\tag{18}
$$

The elementary wedge identity on each pair gives

$$
\mathcal C_0(Z)
=\sum_{a,b}\left(|d^a-d^b|^2\sum_i|Z_i^{ab}|^2
-\left|\sum_i(d_i^a-d_i^b)Z_i^{ab}\right|^2\right)
\ge\rho^2z_{\rm HS}^2.
\tag{19}
$$

Thus

$$
z_{\rm op}\le
\min\left\{\frac\pi{48c},\frac{c\rho^2}{2592}\operatorname{sech}^4(cK_0)\right\}
\quad\Longrightarrow\quad
\mathcal P_c(D^0+Z)\le-\frac{\kappa_0}{2}\mathcal C_0(Z)\le0.
\tag{20}
$$

The inequality is strict for nonzero normal Z. A diagonal perturbation may instead be incorporated into the commuting base before using the statement. No assertion is made here that this single linear normal chart captures a specified physical source.

## Actual adjoint application

Let $b_i$ be commuting traceless Hermitian N-by-N matrices with distinct joint eigenvalue positions $b^a\in\mathbb R^9$. Write $y_i=b_i+z_i$ and assume

$$
(z_i)_{aa}=0,\qquad \sum_i[b_i,z_i]=0,
\qquad \rho=\min_{a\ne b}|b^a-b^b|>0.
\tag{21}
$$

Apply (5) with $D_i^0=\operatorname{ad}_{b_i}$ and $Z_i=\operatorname{ad}_{z_i}$. The adjoint base has a degenerate zero eigenspace, so (20) cannot be invoked merely by asserting a simple adjoint spectrum. Instead use the exact trace identities directly. With $s_{\rm op}^2=\sum_i\|z_i\|^2$ and $s_{\rm HS}^2=\sum_i\|z_i\|_{\rm HS}^2$,

$$
\begin{aligned}
z_{\rm op}&\le2s_{\rm op},&z_{\rm HS}^2&=2Ns_{\rm HS}^2,\\
\mathcal C_0(Z)
&=2N\sum_{i<j}\|[b_i,z_j]+[z_i,b_j]\|_{\rm HS}^2
\ge2N\rho^2s_{\rm HS}^2.
\end{aligned}
\tag{22}
$$

Here $K_0=\max_{a,b}|b^a-b^b|$. Therefore the sufficient condition

$$
2s_{\rm op}\le
\min\left\{\frac\pi{48c},\frac{c\rho^2}{2592}\operatorname{sech}^4(cK_0)\right\}
\tag{23}
$$

gives

$$
\mathcal P_c(y)\le-\kappa_0N
\sum_{i<j}\|[b_i,z_j]+[z_i,b_j]\|_{\rm HS}^2.
\tag{24}
$$

If additionally $s_{\rm op}\le\rho/4$, then

$$
\left(\sum_{i<j}\|[z_i,z_j]\|_{\rm HS}^2\right)^{1/2}
\le\sqrt2s_{\rm op}s_{\rm HS}
\le\frac12\left(\sum_{i<j}\|[b_i,z_j]+[z_i,b_j]\|_{\rm HS}^2\right)^{1/2}.
\tag{25}
$$

Using the harmless weaker factor two for the full commutator norm and the original $d=N^2-1$ normalization yields

$$
\boxed{\quad
\mathcal P_c(y)\le-\frac{\kappa_0N}{4}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2
=-\frac{\kappa_0N^2}{2d}U(y)\le0.
\quad}
\tag{26}
$$

At the original heat time, $c=\beta/\sqrt{Nd}$, this improves the complete local oscillator pressure on the stated full-nine neighborhood. It does not alter the separate quartic, displacement, Gaussian cut, native-domain or source-weight errors in the accepted local heat comparison.

## Remaining boundary

The theorem supplies an actual adjoint class beyond spatial rank eight and beyond the previous bounded frequency-time condition. It is local at each prescribed c, with a radius that deteriorates with the joint color gap and with c. No rank-independent regularity gap or actual-state concentration near these neighborhoods is proved. General all-time nine-direction pressure, global interacting heat assembly, the outgoing coherent complement capacity and the original exact positive-point question remain open.
