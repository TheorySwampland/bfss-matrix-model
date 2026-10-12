# Anisotropic angular quantization

Date: 2026-10-12. Status: new finite-dimensional and actual-form derivations, pending independent review. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note gives a quantitative angular coherent-state comparison for every Spin(9) highest weight, identifies its precise loss at a rank degeneration, and transfers the [weighted matching obstruction](anisotropic-weighted-matching-obstruction.md) to actual representations. It does not prove the general anisotropic nonbinding theorem.

Batch-011 update: [stratified angular core](stratified-angular-core.md) and [rank-four subgroup spectrum](rank-four-subgroup-spectrum.md) resolve the divergence on a fixed neighborhood of the isotropic rank-four Gram stratum. Their supported bound retains the full classical coefficient and a positive radius remainder without a negative Gram multiplier. Other collapsed shapes remain open.

## Result

Let $\nu=(\nu_1,\ldots,\nu_4)$ be any dominant Spin(9) highest weight. Write $\mathcal O_\nu$ for the real skew coadjoint orbit with these skew singular values. For nonnegative weights $w=(w_{ij})$, set

$$
W(w)=\sum_{i<j}w_{ij},\qquad
m_\nu(w)=\min_{L\in\mathcal O_\nu}
\sum_{i<j}w_{ij}L_{ij}^2.
\tag{1}
$$

In the representation $V_\nu$, the following uniform operator inequality holds:

$$
\boxed{
\sum_{i<j}w_{ij}J_{ij}^2
\ge m_\nu(w)I-258\nu_1W(w)I.
}
\tag{2}
$$

The constant is deliberately loose. It is independent of the highest-weight ratios and remains valid at all Weyl walls. No color or Gauss condition is used.

For the actual coordinate $X\in\mathbb R^{9\times8}$, let $q_1,\ldots,q_8>0$ be its nonzero spatial Gram eigenvalues, put $q_9=0$, and define

$$
\rho^2=\sum_{i=1}^8q_i,\qquad
\mathcal W(X)=\sum_{i<j}\frac1{q_i+q_j}.
\tag{3}
$$

Then the actual bosonic form on pure orbital type $\nu$ obeys

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{\nu_1^2}{11\rho^2}
-129\nu_1\mathcal W(X).
}
\tag{4}
$$

The form interpretation requires a region or vector where the negative multiplication term is integrable; the supported versions below have no subtraction of divergent forms.

For a sequence $\nu/k\to\Lambda$, this retains the full anisotropic $F$ and the same-coordinate radius barrier, with an error of order $k^{1/3}$ when every $q_i\asymp k^{2/3}$. It is not a uniform $O(k^{1/3})$ error on a ball, because $\mathcal W$ diverges at Gram rank degenerations. The remaining limitation is geometric degeneration, not a restriction to integral rays or weights with fixed ratios.

## Quantum failure of assigned matching

The exact geometric example in [the obstruction note](anisotropic-weighted-matching-obstruction.md#exact-rank-eight-obstruction) has

$$
q=(1,1,3,3,1,1,1,1,0),\qquad \Lambda=(8,4,3,3),
$$

and a skew matrix $L\in\mathcal O_\Lambda$ satisfying

$$
\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j}=27,
\qquad
\mathcal M_Q(\Lambda)=\frac{83}{3}.
\tag{5}
$$

Here $\mathcal M_Q$ is the minimum obtained by assigning the four squared charges to disjoint coordinate-plane edges. The first quantity in (5) is the exact coadjoint minimum, so the gap is an exact angular minimization failure.

Let $v_k$ be a unit highest-weight vector of $V_{k\Lambda}$. Its vector of generator expectations is the Cartan skew matrix with entries $k\Lambda_a$. Rotate $v_k$ so that its expectation matrix is $kL$; this is possible because real skew matrices with the given singular values form one SO(9) orbit. If $v_{k,L}$ is the resulting coherent vector, then

$$
\langle J_{ij}\rangle_{v_{k,L}}=kL_{ij},\qquad
\sum_{i<j}\operatorname{Var}_{v_{k,L}}J_{ij}
=\mathcal C_9(k\Lambda)-k^2|\Lambda|^2
=88k.
\tag{6}
$$

The last equality uses $7\Lambda_1+5\Lambda_2+3\Lambda_3+\Lambda_4=88$. Every inverse-inertia weight in this example is at most one. Therefore

$$
\left\langle\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}\right\rangle_{v_{k,L}}
\le27k^2+88k
<\frac{83}{3}k^2
\qquad(k>132).
\tag{7}
$$

Thus the proposed assigned-charge matching operator lower bound fails in actual representations, already for every $k>132$ on this ray. Any correction of order $O(k)$ at this fixed Gram matrix still fails for sufficiently large $k$. At the natural physical dilation $q\mapsto k^{2/3}q$, the gap in the angular kinetic energy is of order $k^{4/3}$, whereas an order-$k$ representation error becomes order $k^{1/3}$.

The full-rank spatial orbit is SO(9), with trivial stabilizer, so every vector of $V_{k\Lambda}$ occurs in its right-regular multiplicity fiber. Equation (7) is consequently an obstruction to the actual orbit-angular comparison used in the rectangular proof, not an obstruction in a representation absent from the orbit. It does not contradict the full classical $T+V_4$ theorem, and it does not by itself exclude a different inequality restricted to the physical gauge-invariant space.

The geometric note also gives failures arbitrarily close to the rectangular ray. This prevents an open anisotropic extension by the same assigned-weight matching principle. Bounded offsets from a rectangle are a different regime and are not excluded.

## Cartan-product approximation

We use the coherent-state argument of [Christandl, König, Mitchison and Renner, Theorem II.2](https://arxiv.org/abs/quant-ph/0602130). Their stated theorem concerns $U(d)$. The proof below gives the extension needed here: Schur's lemma and the highest Cartan product suffice for Spin(9). The subsequent summation over distinct fundamental factors is what makes the estimate uniform in all highest-weight ratios.

Let $\mu,\eta$ be dominant weights, put $\nu=\mu+\eta$, and identify the multiplicity-one highest Cartan product $V_\nu\subset V_\mu\otimes V_\eta$. Choose compatible unit highest vectors, so $v_\nu=v_\mu\otimes v_\eta$. Write $d_\xi=\dim V_\xi$ and let $P_\xi(g)$ be the projection onto $gv_\xi$. Normalized Haar measure satisfies

$$
d_\xi\int P_\xi(g)\,dg=I_{V_\xi}.
\tag{8}
$$

Fix a density matrix $\sigma$ supported on $V_\nu$ and write $\sigma_\mu$ for its partial trace over $V_\eta$. Define

$$
d\zeta(g)=d_\nu\operatorname{tr}(P_\nu(g)\sigma)\,dg,\qquad
\tau_\mu=\int P_\mu(g)\,d\zeta(g),\qquad
r=\frac{d_\eta}{d_\nu}.
\tag{9}
$$

The measure $\zeta$ is a probability measure depending only on $\sigma,\nu$, not on the split $\nu=\mu+\eta$. Put

$$
R_g=d_\eta\operatorname{tr}_\eta
\bigl[(I\otimes P_\eta(g))\sigma\bigr].
$$

These matrices are positive. Schur's lemma and $P_\nu(g)=P_\mu(g)\otimes P_\eta(g)$ on the Cartan product give

$$
\int R_g\,dg=\sigma_\mu,\qquad
\int P_\mu(g)R_g\,dg
=\int R_gP_\mu(g)\,dg=r\sigma_\mu,\qquad
\int P_\mu(g)R_gP_\mu(g)\,dg=r\tau_\mu.
\tag{10}
$$

Consequently

$$
\Gamma:=\int(I-P_\mu(g))R_g(I-P_\mu(g))\,dg\ge0,\qquad
\operatorname{tr}\Gamma=1-r,
$$

and

$$
\sigma_\mu-\tau_\mu
=2(1-r)\sigma_\mu-\Gamma-(1-r)\tau_\mu.
$$

With $\|\cdot\|_1$ denoting the full trace norm, this proves

$$
\boxed{\|\sigma_\mu-\tau_\mu\|_1\le4(1-r).}
\tag{11}
$$

Weyl's dimension formula, with $\varrho$ the Weyl vector, gives

$$
r=\prod_{\alpha>0}
\left(1-\frac{(\mu,\alpha)}{(\nu+\varrho,\alpha)}\right).
$$

Because $\mu,\eta$ are dominant, each fraction lies in $[0,1)$. Thus

$$
\boxed{
\|\sigma_\mu-\tau_\mu\|_1
\le4\sum_{\alpha>0}
\frac{(\mu,\alpha)}{(\nu+\varrho,\alpha)}.
}
\tag{12}
$$

This proof applies to mixed $\sigma$ as well as pure states.

## Fundamental-factor summation

The four fundamental weights of type $B_4$ are

$$
\omega_1=(1,0,0,0),\quad
\omega_2=(1,1,0,0),\quad
\omega_3=(1,1,1,0),\quad
\omega_4=(1/2,1/2,1/2,1/2).
$$

Write $\nu=\sum_{a=1}^4n_a\omega_a$, where

$$
n_1=\nu_1-\nu_2,\quad
n_2=\nu_2-\nu_3,\quad
n_3=\nu_3-\nu_4,\quad
n_4=2\nu_4,\qquad
N:=\sum_an_a=\nu_1+\nu_4\le2\nu_1.
\tag{13}
$$

The $n_a$ are nonnegative integers. For $N=0$, the theorem is immediate. Otherwise list these $N$ fundamental factors as $A_r=V_{\omega^{(r)}}$, $1\le r\le N$. The highest Cartan product

$$
V_\nu\subset\bigotimes_{r=1}^N A_r
$$

is spanned by the group orbit of the product of their highest vectors. Let $j_e^{(r)}$ be the plane generator on factor $r$, where $e$ labels an edge $i<j$. All fundamental factors satisfy $\|j_e^{(r)}\|\le1$: a plane generator is conjugate to a Cartan generator and the largest first coordinate of these four weights is one. The total generator is $J_e=\sum_rj_e^{(r)}$.

For every ordered pair of distinct factors $(r,s)$, the two-factor reduced density matrix is supported on the highest Cartan product of weight $\mu_{rs}=\omega^{(r)}+\omega^{(s)}$. Its complement has dominant highest weight $\eta_{rs}=\nu-\mu_{rs}$. Apply (12) to this split. The same probability measure $\zeta$ occurs for every pair. The resulting product coherent expectation is

$$
\ell_e^{(r)}(g)\ell_e^{(s)}(g),\qquad
\ell_e^{(r)}(g)=\langle gv_{\omega^{(r)}},j_e^{(r)}gv_{\omega^{(r)}}\rangle,
$$

with $|\ell_e^{(r)}|\le1$ and

$$
L_e(g)=\sum_r\ell_e^{(r)}(g),\qquad L(g)\in\mathcal O_\nu.
\tag{14}
$$

Writing $\delta_{rs}$ for the right side of (12), the operator-norm trace estimate gives

$$
\operatorname{tr}(\sigma J_e^2)
\ge\int\sum_{r\ne s}\ell_e^{(r)}(g)\ell_e^{(s)}(g)\,d\zeta(g)
-\sum_{r\ne s}\delta_{rs}
\ge\int L_e(g)^2\,d\zeta(g)-N-\sum_{r\ne s}\delta_{rs}.
\tag{15}
$$

The first inequality drops the nonnegative one-factor square terms. The final inequality uses $\sum_r|\ell_e^{(r)}|^2\le N$.

The essential cancellation occurs when the pair errors are summed. Each fundamental weight occurs $2(N-1)$ times, so

$$
\begin{aligned}
\sum_{r\ne s}\delta_{rs}
&\le4\sum_{\alpha>0}
\frac{\sum_{r\ne s}(\omega^{(r)}+\omega^{(s)},\alpha)}
{(\nu+\varrho,\alpha)}\\
&=8(N-1)\sum_{\alpha>0}
\frac{(\nu,\alpha)}{(\nu+\varrho,\alpha)}
\le128(N-1).
\end{aligned}
\tag{16}
$$

There are sixteen positive roots in $B_4$. Individual dimension ratios need not be close to one near a Weyl wall; their total weighted contribution in (16) is still only linear in $N$.

Multiply (15) by $w_e\ge0$ and sum. The common measure and (14) give

$$
\sum_e w_e\operatorname{tr}(\sigma J_e^2)
\ge m_\nu(w)-[N+128(N-1)]W(w)
\ge m_\nu(w)-258\nu_1W(w).
\tag{17}
$$

Since $\sigma$ is arbitrary, this proves (2). The sharper coefficient $N+128(N-1)$ may be retained for $N\ge1$.

## Actual coordinate comparison

Use the actual Haar-fiber orbit kinetic inequality already established in [angular-matching-core.md](angular-matching-core.md#actual-orbit-kinetic-form), now with (2) in place of its rectangular matching estimate. No shape derivative of an eigenframe is introduced. On a fixed full-rank Gram fiber,

$$
T_{\mathrm{orbit},G}
\ge\frac12m_\nu\bigl((q_i+q_j)^{-1}\bigr)
-129\nu_1\mathcal W(X).
\tag{18}
$$

Every skew $L$ in this coadjoint orbit has a momentum realization at the same coordinate. In the diagonal spatial frame let $x_i$ be the orthogonal color rows, $|x_i|^2=q_i$, $x_9=0$, and set

$$
p_i=-\sum_{j\ne i}\frac{L_{ij}}{q_i+q_j}x_j.
\tag{19}
$$

Then $x_i\cdot p_j-x_j\cdot p_i=L_{ij}$ and

$$
\sum_i|p_i|^2=\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j}.
\tag{20}
$$

Apply the established [same-coordinate classical radius inequality](classical-radius-gap.md#classical-result) to (19), and minimize over the compact orbit. It gives

$$
\frac12m_\nu\bigl((q_i+q_j)^{-1}\bigr)+V_4(X)
\ge F(\nu_2,\nu_3,\nu_4)+\frac{\nu_1^2}{11\rho^2}.
\tag{21}
$$

This proves (4) upon integrating the Gram fibers. The remaining kinetic contribution is nonnegative. Initially the estimate applies to smooth projected functions supported away from the deficient-rank set. More generally it applies where its negative multiplication term is integrable. On regions where $\mathcal W$ has no bound or finite expectation, (4) supplies no finite lower estimate. The positive supported versions below pass to the corresponding closed forms.

The error in (4) can be absorbed into half the radius barrier on the shape region

$$
\rho^2\mathcal W(X)\le\frac{\nu_1}{2838}.
\tag{22}
$$

There,

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{\nu_1^2}{22\rho^2}.
}
\tag{23}
$$

A simple sufficient condition is $\min_{1\le i\le8}q_i\ge102168\rho^2/\nu_1$, because $\mathcal W\le36/\min q_i$. Thus every fixed full-rank Gram shape eventually lies in this region along a high-spin sequence. Adding $V_F\ge-B_3\rho$ gives the corresponding BFSS supported-form estimate. On this shape region the anisotropic core barrier has the same radial scale $\rho\lesssim k^{2/3}$ as the rectangular core. This is a shape-restricted form statement; localization into this region needs its own derivative-error control before an eigenfunction-escape conclusion can be drawn.

## Total angular type

The finite fermion module gives a constant $D$ such that every orbital constituent $\nu$ of total ordinary type $\lambda$ satisfies $|\nu_i-\lambda_i|\le D$. The bosonic form and the Gram multipliers commute with orbital isotypic projections, so (4) can be summed over these constituents.

Suppose $\lambda/k$ stays in a compact region with $\lambda_3/k\ge a>0$. The established local Lipschitz estimate for $F$ on this region, including the one-sided boundary at the third internal weight zero, and its degree-$4/3$ homogeneity give

$$
F(\nu_2,\nu_3,\nu_4)
\ge F(\lambda_2,\lambda_3,\lambda_4)-Ck^{1/3}.
$$

Consequently the actual ordinary-sector form obeys

$$
\boxed{
H_3\ge F(\lambda_2,\lambda_3,\lambda_4)-Ck^{1/3}
+\frac{(\lambda_1-D)_+^2}{11\rho^2}
-129(\lambda_1+D)\mathcal W(X)-B_3\rho.
}
\tag{24}
$$

The same qualification about the negative Gram multiplier applies. This is uniform along arbitrary angular sequences $\lambda/k\to\Lambda$ with $\Lambda_3>0$, without requiring the highest weights to lie on a rational ray. Exact positive superspin has a further fixed tensor-factor shift, so the same supported estimate follows after enlarging $D$ and $C$. Radial or shape multiplication need not preserve exact superspin, but it preserves the finite sum of ordinary types used in this argument.

## Rank degeneration

The shape loss in the proved angular comparison is not bounded by the classical coadjoint minimum. For example, let

$$
q_1=\cdots=q_4=1,\qquad
q_5=\cdots=q_8=\varepsilon,\qquad q_9=0.
\tag{25}
$$

For any fixed angular vector $\Lambda$, put its four skew blocks on pairs $(1,5),(2,6),(3,7),(4,8)$. This gives

$$
m_\Lambda\bigl((q_i+q_j)^{-1}\bigr)
\le\frac{|\Lambda|^2}{1+\varepsilon},
\qquad
\mathcal W(X)\ge\varepsilon^{-1},
\qquad \rho^2=4+4\varepsilon.
\tag{26}
$$

Thus the coadjoint energy, radius barrier, and quartic potential at a fixed-radius coordinate stay bounded as $\varepsilon\downarrow0$, while the trace-weight error in (4) diverges. A bounded shift of the classical angular weight does not absorb this particular error estimate. At physical Gram scale $k^{2/3}$ and angular scale $k$ the error is $O(k^{1/3}/\varepsilon)$, so this method does not give a uniform $O(k^{1/3})$ remainder across the rank-four stratum.

This is a limitation of the estimate, not a proof that the true quantum comparison fails. The five collapsing spatial directions in (25) generate an SO(5) subgroup. Four-row orbital types can have exact invariants under that subgroup because the rank-four orbit is the four-frame Stiefel manifold SO(9)/SO(5). The large inverse inertias can consequently act on vectors annihilated by the corresponding subgroup generators. The scalar trace-norm error in (15) discards precisely that information.

A possible next method is to resolve the collapsing-subgroup Casimir first, quantify the complement, and quantize on the retained invariant or low-Casimir subspace. That would be a uniform reduction across orbit strata, with compatibility between the angular representation and the null directions. It is not supplied by the ordinary compact-orbit coherent estimate proved here, and no shifted-orbit positivity or global anisotropic nonbinding conclusion is asserted.
