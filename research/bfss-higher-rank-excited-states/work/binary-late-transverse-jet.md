# Binary late transverse jet

Date: 2026-10-20. Batch: 060. Status: the full first transverse jet of the selected late triangle row is zero by the actual disconnected symmetry. This includes the original source, both triangle orientations, complete Clifford transport, root-frame derivatives, canonical reconstruction and moving crossing section. Its geometrical asymmetry is nonzero, so freezing those derivatives would not be justified. A separate new exact calculation of a complete fermionic target column also cancels on the actual transported source, now including Cartan-root contractions and the retained-diagonal correction. Neither result establishes stronger leakage or improves the source-exhaustive cap threshold. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged certificate was used.

## Result

Keep the original source of [complete contact observation](complete-contact-higher-pair-observation.md), with its exact physical type $\Lambda=(6,6,6,0)$, conjugation sign $-1$, second-order preparation, endpoint identification and squeezed envelope. Use the same selected target as in [the late triangle calculation](binary-late-triangle-transfer.md):

$$
p_-=\frac{a_{13}^2-b_{13}^2}{2\sqrt2}\otimes c_4,\qquad
a_{13}=B_{13,z}^\dagger B_{31,u}^\dagger\Omega,\qquad
b_{13}=B_{13,u}^\dagger B_{31,z}^\dagger\Omega.
\tag{1}
$$

Here $z$ is the unit complex null highest vector perpendicular to the center plane. Products in (1) mean the corresponding creation polynomials, with their displayed oscillator normalization.

Let $\zeta$ be the incoming slow phase and let $\kappa_\ell(\zeta)$ be its unique late $T111\to P004$ hitting relation near the central symmetric trajectory. Remove the exact common switched scalar action. With the actual transported body coefficient $u_T(\zeta)$ and a symmetry-equivariant continuation of (1), define the complete scalar row

$$
F(\zeta)=
\left\langle
p_-(\kappa_\ell(\zeta)),
b_{3,PT}(\kappa_\ell(\zeta))u_T(\zeta)
\right\rangle .
\tag{2}
$$

The angular multiplicity convention is the original physical column normalization. No bosonic compression replaces $u_T$ or $b_{3,PT}$.

Write $C_0,p_C$ for the original axial-asymmetry position and momentum. The new exact identity is

$$
\boxed{
F(-C_0,-p_C;\zeta_{\rm sym})
=F(C_0,p_C;\zeta_{\rm sym}),\qquad
\partial_{C_0}F(0)=\partial_{p_C}F(0)=0.}
\tag{3}
$$

The central zero from the preceding batch extends throughout the nearby symmetric trajectory family. In particular the other squeezed tangential momentum obeys

$$
\boxed{\partial_{p_R}F(0)=0.}
\tag{4}
$$

Thus none of the original width-$h^{1/3}$ momentum variations produces a selected $h^{17/6}$ signal.

## Actual geometric derivative

The symmetry conclusion does not arise because the incoming perturbation fails to change the late geometry. To make that distinction explicit, set

$$
k=\sqrt{3/2},\qquad R=\sqrt2a,\qquad
C=x/k,\qquad q=(z_b/k)u.
\tag{5}
$$

The intact triangle principal Hamiltonian, including the compensated angular kinetic term, is

$$
H_T=\frac{p_a^2}{4}+\frac34(p_x^2+p_z^2)
+\frac{(xp_z-z_bp_x)^2}{4a^2}
+r_{12}+r_{23}+2a,\qquad
r_{12,23}=\sqrt{(a\pm x)^2+z_b^2}.
\tag{6}
$$

On the symmetric ray, put $P=p_z=2\dot z_b/3$ and $r=\sqrt{a^2+z_b^2}$. For either initial odd perturbation, let $\xi=\delta x$ and $\pi=\delta p_x$. Its exact Jacobi equation is

$$
\begin{aligned}
\dot\xi&=-\frac{z_bP}{2a^2}\xi+
\left(\frac32+\frac{z_b^2}{2a^2}\right)\pi,\\
\dot\pi&=-\left(\frac{P^2}{2a^2}+\frac{2z_b^2}{r^3}\right)\xi+
\frac{z_bP}{2a^2}\pi,
\end{aligned}
\quad
\begin{cases}
(\xi,\pi)_{C_0}(0)=(k,0),\\
(\xi,\pi)_{p_C}(0)=(0,1/k).
\end{cases}
\tag{7}
$$

The first variations of $a,z_b,p_a,p_z$ vanish. The inertial long-axis angle nevertheless changes. If $\Theta$ denotes its variation,

$$
\dot\Theta=-\frac{P\xi-z_b\pi}{2a^2},\qquad \Theta(0)=0.
\tag{8}
$$

At the late event $r=3a$, $z_b=2\sqrt2a$,

$$
\delta r_{12}=\xi/3,\qquad
\delta r_{23}=-\xi/3,\qquad
\delta r_{13}=0,\qquad
\partial_{C_0}t_\ell=\partial_{p_C}t_\ell=0.
\tag{9}
$$

The inertial root angles satisfy

$$
\delta\phi_{12}=\delta\phi_{23}
=\Theta-\frac{z_b}{r^2}\xi,\qquad
\delta\phi_{13}=\Theta.
\tag{10}
$$

For example, let $A=a_0$, $L=2\sqrt2$, $S=\operatorname{arsinh}L$ and $\mu=A/v^2$. Expansion of (7)–(8) along the actual symmetric ray gives

$$
\begin{aligned}
\xi_{\ell,p_C}
&=\frac{kA}{v}\left[L-3\mu(L+S)+O(\mu^2)\right],\\
\pi_{\ell,p_C}
&=\frac1k\left[1+\mu(LS-8)+O(\mu^2)\right],\\
\Theta_{\ell,p_C}
&=\frac{k\mu}{v}\left[LS-4+O(\mu)\right],\\
\partial_{p_C}\phi_{12,\ell}
=\partial_{p_C}\phi_{23,\ell}
&=\frac{k}{v}\left[-\frac89+
\frac{4\mu}{9}(LS-7)+O(\mu^2)\right].
\end{aligned}
\tag{11}
$$

Also $\partial_{C_0}x_\ell=-5k/3+O(\mu)$. The nonzero short-root derivative in (11) is precisely why a calculation of the raw tensor at a frozen frame would not be a calculation of (2). Equations (7)–(10), rather than the optional large-$v$ expansion, suffice for the exact symmetry argument below.

## Disconnected character

Use the physical stabilizer from [extremal angular selection](extremal-angular-selection.md#preparation-and-disconnected-stabilizer). Let $Q$ rotate the $(e,f)$ plane by $\pi$, with $f$ perpendicular to the center plane, and let $W_{13}$ exchange the two outer colors. The combined operation is

$$
\delta=U(Q)W_{13},\qquad
(C_0,p_C)\longmapsto(-C_0,-p_C).
\tag{12}
$$

One may choose $f$ perpendicular also to $z,\overline z$ to check the highest vector without changing its polarization. The covariant statement retains the common reflected $\operatorname{Spin}(7)$ tensor and the right ordinary action $D_\Lambda(Q)^{-1}$.

The original short splitting has the same positive graded reversal in its $BB$ and $FF$ terms. For $FF$, the minus from interchanging two fermions cancels the minus in $(\gamma_u\gamma_z)^t=-\gamma_u\gamma_z$. The explicit difference between the two triangle orientations therefore gives the original body coefficient intrinsic disconnected sign $-1$.

The same operation exchanges $a_{13}$ and $b_{13}$ in (1). Its Cartan highest tensor has positive canonical reflection sign. Consequently the target body coefficient has the same intrinsic sign $-1$. Omitting either the opposite triangle orientation or the graded short-root reversal would change this calculation.

Let $R_T,R_P$ denote these unitary body-map actions, including their right ordinary representation. Equivariance of the exact Hamiltonian, physical density, oscillator frames, canonical recursion and local hitting relation gives

$$
\begin{aligned}
u_T(-\varepsilon)&=-R_Tu_T(\varepsilon),\\
p_-(-\varepsilon)&=-R_Pp_-(\varepsilon),\\
B(-\varepsilon)&=R_PB(\varepsilon)R_T^{-1},
\qquad B=b_{3,PT},
\end{aligned}
\tag{13}
$$

for either odd parameter $\varepsilon$. The scalar contraction in (2) is therefore even, proving (3). The exact switched action, unitary half-density and stationary slope have the same equivariance; no omitted scalar phase restores an odd first jet.

Equivalently, in a grading-compatible covariant frame, $u_T,p_-$ are odd at the center, their first derivatives are even, and $\nabla_\varepsilon B$ reverses the grading. The complete differentiated row is

$$
\partial_\varepsilon F
=\langle\nabla_\varepsilon p_-,Bu_T\rangle
+\langle p_-,(\nabla_\varepsilon B)u_T\rangle
+\langle p_-,B\nabla_\varepsilon u_T\rangle=0.
\tag{14}
$$

Each term has incompatible grades in that frame. In particular, the actual internal derivative is included through

$$
\nabla_\varepsilon U_T(t,0)
=-i\int_0^t U_T(t,s)
(\nabla_\varepsilon Y_T(s))U_T(s,0)\,ds,
\tag{15}
$$

with the corresponding transported endpoint frames. A nonzero one-orientation derivative of a bare cubic or quintic tensor is not a counterexample to (14).

## Symmetric variation

Parity alone does not address $p_R$. The preceding batch supplies the stronger fact needed for (4). Its exact four-family source transport allows arbitrary nearby symmetric functions $a(t),z_b(t)$. The target with Cartan vector $c_4$ sees only $RR,RL,LL$, with arbitrary transported coefficients. Their complete contractions vanish separately at the resonance ratio $r=3a$.

Neither the static cancellation nor its geometric exclusion assumes slow radial momentum zero. In particular, the identity

$$
(p_0)_{13}
=-\frac{v_{13}\cdot p_{13}}{d_{13}}=0
\tag{16}
$$

used there refers to the eliminated fast longitudinal momentum on an aligned root. It does not set the slow momentum $p_a$ to zero. Varying the incoming symmetric spacing, radial momentum or bend speed therefore stays inside the central zero family. This proves (4) and removes the analogous symmetric first derivatives.

## Packet consequence

The original scalar momentum profile in $p_C=h^{1/3}k_C$ is the odd Hermite function $\phi_1(k_C)$, up to its common Fourier phase. A putative linear coefficient would produce $k_C\phi_1$, which is even and has the wrong scalar reflection character for the target (1). The first allowed pure asymmetry profile is

$$
k_C^2\phi_1
=\frac32\phi_1+\sqrt{\frac32}\phi_3,\qquad
\|k_C^2\phi_1\|=\frac{\sqrt{15}}2.
\tag{17}
$$

No nonzero second derivative is asserted. Its possible scale would be

$$
h^{5/2}h^{2/3}=h^{19/6}=o(h^3),
\tag{18}
$$

which cannot dominate the existing uncertainty in the full cap argument.

More generally, (3)–(4), the original normalized moments and the exact switched-action operator imply that the selected direct row costs at most $O(h^{19/6})$ from the squeezed tangential variables. Conservatively retaining first derivatives in the normal width-$\sqrt h$ variables costs $O(h^3)$. The unchanged matched-history and original-reconstruction remainder is also $O(h^3)$. Thus the available statement is

$$
\boxed{
\|\text{selected late }p_-\text{ component of the original source}\|
\le Ch^3.}
\tag{19}
$$

The selector in (19) is transported through the complete internal $P$ evolution and the same binary completion, so it measures the row (2), rather than a frozen bare outgoing oscillator coefficient.

There is no normalized $h^{17/6}$ observation from this first jet. The hypothetical cap amplitude $h^{10/3}$ and positive full product $h^{17/3}$ that such an observation would have supplied are consequently not established.

## Complete fermionic column

The structural first-jet zero permits a different target calculation without confusing a partial bosonic row with an actual source amplitude. Retain the original source's $RC$ and $RE$ transport components. With $C_+,E_-$ denoting its two active Cartan families in the positive triangle orientation, their normalized ordinary forms contain

$$
\begin{aligned}
S_A&=-\frac14\sum_{\mu,\nu}T^A_{\mu\nu}
\left(F_{12,\mu}^\dagger B_{23,z}^\dagger
-B_{12,z}^\dagger F_{23,\mu}^\dagger\right)
B_{31,z}^\dagger\Omega\otimes c_{A,\nu},\\
T^{C_+}&=\gamma_u\gamma_z,\qquad
T^{E_-}=\gamma_z .
\end{aligned}
\tag{20}
$$

The restrictions of the displayed Clifford matrices are to the source and Cartan chiralities fixed by the actual root frames. The vector $c_{A,\nu}$ replaces the highest vector in family $A$ by spinor $\nu$ and leaves the other Cartan factors unchanged. The transported coefficients are $-x_Rx_C$ and $-x_Rx_E$, beginning at order $v^{-1}$. These are components of the unchanged source, not new chosen inputs.

Choose the target column

$$
Z_{A,\lambda\nu}
=\frac1{\sqrt2}F_{13,\lambda}^\dagger
B_{13,u}^\dagger(B_{31,z}^\dagger)^2
\Omega\otimes c_{A,\nu},
\qquad A=C_+,E_-.
\tag{21}
$$

Its complete matrix coefficient must include the contracted Cartan-root and mixed Gauss terms that did not contribute to the previous all-bosonic detector. The new [exact column calculation](late-triangle-odd-column.md), [certificate](late-triangle-odd-column.py), and [saved successful computation record](late-triangle-odd-column.txt) perform this extension.

Write $H_1=D+O$, with $D$ preserving fast energy and $O$ off energy. The full static Cartan extension uses

$$
[H_0,S_1]=-O,\qquad
\mathcal B_3=
P\left([H_2,S_1]
+\frac12[[D,S_1],S_1]
+\frac13[[O,S_1],S_1]\right)P.
\tag{22}
$$

The Cartan Clifford generators are included in $H_1,H_2$ before taking brackets. The selected result has fast degree five and Cartan degree zero. The middle term in (22) is essential; the earlier purely-fast formula cannot be substituted for it.

Let $M_{12}$ and $M_{23}$ be the $8\times8$ matrices extracted from the two short-fermion placements in (20), with the common external oscillator factors suppressed. At $s=1$, $r/s=3/2$, put $z=(f_1+if_2)/\sqrt2$ and

$$
K=(\gamma_{f_1}\gamma_{f_2})|_{S_-}.
\tag{23}
$$

Both placements have exactly the same three contributions:

| Contribution in (22) | $M_{12}$ and $M_{23}$ |
| --- | --- |
| $[H_2,S_1]$ | $-\frac76 I$ |
| $\frac12[[D,S_1],S_1]$ | $-\frac1{36}(I+iK)$ |
| $\frac13[[O,S_1],S_1]$ | $\frac49 I+\frac{5i}{18}K$ |

Consequently the full matrix identity is

$$
\boxed{
M_{12}=M_{23}=-\frac34 I+\frac i4K,\qquad
(M_{12}-M_{23})T^A=0.}
\tag{24}
$$

This is an entrywise identity before either source Clifford matrix is contracted. Homogeneity restores the common factor $s^{-7/2}$. It is not cancellation of a sampled Cartan expectation or a single selected spinor entry.

The new target is also killed by the long bosonic trace annihilator:

$$
Q_{13}Z_{A,\lambda\nu}=0,\qquad
Q_{13}=\sum_j B_{13,j}B_{31,j},
\tag{25}
$$

because $u\cdot z=0$. The maximal degree-five geometric terms retain the corresponding long pair creator, as in the preceding batch. A fermionic long pair instead adds two fast fermions: a triangular even vertex consuming the source's short fermion already produces one fast fermion, so that possibility has three fast fermions and cannot reach (21). Number-preserving quadratic terms cannot supply the additional two long quanta. Thus the oscillator-frame and slow Weyl inventory does not alter (24).

For the exact transported source, fixed Cartan factor $C_+$ or $E_-$ also allows the $LC$ or $LE$ term. It contains an initial long-$31$ fermion, which must be removed to reach the two long-$31$ bosons of (21). That needs seven external fast legs and is absent from a quintic row. The opposite triangle orientation has active Cartan factors $C_-,E_+$, orthogonal to the two fixed factors in (21). The remaining Cartan components are likewise orthogonal. Therefore (24) gives the complete central row identity

$$
\boxed{\langle Z_{A,\lambda\nu},b_{3,PT}u_{T,v}\rangle=0
\quad(A=C_+,E_-;\ \lambda,\nu=1,\ldots,8).}
\tag{26}
$$

Its equivariant physical translates have the same zero. There is no assumption that a single orientation by itself is a complete physical multiplet.

## Remaining target

The batch closes the selected first-jet route and the complete fermionic column (21). The two identical nonzero matrices in (24) show specifically how another apparently available order-$v^{-1}$ source component is annihilated by the actual short-root difference.

The full decorated $P004$ tensor is still open. No identity is proved on every target polarization, and no nonzero later conversion of the connected-root $M$ packet is supplied here. The zeros (19) and (26) therefore do not declare the whole triangle source dark or establish a positive full matching product.
