# SU(2) angular remainder

Date: 2026-10-12. Status: new operator derivation, pending independent review. The polar argument below gives an exact inverse-Gram angular lower bound without the color Gauss constraint. It upgrades the rectangular internal and exterior threshold asymptotics to a two-sided error of order $k^{1/3}$. It does not establish a higher-rank eigenstate. The complementary occupied-channel application is recorded in [threshold-relative-occupation.md](threshold-relative-occupation.md).

## Result

Use the specified SU(2) normalization

$$
H_2^{\rm ung}=-\frac12\Delta_X+V_4(X)+V_F(X),
\qquad X\in\mathbb R^{9\times3},
\qquad V_4(X)=\sum_{i<j}q_iq_j,
$$

where $q_i$ are the eigenvalues of $Q=X^tX$. The finite fermionic matrix obeys $\|V_F(X)\|\le C_F|X|$. Let $e_2(\mu,\tau)$ be the spectral bottom in a nonzero ordinary Spin(9) type $\mu$ and any total color type $\tau$, including the physical singlet. Put

$$
m(t)=(t-6)_+,
\qquad \gamma(t)=m(t)(m(t)+5),
\qquad A=9\,2^{-4/3},
\qquad d=\frac{C_F}{\sqrt6}.
\tag{1}
$$

For $\sqrt{\gamma(\mu_3)}>d$,

$$
\boxed{
e_2(\mu,\tau)
\ge L(\mu_3):=
A\left[\gamma(\mu_3)^{2/3}
-d\,\gamma(\mu_3)^{1/6}\right].
}
\tag{2}
$$

All constants are independent of $\mu_1,\mu_2,\mu_4$ and of the color representation. In particular,

$$
L(t)=At^{4/3}+O(t^{1/3})\qquad(t\to\infty).
\tag{3}
$$

For every fixed $D$, if $|\mu_i-k|\le D$ for $i=1,2,3$, the result implies

$$
e_2(\mu,\tau)
\ge F(\mu_1,\mu_2,\mu_3)-C_Dk^{1/3}.
\tag{4}
$$

No corresponding anisotropic estimate with $F(\mu_1,\mu_2,\mu_3)$ is claimed when the first three entries are not within a bounded distance of one another. The uniform dependence only on $\mu_3$ is nevertheless exactly what the rectangular channel needs.

## Orbital angular inequality

Let $\psi$ first be a smooth compactly supported scalar function of exact orbital SO(9) type $b=(b_1,b_2,b_3,b_4)$. All orbital representations descend to SO(9), so these entries are integers. We prove

$$
\boxed{
\frac12\int|\nabla\psi|^2\,dX
\ge\frac{b_3(b_3+5)}2
\int\operatorname{tr}(Q^{-1})|\psi|^2\,dX.
}
\tag{5}
$$

Only types with $b_4=0$ occur, as the branching argument below also proves. The inverse is used on the full-rank set, whose complement has Lebesgue measure zero. If $b_3=0$, the right side is interpreted as zero.

On the full-rank set the polar decomposition is

$$
X=ZQ^{1/2},\qquad Z\in\operatorname{SO}(9)/\operatorname{SO}(6),
\qquad
dX=c(\det Q)^{5/2}\,dQ\,dZ.
\tag{6}
$$

The last factor is invariant probability measure on the Stiefel manifold. In particular the conditional measure for every fixed $Q$ is Haar measure; this also follows directly from spatial rotation invariance of Lebesgue measure.

Choose a measurable diagonalization $Q=V\operatorname{diag}(q_i)V^t$ and set $s_i=\sqrt{q_i}$. Let $D_s$ be the $9\times3$ matrix with entries $(D_s)_{ia}=s_i\delta_{ia}$ for $i\le3$ and zero otherwise. Write $X=gD_sV^t$, and denote the corresponding function of $g$ by $f_Q(g)$. It is right invariant under $H=\operatorname{SO}(6)$ acting on rows $4,\ldots,9$.

For a unit plane generator $E_{ab}$, the body derivative is the derivative of $f_Q(g\exp(tE_{ab}))$. Denote its self-adjoint version by $J_{ab}$. The eighteen tangent vectors

$$
gE_{i\alpha}D_sV^t,
\qquad 1\le i\le3,\quad4\le\alpha\le9,
$$

are mutually orthogonal and have squared norms $q_i$. Bessel's inequality for the Euclidean gradient therefore gives

$$
\frac12\|\nabla\psi\|^2
\ge\int c(\det Q)^{5/2}\,dQ\,
\frac12\sum_{i=1}^3\frac1{q_i}
\langle f_Q,A_if_Q\rangle_{G/H},
\qquad
A_i=\sum_{\alpha=4}^9J_{i\alpha}^2.
\tag{7}
$$

There are three additional mutually orthogonal left orbit directions with squared lengths $q_i+q_j$. Their contributions are nonnegative and were omitted. Thus (7) does not involve the singular denominators $(s_i-s_j)^{-2}$ of a fully inverted singular-value metric.

The orbital isotypic projection acts only on the $g$ coordinate, so $f_Q$ belongs to the same $b$ isotype for almost every $Q$. Its multiplicity fiber is $V_b^H$. On this fiber, $A_i$ is exactly the quadratic Casimir of $\operatorname{SO}(7)$ acting on $\operatorname{span}(e_i,e_4,\ldots,e_9)$: the missing SO(6) Casimir annihilates $V_b^H$.

Choose the subgroup chain

$$
\operatorname{SO}(9)\supset\operatorname{SO}(8)
\supset\operatorname{SO}(7)\supset\operatorname{SO}(6),
$$

where the last two groups are the ones just specified. Write the intermediate highest weights as $\nu$ and $\eta$. The standard consecutive orthogonal branching inequalities are

$$
\begin{aligned}
b_1&\ge\nu_1\ge b_2\ge\nu_2\ge b_3\ge\nu_3\ge b_4\ge|\nu_4|,\\
\nu_1&\ge\eta_1\ge\nu_2\ge\eta_2\ge\nu_3\ge\eta_3\ge|\nu_4|.
\end{aligned}
\tag{8}
$$

An SO(7) type contains an SO(6) singlet exactly when $\eta=(\ell,0,0)$. Substituting this in (8) forces $\nu_3=\nu_4=b_4=0$ and

$$
\ell\ge\nu_2\ge b_3.
$$

The SO(7) Casimir of this spherical type is $\ell(\ell+5)$. Consequently

$$
A_i\big|_{V_b^H}\ge b_3(b_3+5)I,
\tag{9}
$$

for each $i$, even though the three operators need not commute. Inserting the three separate operator inequalities into (7) proves (5).

For the exact scalar rectangle $b=(r,r,r,0)$, the inequalities force $\ell=r$ for every $i$. Thus (9) is equality. This identifies the precise angular coefficient $r(r+5)$; only radial and the omitted nonnegative angular energy remain beyond (5).

## Finite fermion shift

The SU(2) fermionic module is the tensor product of three one-color Clifford modules. As a Spin(9) module, each one-color factor decomposes as $44\oplus84\oplus128$, with highest weights $(2,0,0,0)$, $(1,1,1,0)$, and $(3/2,1/2,1/2,1/2)$. Every coordinate of every weight of each factor has absolute value at most two. Therefore every weight of the full internal fermionic module has coordinates bounded by six.

Here is an explicit justification that this bounds the shift of each orbital highest-weight coordinate. If total type $\mu$ occurs in $V_b\otimes F_2$, then $V_b$ occurs in $V_\mu\otimes F_2^*$. Write $\rho=(7/2,5/2,3/2,1/2)$. Multiplying the Weyl numerator for $V_\mu$ by the Weyl-invariant character of $F_2^*$ expresses the result as a sum of alternating numerators with parameters $\mu+\rho+\omega$, where $\omega$ runs over its weights. Every nonzero term is moved into the dominant chamber by a signed permutation; singular terms vanish, and cancellations can only remove constituents.

Thus any resulting $b+\rho$ is the decreasing rearrangement of the absolute values of the four coordinates of some $\mu+\rho+\omega$. Perturbing four ordered nonnegative numbers by coordinate errors at most six, taking absolute values, and sorting changes each ordered coordinate by at most six. Hence

$$
|b_i-\mu_i|\le6,
\qquad i=1,\ldots,4.
\tag{10}
$$

Decompose a total-type-$\mu$ test vector into its scalar orbital types. The kinetic form and the multiplier $\operatorname{tr}(Q^{-1})$ commute with orbital rotations, so their cross terms between distinct orbital types vanish after integration. Equations (5) and (10) give the exact vector-valued inequality

$$
\boxed{
\frac12\|\nabla\psi\|^2
\ge\frac{\gamma(\mu_3)}2
\int\operatorname{tr}(Q^{-1})\|\psi(X)\|^2\,dX.
}
\tag{11}
$$

Neither this decomposition nor any preceding step imposes Gauss law or bounds the color representation. The same inequality consequently holds after projection onto any color isotype.

## Energy optimization

For $\gamma>0$, introduce the scalar function

$$
U_\gamma(q)=\frac\gamma2\sum_iq_i^{-1}+\sum_{i<j}q_iq_j.
\tag{12}
$$

The exact classical minimization gives

$$
\inf_{q_i>0}U_\gamma(q)
=F(\sqrt\gamma,\sqrt\gamma,\sqrt\gamma)
=A\gamma^{2/3}.
\tag{13}
$$

For completeness, the objective is strictly convex in the logarithms of the $q_i$ and has compact sublevel sets. Its unique minimizer is permutation invariant, hence $q_i=(\gamma/4)^{1/3}$, which gives (13).

The same scalar function controls the Yukawa term with the correct angular scale. For positive $q_i$,

$$
\left(\sum_iq_i^{-1}\right)\left(\sum_{i<j}q_iq_j\right)
=\frac{(q_1q_2+q_1q_3+q_2q_3)^2}{q_1q_2q_3}
\ge3(q_1+q_2+q_3).
$$

The last inequality is the elementary inequality $(a+b+c)^2\ge3(ab+ac+bc)$ with $a=q_1q_2$, $b=q_1q_3$, $c=q_2q_3$. Applying the arithmetic-geometric mean inequality to the two terms of $U_\gamma$ gives

$$
U_\gamma(q)\ge\sqrt{6\gamma}\,|X|.
\tag{14}
$$

Combining (11), the quartic potential, and $V_F\ge-C_F|X|$ gives, on the test core,

$$
\begin{aligned}
q_2^{\rm ung}(\psi)
&\ge\int[U_\gamma(q)-C_F|X|]\|\psi(X)\|^2\,dX\\
&\ge\left(1-\frac d{\sqrt\gamma}\right)
\int U_\gamma(q)\|\psi(X)\|^2\,dX\\
&\ge A\left(\gamma^{2/3}-d\gamma^{1/6}\right)\|\psi\|^2,
\end{aligned}
\tag{15}
$$

provided $\sqrt\gamma>d$. This proves (2). In particular the fermionic error is $O(k^{1/3})$ when $\mu_3\asymp k$; it was controlled without assuming a position moment for the trial state. The previously derived [sharp Yukawa norm](su2-fermion-constant.md) permits $C_F=16\sqrt{2/3}$, hence $d=16/3$.

The preceding inequalities also show that $T+V_4$ controls the negative fermionic part with relative coefficient $d/\sqrt\gamma<1$ in this sector. Thus the ungauged form has the semibounded Friedrichs realization used in (2). The constant lower bound passes to the closure of the smooth projected form core.

There is also a convenient bound valid for every $t=\mu_3\ge0$:

$$
\boxed{
e_2(\mu,\tau)
\ge A\left[t^{4/3}-\frac{40}{3}t^{1/3}\right].
}
\tag{15a}
$$

For $t\ge10$, one has $\sqrt\gamma\ge6>16/3$, so (2) applies. The inequalities $\gamma\ge(t-6)^2$ and $\gamma\le t^2$, followed by the tangent-line inequality for the convex function $t^{4/3}$, give

$$
\gamma^{2/3}-\frac{16}{3}\gamma^{1/6}
\ge(t-6)^{4/3}-\frac{16}{3}t^{1/3}
\ge t^{4/3}-\frac{40}{3}t^{1/3}.
$$

For $0\le t<10$, the right side of (15a) is nonpositive. The ungauged Hamiltonian is nonnegative: averaging the sixteen canonical internal supercharge squares cancels the Gauss term because every spatial gamma matrix has zero spinor trace. Thus $H_2^{\rm ung}=16^{-1}\sum_\alpha Q_\alpha^2\ge0$ on the core and on its Friedrichs closure, as in the [averaged slow-charge identity](charged-su2-semiclassical-lower.md#averaging-the-slow-charge-square). This proves the remaining range of (15a).

## Singular shape and form domain

No half-density conjugation of the polar measure occurs in (6)–(7), so no negative radial correction is hidden in the argument. The full-rank polar decomposition is smooth without requiring distinct eigenvalues. One may discard the repeated-eigenvalue set, also of measure zero, or use a measurable eigenframe: when eigenvalues coincide, the equally weighted sum of the corresponding angular terms is invariant under changing that frame.

Every normalized tangent vector used in the Bessel inequality has Euclidean norm one. Consequently its derivative is a bounded measurable coefficient applied to the weak gradient; no derivative of a selected frame is taken. The kinetic inequality first extends from smooth functions to $H^1$ by density. The final Hamiltonian inequality is proved on the projected smooth form core and then closed. This order avoids assuming, before a relative bound has been proved, that all separate kinetic and potential expectations are finite throughout a supersymmetric form domain.

## Rectangular threshold

For the physical internal rectangle, the determinant Gaussian in [rectangular-threshold-remainder.md](rectangular-threshold-remainder.md), using the constant Spin(9) and color singlet, gives

$$
L(k)\le e_2(k,k,k,0)
\le A(k+\tfrac92)(k+4)^{1/3}.
\tag{16}
$$

Both sides are $Ak^{4/3}+O(k^{1/3})$. Thus this exact internal sequence has the desired two-sided remainder.

For the ordinary SU(3) rectangle $\lambda=(k,k,k,k)$, every admissible physical internal type satisfies $\mu_3\ge k-2$. Equation (2) is uniform in the other entries, so it applies to the infimum over every such channel, not only to types known beforehand to be near a rectangle. For large $t$, $L(t)$ is increasing. The [exact ordinary exterior equality](su3-exterior-threshold.md) and the internal trial in (16) yield

$$
L(k-2)\le\inf\sigma_{\rm ess}(h_{3,(k,k,k,k)})
\le A(k+\tfrac92)(k+4)^{1/3}.
\tag{17}
$$

For positive superspin $\kappa=(k,k,k,k)$, the necessary internal condition is the stronger $\mu_3\ge k$. The [exact superspin exterior equality](superspin-exterior-threshold.md) and the trial with both prescribed signs in [rectangular-threshold-remainder.md](rectangular-threshold-remainder.md) give

$$
L(k)\le\tau^W_{\kappa,\chi}
\le A(k+\tfrac72)(k+3)^{1/3},
\qquad\chi=\pm1.
\tag{18}
$$

Therefore both actual rectangular exterior thresholds, including each superspin sign, satisfy

$$
\boxed{\tau_k=Ak^{4/3}+O(k^{1/3}).}
\tag{19}
$$

Unlike the earlier leading semiclassical bound, (17)–(19) contain a uniform quantitative lower error. No angular-label compactness or limiting minimizing sequence is needed.

## Occupied label consequence

Suppose a retained fast level $n$ gives the necessary internal condition $\mu_3\ge k-a(n+1)$ for a fixed constant $a$, with arbitrary compatible color type. For $0\le n\le\varepsilon k$ and sufficiently small fixed $\varepsilon$, (2) and the mean-value estimate for $t^{4/3}$ give

$$
e_2(\mu,\tau)
\ge Ak^{4/3}-C(n+1)k^{1/3}
\ge\tau_k-C'(n+1)k^{1/3}.
\tag{20}
$$

For $n\ge1$, the factor $n+1$ may be replaced by $2n$. This makes the label loss comparable with the fast occupation cost $nR$ once $R/k^{1/3}$ is large. The vacuum level $n=0$ still requires its exact physical channel threshold to preserve the threshold without a fixed $O(k^{1/3})$ loss. The [occupied-channel note](threshold-relative-occupation.md) develops that separation. Equation (20) alone is not a full exterior Hamiltonian comparison: off-diagonal occupation couplings, localization errors, and the exact vacuum extraction must also be controlled.
