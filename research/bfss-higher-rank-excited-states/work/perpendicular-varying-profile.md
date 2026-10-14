# Comparable critical profile

Date: 2026-10-14. Batch: 042. Status: a new full critical family with comparable positive- and negative-kinetic amplitudes, its complete aligned transverse dynamics, and an exact relative-orientation degeneracy; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The accepted [spin-three quartic](active-spin-three-quartic.md), [mixed coefficient](perpendicular-positive-channel.md), [perpendicular Gram Hessian](perpendicular-gram-reduction.md), and [full Clifford coefficient](perpendicular-split-family.md) are inputs. Their old certificates were not rerun.

## Result

The full scalar quartic has a smooth **twenty-dimensional critical-zero family** in which the tetrahedral spin-three profile and the tripodal perpendicular profile coexist with arbitrary amplitude ratio and arbitrary relative color orientation. This family reaches configurations with comparable negative-kinetic amplitudes, outside the previous small-negative-coordinate tube. It consists of actual critical points in all 45 coordinates.

At aligned color frames, the complete dynamical matrix retains exponentially growing modes for **every positive amplitude ratio**. There is no interval in which all coupled normal blocks become elliptic. The instability changes type: a rational certificate exhibits complex growing exponents at one intermediate ratio, where there are no nonzero purely real growing exponents. The shear acquires three additional real unstable pairs at an explicit amplitude threshold.

Relative color orientation introduces further geometry: one additional transverse Hessian eigenvalue crosses zero at an explicit nonzero angle, independent of amplitude ratio. Away from the stated degeneracies, the product family is the entire local critical set. These conclusions concern actual critical geometry and its linear dynamics; no compact quantum approximate eigenvector is constructed.

## Full critical family

Put

$$
\alpha=\frac{36\mu}{5},\qquad
\tau=\frac32\kappa+\frac27,\qquad
\beta=\frac{\kappa-4/7}{4},
$$

and use the color moments

$$
C_b=\left(\sum_\alpha b_\alpha^2\right)_0,
\qquad Q_{c,0}=\left((\operatorname{Tr}C_iC_j)_{ij}\right)_0.
$$

On $s=a=0$, the complete scalar restriction is exactly

$$
V_4(0,c,0,b)=V_\perp(b)+\frac92\|Q_{c,0}\|^2
+\alpha\langle C_b,Q_{c,0}\rangle.
\tag{1}
$$

Let $\mathcal C_b$ be the sixteen-dimensional nonzero tripodal critical cone, and let $\mathcal C_c$ be the four-dimensional cone of nonzero rotated tetrahedral spin-three tensors. Every point of these cones satisfies, respectively,

$$
C_b=0,\quad \nabla_bV_\perp=0,
\qquad Q_{c,0}=0.
$$

Equation (1) then gives zero potential and zero $b,c$ derivatives on their product. The remaining first derivatives also vanish. Canonical conjugation makes the quartic even in the shear variables when the other variables have odd conjugation sign. On $s=0$, a term linear in $a$ would have the form $ac^3$ or $acb^2$: odd perpendicular degree is excluded by spatial reflection, and both displayed possibilities are excluded by time reflection. Hence

$$
\boxed{\quad
\mathcal Z=\{(s,c,a,b):s=a=0,\ c\in\mathcal C_c,\ b\in\mathcal C_b\}
\subset\{V_4=0,\ \nabla V_4=0\}.
\quad}
\tag{2}
$$

This is a product in two independent configuration blocks, so it is smooth of dimension twenty. In addition to the common compact symmetry orbit, it has two amplitude parameters and three relative-orientation parameters. The relative orientation is not removed by the simultaneous physical color action.

For explicit calculation, write

$$
C^\star_1=e_{23}+e_{32},\quad
C^\star_2=e_{31}+e_{13},\quad
C^\star_3=e_{12}+e_{21},\qquad
O_i=C^\star_i/\sqrt2.
$$

An aligned representative of (2) is

$$
c=\gamma C^\star,\qquad
b_4=\sqrt t\,O_1,\ b_5=\sqrt t\,O_2,\ b_6=\sqrt t\,O_3,
\quad b_7=b_8=b_9=0,
\qquad t>0,\quad\gamma\ne0.
\tag{3}
$$

The squared norms are $\|c\|^2=6\gamma^2$ and $\|b\|^2=3t$. Thus the parameter

$$
\xi=\gamma^2/t
\tag{4}
$$

allows arbitrary comparable amplitudes; $\|c\|^2/\|b\|^2=2\xi$.

## Complete aligned Hessian

Let $O_b\subset W=\operatorname{Sym}_0(3)$ be the off-diagonal color plane of the perpendicular representative, with diagonal complement $D_b$. The spin-three moment derivative at $\gamma C^\star$ has rank three, kernel $T_c\mathcal C_c$, and image $O_b$. Its three nonzero squared singular values, in the actual trace metric of the seven tensor coordinates, are $16\gamma^2/5$. This is directly checked in the new certificate.

The perpendicular moment derivative in each coupled pair is $\sqrt t(1,-\sqrt{2/3})$ in the orthonormal coordinates used for the established $H_{\mathrm{pair}}$. Choosing signs of the spin-three normal coordinates consistently, all new $c,b$ coupling is therefore contained in three identical blocks

$$
\boxed{\quad
H_3=
\begin{pmatrix}
t(2\tau-16/7)&-2t\tau\sqrt{2/3}&4\alpha\gamma\sqrt{t/5}\\
-2t\tau\sqrt{2/3}&4t\tau/3&-4\alpha\gamma\sqrt{2t/15}\\
4\alpha\gamma\sqrt{t/5}&-4\alpha\gamma\sqrt{2t/15}&144\gamma^2/5
\end{pmatrix}.
\quad}
\tag{5}
$$

The first two coordinates are perpendicular, with kinetic coefficient $1/2$; the third is spin three, with kinetic coefficient $-\mu$. In particular, the scalar signs of (5) alone cannot decide stability.

Every other Hessian block is as follows, still in the positive trace metric on coordinates.

| Block | Dimension | Hessian eigenvalue |
| --- | ---: | ---: |
| Tangent to $\mathcal C_b$ | 16 | $0$ |
| Tangent to $\mathcal C_c$ | 4 | $0$ |
| Remaining occupied perpendicular shape | 2 | $12\beta t$ |
| Unused spatial, diagonal perpendicular color | 6 | $8t/7$ |
| Diagonal shear | 2 | $(2+3\kappa/2)t$ |
| Off-diagonal shear | 3 | $(2+5\kappa/2)t-72\mu\gamma^2$ |
| Active spin one | 3 | $-48\mu t/25-48\gamma^2/35$ |

Together with the nine coordinates in (5), the table accounts for all 45 variables. No further mixed blocks occur: the same parities used in (2) make the Hessian between $s$ or $a$ and the $b,c$ variables vanish, while the term $sacb$ is excluded by odd perpendicular degree and $sa$ times two active factors is excluded by conjugation.

For later use, define

$$
\chi_O=9-\frac{\alpha^2}{2\tau}>0,
\qquad
\chi_D=9-\frac{\alpha^2}{12\beta}<0.
\tag{6}
$$

The Schur complement of the first two coordinates in (5) is $16\gamma^2\chi_O/5>0$. Since their Hessian has one positive and one negative eigenvalue, each $H_3$ has two positive and one negative eigenvalue. The full scalar Hessian signature is therefore $(19,6,20)$ below the shear crossing and $(16,9,20)$ above it. Exactly at the crossing it is $(16,6,23)$.

## Dynamical instability at every ratio

The relevant dynamical matrix for a coupled block is

$$
A_3=\operatorname{diag}(1/2,1/2,-\mu)H_3,
\qquad \ddot z=-A_3z.
\tag{7}
$$

Divide by $t$ and let its characteristic polynomial be

$$
p(\lambda)=\lambda^3-e_1\lambda^2+e_2\lambda-e_3.
$$

The exact coefficients are

$$
\begin{aligned}
e_1&=\frac{5\tau}{3}-\frac87-\frac{144\mu}{5}\xi,\\
e_2&=-\frac{16\tau}{21}-\frac{8\mu}{5}\mathfrak d\,\xi,\\
e_3&=\frac{256\mu}{105}\left(9\tau-\frac{\alpha^2}{2}\right)\xi,
\qquad
\mathfrak d=30\tau-\frac{144}{7}-\frac{5\alpha^2}{3}.
\end{aligned}
\tag{8}
$$

Only the previously accepted coarse bounds $0.45<\mu<0.46$ and $0.72<\kappa<0.74$ are needed. Exact rational substitution gives

$$
\mathfrak d\ge\frac{6618}{3125}>0,\qquad
\chi_O\ge\frac{744489}{149375}>0,\qquad
\chi_D\le-\frac{17343}{1475}<0.
\tag{9}
$$

Thus $e_2<0$ and $e_3>0$ for every $\xi>0$. Regardless of the sign of $e_1$, the coefficient list of $p$ has exactly one sign change. Descartes' rule gives exactly one positive real eigenvalue, counted with multiplicity. The remaining two roots have positive product. If real, both must be negative. If they form a complex conjugate pair $a\pm ib$, write the positive root as $p_+>0$; then

$$
e_2=a^2+b^2+2ap_+<0
$$

forces $a<0$. In either case the first-order Hamiltonian system has two eigenvalues with positive real part and two with negative real part, as well as one imaginary pair. This applies to each of the three identical coupled blocks.

Consequently **six growing directions remain for every aligned positive ratio**, and no interval of oscillator-only normal dynamics exists. On any compact interval $0<\xi_-\le\xi\le\xi_+<\infty$, their exponential rates are bounded below by a positive constant times $\sqrt t$. This follows from continuity of the root set and the exclusion of zero or positive real roots among the unstable branches. It is a statement about the actual frozen linearization at each critical point, not a quantum gap.

The shear crossing is

$$
\xi_s=\frac{2+5\kappa/2}{72\mu}\approx0.1160026821.
\tag{10}
$$

Above it, three additional real unstable pairs occur. The spin-one block remains elliptic because both its kinetic and potential coefficients are negative. All remaining nonzero blocks in the table are elliptic.

### Certified complex exponent

The distinction between real and complex growth is actual. At $\xi=1/10$, the new certificate puts the discriminant of $p$ into tensor-product Bernstein form over the coarse rational $(\mu,\tau)$ rectangle. Every Bernstein coefficient is negative, with the exact upper bound

$$
\operatorname{disc}p\le
-\frac{197481132493162330283}{36352420806884765625}
<-5.43.
\tag{11}
$$

At the same ratio the off-diagonal shear eigenvalue divided by $t$ is at least $61/125>0$. Thus the full linearization at this point has complex growing exponents and no nonzero purely real growing exponent. The growth does not disappear when the two negative dynamical eigenvalues collide and leave the real axis.

At the accepted approximate constants, the two positive discriminant roots are about $0.0352982754$ and $0.1501203356$. These transition values are numerical diagnostics; (11), rather than those roots, is the certified complex-point assertion.

## Relative-orientation degeneracy

Now rotate the tetrahedral spin-three tensor independently of the perpendicular frame. Let $O_c\subset W$ be the rotated off-diagonal three-plane which is the image of its moment derivative. Write $U_c:\delta c\mapsto\delta Q_{c,0}$ and $T_b:\delta b\mapsto\delta C_b$.

On the normal complements of the two cone tangents, the exact $b,c$ Hessian is

$$
\begin{pmatrix}
H_b&\alpha T_b^*U_c\\
\alpha U_c^*T_b&9U_c^*U_c
\end{pmatrix}.
\tag{12}
$$

The accepted identity $T_bH_b^\dagger T_b^*=P_{O_b}/(2\tau)+P_{D_b}/(12\beta)$ gives the signed Schur form

$$
S_c=U_c^*(\chi_OP_{O_b}+\chi_DP_{D_b})U_c.
\tag{13}
$$

This is an algebraic congruence for the Hessian. It is not elimination of quantum variables or a change of kinetic signature.

Rotate the tetrahedral frame through angle $\theta$ around the third color axis. Two basis vectors of $O_c$ remain within $O_b$; the third is $\cos(2\theta)O_3+\sin(2\theta)D_1$, up to an irrelevant sign. The three eigenvalues of (13), divided by $16\gamma^2/5$, are exactly

$$
\chi_O,\qquad\chi_O,\qquad
\chi_O\cos^2(2\theta)+\chi_D\sin^2(2\theta).
\tag{14}
$$

Since the two coefficients have opposite signs, a further normal Hessian eigenvalue vanishes at

$$
\boxed{\quad
\theta_*=\frac12\arcsin\sqrt{\frac{\chi_O}{\chi_O-\chi_D}}
\in(0,\pi/4),\qquad
\theta_*\approx15.40149918^\circ.
\quad}
\tag{15}
$$

The exact formula proves the degeneracy without a numerical angle certificate. The $b,c$ Hessian has one additional zero direction there, beyond the twenty product tangents; it changes its normal Morse index across this angle. No assertion of a new bifurcating critical branch is made. Away from this degeneracy and any zero shear eigenvalue, the full Hessian kernel is exactly the product tangent. The implicit function theorem applied in normal coordinates then proves that (2) is the entire critical set in a neighborhood of such a point.

For completeness, at arbitrary relative orientation the shear Hessian is

$$
H_s=t\left[(2+3\kappa/2)P_{D_b}+(2+5\kappa/2)P_{O_b}\right]
-72\mu\gamma^2P_{O_c}.
\tag{16}
$$

The spin-one eigenvalue in the table is orientation independent. Equations (12)–(16) retain every normal block without requiring an orientation scan.

## Varying-profile transfer boundary

The full Clifford coefficient on (2) is still exactly $F_r(b)$. There is no $c$ or $a$ linear Clifford term in the accepted averaged operator. At (3), this is $\sqrt t\,F_*$ with the entire matrix $F_*$ computed in [perpendicular split family](perpendicular-split-family.md#full-fermion-coefficient). Changing the relative spin-three orientation does not change this matrix. Selecting a fiber eigenvector is not part of the calculation.

There is an exact remainder formula relevant to a varying-profile construction. Fix any critical direction $\omega\in\mathcal Z$ and translate to $y_*=R\omega$. Use the Cartesian dilation $y=R\omega+R^{-1/2}z$, with its unitary normalization, on all 45 coordinates. Since $V_4(\omega)=\nabla V_4(\omega)=0$, the transformed complete operator is exactly

$$
\begin{aligned}
K_R={}&R\left[\frac12D_z^{\mathsf T}GD_z
+\frac12\langle z,H_\omega z\rangle+F(\omega)\right]\\
&+R^{-1/2}\left[\frac16D^3V_4(\omega)[z,z,z]+F(z)\right]
+R^{-2}V_4(z).
\end{aligned}
\tag{17}
$$

Here $F(z)=F_1(z_s)+F_r(z_b)$, and $H_\omega=D^2V_4(\omega)$. No coordinate or Clifford direction has been removed. The operator equality can be used on arbitrary compact smooth full-fiber profiles, with the inherited equivariance imposed on the resulting section.

In these translated coordinates the exact compact covariance is affine: if the original section obeys $u(ky)=\rho(k)u(y)$, then its profile must obey

$$
v_R\!\left(kz+R^{3/2}(k\omega-\omega)\right)=\rho(k)v_R(z).
\tag{17a}
$$

Thus a bump concentrated only near one fixed center is not by itself a physical section. Equation (17) is an exact coordinate identity, and does not bypass the required orbit gluing or the additional moment cost of extending a profile around that orbit.

In particular, if $Q_\omega$ denotes the bracket in the first line, then a compact profile $v_R$ obeys

$$
\begin{aligned}
\|(K_R-\lambda)v_R\|
\le{}&R\|(Q_\omega-\lambda/R)v_R\|\\
&+C_\omega R^{-1/2}\|\langle z\rangle^3v_R\|
+C R^{-2}\|\langle z\rangle^4v_R\|.
\end{aligned}
\tag{18}
$$

The pure-perpendicular covariance widening estimate does not automatically extend to this family. Its compact symmetry orbit has only fifteen tangent dimensions; two radial and three genuine relative-angle tangents remain. Covariance does not turn those relative-angle derivatives into finite fiber matrices. The relative-orientation Hessian degeneracy also prevents applying a single constant-rank normal inversion across the entire product family. A comparable-amplitude tube estimate would have to address these additional derivatives and degeneracies.

A leading quadratic Weyl sequence alone does not control the last two terms when its support and moments grow. Equation (18) records the actual full-remainder requirements for that route; no sequence satisfying them is supplied here, and failure of this upper bound to decay would not itself prove a lower bound for the full residual. The established result of this note is the larger critical family, its every-ratio aligned instability, and its relative-orientation degeneracy. A quantum exclusion or construction near the comparable-amplitude family remains open.

## New computation artifact

The [new exact script](perpendicular-comparable-certificate.py) was executed using

```sh
uv run --with sympy python research/bfss-higher-rank-excited-states/work/perpendicular-comparable-certificate.py
```

Its [recorded output](perpendicular-comparable-certificate.txt) preserves the exact dynamical coefficients, spin-three moment derivative and mass normalization, rational sign bounds, rational Bernstein discriminant certificate, and relative-rotation projection. The approximate discriminant roots and angle are marked as diagnostics. All exact assertions passed. No old certificate, numerical orbit integration, quantum truncation, or independent review was performed.
