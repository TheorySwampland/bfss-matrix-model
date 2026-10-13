# Complete dark contact coefficient

Date: 2026-10-14. Status: a coefficient-level Ward argument proving cancellation of the complete endpoint-renormalized order-$h^{4/3}$ long-pair scalar-ray coefficient on the decorated central-ray kernel. It retains the slow Cartan momentum, the moving source inclusion, and the spatial Moyal term. A new mixed Bose/Fermi calculation supplies an explicit complementary block. This is a local ray result, not a BFSS packet, scattering, or point-spectrum conclusion; the deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full.

## Result

Use the canonical fixed-$e$ frame and off-resonant normal form of [the second-order crossing vertex](second-order-crossing-vertex.md). Start at $c_1=-e$, $c_2=0$, $c_3=e$, with a unit transverse bend $\eta$ and trace-zero initial velocity

$$
\xi(0)=\left(-\frac\nu3\eta,\frac{2\nu}3\eta,-\frac\nu3\eta\right),
\qquad \nu\ne0.
\tag{1}
$$

Follow the actual incoming triangle principal Hamiltonian trajectory. In particular, the slow momentum evolves with its Hamiltonian force; it is not frozen along an artificial straight curve.

Let $K_\pm=K_{\pm,\eta}$ be the actual splitting derivatives at this base point. The normalized dark embedding is

$$
J_\eta C=\frac1{\sqrt8}
\bigl((K_+\widehat\otimes I)C,
 -(I\widehat\otimes K_-)C\bigr),
\qquad J_\eta^*J_\eta=I,
\qquad \Pi=J_\eta J_\eta^*.
\tag{2}
$$

Its coefficient domain is the entire long-pair fast space

$$
\mathcal E_P=U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C,
\qquad \dim(U_+\widehat\otimes U_-)=256.
\tag{3}
$$

All Bose/Fermi decorations and the full Cartan module are retained. Denote by $\mathcal R_P$ the invariant divided-coupling coefficient of [renormalized dark passage](renormalized-dark-passage.md), in the same internal and endpoint frame. Then

$$
\boxed{\mathcal R_PJ_\eta=0.}
\tag{4}
$$

The earlier [bosonic-output cancellation](long-pair-dark-contact-coefficient.md) was one compression of (4). Equation (4) includes every long-pair polarization and every coefficient in (3), including all three matched Cartan classes of the frozen equal-spacing model. It does not assert vanishing of higher ray coefficients or of spatial packet contributions.

## Principal charge

The adopted exact charge algebra implies $[H_h,Q_{h,v}]=0$ for each real spinor parameter $v$. Apply the same canonical off-resonant unitary to the Hamiltonian and charge, and write their local Weyl symbols as

$$
H_h=H_0+hH_1+h^2H_2+\cdots,
\qquad Q_{h,v}=q_{0,v}+hq_{1,v}+h^2q_{2,v}+\cdots.
\tag{5}
$$

The leading Hamiltonian and charge preserve occupation labels:

$$
(H_0)_j=\lambda_j I_j,
\qquad
q_{0,v}=E_v+\sum_{A,i}\theta_C^A(\gamma^iv)\xi_i^A.
\tag{6}
$$

Here $E_v$ is the full fast oscillator charge, and the second term is the slow Cartan momentum. This term cannot be discarded in a transport Ward identity. At (1), put $\zeta=\theta_{11}-2\theta_{22}+\theta_{33}$. Then

$$
q_{0,v}=E_v-\frac\nu3\zeta(\gamma(\eta)v),
\qquad q_{0,v}^{\,2}=\left(4+\frac{\nu^2}{3}\right)|v|^2.
\tag{7}
$$

The Cartan normalization is $\{\zeta_\alpha,\zeta_\beta\}=6\delta_{\alpha\beta}$.

On the long-pair fast space the sixteen $E_\alpha$ form an irreducible complex Clifford representation of dimension $256$. In the convention of [the decorated Ward tensor](decorated-yukawa-vertex.md#clifford-relation), they are $-2q_{+,A}$ and $-2P_{f,+}\widehat\otimes q_{-,A}$, up to a common harmless charge sign. The two sets supply the two eight-dimensional spinor chiralities.

The established splitting identity intertwines these fast charges through each summand of (2). Since $J_\eta$ is even and acts identically on the Cartan factor, it also intertwines the slow term. Therefore

$$
\boxed{q_{0,T}(0)J_\eta=J_\eta q_{0,P}(0).}
\tag{8}
$$

Self-adjointness and $J_\eta^*J_\eta=I$ imply $[q_{0,T}(0),\Pi]=0$. Equation (8) is a statement about the full principal charge, not an identification of the internal Yukawa generator with a fast-only supercharge.

## Source inclusion

Write $G_j=(H_1)_{jj}$ for the complete diagonal subprincipal symbol. The diagonal order-$h$ coefficient of the exact commutator in (5) is

$$
\boxed{[G_j,q_{0,j}]-iX_{\lambda_j}q_{0,j}=0.}
\tag{9}
$$

Indeed, $[H_0,q_1]_{jj}=0$, and the first Moyal commutator with the scalar $\lambda_j$ is $-iX_{\lambda_j}q_{0,j}$. This uses occupation diagonality and does not require the triangle principal energy to be spectrally isolated from the other retained occupations.

Let $\gamma(t)$ be the incoming Hamiltonian phase-space trajectory, $\dot\gamma=X_{\lambda_T}$, and let $i\dot U_j=G_j(\gamma(t))U_j$, $U_j(0)=I$. Equation (9) proves

$$
\frac d{dt}\bigl(U_T^*q_{0,T}(\gamma(t))U_T\bigr)
=U_T^*\bigl(X_{\lambda_T}q_{0,T}+i[G_T,q_{0,T}]\bigr)U_T=0.
\tag{10}
$$

Thus the transported source charge is constant and preserves the fixed $\Pi$ by (8). This constancy has been derived using the actual source force and the complete $G_T$, rather than assumed from the frozen event generator.

It is useful to retain the source inclusion itself:

$$
I(t)=U_T(t)J_\eta,
\qquad \dot I=-iG_TI,
\qquad q_{0,T}(\gamma(t))I(t)=I(t)q_D,
\qquad q_D=q_{0,P}(0).
\tag{11}
$$

For the target evaluated on this same incoming trajectory, (9) gives

$$
\frac d{dt}\bigl(U_P^*q_{0,P}(\gamma(t))U_P\bigr)
=U_P^*\bigl(X_{\lambda_T}-X_{\lambda_P}\bigr)q_{0,P}U_P.
\tag{12}
$$

The gap $\delta=\lambda_P-\lambda_T$ and its full phase-space differential vanish at the collinear contact. Hence the derivative in (12) is zero there. The target charge is not asserted to be constant away from the event on the source trajectory.

## Contact Ward identity

Suppress the spinor parameter and set

$$
C=(H_1)_{PT},\qquad B=(H_2)_{PT},\qquad a=(q_1)_{PT}.
$$

The off-diagonal order-$h$ identity from (5) is

$$
\boxed{q_{0,P}C-Cq_{0,T}=\delta a.}
\tag{13}
$$

The first Moyal commutator of $H_0$ and $q_0$ is occupation diagonal, so it supplies no additional term to (13).

Define a divided map only on the fixed coefficient domain (3):

$$
\widehat F(t)=\frac{U_P(t)^*C(\gamma(t))I(t)}{\delta(\gamma(t))}.
\tag{14}
$$

The numerator vanishes at least quadratically, by the dark-source condition. No bright column is divided. Equations (11) and (13) imply

$$
\widehat q_P\widehat F-\widehat Fq_D=U_P^*aI.
\tag{15}
$$

Differentiate (15) at the contact and use (12). The complete source-inclusion derivative is retained in

$$
\boxed{
q_D\widehat F'(0)-\widehat F'(0)q_D
=\bigl(X_{\lambda_T}a+iG_Pa-iaG_T\bigr)(0)J_\eta.
}
\tag{16}
$$

In particular, the last term on the right is exactly the derivative of $I(t)$; it is not omitted by treating $\Pi$ as an invariant projection in the original moving frame.

Use the Poisson convention $\{u,v\}=u_\xi v_c-u_c v_\xi$. At order $h^2$, the same exact commutator gives, at the contact,

$$
\begin{aligned}
q_D B-Bq_{0,T}(0)
&=-i\bigl(X_{\lambda_T}a+iG_Pa-iaG_T\bigr)+\mathscr M,\\
\mathscr M&=\frac1{2i}
\bigl(\{H_1,q_0\}-\{q_0,H_1\}\bigr)_{PT}.
\end{aligned}
\tag{17}
$$

The factor multiplying $q_2$ is $\delta(0)=0$. The second Moyal term made only from $H_0,q_0$ is diagonal. Also all interoccupation $H_1$ entries vanish at the collinear point, so the ordinary $[H_1,q_1]_{PT}$ terms are exactly $G_Pa-aG_T$. These observations account for every term used in (17).

Combining (16)–(17), with $\mathcal R_PJ_\eta=\widehat F'(0)-iB(0)J_\eta$, yields the required full transport identity

$$
\boxed{
[q_D,\mathcal R_PJ_\eta]=-i\mathscr M J_\eta.
}
\tag{18}
$$

The right side is the potential obstruction to a homogeneous Ward identity. It must be evaluated rather than inferred to vanish from the earlier fast splitting relation.

## Spatial obstruction

In the fixed-$e$ representation the triangle-to-long-pair first-order coefficient $C$ is independent of the slow momentum. The order-$h$ terms that contain that momentum or the rootwise Berry connection cannot make its three-root occupation change. Also $\partial_\xi q_0$ is the same Cartan Clifford multiplier in every occupation. Consequently

$$
-i\mathscr M J_\eta
=\frac12\sum_\mu
\left[(\partial_{c_\mu}C)(\partial_{\xi_\mu}q_{0,T})
+(\partial_{\xi_\mu}q_{0,P})(\partial_{c_\mu}C)\right]J_\eta.
\tag{19}
$$

The all-bend cross Gram is

$$
K_{\pm,v}^*K_{\pm,\eta}=4(v\cdot\eta)I.
$$

The two orientations in (2) therefore cancel toward the long pair for **every** transverse bend:

$$
L_{P,v}J_\eta=0\qquad\text{for all }v\perp e.
\tag{20}
$$

Derivatives tangent to the regular collinear locus vanish because $C$ itself vanishes on that locus. Transverse bends and these tangents exhaust the center variations. Thus $(\partial_cC)J_\eta=0$ in every direction. The Cartan multiplier commutes with the even Cartan-independent $J_\eta$ and $\Pi$. Equation (19) vanishes, giving

$$
\boxed{[q_{0,P}(0),\mathcal R_PJ_\eta]=0.}
\tag{21}
$$

This is also the identity in the endpoint convention of the divided-coupling theorem. If its endpoint generator has $S_{PT}\Pi=-U_P^*CU_T\Pi/\delta$, (15) says, with charge coefficients in that same internal interaction frame,

$$
(\widehat q_1+[\widehat q_0,S])_{PT}\Pi=0.
\tag{22}
$$

At the contact, $\delta=d\delta=0$, so this endpoint change does not alter the first spatial jet that killed (19). Hence (21) has not confused a bare coefficient with a differently dressed charge or measurement.

## Coefficient support

The remaining step is to record which operators can occur in $\mathcal R_PJ_\eta$. For the family of initial velocities (1), its exact dependence has the form

$$
\boxed{
\mathcal R_P(\nu)J_\eta
=\nu A\otimes I_C+N,
\qquad N=\sum_m N_m\theta_C^m.
}
\tag{23}
$$

Here $A$ is even in fast fermion parity, and every $N_m$ is fast-odd. The matrices in (23) are independent of $\nu$. The equation is about the invariant coefficient before multiplication by the scalar Airy factor $|\kappa|^{-1/3}$.

The following support argument proves (23), including the absence of Cartan-quadratic terms.

The raw symmetric-bend vertex has only odd powers of $z$ in all four $BB,FF,BF,FB$ blocks. Its cubic jet contributes a Cartan-independent term proportional to $\nu^3/\kappa=-\nu$. The exact internal third derivative contains terms with two event Yukawa operators, which could have two Cartan factors. They vanish on the **complete** source kernel by the actual identities

$$
L_{P,\eta}J_\eta
=L_{P,\eta}Y_TJ_\eta
=L_{P,\eta}Y_T^2J_\eta=0.
\tag{24}
$$

The derivative of the complete diagonal generator at the event is proportional to $\nu$ and is fast-odd with one Cartan generator. The occupation-diagonal Berry term is zero in the horizontal planar frame; the orbital–slow derivative is a $\pm2$ squeeze and has zero occupation compression. Therefore the remaining internal cubic term, divided by $\kappa=-\nu^2$, is independent of $\nu$ and contains one Cartan generator. Common-length acceleration only modifies the scalar multiple of the leading splitting map, whose long-pair action in (24) is zero. The principal gap's cubic coefficient is zero for (1).

For $B=(H_2)_{PT}$, count the parity of total fast excitation number. The triangle has three quanta and the long pair two, so a surviving monomial must have odd fast degree; contractions remove two factors and preserve this parity. At the event, the eliminated momentum consists of $h$ times an orbital term of fast degree two, a slow-momentum term of degree one, and spin terms with either two fast fermions or one fast fermion and one Cartan generator. Their square has the following possible odd-degree cross terms:

| Term | Slow-momentum degree | Cartan degree | Fast fermion parity |
| --- | ---: | ---: | --- |
| Orbital–slow | 1 | 0 | Even |
| Two-fast-spin–slow | 1 | 0 | Even |
| Orbital–Cartan-root-spin | 0 | 1 | Odd |
| Two-fast-spin–Cartan-root-spin | 0 | 1 | Odd |

Every term with two Cartan generators, or two slow factors, has even fast degree and cannot join these occupations. The quartic potential, density and ordering corrections have even fast degree or insufficient root support.

The virtual coefficient is $-PH_1R H_1P$. At the event $H_1=Y_{\rm CR}+Y_3+\nu B_\eta$, with fast degrees $2,3,2$, respectively. The Cartan–root Yukawa term has one Cartan generator; $Y_3$ and the Berry term have none. Only $Y_3Y_{\rm CR}$ and $Y_3B_\eta$, in either order, have odd fast degree. They give exactly the two classes in (23). In particular $Y_{\rm CR}^2$, with its possible two Cartan generators, is excluded. The projected first Moyal correction from the canonical off-resonant normal form is zero in the constant occupation-label frame, as in the preceding second-order note. This exhausts the relevant coefficient support without claiming a formula for every $H_2$ entry.

## Clifford closure

Use the unnormalized charge at (7), written for each of the sixteen parameters as

$$
q_{0,P,\alpha}(0)=F_\alpha+\nu S_\alpha,
\tag{25}
$$

where the $F_\alpha$ generate the irreducible fast $\mathrm{Cl}_{16}$ and $S_\alpha$ is a Cartan-odd multiplier. Equation (21) holds for every nonzero real $\nu$. Substituting (23) makes it a polynomial identity in $\nu$.

Its constant term is $[N,F_\alpha]=0$. This ordinary commutator imposes **anticommutators** on the fast coefficients. Since fast and Cartan odd operators anticommute,

$$
[N,F_\alpha]
=-\sum_m\{N_m,F_\alpha\}\theta_C^m.
\tag{26}
$$

Linear independence of the Cartan Clifford generators gives $\{N_m,F_\alpha\}=0$ for every $m,\alpha$. In an irreducible even-dimensional complex Clifford representation, the common anticommutant is the span of the chirality operator, here the total fast fermion parity $P_f$. Indeed $N_mP_f$ would commute with every $F_\alpha$ and hence be scalar. But $P_f$ is fast-even, whereas each $N_m$ is fast-odd. Thus

$$
N=0.
\tag{27}
$$

The next polynomial coefficient gives $[A,F_\alpha]=0$, so $A$ is scalar on the entire $256$-dimensional fast space. It has no Cartan factor by (23). The previously established bosonic compression of $\mathcal R_PJ_\eta$ is zero for all Cartan vectors, so that scalar is zero. This proves (4).

The use of all $\nu$ is legitimate even though $\nu=0$ is not a quadratic crossing: the coefficient functions in (23) extend polynomially to zero, and their identity is obtained on the open set $\nu\ne0$. No crossing theorem at zero velocity is invoked.

## Mixed block

A direct new calculation illustrates why a fermionic extension cannot simply reuse the bosonic cubic coefficient. Put $r=\sqrt{1+z^2}$, $\alpha=\arctan z$, $s_\alpha=\sin(\alpha/2)$ and $J_i=\gamma^\eta\gamma^i$ on the appropriate short-root chirality. The exact mixed splitting coefficients are

$$
\begin{aligned}
V_{BF,\eta}(z)=V_{FB,\eta}(z)
&=\frac{(2r+1)s_\alpha}{\sqrt{2r}}I,\\
V_{BF,f}(z)=V_{FB,f}(z)
&=\frac{s_\alpha}{\sqrt{2r}}J_f,\qquad f\perp\eta.
\end{aligned}
\tag{28}
$$

The Yukawa term supplies the coordinate amplitude times $s_\alpha J_i$. The gauge-spin term supplies $z\cos(\alpha/2)\eta_i/\sqrt{2r}$; the identity $z\cos(\alpha/2)=(r+1)s_\alpha$ gives (28). Contracting both mixed outputs with their initial derivative yields

$$
\boxed{
V_F(z)^*K_F=\frac{(3r+5)s_\alpha}{\sqrt r}I
=\left(4z-\frac74z^3+O(z^5)\right)I.
}
\tag{29}
$$

Its cubic coefficient is $-7/4$, whereas the bosonic coefficients were $-3/2$ and $-5/4$.

The canonical slow-momentum-linear second-order splitting block is

$$
\boxed{
Q_{BF,i}^{(\nu)}=Q_{FB,i}^{(\nu)}
=\frac{i\nu}{\sqrt2}\left(\eta_iI+\frac14J_i\right),
\qquad K_F^*Q_F^{(\nu)}=\frac{11i\nu}{4}I.
}
\tag{30}
$$

The direct slow–spin contribution is $i\nu\eta_iI/\sqrt2$. The virtual short-root pair at energy $E+2$ contributes $i\nu J_i/(4\sqrt2)$. These are the required two terms; the bosonic orbital–slow vertex cannot transfer the fast fermion. Equation (30) and (29) obey $-7/4+11/4=1$, matching the scalar sum of the bosonic raw and second-order contractions. Thus their two-orientation difference cancels on arbitrary decorated coefficients. This directly confirms the momentum-linear part of the general argument in a new block.

The momentum-independent Cartan-odd coefficient is not individually zero. For example, with $\rho$ the chirality projection of $\theta_{11}-2\theta_{22}+\theta_{33}$, an explicit long-boson-to-mixed-short calculation gives

$$
(K_F^*Q_{\mathrm{const},B})\eta=-\frac12\rho,
\qquad (K^*G'_{W,z}K)_{FB}\eta=-\rho.
\tag{31}
$$

The first expression has direct orbital–spin contribution $-9\rho/8$ and virtual contribution $+5\rho/8$. A fermionic long spectator requires both the $+4$ creation and $-4$ annihilation virtual branches; their CAR commutator restores the same spectator-identity coefficient. Equation (31) is a selected compression, not a full $H_2$ formula. Its half-contact relation is consistent with (27), where this nonzero Hamiltonian term cancels the corresponding internal-transport jet.

## Scope

Equation (4) removes the complete order-$h^{4/3}$ endpoint-renormalized long-pair **scalar-ray** coefficient on this equal-spacing central dark kernel. The fast-only Ward tensor was used only to identify the leading charge action and the all-bend kernel. The decisive steps were the full momentum-dependent charge transport, the vanishing spatial Moyal obstruction, and the coefficient support in (23).

This does not set the actual second-order Hamiltonian vertex to zero, does not restore exact invariance of the frozen auxiliary subspace in the full Hamiltonian, and does not give an all-orders selection rule. The subsequent [second-order packet theorem](second-order-dark-wavepacket.md) evaluates the spatial jets in an explicit axis-adapted preparation and combines them with (4). Other contact geometries, higher ray orders, normalized angular projection and the connection to an escaping asymptotic channel remain separate questions. No positive eigenvalue or radiation conclusion follows from this cancellation.

The later [generic contact theorem](generic-dark-contact-coefficient.md) extends this scalar-ray cancellation to every regular positive spacing and every trace-zero, zero-angular-momentum initial velocity with nonzero bend. It retains common-axis rotation and axial drift. Its exact transpose–reflection symmetry replaces the selected bosonic compression in the final scalar-vanishing step; it does not extend the corresponding packet statement or give an all-orders cancellation.
