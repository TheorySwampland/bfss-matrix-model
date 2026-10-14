# Stationary contact retained passage

Date: 2026-10-14. Batch: 042. Status: a finite-$h$ selected passage estimate for the complete retained positive-flux Poisson equation, and its reconstructed physical Poisson jet. The error is $O(h^{11/8})=o(h^{4/3})$ on the fixed smooth source family below. The scalar shape flow, regular angular focus, and both original endpoint rows are included. Correction to an exact full-space stationary solution and global outgoing matching remain separate. The unit [ENTRY](../ENTRY.md) was read in full.

The finite-symbol coefficient is [the Clifford angular symbol](stationary-contact-clifford-angular-symbol.md). The source is [the stationary source family](stationary-contact-source-family.md), and the competing internal histories are bounded in [the selected-history calculation](stationary-contact-selected-history.md). This note supplies the through-focus scalar and operator estimates needed to combine them. It does not reuse the former longitudinal energy-envelope remainder.

## Result

Fix $R_0>0$, $E>2\sqrt2R_0$, and a sufficiently small fixed regular shape neighborhood. Write $z=(R,C)$ and

$$
g_C=1+C^2/R^2,\qquad
\nu_E(z)=\sqrt{\frac{2(E-FR)}{g_C}},\qquad
v_E(z)=g_C\nu_E(z),\qquad F=2\sqrt2,
\tag{1}
$$

$$
a=R/\sqrt2+\sqrt{3/2}\,C,\quad
b=R/\sqrt2-\sqrt{3/2}\,C,\quad
\alpha(z)=\frac34(a^{-1}+b^{-1}),\quad
\kappa(z)=\alpha(z)v_E(z)^2.
\tag{2}
$$

All these positive quantities have fixed lower bounds on the chosen support. Let $g_\epsilon$ be the fixed normalized odd shape profile, with the exact compensated Weyl lift, in [the source definition](stationary-contact-source-family.md#central-datum). The source coefficient is

$$
a_{E,\epsilon}(z,\omega)=|S^7|^{-1/2}
g_\epsilon(z)T(z,\omega),
\qquad L_\omega(z)T(z,\omega)=0.
\tag{3}
$$

The entire ordinary type $\Lambda=(6,6,6,0)$, physical sign $-1$, both triangle orientations, and all Clifford decorations are retained. The complete contact cluster also retains the exceptional occupations. The central principal data have $q=0$, $p_q=\nu_E(z)\omega$, and $p_R=p_C=0$. The actual scalar flow transports these data to the incoming section; zero shape momentum is not imposed again there.

Put

$$
\rho=h^{5/16},\qquad r_*=h^{3/5}.
\tag{4}
$$

Let $\mathscr O_{E,h}^{(2)}$ be the selected $T\to D$, Cartan-$(3,0,0)$ contact observation of the retained positive-flux equation, with the original exact endpoint rotations and complete two-row source and output identifications from [the Poisson map](stationary-contact-poisson-map.md#endpoint-convention). The superscript records the actual second-order physical reconstruction; it does not truncate the finite-matrix propagator. Then

$$
\boxed{
\mathscr O_{E,h}^{(2)}a_{E,\epsilon}
=h^{4/3}\mathcal V_{E,h}
\bigl[g_\epsilon\mathsf K_E\bigr]
+O_{E,\epsilon}(h^{11/8}).}
\tag{5}
$$

Here $\mathcal V_{E,h}$ is the matched outgoing scalar and flux identification, isometric to the stated precision, and $\mathsf K_E(z)$ is a smooth finite coefficient in the common physical fiber convention. It includes every contact value of order $h$ in the interaction equation, including root, flux, canonical second-order, and connection contributions. An off-center term is not dropped merely because it vanishes at $(R_0,0)$.

At the central shape, the exact coefficient is

$$
\mathsf K_E(R_0,0)=
c_0\sqrt\chi\,\kappa_0^{-1/3}\nu_0^{-1}
P_{C,3}\left(A+\frac Q\alpha\right),
\quad
c_0=3^{-1/6}\Gamma(1/3),\quad \chi=\frac32,
\tag{6}
$$

with the angular derivative $A$ and full quadratic Yukawa value $Q$ calculated in the preceding batch. Its Gram is

$$
\mathsf K_E(R_0,0)^*\mathsf K_E(R_0,0)
=m_0^2I_\sigma,
\qquad
m_0^2=\frac{4\lambda_0\chi c_0^2}{\nu_0^2\kappa_0^{2/3}}>0.
\tag{7}
$$

Consequently, for sufficiently small fixed $\epsilon$ and then sufficiently small $h$, the source-family argument gives

$$
\|\mathscr O_{E,h}^{(2)}a_{E,\epsilon}\|
\ge\frac{m_0}{2}h^{4/3}.
\tag{8}
$$

The physical reconstructed fields in (5) satisfy $(\mathbb H_h-E)u=O(h^3)$ in the central patch. Thus (5) is also a statement about their actual physical Cauchy jets. An exact full-space stationary solution is not substituted for those jets in this theorem.

## Exact scalar radial expression

The fixed ordinary type and the finite retained fiber give a fixed finite angular representation. In a Cartesian normal lift, the complete scalar operator is

$$
H_j^{\mathrm{sc}}=
\frac12\left(p_R^2+p_C^2+p_q^2+
R^{-2}\sum_{i=1}^8M_i^2\right)+\frac{6h^2}{R^2}+V_j,
\qquad M_i=Cp_i-q_ip_C.
\tag{9}
$$

Write $r=|q|$ and flatten the radial measure by $r^{-7/2}$. On a spherical harmonic of degree $l$, set

$$
c_l=l(l+6)+\frac{35}{4}.
\tag{10}
$$

The identities $q\cdot p_q\mapsto rp_r+7ih/2$ and $p_q^2\mapsto p_r^2+h^2c_l/r^2$ give, with the original operator ordering,

$$
\boxed{
\sum_iM_i^2\mapsto
(Cp_r-rp_C)^2+h^2\left(\frac{C^2c_l}{r^2}-\frac72\right).}
\tag{11}
$$

For example, before flattening,

$$
\sum_iM_i^2=C^2p_q^2+r^2p_C^2
-2C(q\cdot p_q)p_C+ih(8Cp_C+q\cdot p_q),
\tag{12}
$$

which directly verifies the ordering constant in (11). Hence the exact scalar radial expression is

$$
\boxed{
H_{j,l}^{\mathrm{sc}}=
\frac12\left[p_R^2+p_C^2+p_r^2+
R^{-2}(Cp_r-rp_C)^2\right]+V_j
+\frac{h^2g_Cc_l}{2r^2}+\frac{17h^2}{4R^2}.}
\tag{13}
$$

The finite angular representation may contain several $l$ values; each is kept. The singular centrifugal expression is never bounded separately at the focus. The regular finite partial-wave solution supplies its domain and cancellation there. The matrix axis connection and all other diagonal internal terms are included in the finite-matrix Poisson equation, not in the scalar abbreviation (13).

## Actual phase and transverse transport

On the outgoing radial branch away from zero, let $c_j(r,z,\zeta)$ be the positive normal root of the principal part of (13), without the order-$h^2$ centrifugal term. The branch is uniformly noncharacteristic. Solve the Hamilton--Jacobi equation

$$
\partial_rS_j=c_j(r,z,\partial_zS_j),
\qquad S_j(0,z)=0.
\tag{14}
$$

The principal symbol is invariant under $(r,\zeta)\mapsto(-r,-\zeta)$. Uniqueness of the local solution therefore gives $S_j(-r,z)=-S_j(r,z)$. In particular,

$$
S_j(r,z)=\nu_E(z)r+s_{j,3}(z)r^3+O(r^5),
\qquad \partial_zS_j=O(r),
\tag{15}
$$

with uniform bounds after every fixed number of $z$ derivatives. These phases retain the shape force. For example, the central physical flow has

$$
p_R(t)=\left(\frac{C^2\nu_E^2}{R^3}-F\right)t+O(t^3),
\qquad
p_C(t)=-\frac{C\nu_E^2}{R^2}t+O(t^3),
\tag{16}
$$

while $q(t)=v_Et\omega+O(t^3)$ and the shape positions change by $O(t^2)$.

Use the convention

$$
\delta=V_D-V_T=\alpha(z)r^2+O(r^4)>0.
\tag{17}
$$

For a common scalar normal pencil $a p^2/2+bp+V_j-E$, its roots satisfy

$$
p_T-p_D=\frac{2(V_D-V_T)}{v_T+v_D}.
\tag{18}
$$

Thus the relative outgoing phase is positive:

$$
S_T-S_D=\frac{\alpha(z)}{3v_E(z)}r^3+O(r^5).
\tag{19}
$$

In the source Hamilton time, $r=v_Et+O(t^3)$, this is $\kappa(z)t^3/3+O(t^5)$. This sign agrees with (6).

The scalar shape transport after extracting $e^{iS_j/h}$ is the half-density transport generated by $-\partial_\zeta c_j(r,z,\partial_zS_j)$. Its velocity is $O(r)$. The difference of the two occupation velocities is $O(r^3)$: the potential difference begins at $r^2$, its momentum derivative at the central zero-shape-momentum Lagrangian has an additional factor $r$, and $\partial_zS_T-\partial_zS_D=O(r^3)$. Therefore their relative shape diffeomorphism and half-density differ from the identity by $O(r^4)$.

On fixed smooth $g_\epsilon J$, this last statement is an $O_{\mathcal G}(r^4)$ amplitude bound, not an operator-norm replacement of a propagator by a phase. The actual relative scalar Fourier integral operator consists of the phase (19), this smooth relative transport, and its semiclassical amplitude. Conjugating the tangential scalar operator by $e^{iS_j/h}$ leaves, beyond the transport equation, $h$ times a differential or properly localized pseudodifferential operator bounded between a fixed finite number of smooth amplitude graphs. Its accumulated regular amplitude error is $O(h\rho)$. Applied before an interoccupation edge, it contributes at most $O(h\rho^3)$.

The same argument handles derivatives of $g_\epsilon$: the width $\epsilon$ is fixed, so their norms enter constants and do not introduce negative powers of $h$. Unscaled derivatives of the entire oscillatory endpoint phase are not claimed to be uniformly bounded. All graph statements use semiclassical derivatives, or ordinary derivatives after extracting the displayed phase and transport.

## Inner regular matching

At a central shape label $z$, use the frozen normal scalar operator

$$
P_{\mathrm{fr},z}=\frac12g_C(z)|hD_q|^2+FR-E.
\tag{20}
$$

Its regular Poisson family is the finite-harmonic Herglotz integral

$$
\mathcal H_{E,h}f(z,q)=
N_{E,h}(z)\int_{S^7}e^{i\nu_E(z)q\cdot\omega/h}
f(z,\omega)\,d\omega,
\qquad
N_{E,h}=\left(\frac{\nu_E}{2\pi h}\right)^{7/2}v_E^{-1/2},
\tag{21}
$$

up to the fixed incoming/outgoing Maslov convention. Its large-$r/h$ radial waves have unit flux. The finite spherical harmonic expansion gives the regular Bessel solution of order $l+3$. Its flattened regular branch behaves as $r^{l+7/2}$ at zero.

The comparison includes the full frozen occupation-diagonal internal generator, including any nonzero constant connection. In each momentum direction its first factor is $\exp[-i(q\cdot\omega)G_{j,0}(z,\omega)/v_E(z)]$, together with the fixed root and flux normalization. Keeping its first Taylor term with a bounded second-order remainder would give the same estimates. Omitting this factor leaves an $O(r_*)$ field mismatch, which is too large for the outer estimate below.

On (21), with this internal factor and the fixed shape profile, one has

$$
hD_z=O_{\mathcal G}(r+h).
\tag{22}
$$

The full scalar shape kinetic energy and the cross term in (13) therefore have residual $O(r^2+hr+h^2)$ against the frozen normal equation. The potential correction is $O(r^2)$. Variation of the internal coefficient from its frozen value contributes $O(hr)$, and the included frozen internal factor leaves only an $O(h^2)$ quadratic error. Consequently

$$
\|(B_{j,h}-E)u_{j,\mathrm{fr}}\|_{\mathcal G}
\le C\,(r^2+hr+h^2)
\tag{23}
$$

in unit-flux normalization on $r\le r_*$, with a fixed larger graph understood.

The regular Bessel Green kernel has size $C/h$ on this finite angular family. To see the absence of an origin loss, its radial kernel is a constant of order $1/h$ times a product of regular $J_{l+3}$ and outgoing $H_{l+3}^{(1)}$ factors, each multiplied by $\sqrt{r/h}$. When both radii are below $h$, their product is bounded by a constant times

$$
\frac{r_>}{h}\left(\frac{r_<}{r_>}\right)^{l+7/2}\le1.
\tag{24}
$$

The large-argument bounds and the mixed regime give the same uniform bound. The scaled conormal at $r=r_*$ satisfies the corresponding bound. Equivalently, a finite cover by Cartesian momentum cones uses the uniformly noncharacteristic retained one-way equation and its $1/h$ source estimate; the regular finite-harmonic solution patches those cones through the focus. This is a finite-matrix local estimate and does not invert the full BFSS complement.

Integrating (23) gives the matching error

$$
\boxed{
\varepsilon_{\mathrm{in}}\le
C\left(\frac{r_*^3}{h}+r_*^2+hr_*\right)
=O(h^{4/5}).}
\tag{25}
$$

This comparison constructs the actual retained regular Poisson family with the central amplitude (3); the frozen normal field is used only in the inner matching region. The actual scalar positive-flux propagation is used outside it.

## Angular outer term

The centrifugal term in (13) shifts the positive radial root by

$$
-\frac{h^2g_Cc_l}{2v_r r^2}.
\tag{26}
$$

Along the central Lagrangian, $g_C/v_r=\nu_E(z)^{-1}+O(r^2)$. Regular Bessel matching consequently gives the universal first outgoing angular correction

$$
-\frac{ih}{2\nu_E r}
\left(\Delta_{S^7}-\frac{35}{4}\right)T.
\tag{27}
$$

The incoming radial branch has the reversed sign and reversed spatial direction. The regular Cartesian matching in (21) includes both halves of the signed trajectory.

The remainder of (27) at $r_*$ is $O((h/r_*)^2)=O(h^{4/5})$. Its local vertex remainder on $r_*\le r\le\rho$ is $O(h^2/r)$ and integrates to $O(h^2|\log h|)$. The smooth correction to $g_C/v_r$ contributes $O(hr)$ to the field and a smaller first-edge error. Angular pieces of the order-$h$ axis connection can give an amplitude $O(h|\log r|)$; after the off-diagonal factor $r$ their integral is $O(h\rho^2|\log h|)$, also below the final error. The finite angular representation controls every angular derivative in these statements.

The exact identity

$$
L_q\mathcal H_{E,h}[T]
=\frac{ih}{\nu_E}\mathcal H_{E,h}[A],
\qquad
A=\sum_iL_i\nabla_{S,i}T,
\tag{28}
$$

fixes the coefficient and sign. The sphere-divergence term is proportional to $L_\omega T=0$. Combining the vertex $ihA/\nu_E$ with the positive-flux Born factor $-i\sqrt\chi\,dr/v_E$ gives

$$
c_0\sqrt\chi\,\kappa(z)^{-1/3}\nu_E(z)^{-1}
h^{4/3}A
\tag{29}
$$

before adding the internal value terms. The scalar $35/4$ in (27) annihilates the dark column after multiplication by $L_\omega$.

Both source and detector field errors in (25) and (27) propagate with bounded positive-flux norm. They are occupation-diagonal matching errors. Hence they multiply the interoccupation passage norm, rather than an order-one identity block. Including the original endpoint rotations, that norm is bounded by

$$
C\left(\rho^2+h|\log h|+\frac h\rho\right)=O(\rho^2).
\tag{30}
$$

The last equality uses $h/\rho=h^{11/16}\le\rho^2=h^{10/16}$. Thus the total matching contribution is

$$
\boxed{O(h^{4/5}\rho^2)=O(h^{57/40})=o(h^{4/3}).}
\tag{31}
$$

Inside $r_*$, the exact dark identity (28) and the retained frozen internal transport give a first-edge bound $O(h+r^2)$. The selected inner contribution, including the scalar comparison error, is bounded by

$$
C\left(hr_*+r_*^3+\frac{r_*^5}{h}\right)
=O(h^{8/5}+h^{9/5}+h^2).
\tag{32}
$$

This estimate uses the regular focus, not a continuation of the singular outgoing radial wave to zero. An unselected estimate $O(r_*^2)$ would be insufficient.

## Uniform interaction graph

After removing the exact occupation-diagonal scalar and internal Poisson evolution, write the finite-cluster equation in the form

$$
i\partial_t v=(C^I(t)+hB^I(t)+h^2R_h^I(t))v.
\tag{33}
$$

Here $B$ includes the full canonical second coefficient and root and flux corrections. A fixed compact phase localization provides bounded realizations between the finitely many semiclassical Cartesian graph spaces needed below.

On the outer annulus the smooth Cartesian first vertex is $O(r)$. Positive-root conversion only inverts uniformly positive sums of normal velocities. The radial angular conversion has the harmless bound $O(h/r)$ on fixed angular graphs. The actual scalar and internal flux maps preserve these graphs; in the inner region use the regular finite-angular Cartesian construction above. Consequently

$$
\eta_h:=\int_{-\rho}^{\rho}
\|C^I(t)\|_{\mathcal G_m\to\mathcal G_{m-1}}\,dt
\le C\bigl(\rho^2+h|\log h|\bigr)=O(\rho^2),
\tag{34}
$$

while the integrals of the fixed-graph norms of $B^I$ and $R_h^I$ are $O(\rho)$. All finitely inserted angular coefficients remain in a fixed finite angular enlargement. Their Cartesian and oscillator graph norms are bounded; no isolated norm of $r^{-2}\Delta_{S^7}$ is used at zero.

The exact first-order occupation star makes the pure two-$C$ $T\to D$ term zero. The remaining competing terms, including exceptional return, obey

$$
O(\rho^6+h\rho^3+h^2\rho^2+h^2\rho).
\tag{35}
$$

These are the exact Duhamel bounds of [the selected-history proof](stationary-contact-selected-history.md#exact-occupation-support), now with its scalar graph input (34) supplied. Endpoint sandwiches of a two-$C$ term cost only $(h/\rho)\eta_h^2=O(h\rho^3)$. A first $hB$ contact value is retained in the leading coefficient below; its smooth variation and Weyl remainder cost $O(h\rho^2+h^2|\log h|)$.

## Matched first action

Pull the fields back by the actual shape and half-density transports of (14)--(19), including the full diagonal internal evolution. On the fixed smooth profile, the transported classical first vertex has an expansion

$$
q(t,z)J=a_2(z)t^2+a_3(z)t^3+O_{\mathcal G}(t^4).
\tag{36}
$$

The linear term vanishes by pointwise darkness. The coefficients contain the moving aspect-adapted source and all connection terms. At the symmetric contact, Cartan selection gives $a_2=0$ and the selected $a_3$ is the quadratic Yukawa value from the preceding symbol calculation. Away from that shape, a quadratic coefficient is allowed.

The first angular term and every smooth order-$h$ contact value have the form $h\,a_0(z)$. This includes the first $hB$ term in (33), without requiring its off-center contact value to vanish. The relative shape pullback differs by $O(t^4)$; its action on $g_\epsilon$ and $J$ therefore lies in the stated remainder or in higher powers. The regular quantum shape remainder contributes $O(h\rho^3)$ after one edge. Apart from the matching error (31), the selected first-action remainder is bounded by the integrals of

$$
C\left(h|t|(1+|\log h|)+|t|^4+
\frac{h^2}{|t|}\right)
\quad\text{on the outer region}.
\tag{37}
$$

The classical value term is divided by the exact relative scalar frequency, not just its quadratic approximation. In the common flow coordinate put $\Phi'(t,z)=\delta_E(t,z)$, where

$$
\delta_E=t^2(\kappa+\kappa_1t+O(t^2)).
\tag{38}
$$

The symmetric radial Hamilton--Jacobi convention gives $\kappa_1=0$; retaining it makes the formula independent of a smooth choice of signed flow coordinate. Then

$$
\frac{qJ}{\delta_E}
=\frac{a_2}{\kappa}
+t\left(\frac{a_3}{\kappa}-\frac{\kappa_1a_2}{\kappa^2}\right)
+O_{\mathcal G}(t^2).
\tag{39}
$$

The exact integration-by-parts identity is

$$
-i\int e^{i\Phi/h}qJ\,dt
=-h\left[e^{i\Phi/h}\frac{qJ}{\delta_E}\right]
+h\int e^{i\Phi/h}\partial_t\left(\frac{qJ}{\delta_E}\right)dt.
\tag{40}
$$

The original inverse-gap endpoint map cancels the displayed outer boundary. In the raw root graph, (18) and the first root vertex have the same velocity denominator, so their quotient is exactly $C/(V_D-V_T)$. Against the separately flux-normalized diagonal waves, the vertex is $-C/\sqrt{v_Dv_T}$ and the quotient acquires the factor

$$
\gamma_E=\frac{v_D+v_T}{2\sqrt{v_Dv_T}}=1+O(r^4).
\tag{40a}
$$

The complete two-row lift of the original endpoint carries this same factor. Even an estimate of its difference from one costs only $O(h\rho^3)$ on the unrestricted first endpoint action. Tangential ordering and the full Cauchy derivative are accounted for by the endpoint estimate below. Thus (40) uses the original endpoint convention rather than a newly chosen amplitude normalization.

The constant $a_2/\kappa$ differentiates to zero. The surviving constant bulk amplitude is $h$ times the sum of $a_0$ and the displayed linear coefficient of (39), with the fixed Born sign. The smooth $O(t)$ remainder costs $O(h\rho^2)$. The artificial inner value boundary costs $O(hr_*+r_*^3)$; paired incoming and outgoing constant terms cancel to this accuracy. The inner angular term is treated directly by (32), rather than divided by a gap vanishing at zero.

After this cancellation, replacement by the cubic phase costs at most $O(\rho^5)$ for a general $O(t^4)$ phase remainder; the actual symmetric phase (19) improves this to $O(\rho^6)$. Extending the cubic integral to the whole signed line costs $O(h^2\rho^{-2})$. These statements concern the divided dark amplitude. An unweighted replacement of the entire scalar propagator by its cubic phase would have a much larger error.

The resulting constant coefficient is precisely the complete smooth $\mathsf K_E(z)$ in (5). At $(R_0,0)$ the first $hB$ value, the fast-only shape variation of $J$, and the other central value terms are excluded by the Cartan selection in [the Poisson symbol calculation](stationary-contact-poisson-map.md#central-cartan-selection). The remaining terms are (29) and $Q/\alpha$ with the same sign, proving (6).

## Original Cauchy endpoint

On $r\asymp\rho$ let $G_\rho=T_\rho=\exp(hS_\rho)$ with the original coefficient $S_{jk}=-C_{jk}/(V_j-V_k)$. Uniformly on the fixed shape support,

$$
\partial_q^k\partial_z^\ell S_\rho=O(\rho^{-1-k}),
\quad
G_\rho-I=O(h/\rho),
\quad
[hD,G_\rho]=O(h^2\rho^{-2}).
\tag{41}
$$

Every required semiclassical derivative preserves these bounds, since $h/\rho\to0$. At the scalar-symbol level the full kinetic term commutes with $S_\rho$, while $hC+h[V,S_\rho]=0$. Kinetic commutators, differentiated endpoint factors, and the full second coefficient therefore give

$$
G_\rho^*P_{\mathrm{ret}}G_\rho-P_{\mathrm{diag}}
=O_{\mathcal G}(h^2\rho^{-2}).
\tag{42}
$$

The diagonal reference in (42) keeps the actual shape and internal terms, its subprincipal root, and its flux correction. Equivalently, for its actual normal velocities,

$$
(A_1)_{jk}=-\frac{2C_{jk}}{v_j+v_k},
\qquad [r,S_\rho]_{jk}=+\frac{2C_{jk}}{v_j+v_k}.
\tag{43}
$$

The first graph defect cancels and the derivative $-ih\partial_nG_\rho$ remains in the lower Cauchy row. The positive and negative normal roots have a fixed gap, so factorization introduces no inverse contact gap beyond (41).

Use the scaled physical Cauchy pair

$$
\left(\gamma_0u,\frac{2}{ih}\gamma_1u\right),
\qquad \gamma_1u=\frac{h^2}{2}\nabla_nu.
\tag{44}
$$

Its positive/negative flux graph matrix and inverse are uniformly bounded. The full physical density and frame maps are included. Consequently the preparation, positive-flux extraction, and their inverses each differ from the matched diagonal references by at most

$$
\boxed{O(h^2\rho^{-2})=O(h^{11/8}).}
\tag{45}
$$

There is no extra $1/h$ loss in the scaled norm (44). An unscaled conormal extractor does contain that factor and cannot be assigned the same norm bound. The exact $G_\rho$ is retained in (40): its selected boundary of size $h\rho$ must cancel, rather than be placed in (45).

## Error and physical scope

Combining the preceding estimates gives, for a constant depending on the fixed shape profile and finite graph orders,

$$
\begin{aligned}
\|R_{E,\epsilon,h}\|\le C_{E,\epsilon}\bigl(&
h^2\rho^{-2}
+h\rho^2(1+|\log h|)+\rho^5+h^2|\log h|\\
&+h^{4/5}\rho^2+hr_*+r_*^3+r_*^5/h\\
&+\rho^6+h\rho^3+h^2\rho^2+h^2\rho\bigr)
\le C'_{E,\epsilon}h^{11/8}.
\end{aligned}
\tag{46}
$$

The strict difference $11/8-4/3=1/24$ proves the required little-$o$ estimate. All source and detector graphs are fixed semiclassical Cartesian, energy, and oscillator graphs. Constants may grow when $\epsilon$ is reduced, but $\epsilon$ is fixed before the limit in $h$.

The actual finite-source reconstruction through order two maps this retained calculation to smooth physical fields in the operator domain, with central stationary residual $O(h^3)$ and the physical Cauchy pair (44). The original filtered reconstruction has the same required jets in the fixed endpoint convention. This justifies the physical Poisson-jet interpretation of (5); it does not identify an approximate stationary field with an exact one by time-dependent Duhamel.

The separate [local stationary Schur correction](local-stationary-schur-correction.md) supplies an exact local correction of this $O(h^3)$ physical residual. Its physical $H_h^2$ size is $O(h^2)$ and its complete scaled Cauchy size is $O(h^{3/2})$, which is smaller than the remainder in (5). Combining that result with this note preserves the leading local observation. The correction may change the prescribed incoming pair by that controlled amount; it is not asserted to preserve that pair exactly. The retained theorem above and the exact correction theorem have separate proofs: the latter handles the nonlocal exact Schur term, rather than replacing it by the finite-order symbol used here. A global outgoing exterior identification remains a further problem.
