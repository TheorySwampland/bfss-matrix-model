# Fixed-type crossing packet

Date: 2026-10-14. Batch: 030. Status: directly normalized fixed-type preparation, exact shape kinetic reduction, and an actual local double-short passage calculation. The new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full. An odd tangential Hermite factor enforces the disconnected Weyl condition at equal spacing.

## Result

Use the ordinary and contact-stabilizer types

$$
\Lambda=(6,6,6,0),\qquad \sigma=(6,0,0),\qquad
d_\Lambda=4\,744\,224,\quad d_\sigma=714.
\tag{1}
$$

The dark inclusion and the two stabilizer embeddings constructed in [the angular seed](angular-crossing-seed.md) give the Hilbert–Schmidt unit coefficient

$$
T_0=d_\sigma^{-1/2}J_{e_2}i_CI_0^*
\in\operatorname{Hom}_{\operatorname{Spin}(7)}(V_\Lambda,\mathcal F_T).
\tag{2}
$$

This note uses (2) directly in the multiplicity space. It does not divide any previously estimated coherent-packet error by a shrinking projection norm.

Fix equal regular short spacings \(a_0>0\), normal momentum radius \(\nu>0\), and

$$
\chi=\frac32,\quad \alpha=\frac{3}{2a_0},\quad
\kappa=\alpha\nu^2,\quad b_Y^2=\frac{24}{a_0^4},\quad
c_1=3^{1/6}\Gamma(2/3),\quad
\rho=h^{5/16},\quad \sigma_h=h^{2/3}.
\tag{3}
$$

The exactly normalized physical \(V_\Lambda\) multiplet below has contact multiplicity coefficient \(\Psi_h=g_{\sigma_h}F_h\), with a squeezed even \(R-R_0\) Gaussian, a squeezed odd \(C\) Hermite factor, and a normalized eight-dimensional normal momentum shell. For the actual inverse-gap unitary preparation at \(t=\pm\rho\), the local effective fixed-type propagator obeys

$$
\boxed{
P_D\mathscr S_{\Lambda,h}^{d}\Psi_h
=i\sqrt\chi\,c_1\kappa^{-2/3}h^{2/3}
g_{\sigma_h}L_{D,q}Y_TF_h+O_{L^2}(h^{19/16}).
}
\tag{4}
$$

All estimates are in the normalized fixed-type multiplicity space. In particular,

$$
\boxed{
\|P_D\mathscr S_{\Lambda,h}^{d}\Psi_h\|^2
=\frac{18}{a_0^4}\,3^{1/3}\Gamma(2/3)^2
\left(\frac{3\nu^2}{2a_0}\right)^{-4/3}h^{7/3}
+O(h^{113/48}).
}
\tag{5}
$$

The physical interpretation uses the Weyl-compatible lift specified below and the exact second-order energy-filtered reconstruction at both endpoints. Its \(O(h^2)\) propagation error is smaller than the error in (4). The output \(D\) is a reconstructed double-short occupation, not an established escaping channel.

## Normalized multiplicity

Write \(G=\operatorname{Spin}(9)\), \(K=\operatorname{Spin}(8)\) fixing \(e_1\), and \(H=\operatorname{Spin}(7)\) fixing \(e_1,e_2\). In a smooth contact fiber frame, set

$$
T(\omega)=U_T(k)T_0D_\Lambda(k)^{-1},
\qquad ke_2=\omega\in S^7.
\tag{6}
$$

The \(H\) intertwining property makes (6) independent of the choice of \(k\). It is smooth, has Hilbert–Schmidt norm one pointwise, and

$$
T(\omega)=J_\omega C(\omega),\qquad
L_{P\oplus D,\omega}T(\omega)=0.
\tag{7}
$$

The coefficient \(C\) retains all six vector factors from (2) and the ordinary representation on the right. It is not an invariant constant polarization.

Use a smooth isometric identification of the nearby retained occupation fibers with the contact fiber. It can be chosen equivariant under \(K\), physical color conjugation, and the discrete normalizer used below: average a metric connection over this compact symmetry and use radial parallel transport. Starting from the contact-parallel root connection preserves its zero occupation-diagonal normal value at contact under this averaging. Thus the fixed contact coefficient defines an exact section of the moving physical bundle, and the discrete action on its coefficients is constant in this trivialization.

Let \(\Omega_7=|S^7|=\pi^4/3\), and choose a real smooth annular cutoff \(\zeta\), equal to one near \(\nu\). Define

$$
\begin{aligned}
a_h(r)&=Z_h^{-1/2}(\pi h)^{-1/4}
e^{-(r-\nu)^2/(2h)}\zeta(r),\\
Z_h&=\int_0^\infty(\pi h)^{-1/2}
e^{-(r-\nu)^2/h}\zeta(r)^2\,dr,\\
\widehat F_h(p)&=\Omega_7^{-1/2}|p|^{-7/2}a_h(|p|)
T(\widehat p).
\end{aligned}
\tag{8}
$$

The Fourier transform is unitary semiclassical Fourier transform on \(\mathbb R^8\). Thus \(\|F_h\|=1\) exactly. The cutoff makes its inverse transform Schwartz for each \(h>0\). Direct differentiation on the annulus gives

$$
\|q^\mu p^\gamma F_h\|\le C_{\mu\gamma}h^{|\mu|/2},
\qquad
\|(p^2-\nu^2)^mF_h\|\le C_mh^{m/2}.
\tag{9}
$$

The exact shell identities and finite harmonic calculation are recorded in [the shell calculation](fixed-type-shell-calculation.md).

For the physical local lift, insert a fixed radial cutoff equal to one near \(q=0\), and renormalize exactly. Equation (9) makes this change \(O(h^N)\) for every fixed \(N\), also after every finite derivative used here. Equations written for the uncut shell therefore transfer to the exactly normalized local packet with \(O(h^\infty)\) errors. The cutoff is invariant under all spatial and discrete symmetries used below.

Use actual shape coordinates

$$
X=Re,\qquad Y=Ce+q,\qquad q\perp e,\qquad R_0=\sqrt2a_0.
\tag{10}
$$

The tangential envelope \(g_{\sigma_h}(R-R_0,C)\) has norm one in \(dR\,dC\), position scale \(\sigma_h\), and momentum scale \(h/\sigma_h\). It is the product of a Gaussian in \(R-R_0\) and its first Hermite excitation in \(C\), as required by the discrete condition below. A fixed cutoff even in \(C\), supported in the regular chart, and exact renormalization are included.

The density unitary is \(R^{-4}\). For \(g e_1=e\), lift a column \(v\in V_\Lambda\) by

$$
(\mathcal A_hv)(X,Y)=
\sqrt{\frac{d_\Lambda}{|S^8|}}\,R^{-4}
U(g)\Psi_h(R,C,g^{-1}q)D_\Lambda(g)^{-1}v.
\tag{11}
$$

The \(K\)-covariance in (6) makes (11) well defined. Since
\(dX\,dY=R^8dR\,d\sigma(e)\,dC\,dq\), invariance and Schur orthogonality give

$$
\boxed{\mathcal A_h^*\mathcal A_h=I_{V_\Lambda}.}
\tag{12}
$$

Equivalently, its Gram operator is scalar by \(G\)-equivariance, and its trace is \(d_\Lambda\) by (8) and the normalization of \(g_{\sigma_h}\). The same norm identity applies to every evolved or inserted equivariant body coefficient below. This is a fixed normalization factor, independent of \(h\).

## Compensated angular operator

The normal Cartesian lift is exactly equivalent to the finite radial system of [the shape operator](fixed-type-shape-crossing.md). For \(A\in\mathfrak{spin}(8)\), its compensated action is

$$
T_AF=S_A^{\mathrm{fast}}F-FJ_A^\Lambda,
\qquad
C_8(T)=-\sum_A T_A^2.
\tag{13}
$$

The singular normal operator is

$$
-\frac{h^2}{2}
\left(\partial_r^2+\frac7r\partial_r-\frac{C_8(T)}{r^2}\right).
\tag{14}
$$

It includes fast, Clifford, ordinary, and mixed angular terms. It is not the ordinary Casimir alone.

The coefficient \(C(\omega)\) is harmonic of degree six. Its left \(K\) type is \((6,0,0,0)\), its right type is \((6,6,0,0)\), and the one-row harmonic tensor product can supply that second row only at degree six. If \(C_6\) is its homogeneous harmonic extension, then

$$
T_5(x)=\frac1{18}\sum_iJ_i\partial_iC_6(x),\qquad
T_7(x)=J_xC_6(x)-|x|^2T_5(x).
\tag{15}
$$

Indeed \(\Delta(J_xC_6)=2\sum_iJ_i\partial_iC_6\) and \(\Delta(|x|^2T_5)=36T_5\). The squared sphere-norm fractions are \(1/3\) and \(2/3\). Thus the incoming Casimir eigenvalues are \(55\) and \(91\); after radial flattening the inverse-square coefficients are \(255/4\) and \(399/4\). They remain in the exact normal propagator.

The inverse Fourier–Bessel transform of (8) has, in degree \(l=5,7\), the regular behavior

$$
F_{h,l}(r)=r^l b_{h,l}(r^2),\qquad
u_{h,l}(r)=r^{7/2}F_{h,l}(r)=O(r^{l+7/2}).
\tag{16}
$$

The alternate branch \(r^{-l-5/2}\) is not square integrable. This is the inherited Cartesian endpoint, with no free boundary parameter and with zero collinear trace. No estimate below treats \(h^2C_8(T)/r^2\) as a small multiplication perturbation.

Only the incoming shell is restricted to these two harmonic degrees. Evolution is on the complete finite spaces \(\operatorname{Hom}_H(V_\Lambda,\mathcal F_j)\) in every retained occupation; connection, Yukawa, and vertex terms are not truncated to a two-degree or three-state model.

## Dark operator and Yukawa defect

Put \(A=L_{D,q}\), \(B=L_{D,p}\). Radial differentiation of (8) cancels by (7), leaving

$$
\boxed{
BF_h=0,\qquad
\widehat{AF_h}=
ih\Omega_7^{-1/2}r^{-9/2}a_h(r)
\sum_iL_{D,i}\nabla_i^ST(\omega),\qquad
\|AF_h\|=O(h).
}
\tag{17}
$$

This packet is not exactly dark in position space. Its angular derivative defect is one factor \(\sqrt h\) smaller than a generic position insertion. The shell calculation gives the sharper nonzero value
\(\|AF_h\|^2=72\lambda h^2/\nu^2+O(h^3)\), where
\(\lambda=(2a_0)^3/(2a_0^6)\).

The Yukawa norm identity applies to arbitrary source coefficients. With \(Z_i=Y_WK_i-K_iY_U\), [the internal algebra](internal-crossing-algebra.md) gives

$$
K_i^*Z_i=0,\qquad Z_i^*Z_i=b_Y^2I,\qquad K_i^*K_i=\lambda I.
\tag{18}
$$

The two terms \(Z_{+,\omega}\widehat\otimes K_{-,\omega}\) and
\(K_{+,\omega}\widehat\otimes Z_{-,\omega}\) in
\(L_{D,\omega}Y_TJ_\omega\), divided by \(\sqrt{2\lambda}\), are orthogonal even for entangled Cartan coefficients. Therefore

$$
\mathcal B(\omega)=L_{D,\omega}Y_TT(\omega),
\qquad \|\mathcal B(\omega)\|_{\mathrm{HS}}^2=b_Y^2.
$$

Writing \(f_h(r)=\Omega_7^{-1/2}r^{-7/2}a_h(r)\), differentiation yields

$$
\widehat{L_{D,q}Y_TF_h}
=ih\left[f_h'\mathcal B+
\frac{f_h}{r}\sum_iL_{D,i}Y_T\nabla_i^ST\right].
\tag{19}
$$

The leading derivative is that of the Gaussian half-density. Integration by parts in the cross term, using its real radial coefficient and compact annular support, gives

$$
\boxed{\|L_{D,q}Y_TF_h\|^2=\frac{b_Y^2h}{2}+O(h^2).}
\tag{20}
$$

This is a positive norm calculation on the normalized high-type packet, not an average of ray probabilities.

## Actual shape kinetic energy

The connection is best handled in the smooth normal Cartesian lift before using the singular radial body coordinate. Define

$$
M_a=Cp_a-q_ap_C,\qquad a=2,\ldots,9.
\tag{21}
$$

An axis rotation toward direction \(a\), at fixed laboratory \(Y\), induces
\(C\partial_{q_a}-q_a\partial_C\). The remaining rotation derivative is a finite ordinary/fast angular covariant derivative. Thus the exact reduced covariant kinetic form contains
\((M_a+h\mathcal T_a)^*(M_a+h\mathcal T_a)/R^2\), together with its \(R,C,q\) covariant derivatives. The smooth finite matrices \(\mathcal T_a\) contain the band connection and ordinary representation. This is another exact form of the metric, mechanical connection, and angular quadratic form in [the shape calculation](fixed-type-shape-crossing.md#angular-kinetic-form).

Extracting the scalar identity part after the \(R^{-4}\) density unitary gives

$$
H_{j,h}^{\mathrm{sc}}=
\frac12\left(p_R^2+p_C^2+p_q^2+
\frac1{R^2}\sum_aM_a^2\right)
+\frac{6h^2}{R^2}+V_j(R,C,|q|).
\tag{22}
$$

The \(6h^2/R^2\) term is the density correction from
\(-h^2(\partial_R^2+8R^{-1}\partial_R)/2\). In particular \(p_q^2/2\), including its full compensated Casimir, has not been moved into an error.

Uniformly gapped occupations are eliminated with their endpoint identification retained. At the symmetric contact, the extra simple occupations are retained first and then treated by the established order-\(h\) support separation, exactly as in [the actual local passage](actual-radial-crossing-packet.md). They are not silently omitted from the physical reduction. The scalar principal potentials of the \(P,T,D\) cluster are

$$
\begin{aligned}
V_P&=2\sqrt2R,& V_T&=V_P+\delta,& V_D&=V_P+2\delta,\\
\delta&=\sqrt{(R/\sqrt2+\sqrt{3/2}C)^2+(3/2)|q|^2}\\
&\quad+\sqrt{(R/\sqrt2-\sqrt{3/2}C)^2+(3/2)|q|^2}
-\sqrt2R .
\end{aligned}
\tag{23}
$$

They are exactly radial in \(q\), including the true tangential fluctuation. On the regular chart,

$$
\delta-\alpha|q|^2
=O((|R-R_0|+C^2)|q|^2+|q|^4).
\tag{24}
$$

Use the contact-parallel root frames of [the actual radial passage](actual-radial-crossing-packet.md#frame-and-coefficient). Their occupation-preserving normal Berry compression vanishes at contact; the other rootwise derivatives change one occupation by two and are off the resonant block. The Cartan slice is affine. These facts hold before type reduction. The remaining within-block terms are consequently

$$
h(Y_j+R_{B,j})+h^2R_{2,j},\qquad
R_{B,j}=O(|R-R_0|+|C|+|q|+|p_R|+|p_C|)
\tag{25}
$$

on the fixed normal momentum annulus. In particular the cross term
\(h\mathcal T_aM_a/R^2\) is included; at subprincipal order it is
\(O(|C|+|q||p_C|)\). The finite angular square and its ordering terms belong to \(h^2R_{2,j}\). Its graph bound is the inherited smooth Cartesian bound. There is no omitted singular angular term in (25).

The actual three-root interoccupation coefficient is momentum independent, odd in the normal variable, and

$$
C_{jT}=\sqrt\chi L_{j,q}+R_{C,j},\qquad
R_{C,j}=O((|R-R_0|+|C|)|q|+|q|^3),
\quad j=P,D.
\tag{26}
$$

The collinear locus is exactly \(q=0\) here, so axis fluctuations do not produce a constant vertex term.

## Scalar closure

The scalar axis term in (22) preserves a closed annihilator system. Set

$$
D_C=\frac12(Cp_C+p_CC),\qquad
v_j=r^{-1}\partial_rV_j .
$$

Direct commutation, with differential ordering retained, gives

$$
\begin{aligned}
\frac{[A,H_j^{\mathrm{sc}}]}{ih}
&=\left(1+\frac{C^2}{R^2}\right)B-\frac{D_C}{R^2}A,\\
\frac{[B,H_j^{\mathrm{sc}}]}{ih}
&=-\left(v_j+\frac{p_C^2}{R^2}\right)A+\frac{D_C}{R^2}B.
\end{aligned}
\tag{27}
$$

For example, \([A,M_a]=ihCL_{D,a}\) and
\([B,M_a]=ihL_{D,a}p_C\); symmetrizing the remaining products produces \(D_C\). Thus there is no inhomogeneous geometric source independent of \(A,B\).

The normalized moment scales are

$$
m(t)=\sqrt h+|t|,\quad
E(t)=\sigma_h+|t|\pi_h+t^2,\quad
\pi_h=h/\sigma_h,\quad \Pi(t)=\pi_h+|t|.
\tag{28}
$$

Ordered words in \(R-R_0,C,q,p_q,p_R,p_C\), for all finitely inserted families in the calculation, have position scales \(E,E,m\), bounded normal momentum, and tangential momentum scale \(\Pi\). Initially this follows from (8) and the Gaussian or Hermite envelope. Commutation through (22) propagates the bounds: normal force is linear in \(q\) with smooth higher corrections, longitudinal force is bounded, and extra kinetic velocities carry \(C^2,Cq p_C\), or \(q^2p_C\). The commutator factors \(h\) are dominated by \(\sigma_h\pi_h=h\) and the normal uncertainty scale. Matrix terms (25) preserve the same finite graph bounds by Duhamel. In particular

$$
E(\rho)=O(\rho^2),\qquad m(\rho)=O(\rho),\qquad
\Pi(\rho)=O(\rho).
\tag{29}
$$

Applying Duhamel to (27), with the same finite graph bounds also applied after tangential momentum insertions, propagates the initial \(O(h),0\) data in (17):

$$
\|AG_T(t)\Psi_h\|\le Ch,\qquad
\|BG_T(t)\Psi_h\|\le Ch|t|.
\tag{30}
$$

Here \(G_T\) is the scalar propagator of (22). The coefficient \(p_C^2\) is controlled by a fixed larger set of tangential graph moments. The estimates for those moments carry the same initial factor \(h\) because the commuted system is homogeneous in \(A,B\). The direct scalar interblock first action is therefore \(O(h\rho)\), with no \(h^{-1}\) source loss.

Arbitrarily many fixed moments control fixed chart and momentum cutoffs. At \(t=\pm\rho\), the packet is on \(|q|/(\nu\rho)=1+o(1)\) in the required weighted norms. Use \(q(t)=q+tp_q+O(t^2q+t^3p_q)\) and the smaller \(C\)-dependent kinetic terms, together with (9).

## Frozen passage

The exact product reference is

$$
H_{j,h}^{0}=\frac12(p_R^2+p_C^2)+2\sqrt2R
+\frac12p_q^2+j\alpha|q|^2+hY_j,\qquad j=0,1,2.
\tag{31}
$$

Its common tangential propagation cancels from the interaction reference. Its normal harmonic propagation retains the entire operator (14). The only change to the normalized argument in [the radial dynamics](angular-radial-crossing-dynamics.md#normalized-propagation-estimate) is the direct \(O(h\rho)\) term: the harmonic Heisenberg formula gives \(L_qG_T^0F_h=O(h)\), \(L_pG_T^0F_h=O(h|t|)\).

The relative quadratic-propagator and dilation estimates use only (9), so they apply to the present finite angular coefficient. With \(\mathscr D=q\cdot p+p\cdot q\), the endpoint-subtracted bulk operator is

$$
\sqrt\chi I_1\left[(p^2)^{-1}\mathscr D L_{D,p}-L_{D,q}\right]Y_TF_h,
\qquad
I_1=i c_1h^{2/3}(\alpha p^2)^{-2/3}+O(h/\rho).
\tag{32}
$$

Its ordered simplification also survives the nonconstant angular coefficient. Equations (8), (19) give

$$
\begin{aligned}
\widehat{(p^2)^{-1}\mathscr D L_{D,p}Y_TF_h}
&=ih\left[2f_h'\mathcal B+10\frac{f_h}{r}\mathcal B\right],\\
\left[(p^2)^{-1}\mathscr D L_{D,p}-L_{D,q}\right]Y_TF_h
&=L_{D,q}Y_TF_h+O_{L^2}(h).
\end{aligned}
\tag{33}
$$

The angular derivative in (19) contributes only to the displayed \(O(h)\) remainder. Replacing \(p^2\) by \(\nu^2\) costs \(O(h^{5/3})\); the endpoint tail costs \(h^{3/2}/\rho=h^{19/16}\). The relative-propagator remainder is \(\rho^7/h=h^{19/16}\). The new scalar defect \(h\rho=h^{21/16}\) is smaller.

The graph \(P\leftrightarrow T\leftrightarrow D\) makes the second Dyson contribution \(T\to D\) zero. The first action is bounded by \(C(h+|t|m(t))\). Third and higher terms are \(O(h\rho^3+\sqrt h\rho^4+\rho^5)\), using fixed local vertex cutoffs and the normalized weighted moments. Thus this is a full frozen-passage estimate.

## Actual comparison

The scalar difference of (22) and (31), acting on the normalized inserted families, obeys

$$
\|R_{\mathrm{sc}}u(t)\|
\le C\{Em^2+m^4+E^2+m^2\Pi^2+hm+hE\Pi+h^2\}.
\tag{34}
$$

The first two terms are the potential difference (24). The next two come from \(M_a^2\); \(hm\) and \(hE\Pi\) retain its noncommutative ordering. The density correction is \(O(h^2)\). The right side at the endpoint is \(O(\rho^4)\). One \(q\) insertion gives one further \(m(t)\), including after the finite momentum insertions used to commute the vertex.

Expand the internal rotation once. Its zeroth scalar source is controlled by (30); its first \(Y_T\) term has the additional factor \(|t|\). Weighted Duhamel, applied to one scalar propagator difference at a time, gives

$$
\begin{aligned}
&\left\|t\left[G_D(t)^*AG_T(t)
-(G_D^0(t))^*AG_T^0(t)\right]Y_T\Psi_h\right\|\\
&\qquad\le\frac{Ct^2}{h}m(t)
\{Em^2+m^4+E^2+m^2\Pi^2+hm+hE\Pi+h^2\}.
\end{aligned}
\tag{35}
$$

For the differential \(M_a^2\) term this uses its explicit ordered expansion and differentiated moments, not a multiplication-potential bound. Integration gives \(O(\rho^8/h)=O(h^{3/2})\), with smaller terms where \(\sqrt h\) replaces \(|t|\). The direct scalar terms themselves are \(O(h\rho)\).

The remaining actual coefficients have bounds

$$
\begin{aligned}
\int_{-\rho}^{\rho}\|R_Cu(t)\|\,dt
&\le C(\sigma_h\rho^2+\pi_h\rho^3+\rho^4),\\
\text{within-block correction}
&\le C(\pi_h\rho^3+\rho^4+\sqrt h\rho^3+h\rho^2),\\
\text{graph-bounded }h^2\text{ correction}
&\le Ch\rho .
\end{aligned}
\tag{36}
$$

The first two lines are \(O(h^{5/4})\). They include the finite ordinary/fast angular connection in (25); the \(h\rho^2\) term allows the small initial defect under target internal rotation. The same weighted Dyson estimates apply after these insertions. Additional order-\(h^2\) edges are already covered by the last line.

This keeps the singular normal angular operator exact, compares the scalar axis kinetic term with a vertex-weighted estimate, and retains the remaining connection at subprincipal order. An unweighted full-state propagator comparison would not suffice.

## Endpoint

Let \(D_h(t,s)\) be the exact block-diagonal propagator of the actual reduced local operator, and \(U_h(t,s)\) its full retained local propagator. On an annular cutoff \(\vartheta_\rho\) supported where \(r\asymp\nu\rho\), set

$$
\begin{aligned}
(S_\rho)_{jT}&=-\vartheta_\rho\frac{C_{jT}}{V_j-V_T},
& (S_\rho)_{Tj}&=-(S_\rho)_{jT}^*,&
T_\rho&=e^{hS_\rho},\\
\mathscr S_{\Lambda,h}^{d}
&=D_h(0,\rho)T_\rho^*U_h(\rho,-\rho)
T_\rho D_h(-\rho,0).
\end{aligned}
\tag{37}
$$

Here \(j=P,D\), and all other entries of \(S_\rho\) are zero. The gap is at least \(c\rho^2\) in absolute value on this support. The same equivariant unitary is used at both endpoints, never at the focus.

The actual/frozen inverse-gap difference satisfies the packet estimate

$$
\|(S_\rho-S_\rho^0)u\|
\le C(E(\rho)/\rho+\rho)\|u\|_{\mathrm{weighted}}
=O(\rho).
\tag{38}
$$

It contributes \(O(h\rho)\). The additional scalar defect (17) costs at most \(O(h^2/\rho^2)\) in the endpoint correction. Both generators have norm \(O(\rho^{-1})\), so their exponential remainders obey the same bound. The internally rotated source gives the additional \(\rho\) in the vertex-weighted endpoint comparison from [the actual radial passage](actual-radial-crossing-packet.md#endpoint-comparison); the differential scalar term uses (34). Hence

$$
\|P_D(\mathscr S_{\Lambda,h}^{d}
-\mathscr S_{\Lambda,h}^{0,d})\Psi_h\|
\le C\left(\rho^4+\frac{\rho^8}{h}
+h\rho+\frac{h^2}{\rho^2}\right)
=O(h^{5/4}).
\tag{39}
$$

Together (32)–(33), (39), and (20) prove (4)–(5) in the fixed-type multiplicity space.

## Discrete condition

At the symmetric contact the transposition of the endpoint colors induces an additional normalizer condition. Let \(f\perp e_1,e_2\), let \(Q=\pi(e_1,f)\) be the plane half-turn, and let \(S_f\) be reflection of the normal space in the \(f\) direction. Weyl transposition \(W_{13}\) sends \((X,Y)\) to \((-X,Y)\). Its combination \(\delta=QW_{13}\) therefore acts by

$$
\delta:(R,C,q)\longmapsto(R,-C,S_fq).
\tag{40}
$$

[The disconnected-stabilizer calculation](extremal-angular-selection.md#preparation-and-disconnected-stabilizer) proves that the induced action on the body map (2), including the right ordinary representation, is minus. Its \(K\)-equivariant extension transports that same sign from \(e_2\) to \(S_f\omega\). An even scalar envelope would fail the required physical Weyl condition.

Choose instead the normalized first odd Hermite function

$$
g_{1,\sigma_h}(C)=
\sqrt2\,\frac C{\sigma_h}
(\pi\sigma_h^2)^{-1/4}e^{-C^2/(2\sigma_h^2)}
\tag{41}
$$

and use it for the \(C\) factor of \(g_{\sigma_h}\). Its minus under \(C\mapsto-C\) cancels the minus of the angular coefficient, giving the required Weyl compatibility exactly. All moment estimates above are unchanged, and its unit norm leaves the positive coefficient (20) unchanged. Since \(C=X\cdot Y/|X|\) is rotation invariant, this multiplication preserves the ordinary type exactly.

The chart cutoff can be chosen so that the designated long root is strictly longer than the other roots throughout its support. There are then three disjoint Weyl images, one for each choice of long root; the remaining twofold normalizer is already imposed by (40)–(41). Extend by the physical finite gauge action to those images and multiply by \(1/\sqrt3\) when using the full labeled Cartan covering measure. Equivalently use the physical quotient measure. This is an exact fixed normalization, with no small-\(h\) cancellation or projection loss. Subsequent equivariant propagation, dressing, and measurement preserve this Weyl condition.

## Physical reconstruction

The packet has canonical physical color-conjugation sign \(-1\), in addition to its exact ordinary type. To check this for the Fourier preparation, distinguish the physical involution \(\mathsf C\) from the scalar shape coordinate \(C\). Fix \(g_\pi=\pi(e_1,e_2)\), and put \(O=-g_\pi|_{e_1^\perp}\). Then \(Oe_2=e_2\), and \(O\) is orthogonal. In the fixed-axis chart, physical conjugation followed by the axis identification acts on normal variables by this constant orthogonal map. Its left fiber operator is \(\mathcal A_T=\mathsf C U_T(g_\pi)\), with the compensating right action \(D_\Lambda(g_\pi)^{-1}\). [The extremal sign calculation](extremal-angular-selection.md#angular-and-conjugation-type) gives

$$
\mathcal A_T T_0D_\Lambda(g_\pi)^{-1}=-T_0.
$$

The \(K\)-equivariant extension therefore satisfies
\(\mathcal A_T T(O\omega)D_\Lambda(g_\pi)^{-1}=-T(\omega)\) on the whole sphere. The radial multiplier in (8) is invariant under \(O\). The unitary Fourier transform commutes with pullback by a fixed orthogonal transformation, and with these constant left/right fiber actions. Thus the inverse Fourier shell has the same exact negative sign. Physical conjugation leaves \(R\) and the shape coordinate \(C=X\cdot Y/|X|\) unchanged, so the odd \(C\)-Hermite factor does not change it. The Weyl extension also commutes with physical conjugation.

Apply the exact second-order energy-filtered reconstruction to this Weyl-compatible packet, including the retained off-resonant endpoint identification, on

$$
f_{\mathrm{in},h}=T_\rho D_h(-\rho,0)\Psi_h
\tag{42}
$$

and to the outgoing identification \(T_\rho D_h(\rho,0)\). Keep the fixed filters in the preparation and normalize after reconstruction. Cartesian semiclassical graph norms are bounded by (9), (28); large individual radial angular terms are used only through the exact Cartesian operator. The reconstruction has Gram error \(O(h^4)\) and propagation error \(O(h^2)\), as in [the actual squeezed-packet reconstruction](actual-radial-crossing-packet.md#physical-preparation). Choose all cutoffs, retained projectors, complementary resolvents, and energy filters equivariantly under \(G\), Weyl, and \(\mathsf C\). The exact BFSS Hamiltonian and its energy filters commute with these actions, and the reconstruction and endpoint formulas are built from these equivariant factors. Consequently the exactly normalized physical packet, its endpoint dressing, and its full evolution remain in precisely \((\Lambda,\mathsf C=-1)\).

The result concerns this specified local \(T\to D\) passage. It does not identify a global escaping channel, cover arbitrary stationary states, or decide the positive point spectrum.

## Batch 031 continuation

The [higher-pair calculation](higher-pair-crossing.md) finds a nonzero two-transfer tensor to four quanta on a single root in the same ordinary type and conjugation sign. Its selected all-bosonic input has not been identified with the actual $L_{D,q}Y_TF_h$ output above; that overlap is the next required coefficient calculation. The [half-integral packet](half-integral-crossing-packet.md) provides a different fixed-type family with a nonzero two-quantum long-pair output.

## Batch 038 continuation

The [complete contact higher-pair observation](complete-contact-higher-pair-observation.md) continues this exact normalized physical preparation, including its original filtered reconstruction and shrinking endpoint factor, to an absolutely continuous detector. The overlap is $A_D\mu_\Theta C_vh^{25/6}+O(h^{67/16})$ with nonzero coefficient. The new proof retains the actual squeezed envelope and complete competing histories; it does not change the original source or promote this packet result to stationary injectivity.
