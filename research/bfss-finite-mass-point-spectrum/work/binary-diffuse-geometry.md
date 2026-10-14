# Actual capture and bridge reduction in diffuse geometry

## Result

The fifty-fourth batch develops two mechanisms beyond the global relative-commutator filter in [the preceding batch](binary-child-operator-control.md).

The first averages the intrinsic Haar Hessian, the inverse-gap frame term, and the scalar force together. On a specified open neighborhood of diffuse balanced configurations it gives actual fast capture and a full-charge cutoff estimate at the natural radius, even when the smallest ordered gap is only of order $N^{-3/2}$. The estimate does not replace the full derivative by its largest Sylvester slope. Its remaining hypothesis is a thin, but nonzero-width, neighborhood of fast tuples with equal singular values. No actual mass estimate for entering that neighborhood is proved.

The second constructs an actual continuous quadratic partition of a general diffuse sector. Each part has separated good spectral bands and a bridge color space with both small rank and small matrix mass. The weighted charge IMS cost is independent of rank. The bridge and the derivative of the moving hard splitting remain in the full charge; neither is discarded.

All arguments below are new analytic derivations using the accepted canonical charge convention. No external source, numerical computation, or old-proof audit is used.

## Averaged capture theorem

Let $N=2m$, $m\ge2$, and let $A=X_9$ have an ordered upper and lower spectral group of size $m$, with spectral projectors $P,Q$. Write

$$
A_+=PAP,\quad A_-=QAQ,\quad
B_i=PX_iP,\quad D_i=QX_iQ,\quad Z_i=PX_iQ
\quad(1\le i\le8).
\tag{1}
$$

The Sylvester operator and the exact child-slope map are

$$
\mathcal L_A(S)=A_+S-SA_-,
\qquad
\mathcal T_X(H)=
\bigl(B_i\mathcal L_A^{-1}H-\mathcal L_A^{-1}H D_i\bigr)_{i=1}^8.
\tag{2}
$$

All rectangular spaces carry their real Hilbert--Schmidt metric; $\|\cdot\|_1$ for a map between these spaces means its real trace-nuclear norm. The fast norm is

$$
F_{\mathrm f}(Z)=\max\left\{
\left\|\sum_iZ_iZ_i^*\right\|_{\mathrm{op}}^{1/2},
\left\|\sum_iZ_i^*Z_i\right\|_{\mathrm{op}}^{1/2}
\right\}.
\tag{3}
$$

Fix a reference axis scale $d>0$ and a constant $K\ge1$, independent of rank. The following slow-geometry conditions are sufficient:

$$
\begin{gathered}
\|A_+\|_{\mathrm{op}}+\|A_-\|_{\mathrm{op}}\le Kd,
\qquad
\bar d:=\frac{\operatorname{Tr}A_+-\operatorname{Tr}A_-}{m}\ge d/K,\\
\delta:=\min\operatorname{spec}A_+-\max\operatorname{spec}A_-
\ge d/(Km),
\qquad
\|\mathcal L_A^{-1}\|_1\le Km^2/d,\\
\|\mathcal T_X\|_{\mathrm{op}}\le Km,
\qquad
\|\mathcal T_X\|_1\le Km^2,\\
\sup_{U\in U(m),\ |w|=1}
\left|\mathcal T_X^*((w_iU)_{i=1}^8)\right|_{\mathrm{HS}}
\le Km.
\end{gathered}
\tag{4}
$$

The last line tests the slope map on the directions of a flat Haar gradient. It is weaker than applying the largest slope separately to every direction. The conditions are invariant under changes of basis in the two blocks. Strict versions define open sets, and the polygon example below shows that their constants can be independent of rank while the largest slope is of order $m$.

For a fixed $\lambda>0$, require in addition that at every point in the support there exist $z\in\mathbb C^8$ and $U\in U(m)$ such that

$$
Z_i^0=z_iU,
\qquad
\lambda F_{\mathrm f}(Z-Z^0)\le\kappa.
\tag{5}
$$

Here $\kappa>0$ is sufficiently small, depending only on $K$. The witnesses $z,U$ are not differentiated and need not have a smooth choice. A strict inequality in (5) is an open condition with positive thickness.

Let

$$
q_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{\alpha,\tau}\psi\|^2.
\tag{6}
$$

There are constants $C_K,c_K>0$ such that, if $0<\theta\le1$ and

$$
\boxed{
\frac{C_Km}{\theta d}\le\lambda\le c_K\tau\theta d^2,
}
\tag{7}
$$

every actual physical graph vector supported in (4)--(5) satisfies

$$
\boxed{
\|1_{\{F_{\mathrm f}\ge\theta d\}}\psi\|^2
\le C_K e^{-c_K\lambda\theta d}\|\psi\|^2
+\frac{C_K}{m\tau^2\theta^2d^4}\,q_\tau[\psi].
}
\tag{8}
$$

There is also a gauge-invariant angle partition whose retained component is supported in $F_{\mathrm f}<\theta d$ and whose full ambient IMS error obeys

$$
\boxed{
\mathcal D_\Phi[\psi]
\le\frac{C_K}{\theta^2d^2}e^{-c_K\lambda\theta d}\|\psi\|^2
+\frac{C_K}{m\tau^2\theta^4d^6}\,q_\tau[\psi].
}
\tag{9}
$$

No independent child Gauss constraint, normal-vacuum assumption, or fermion-parity restriction occurs. The support conditions themselves are premises; (9) does not pay for selecting (4) or (5).

## Natural-scale improvement

Take

$$
d=N^{-1/2},
\qquad
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad
\tau=(A\mathfrak s_N)^3.
\tag{10}
$$

The interval (7) is nonempty when $A^3\theta^2\ge C_K$. With $\lambda=c_K\tau\theta d^2$ and the constant decreased if necessary,

$$
\begin{aligned}
\|1_{\{F_{\mathrm f}\ge\theta d\}}\psi\|^2
&\le C_K e^{-c_KA^3\theta^2N}\|\psi\|^2
+\frac{C_K}{A^6\theta^2N^4}q_\tau[\psi],\\
\mathcal D_\Phi[\psi]
&\le\frac{C_KN}{\theta^2}e^{-c_KA^3\theta^2N}\|\psi\|^2
+\frac{C_K}{A^6\theta^4N^3}q_\tau[\psi].
\end{aligned}
\tag{11}
$$

Thus the minimum gap of order $d/m$ in (4) does not impose the earlier condition $\tau\delta^3\gtrsim N$. The mean force and the averaged inverse-gap frame term are used instead. The additional factor $m^{-1}$ in (8)--(9) comes from the norm of the actual Haar-gradient source.

On a fixed annulus $a_0\le r\le b_0$, multiplying the IMS density by $r^2$ and using $q_\tau\le a_0^{-2}\mathcal E_\tau$ gives the same rank powers for the weighted form, with constants depending on $a_0,b_0$. Such annular support is an additional assumption for this weighted conclusion; it is not implied by (4).

## Intrinsic Haar covariance

The Haar spheres here are intrinsic to the two actual blocks. For the horizontal concatenation $Z_{\mathrm h}=[Z_1\ \cdots\ Z_8]$, use independent unit vectors

$$
u\in\mathbb C^m,\qquad v\in\mathbb C^{8m},\qquad
\ell_{u,v}(Z)=\operatorname{Re}(u^*Z_{\mathrm h}v).
\tag{12}
$$

Use the analogous vertical integral and take the arithmetic mean of their two partition functions before taking the logarithm:

$$
\Phi_\lambda(Z)
=\lambda^{-1}\log\left(\frac{I_{\mathrm h}(Z)+I_{\mathrm v}(Z)}2\right).
\tag{13}
$$

Symmetry and fixed-size spherical caps give

$$
0\le\Phi_\lambda\le F_{\mathrm f},
\qquad
\Phi_\lambda\ge F_{\mathrm f}/2-Cm/\lambda.
\tag{14}
$$

Let $L=D_Z\Phi_\lambda$, using the real Hermitian off-diagonal tuple metric. Its Hessian is $\lambda$ times the covariance of the constant rank-one label gradients. The new estimate is

$$
\boxed{
\|\operatorname{Cov}_{\rho_Z}(L_{\mathrm{label}})\|_{\mathrm{op}}
\le C/m^2
\quad\text{under (5), uniformly in }\lambda|z|.
}
\tag{15}
$$

To prove it first at $Z^0$, rotate the horizontal row to $[\zeta I_m\ 0\ \cdots\ 0]$, where $\zeta=|z|$. Under the tilted measure, $u$ remains exactly Haar, and

$$
v=t(u,0,\ldots,0)+\sqrt{1-|t|^2}\,w.
\tag{16}
$$

Here $w$ is Haar in the orthogonal complement of $(u,0,\ldots,0)$, and $t$ is independent of $u$, with density on the complex unit disk

$$
d\nu_\beta(t)
\propto e^{\beta\operatorname{Re}t}(1-|t|^2)^{8m-2}\,d^2t,
\qquad \beta=\lambda\zeta.
\tag{17}
$$

The negative logarithm of this density has real Hessian at least $2(8m-2)I$. The convex-density Poincare inequality therefore gives $\operatorname{Cov}_{\nu_\beta}(t)\le C/m$, uniformly in $\beta$. One way to obtain the inequality used here is to solve the centered weighted Poisson equation, integrate its differentiated equation, and use the lower Hessian bound: Cauchy--Schwarz then gives $\operatorname{Var}(f)\le[2(8m-2)]^{-1}\int|Df|^2$. Approximation by smaller disks justifies the boundary limit.

For any test tuple $H$, the conditional orthogonal noise in $\ell_H$ has variance at most $C|H|_{\mathrm{HS}}^2/m^2$. The remaining term is the real part of $t\,u^*H_1u$. Split

$$
H_1=\frac{\operatorname{Tr}H_1}{m}I+H_1^0.
\tag{18}
$$

The Haar identity

$$
\mathbb E|u^*H_1^0u|^2
=\frac{|H_1^0|_{\mathrm{HS}}^2}{m(m+1)}
\tag{19}
$$

controls the traceless term. The scalar term is bounded by the covariance in (17) and $|\operatorname{Tr}H_1|^2\le m|H_1|_{\mathrm{HS}}^2$. This proves (15) for the horizontal branch. The vertical branch is identical, and the two branch means agree at the flat tuple, so their mixture has the same bound.

Under (5), every label exponent changes by at most $\kappa$. The ratio of the two normalized Gibbs densities is therefore between $e^{-2\kappa}$ and $e^{2\kappa}$. Centering a variance at the old mean proves (15) throughout the neighborhood. Integrating the Hessian along the line from $Z^0$ to $Z$ also yields

$$
|L-L^0|_{\mathrm{HS}}\le C\kappa m^{-3/2},
\qquad
\sum_i\|L_i-L_i^0\|_{\mathfrak S_1}\le C\kappa/m.
\tag{20}
$$

In the Hermitian off-diagonal gradient convention, the upper block of the exact-flat gradient is

$$
(L_i^0)_{+-}=\frac{\mu}{2m}\widehat z_iU,
\qquad \widehat z=z/\zeta,\quad 0\le\mu\le1.
\tag{21}
$$

At $\zeta=0$ the gradient is zero. Equations (20)--(21) imply $|L|\le C/\sqrt m$ throughout (5).

## Average of the complete derivative

For an ambient variation $H$, put

$$
S=\mathcal L_A^{-1}(PH_9Q),
\qquad
K_A(H_9)=\begin{pmatrix}0&-S\\S^*&0\end{pmatrix}.
\tag{22}
$$

The complete moving-frame fast variation is

$$
(\mathcal V_XH)_i
=PH_iQ-B_iS+SD_i.
\tag{23}
$$

Let $G_i=J_PL_i$, where $J_P=-i[P,\cdot]$ acts on the real off-diagonal space. The exact Cartesian formula is

$$
DG_i[H]=[K_A(H_9),G_i]+J_P(\mathsf H_Z\mathcal V_XH)_i,
\qquad \mathsf H_Z=D_Z^2\Phi_\lambda.
\tag{24}
$$

The intrinsic Haar measure introduces no additional term: its invariance under block frames is exactly what permits (23)--(24).

For the flat-gradient frame term, apply a real root matrix-unit basis to $\mathcal L_A^{-1}$. Each output commutator with (21) has norm at most $C/(m g_{ab})$, where $g_{ab}=a_a-d_b$ is the corresponding positive axis gap. Summing the rank-one map bounds gives

$$
\|H_9\mapsto([K_A(H_9),G_i^0])_i\|_1
\le\frac C m\sum_{a,b}g_{ab}^{-1}
\le C_Km/d.
\tag{25}
$$

For $G-G^0$, the finite-rank frame estimate and (20) give

$$
\|H_9\mapsto([K_A(H_9),G_i-G_i^0])_i\|_1
\le\frac{CN}{\delta}\sum_i\|G_i-G_i^0\|_{\mathfrak S_1}
\le C_K\kappa m/d.
\tag{26}
$$

The Hessian part is controlled by (15) and the nuclear norm of the whole variation map:

$$
\|\mathsf H_Z\mathcal V_X\|_1
\le\frac{C\lambda}{m^2}
\bigl(16m^2+C\|\mathcal T_X\|_1\bigr)
\le C_K\lambda.
\tag{27}
$$

This step uses the average singular values of the slope map, not its largest one. The last line of (4) controls the scalar derivative at the flat point. The perturbation in (20), multiplied by the $O(m)$ largest slope, contributes only $O(m^{-1/2})$. Thus

$$
\boxed{
\|DG\|_1\le C_K(m/d+\lambda),
\qquad |D\Phi_\lambda|\le C_K,
\qquad |G|_{\mathrm{HS}}\le C_K/\sqrt m.
}
\tag{28}
$$

No derivative of any quantity in (4), or of the witnesses in (5), has been taken.

## Average force and actual Ward estimate

At the flat tuple, the scalar force in the full eight-row charge Ward identity is exactly

$$
\mathcal V_\Phi(Z^0)
=\bar d\,D_{\mathrm{rad}}\Phi_\lambda(Z^0)
=\bar d\,\mu\zeta.
\tag{29}
$$

Convexity and (14) show that $\mu\ge c$ once $\lambda\zeta\ge Cm$. The force difference between $Z$ and $Z^0$ is bounded by

$$
|\mathcal V_\Phi(Z)-\mathcal V_\Phi(Z^0)|
\le C_K d\left(\frac\kappa\lambda+\frac{\kappa\zeta}{m}\right).
\tag{30}
$$

The first term comes from changing $Z$ at fixed gradient, using the label trace norm; the second comes from (20). If $a=\theta d$, $\lambda a\ge C_Km$, and $\Phi_\lambda\ge a/16$, then $\zeta\ge\Phi_\lambda-\kappa/\lambda$ and the required large-$\lambda\zeta$ bound follows. With $\kappa$ sufficiently small, (29)--(30) give

$$
\mathcal V_\Phi\ge c_K\theta d^2
\quad\text{on }\{\Phi_\lambda\ge a/16\}.
\tag{31}
$$

On the complementary set the force is still nonnegative. This follows directly from the positive ordered gap and the positive-semidefinite gradient products of the biunitarily invariant Haar function; it does not require a perturbative lower bound there.

Use the bounded tilt

$$
g=\exp\{\lambda[\min(\Phi_\lambda,a/8)-a/8]\}.
\tag{32}
$$

The exact Cartesian sixteen-charge identity for $W=gG$ is the one proved in the preceding batch:

$$
\left|\langle\psi,(\tau\mathcal V_W+\mathcal R_W)\psi\rangle\right|
\le C\sqrt{q_\tau[\psi]}\,\||W|\psi\|,
\qquad
\|\mathcal R_W\|\le C\|DW\|_1.
\tag{33}
$$

Equations (28) and (32) bound the full derivative by $C_Kg(m/d+\lambda)$. Conditions (7) absorb it into (31) on the high region. On the low region $g\le e^{-\lambda a/16}$. Writing $x=\int_{\{\Phi_\lambda\ge a/16\}}g|\psi|^2$ and $M=\|\psi\|^2$, one obtains

$$
c_K\tau\theta d^2x
\le C_K\tau\theta d^2e^{-c_K\lambda a}M
+C_K\sqrt{q_\tau[\psi]/m}\,
\sqrt{x+e^{-c_K\lambda a}M}.
\tag{34}
$$

Young's inequality and (14) prove (8). The same estimate bounds the mass wherever $\Phi_\lambda\ge a/8$, since $g=1$ there.

For (9), choose an angle function of $\Phi_\lambda/a$ which is zero below $1/8$ and equals $\pi/2$ above $1/4$. Its derivative cost is at most $C_K/a^2$ on the just-controlled region by (28). Equation (14), with the constant in (7) sufficiently large, places the retained component inside $F_{\mathrm f}<a$. The exact quadratic-partition charge IMS identity gives (9).

The calculation starts on compact physical cores inside the support region. Bounded multiplier and derivative estimates, followed by graph closure with a small fixed enlargement of the strict support inequalities, give the stated physical graph-domain result. No coordinate Jacobian, orbit-spin term, or reconstructed slow derivative is removed: all of them are accounted for by the original Cartesian identity and the full derivative (24).

## Diffuse polygon example

Take $N=4k+2$, $m=N/2$, and

$$
\alpha_j=2\pi j/N-\pi/(2N),
\quad
A^0=d\operatorname{diag}\cos\alpha_j,
\quad
B^0=d\operatorname{diag}\sin\alpha_j.
\tag{35}
$$

Use $X_9=A^0$, one transverse diagonal matrix $B^0$, and zero for the other transverse diagonal matrices. Split by the sign of $\cos\alpha_j$. The phase avoids zero axis eigenvalues and internal degeneracies. For $d=N^{-1/2}$ the reference tuple has $r=1$.

Let $k_a,k_b\ge1$ denote the discrete depths of the two vertices inside their respective semicircles. Each depth has multiplicity at most two. The crossing axis gaps and slopes satisfy

$$
g_{ab}\asymp d(k_a+k_b)/m,
\qquad
\rho_{ab}:=
\frac{|\text{transverse difference}|}{g_{ab}}
\le\frac{Cm}{k_a+k_b}.
\tag{36}
$$

Therefore

$$
\sum_{a,b}g_{ab}^{-1}\le Cm^2/d,
\quad
\sum_{a,b}\rho_{ab}\le Cm^2,
\quad
\max_{a,b}\rho_{ab}\le Cm.
\tag{37}
$$

For every unitary $U$,

$$
\sum_{a,b}\rho_{ab}^2|U_{ab}|^2
\le\sum_a\max_b\rho_{ab}^2
\le Cm^2\sum_{k\ge1}k^{-2}
\le Cm^2.
\tag{38}
$$

In the common diagonal frame, $\mathcal T_X$ multiplies each root matrix unit by its transverse-to-axial difference vector. Equations (37)--(38) verify all the slope conditions in (4); the mean gap is comparable to $d$ and $\delta\asymp d/m$.

These are not merely estimates on a zero-measure commuting set. In the actual axis eigenframe, one may perturb the axis eigenvalues by a sufficiently small multiple of $d/m$, preserving the crossing-gap comparisons, and perturb the diagonal child tuple in operator norm by a sufficiently small multiple of $d/m$. The latter changes $\mathcal T_X$ by an operator of norm $O(1)$, which preserves (4), with enlarged uniform constants. Strict versions, together with (5), give an actual open region. This description is in the axis eigenframe; it does not assert a rank-uniform ambient eigenframe radius across arbitrarily small internal gaps.

The theorem proves conditional actual capture in this region. It neither proves that a general diffuse packet has substantial mass there nor estimates the cutoff needed to enter it. Rank-one fast fluctuations near a very small crossing gap need not share its Haar averaging; they remain outside the present conclusion.

## Actual bridge partition

The second mechanism applies to the entire diffuse sector

$$
\mathcal U_L=
\{r>0:\ R(X)\le Lr/\sqrt N\},
\qquad
R(X)=\left\|\sum_iX_i^2\right\|_{\mathrm{op}}^{1/2},
\tag{39}
$$

with fixed $L\ge1$. A finite smooth partition among the nine coordinate axes, using $|X_e|_{\mathrm{HS}}^2/r^2$, has weighted IMS cost $O(1)$ and supports every nonzero component in

$$
|X_e|_{\mathrm{HS}}^2\ge r^2/18.
\tag{40}
$$

Indeed, one of the nine ratios is at least $1/9$, and all their gradients are $O(r^{-1})$. Fix one resulting axis and put

$$
S=\sqrt N X_e/r,
\qquad
B=\sum_iX_i^2.
\tag{41}
$$

Then $\|S\|_{\mathrm{op}}\le L$, $\operatorname{Tr}S=0$, and $N^{-1}\operatorname{Tr}S^2\ge1/18$.

Choose a grid spacing $h>0$ and a small strip fraction $\eta>0$. For $u\in[0,h)$, let $q_u(s)$ be a smooth periodic strip function: it equals one on a strip of width comparable to $\eta h$ around $u+h\mathbb Z$, vanishes outside a slightly wider strip, lies between zero and one, and has derivative at most $C/(\eta h)$. Set $f_u=q_u^2$. With normalized measure $du/h$,

$$
\int_0^h f_u(s)\,\frac{du}{h}=\mu,
\qquad c\eta\le\mu\le C\eta,
\tag{42}
$$

independently of $s$. Define the smooth occupation and full matrix-mass fractions

$$
p_u(X)=\frac1N\operatorname{Tr}f_u(S),
\qquad
b_u(X)=\frac1{r^2}\operatorname{Tr}(f_u(S)B).
\tag{43}
$$

Their shift averages are exactly

$$
\int p_u\,\frac{du}{h}
=\int b_u\,\frac{du}{h}=\mu.
\tag{44}
$$

The full ambient derivatives satisfy

$$
|Dp_u|\le\frac{C}{\eta hr},
\qquad
|Db_u|\le\frac{CL}{\eta hr}
\quad\text{on }\mathcal U_L.
\tag{45}
$$

For the first estimate, use $|DS|_{\mathrm{HS}}\le2\sqrt N|H|_{\mathrm{HS}}/r$ and the trace derivative formula. For the second, differentiate all three factors in $r^{-2}\operatorname{Tr}(f_u(S)B)$. The functional-calculus derivative has Hilbert--Schmidt norm at most $C/(\eta h)$, and

$$
|B|_{\mathrm{HS}}\le Rr\le Lr^2/\sqrt N.
\tag{46}
$$

This cancels the $\sqrt N$ from $DS$. The derivatives of $r^{-2}$ and $B$ cost only $C/r$. Thus (45) contains no omitted rank factor and no differentiation of a hard spectral projector.

Let $\rho$ be smooth, equal to one on $[0,1]$, zero on $[2,\infty)$, with bounded derivative. Put

$$
w_u=\rho\left(\frac{p_u}{16\mu}\right)
     \rho\left(\frac{b_u}{16\mu}\right),
\qquad
J(X)=\int w_u^2\,\frac{du}{h},
\qquad
\chi_u=w_u/\sqrt J.
\tag{47}
$$

Markov's inequality and (44) give $J\ge7/8$. Hence this is an exact, gauge-invariant continuous quadratic partition:

$$
\int\chi_u^2\,\frac{du}{h}=1,
\qquad
\int r^2|D\chi_u|^2\,\frac{du}{h}
\le\frac{CL^2}{\eta^4h^2}.
\tag{48}
$$

For example, differentiate the normalization in (47) and use
$\int|D\chi_u|^2\le J^{-1}\int|Dw_u|^2$. This also gives a direct proof of the rank-independent constant in (48).

Every actual physical weighted-charge graph vector supported in $\mathcal U_L$ therefore satisfies the exact identity

$$
\boxed{
\int\mathcal E_\tau[\chi_u\psi]\,\frac{du}{h}
=\mathcal E_\tau[\psi]
+c_{\mathrm{CAR}}
\int r^2\left(\int|D\chi_u|^2\frac{du}{h}\right)|\psi|^2,
}
\tag{49}
$$

where $c_{\mathrm{CAR}}$ is the fixed kinetic normalization. In particular, the added loss is at most $CL^2(\eta^4h^2)^{-1}\|\psi\|^2$. It is bounded independently of rank; it has not been declared smaller than a proposed Hardy constant.

## Geometry of a retained bridge component

On the support of $\chi_u$, both fractions in (43) are at most $32\mu$. Let $Q_u$ be the hard spectral projection onto the inner strips where $f_u=1$, and let $P_{u,j}$ project onto the intervening good bands. These projectors are used only for pointwise geometry, not in (45)--(49). They obey

$$
\operatorname{rank}Q_u\le C\eta N,
\qquad
\operatorname{Tr}(Q_u B)
=\sum_i|X_iQ_u|_{\mathrm{HS}}^2
\le C\eta r^2.
\tag{50}
$$

There are at most $C(1+L/h)$ nonempty good bands. Distinct good bands are separated in the axis matrix by a true gap

$$
g\ge c\eta h\,r/\sqrt N.
\tag{51}
$$

Every good band also has strictly smaller rank than $N$, uniformly. Intersect its normalized axis interval with $[-L,L]$ and denote the resulting center by $c$. Its length is at most $h$, and zero mean and variance $v\ge1/18$ imply

$$
v\le\frac1N\operatorname{Tr}(S-cI)^2
\le h^2/4+4L^2\left(1-\frac{\operatorname{rank}P_{u,j}}N\right).
\tag{52}
$$

Thus, for $h^2/4<1/18$,

$$
\operatorname{rank}P_{u,j}\le(1-\varkappa_L)N,
\qquad
\varkappa_L:=\frac{1/18-h^2/4}{4L^2}>0.
\tag{53}
$$

Taking $C\eta<\varkappa_L$ also makes the bridge rank smaller than this deficit and ensures at least two nonempty good bands.

Suppose the component is also retained by the preceding batch's actual commutator cutoff, so that

$$
F(X):=\left\|\sum_{i<j}[X_i,X_j]^2\right\|_{\mathrm{op}}^{1/2}
\le\epsilon R(X)^2.
\tag{54}
$$

In the axis eigenbasis, divide every cross-good-band entry by its eigenvalue difference. Equations (51), (54), and $\sum_i|[X_e,X_i]|_{\mathrm{HS}}^2\le NF^2$ give

$$
\sum_i\sum_{j\ne k}|P_{u,j}X_iP_{u,k}|_{\mathrm{HS}}^2
\le\frac{CL^4\epsilon^2}{\eta^2h^2}\,r^2.
\tag{55}
$$

This estimate does not require differentiating the good-band projectors. Together with (50), it gives the actual pointwise pinching bound

$$
\begin{gathered}
X_i^{\mathrm{bd}}
=Q_uX_iQ_u+\sum_jP_{u,j}X_iP_{u,j},\\
\boxed{
\sum_i|X_i-X_i^{\mathrm{bd}}|_{\mathrm{HS}}^2
\le C\left(\eta+\frac{L^4\epsilon^2}{\eta^2h^2}\right)r^2.
}
\end{gathered}
\tag{56}
$$

Thus the actual quadratic partition produces separated good bands, a small bridge, and an explicit distance to a direct sum of strictly lower-rank blocks. The state still lives in the original rank-$N$ physical Hilbert space.

## Remaining charge estimate

Neither small bridge rank nor the Hilbert--Schmidt distance (56) justifies removing its charge. To see the scale of the available direct bound, write $X=X^{\mathrm{bd}}+E$ and let

$$
\rho_*=C\left(\eta+\frac{L^4\epsilon^2}{\eta^2h^2}\right).
\tag{57}
$$

Pinching does not increase the row operator norm, and the commutator derivative estimate gives

$$
|C(X)-C(X^{\mathrm{bd}})|_{\mathrm{HS}}
\le CR(X)|E|_{\mathrm{HS}}
\le CR(X)r\sqrt{\rho_*}.
\tag{58}
$$

The corresponding direct operator-norm bound on the change of the potential part of a selected charge is only

$$
\|\Delta Q_{v,\tau}^{\mathrm{potential}}\|
\le C\tau Rr\sqrt{\rho_*}.
\tag{59}
$$

On a unit annulus at (10), this upper bound is of order $A^3L N^2\sqrt{\rho_*}$. It supplies no rank-small remainder for fixed $\eta,h,\epsilon$. This is a limitation of that direct estimate, not a lower bound on actual packet energy: the full supersymmetric charge can contain cancellations that (59) does not measure.

There is also a separate moving-splitting issue. The bridge and a neighboring good band can have arbitrarily close eigenvalues at their common hard boundary. Differentiating $Q_u$ or $P_{u,j}$ in a channel-coordinate charge can therefore produce large frame or connection terms. The smooth actual partition (47) avoids these derivatives, but does not estimate them in a later channel reduction.

The remaining problem is consequently precise: control the full bridge charge together with the derivative of the moving splitting, or prove that actual low-energy mass lies in a region where an averaged estimate such as (8)--(9) applies and pay for selecting it. The present results give neither that mass estimate nor a global Hardy lower bound. They do not yet establish a natural-scale global channel cover, a rank-uniform radius theorem, or the requested conclusion about positive point spectrum.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [diffuse charge reduction](binary-diffuse-charge-reduction.md) supplies an actual singular-value occupation cutoff without the fast-flat shape premise and an exact soft Parseval color-charge representation. It retains its slow geometric premises, full moving-frame cost, bridge dynamics and noncanonical soft coupling.
