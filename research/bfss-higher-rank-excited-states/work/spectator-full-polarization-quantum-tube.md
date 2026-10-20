# Spectator full polarization quantum tube

Date: 2026-10-20. Batch: 061. Status: a full-fiber logarithmic quantum estimate on the actual general-polarization saturation, enlarged to an all-normal \(h^{1/6}\) tube by a cubic normal form; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full perpendicular trichotomy](spectator-full-polarization-neighborhood.md), [separate scalar parity](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), and [charged quantum calculus](spectator-charged-quantum-tube.md). The companion [general polarization geometry](spectator-general-polarization-geometry.md) supplies the actual compact base and intrinsic bundle. No unchanged coefficient, certificate, or proof is rerun.

## Result

Fix a common occupied energy \(\mathcal E>0\), an oriented trace-orthonormal shear pair \(E,F\), and the shear radial asymmetry \(e_s\), with

$$
d=\|E-E_0\|_{\rm F}+\|F-E_{2c}\|_{\rm F}\le10^{-7},
\qquad 0\le e_s\le10^{-7}.
\tag{1}
$$

Impose the exact zero-charge relation

$$
\chi=\bigl|-2\operatorname{vee}[E,F]\bigr|,
\qquad \ell_a=\chi\ell_s,\qquad
\lambda_a=\rho\chi\lambda_s.
\tag{2}
$$

The energy, polarization, and eccentricity are fixed parameters. Let \(M\) be the actual compact saturated phase manifold specified below, including all occupied phases, precession, and physical rotations. Keep the complete operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)
+\mathcal V_4+hF-\zeta h^{4/3}
\tag{3}
$$

on the inherited minimal domain, with all forty-five configuration variables and the full finite Clifford fiber.

For every fixed parameter choice (1), there are positive constants \(\epsilon_0,c,C\), and fixed \(K_0,B>1\), such that for

$$
h^{1/2-\nu}\le r\le\epsilon_0h^{1/6},
\qquad 0<\nu<1/3,\qquad
L_r=\log(K_0^2r^2/h),
\tag{4}
$$

bounded invariant cutoffs \(\chi_r,\Gamma_r\) satisfy

$$
\operatorname{supp}\Gamma_r
\subset\{r/B<\operatorname{dist}(\,\cdot\,,M)<Br\}
\tag{5}
$$

and

$$
\boxed{
\begin{aligned}
\frac{ch}{L_r}\|\chi_ru\|^2
\le{}&C\|P_{h,\zeta}u\|\,\|u\|
+Ch\|\Gamma_ru\|^2\\
&+C\left(\frac{h^2}{r}+\frac{h^3}{r^3}
+h^2+\frac{h^{3/2}}{L_r}\right)\|u\|^2
+O_\nu(h^N)\|u\|^2 .
\end{aligned}}
\tag{6}
$$

Here \(\chi_r\) selects an inner full phase-space tube, and \(N\) is arbitrary. The estimate holds for every actual minimal-domain vector. It is an all-normal enlargement: the spin-three, slow perpendicular, occupied normal, and longitudinal action widths are all \(r\).

At \(r=\epsilon_0h^{1/6}\), normalized states with positive inner mass and \(\|\Gamma_ru_h\|=o(L_r^{-1/2})\) have residual at least \(ch/\log(1/h)\). Conversely, a normalized target-residual sequence

$$
\|P_{h,\zeta}u_h\|=o(h^{4/3})
\tag{7}
$$

with positive inner mass has collar squared norm at least \(c/L_r\).

The full-fiber Husimi measure of every sequence (7) satisfies

$$
\limsup_{h\to0}\mu_h
\{\operatorname{dist}(\,\cdot\,,M)\le h^{1/2-\nu}\}
\le C_1\nu^\eta
\qquad(0<\nu<1/3)
\tag{8}
$$

for fixed \(C_1,\eta>0\). Its mass in any \(h^{1/2-o(1)}\) tube therefore tends to zero.

The estimate includes generic reflection-breaking charged polarizations. It also treats each neutral or circular stratum using its own actual base. Constants are not asserted uniform through a stratum change. The exterior collar remains essential: the final two sections give explicit limits on what can be inferred from it.

## Actual base and complete bundle

The [geometry proposition](spectator-general-polarization-geometry.md#result) proves the following actual embedded isotropic manifolds. Write \(H_P^+\) for the oriented physical normalizer of the fixed shear plane \(P\). For \(\chi>0\), it is \(C_1,C_2\), or \(C_3\); the generic reflection-breaking case is \(C_1\).

| Parameter stratum | Actual compact base \(M\) | \(\dim M\) | Complementary normal rank |
| --- | --- | --- | --- |
| \(\chi>0,\ e_s>0\) | \((\mathrm{SO}(3)\times\mathbb T_s^2\times\mathbb T_a^2)/H_P^+\) | \(7\) | \(40\) |
| \(\chi>0,\ e_s=0\) | \((\mathrm{SO}(3)\times S_s^1\times\mathbb T_a^2)/H_P^+\) | \(6\) | \(42\) |
| \(\chi=0,\ e_s>0\) | \((\mathrm{SO}(3)\times\mathbb T_s^2\times S_a^1\times S^2)/(A_4\times\mathbb Z_2)\) | \(8\) | \(38\) |
| \(\chi=0,\ e_s=0\) | \((\mathrm{SO}(3)\times S_s^1\times S_a^1\times S^2)/(A_4\times\mathbb Z_2)\) | \(7\) | \(40\) |

The deck actions are free. The charged actions rotate the two angular phases by the induced physical normalizer angles. In the neutral case, the final \(\mathbb Z_2\) identifies radial half-period with reversal of the spin-one line axis. The base flow is an isometry for a descending product metric. The negative spin-one canonical momentum is retained, and the two physical charges cancel at every phase.

On each base the entire perpendicular variational bundle has the intrinsic smooth splitting

$$
\mathcal B^{60}
=\mathcal E^u_{18}\oplus\mathcal E^s_{18}\oplus\mathcal E^0_{24}.
\tag{9}
$$

The selected \(\mathcal E_{\rm hyp}=\mathcal E^u\oplus\mathcal E^s\) is symplectic and injects into the full symplectic normal bundle. Its intrinsic definition uses the separated growth spaces of the complete perpendicular cocycle; it uses no reflection projector or preferred matrix frame. The linearized physical moment map vanishes on every perpendicular variation.

If \(m=\dim M\), the shared symplectic model is

$$
T^*M\oplus\mathcal E_{\rm hyp}^{36}
\oplus N_{\rm rest}^{\,54-2m}.
\tag{10}
$$

The complementary normal bundle contains all fourteen spin-three phase coordinates, all twenty-four slow perpendicular phase coordinates, and all \(16-2m\) occupied normal coordinates. Equation (10) retains all ninety phase coordinates.

In the normalized time of the accepted certificate,

$$
\begin{aligned}
\|\Phi_t|_{\mathcal E^s}\|,
\ \|\Phi_{-t}|_{\mathcal E^u}\|
&\le C e^{-a_+t},\\
\|\Phi_{\pm t}|_{\mathcal E^0}\|
&\le C e^{a_0t},\\
a_+&=\frac{1201}{240000},\qquad
a_0=\frac{1199}{240000}.
\end{aligned}
\tag{11}
$$

Physical rates multiply these by the fixed positive factor
\(\Omega=\sqrt\kappa(4\mathcal E/(3\kappa))^{1/4}\).
The strict gap \(a_+-a_0=1/120000\), rather than just the existence of selected hyperbolicity, is the new ingredient used below.

## Occupied Jacobi transport

The complete occupied \(sa\) subsystem is the difference of two positive central-quartic factor energies. Its full variational flow is polynomially bounded in both time directions. This statement includes variations that change angular momentum, energy, or the occupied plane; it is not restricted to variations tangent to \(M\).

For a nonzero-angular-momentum planar orbit, local central action-angle coordinates give a bounded angle translation and a linear frequency-action shear. Out-of-plane variations obey the scalar equation

$$
\ddot v+\gamma |q(t)|^2v=0,
\tag{12}
$$

where \(\gamma>0\) is the appropriate quartic coefficient. The two Cartesian components of the occupied planar orbit form a bounded fundamental pair for (12); their Wronskian is its nonzero velocity angular momentum. Hence the out-of-plane variational propagator is bounded for each fixed parameter.

At a circular orbit, the rotating-frame radial equation is an elliptic epicyclic oscillator, accompanied by an angular secular term. Plane rotations remain bounded. At a radial orbit, the longitudinal Jacobi equation has the periodic solution \(\dot q\), and every transverse equation has the periodic solution \(q\). Each scalar monodromy has determinant one and an eigenvalue one, so both eigenvalues are one and its powers grow at most linearly. This proves the radial assertion without using singular polar coordinates.

Differentiating these descriptions in the fixed compact base variables adds only polynomial factors. Passing to the occupied transverse quotient preserves the bound. Denote the occupied transverse variables, including longitudinal actions, by \(Z_{sa}\). For each fixed derivative order \(q\),

$$
\|\Phi_{sa}(\pm t)\|_{C^q(M)}
\le C_q(1+t)^{M_q}.
\tag{13}
$$

No estimate for the spin-three variational flow is used in (13).

## Actual cubic type

Construct the shared tube inside \(T^*(s,a,b)\), and retain the Cartesian spin-three variables \((c,p_c)\) unchanged. The construction can be made equivariant under the inherited compact actions and the separate scalar parities. Extending it by the identity on the spin-three factor preserves those actions.

The accepted scalar potential is separately even in \(c\) and in total \(b\). On the base \(b=c=p_b=p_c=0\), a selected-dependent cubic therefore contains exactly two perpendicular phase factors and one occupied factor. It has no spin-three factor.

Write the complete perpendicular variables in the intrinsic splitting as

$$
b_{\rm phase}=U\oplus S\oplus Z_0,
\tag{14}
$$

where \(U\in\mathcal E^u\), \(S\in\mathcal E^s\), and \(Z_0\in\mathcal E^0\). The only selected-dependent cubic types are

$$
UU\,Z_{sa},\quad SS\,Z_{sa},\quad
UZ_0\,Z_{sa},\quad SZ_0\,Z_{sa},\quad
US\,Z_{sa}.
\tag{15}
$$

This is a statement about the actual complete cubic jet, including the canonical completion and connection contributions. The tube preserves total \(b\)-parity. A moving spin-three frame, if used instead, changes a base momentum by a quadratic spin-three angular generator. Its contribution to the linear tangential Hamiltonian is selected-independent; any selected-dependent contribution also contains two \(b\)'s and starts at degree four. Keeping the Cartesian frame makes this separation explicit.

The mixed cubic coefficients need not vanish. For example, the actual shear–perpendicular contraction recorded in the [charged tube](spectator-charged-quantum-tube.md#actual-jet-and-coupling) is nonzero. The next step transforms the relevant cubic terms by an actual canonical map.

## Cubic homological inverse

Let \(p_1+Q_2\) be the complete degree-preserving transverse Hamiltonian in the shared \((s,a,b)\) model, and let \(\Phi_t\) denote its transverse flow over the base. Separate the actual cubic as

$$
P_3=P_{3,0}+P_{3,us}+P_{3,u}+P_{3,s},
\tag{16}
$$

where \(P_{3,0}\) is selected-independent, \(P_{3,us}\) has type \(USZ_{sa}\), \(P_{3,u}\) contains \(UUZ_{sa}\) and \(UZ_0Z_{sa}\), and \(P_{3,s}\) contains their stable counterparts.

Equations (11) and (13) imply, in physical time,

$$
\begin{aligned}
\|P_{3,u}\circ\Phi_{-t}\|_{C^q}
+\|P_{3,s}\circ\Phi_t\|_{C^q}
\le C_q e^{-\Omega(a_+-a_0)t}
(1+t)^{M_q}|z|^3.
\end{aligned}
\tag{17}
$$

Terms with two contracting fast factors decay faster. Derivatives of the restricted propagators add polynomial factors: their Duhamel products retain the same exponential rate on each successive time interval. The isometric base flow adds no exponential derivative loss.

Consequently the intrinsic cubic section

$$
\boxed{\quad
G_3=\int_0^\infty P_{3,u}\circ\Phi_{-t}\,dt
-\int_0^\infty P_{3,s}\circ\Phi_t\,dt
\quad}
\tag{18}
$$

is smooth, real, and equivariant. With
\(\mathcal L=H_{p_1+Q_2}\), integration at the two endpoints gives
\(\mathcal LG_3=P_{3,u}+P_{3,s}\).
The time-one canonical map generated by a fixed compactly supported extension of \(G_3\) subtracts these cubics from the Hamiltonian. It fixes \(M\) and its first derivative.

The resulting scalar symbol is

$$
\boxed{
p_{\rm nf}=p_1+Q_2+P_{3,0}+P_{3,us}+R_4,
\qquad
P_{3,us}=\sum_{i,j}U_iS_j\,c_{ij}(m,Z_{sa}),
}
\tag{19}
$$

where every \(c_{ij}\) is linear in \(Z_{sa}\), and

$$
|\partial_m^\alpha\partial_z^\beta R_4|
\le C_{\alpha\beta}|z|^{4-|\beta|},
\qquad |\beta|\le4.
\tag{20}
$$

Normal Poisson brackets of cubic terms start in degree four. The spin-three quadratic has zero normal bracket with the spin-three-independent generator; its base/action bracket starts in degree four. Thus the unclassified spin-three flow does not enter (18).

The coefficients in (18) can be large because the certified gap is small. They remain fixed and finite at each parameter choice. No uniform smallness through a degenerating geometric stratum is inferred.

## Nonflat radial observable

The [intrinsic expanding metric](spectator-general-polarization-geometry.md#intrinsic-hyperbolic-normal-bundle) identifies \(\mathcal E^s\) symplectically with the dual of \(V=\mathcal E^u\). In metric-orthonormal unstable frames and dual stable frames,

$$
\dot U=B(m)U,\qquad
\dot S=-B(m)^{\mathsf T}S,\qquad
\operatorname{Sym}B(m)\ge\lambda_0I_{18}.
\tag{21}
$$

Choose a metric connection on \(V\) and its dual. On fiber half-densities define

$$
Q_U=|U|_g^2,\qquad
Q_S=-h^2\Delta_{V,g}.
\tag{22}
$$

The local connection generators are
\(\ell_a^w=-ih(aU)\cdot\partial_U\), with \(a^{\mathsf T}=-a\). They commute exactly with both operators in (22). Curvature gives the same skew angular generators. Thus covariant tangential transport and all selected-independent complementary operators commute with radial functions of (22). No flat frame or scalar decomposition of the eighteen unstable directions is needed.

Set

$$
A_{h,r}
=\frac1{L_r}
\left[
\log\frac{Q_U+h}{Q_U+K_0^2r^2}
-\log\frac{Q_S+h}{Q_S+K_0^2r^2}
\right],
\qquad \|A_{h,r}\|\le1.
\tag{23}
$$

Orthogonal frame transitions preserve this operator exactly. The actual complementary metaplectic signs, action holonomy, canonical conjugation, half-return, and Clifford/source actions are retained in the microlocal section space. Their scalar adjoint action preserves (23). Fixed lower-order transfer amplitudes change it only by the already controlled \(O(h^{3/2}/L_r)+O(h^2)\) terms.

The exact quadratic commutator is

$$
\begin{aligned}
\frac{i}{h}[(S\cdot BU)^w,A_{h,r}]
=\frac2{L_r}\bigl[
U^{\mathsf T}\operatorname{Sym}B\,U\,g_r(Q_U)
+S^{\mathsf T}\operatorname{Sym}B\,S\,g_r(Q_S)
\bigr],
\end{aligned}
\tag{24}
$$

where
\(g_r(t)=(t+h)^{-1}-(t+K_0^2r^2)^{-1}\).
The skew part vanishes. The one-pair uncertainty estimate, tensored with the other selected pairs and every remaining factor, gives

$$
\frac{Q_U}{Q_U+h}+\frac{Q_S}{Q_S+h}\ge c_0I.
\tag{25}
$$

Taking \(K_0\) large and using nested tube cutoffs yields \(ch/L_r\) on the inner tube.

## Retained cubic and quantum remainder

In the cubic term \(P_{3,us}\), replace covariant occupied actions by local canonical actions. Their difference is quadratic in normal variables, so the change belongs to \(R_4\). Locally the retained quantum term has the symmetrically ordered form

$$
Q_{3,us,h}
=\frac12\sum_{i,j}
\left(U_iC_{ij,h}S_j+S_jC_{ij,h}U_i\right).
\tag{26}
$$

The occupied coefficient operators commute with every selected \(U_i,S_j\). An enlarged occupied cutoff gives
\(\|C_h\|\le Cr\), since \(h/r\le Cr\) throughout (4).
Write

$$
D_r(Q)=\frac{Q}{Q+h}-\frac{Q}{Q+K_0^2r^2}.
$$

Exact bilinear commutation and the operator norm bound on the occupied coefficients give

$$
\left|\langle v,i[Q_{3,us,h},A_{h,r}]v\rangle\right|
\le\frac{Chr}{L_r}
\langle v,[D_r(Q_U)+D_r(Q_S)]v\rangle.
\tag{27}
$$

This is a relative \(O(r)\) perturbation of the positive radial commutator. It includes longitudinal momentum coefficients; it does not lose a factor \(h^{-1/2}\).

For the remainder, subtract its selected-independent value before inserting a selected cutoff. That value commutes with (23). The exact heat commutator bound

$$
\|[D,A_{h,r}]\|
\le\frac{C}{\sqrt h\,L_r}
\sum_{j=1}^{18}
\left(\|[D,U_j]\|+\|[D,S_j]\|\right)
\tag{28}
$$

and exact linear-coordinate Weyl commutation yield

$$
\|i[R_{4,r}^{\,w},A_{h,r}]\|
\le C\frac{\sqrt h\,r^3}{L_r}.
\tag{29}
$$

The heat proof uses
\(\|U_je^{-tQ_U}\|\le(2et)^{-1/2}\) and the momentum analogue; it does not use a shrinking symbol-class expansion for the logarithm.

Under the fixed canonical transfer, the full Clifford/subprincipal symbol is

$$
hF_0(m)+hF_1(m,z),\qquad F_1=O(|z|).
\tag{30}
$$

Its selected-dependent commutator costs \(Ch^{3/2}/L_r\). Fixed quantum transfer and symmetric chart gluing contribute \(Ch^2\).

For \(r\le\epsilon_0h^{1/6}\), the right side of (29) is at most
\(C\epsilon_0^3h/L_r\). Small fixed \(\epsilon_0\) absorbs it. Equation (27) is absorbed as well. This is the origin of the enlarged all-normal radius in (4).

## Genuine collar and domain

Choose the tube cutoffs in the original polynomial phase variables, using distance to the actual embedded \(M\). The scalar flow is tangent to \(M\), so \(H_p\chi_r=O(1)\). The exact original Weyl commutator has a principal \(O(h)\) derivative-collar term, a linear-Clifford \(O(h^2/r)\) term, and a scalar Moyal \(O(h^3/r^3)\) term.

Let \(U_{\rm nf}\) denote the fixed shared and cubic quantum transfer. Use

$$
C_{h,r}=\chi_rU_{\rm nf}^*A_{h,r}U_{\rm nf}\chi_r.
\tag{31}
$$

The fixed cubic map is tangent to the identity and sends radius-\(r\) tubes to comparable tubes. Separated-support FIO calculus locates \(U_{\rm nf}\chi_ru\) in the enlarged shared tube. The original shrinking cutoff is not passed through a shrinking-scale Egorov expansion.

Since \(r/\sqrt h\) grows by a fixed power, the logarithm is local on a smaller scale. Both factors of each boundary pairing can therefore be placed in the same enlarged geometric collar (5). Its principal cost is \(Ch\|\Gamma_ru\|^2\), rather than a product with an unrestricted norm. Nonflat transitions and base partitions commute with the radial observable; symmetric partition gluing leaves only the stated \(O(h^2)\) error.

For every fixed \(h\), proper compact phase localization makes \(C_{h,r}\) and its full commutator bounded. On the compact smooth core,

$$
|\langle u,i[P_{h,\zeta},C_{h,r}]u\rangle|
\le2\|P_{h,\zeta}u\|\,\|C_{h,r}u\|.
\tag{32}
$$

Graph closure, equivalently the minimal–maximal adjoint pairing, extends this identity to every actual minimal-domain vector. No momentum-norm hypothesis, discarded graph-small tail, or self-adjoint boundary condition at infinity is introduced. Equations (24)–(32) prove (6).

Weyl/anti-Wick comparison costs \(Ch/r^2\). The genuine-collar recurrence from the [Cartan tube](spectator-cartan-quantum-tube.md#positive-mass-transfer) consequently applies from \(h^{1/2-\nu}\) to \(\epsilon_0h^{1/6}\), with residual error \(\|P_{h,\zeta}u_h\|/h\) and quantization error \(h^{2\nu}\). Its iteration proves (8).

## Normalized finite residence

The cubic map also strengthens the classical [finite-residence alignment](spectator-exterior-collar-alignment.md#adapted-metric-and-finite-residence) in its own fixed coordinates. Let a full scalar trajectory stay in a radius-\(r\) neighborhood of \(M\) for \([-T_-,T_+]\), and let \(R_b\) be its maximum complete perpendicular phase norm in the normalized coordinates. Then, for every fixed physical rate \(0<\beta<\Omega a_+\) and sufficiently small \(r\),

$$
\begin{aligned}
|U(0)|&\le CR_b(e^{-\beta T_+}+r^2),\\
|S(0)|&\le CR_b(e^{-\beta T_-}+r^2).
\end{aligned}
\tag{32a}
$$

Indeed the retained \(USZ_{sa}\) cubic changes only the selected unstable and stable diagonal generators by \(O(r)\). A smooth strict expanding/contracting metric absorbs that change and the \(O(r)\) difference of the actual base velocity from its value on \(M\). Exact total \(b\)-parity is preserved by the cubic map. Hence the selected derivative of \(R_4\) is \(O(r^2)|b_{\rm phase}|\), rather than just the less structured \(O(r^3)\). Backward Duhamel for \(U\) from \(T_+\), and forward Duhamel for \(S\) from \(-T_-\), give (32a). No growth bound on the actual complementary trajectory is required beyond its stated residence.

A trajectory trapped in this neighborhood for both infinite time directions therefore has
\(|U|+|S|\le Cr^2R_b\le Cr^3\). At \(r\asymp h^{1/6}\), the normalized selected amplitude is consequently \(O(\sqrt h)\). In the original coordinates the cubic map has a quadratic displacement, so the corresponding original selected bound remains \(O(r^2)\). These are classical alignment statements; they do not supply a quantum propagation theorem through the collar.

## Fourth-order limitation

The cubic improvement does not remove the full operator's coupling to the unclassified spin-three block. There is an explicit nonzero degree-four term. Use the accepted coefficient

$$
\mathcal V_{c^2b^2}
=\frac{36\mu}{5}\operatorname{tr}(C_bQ_c),\qquad
C_b=B^2-\frac{\operatorname{tr}B^2}{3}I
\tag{33}
$$

in one perpendicular copy. At the Cartan reference take

$$
B=xO_{13}+yE_0,\qquad
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6}.
$$

The \(xy\) part of \(C_b\) is \(-xyO_{13}/\sqrt6\). Let \(C\) be the Frobenius-unit zonal harmonic-cubic tensor about
\(n=(e_1+e_3)/\sqrt2\). Its quadratic tensor is

$$
Q_C=\frac15I+\frac25nn^{\mathsf T},
\qquad (Q_C)_{13}=\frac15.
$$

Putting \(c=tC\) in (33) gives

$$
\boxed{\qquad
[t^2xy]\mathcal V_{c^2b^2}
=-\frac{36\mu}{25\sqrt3}\ne0.
\qquad}
\tag{34}
$$

Here \(x\) is an off-diagonal selected perpendicular configuration direction and \(y\) is a slow diagonal perpendicular direction at the Cartan reference. Resolving \(x\) into its stable and unstable components produces a selected–slow–spin-three-squared coupling in the original exact quartic tensor. Its numerical coefficient is not asserted unchanged by the cubic map: the transformed fourth-order jet also contains brackets involving \(G_3\). A general term of this type transports two spin-three factors, and the small gap in (11) supplies no convergence bound for its homological inverse. No cancellation of the entire transformed spin-three-dependent fourth-order jet has been established.

Parity also permits fourth-order \(UZ_0^3\) or \(SZ_0^3\) terms. The bounds currently available would require \(a_+>3a_0\) to invert such a term by the same absolute-convergence argument, and that inequality is false for the certified rates. These facts identify missing input for a higher normalization. They do not prove that every possible higher normal form or larger tube is impossible.

## Exterior recurrence limitation

The collar recurrence alone cannot exclude even weak concentration on \(M\). This has an explicit positive-measure countermodel, independent of any claim about actual BFSS quasimodes.

Fix a prospective endpoint \(R_h=\epsilon h^\alpha\), where \(0<\alpha<1/2\), and put

$$
\ell_h(r)=\log(K_0^2r^2/h),\qquad
s=2\log B,\qquad L_{\rm out}=\ell_h(BR_h).
$$

Define a radial probability measure by its cumulative mass

$$
M_h(r)=\min\left\{1,
\left(\frac{\max\{0,\ell_h(r)\}}{L_{\rm out}}\right)^\gamma
\right\},
\qquad \gamma>0.
\tag{35}
$$

Its support lies within \(BR_h\). For every fixed
\(0<\nu<1/2-\alpha\), uniformly on
\(h^{1/2-\nu}\le r\le R_h\),

$$
\frac{\ell_h(r)[M_h(Br)-M_h(r/B)]}{M_h(r)}
=2\gamma s+O_{\gamma,\nu}(\log(1/h)^{-2}).
\tag{36}
$$

Choosing \(\gamma>1/(2Cs)\) therefore makes (35) satisfy the zero-error collar recurrence

$$
M_h(r)\le C\ell_h(r)[M_h(Br)-M_h(r/B)].
\tag{37}
$$

Nonnegative residual and quantization errors only weaken this inequality. Nevertheless,

$$
\begin{aligned}
M_h(R_h)&\longrightarrow1,\\
M_h(h^\beta)&\longrightarrow
\left(\frac{1-2\beta}{1-2\alpha}\right)^\gamma>0
&&(\alpha<\beta<1/2),\\
1-M_h(R_h)&=\frac{\gamma s}{L_{\rm out}}
+O(\log(1/h)^{-2}).
\end{aligned}
\tag{38}
$$

Thus the measures can converge weakly onto \(M\), while their endpoint exterior mass is exactly of the allowed logarithmic order. They still satisfy disappearance of \(h^{1/2-o(1)}\) core mass. This applies both to the former \(\alpha=1/4\) endpoint and the new \(\alpha=1/6\) endpoint. It proves a limitation of the recurrence implication, not existence of a target-residual sequence.

There is also an actual classical obstruction to a uniformly positive scalar escape through every full exterior collar. Quartic homogeneity gives

$$
D_\lambda(q,p)=(\lambda q,\lambda^2p),\qquad
D_\lambda^*\omega=\lambda^3\omega,\qquad
p\circ D_\lambda=\lambda^4p.
\tag{39}
$$

It sends \(M_{\mathcal E}\) to the compact invariant characteristic family \(M_{\lambda^4\mathcal E}\), preserving zero physical charge and the fixed polarization. Compactness and
\(H_s(D_\lambda z)=\lambda^4\mathcal E\) give

$$
c|\lambda-1|
\le\operatorname{dist}(z,M_{\mathcal E})
\le C|\lambda-1|,
\qquad z\in D_\lambda M_{\mathcal E}.
\tag{40}
$$

Taking \(\lambda=1+\kappa_1r\) and enlarging the fixed collar factor once puts this entire nearby characteristic family in the collar. Its invariant probability measure \(\nu_\lambda\) satisfies
\(\int H_pa\,d\nu_\lambda=0\) for every \(C^1\) scalar observable defined near it. Hence \(H_pa\ge c_r>0\) cannot hold on the whole collar. The companion [exterior alignment result](spectator-exterior-collar-alignment.md) gives the sharper finite-residence information that remains available.

The new estimate proves a larger full-fiber quantum tube obstruction on every fixed stratum of the reflection-breaking neighborhood. It does not settle the unrestricted minimal normal approximate spectrum. A global exclusion needs a further mechanism controlling collar mass or quantum transport through the remaining normal region.
