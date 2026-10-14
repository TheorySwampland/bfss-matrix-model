# Signed child threshold mesh

Date: 2026-10-14. Batch: 042. Status: exact physical sign resolution of the fixed-tail threshold mesh, with an actual signed essential-ray inclusion and resulting contour restriction; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The [operator quasimode estimate](su2-fixed-tail-operator-quasimode.md) is used at two fixed occupations without repeating its residual calculation.

## Result

Fix the ordinary parent type and the canonical conjugation convention

\[
\Lambda=(6,6,6,0),\qquad C_3:X\longmapsto-X^t,
\]

with the natural exterior lift fixing the empty vector. Put $\mu_a=(a,4,0,0)$. There are genuine positive physical SU(2) eigenvalues with the following signed parent admission:

| Parent sign | Admitted first row | Fast occupation used | Eigenvalue estimate |
| --- | --- | --- | --- |
| $+$ | $a=6,8,10,\ldots$ | $N_0=2$ | $e_a^+=3a^{2/3}+O(a^{-1/3})$ |
| $-$ | $a=7,9,11,\ldots$ | $N_0=4$ | $e_a^-=3\,2^{2/3}a^{2/3}+O(a^{-1/3})$ |

The actual eigenvalues lie in child ordinary type $\mu_a$. The two superscripts label their admitted **parent** conjugation sign; the physical child has no independent conjugation sign.

Let $\mathcal T_\chi$ be the positive child energies admitted in the ordinary parent $(\Lambda,\chi)$ channel. Then

\[
\boxed{\qquad
\operatorname{dist}(E,\mathcal T_\chi)\le C_\chi E^{-1/2}
\quad\text{for every sufficiently large }E,
\qquad\chi=\pm.
\qquad}
\tag{1}
\]

In particular, the negative sign is exactly the ordinary sign of the compact squeezed core. The previous occupation-two family supplies only the positive sign. Changing the occupation to four is necessary for the explicit negative-sign construction below.

For the actual sufficiently small positive deformation angle, $\alpha=2\theta\in(0,\pi/2)$, every selected signed energy gives an essential ray in the same ordinary parent sector:

\[
\boxed{\qquad
 e_a^\chi+e^{-i\alpha}[0,\infty)
 \subset\sigma_{\mathrm{ess,F}}(H_{3,\theta}|_{\Lambda,\chi}).
\qquad}
\tag{2}
\]

This is a signed-sector inclusion, not an inference from an unsigned spectral set. The fixed-harmonic singular sequence proving it is given below. Factoring out the finite rotation representation preserves the same inclusion on its multiplicity space.

No exact superspin restriction is imposed or inferred.

## Child normalizer and canonical phase

Choose the child Cartan generator $\sigma_3$ and spatial direction $e_9$. The internal color Weyl element is $w=i\sigma_2$. It reverses the Cartan generator and sends the two root generators into each other with a minus sign. Choose the spatial half-turn $g$ in the $8$–$9$ plane. Its restriction to $e_9^\perp$ is the reflection

\[
R:e_8\longmapsto-e_8.
\]

The product $wg$ fixes the reference Cartan background. If $b_\pm^\dagger(v)$ are the charge-$\pm1$ transverse bosonic creators, its action is

\[
\boxed{\qquad
wg:b_\pm^\dagger(v)\longmapsto-b_\mp^\dagger(Rv).
\qquad}
\tag{3}
\]

The fast vacuum contributes sign $+$. This follows from the supplied [fast-line compatible phase](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex): the vacuum over a last-six-axis center is characterized by positive overlap with the empty $T=\gamma^1\gamma^2\gamma^3$ exterior vector. Both the color action and the chosen last-six-axis spatial half-turn preserve that empty vector. Covariance therefore fixes the scalar phase, rather than leaving a choice of normalizer sign.

The slow module is the full $F=44\oplus84\oplus128$. Its $35_v=\operatorname{Sym}^2_0(\mathbb R^8)\subset44$ has even fermion parity. On it, $wg$ acts by the ordinary rank-two tensor reflection $R$, with positive disconnected extension relative to the canonical orthogonal tensor representation.

For a self-conjugate Spin(8) type $\beta$ with $\beta_4=0$, the physical extension selected by the child Spin(9) type $\mu$ has relative sign

\[
\epsilon_{\mu,\beta}=(-1)^{|\mu|-|\beta|},
\tag{4}
\]

as derived in [the physical fixed-tail branch](su2-fixed-tail-channel-branch.md#internal-branch). For $\mu_a=(a,4,0,0)$ and $\beta=(4,0,0,0)$ this is simply $(-1)^a$.

## Positive and negative finite-occupation fiber

Choose a nonzero isotropic highest vector $u\in\mathbb C^8$, $u\cdot u=0$, and a highest vector $v_{35}$ of the slow $35_v$.

At total occupation two, the neutral bosonic highest vector

\[
P_+=(u\cdot b_+^\dagger)(u\cdot b_-^\dagger)
\tag{5}
\]

has fast Spin(8) type $(2,0,0,0)$ and positive root-exchange sign. The two scalar minus signs in (3) cancel. Thus $P_+v_{35}\Omega_f$ has Cartan type $\beta=(4,0,0,0)$ and positive disconnected extension. Equations (4)–(5) admit precisely even $a$ in this fiber.

At this occupation, the conclusion retains the full fermion fiber: to reach stabilizer first weight four, the slow factor must supply its maximal first weight two, and the two creators must both be bosons of first weight one. A fast fermion creator has first weight at most one half. The saturated highest line is therefore exactly the construction in (5). There is no second occupation-two fiber with the opposite extension that could admit odd $a$ in the same child family.

At total occupation four, use instead

\[
\boxed{\quad
P_-=(u\cdot b_+^\dagger)^2
       (b_-^\dagger\cdot b_-^\dagger)
   -(b_+^\dagger\cdot b_+^\dagger)
       (u\cdot b_-^\dagger)^2.
\quad}
\tag{6}
\]

Both terms have two creators of each color charge. This is a nonzero highest vector of type $(2,0,0,0)$: in

\[
\operatorname{Sym}^2V_+\otimes\operatorname{Sym}^2V_-,
\qquad V=8_v,
\]

it is the antisymmetric combination $H_2\otimes H_0-H_0\otimes H_2$. The trace creators in (6) are genuine degree-two oscillator states, not their projection to occupation zero. Hence the total occupation is exactly four.

Root exchange interchanges the two terms of (6), so its sign is negative. The four scalar minus signs in (3) cancel. Tensoring with $v_{35}$ and the even fast vacuum supplies the same Cartan type $\beta=(4,0,0,0)$ with negative disconnected extension. Equation (4) consequently admits precisely odd $a$ in this construction.

The Spin(9) interlacing with $\beta$ holds for every $a\ge4$. Thus the two arithmetic progressions are actual global physical angular sections, with residual neutrality and the color-normalizer identification imposed before the operator trial is constructed. Other finite-occupation components and their interactions remain present in the Hamiltonian; the selected vectors need not form invariant interacting oscillator blocks.

## Exact parent conjugation map

On traceless Hermitian two-by-two matrices,

\[
-X^t=\operatorname{Ad}_{i\sigma_2}X.
\tag{7}
\]

The canonical conjugation lift and this gauge lift are the same natural exterior action, and both fix the empty vector. Hence $C_2$ acts exactly as the identity on every physical child state, at every occupation and energy.

In the labeled parent $2+1$ channel, compensate $C_3$ by the inverse of the embedded child gauge transformation in (7). The compensated map fixes the complete child variables, negates the relative vector $y$, and negates its sixteen fermions. The outer scalar fast vacuum transforms with sign $+$ under the [canonical phase convention](superspin-exterior-threshold.md#color-conjugation-convention). The exact ordinary channel action is therefore

\[
\boxed{\qquad
C_{2+1}=I_{\mathcal H_2}\otimes(-1)^{F_{\mathrm{out}}}\mathcal P_y,
\qquad (\mathcal P_yf)(y)=f(-y).
\qquad}
\tag{8}
\]

There is no child sign to multiply into this formula. It agrees with the physical signed admission rule in [the ordinary threshold criterion](su3-zero-threshold-channel-criterion.md#nested-free-channel): if the outer Clifford summand is $\sigma$ and its spherical harmonic has degree $L$, then

\[
\chi=p_\sigma(-1)^L,
\qquad p_{44}=p_{84}=+1,\qquad p_{128}=-1.
\tag{9}
\]

Equation (8) concerns the full ordinary channel. The charge-dependent recoupling that removes an outer Clifford factor for exact superspin is a different operation and is not used here.

## Unique outer coupling for this child family

For $a\ge6$, a parent occurrence is equivalent to an intermediate type

\[
\eta\subset\Lambda\otimes\sigma,
\qquad \eta\subset\mu_a\otimes\mathcal H_L,
\qquad\sigma\in\{44,84,128\}.
\tag{10}
\]

The scalar harmonic rule forces $\eta_3\le4$ and $\eta_4=0$. Outer $128$ changes the weight lattice and cannot couple the integral $\mu_a$ and $\Lambda$. Every outer $84$ weight has coordinates of absolute value at most one, so its shifted Weyl constituents have $\eta_3\ge5$. It cannot contribute.

For outer $44$, the only allowed intermediate is

\[
\eta=(6,6,4,0),
\]

with multiplicity one. Here is the finite argument retaining all possible weights, rather than only the previously chosen tensor witness. The shifted parent coordinates are

\[
\Lambda+\rho=(19/2,17/2,15/2,1/2).
\]

To make the third sorted absolute coordinate at most $\eta_3+\rho_3=11/2$, one of the first three coordinates must fall to at most $11/2$. A $44$ weight changes any coordinate by at most two. Only the third coordinate can reach this value, and it requires the unique weight $-2e_3$. This yields exactly $\eta+\rho$, with positive Weyl sign and multiplicity one. The old tensor certificate need not be rerun.

For this $\eta$ and $\mu_a$, the [exact harmonic multiplicity rule](minimal-channel-orbit.md) has

\[
u=(6,4,0,0),\qquad v=(a,6,4,0),
\]

so all three gap parameters vanish, the fourth-row factor is one, and

\[
D=|a-6|+|4-6|+|0-4|=a.
\]

Thus the entire multiplicity polynomial is

\[
\boxed{\qquad
\sum_L\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\eta,V_{\mu_a}\otimes\mathcal H_L)t^L=t^a.
\qquad}
\tag{11}
\]

There is exactly one outer harmonic degree, $L=a$. The outer Clifford factor is $44$, which is even. Equations (9)–(11) give

\[
\boxed{\qquad\chi=(-1)^a.\qquad}
\tag{12}
\]

Consequently the original even-$a$, occupation-two family enters only $C_3=+$; no hidden outer $84$ or $128$ occurrence supplies the other sign. The odd-$a$, occupation-four family enters exactly $C_3=-$.

## Actual signed eigenvalue mesh

The fixed-occupation theorem gives smooth compact physical operator-domain vectors, including all Gauss, angular, density, radial, and Yukawa terms, with

\[
\left\|\left(H_2-c_Na^{2/3}\right)\Psi_{a,N}\right\|
\le C_Na^{-1/3},
\qquad c_N=\frac32(\sqrt2N)^{2/3}.
\tag{13}
\]

Its hypothesis is merely an admitted fixed occupation; no assumption about its minimality is needed. Apply it to (5) with even $a$ and to (6) with odd $a$. Both child families have second row four and belong to the actual compact-resolvent sum $\Pi_{>2}$. The operator spectral-distance estimate therefore produces genuine positive eigenvalues with

\[
|e_a^+-3a^{2/3}|\le C_+a^{-1/3},
\qquad
|e_a^--3\,2^{2/3}a^{2/3}|\le C_-a^{-1/3}.
\tag{14}
\]

Every eigenvector in the corresponding child ordinary type has the parent admission (12), since $C_2=I$ and the ordinary type is the only child representation input in (10). No presumed occupation of the resulting interacting eigenvector is required.

For either sign, choose $a$ in its arithmetic progression nearest to $(E/c_N)^{3/2}$. Its distance from that real number is at most one. The mean-value theorem and (14) then give (1) for every large $E$. Neither a lower remainder for the sector bottom nor an eigenvalue-spacing hypothesis is used.

A useful one-sided consequence is that some admitted $p_\chi(E)$ satisfies

\[
E-C E^{-1/2}\le p_\chi(E)\le E
\tag{15}
\]

for every large $E$. To see this, apply (1) at $E-4M E^{-1/2}$, where $M$ is a sufficiently large mesh constant; its error is at most $2M E^{-1/2}$ for large $E$. A similar shift to the right gives a threshold just above $E$. Thus every sufficiently high gap between these selected thresholds has length $O(E^{-1/2})$.

## Actual signed essential ray

Fix one selected child energy $e=e_a^\chi$ and a normalized child eigenmultiplet of ordinary type $\mu_a$. The actual child real-pole correspondence supplies the same real eigenvalue for the recursively deformed child, preserving its rotation type because the deformation is equivariant. Use its full finite multiplet when forming the Clebsch–Gordan coefficient in (10)–(11).

For a desired ray parameter $t=k^2/2\ge0$, choose normalized outer radial packets supported in annuli

\[
R<|y|<R+L_R,\qquad L_R\longrightarrow\infty,
\qquad L_R/R\longrightarrow0,
\]

with radial carrier $e^{ik|y|}$ and the **fixed spherical harmonic degree $L=a$**. Couple this harmonic, the child multiplet, and the outer $44$ by the nonzero intertwiner

\[
V_\Lambda\longrightarrow V_{\mu_a}\otimes44\otimes\mathcal H_a.
\tag{16}
\]

In radial Lebesgue measure, the free center operator in this harmonic is

\[
-\frac12\partial_r^2+\frac{a(a+7)+12}{2r^2}.
\]

Its packet residual at $t$ tends to zero: the radial derivative errors are $O(L_R^{-1}+L_R^{-2})$, and the centrifugal term is $O((a+1)^2/R^2)$. Here $a$ is fixed while the singular-sequence radius tends to infinity. The finite energy $e$ may be arbitrarily large, but no uniform-in-$a$ rate is needed for the individual ray inclusion.

All these coefficients have exact parent ordinary type $\Lambda$ and sign $(-1)^a=\chi$ before reconstruction. Multiply by the actual even outer fast vacuum and reconstruct with the normalized physical binary embedding. The actual binary Schur estimates used in [the distorted essential-spectrum theorem](su3-distorted-essential-spectrum.md) make the resulting form residual at

\[
z=e+e^{-i\alpha}t
\]

tend to zero, with bounded physical form norm. One may first approximate the fixed deformed child eigenvector in its actual form norm by compact physical vectors, keeping its ordinary type, and then take $R$ larger than their supports. This enforces the binary cone without discarding any child component. The fast embedding, intrinsic cutoffs, complementary reconstruction, and extension over the physical pair orbit intertwine Spin(9) and canonical conjugation. The three distinct pair tubes can be taken disjoint; the already imposed child Weyl rule makes that extension nonzero and well defined.

The reconstructed vectors are normalized up to errors tending to zero and are weakly null because the outer radius escapes. They remain in the exact $(\Lambda,\chi)$ sector. They are therefore form singular sequences for that **restricted** actual operator, proving (2) through the common-form Fredholm criterion. This supplies the sign-restricted lower inclusion directly; no possibly vanishing projection of an unsigned singular sequence is used.

Writing the sector as $V_\Lambda\otimes\mathcal M_{\Lambda,\chi}$, equivariance gives $H_{3,\theta}=I\otimes A_{\Lambda,\chi,\theta}$. Since $V_\Lambda$ is finite dimensional, Fredholmness is equivalent for these two operators. Equation (2) consequently holds on the multiplicity space used for the core.

## Real-centered Fredholm circle

Let $\mathcal R_{\chi,\theta}$ denote the union of the selected rays in (2). Any circle centered at a real high energy $E$ whose boundary lies in the Fredholm set must have radius

\[
\boxed{\qquad
r<C_\chi\sin\alpha\,E^{-1/2}.
\qquad}
\tag{17}
\]

The constant can be enlarged to turn the strict necessary inequality into a weak upper bound. This is an upper bound on possible radii, not an assertion that a circle of comparable radius exists.

Indeed choose the threshold $p\le E$ in (15). The nearest point of its ray to $E$ has ray parameter $(E-p)\cos\alpha$ and distance

\[
(E-p)\sin\alpha\le C_\chi\sin\alpha\,E^{-1/2}.
\]

Any larger circle contains a ray point, while the same ray eventually leaves every bounded disk; it therefore crosses the circle. Equality at the minimum distance gives tangency and also fails Fredholm clearance. If the center is itself a threshold, every positive-radius circle meets its ray.

For the semiclassical scaling $E_0=h^{-4/3}$ and real normalized center $x_h\in[1/2,3/2]$, the same assertion is

\[
\boxed{\qquad
r_h\le C_\chi\sin(2\theta)\,h^2.
\qquad}
\tag{18}
\]

It applies to the actual negative-sign core sector. In particular, the previously proposed circles $r_h=A h^{4/3}$ fail even after restricting to that sign. The energy normalization changes a fixed positive original-energy radius into $A h^{4/3}$; the mesh allows at most $O(h^2)$ normalized circular radius.

## Oblique geometry and diagonal choice

For $z=x+iy$, $y\le0$, define the real intercept of the parallel ray through $z$ by

\[
b_\theta(z)=x+y\cot\alpha.
\tag{19}
\]

The sign in (19) uses $y=\operatorname{Im}z$, not positive depth. If $b_\theta(z)$ is large and positive, (1) supplies a selected threshold $p$ with $|p-b_\theta(z)|\le Cb_\theta(z)^{-1/2}$. Taking the ray point at the same imaginary height gives

\[
\boxed{\qquad
\operatorname{dist}(z,\mathcal R_{\chi,\theta})
\le Cb_\theta(z)^{-1/2}.
\qquad}
\tag{20}
\]

Thus in normalized variables, wherever $b_\theta(z)$ lies in a fixed compact positive interval, the selected essential rays are within $O(h^2)$ of every point in the lower half-plane. The assertion does not apply below the zero-threshold ray, where the required real intercept is negative.

A connected lower-half-plane contour arc avoiding the selected rays must keep its continuous intercept (19) in one gap of the selected threshold set. At high energy that gap has width $O(E^{-1/2})$ by (15), or $O(h^2)$ after normalization. Its Euclidean width perpendicular to the rays is consequently at most

\[
O(\sin\alpha\,E^{-1/2})
\quad\text{or}\quad O(\sin\alpha\,h^2).
\tag{21}
\]

This permits a long narrow arc running parallel to the rays; it supplies no comparable bound on its length. Therefore the mesh excludes a diagonal choice of real-centered circular radius $r_h\gg h^2$, but it does not by itself exclude thin noncircular contours inside one such gap. Closing such a contour around a real core center requires its real crossings to fit between neighboring admitted thresholds, and further poles may impose additional restrictions.

Where the constrained-background resolvent exists in the region of (20), its operator norm is at least the reciprocal spectral distance. The rank-finite compact-core decoupling preserves the same essential rays in the actual signed multiplicity sector. Hence the normalized background norm is at least $c h^{-2}$ in this region. This is a norm obstruction, not a lower estimate for the particular scalar self-energy pairing: a coupling vector can have additional spectral cancellations. Combining it with an asserted asymptotic size of the core coupling requires that size to be established separately.

The sign resolution proves neither a resonance nor its absence. It closes the prior gap between the unsigned threshold mesh and the actual ordinary negative-sign core sector while keeping exact superspin and scalar self-energy questions separate.
