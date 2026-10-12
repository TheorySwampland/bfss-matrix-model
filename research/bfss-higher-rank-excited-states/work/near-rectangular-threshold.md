# Near-rectangular threshold remainder

Date: 2026-10-12. Status: a new uniform remainder deduction, pending independent review. The result extends the determinant-Gaussian calculation to bounded displacements from a four-row rectangle. Both canonical conjugation signs and both Spin(9) weight lattices are included. The exact ordinary and superspin thresholds need not agree.

## Result

Fix $D<\infty$. For every dominant Spin(9) weight $\zeta$ satisfying

$$
|\zeta_i-k|\le D\quad(1\le i\le4),\qquad k\longrightarrow\infty,
$$

and either canonical color-conjugation sign $\chi$, the actual SU(3) thresholds satisfy

$$
\boxed{
\tau^W_{\zeta,\chi}=C_*k^{4/3}+O_D(k^{1/3}),
\qquad
\tau^J_{\zeta,\chi}=C_*k^{4/3}+O_D(k^{1/3}),
\qquad C_*=9\,2^{-4/3}.
}
\tag{1}
$$

Here $\tau^J$ is the threshold in the joint **ordinary** Spin(9)/conjugation sector. The thresholds are those of the actual operators, not just a principal channel model. The unsigned ordinary threshold is their minimum and obeys the same estimate. Constants are uniform over all weights in this bounded-width family and over both signs.

The new input is an $O(k^{1/3})$ energy estimate for a determinant multiplied by a polynomial of bounded degree. Existing exact physical polynomial and fermion seeds then provide the required channel labels without further angular projection.

## Bounded polynomial insertion

Use the complex $3\times3$ matrix $Z$, determinant $D_0=\det Z$, and inactive real $3\times3$ matrix $Y$ from [rectangular-threshold-remainder.md](rectangular-threshold-remainder.md). The subscript distinguishes the determinant from the fixed width $D$. Let

$$
A(Z)=\Delta_1(Z)^a\Delta_2(Z)^b,
\qquad a,b\in\mathbb N_0,
\qquad d=2a+4b,
$$

where the highest-vector polynomials $\Delta_1,\Delta_2$ are defined in [su2-semiclassical-trial.md](su2-semiclassical-trial.md#exact-physical-polynomial). Keep $a,b$ in any fixed finite set. For a normalized constant gauge-singlet fermion vector $t$, consider

$$
\Psi_{m,\omega}
=c_{m,\omega}D_0^m A(Z)
e^{-\omega(|Z|^2+|Y|^2)/2}t,
\qquad m\in\mathbb N_0.
\tag{2}
$$

The polynomial is harmonic and homogeneous of degree $3m+d$. The exact harmonic-Gaussian kinetic identity therefore gives

$$
\langle T\rangle
=\frac{3m+d+27/2}{2}\,\omega.
\tag{3}
$$

The Yukawa expectation vanishes pointwise, since $t$ is a gauge singlet and its color-adjoint expectation is zero. It remains to estimate the quartic term with a sufficient error rate.

At $\omega=1$, first omit the insertion $|A|^2$ from the normalized scalar measure. Write

$$
Z=U\sqrt W,
\qquad W=Z^\dagger Z,
\qquad n=m+3.
$$

The polar unitary $U$ is Haar distributed on $U(3)$ and independent of $W$. The determinant calculation in the rectangular note gives

$$
\mathbb E e^{\operatorname{tr}(JW)}=\det(I-J)^{-n}.
\tag{4}
$$

Equivalently, at these integer $n$, $W$ is the sum of $n$ independent standard complex Gaussian rank-one Gram matrices. For every fixed polynomial $p$ of degree at most $s$ in the entries of $W$, its expectation is a polynomial in $n$ of degree at most $s$. If $p$ is homogeneous of degree $s$, its leading term is

$$
\mathbb E p(W)=n^s p(I)+O_p(n^{s-1}).
\tag{5}
$$

One direct proof expands the product of $s$ entries in the rank-one sum: terms with distinct Gaussian sample indices give $(n)_s p(I)$; every repeated-index term has at most $s-1$ independent indices. This proof also covers complex entries and their conjugates, using Hermiticity.

The finite Haar average

$$
f_A(W)=\int_{U(3)}|A(U\sqrt W)|^2\,dU
\tag{6}
$$

is a homogeneous polynomial of degree $d$ in $W$. To see this without differentiating a matrix square root, expand $A$ as a tensor of degree $d$. Haar averaging pairs its $d$ fundamental and $d$ conjugate fundamental indices by invariant contractions. These contractions are linear combinations of permutation pairings, each of which leaves a product of $d$ entries of $Z^\dagger Z$. Linear dependence among permutation pairings at $d>3$ does not affect their spanning property. Thus the average has precisely the asserted polynomial form. Moreover,

$$
f_A(I)>0,
\tag{7}
$$

because $A(I)=1$ and the integrand is continuous and nonnegative on a neighborhood of the identity in $U(3)$.

The active-row quartic potential is the degree-two polynomial

$$
v(W)=\frac12\left[(\operatorname{tr}\operatorname{Re}W)^2
-\operatorname{tr}((\operatorname{Re}W)^2)\right],
\qquad v(I)=3.
$$

The inactive $Y$ contribution has bounded expectation; its mixed contribution with $W$ is a polynomial of degree one in $W$. Equations (5)--(7) consequently give

$$
\begin{aligned}
\mathbb E |A(Z)|^2
&=f_A(I)n^d+O_A(n^{d-1}),\\
\mathbb E\bigl[|A(Z)|^2 V_4\bigr]
&=3f_A(I)n^{d+2}+O_A(n^{d+1}).
\end{aligned}
\tag{8}
$$

For $d=0$, the first identity is exact. Dividing and restoring $\omega$ by homogeneity yields

$$
\langle V_4\rangle
=\frac{3m^2+O_A(m)}{\omega^2}.
\tag{9}
$$

For $m\ge1$, choose $\omega=(4m)^{1/3}$. Equations (3) and (9) prove

$$
\boxed{q_2[\Psi_{m,\omega}]
=C_*m^{4/3}+O_A(m^{1/3}).}
\tag{10}
$$

This is a trial expectation, hence an upper bound for the exact internal bottom in its type. It is uniform over any fixed finite collection of $A$ and constant seeds. No Monte Carlo approximation, shape nondegeneracy, or large-degree angular projection enters the estimate.

## Exact superspin channel

The [parity-resolved physical seed construction](superspin-parity-seed.md) gives, for each $\zeta$ in (1), an allowed physical internal type of the form

$$
\mu=(\zeta_2,\zeta_3,\zeta_4,0)+O(1),
\tag{11}
$$

using one of its constant gauge-singlet fermion seeds. The scalar highest polynomial is

$$
P_{(a_1,a_2,a_3)}
=D_0^{a_3}\Delta_1^{(a_1-a_2)/2}
\Delta_2^{(a_2-a_3)/2}.
$$

The rounding rules there ensure that these exponents are nonnegative integers. Since $a_i=k+O_D(1)$, the two extra exponents range over a finite set depending only on $D$, while $m=a_3=k+O_D(1)$. The same internal type supplies both signs when the fourth target row is positive, as it is here for all sufficiently large $k$. The construction covers integral and half-integral weights.

Apply (10) to these nonzero exact-type physical vectors. The existing superspin exterior-threshold theorem gives

$$
\tau^W_{\zeta,\chi}
\le e_2(\mu)
\le C_*k^{4/3}+C_D k^{1/3}.
\tag{12}
$$

For the converse, every admitted scalar-harmonic internal type obeys $\mu_3\ge\zeta_4$. The [actual ungauged internal lower bound](su2-angular-remainder.md) is uniform in the first rows and color:

$$
H_2|_\mu\ge C_*\left(\mu_3^{4/3}-\frac{40}{3}\mu_3^{1/3}\right).
\tag{13}
$$

The scalar function on the right is increasing for $\mu_3>10/3$. Since $\zeta_4\ge k-D$, this proves the matching lower error in (1) for superspin.

## Ordinary sector with a prescribed sign

The exact [ordinary/superspin threshold relation](ordinary-superspin-threshold-relation.md) gives

$$
\tau^J_{\zeta,\chi}
=\min_{\xi:\,V_\zeta\subset F_{256}\otimes V_\xi}
\tau^W_{\xi,\chi}
\tag{14}
$$

for these high labels. This identity concerns the actual essential spectrum and retains the same canonical sign. Every $\xi$ in the finite minimum differs coordinatewise from $\zeta$ by at most two, so (12)--(13), with $D$ replaced by $D+2$, already give both ordinary estimates in (1).

For an explicit upper choice, $\xi=\zeta+2e_1$ is the Cartan product constituent of $44\otimes V_\zeta$. All Spin(9) irreducibles are self-dual; tensor reciprocity therefore gives $V_\zeta\subset44\otimes V_\xi$. This supplies an actual term in (14). Alternatively, the ordinary scalar-vacuum branching bound directly gives $\mu_3\ge\zeta_3-2$ for every admitted internal type, and (13) gives its lower estimate.

Equation (14) is a finite **minimum**, not an equality between an individual ordinary threshold and a chosen superspin threshold. The common $O_D(k^{1/3})$ remainder does not remove a possible difference of that order.
