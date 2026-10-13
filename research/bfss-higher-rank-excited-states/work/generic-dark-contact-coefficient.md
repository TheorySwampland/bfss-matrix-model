# Generic dark contact coefficient

Date: 2026-10-14. Status: a coefficient-level extension of the complete dark-contact cancellation to every regular collinear spacing and every trace-zero, zero-angular-momentum initial velocity with nonzero physical bend. The proof retains the full slow-momentum charge, moving source inclusion, spatial Moyal term, and canonical endpoint convention. Its new ingredients are scaling all initial velocities together and an exact unitary transpose–reflection symmetry. This is a local scalar-ray result, not a packet, radiation, or point-spectrum theorem; the deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

Put $s=a+b$ and $D=a^2+ab+b^2$, with $a,b>0$. At the contact take centers $(-ae,0,be)$ and subtract their common center. Let $\eta\perp e$ be a real unit vector. Write the physical bend velocity as $\nu\eta$, with $\nu\ne0$, and let $\dot a,\dot b$ be arbitrary real axial rates. The complete trace-zero, zero-angular-momentum velocity is

$$
\begin{aligned}
\xi_1&=-\frac{2\dot a+\dot b}{3}e-\frac{bs\nu}{2D}\eta,\\
\xi_2&=\frac{\dot a-\dot b}{3}e+\frac{s^2\nu}{2D}\eta,\\
\xi_3&=\frac{\dot a+2\dot b}{3}e-\frac{as\nu}{2D}\eta.
\end{aligned}
\tag{1}
$$

Follow the actual incoming triangle principal Hamiltonian trajectory, including its force and evolving momentum. In an instantaneous endpoint-axis description, its initial angular velocity is

$$
\boxed{\dot e=\omega\eta,\qquad \omega=\frac{(b-a)\nu}{2D}.}
\tag{2}
$$

Thus a middle-only transverse displacement with fixed endpoints represents zero angular momentum only at equal spacing. Axial rates do not alter (2). The principal distance potential preserves the plane $\operatorname{span}(e,\eta)$, so the complete trajectory is planar while it remains in the regular neighborhood.

Let $K_{\pm,\eta}$ be the actual decorated splitting derivatives and set

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad
J_\eta C=\frac1{\sqrt{2\lambda}}
\bigl((K_{+,\eta}\widehat\otimes I)C,
 -(I\widehat\otimes K_{-,\eta})C\bigr).
\tag{3}
$$

Then $J_\eta^*J_\eta=I$. Its domain is the full long-pair space $U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C$, with $256$ fast coefficients and the complete Cartan Clifford module. Use the canonical regular occupation frame, off-resonant dressing, internal transport, and divided-coupling endpoint convention of [the complete equal-spacing calculation](complete-dark-contact-coefficient.md). Any additional occupation resonant at the chosen spacing is retained in the local cluster rather than inverted through a zero denominator.

For the invariant order-$h^{4/3}$ scalar-ray coefficient,

$$
\boxed{\mathcal R_PJ_\eta=0}
\tag{4}
$$

for every choice in (1). The conclusion includes unequal spacing, axial expansion or contraction, and aspect-ratio drift. It does not extend the packet theorem to these geometries by itself.

## Contact geometry

With the endpoint axis used only to describe the geometry, write the middle displacement as $z\eta$. Then

$$
\delta=\lambda_P-\lambda_T
=s-\sqrt{a^2+z^2}-\sqrt{b^2+z^2}
=-\frac{s}{2ab}z^2+O(z^4).
\tag{5}
$$

Consequently $\delta=d\delta=0$ at the contact and

$$
\kappa=-\frac{s\nu^2}{2ab}\ne0
\quad\text{in}\quad \delta(\gamma(t))=\kappa t^2+O(t^3).
\tag{6}
$$

The slow kinetic energy at (1) is

$$
\frac12\sum_i|\xi_i|^2
=\frac{\dot a^2+\dot a\dot b+\dot b^2}{3}
+\frac{s^2\nu^2}{4D}.
\tag{7}
$$

The physical bend in (1) is the transverse component of
$\xi_2-(b/s)\xi_1-(a/s)\xi_3$; that expression also has axial component $(b\dot a-a\dot b)e/s$. No axial part is silently included in $\nu\eta$.

## Full charge identity

Write $C=(H_1)_{PT}$, $B=(H_2)_{PT}$, $a_1=(q_1)_{PT}$, and $G_j=(H_1)_{jj}$ in the same canonical Weyl frame. The leading charge is

$$
q_{0,v}=E_v+\sum_{A,i}\theta_C^A(\gamma^iv)\xi_i^A.
\tag{8}
$$

The actual generic splitting intertwines the weighted fast charges. Since $J_\eta$ is even and Cartan-independent, it also intertwines the complete slow term:

$$
q_{0,T}(0)J_\eta=J_\eta q_{0,P}(0).
\tag{9}
$$

On the long pair, the sixteen fast charges generate an irreducible complex $\mathrm{Cl}_{16}$ on its $256$ fast coefficients. Their common scale is $\sqrt{2s}$. For a unit spinor parameter the full square is $2s$ plus (7), rather than the fast energy alone.

Let $i\dot U_j=G_j(\gamma(t))U_j$, $U_j(0)=I$, and retain the moving inclusion $I(t)=U_T(t)J_\eta$. The diagonal Ward identity

$$
[G_j,q_{0,j}]-iX_{\lambda_j}q_{0,j}=0
\tag{10}
$$

gives $q_{0,T}(\gamma(t))I(t)=I(t)q_D$, where $q_D=q_{0,P}(0)$. On the incoming trajectory the transported target charge has derivative $(X_{\lambda_T}-X_{\lambda_P})q_{0,P}$, which vanishes at the contact by $d\delta=0$.

Divide only the dark column:

$$
\widehat F(t)=\frac{U_P(t)^*C(\gamma(t))I(t)}{\delta(\gamma(t))},
\qquad
\mathcal R_PJ_\eta=\widehat F'(0)-iB(0)J_\eta.
\tag{11}
$$

The same two orders of the exact charge commutator as in [the complete contact Ward calculation](complete-dark-contact-coefficient.md#contact-ward-identity) give

$$
\begin{aligned}
q_{0,P}C-Cq_{0,T}&=\delta a_1,\\
[q_D,\widehat F'(0)]
&=(X_{\lambda_T}a_1+iG_Pa_1-ia_1G_T)(0)J_\eta,\\
[q_D,\mathcal R_PJ_\eta]&=-i\mathscr M J_\eta,\\
\mathscr M&=\frac1{2i}
\bigl(\{H_1,q_0\}-\{q_0,H_1\}\bigr)_{PT}.
\end{aligned}
\tag{12}
$$

The term $-ia_1G_T$ is the source-inclusion derivative. It remains present with axial drift and the nonzero rotation (2).

The generic all-bend Gram relation is

$$
K_{\pm,v}^*K_{\pm,\eta}=\lambda(v\cdot\eta)I.
\tag{13}
$$

It implies $(\partial_cC)J_\eta=0$ in every transverse bend direction. All derivatives tangent to the collinear locus vanish because $C$ vanishes on that locus. Together these give darkness in every center direction, including common-axis rotation. The first-order interoccupation symbol is momentum-independent: all momentum-dependent and oscillator-connection terms lack the required three-root occupation change. Therefore $\mathscr M J_\eta$ is a sum of first derivatives of $C$ times common Cartan multipliers and is zero. In the convention $\{u,v\}=u_\xi v_c-u_c v_\xi$,

$$
-i\mathscr M J_\eta
=\frac12\sum_\mu
\bigl[C_{c_\mu}(q_{0,T})_{\xi_\mu}
+(q_{0,P})_{\xi_\mu}C_{c_\mu}\bigr]J_\eta=0.
\tag{14}
$$

Thus the complete generic transport identity is homogeneous:

$$
\boxed{[q_D,\mathcal R_PJ_\eta]=0.}
\tag{15}
$$

The endpoint generator $S_{PT}J_\eta=-\widehat F$ also gives $(\widehat q_1+[\widehat q_0,S])_{PT}J_\eta=0$. Because $\delta=d\delta=0$, this endpoint change preserves the first spatial jet used in (14). Equation (15) is consequently in the same dressed measurement convention as (11).

## Velocity support

Fix $a,b,\eta$ and one velocity (1), then multiply **all** its components by $\tau$: the bend, common-axis rotation, and both axial rates. Use $\tau\ne0$ to keep a quadratic contact. The initial force is not scaled; each trajectory is the actual Hamiltonian trajectory with that scaled initial velocity. The assertion needed below is

$$
\boxed{\mathcal R_P(\tau)J_\eta=\tau A+N,
\qquad N=\sum_mN_m\theta_C^m,}
\tag{16}
$$

where $A$ is fast-even and Cartan-independent, each $N_m$ is fast-odd, and these matrices are independent of $\tau$. Scaling only the bend while freezing axial rates would obscure this simple dependence.

First record the spatial second jet in the canonical equivariant fixed-$e$ oscillator frame:

$$
\boxed{d_cC\,J_\eta=0,\qquad D_c^2C[v,w]J_\eta=0.}
\tag{17}
$$

For two transverse directions the stronger identity $D_\perp^2C=0$ holds before applying $J_\eta$. Indeed, simultaneously invert all transverse center displacements by the proper rotation $\operatorname{diag}(-I_8,1)$, with spin lift $\gamma(e)$. The positive bosonic normalization and minimal root spin frames are equivariant. Their reference actions on the splitting spaces are

$$
R_{U_+}=-I,\quad R_{U_-}=-P_F,
\qquad R_{W_+}=I,\quad R_{W_-}=P_F.
$$

Both splitting vertices are fast-even, so each satisfies $V_\pm(-Z)=-V_\pm(Z)$ for the complete transverse displacement $Z$. This includes common-axis-rotation times physical-bend derivatives. Axial–axial derivatives vanish on the collinear locus. For axial–bend derivatives the exact [aspect-ratio vertex identity](aspect-ratio-vertex.md) gives, for $\ell=a,b$,

$$
(\partial_\ell K_{\pm,v}^*)K_{\pm,\eta}
=\tfrac12(\partial_\ell\lambda)(v\cdot\eta)I.
\tag{18}
$$

The two orientations cancel in (3), proving (17). An arbitrary position-dependent block gauge can change the displayed Hessian; the indicated equivariant frame and its exact leading identification are part of this calculation.

Along the ray put $L=\dot C(0)$. It is $\tau\nu$ times the bend derivative. The actual [generic long-pair moment identity](factorized-crossing-channel.md#long-pair-moment) is

$$
LJ_\eta=LY_TJ_\eta=LY_T^2J_\eta=0.
\tag{19}
$$

At the collinear event the complete diagonal generator is $G_j(0)=Y_j$. In planar horizontal root frames its derivative has the form

$$
\dot G_j(0)=\tau Z_j,
\tag{20}
$$

where $Z_j$ is fast-odd and has exactly one Cartan Clifford generator. This does not assert that the derivative is obtained by rotating the raw Yukawa multiplier alone. In a fixed slice the derivative of the Gauss term $K_0\times\text{Cartan-root spin}$ must also be included; it has the same support in (20).

To see why no momentum-quadratic internal term is missing from (20), the derivative of the orbital–slow cross term at the collinear event is a same-root symmetric $tp$ squeeze, with zero occupation-diagonal compression. The spin-frame derivative is off-chiral, and oscillator-frequency derivatives are pair creation or annihilation; their occupation-diagonal compressions vanish. Planar horizontal frames have no residual transverse rotation connection. Cubic three-root terms cannot preserve a fixed occupation, while density supplies no subprincipal multiplier. Finally $\partial_\xi G_j=0$ at the event, so the unscaled Hamiltonian force does not add a velocity-independent term to (20).

Let $q(t)=U_P(t)^*C(\gamma(t))U_T(t)$. Equations (17) and (19) give $q''(0)J_\eta=0$. The exact third derivative reduces to

$$
q'''(0)J_\eta
=\bigl[C'''(0)-3iC''(0)Y_T-3iL\dot G_T(0)\bigr]J_\eta.
\tag{21}
$$

The terms containing two event Yukawa generators have vanished by (19), not by a fast-parity assumption about their product. The remaining terms involving $G_P$, $\dot G_P$, or $C''J_\eta$ vanish by (17) and (19).

The raw third derivative is

$$
C'''(0)J_\eta
=\bigl(D^3C[\tau\xi,\tau\xi,\tau\xi]
+3D^2C[\tau\xi,\dot\xi(0)]
+dC[\ddot\xi(0)]\bigr)J_\eta.
\tag{22}
$$

The last two terms vanish by (17). Thus no force-induced $\tau^{-1}$ term survives division by $\kappa(\tau)=\tau^2\kappa(1)$. Also $\dot\xi(0)$ is axial, so $dC[\dot\xi(0)]=0$ as a full matrix, and $C''(0)$ scales as $\tau^2$. The first term in (21), divided by $6\kappa$, is therefore $\tau$ times a fast-even Cartan-free map. Its other two terms are independent of $\tau$ after division and are fast-odd with one Cartan generator. Explicitly, $q(0)J_\eta=q'(0)J_\eta=q''(0)J_\eta=0$ gives $\widehat F'(0)=q'''(0)J_\eta/(6\kappa)$. The cubic gap coefficient makes no contribution; this is why unscaled acceleration cannot reappear through a denominator derivative.

For the actual second coefficient $B$, the triangle-to-pair transition changes total fast excitation number by an odd integer. At the collinear event the Gauss momentum of order $h$ has an orbital part of fast degree two, a slow part of degree one and linear in $\tau$, a two-fast-fermion spin part of degree two, and a Cartan-root-spin part of fast degree one and Cartan degree one. Its square can therefore contribute only

| Contribution | Velocity degree | Cartan degree | Fast parity |
| --- | ---: | ---: | --- |
| Orbital or two-fast spin paired with slow momentum | 1 | 0 | Even |
| Orbital or two-fast spin paired with Cartan-root spin | 0 | 1 | Odd |

Two slow factors and two Cartan-root factors have even fast degree and cannot make this occupation change. Quartic potential, density, and ordering terms have even degree or insufficient root support.

The virtual coefficient $-PH_1R H_1P$ obeys the same restriction. At the event, its factors are Cartan-root Yukawa of fast degree two and Cartan degree one, three-root Yukawa of fast degree three and Cartan degree zero, and rootwise quadratic connection or squeezing terms linear in $\tau$. Only three-root Yukawa paired with one of the other two classes has odd fast degree. This includes the long-root rotation required by (2), as well as possible axial squeezing. The projected first Moyal correction of the canonical off-resonant normal form is zero in the constant occupation-label representation: a strictly off-cluster generator and a block-diagonal derivative of $H_0$ still have zero cluster compression. These counts require no equal-spacing identity and establish (16) for the complete coefficient.

## Clifford closure

For each of the sixteen spinor parameters, at the scaled contact write

$$
q_{D,\alpha}(\tau)=F_\alpha+\tau S_\alpha,
\tag{23}
$$

where $F_\alpha$ acts on the irreducible fast $\mathrm{Cl}_{16}$ module and $S_\alpha$ is a Cartan-odd multiplier. Substitute (16) into (15). This is a polynomial identity for every nonzero real $\tau$. Its constant coefficient gives

$$
[N,F_\alpha]=-
\sum_m\{N_m,F_\alpha\}\theta_C^m=0.
\tag{24}
$$

The common anticommutant of an irreducible even-dimensional complex Clifford module is the span of fast chirality, equivalently total fast fermion parity. That operator is fast-even, whereas every $N_m$ is fast-odd. Hence $N=0$. The next coefficient gives $[A,F_\alpha]=0$, so

$$
\boxed{\mathcal R_P(\tau)J_\eta=\tau\alpha I.}
\tag{25}
$$

This uses the complete Cartan momentum in (23). It does not discard Cartan generators before forming the Ward identity, and it invokes no crossing theorem at $\tau=0$.

## Physical symmetry

Choose a unit $f\perp\operatorname{span}(e,\eta)$ and put $S_f=I-2ff^t$, $g=\gamma(f)$. There is an exact **unitary**, complex-linear symmetry of the unreduced Hamiltonian acting by

$$
\mathcal T:X_i\longmapsto(S_f)_{ij}X_j^t,
\qquad P_i\longmapsto(S_f)_{ij}P_j^t,
\qquad\theta\longmapsto g\theta^t.
\tag{26}
$$

Here transpose acts on the color matrix, not on products of fermionic operators or on complex scalar coefficients. To construct its physical lift, let $\varkappa(A)=-A^t$ be the canonical orthogonal color Lie algebra automorphism. The proper spatial rotation $R_f=-S_f$ fixes $f$ and reverses $f^\perp$; it is a simultaneous $\pi$ rotation in four orthogonal planes. Choose its Spin$(9)$ lift with spinor matrix $-g$. Composing this lift with $\varkappa$ gives (26). With the opposite spin lift $+g$, compose additionally with total fermion parity. The Gauss constraint is covariant, $\mathcal T\mathcal G(a)\mathcal T^{-1}=\mathcal G(-a^t)$, so the unitary preserves the physical Hilbert space.

For a direct Hamiltonian check, write $\mathfrak t A=A^t$. On adjoint color components,

$$
\mathfrak t^t\operatorname{ad}(\mathfrak t X)\mathfrak t
=-\operatorname{ad}(X),
\qquad
g^t\gamma_i g=-(S_f)_{ij}\gamma_j.
\tag{27}
$$

The two minus signs cancel in the Yukawa multiplier. The kinetic and quartic terms are orthogonally invariant. This computation performs no reordering of odd operators and therefore has no additional fermionic-transpose sign. The orthogonal transformation of the real Clifford generators has determinant $+1$: on each unoriented root it is $\operatorname{diag}(g,-g)$, and on each Cartan spinor it is $g$, with $\det g=(-1)^8=1$. Its Clifford implementer is even.

The ray in (1) and its Hamiltonian force remain in the $e,\eta$ plane, which $S_f$ fixes pointwise. Thus (26) fixes the complete slow phase-space ray for every $\tau$. It preserves the leading occupation cluster, including any extra resonant occupations, and the canonical off-cluster inverse and endpoint construction can be chosen equivariantly. The resulting contact coefficient consequently obeys

$$
\mathcal T_P\mathcal R_P=\mathcal R_P\mathcal T_T.
\tag{28}
$$

It remains to determine how the actual dark inclusion transforms. Write $j_\pm:U_\pm\to U_\mp$ for the one-quantum maps induced by

$$
B_{ab}^\dagger(w)\longmapsto B_{ba}^\dagger(S_fw),
\qquad
F_{ab}^\dagger(\chi)\longmapsto F_{ba}^\dagger(g\chi).
\tag{29}
$$

Because $g\gamma(e)=-\gamma(e)g$, the required spinor chiralities exchange. These maps are nevertheless even in fermion parity: bosons map to bosons and fermions to fermions. The short-root maps $j_{W,\pm}$ retain the canonical short-edge order. Covariance of the actual first splitting derivative gives

$$
j_{W,+}K_{+,\eta}=K_{-,\eta}j_+,
\qquad
j_{W,-}K_{-,\eta}=K_{+,\eta}j_-.
\tag{30}
$$

The sign is positive. In the explicit vertex, the bosonic tensor is orthogonally covariant and each fermionic two-gamma factor satisfies $g\gamma(\eta)\gamma(w)g=\gamma(\eta)\gamma(S_fw)$, since $S_f\eta=\eta$. This is also obtained by differentiating the exact equivariance in the fixed bend direction.

For homogeneous $x\in U_+$, $y\in U_-$ with parities $p,q$, let $\zeta$ be the common fast-vacuum phase and $\mathcal T_C$ the even Cartan implementer. Restoring the canonical factor order gives

$$
\mathcal T_P(x\widehat\otimes y\widehat\otimes c)
=\zeta(-1)^{pq}j_-y\widehat\otimes j_+x\widehat\otimes\mathcal T_Cc.
\tag{31}
$$

Each $K_\pm$ is even, so exchanging its output with the spectator produces exactly the same Koszul sign $(-1)^{pq}$ in both triangle summands. Applying (30) to (3) therefore gives

$$
\begin{aligned}
\mathcal T_TJ_\eta(x\widehat\otimes y\widehat\otimes c)
&=\frac{\zeta(-1)^{pq}}{\sqrt{2\lambda}}
\begin{pmatrix}
-K_{+,\eta}j_-y\widehat\otimes j_+x\\
j_-y\widehat\otimes K_{-,\eta}j_+x
\end{pmatrix}\widehat\otimes\mathcal T_Cc,\\
\mathcal T_TJ_\eta&=-J_\eta\mathcal T_P.
\end{aligned}
\tag{32}
$$

The excitation annihilator space is preserved by (29); hence every occupation is built on the same vacuum and there is only one phase $\zeta$. It cancels from (32). This identity concerns the full intertwiner; it does not assign one symmetry eigenvalue to all dark vectors.

Combining (28) and (32), the endomorphism $\mathcal R_PJ_\eta$ anticommutes with $\mathcal T_P$. But (25) makes it $\tau\alpha I$ on the full fast–Cartan space. Since $\mathcal T_P$ is unitary and complex linear,

$$
\tau\alpha\mathcal T_P=-\tau\alpha\mathcal T_P
\quad\Longrightarrow\quad\alpha=0.
\tag{33}
$$

This completes the deduction of (4). An antiunitary substitute would only constrain the complex phase of $\alpha$ and would not prove this conclusion.

## Selected bosonic coefficient

The following calculation displays the cancellation on bosonic long-pair coefficients while retaining the $FF$ decoration of their triangle source. For $\chi\in U_{+,B}\otimes U_{-,B}\otimes\mathcal F_C$, define the **unnormalized** source and polarization difference

$$
\psi_\chi=\sqrt{2\lambda}J_\eta\chi,
\qquad p_\eta=|\eta\rangle\langle\eta|,
\qquad\mathcal D_\eta=p_\eta\otimes I-I\otimes p_\eta.
\tag{34}
$$

Every source output below must be divided by $\sqrt{2\lambda}$ when the source is $J_\eta\chi$. For one orientation, let $V(z)$ be the first-order splitting vertex and let $\Delta(z)$ denote the parallel-minus-perpendicular eigenvalue of $V(z)^*K_\eta$ on $U_B$. The two-orientation merger of (34) is then $\Delta(z)\mathcal D_\eta\chi$.

First use fixed endpoints and middle displacement $z\eta$ to isolate the bend dependence. Put $r_A=\sqrt{a^2+z^2}$, $r_B=\sqrt{b^2+z^2}$, $S=r_A+r_B$, and $P=r_Ar_B$. Substitution of the exact root oscillator coordinate and momentum coefficients into the cubic potential and eliminated-momentum cross term gives

$$
\begin{aligned}
V_{BB}(z)\eta
&=\frac{z}{\sqrt{2sP}}
\left[\frac{a^2+b^2+sS}{2ab}\eta\otimes\eta-I_{\eta^\perp}\right],\\
V_{BB}(z)f
&=\frac{z(S+s)}{2\sqrt{2sP}}
\left(\frac{\eta\otimes f}{a}+\frac{f\otimes\eta}{b}\right),
\qquad f\perp e,\eta.
\end{aligned}
\tag{35}
$$

For example, the short-root coordinate coefficients along $\eta$ are $\sqrt{r_A/(2a^2)}$ and $\sqrt{r_B/(2b^2)}$, while those perpendicular to $\eta$ are $1/\sqrt{2r_A}$ and $1/\sqrt{2r_B}$. Their momentum coefficients are the reciprocal canonical values. Retaining this anisotropic normalization is necessary for the cubic jet.

Let $\alpha=\arctan(z/a)$, $\beta=\arctan(z/b)$, $c_0=(2s)^{-1/2}$, $d=(a^{-1}-b^{-1})/2$, $q=(a^{-1}+b^{-1})/2$, and $\mathsf J(f)=\gamma^\eta\gamma^f$ on the appropriate short-root chirality. The spin-frame sandwiches give

$$
V_{FF}(z)\eta=-c_0\sin\frac{\alpha-\beta}{2}\,I,
\qquad
V_{FF}(z)f=-c_0\sin\frac{\alpha+\beta}{2}\,\mathsf J(f).
\tag{36}
$$

Thus $K_{FF}\eta=-c_0dI$, $K_{FF}f=-c_0q\mathsf J(f)$, and the squared Hilbert–Schmidt norm $8$ of each gamma factor gives $\Delta_{FF}=(4/s)[d\sin((\alpha-\beta)/2)-q\sin((\alpha+\beta)/2)]$. Contracting (35) with its initial derivative gives the other row:

$$
\begin{aligned}
\Delta_{BB}(z)
&=\frac{4z}{abs}
-\frac{7a^2-2ab+7b^2}{8a^3b^3s}z^3+O(z^5),\\
\Delta_{FF}(z)
&=-\frac{4z}{abs}
+\frac{a^2+b^2}{a^3b^3s}z^3+O(z^5),\\
\Delta(z)&=\frac{s}{8a^3b^3}z^3+O(z^5).
\end{aligned}
\tag{37}
$$

The common-axis angular velocity is not discarded when passing to the physical ray. For a straight jet with transverse root velocities $X=\nu+a\omega$, $Y=-\nu+b\omega$, $Z=X+Y=s\omega$, use the three oscillator frequencies $\sqrt{a^2+X^2t^2}$, $\sqrt{b^2+Y^2t^2}$, and $\sqrt{s^2+Z^2t^2}$. The raw long-root Gauss-spin term must now accompany the Yukawa spin-frame sandwich. The resulting cubic coefficients are

$$
\begin{aligned}
\Delta_{BB}(t)
={}&\frac{4\nu t}{abs}
+\left[-\frac{(7a^2-2ab+7b^2)\nu^3}{8a^3b^3s}
+\frac{3(a-b)\nu^2\omega}{a^2b^2s}
-\frac{5\nu\omega^2}{abs}\right]t^3+O(t^5),\\
\Delta_{FF}(t)
={}&-\frac{4\nu t}{abs}
+\left[\frac{(a^2+b^2)\nu^3}{a^3b^3s}
-\frac{3(a-b)\nu^2\omega}{a^2b^2s}
+\frac{5\nu\omega^2}{abs}\right]t^3+O(t^5).
\end{aligned}
\tag{38}
$$

For reproducibility of the bosonic expansion, let $q_{g,i}$ and $p_{g,i}$ be the positive coordinate and momentum amplitudes on root length $g\in\{a,b,s\}$: along $\eta$ they are $\sqrt{r_g}/(\sqrt2g)$ and $g/\sqrt{2r_g}$, and perpendicular to $\eta$ they are $1/\sqrt{2r_g}$ and $\sqrt{r_g/2}$. The potential tensor before contraction with the old $K$ is

$$
tq_{a,i}q_{b,j}q_{s,k}
\left[(Y-X)\delta_{ij}\eta_k-(Y+Z)\eta_i\delta_{jk}
+(X+Z)\eta_j\delta_{ik}\right].
$$

The eliminated-momentum cross term adds

$$
\begin{aligned}
&\frac{tX}{a^2}p_{a,\eta}
(q_{s,k}p_{b,j}+p_{s,k}q_{b,j})\eta_i\delta_{jk}\\
&-\frac{tY}{b^2}p_{b,\eta}
(q_{a,i}p_{s,k}+p_{a,i}q_{s,k})\eta_j\delta_{ik}\\
&+\frac{tZ}{s^2}p_{s,\eta}
(p_{a,i}q_{b,j}-q_{a,i}p_{b,j})\delta_{ij}\eta_k.
\end{aligned}
$$

For the explicit spin contribution behind (38), put $\theta_A=\arctan(Xt/a)$, $\theta_B=\arctan(Yt/b)$ and $r_0=\sqrt{s^2+Z^2t^2}$. Its parallel entry is

$$
V_{FF}(t)\eta
=\left[-\sqrt{\frac{r_0}{2s^2}}\sin\frac{\theta_A+\theta_B}{2}
+\frac{Zt}{s\sqrt{2r_0}}\cos\frac{\theta_A-\theta_B}{2}\right]I,
$$

and its perpendicular entry is $-(2r_0)^{-1/2}\sin((\theta_A-\theta_B)/2)\mathsf J(f)$. The second parallel term is precisely the long-root Gauss-spin contribution. Both rotation terms cancel in the sum of (38).

Axial drift also supplies no selected cubic term. In the same collinear coefficient frame, for two pairs of lengths put $\mathfrak d(a,b)=(2ab(a+b))^{-1/2}$ and $R=aB/(bA)$. Direct contraction of the actual vertex gives

$$
\Delta\!\left[K(a,b)^*K(A,B)\right]
=\mathfrak d(a,b)\mathfrak d(A,B)
\left(\sqrt R+\frac1{\sqrt R}-2\right)^2.
\tag{39}
$$

This is fourth order in aspect-ratio variation. A bend factor of order $t$ therefore first produces this axial effect at order $t^5$; transverse inversion excludes terms with two transverse and one axial derivative. The unscaled physical-force corrections vanish by (17). In (21) all remaining one-Cartan terms are fast-odd and miss the pure-bosonic long-pair target, while the two-Yukawa term vanishes by (19). Consequently the signed gap (5) yields the complete selected divided derivative

$$
\boxed{\Pi_{P,BB}\widehat F'(0)\sqrt{2\lambda}\chi
=-\frac{\nu}{4a^2b^2}\mathcal D_\eta\chi.}
\tag{40}
$$

The corresponding canonical second-order splitting can also be computed directly. With $\mathfrak f=(8abs)^{-1/2}$, its bosonic orbital–slow block is

$$
\begin{aligned}
(Q_{BB}w)_{ij}
&=i\mathfrak f\left[A\eta_iw_j+B\eta_jw_i+C_0\delta_{ij}(\eta\cdot w)\right],\\
A&=\frac{(a+2b)(\nu+a\omega)}{a^2},\qquad
B=\frac{(2a+b)(\nu-b\omega)}{b^2},\qquad
C_0=\frac{b-a}{s}\omega.
\end{aligned}
\tag{41}
$$

The short-root Yukawa–Berry virtual branches have denominators $2a$ and $2b$. The direct long-root slow–spin term is $ic_0(v_{13}\cdot w)I/s^2$, with $v_{13}=-s\omega\eta$; it was zero in the equal-spacing horizontal example but is required here. Together these give

$$
\begin{aligned}
Q_{FF}^{\mathrm{eff}}w
&=-ic_0\left[A_F(\eta\cdot w)I+B_F\mathsf J(w_\perp)\right],\\
A_F&=\frac\nu4(a^{-2}-b^{-2})
+\frac\omega4(a^{-1}+b^{-1})+\frac\omega s,\\
B_F&=\frac\nu4(a^{-2}+b^{-2})
+\frac\omega4(a^{-1}-b^{-1}).
\end{aligned}
\tag{42}
$$

Here $\mathsf J$ is extended linearly over $\eta^\perp$. Direct contraction with $K_{BB}$ and $K_{FF}$ gives

$$
\begin{aligned}
\Delta(K_{BB}^*Q_{BB})
&=i\left[\frac{3\nu}{4a^2b^2}
+\frac{2(a-b)\omega}{ab s^2}\right],\\
\Delta(K_{FF}^*Q_{FF}^{\mathrm{eff}})
&=\frac{4i}{s}(dA_F-qB_F)
=i\left[-\frac\nu{a^2b^2}
-\frac{2(a-b)\omega}{ab s^2}\right].
\end{aligned}
\tag{43}
$$

The two rotation terms cancel. Axial root squeezing has no selected contribution: the ordinary three-root-Yukawa paths are forbidden by the collinear chirality rule, while the neutral annihilation–creation path has commuting monomials and opposite energy denominators $\pm2s$. Direct eliminated-momentum terms use the transverse slow momentum. The other second-order terms have insufficient boson or fermion support, as in [the equal-spacing selected calculation](second-order-crossing-vertex.md#direct-coefficient).

Merging takes the adjoint of (43); the scalar part cancels between the two orientations of (34). Therefore

$$
\boxed{\Pi_{P,BB}B\psi_\chi
=\frac{i\nu}{4a^2b^2}\mathcal D_\eta\chi,\qquad
\Pi_{P,BB}\mathcal R_P\psi_\chi=0.}
\tag{44}
$$

This check also shows why the nonzero second-order Hamiltonian entry is compatible with the contact cancellation. The all-decoration conclusion (4) was established separately by the Ward, support, and symmetry argument.

## Scope

The result is the complete decorated order-$h^{4/3}$ **scalar-ray** contact cancellation in the specified canonical preparation and endpoint convention. It applies locally to every regular positive spacing $a,b$ and to the full trace-zero, zero-angular-momentum velocity family (1) with nonzero bend. Extra occupation resonances are retained in the cluster; no zero denominator is inverted. The force and the moving inclusion are part of the derivation.

This coefficient cancellation does not make the second-order Hamiltonian vertex zero. It supplies no higher-order selection rule: symmetry only requires a general higher coefficient to anticommute with $\mathcal T_P$, and that condition permits nonscalar operators. Spatial packet jets, normalized angular projection, long-time propagation, and connection to an escaping channel require additional work. In particular, the assertion of unbounded positive point spectrum for each fixed $N\ge3$ remains unresolved.
