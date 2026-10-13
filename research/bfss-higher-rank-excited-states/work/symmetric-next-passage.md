# Symmetric next passage

Date: 2026-10-14. Status: an explicit nonzero bosonic input/output compression of the complete endpoint-renormalized next scalar-ray coefficient. All decorations of the specified dark source and the full Cartan module are retained. The deduction awaits independent review. This is not a packet, angular-projection, scattering, or point-spectrum conclusion. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Use the equal-spacing physical ray and canonical preparation of [the next-coefficient theorem](next-dark-passage-coefficient.md), with unit transverse bend $u$, nonzero bend velocity $\nu$, and no order-$h$ source correction. At the event the centers are $(-e,0,e)$ and the trace-zero velocity is $\nu(-u/3,2u/3,-u/3)$. The ray follows the actual incoming triangle Hamiltonian force. Write

$$
E=\eta_{13}=\theta_{11}-\theta_{33},\qquad
\zeta=\eta_{12}-\eta_{23}=\theta_{11}-2\theta_{22}+\theta_{33},
\qquad \mathcal S_u=E^t\gamma_u\zeta.
\tag{1}
$$

The Cartan multipliers in (1) remain operators. Let $P_{BB}$ select the two bosonic long-root factors, of dimension $64$, and retain the entire Cartan Clifford module. For the normalized dark inclusion $J$ and the complete coefficient $D_P$ defined below,

$$
\boxed{
P_{BB}D_PP_{BB}
=-\frac{i}{\sqrt8}\,I_{64}\otimes\mathcal S_u\ne0.
}
\tag{2}
$$

The right-hand $P_{BB}$ restricts the coefficient domain of $J$; it does **not** discard the two-short-fermion components of $JP_{BB}$. Equation (2) is a complete source/output compression, including $\dot B$, both internal $B$ terms, all terms of the fourth first-order jet, and the prescribed endpoint/source dressing. It is not an individual Hamiltonian entry.

The Cartan relations are

$$
\{E_\alpha,E_\beta\}=2\delta_{\alpha\beta},\qquad
\{\zeta_\alpha,\zeta_\beta\}=6\delta_{\alpha\beta},\qquad
\{E_\alpha,\zeta_\beta\}=0.
\tag{3}
$$

Consequently $-i\mathcal S_u/\sqrt8$ is Hermitian and nonzero. Its eigenvalues on the irreducible Cartan module are

$$
\boxed{
\sqrt{\frac32}(k-8),\qquad k=0,\ldots,16,
\quad\text{with multiplicity }\binom{16}{k}.
}
\tag{4}
$$

In particular, a unit Cartan vector can give coefficient magnitude $4\sqrt6$, for every unit bosonic polarization tensor. There is also a kernel, of Cartan dimension $\binom{16}{8}$; this compression does not supply a uniform positive lower bound on all sources.

## Convention

Put $S=\ker(\gamma^e+I)$, $S'=\ker(\gamma^e-I)$ and use subscripts $s,o$ for the projections onto $S,S'$. The plus splitting is $13\longrightarrow(12,23)$; the minus splitting is $31\longrightarrow(21,32)$, with the displayed short-edge orders. Both maps $K_\pm$ are even, and

$$
K_\pm^*K_\pm=\lambda I,\qquad \lambda=4,
\qquad
J=\frac1{\sqrt8}
\begin{pmatrix}K_+\widehat\otimes I\\-I\widehat\otimes K_-\end{pmatrix}.
\tag{5}
$$

All fast factors are graded, and fast odd operators precede Cartan odd operators. Thus an odd fast coefficient $M$ and an odd Cartan multiplier $\eta$ satisfy $(M\eta)^*=-M^*\eta$. No Cartan expectation value is substituted in taking an adjoint.

Use the canonical fixed-axis oscillator frame and off-resonant normal form of [the second-order vertex](second-order-crossing-vertex.md). Retain every neutral occupation at the crossing energy, including accidental degeneracies; no resonant denominator is inverted. With $C=(H_1)_{PT}$, $B=(H_2)_{PT}$ and the exact diagonal transports $i\dot U_j=G_jU_j$, $U_j(0)=I$, set

$$
q=U_P^*CU_T,\qquad H=Y_P=G_P(0),\qquad Y_T=G_T(0),
\qquad L=C'(0),\quad C_3=C'''(0),\quad G_1=\dot G_T(0),\quad G_2=\ddot G_T(0).
\tag{6}
$$

The even principal gap is $\delta(t)=\kappa t^2+O(t^4)$, $\kappa=-\nu^2$. The required coefficient is exactly

$$
D_P=\bigl(\dot B+iHB-iBY_T\bigr)(0)J
+\frac{i}{12\kappa}q^{(4)}(0)J.
\tag{7}
$$

The known equal-spacing internal moments $LY_T^nJ=0$ for $n=0,1,2,3$ reduce its fourth jet to

$$
\begin{aligned}
q^{(4)}(0)J={}&4iHC_3J-4iC_3Y_TJ
+12HLG_1J\\
&-8LG_1Y_TJ-4LY_TG_1J-4iLG_2J.
\end{aligned}
\tag{8}
$$

These accepted identities are [equations (27) and (30)](next-dark-passage-coefficient.md#fourth-jet) of the next-coefficient note. The calculation below evaluates their full bosonic compression.

## Derivative of the second coefficient

First,

$$
\boxed{P_{BB}\dot B(0)JP_{BB}=0.}
\tag{9}
$$

Here is a support and symmetry proof that includes the changing slow momentum. Near the planar ray, the source components selected by $JP_{BB}$ have either three bosons or one long boson and two short fermions. The target has two bosons. Hence both selected transitions change boson number by an odd integer and preserve fast fermion parity.

Write the first-order symbol as $H_1=A(c)+M(c,\xi)$, where $A$ is odd under boson parity and $M$ is even and homogeneous of degree one in the slow momentum. This separates the Yukawa, cubic-potential and momentum-independent Gauss cross terms from the oscillator connection and the slow Gauss cross term. In the bare second-order symbol, its momentum degrees zero and two have even boson parity, while degree one has odd boson parity. The odd-boson part of the canonical virtual correction consists of cross products of the forms $-ARM$ and $-MRA$, with the appropriate canonical reduced denominators. Each denominator preserves boson parity; this remains true for the symmetrized denominators away from exact degeneracy. The projected first Weyl correction of the off-cluster normal form vanishes in the constant occupation-label representation. Thus the selected complete second-order block is homogeneous and linear in $\xi$. Its possible one-Cartan terms are fast-fermion-odd and miss this compression. The surviving block acts identically on the Cartan module.

Ordering and density do not add a momentum-independent exception. In the exact fixed-axis slice write the constrained momentum as $\mathcal G=K_0+h(O+S+T\xi)$, with $K_0$ boson-odd, $O+S$ boson-even, and $T\xi$ boson-odd. Slow ordering or density conjugation can add an $h^2T_0$ term, but its contribution at order $h^2$ is paired with the odd $K_0$ and is boson-even. Fast ordering removes two boson factors. The root oscillator connection is quadratic and boson-even, so its square, divergence, and the analogous substitution in $T\xi$ also preserve this conclusion. The scalar density potential has no bosons. Finally, each nonresonant intermediate $q$ contributes the scalar denominator $\frac12\{(\lambda_q-\lambda_P)^{-1}+(\lambda_q-\lambda_T)^{-1}\}$; the common slow kinetic symbol cancels from these differences. This accounts for the force, ordering, and off-resonance terms relevant to (9).

Write the symmetric physical ray as

$$
c_1=-a(t)e-z(t)u/3,\quad
c_2=2z(t)u/3,\quad
c_3=a(t)e-z(t)u/3.
\tag{10}
$$

Here $a$ is even, $z$ is odd, $a(0)=1$, $z'(0)=\nu$, and $a'(0)=0$. The proper spatial rotation $R_e=\operatorname{diag}(1,-I_8)$ has spin lift $\gamma^e$. It sends $z$ and the transverse momentum to their negatives, while preserving axial momentum. The bosonic long-pair target has fast sign $+1$. Both selected triangle decorations have sign $-1$: three bosons give $(-1)^3$, while the two short fermion signs multiply to $+1$ and the bosonic long spectator gives $-1$. There is no root exchange or extra Koszul sign.

Consequently the selected block has the form

$$
B_{\rm sel}(t)=a'(t)M_a(a(t),z(t))+z'(t)M_z(a(t),z(t)),
\quad M_a(a,-z)=-M_a(a,z),\quad M_z(a,-z)=M_z(a,z).
\tag{11}
$$

It is even in $t$, which proves (9). Explicitly its derivative contains $a''(0)M_a(1,0)+\nu^2\partial_zM_z(1,0)=0$. The actual axial Hamiltonian force is retained in the first term; freezing the momentum is unnecessary.

## Internal sign

Let $q_{\pm,A}$ be the one-long-root Clifford generators and $Q_{\pm,A},R_{\pm,A}$ the collective and relative short-root generators. They obey

$$
Q_\pm K_\pm=K_\pm q_\pm,\qquad
K_\pm^*R_{\pm,A}K_\pm=0,\qquad
K_\pm^*R_{\pm,A}R_{\pm,B}K_\pm=\lambda\delta_{AB}I.
\tag{12}
$$

Use the same **global** Cartan differences $E,\zeta$ in both orientations. The event internal coefficients are

$$
\begin{aligned}
Y_{W,+}&=\frac i2(Q_+\cdot E_o+R_+\cdot\zeta_o),&
H_+&=\frac i2q_+\cdot E_o,\\
Y_{W,-}&=-\frac i2(Q_-\cdot E_s+R_-\cdot\zeta_s),&
H_-&=-\frac i2q_-\cdot E_s,
\end{aligned}
\qquad H=H_++H_-.
\tag{13}
$$

The minus signs follow from $\eta_{21}=-\eta_{12}$ and $\eta_{32}=-\eta_{23}$. For the first derivatives, the root direction and its Cartan difference both reverse. Their signs cancel. The actual one-root coefficient, including the fixed-slice Gauss-spin correction, is $Y_\rho'=-i q_\rho\cdot\gamma(n_\rho')\eta_{\rho,\mathrm{same}}/(2\sqrt{2r_\rho})$. At equal spacing it gives

$$
\begin{aligned}
G_{1,+}&=\frac{i\nu}{4}
\left(Q_+\cdot\gamma_u\zeta_s+R_+\cdot\gamma_uE_s\right),\\
G_{1,-}&=\frac{i\nu}{4}
\left(Q_-\cdot\gamma_u\zeta_o+R_-\cdot\gamma_uE_o\right).
\end{aligned}
\tag{14}
$$

The long-root first derivative is zero. Equation (14) uses the [actual noncollinear coefficient](short-sector-higher-coupling.md#noncollinear-coefficient), not the rotation of the raw Yukawa term alone.

Put

$$
V_\pm=\lambda^{-1}K_\pm^*G_{1,\pm}K_\pm,
\quad X=V_+-V_-=\frac{i\nu}{4}
\left(q_+\cdot\gamma_u\zeta_s-q_-\cdot\gamma_u\zeta_o\right),
\quad Z_\pm=Y_{W,\pm}K_\pm-K_\pm H_\pm.
\tag{15}
$$

With both spectator terms retained, the Clifford relations give

$$
[H,X]=\frac\nu4\mathcal S_u,
\qquad
\mathcal S_u=E_s^t\gamma_u\zeta_o+E_o^t\gamma_u\zeta_s.
\tag{16}
$$

Indeed the two same-orientation commutators use $\{q_A,q_B\}=2\delta_{AB}$. The cross-orientation commutators reduce to $\{E_o,\zeta_o\}=\{E_s,\zeta_s\}=0$. They were not discarded by assuming that the spectator generator commutes with an arbitrary first derivative.

The relative contractions are equally explicit:

$$
\begin{aligned}
T_+&:=K_+^*G_{1,+}Z_+=\frac{\lambda\nu}{8}E_s^t\gamma_u\zeta_o,\\
T_-&:=K_-^*G_{1,-}Z_-=-\frac{\lambda\nu}{8}E_o^t\gamma_u\zeta_s,
\qquad T_\pm^*=-T_\pm.
\end{aligned}
\tag{17}
$$

Only the two relative generators survive the compression (12). Moving a Cartan factor through the second fast generator supplies the grading sign in (17).

## Fourth jet

In the bosonic input/output compression, the $HC_3-C_3Y_T$ terms in (8) vanish: $C_3$ is fast-even and Cartan-free, while the event internal operator is fast-odd and Cartan-linear. The same parity removes $LG_2$. To justify the latter for the complete diagonal generator, choose the planar parallel root frame: the occupation-diagonal geometric connection vanishes along the curve, squeezing has zero fixed-occupation compression, and the remaining diagonal endomorphism is the Cartan-root coefficient. Its second derivative remains fast-odd and Cartan-linear. This is the parallel planar representation of the fixed-axis convention above.

For the unnormalized source $\psi=\sqrt8J$, the remaining terms of (8) combine to

$$
\begin{aligned}
P_{BB}q^{(4)}(0)\psi P_{BB}
&=8\nu\lambda[H,X]
-8\nu(T_+-T_-)-4\nu(T_+^*-T_-^*)\\
&=\frac{3\lambda\nu^2}{2}\mathcal S_u
=6\nu^2\mathcal S_u.
\end{aligned}
\tag{18}
$$

For example, the mixed words before combining are $LG_1Y_T\psi=\nu\{\lambda XH+T_+-T_-\}$ and $LY_TG_1\psi=\nu\{\lambda HX+T_+^*-T_-^*\}$, while $HLG_1\psi=\nu\lambda HX$. This records every ordering of the spectator and active terms. Dividing by $12\kappa=-12\nu^2$ gives

$$
\boxed{
P_{BB}\frac{i}{12\kappa}q^{(4)}(0)JP_{BB}
=-\frac{i}{2\sqrt8}\mathcal S_u.
}
\tag{19}
$$

## Second coefficient with internal transport

The [complete contact cancellation](complete-dark-contact-coefficient.md) supplies a useful exact identity on the full decorated coefficient domain:

$$
BJ=-iF'(0)
=-\frac{i}{6\kappa}C_3J-\frac1{2\kappa}LG_1J.
\tag{20}
$$

Thus the Cartan-linear part of $BJ$ is

$$
M=\frac{\lambda}{2\nu\sqrt8}X.
\tag{21}
$$

Using (20) incorporates the complete fermionic-spectator virtual branches already present in that contact theorem. It does not extend a tensor computed only with a bosonic spectator by assumption.

Define the full internal defect $\mathcal Z=Y_TJ-JH$. Then

$$
BY_TJ=(BJ)H+B\mathcal Z,
\qquad
P_{BB}(iHB-iBY_T)JP_{BB}
=P_{BB}\left(i[H,M]-iB\mathcal Z\right)P_{BB}.
\tag{22}
$$

The Cartan-free term of (20) misses this compression after one internal Yukawa action. On a bosonic coefficient, each summand of $\mathcal Z$ has a bosonic opposite long spectator. Its contribution is therefore covered by the full one-orientation tensor in [the next-coefficient note](next-dark-passage-coefficient.md#cartan-linear-tensor). For completeness, that splitting tensor $Q_+$ is

$$
\begin{aligned}
(Q_{+,BF}w)_i
&=\frac1{\sqrt2}\left[
\frac32w_i\eta_{23,s}
+\frac14(\gamma_w\gamma_i)|_S\eta_{12,s}
-\frac18(\gamma_i\gamma_w)|_S E_s\right],\\
(Q_{+,FB}w)_j
&=\frac1{\sqrt2}\left[
-\frac32w_j\eta_{12,s}
-\frac14(\gamma_w\gamma_j)|_S\eta_{23,s}
+\frac18(\gamma_j\gamma_w)|_S E_s\right].
\end{aligned}
\tag{23}
$$

It includes the direct orbital-spin term and both virtual Cartan-root/three-root Yukawa orderings. Its bosonic defect contraction is

$$
P_BQ_+^*Z_+P_B=I_B E_s^t\gamma_u\zeta_o.
\tag{24}
$$

One can obtain (24) directly from $P_BQ_+^*R_{+,A}K_+P_B=-2iI_B(E_s^t\gamma_u)_A$ and $Z_+=(i/2)R_+K_+\cdot\zeta_o$. The adjoint uses the grading convention following (5).

The reversed orientation is essential. Choose $f\perp e,u$. The exact complex-linear unitary symmetry with spatial reflection $S_f=I-2ff^t$, color transpose, and spinor map $g=\gamma_f$ exchanges the two orientations and fixes the planar ray. In (23), every spin matrix has zero or two gamma factors. Since $g\gamma_w\gamma_i g=\gamma_{S_fw}\gamma_{S_fe_i}$, covariance gives **the same tensor sign** in the opposite chirality with the same global Cartan differences. This statement applies to the complete direct-plus-virtual tensor: the canonical off-resonant inverse is equivariant. Restoring factor order has no extra sign here because the long spectator is bosonic.

By contrast, the internal coefficient has the minus sign in (13), equivalently the one-gamma identity $g\gamma_u g=-\gamma_u$. Therefore

$$
P_BQ_-^*Z_-P_B=-I_B E_o^t\gamma_u\zeta_s,
\qquad
P_{BB}B\mathcal ZP_{BB}=\frac1{\sqrt8}\mathcal S_u.
\tag{25}
$$

The sign of the reversed $Q$ tensor must not be inferred by only replacing $\eta_{12},\eta_{23}$ by their negatives. Its color and gamma changes are part of the same physical symmetry. Equations (23)–(25) synchronize them.

Now (16), (21), and (25) yield the full contribution

$$
\boxed{
P_{BB}(iHB-iBY_T)JP_{BB}
=\frac{i}{2\sqrt8}\mathcal S_u
-\frac{i}{\sqrt8}\mathcal S_u
=-\frac{i}{2\sqrt8}\mathcal S_u.
}
\tag{26}
$$

Combining (9), (19), and (26) proves (2). In particular, the source-transport commutator and part of the fourth jet cancel, but the complete defect contraction (25) survives. No isolated second-order entry has been identified with the passage coefficient.

## Nonzero coefficient

Set $x_\alpha=E_\alpha$ and $y_\alpha=(\gamma_u\zeta)_\alpha/\sqrt3$. Equation (3) and $\gamma_u^t\gamma_u=I$ make these thirty-two operators an orthonormal Clifford system. The sixteen Hermitian involutions

$$
K_\alpha=i x_\alpha y_\alpha,\qquad
K_\alpha^2=I,\qquad [K_\alpha,K_\beta]=0
\tag{27}
$$

have all joint sign patterns in the irreducible Cartan module. Since $i\mathcal S_u=\sqrt3\sum_\alpha K_\alpha$, counting the negative signs proves (4). An explicit normalized witness is the Cartan Fock vacuum for the annihilators $a_\alpha=(x_\alpha-i y_\alpha)/2$: take $a_\alpha\sigma=0$ for every $\alpha$ and $\|\sigma\|=1$. The CAR give $K_\alpha=1-2a_\alpha^*a_\alpha$, so this is the common $+1$ eigenvector, uniquely specified up to phase. For any unit $w_+\otimes w_-$ in the bosonic long-pair fiber, put $c=w_+\otimes w_-\otimes\sigma$. Then

$$
P_{BB}D_Pc=-4\sqrt6\,c,
\qquad \|P_{BB}D_Pc\|^2=96.
\tag{28}
$$

This is an explicit nonzero entire bosonic polarization sector for the chosen Cartan state. The physical transpose-reflection symmetry sends $\mathcal S_u$ to $-\mathcal S_u$, so (2) also has the required anticommutation with that symmetry.

## Passage and scope

The preparation is the one in the next-coefficient theorem: after the canonical off-resonant frame, restore the exact within-block transport $U(-\rho)$ and the first divided dark-column dressing $T_h(-\rho)$, then prepare $D_\Lambda(-\rho,0)Jc$. The extraction includes $T_h(\rho)^*U(\rho)^*$, and $\rho=h^{1/4}$. The order-$h$ source correction is zero in this convention. With $c_1=3^{1/6}\Gamma(2/3)$, (2) gives the selected dressed amplitude

$$
h^{5/3}c_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}
\left(-\frac{i}{\sqrt8}\mathcal S_u\right)c
+O(h^{7/4})\|c\|.
\tag{29}
$$

For the unit source in (28), the selected bosonic target probability is

$$
96c_1^2|\nu|^{-8/3}h^{10/3}+O(h^{41/12}).
\tag{30}
$$

The endpoint factors and the canonical zero source correction are part of (29). Changing the physical order-$h$ source adds $\dot A_{PT}(0)\eta_{\rm prep}$ and can cancel this slope, as established in the next-coefficient theorem; changing only its representation requires the compensating source transformation. The bare sharp-interval amplitude also contains larger endpoint terms and is not (29).

Only the full $BB\to BB$ compression has been evaluated here. Other output decorations and the action on fermionic long-pair coefficient inputs remain uncomputed. Spatial wavepacket jets, normalized physical angular projection, and propagation to an escaping channel remain separate. The assertion of unbounded positive point spectrum for every fixed $N\ge3$ remains unresolved.

The subsequent [angular selection calculation](extremal-angular-selection.md) explains the extremal $(6,6,6,0)$ negative-sign zero at every order, but also exhibits adjacent-row $(5,5,5,0)$ coefficients of magnitude $\sqrt6$ in both signs. The [binary exit analysis](binary-crossing-exit.md) retains an exact child through internal collapse and records the remaining actual Hamiltonian comparison needed for radiation.
