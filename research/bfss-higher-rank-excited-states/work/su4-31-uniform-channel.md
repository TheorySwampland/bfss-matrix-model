# SU(4) uniform 3+1 channel

Date: 2026-10-12. Status: new complete physical ordinary-channel derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. The argument combines exact threshold composition, a low-outer-degree gap, the new smooth commuting-variety estimate, and the actual localized charge-Schur construction. It retains the full internal SU(3) domain, including its continuous spectrum.

## Result

Subsequent result: [uniform exterior gluing](su4-uniform-exterior-gluing.md) now combines this component with the other partitions and the core. It proves global nonbinding and threshold-eigenvector absence above a fixed sufficiently large fourth-row cutoff, for ordinary and exact positive-superspin sectors with either sign. The local derivation below remains independent of that final gluing.

Write the dominant ordinary label as $\lambda=(n,b,m,r)$, with $n\ge b\ge m\ge r$, and set

$$
F_4=F(m,r,0)=3(mr/2)^{2/3},
\qquad
\Omega_4=\frac{(1+m)^{2/3}}{(1+r)^{1/3}},
\qquad A=n+b.
\tag{1}
$$

Let $\tau_{31,\lambda,\chi}$ and $\tau_{211,\lambda,\chi}$ be the exact bottoms of the physical decoupled ordinary channels with canonical conjugation sign $\chi$.

There is a fixed $r_0$ such that, for either lattice and either sign,

$$
\boxed{\tau_{31,\lambda,\chi}=\tau_{211,\lambda,\chi}}
\qquad (r\ge r_0).
\tag{2}
$$

In fact (2) only requires $r\ge K_0+2$, where $K_0$ is the SU(3) fixed-third-row nonbinding cutoff.

Fix a sufficiently small intrinsic $3+1$ product tube and compatible Dirichlet center annuli $r_{\rm center}\asymp R$. For each fixed $\varepsilon_0>0$, after enlarging $r_0$ depending on $\varepsilon_0$, there is a constant $c>0$ such that every physical ordinary-$\lambda$, sign-$\chi$ vector in that tube satisfies

$$
\boxed{
q_4[u]-\tau_{31,\lambda,\chi}\|u\|^2
\ge c\min\{R,r^2/R^2\}\|u\|^2,
\qquad R\ge\varepsilon_0 A^{2/3}.
}
\tag{3}
$$

Constants are independent of all row ratios. In particular, (3) supplies the requested compact-positive-fourth-cone and rectangular estimate at $R\ge\varepsilon_0 k^{2/3}$. It is an actual full annular form bound, not merely a retained-channel inequality.

This note treats the $3+1$ component. Global SU(4) nonbinding still requires the corresponding other-partition estimates and their invariant gluing. The actual sector threshold is at most $\tau_{211}=\tau_{31}$ by the established channel upper construction, so (3) also gives the same local excess above that actual threshold.

## Exact threshold composition

Use the exact energy-preserving Clifford recoupling from [the SU(4) channel construction](su4-quantum-channel-upper.md#exact-channel-representation). With $F=44\oplus84\oplus128$ and $\mathcal H_L=V_{(L,0,0,0)}$, the ordinary $3+1$ threshold is

$$
\tau_{31,\lambda,\chi}
=\inf\left\{
e_3(\nu,s):
V_\lambda\subset F\otimes V_\nu\otimes\mathcal H_L,
\quad s(-1)^L=\chi
\right\}.
\tag{4}
$$

Every admitted internal label obeys $\nu_3\ge\lambda_4-2$. Thus, for $r\ge K_0+2$, [fixed-third-row SU(3) nonbinding](fixed-third-row-threshold-gluing.md) gives, for every internal label and sign occurring in (4),

$$
e_3(\nu,s)=\tau_{3,\nu,s}
=\inf\left\{
e_2(\mu):
V_\nu\subset F\otimes V_\mu\otimes\mathcal H_\ell,
\quad(-1)^\ell=s
\right\}.
\tag{5}
$$

No energy ceiling or first-row cutoff is needed. All admitted internal sectors have their full spectral set $[\tau_{3,\nu,s},\infty)$, with no eigenvector at the bottom; no claim of purely absolutely continuous spectrum is made.

Associativity of tensor products combines (4)–(5) into

$$
V_\lambda\subset F\otimes F\otimes V_\mu
\otimes\mathcal H_\ell\otimes\mathcal H_L,
\qquad(-1)^{\ell+L}=\chi.
\tag{6}
$$

This is exactly the ordinary $2+1+1$ threshold support in [the channel upper note](su4-quantum-channel-upper.md#exact-channel-representation). Its disjoint-shape-support construction shows that the equal-singleton exchange projection preserves the infimum. Hence (2) follows.

At a fixed intermediate $\nu$, (5) describes an ordered nested channel. Singleton exchange can mix intermediate angular couplings, so no physical exchange-invariant subspace at fixed $\nu$ is asserted. Equations (2) and (5) identify spectral bottoms; they do not give a unitary replacement of internal SU(3) dynamics by an SU(2)-plus-free model.

The known bounds now give

$$
|\tau_{31,\lambda,\chi}-F_4|\le C\Omega_4,
\qquad
F_4\asymp (mr)^{2/3},
\qquad
\Omega_4/F_4\le C/r
\tag{7}
$$

above a fixed fourth-row cutoff.

## Uniform low-outer-degree gap

For the local estimate use the raw physical outer harmonic degree $\ell$. This is the degree of the actual center coordinate in the slow tensor product; it need not agree with a degree introduced after momentum-dependent Clifford recoupling.

An admitted raw coefficient has
$V_\lambda\subset V_\nu\otimes F\otimes\mathcal H_\ell$.
The exact harmonic rule, after removing the fixed $F$ factor, implies

$$
\nu_i\ge\lambda_i-\ell-D,\qquad
\nu_i\ge\lambda_{i+1}-D\quad(i\le3),
\qquad D=2.
\tag{8}
$$

The [all-color shifted SU(3) comparison](su3-all-color-angular-lower-gap.md) gives

$$
H_3|_\nu\ge
F\bigl(\nu_2,(\nu_3-M)_+,(\nu_4-M)_+\bigr)
\tag{9}
$$

for a fixed $M$. This lower comparison also holds in the physical signed internal sector.

Fix a small $\eta>0$. If $\ell\le\eta r$ and $r$ exceeds a fixed constant, (8)–(9) and $b\ge m\ge r$ give

$$
H_3|_\nu\ge
F\bigl((1-2\eta)m,(1-2\eta)m,(1-2\eta)r\bigr).
\tag{10}
$$

The scalar estimate from [the anisotropic low-orbit argument](low-orbit-anisotropic-gap.md#scalar-energy-estimate),

$$
F(a,u,v)\ge D_*[a(u+v)]^{2/3},
\qquad D_*=3\,2^{-2/3},
$$

therefore yields

$$
H_3|_\nu
\ge2^{2/3}(1-2\eta)^{4/3}F_4.
\tag{11}
$$

Choose $\eta$ so that the displayed coefficient is greater than one, and then enlarge $r_0$ to absorb the relative $O(1/r)$ error in (7). There is a fixed $g>0$ such that

$$
\boxed{H_3|_\nu\ge\tau_{31,\lambda,\chi}+gF_4
\quad\hbox{on }\ell\le\eta r.}
\tag{12}
$$

For a rectangle, the stronger comparator at $\ell\le k/2$ is
$F(k-O(1),k-O(1),k/2-O(1))$; its leading gap is
$[F(1,1,1/2)-F(1,1,0)]k^{4/3}$.
The weaker uniform estimate (12) is sufficient and needs no compact cone.

Let $q_s=q_3+T_{\rm center}$ be the full physical slow form. On the complementary outer degrees, the center angular kinetic energy on $r_{\rm center}\asymp R$ is at least $c r^2/R^2$. Set

$$
B_R=a\min\{F_4,r^2/R^2\},
\qquad
\theta_R=\frac{B_R}{gF_4}\le\frac12
\tag{13}
$$

with one sufficiently small fixed $a>0$. Since the admitted internal form has $q_3\ge\tau_{31}$ on every degree, the orthogonal angular decomposition gives

$$
\boxed{
q_s[f]\ge(1-\theta_R)q_3[f]
+\theta_R\tau_{31}\|f\|^2+B_R\|f\|^2.
}
\tag{14}
$$

In particular $q_s\ge(\tau_{31}+B_R)\|\cdot\|^2$. Radial kinetic energy can be retained. This is a coefficient-form bound on the entire continuous internal spectral domain.

## Covariant fast line and commuting cancellation

The $3+1$ decomposition
$\mathfrak{su}(4)=\mathfrak{s}(\mathfrak u(3)\oplus\mathfrak u(1))\oplus\mathfrak n$
is a symmetric pair. Hence $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. The intrinsic normal condition is $Y_e=0$, with $e$ the outer center direction. The exact orbit-slice differential and density have the same form as in [the intrinsic tube comparison](intrinsic-tube-kinetic-comparison.md), with six real off-block colors and forty-eight real fast bosons. In particular the density is $j=j_0(1+O(|Y|^2/R^2))$.

The [arbitrary-rank fast construction](su4-qualitative-channel-extraction.md#finite-fast-oscillator) gives the neutral one-charge projections $P_v(c+W)$, uniformly bounded finite oscillator moments and parameter derivatives on a fixed small tube. Average these projections over the unit spinor sphere and take the spectral line near one, exactly as in [the covariant SU(3) construction](covariant-fast-moment.md#covariant-spectral-average). Normalize by positive overlap with the scalar reference. This defines an even, rotation-, block-gauge-, and conjugation-equivariant rank-one section $P_{\rm cov}$.

On every commuting internal SU(3) tuple $W$, simultaneously diagonalize its three eigenvalue vectors. There are three cross-block complex root planes with separation vectors $d_a$, all close to the outer center. Their common vacuum is the product of three positive Gaussian factors and three even neutral fermion ground factors. Positive overlap with the scalar reference fixes exactly this product phase. Consequently $E_\alpha(c+W)P_{\rm cov}=0$ for all sixteen frozen charges.

The complete leading retained coefficient $\mathcal A_\alpha$ also vanishes on this commuting locus. The rootwise proof from [the retained diagonal calculation](covariant-channel-diagonal-form.md) extends as follows.

* Each one-root ground line has zero Berry form as its separation varies. A diagonal internal color generator has zero expectation by root neutrality; an off-diagonal generator mixes distinct factors and has zero expectation. At a diagonal commuting tuple, the residual internal torus has no invariant covector on any off-diagonal internal root space. Thus the Berry form also vanishes in every normal slow direction, including through joint-eigenvalue degeneracies.
* The Gaussian color covariance is root diagonal and spatially symmetric, so $\langle[t_i,t_j]\rangle_f=0$. The fixed-axis orbit-spin trace cancels the derivative of $\log|\det K_e|$ root by root; off-diagonal slow colors have zero diagonal-root trace.
* The moving-slice vector field on root $a$ has divergence $-2d_{a,T}\cdot\partial e/d_{a,e}$. Summing over the three roots cancels the moving-axis contribution to $\partial\log j_0$, since $j_0=\prod_{a=1}^3|d_{a,e}|^2$. This includes the non-skew longitudinal correction, not just the orthonormal-frame rotation.

All remaining leading fixed-slice terms have odd fast fermion degree and zero diagonal. Therefore

$$
\mathcal A_\alpha(c+W)=0,\qquad
E_\alpha(c+W)P_{\rm cov}(c+W)=0
\quad\text{if }[W_i,W_j]=0.
\tag{15}
$$

The new [smooth commuting-variety theorem](su4-commuting-variety-control.md) applies to both Banach-valued $C^2$ maps in (15), with the finite oscillator Sobolev order chosen before taking the derivatives. With
$\mathcal C(B)^*\mathcal C(B)=\sum_{i<j}|[B_i,B_j]|^2$,
it gives the same physical powers as in the SU(2) internal calculation:

$$
\|\mathcal A_\alpha(c+B/R)\|\le CR^{-2}|\mathcal C(B)|,
\qquad
\|E_\alpha P_{\rm cov}\|\le CR^{-2}|\mathcal C(B)|.
\tag{16}
$$

This is the new rank-specific input. Smoothness and vanishing alone, without the commuting-variety estimate, would not justify these powers.

## Actual retained estimate

Use the normalized compact fast cutoff from [the retained-domain construction](covariant-channel-diagonal-form.md#fast-cutoff-and-domain). On compatible slow-center annuli its isometry $J$ and projections $P=JJ^*$, $Q=1-P$ preserve the physical minimal charge form domain. The fast cutoff lies inside the fixed tube; its remote tails and required derivatives cost any prescribed inverse power by the finite oscillator moment bounds.

Let $S_\alpha$ be the exact SU(3)-plus-center physical slow charges. The same parity and coefficient calculation, now using (16), gives

$$
\|J^*Q_\alpha Jf-S_\alpha f\|
\le CR^{-3}\bigl(\|\mathcal C(B)f\|+\|\nabla f\|\bigr)
+CR^{-5/2}\|f\|,
\tag{17}
$$

$$
\|(1-P)Q_\alpha Jf\|^2
\le CR^{-3}\bigl(\|\mathcal C(B)f\|^2+\|\nabla f\|^2\bigr)
+CR^{-2}\|f\|^2.
\tag{18}
$$

No global internal radial confinement is needed. On the tube $|B|\le\delta R$, the ordinary Yukawa bound and nonnegativity imply the raw estimate

$$
\|\mathcal C(B)f\|^2+\|\nabla f\|^2
\le Cq_s[f]+CR\|f\|^2.
\tag{19}
$$

Here $T_B+V_B=q_3-V_{F,B}\le q_3+C|B|$; include the free center kinetic energy. Hence (17) becomes
$CR^{-3}q_s[f]^{1/2}+CR^{-5/2}\|f\|$,
and (18) becomes $CR^{-3}q_s[f]+CR^{-2}\|f\|^2$.
Expanding the retained charge square proves

$$
\boxed{q_4[Jf]\ge(1-CR^{-3})q_s[f]-CR^{-2}\|f\|^2.}
\tag{20}
$$

These are full graph-form bounds. They do not use an internal eigenbasis, compact internal spectrum, or a spectral-energy truncation.

## Actual complementary compression

For scalar fast occupation $N$, the [all-color SU(3) internal theorem](su3-all-color-angular-lower-gap.md#consequence-for-su4) gives
$q_3\ge F_4-C\Omega_4(N+1)$ on the admitted internal space. On $N=0$, residual block equivariance makes the internal coefficient physical, and its exact admitted bottom is at least $\tau_{31}$. For $N\ge1$, use (7) and $N+1\le2N$. Thus the unprojected coefficient form has

$$
\boxed{q_3[v]\ge\tau_{31}\|v\|^2-C\Omega_4\langle N\rangle_v.}
\tag{21}
$$

Central neutrality makes nonzero $N$ even, although the weaker bound $N\ge1-P_0$ already suffices.

The direct proof of [the actual complementary gap](actual-threshold-complement-gap.md) now applies with internal $q_3$ and the forty-eight-dimensional scalar fast oscillator. The exact internal kinetic coefficient remains one. The internal quartic comparison uses the symmetric-pair identity, and the internal and fast Yukawa errors are bounded by $C\delta R$. Choose

$$
\varepsilon=\frac{aR}{\tau_{31}+R},\qquad
L=\frac{M\sqrt{\tau_{31}+R}}{R}
\tag{22}
$$

with the same fixed small $a$ and large $M$ ordering. The resulting quantities satisfy

$$
\varepsilon\tau_{31}\le aR,\qquad
\frac{CL^2}{\varepsilon R^2}
\le C\frac{(\tau_{31}+R)^2}{R^5},
\qquad
L^{-2}\le R/M^2.
$$

The covariant projection differs from the scalar one by $O(\delta)$, so a $Q$-vector retains a fixed positive scalar occupation after this fast localization. Equation (21) pays the occupied internal loss when $R\ge C\Omega_4$. Outside the fast cutoff, $V_4\ge cR^2|Y|^2$ dominates $\tau_{31}+CR$. Thus the actual compression obeys

$$
\boxed{QH_4Q\ge\tau_{31}+cR}
\tag{23}
$$

whenever

$$
R\ge R_0,\qquad R\ge C\Omega_4,\qquad
R^5\ge C(\tau_{31}+R)^2.
\tag{24}
$$

This invokes the complete direct comparison and its domain argument, not a substituted scalar compression. All of its rank-sensitive ingredients have been stated above; only their fixed finite constants change.

For the complementary charge defect, the same pointwise symmetric-pair estimate gives
$\|\mathcal C(B)w\|^2\le C(\ell_0[w]+R\|w\|^2)$.
Consequently the exact raw extraction defect satisfies

$$
\|Uw\|\le C R^{-3/2}\ell_0[w]^{1/2}+CR^{-1}\|w\|.
\tag{25}
$$

This estimate holds on the unrestricted charge output space. The complementary resolvent stays in the original ordinary/sign input sector, as required by the rectangular charge-map formulation.

## Schur comparison and full norm

Set $\tau=\tau_{31}$ and $h_R=1+\tau/(cR)$. The [restricted-input charge-Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output), with (17)–(25), yields the actual energy Schur form estimate

$$
\boxed{
\mathfrak f_\tau[f]\ge
(1-Ch_RR^{-3})q_s[f]
-\tau\|f\|^2-Ch_RR^{-2}\|f\|^2.
}
\tag{26}
$$

The complete complementary slow charge is retained. No estimate replacing it by the fast principal part is used.

At $R\ge\varepsilon_0A^{2/3}$, equations (7) and $A\ge m\ge r$ imply

$$
\frac{\Omega_4}{R}\le C_{\varepsilon_0}r^{-1/3},
\qquad
\frac{(\tau+R)^2}{R^5}\le C_{\varepsilon_0}(r^{-2/3}+r^{-2}),
\tag{27}
$$

so (24) holds above a fixed large $r_0$. Also $B_R\asymp r^2/R^2$ throughout these annuli after increasing $r_0$. The relative Schur errors satisfy

$$
h_RR^{-3}=o_{r_0}(1),
\qquad
\frac{h_R\tau R^{-3}+h_RR^{-2}}{B_R}
\le C_{\varepsilon_0}
\left(r^{-2}+r^{-4/3}+r^{-2/3}\right).
\tag{28}
$$

For example,
$\tau/(r^2R)\le C_{\varepsilon_0}r^{-4/3}$ and
$\tau^2/(r^2R^2)\le C_{\varepsilon_0}r^{-2/3}$.
Choose $r_0$ after all fixed tube and core constants. Equations (14), (26), and (28) leave a fixed positive fraction of
$d[f]:=q_s[f]-\tau\|f\|^2\ge B_R\|f\|^2$.

For completeness, the minimizing complementary vector satisfies the same exact graph estimate as in [full-norm recovery](rectangular-global-gluing.md#recovering-the-full-norm):

$$
\|g_*(f)\|^2
\le Ch_R\left(R^{-4}q_s[f]+R^{-3}\|f\|^2\right).
\tag{29}
$$

Let $\omega_r(R)=\min\{R,r^2/R^2\}$. Use
$\omega_r\le R$, $\omega_r\le C B_R$,
and $q_s=d+\tau\|\cdot\|^2$ in (29). The resulting coefficient of $d[f]$ tends to zero with $r_0$; its largest additional scale is
$\tau^2/R^5\le C_{\varepsilon_0}r^{-2/3}$.
Exact square completion gives

$$
q_4[Jf+g]-\tau\|Jf+g\|^2
=\mathfrak f_\tau[f]
+\|(QH_4Q-\tau)^{1/2}(g-g_*(f))\|^2.
$$

The complementary gap (23), the retained margin, and (29) prove (3).

The estimate pays compatible annular IMS costs because
$\omega_r(R)R^2=\min\{R^3,r^2\}$
is uniformly large above the fixed fourth-row cutoff. This establishes the actual $3+1$ contribution needed for global gluing, while keeping the remaining partitions logically separate.
