# Stationary contact global transmission

Date: 2026-10-14. Batch: 043. Status: an exact forced matching operator from a compact physical contact source to the actual outgoing radiation, including the complete high-boundary response, all interior poles, and an explicit solvability defect at a global matching zero. Its application to the corrected contact family gives an exact cancellation for the complete cutoff source. No positive global transmission minor or uniform high-energy matching bound is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The local input is the actual family supplied by [the retained passage](stationary-contact-retained-passage.md) and [the local Schur correction](local-stationary-schur-correction.md). The global operators are those of [the finite core matrix](finite-core-radiation-matrix.md), [the distorted exterior inverse](distorted-exterior-matching.md), and [the matched collar](matched-collar-transmission.md). The compact-cutoff cancellation was already established on the exterior in [the contact flux source](stationary-contact-flux-source.md); the calculation below extends it through the actual bounded core, with its pole and finite matching response made explicit.

## Scale

It is useful to keep the exact channel dilation throughout. Set $L=h^{-2/3}$, $X=Lx$, and use the unitary dilation on the full physical Hilbert space. Then

$$
L^{-1}H_3\simeq\mathbb H_h
=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x),
\qquad \mathcal E_h=LE.
\tag{1}
$$

Thus the global constructions at physical energy $\mathcal E_h$ give exact constructions for $\mathbb H_h-E$. Their interface may depend on $h$. Enlarge its physical radius so that the entire compact contact neighborhood is strictly inside its bounded side. The exterior inverse remains the established one on a sufficiently distant interface. This introduces no assumption that the contact itself lies in the previously constructed exterior.

Write $P=\mathbb H_h-E$. The physical conormal in scaled coordinates is

$$
d_{h,n}u=\frac{h^2}{2}\partial_nu,
\qquad p_nu=-ih\partial_nu,
\qquad d_{h,n}u=\frac{ih}{2}p_nu.
\tag{2}
$$

All boundary maps below use $d_h$. Let $R$ denote the exterior boundary radiation map in the optical normalization

$$
-\operatorname{Im}\langle b,\Lambda_e^+b\rangle=\|Rb\|^2.
\tag{3}
$$

The normal in $\Lambda_e^+$ is outward from the exterior, hence points toward the core. The local positive Cauchy coordinate has unit current $\operatorname{Re}\langle u,p_nu\rangle$ with $n$ pointing away from the core. Consequently the radiation normalization comparable to that coordinate is

$$
\mathfrak R=\sqrt{2/h}\,\operatorname{Rad},
\qquad \mathfrak T=\sqrt{2/h}\,T.
\tag{4}
$$

For example, a local amplitude of order $h^{4/3}$ has optical radiation scale $h^{11/6}$ if transmitted with bounded unit-current norm. This factor is not an estimate of transmission. Every operator norm in the final comparison uses the normalization (4).

## Actual annular source

Let $u_h^{\rm ex}$ be the corrected local family. On a fixed smaller physical neighborhood,

$$
Pu_h^{\rm ex}=0,
\qquad u_h^{\rm ex}=u_h^{(2)}+v_h,
\qquad \|v_h\|_{H_h^2}=O(h^2).
\tag{5}
$$

The complete scaled Cauchy correction on the contact sections is $O(h^{3/2})$. The selected positive output satisfies the retained expansion with remainder $O(h^{11/8})$, since this larger remainder includes the exact correction. The incoming pair is the perturbed pair established by that correction.

Choose a smooth invariant cutoff $\chi_h$ supported where (5) is exact. In the body chart it can be a product of a smooth radial cutoff in $|q|/\rho$, fixed slow-shape cutoffs and a fixed physical fast cutoff, with $\rho=h^{5/16}$. Its radial factor equals one near the contact and changes on an annulus. The shape and fast transition collars must also be retained. Apply the same ordinary-type and compensated Weyl convention as in the source family. Since the scalar cutoff is invariant, it preserves that physical sector. Extend

$$
w_h=\chi_hu_h^{\rm ex}
\tag{6}
$$

by zero outside this neighborhood. It is an actual compact physical operator-domain vector for each $h$. Its exact source is

$$
\boxed{
f_{\chi,h}=Pw_h=[\mathbb H_h,\chi_h]u_h^{\rm ex}
=-h^2\nabla\chi_h\cdot\nabla u_h^{\rm ex}
-\frac{h^2}{2}(\Delta\chi_h)u_h^{\rm ex}.
}
\tag{7}
$$

The singular scalar potential and the full Clifford potential commute with $\chi_h$; no complementary component is removed in (7). The source is supported on the radial annulus and the other transition collars. A smooth partition on its support gives $f_\chi=\sum_\alpha f_\alpha$. The labels can distinguish two carrier caps and lateral regions in a local carrier chart. For the invariant sphere, separation into incoming and outgoing momentum pieces additionally requires a complete partition of the Cauchy microlocalization; its remainder is another source term. No discarded cap or complementary part is implicit in the notation.

A partition retaining each cap's current form can be defined without treating the coordinates as orthogonal. For $\chi=\alpha_\rho(s)\theta(y)$, split the vector field $\nabla\chi$ as $v_++v_-+v_{\rm lat}$, where $v_\pm=\theta\nabla\alpha_\rho$ on its two transition caps and $v_{\rm lat}=\alpha_\rho\nabla\theta$. Then set

$$
f_j=-h^2v_j\cdot\nabla u-\frac{h^2}{2}(\operatorname{div}v_j)u,
\qquad \sum_j f_j=f_\chi.
\tag{7a}
$$

This retains the mixed derivative terms at the corners. Formula (8) holds separately with $\nabla\chi$ replaced by $v_j$. The analogous vector partition applies to the radial annulus and its shape and fast collars.

For a local adjoint homogeneous test $\xi$, integration by parts gives the complete current identity

$$
\langle\xi,[\mathbb H_h,\chi]u\rangle
=\frac{h^2}{2}\int\nabla\chi\cdot
\bigl[(\nabla\xi)^*u-\xi^*\nabla u\bigr].
\tag{8}
$$

Thus an enclosing section with normal $n$ contributes

$$
\langle d_{h,n}\xi,\gamma u\rangle
-\langle\gamma\xi,d_{h,n}u\rangle
=-\frac{ih}{2}
\bigl(\langle p_n\xi,\gamma u\rangle
+\langle\gamma\xi,p_nu\rangle\bigr).
\tag{9}
$$

Both rows occur. In particular a frame $u=Gv$ changes the conormal by $d_h(Gv)=Gd_hv+[d_h,G]v$. The original exact endpoint rotations and physical reconstruction must therefore be inserted in both rows of (9).

## Forced matching

Suppress $h,E$ in this section. Let $\Omega_i$ and $\Omega_e$ be the actual bounded core and outgoing exterior, with their common interface $\Sigma$. Take first a compact smooth or $L^2$ physical source $f=f_i\oplus f_e$. The smooth sources (7) are in this class. General form-dual sources require a specified action on full $H^1$ tests in order to define their weak conormal; an abstract functional on zero-trace tests alone does not specify that conormal.

Retain the full interior pole space

$$
Z=\ker(H_{i,D}-E),\qquad P_Z:\mathscr H_i\longrightarrow Z,
\qquad R_i^{\rm reg}=(H_{i,D}-E)^{-1}\big|_{Z^\perp}.
\tag{10}
$$

Let $P_i^{\rm reg}$ be the regular interior Poisson map orthogonal to $Z$, $C$ its compatibility row, and $\Lambda_i^{\rm reg}$ its conormal. Their signs are fixed by

$$
PP_i^{\rm reg}b=C b\in Z,
\qquad C^*z=d_i z,
\qquad P_i^{\rm reg}b\perp Z.
\tag{11}
$$

Indeed for $z\in Z$ and a boundary extension $e_b$, Green's identity gives $\langle z,Pe_b\rangle=\langle d_i z,b\rangle$. This is the same positive off-diagonal convention as in the finite core matrix. At a nonpole take $Z=0$.

Form the actual zero-trace particular fields

$$
w_i=R_i^{\rm reg}f_i,
\qquad w_e=\mathscr R_e^+f_e,
\qquad g_f=d_iw_i+d_ew_e.
\tag{12}
$$

Here $\mathscr R_e^+$ is the full physical inverse, including its complementary inverse and exact retained reconstruction. Let $\mathscr A_e f_e$ be its optical radiation. Write

$$
\widehat M=
\begin{pmatrix}
\Lambda_i^{\rm reg}+\Lambda_e^+&C^*\\
C&0
\end{pmatrix},
\qquad
\eta_f=\binom{-g_f}{P_Zf_i}.
\tag{13}
$$

Then the exact matching equation is

$$
\boxed{\widehat M\binom b z=\eta_f.}
\tag{14}
$$

Its lower row enforces the missing interior source component $Cb=P_Zf_i$; its upper row cancels the complete conormal sum. The reconstruction is

$$
u_i=w_i+P_i^{\rm reg}b+z,
\qquad u_e=w_e+P_e^+b,
\qquad \operatorname{Rad}u=\mathscr A_e f_e+Rb.
\tag{15}
$$

This includes every pole amplitude and every fast, closed and threshold exterior response. The displayed zero pole block is the block at the fixed pole energy only. In a neighboring fixed chart it is $H_Z-E'$, as in the existing augmented construction.

For a source inside the core, Green's formula improves (13) to a useful evaluation rule. Define $\mathcal U_i(b,z)=P_i^{\rm reg}b+z$. Then

$$
d_iR_i^{\rm reg}f_i=-(P_i^{\rm reg})^*f_i,
\qquad \boxed{\eta_f=\mathcal U_i^*f_i\quad(f_e=0).}
\tag{16}
$$

The adjoint in (16) includes the boundary Sobolev duality. This reduces each contact-source column to actual bounded-core Poisson pairings and pole overlaps; it does not replace those pairings by a local Yukawa vertex.

## Complete high response

Use the actual finite projection $\Pi=P_L\oplus I_Z$, set $Q=1-\Pi$, and retain the coercive high block and the homogeneous lift

$$
D=Q\widehat M Q,
\qquad \mathcal L=\Pi-D^{-1}Q\widehat M\Pi,
\qquad M=\Pi\widehat M\mathcal L=A-iT^*T,
\qquad T=R\mathcal L.
\tag{17}
$$

For an inhomogeneous matching row define

$$
q_f=D^{-1}Q\eta_f,
\qquad \mathcal E=\Pi-\Pi\widehat M QD^{-1}Q,
\qquad e_f=\mathcal E\eta_f.
\tag{18}
$$

Substitution, without dropping a high row, gives

$$
\binom b z=\mathcal Lx+q_f,
\qquad \boxed{Mx=e_f,\qquad
\operatorname{Rad}u=\mathscr A_e f_e+Rq_f+Tx.}
\tag{19}
$$

The term $Rq_f$ is mandatory. The homogeneous lift alone does not solve an arbitrary source or jump problem.

Let $K=\ker M$. The optical identity gives

$$
K=\ker M^*=\ker A\cap\ker T,
\qquad \operatorname{Ran}M=K^\perp.
\tag{20}
$$

Thus the exact solvability condition and the resulting unique radiation are

$$
\boxed{
P_K e_f=0,
\qquad
\operatorname{Rad}u
=\mathscr A_e f_e+R D^{-1}Q\eta_f+T M^\dagger\mathcal E\eta_f.
}
\tag{21}
$$

Any two outgoing solutions differ by a reconstructed element of $K$, which has zero radiation. The dagger is the finite Moore--Penrose inverse; it is not an inverse on the kernel. If the compatibility condition fails, the same expression reconstructs a field with the exact residual

$$
Pu=f-J^*P_K e_f.
\tag{22}
$$

Here $J$ is the existing finite trace-and-pole coordinate map. A small nonzero value of $P_K e_f$ is still an exact obstruction to solving $Pu=f$ with the stated outgoing condition.

For $n\in K$ and $\psi_n=\Psi_E n$, Green's identity gives the physical form of this obstruction:

$$
\langle n,e_f\rangle
=\langle\mathcal L n,\eta_f\rangle
=\langle\psi_n,f\rangle.
\tag{23}
$$

At a pole the term $\langle z_n,P_Z f_i\rangle$ is part of this equality. No eigenmode projection is suppressed.

In particular, for a contact source strictly inside the core, the two evaluable operators are

$$
\boxed{
\begin{aligned}
\mathcal B_h
&=\sqrt{2/h}\,[R D^{-1}Q+T M^\dagger\mathcal E],\mathcal U_i^*,\\
\mathcal D_h
&=P_K\mathcal E\mathcal U_i^*.
\end{aligned}}
\tag{24}
$$

If $\mathcal D_hf=0$, $\mathcal B_hf$ is the actual unit-current outgoing radiation. Otherwise it is the radiation of the reconstruction (22), accompanied by its displayed finite source defect. Formula (24) is an actual core-to-exterior transmission operator, with no claim that its values have been computed or that it is injective.

## Two-row jump

There is an equivalent exact interface formulation. Let $n$ point from the core into the exterior and prescribe

$$
d_0=\gamma u_i-\gamma u_e,
\qquad d_1=d_i u_i+d_e u_e.
\tag{25}
$$

For homogeneous equations on each side, take $b=\gamma u_i$. Then $u_i=P_i^{\rm reg}b+z$ and $u_e=P_e^+(b-d_0)$, and the matching equation is

$$
\eta_d=\binom{d_1+\Lambda_e^+d_0}{0},
\qquad \widehat M\binom b z=\eta_d.
\tag{26}
$$

Consequently the complete jump transmission and its compatibility row are

$$
\boxed{
\begin{aligned}
\operatorname{Rad}(d_0,d_1)
&=-Rd_0+R D^{-1}Q\eta_d+T M^\dagger\mathcal E\eta_d,\\
\operatorname{Def}(d_0,d_1)&=P_K\mathcal E\eta_d.
\end{aligned}}
\tag{27}
$$

The formula is implemented by the Poisson lifts just given. Distributionally the prescribed interface source is $\gamma^*d_1-d_{h,n}^*d_0$. A nonzero value jump is a double-layer source; it is not silently submitted to the existing $H^{-1}$ exterior form inverse. Smooth collar lifts or the explicit boundary construction (26) give its precise meaning.

With an additional bulk source, replace $\eta_d$ by $(d_1-g_f+\Lambda_e^+d_0,P_Z f_i)$ and add $\mathscr A_e f_e$ to (27). This is the full two-row and pole formula. It also shows why matching a value trace alone leaves an independent conormal defect.

## Exact cutoff cancellation

Apply (24) to (7). Since $w_h$ itself is compact and solves $Pw_h=f_{\chi,h}$,

$$
\boxed{\mathcal D_h f_{\chi,h}=0,
\qquad \mathcal B_h f_{\chi,h}=0.}
\tag{28}
$$

This remains true at a global matching zero: $\langle\psi_n,Pw_h\rangle=0$ for every genuine eigenvector, and any added eigenvector has zero radiation. There is an explicit check through all interior poles. Put $z_w=P_Zw_h$. Because $w_h$ is supported strictly inside the core,

$$
P_Zf_{\chi,h}=0,
\qquad w_i=w_h-z_w,
\qquad g_f=-C^*z_w,
\qquad \eta_f=\widehat M\binom0{z_w}.
\tag{29}
$$

Let $x_w=(0,z_w)$ in the finite coordinate space. Equations (18)--(19) give

$$
e_f=Mx_w,
\qquad q_f+\mathcal Lx_w=\binom0{z_w},
\qquad \boxed{Rq_f+Tx_w=0.}
\tag{30}
$$

If $M$ is singular, replacing $x_w$ by $M^\dagger e_f$ changes it by a vector in $K$, annihilated by $T$. Thus (30) proves (28) without omitting either the pole amplitude or the inhomogeneous high lift.

For the complete partition $f_\chi=\sum_\alpha f_\alpha$, linearity gives

$$
\sum_\alpha\mathcal B_h f_\alpha=0,
\qquad \sum_\alpha\mathcal D_h f_\alpha=0.
\tag{31}
$$

At a singular matching energy, an individual summand need not satisfy $\mathcal D_h f_\alpha=0$. Its purported outgoing source solution then has the residual (22). At a regular energy each summand is a genuine outgoing forced field, but its radiation is still constrained by the exact cancellation (31). These identities concern the actual contact family; they are not a dimension-counting objection for an unrelated model.

## Quantitative comparison

The local exact correction has a useful source estimate before any global inverse is applied. For cutoffs satisfying $\|\nabla\chi_h\|_\infty\le C\rho^{-1}$ and $\|\Delta\chi_h\|_\infty\le C\rho^{-2}$ on the fixed physical patch, (5) gives

$$
\begin{aligned}
\|[\mathbb H_h,\chi_h]v_h\|_2
&\le C(h\rho^{-1}+h^2\rho^{-2})\|v_h\|_{H_h^1}\\
&=O(h^3\rho^{-1})=O(h^{43/16}).
\end{aligned}
\tag{32}
$$

The fixed shape and fast collars satisfy the same conservative bound. The radial Laplacian contributes $O(\rho^{-2})$ because its transition lies at $|q|\asymp\rho$; there is no singular cutoff at $q=0$. The difference between $P(\chi_hu_h^{(2)})$ and the exact source (7) also includes $\chi_hPu_h^{(2)}=O(h^3)$, which is smaller than the bound in (32). Each bounded partition multiplier preserves this estimate.

Let $C_{{\rm src},h}$ be the actual norm of $\mathcal B_h$ on these compact $L^2$ sources. Then the source replacement changes the computed radiation by at most

$$
O(C_{{\rm src},h}h^{43/16}).
\tag{33}
$$

For this contribution alone to be $o(h^{4/3})$, it suffices that $C_{{\rm src},h}=o(h^{-65/48})$. This is a stated condition on the actual global map, not a consequence of the local inverse. The separate norm of $\mathcal D_h$ controls the corresponding change in the exact compatibility row.

The more direct Cauchy comparison uses the selected outgoing coordinate

$$
a_{D,h}=h^{4/3}\mathcal V_{E,h}[g_\epsilon\mathsf K_E]
+r_h,
\qquad \|r_h\|=O(h^{11/8}),
\tag{34}
$$

with the full original endpoint graph. Suppose a specified smooth collar lift of this complete positive Cauchy graph is used to define an isolated source column $\mathcal S_{D,h}a$. Its exact global response and compatibility are $\mathcal B_h\mathcal S_{D,h}a$ and $\mathcal D_h\mathcal S_{D,h}a$. This includes the choice of the collar lift and all its other source terms. A lift on a contact patch is not identified with the global interface by declaration; (24) is the intervening bounded-core response.

Set $C_{{\rm tr},h}=\|\mathcal B_h\mathcal S_{D,h}\|$. Then the remainder in that specified column is bounded by

$$
O(C_{{\rm tr},h}h^{11/8}),
\qquad
\mathfrak R_D
=h^{4/3}\mathcal B_h\mathcal S_{D,h}
\mathcal V_{E,h}[g_\epsilon\mathsf K_E]
+O(C_{{\rm tr},h}h^{11/8}).
\tag{35}
$$

Thus even preservation of the asymptotic order requires $C_{{\rm tr},h}=o(h^{-1/24})$ for this error estimate. The exact-Cauchy correction alone has the weaker requirement $o(h^{-1/6})$ when propagated by a common bounded trace transmission map. A lower bound additionally requires a positive singular value on the actual leading column and control of the other source columns. The local positivity of $\mathsf K_E^*\mathsf K_E$ supplies neither requirement.

No such uniform bound follows from the fixed-energy matching construction. Its radius, regular interior resolvent, high lift and $M^\dagger$ may depend strongly on $h$; near a matching zero the last map can be large. The [complete-collar estimate](stationary-core-transmission.md) controls mass by collar norm and residual, but its unrestricted exterior transmission inequality is false. On the radiation-free finite space the full Hermitian conormal condition remains the two-row equation $P_NS n=P_{N^\perp}S n=0$ from [matched collar transmission](matched-collar-transmission.md).

The new concrete objects are (24), its exact source defect, the full jump implementation (27), and the pole-sensitive cancellation (30). They allow an actual contact column or cap to be evaluated against the existing global problem. The complete compact source does not provide a nonzero radiation minor, and this calculation leaves the global spectral question open.
