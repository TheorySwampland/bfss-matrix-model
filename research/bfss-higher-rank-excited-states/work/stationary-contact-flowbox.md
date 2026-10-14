# Stationary contact flowbox

Date: 2026-10-14. Batch: 041. Status: an exact Darboux calculation for the common scalar contact jet, an actual principal-energy section, and an admissible fixed-type stationary source convention. No new contact coefficient or improved passage remainder is asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The [energy-envelope cancellation](energy-envelope-contact-cancellation.md) removes the known derivative in the common energy variable after changing the source preparation. It does not turn that derivative into a transverse derivative at fixed energy. A surviving transverse coefficient must be computed using the full shape operator and internal transport. This note fixes coordinates and a compatible source family for that computation.

## Scalar contact jet

Fix a unit normal direction $\omega$ and decompose $q=s\omega+y$, $p_q=\varrho\omega+\eta$, with $y,\eta\perp\omega$. On the positive normal-momentum patch, consider the common scalar jet

$$
e_0=\frac12\bigl(\varrho^2+|\eta|^2+p_R^2+p_C^2\bigr)+FR,
\qquad F=2\sqrt2,
\qquad \varrho>0.
\tag{1}
$$

Its force is retained. Define

$$
\begin{aligned}
\tau&=s/\varrho,& E&=e_0,\\
P&=p_R+F\tau,& R_*&=R-p_R\tau-\tfrac12F\tau^2,\\
Q&=p_C,& C_*&=C-p_C\tau,\\
\eta_*&=\eta,& y_*&=y-\eta\tau.
\end{aligned}
\tag{2}
$$

The inverse is

$$
\begin{aligned}
\varrho&=\sqrt{2(E-FR_*)-P^2-Q^2-|\eta_*|^2},\\
s&=\varrho\tau,& p_R&=P-F\tau,& R&=R_*+P\tau-\tfrac12F\tau^2,\\
C&=C_*+Q\tau,& y&=y_*+\eta_*\tau.
\end{aligned}
\tag{3}
$$

Direct Poisson calculation, with $\{q_i,p_j\}=\delta_{ij}$, gives

$$
\boxed{
\{\tau,E\}=1,\quad \{R_*,P\}=1,\quad
\{C_*,Q\}=1,\quad \{y_{*,i},\eta_{*,j}\}=\delta_{ij},
}
\tag{4}
$$

and every mixed bracket is zero. For example, $\{\tau,e_0\}=1$, while the two terms in $\{R_*,e_0\}$ cancel the accelerating motion. Equivalently, the canonical form becomes $d\tau\wedge dE+dR_*\wedge dP+dC_*\wedge dQ+dy_*\wedge d\eta_*$. Thus $e_0=E$ and its Hamilton flow is translation in $\tau$.

At $s=0$, varying normal momentum with all original transverse coordinates fixed gives

$$
\left.\partial_\varrho\right|_{R,C,y,p_R,p_C,\eta}
=\varrho\partial_E.
\tag{5}
$$

By contrast, the energy-shell derivative in the axial section coordinate is

$$
\left.\partial_{R_*}\right|_{E,P,Q,y_*,\eta_*,C_*}
=\partial_R-\frac{F}{\varrho}\partial_\varrho.
\tag{6}
$$

These are different vector fields. Cancelling a coefficient of (5) supplies no coefficient of (6). A scalar force also cannot by itself produce an internal transition when the remaining coefficients preserve the dark space. The explicit chart (2) concerns (1), not the entire principal shape Hamiltonian.

## Actual energy section

The scalar principal part of the [actual fixed-type operator](fixed-type-crossing-packet.md#actual-shape-kinetic-energy) is

$$
H_j^0=\frac12\left[p_R^2+p_C^2+|p_q|^2+
R^{-2}|Cp_q-qp_C|^2\right]+V_j(R,C,|q|).
\tag{7}
$$

Write

$$
a=R/\sqrt2+\sqrt{3/2}\,C,\qquad
b=R/\sqrt2-\sqrt{3/2}\,C,
\tag{8}
$$

and restrict to a compact regular neighborhood with $a,b>0$. For the retained $P,T,D$ occupations,

$$
V_P=FR,\qquad V_T=FR+\delta,\qquad V_D=FR+2\delta,
\qquad
\delta=\sqrt{a^2+\tfrac32|q|^2}
+\sqrt{b^2+\tfrac32|q|^2}-a-b.
\tag{9}
$$

All three scalar energies coincide at $q=0$. On that contact section put $P=p_R$, $Q=p_C$ and $g_C=1+C^2/R^2$. The positive normal root is exactly

$$
\boxed{
\varrho_E^2=
\frac{2(E-FR)-P^2-Q^2}{g_C}-|\eta|^2.
}
\tag{10}
$$

In particular, the $C$-dependent metric cannot be dropped for a transverse profile of fixed width. The normal Hamilton speed there is $\partial_\varrho H_T^0=g_C\varrho_E$.

For a genuine local hypersurface use $s=0$ in the smooth Cartesian normal lift; $y$ may then be nonzero. Solve $H_T^0(R,C,y;P,Q,\varrho,\eta)=E$ for the positive root. This is a smooth scalar quadratic-root problem on any compact nonglancing patch, by $\partial_\varrho H_T^0>0$. Formula (10) is its restriction to $y=0$.

Let $\iota_E(z)$ be the resulting section, with $z=(R,C,y;P,Q,\eta)$, and let $\Phi_t$ be the actual Hamilton flow of $H_T^0$. The map

$$
(t,E,z)\longmapsto\Phi_t(\iota_E(z))
\tag{11}
$$

is a local canonical flowbox. Indeed, the pullback to $t=0$ has canonical form $dR\wedge dP+dC\wedge dQ+dy\wedge d\eta$ because $ds=0$ there, even when the solved root depends on $E,z$. Hamiltonian invariance of that form and $H_T^0\circ\Phi_t\circ\iota_E=E$ supply the remaining $dt\wedge dE$ term. This proves existence for the actual principal operator without substituting the explicit jet flow (3) for its nonlinear trajectory.

The density term $6h^2/R^2$, the full compensated angular operator, the cross term $h\mathcal T_a(Cp_a-q_ap_C)/R^2$, and all diagonal and off-diagonal Clifford matrices remain in the quantum operator. The flowbox does not discard them or prove that their transverse action is nonzero.

## Fixed-type source

Keep $\Lambda=(6,6,6,0)$, the contact stabilizer type $\sigma=(6,0,0)$ of dimension $714$, physical conjugation sign $-1$, and the exact angular embeddings $i_C,I_0$ of [the angular seed](angular-crossing-seed.md#dark-coefficient). To avoid confusing the embedding label with the shape coordinate, put

$$
C_\sigma=714^{-1/2}i_CI_0^*.
\tag{12}
$$

At each regular collinear $(R,C)$ use the actual decorated splitting maps, with

$$
\lambda(R,C)=\frac{(a+b)^3}{2a^3b^3},\qquad
J_{R,C,u}Z=\frac1{\sqrt{2\lambda}}
\left((K_{+,u}\widehat\otimes I)Z,
-(I\widehat\otimes K_{-,u})Z\right).
\tag{13}
$$

The exact Gram identities give $J_{R,C,u}^*J_{R,C,u}=I$ and $L_{P\oplus D,u}(R,C)J_{R,C,u}=0$. Both triangle occupations and the complete Cartan Clifford factor remain present. For $k e_2=\omega$, define

$$
T(R,C,\omega)=
U_T(k)J_{R,C,e_2}C_\sigma D_\Lambda(k)^{-1}.
\tag{14}
$$

Stabilizer intertwining makes this definition independent of $k$. It is smooth, equivariant, pointwise Hilbert--Schmidt unit, and instantaneously dark. Its angular dependence is retained; replacing it by a constant polarization would change the ordinary type and the compensated angular action.

Choose a fixed smooth compactly supported transverse envelope $g(R,C)$ in the regular chart. It may be odd in $C$, with the same compensated disconnected-Weyl convention as [the original fixed-type packet](fixed-type-crossing-packet.md). The exact splitting maps in (13) are transported with that convention under $a\leftrightarrow b$. One can equivalently choose a profile on $C>0$, together with its Weyl-related reflected profile on $C<0$, with support away from their common boundary. This realizes the required parity without asserting a nonzero value of an odd profile at $C=0$.

Use $gT$ as the transverse principal symbol of a flux-normalized positive-root Poisson input at energy $E$, on a regular incoming section before the focus. Its exact longitudinal dependence, conormal trace and lower-order matrix correction are determined by the actual incoming factorization. The scalar root (10) specifies only its principal normal momentum. The complete density, oscillator, band, endpoint, angular and Weyl reconstruction maps must be included, just as for the previous source. The direct Schur normalization of the multiplicity construction has a fixed normalization constant; no shrinking group-projection denominator is introduced.

This is a new stationary family. A fixed smooth transverse envelope has tangential momenta $O(h)$ in this section convention; it is not the old squeezed momentum-shell family after merely deleting its radial envelope. The [local Cauchy-freedom statement](stationary-contact-cauchy-freedom.md) explains why compatible transverse incoming data remain available, while the positive normal root fixes their longitudinal behavior. Microlocal Poisson construction on a regular incoming patch does not establish global outgoing or eigenfunction compatibility.

Freezing $T$ at a single aspect ratio does introduce a larger double-short bright term. This follows directly from the [normalized ratio vertex](aspect-ratio-vertex.md), with $F_\pm=K_\pm/\sqrt\lambda$ and $\theta=\arctan\sqrt{b/a}$. For a frozen source $J_u(\theta_0)Z$,

$$
L_{D,u}(\theta)J_u(\theta_0)Z
=\sqrt{\frac{\lambda(\theta)}2}
\left[F_{+,u}(\theta_0)\widehat\otimes F_{-,u}(\theta)
-F_{+,u}(\theta)\widehat\otimes F_{-,u}(\theta_0)\right]Z.
\tag{15}
$$

The identities $F_\pm^*\partial_\theta F_\pm=0$ and $(\partial_\theta F_\pm)^*\partial_\theta F_\pm=2I$ make its two derivative terms orthogonal, including for entangled Cartan coefficients. Consequently

$$
\left\|\left.\partial_\theta
\bigl[L_{D,u}(\theta)J_u(\theta_0)\bigr]\right|_{\theta_0}Z\right\|^2
=2\lambda(\theta_0)\|Z\|^2.
\tag{16}
$$

At equal spacing, $\partial_C\theta=-\sqrt3/(2R)$, so the squared norm of the first $C$ derivative is $3\lambda/(2R^2)$ on a unit coefficient. A fixed-width $C$ profile with frozen $T$ therefore contains a linear bright mismatch, whose contact passage starts at scale $h^{2/3}$; it cannot be used to isolate a proposed $h^{4/3}$ coefficient. The vanishing ratio connection concerns the long-pair adjoint contraction and does not cancel (16). The adapted source (14) is exactly dark at every $(R,C)$.

Finally, a fixed ordinary type in a fixed finite band has slow angular momentum $O(h)$, as proved in [the zero-angular-momentum geometry](zero-angular-crossing-geometry.md#fixed-ordinary-type-and-the-semiclassical-limit). On a fixed nonzero normal-momentum annulus, a freely chosen transverse impact of order $h^{1/3}$ is incompatible with this constraint. The angular dependence of (14) and its regular Cartesian lift must be kept through the focus. The flowbox allows transverse envelope variation; it does not supply independent macroscopic bend directions or a radiation lower bound.
