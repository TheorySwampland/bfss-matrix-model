# Pair collision collar

Date: 2026-10-12. Status: an actual local SU(3) form estimate at the fixed-tail energy scale, using the complementary compression and Schur bounds in [SU(3) fixed-tail outer Schur](su3-fixed-tail-outer-schur.md). The deduction has not been independently reviewed. The unit [ENTRY.md](../ENTRY.md) was read in full. This note proves the ordinary signed pair-collision collar estimate; it does not assert an exact-superspin statement or supply the separate compact-region lower bound.

## Result

Fix integral $m>4$ and $0\le r\le m$. Let

$$
\lambda=(n,b,m,r),\qquad n\ge b\longrightarrow\infty,
\qquad \chi\in\{+1,-1\},\qquad E_b=b^{2/3},
$$

and write $\tau=\tau_{\lambda,\chi}$ for the exact signed ordinary $2+1$ threshold. The [fixed-tail threshold theorem](su3-fixed-tail-threshold.md#signed-threshold) gives, uniformly in $n\ge b$ and both signs,

$$
0<\tau\le C_{m,r}E_b.
\tag{1}
$$

Use the trace-normalized outer Jacobi coordinate $y\in\mathbb R^9$, so its kinetic form is $-\Delta_y/2$. Fix annular constants $0<a_0<a_1$ and a sufficiently small fixed intrinsic $2+1$ tube parameter $\delta$. On the compatible slow-center annular tube

$$
a_0R<|y|<a_1R,\qquad |B|<\delta|y|,\qquad |Y|<\delta|y|,
\tag{2}
$$

let $q_{3,R}$ be the actual physical Dirichlet form, with its exact density and gauge equivariance. There are constants $A,b_0,c>0$, depending on $m,r$ and the fixed tube and annular geometry, such that

$$
\boxed{
q_{3,R}[u]\ge
\left(\tau+c\frac{b^2}{R^2}\right)\|u\|^2,
\qquad R\ge AE_b,\quad b\ge b_0,
}
\tag{3}
$$

for every ordinary type-$\lambda$, sign-$\chi$ vector in this actual Dirichlet form domain. Constants are independent of $n$, $b$, and $R$. The bound therefore does not require $n/b$ bounded.

There is no internal eigenfunction projection, occupation cutoff, or assumption $|B|=O(E_b)$ in (3): the whole range $|B|<\delta|y|$ is retained. In particular the estimate covers the expected internal pair scale $|B|\asymp E_b$ once the outer radius is at least a sufficiently large fixed multiple of $E_b$.

## Retained angular surplus

The scalar fast extraction has the exact slow form

$$
q_s=q_2+T_y.
\tag{4}
$$

It preserves the ordinary rotation type and the prescribed conjugation sign. Extend a slow Dirichlet coefficient by zero in $(B,y)$ before decomposing its internal type and outer spherical harmonic degree. The boundaries in (2) depend only on $|B|$ and $|y|$, so this decomposition is compatible with the support condition. By the definition of the exact signed threshold, every admitted internal channel obeys $q_2\ge\tau$.

For an admitted internal Spin(9) type $\mu$ and outer harmonic degree $\ell$, remove the fixed outer Clifford module $F_{16}=44\oplus84\oplus128$. Its row shift is at most two. The exact harmonic support rule, as recorded in [low-orbit anisotropic gap](low-orbit-anisotropic-gap.md#exact-angular-support), then gives

$$
\mu_1\ge b-2,
\qquad
\mu_2\ge\max\{m-2,b-\ell-2\}.
\tag{5}
$$

For $\ell\le b/2$ and sufficiently large $b$, both $\mu_1$ and $\mu_2$ are bounded below by a fixed positive multiple of $b$. The ratio-independent [coarse SU(2) bound](full-anisotropic-su2-remainder.md#coarse-all-color-lower-bound) consequently implies

$$
e_2(\mu)\ge c_0b^{4/3}
\ge\tau+g b^{4/3}
\qquad(\ell\le b/2),
\tag{6}
$$

with fixed $g>0$ after increasing $b_0$. This bound is uniform over all remaining internal rows and arbitrarily large $\mu_1$. It needs no precise fixed-tail oscillator remainder.

On $\ell>b/2$, the outer angular kinetic form on (2) is at least

$$
\frac{\ell(\ell+7)}{2a_1^2R^2}
\ge\frac{b^2}{8a_1^2R^2}.
\tag{7}
$$

The commuting internal and harmonic decompositions therefore give the exact coefficient-form bound

$$
q_s[f]\ge
\left[\tau+c_1\min\{b^{4/3},b^2/R^2\}\right]\|f\|^2.
\tag{8}
$$

Choose a fixed sufficiently small $\beta>0$ and put

$$
B_R=\beta\frac{b^2}{R^2}.
\tag{9}
$$

For $R\ge AE_b$ and large $b$, equations (6)--(7) imply

$$
\boxed{q_s[f]\ge(\tau+B_R)\|f\|^2.}
\tag{10}
$$

One can retain almost all of the internal form. With $\theta_R=B_R/(g b^{4/3})$, reducing $\beta$ if needed gives

$$
q_s[f]\ge
(1-\theta_R)q_2[f]
+\theta_R\tau\|f\|^2+B_R\|f\|^2,
\qquad
\theta_R\le C_A b^{-2/3}.
\tag{11}
$$

The outer radial kinetic form can also be retained. These are statements about the actual slow coefficient form, not a decomposition of the interacting SU(3) operator into invariant channels.

## Physical Schur input

Let $J$ be the exact isometry through the normalized compactly cut covariant fast section, including the positive physical half-density, and set $P=JJ^*$, $Q=1-P$. These projections preserve the compatible annular Dirichlet form domain and the ordinary signed input sector. Write $L_0$ for the actual complementary form compression.

The companion [outer Schur estimate](su3-fixed-tail-outer-schur.md) supplies, after taking $A$ sufficiently large,

$$
L_0\ge\tau+c_2R.
\tag{12}
$$

A simple exact occupation comparison explains the scale $R\ge AE_b$. If $P_0$ is the scalar cross-block vacuum and $N$ its neutral total occupation, then $N\ge2(1-P_0)$. The ungauged internal form is nonnegative in every internal color type, while its physical vacuum coefficient has the exact threshold $\tau$. Since $q_2$ commutes with $P_0$ and $N$,

$$
q_2[v]\ge\tau\|P_0v\|^2
\ge\tau\|v\|^2-\frac\tau2\langle v,Nv\rangle.
\tag{13}
$$

Thus the occupied internal loss is absorbed by the cross-block fast gap once $R$ is a sufficiently large multiple of $\tau$. The other geometric condition in the actual complementary-gap proof, $R^5\ge C(\tau+R)^2$, holds uniformly at $R\ge AE_b$ for large $b$.

For every energy $\mathcal E$ with $\mathcal E/R$ bounded and $L_0-\mathcal E\ge c_3R$, the same companion result gives the restricted-input Schur inequality

$$
\mathfrak f_{\mathcal E,R}[f]
\ge(1-CR^{-3})q_s[f]
-\mathcal E\|f\|^2-CR^{-2}\|f\|^2.
\tag{14}
$$

Its constants are uniform in the growing angular label and energy. The full slow form $q_s$, including outer derivatives, appears in (14). No internal-only charge estimate is substituted for it. The exact retained commuting-locus cancellation removes a spurious $|B|R^{-2}$ charge error; see [covariant channel diagonal form](covariant-channel-diagonal-form.md). For $m>4$, equation (5) also places every retained internal coefficient in $\Pi_{>2}$, where [internal valley coercivity](internal-valley-coercivity.md#result) controls its internal kinetic and quartic forms uniformly.

## Full physical norm

To obtain (3), apply (14) at a slightly raised energy rather than estimating only the retained norm at $\mathcal E=\tau$. Set

$$
\mathcal E_R=\tau+\frac{B_R}{2}.
\tag{15}
$$

Because $b^2=E_b^3$, the exterior scale gives

$$
\frac{B_R}{R}\le\frac\beta{A^3},
\qquad
\frac{\mathcal E_R}{R}
\le\frac{C_{m,r}}A+\frac\beta{2A^3}.
\tag{16}
$$

Choose $A$ so that $\beta/(2A^3)\le c_2/2$. Then (12) implies $L_0-\mathcal E_R\ge c_2R/2$, and (14) applies with a uniform constant. Substituting (10) gives

$$
\mathfrak f_{\mathcal E_R,R}[f]
\ge\left[\frac{B_R}{2}
-CR^{-3}(\tau+B_R)-CR^{-2}\right]\|f\|^2.
\tag{17}
$$

The error divided by $B_R$ is bounded explicitly by

$$
C\left(R^{-3}+\frac{\tau}{\beta b^2R}
+\frac1{\beta b^2}\right)
\le C_{A,m,r}\,b^{-2}.
\tag{18}
$$

Hence, uniformly over every $R\ge AE_b$, sufficiently large $b$ gives $\mathfrak f_{\mathcal E_R,R}[f]\ge B_R\|f\|^2/4$.

For any actual physical form vector $u=Jf+g$, the exact restricted-input square completion is

$$
q_{3,R}[u]-\mathcal E_R\|u\|^2
=\mathfrak f_{\mathcal E_R,R}[f]
+\|(L_0-\mathcal E_R)^{1/2}(g-g_{*,R})\|^2.
\tag{19}
$$

The complementary minimizer $g_{*,R}$ lies in the actual complementary form domain. Equation (19) is the closed-form identity of [the restricted-input Schur argument](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output); it does not assign an ordinary type to a charge output. Both terms on its right are nonnegative. Therefore $q_{3,R}[u]\ge\mathcal E_R\|u\|^2$, proving (3) with $c=\beta/2$ for the full physical norm. No assumption that the actual complement minimizes an annular form is made.

## Localization cost

The annuli must be cut in the slow outer coordinate $|y|$, as in (2), so that $P$ preserves their support. Their physical radii satisfy $|X|\asymp|y|\asymp R$ uniformly in the fixed tube. A smooth dyadic partition in $|y|$, combined with any fixed invariant shape partition lying strictly inside a slightly enlarged $2+1$ tube, has physical IMS density at most

$$
C_{\mathrm{IMS}}|y|^{-2}.
\tag{20}
$$

The constant may depend on the fixed tube width and transition profile but is independent of $b,n$, and the annular radius. Apply (3) to each compatible annular piece and sum the exact scalar IMS identity. Bounded overlap and annular comparability yield, for a vector supported in the exterior pair collar,

$$
q_3[u]-\tau\|u\|^2
\ge\bigl(c_4b^2-C_{\mathrm{IMS}}\bigr)
\int |y|^{-2}|u|^2.
\tag{21}
$$

For $b$ sufficiently large this is a strictly positive weighted form bound. At the joining radius $R_*=AE_b$, the local barrier is of order $b^{2/3}$ whereas the transition IMS cost is $O(b^{-4/3})$; their ratio is $O(b^{-2})$. All fixed invariant shape-transition costs have the same absorption.

The internal cutoff used here is a fixed function of $|B|/|y|$. An independent cutoff at $|B|\asymp E_b$ would instead cost $O(E_b^{-2})$ on every outer annulus, which the decaying barrier $b^2/R^2$ cannot absorb uniformly as $R\to\infty$. The whole internal tube is retained in (3), so that extra cutoff is unnecessary.

Equation (21) handles the pair collar and its localization loss. Completing a global nonbinding theorem still requires the lower estimate on the complementary compact region $|X|\lesssim AE_b$ and the other exterior shapes. The present argument supplies the exact-threshold bridge from that region to arbitrarily large pair separation.
