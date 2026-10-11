# Localized coherent-state bound

Date: 2026-10-12. Status: new analytic deductions, pending independent review. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. This note quantizes the [full classical SU(3) obstruction](full-classical-obstruction.md) on growing spatial regions. It gives an explicit subleading error without a momentum cutoff. It does not provide a uniform estimate at arbitrary cluster separation or establish absence of quantum binding.

## Result

Put $h=k^{-1}$ and scale physical coordinates by $X=k^{1/3}x$. The rescaled relative SU(3) Hamiltonian is

$$
H_h=k^{-4/3}h_3
=\frac12p^2+V(x)+hH_F(x),
\qquad p=-ih\nabla_x,
\tag{1}
$$

up to the unitary coordinate dilation. Here $x\in\mathbb R^{72}$, $V$ is the quartic bosonic potential, and $H_F$ is the original linear Yukawa matrix evaluated at $x$.

Fix $a,M>0$. Consider ordinary Spin(9) types $\lambda$ with

$$
\nu=h\lambda,\qquad \nu_1\le M,\qquad \nu_3\ge a.
\tag{2}
$$

There is $C=C(a,M)$, with the fixed SU(3) fermion representation included in the constant, such that every normalized vector in this type supported in $|x|\le R$, where $1\le R\le h^{-1/2}$, satisfies

$$
\boxed{
\langle H_h\rangle
\ge F(\nu_2,\nu_3,\nu_4)-C\sqrt h\,R.
}
\tag{3}
$$

The more detailed estimate below also applies under the moment assumption $\langle|x|^2\rangle\le R^2$. Coincident angular weights and $\nu_4=0$ are allowed. No momentum cutoff or regularity of the highest-weight limit away from Weyl walls is required.

For $R=h^{-\beta}$ with $0\le\beta<1/2$, the error in (3) is $O(h^{1/2-\beta})$. In physical variables, the supported region has radius $k^{1/3+\beta}$ and

$$
\langle h_3\rangle
\ge k^{4/3}F(\lambda_2/k,\lambda_3/k,\lambda_4/k)
-Ck^{5/6+\beta}.
\tag{4}
$$

This is a localized comparison with the classical coefficient. The quantum breakup threshold has separate subleading corrections. Equation (4) neither compares those corrections nor covers arbitrarily distant channels.

## Coherent-state convention

For position width $\delta>0$, use the normalized Gaussian

$$
g_{x,p}^{h,\delta}(y)
=(\pi\delta^2)^{-72/4}
\exp\left[-\frac{|y-x|^2}{2\delta^2}
+\frac{i}{h}p\cdot(y-x)\right].
\tag{5}
$$

The resolution measure is $(2\pi h)^{-72}\,dx\,dp$. For a normalized fermion-valued vector $\psi$, its Husimi probability is

$$
d\mu_\psi(x,p)
=(2\pi h)^{-72}
\left\|\langle g_{x,p}^{h,\delta},\psi\rangle_{L^2}\right\|_F^2\,dx\,dp.
$$

Anti-Wick quantization with (5) and Weyl quantization are related by

$$
\operatorname{AW}_{h,\delta}(b)
=\operatorname{Op}_h^W\left(
e^{\delta^2\Delta_x/4+h^2\Delta_p/(4\delta^2)}b
\right).
\tag{6}
$$

The classical bound holds without Gauss law, so it applies at every phase-space point in this resolution. Individual coherent states need not be gauge singlets. This avoids introducing a gauge-projected coherent-state resolution.

## Exact Hamiltonian symbol

With the normalization of the problem, the adjoint SU(3) Casimir is six. Consequently

$$
\Delta_xV=48|x|^2,
\qquad \Delta_x^2V=6912,
\qquad \Delta_p(p^2/2)=72.
$$

The inverse heat expansion in (6) terminates. The exact anti-Wick symbol of (1) is

$$
b_{h,\delta}(x,p)
=\frac12p^2+V(x)+hH_F(x)
-18\frac{h^2}{\delta^2}
-12\delta^2|x|^2+216\delta^4.
\tag{7}
$$

The linear matrix $H_F$ has no ordering correction. Let

$$
B_3=\sup_{|x|=1}\|H_F(x)\|<\infty.
$$

One may use $B_3\le16\sqrt3$: the real antisymmetric fermion coefficient matrix has dimension 128 and squared Hilbert--Schmidt norm $96|x|^2$, while its Clifford quadratic has operator norm at most one quarter of the matrix trace norm. The precise best constant is not needed here.

The classical theorem gives

$$
\frac12p^2+V(x)
\ge F\bigl(s_2(\ell),s_3(\ell),s_4(\ell)\bigr),
\qquad
\ell_{ij}=x_i\cdot p_j-x_j\cdot p_i,
\tag{8}
$$

where $s_1\ge\cdots\ge s_4\ge0$ are the skew singular values of $\ell$. Using $\operatorname{AW}(|x|^2)=|x|^2+36\delta^2$, (7) gives the form bound

$$
\begin{aligned}
\langle H_h\rangle\ge{}&
\int F\bigl(s_2(\ell),s_3(\ell),s_4(\ell)\bigr)\,d\mu_\psi\\
&-18\frac{h^2}{\delta^2}
-12\delta^2\langle|x|^2\rangle-216\delta^4
-B_3h\sqrt{\langle|x|^2\rangle+36\delta^2}.
\end{aligned}
\tag{9}
$$

The sign of the last constant in (9) accounts for the Gaussian position variance: the positive $216\delta^4$ in the lower symbol is combined with $-12\delta^2\int|x|^2d\mu_\psi$.

## Angular concentration

It is enough to prove the invariant form estimate on highest-weight vectors of the ordinary type. The Hamiltonian and radial localization commute with Spin(9), so the estimate then holds on the full isotypic component by its representation/multiplicity decomposition.

Let

$$
L_{ij}=x_i\cdot p_j-x_j\cdot p_i,
\qquad J_{ij}=L_{ij}+hS_{ij},
$$

where $S_{ij}$ are the finite-dimensional fermion spin generators. Let $c$ be the skew matrix whose four Cartan entries are $\nu$, and put $\rho=(7,5,3,1)/2$. On a normalized total highest-weight vector,

$$
\sum_{i<j}\|(J_{ij}-c_{ij})\psi\|^2
=2h\,\rho\cdot\nu.
\tag{10}
$$

This follows directly from the quadratic Casimir $|\lambda|^2+2\rho\cdot\lambda$ and the highest-weight expectations. Write

$$
C_S=\left\|\sum_{i<j}S_{ij}^2\right\|.
$$

The triangle inequality in the direct sum over generators yields

$$
\sum_{i<j}\|(L_{ij}-c_{ij})\psi\|^2
\le\left(\sqrt{2h\,\rho\cdot\nu}+h\sqrt{C_S}\right)^2.
\tag{11}
$$

For each spatial pair, the exact forward anti-Wick formula is

$$
\begin{aligned}
\operatorname{AW}_{h,\delta}(\ell_{ij}^2)
={}&L_{ij}^2
+\frac{\delta^2}{2}\sum_{a=1}^8(p_{ia}^2+p_{ja}^2)\\
&+\frac{h^2}{2\delta^2}\sum_{a=1}^8(x_{ia}^2+x_{ja}^2)
+8h^2.
\end{aligned}
\tag{12}
$$

For the constant, Weyl quantization of $\ell_{ij}^2$ differs from $L_{ij}^2$ by $4h^2$, and the mixed Gaussian heat term contributes another $4h^2$. Also $\operatorname{AW}(\ell_{ij})=L_{ij}$. Summing (12) therefore gives

$$
\begin{aligned}
D_\psi
:={}&\int\sum_{i<j}(\ell_{ij}-c_{ij})^2\,d\mu_\psi\\
={}&\sum_{i<j}\|(L_{ij}-c_{ij})\psi\|^2
+4\delta^2\langle p^2\rangle
+4\frac{h^2}{\delta^2}\langle|x|^2\rangle+288h^2\\
\le{}&\left(\sqrt{2h\,\rho\cdot\nu}+h\sqrt{C_S}\right)^2
+4\delta^2\langle p^2\rangle
+4\frac{h^2}{\delta^2}\langle|x|^2\rangle+288h^2.
\end{aligned}
\tag{13}
$$

Hoffman--Wielandt, applied to the Hermitian matrices $i\ell$ and $ic$, gives

$$
\int|s(\ell)-\nu|^2\,d\mu_\psi\le D_\psi.
\tag{14}
$$

The factors of two cancel because the nonzero singular values occur in pairs. This controls the complete angular spectrum using only the quadratic Casimir; higher central invariants and a momentum truncation are unnecessary.

## Regularity of the classical coefficient

Eliminating the third radius in the definition of $F$ gives

$$
F(b,c,d)=\inf_{q_1,q_2>0}
\left[
\frac{b^2}{2q_1}+\frac{c^2}{2q_2}+q_1q_2
+\sqrt2\,d\sqrt{q_1+q_2}
\right].
\tag{15}
$$

If $b,c\ge a/2$ and all weights are bounded, a bounded test energy $E_*$ confines every relevant minimizing pair to

$$
\frac{a^2}{8E_*}\le q_i\le\frac{8E_*^2}{a^2}.
$$

The three parameter derivatives of the objective in (15) are then uniformly bounded. This proves uniform local Lipschitz continuity, including $d=0$. Near a target satisfying (2), the first two arguments of $F$ have exactly this positive lower bound. Outside an $a/2$ neighborhood of the target, nonnegativity of $F$ extends the estimate to the global one-sided inequality

$$
F(s_2,s_3,s_4)
\ge F(\nu_2,\nu_3,\nu_4)-C(a,M)|s-\nu|.
\tag{16}
$$

For example, the extension constant can be chosen at least $2\sup_{\nu_1\le M}F(\nu_2,\nu_3,\nu_4)/a$. Cauchy--Schwarz and (14) imply

$$
\int F\bigl(s_2(\ell),s_3(\ell),s_4(\ell)\bigr)\,d\mu_\psi
\ge F(\nu_2,\nu_3,\nu_4)-C(a,M)\sqrt{D_\psi}.
\tag{17}
$$

Together, (9), (13), and (17) are the explicit localized bound for arbitrary coherent width $\delta$.

## Growing region

Choose the standard width $\delta^2=h$. To prove a lower bound below $F(\nu_2,\nu_3,\nu_4)$, it suffices to consider energies at most a fixed $E_0$ larger than the maximum of this coefficient on (2). Since $V\ge0$ and $H_F\ge-B_3|x|$,

$$
\langle p^2\rangle\le2(E_0+B_3hR)
\quad\text{when}\quad\langle|x|^2\rangle\le R^2.
\tag{18}
$$

For $1\le R\le h^{-1/2}$, this kinetic bound is uniform. Equations (13) and (17) give an angular error at most $C\sqrt h(1+R)$. The remaining terms in (9) give

$$
\begin{aligned}
\langle H_h\rangle\ge{}&F(\nu_2,\nu_3,\nu_4)
-C\sqrt h(1+R)\\
&-18h-12hR^2-216h^2
-B_3h\sqrt{R^2+36h}.
\end{aligned}
\tag{19}
$$

For the stated radius range, every displayed error is bounded by a constant times $\sqrt hR$, proving (3). States with energy above $E_0$ satisfy (3) immediately, so (18) is a proof device rather than an extra assumption of the result.

Optimizing only the scalar ordering error would instead suggest $\delta^2=h/R$. That choice makes the angular variance term $4h^2\delta^{-2}\langle|x|^2\rangle$ as large as $4hR^3$. It is therefore less useful for this joint energy/angular estimate. The standard width already permits every $R=h^{-\beta}$ with $\beta<1/2$.

## Exterior limitation

The scalar anti-Wick lower symbol is not uniformly controlled along an unbounded channel. This remains true at a fixed nonzero four-weight angular spectrum. For a concrete phase-space family, take

$$
C_0=\operatorname{diag}(1,1,-2)/\sqrt6
$$

and three trace-orthonormal SU(2) block generators $T_1,T_2,T_3$. Put $X_1=RC_0$, $P_2=\nu_1C_0/R$, and realize the three remaining angular weights by paired internal coordinates along the $T_i$. The central direction commutes with the block. Thus the full angular spectrum is fixed, and the classical energy approaches $F(\nu_2,\nu_3,\nu_4)$ as $R\to\infty$ after choosing the internal radii appropriately.

Nevertheless, (7) at these points contains $-12\delta^2R^2$. The smallest Yukawa eigenvalue also has a negative term linear in $R$: the nonzero charged fermion modes of $C_0$ give

$$
\lambda_{\min}(H_F(RC_0+Y))=-cR+O(1),\qquad c>0,
$$

for fixed internal $Y$. Even choosing $\delta$ depending on $R$ to balance the scalar ordering terms leaves an error of order $hR$. This is not a physical instability: the actual transverse oscillator zero-point energy cancels the corresponding fast fermion energy. The scalar phase-space lower symbol discards that cancellation by allowing the fast coordinate and momentum to vanish simultaneously.

A global continuation therefore needs the actual fast oscillator/fermion structure, an equivalent supersymmetric localization argument, or another estimate preserving that cancellation. The growing-support result (3) does not bridge this exterior issue and supplies no uniform remainder at arbitrary physical separation.

## Superspin corollary

Use the established exact positive-spectral-space decomposition $\mathcal H^+\cong V_{256}\otimes W$, with ordinary Spin(9) acting diagonally and superspin acting on $W$; see [superspin route](superspin-route.md). In superspin type $\kappa$, the ordinary constituents belong to $V_{256}\otimes\kappa$. Since $V_{256}$ is fixed, their highest weights $\lambda$ differ from $\kappa$ by a uniformly bounded amount.

Let a normalized vector of superspin $\kappa$, with either color-conjugation sign, satisfy the support or second-moment hypothesis used in (3). If $\eta=h\kappa$ obeys $\eta_1\le M$ and $\eta_3\ge a>0$, then for sufficiently small $h$,

$$
\langle H_h\rangle
\ge F(\eta_2,\eta_3,\eta_4)-C\sqrt h\,R,
\qquad 1\le R\le h^{-1/2}.
\tag{20}
$$

Indeed, ordinary isotypic projectors commute with $H_h$ and radial multiplication. They preserve a common support ball, and the ordinary estimates sum over their orthogonal components. Under a second-moment hypothesis, sum (9), (13), and (17) before applying Cauchy--Schwarz: the kinetic and second-position moments add, so the same estimate uses the original vector's moment bound. The bounded weight shift changes $F(h\lambda_2,h\lambda_3,h\lambda_4)$ by only $O(h)$, by the Lipschitz estimate above, and this is absorbed into (20). Restricting to a conjugation sign cannot weaken the bound.

This corollary assumes that the superspin vector satisfies the stated localization hypothesis. It does not assert that radial localization commutes with superspin, or that nonzero compactly supported vectors exist in a prescribed superspin sector.
