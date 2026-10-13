# Half-integral crossing packet

Date: 2026-10-14. Batch: 031. Status: direct normalized fixed-type passage for the actual local matrix PDE, deduced below from the retained-band operator and protected-space identities already established in this unit. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note does not prove an asymptotic radiation statement or a result about positive point spectrum.

## Result

Fix the equal-unit-spacing SU(3) contact, the ordinary type and either physical color-conjugation sign

$$
\lambda_*=(9/2,9/2,9/2,1/2),\qquad \epsilon\in\{+1,-1\}.
\tag{1}
$$

Let $\nu>0$ denote the radius of **mass-normalized normal momentum**, rather than the physical middle-center bend speed. Put

$$
\rho=h^{3/10},\qquad
\kappa_0=-\frac32\nu^2,\qquad
c_0=3^{-1/6}\Gamma(1/3).
\tag{2}
$$

There are directly normalized incoming and outgoing physical multiplets $\psi_{-,h}^{\epsilon}(v)$ and $\psi_{+,h}^{\epsilon}(v)$, for unit $v\in V_{\lambda_*}$, with the exact filtered endpoint preparation specified below, such that

$$
\boxed{
\left\langle\psi_{+,h}^{\epsilon}(v),
e^{-2i\rho H_h^{\rm BFSS}/h}\psi_{-,h}^{\epsilon}(v)\right\rangle
=-\frac{3i}{4}\sqrt{\frac72}\,
c_0\left(\frac32\nu^2\right)^{-1/3}h^{4/3}
+O(h^{7/5}).
}
\tag{3}
$$

The estimate is uniform in unit $v$ in this fixed finite representation. Consequently the prepared-target probability is

$$
\frac{63}{32}c_0^2
\left(\frac32\nu^2\right)^{-2/3}h^{8/3}
+O(h^{41/15}).
\tag{4}
$$

The leading coefficient uses the isometric body embeddings in [short-sector angular support](short-angular-support.md), not the original scalar polarization normalization. If the parameter instead denotes the bend speed of [the unprojected crossing packet](short-sector-crossing-packet.md), replace $3\nu^2/2$ in (3)–(4) by that speed squared.

The construction retains the whole protected $T\oplus D$ space, the exact normal angular operator, the scalar axis kinetic term, and the momentum-dependent endpoint dressing. No projected coherent remainder is divided by a small norm.

## Body coefficient

Write $G=\operatorname{Spin}(9)$, $K=\operatorname{Spin}(8)$ fixing the long axis $e$, and $H=\operatorname{Spin}(7)$ fixing $e,u$. The stabilizer type is

$$
\eta_*=(9/2,3/2,3/2).
$$

The body calculation supplies isometric input and output embeddings with

$$
\mathcal R_{\rm sel}j_{\rm in}
=-\frac{3i}{4}\sqrt{\frac72}\,j_{\rm out},
\qquad
\mathcal R_{\rm sel}=-\frac{3i}{4}\mathsf D.
\tag{5}
$$

Here $\mathsf D$ is the Cartan-linear Clifford contraction; its selected source and target decorations are retained in full. It is $K$-equivariant. The formulas written in an $H$ weight basis in the body calculation are restrictions of this constant contact map.

Close the embeddings under the disconnected phase-point stabilizer and physical conjugation as in that calculation. With the two matching angular embeddings through

$$
\mu_\pm=(9/2,9/2,3/2,\pm1/2),
$$

one obtains Hilbert–Schmidt unit coefficients $T_{\rm in,0}^{\epsilon}$ and $T_{\rm out,0}^{\epsilon}$. The normalized diagonal sum gives $\epsilon=+1$ and the normalized diagonal difference gives $\epsilon=-1$. The zero cross block between the two root orientations is part of (5); equivariance alone would not establish it. Thus

$$
\mathsf D T_{\rm in,0}^{\epsilon}
=\sqrt{\frac72}\,T_{\rm out,0}^{\epsilon}.
\tag{6}
$$

For $\omega=ku$, define

$$
T_\bullet^\epsilon(\omega)
=U_\bullet(k)T_{\bullet,0}^{\epsilon}
D_{\lambda_*}(k)^{-1}.
\tag{7}
$$

These are well defined by $H$ intertwining, smooth on $S^7$, and have pointwise Hilbert–Schmidt norm one. Equation (6) holds at every $\omega$.

Let $M$ be the orthogonal projection onto the sum of the protected spaces in the two orientation copies. Each summand is $K$ invariant and reduces every all-bend first vertex and the collinear internal generator. Their sum therefore has the same reduction property. This assertion does not require the two original projections to commute. With $N=I-M$,

$$
P_PM=0,\qquad
MT_{\rm in}^{\epsilon}(\omega)=T_{\rm in}^{\epsilon}(\omega),
\qquad NL_iM=0
\quad(i=1,\ldots,8).
\tag{8}
$$

The $D$ component of $M$ is retained. There is no assertion that its entire first-order coupling vanishes.

## Normalization

Use shape coordinates

$$
X=Re,\qquad Y=Ce+q,\qquad q\perp e,\qquad R_0=\sqrt2.
\tag{9}
$$

Choose a real annular cutoff $\zeta$, supported away from zero and equal to one near $\nu$, and define

$$
\begin{aligned}
a_h(s)&=Z_h^{-1/2}(\pi h)^{-1/4}
e^{-(s-\nu)^2/(2h)}\zeta(s),\\
Z_h&=\int_0^\infty(\pi h)^{-1/2}
e^{-(s-\nu)^2/h}\zeta(s)^2\,ds,\\
\widehat F_{\bullet,h}^{\epsilon}(p)
&=\Omega_7^{-1/2}|p|^{-7/2}a_h(|p|)
T_\bullet^\epsilon(\widehat p),\qquad
\Omega_7=\pi^4/3.
\end{aligned}
\tag{10}
$$

The normal Fourier transform is the unitary semiclassical transform. Thus both $F_{\bullet,h}^{\epsilon}$ have norm one exactly. Let $g_h(R-R_0,C)$ be the normalized product of even width-$\sqrt h$ Gaussians, and put

$$
\Psi_{\bullet,h}^{\epsilon}=g_hF_{\bullet,h}^{\epsilon}.
\tag{11}
$$

Insert fixed invariant regular-chart cutoffs and renormalize exactly. The resulting change is $O(h^L)$ for every prescribed $L$, in every fixed graph used below. Indeed, annular differentiation gives

$$
\|q^\alpha p^\beta F_{\bullet,h}^{\epsilon}\|
\le C_{\alpha\beta}h^{|\alpha|/2},\qquad
\|(|p|^2-\nu^2)^mF_{\bullet,h}^{\epsilon}\|
\le C_mh^{m/2}.
\tag{12}
$$

All angular derivatives in this computation are fixed smooth finite-dimensional coefficients. Tangential position and momentum moments both have scale $\sqrt h$.

The density unitary is $R^{-4}$. For $ge_1=e$, the physical local lift of a body coefficient $\Psi$ is

$$
(\mathcal A_\Psi v)(X,Y)
=\sqrt{\frac{d_{\lambda_*}}{|S^8|}}\,R^{-4}
U(g)\Psi(R,C,g^{-1}q)D_{\lambda_*}(g)^{-1}v.
\tag{13}
$$

The measure is $R^8dR\,d\sigma(e)\,dC\,dq$. Equivariance makes the Gram operator scalar; its trace and (10)–(11) give $\mathcal A_\Psi^*\mathcal A_\Psi=I$ for a unit body coefficient. For two such coefficients the physical column inner product equals their body Hilbert–Schmidt inner product times $\langle v,w\rangle$. These normalization factors are independent of $h$.

## Angular operator

For $A\in\mathfrak{spin}(8)$ put

$$
\mathcal T_AF=S_A^{\rm fast}F-FJ_A^{\lambda_*},\qquad
\mathcal C_8=-\sum_A\mathcal T_A^2.
\tag{14}
$$

In normal radial coordinates the exact Cartesian normal Laplacian is

$$
-\frac{h^2}{2}\left(
\partial_r^2+\frac7r\partial_r-\frac{\mathcal C_8}{r^2}
\right).
\tag{15}
$$

The full finite compensated fast/ordinary representation is retained. On its $H$-fixed part its eigenvalues are $l(l+6)$ for the finitely many spherical degrees present. The [exact selected harmonic calculation](half-integral-angular-harmonic.md) gives only $l=4,5$ for the present input and output shell, with

$$
\mathcal C_8\in\{40,55\},\qquad
(l+3)^2-\tfrac14\in\{195/4,255/4\}.
$$

The two branching bases through the axis-fixing and momentum-fixing Spin(8) subgroups differ. The physical-sign calculation in that note instead uses $W_{13}\mathsf C:(C,q)\mapsto(-C,-q)$ and its fiber sign $-1$ on the selected source and output. With the even tangential envelope (11), the two signed preparations are therefore

| Physical sign | Normal degree | $\mathcal C_8$ | Flattened inverse-square coefficient |
| --- | --- | --- | --- |
| $\epsilon=-1$ | $4$ | $40$ | $195/4$ |
| $\epsilon=+1$ | $5$ | $55$ | $255/4$ |

Subsequent coupled evolution retains the complete finite body space of every occupation. For each degree, the inverse Fourier shell has

$$
F_{h,l}(r)=r^lb_{h,l}(r^2),\qquad
r^{7/2}F_{h,l}(r)=O(r^{l+7/2}).
\tag{16}
$$

This follows directly from the Fourier–Bessel formula with $J_{l+3}(rs/h)$. For the two prepared degrees the flattened regular powers are $r^{15/2}$ and $r^{17/2}$. The other solution $r^{-l-5/2}$ is not square integrable. This is the inherited Cartesian endpoint, with no additional boundary parameter.

The potentially dangerous first angular derivative has an exact reducing-space calculation. Since $M$ is constant and $K$ invariant,

$$
M\partial_p^\alpha\widehat F_{\rm in,h}^{\epsilon}
=\partial_p^\alpha\widehat F_{\rm in,h}^{\epsilon}.
$$

Consequently the complete nonreducing first-bend defect, including its angular part, is

$$
\boxed{
N L_qF_{\rm in,h}^{\epsilon}
=ih\mathcal F_h^{-1}\sum_i
NL_i\partial_{p_i}\widehat F_{\rm in,h}^{\epsilon}=0.
}
\tag{17}
$$

This is stronger than the directionwise identity $L_\omega T(\omega)=0$ used for the earlier integral shell. There, angular differentiation produced a nonzero $O(h)$ defect. Here it remains in $M$, exactly. The compressed second spatial jet also vanishes by the protected cubic identity below, so no hidden order-$h$ Hessian term is promoted to the selected $h^{4/3}$ coefficient.

## Actual operator

Use the complete retained contact cluster and the canonical second-order identification from [the unprojected packet](short-sector-crossing-packet.md#actual-operator). In the smooth Cartesian normal lift, keep the scalar shape operator exactly:

$$
H_{j,h}^{\rm sc}
=\frac12\left(p_R^2+p_C^2+p_q^2+
\frac1{R^2}\sum_{a=1}^8\mathcal M_a^2\right)
+\frac{6h^2}{R^2}+V_j(R,C,|q|),\qquad
\mathcal M_a=Cp_a-q_ap_C.
\tag{18}
$$

The potentials are $V_P=2\sqrt2R$, $V_T=V_P+\delta$, $V_D=V_P+2\delta$, where

$$
\delta=
\sqrt{(R/\sqrt2+\sqrt{3/2}C)^2+\tfrac32|q|^2}
+\sqrt{(R/\sqrt2-\sqrt{3/2}C)^2+\tfrac32|q|^2}
-\sqrt2R.
\tag{19}
$$

In particular $\delta=3|q|^2/2+O((|R-R_0|+C^2)|q|^2+|q|^4)$. Formula (18), derived in [the fixed-type packet](fixed-type-crossing-packet.md#actual-shape-kinetic-energy), retains the ordered axis mass correction and the density term. No full-state small-error comparison with a flat scalar model is needed here.

The remaining operator is

$$
H_h^{\rm loc}=H_h^{\rm sc}+h(B+C_1)^w+h^2B_2^w+O(h^3).
\tag{20}
$$

The within-occupation coefficient $B$ includes the finite angular connection. Its axis contribution contains $\mathcal T_a\mathcal M_a/R^2$ at subprincipal order, with the appropriate adjoint ordering. On the present packet $\mathcal M_a=O(\sqrt h)$ in weighted norm; its fluctuation therefore has size $O(\sqrt h)$ in $B$. Finite angular squares and the remaining ordering terms are in $B_2$. They preserve occupation when introduced solely by the axis rotation, and do not add a selected contact $P\leftarrow T$ term. The actual off-band, virtual and root-frame contributions already belong to the canonical $B_2$ in (20).

In the equivariant preparation frame the first interoccupation coefficient is a multiplication symbol, and the all-aspect protected identity is

$$
NC_1(R,C,q)M=O(|q|^3).
\tag{21}
$$

It includes the corresponding differentiated bounds and both orientation closures. Its first two compressed Cartesian spatial jets vanish; its momentum jets are zero. At the contact the complete internal matrix $Y=B(R_0,0,0,p_R=0,p_C=0,p)$ is independent of normal $p$ and reduces $M$. The normal root-frame Berry compression is zero there. The new finite angular axis term also vanishes at this phase point because $C=p_C=0$.

## Momentum-dependent dressing

For every $p$ in a fixed annulus about $|p|=\nu$, take the symmetric source ray $z_T(t,p)$ with contact normal momentum $p$. This is a smooth $K$-covariant family, with

$$
q_T(t,p)=tp+O(t^3),\qquad
R_T(t,p)=R_0+O(t^2),\qquad C_T=p_{C,T}=0.
\tag{22}
$$

Define $W_j(t,p)$ and $S(t,p)$ by the ray formulas of [the unprojected packet](short-sector-crossing-packet.md#ray-dressing), separately at every $p$:

$$
i\partial_tW_j=B_j(z_T(t,p))W_j,\quad W_j(0,p)=I,
$$

$$
N_jS_{jk}M_k
=-\frac{N_j(W^*C_1W)_{jk}(t,z_T(t,p))M_k}
{V_j(z_T(t,p))-V_k(z_T(t,p))},
\qquad MSN=-(NSM)^*.
\tag{23}
$$

The other entries, including all exceptional entries, vanish. The numerator is $O(t^3)$ and the main gap is a nonzero multiple of $|p|^2t^2$, so $S$ extends smoothly through zero. In particular

$$
W=I-itY+O(t^2),\quad
NW M=O(t^2),\quad
\partial_p^\alpha W=O(t^2)\ (|\alpha|\ge1),\quad
S=O(t),\quad\partial_p^\alpha S=O(t).
\tag{24}
$$

Extend these symbols smoothly off the annulus, preserving unitarity and covariance. The exact transformation is the **Fourier multiplier**

$$
\mathcal U_h(t)=W(t,hD_q)\exp\{hS(t,hD_q)\}.
\tag{25}
$$

It is not a multiplication matrix in position, and its spatial Weyl corrections must be retained.

Here is the relevant calculation. Use $q\#p=qp+ih/2$, and put $A_i=iW^*\partial_{p_i}W$. For a scalar occupation Hamiltonian $H_{j,0}^{\rm sc}$, the first extra term in $W^*\#H_{j,0}^{\rm sc}\#W$ is

$$
hK_W,\qquad
K_W=\sum_i(\partial_{q_i}H_{j,0}^{\rm sc})A_i,
\qquad A_i=O(t^2).
\tag{26}
$$

The expression is occupation diagonal. On fixed localized graphs it is $O(t^2)$; on the symmetric normal packet the potential part improves to $O(t^3+\sqrt h\,t^2)$. The differential part from $\sum\mathcal M_a^2/R^2$ is retained with its ordering and obeys the same coarse $O(t^2)$ graph bound.

Conjugating by $\exp(hS)$ additionally gives, at order $h^2$, the Weyl term

$$
\frac i2\sum_i
\left[(\partial_{q_i}H_0^{\rm sc})(\partial_{p_i}S)
+(\partial_{p_i}S)(\partial_{q_i}H_0^{\rm sc})\right].
\tag{27}
$$

The other new second-order contractions contain a positive-order momentum derivative of $W$ or $S$. Thus they are $O(t)$ on the fixed graphs and vanish at $t=0$. One can also check this contact conclusion without truncating the Weyl product: $W(0,p)=I$ and $S(0,p)=0$ for every $p$, so at $t=0$ the conjugating operator is exactly the identity and all its positive-order momentum derivatives vanish. Its time derivative is $-iY+hS_t(0,p)$.

Writing the transformed operator as

$$
H_h^d=H_h^{\rm sc}+h(A+R)^w+h^2E^w+O(h^3),
\tag{28}
$$

with $\Lambda=\operatorname{diag}(V_j)$, the principal off-occupation symbol is $A=W^*C_1W+[\Lambda,S]$, while $R$ is occupation diagonal and includes (26). The selected contact coefficient is consequently unchanged:

$$
\boxed{
Q_{\rm sel}E(0,R_0,0,0,0,0,p)\Pi_{\rm in}
=Q_{\rm sel}(B_2-iS_t)(0,p)\Pi_{\rm in}
=\frac34\mathsf D\Pi_{\rm in}.
}
\tag{29}
$$

Here $Q_{\rm sel}$ keeps the complete selected long-fermion/bosonic-spectator output decoration, and $\Pi_{\rm in}$ keeps its protected triangle source decoration in both orientation copies. In particular $\Pi_{\rm in}\Psi_{\rm in,h}^{\epsilon}=\Psi_{\rm in,h}^{\epsilon}$. No identity for a second-order $P\leftarrow D$ block is asserted. The last equality is the polarized body identity (5), valid for every direction and radius in the annulus. It is a constant $K$-equivariant contact map, not a direction-dependent scalar expectation. Equations (17), (26)–(29) explicitly account for the possible angular and Moyal contributions at the signal order.

## Normalized moment

Use the centered normal operators $q-q_T(t,p)$, rather than a position center attached to a fixed direction. The shell preparation and scalar or retained coupled evolution satisfy the following finite ordered moment bounds on $|t|\le\rho$:

$$
\begin{aligned}
q-q_T(t,p)&=O_{\rm wt}(\sqrt h),&
|p|^2-\nu^2&=O_{\rm wt}(\sqrt h),\\
R-R_T(t,\nu)&=O_{\rm wt}(\sqrt h),&
p_R-p_{R,T}(t,\nu)&=O_{\rm wt}(\sqrt h),\\
C,p_C&=O_{\rm wt}(\sqrt h),&
q&=O_{\rm wt}(\sqrt h+|t|).
\end{aligned}
\tag{30}
$$

Products carry the products of these scales, with a fixed larger graph when needed. The same estimates hold for the finitely inserted families after their explicit size factors are removed. Initially they follow by differentiating (10). Commuting the centered variables through (18) gives normal forces $O(q)$, bounded longitudinal force, and axis velocities containing $C^2$, $Cqp_C$, or $q^2p_C$. The relative momentum and position drift between main occupations is $O(t^2)$ and $O(t^3)$, respectively. Both fit in $\sqrt h$ on this interval because $\rho^2=o(\sqrt h)$. The common longitudinal acceleration is subtracted in (30). Every commutation supplies $h$, consistent with the two $\sqrt h$ scales; fixed graph bounds control the bounded uncentered normal momentum. This gives (30) by the same finite ordered commutator argument as the coherent packet, now without selecting a normal direction.

The use of initial rather than instantaneous $p$ in (22) changes the centering by $O(t^3)$, and changes the central $B$ subtraction by $O(t^3)$: its contact normal-momentum derivative is zero. These differences are within the displayed bounds. The Fourier dressings (24) shift centered positions by $O(ht^2+h^2|t|)$ and preserve these finite graphs.

At every $p$, $NA(t,z_T(t,p))M=0$. Taylor expansion transverse to that graph, (21), and $S=O(t)$ give

$$
\begin{aligned}
\|Af_h(t)\|_{\rm wt}&\le C(|t|+\sqrt h),\\
\|(NAM+MAN)f_h(t)\|_{\rm wt}
&\le C(\sqrt h\,t^2+h|t|+h^{3/2}),\\
\|R_Bf_h(t)\|_{\rm wt}&\le C\sqrt h,\qquad
\|K_Wf_h(t)\|_{\rm wt}\le Ct^2.
\end{aligned}
\tag{31}
$$

Here $R_B$ denotes the original internal/connection fluctuation. Normal ordering of a symbol centered on $q_T(t,p)$ adds $h$ times smooth momentum derivatives; (24) and the vanishing compressed first two spatial jets put these terms within (31). In particular, an angular derivative of the shell cannot supply an independent $O(h)$ nonreducing vertex at $t=0$.

## Passage

Let $D_h(t,s)$ be the exact scalar occupation propagator of (18), and $V_h^d$ the complete transformed propagator. Define

$$
\mathscr S_h^d=D_h(0,\rho)V_h^d(\rho,-\rho)D_h(-\rho,0).
\tag{32}
$$

The reducing-space argument can now be applied directly in this normalized multiplicity space. Removing $NAM+MAN$ costs

$$
C(\sqrt h\,\rho^3+h\rho^2+h^{3/2}\rho).
\tag{33}
$$

Retain all $MAM$, including the bright $T\leftrightarrow D$ evolution. The $M\leftrightarrow N$ part of an occupation-diagonal fluctuation cannot reach $P$ without another interoccupation edge. The original $O(\sqrt h)$ fluctuation therefore costs

$$
C\sqrt h\rho(\rho^2+\sqrt h\rho).
\tag{34}
$$

The new term (26) obeys the separate bound

$$
C\rho^3(\rho^2+\sqrt h\rho)
=O(\rho^5+\sqrt h\rho^4).
\tag{35}
$$

This is $O(h^{3/2})$ at the chosen $\rho$. Thus the Fourier dressing is not declared Moyal-free, and its geometric term is not bounded as though it were already a direct selected transition. The finite angular connection in (20) is covered by (34), with its required second edge.

A single $h^2E$ insertion is consequently the leading selected output. Replacing its surrounding internal propagators by the exact scalar references costs $O(h\rho^3+h^{3/2}\rho^2+h\rho^4)$. Two second-order insertions cost $O(h^2\rho^2)$; the localized $O(h^3)$ Hamiltonian remainder costs $O(h^2\rho)$. The exceptional occupations have no first-order edges to the main cluster, so an excursion through them and back to $P$ is covered by the two-insertion bound. No common centered moment bound is imposed on their separate scalar evolution.

Smooth coefficient replacement in the selected single insertion gives

$$
Q_{\rm sel}\mathscr S_h^d\Psi_{\rm in,h}^{\epsilon}
=-\frac{3ih}{4}\int_{-\rho}^{\rho}
D_{P,h}(0,t)\mathsf D D_{T,h}(t,0)
\Psi_{\rm in,h}^{\epsilon}\,dt
+O_{L^2}(h^{7/5}).
\tag{36}
$$

The replacement error is $O(h\rho^2+h^{3/2}\rho)$, including every new second-order Weyl term in (27). Each occupation's scalar differential expression acts identically on its fiber indices. Thus the constant map $\mathsf D$ can be moved through those scalar expressions and their Cartesian domains, leaving the relative scalar propagator with its actual potential difference. Equation (6) identifies the inserted shell with $\sqrt{7/2}\Psi_{\rm out,h}^{\epsilon}$ without differentiating an angular projection.

For the scalar comparison, let $\delta_P=V_P-V_T$ and take the symmetric radius-$\nu$ source ray. Equations (19), (22), and (30) give

$$
\delta_P(z_T(t,\nu))=\kappa_0t^2+O(t^4),\qquad
\|[\delta_P-\delta_P(z_T(t,\nu))]
D_{T,h}(t,0)\Psi\|
\le C(|t|\sqrt h+h).
\tag{37}
$$

The shell radius fluctuation contributes $O(t^2\sqrt h)$, within this bound. Because the exact scalar difference is only this multiplication potential, differentiation of the relative propagator yields

$$
\left\|D_{P,h}(0,t)D_{T,h}(t,0)\Psi
-e^{i\varphi_P(t)/h}\Psi\right\|
\le C(t^2/\sqrt h+|t|),\qquad
\varphi_P(t)=\int_0^t\delta_P(z_T(s,\nu))\,ds.
\tag{38}
$$

This estimate keeps the full normal centrifugal and scalar axis terms; neither is compared away. Its contribution to (36) is $O(\sqrt h\rho^3+h\rho^2)$. Replacing $\varphi_P$ by $\kappa_0t^3/3$ costs $O(\rho^6)$. Finally

$$
\int_{-\rho}^{\rho}e^{i\kappa_0t^3/(3h)}\,dt
=c_0|\kappa_0|^{-1/3}h^{1/3}+O(h\rho^{-2}).
$$

The direct normalized envelope result is

$$
\boxed{
Q_{\rm sel}\mathscr S_h^d\Psi_{\rm in,h}^{\epsilon}
=-\frac{3i}{4}\sqrt{\frac72}\,
c_0|\kappa_0|^{-1/3}h^{4/3}\Psi_{\rm out,h}^{\epsilon}
+O_{L^2}(h^{7/5}).
}
\tag{39}
$$

The largest errors are $\sqrt h\rho^3$ and $h^2\rho^{-2}$, both $h^{7/5}$. The new Fourier-dressing error $\rho^5$ is $h^{3/2}$; the new second-order coefficient variation $h\rho^2$ is $h^{8/5}$. This distinguishes the present estimate from one obtained by normalizing an unprojected approximation afterward.

## Discrete extension

At the phase point, the disconnected generator is $\tau=w_{13}r$, where $r$ fixes the normal direction $u$ and negates its orthogonal eight-plane. In the fixed-axis chart it acts by

$$
(R,C,q)\longmapsto(R,-C,O_\tau q),
\qquad O_\tau u=u,
$$

with $O_\tau$ negating the seven normal directions perpendicular to $u$. The body coefficients in (7) already match the $\tau$ eigenvalue with the right ordinary $r$ eigenvalue. Their covariant extension therefore satisfies the required fiber/right-index compatibility under this orthogonal pullback. The radial Fourier multiplier is invariant under it. The even $C$ Gaussian in (11) is consequently compatible: the odd Hermite correction needed for the different integral body coefficient is not inserted here.

Likewise $J=\mathsf C g_\pi$ and the ordinary $g_\pi$ action have the matched two-dimensional matrices of the body calculation. The normalized diagonal sum and difference are exact physical $\mathsf C$ eigenvectors with signs $\epsilon$. Physical conjugation leaves the shape coordinate $C$ invariant. Fourier transform commutes with the constant orthogonal normal pullback and these constant left/right fiber actions, so (10) has the same exact sign.

Choose the chart with the designated long root strictly longer than the two short roots. Its three Weyl images are disjoint; extend using the physical finite gauge action and divide by $\sqrt3$ on the labeled covering measure. The remaining twofold normalizer has already been imposed. This gives an exact normalization and physical Weyl compatibility. All ray families, symbols, cutoff extensions and graph constructions above can be chosen equivariantly under these compact and finite actions. The exact propagators and Fourier dressings then preserve both the ordinary type and the chosen sign.

## Physical endpoint

The exact endpoint maps in the canonical cluster frame are

$$
\mathcal F_{\pm,h}
=\mathcal U_h(\pm\rho)D_h(\pm\rho,0).
\tag{40}
$$

They are unitary. Their off-occupation factor $\exp(hS(\pm\rho,hD_q))$ is retained exactly; its boundary contribution has size $h\rho=h^{13/10}$, larger than the selected passage. The outgoing reference is the reconstructed long-pair packet with this dressing, not a bare occupation vector.

Let $\mathcal U_{{\rm nf},h}$ be the retained contact-cluster identification with its off-resonant endpoint correction, and $\mathcal J_{2,h}$ the exact energy-filtered second-order physical reconstruction used in [the unprojected endpoint](short-sector-crossing-packet.md#endpoint). Apply the physical lift and Weyl extension above, and set

$$
\begin{aligned}
\mathcal I_{\pm,h}&=
\mathcal J_{2,h}\mathcal U_{{\rm nf},h}\mathcal F_{\pm,h},\\
\psi_{-,h}^{\epsilon}(v)&=
\frac{\mathcal I_{-,h}(\Psi_{\rm in,h}^{\epsilon};v)}
{\|\mathcal I_{-,h}(\Psi_{\rm in,h}^{\epsilon};v)\|},\\
\psi_{+,h}^{\epsilon}(v)&=
\frac{\mathcal I_{+,h}(\Psi_{\rm out,h}^{\epsilon};v)}
{\|\mathcal I_{+,h}(\Psi_{\rm out,h}^{\epsilon};v)\|}.
\end{aligned}
\tag{41}
$$

Keep the actual tube filter and the prescribed interior full-space extension. Choose the retained energy cutoff to equal one near $E_*=4+\nu^2/2$ and the neighboring cluster phase support. The normalized Cartesian graph estimates (12), (30), and (24) give the same fixed-energy localization needed for the reconstruction. The shell's singular radial terms are used only through their exact Cartesian realization, so no uniform bound on an isolated inverse-square multiplier is assumed.

The local second-order normal form has energy-graph error $O(h^3)$. Passing a fixed smooth retained filter through the contact-cluster identification costs $O(h^3)$ on these graphs, or the weaker sufficient $O(h^2)$. The reconstruction Gram is the square of that actual retained filter plus $O(h^4)$, and its full-space propagation comparison costs $O(h^2)$. The norms in (41) are therefore $1+O(h^2)$; exact normalization is still used. These errors are smaller than $h^{7/5}$, and (39) proves (3).

Choose the retained projector, complementary resolvent, filter, reconstruction and finite-band identification equivariantly. They then commute with $G$, the physical Weyl action and $\mathsf C$. Thus (41) lies exactly in $(\lambda_*,\epsilon)$ at both endpoints, and the actual evolution preserves that type and sign. Equation (41) is the physical filter statement; no replacement by an unproved full-space functional-calculus identity is made.

## Scope

The positive-threshold label $\lambda_*$ now has a directly normalized, signed local $T\to P$ passage, with a nonzero actual-PDE coefficient. The normal angular derivative vanishes in the nonreducing first vertex because the entire angular coefficient lies in a fixed protected reducing space. The momentum-dependent ray transformation contributes genuine Weyl terms, whose contact values vanish and whose remaining selected contribution is smaller than the signal. These are the new points beyond the scalar coherent packet and the finite body intertwiner.

This is a local prepared-state result at the regular SU(3) contact. It does not prove that this output reaches a physical binary escape tube, give a nonzero asymptotic radiation width, control all stationary states in the type, extend a local calculation to every fixed $N\ge3$, or decide Physics Atlas #69.

## Finite continuation

The [half-integral binary interface](half-integral-binary-interface.md) now continues this directly normalized multiplet to a finite nested binary detector, in both physical signs, with the same coefficient and $O(h^{7/5})$ remainder against the complete crossing state. It adapts the shrinking-endpoint estimate to the momentum-dependent ray dressing and retains the full pair cluster where the equilateral Weyl charts meet. Infinite-time BFSS radiation remains outside that result.
