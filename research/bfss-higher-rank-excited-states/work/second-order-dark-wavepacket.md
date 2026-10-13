# Second-order dark wavepacket

Date: 2026-10-14. Status: a local matrix-PDE passage theorem through order $h^{4/3}$, with an explicit endpoint convention and $O(h^{35/26})$ remainder. It reduces the packet coefficient to a transported first jet, a Weyl-ordered Hessian, and the complete local second-order coefficient. For the actual triangle-to-long-pair channel the first two jets vanish after ray renormalization. The [complete contact calculation](complete-dark-contact-coefficient.md) removes the remaining ray coefficient for all $256$ fast source coefficients and the full Cartan module. Thus the entire long-pair output of the endpoint-dressed prepared packet has no term through order $h^{4/3}$ at the specified symmetric contact. This is a local packet statement, not a radiation or eigenvalue conclusion. The unit [ENTRY](../ENTRY.md) was reread in full.

## Packet theorem

Work in mass-normalized slow coordinates and a fixed finite cluster. Write its localized effective Hamiltonian as

$$
H_h=\operatorname{diag}_j H_{j,h}
+h\operatorname{Op}_h^w(C)
+h^2\operatorname{Op}_h^w(B_2),
\qquad
H_{j,h}=\left(-\frac{h^2\Delta}{2}+\lambda_j(x)\right)I+h\operatorname{Op}_h^w(B_j).
\tag{1}
$$

Diagonal order-$h^2$ terms can instead be included in the exact diagonal reference. This changes none of the coefficients below. All symbols are smooth with bounded derivatives after the fixed interior and energy localization; $C_{jj}=0$. The scalar source flow is $z_k(t)=(q_k(t),\xi_k(t))$ for $p_k=|\xi|^2/2+\lambda_k$. At $z_*=(x_*,\xi_*)$, suppose

$$
\delta=\lambda_P-\lambda_k,
\qquad
\delta(x_*)=0,
\qquad
d\delta(x_*)=0,
\qquad
\delta(q_k(t))=\kappa t^2+O(t^3),\quad \kappa\ne0.
\tag{2}
$$

Let $\Pi$ be a constant source-fiber projection. Assume $C(z_*)=0$ on the cluster, $d_zC_{Pk}(z_*)\Pi=0$, and that the other first-order outgoing channels are at least ray-derivative-dark on $\Pi$. The order-$h$ interoccupation graph is assumed to have no length-two path from $k$ to $P$; the BFSS graph $k=T\leftrightarrow\{P,D\}$ has this property. These assumptions control the second and higher Dyson terms, rather than replacing the PDE by a scalar ray.

Use the explicit resonant ray dressing constructed below. In the dressed Hamiltonian denote the symbols by $\widetilde C$ and $\widetilde B_2$. Let $W_j$ solve

$$
i\dot W_j(t)=B_j(z_k(t))W_j(t),\qquad W_j(0)=I,
\tag{3}
$$

where the source flow is used for all central fiber transports. The true target ray gives the same contact jets needed below. The dressing is chosen so that

$$
\widetilde C_{Pk}(t,z_k(t))W_k(t)\Pi=0,
\qquad d_z\widetilde C_{Pk}(0,z_*)\Pi=0.
\tag{4}
$$

The time dependence in (4) is part of the transformed Hamiltonian. Set $Z=(y,D_y)$, $D_y=-i\partial_y$, let $F_k(t)=d\varphi_k^t(z_*)$ be the source linearized flow, and define operators on a fixed Schwartz envelope by

$$
\begin{aligned}
M&=\left.\frac{d}{dt}\right|_{t=0}
W_P(t)^*\left[d_z\widetilde C_{Pk}(t,z_k(t))\cdot F_k(t)Z\right]W_k(t)\Pi,\\
Q&=\frac12d_z^2\widetilde C_{Pk}(0,z_*)[Z,Z]^w\Pi,\\
V&=\widetilde B_{2,Pk}(0,z_*)\Pi,\qquad K=Q+V,\\
G&=\bigl(\nabla_x^2\delta(x_*)\xi_*\bigr)\cdot y,\qquad N=GM.
\end{aligned}
\tag{5}
$$

The superscript $w$ means Weyl ordering of the quadratic envelope polynomial. The product $GM$ has the displayed order. If $M$ contains $D_y$, replacing this product by the commutative symbol product loses a constant at the order being computed.

Let

$$
(R_hF)(x)=h^{-d/4}e^{i\xi_*\cdot(x-x_*)/h}
F\left(\frac{x-x_*}{\sqrt h}\right),
\qquad \Pi F=F,
\qquad \rho=h^{4/13}.
\tag{6}
$$

Use exact diagonal propagators to prepare the input at $-\rho$ and to return the output at $\rho$ to the contact fiber. Denote the resulting scattering comparison for the ray-dressed Hamiltonian by $\widetilde S_h$. Then, for each fixed Schwartz $F$ and fixed smooth local data,

$$
\boxed{
P_P\widetilde S_hR_hF
=R_h\left[-i\sqrt h\,I_1MF-ihI_0KF+\frac12I_3GMF\right]
+O_{L^2}(h^{35/26}),
}
\tag{7}
$$

where the integrals retain their actual endpoints:

$$
I_m=\int_{-\rho}^{\rho}t^m\exp\left(\frac{i\kappa t^3}{3h}\right)dt.
\tag{8}
$$

There is no claim of uniformity over $h$-dependent envelope families without corresponding uniform weighted Schwartz bounds.

For an expansion with endpoint-independent canonical coefficients, define

$$
\begin{aligned}
E_h={}&-i\sqrt h\left[
e^{i\kappa t^3/(3h)}
\left(\frac{h}{i\kappa t}-\frac{h^2}{\kappa^2t^4}\right)
\right]_{-\rho}^{\rho}M\\
&+\frac{h}{2i\kappa}
\left[t e^{i\kappa t^3/(3h)}\right]_{-\rho}^{\rho}GM,\\
c_0&=3^{-1/6}\Gamma(1/3),\qquad
c_1=3^{1/6}\Gamma(2/3).
\end{aligned}
\tag{9}
$$

Here $R_hE_hF$ is an explicit correction to the outgoing envelope, in addition to the unitary ray dressing at the physical endpoints. Subtracting it gives

$$
\boxed{
\begin{aligned}
P_P\widetilde S_hR_hF-R_hE_hF
={}&c_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{7/6}R_hMF\\
&-ic_0|\kappa|^{-1/3}h^{4/3}
R_h\left(Q+V-\frac{GM}{2\kappa}\right)F
+O_{L^2}(h^{35/26}).
\end{aligned}
}
\tag{10}
$$

Since $35/26=4/3+1/78$, the error is smaller than the second displayed order. Ray dressing alone does not generally remove (9): its two $M$ terms have sizes $h^{31/26}$ and $h^{33/26}$, and its $GM$ term has size $h^{17/13}$. All exceed $h^{4/3}$. In the actual specialization below, $M=0$ and hence $E_h=0$.

## Ray dressing

Before the resonant transformation put

$$
\widehat C(t)=W_P(t)^*C_{Pk}(z_k(t))W_k(t),
\qquad
\widehat C(t)\Pi=A_2t^2+A_3t^3+O(t^4),
\tag{11}
$$

and write $\delta(q_k(t))=\kappa t^2+\mu t^3+O(t^4)$. The divided coefficient

$$
F_P(t)=\frac{\widehat C(t)\Pi}{\delta(q_k(t))}
\tag{12}
$$

is smooth at zero, with

$$
F_P(0)=\frac{A_2}{\kappa},\qquad
\dot F_P(0)=\frac{A_3}{\kappa}-\frac{\mu A_2}{\kappa^2}.
\tag{13}
$$

Choose a skew-adjoint finite-fiber matrix $S(t)$ with

$$
S_{Pk}(t)=-W_P(t)F_P(t)W_k(t)^*,
\qquad S_{kP}(t)=-S_{Pk}(t)^*,
\tag{14}
$$

and other entries zero. Fixed phase localization can be inserted without altering the contact jets. Under the exact unitary $T_h(t)=e^{hS(t)}$, the transformed Hamiltonian is $T_h^*H_hT_h-ihT_h^*\dot T_h$. Its first interblock symbol is

$$
\widetilde C_{Pk}(t,z)=C_{Pk}(z)+\delta(x)S_{Pk}(t),
\tag{15}
$$

which proves (4). All second-order terms of this transformation must be retained. At the contact their source column is particularly simple:

$$
\boxed{
V=B_{2,Pk}(z_*)\Pi+i\dot F_P(0),
\qquad -iV=\mathcal R_P,
\qquad
\mathcal R_P=\dot F_P(0)-iB_{2,Pk}(z_*)\Pi.
}
\tag{16}
$$

Indeed, the terms $[\operatorname{diag}B_j,S]_{Pk}$ cancel the derivatives of $W_P$ and $W_k$ in $-i\dot S_{Pk}$. The principal double commutator vanishes at the scalar contact. The order-$h$ time-dependent dressing is kept exactly at both endpoints; it is not discarded as an $O(h)$ error.

For a direct finite-derivative formula let $v_*=X_{p_k}(z_*)$ and extend the Hessian of $\delta$ by zero in momentum directions. Since $d_zC_{Pk}(z_*)\Pi=0$,

$$
\begin{aligned}
A_2&=\frac12d_z^2C_{Pk}(z_*)[v_*,v_*]\Pi
-i\,d_zC_{Pk}(z_*)[v_*]B_k(z_*)\Pi,\\
M&=d_z^2C_{Pk}(z_*)[v_*,Z]\Pi
-d_z^2\delta(z_*)[v_*,Z]\frac{A_2}{\kappa}
-i\,d_zC_{Pk}(z_*)[Z]B_k(z_*)\Pi,\\
Q&=\frac12\left(
d_z^2C_{Pk}(z_*)[Z,Z]^w\Pi
-d_z^2\delta(z_*)[Z,Z]^w\frac{A_2}{\kappa}
\right).
\end{aligned}
\tag{17}
$$

Terms containing the source-flow acceleration or its linearization multiply $d_zC\Pi$ and vanish. The source internal term $-i\,d_zC[Z]B_k\Pi$ does not follow from $d_zC\Pi=0$ and must be checked separately. Formulae (13), (16), and (17) reduce the entire coefficient to phase-space Hessians, cubic ray jets, exact first-order internal transport, and the local second-order symbol.

These are the appropriate jets for comparing coefficient frames. After the leading oscillator and half-density identification has been applied exactly, an additional order-$h$ frame change alters the first coefficient by

$$
C_{Pk}\longmapsto C_{Pk}+\delta T_{Pk}.
\tag{18}
$$

At a quadratic contact it sends $A_2\mapsto A_2+\kappa T_{Pk}(z_*)\Pi$. The two added Hessian terms in (17) cancel, so $M$ and $Q$ are unchanged. The complete transformation of $B_2$ includes its commutator with the diagonal first coefficient and the Hamilton derivative of $T$; these cancel the corresponding derivative of the added divided coefficient in (16). Thus $\mathcal R_P$ is unchanged as well. A bare second derivative of $C$ is not invariant; its ray-renormalized version in (17) is. This argument concerns the prepared packet transformed with the exact leading frame and endpoint maps, not a newly imposed constant polarization in another frame.

## PDE proof

Only finitely many ordered moments of the fixed Schwartz envelope are used; eight weighted position/momentum moments suffice after increasing the local symbol seminorm bound. Propagation by the exact diagonal Hamiltonians preserves the corresponding semiclassical centered-moment estimates on the shrinking interval. This follows from their commutator equations and the bounded derivatives of the localized symbols, as in [the transverse packet proof](transverse-crossing-wavepacket.md#packet-estimate).

First pull the source coupling back along the exact diagonal source propagator. Taylor expansion at $z_k(t)$, scalar Heisenberg transport, and central fiber transport give, after the unitary contact rescaling,

$$
\widetilde C_{Pk}\,U_k(t,0)R_hF
\ \leadsto\ \sqrt h\,tMF+hQF+r_C(t),
\qquad
\|r_C(t)\|\le C_F\left(\sqrt h\,t^2+h|t|+h^{3/2}\right).
\tag{19}
$$

The center term is identically zero by (4), not merely bounded by $O(t^2)$. The $O(h)$ correction to scalar Egorov transport is multiplied by the source first jet, which is $O(t)$; the corresponding error is contained in $h|t|$. The spatial variation of the internal transport contributes to the same bound. Weyl Taylor expansion gives exactly the $Q$ in (5), including mixed position/momentum ordering. The $hB_2$ term in the interaction generator contributes $hVF$ with integrated error $O(h\rho^2+h^{3/2}\rho)$.

It remains to compare the two exact diagonal propagators on these degree-one and degree-two packet profiles. Remove the scalar center phase $\Phi(t)=\int_0^t\delta(q_k(s))ds$. In the source scalar frame the relative generator has the form

$$
A_{\mathrm{rel}}(t)=\frac{t}{\sqrt h}G+R(t),
\qquad
\|R(t)f\|_{\mathcal H_m}
\le C\left(1+\frac{t^2}{\sqrt h}\right)\|f\|_{\mathcal H_{m+3}},
\tag{20}
$$

where $\mathcal H_m$ is a weighted Schwartz norm. To see the leading term, expand $\delta(q_k(t)+\sqrt h\,y)-\delta(q_k(t))$ and use $\nabla\delta(q_k(t))=t\nabla^2\delta(x_*)\xi_*+O(t^2)$. The quadratic packet term divided by $h$ is bounded between these weighted scales and belongs to $R$. Source-flow linearization errors have the same bound.

Since $\rho^2/\sqrt h=o(1)$, moment propagation and two Duhamel expansions in (20) yield

$$
\mathcal W_{Pk}(t)
=I+\frac{it^2}{2\sqrt h}G
+O_{\mathcal H_{m+8}\to\mathcal H_m}
\left(|t|+\frac{|t|^3}{\sqrt h}+\frac{t^4}{h}\right).
\tag{21}
$$

This is an estimate on the indicated weighted profiles; $G$ is not asserted to be a bounded operator on all of $L^2$. Multiplying (21) by $\sqrt h\,tM+hK$ produces the term $it^3GM/2$ in the first Born integrand. The remaining integrated errors are bounded by

$$
C_F\left(
\sqrt h\,\rho^3+h\rho^2+h^{3/2}\rho
+\rho^5+\frac{\rho^6}{\sqrt h}
\right).
\tag{22}
$$

Replacing $\Phi(t)$ by $\kappa t^3/3$ gives the same upper bound: $\Phi(t)-\kappa t^3/3=O(t^4)$, and the largest resulting absolute error is $\rho^6/\sqrt h$. Thus no unsupported frozen-position phase replacement is being used.

The second Dyson term containing two $C$ factors has zero $P\leftarrow k$ block by the graph hypothesis. On the prepared source the first action of the full $C$ is $O(t^2+\sqrt h)$: central ray darkness gives the first summand and packet width gives the second. Boundedness of subsequent localized $C$ factors then bounds the third and higher terms by

$$
C_F\left(\rho^5+\sqrt h\,\rho^3\right).
\tag{23}
$$

Terms involving one $hB_2$ and another interaction contribute at most $O(h\rho^2)$; further terms are smaller. At $\rho=h^{4/13}$ the largest term in (22) is $h^{35/26}$. This proves (7) for the PDE with its exact diagonal reference.

Finally, integration by parts on the cubic oscillatory tails gives

$$
\begin{aligned}
I_0&=c_0|\kappa|^{-1/3}h^{1/3}+O(h\rho^{-2}),\\
I_1&=ic_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{2/3}
+\left[e^{i\kappa t^3/(3h)}
\left(\frac{h}{i\kappa t}-\frac{h^2}{\kappa^2t^4}\right)\right]_{-\rho}^{\rho}
+O(h^3\rho^{-7}),\\
I_3&=\frac{h}{i\kappa}\left[t e^{i\kappa t^3/(3h)}\right]_{-\rho}^{\rho}
-\frac{h}{i\kappa}I_0.
\end{aligned}
\tag{24}
$$

The last identity is exact. The multiplied remainders are $h^2\rho^{-2}=h^{18/13}$ and $h^{7/2}\rho^{-7}=h^{35/26}$. Substitution proves (9)–(10), including the sign and the ordered relative-phase correction.

## Actual jet

Let $k=T$ be the complete decorated triangle source, $P$ the long-pair output, and $\Pi=\Pi_u$ the central-ray derivative kernel for bend direction $u$. The actual dark vectors have the form

$$
\psi_C=\left((K_{+,u}\widehat\otimes I)C,
-(I\widehat\otimes K_{-,u})C\right).
\tag{25}
$$

Here $C$ may be entangled with the full Cartan Clifford module. We make an explicit axis-adapted preparation choice. Keep the mass-normalized Cartesian slow coordinates, but put $e(x)=(c_3-c_1)/|c_3-c_1|$ and choose a smooth local $g(e)\in\operatorname{Spin}(9)$ taking the reference axis $e_0$ to $e$. Apply its exact unitary $\mathscr U_j(e)$ to every root oscillator fiber and to the Cartan fiber. The coefficient calculation uses the resulting frame with reference axis $e_0$; the physical prepared section includes $\mathscr U_T(e(x))\psi_C$. This is a position-dependent physical polarization. Keeping a constant laboratory polarization defines a different packet family, to which the conclusion below is not asserted to apply. The subsequent physical and off-resonant identifications are those of [the second-order comparison](second-order-band-dressing.md) and [its local virtual-symbol theorem](local-virtual-band-coefficient.md).

Two additional identities beyond first-derivative darkness are needed:

$$
\boxed{
d_z^2C_{PT}(z_*)[v,w]\Pi_u=0,
\qquad
d_zC_{PT}(z_*)[v]Y_T\Pi_u=0.
}
\tag{26}
$$

The following argument records their scope instead of inferring them from the scalar ray cancellation.

For the internal identity, the Clifford defect $R_A$ of the one-orientation splitting satisfies $K_v^*R_AK_u=0$ for every $u,v$. Indeed, this operator anticommutes with all source Clifford generators and would have to be a scalar multiple of source parity; it is odd, whereas source parity is even. Hence

$$
K_v^*Y_WK_u=\lambda(v\cdot u)Y_U.
\tag{27}
$$

The two orientations and their opposite long spectators then cancel on (25). This proves $L_{P,v}Y_T\Pi_u=0$ for every bend $v$, not only the classical bend $u$. The mixed-bend identities used here are recorded in [the factorized channel calculation](factorized-crossing-channel.md#long-pair-moment).

For the spatial Hessian, the occupation support of the first-order merging symbol is

$$
C_{PT}=\left(J_+^*\widehat\otimes I,
I\widehat\otimes J_-^*\right),
\tag{28}
$$

where each splitting $J_\pm$ is fast-fermion-even and acts trivially on the Cartan factor. Transverse inversion in the equivariant root frame gives $J_\pm(-z)=-J_\pm(z)$. For the positive orientation every long mode has inversion sign $-$ and every two-short mode has sign $+$; for the negative orientation the sign is $(-1)^{N_B}$ and an even splitting changes $N_B$ by an odd number. Thus all transverse–transverse second derivatives vanish at collinearity.

Axial–axial derivatives vanish because $C_{PT}$ is identically zero along the axial collinear locus. For axial–bend derivatives, [the aspect-ratio connection](aspect-ratio-vertex.md) gives, for either orientation and each length parameter $\ell$,

$$
(\partial_\ell K_v^*)K_u
=\frac12(\partial_\ell\lambda)(v\cdot u)I.
\tag{29}
$$

These scalar terms cancel between the two summands of (25). Common translations add nothing.

The common-axis-rotation direction requires the preparation just specified. Write $s(x)=(a(x),b(x),z_0(x))$ for the two axial lengths and the transverse bend expressed in the reference-axis frame, with $z_0=g(e)^{-1}z$. Rotational covariance gives the actual multiplication coefficient in that frame as

$$
C_{\mathrm{co}}(x)
=\mathscr U_P(e(x))^*C_{\mathrm{lab}}(x)\mathscr U_T(e(x))
=C_{\mathrm{shape}}(s(x)).
$$

The bend-parity and aspect-ratio arguments prove $d_sC_{\mathrm{shape}}\Pi_u=0$ and $D_s^2C_{\mathrm{shape}}\Pi_u=0$. Therefore the full Cartesian chain rule gives

$$
D_x^2C_{\mathrm{co}}[v,w]\Pi_u
=D_s^2C_{\mathrm{shape}}[D_xs\,v,D_xs\,w]\Pi_u
+d_sC_{\mathrm{shape}}[D_x^2s(v,w)]\Pi_u=0.
$$

This includes an axis rotation paired with a true bend, even though the bend coordinates have nonlinear mixed derivatives. It does not infer the mixed derivative from vanishing on the collinear locus alone. In laboratory variables the derivative of the exact prepared section $\mathscr U_T(e(x))\psi_C$ supplies the source-frame term; dropping that term would invalidate this argument. This proves the spatial part of (26) in the stated prepared-packet convention.

The first-order interoccupation symbol is independent of slow momentum in this frame throughout the regular neighborhood. The rootwise Berry connection changes only one root occupation by zero or two. In the orbital–slow term, $[t_r,\xi_r]_{ab}=(\xi_r^b-\xi_r^a)t_{ab,r}$ is paired with $p_{ab}$, so its two fast factors lie on the same root. It cannot make the three-root occupation change from triangle to pair. The cubic orbital, three-root Yukawa, and three-root Gauss-spin contributions that do connect them contain no slow momentum; density and ordering terms preserve the same count restriction. This is the support argument used in [the simple packet realization](simple-crossing-wavepacket.md). Consequently the mixed and pure momentum Hessians in (26) vanish as well.

For the initially transverse symmetric contact used below, $\dot e(0)=0$. The added axis-frame connection contracted with the contact velocity therefore vanishes, so $B_T(z_*)=Y_T$. Packet variation of that connection multiplies the already vanishing $C(z_*)$ in the candidate first transported jet. Equations (17) and (26) therefore give

$$
\boxed{A_2=0,\qquad M=0,\qquad Q=0.}
\tag{30}
$$

Although the raw Hessian proof used the fixed-$e$ frame, (18) shows why (30), as a ray-renormalized statement, persists in the actual order-$h$ identified effective frame. Merely citing invariance of the first derivative would not suffice for this step.

## Complete consequence

At equal unit spacing take $c_1=-e$, $c_2=0$, $c_3=e$, $u\perp e$, $|u|=1$, and the trace-zero initial velocity $\xi=(-\nu u/3,2\nu u/3,-\nu u/3)$ with $\nu\ne0$. Follow the actual incoming triangle principal Hamiltonian trajectory, including its evolving momentum. This is precisely the initially transverse symmetric trajectory used above: removing the common center from the fixed-endpoint bend gives the displayed initial velocity. Its gap has $\kappa=-\nu^2$. Use the same canonical off-resonant, internal-transport, and divided-coupling endpoint convention as [the complete contact calculation](complete-dark-contact-coefficient.md#result).

Along this symmetric center ray $e(t)=e_0$, so the leading axis rotation $g(e(t))$ is constant. Importing the canonical second coefficient into the axis-adapted packet frame introduces no missing $P\leftarrow T$ term. The first Moyal correction to the multiplication coefficient $hC_{PT}$ is zero because $C_{PT}$ is momentum independent. Principal kinetic/frame terms and their derivatives preserve root occupation parity and cannot make the required three-root change; the same support restriction applies to the momentum-dependent first-order terms in their frame correction. The extra order-$h$ axis connection contracted with $\xi_*$ is zero, so it also supplies no additional virtual contact term. The canonical $B_{2,PT}$ and its divided-coupling invariant are consequently the ones used in (16).

The complete calculation establishes, on the whole coefficient domain $U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C$,

$$
\boxed{
\mathcal R_PJ_u=0,
\qquad J_uC=\frac{\psi_C}{\sqrt8},
\qquad J_u^*J_u=I,
\qquad \dim(U_+\widehat\otimes U_-)=256.
}
\tag{31}
$$

Its Ward argument includes the slow Cartan momentum, the moving source inclusion, and the spatial Moyal term. These are the same actual trajectory and second-order symbol entering (16); no frozen-momentum or fast-only charge substitution is needed. The earlier [bosonic-output cancellation](long-pair-dark-contact-coefficient.md) is one compression of (31).

Combining (7), (16), (30), and (31), for every fixed Schwartz coefficient envelope $\mathcal C(y)$ with arbitrary Cartan entanglement and $F(y)=J_u\mathcal C(y)$,

$$
\boxed{
\left\|P_P\widetilde S_hR_hF\right\|=O(h^{35/26})=o(h^{4/3}).
}
\tag{32}
$$

Here $P_P$ retains every long-pair polarization. No transverse endpoint subtraction is required, because $M=0$. The resonant unitary (14) is still part of the input and output convention. The conclusion concerns the long-pair block after the stated exact diagonal reference transport and resonant endpoint identification; a bare endpoint measurement must retain the latter map.

For the actual physical statement, prepare the incoming model packet by the exact diagonal evolution to $-\rho$, apply $T_h(-\rho)$, and then apply the energy-filtered second-order physical dressing and the exact leading oscillator/half-density identification. At the outgoing endpoint apply their adjoints, $T_h(\rho)^*$, and the exact diagonal return to the contact fiber before $P_P$. These maps define the prepared source and the measured amplitude in (32).

The [second-order band theorem](second-order-band-dressing.md#result) gives an $O(h^2)$ propagation comparison for these dressed, filtered endpoints. The [local virtual coefficient](local-virtual-band-coefficient.md#use-and-limit) identifies its complete local $B_2$, including the actual complement correction, with generator error $O(h^3)$. Inside that finite band, retain every occupation at contact energy $4$, including the accidental occupations. The remaining finite blocks have a uniform local fast gap. The bounded-symbol conjugation $\exp(hS_1^w+h^2S_2^w)$ removes their off-block terms through order $h^2$: solve the finite fiber Sylvester equations first for $S_1$ against $H_{1,\mathrm{off}}$, then for $S_2$ against the resulting second coefficient. Its defect is $O(h^3)$ after energy localization. The $S_2$ term has zero diagonal principal compression, and the Weyl derivative term from $S_1$ is off diagonal, so the contact cluster coefficient is precisely the canonical one in [the vertex convention](second-order-crossing-vertex.md#convention). These endpoint transformations are included in the stated off-resonant identification.

The spectral filters are kept at this precision. Choose the retained cutoff $\phi=1$ on a fixed neighborhood of the common total principal packet energy $E_*=|\xi_*|^2/2+4$ and of the nearby cluster phase support, and keep the actual tube map $\mathcal J_h=\chi(H_h^{\mathrm{tube}})W_h\phi(A_{\mathrm{eff},h})$ exactly as in the band theorem. Its zero extension is the full-space preparation; the actual tube filter is not silently replaced by a full-space cutoff. If $U_h$ is the finite-band normal-form unitary and $H_{\mathrm{nf},h}=H_{\mathrm{cl},h}\oplus H_{\mathrm{rest},h}$, its localized energy-graph defect of order $h^3$ gives, on the nested-localized packet $f_h$,

$$
\phi(A_{\mathrm{eff},h})U_hf_h
=U_h\phi(H_{\mathrm{cl},h})f_h+O(h^3)
=U_hf_h+O(h^3).
$$

The first equality follows from the almost-analytic resolvent identity with nested interior phase cutoffs; graph-resolvent bounds require only fixed powers of $|\operatorname{Im}z|^{-1}$. The second equality uses $(1-\phi(H_{\mathrm{cl},h}))f_h=O(h^\infty)$ for the fixed Schwartz packet microlocalized where the cluster cutoff is identically one. This $O(h^\infty)$ assertion is made only after the cluster normal-form identification, not for the full-band filter acting on a bare cluster vector. Apply the same argument to $\phi^2$, and use $\mathcal J_h^*\mathcal J_h=\phi(A_{\mathrm{eff},h})^2+O(h^4)$ for the outgoing adjoint. Thus no physical filter is removed with a merely $O(h)$ estimate: the filter and endpoint Gram errors here are $O(h^3)$ and $O(h^4)$, respectively.

Finite weighted packet moments make fixed-cutoff tails arbitrarily small; the interior full-space comparison is included in the second-order theorem. All of these errors are smaller than $h^{35/26}$. Denoting the physical prepared and reconstructed outgoing amplitude just defined by $\mathcal A_{P,h}^{\mathrm{phys}}(F)$, one obtains

$$
\boxed{\|\mathcal A_{P,h}^{\mathrm{phys}}(J_u\mathcal C)\|=O(h^{35/26}).}
\tag{33}
$$

This is the full-space physical prepared-packet consequence, not only a finite-dimensional ray equation. It applies to all $256$ fast coefficient directions with the full Cartan module at the specified equal-spacing symmetric contact. Later nonzero passage orders, other contact geometries, fixed-angular-sector normalization, and the global outgoing radiation map remain unresolved. In particular, the established $h^{5/6}$ double-short-pair transfer and the long-pair cancellation (32) are compatible: they concern different outgoing occupation blocks.
