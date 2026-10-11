# SU(2) low-label cancellation

Date: 2026-10-12. This constructive note studies the ordinary Spin(9) sector condition $\mu_2\ge6$, where the separate bosonic-oscillator and full-fermion norm estimate in [su2-explicit-threshold.md](su2-explicit-threshold.md) gives zero. The joint oscillator improves the local linear coefficient, but the explicit remaining inverse-square loss defeats a direct global positive lower bound. No eigenvalue or positive numerical threshold is established here.

## Fixed-color slice

Fix one color and write

$$
x^1=u=rn,\qquad x^2=s_2n+z_2,\qquad x^3=s_3n+z_3,
\qquad z_2,z_3\perp n,\qquad r>0.
$$

Set

$$
R_\parallel=(r^2+s_2^2+s_3^2)^{1/2}.
$$

The potential has the exact decomposition

$$
V=V_{\rm quad}+|z_2\wedge z_3|^2,
$$

where

$$
V_{\rm quad}=r^2(|z_2|^2+|z_3|^2)+|s_2z_3-s_3z_2|^2.
\tag{1}
$$

The two eigenvalues of its quadratic matrix for each of the eight transverse spatial directions are $r^2$ and $R_\parallel^2$. Decompose the exact fermion multiplier as $B=B_\parallel+B_\perp$, where $B_\parallel$ uses only the three parallel columns $(r,s_2,s_3)n$ and $B_\perp$ uses $(0,z_2,z_3)$.

For fixed $u,s_2,s_3$, choose $0<\kappa<1/2$, $0<\gamma<1$, and put

$$
a=\sqrt{\kappa\gamma}.
$$

Consider the joint transverse operator

$$
H_{\rm joint}=-\kappa\Delta_z+\gamma V_{\rm quad}+B_\parallel.
$$

Its bosonic ground energy is $8a(r+R_\parallel)$. A fixed color rotation aligning $(r,s_2,s_3)$ diagonalizes $B_\parallel$ without affecting the stabilizer Spin(8) action. Its 32 fast real fermions have energies

$$
\sqrt2R_\parallel(n_f-8),\qquad n_f=0,1,\ldots,16,
$$

while the remaining 16 real fermions form the slow Clifford module.

## Joint stabilizer support

The fast fermionic ground is a Spin(8) singlet. Each fast creation mode has first stabilizer weight at most $1/2$, and the slow Clifford module has first weight at most two. Consequently a joint level with total bosonic excitation number $n_b$ and fermionic occupation $n_f$ has first stabilizer highest weight at most

$$
n_b+2+\tfrac12\min\{n_f,16-n_f\}.
$$

The supplied SU(2) restriction and slice argument says that an original type $\mu$ can have only stabilizer types with first coordinate at least $\mu_2$. Thus $\mu_2\ge m>2$ forces

$$
n_b+n_f/2\ge m-2.
\tag{2}
$$

The bosonic excitation energy is at least $2ar n_b$, and

$$
\sqrt2R_\parallel n_f\ge ar n_f.
$$

It follows from (2) that, on the slice of the original $\mu$ sector,

$$
\boxed{
H_{\rm joint}\ge
8a(r+R_\parallel)-8\sqrt2R_\parallel+2ar(m-2).
}
\tag{3}
$$

For $m=6$ this becomes

$$
\boxed{
H_{\rm joint}\ge16ar-8(\sqrt2-a)R_\parallel.
}
\tag{4}
$$

Unlike the separate oscillator estimate with the full fermion support constant six, (3) retains the exact rank-one boson–fermion cancellation. At $\kappa=1/2$, $\gamma=1$, and $R_\parallel=r$, it gives the positive joint gap $\sqrt2r(m-2)$.

## Explicit residual term

The transverse configuration $(0,z_2,z_3)$ has rank at most two. The exact fermion norm in [su2-fermion-constant.md](su2-fermion-constant.md) therefore gives

$$
\boxed{\|B_\perp\|=8\sqrt2\,|z|,\qquad |z|^2=|z_2|^2+|z_3|^2.}
\tag{5}
$$

This is the exact full-fiber operator norm, not the larger rank-three radial bound. Retaining the remaining quadratic potential and completing its scalar square gives

$$
(1-\gamma)V_{\rm quad}+B_\perp
\ge(1-\gamma)r^2|z|^2-8\sqrt2|z|
\ge-\frac{32}{(1-\gamma)r^2}.
\tag{6}
$$

Let $K=\|\nabla\Psi\|^2$ and $\delta=1/2-\kappa$. Since the transverse kinetic term uses a subset of the full derivatives, equations (4) and (6), after integration, yield

$$
q_2(\Psi)\ge
\delta K+
\int\left[
16ar-8(\sqrt2-a)R_\parallel
-\frac{32}{(1-\gamma)r^2}
\right]|\Psi|^2.
\tag{7}
$$

This is a localized core inequality wherever the chosen color is nonzero. A cutoff restricting the region is allowed if it preserves Spin(9); its IMS cost is additional. The quartic remainder in (1) is nonnegative and has only been dropped.

## Largest-color region

Suppose the chosen color has largest column norm, or consider the ideal sharp region before introducing a smooth partition. Then

$$
|X|^2\le3r^2,\qquad R_\parallel\le\sqrt3r.
$$

The linear term in (7) is at least

$$
c(\kappa,\gamma)r,
\qquad
c=8\bigl[(2+\sqrt3)a-\sqrt6\bigr].
\tag{8}
$$

It is positive exactly when

$$
\kappa\gamma>b,
\qquad
b=\frac6{(2+\sqrt3)^2}=42-24\sqrt3
=0.4307806183\ldots.
\tag{9}
$$

This is feasible: $a$ can lie between $0.6563387984\ldots$ and $1/\sqrt2$. Thus the joint oscillator does provide a positive exterior linear term already at $m=6$.

For a bound using only $\mu_2\ge6$, the full spherical-degree and radial Hardy estimate in the companion note is

$$
K\ge A\int|X|^{-2}|\Psi|^2,
\qquad A=(6+25/2)^2=\frac{1369}{4}=342.25.
$$

On this largest-color region, it guarantees only

$$
\delta K\ge\frac{\delta A}{3}\int r^{-2}|\Psi|^2.
$$

Absorbing (6) would therefore require

$$
\boxed{\delta(1-\gamma)A\ge96.}
\tag{10}
$$

The exact maximum allowed by the positive linear coefficient is far smaller. At fixed $\kappa$, the product $(1/2-\kappa)(1-\gamma)$ decreases with $\gamma$, so its supremum subject to $\kappa\gamma>b$ occurs as $\gamma\downarrow b/\kappa$. Maximizing over $b<\kappa<1/2$ gives

$$
\sup\delta(1-\gamma)
=\frac{(1-\sqrt{2b})^2}{2}
=0.002577388071\ldots.
\tag{11}
$$

Hence

$$
A\sup\delta(1-\gamma)=0.8821110674\ldots<96.
$$

This failure occurs before any partition or gauge-coordinate error. It is not repaired by optimizing the two scalar allocation parameters. Even replacing the factor three in (10) by one would leave the available $0.8822$ below the required $32$.

## Favorable principal-axis comparison

A principal color axis has $s_2=s_3=0$ and hence $R_\parallel=r$. Ignoring its coordinate and localization costs, equation (4) would then have positive linear coefficient whenever

$$
\kappa\gamma>\frac29.
$$

Even granting the favorable radial comparison $K\ge A\int r^{-2}|\Psi|^2$, which is stronger than the actual generic radial inequality, the largest possible allocation product is

$$
\sup\delta(1-\gamma)=\frac1{18},
\qquad \frac A{18}=19.01388889\ldots<32.
\tag{12}
$$

Thus the same scalar absorption (6) still fails under this favorable idealization. A principal-axis construction may improve the result only if it also treats $B_\perp$ more sharply or supplies further usable positive terms.

The comparison uses the uniform degree bound for $\mu_2\ge6$. For an individually specified type with much larger $\mu_1$, the stronger spherical degree in the companion note can increase $A$; equations (10)–(12) do not rule out that distinct regime.

## Concrete next estimate

The missing improvement is quantitative control of $B_\perp$ together with the joint excitation gap, rather than its isolated full-fiber norm. At a principal color axis, $B_\perp$ is bilinear in one slow and one fast color fermion, so it changes the fast occupation by one and has zero diagonal compression on the fast ground. Equation (6) discards this off-diagonal structure. A joint block estimate or a completion using the supercharge would need to reduce the effective inverse-square coefficient below the angular budget, with coordinate and localization costs included.

The present result is therefore a specific successful local cancellation and an explicit failure of one global energy allocation. It does not prove that the $\mu_2=6$ threshold is zero, and does not exclude a stronger positive threshold estimate.
