# Binary angular tower incidence

Date: 2026-10-23. Batch: 091. Status: a concrete family of additional ordinary angular sectors with actual binary radiation and nonzero filtered compact-source incidence. The child Hamiltonian remains the full physical SU(2) operator. The compact observation radius is finite but depends on the chosen angular datum and is not numerically bounded. In particular, this result does not establish incidence with the unchanged observation radius $2^{6019}+2^{14}$ or complete angular coverage of that observation. The deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read fully. The accepted inputs are the local actual-domain estimates in [binary Hamiltonian intertwining](binary-hamiltonian-intertwining.md), the reducing channel wave operator in [binary effective propagation](binary-effective-propagation.md), and the physical SU(2) scalar embedding and scattering representation in [SU(2) continuous scattering transform](su2-continuous-scattering-transform.md). No earlier coefficient calculation or verification is repeated.

## Physical large-radius version

Use the unscaled physical operators

$$
H=H_3,\qquad A=H_2,\qquad K=A+\tfrac12p_y^2,
\qquad p_y=-i\nabla_y.
\tag{1}
$$

Choose a fixed binary cone width $\epsilon>0$, a positive outer velocity annulus, and a child ceiling satisfying

$$
v_{\min}<|p_y|<v_{\max},\qquad
2c_Q\sqrt{\Lambda_c}<\epsilon v_{\min}.
\tag{2}
$$

Here $c_Q$ is the physical child propagation constant used in the existing exact-child cone estimate. The velocity need not be large in absolute physical units: the strict separation in (2) is obtained by reducing $\Lambda_c$.

The small-$h$ endpoint estimate from the earlier crossing construction is not used with $h$ simply set equal to one. Instead start the physical construction at a sufficiently large radius. At fixed physical $h=1$, the substitution $Y=R^{-1/2}Z$ makes the fast width divided by the tube radius $O(R^{-3/2})$. The complementary gap grows as $cR$, while the child-plus-fluctuation energy window is fixed. The negative boost term is bounded by $C_v|Y|^2/R^2$ and is absorbed by the fast quadratic potential for large $R$. Thus the local form and filtered reconstruction estimates (14)–(22) of the Hamiltonian-intertwining note apply for all sufficiently large $R$, with constants depending on the fixed preparation and margins.

More explicitly, on an outgoing dense-class datum, put $R_t\asymp r_0+v_{\min}t$. The physical reconstruction has

$$
\begin{aligned}
\|(HJ(t)-J(t)K-i\dot J(t))e^{-itK}f\|
&\le C_f R_t^{-2},\\
\|J(0)f-J_{\rm bin}f\|
&\le C_f(r_0^{-3/2}+r_0^{-2}),\\
\int_0^\infty C_fR_t^{-2}\,dt
&\le \frac{C'_f}{v_{\min}r_0}.
\end{aligned}
\tag{3}
$$

The finitely many separated-collar tails are taken to a sufficiently high fixed order. Their constants, and the starting-radius threshold, are not numerical outputs of the earlier notes. The relative form perturbation and its derivative now have sizes $O(R^{-1})$ and $O(R^{-2})$; their perturbative absorptions are made by increasing the physical starting radius. The exact child operator remains inside the energy filters and propagator throughout this argument.

The dense-class and common-static-embedding argument of equations (34a)–(34e) in the effective-propagation note consequently gives an isometry

$$
\begin{gathered}
\mathcal C=
\operatorname{Ran}\left[
\mathbf1_{[0,\Lambda_c)}(A)
\mathbf1_{\{v_{\min}<|p_y|<v_{\max}\}}
\right],\\
Wf=\lim_{t\to\infty}e^{itH}J_{\rm bin}e^{-itK}f,
\qquad W^*W=1_{\mathcal C},\\
We^{-itK}=e^{-itH}W,
\qquad W\mathcal C\subset\mathcal H_{\rm ac}(H).
\end{gathered}
\tag{4}
$$

It intertwines the physical ordinary Spin(9) action and the physical conjugation action. Pure absolute continuity follows from the nonzero outer velocity and coarea, irrespective of the spectral type of the child coefficient. This is the previously constructed channel mechanism at a late physical starting radius, not a claim of completeness of its range.

## Concrete low-energy angular datum

There is a nonzero ordinary-singlet child spectral subspace below every positive ceiling. One can see this without assuming a child zero eigenstate. The physical SU(2) scalar channel contains the singlet obtained by contracting the even $44$ with

$$
\widehat x_i\widehat x_j-\tfrac19\delta_{ij}.
\tag{5}
$$

The physical Weyl condition holds because both factors are even. Choose a nonzero smooth radial momentum coefficient in an arbitrarily small positive kinetic-energy interval and apply the accepted SU(2) wave operator. Its isometry and spectral and rotation intertwinings give a nonzero physical singlet in that same child energy interval. Formula (5) is the singlet already recorded in [the zero-threshold channel criterion](su3-zero-threshold-channel-criterion.md), equations (4)–(8).

Choose a nonzero normalized child coefficient

$$
b=\frac{\chi(A)b_0}{\|\chi(A)b_0\|},
\qquad \operatorname{supp}\chi\Subset[0,\Lambda_c/4),
\tag{6}
$$

where $b_0$ is a smooth compactly supported physical singlet. Such a seed exists by density in the singlet space and the preceding nonvanishing of its low-energy spectral projection. This preparation need not be an eigenvector or lie in a prescribed spectral type. There is no replacement of $A$ by an eigenvalue, scalar slow Hamiltonian, or child point projection.

In the outer relative Clifford module $F_{256}=44\oplus84\oplus128$, take a unit highest-weight vector $v_{44}$ of weight $(2,0,0,0)$. Let $Y_L$ be a normalized highest-weight degree-$L$ harmonic on $S^8$, and put

$$
\widehat f_L(B,p_y)
=b(B)\,\rho(|p_y|)Y_L(\widehat p_y)v_{44}.
\tag{7}
$$

Normalize the smooth compactly supported radial factor $\rho$ in the measure $r^8\,dr$. The highest-weight product in (7) has unit norm and belongs exactly to the ordinary type

$$
\boxed{\lambda_L=(L+2,0,0,0).}
\tag{8}
$$

Indeed the child is a singlet, each remaining factor is a highest-weight vector, all positive-root raising operators kill the product, and its weight is the sum of their weights. No small isotypic projection norm enters this construction. The physical binary gauge and block-permutation reconstruction is the same one in (4). If a conjugation sign is desired, at least one of the two commuting sign projections of (7) is nonzero; choose and normalize that component. All estimates below are for that resulting normalized datum.

Fix

$$
E_0=\tfrac34,\qquad
\delta=\tfrac1{128},\qquad
I=[E_0-\delta,E_0+\delta].
\tag{9}
$$

First choose the child ceiling small enough for (2) and $\Lambda_c<\delta$. Then choose the outer radial kinetic-energy support within $[E_0-\delta/2,E_0+\delta/2]$, making it slightly narrower if necessary. Equations (6)–(7) give

$$
f_L\in\mathcal C,\qquad
\mathbf1_I(K)f_L=f_L,\qquad
\|Wf_L\|=1,\qquad
Wf_L\in\mathcal H_{{\rm ac},\lambda_L}(H).
\tag{10}
$$

These are actual nonzero physical radiation vectors at energies near $3/4$. The full operator $A$ and its physical position, rather than its free scattering-position coordinate, are used in the subsequent binary propagation. Distinct values of $L$ give orthogonal physical angular sectors.

## Compact source with filtered incidence

For each fixed $L$, let $u_L(t)=e^{-itK}f_L$. Use invariant smooth cutoffs in child radius and outer radius whose support is a strict outgoing binary cone and whose radii are proportional to $t$. The exact child cone bound and the outer compact-momentum propagation give

$$
\|(1-\eta_t)u_L(t)\|\longrightarrow0,
\qquad
q_K[\eta_tu_L(t)]\longrightarrow q_K[f_L].
\tag{11}
$$

The graph-tail assertion uses the same child energy filter as in (6); the charge product rule costs $O(t^{-1})$ for the cutoff derivatives. For fixed $L$, a smooth compact-momentum outer harmonic has all the finite derivatives needed for these tails. No estimate uniform in $L$ is asserted.

Let $\widetilde g_{L,t}$ be the actual compact-fast binary embedding of $\eta_tu_L(t)$, with exact density and gauge reconstruction. It is supported in some ball $B_{C_Lt}$. The physical charge-form estimate (10) of the Hamiltonian-intertwining note, summed over a finite angular cover, and (11) imply

$$
\|\widetilde g_{L,t}\|\longrightarrow1,
\qquad
q_H[\widetilde g_{L,t}]\longrightarrow q_K[f_L],
\qquad
\|\widetilde g_{L,t}-We^{-itK}f_L\|\longrightarrow0.
\tag{12}
$$

The last limit also follows directly from the common-static-embedding limit (4) and the discarded tails in (11). The cutoffs and embedding are covariant, so $\widetilde g_{L,t}$ retains type $\lambda_L$ exactly. Only a physical form-domain vector is needed here.

Choose a sufficiently large finite $t_L$, normalize $g_L=\widetilde g_{L,t_L}/\|\widetilde g_{L,t_L}\|$, and set $w_L=We^{-it_LK}f_L$. Increase a finite radius $S_L$ enough that $g_L$ is supported strictly inside $B_{S_L}$. Equations (9) and (12) allow

$$
\|g_L-w_L\|<\tfrac1{16},\qquad
q_H[g_L]<1,\qquad
\|g_L\|=\|w_L\|=1.
\tag{13}
$$

Define the complete physical Dirichlet observation at this radius, and retain the same filter as in the unchanged test:

$$
P_{S_L}=e_{B_{S_L}}\mathbf1_{[0,4]}(H_{B_{S_L}}^{\rm phys})r_{B_{S_L}},
\qquad F(E)=E e^{-(E-3/4)^2}.
\tag{14}
$$

Since the compact source has the same Dirichlet form value, $\|(1-P_{S_L})g_L\|^2<1/4$. Therefore

$$
\operatorname{Re}\langle w_L,P_{S_L}g_L\rangle
\ge\|P_{S_L}g_L\|^2-\|w_L-g_L\|
>\tfrac{11}{16}.
\tag{15}
$$

On $I$, $|F(E)-3/4|<1/32$: use $|E-3/4|\le1/128$ and $1-e^{-x^2}\le x^2$. The exact spectral intertwining in (4) consequently gives

$$
\boxed{
\operatorname{Re}\langle w_L,F(H)P_{S_L}g_L\rangle
>\tfrac34\cdot\tfrac{11}{16}-\tfrac1{32}
=\tfrac{31}{64}>\tfrac14.
}
\tag{16}
$$

Thus (16) is actual nonzero filtered compact-source incidence in each type (8), not just a representation-occurrence statement. A finite collection of the constructed sectors can use one common sufficiently large observation radius: first fix all their source vectors and then enlarge the ball. The estimate (15) still follows from their unchanged compact form energies. The requisite common radius is not evaluated.

## Old angular filter and fixed-observation limit

The old single contact-sector filter in [restricted-sector filtered deficit](su3-restricted-sector-filtered-deficit.md) is exactly

$$
\Pi_\Lambda,\qquad \Lambda=(6,6,6,0),\qquad
d_\Lambda=4\,744\,224.
\tag{17}
$$

The radiation subspace assumed there obeys $P_{\rm rad}^{\rm old}\le\Pi_\Lambda$. Every type in (8) is different from $\Lambda$. Even the finite full charge orbit generated solely from this old type is avoided by choosing $L=13$, giving $\lambda_{13}=(15,0,0,0)$. On a positive energy window the normalized sixteen charges obey the Clifford algebra; their products reduce to words of degree at most sixteen. Each charge transforms as the Spin(9) spinor and has maximal first weight $1/2$, so every ordinary constituent generated from $\Lambda$ has first row at most $6+16/2=14$. This deliberately coarse bound suffices. It is not a claim that all other radiation constructions in the unit are confined to that charge orbit.

The new complete point-state angular bound in [complete angular exclusion](su3-complete-angular-exclusion.md) leaves, for $p=1+M\ge2$,

$$
\lambda_1< B_p:=96+2^{7260}p^{3/2}.
\tag{18}
$$

The concrete additional type $(15,0,0,0)$ lies below this bound for every such $p$, including $p=2$ for the band $[1/2,1]$. More generally every member of (8) with $L+2<B_p$ lies within that allowed first-row range. This only says that those labels have not been removed by the point-state angular exclusion; it does not establish their overlap with a particular compact observation.

The unchanged complete test still uses

$$
R=2^{6019},\qquad S=R+2^{14},\qquad
P=e_{B_S}\mathbf1_{[0,4]}(H_{B_S}^{\rm phys})r_{B_S}.
\tag{19}
$$

Nothing above bounds $S_{13}$, or a uniform $S_L$, by this fixed $S$. The missing numerical input is the onset and preparation-dependent constant in the transported Hamiltonian reconstruction, including spectral-filter derivatives and collar estimates in (3). Existing explicit local charge-source constants do not supply all of those terms. Small-$h$ scaling does not remove this gap: the scaled Hamiltonian is unitarily $h^{2/3}H$, so a fixed scaled-energy small-$h$ packet has physical energy proportional to $h^{-2/3}$, not the fixed energy in (9).

Consequently (16) adds concrete extra-type source incidence and propagation, but it neither gives complete coverage of (19) nor estimates its aggregate radiation deficit. It does not prove a positive eigenstate, exclude one, or settle the higher-rank assertion. The original infinite $T_0$ graph question is unchanged.
