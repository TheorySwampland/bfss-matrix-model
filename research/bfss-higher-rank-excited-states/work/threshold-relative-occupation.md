# Threshold-relative fast occupation

Date: 2026-10-12. Status: new internal spectral inequality and principal occupied-channel gap, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note resolves the occupied internal estimate sought in [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md), with exact scope for the vacuum and superspin action. Restoring the full geometric remainder and its Schur correction remains a separate step.

Subsequent result: the [actual complementary-gap theorem](actual-threshold-complement-gap.md) restores the full geometric terms for the ordinary rectangle. Together with retained cancellation and the exact angular core, it yields the [global ordinary rectangular exclusion](rectangular-global-gluing.md). The principal statements below remain the internal input to that full proof.

## Result

Let

$$
\kappa=(k,k,k,k),\qquad
\tau_{k,\chi}=\tau^W_{\kappa,\chi},\qquad
C_*=9\,2^{-4/3},\qquad k\in\tfrac12\mathbb N,\quad k\ge3,
$$

where $\chi=\pm1$ is either canonical conjugation sign and $\tau_{k,\chi}$ is its actual exact positive-superspin SU(3) essential threshold. Count fast excitation by the **full supersymmetric number**

$$
N=N_b+N_f,
$$

with fermions counted from the scalar fast ground. Residual U(1) neutrality allows only even $N$. On an occupied level, $N\ge2$.

Every internal coefficient of an actual ordinary constituent of the rectangular superspin sector, after covariant projection to the neutral level $N$, has internal angular support

$$
\mu_3\ge(k-N-4)_+.
\tag{1}
$$

It may be color charged. Define the enlarged internal bottom

$$
e_{k,N}^{\rm enl}
=\inf\left\{
\inf\sigma(H_{2,\mu,j}^{\rm ung}):
\mu_3\ge(k-N-4)_+,\quad j\ge0,
\text{the joint sector is nonzero}
\right\}.
$$

The actual occupied fiber has the additional restriction $j\le N/2$, but it need not be imposed in this infimum. Then

$$
\boxed{
e_{k,N}^{\rm enl}
\ge\tau_{k,\chi}-18C_*k^{1/3}N,
\qquad N\in2\mathbb N,\quad k\ge3.
}
\tag{2}
$$

The constant is uniform in the color representation, both signs, all internal first rows, and all occupied levels, including $N$ comparable with or greater than $k$.

Consequently, the principal averaged charge form on the occupied space satisfies

$$
\boxed{
q_0[u]\ge\tau_{k,\chi}\|u\|^2
+\bigl[(1-\epsilon)\omega_0R-18C_*k^{1/3}\bigr]
\langle u,Nu\rangle
-C_{\rm geom}\epsilon^{-1}R^{-2}\|u\|^2.
}
\tag{3}
$$

Here $R$ is the physical annular scale, $\omega_0>0$ is the minimum normalized scalar fast frequency on the chosen compact center chart, and $0<\epsilon<1$. The notation and domain of $q_0$ are specified below. For sufficiently large fixed $K$ and $R\ge Kk^{1/3}$, this implies

$$
q_0[u]\ge(\tau_{k,\chi}+cR)\|u\|^2
\tag{4}
$$

with $c>0$ independent of $k,R$. Thus the principal occupied complement has a gap of the fast scale above the **exact** threshold throughout the desired separation regime. An absolute gap requiring $R\gtrsim k^{4/3}$ is no longer necessary for this principal comparison.

## Sharp internal input

The new [SU(2) angular remainder bound](su2-angular-remainder.md) applies on the entire ungauged internal Hilbert space, before selecting any color representation. A convenient consequence is

$$
\boxed{
H_2^{\rm ung}\big|_\mu
\ge C_*\left[\mu_3^{4/3}-\frac{40}{3}\mu_3^{1/3}\right].
}
\tag{5}
$$

The right side may be negative; independently $H_2^{\rm ung}\ge0$. No bound on $\mu_1$ or on color is required.

The mechanism behind the precision in (5) is the inverse-Gram angular Hardy inequality. With $G=B^tB$, $m=(\mu_3-6)_+$, and $a=m(m+5)$,

$$
T\ge\frac a2\int\operatorname{tr}(G^{-1})|\psi|^2.
\tag{6}
$$

The [polar proof](su2-angular-remainder.md) and the complementary column-conditioning proof in [internal-color-transfer.md](internal-color-transfer.md) both concern the actual angular kinetic form. Writing the positive eigenvalues of $G$ as $q_i$, the scalar comparisons are

$$
\frac a2\sum_iq_i^{-1}+\sum_{i<j}q_iq_j
\ge C_*a^{2/3},
\qquad
\frac a2\sum_iq_i^{-1}+\sum_{i<j}q_iq_j
\ge\sqrt{6a}\sqrt{\sum_iq_i}.
$$

The sharp Yukawa norm $\|V_F(B)\|\le16\sqrt{2/3}\,|B|$ can therefore be absorbed with a relative coefficient of order $1/m$. This gives the sharper intermediate lower bound

$$
C_*\left[a^{2/3}-\frac{16}{3}a^{1/6}\right]
$$

when $\sqrt a>16/3$, and then (5) by the elementary bounded shift $m=\mu_3-6$ and ungauged positivity at small labels. The loss is of order $\mu_3^{1/3}$ rather than an unspecified $o(\mu_3^{4/3})$.

## Actual occupied angular support

The [fast-fiber calculation](occupied-fast-fiber.md) identifies the one-quantum modules at a scalar center with stabilizer Spin(8). Up to swapping its two half-spin conventions, they are

$$
B_+=(8_v\otimes2)_+,
\qquad B_-=(8_v\otimes2)_-,
\qquad
F_+=(8_c\otimes2)_+,
\qquad F_-=(8_s\otimes2)_-.
\tag{7}
$$

The subscripts are residual U(1) charges. Each creation operator carries charge $+1$ or $-1$ and changes every Spin(8) orthogonal weight coordinate by at most one. Neutrality implies an equal number of positive and negative creators, proving that $N$ is even. Their SU(2) color doublets give color spin $j\le N/2$.

The [occupied-label note](occupied-channel-label.md) proves the tensor-product support statement needed here. Ordinary constituents $\lambda$ of $V_{256}\otimes V_\kappa$ differ coordinatewise from $\kappa$ by at most two. The relative-center fermion module contributes at most another two to an orthogonal coordinate, and the level-$N$ fast module contributes at most $N$. Spin(9) to Spin(8) interlacing therefore gives, for each internal type occurring in that level,

$$
\mu_i\ge k-N-4,
\qquad i=1,2,3.
\tag{8}
$$

This argument uses only the genuine ordinary rotation action. The full occupation projection is ordinary-rotation and gauge covariant, so the statement applies to the projected vector. It does not presume that this projection preserves the exact nonlocal superspin action.

For $N\ge2$, the constant shift can be absorbed into the occupation:

$$
\mu_3\ge k-3N.
\tag{9}
$$

That is the only representation estimate needed in the spectral comparison. The refined fast-reference superspin model gives better constants and row-specific losses, but is not substituted for the actual ordinary action here.

## Comparison with the exact threshold

For integral $k$, the established [determinant-Gaussian bound](rectangular-threshold-remainder.md) gives $\tau_{k,\chi}\le C_*(k+7/2)(k+3)^{1/3}$. The half-integral case has an equally explicit bound: use the constant gauge-singlet seed of weight $(3/2,1/2,1/2,1/2)$ from [superspin-parity-seed.md](superspin-parity-seed.md), multiplied by $D^{k-1/2}$. Its physical internal type is $(k+1,k,k,1/2)$, and the exact harmonic multiplicity polynomial is $t^{k+1/2}(1+t)$, so both signs occur. The same Gaussian expectation gives

$$
\tau_{k,\chi}\le C_*(k+4)(k+\tfrac72)^{1/3}
\quad(k\text{ half-integral}).
$$

Concavity of the cube root bounds the latter by $C_*k^{4/3}+\frac{31}{6}C_*k^{1/3}+\frac{14}{3}C_*k^{-2/3}$. Since half-integral $k\ge3$ means $k\ge7/2$, both lattices therefore obey the common inequalities

$$
\tau_{k,\chi}
\le C_*k^{4/3}+\frac{13}{2}C_*k^{1/3},
\qquad
\tau_{k,\chi}\le3C_*k^{4/3}.
\tag{10}
$$

The second bound follows by dividing the respective explicit formulas by $k^{4/3}$: the integral ratio is at most $1+\frac{9}{2k}+\frac{7}{2k^2}<3$, and the half-integral ratio is at most $1+\frac{31}{6k}+\frac{14}{3k^2}<3$ in the displayed ranges. These are inequalities for the exact channel threshold, not replacements of it by the leading coefficient.

First suppose $2\le N\le k/6$ and put $b=k-3N\ge k/2\ge6$. The function

$$
x^{4/3}-\frac{40}{3}x^{1/3}
$$

is increasing for $x\ge6$. Equations (5) and (9) therefore give

$$
e_{k,N}^{\rm enl}
\ge C_*b^{4/3}-\frac{40}{3}C_*b^{1/3}.
$$

The mean-value inequality $k^{4/3}-(k-3N)^{4/3}\le4Nk^{1/3}$ and (10) imply

$$
\begin{aligned}
\tau_{k,\chi}-e_{k,N}^{\rm enl}
&\le C_*k^{1/3}(4N+\tfrac{119}{6})\\
&\le\frac{167}{12}C_*k^{1/3}N
\le18C_*k^{1/3}N.
\end{aligned}
\tag{11}
$$

If $N>k/6$, use the exact ungauged positivity and the second bound in (10):

$$
\tau_{k,\chi}-e_{k,N}^{\rm enl}
\le\tau_{k,\chi}
\le3C_*k^{4/3}
<18C_*k^{1/3}N.
$$

This covers all remaining levels and proves (2). No unknown scale-dependent constant is used; $18C_*$ is a valid nonoptimal coefficient.

## Principal occupied gap

Use the scalar-center principal operator from [principal-slow-fast-square.md](principal-slow-fast-square.md), on a compact normalized annular chart:

$$
Q_\alpha^0=\sqrt R\,E_\alpha(c)+S_\alpha,
\qquad
q_0[u]=\frac1{16}\sum_\alpha\|Q_\alpha^0u\|^2,
\qquad
H_f(c)=\omega(c)N,\quad\omega(c)\ge\omega_0>0.
$$

Here $S_\alpha$ is the physical bare slow charge, including the internal and center derivative, and the internal form is the physical coupling-one $H_2^{\rm ung}$. Keep the entire residual-U(1)-neutral fiber and require the ordinary representation support to lie among the constituents of the rectangular superspin sector. Let $u$ be in the principal form domain and supported in $N\ge2$.

The number operator and its spectral projections depend on the center and fast variables but not on the internal matrices or internal fermions. They commute with the internal form. Applying (2) level by level and summing gives

$$
q_2^{\rm ung}[u]
\ge\tau_{k,\chi}\|u\|^2
-18C_*k^{1/3}\langle u,Nu\rangle.
\tag{12}
$$

The exact principal averaged-square estimate is

$$
q_0[u]\ge q_2^{\rm ung}[u]+q_{\rm center}[u]
+(1-\epsilon)R\langle H_f u,u\rangle
-C_{\rm geom}\epsilon^{-1}R^{-2}\|u\|^2.
$$

Insert (12), use the nonnegative center kinetic form, and obtain (3). This step never differentiates a number projection. It is an inequality on vectors already in the occupied principal form domain; it does not claim that an arbitrary spectral occupation projection preserves the full physical charge domain.

For example, take $\epsilon=1/2$ and $R\ge(72C_*/\omega_0)k^{1/3}$. The square bracket in (3) is at least $\omega_0R/4$. Since $N\ge2$, this gives

$$
q_0[u]\ge
\left[\tau_{k,\chi}+\frac{\omega_0R}{2}
-2C_{\rm geom}R^{-2}\right]\|u\|^2.
$$

Increasing the fixed lower separation constant if needed proves (4). This retains the exact threshold on the discarded occupied mass and addresses the specific spectral deficit responsible for the earlier $\tau E/R$ loss.

## Vacuum and superspin distinction

At $N=0$ the neutral fast fiber is a single Spin(8) and color scalar. In the exact slow superspin channel model, the remaining coefficient is a physical internal SU(2) singlet, with the established relative Clifford recoupling and conjugation action. Its exact admitted bottom is

$$
e_{k,0}^{\rm slow}=\tau_{k,\chi}.
\tag{13}
$$

Thus the correctly identified channel model has a lossless vacuum level and the occupied estimate (2). A cutoff in bosonic number alone would not give (13): its zero-boson fiber still contains occupied fermions and can be color charged.

Equation (13) must not be imposed directly on the raw occupation-zero projection of an arbitrary full exact-superspin vector. The occupation projector need not commute with normalized full charges, and the charged bare internal charges do not satisfy the physical Clifford relation individually. The previously established vacuum normalized-charge transfer controls how an extracted coefficient is placed in the exact slow sector; a sharper version may still be needed in a full Schur argument. In contrast, the occupied inequality (2) is valid before that transfer because it uses only ordinary angular support and compares with the same numerical upper bound for both exact thresholds.

## Ordinary rectangle and full principal form

For the ordinary rotation type

$$
\lambda=(k,k,k,k),\qquad k\in\mathbb N,\quad k\ge5,
\qquad
\tau_k^J=\inf\sigma_{\rm ess}(H_{3,\lambda}),
$$

no conjugation sign is prescribed. The restriction $k\ge5$ places the statement in the established [ordinary exterior-threshold theorem](su3-exterior-threshold.md), which identifies $\tau_k^J$ with the exact physical $2+1$ channel bottom. The numerical estimate below already holds for $k\ge3$ if $\tau_k^J$ is read as that channel bottom.

There is no bounded superspin-to-ordinary shift in this case. The same stabilizer branching argument gives

$$
\mu_3\ge(k-N-2)_+\ge(k-2N)_+\qquad(N\ge2).
\tag{14}
$$

The scalar determinant trial and its [Gaussian expectation](rectangular-threshold-remainder.md) give the ordinary upper bound recorded in [growing-radius-eigenstate-escape.md](growing-radius-eigenstate-escape.md):

$$
\begin{aligned}
\tau_k^J
&\le C_*(k+\tfrac92)(k+4)^{1/3}\\
&\le C_*k^{4/3}
+C_*k^{1/3}\left(\frac{35}{6}+\frac6k\right)\\
&\le C_*k^{4/3}+\frac{47}{6}C_*k^{1/3},
\qquad \tau_k^J\le4C_*k^{4/3}\quad(k\ge3).
\end{aligned}
\tag{15}
$$

Let $e_{k,N}^{J,\rm enl}$ be the bottom of the ungauged internal operator over all colors and all internal types satisfying $\mu_3\ge(k-N-2)_+$. For $2\le N\le k/4$, put $b=k-2N\ge k/2\ge4$. The lower function in (5) is increasing for $b\ge4$. Hence

$$
\begin{aligned}
\tau_k^J-e_{k,N}^{J,\rm enl}
&\le C_*k^{1/3}
\left(\frac83N+\frac{127}{6}\right)\\
&\le\frac{53}{4}C_*k^{1/3}N
<18C_*k^{1/3}N.
\end{aligned}
$$

For $N>k/4$, positivity gives $\tau_k^J-e_{k,N}^{J,\rm enl}\le4C_*k^{4/3}<16C_*k^{1/3}N$. Thus the same uniform coefficient works:

$$
e_{k,N}^{J,\rm enl}\ge\tau_k^J-18C_*k^{1/3}N
\qquad(N\ge2).
\tag{16}
$$

At $N=0$, the fast fiber is a single color and Spin(8) scalar. Residual gauge invariance therefore makes the internal coefficient a physical SU(2) singlet. Covariance of the vacuum projection preserves the exact ordinary type. Its internal types are consequently among those defining the physical ordinary $2+1$ channel threshold, and

$$
q_2^{\rm ung}[P_0u]\ge\tau_k^J\|P_0u\|^2.
\tag{17}
$$

This is a lossless vacuum inequality. It uses no intertwining of nonlocal superspin generators. Ordinary covariance of the occupation projections suffices, and the center Clifford module is retained in the ordinary channel selection.

Equations (16) and (17), orthogonal decomposition in $N$, and commutation with the internal form give, for every ordinary-type vector in the principal form domain,

$$
q_2^{\rm ung}[u]
\ge\tau_k^J\|u\|^2
-18C_*k^{1/3}\langle u,Nu\rangle.
$$

The principal square estimate therefore yields the full decomposition bound

$$
\boxed{
q_0[u]\ge\tau_k^J\|u\|^2+q_{\rm center}[u]
+\bigl[(1-\epsilon)\omega_0R-18C_*k^{1/3}\bigr]
\langle u,Nu\rangle
-C_{\rm geom}\epsilon^{-1}R^{-2}\|u\|^2.
}
\tag{18}
$$

It holds simultaneously on the vacuum and occupied components, with the exact same threshold. In particular, the principal occupied restriction has the gap $\tau_k^J+cR$ for $R\ge Kk^{1/3}$ as in (4), whereas the vacuum incurs only the displayed geometric square-completion error. The internal projections used to prove (18) are direct-integral form projections; the proof does not require their boundedness on the full physical charge domain.

## Remaining full-operator step

The sought internal estimate holds with an explicit coefficient, and the principal occupied complement has a threshold-relative gap at $R\gg k^{1/3}$. The subsequent [actual complementary-gap proof](actual-threshold-complement-gap.md) establishes the full physical ordinary-sector gap in a sufficient overlapping regime, with the moving-slice metric, physical potential, cutoffs, and projection domain included.

The [global comparison](rectangular-global-gluing.md) combines that gap with retained-channel and Schur estimates, retaining the exact ordinary threshold and the scalar angular barrier. It excludes ordinary rectangular subthreshold spectrum for sufficiently large $k$. The exact superspin vacuum transfer distinction above remains relevant; no new point eigenvalue or exclusion of arbitrary embedded energies is claimed.
