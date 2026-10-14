# Perpendicular cone gap

Date: 2026-10-14. Batch: 040. Status: graph estimates on both positive and negative perpendicular potential cones of the complete normal space, with quantitative localization consequences; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The complete operator in [weighted quartic core](weighted-quartic-core-operator.md) and the explicit perpendicular coefficients in [mixed polarization](nonlinear-mixed-polarization.md) are inputs.

## Result

Separate the normal coordinates by their kinetic signs:

$$
x=(s,b)\in\mathbb R^{35},\qquad z=(c,a)\in\mathbb R^{10},\qquad r=|x|,
$$

$$
G_+=\operatorname{diag}(I_5,I_{30}/2),\qquad
G_-=-\operatorname{diag}(\mu I_7,3\mu I_3/2).
\tag{1}
$$

Thus the actual full-fiber operator is

$$
\mathcal K_4=\frac12D_x^{\mathsf T}G_+D_x
+\frac12D_z^{\mathsf T}G_-D_z
+\mathcal V_4(x,z)+\mathcal F(x),
\qquad \mathcal F(x)=\mathcal F_1(s)+\mathcal F_r(b).
\tag{2}
$$

Set $V_+(x)=\mathcal V_4(x,0)$. For $\nu>0$, define

$$
\Omega_{\nu,\delta,R}=
\{(x,z):r\ge R,\quad V_+(x)\le-\nu r^4,\quad |z|\le\delta r\}.
\tag{3}
$$

For every fixed finite $L$ and every $\nu>0$, there are $\delta_0(\nu)>0$, $R_0(\nu,L)<\infty$, and $C_\nu<\infty$ such that, for $0<\delta\le\delta_0$, $R\ge R_0$, $|\lambda|\le L$, and every compact smooth full-fiber vector supported in (3),

$$
\boxed{\displaystyle
\|r^{-1}Du\|+\|ru\|
\le C_\nu\|(\mathcal K_4-\lambda)u\|.}
\tag{4}
$$

In particular,

$$
\|(\mathcal K_4-\lambda)u\|\ge c_\nu R\|u\|.
\tag{5}
$$

The constants are uniform in radial support, derivative size, and the matrix-valued profile. The estimate is proved before imposing the physical covariance and therefore holds on the inherited compact smooth domain $\mathcal D_{0,\chi}$, with both half-return signs. All 45 variables remain present. No self-adjoint realization at infinity is chosen.

This channel is nonempty and contains an open cone in the full normal space. For example, at $s=0$, take

$$
b_4=t\operatorname{diag}(1,-1,0),\qquad
b_5=\frac{t}{\sqrt3}\operatorname{diag}(1,1,-2),
\qquad b_6=\cdots=b_9=0.
$$

Then $r^2=4t^2$ and the established coefficient gives

$$
V_+(x)=-\frac{16}{21}t^4=-\frac1{21}r^4.
\tag{6}
$$

Thus any $0<\nu<1/21$ admits an open angular neighborhood of this profile. The shear may vary inside that neighborhood; the ten negative-kinetic coordinates may grow proportionally to $r$. This is a different region from the narrow tetrahedral spin-three tube. It controls a neighborhood of the negative perpendicular potential with growing transverse width.

There is a second full-operator estimate of the same form on the positive cone

$$
\Omega^+_{\nu,\delta,R}
=\{r\ge R,\quad V_+(x)\ge\nu r^4,\quad |z|\le\delta r\}.
\tag{6a}
$$

Its different multiplier and proof are given in the positive-potential section below. This cone contains the positive one-polarization perpendicular ray. Thus both signs of $V_+$, when bounded away from zero on the unit sphere, admit a residual obstruction near the positive-kinetic coordinate plane. The proof of the positive case does not infer a quantum conclusion from the stability or instability of a classical orbit.

The companion [localization theorem](quartic-channel-localization.md) removes the lower radial restriction for supported test vectors: on either closed cone $\{\pm V_+(x)\ge\nu r^4,\ |z|\le\delta r\}$, including its vertex, there is a positive residual gap uniform for $|\lambda|\le L$. Its proof combines a regularized version of the multiplier with compactness of the supported graph embedding and a noncharacteristic exterior-ball uniqueness argument. This is a result on the graph closure of supported test vectors, without a reducing-subspace assertion.

The final multiplier extension below also treats every regular zero of $V_+$ on the unit sphere. Locally near such a direction, $V_+$ may have either sign. Among directions near the positive kinetic plane, only the critical zero set $\{V_+=0,\ \nabla V_+=0\}$ remains outside these configuration-cone estimates.

Equation (4) also identifies the exact localization cost: an approximate eigenvector carrying mass deep inside this cone must send a quantitatively large weighted derivative through its radial or angular collar. The final section records this statement. No assertion that an arbitrary small $L^2$ tail has a small localization cost is made.

## Quartic parity

Canonical conjugation acts by

$$
(s,c,a,b)\longmapsto(s,-c,-a,-b).
$$

The central spatial rotation $-I\in\operatorname{SO}(6)$ reverses $b$ and fixes $s,c,a$. Their composition fixes $x=(s,b)$ and reverses $z=(c,a)$. The actual scalar quartic is invariant under both operations. Hence its exact decomposition by these two groups of variables is

$$
\mathcal V_4(x,z)=V_{40}(x)+V_{22}(x,z)+V_{04}(z),
\qquad V_{40}=V_+,
\tag{7}
$$

where the subscripts denote the two homogeneous degrees. In particular there are no terms linear in $z$ at a pure-positive-kinetic configuration. Since these are finite homogeneous polynomials,

$$
|V_{22}(x,z)|\le C r^2|z|^2,\qquad
|V_{04}(z)|\le C|z|^4.
\tag{8}
$$

Their signs and all of their mixed coefficients are retained. The argument needs no separate calculation of those coefficients.

## Energy-localized multiplier

For $r>0$, put

$$
v_x=\frac{x}{r^2},\qquad
v_z=-\frac{5z}{2r^2},\qquad
m=\frac{3}{2r^2},\qquad
A=\frac12(v\cdot D+D\cdot v).
\tag{9}
$$

For a compact vector supported in (3), extend these coefficients smoothly away from its neighborhood. The displayed local coefficients determine every expression below. Alternatively all integrations can be carried out directly on $r>0$, since the support is separated from $r=0$.

Use the symmetric on-shell expression

$$
\mathcal B_\lambda=i[\mathcal K_4,A]
+m(\mathcal K_4-\lambda)+(\mathcal K_4-\lambda)m.
\tag{10}
$$

For $G=G_+\oplus G_-$ and

$$
(S_v)_{ij}=\frac12\sum_k
(G_{ik}\partial_kv_j+G_{jk}\partial_kv_i),
\qquad \Delta_G=\sum_{ij}G_{ij}\partial_i\partial_j,
$$

the exact expression is

$$
\begin{aligned}
\mathcal B_\lambda={}&D^{\mathsf T}(S_v+mG)D
-v\cdot\nabla\mathcal V_4+2m(\mathcal V_4-\lambda)\\
&-v\cdot\nabla\mathcal F+2m\mathcal F
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm.
\end{aligned}
\tag{11}
$$

The anticommutator in (10) is essential. A first-order commutator with nonnegative kinetic tensor alone has the obstruction on the positive perpendicular ray established in [quartic escape multiplier](quartic-escape-multiplier.md). The present expression is used on a different potential region and includes the energy equation itself.

## Full kinetic estimate

Write $n=x/r$. The positive block of $S_v+mG$ is

$$
\frac1{r^2}\left[
\frac52G_+-(G_+n\otimes n+n\otimes G_+n)
\right].
\tag{12}
$$

For a positive-block covector $\xi$, Cauchy–Schwarz in the $G_+$ metric gives

$$
2|(\xi\cdot G_+n)(\xi\cdot n)|
\le2(\xi^{\mathsf T}G_+\xi)
\sqrt{(n^{\mathsf T}G_+n)(n^{\mathsf T}G_+^{-1}n)}.
$$

If $t=|n_s|^2$, the squared factor on the right is

$$
\left(\frac{1+t}{2}\right)(2-t)
=1+\frac t2-\frac{t^2}{2}\le\frac98.
$$

Therefore (12) is bounded below by $\gamma_+r^{-2}I_{35}$, where one explicit positive choice is

$$
\gamma_+=\frac54-\frac{3}{2\sqrt2}>0.
\tag{13}
$$

The negative block is exactly $r^{-2}|G_-|$, also strictly positive. The mixed block is

$$
\frac{5}{2r^4}\,z\otimes(G_+x),
\tag{14}
$$

with its transpose in the other corner. Its norm is at most $5|z|/(2r^3)$. Thus, after choosing $\delta_0$ sufficiently small,

$$
S_v+mG\ge\gamma r^{-2}I_{45}
\quad\text{on }|z|\le\delta_0r,
\tag{15}
$$

for a fixed $\gamma>0$. This controls large opposite-sign momenta as well as every transverse derivative.

## Scalar and Clifford estimate

Euler homogeneity applied separately to (7) gives the exact identity

$$
-v\cdot\nabla\mathcal V_4+2m\mathcal V_4
=\frac{-V_{40}+6V_{22}+13V_{04}}{r^2}.
\tag{16}
$$

Consequently, on (3),

$$
-v\cdot\nabla\mathcal V_4+2m\mathcal V_4
\ge[\nu-C(\delta^2+\delta^4)]r^2.
\tag{17}
$$

Shrink $\delta_0(\nu)$ so that the bracket is at least $\nu/2$. The energy term has norm at most $3L/r^2$.

The matrix term is linear in $x$ and independent of $z$, so the full Clifford expression simplifies exactly to

$$
-v\cdot\nabla\mathcal F+2m\mathcal F
=\frac{2\mathcal F(x)}{r^2},
\qquad
\left\|\frac{2\mathcal F(x)}{r^2}\right\|\le\frac{C_F}{r}.
\tag{18}
$$

This estimate holds on the complete finite fermion module and requires no fiber eigenvector or factorization.

The ordering correction has a favorable sign. Indeed

$$
\operatorname{div}v=\frac{35-2-(5/2)10}{r^2}=\frac8{r^2},
$$

$$
\Delta_G r^{-2}=
\frac{-2\operatorname{tr}G_++8n^{\mathsf T}G_+n}{r^4}
=\frac{-40+8n^{\mathsf T}G_+n}{r^4}.
$$

Thus

$$
-\frac14\Delta_G\operatorname{div}v-\frac12\Delta_Gm
=\frac{110-22n^{\mathsf T}G_+n}{r^4}\ge\frac{88}{r^4}.
\tag{19}
$$

Combining (15)–(19) and increasing $R_0(\nu,L)$ gives

$$
\langle u,\mathcal B_\lambda u\rangle
\ge E(u):=\gamma\|r^{-1}Du\|^2+\frac\nu4\|ru\|^2.
\tag{20}
$$

## Graph estimate

On the cone, $|v|\le C/r$, $|\operatorname{div}v|=8/r^2$, and $|m|=3/(2r^2)$. Therefore, for $R\ge1$,

$$
\|Au\|+\|mu\|
\le C\bigl(\|r^{-1}Du\|+R^{-3}\|ru\|\bigr)
\le C_\nu\sqrt{E(u)}.
\tag{21}
$$

Symmetry on the compact smooth domain gives

$$
|\langle u,\mathcal B_\lambda u\rangle|
\le2\|(\mathcal K_4-\lambda)u\|
\bigl(\|Au\|+\|mu\|\bigr).
$$

Together with (20)–(21), this proves

$$
\sqrt{E(u)}\le C_\nu\|(\mathcal K_4-\lambda)u\|,
$$

and hence (4)–(5). There is no fixed-profile assumption. The scalar vector fields, cone, and weights are invariant under the stabilizer, canonical conjugation, and half-return operations. Restriction to the inherited equivariant domain is legitimate.

The same bound passes to graph limits of test vectors supported in the closed cone. It therefore excludes real approximate eigenvectors of that supported minimal subdomain. It does not identify this supported domain with a reducing subspace of the full operator.

## Localization consequence

Fix nested invariant angular cones with the closure of the inner cone contained in the outer cone (3), and choose a smooth scalar cutoff $\chi_R$ equal to one on the inner cone for $r\ge2R$, supported in the outer cone for $r\ge R$. It can be chosen with

$$
|\nabla\chi_R|\le C/r,\qquad
|D^2\chi_R|\le C/r^2.
\tag{22}
$$

Let $\mathcal A_R$ be its radial/angular transition region. For an arbitrary compact full-fiber vector $u$, not necessarily supported in the cone, put $f=(\mathcal K_4-\lambda)u$. The exact localization commutator is

$$
[\mathcal K_4,\chi_R]
=-i(G\nabla\chi_R)\cdot D-\frac12\Delta_G\chi_R.
\tag{23}
$$

Neither the quartic nor the Clifford term contributes to (23). Applying (4) to $\chi_Ru$ yields

$$
\begin{aligned}
\|r\chi_Ru\|+\|r^{-1}D(\chi_Ru)\|
\le C\bigl(&\|f\|
+\|\mathbf1_{\mathcal A_R}r^{-1}Du\|\\
&+R^{-2}\|\mathbf1_{\mathcal A_R}u\|\bigr).
\end{aligned}
\tag{24}
$$

All constants are independent of $R$ and of the momentum of $u$. This is an estimate of the actual localization commutator, rather than a supposition that a small mass tail makes it small.

For example, suppose normalized compact vectors $u_j$ and real $|\lambda_j|\le L$ have residual tending to zero. If the mass in the inner cone beyond $2R_j$ is at least $a>0$, where $R_j\to\infty$, then (24) forces

$$
\|\mathbf1_{\mathcal A_{R_j}}r^{-1}Du_j\|
\ge c\sqrt a\,R_j-o(1).
\tag{25}
$$

Thus fixed positive mass deep in this channel requires a diverging weighted derivative in its collar. In particular such concentration is impossible when that collar derivative is $o(R_j)$. A small $L^2$ collar mass alone is insufficient, because the indefinite principal symbol permits high opposite-sign momenta there. Further shell and collar consequences are developed in [quartic channel localization](quartic-channel-localization.md).

## Positive-potential extension

On (6a), retain $r=|x|$ and the exact parity decomposition (7), but use

$$
v_x^+=0,\qquad v_z^+=-\frac{2z}{r^2},\qquad
m^+=\frac1{r^2},\qquad
A^+=\frac12(v^+\cdot D+D\cdot v^+).
\tag{26}
$$

The positive and negative diagonal kinetic blocks of $S_{v^+}+m^+G$ are now exactly $r^{-2}G_+$ and $r^{-2}|G_-|$. The off-diagonal block is $2r^{-4}z\otimes(G_+x)$ and has norm at most $2\delta r^{-2}$. Consequently

$$
S_{v^+}+m^+G\ge\gamma^+r^{-2}I_{45}
\tag{27}
$$

for sufficiently small $\delta$, without any momentum restriction. The exact scalar term is

$$
-v^+\cdot\nabla\mathcal V_4+2m^+\mathcal V_4
=\frac{2V_{40}+6V_{22}+10V_{04}}{r^2}
\ge[2\nu-C(\delta^2+\delta^4)]r^2.
\tag{28}
$$

The full Clifford contribution is again $2\mathcal F(x)/r^2$. Here $\operatorname{div}v^+=-20/r^2$, so the exact ordering correction is

$$
-\frac14\Delta_G\operatorname{div}v^+
-\frac12\Delta_Gm^+
=\frac{-180+36n^{\mathsf T}G_+n}{r^4}.
\tag{29}
$$

It is bounded below by $-162/r^4$ and is absorbed, together with the linear Clifford term and $-2\lambda/r^2$, by the positive $r^2$ term for sufficiently large $R(\nu,L)$. Therefore the analogue of (20) holds:

$$
\langle u,\mathcal B_\lambda^+u\rangle
\ge E^+(u):=\gamma^+\|r^{-1}Du\|^2+\nu\|ru\|^2.
\tag{30}
$$

In this case the multiplier norm has the sharper bound

$$
\|A^+u\|+\|m^+u\|
\le C_\nu(\delta+R^{-3})\sqrt{E^+(u)}.
\tag{31}
$$

Indeed the only first-order term is $-2(z/r^2)\cdot D_z$, while all order-zero multiplier terms are $O(r^{-2})$. Symmetry and (30)–(31) prove

$$
\boxed{\displaystyle
\|r^{-1}Du\|+\|ru\|
\le C_\nu(\delta+R^{-3})\|(\mathcal K_4-\lambda)u\|,}
\tag{32}
$$

and in particular a bound of the form (4)–(5) on (6a). This includes arbitrary compact full-fiber profiles and arbitrary large cancelling positive and negative kinetic momenta.

The positive cone is nonempty. For $s=0$ and one spatial polarization $b_a=B\,\delta_{a4}$, the established coefficient is

$$
V_+(0,b)=\beta(\operatorname{Tr}B^2)^2=\beta r^4,
\qquad \beta=\frac{\kappa-4/7}{4}>0.
\tag{33}
$$

Every $0<\nu<\beta$ therefore gives a full angular neighborhood of that positive ray in (6a). Its radial classical motion is confining, but that fact is not needed for (32). The energy-localized expression controls the negative-kinetic variables that a purely positive radial oscillator calculation would discard.

The new [mixed-coefficient calculation](perpendicular-positive-channel.md#uniform-positive-family) gives a substantially larger explicit positive set. For arbitrary shear and one perpendicular spatial polarization,

$$
V_+(s,B\otimes u)\ge\beta\bigl(\|s\|^2+\|B\otimes u\|^2\bigr)^2,
\qquad |u|=1.
\tag{33a}
$$

Its unit-sphere section is compact, so one uniform angular neighborhood of this entire family is covered by (32). For completely arbitrary perpendicular polarization, the same exact tensor gives

$$
V_+(s,b)\ge\frac\kappa4\|s\|^4
+\frac\kappa2\|s\|^2\|b\|^2-\frac1{21}\|b\|^4.
\tag{33b}
$$

Thus a fixed angular margin above
$\|s\|^2/\|b\|^2=\sqrt{1+4/(21\kappa)}-1$
gives another explicit uniform positive cone, without restricting the perpendicular spatial or color polarization.

The cutoff identity (23) and the resulting collar estimate (24) apply to this cone as well, with the corresponding constants. The [localization note](quartic-channel-localization.md) also extends the estimates to all-radius cone-supported graph domains by regularizing the denominators and using analytic uniqueness. Neither sign case alone controls arbitrary profiles crossing their angular boundaries.

## Regular-zero extension

Let $p(x)=V_{40}(x)$ and suppose $n_0\in\mathbb S^{34}$ satisfies

$$
p(n_0)=0,\qquad \nabla p(n_0)\ne0.
\tag{34}
$$

Euler homogeneity gives $n_0\cdot\nabla p(n_0)=0$, so this is also a regular zero of the sphere restriction. Such a point has a full-operator cone estimate even though no fixed sign condition can hold throughout its neighborhood.

Choose constants $M>0$ and $k=M+1$, and put

$$
v_x^0=-\frac{\nabla p(x)}{r^4},\qquad
v_z^0=-\frac{kz}{r^2},\qquad m^0=\frac M{r^2}.
\tag{35}
$$

The matrix $r^2S_{v_x^0}$ is bounded on the unit sphere, since $p$ is a fixed quartic polynomial. Thus $M$ can be chosen so that the positive kinetic block $S_{v_x^0}+MG_+/r^2$ is bounded below by $r^{-2}I_{35}$. The negative block is $(k-M)|G_-|/r^2=|G_-|/r^2$. The mixed block is $kz\otimes(G_+x)/r^4$, and is absorbed for $|z|\le\delta r$ with sufficiently small $\delta$. Consequently the full kinetic tensor again controls $r^{-2}|Du|^2$.

At $z=0$, the exact scalar term is

$$
-v_x^0\cdot\nabla p+2m^0p
=r^2\left[|\nabla p(n)|^2+2Mp(n)\right],\qquad n=x/r.
\tag{36}
$$

For the already fixed $M$, there is an angular neighborhood $U$ of the compact symmetry orbit of $n_0$ and a constant $a>0$ such that

$$
|\nabla p(n)|^2+2Mp(n)\ge a\qquad(n\in U).
\tag{37}
$$

All symmetries used in the physical covariance are orthogonal and preserve $p$, so $U$ can be chosen invariant under them. The mixed quartic terms cost at most $C(\delta^2+\delta^4)r^2$, by (8) and its differentiated bounds. The complete Clifford term is $O(r^{-1})$. The vector field in (35) is homogeneous of degree minus one, so its ordering correction is $O(r^{-4})$. After shrinking $\delta$ and increasing $R(L)$, the same argument as (20)–(21) therefore proves

$$
\|r^{-1}Du\|+\|ru\|
\le C_U\|(\mathcal K_4-\lambda)u\|
\tag{38}
$$

for arbitrary compact full-fiber vectors supported where $r\ge R$, $n\in U$, and $|z|\le\delta r$. This is a configuration-cone statement with arbitrary momentum. It applies across the two signs of $p$ near its regular zero.

The all-radius supported gap follows as well. With $h=1+r^2$, regularize (35) to

$$
v_x^0=-\frac{\nabla p(x)}{h^2},\qquad
v_z^0=-\frac{kz}{h},\qquad m^0=\frac M h.
\tag{39}
$$

The first positive-block derivative is $O(h^{-1})$, so increasing $M$ if necessary preserves a lower kinetic bound $c h^{-1}I$. Choose the neighborhood $U$ in (37) after this final choice of $M$. The principal scalar expression at $z=0$ is

$$
\frac{|\nabla p(x)|^2}{h^2}+\frac{2Mp(x)}h
=r^2\left[\theta^2|\nabla p(n)|^2+2M\theta p(n)\right],
\qquad\theta=\frac{r^2}h.
$$

Its difference from (36) is bounded uniformly, because $r^2(1-\theta)\le1$ and the angular coefficients are bounded. Thus it is bounded below by $ar^2-C$ on the chosen cone. The remaining estimates give

$$
\|h^{-1/2}Du\|+\|ru\|
\le C_L\bigl(\|(\mathcal K_4-\lambda)u\|+\|u\|\bigr).
\tag{40}
$$

The compactness and exterior-ball Holmgren proof in the [localization note](quartic-channel-localization.md#compactness-and-support-geometry) uses only this graph estimate and support in $|z|\le\delta|x|$. It therefore gives a positive residual gap, uniform for bounded real $\lambda$, on the graph closure of test vectors supported in this regular-zero angular cone, including its vertex. The exact cutoff and complementary-tail estimates also follow unchanged from (23). No control of a general tail is silently added.

The remaining critical zero set has a simpler exact description. Write $A_S=\operatorname{Tr}S^2$, so that $\|s\|^2=2A_S$. The [new mixed tensor](perpendicular-positive-channel.md#uniform-positive-family) satisfies

$$
V_+(s,b)=\kappa A_S^2+V_{s^2b^2}(s,b)+V_{4,\perp}(b),
\qquad V_{s^2b^2}\ge\kappa A_S\|b\|^2.
$$

Hence, at every $s\ne0$,

$$
s\cdot\nabla_sV_+
=4\kappa A_S^2+2V_{s^2b^2}>0.
\tag{41}
$$

Any nonzero critical zero of $V_+$ therefore has $s=0$. Conversely the shear derivative vanishes at $s=0$, and the remaining derivative is that of the actual pure-perpendicular quartic. The unresolved critical-zero set in this plane is precisely

$$
\{(s,b):s=0,\ b\ne0,\ \nabla_bV_{4,\perp}(b)=0\}.
\tag{42}
$$

Euler homogeneity makes $V_{4,\perp}(b)=0$ automatic in (42). Existence or emptiness of this set has not been determined here. Equation (42) reduces that remaining coefficient question to the explicit thirty-coordinate perpendicular polynomial; it does not remove the separate localization or large-$z$ issues.

## Boundary

This gives actual full-operator obstructions on open positive- and negative-potential cones and around each regular zero between them, with a quantitative cost for entering or leaving these regions. They are independent of the earlier tetrahedral tube mechanism and cover transverse coordinates of size proportional to the large perpendicular scale.

The pure-perpendicular critical zero set (42), configurations with comparable negative-kinetic coordinates, and unrestricted collar momentum remain outside this theorem. The constants can deteriorate when an angular neighborhood approaches the critical zero set. No global real approximate-spectrum conclusion follows by simply partitioning unity: (24) exhibits the derivative term that such an argument must still control. The exact BFSS point-spectrum question remains unresolved.
