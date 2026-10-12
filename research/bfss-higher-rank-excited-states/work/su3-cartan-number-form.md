# SU(3) Cartan number form

Date: 2026-10-12. Status: new actual Dirichlet-form estimate, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note retains the complete fast occupation on a regular Cartan tube and makes the metric, density, cubic-potential, and localization errors explicit. No angular branching or fast-vacuum approximation is used.

## Result

Let $C$ be a trace-zero commuting SU(3) tuple with labeled diagonal spatial vectors $c^1,c^2,c^3\in\mathbb R^9$. Write

$$
d_\alpha=|c^a-c^b|,
\qquad \alpha=(ab),\quad a<b,
\qquad |C|\asymp R\ge1.
$$

First assume the regular shape condition

$$
cR\le d_\alpha\le CR
\tag{1}
$$

with fixed constants. In the intrinsic normal tube of the regular commuting manifold, write $X=C+Y$, where for each root plane

$$
(c^a-c^b)\cdot Y_{ab}=0.
\tag{2}
$$

Include the exact positive orbit–slice density in the unitary pullback. Let $T_C^{\rm hor}$ be the nonnegative Cartan kinetic form using parallel transport of the normal vectors in (2), with its physical factor $1/2$. Let

$$
H_f(C)=\sum_\alpha d_\alpha N_\alpha,
\qquad N=\sum_\alpha N_\alpha,
\tag{3}
$$

be the full supersymmetric scalar-root oscillator, tensored with the Cartan Clifford module. Each $N_\alpha$ includes bosonic and fermionic excitation counted from that root's ground. Physical residual-torus neutrality is retained; individual root occupations need not be neutral.

There are fixed $\delta_0,C_1,C_2>0$ such that every physical Dirichlet form vector supported in $|Y|\le\delta R$, $0<\delta\le\delta_0$, satisfies

$$
\boxed{
q_3[u]\ge
(1-C_1\delta^2)T_C^{\rm hor}[u]
+(1-C_1\delta)\langle u,H_f(C)u\rangle
-C_2(\delta R+R^{-2})\|u\|^2.
}
\tag{4}
$$

The constants depend on the fixed regular shape bounds, but not on a rotation label, fast occupation, or color representation. The proof keeps all ambient longitudinal and color kinetic squares and never replaces a color generator by a bounded matrix.

In particular, after fixing a sufficiently small tube,

$$
q_3[u]\ge cR\langle u,Nu\rangle-CR\|u\|^2.
\tag{5}
$$

For normalized $u$ with $q_3[u]\le E_*R$,

$$
\langle N\rangle_u\le C_{E_*},
\qquad
\|\mathbf1_{\{N>M\}}u\|^2\le C_{E_*}/M.
\tag{6}
$$

These are estimates on the original tube vector, before a fast spatial cutoff. If its full-fiber zero extension is supported in $N\ge M$, then directly

$$
\boxed{q_3[u]\ge(cRM-CR)\|u\|^2.}
\tag{7}
$$

This is a lower estimate on the actual Dirichlet form subject to the displayed orthogonality condition. It does not assert that an uncut oscillator projection preserves the physical tube support or its Dirichlet domain.

## Intrinsic differential

The intrinsic normal construction is the regular version of [qualitative channel extraction](su4-qualitative-channel-extraction.md#covariant-scalar-stratum), specialized to three singleton blocks. Its base is the regular commuting manifold, including the color orbit. The off-diagonal infinitesimal gauge map has singular values $d_\alpha$. On a region with

$$
d_\alpha\ge s>0,
\qquad d_\alpha\le CR,
\tag{8}
$$

its inverse has norm at most $C/s$. The geometry below is uniform in the ratio $R/s$.

Use a labeled Cartan frame and split the ambient tuple space into Cartan, root-normal, and root-longitudinal parts. The latter is the image of $w\mapsto([w,C_i])_i$. Its root-$\alpha$ spatial direction is $e_\alpha=(c^a-c^b)/d_\alpha$.

For a Cartan variation, parallel transport each $Y_\alpha$ in $e_\alpha^\perp$. Its ambient derivative then has no root-normal component: its only component is longitudinal, equal to

$$
-e_\alpha\bigl(de_\alpha\cdot Y_\alpha\bigr).
$$

This defines the horizontal Cartan derivative used in (4). Since $|de_\alpha|\le C|dC|/d_\alpha$, its coefficient $C_\ell$ satisfies

$$
\|C_\ell\|\le C|Y|/s.
\tag{9}
$$

In these horizontal coordinates the exact orbit–slice differential has rows $(\mathrm{Cartan},\mathrm{normal},\mathrm{longitudinal})$ and columns $(dC,dY,w)$:

$$
M=
\begin{pmatrix}
I&0&B_Y\\
0&I&D_Y\\
C_\ell&0&K_C+K_Y
\end{pmatrix}.
\tag{10}
$$

Here $B_Y,D_Y,K_Y$ are the three projections of $[w,Y]$, so their norms are bounded by $C|Y|$. The root block of $K_C$ is $d_\alpha J_\alpha$, with $J_\alpha$ the fixed orthogonal quarter-turn in that real color plane.

Let $\xi_0,\xi_f,\xi_\ell$ be the orthogonal ambient gradient components. The first two transposed identities are exactly

$$
D_C^{\rm hor}f=\xi_0+C_\ell^*\xi_\ell,
\qquad \partial_Yf=\xi_f.
\tag{11}
$$

The remaining identity contains the complete color derivative or, in the physical realization, its gauge-spin expression. It is not used in the lower comparison. Cauchy–Schwarz in (11) gives

$$
|\xi_0|^2+|\xi_\ell|^2
\ge\frac{|D_C^{\rm hor}f|^2}{1+\|C_\ell\|^2}.
$$

Thus on $|Y|\le L\le c_0s$ the unflattened kinetic form satisfies

$$
T_X[f]\ge(1-CL^2/s^2)T_{C,j}^{\rm hor}[f]+T_{Y,j}[f].
\tag{12}
$$

In particular there is **no loss of fast kinetic energy** in this intrinsic horizontal version. A local derivative holding an arbitrary transverse frame fixed instead produces an additional normal connection term proportional to $Y\partial_Y$; retaining it inside $D_C^{\rm hor}$ is what gives (12).

The uniform normal neighborhood can be taken to have radius $c_0s$. One way to see the relevant curvature bound is to pair a normal vector $Y$ with a second gauge derivative. Invariance of the trace metric gives a bound by $C|Y||w|\|[v,C]\|$. Since $\|[w,C]\|\ge s|w|$, the second fundamental form has norm at most $C/s$. Mixed Cartan–gauge derivatives obey the same bound. Equivalently, the explicit matrix (10) is uniformly invertible on this tube. The labeled description is joined by the residual torus and Weyl identifications; it does not require a global eigenbasis.

## Exact density

Relative to flat Cartan measure, Euclidean normal-fiber measure, and the fixed color-orbit normalization, (10) gives

$$
j(C,Y)=\left|\det\bigl(K_C+K_Y-C_\ell B_Y\bigr)\right|,
\qquad
j_0(C)=j(C,0)=\prod_\alpha d_\alpha^2.
\tag{13}
$$

The matrix $K_Y$ has zero diagonal root blocks. Indeed, the bracket of two vectors in the same real root plane is Cartan, while a bracket between distinct root planes belongs to the remaining root plane when nonzero. Hence

$$
\operatorname{tr}(K_C^{-1}K_Y)=0.
$$

The term $C_\ell B_Y$ is quadratic in $Y$. Therefore

$$
j(C,Y)=j_0(C)\,[1+O(|Y|^2/s^2)]
\tag{14}
$$

uniformly for $|Y|\le c_0s$. In particular no linear fast-density term is discarded.

Write $\ell=\log j$. Rootwise differentiation of $d_\alpha$ and $e_\alpha$ gives

$$
\begin{aligned}
|D_C^{\rm hor}\ell|&\le C/s,
&|(D_C^{\rm hor})^2\ell|&\le C/s^2,\\
|\partial_Y\ell|&\le C|Y|/s^2,
&|\partial_Y^2\ell|&\le C/s^2.
\end{aligned}
\tag{15}
$$

There is no hidden factor $R/s$: in the root-longitudinal frame, $K_C=\operatorname{diag}(d_\alpha J_\alpha)$, its first Cartan derivative is bounded, and derivatives of its inverse cost successive powers of $s^{-1}$. The coefficients $K_Y,B_Y$ have first Cartan derivative $O(|Y|/s)$, while $C_\ell$ has derivative $O(|Y|/s^2)$.

The horizontal vector fields have zero divergence in flat Cartan and normal-fiber measure: their vertical coefficients are skew frame connections. Half-density conjugation of either derivative group therefore has the usual exact scalar correction

$$
\tfrac18|D\ell|^2+\tfrac14D^2\ell
$$

for the kinetic coefficient $1/2$. Applying this identity separately to the two terms in (12), whose coefficients are fixed numbers on the chosen support, yields

$$
\boxed{
T_X[u]\ge(1-CL^2/s^2)T_C^{\rm hor}[u]+T_Y[u]
-Cs^{-2}\|u\|^2.
}
\tag{16}
$$

These are covariant bundle identities. Local frames are unitary descriptions, not angular cutoffs. Alternatively, a fixed finite cover of the three root-direction spheres gives physical frame-cutoff derivatives $O(s^{-1})$ and adds only $Cs^{-2}$ after summation.

## Potential and oscillator

Let $\mathcal L_CY$ denote the linearized commutator tuple. Since $[C,C]=0$,

$$
V_4(C+Y)=\tfrac12\|\mathcal L_CY+[Y,Y]\|^2,
\qquad
V_0(C,Y)=\tfrac12\|\mathcal L_CY\|^2.
\tag{17}
$$

The root-perpendicular condition (2) gives

$$
V_0=\tfrac12\sum_\alpha d_\alpha^2|Y_\alpha|^2,
\qquad
\|\mathcal L_CY\|\ge c s|Y|.
\tag{18}
$$

The cubic term, including every root-triangle contribution, obeys

$$
\bigl|\langle\mathcal L_CY,[Y,Y]\rangle\bigr|
\le C|Y|^2\|\mathcal L_CY\|
\le C\frac{|Y|}{s}\|\mathcal L_CY\|^2.
$$

Thus, retaining the nonnegative quartic remainder,

$$
V_4(C+Y)\ge(1-CL/s)V_0(C,Y)
\qquad(|Y|\le L).
\tag{19}
$$

This estimate uses the full linearized norm and does not replace a long-root coefficient by the shortest separation inside a cubic monomial.

The Yukawa multiplier is linear:

$$
V_F(C+Y)=F_0(C)+F_Y,
\qquad \|F_Y\|\le C|Y|\le CL.
\tag{20}
$$

At the commuting base, the three root oscillators are independent and have the exact cancellation

$$
T_Y+V_0+F_0=\sum_\alpha d_\alpha N_\alpha,
\qquad
T_Y+V_0=\sum_\alpha d_\alpha(N_{b,\alpha}+8).
\tag{21}
$$

These are full-fiber identities; imposing the residual torus only restricts the permitted vectors. In particular,

$$
V_0\le T_Y+V_0
\le\sum_\alpha d_\alpha(N_\alpha+8).
$$

Combining (16), (19), and (20) proves the more general estimate

$$
\boxed{
\begin{aligned}
q_3[u]\ge{}&(1-CL^2/s^2)T_C^{\rm hor}[u]
+(1-CL/s)\langle u,H_f(C)u\rangle\\
&-C\left(\frac{RL}{s}+L+s^{-2}\right)\|u\|^2,
\qquad L\le c_0s.
\end{aligned}
}
\tag{22}
$$

The factor $RL/s$ is the explicit fast zero-point loss, since $\sum_\alpha d_\alpha\le CR$. Specializing $s\asymp R$ and $L=\delta R$ gives (4).

The proof starts on smooth physical Dirichlet vectors and extends by closure. At fixed $R,s,L$, the coordinates and positive density are smooth on the compact chart closure. A vector with zero trace on the fast boundary extends by zero to the full Euclidean normal fiber. This justifies the oscillator form identity (21). No oscillator spectral projection is applied to the physical domain in proving (22).

## Occupation consequence

Fix the regular shape (1) and a sufficiently small $\delta$. The coefficients of $T_C^{\rm hor}$ and $H_f$ in (4) are positive. Since $H_f\ge cRN$, dropping $T_C^{\rm hor}$ gives (5). Equations (6) follow by the spectral Markov inequality on the full-fiber zero extension. If that extension has only levels $N\ge M$, (7) follows from the same form comparison.

The occupation statement is independent of any angular representation argument. In particular, for $R=b^{2/3}$ and $M=b^\alpha$, $\alpha>0$, the exact high-occupation condition gives energy of order at least $b^{2/3+\alpha}$, whereas every energy-$O(R)$ vector has squared norm at most $C b^{-\alpha}$ in that spectral band.

Scalar multiplication by a fast cutoff does not preserve this occupation condition. Neither (6) nor (7) is transferred through such a multiplier without an additional estimate. The whole-tube comparison was deliberately established first.

## Shrinking fast strip

The whole-tube estimate can be supplemented by a sharper local comparison. Set

$$
L=R^{-1/4}.
\tag{23}
$$

Choose invariant real cutoffs $\theta_0^2+\theta_1^2=1$ with $\theta_0=1$ on $|Y|\le L$ and $\theta_0=0$ on $|Y|\ge2L$. In the Euclidean normal tube, $|Y|$ is the distance to the commuting manifold and has ambient gradient of norm one away from $Y=0$. Hence

$$
q_3[u]\ge q_3[\theta_0u]+q_3[\theta_1u]
-CL^{-2}\|u\|^2
=q_3[\theta_0u]+q_3[\theta_1u]-CR^{1/2}\|u\|^2.
\tag{24}
$$

On the inner strip, (22) gives

$$
\boxed{
\begin{aligned}
q_3[\theta_0u]\ge{}&(1-CR^{-5/2})T_C^{\rm hor}[\theta_0u]
+(1-CR^{-5/4})\langle\theta_0u,H_f\theta_0u\rangle\\
&-C(R^{-1/4}+R^{-2})\|\theta_0u\|^2.
\end{aligned}
}
\tag{25}
$$

On the outer strip, still inside the fixed small tube, (19) gives $V_4\ge cR^2|Y|^2$, while $\|V_F\|\le CR$. The ambient kinetic form is nonnegative, so

$$
q_3[\theta_1u]
\ge(cR^{3/2}-CR)\|\theta_1u\|^2.
\tag{26}
$$

Thus the excluded strip has energy much larger than $R$, and the IMS error is $o(R)$. For normalized $q_3[u]\le E_*R$, physical nonnegativity of each localized form also gives $\|\theta_1u\|^2=O_{E_*}(R^{-1/2})$. The cutoffs are invariant under rotations, color, and Weyl permutations. Equations (24)–(26) make no claim that they preserve an exact occupation band.

More generally $L=R^{-1/2+\kappa}$ works for $0<\kappa<3/2$: the relative potential loss is $O(R^{-3/2+\kappa})$, the Cartan metric loss is $O(R^{-3+2\kappa})$, the scalar error is $O(R^{-1/2+\kappa}+R^{-2})$, the outer potential scale is $R^{1+2\kappa}$, and the IMS cost is $R^{1-2\kappa}=o(R)$. The convenient range $0<\kappa<1/2$ makes the local scalar error tend to zero as well.

## Short root limitation

Equation (22) remains valid when only $d_\alpha\ge s$ is known. In a tube $|Y|\le\delta s$ it implies

$$
q_3\ge c sN-C\delta R-Cs^{-2}
\tag{27}
$$

after discarding the nonnegative Cartan form. Thus a genuinely high-occupation condition still excludes energy $O(R)$ whenever $sM/R\to\infty$.

A shrinking-strip localization with outer potential of order $R$ requires $L\gtrsim\sqrt R/s$. Its relative cubic loss is at least of order $\sqrt R/s^2$. Consequently this particular near-identity comparison needs $s\gg R^{1/4}$. For $R=b^{2/3}$ and $s\ge b^\beta$, the sufficient condition is $\beta>1/6$; the scalar and metric errors are then $o(R)$ and $o(1)$, respectively. This is a limitation of this short-root localization, not an absence theorem in the collision region. Under the regular shape assumption (1), no such short-root issue occurs.

## Principal occupation split

There is, however, a legitimate occupation decomposition of the **comparison form** after zero extension to the full normal fiber. Let

$$
P_M(C)=\mathbf1_{\{N(C)\le M\}},\qquad Q_M=1-P_M,
\tag{28}
$$

where $M\ge0$ is an integer. These projections preserve residual gauge equivariance, rotations, Weyl identifications, and canonical conjugation. They retain the Cartan support, but generally lose the physical fast support; only the full-fiber comparison form is applied to their images below.

The covariant operator derivative obeys

$$
\boxed{\|D_C^{\rm hor}P_M\|_{L^2_f\to L^2_f}
\le C(M+1)/s.}
\tag{29}
$$

To prove this, trivialize each root oscillator by its frequency dilation and transport its root direction. A Cartan derivative has coefficients bounded by $C/s$. The bosonic dilation generator is quadratic in creation and annihilation operators. Its commutator with $P_M$ connects only levels crossing the boundary $M$ by at most two, where its operator norm is bounded by $C(M+1)$. Frame rotations are also quadratic and satisfy the same bound; the normal connection already accounts for their occupation-preserving part. Changing the fast fermion polarization contributes a generator on the fixed finite Clifford module, with norm $C/s$ and occupation change at most two. Summing the finitely many root contributions proves (29), without a constant proportional to the dimension of the level-$M$ fiber.

For $0<\epsilon<1/2$, differentiating $P_Mu$ and $Q_Mu$, followed by Cauchy–Schwarz, gives

$$
\boxed{
T_C^{\rm hor}[u]\ge
(1-\epsilon)\left(T_C^{\rm hor}[P_Mu]+T_C^{\rm hor}[Q_Mu]\right)
-C\epsilon^{-1}\frac{(M+1)^2}{s^2}\|u\|^2.
}
\tag{30}
$$

The oscillator form splits exactly because $H_f$ commutes with $P_M$:

$$
\langle u,H_fu\rangle
=\langle P_Mu,H_fP_Mu\rangle
+\langle Q_Mu,H_fQ_Mu\rangle,
\qquad H_fQ_M\ge s(M+1)Q_M.
\tag{31}
$$

Equations (30)–(31) may be inserted into either (4) or (22). Under (1), the additional cost is $C\epsilon^{-1}(M+1)^2R^{-2}$, while the high band retains energy at least $cR(M+1)$ per unit squared norm. For fixed $M$ one may let $\epsilon\downarrow0$ with $R$ and keep this cost $o(R)$. The low band is a finite oscillator bundle in the correct physical symmetry subspace. This supplies a comparison with that bundle without claiming an identity for $H_3P_Mu$, an actual interacting spectral projection, or preservation of the original fast Dirichlet boundary by $P_M$.
