# Short-sector crossing packet

Date: 2026-10-14. Batch: 030. Status: a normalized coherent-packet passage for the actual local BFSS matrix PDE, with the second-order filtered physical reconstruction retained at both endpoints. The selected long-pair amplitude has the same nonzero coefficient as [the coherent finite-ray passage](short-sector-coherent-passage.md), and an $O(h^{7/5})$ norm remainder. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. No fixed full Spin(9) type or asymptotic radiation statement is asserted.

## Result

Fix the equal-unit-spacing SU(3) contact and the normalized fast–Cartan source $\Psi$ and target $\Phi$ specified below. Fix $\nu\ne0$, set

$$
\rho=h^{3/10},\qquad c_0=3^{-1/6}\Gamma(1/3),
$$

and use the standard width-$\sqrt h$ coherent Gaussian in all eighteen mass-normalized Cartesian slow variables. Its physical fiber section is axis covariant, as specified in the preparation below. There are exactly normalized incoming and outgoing physical states $\psi_{-,h}^{\rm phys}$ and $\psi_{+,h}^{\rm phys}$, defined in (28), for which the actual BFSS propagator satisfies

$$
\boxed{
\left\langle\psi_{+,h}^{\rm phys},
e^{-2i\rho H_h^{\rm BFSS}/h}\psi_{-,h}^{\rm phys}\right\rangle
=-\frac{3i\sqrt2}{4}\,c_0|\nu|^{-2/3}h^{4/3}
+O(h^{7/5}).
}
\tag{1}
$$

Consequently its selected prepared-target probability is

$$
\boxed{
\left|\left\langle\psi_{+,h}^{\rm phys},
e^{-2i\rho H_h^{\rm BFSS}/h}\psi_{-,h}^{\rm phys}\right\rangle\right|^2
=\frac98c_0^2|\nu|^{-4/3}h^{8/3}
+O(h^{41/15}).
}
\tag{2}
$$

The output reference is the reconstructed long-pair channel, including its endpoint dressing. Equation (1) is not a bare-occupation measurement obtained by deleting an $O(h)$ correction. Before physical reconstruction, the stronger selected-envelope estimate (25) holds in scalar $L^2$. The constants are for a fixed nonzero $\nu$, fixed polarization, and fixed regular and energy neighborhoods.

The new input beyond the finite-ray coefficient is a reducing-space packet estimate. The source is bright toward the double-short occupation. The proof therefore retains the entire protected space $\mathcal M$ through that propagation. It does not apply a one-source all-outgoing-dark theorem to $\Psi$. The [packet scale calculation](short-packet-scale.md) records the corresponding width inequalities and the choice of $\rho$.

## Preparation

Choose orthonormal spatial vectors $e,u$ and use mass-normalized Jacobi coordinates $x=(X,Y)\in\mathbb R^{18}$, where

$$
X=\frac{c_3-c_1}{\sqrt2},\qquad
Y=\frac{2c_2-c_1-c_3}{\sqrt6}.
$$

The contact and its slow momentum are

$$
x_*=(\sqrt2e,0),\qquad
\xi_*=(0,\sqrt{2/3}\,\nu u).
\tag{3}
$$

The centered scalar packet is

$$
g_h(x)=(\pi h)^{-9/2}
\exp\left(-\frac{|x-x_*|^2}{2h}
+\frac{i\xi_*\cdot(x-x_*)}{h}\right),
\qquad \|g_h\|=1.
\tag{4}
$$

Fixed nested chart and momentum cutoffs, followed by exact normalization, may be inserted throughout. Their errors are smaller than any prescribed fixed power of $h$, using sufficiently many of the moments below. The fixed-center-of-mass factor is omitted, as in the other local SU(3) packet statements.

Here is an explicit choice of the fiber vectors. Let $s_1,s_2$ be real orthonormal vectors of $S_-=\ker(\gamma^e+I)$ and set $v=(s_1+is_2)/\sqrt2$. Thus $v^*v=1$, $v^tv=0$, and the protected coefficient is $v^{\otimes4}\in\operatorname{Sym}^4_0(S_-)$. In its Cartan factor write $\sigma_+=v\otimes v$. In the opposite collective Cartan module let $E_j=\eta_{13,-,j}$, choose a normalized real $\sigma_0$, and put

$$
\sigma=\frac{I+iE_1E_2}{\sqrt2}\sigma_0,
\qquad D_v=\frac{E_1+iE_2}{\sqrt2}.
$$

Choose a normalized opposite relative Cartan vector $\chi$ and a real unit transverse boson polarization $w$. With the same fast-creator-before-Cartan convention as [the coefficient calculation](short-sector-higher-coupling.md#explicit-triangle), set

$$
\begin{aligned}
\Psi&=F_{12}^\dagger(v)F_{23}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\sigma\otimes\chi,\\
\Phi&=F_{13}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\frac{D_v\sigma}{\sqrt2}\otimes\chi.
\end{aligned}
\tag{5}
$$

Both have norm one, since $\|D_v\sigma\|^2=2$. Both are torus neutral. Their contact fast energy is $4$, and the total principal packet energy is $E_*=4+\nu^2/3$.

Use a smooth local $g(e(x))\in\operatorname{Spin}(9)$ taking the reference axis $e$ to $e(x)=X/|X|$. Rotate every root oscillator fiber and the full Cartan fiber by its exact unitary action. In this frame use the contact-parallel root frames and normalized instantaneous root oscillators. The coefficient of the physical source section is $g_h\Psi$. Thus the corresponding laboratory section contains the position-dependent factor $\mathscr U_T(e(x))\Psi$; freezing its laboratory polarization would give a different prepared family. Along the central ray $e(x(t))=e$, so this additional axis rotation is constant. No angular-group averaging or projection is used.

## Actual operator

Use the canonical off-resonant convention of [the second-order crossing vertex](second-order-crossing-vertex.md#convention), retaining every occupation at contact fast energy $4$. After its fixed local normal-form identification, the actual local effective operator is

$$
H_h^{\rm loc}=H_h^{\rm sc}
+h\operatorname{Op}_h^w(B+C)
+h^2\operatorname{Op}_h^w(B_2)+O(h^3),
\qquad
H_h^{\rm sc}=\bigoplus_j\left(-\frac{h^2\Delta_x}{2}+\lambda_j(x)\right)I.
\tag{6}
$$

Here $B$ preserves each occupation block, while $C$ is the complete order-$h$ interoccupation coefficient. The second coefficient contains the actual direct, ordering, connection and virtual terms. The remainder is bounded between the fixed localized semiclassical graphs needed below. The [local virtual-symbol theorem](local-virtual-band-coefficient.md) and [second-order band theorem](second-order-band-dressing.md) supply (6) with the physical interpretation used at the end of this note.

For the main blocks $P,T,D$, the actual scalar potentials are

$$
\begin{aligned}
\lambda_P&=2\sqrt2|X|,\\
\lambda_T&=\sqrt2|X|
+\left|X/\sqrt2+\sqrt{3/2}Y\right|
+\left|X/\sqrt2-\sqrt{3/2}Y\right|,\\
\lambda_D&=2\left|X/\sqrt2+\sqrt{3/2}Y\right|
+2\left|X/\sqrt2-\sqrt{3/2}Y\right|.
\end{aligned}
\tag{7}
$$

The source Hamiltonian trajectory is equivalently

$$
\begin{gathered}
c_1=-a(t)e-z(t)u/3,\quad c_2=2z(t)u/3,\quad
c_3=a(t)e-z(t)u/3,\\
\ddot a=-1-a/\sqrt{a^2+z^2},\qquad
\ddot z=-3z/\sqrt{a^2+z^2},\\
a(0)=1,\quad\dot a(0)=0,\quad z(0)=0,\quad\dot z(0)=\nu.
\end{gathered}
\tag{8}
$$

Write $z_T(t)=(x_T(t),\xi_T(t))$ for its full phase-space trajectory. In particular,

$$
\delta_P(x_T(t))=(\lambda_P-\lambda_T)(x_T(t))
=-\nu^2t^2+O(t^4),\qquad \kappa=-\nu^2.
\tag{9}
$$

The two exceptional occupations $(4,0,0)$ and $(0,4,0)$ are retained with their own actual smooth scalar potentials. They are not identified with $D$ off the symmetric ray. Their order-$h$ edges to the main cluster vanish identically by [occupation support](simple-crossing-wavepacket.md#occupation-support), including all decorations. They will therefore enter a selected main-to-main amplitude only through at least two second-order insertions. No inverse gap involving an exceptional occupation is used below.

## Spatial jet

Let $M$ be the constant coefficient projection onto

$$
\mathcal M=\mathcal H_{\mathrm{short},+}\widehat\otimes\mathcal E_- ,
\qquad \mathcal H_{\mathrm{short},+}=\operatorname{Sym}^4_0(S_-),
\qquad N=I-M.
\tag{10}
$$

The factor $\mathcal E_-$ includes both opposite long and opposite short occupations with their full Cartan module. Thus $M$ has $T$ and $D$ components, $P_PM=0$, and $M\Psi=\Psi$. The all-aspect result in [the moving short sector](moving-short-sector.md#cluster-consequence) states that every first-bend coefficient and the actual collinear internal generator reduce $M$.

This yields the following stronger spatial statement in the axis-covariant preparation frame:

$$
\boxed{
NC_{\rm shape}(a,b,b_\perp)M=O(|b_\perp|^3)
}
\tag{11}
$$

uniformly for positive axial short separations $a,b$ near $(1,1)$, with the corresponding differentiated bounds; $b_\perp$ is the middle-center displacement perpendicular to the endpoint axis. To see this, the full interoccupation coefficient vanishes on the collinear locus. Its linear normal coefficient is the actual all-bend splitting family, which reduces $M$ for every aspect. The negative-orientation edge can act inside $\mathcal E_-$ and remains inside $M$; the positive merging edge annihilates the protected factor. Thus this is a reducing-space identity, not a claim that the entire first coefficient annihilates $M$.

Here the parity statement has a concrete meaning in the current coordinates. Keep the axis and axial lengths fixed, and send the transverse shape coordinate $b_\perp$ to $-b_\perp$. Choose the Spin(8) lift of this inversion whose action on $S_-$ is $-I$. In the compatible equivariant root frame each positive-orientation long mode then has sign $-$, whereas a two-short mode has sign $+$. On the other orientation the fast sign is $(-1)^{N_B}$; the interoccupation coefficient is even in fast fermion parity and changes total occupation by one, so it changes $N_B$ by an odd number. In either orientation, covariance therefore says

$$
C_{jk}(a,b,-b_\perp)=-C_{jk}(a,b,b_\perp)
\quad\text{for every main interoccupation edge }j\leftrightarrow k.
$$

The coefficient is Cartan-free, so the common Cartan action of the inversion cancels between its source and target. The contact-parallel root trivializations can be chosen equivariant under this inversion. Thus the statement concerns the matrix coefficient in that same preparation frame, rather than a parity imposed on a different frozen laboratory section. Its pure normal quadratic Taylor coefficient is zero, proving (11) together with the all-aspect first-bend reduction.

In particular, all axial derivatives of the vanishing constant term and all axial derivatives of the vanishing compressed first-bend term vanish. Rotation to the reference axis makes the coefficient a function of $(a,b,b_\perp)$ alone. The Cartesian chain rule applied to (11) therefore includes common-axis rotation and its mixed derivatives, even though the map $x\mapsto(a,b,b_\perp)$ is nonlinear. It gives

$$
NC(x_*)M=0,\qquad
N\,d_xC(x_*)M=0,\qquad
N\,d_x^2C(x_*)M=0.
\tag{12}
$$

The leading source-frame variation is essential for this conclusion; it is exactly the axis-dependent section specified above.

There is also a complete momentum statement. A rootwise Berry or orbital–slow term has two fields on one root and cannot change $T\leftrightarrow P$ or $T\leftrightarrow D$. The three-root cubic, Yukawa and Gauss-spin terms which do make that change have no slow momentum. Hence $C$ is a multiplication symbol on the entire regular neighborhood. Its pure and mixed momentum jets are zero. The axis-frame connection is occupation diagonal and belongs to $B$, not to $C$.

At $z_*$ the axis connection contracted with $\xi_*$ is zero, since $\dot e(0)=0$. Thus $B_j(z_*)$ is the complete collinear $Y_j$, which reduces $M$. Its spatial and momentum derivatives need not reduce $M$; those derivatives are retained in the estimate below rather than asserted to vanish.

## Ray dressing

Define central internal unitaries, using the source phase-space ray for every occupation,

$$
i\dot W_j(t)=B_j(z_T(t))W_j(t),\qquad W_j(0)=I,
\qquad W(t)=\bigoplus_jW_j(t).
\tag{13}
$$

They are finite matrices, independent of the packet variable $x$. The complete contact generator reduces $M$, so $NW(t)M=O(t^2)$ and $MW(t)N=O(t^2)$. Put $C^{\rm I}=W^*CW$. Equations (11)–(13) give, at the center and for its spatial derivatives,

$$
NC^{\rm I}(t,x_T(t))M=O(t^3),\quad
N\partial_xC^{\rm I}(t,x_T(t))M=O(t^2),\quad
N\partial_x^2C^{\rm I}(t,x_T(t))M=O(t).
\tag{14}
$$

For distinct main occupations define the anti-Hermitian ray matrix $S(t)$ by

$$
N_jS_{jk}(t)M_k
=-\frac{N_jC^{\rm I}_{jk}(t,x_T(t))M_k}
{\lambda_j(x_T(t))-\lambda_k(x_T(t))},
\qquad MSN=-(NSM)^*,\qquad MSM=NSN=0.
\tag{15}
$$

Set its remaining entries, including all exceptional entries, to zero. The nonzero main gaps are nonzero multiples of $2(\sqrt{a^2+z^2}-a)$. Equation (14) makes $S$ smooth through zero with $S(0)=0$ and $S(t)=O(t)$. This construction divides only along the specified ray; it does not divide a packet symbol by a spatially vanishing gap.

Let $T_h(t)=e^{hS(t)}$. Conjugate the PDE by the exact time-dependent multiplication unitary $W(t)T_h(t)$. The resulting operator is

$$
H_h^d=H_h^{\rm sc}+h(A+R)+h^2E+O(h^3),
\tag{16}
$$

where symbols and their Weyl realizations are identified in the notation, and

$$
\begin{aligned}
A&=C^{\rm I}+[\Lambda(x),S],\\
R&=\bigoplus_j W_j^*
\bigl(B_j(x,\xi)-B_j(z_T(t))\bigr)W_j,\\
E&=W^*B_2W+[C^{\rm I}+R,S]
+\tfrac12[[\Lambda,S],S]-i\dot S.
\end{aligned}
\tag{17}
$$

Here $\Lambda=\operatorname{diag}\lambda_j$. The common kinetic operator commutes with $W(t)$ and $S(t)$, so this additional transformation has no omitted spatial Moyal term. The complete spatially varying axis and oscillator connections were already retained in $B$ and $B_2$ in (6).

The center satisfies $NA(t,x_T(t))M=0$ exactly. The main principal gaps have first spatial derivative $O(t)$ and bounded second derivative at that center. Combining this with (14), $S=O(t)$ and Taylor expansion yields the pointwise estimate

$$
\boxed{
\|NA(t,x)M\|
\le C\left(t^2|x-x_T(t)|
+|t|\,|x-x_T(t)|^2+|x-x_T(t)|^3\right).
}
\tag{18}
$$

The adjoint obeys the same estimate. In particular, both compressed packet jets which could generate an earlier $h^{7/6}$ term or an additional Weyl Hessian term at $h^{4/3}$ are zero. This is the reducing-space version of the $M,Q$ test in [the second-order dark packet theorem](second-order-dark-wavepacket.md#packet-theorem). Its one-source graph hypothesis is not used.

At the contact $W=I$, $S=0$, and $R(z_*)=0$. The selected second coefficient is therefore precisely the invariant ray coefficient:

$$
\begin{aligned}
\langle\Phi,E_{PT}(0,z_*)\Psi\rangle
&=\langle\Phi,B_{2,PT}(z_*)\Psi+iF'_P(0)\rangle\\
&=\sqrt2+i\frac{i\sqrt2}{4}
=\frac{3\sqrt2}{4}.
\end{aligned}
\tag{19}
$$

The direct canonical coefficient and the signed divided-coupling derivative here are those of [the coherent passage](short-sector-coherent-passage.md#canonical-second-coefficient). They include the actual nonzero crossing momentum and the virtual term. Passing to the axis-covariant packet frame adds no selected term at this contact: its kinetic corrections preserve occupation, the interoccupation coefficient is momentum independent, and the new axis connection contracted with the central velocity is zero. Thus neither the selected second coefficient nor its endpoint combination is imported from a different physical polarization convention.

## Normalized moment

For each fixed number of ordered position and momentum factors needed below, all main-cluster scalar or coupled evolutions on $|t|\le\rho$ satisfy

$$
\bigl\|(x-x_T(t))^\alpha
(hD-\xi_T(t))^\beta f_h(t)\bigr\|
\le C_{\alpha\beta}h^{(|\alpha|+|\beta|)/2}.
\tag{20}
$$

The same statement holds for the finite families obtained by the smooth matrix and polynomial insertions below, after their explicitly displayed size factors have been removed. These are norm estimates on normalized packets, not unnormalized projections followed by division by a small norm.

For completeness, the main principal forces agree at the contact. Along the central tube their differences are $O(|t|+|x-x_T(t)|)$. Relative to the source center the scalar commutator equations therefore have an inhomogeneous momentum displacement $O(t^2)$ and position displacement $O(t^3)$. Both are bounded by $C\sqrt h$ because $\rho^2=o(\sqrt h)$. The commutators of an order-$h$ smooth matrix symbol contribute $O(h)$ to these equations. Commuting finitely many ordered words and applying Gronwall gives (20), including the inserted families. Every commutation of a centered position and momentum supplies $h$, consistent with the two width-$\sqrt h$ factors. Uniform fixed-energy graph bounds control any additional uncentered derivatives. This is the Cartesian moment argument of [the actual radial packet](actual-radial-crossing-packet.md#normalized-moment), now for a fixed normalized coherent envelope.

The exceptional occupations can have different contact force, so (20) is asserted for the main cluster only. No exceptional packet is forced into the same centered moment bound. Their first-order support separation permits the separate estimate stated below.

On these families, (17), (18) and (20) give

$$
\begin{aligned}
\|Af_h(t)\|_{\rm wt}&\le C(|t|+\sqrt h),\\
\|Rf_h(t)\|_{\rm wt}&\le C\sqrt h,\\
\|(NAM+MAN)f_h(t)\|_{\rm wt}
&\le C\varepsilon_h(t),\\
\varepsilon_h(t)&=\sqrt h\,t^2+h|t|+h^{3/2}.
\end{aligned}
\tag{21}
$$

The notation $\|\cdot\|_{\rm wt}$ means the finite collection of normalized centered moment and graph estimates just specified. It does not assert a small operator norm on unrestricted $L^2$. In particular all spatial and momentum fluctuations of the actual diagonal connection remain in $R$.

## Coupled passage

Let $D_h(t,s)$ denote the exact block-diagonal scalar propagator of $H_h^{\rm sc}$. Define $V_h^d$ using (16), and set

$$
\mathscr S_h^d=D_h(0,\rho)V_h^d(\rho,-\rho)D_h(-\rho,0).
\tag{22}
$$

Here the input coefficient is exactly $g_h\Psi$; its extra order-$h$ correction in this frame is zero. The following argument compares the full coupled PDE with its single second-order insertion.

First consider the generator $H_h^{\rm sc}+h(A+R)$ alone. Removing $NAM+MAN$ changes its full packet by at most

$$
C\int_{-\rho}^{\rho}\varepsilon_h(t)\,dt
\le C(\sqrt h\,\rho^3+h\rho^2+h^{3/2}\rho).
$$

Put $A_0=MAM+NAN$, $R_0=MRM+NRN$, and $R_\times=MRN+NRM$. Evolution with $H_h^{\rm sc}+h(A_0+R_0)$ preserves $M$ and has exactly zero $P$ output. The remaining $R_\times$ is occupation diagonal. Since $P_PM=0$, it obeys $P_PR_\times=R_\times P_P=0$. A source action of $R_\times$ has weighted norm $O(\sqrt h)$ and lands in a non-$P$ occupation. To reach $P$ afterward requires at least one $A_0$ edge. Duhamel relative to the exact occupation-diagonal propagation bounds that edge by $C(\rho^2+\sqrt h\rho)$ in the same weighted families. A further Duhamel formula with one $R_\times$ action therefore bounds the entire selected contribution, with all later actions retained, by

$$
C\sqrt h\rho(\rho^2+\sqrt h\rho)
=C(\sqrt h\rho^3+h\rho^2).
$$

This proof sums the bright $T\leftrightarrow D$ propagation inside $M$. It also includes arbitrarily many later diagonal and interoccupation actions. It needs neither a length-two-path exclusion nor an artificial deletion of the double-short channel.

One Duhamel action of $h^2E$ is therefore the leading selected output. On the normalized inserted families, each propagator generated by $h(A+R)$ differs from its exact scalar reference by $O(\rho^2+\sqrt h\rho)$. Replacing the propagators around this single action costs $O(h\rho^3+h^{3/2}\rho^2)$. Two $E$ actions cost $O(h^2\rho^2)$, and the localized $O(h^3)$ Hamiltonian defect costs $O(h^2\rho)$. Any exceptional excursion which returns to $P$ requires two $E$ actions, because every main–exceptional first-order edge is identically zero. Its bound is thus $O(h^2\rho^2)$ by fixed-energy graph estimates, without the main-centered moment assertion (20).

Writing $\pi_\Phi f=\langle\Phi,f\rangle_{\rm fiber}$, the selected output is consequently

$$
\begin{aligned}
\pi_\Phi\mathscr S_h^d(g_h\Psi)
={}&-ih\int_{-\rho}^{\rho}
\pi_\Phi D_h(0,t)E(t)^wD_h(t,0)(g_h\Psi)\,dt
+O_{L^2}(\mathcal E_h),\\
\mathcal E_h={}&\sqrt h\rho^3+h\rho^2+h^{3/2}\rho
+h\rho^3+h^{3/2}\rho^2+h^2\rho^2+h^2\rho.
\end{aligned}
\tag{23}
$$

The scalar propagators in (23) have not been replaced by their central phases. Smoothness and (20) first permit replacement of $E(t)^w$ by $E(0,z_*)$ at cost $O(h\rho^2+h^{3/2}\rho)$. For the remaining relative scalar propagation, let

$$
\varphi_P(t)=\int_0^t\delta_P(x_T(s))\,ds.
$$

The quadratic contact and (20) imply

$$
\|[\delta_P(x)-\delta_P(x_T(t))]D_{T,h}(t,0)g_h\|
\le C(|t|\sqrt h+h).
$$

Differentiating $D_{P,h}(0,t)D_{T,h}(t,0)$ and subtracting the scalar phase gives directly

$$
\left\|D_{P,h}(0,t)D_{T,h}(t,0)g_h
-e^{i\varphi_P(t)/h}g_h\right\|
\le C\left(\frac{t^2}{\sqrt h}+|t|\right).
\tag{24}
$$

After multiplication by $h$ and integration, its error is $O(\sqrt h\rho^3+h\rho^2)$. Thus the spatial gap fluctuation, including the principal quartic correction, is controlled before extracting the coefficient. No frozen-position phase approximation with an uncontrolled full-state error is used.

Equation (9) gives $\varphi_P(t)=\kappa t^3/3+O(t^5)$. Replacing this phase by its cubic term costs $O(\rho^6)$ after the outer $h$ factor. Finally,

$$
\int_{-\rho}^{\rho}e^{i\kappa t^3/(3h)}dt
=c_0|\kappa|^{-1/3}h^{1/3}+O(h\rho^{-2}).
$$

Combining this with (19), (23), and (24) proves

$$
\boxed{
\pi_\Phi\mathscr S_h^d(g_h\Psi)
=-\frac{3i\sqrt2}{4}c_0|\nu|^{-2/3}h^{4/3}g_h
+O_{L^2}(h^{7/5}).
}
\tag{25}
$$

Indeed the two largest errors at $\rho=h^{3/10}$ are $\sqrt h\rho^3$ and $h^2\rho^{-2}$, both $h^{7/5}$. All displayed errors in (23), the coefficient variation, and $\rho^6$ are smaller. Standard coherent width is sufficient here because (11) removes the nonreducing second spatial jet. Squeezing alone would not replace that identity or eliminate momentum fluctuations of the connection.

## Endpoint

In the original canonical coefficient frame the exact model endpoint maps are

$$
\mathcal F_{\pm,h}=W(\pm\rho)T_h(\pm\rho)D_h(\pm\rho,0).
\tag{26}
$$

Every factor is unitary. In particular the incoming model state is $\mathcal F_{-,h}(g_h\Psi)$, and the outgoing target is $\mathcal F_{+,h}(g_h\Phi)$. The two endpoint matrices $T_h$ are retained exactly. Their selected bare boundary term has size $h\rho=h^{13/10}$, larger than the amplitude in (25), as in [the finite-ray endpoint calculation](short-sector-coherent-passage.md#endpoint). It cannot be dropped.

Let $\mathcal U_{{\rm nf},h}$ be the localized unitary which identifies the complete contact cluster inside the retained finite band and removes uniformly gapped occupations through second order. Let $\mathcal J_{2,h}$ denote the exact energy-filtered second-order physical reconstruction, including the exact leading oscillator and half-density identification and the prescribed interior full-space extension. Keep the actual tube filter in $\mathcal J_{2,h}$; do not replace it by an unproved full-space functional-calculus identity. Define

$$
\mathcal I_{\pm,h}
=\mathcal J_{2,h}\mathcal U_{{\rm nf},h}\mathcal F_{\pm,h},
\qquad
n_{-,h}=\|\mathcal I_{-,h}(g_h\Psi)\|,
\quad
n_{+,h}=\|\mathcal I_{+,h}(g_h\Phi)\|.
\tag{27}
$$

The exactly normalized physical states in (1) are

$$
\boxed{
\psi_{-,h}^{\rm phys}=n_{-,h}^{-1}\mathcal I_{-,h}(g_h\Psi),
\qquad
\psi_{+,h}^{\rm phys}=n_{+,h}^{-1}\mathcal I_{+,h}(g_h\Phi).
}
\tag{28}
$$

Choose the retained energy cutoff to equal one on a fixed neighborhood of $E_*$ and the nearby cluster phase support. The nested-localized packets in (26) have arbitrarily small tails outside that window for the smooth local cluster generator. The finite-band normal form has localized energy-graph defect $O(h^3)$; the local virtual correction has the same symbol accuracy. Fixed smooth functional calculus, or its nested almost-analytic resolvent formula, therefore passes the retained filter through $\mathcal U_{{\rm nf},h}$ with $O(h^3)$ error on these packets. A weaker $O(h^2)$ estimate already suffices here. This argument is applied after the contact-cluster identification; it does not assert arbitrarily small full-band spectral tails for a bare cluster vector.

The reconstruction has endpoint Gram $\phi(B_{{\rm eff},h})^2+O(h^4)$ and full-space propagation error $O(h^2)$ on the present interval, by [the second-order reconstruction](second-order-band-dressing.md#result) and its interior comparison. Hence $n_{\pm,h}=1+O(h^2)$, with the exact normalization still used in (28). The reconstruction, retained filters and finite-band endpoint identifications change the matrix element obtained from (25) by $O(h^2)$, which is smaller than $h^{7/5}$. This proves (1)–(2).

All root and Cartan decorations are retained, and the standard equivariant physical reconstruction supplies the gauge-invariant state. A local ordered-eigenvalue packet can equivalently be extended across disjoint Weyl charts with the same normalization. No division by the norm of an angularly projected remainder occurs anywhere in this construction.

## Scope

The finite-ray $-3i\sqrt2/4$ coefficient survives in a complete normalized actual-PDE prepared family because the whole protected space reduces the first and second interoccupation spatial jets, the first vertex has no momentum jet, and the remaining connection fluctuation needs another edge before it can reach the long pair. The nonzero passage already breaks permanent-short protection at order $h^{4/3}$ for this source and this reconstructed target.

The packet has no imposed full Spin(9) type. Normalizing a fixed-angular-sector projection would require its own direct norm estimates. The theorem also supplies no long-time escape, outgoing radiation width, or conclusion about positive BFSS point spectrum. Those are separate from the normalized local passage established here.

## Batch 031 continuation

The [finite binary overlap](short-packet-binary-overlap.md) continues this selected coefficient to a nested detector at $T_0=1/2$, against the complete crossing state with the same $O(h^{7/5})$ error. Its outgoing endpoint estimate is paired with the protected background; it also retains the later equilateral single-pair resonance. The [half-integral packet](half-integral-crossing-packet.md) gives a separate directly normalized fixed-type construction. Neither continuation identifies the local observation with an infinite-time BFSS radiation amplitude.
