# Core quasimode and finite matching

Date: 2026-10-14. Status: a new quantitative connection between the actual fixed-type core quasimode construction and exact stationary matching. It proves reference amplification in a pole-free boundary chart and a small singular value after retaining a nearby interior spectral window in a physical trace norm. It does not put the quasimodes in the Hermitian matching kernel. An explicit nonnegative core–lead model shows that even small matching singular values and poles approaching the real axis need not produce a Hermitian crossing. The deduction awaits independent review.

Batch 033 continuation: [quantitative core propagation](polynomial-time-core-quasimode.md) strengthens the actual residual to $O(h^{1+\epsilon})$, while [conormal-adapted matching](conormal-adapted-core-matching.md) places the retained core vector directly in the exact radiation kernel. Its nonzero conservative conormal defect is still present; the no-crossing distinction in this note remains essential.

Batch 032 continuation: [narrow-window core conormal control](narrow-window-core-conormal.md) retains a shrinking scaled energy window and constructs actual normalized matching vectors with conservative and outgoing defects $o(h)$ and physical radiation $O(h^\infty)$. Their distance to the exact radiation kernel remains uncontrolled; the no-crossing example below still applies.

## Result

Use the fixed ordinary label and conjugation sign constructed in [stationary high-energy observation](stationary-high-energy-observation.md). In the exact core scaling, write

$$
P_h=E^{-1}H_3=-\frac{h^2}{2}\Delta+V_4+hV_F,
\qquad E=h^{-4/3}.
\tag{1}
$$

The equality in (1) includes the unitary coordinate dilation. There are normalized vectors supported in a fixed compact core, in that same fixed sector, with

$$
f_h=(P_h-1)u_h,\qquad \delta_h=\|f_h\|=o(h)
\tag{2}
$$

along a sequence. The compact-support refinement is justified below. All matrices in this note are constructed for the scaled form of $P_h$ at energy one. Their singular values must not be identified with those of an unnormalized physical-energy matrix through an energy-dependent change of coordinates.

Three conclusions follow.

* In the original boundary chart, away from an interior Dirichlet pole, $J_hu_h=0$ exactly. The entire quasimode is a forced response of the reference operator. Its compactly localized reference inverse has norm at least $\delta_h^{-1}$, which is $\omega(h^{-1})$. A small singular value of the reduced matching matrix does not follow.
* Retain instead every interior Dirichlet mode in $[1-w,1+w]$, for a fixed $0<w\le 1/2$. There is an exact finite matching chart, with a physical energy trace norm and a sufficiently large finite boundary cutoff, in which

    $$
    s_{\min}(M_h^{[w]})
    \le
    \frac{2\delta_h\left(2+\sqrt{2+w}/w\right)}
    {\sqrt{1-\delta_h^2/w^2}}=o(h).
    \tag{3}
    $$

    Its dimension may grow without a bound supplied here. The augmentation retains actual interior modes, including every pole in the window; it does not approximate their elimination.
* A small singular value of $A-iT^*T$ controls radiation of its approximate null vector, but an approximate Hermitian null vector additionally requires control of $\|T\|$. An exact zero or energy crossing of $A$ needs further information even then. The example below has no Hermitian zero anywhere in its open continuum, despite an approaching resonance and actual core-dominated quasimodes.

These statements locate two different places where core trapping can appear: in an eliminated reference response, or in a small singular value after that response is retained. Neither is an eigenvalue theorem.

## Compact cutoff

The earlier quasimode construction uses, for each fixed integer $n$, a symmetry-equivariant initial packet and its exact evolution for $|t|\le n$. The principal trajectories stay in a fixed compact neighborhood of the group-saturated core orbit. Choose a smooth invariant configuration cutoff $\chi$ equal to one on a slightly larger neighborhood, and use the same cutoff for the conjugate orbit if necessary.

For each fixed $n$, the local finite-time parametrix gives

$$
\begin{aligned}
(1-\chi)e^{-itP_h/h}v_{n,h}&=O_n(h^\infty),\\
[P_h,\chi]e^{-itP_h/h}v_{n,h}&=O_n(h^\infty),
\qquad |t|\le n,
\end{aligned}
\tag{4}
$$

in $L^2$. The second assertion uses derivative localization, not merely small $L^2$ mass outside the core. The commutator is $-h^2\nabla\chi\cdot\nabla-h^2(\Delta\chi)/2$, supported away from the propagated microsupport. The actual matrix term $hV_F$ enters finite-time transport and does not change this separation. Constants in (4) may depend on $n$; no uniform long-time estimate is used.

Multiply the time averages in the earlier construction by $\chi$. Their residual is the old averaged residual multiplied by $\chi$, plus the time average of the second expression in (4). Plancherel in the averaging energy bounds the integrated square of this additional residual by $O_n(h^N)$ for every $N$. The same holds for the lost norm. Include these two nonnegative errors in the norm-selection argument and choose $h_n$ after $n$. The selected, normalized, compactly supported averages still have residual $O(h_n/n)$. The small energy-center dilation used there preserves a common compact support. This proves (2) with a compact cutoff; it does not infer a commutator estimate from the weaker spatial mass statement alone.

The distant interface in the exact matching construction contains this support in its strict interior for all sufficiently small $h$. Hence both the trace and the conormal of $u_h$ vanish near that interface.

## Exact source decomposition

For the moment fix $h$, the energy $e$, the interface, and a finite matching chart. Suppress $h$. The chart may retain the exact interior pole space or any finite spectral space $Z$ of the interior Dirichlet operator. Put

$$
Ju=(P_L\operatorname{tr}_\Sigma u,\ P_Zu_{\rm int}),
\qquad
\mathscr D_0=\ker J\cap D(q_P),
\qquad
\mathscr H_0=(Z\text{ extended by zero})^\perp.
\tag{5}
$$

Let $P_0$ project onto $\mathscr H_0$, and let $P_0^{\rm ref}$ denote the self-adjoint operator defined by the restriction of the form to $\mathscr D_0$. The superscript distinguishes this operator from the orthogonal projection. Write

$$
R_0(z)=(P_0^{\rm ref}-z)^{-1}.
$$

Let $\Psi_zx$ be the exact Poisson reconstruction with $J\Psi_zx=x$, as in [matching kernel energy derivative](matching-kernel-energy-derivative.md). For $u\in D(P)$ and $f_z=(P-z)u$, subtract its variational equation from that of $\Psi_zJu$. The difference belongs to $\mathscr D_0$, so

$$
\boxed{
u=\Psi_zJu+R_0(z)P_0f_z,
\qquad
M(z)Ju=\Psi_{\bar z}^{\,*}f_z.
}
\tag{6}
$$

The second identity follows by testing against $\Psi_{\bar z}y$. Its pairing with $R_0(z)P_0f_z$ vanishes in the form $q_P-z\langle\cdot,\cdot\rangle$, by the adjoint homogeneous equation on $\mathscr D_0$. The remaining pairing is exactly the finite matching form. Thus (6) includes the source term; replacing it by $M(z)Ju=0$ discards the quasimode defect.

There is a direct real outgoing version, with no uniform limiting-absorption assertion. For compact forcing $s\in\mathscr H_0$, construct $R_0^+(e)s$ by the regular interior source inverse, the already constructed outgoing exterior source inverse, and the coercive high boundary block. Its low trace and $Z$ coordinate are zero. These same ingredients prove uniqueness and local boundedness at the fixed energy. An exact pole is excluded from the regular inverse by its retained $Z$ coordinate.

For a chosen finite-coordinate extension $e_y$ with $Je_y=y$, define the finite source map by

$$
\langle y,F_es\rangle
=\langle e_y,s\rangle
-\bigl(q_P(e_y,R_0^+(e)P_0s)
-e\langle e_y,R_0^+(e)P_0s\rangle\bigr).
\tag{7}
$$

Compact collar extensions suffice, so all pairings in (7) are local. Changing the extension by a vector in $\mathscr D_0$ leaves (7) unchanged. For compactly supported $u\in D(P)$,

$$
\boxed{
u=\Psi_e^+x+R_0^+(e)P_0f,
\qquad M_e^+x=F_ef,
\qquad x=Ju,\quad f=(P-e)u.
}
\tag{8}
$$

This follows by outgoing uniqueness, since the compactly supported $u$ satisfies the outgoing condition. The source map can also be written using the incoming dual Poisson solution, by the adjoint Green identity. Formula (7) is sufficient here and keeps its boundedness attached to the actual reference construction.

Fix a cutoff $\chi_K$ equal to one on the source support, and a compact cutoff $\chi_\Sigma$ equal to one on the whole interior and an interface collar. In a fixed orthonormal coordinate basis, retain all three constants

$$
K=\|\chi_\Sigma R_0^+(e)P_0\chi_K\|,
\qquad B=\|F_e\chi_K\|,
\qquad S=\|\chi_\Sigma\Psi_e^+\|.
\tag{9}
$$

The operators in (9) have finite norms at the fixed energy. No high-energy bound for them follows from their existence. If $\|u\|=1$ and $\|f\|=\delta$, (8) gives

$$
1\le S\|x\|+K\delta,
\qquad \|M_ex\|\le B\delta.
\tag{10}
$$

Consequently either $K\delta\ge1/2$, or $x\ne0$ and

$$
s_{\min}(M_e)
\le\frac{BS\delta}{1-K\delta}
\le2BS\delta.
\tag{11}
$$

This is a quantitative alternative with the reference inverse, source row, and reconstruction conditioning retained. Omitting either $K$ or $BS$ turns it into an invalid quasimode-to-matching inference.

## Interior pole and reference amplification

In the exact-pole chart, a compact core vector has

$$
Ju=(0,P_Zu).
\tag{12}
$$

If $e$ is not an interior Dirichlet eigenvalue, $Z=0$, so $x=0$. Equations (8) then become

$$
R_0^+(e)f=u,\qquad F_ef=0,
\qquad K\ge\delta^{-1}.
\tag{13}
$$

The zero finite coordinate is not an approximate nonzero vector in $\ker A_e$. In particular the approximate-null-vector alternative in (11) cannot apply in this chart. For the compact core sequence, (13) gives $hK\to\infty$ whenever its comparison energy is off an interior pole. At an exact pole, (10) instead retains the actual projection $P_Zu$ and all its conditioning. If this projection vanishes, (13) still applies.

There is also an unavoidable nearby interior spectral level. The compact vector lies in the interior Dirichlet operator domain, with the same residual. Its spectral theorem gives

$$
\operatorname{dist}\bigl(1,\sigma(P_{{\rm int},D})\bigr)
\le\delta_h.
\tag{14}
$$

Thus the regular interior inverse cannot be treated as a uniformly controlled component while its nearby poles are eliminated. Equation (14) by itself gives neither a full-system eigenvalue nor a lower bound on the projection onto a single interior eigenspace.

When a spectral space $Z$ is frozen over an energy chart, write $P_Z^D=P_{{\rm int},D}|_Z$. The correct augmented boundary matrix is

$$
\widehat M_Z(e)=
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(e)+\Lambda_{\rm ext}^+(e)&C_Z^*\\
C_Z&P_Z^D-e
\end{pmatrix}.
\tag{15}
$$

The bottom block retains every interior energy in $Z$. For a pole space at $e_0$, it is $(e_0-e)I$, not an identically zero block. Formula (15) follows from the same orthogonal regularization as the single-pole construction; retaining a larger finite spectral space does not change the differential matching problem.

## Spectral window augmentation

Here a small singular value really can be extracted, with an explicit choice of physical norm. Fix $0<w\le1/2$, set $e=1$, and retain

$$
Z=\mathbf1_{[1-w,1+w]}(P_{{\rm int},D})\mathscr H_{\rm int},
\qquad a=P_Zu,\quad v=(1-P_Z)u.
\tag{16}
$$

Both $a$ and $v$ are extended by zero to the exterior. The full physical form and its interior Dirichlet restriction are nonnegative. For $\delta<w$, the spectral theorem gives

$$
\begin{aligned}
\|a\|&\ge\sqrt{1-\delta^2/w^2},\\
\|v\|&\le\delta/w,\\
\|v\|_{\mathcal V}
&\le\frac{\sqrt{2+w}}{w}\delta,
\qquad \|z\|_{\mathcal V}^2=q_P[z]+\|z\|^2,\\
\|(P_Z^D-1)a\|&\le\delta.
\end{aligned}
\tag{17}
$$

For the third estimate, the relevant spectral multiplier is $\sqrt{\lambda+1}/|\lambda-1|$, whose supremum over $\lambda\ge0$, $|\lambda-1|\ge w$, is at most $\sqrt{2+w}/w$. The positivity used here is that of the full physical form and the Dirichlet form. No positivity of a free-boundary interior form is assumed.

Define the boundary norm

$$
\beta(b)=\inf\left\{
\|e_b\|_{\mathcal V}:\operatorname{tr}_\Sigma e_b=b,
\quad P_Z(e_b)_{\rm int}=0
\right\}.
\tag{18}
$$

The extensions in (18) are global physical form vectors. A minimizing extension exists by Hilbert-space projection. The norm is equivalent, at this fixed $h$ and interface, to the usual $H^{1/2}$ trace norm. It has a physical definition independent of a coordinate rescaling. No uniform equivalence to an unweighted boundary norm is claimed.

For such a minimizing $e_b$, Green's identity and $P_Ze_b=0$ give

$$
\begin{aligned}
\langle b,C_Z^*a\rangle
&=q_P(e_b,a)-\langle e_b,a\rangle\\
&=\langle e_b,f\rangle
-\bigl(q_P(e_b,v)-\langle e_b,v\rangle\bigr).
\end{aligned}
\tag{19}
$$

Cauchy–Schwarz in the physical form norm, followed by (17), yields

$$
\|C_Z^*a\|_{\beta^*}
\le\delta\left(1+\frac{\sqrt{2+w}}w\right).
\tag{20}
$$

Thus the raw augmented vector $(0,a)$ has defect

$$
\|\widehat M_Z(1)(0,a)\|_{\beta^*\oplus Z}
\le\delta\left(2+\frac{\sqrt{2+w}}w\right).
\tag{21}
$$

The conormal estimate (20) is not obtained by asserting that a small $L^2$ norm has a small normal derivative. It follows from the spectral graph estimate and the exact source identity (19), in the specified dual trace norm.

It remains to make the boundary reduction finite without losing control of (21). Let $R_\beta:\mathscr B\to\mathscr B^*$ be the Riesz map of $\mathscr B=(H^{1/2}(\Sigma),\beta)$. Represent (15) on $\mathscr B\oplus Z$ by

$$
\mathbf M_Z=
\begin{pmatrix}R_\beta^{-1}&0\\0&I_Z\end{pmatrix}
\widehat M_Z(1).
\tag{22}
$$

In this Hilbert-space representation,

$$
\mathbf M_Z=
\begin{pmatrix}I_{\mathscr B}&0\\0&0_Z\end{pmatrix}
+\mathcal K,
\qquad \mathcal K\ \text{compact}.
\tag{23}
$$

To verify (23), first omit the finite constraint $P_Ze_b=0$ in (18). Its trace Riesz map is the sum of the interior and exterior Dirichlet-to-Neumann maps at energy $-1$, since the minimizing extension solves $(P+1)e_b=0$ on either side. It has the same first-order principal symbol as the boundary block of (15). Restoring the constraint changes this map by a finite-rank smooth term. The difference between the two boundary maps therefore has order at most zero. After the order-one trace Riesz identification it is compact on $\mathscr B$, by compactness of the interface. The off-diagonal core maps have finite rank. This uses precisely the local ellipticity already used for the finite matching theorem; it adds no assertion about a uniform symbol bound as $h\to0$.

Choose a finite orthogonal projection $\Pi$ in $\mathscr B\oplus Z$, retaining all of $Z$, so large that for $Q=1-\Pi$

$$
\|Q\mathcal KQ\|\le\tfrac12,
\qquad \|\Pi\mathcal KQ\|\le\tfrac12.
\tag{24}
$$

Compactness permits this for each fixed $h$. The high block $D=Q\mathbf M_ZQ$ is invertible with $\|D^{-1}\|\le2$. Its exact Schur row map satisfies

$$
\mathfrak S=\Pi-\Pi\mathbf M_ZQD^{-1}Q,
\qquad \|\mathfrak S\|\le2.
\tag{25}
$$

The finite matrix $M^{[w]}=\mathfrak S\mathbf M_Z\Pi$ is an exact reduction, expressed in an orthonormal basis for the induced $\beta\oplus L^2(Z)$ norm. It retains the optical form $A^{[w]}-i(T^{[w]})^*T^{[w]}$. Since $(0,a)$ is retained, (17), (21), and (25) prove (3).

The construction can equally be used with a varying $w_h>\delta_h$. The bound is then $O(\delta_h/w_h)$, with the displayed denominator. For $w_h\asymp h$ it gives $o(1)$; for fixed $w$ it gives $o(h)$. The price is that both the number of retained interior modes and the boundary cutoff can depend on $h$. Comparing this matrix to a prescribed original chart requires the norm-conversion and elimination constants; (3) does not silently bound them.

The exact high lift has boundary correction of $\beta$ norm at most twice the right side of (21). The regular interior Poisson map on the complement of $Z$ is bounded from $\beta$ to $L^2$ by $1+\sqrt{2+w}/w$: apply the same spectral multiplier in (17) to the form residual of the minimizing extension. Hence, for fixed $w$, the reconstructed interior field of this retained vector differs from $u$ by $O_w(\delta)$. Its core norm tends to one. There is no corresponding global $L^2$ assertion for its outgoing exterior field.

## Exact Hermitian kernel alternative

The following finite-dimensional estimate applies to either chart, in its stated Hilbert norm. Suppose

$$
M=A-iT^*T,\qquad A=A^*,\qquad
\|x\|=1,\quad \|Mx\|\le\varepsilon.
\tag{26}
$$

The optical identity and the triangle inequality give

$$
\|Tx\|\le\sqrt\varepsilon,
\qquad
\|Ax\|\le\alpha,
\qquad \alpha=\varepsilon+\|T\|\sqrt\varepsilon.
\tag{27}
$$

Let $P_A$ project onto the exact kernel of $A$, and let $g>0$ be the smallest modulus of its nonzero eigenvalues. If $A$ is identically zero, take $P_A=I$ and omit the terms involving $g$. Otherwise

$$
\|(1-P_A)x\|\le\alpha/g.
\tag{28}
$$

Thus either $g\le\alpha$, exposing a nonzero Hermitian eigenvalue close to zero, or $P_Ax\ne0$. In the latter case its normalized exact-kernel vector satisfies

$$
\frac{\|TP_Ax\|}{\|P_Ax\|}
\le
\frac{\sqrt\varepsilon+\|T\|\alpha/g}
{\sqrt{1-(\alpha/g)^2}}.
\tag{29}
$$

If $\ker A=0$, the second alternative is impossible, and necessarily $g\le\alpha$. Formula (29), together with (11) or (3), is a precise route from a well-conditioned approximate matching null vector to observation on the actual Hermitian kernel. It records the gap and radiation norms required for that route. It gives no exact radiation-free vector merely because its right side is small along a sequence.

## No-crossing model

The failure to infer a Hermitian crossing persists in an exact nonnegative differential model, rather than only an arbitrarily assigned matrix. Fix $0<\kappa<1$ and $L\sqrt\kappa\ge1$. On $\mathbb C\oplus L^2(\mathbb R_+)$ take the closed form

$$
q_L(a,f)=|a|^2+L^2\|f'\|^2+\kappa\|f\|^2
+2\operatorname{Re}(\bar a f(0)),
\qquad D(q_L)=\mathbb C\oplus H^1(\mathbb R_+).
\tag{30}
$$

It is nonnegative because

$$
q_L(a,f)
=|a+f(0)|^2
+L^2\left\|f'+\frac{\sqrt\kappa}{L}f\right\|^2
+(L\sqrt\kappa-1)|f(0)|^2.
\tag{31}
$$

Its operator is

$$
H_L(a,f)=(a+f(0),-L^2f''+\kappa f),
\qquad L^2f'(0)=a.
\tag{32}
$$

Retain the core amplitude $a$ and lead boundary value $b=f(0)$. The outgoing lead solution is $b\exp(i\sqrt{z-\kappa}\,x/L)$, with the square root having positive imaginary part in the upper half-plane. The exact matching matrix is

$$
M_L(z)=
\begin{pmatrix}
1-z&1\\1&-iL\sqrt{z-\kappa}
\end{pmatrix}.
\tag{33}
$$

For every real $E>\kappa$,

$$
A_L(E)=\begin{pmatrix}1-E&1\\1&0\end{pmatrix},
\qquad \det A_L(E)=-1.
\tag{34}
$$

There is no Hermitian zero anywhere in the open continuum. Its gap is bounded below on every fixed compact interval of energies, independently of $L$. Nevertheless, with $k_0=\sqrt{1-\kappa}$,

$$
s_{\min}(M_L(1))
=\frac{\sqrt{L^2k_0^2+4}-Lk_0}{2}
\sim\frac1{Lk_0},
\qquad \|T_L(1)\|=\sqrt{Lk_0}.
\tag{35}
$$

The outgoing continuation has a pole solving $(z-1)\sqrt{z-\kappa}=-i/L$, namely

$$
z_L=1-\frac{i}{Lk_0}+\frac1{2L^2k_0^4}+O(L^{-3}).
\tag{36}
$$

The complex-energy norm identity is also exact:

$$
\frac{-\operatorname{Im}\langle(a,b),M_L(z)(a,b)\rangle}
{\operatorname{Im}z}
=|a|^2+\frac{L|b|^2}{2\operatorname{Im}\sqrt{z-\kappa}}
=\|(a,b e^{i\sqrt{z-\kappa}x/L})\|^2.
\tag{37}
$$

Thus the model respects the same passive sign and Poisson norm structure as exact matching. It also has actual normalized core-dominated stationary quasimodes:

$$
v_L=\frac{(1,-L^{-1}e^{-x/L})}{\sqrt{1+(2L)^{-1}}},
\qquad
\|(H_L-1)v_L\|^2
=\frac{L^{-2}+(2-\kappa)^2/(2L)}{1+(2L)^{-1}}.
\tag{38}
$$

They satisfy the exact domain condition in (32). Taking $L\gg h^{-2}$ would even make their residual $o(h)$ in an auxiliary parameter. This family is not BFSS and does not replace its fixed Hamiltonian. Its role is exact: quasimodes, a small matching singular value, passivity, and a pole approaching the real axis do not logically force a Hermitian crossing. The growing radiation norm in (35) is precisely the factor retained in (27).

The absence of a crossing also survives the physical trace normalization. With the core coordinate constrained to zero, (18) gives $\beta(b)^2=\gamma_L|b|^2$, where $\gamma_L=L\sqrt{\kappa+1}$. In the corresponding orthonormal coordinates,

$$
\widetilde M_L(E)=
\begin{pmatrix}
1-E&\gamma_L^{-1/2}\\
\gamma_L^{-1/2}&-iL\sqrt{E-\kappa}/\gamma_L
\end{pmatrix},
\qquad
\det\widetilde A_L(E)=-\gamma_L^{-1}\ne0.
\tag{39}
$$

Here $\|\widetilde T_L\|$ is uniformly bounded on a fixed compact energy interval above $\kappa$, and $s_{\min}(\widetilde M_L(1))\sim1/(Lk_0)$. The Hermitian gap at energy one now tends to zero as $\gamma_L^{-1/2}$, consistently with (27), but no eigenvalue crosses zero at any finite $L$. Thus controlling the radiation norm improves the approximate-kernel conclusion; it does not by itself turn that conclusion into spectral flow.

## Consequence for the high-energy problem

The actual BFSS core construction therefore has a definite stationary consequence, but the consequence depends on what the finite chart retains. The unaugmented, non-pole boundary chart necessarily hides it in a large reference inverse. Retaining a fixed scaled interior window exposes an approximate matching null vector with a physical normalization and a core reconstruction close to the original quasimode. That vector has small outgoing flux by (27), while its membership in, or controlled projection onto, the exact Hermitian kernel remains governed by (28)–(29).

In original units the residual is still $o(E^{1/4})$, not an absolute $o(1)$ residual for $H_3$. The scaled reference bound $\omega(h^{-1})$ corresponds to a physical inverse bound $\omega(E^{-1/4})$ after the factor $E^{-1}$ is restored. No unscaled blowup is asserted from that bound alone. The small singular value in (3), the possible near-real pole illustrated by the model, and an exact joint kernel $\ker A_E\cap\ker T_E$ are three distinct statements. Only the last gives the requested positive point spectrum.
