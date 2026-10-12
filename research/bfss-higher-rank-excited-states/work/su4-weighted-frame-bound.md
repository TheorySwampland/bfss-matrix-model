# SU(4) weighted frame bound

Date: 2026-10-12. Status: new complete algebraic derivation, pending independent review. This note closes the finite SU(4) classical four-frame inequality isolated in [the global paired reduction](global-paired-reduction.md). The unit [ENTRY.md](../ENTRY.md) was read in full. The proof uses the normalized exceptional isomorphism developed in [the SO(6) route](su4-so6-frame-route.md). It does not settle the quantum point-spectrum question.

## Result

Let $B_1,\ldots,B_4$ be HS-orthonormal traceless Hermitian $4\times4$ matrices, and let $q_1\ge q_2\ge q_3\ge q_4>0$. Define

$$
c_{ij}=\|[B_i,B_j]\|_{\rm HS}^2,
\qquad
V(q,B)=\frac12\sum_{i<j}q_iq_jc_{ij},
\qquad
h=(q_1^{-1}+q_2^{-1}+q_3^{-1})^{-1}.
$$

Then

$$
\boxed{
V(q,B)\ge q_4\min\left\{\frac{q_2}{2},q_3\right\}>hq_4\ge\mathcal B(q).
}
\tag{1}
$$

The strict inequality is for finite positive radii. Here $\mathcal B$ is the exact necessary-and-sufficient potential target from the paired reduction:

$$
\mathcal B(q)=
\begin{cases}
hq_4,&q_4\le h,\\[1mm]
4h^2q_4^2/(h+q_4)^2,&q_4\ge h.
\end{cases}
$$

In particular, there is no finite four-frame counterexample to the SU(4) classical breakup bound. Combining (1) with the already established exact paired reduction and the separating upper-bound sequence gives

$$
\boxed{
\mathcal E_4(\lambda_1,\lambda_2,\lambda_3,\lambda_4)
=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3}.
}
\tag{2}
$$

When $\lambda_3\lambda_4>0$, every finite configuration lies strictly above this infimum. This statement includes arbitrary, possibly unpaired, finite coordinate and momentum configurations, because the paired replacement never increases energy. It also includes the Gauss-constrained infimum, since the replacement obeys Gauss law.

## SO(6) identity

The anti-Hermitian algebra $\mathfrak{su}(4)$ acts on $\Lambda^2\mathbb C^4$. The SU(4)-invariant antilinear Hodge involution on that six-dimensional complex space has a real six-dimensional fixed space. Restricting the action to this real space gives $\rho:\mathfrak{su}(4)\to\mathfrak{so}(6)$. For traceless $X,Y$,

$$
\operatorname{tr}_6\bigl(\rho(X)\rho(Y)\bigr)
=2\operatorname{tr}_4(XY).
\tag{3}
$$

This follows either directly from the exterior-square action or by polarizing its quadratic trace formula. Thus $B\mapsto\rho(iB)$ is an isometry from Hermitian HS norm to the skew-matrix metric $\langle A,C\rangle=-\tfrac12\operatorname{tr}_6(AC)$. It preserves commutator norms as well. Identifying skew matrices with real two-forms is also an isometry for this metric.

Let $\alpha_i$ be the two-form corresponding to $\rho(i\sqrt{q_i}B_i)$, and let $A_i$ be its skew matrix. Then

$$
\langle\alpha_i,\alpha_j\rangle=q_i\delta_{ij},
\qquad
\frac12\|[A_i,A_j]\|_F^2=q_iq_jc_{ij}.
$$

Set

$$
S=-\sum_i A_i^2,
\qquad
Q=\sum_i\alpha_i\wedge\alpha_i.
$$

The following real two-form identities fix all factors:

$$
\operatorname{tr}(A_i^4)+\|\alpha_i\wedge\alpha_i\|^2=2q_i^2,
\tag{4}
$$

$$
\langle\alpha_i\wedge\alpha_i,\alpha_j\wedge\alpha_j\rangle
=2\langle\alpha_i,\alpha_j\rangle^2-\operatorname{tr}(A_iA_jA_iA_j),
\tag{5}
$$

$$
\frac12\|[A_i,A_j]\|_F^2
=\operatorname{tr}(A_i^2A_j^2)-\operatorname{tr}(A_iA_jA_iA_j).
\tag{6}
$$

Equation (4) follows by putting one skew matrix into its orthogonal block normal form. Equation (5) follows by expanding the four-form contraction; its diagonal case is (4). For $i\ne j$, orthogonality removes the first term on the right side of (5). Summing (4)--(6) therefore gives the exact identity

$$
\boxed{
V(q,B)=\frac{\operatorname{tr}(S^2)+\|Q\|^2}{4}
-\frac12\sum_iq_i^2.
}
\tag{7}
$$

Here $S$ is a real symmetric $6\times6$ matrix with $\operatorname{tr}S=2\sum_iq_i$. Consequently

$$
\operatorname{tr}(S^2)\ge\frac{(\operatorname{tr}S)^2}{6},
$$

and (7) yields the universal scalar lower bound

$$
\boxed{
V(q,B)\ge\frac16\left(\sum_iq_i\right)^2-\frac12\sum_iq_i^2.
}
\tag{8}
$$

The right side can be negative for highly unequal radii. Applying (8) directly to all radii is therefore insufficient. The ordered-radius comparison below is the step that turns it into a global positive bound.

## Ordered-radius comparison

For $R\ge1$, retain the exact auxiliary minimum from [the four-frame asymptote](su4-four-frame-asymptote.md):

$$
m(R)=\min_B\frac12\left[R^2c_{12}+R(c_{13}+c_{14}+c_{23}+c_{24})+c_{34}\right].
\tag{9}
$$

All coefficients are nonnegative, so $m(R)$ is nondecreasing. Its upper bound $m(R)\le1$ is attained by choosing $B_1,B_2$ in the center of a $(2,1,1)$ block algebra and $B_3,B_4$ as an orthonormal pair in its SU(2) block. Only $c_{34}=2$ is then nonzero.

Applying (8) to the radii $(R,R,1,1)$ gives

$$
m(R)\ge\frac{(2R+2)^2}{6}-(R^2+1)
=1-\frac{(R-2)^2}{3}.
\tag{10}
$$

At $R=2$, this lower bound is exactly one. The upper bound and monotonicity prove the full plateau explicitly:

$$
\boxed{m(R)=1\quad(R\ge2).}
\tag{11}
$$

For $1\le R\le2$,

$$
1-\frac{(R-2)^2}{3}-\frac R2
=\frac{(2R-1)(2-R)}6\ge0.
$$

Together these estimates give

$$
m(R)\ge\min\{R/2,1\}.
\tag{12}
$$

Now set $R=q_2/q_3$. Termwise comparison using the ordering of the radii gives

$$
\frac{V(q,B)}{q_3q_4}
\ge\frac12\left[R^2c_{12}+R(c_{13}+c_{14}+c_{23}+c_{24})+c_{34}\right]
\ge m(R).
\tag{13}
$$

Combining (12) and (13) proves the first inequality in (1). Finally,

$$
h<\frac{q_2q_3}{q_2+q_3}
\le\min\{q_2/2,q_3\},
$$

where the first inequality is strict because $q_1$ is finite and positive. Also $\mathcal B\le hq_4$, since $4hq_4\le(h+q_4)^2$. This completes the proof of (1).

## Finite-radius surplus

The strictness has a simple quantitative form. Put $k=q_2q_3/(q_2+q_3)$, so $h=q_1k/(q_1+k)$. Since the minimum in (1) is at least $k$,

$$
V\ge kq_4=hq_4\left(1+\frac{k}{q_1}\right),
\qquad
V-hq_4\ge\frac{k^2q_4}{q_1+k}.
\tag{14}
$$

For a paired configuration with ordered angular values and the same ordered radii, rearrangement and $\lambda_1,\lambda_2\ge\lambda_3$ give

$$
T\ge\frac{\lambda_3^2}{2h}+\frac{\lambda_4^2}{2q_4}.
$$

The arithmetic-geometric mean inequality yields $T^2hq_4\ge\lambda_3^2\lambda_4^2$. Applying $T+V\ge3\,2^{-2/3}(T^2V)^{1/3}$ and (14) proves

$$
\boxed{
H_{\rm paired}\ge
3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3}
\left(1+\frac{k}{q_1}\right)^{1/3}.
}
\tag{15}
$$

For an arbitrary finite configuration, (15) applies to the radii of its energy-decreasing paired replacement. No identification of those replacement radii with the original configuration's Gram eigenvalues is asserted.

## Sharp plateau and remaining scope

The explicit deformation already recorded in the four-frame asymptote gives

$$
m(R)\le1-\frac3{16}(2-R)^2<1\qquad(1\le R<2).
$$

Thus the exact plateau onset is $R_0=2$. On the interval $1\le R\le2$ the new lower bound and the earlier deformation give

$$
1-\frac13(2-R)^2
\le m(R)
\le1-\frac3{16}(2-R)^2.
$$

An exact formula for $m(R)$ below two is unnecessary for the classical result and remains undetermined here. The stronger frame-deficit conjecture $2-c_{34}\le2E_0$ is also not proved by this argument; it is bypassed by the weighted SO(6) identity.

The independent [single-dominant-radius bound](su4-single-dominant-frame.md) supplies a quantitative boundary theorem but is no longer needed to close the classical inequality. A focused [local Hessian diagnostic](su4_frame_local_probe.py) found no negative quadratic direction at the candidate extremal frame; that numerical observation is likewise not used in the proof.

The quantum Hamiltonian includes kinetic localization, gauge reduction, fermionic terms, and questions about embedded eigenvalues. Equality of the classical infimum with the proper-breakup coefficient does not by itself exclude quantum normalizable excited states or settle their existence at fixed rank.
