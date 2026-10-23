# Full inertia coercivity for the actual vacuum source

Batch 85 continuation: the [gauge-density Fisher calculation](core-gauge-orbit-fisher.md) uses the color-column and radial-removal algebra below in a conditional Bures inequality with the actual centered fourth-force denominator. It applies to covariant mixed densities, including the exact heat diagonal. Gauge averaging then gives an ambient matrix form comparison without imposing the Gauss condition on each input vector. The present physical-vector estimates remain unchanged; no sufficient well exclusion or heat exponent is inferred from the extension.

## Result

Retaining the complete color inertia strengthens the actual forbidden region of the preceding batch. Use

$$
\tau=\frac{81}{4},\quad t=2Ux^2,\quad
a=s^2\|\Lambda_\omega\|,\quad \omega=y/x,
\qquad
\mathfrak d_{68}=t-\tau-\frac{t^2}{240x^6a^2}.
$$

The new explicit defect is

$$
\boxed{\quad
\mathfrak d_{69}=\mathfrak d_{68}
-\frac{t^4}{1536000x^{12}a^3}
-\frac{t^4}{57600x^{12}a^2}.
\quad}
\tag{1}
$$

For every fixed $\epsilon>0$, the actual physical vacuum representative satisfies

$$
\boxed{\quad
\|\mathbf1_{\{\mathfrak d_{69}\le-\epsilon\}}\psi\|=o(1).
\quad}
\tag{2}
$$

Both new terms have a fixed positive lower bound on the existing positive-potential compact patch. Thus (2) excludes a fixed strip inside the previously surviving region $\mathfrak d_{68}\ge0$. There is also the independent necessary scalar constraint

$$
\boxed{\quad
\left\|\left(\frac{t^2}{x^6}
+\frac{6t}{x^3\sqrt a}-240\right)_+\psi\right\|=o(1).
\quad}
\tag{3}
$$

The proof retains two positive quantities beyond (1): ordinary angular kinetic energy transverse to the gauge orbit, and a full inertia remainder in the Yukawa coefficient column. An exact scalar envelope, stronger than the polynomial (1), is given below. The actual raw/Jacobian response and the complete zero-occupation source vanish after legal localization in the newly excluded region, in precisely the native norms stated below.

These are actual-sequence constraints. They do not prove global fixed-$\mathsf A$ tightness of the raw response in the remaining region. This sixty-ninth-batch derivation is pending independent review.

## Actual interface

Retain the original global or native full Dirichlet Hamiltonian and the full fermion space. Write

$$
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs,\quad \delta^2=(Nd)^{-1},\quad hNs^2=1,
\qquad L=-h^2\Delta+2\Phi+2U,\quad \mathsf A=L/h.
\tag{4}
$$

The actual vacuum $\psi=P_0\psi$ is physical and has the accepted properties

$$
\|\psi-w\|_{\mathcal H_{\mathsf A}}=o(1),\quad
q_L[\psi]=o(h),\quad \|B\psi\|=o(1),\quad B=\Phi+2U,
\qquad \|\psi\|\le C.
\tag{5}
$$

Its existing support obeys $x_-\le x\le\rho$, $U\ge u_->0$ and $s\|\mathcal A(\omega)\|\le M$. Consequently

$$
0<a_-\le a\le M^2,\qquad
|\nabla a|\le Cs,\qquad |\nabla t|\le C.
\tag{6}
$$

These are the same cap and positive-potential buffer as before, not new observations. Only first weak derivatives of scalar cutoffs are used.

For every gauge-invariant bounded scalar $f$ with $|\nabla f|\le C_fs$, put $z=f\psi$ and $\widehat z=x^{9d/2}z$. The accepted native product rule and positive angular identity give

$$
q_L[z]=o(h),\qquad \|Bz\|=o(1),\qquad
K_S[z]^2:=\|h\nabla_S\widehat z\|^2
=\int(t-\tau)|\widehat z|^2\,dr\,d\omega+o(1).
\tag{7}
$$

The localization cost is $O_f(h^2s^2)=o(h)$ in $q_L$ and $O_f(hs^2)=o(1)$ in $q_{\mathsf A}$. The angular derivative in (7) acts on the complete moving vacuum section. Its connection and all remaining fermion modes are included.

## The complete Yukawa coefficient column

Let $G_a$ be the full fermion color generators and

$$
F_{ia}=\mathcal J(\operatorname{ad}_{T_a}\otimes\gamma_i),
\qquad \mathcal Fv=(F_{ia}v)_{ia},\qquad
C_G=\sum_aG_a^2,\qquad \Phi=\delta x\mathcal F_\omega,
\quad \mathcal F_\omega=\sum_{ia}\omega_i^aF_{ia}.
\tag{8}
$$

The positive Casimir term in the complete column estimate can be retained:

$$
\boxed{\quad
D_{\rm col}:=240NdI-\mathcal F^*\mathcal F-9C_G\ge0,
\qquad 0\le C_G\le24NdI.
\quad}
\tag{9}
$$

Here is the finite representation calculation. For each spatial index $i$, the two eigenspaces of $\gamma_i$ have dimension eight. Define their color generators $G_{i,+,a}$ and $G_{i,-,a}$. Then $F_{ia}=G_{i,+,a}-G_{i,-,a}$ and $G_a=G_{i,+,a}+G_{i,-,a}$, so
$\sum_aF_{ia}^2+C_G=2C_{i,+}+2C_{i,-}$. Each eight-copy spin representation has highest weight bounded by $8\varrho$; with $\|\varrho\|^2=Nd/12$, its Casimir is at most $80\|\varrho\|^2=(20/3)Nd$. Summing over nine spatial indices proves (9). The splits for different $i$ need not commute. This uses the same full representation and normalization as the accepted coefficient bound; no selected fermion factor is substituted.

## Full inertia and radial removal

Let the real gauge-orbit coefficient map be

$$
R_\omega X=([\omega_i,X])_i,\qquad
\Lambda_\omega=R_\omega^*R_\omega,\qquad
M_\omega=R_\omega R_\omega^*,\qquad
\lambda=\|\Lambda_\omega\|=a/s^2.
\tag{10}
$$

At a regular configuration define $T_a=[G_a,\Phi]$. The exact color double commutator and its coefficient column are

$$
\sum_a[G_a,[G_a,\Phi]]=2N\Phi,\qquad
T=-i\delta xR_\omega^*\mathcal F
\tag{11}
$$

up to the common harmless convention for the factor of modulus one in the second equation. For a physical fiber vector $v$, both $Gv$ and $Tv$ vanish in stabilizer directions. Weighted Cauchy--Schwarz therefore gives

$$
|\langle v,\Phi v\rangle|^2
\le q_{\rm orb}(v)\,\langle v,Zv\rangle,
\quad
q_{\rm orb}(v)=h^2\langle Gv,\Lambda_\omega^\dagger Gv\rangle,
\quad
Z=s^4T^*\Lambda_\omega T
=s^4\delta^2x^2\mathcal F^*M_\omega^2\mathcal F.
\tag{12}
$$

Physical Gauss identifies $q_{\rm orb}$ with the squared projection of $h\nabla_Sv$ onto the gauge-orbit tangent space. Thus

$$
q_{\rm orb}(v)\le |h\nabla_Sv|^2,
\qquad
\mathcal H_\perp[z]:=\int
\bigl(|h\nabla_S\widehat z|^2-q_{\rm orb}(\widehat z)\bigr)\,dr\,d\omega\ge0.
\tag{13}
$$

The pseudoinverse in (12) only occurs through the norm-one partial isometry $\Lambda_\omega^{\dagger1/2}R_\omega^*$. No lower bound on the nonzero inertia spectrum is imposed. The measurable orbit projection is never differentiated.

Put $P_\omega=|\omega\rangle\langle\omega|$. Since $R_\omega^*\omega=0$ and $\|\omega\|=1$,
$M_\omega^2\le\lambda^2(I-P_\omega)$. Hence the exact operator remainder

$$
\begin{aligned}
I_{\rm rem}
&:=x^2a^2\left(240I-\frac{9C_G}{Nd}\right)-Z-a^2\Phi^2\\
&=s^4\delta^2x^2\left[
\lambda^2D_{\rm col}
+\mathcal F^*\bigl(\lambda^2(I-P_\omega)-M_\omega^2\bigr)\mathcal F
\right]\ge0
\end{aligned}
\tag{14}
$$

retains both the full column deficit and the inertia anisotropy. All its operator norms are uniformly bounded on (6). Define also
$I_{\rm def}=I_{\rm rem}+a^2\Phi^2$. These are positive operators; no commutation with $C_G$ or with the vacuum projection is assumed.

## The strengthened actual inequality

At a point where $m=|z|>0$, use the nonnegative numbers

$$
b=\frac{|\langle z,\Phi z\rangle|}{m^2},\quad
c=\frac{\langle z,C_Gz\rangle}{Nd\,m^2},\quad
q=\frac{q_{\rm orb}(z)}{m^2},\quad
\iota=\frac{\langle z,I_{\rm def}z\rangle}{x^2a^2m^2}.
\tag{15}
$$

Set all products with $m^2$ to zero when $m=0$. Equations (9), (11)--(12) imply

$$
0\le c\le24,\qquad
b^2\le qx^2a^2(240-9c-\iota),\qquad
c\ge\frac{b^2}{240x^2a}.
\tag{16}
$$

For the last inequality, ordinary Cauchy--Schwarz in (11) and $\sum_aT_a^*T_a\le240x^2\lambda I$ suffice. In particular $9c+\iota\le240$. Rearranging the middle inequality, then using its weaker lower bound $q\ge b^2/(240x^2a^2)$ in the remaining nonnegative term, yields

$$
q\ge
\frac{b^2}{240x^2a^2}
+\frac{9b^4}{240^3x^4a^3}
+\frac{b^2\iota}{240^2x^2a^2}.
\tag{17}
$$

There is no division by $240-9c-\iota$ in this step, so its zero endpoint is retained. By $Bz=o(1)$,

$$
|b-2U|\,|z|\le|Bz|,
\qquad
\int\bigl|\,|\Phi z|^2-4U^2|z|^2\,\bigr|=o(1).
\tag{18}
$$

These replacements are only made in bounded weighted integrals. They are not operator identities. Integrate (17), separate $I_{\rm def}=I_{\rm rem}+a^2\Phi^2$, and use (7), (13) and (18). The result is the finite positive constraint

$$
\boxed{\quad
\int\mathfrak d_{69}|\widehat z|^2\,dr\,d\omega
\ge\mathcal H_\perp[z]
+\int\frac{4U^2}{240^2x^4a^4}
\langle\widehat z,I_{\rm rem}\widehat z\rangle\,dr\,d\omega-o(1).
\quad}
\tag{19}
$$

The second quartic coefficient in (1) comes precisely from the removed radial direction in (14). The first comes from retaining the Casimir term in (9). Both refer to the same angular energy in (7); no independent kinetic inequalities are added.

For a concrete interpretation of the positive remainder, let
$P_{\rm orb}=R_\omega\Lambda_\omega^\dagger R_\omega^*$ and
$P_{\rm tr}=I-P_\omega-P_{\rm orb}$. Then

$$
I_{\rm rem}\ge x^2a^2\delta^2\mathcal F^*P_{\rm tr}\mathcal F.
\tag{20}
$$

Thus (19) also controls the transverse Yukawa derivative column $\delta P_{\rm tr}\mathcal F\widehat z$, with a positive bounded weight. Together with (13), it controls ordinary angular differentiation and the Yukawa column in directions transverse to the gauge orbit. It does not turn that projection into a differentiable multiplier or identify the full compressed raw operator with either column.

## Scalar exclusion and exact envelope

All scalar coefficients in (1) are Lipschitz, with $|\nabla\mathfrak d_{69}|\le Cs$ on (6). Choose a fixed smooth scalar profile equal to one on $\mathfrak d_{69}\le-\epsilon$ and zero on $\mathfrak d_{69}\ge-\epsilon/2$, and use the existing positive-potential buffer. Equations (7) and (19) prove (2). There is no continuation of $a^{-1}$ across a zero-inertia configuration.

This enlargement has a fixed size. With $t_-=2u_-x_-^2>0$, set

$$
\gamma_*=
\frac{t_-^4}{1536000\rho^{12}M^6}
+\frac{t_-^4}{57600\rho^{12}M^4}>0.
\tag{21}
$$

Then $\mathfrak d_{69}\le\mathfrak d_{68}-\gamma_*$. In particular every actual region $\mathfrak d_{68}\le\gamma_*/2$ has vanishing mass. No assumption that the original packet concentrates near that boundary is made.

The scalar cap (3) follows from an exact additional use of radial removal. Since $M_\omega\le\lambda(I-P_\omega)$,

$$
\sum_aT_a^*T_a\le
\delta^2x^2\lambda\bigl(\mathcal F^*\mathcal F-\mathcal F_\omega^2\bigr).
\tag{22}
$$

Ordinary Cauchy--Schwarz in (11), (9), and
$\|\Phi z\|^2/m^2\ge b^2$ give

$$
v_b:=\frac{b^2}{x^2a}
\le c\left(240-\frac{b^2}{x^2}-9c\right).
\tag{23}
$$

The maximum of the right side over $c\ge0$ is at most
$(240-b^2/x^2)_+^2/36$. For $b>0$ this implies
$b^2/x^2+6b/(x\sqrt a)\le240$, and the same assertion is immediate for $b=0$. Replacing $b$ by $2U$ using (18) proves (3). In particular every fixed violation of this cap is an actual forbidden region.

The exact lower root in (23) gives a further scalar envelope if desired. Put

$$
v=\frac{t^2}{x^6a},\quad w_0=\frac{t^2}{x^6},\quad A_*=240-w_0,
\quad
g_*:=\frac{\bigl(A_*-\sqrt{(A_*^2-36v)_+}\bigr)_+}{18},
\qquad
\mathfrak d_*:=t-\tau-\frac{g_*}{a}.
\tag{24}
$$

On the allowed side of (3), this is the actual smaller root of
$v=c(A_*-9c)$. For every fixed $\epsilon>0$,

$$
\boxed{\quad
\|\mathbf1_{\{\mathfrak d_*\le-\epsilon\}}\psi\|=o(1).
\quad}
\tag{25}
$$

The square-root endpoint requires no extra regularity assumption. Replace $g_*$ by the Lipschitz lower approximation

$$
g_\eta=
\frac{\bigl(A_*-\sqrt{(A_*^2-36v)_++\eta^2}\bigr)_+}{18},
\qquad 0\le g_*-g_\eta\le\eta/18.
\tag{26}
$$

For each fixed $\eta>0$, its spatial gradient is $O_\eta(s)$. Applied to the exact fiber variables $v_b,b^2/x^2$, it is at most $c$ by (23). The weighted replacement (18) then shows
$\int(g_\eta/a)|z|^2\le\int(c/a)|z|^2+o(1)$. Since $q_{\rm orb}(z)\ge c|z|^2/a$, equation (7) yields
$\int(t-\tau-g_\eta/a)|z|^2\ge-o(1)$. Choose $\eta$ small relative to the fixed $\epsilon a_-$ and localize this Lipschitz defect as above; this proves (25), including the discriminant-zero endpoint. No limit in $\eta$ is interchanged with an unbounded energy operator.

## Actual raw and zero-occupation consequence

Let $f$ be any of the legal scalar cutoffs supported a fixed distance inside an excluded region from (2), (3), or (25). The preceding norm conclusion and (7) give

$$
\|f\psi\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
\|fw\|=o(1),\qquad |\nabla f|\le C_fs.
\tag{27}
$$

Retain the accepted full raw operator and source interfaces:

$$
k_\alpha=P_0K_\alpha^\perp\psi+o_{L^2}(1),\quad
K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2\ \hbox{uniformly},
\quad \|[K_\alpha^\perp,f]\|\le C_fhs=o(1),
\tag{28}
$$

and

$$
\mathsf D_h=h^{1/8}\mathsf A,\quad
\mathscr R_h:\mathcal H_{\mathsf D_h}\to\mathcal H_{\mathsf D_h}'
\ \hbox{uniformly},\quad
\rho_h-\mathscr R_h\psi=o_{\mathcal H_{\mathsf D_h}'}(1),\quad
\|[\mathscr R_h,f]\|\le C_fh^{1/2}.
\tag{29}
$$

The commutator in (29) is between these form spaces and uses only the first scalar derivative in its established divergence form. Equations (27)--(29), the bounded force and position multipliers, and the accepted relation between raw and normalized Jacobian response imply

$$
\boxed{\quad
\|fk_\alpha\|+\|fr_\alpha\|=o(1),\qquad
f\rho_h=o_{\mathcal H_{\mathsf D_h}'}(1),\qquad
P_0f\rho_h=o_{\mathcal H_{\mathsf D_h}'}(1).
\quad}
\tag{30}
$$

Both $f\rho_h$ and $P_0f\rho_h$ vanish separately in that dual norm. After any fixed continuous compactly supported filter of either $\mathsf A$ or $\mathsf D_h$, they vanish in $L^2$. Every physical-energy tail of the localized raw and Jacobian vectors also vanishes by their norm convergence. Localization precedes the spectral operation; no commuting of those operations is asserted.

The full skew source in (29)--(30) includes its cubic Gauss term and all previously specified cutoff and form-dual errors. It is never replaced by the isolated derivative part or by a positive compression.

## Angular transport interface

The new transverse estimate has a direct use in the companion actual angular-transport calculation. Once its current is expressed with the full ordinary angular derivative, its coefficient column $V$ is uniformly bounded. The contribution from $P_{\rm tr}\nabla_Sz$ is therefore bounded by $C\|z\|\mathcal H_\perp[z]^{1/2}$, without differentiating $P_{\rm tr}$. This controls that part whenever the scalar budget in (19) tends to zero.

The vertical part has a different exact algebraic description. For a gauge-equivariant Hermitian multiplier $F_v$, let
$\mathcal C_{\rm orb}=\sum_{ab}G_a(\Lambda_\omega^\dagger)_{ab}G_b$.
Using $R_a\nabla_SF_v=i[G_a,F_v]$ and physical Gauss gives the pointwise identity

$$
\begin{aligned}
&\|P_{\rm orb}(\nabla_SF_v)z\|^2
+\operatorname{Re}\langle P_{\rm orb}\nabla_Sz,
P_{\rm orb}[F_v,\nabla_SF_v]z\rangle\\
&\hspace{25mm}=\frac12\langle z,
[F_v,[\mathcal C_{\rm orb},F_v]]z\rangle.
\end{aligned}
\tag{31}
$$

This is the expansion of the two squares and mixed product with the fixed positive color matrix $\Lambda_\omega^\dagger$; it introduces no derivative of that matrix. It applies in particular to the full multiplier used in that transport calculation, whose scalar radial terms commute with $\mathcal C_{\rm orb}$. The right side of (31) has no supplied sign. Our $Z$ controls first commutators with the weight $\Lambda_\omega$, whereas (31) contains a second commutator with the inverse-weighted color Casimir. Neither (14) nor form-smallness of $F_vz$ permits the potentially large separate orbital forms in (31) to be discarded. Thus the horizontal pairing is controlled, and the vertical double commutator is the precise remaining obstacle to paying the complete spin current with the new positive remainder.

## Domain and remaining gap

The pointwise representation identities are finite-dimensional. Their use on physical sections starts on the physical smooth core and extends by the accepted native form approximation. Singular orbit strata have ambient measure zero. The inertia pseudoinverse is used only to express a bounded orbit projection, without differentiating it or imposing an inverse spectral gap. All new scalar cutoffs have the quantified $O(s)$ first derivative; (26) has a constant depending on its fixed regularization parameter. The original boundary condition and the complete vacuum connection remain.

The positive transverse quantities in (19)--(20) are new control on the actual surviving region. A small value of their scalar budget forces both to be small. This does not yet identify them with the full zero-occupation raw source. Its gauge-orbit part still includes the physical fermion color action, and its compressed connection cannot be discarded. The new scalar constraints enlarge the excluded region and remove its localized actual responses, but no positive lower bound for $P_0\mathscr R_hP_0$ or global fixed-$\mathsf A$ raw/Jacobian tail estimate has been established on the remaining region. The original point-spectrum question is unresolved.

## Provenance

The new calculations are the retained Casimir term (9), the full inertia and radial remainder (12)--(14), the actual positive constraint (17)--(20), and the stricter scalar envelope (21)--(26). The existing helper checked their finite constants, operator positivity, and endpoint regularization. The final current interface was coordinated directly with the companion angular-transport calculation; (31) is its pointwise square identity. The previous actual angular and source estimates were used as accepted interfaces without re-auditing unchanged proofs. Only this new note was written. No external source, numerical research calculation, other research unit, excluded partner material, additional helper, old-note edit, index edit, git action or forum action was used.

## Seventieth-batch continuation

The seventieth batch constructs a fixed-small-inertia-cutoff orbit-gradient column with nonzero actual amplitude and a uniform ambient native form bound. Its fixed-A norm spectral tightness is not raw-response energy tightness, and the full vertical correlation remains open. See the [orbit-source derivation](core-vacuum-orbit-source.md).
