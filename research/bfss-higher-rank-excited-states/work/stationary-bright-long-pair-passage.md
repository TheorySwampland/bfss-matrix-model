# Stationary bright long-pair passage

Date: 2026-10-14. Batch: 043. Status: a fixed-energy local passage law into the long-pair occupation for the bright contact inclusion in physical conjugation sign $+1$. Its leading amplitude is $h^{2/3}$, with an $O(h^{3/4})$ remainder in the original endpoint convention. The actual local Schur correction realizes the law by a physical stationary family with a smaller perturbation of its incoming Cauchy pair. This is a local passage statement, not a global outgoing radiation lower bound. The unit [ENTRY](../ENTRY.md) was reread in full.

The proof uses the actual positive-root equation, scalar shape flow and regular focus construction of [the retained stationary passage](stationary-contact-retained-passage.md), with the different inclusion and physical sector of [the bright source family](stationary-bright-source-family.md). The finite-fiber input is the complete splitting identity in [the decorated kernel](decorated-crossing-kernel.md). The final exact local correction is [the physical Schur correction](local-stationary-schur-correction.md). The unchanged $h^{4/3}$ dark calculation is not reused as the bright coefficient.

## Bright datum

Keep the ordinary type $\Lambda=(6,6,6,0)$ and its contact stabilizer type $\sigma=(6,0,0)$, of dimension $714$. Write $z=(R,C)$ and use the actual shape quantities

$$
\begin{gathered}
a=R/\sqrt2+\sqrt{3/2}\,C,
\qquad b=R/\sqrt2-\sqrt{3/2}\,C,
\qquad \lambda(z)=\frac{(a+b)^3}{2a^3b^3},\\
g_C=1+C^2/R^2,
\qquad \nu_E(z)=\sqrt{2(E-FR)/g_C},
\qquad v_E(z)=g_C\nu_E(z),
\qquad F=2\sqrt2,\\
\alpha(z)=\frac34(a^{-1}+b^{-1}),
\qquad \kappa(z)=\alpha(z)v_E(z)^2,
\qquad \chi=\frac32.
\end{gathered}
\tag{1}
$$

The constant $\chi$ in (1) converts the physical middle-center bend to the body Jacobi variable $q$. It is not the aspect-dependent normal metric $g_C$. Work on a fixed compact shape neighborhood with $a,b,E-FR>0$.

On the complete long-pair fast--Cartan coefficient space define the isometric bright inclusion

$$
J^+_{z,u}Z=\frac1{\sqrt{2\lambda(z)}}
\binom{(K_{+,u}\widehat\otimes I)Z}
{+(I\widehat\otimes K_{-,u})Z}.
\tag{2}
$$

The mixed Ward Gram $K_v^*K_u=\lambda(v\cdot u)I$ gives

$$
\boxed{(J^+_{z,u})^*J^+_{z,u}=I,
\qquad L_{P,v}(z)J^+_{z,u}
=\sqrt{2\lambda(z)}(v\cdot u)I.}
\tag{3}
$$

Both triangle orientations and every Cartan factor are retained. This is a bright source toward $P$ in physical conjugation sign $+1$, with its compatible compensated Weyl lift. The [exact angular selection rule](extremal-angular-selection.md#angular-and-conjugation-type) places the entire $\Lambda=(6,6,6,0)$ long-pair multiplicity in that sign. The earlier dark inclusion with a minus between its orientations has sign $-1$ and its genuine $P_{002}$ component is identically zero. The present theorem changes the source sector; it supplies no $P_{002}$ exit for that negative-sign family.

Let $C_\sigma(\omega)$ be the compatible equivariant long-pair coefficient obtained from the fixed $\sigma$ embedding, with pointwise Hilbert--Schmidt norm one and the common factor $714^{-1/2}$. Put

$$
T_+(z,\omega)=J^+_{z,\omega}C_\sigma(\omega),
\qquad
a_{+,E,\epsilon}(z,\omega)
=|S^7|^{-1/2}g_\epsilon(z)T_+(z,\omega).
\tag{4}
$$

For a concrete normalized profile, choose a real $g\in C_c^\infty((-1,1)^2)$, even in its second variable, supported where $1/4<|c|<3/4$, with $\|g\|_2=1$, and put $g_\epsilon(R,C)=\epsilon^{-1}g((R-R_0)/\epsilon,C/\epsilon)$. The bright disconnected-Weyl relation requires precisely this even $C$ profile. Its width is fixed before $h\to0$. Equation (4) has unit norm. Its central principal data are $q=0$, $p_q=\nu_E(z)\omega$, and $p_R=p_C=0$. The actual scalar flow determines the incoming shape momenta; they are not reset to zero on the incoming section. This even profile implements the normalizer condition; changing shape parity does not change physical color-conjugation sign, whose action fixes the shape.

The coefficient $T_+$ is smooth on the finite ordinary-type angular family, and the graph estimates of the [source construction](stationary-contact-source-family.md#incoming-realization) apply with $J$ replaced by $J^+$. In particular, it introduces no independent longitudinal energy envelope and no freely prescribed impact profile. The physical density, oscillator, angular, Weyl, finite-band and exact endpoint identifications are retained.

## Result

Set

$$
\rho=h^{5/16},\qquad r_*=h^{3/5},
\qquad c_1=3^{1/6}\Gamma(2/3).
\tag{5}
$$

Let $\mathscr O_{P,E,h}^{(2),+}$ denote the complete selected $T\to P$ positive-flux contact observation in the original source convention, with the actual through-second-order physical reconstruction. Its outgoing reference includes the actual scalar shape flow and diagonal internal evolution. Then

$$
\boxed{
\mathscr O_{P,E,h}^{(2),+}a_{+,E,\epsilon}
=h^{2/3}\mathcal V_{P,E,h}
\bigl[|S^7|^{-1/2}g_\epsilon\,k_P\,C_\sigma\bigr]
+O_{E,\epsilon}(h^{3/4}),}
\tag{6}
$$

where the matched outgoing scalar and flux identification is isometric to the indicated precision and

$$
\boxed{
k_P(z)=-c_1\sqrt{2\chi\lambda(z)}\,
v_E(z)\kappa(z)^{-2/3}
=-c_1\sqrt{2\chi\lambda(z)}\,
\alpha(z)^{-2/3}v_E(z)^{-1/3}.}
\tag{7}
$$

The sign in (7) uses the original canonical splitting phase, the increasing signed trajectory, and the same incoming/outgoing scalar Maslov identification as the preceding Poisson construction. A rephasing of the target changes this displayed sign and its target vector together; the Gram below is invariant.

For a normalized source, define

$$
\mathcal M_{P,E,\epsilon}^2
=\int |g_\epsilon(z)|^2\,
2\chi\lambda(z)c_1^2v_E(z)^2\kappa(z)^{-4/3}\,dz>0.
\tag{8}
$$

Then

$$
\|\mathscr O_{P,E,h}^{(2),+}a_{+,E,\epsilon}\|^2
=h^{4/3}\mathcal M_{P,E,\epsilon}^2+O_{E,\epsilon}(h^{17/12}),
\tag{9}
$$

and its amplitude is at least $\frac12\mathcal M_{P,E,\epsilon}h^{2/3}$ for sufficiently small $h$. At the symmetric shape $a=b=a_0$, $v_E=\nu_E$ and $\lambda=4/a_0^3$, so

$$
k_P(R_0,0)
=-\frac{2\sqrt3}{a_0^{3/2}}\,
c_1\nu_0\left(\frac{3\nu_0^2}{2a_0}\right)^{-2/3}
=-2^{5/3}\Gamma(2/3)a_0^{-5/6}\nu_0^{-1/3}.
\tag{10}
$$

The compatible discrete lift acts on both source and target. Disjoint reflected transverse supports cannot cancel their squared norm in (8).

## Root and phase

Keep the full scalar operator from the retained passage, including

$$
\frac12\left[p_R^2+p_C^2+p_q^2+
R^{-2}|Cp_q-qp_C|^2\right],
\qquad V_P=FR,\quad V_T=FR+\delta,
\tag{11}
$$

where $\delta=\alpha(z)|q|^2+O(|q|^4)$. The occupation difference for this passage has the opposite sign to the double-pair difference:

$$
\delta_P=V_P-V_T=-\alpha(z)|q|^2+O(|q|^4).
\tag{12}
$$

For the common scalar normal pencil, the positive roots obey

$$
p_T-p_P=\frac{2(V_P-V_T)}{v_T+v_P}.
\tag{13}
$$

Consequently the actual relative action satisfies

$$
S_T-S_P=-\frac{\alpha(z)}{3v_E(z)}r^3+O(r^5),
\qquad
\Phi_P(t,z)=-\frac{\kappa(z)}3t^3+O(t^5).
\tag{14}
$$

Here $r=v_Et+O(t^3)$ on the signed trajectory. The exact scalar time parity retains the $O(t^5)$ phase remainder, including the force $F$ and the cross kinetic term. The relative shape transport and half-density are $I+O(t^4)$ on the fixed smooth source graphs, as in the earlier calculation. These are estimates after extraction of the actual scalar action; they are not a freezing of the physical propagator.

In the physical unit-flux graph the first spatial interaction is $-iC_{PT}\,dr/\sqrt{v_Pv_T}$, with $C_{PT}=\sqrt\chi L_{P,q}+O(|q|^3)$. Since $dr/dt=v_T$, its coefficient in Hamilton time is

$$
-iC_{PT}\sqrt{v_T/v_P},dt.
\tag{15}
$$

At contact the ratio is one. Internal transport and all smooth frame factors therefore give the first-action amplitude

$$
q_P(t,z)T_+(z,\omega)
=a_1(z)t\,C_\sigma(\omega)+O_{\mathcal G}(t^2),
\qquad a_1(z)=\sqrt{2\chi\lambda(z)}\,v_E(z).
\tag{16}
$$

Only this first jet contributes at order $h^{2/3}$. The complete canonical second coefficient, root correction, connection and internal Yukawa evolution remain in the equation. Their first possible additional action is bounded by $O(h\rho)$ or by the $O(t^2)$ term in (16), both below the remainder in (6).

## Cubic moment and endpoint

The signed whole-line cubic moment is

$$
\int_{\mathbb R}t\,e^{-i\kappa t^3/(3h)}\,dt
=-ic_1\kappa^{-2/3}h^{2/3},
\qquad \kappa>0.
\tag{17}
$$

The integral is understood by Abel regularization, or by subtraction of its oscillatory endpoint primitives. It follows by splitting at zero and using the sine integral after $s=\kappa t^3/(3h)$. Multiplication by the Born factor $-i a_1$ gives $-a_1c_1\kappa^{-2/3}h^{2/3}$, proving the sign and scale in (7).

On the physical annular endpoints, the corresponding signed Hamilton times are $\pm\tau_\rho(z)$, with $\tau_\rho\asymp\rho$. Twice integrating the tails by parts gives

$$
\begin{aligned}
\int_{-\tau_\rho}^{\tau_\rho}
t\,e^{-i\kappa t^3/(3h)}\,dt
={}&-ic_1\kappa^{-2/3}h^{2/3}\\
&+\frac{ih}{\kappa}
\left[\frac{e^{-i\kappa t^3/(3h)}}{t}\right]_{-\tau_\rho}^{\tau_\rho}
+O(h^2\rho^{-4}).
\end{aligned}
\tag{18}
$$

The first tail is $O(h/\rho)$ and must be matched to the source convention. Use precisely the original endpoint multiplier

$$
S_{PT}=-\frac{C_{PT}}{V_P-V_T},
\qquad S_{TP}=-S_{PT}^*,
\qquad G_\rho=e^{hS_\rho},
\tag{19}
$$

on its endpoint annulus, along with its complete two-row Cauchy transformation. The $D,T$ entry and the other originally prescribed endpoint entries remain present. There is no division at the focus.

The order-$h$ endpoint contribution is $+h[e^{i\Phi_P/h}C_{PT}/\delta_P]_-^+$, transported in the same diagonal reference. For (16), $C_{PT}/\delta_P=-a_1/(\kappa t)+O(1)$, so it cancels exactly the $+ha_1\kappa^{-1}[e^{-i\kappa t^3/(3h)}/t]_-^+$ term obtained by multiplying (18) by $-i a_1$.

For completeness, unit-flux conversion replaces the divided vertex by

$$
\gamma_{PT}\frac{C_{PT}}{\delta_P},
\qquad \gamma_{PT}=\frac{v_P+v_T}{2\sqrt{v_Pv_T}}=1+O(t^4).
\tag{20}
$$

The complete original Cauchy endpoint gives the same factor. Its replacement by one would cost only $O(h\rho^3)$. The conormal derivative of $G_\rho$ and tangential ordering contribute $O(h^2\rho^{-2})$ on the inherited graphs. The exponential remainder is also $O(h^2\rho^{-2})$, because $\|S_\rho\|=O(\rho^{-1})$. Thus no unmatched $O(h/\rho)$ term remains.

## Error and exact realization

The source is bright, so no dark angular identity is needed. The regular inner Poisson comparison and its outer angular expansion have field error $O(h^{4/5})$ for the radii (5). Even this unselected field error is $o(h^{3/4})$; one may also use the stronger first-edge factor from the prior proof. The actual regular inner first action is bounded by $O(r_*^2+h r_*)$, adequate here. The first angular field correction on the outer annulus is $O(h/r)$ and its multiplication by the linear vertex integrates to $O(h\rho)$.

The integral first-edge norm is $O(\rho^2+h|\log h|)$ on the complete retained graph. Thus the full Duhamel remainder beyond the first action is already $O(\rho^4)$, without using any dark gain or two-edge cancellation. The first action of the complete second coefficient is $O(h\rho)$. These bounds retain the exceptional occupations and all internal transports. The sharper occupation-star bounds from the preceding proof remain available but are unnecessary at the present precision.

The $O(t^2)$ amplitude remainder in (16) integrates to $O(\rho^3)$. Replacing the actual phase in (14) by its cubic part inside the first action costs at most $O(\rho^7/h)$. Keeping the complete physical endpoint cancels its corresponding exact boundary; replacing that boundary by its cubic first-jet expression costs $O(h)+O(\rho^4)$. All these estimates are uniform on the fixed smooth shape family.

Collecting the bounds gives the conservative error

$$
\begin{aligned}
O\bigl(&h^2\rho^{-4}+\rho^3+\rho^7/h+h+\rho^4
+h^2\rho^{-2}+h\rho+h^{4/5}+r_*^2\\
&+\rho^6+h\rho^3+h^2\rho^2+h^2\rho\bigr)
=O(h^{3/4}).
\end{aligned}
\tag{21}
$$

The smallest exponent is the second cubic tail, $2-4(5/16)=3/4$. It exceeds $2/3$ by $1/12$.

The actual second-order band and positive-root reconstruction supplies physical fields $u_h^{(2),+}$ with $(\mathbb H_h-E)u_h^{(2),+}=O(h^3)$ on the central neighborhood. This residual estimate uses their bounded finite graph norms and does not require source darkness. Applying the same exact local Schur correction gives

$$
(\mathbb H_h-E)u_h^+=0,
\qquad \|u_h^+-u_h^{(2),+}\|_{H_h^2}=O(h^2),
\qquad \|\delta\mathcal C_hu_h\|=O(h^{3/2}).
\tag{22}
$$

Thus (6)--(9) also hold for the corrected local physical stationary family, with its complete incoming pair perturbed by $O(h^{3/2})$. This perturbation is smaller than the displayed remainder. An exactly unchanged incoming pair is not asserted.

The output occupation $P$ is the long-pair channel, whereas $D$ is the double-short occupation. The positive local coefficient here addresses that distinction. Continuing this particular Cauchy output into actual open radiation still requires the [global contact transmission operator](stationary-contact-global-transmission.md), its full matching compatibility and its other source columns. Local positivity in (8) does not set those conditions or prove a global radiation minor.
