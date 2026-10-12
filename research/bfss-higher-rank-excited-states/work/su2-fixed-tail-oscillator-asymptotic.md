# SU(2) fixed-tail oscillator asymptotic

Date: 2026-10-12. Status: new actual-operator asymptotic, conditional only on the stated finite oscillator representation input, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note determines the leading energy when the first ordinary Spin(9) row diverges and the other rows stay fixed. It also proves a lower estimate uniform over a larger collection of channel labels. It does not compute the minimal admitted oscillator level or assert a new eigenstate.

## Result

Use the coupling-one physical SU(2) Hamiltonian and its ordinary Spin(9) restriction. A prescribed canonical conjugation sign may be included throughout. Write

$$
\lambda_a=(a,u,v,d),\qquad a\longrightarrow\infty,
$$

where $u,v,d$ are fixed and the labels lie on an admissible weight lattice. Let $e_2(\lambda_a)$ be the bottom of the actual physical restriction, including its continuous spectrum.

The scalar rank-one valley has one relative vector $re\in\mathbb R^9$, sixteen transverse real bosons, thirty-two fast real fermions, and sixteen slow real fermions. Its supersymmetric fast oscillator is

$$
H_f(r)=\sqrt2\,rN,\qquad N=N_b+N_f.
\tag{1}
$$

For each $N$, take the full level-$N$ oscillator fiber, tensor it with the slow Clifford module, impose residual color neutrality, and form its Spin(9)/Spin(8) associated bundle over $S^8$. Impose the physical color-normalizer identification covering $e\mapsto-e$, and any prescribed sign. Denote the resulting section space by $\mathscr K_N$. Define the **exact physical minimum occupation**

$$
N_{\min}(\lambda_a)
=\min\{N\ge0:\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_{\lambda_a},\mathscr K_N)\ne0\}.
\tag{2}
$$

This definition includes the normalizer condition; a Spin(8) interlacing test alone is not substituted for it. Neutrality makes the admitted occupations even. Suppose that on the sequence under consideration

$$
N_{\min}(\lambda_a)=N_0<\infty
\tag{3}
$$

for all sufficiently large $a$. If the minimum depends on parity, apply the statement on each corresponding subsequence. Then

$$
\boxed{
e_2(\lambda_a)
=\frac32(\sqrt2N_0)^{2/3}a^{2/3}+o(a^{2/3}).
}
\tag{4}
$$

For $N_0=0$, the bottom is exactly zero for each label admitting that vacuum channel. For $N_0>0$, the upper construction below gives the stronger one-sided remainder $O(a^{-1/3})$. No matching lower remainder of that order is asserted.

There is a useful uniform version of the lower bound. Let $A\to\infty$ and let $\mathscr L_A$ be any closed sum of physical ordinary sectors such that

$$
\mu_1\ge A-C_0,
\qquad
\mathscr L_A\text{ contains no principal oscillator level }N<N_0,
\tag{5}
$$

where $C_0,N_0>0$ are fixed. There is no upper bound on any row of $\mu$. Then

$$
\boxed{
\inf\sigma(H_2|_{\mathscr L_A})
\ge\left[\frac32(\sqrt2N_0)^{2/3}-o(1)\right]A^{2/3},
}
\tag{6}
$$

with one error uniform over the entire sum in (5). In particular, the input $\mu_1\ge b-2$ and $N\ge2p$, for a fixed positive integer $p$, gives

$$
\inf\sigma(H_2|_{\mathscr L_b})
\ge[3p^{2/3}-o(1)]b^{2/3}.
\tag{7}
$$

The representation calculation establishing a particular value of $p$ belongs to the separate channel argument.

## Exact valley form

Use the [principal-axis geometry](su2-principal-axis-geometry.md). Regarding $X$ as a real $9$-by-$3$ matrix, write

$$
X=(re,z_2,z_3),\qquad |e|=1,\qquad z_2,z_3\perp e,
\qquad Z=(z_2,z_3),
$$

where $r$ is the largest singular value. Put $\rho=|X|$. On a principal cone

$$
|Z|^2\le\eta r^2,\qquad 0<\eta<1,
\tag{8}
$$

the exact slice density is

$$
j(r,Z)=r^2\det(I_2-Z^tZ/r^2).
\tag{9}
$$

After multiplication by $j^{1/2}$, the measure is $r^8dr\,d\Omega_e\,dZ$. The combined radial and fast half-density correction is bounded below by $-C_\eta r^{-2}$. The angular and gauge kinetic terms remain positive squares. If $\xi$ is the angular derivative holding the transverse vectors parallel, the exact covector relation $\xi=rp-Zq$ gives

$$
|p|^2+|q|^2
\ge\frac{|\xi|^2}{r^2+\|Z\|_{\rm op}^2}
\ge\frac{|\xi|^2}{(1+\eta)r^2}.
\tag{10}
$$

This uses the full gauge-direction square and does not approximate the gauge-spin connection. The density (9) is invariant under horizontal angular transport, so its conjugation does not alter (10).

The potential and Yukawa decompositions are exact:

$$
V_4=r^2|Z|^2+|z_2\wedge z_3|^2,
\qquad
V_F=B_0+B_\perp,
\qquad
B_0=\sqrt2r(N_f-8),
\qquad
\|B_\perp\|\le C|Z|.
\tag{11}
$$

These normalizations and the occupation counted from the fast fermion ground are those of [transverse occupation](su2-transverse-occupation.md). For $0<\epsilon<1/2$,

$$
B_\perp\ge-\epsilon r^2|Z|^2-C\epsilon^{-1}r^{-2}.
$$

Since the bosonic oscillator has energy $\sqrt2r(N_b+8)$, one obtains on the original oscillator spectral resolution

$$
\begin{aligned}
-\tfrac12\Delta_Z+(1-\epsilon)r^2|Z|^2+B_0
&\ge(1-\epsilon)\left(-\tfrac12\Delta_Z+r^2|Z|^2\right)+B_0\\
&\ge\sqrt2r\bigl[(1-\epsilon)N-8\epsilon\bigr].
\end{aligned}
\tag{12}
$$

The nonnegative transverse quartic term may be discarded. Thus the fast lower bound retains the exact occupation coefficient in the limit $\epsilon\downarrow0$.

## Angular connection

At $e_0=e_9$, use the fiber

$$
\mathcal V=L^2(\mathbb R^8\otimes\mathbb R^2)\otimes\mathscr F_{48}.
$$

Here $\mathscr F_{48}$ is the fixed finite Clifford module of all forty-eight real SU(2) fermions. Let $D$ be the canonical connection on the associated bundle

$$
\operatorname{Spin}(9)\times_{\operatorname{Spin}(8)}\mathcal V.
$$

The bosonic part of $\xi$ is exactly the connection obtained by parallel transport in $e^\perp$. In a body frame for the fermions, its difference from $-iD$ is the action of the horizontal spatial spin generators on the finite module $\mathscr F_{48}$:

$$
\xi=-iD+\mathcal A_F,
\qquad \|\mathcal A_F(v)\|\le C|v|.
\tag{13}
$$

The constant is independent of oscillator occupation. More explicitly, for a local Spin(9) frame $g(e)$, $D$ uses the $\mathfrak{spin}(8)$ component of $g^{-1}dg$, while $\mathcal A_F$ is, up to the momentum sign convention, $-i\rho_F(\operatorname{pr}_{\mathfrak m}g^{-1}dg)$. The bosonic horizontal action has already been included in $D$. Consequently

$$
\|\xi f\|^2\ge(1-\zeta)\|Df\|^2-C\zeta^{-1}\|f\|^2,
\qquad0<\zeta<1/2.
\tag{14}
$$

This is a global bundle estimate. Changes of frame are unitary transitions, not spatial cutoffs. At $e_0$, $N$ commutes with Spin(8), so $D$ preserves every occupation, residual color neutrality, and the physical normalizer condition. The normalizer lift also preserves the decomposition $\mathfrak{spin}(9)=\mathfrak{spin}(8)\oplus\mathfrak m$. Thus it commutes with the canonical connection and occupation grading. Any additional fixed sign restriction is retained.

On an associated Spin(8) irreducible fiber $V_\sigma$ and total Spin(9) type $V_\mu$, the connection Laplacian has the exact Casimir value

$$
D^*D=C_9(\mu)-C_8(\sigma),
\tag{15}
$$

where

$$
\begin{aligned}
C_9(\mu)&=\sum_{i=1}^4\mu_i(\mu_i+9-2i),\\
C_8(\sigma)&=\sigma_1(\sigma_1+6)+\sigma_2(\sigma_2+4)
+\sigma_3(\sigma_3+2)+\sigma_4^2.
\end{aligned}
$$

For the fixed-tail family, $C_9(\lambda_a)=a^2+7a+O(1)$. For every label in (5), $C_9(\mu)\ge A^2-O(A)$ uniformly.

The level-$N$ fiber has $\sigma_1\le N+2$: bosonic creators have first stabilizer weight at most one, fast fermionic creators at most one half, the fast vacuum is a stabilizer singlet, and the slow Clifford module has first stabilizer weight at most two. Hence

$$
0\le C_8(\sigma)\le C(N+1)^2.
\tag{16}
$$

Equations (15)–(16) are valid on the whole oscillator spectral resolution, not only on a fixed finite band. A vector with cone support is extended by zero in $Z$ before this resolution is used. The cutoff has zero trace on the cone boundary, and zero extension preserves the rotation and normalizer conditions.

Combining (10), (12), and (14), and discarding the radial derivative, gives the following actual supported-form comparison:

$$
\boxed{
q_2[f]\ge
\frac{1-\zeta}{2(1+\eta)}\|r^{-1}Df\|^2
+\sqrt2\langle f,r[(1-\epsilon)N-8\epsilon]f\rangle
-C_\eta(1+\epsilon^{-1}+\zeta^{-1})\|r^{-1}f\|^2.
}
\tag{17}
$$

The fast number operator depends on $r$, but (17) is resolved at fixed $r$. No derivative of an occupation projection, or preservation of the full interacting form domain by such a projection, is required.

## Uniform lower bound

We prove (6), which includes the lower half of (4). Fix $N_0>0$ and write

$$
c_0=\frac32(\sqrt2N_0)^{2/3}.
$$

The finite fermion module supplies an absolute shift $D_0$ such that every bosonic spherical harmonic present in (5) has degree at least $A-D_0$. The ambient spherical kinetic estimate and $\|V_F(X)\|\le C\rho$ therefore give

$$
q_2\ge\frac{(A-D_0)_+^2}{2\rho^2}-C\rho.
\tag{18}
$$

Choose a small fixed $\delta>0$. On $\rho\le2\delta A^{2/3}$, the right side of (18) is at least

$$
\left[\frac1{8\delta^2}-2C\delta-o(1)\right]A^{2/3}.
\tag{19}
$$

Choose $\delta$ so that its limiting coefficient exceeds $c_0+1$. An invariant radial partition into this core and $\rho\ge\delta A^{2/3}$ costs $O_\delta(A^{-4/3})$ by IMS.

In the exterior, use a second invariant partition into the principal cone (8) and a set where $|Z|^2/r^2\ge\eta/2$. The singular-value formula

$$
V_4=r^2(s_2^2+s_3^2)+s_2^2s_3^2
$$

gives $V_4\ge c_\eta\rho^4$ on the latter set. There

$$
q_2\ge c_\eta\rho^4-C\rho\gg A^{2/3}.
\tag{20}
$$

The shape cutoffs are constant near a largest-singular-value collision. The exact invariant identity $|\nabla\arccos(r/\rho)|=\rho^{-1}$ from the principal-axis note shows that their IMS cost is $O_{\delta,\eta}(A^{-4/3})$. All localized vectors retain (5).

It remains to apply (17) on the principal exterior, where

$$
r\ge\frac{\delta}{\sqrt{1+\eta}}A^{2/3}.
\tag{21}
$$

Set $\epsilon=\zeta=A^{-1/4}$. The scalar inverse-square error in (17) is then $O_{\delta,\eta}(A^{-13/12})$, uniformly in $r$. Resolve its remaining right side by occupation, using two ranges.

For $N\le A^{3/4}$, equations (15)–(16) give

$$
D^*D\ge A^2-CA^{3/2}-CA.
$$

By (5), $N\ge N_0$. Define

$$
\gamma_{A,\eta}
=\frac{1-A^{-1/4}}{1+\eta}(1-O(A^{-1/2})),
\qquad
b_A=\sqrt2\bigl[(1-A^{-1/4})N_0-8A^{-1/4}\bigr].
$$

Both are positive for large $A$, and the scalar lower expression is

$$
\frac{\gamma_{A,\eta}A^2}{2r^2}+b_Ar
\ge\frac32\gamma_{A,\eta}^{1/3}b_A^{2/3}A^{2/3}.
\tag{22}
$$

For $N>A^{3/4}$, discard the nonnegative canonical angular form. Equations (17) and (21) give instead a lower bound $c_{\delta,\eta}A^{17/12}$, apart from the same negligible inverse-square error. Thus this entire high-occupation range lies above (22).

This division is a spectral evaluation of the comparison form after localization. It does not split an interacting state by an unproved physical projection. Combining (19)–(22) and the two IMS costs yields

$$
\liminf_{A\to\infty}A^{-2/3}
\inf\sigma(H_2|_{\mathscr L_A})
\ge c_0(1+\eta)^{-1/3}.
$$

Finally let the fixed cone width $\eta$ decrease to zero. This proves (6), uniformly over every label and multiplicity allowed in (5). In particular, neither a bounded lower tail nor a compact internal angular window was used in this lower argument.

## Physical upper trial

Assume (3) with $N_0>0$. Choose a normalized physical angular section $s_a$ in the admitted level $N_0$ and type $\lambda_a$, including the normalizer condition and prescribed sign. The level fiber is finite dimensional. Equations (13)–(16) give

$$
\|Ds_a\|^2=a^2+O(a),
\qquad
\|\xi s_a\|^2=a^2+O(a),
\tag{23}
$$

with constants uniform in $a$. All required fast oscillator moments, including moments of its angular derivative, are bounded by fixed level constants times $1+a^2$.

Let the physical oscillator variables be $Z=r^{-1/2}t$, with the normalized fixed-frequency level-$N_0$ profile in $t$. Choose

$$
r_a=\left(\frac{a^2}{\sqrt2N_0}\right)^{1/3},
\qquad w_a=a^{1/6},
$$

and a real normalized smooth radial bump $g_a$ of width $w_a$, centered at $r_a$. In the flattened measure use $r^{-4}g_a(r)$ times the scaled angular oscillator section. Multiply its fast part by a smooth invariant cutoff supported in (8), and normalize. The discarded tail begins at $|t|\asymp r^{3/2}$; fixed-level Hermite-Gaussian bounds make every required cutoff error exponentially small in $r^3$, even after the angular derivatives in (23). Pullback through the **exact** density (9) and gauge reconstruction therefore gives an actual smooth physical trial vector.

The radial derivative of the normalized oscillator profile has norm $O_{N_0}(r^{-1})$. The radial measure correction is also $O(r^{-2})$. The exact angular/color metric differs from its $Z=0$ value in expectation by at most

$$
C_{N_0}\bigl((a+1)^2r^{-5}+r^{-2}\bigr),
$$

using the fixed-level moments $\langle|Z|^2\rangle=O(r^{-1})$ and the bounded gauge-spin matrices. The bounded connection correction in (23) costs $O(a/r^2)$. Finally,

$$
|\langle B_\perp\rangle|\le C_{N_0}r^{-1/2},
\qquad
\langle|z_2\wedge z_3|^2\rangle\le C_{N_0}r^{-2}.
$$

Consequently the trial energy is

$$
\begin{aligned}
q_2[\Psi_a]
={}&\int\left(\frac{a^2}{2r^2}+\sqrt2N_0r\right)|g_a(r)|^2\,dr\\
&+O\left(w_a^{-2}+\frac{a}{r_a^2}
+\frac{a^2}{r_a^5}+r_a^{-1/2}+r_a^{-2}\right).
\end{aligned}
\tag{24}
$$

The scalar function in the integral has its minimum at $r_a$. Its second derivative there is $O(a^{-2/3})$, and $w_a^2=a^{1/3}$. Every error in (24), including the radial averaging error, is therefore $O(a^{-1/3})$. This proves

$$
e_2(\lambda_a)
\le\frac32(\sqrt2N_0)^{2/3}a^{2/3}+O(a^{-1/3}).
\tag{25}
$$

Together with (6), this proves (4). If $N_0=0$, use the same vacuum construction at radii tending to infinity for each fixed $a$. Its kinetic and geometric terms tend to zero; nonnegativity of the physical Hamiltonian then gives $e_2(\lambda_a)=0$.

## Scope

The leading coefficient comes from the exact physical finite oscillator level, including neutrality and the normalizer action. Berry connection, density, radial localization, and transverse interactions contribute lower orders. Regions away from the rank-one valley, radii below a fixed small multiple of $a^{2/3}$, and arbitrarily high fast occupations are controlled within the actual lower form argument.

The only missing input for a numerical coefficient in a specified family is the finite representation calculation in (2). The uniform implication (7) can be used directly for channel infima once their complete admitted-label and occupation conditions have been established; it does not require that the minimizing channel have a fixed lower tail.
