# Stationary higher-pair detector

Date: 2026-10-14. Batch: 044. Status: direct fixed-profile detector normalization, its physical angular and Weyl lift, and a selected isolated-$D$ overlap using [the simple-switch operator estimate](stationary-simple-switch-operator.md). The derivation awaits independent review. No global radiation or core-reachability statement is made. The unit [ENTRY](../ENTRY.md) was reread in full.

## Source norm

Use the actual dark family of [the stationary contact source](stationary-contact-source-family.md), in the fixed physical sector

$$
\Lambda=(6,6,6,0),\qquad \mathsf C=-1.
\tag{1}
$$

Its scalar shape profile $g_\epsilon(R,C)$ has fixed width, is odd in $C$, is supported in $\epsilon/4<|C|<3\epsilon/4$, and has norm one in $dR\,dC$. The number $\epsilon>0$ is fixed before $h\to0$. The angular coefficient is the directly normalized, finite-type coefficient with the complete Cartan module. It is not a coherent packet with transverse width $\sqrt h$.

After the actual scalar and physical flux identifications, write the isolated $D=(2,2,0)$ contact output as

$$
U_{D,h}=h^{4/3}A_{D,h}+E_{D,h},\qquad
\|E_{D,h}\|\le C_\epsilon h^{11/8}.
\tag{2}
$$

Here $A_{D,h}$ is the actual realization of the body amplitude $g_\epsilon\mathsf K_E$, including all angular, density and source factors. Equation (2) can be read for one normalized column or for its whole $V_\Lambda$ multiplet. For the latter, equivariance and Schur's lemma identify the operator norm with the normalized body-coefficient norm. The error is measured in the complete specified incoming $D$ Cauchy Hilbert norm. No weighted coherent-packet norm of that error is assumed.

The secondary target is the four-long occupation $P_4=(0,0,4)$ with the selected fast $(3,0,0)$ row and its full Cartan coefficient. The [complete higher-pair tensor](stationary-higher-pair-transfer.md#actual-stationary-source) supplies

$$
M\mathcal R_C
=\frac{8\sqrt\lambda}{s^4}
\left(2p_d\otimes c_{\rm col}+p_s\otimes c_{\rm rel}\right),
\qquad
\|M\mathcal R_C\|^2=\frac{320\lambda}{s^8}.
\tag{3}
$$

This is the actual contact tensor. Its scalar contact factor, internal transport, two switching factors, action, and physical flux must still be included in a propagated amplitude; $320\lambda/s^8$ alone is not that propagated Gram.

## Actual branch

The [separated higher-pair geometry](stationary-separated-higher-pair-geometry.md) uses the zero-angular-momentum reduced kinetic energy. In particular, the free trajectory with $C\ne0$ still reaches a simultaneous equilateral event. A fixed off-center shape support does not by itself prove order separation. The actual $D$ force supplies the separation. In its variables $X=\sqrt{3/2}C$, initial axial length $A$, and large fixed bend speed $w$, the signed time difference has leading term

$$
t_{23}-t_{12}
=\frac{2XA}{\sqrt3w^3}
\left(22-\frac{29}{\sqrt3}\operatorname{arsinh}\sqrt3\right)
+\text{higher terms}.
\tag{4}
$$

The parenthesis is negative. Thus on a sufficiently small fixed positive $C$ lobe, at sufficiently large fixed $w$, the stationary ordered branch is

$$
D\longrightarrow M_2=(2,0,2)\longrightarrow P_4;
\tag{5}
$$

the negative lobe has its physical Weyl-reflected $M_1=(0,2,2)$ branch. The resulting separation is fixed in $h$. Constants may depend on the chosen shape width and speed. No frozen-axis trajectory is substituted for these broken Hamiltonian flows.

Work first on the positive-lobe fundamental chart. Put $g_+=\sqrt2\,g_\epsilon|_{C>0}$, so $\|g_+\|=1$. Denote the actual two-switch canonical graph on this chart by $\kappa$, and its scalar-action, half-density and flux identification by $\mathcal U_{\kappa,h}$. Let

$$
b_E(z)
=\mathsf B_E(z)\mathsf K_E(z),\qquad z=(R,C),
\tag{6}
$$

be the complete selected principal output coefficient, with the fixed angular coefficient understood. The map $\mathsf B_E$ includes the two actual pair vertices, the internal transports before, between and after them, and their stationary positive-flux factors. The full scalar action belongs to $\mathcal U_{\kappa,h}$ and is not frozen or folded into a slowly varying amplitude.

At the symmetric limiting ray the complete contraction tends to the established central value

$$
-\frac{i\pi\eta_E}{\alpha_*}
\langle p_*,M(s_*)U_v\mathcal R_C\rangle,
\qquad
\langle p_*,M(s_*)U_v\mathcal R_C\rangle
=\frac{8\sqrt{5\lambda}}{s_*^4}+O(v^{-2}).
\tag{7}
$$

Here $p_*=(2p_d\otimes c_{\rm col}+p_s\otimes c_{\rm rel})/\sqrt5$, and $\eta_E$ is the actual scalar contact factor. The one ordered tensor tends to $M/2$, while its two full simple-crossing Fresnel factors recover (7). Formula (7) is nonzero for sufficiently large fixed speed. Its use on a fixed lobe requires the actual smooth principal row (6), as supplied by a two-switch construction; the central fiber calculation alone does not provide an operator estimate.

## Matched half-density

Suppose first that the outgoing Lagrangian has a regular configuration chart $y=Y(z)$. The principal realization of a body amplitude $a(z)$ is

$$
(\mathcal U_{\kappa,h}a)(Y(z))
=e^{iS_{\rm out}(Y(z))/h+i\mu}
\left[\frac{w_{\rm in}(z)}{w_{\rm out}(Y(z))|\det DY(z)|}\right]^{1/2}
U_{\rm int}(z)a(z),
\tag{8}
$$

where $U_{\rm int}$ is unitary; it may equivalently be included in (6). The weights are the actual incoming and outgoing physical flux densities. Substitution in the outgoing norm gives

$$
\|\mathcal U_{\kappa,h}a\|^2
=\int \|a(z)\|^2w_{\rm in}(z)\,dz+o(1)
\tag{9}
$$

for the fixed smooth amplitude class. At a caustic, use the corresponding graph Fourier integral operator and its Maslov identification rather than the singular configuration Jacobian in (8).

The detector uses precisely this action and half-density. Its shape width remains fixed. Matching the full phase cancels the rapid phase in the overlap, and (9) introduces no factor $h^{1/2}$ or other transverse localization power.

Let $W_h:V_\Lambda\to\mathcal H_{P,\rm out}$ be the physical multiplet obtained from the raw output amplitude

$$
W_h=\mathcal U_{\kappa,h}[g_+b_E],\qquad
G_h=W_h^*W_h.
\tag{10}
$$

The notation includes the direct angular lift below. If $G_h$ is positive, exact polar normalization gives the detector

$$
\boxed{V_h=W_hG_h^{-1/2},\qquad V_h^*V_h=I.}
\tag{11}
$$

After a common graph identification, its limiting Gram is the integrated row Gram

$$
G_\epsilon
=\int |g_+(z)|^2b_E(z)^*b_E(z)\,d\mu_{\rm in}(z).
\tag{12}
$$

The angular and physical lift measures are included in $d\mu_{\rm in}$. Equivalently use the full Weyl cover and $g_\epsilon$. For the complete irreducible multiplet, equivariance makes $G_\epsilon=N_\epsilon^2I$. With the normalized body Hilbert--Schmidt convention,

$$
N_\epsilon^2
=\int |g_\epsilon(R,C)|^2
\|b_E(R,C)\|_{\rm HS}^2\,dR\,dC.
\tag{13}
$$

There is no extra division by $714$: that factor is already present in the original body coefficient. If the complete scalar row at a limiting shape has magnitude $m_*>0$, and its first derivative bound in the chosen unitary trivialization is $L$, then choosing the fixed support so that $L\operatorname{diam}(\operatorname{supp}g_\epsilon)<m_*/2$ gives $N_\epsilon\ge m_*/2$. This argument uses the complete row (6) and its limiting value (7).

If a proposed construction instead retains overlapping distinct canonical histories, (12) must not be asserted without proof. For $W_h=\sum_jW_{j,h}$ the correct Gram is

$$
\boxed{G_h=\sum_{j,k}W_{j,h}^*W_{k,h}.}
\tag{14}
$$

A common graph reduction, a separated fundamental branch as above, or proved microlocal orthogonality is needed before deleting any cross terms. Pointwise tensor nonvanishing alone does not supply a uniform lower bound for (14).

## Physical lift

Construct the target angular coefficient by applying the actual equivariant row to the old coefficient, rather than choosing an unrelated highest tensor sign. It therefore retains $\Lambda$, the complete Cartan module and $\mathsf C=-1$. Its compensated Weyl character is the transported character of the source. The odd scalar profile supplies exactly the original disconnected matching condition.

The negative lobe is defined by the actual Weyl action on the positive-lobe construction; it is not assigned an independent phase. Choose an outgoing chart in the actual image of the positive-lobe fundamental chart and extend it by that same physical action. Thus the two lobes describe one compatible quotient profile, rather than two independently chosen histories to be added on one chart. On the labeled cover, use the fixed two-lobe normalization above. The remaining three choices of long root are extended with the same fixed $3^{-1/2}$ normalization as the original family. These operations preserve the physical norm and introduce no power of $h$.

For an equivariant body coefficient $\Psi$, the direct ordinary lift is

$$
(\mathcal A v)(X,Y)
=\sqrt{\frac{d_\Lambda}{|S^8|}}R^{-4}
U(g)\Psi(R,C,g^{-1}q)D_\Lambda(g)^{-1}v,
\qquad ge_1=X/|X|.
\tag{15}
$$

The actual section density and flux replace the longitudinal volume normalization for stationary Cauchy data. The same Jacobian and Schur calculation gives the Gram used in (10)--(13). Exact normalization by (11) makes every column a unit physical detector and every pair of ordinary columns orthogonal. No shrinking coherent-projection norm is used.

## Dual error estimate

Let $\mathscr T_{PD,h}$ denote the actual $D$-restricted secondary map between the specified physical Cauchy spaces, including both conormal rows and the required endpoint and reconstruction maps. The sufficient analytic statements on the preceding detector and source are

$$
\mathscr T_{PD,h}A_{D,h}
=h^3W_h+O(h^{3+\delta}),\qquad
\|\mathscr T_{PD,h}^*V_h\|\le Ch^3,
\qquad \delta>0.
\tag{16}
$$

The adjoint in (16) is the physical flux adjoint. It is not obtained by reversing a bare scalar ray while discarding either Cauchy row. The norm bound is on the whole finite detector multiplet and has a constant independent of $h$ for the fixed profile.

The [actual simple-switch operator construction](stationary-simple-switch-operator.md) supplies (16) with $\delta=1/2$ on the fixed localized branch space: each switch has norm $O(h^{3/2})$, the two ordered switches have principal size $h^3$, and the physical reconstruction error is $O(h^{7/2})$. Its source and detector cutoffs are part of $\mathscr T_{PD,h}$. Applied to an arbitrary old $L^2$ error they are bounded operators, so they do not impose an unstated smooth-profile condition on that error. The constants are for fixed speed and fixed $\epsilon$, and are not asserted uniform as the lobes approach the simultaneous event.

Equations (2), (10), (11), and (16) give the exact normalization and error conversion

$$
\boxed{
V_h^*\mathscr T_{PD,h}U_{D,h}
=h^{13/3}G_h^{1/2}
+O(h^{13/3+\delta})+O(h^{35/8}).
}
\tag{17}
$$

Indeed $V_h^*W_h=G_h^{1/2}$, while

$$
\|V_h^*\mathscr T_{PD,h}E_{D,h}\|
\le\|\mathscr T_{PD,h}^*V_h\|\,\|E_{D,h}\|
\le C_\epsilon h^{35/8},\qquad
\frac{35}{8}-\frac{13}{3}=\frac1{24}.
\tag{18}
$$

Thus the reverse bound controls arbitrary $L^2$ old $D$ error, without placing that error in the detector's smooth Lagrangian class. On the separated fundamental branch, the actual graph construction, (7), and the fixed support choice following (13) give $G_h=N_\epsilon^2I+o(1)$ with $N_\epsilon>0$. Equation (17) consequently has nonzero leading coefficient $N_\epsilon I$ and a selected norm lower bound $(N_\epsilon/2)h^{13/3}$ for small $h$. The explicit earlier-error contribution is $O(h^{35/8})$, while the forward $O(h^{7/2})$ remainder contributes $O(h^{29/6})$ after multiplying by $h^{4/3}$.

This note proves the normalization and implication (17), using the cited geometry and forward/reverse operator estimates. It concerns only the isolated $D$ output from (2); other incoming occupations, their interference, and global transmission require separate control. The [contact core reachable Gram](contact-core-reachable-gram.md) and [global transmission identity](stationary-contact-global-transmission.md) remain the relevant unresolved matching steps.

## Record

No script, generated data or executable test was added or run. The new work is the fixed-profile half-density calculation, exact Gram normalization, physical multiplet lift and dual Cauchy--Schwarz conversion. A delegated calculation supplied the general finite-Gram form and retained cross-history terms; it wrote no file and ran no certificate.
